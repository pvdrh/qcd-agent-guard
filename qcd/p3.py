"""P3 — tune bằng inner CV, train lại, hiệu chỉnh conformal và hai điểm dừng.

Thiết kế: docs/2026-10-21-p3-design/design.md (quyết định #16); Phần B và amendment 1 của Phần B.
  python -I -X utf8 qcd/p3.py tune 1 [--workers 4]
  python -I -X utf8 qcd/p3.py tune 2 --after results/p3-tune/<run đợt 1> [--workers 4]
  python -I -X utf8 qcd/p3.py final --tune results/p3-tune/<run đợt 1> results/p3-tune/<run đợt 2> [--workers 4]
Fold test chỉ được chấm và ghi vào predictions.parquet cho P4; P3 không tính metric nào trên fold test (D13).
"""
import argparse
import datetime
import hashlib
import itertools
import json
import math
import os
import pathlib
import platform
import random
import subprocess
import sys
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from qcd import gbdt
from qcd.baselines import b2_fit, b2_stats, b4_stats, b4_symbol, b4_warmup, stat_b0, stuck_stats
from qcd.detect import INF, conformal_threshold, first_alarm, one_run_per_task, outer_roles, tie_u, tune_objective
from qcd.dubey import run_dubey_batch, to_dubey_steps
from qcd.features import FEATURES, steps_from_frame
from qcd.models import SCORER_KEYS, llr_stats, m1_fit, m1_margin, m2_fit, m2_margin

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed" / "codetracebench-aa213b8"
FEATURE_RUN = "results/p2-features/20261021-155710_seed0"
AGENTS = ("OpenHands", "SWE-agent", "Terminus2", "mini-SWE-agent")
STAGES = {1: ("M1", "B0", "B1"), 2: ("M2", "B2", "B4", "B3")}
METHODS = STAGES[1] + STAGES[2]
DETERMINISTIC = ("B0", "B1", "B2", "B4")
SEEDS, ALPHAS, PARITY_RUNS, PARITY_TOL = range(5), (0.05, 0.1), 50, 1e-6
LABELS = {"pop", "tau", "solved", "incorrect_steps", "y"}

M1_GRID = {"num_leaves": (7, 15, 31, 63), "learning_rate": (0.03, 0.1), "n_estimators": (100, 300, 600),
           "min_child_samples": (20, 50, 100), "feature_fraction": (0.7, 1.0), "bagging_fraction": (0.7, 1.0),
           "lambda_l2": (0, 1, 10), "delta": (0, 0.5, 1), "c": (3, INF)}
M1_DEFAULT = {"num_leaves": 31, "learning_rate": 0.1, "n_estimators": 100, "min_child_samples": 20, "feature_fraction": 1.0,
              "bagging_fraction": 1.0, "lambda_l2": 0, "delta": 0, "c": INF}
B3_GRID = {"channels": (("e", "m"), ("e", "m", "x")), "K": (4, 8), "reservoir_size": (64, 128, 256), "leak_rate": (0.1, 0.3, 0.5),
           "spectral_radius": (0.8, 0.9, 0.99), "cusum_k": (0.25, 0.5, 1.0)}
B3_DEFAULT = {"channels": ("e", "m"), "K": 8, "reservoir_size": 128, "leak_rate": 0.3, "spectral_radius": 0.9, "cusum_k": 0.5}


class FitError(Exception):
    """Fit cả một cấu hình thất bại (Phần B amendment 1 E2.4)."""


def product(grid):
    return [dict(zip(grid, v)) for v in itertools.product(*grid.values())]


def configs(method):
    """Danh sách cấu hình có thứ tự (chỉ số = config_id), D1: M1, B3 = mặc định + 29 rút bằng Random(0); còn lại chạy hết lưới."""
    if method in ("M1", "B3"):
        grid, default = (M1_GRID, M1_DEFAULT) if method == "M1" else (B3_GRID, B3_DEFAULT)
        return [default] + random.Random(0).sample([g for g in product(grid) if g != default], 29)
    if method == "M2":
        return product({"C": (0.01, 0.1, 1, 10), "delta": (0, 0.5, 1), "c": (3, INF)})
    if method == "B2":
        return product({"rule": ("mle", 1.25, 1.5, 2, 3, 4), "scope": ("pooled", "scaffold")})
    if method == "B4":
        return product({"u_min": (2, 3, 4, 5, 6)})
    return [{}]  # B0, B1: không có tham số


def splits():
    """15 split inner → {cặp fold train: [(outer k, fold validation v)]} (§4.1); fit theo cặp dùng chung cho các split."""
    out = defaultdict(list)
    for k in range(5):
        train = outer_roles(k)["train"]
        for v in train:
            out[tuple(f for f in train if f != v)].append((k, v))
    return dict(out)


def pick(runs, folds, pops=("S", "F+")):
    return [r for r in runs if r["fold"] in folds and r["pop"] in pops]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def input_hashes(processed):
    return {n: sha256(os.path.join(processed, n)) for n in ("runs.parquet", "steps.parquet", "features.parquet")}


def load(processed=PROCESSED):
    """Run `include` (sắp theo traj_id) → list dict; kiểm sha256 của features.parquet với run feature đã ghim (§3.3)."""
    import pandas as pd
    feats_path = os.path.join(processed, "features.parquet")
    want = json.loads((ROOT / FEATURE_RUN / "params.json").read_text(encoding="utf-8"))["outputs_sha256"]["features.parquet"]
    if sha256(feats_path) != want:
        raise RuntimeError(f"features.parquet không khớp sha256 ghi trong {FEATURE_RUN}")
    runs = pd.read_parquet(os.path.join(processed, "runs.parquet"),
                           columns=["traj_id", "agent", "task_name", "fold", "pop", "tau", "task", "n_steps", "include"])
    runs = runs[runs["include"]].sort_values("traj_id")
    ids = sorted(runs["traj_id"])
    feats = pd.read_parquet(feats_path)
    feats = feats[feats["traj_id"].isin(set(ids))].sort_values(["traj_id", "k"])
    steps = pd.read_parquet(os.path.join(processed, "steps.parquet"), filters=[("traj_id", "in", ids)]).sort_values(["traj_id", "k"])
    fx, sx = dict(iter(feats.groupby("traj_id", sort=False))), dict(iter(steps.groupby("traj_id", sort=False)))
    out = []
    for r in runs.itertuples(index=False):
        f, st = fx[r.traj_id], steps_from_frame(sx[r.traj_id])
        T = len(f)
        if T != r.n_steps or len(st) != T or list(f["k"]) != list(range(1, T + 1)):
            raise RuntimeError(f"{r.traj_id}: số step của feature/step/bảng run không khớp")
        tau = int(r.tau) if r.pop == "F+" else None
        perr = f["p_err"].tolist()
        out.append({"traj_id": r.traj_id, "agent": r.agent, "task_name": r.task_name, "fold": int(r.fold), "pop": r.pop, "tau": tau,
                    "X": f[list(FEATURES)].to_numpy(dtype=float),
                    "y": None if r.pop == "F0" else (np.arange(1, T + 1) >= (tau or T + 1)).astype(float),
                    "perr": perr, "b1": stuck_stats(st), "b4sym": [b4_symbol(s) for s in st],
                    "dubey": to_dubey_steps(r.task or "", st, perr)})
    return out


def _split(values, runs):
    out, i = {}, 0
    for r in runs:
        out[r["traj_id"]] = values[i:i + len(r["X"])]
        i += len(r["X"])
    return out


def _llr(margins, logit_pi, cfg):
    """Thống kê M1/M2 từng run; NaN trong CUSUM → run lỗi (None), D8."""
    out = {}
    for tid, m in margins.items():
        try:
            out[tid] = llr_stats(m, logit_pi, cfg["delta"], cfg["c"])
        except ValueError:
            out[tid] = None
    return out


def b2_params(train, rule, scope):
    """D6: (p0, p1) cho từng scaffold, ước gộp hoặc theo scaffold trên step S ∪ F⁺ của tập train."""
    def fit(rs):
        pre, post = [], []
        for r in rs:
            for k, e in enumerate(r["perr"], 1):
                (post if r["tau"] is not None and k >= r["tau"] else pre).append(e)
        try:
            p0, p1 = b2_fit(pre, post, rule)
        except ZeroDivisionError as e:
            raise FitError(f"B2 {rule}/{scope}: không có step có p_err để ước p0/p1") from e
        if not (0 < p0 < 1 and 0 < p1 < 1):
            raise FitError(f"B2 {rule}/{scope}: p0 = {p0}, p1 = {p1} nằm ngoài (0, 1)")
        return p0, p1
    if scope == "pooled":
        return dict.fromkeys(AGENTS, fit(train))
    return {a: fit([r for r in train if r["agent"] == a]) for a in AGENTS}


def method_stats(method, cfgs, train, score, seeds=(0,), channels=False):
    """Fit mọi (cấu hình, seed) trên `train` (run S ∪ F⁺; B3 chỉ lấy run S), chấm `score`.

    → {(i, seed): {"stats": {traj_id: list | None}, "fit": {...}, ...}} hoặc {(i, seed): {"error": str}} khi fit lỗi (D14).
    None trong "stats" = phương pháp lỗi trên run đó (D8).
    """
    out = {}
    if method in ("M1", "M2"):
        X, y = np.concatenate([r["X"] for r in train]), np.concatenate([r["y"] for r in train])
        pi = float(y.mean())
        Xs, fits = np.concatenate([r["X"] for r in score]), {}
        for i, cfg in enumerate(cfgs):
            for s in seeds:
                if method == "M1":
                    key = (tuple(cfg[k] for k in SCORER_KEYS), s)
                    if key not in fits:
                        b = m1_fit(X, y, cfg, s)
                        fits[key] = (b, _split(m1_margin(b, Xs), score), {"pi": pi})
                else:
                    key = cfg["C"]  # LR tất định: seed không đổi model
                    if key not in fits:
                        model, ok = m2_fit(X, y, cfg["C"])
                        fits[key] = (model, _split(m2_margin(model, Xs), score),
                                     {"pi": pi, "converged": ok, "width": int(model[-1].coef_.shape[1])})
                model, margins, info = fits[key]
                out[(i, s)] = {"stats": _llr(margins, math.log(pi / (1 - pi)), cfg), "margins": margins, "fit": info, "model": model}
        return out
    if method in ("B0", "B1"):
        st = {r["traj_id"]: (stat_b0(len(r["X"])) if method == "B0" else r["b1"]) for r in score}
        return {(0, s): {"stats": st, "fit": {}} for s in seeds}
    if method == "B2":
        for i, cfg in enumerate(cfgs):
            try:
                p = b2_params(train, cfg["rule"], cfg["scope"])
                res = {"stats": {r["traj_id"]: b2_stats(r["perr"], *p[r["agent"]]) for r in score}, "fit": {"p0_p1": p}}
            except FitError as e:
                res = {"error": str(e)}
            out.update({(i, s): res for s in seeds})
        return out
    if method == "B4":
        w = b4_warmup([len(r["X"]) for r in train])
        for i, cfg in enumerate(cfgs):
            u = cfg["u_min"]  # tune: một số; final: {scaffold: u_min}
            res = {"stats": {r["traj_id"]: b4_stats(r["b4sym"], w, u if isinstance(u, int) else u[r["agent"]]) for r in score},
                   "fit": {"w": w, "u_min": u}}
            out.update({(i, s): res for s in seeds})
        return out
    if method == "B3":
        keys = [(i, s) for i in range(len(cfgs)) for s in seeds]
        res = run_dubey_batch({r["traj_id"]: r["dubey"] for r in train if r["pop"] == "S"}, {r["traj_id"]: r["dubey"] for r in score},
                              [{"config": cfgs[i], "seed": s} for i, s in keys], channels)
        for key, job in zip(keys, res):
            if "error" in job:
                out[key] = {"error": job["error"]}
                continue
            runs = job["runs"]
            bad = {t for t, v in runs.items() if "error" in v or any(map(math.isnan, v["stat"]))}
            out[key] = {"stats": {t: None if t in bad else v["stat"] for t, v in runs.items()}, "fit": {},
                        "channels": {t: None if t in bad else v["channels"] for t, v in runs.items()} if channels else None}
        return out
    raise ValueError(f"phương pháp không có: {method}")


def encode(r, stats, seed):
    """D8: run S lỗi → M = +∞; run F⁺ lỗi → thống kê rỗng (bỏ lỡ). Không mã hóa F⁺ lỗi bằng +∞: run τ = 1 sẽ thành phát hiện."""
    if stats is None:
        stats = [INF] if r["pop"] == "S" else []
    return {"pop": r["pop"], "agent": r["agent"], "tau": r["tau"], "stats": stats, "u": tie_u(seed, r["traj_id"])}


def alarmed(stats, u, thr):
    """Amendment 1 E2: run S lỗi luôn tính là có báo động, kể cả khi h = +∞."""
    return stats is None or first_alarm(stats, u, thr) is not None


def objective(val, stats, outer, agent=None):
    """Mục tiêu tune (Phần B §4) trên run S ∪ F⁺ của một fold validation; agent: chỉ run của scaffold đó (B4, D5).

    → None khi không có run F⁺. Nhận run của fold test hoặc fold hiệu chỉnh của outer → ValueError (D13).
    """
    if any(r["fold"] in (outer, (outer + 1) % 5) for r in val):
        raise ValueError("hàm mục tiêu tune nhận run của fold test hoặc fold hiệu chỉnh (D13)")
    val = [r for r in val if agent is None or r["agent"] == agent]
    if not any(r["pop"] == "F+" for r in val):
        return None
    return tune_objective([encode(r, stats[r["traj_id"]], 0) for r in val])


def select(scores):
    """{config_id: [mục tiêu từng split; None = không xác định]} → id có trung bình lớn nhất.

    D1: so sau khi làm tròn 9 chữ số, hòa → id nhỏ hơn; split None bị bỏ; không id nào có giá trị → 0 (B4: u_min = 2).
    """
    means = {i: round(sum(v) / len(v), 9) for i, xs in scores.items() if (v := [x for x in xs if x is not None])}
    if not means:
        return 0
    best = max(means.values())
    return min(i for i, m in means.items() if m == best)


def select_all(rows):
    """Bảng tune → {phương pháp: {outer: config_id}}; B4: {outer: {scaffold: config_id}}."""
    acc = defaultdict(lambda: defaultdict(list))
    for r in rows:
        acc[(r["method"], r["outer"], r["scaffold"])][r["config_id"]].append(r["objective"])
    out = defaultdict(dict)
    for (m, k, a), scores in sorted(acc.items()):
        if a:
            out[m].setdefault(k, {})[a] = select(scores)
        else:
            out[m][k] = select(scores)
    return dict(out)


def stop_ii(rows, sel):
    """Phần B §9 (ii): M1 (cấu hình đã chọn) so với max(B0, B1), trung bình trên cùng 15 split; so theo D1."""
    def mean(m, cfg_of):
        xs = [r["objective"] for r in rows if r["method"] == m and r["config_id"] == cfg_of(r["outer"])]
        assert len(xs) == 15, (m, len(xs))
        return sum(xs) / len(xs)
    m1, b0, b1 = mean("M1", lambda k: sel["M1"][k]), mean("B0", lambda k: 0), mean("B1", lambda k: 0)
    return {"M1": m1, "B0": b0, "B1": b1, "stop": round(m1, 9) <= round(max(b0, b1), 9)}


def tripwire(method, role, stats):
    """D8: dừng khi một phương pháp × vai trò lỗi trên > 1% số run, hoặc phương pháp tất định lỗi trên bất kỳ run nào."""
    failed = sum(v is None for v in stats.values())
    if failed and (method in DETERMINISTIC or failed > 0.01 * len(stats)):
        raise RuntimeError(f"tripwire: {method} lỗi trên {failed}/{len(stats)} run ({role}); debug trước khi chạy tiếp")
    return failed


def tune_block(method, runs, pair, ks):
    """Khối (phương pháp, cặp fold train) của tune: fit trên cặp, chấm các fold validation dùng cặp → hàng bảng tune."""
    t0 = time.perf_counter()
    cfgs = configs(method)
    vals = {(k, v): pick(runs, (v,)) for k, v in ks}
    score = [r for v in sorted({v for _, v in ks}) for r in pick(runs, (v,))]
    res = method_stats(method, cfgs, pick(runs, pair), score)
    rows, failed, errors = [], defaultdict(int), 0
    for i in range(len(cfgs)):
        out = res[(i, 0)]
        errors += "error" in out
        if "error" not in out:
            for pop in ("S", "F+"):
                failed[pop] += tripwire(method, f"validation {pop}", {r["traj_id"]: out["stats"][r["traj_id"]] for r in score if r["pop"] == pop})
        for (k, v), val in vals.items():
            for a in (AGENTS if method == "B4" else ("",)):
                sub = [r for r in val if not a or r["agent"] == a]
                rows.append({"method": method, "outer": k, "val_fold": v, "config_id": i, "scaffold": a,
                             "objective": 0.0 if "error" in out else objective(val, out["stats"], k, a or None),  # amendment 1 E2.4
                             "n_S": sum(r["pop"] == "S" for r in sub), "n_F+": sum(r["pop"] == "F+" for r in sub),
                             "fit_error": out.get("error", "")})
    not_converged = sorted({cfgs[i]["C"] for i in range(len(cfgs)) if res[(i, 0)].get("fit", {}).get("converged") is False})  # M2, D3
    return {"rows": rows, "failed_runs": dict(failed), "fit_errors": errors, "not_converged": not_converged,
            "seconds": round(time.perf_counter() - t0, 1)}


def _git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, cwd=ROOT).stdout.strip()


def _git_state():
    return _git("rev-parse", "HEAD"), bool(_git("status", "--porcelain", "qcd"))


def _same_qcd(commit):
    """`qcd/` ở HEAD phải trùng `qcd/` của run trước (§4.3, §4.4)."""
    if subprocess.run(["git", "diff", "--quiet", commit, "HEAD", "--", "qcd"], cwd=ROOT, capture_output=True).returncode:
        raise SystemExit(f"qcd/ ở HEAD khác commit {commit[:7]} của run trước: chạy lại từ đầu")


def _key(commit, inputs):
    return hashlib.sha256((commit + json.dumps(inputs, sort_keys=True)).encode()).hexdigest()[:16]


def _now():
    return datetime.datetime.now().isoformat(timespec="seconds")


def write_run(name, rows, params, started, results_root):
    """results/<name>/<ts>_seed0 gồm table.csv, params.json, env.txt (CLAUDE.md §12)."""
    import lightgbm
    import pandas as pd
    import sklearn
    res = pathlib.Path(results_root, name, datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "_seed0")
    res.mkdir(parents=True)
    pd.DataFrame(rows).to_csv(res / "table.csv", index=False)
    commit, dirty = _git_state()
    versions = {"lightgbm": lightgbm.__version__, "sklearn": sklearn.__version__, "numpy": np.__version__, "pandas": pd.__version__}
    params = {**params, "versions": versions, "code_commit": commit, "code_dirty": dirty, "started_at": started, "finished_at": _now()}
    (res / "params.json").write_text(json.dumps(params, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    (res / "env.txt").write_text(f"{platform.platform()}\n{platform.processor()}\ncpu_count={os.cpu_count()}\npython={sys.version}\n"
                                 + "".join(f"{k}={v}\n" for k, v in versions.items()), encoding="utf-8")
    return res


def tune(stage, runs, inputs, workdir, results_root=ROOT / "results", workers=4, after=None, methods=None):
    """Bước 1 (stage 1: M1, B0, B1 + điểm dừng (ii)) hoặc bước 2 (stage 2: M2, B2, B4, B3) của §4."""
    started, (commit, dirty) = _now(), _git_state()
    if stage == 2:
        prev = json.loads((pathlib.Path(after) / "params.json").read_text(encoding="utf-8"))
        _same_qcd(prev["code_commit"])
        if prev.get("stop_ii", {}).get("stop"):
            raise SystemExit("điểm dừng (ii) đã kích hoạt ở đợt 1: không chạy đợt 2 (Phần B §9)")
    methods = methods or STAGES[stage]
    cache = None if dirty else pathlib.Path(workdir, "cache-" + _key(commit, inputs))  # D10: chỉ dùng cache khi cây sạch

    def block(b):
        m, pair, ks = b
        f = cache / f"{m}-{pair[0]}{pair[1]}.json" if cache else None
        if f is not None and f.exists():
            return json.loads(f.read_text(encoding="utf-8"))
        out = tune_block(m, runs, pair, ks)
        if f is not None:
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(json.dumps(out), encoding="utf-8")
        return out

    blocks = [(m, pair, ks) for m in methods for pair, ks in sorted(splits().items())]
    order = [b for b in blocks if b[0] != "B3"] + [b for b in blocks if b[0] == "B3"]
    done = [block(b) for b in order if b[0] != "B3"]
    with ThreadPoolExecutor(workers) as ex:  # B3: mỗi khối là một tiến trình con (D7)
        done += list(ex.map(block, [b for b in order if b[0] == "B3"]))
    rows, failed, errors = [r for d in done for r in d["rows"]], defaultdict(int), defaultdict(int)
    for (m, *_), d in zip(order, done):
        failed[m] += sum(d["failed_runs"].values())
        errors[m] += d["fit_errors"]
    sel = select_all(rows)
    params = {"stage": stage, "methods": list(methods), "configs": {m: configs(m) for m in methods}, "selected": sel,
              "failed_runs": dict(failed), "fit_errors": dict(errors), "inputs_sha256": inputs, "workers": workers,
              "cache": str(cache) if cache else None, "after": str(after) if after else None,
              "m2_not_converged": [[list(pair), c] for (m, pair, _), d in zip(order, done) for c in d.get("not_converged", [])]}
    if set(STAGES[1]) <= set(methods):
        params["stop_ii"] = stop_ii(rows, sel)
    return write_run("p3-tune", rows, params, started, results_root)
