"""P4 phần đánh giá — E1 `evaluate` (metric trên fold test, kiểm định, độ nhạy, F1, RQ3, PFA khớp nhau) và E2 `latency`.

Thiết kế: docs/2026-10-22-p4-design/design.md (quyết định #18) §4.5–§4.6, P4-D3–D19; amendment 2 của Phần B.
  python -I -X utf8 qcd/p4_eval.py evaluate --p3-final results/p3-final/<run> --ablate-final results/p4-ablate-final/<run> --rq3 results/p4-rq3/<run>
  python -I -X utf8 qcd/p4_eval.py latency --p3-final results/p3-final/<run> [--note "..."]
`evaluate` chỉ in đường dẫn run, không in metric nào trước khi ghi xong mọi section (§4.1).
"""
import argparse
import json
import math
import os
import pathlib
import random
import sys
import time
from collections import defaultdict

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from qcd import metrics, p3, p4
from qcd.detect import conformal_threshold, first_alarm, tau_hat, tie_u

P3_METHODS = p3.METHODS
RQ2 = ("M1", "M2", "B0", "B1", "B2", "B3", "B4")  # độ nhạy và PFA khớp nhau (P4-D12, P4-D19)
BASE = ("B0", "B1", "B2", "B3", "B4")
CUSUM = ("M1", "M2", "B2", "B3")  # định vị và F1 (P4-D9)
RQ1 = ("A1", "A2", "A3", "A4")
B1P = "B1'"
G3 = ("OpenHands", "SWE-agent", "Terminus2")
SCOPES = ("all", *p3.AGENTS, "SWE", "TB", "verified")
DS, RQ3_N, RQ3_DRAWS, LATENCY_TOL = (0, 1, 3, 5, 10), (20, 50, 100, 200, 500), 20, 1e-6
RQ3_USED = {"OpenHands": [20, 50, 100], "SWE-agent": [20], "Terminus2": [20], "mini-SWE-agent": [20, 50]}  # P4-D7, theo p2-design-stats
F_ALL = ("detect", "premature", "missed", *(f"detect_within_{d}" for d in DS), "last_step", "last_step_count", "edd_median", "edd_mean", "edd_iqr",
         "remain_median", "remain_mean", "remain_iqr")
FAAP = p3.ROOT / "data" / "raw" / "faap" / "ea0a3af" / "data" / "traj_data_v2_all89tasks.json"
FAAP_AG = {"miniswe": "mini-SWE-agent", "openhands": "OpenHands", "terminus2": "Terminus2"}
FAAP_MO = {"claude": ["Anthropic/Claude-Sonnet-4-20250514-Thinking"], "deepseek-v3.2": ["DeepSeek/DeepSeek-V3.2", "DeepSeek/DeepSeekChat"],
           "gpt5": ["OpenAI/GPT-5"], "kimi": ["Moonshot/Kimi-K2-250905"], "qwen": ["Qwen/Qwen3-Coder-480B-A35B-Instruct"], "devstral": [],
           "gemini": []}  # bảng ánh xạ của docs/2026-10-20-p0-probe/scripts/faap_join.py


# ---------- nạp dữ liệu, tự kiểm ----------

def load_runs(processed=p3.PROCESSED):
    """§3.3: (bảng run mọi dòng, dùng cho ghép FaaP; list run `include` sắp theo traj_id)."""
    import pandas as pd
    df = pd.read_parquet(os.path.join(processed, "runs.parquet"), columns=["traj_id", "agent", "model", "bench", "task_name", "fold", "pop",
                                                                           "tau", "incorrect_steps", "verified", "step_count", "n_steps", "include"])
    runs = [{"traj_id": r.traj_id, "agent": r.agent, "bench": r.bench, "task_name": r.task_name, "fold": int(r.fold), "pop": r.pop,
             "tau": int(r.tau) if r.pop == "F+" else None, "T": int(r.n_steps), "verified": bool(r.verified),
             "G": frozenset(int(x) for x in (r.incorrect_steps if r.incorrect_steps is not None else ()))}
            for r in df[df["include"]].sort_values("traj_id").itertuples(index=False)]
    return df, runs


def extra_versions():
    """CLAUDE.md §3: phiên bản mà p3.write_run không ghi (scipy cho Clopper–Pearson; psutil và ruff cho E2)."""
    import subprocess

    import psutil
    import scipy

    from qcd.textops import RUFF
    return {"scipy": scipy.__version__, "psutil": psutil.__version__,
            "ruff": subprocess.run([RUFF, "--version"], capture_output=True, text=True).stdout.strip()}


def _params(run):
    return json.loads((pathlib.Path(run) / "params.json").read_text(encoding="utf-8"))


def pred_path(run, prm):
    """P4-D15: sha256 của predictions.parquet phải khớp outputs_sha256 của run tạo ra nó."""
    path = pathlib.Path(prm["outputs"]) / "predictions.parquet"
    if p3.sha256(path) != prm["outputs_sha256"]["predictions.parquet"]:
        raise RuntimeError(f"{run}: sha256 của predictions.parquet không khớp params.json (P4-D15)")
    return path


def _table(run):
    """table.csv đọc dạng chuỗi: lý do "" không thành NaN, và float() đọc lại chính xác số đã ghi (P4-D15)."""
    import pandas as pd
    return pd.read_csv(pathlib.Path(run) / "table.csv", dtype=str, keep_default_na=False)


def recorded_thresholds(run):
    t = _table(run)
    return {(r.method, int(r.seed), int(float(r.outer)), r.scaffold, float(r.alpha)): ((float(r.h), float(r.u_h)), int(float(r.n)), r.inf_reason)
            for r in t[t["section"] == "threshold"].itertuples(index=False)}


def fit_params(run, param="pi"):
    """Section `fit` của table.csv → {(phương pháp, outer, seed): giá trị}."""
    t = _table(run)
    t = t[(t["section"] == "fit") & (t["param"] == param)]
    return {(r.method, int(float(r.outer)), int(r.seed)): json.loads(r.value) for r in t.itertuples(index=False)}


def thresholds(preds, runs, methods):
    """Ngưỡng (phương pháp, seed, outer, scaffold, α) → ((h, u_h), n, lý do), như p3.tables; chỉ đọc run S của fold hiệu chỉnh."""
    out = {}
    for (m, s, k), st in preds.items():
        if m in methods:
            cal = [r for r in runs if r["fold"] == (k + 1) % 5 and r["pop"] == "S"]
            for a in p3.AGENTS:
                for alpha in p3.ALPHAS:
                    out[(m, s, k, a, alpha)] = p3.calibrate([r for r in cal if r["agent"] == a], st, s, alpha, k)
    return out


def read_lists(path, column, methods, role=None):
    """Cột list của predictions.parquet (margins; channels là list các list) → {(phương pháp, seed, outer): {traj_id: list}}."""
    import pandas as pd
    filters = [("method", "in", list(methods))] + ([("role", "==", role)] if role else [])
    out = defaultdict(dict)
    for r in pd.read_parquet(path, columns=["method", "seed", "outer", "traj_id", column], filters=filters).itertuples(index=False):
        v = getattr(r, column)
        out[(r.method, int(r.seed), int(r.outer))][r.traj_id] = (None if v is None else [[float(y) for y in x] for x in v] if column == "channels"
                                                                  else [float(x) for x in v])
    return dict(out)


# ---------- báo động (P4-D8) ----------

class Runs:
    """Thuộc tính của run theo đúng thứ tự `runs`, dạng mảng numpy."""

    def __init__(self, runs):
        self.runs = runs
        col = lambda k, d=None: np.array([r[k] if r[k] is not None else d for r in runs])
        self.pop, self.agent, self.bench, self.task = col("pop"), col("agent"), col("bench"), col("task_name")
        self.tau, self.T, self.verified = col("tau", 0).astype(np.int64), col("T").astype(np.int64), col("verified").astype(bool)
        self.s0 = (self.pop == "S") & np.array([not r["G"] for r in runs])
        self.pos = {r["traj_id"]: i for i, r in enumerate(runs)}

    def scope(self, name):
        if name == "all":
            return np.ones(len(self.runs), bool)
        if name in ("SWE", "TB"):
            return self.bench == name
        if name == "verified":
            return self.verified
        return np.isin(self.agent, G3) if name == "G3" else self.agent == name


def outcomes(R, subset, stats_of, thr_of, seed, hat=None):
    """Báo động trên các run `subset` → (a, fail, τ̂) dài bằng R: a = báo động đầu tiên (0 = không), fail = run lỗi, τ̂ = 0 khi không tính.

    thr_of(r) = None: báo động là bước đầu tiên có s_k ≥ 1 (B1′, P4-D4). Run lỗi: S tính là có báo động, F⁺ là bỏ lỡ, F⁰ bị loại (ở caller).
    """
    a, fail, th = (np.zeros(len(R.runs), dtype) for dtype in (np.int64, bool, np.int64))
    for r in subset:
        i, st = R.pos[r["traj_id"]], stats_of(r)
        if st is None:
            fail[i] = True
            continue
        thr = thr_of(r)
        x = next((k for k, s in enumerate(st, 1) if s >= 1), None) if thr is None else first_alarm(st, tie_u(seed, r["traj_id"]), thr)
        a[i] = x or 0
        if x and hat:
            th[i] = hat(r, st, x)
    return a, fail, th


def b3_hat(channels):
    """D7 của P3: τ̂ của B3 tính trên CUSUM của kênh đạt max tại bước báo động; hòa → kênh có chỉ số nhỏ nhất."""
    def hat(r, st, x):
        ch = channels[r["traj_id"]]
        return tau_hat(ch[max(range(len(ch)), key=lambda c: (ch[c][x - 1], -c))], x)
    return hat


# ---------- metric (P4-D9, P4-D10) ----------

def cell(R, mask):
    """Run của (phạm vi, quần thể) và W theo danh sách task sắp theo tên, không phụ thuộc phương pháp hay seed (P4-D10)."""
    ix = np.flatnonzero(mask)
    names = sorted(set(R.task[ix].tolist()))
    pos = {t: i for i, t in enumerate(names)}
    return {"ix": ix, "idx": np.array([pos[t] for t in R.task[ix]], dtype=np.int64), "n": len(names),
            "W": metrics.boot_counts(len(names)) if names else None}


def row(section, method, scope, alpha, metric, point, boot=None, c=None, **extra):
    return {"section": section, "method": method, "scope": scope, "alpha": alpha, "metric": metric, **metrics.summary(point, boot),
            "n_runs": len(c["ix"]) if c else None, "n_tasks": c["n"] if c else None, **extra}


def s_rows(section, m, scope, alpha, O, R, c, names=("pfa_run", "pfa_task", "pfa_s0"), cp=False):
    """Trên S: PFA theo run, theo trọng số task, trên S0; cp: Clopper–Pearson từng seed (section `cp`)."""
    ix, idx, n, W = c["ix"], c["idx"], c["n"], c["W"]
    al = np.stack([((a > 0) | f)[ix] for a, f, _ in O]).astype(float)
    one, s0 = np.ones_like(al), R.s0[ix].astype(float)
    calc = {"pfa_run": lambda: metrics.ratio(al, one, idx, n, W), "pfa_task": lambda: metrics.task_mean(al, one, idx, n, W),
            "pfa_s0": lambda: metrics.ratio(al * s0, one * s0, idx, n, W)}
    rows = [row(section, m, scope, alpha, name, *calc[name](), c=c) for name in names]
    if cp:
        for s, x in enumerate(al):
            lo, hi = metrics.clopper_pearson(int(x.sum()), len(x))
            rows.append({"section": "cp", "method": m, "scope": scope, "alpha": alpha, "metric": "pfa_run", "seed": s,
                         "mean": float(x.mean()), "lo": lo, "hi": hi, "n_runs": len(x)})
    return rows


def f_rows(section, m, scope, alpha, O, R, c, names=F_ALL, loc=False, subset=None, suffix=""):
    """Trên F⁺ (hoặc tập con `subset` của F⁺): kết cục, phát hiện-trong-d, a = T, EDD, T − a; định vị nếu loc."""
    ix, idx, n, W = c["ix"], c["idx"], c["n"], c["W"]
    a, tau, T = np.stack([o[0][ix] for o in O]), R.tau[ix], R.T[ix]
    g = np.ones(len(ix), bool) if subset is None else subset[ix]
    det, pre, mis = (a > 0) & (a >= tau) & g, (a > 0) & (a < tau) & g, (a == 0) & g
    one = np.broadcast_to(g, a.shape).astype(float)
    calc = {"detect": lambda: metrics.ratio(det, one, idx, n, W), "premature": lambda: metrics.ratio(pre, one, idx, n, W),
            "missed": lambda: metrics.ratio(mis, one, idx, n, W), "last_step": lambda: metrics.ratio(det & (a == T), det, idx, n, W),
            "last_step_count": lambda: (np.asarray((det & (a == T)).sum(1), dtype=float), None),  # amendment 2 E3.1: kèm số đếm
            **{f"detect_within_{d}": (lambda d=d: metrics.ratio(det & (a - tau <= d), one, idx, n, W)) for d in DS}}
    for name, v in (("edd", a - tau), ("remain", T - a)):
        calc.update({f"{name}_median": lambda v=v: metrics.quantile(v, det, idx, W, 50),
                     f"{name}_mean": lambda v=v: metrics.ratio(v * det, det, idx, n, W), f"{name}_iqr": lambda v=v: metrics.iqr(v, det, idx, W)})
    rows = [row(section, m, scope, alpha, name + suffix, *calc[name](), c=c) for name in names]
    if loc:
        th = np.stack([o[2][ix] for o in O])
        inG = np.array([[t in R.runs[i]["G"] for i, t in zip(ix, th_s)] for th_s in th])
        rows.append(row(section, m, scope, alpha, "loc_in_G", *metrics.ratio(det & inG, det, idx, n, W), c=c))
        rows += [row(section, m, scope, alpha, f"loc_within_{d}", *metrics.ratio(det & (np.abs(th - tau) <= d), det, idx, n, W), c=c) for d in (0, 1, 3)]
    return rows


def main_section(R, OUT):
    """§5 cho mọi phương pháp × α × phạm vi; EDD ghép cặp; F⁰; Clopper–Pearson."""
    rows, rq1 = [], ("M1", *RQ1, *(v for v in p4.VARIANTS if v not in RQ1))  # M1, A1–A4, A1e, A1t, M1k
    for scope in (*SCOPES, "G3"):
        sm = R.scope(scope)
        cs, cf, c0 = (cell(R, sm & (R.pop == p)) for p in ("S", "F+", "F0"))
        for m in (rq1 if scope == "G3" else (*RQ2, B1P, *rq1[1:])):
            for alpha in p3.ALPHAS:
                O = OUT[(m, alpha)]
                rows += s_rows("metric", m, scope, alpha, O, R, cs, cp=True) if cs["n"] else []
                rows += f_rows("metric", m, scope, alpha, O, R, cf, loc=m in CUSUM) if cf["n"] else []
                if c0["n"]:  # F⁰: run lỗi bị loại khỏi cả tử và mẫu (amendment 1 E2.3)
                    a, ok = np.stack([o[0][c0["ix"]] for o in O]), ~np.stack([o[1][c0["ix"]] for o in O])
                    rows.append(row("metric", m, scope, alpha, "f0_alarm", *metrics.ratio((a > 0) & ok, ok, c0["idx"], c0["n"], c0["W"]), c=c0))
        if scope in ("all", *p3.AGENTS) and cf["n"]:  # EDD ghép cặp: M1 so với từng baseline (amendment 2 E3.3)
            for b in BASE:
                for alpha in p3.ALPHAS:
                    both = [((am > 0) & (am >= R.tau) & (ab > 0) & (ab >= R.tau))[cf["ix"]] for (am, _, _), (ab, _, _) in zip(OUT[("M1", alpha)], OUT[(b, alpha)])]
                    diff = [(am - ab)[cf["ix"]] for (am, _, _), (ab, _, _) in zip(OUT[("M1", alpha)], OUT[(b, alpha)])]
                    rows.append(row("edd_paired", "M1", scope, alpha, "edd_diff_median", *metrics.quantile(np.stack(diff), np.stack(both), cf["idx"],
                                                                                                          cf["W"], 50), c=cf, ref=b))
    return rows


def f1_section(R, OUT):
    """Phụ lục F1 theo README trên run `verified` (P4-D9): F1 = 2/(|G|+1) khi τ̂ ∈ G, ngược lại 0; không báo động hoặc run lỗi: P = ∅."""
    c = cell(R, R.scope("verified"))
    G = [R.runs[i]["G"] for i in c["ix"]]
    rows = []
    for m in CUSUM:
        for alpha in p3.ALPHAS:
            f1 = np.array([[2 / (len(g) + 1) if (not f[i] and a[i] > 0 and th[i] in g) else 0.0 for i, g in zip(c["ix"], G)]
                           for a, f, th in OUT[(m, alpha)]])
            rows.append(row("f1", m, "verified", alpha, "f1", *metrics.ratio(f1, np.ones_like(f1), c["idx"], c["n"], c["W"]), c=c))
    return rows + [row("f1", "", "verified", None, "ceiling_nonempty", [float(np.mean([bool(g) for g in G]))], c=c),
                   row("f1", "", "verified", None, "ceiling_single_step", [float(np.mean([2 / (len(g) + 1) if g else 0.0 for g in G]))], c=c)]


def expected_section(runs, TH):
    """P4-D18: kỳ vọng 1 − r/(n+1) theo scaffold, trọng số = số task test có run S của scaffold ở từng fold."""
    rows = []
    for a in p3.AGENTS:
        w = [len({r["task_name"] for r in runs if r["fold"] == k and r["agent"] == a and r["pop"] == "S"}) for k in range(5)]
        for alpha in p3.ALPHAS:
            e = [metrics.expected_pfa(TH[("M1", 0, k, a, alpha)][1], alpha) for k in range(5)]
            rows.append({"section": "pfa_expected", "method": "", "scope": a, "alpha": alpha, "metric": "pfa_task_expected",
                         "mean": sum(x * y for x, y in zip(w, e)) / sum(w), "n_tasks": sum(w)})
    return rows


def perm_section(R, OUT):
    """P4-D11: bốn họ (RQ2, RQ1 × hai mức α), hoán vị đổi dấu ở mức task, Holm trong họ, Δ kèm CI bootstrap theo task."""
    fp = R.pop == "F+"
    tasks = sorted(set(R.task[fp].tolist()))
    tpos, E, rows = {t: i for i, t in enumerate(tasks)}, metrics.sign_matrix(len(tasks)), []
    f = lambda m, alpha: np.mean([(a > 0) & (a >= R.tau) for a, _, _ in OUT[(m, alpha)]], axis=0)  # f_r: tỷ lệ seed phát hiện được run r
    for fam, refs in (("RQ2", BASE), ("RQ1", RQ1)):
        for alpha in p3.ALPHAS:
            fam_rows = []
            for b in refs:
                scope = "G3" if b == "A1" else "all"
                c = cell(R, fp & R.scope(scope))
                d = (f("M1", alpha) - f(b, alpha))[c["ix"]]
                D = np.zeros(len(tasks))
                np.add.at(D, [tpos[t] for t in R.task[c["ix"]]], d)
                stat, p = metrics.perm_test(D, E)
                fam_rows.append(row("test", "M1", scope, alpha, "delta_detect", *metrics.ratio(d[None], np.ones((1, len(d))), c["idx"], c["n"], c["W"]),
                                    c=c, ref=b, family=f"{fam} alpha={alpha}", stat=stat, p=p))
            for r_, ph in zip(fam_rows, metrics.holm([r_["p"] for r_ in fam_rows])):
                r_["p_holm"] = ph
            rows += fam_rows
    return rows


def calib_section(preds, runs, R):
    """Độ nhạy 1 (hiệu chỉnh trên mọi run S) và 2 (gộp scaffold, mỗi task 1 run), cho M1, M2, B0–B4 (P4-D12)."""
    rows = []
    for sens in ("sens1", "sens2"):
        for m in RQ2:
            for alpha in p3.ALPHAS:
                O = []
                for s in p3.SEEDS:
                    thr = {}
                    for k in range(5):
                        cal, st = [r for r in runs if r["fold"] == (k + 1) % 5 and r["pop"] == "S"], preds[(m, s, k)]
                        pooled = p3.calibrate(cal, st, s, alpha, k)[0] if sens == "sens2" else None  # mục 2: một ngưỡng chung
                        for a in p3.AGENTS:
                            thr[(k, a)] = pooled or conformal_threshold([(p3.max_stat(st[r["traj_id"]]), tie_u(s, r["traj_id"])) for r in cal
                                                                         if r["agent"] == a], alpha)  # mục 1: mọi run S của scaffold
                    O.append(outcomes(R, runs, lambda r, s=s: preds[(m, s, r["fold"])][r["traj_id"]], lambda r, thr=thr: thr[(r["fold"], r["agent"])], s))
                for scope in ("all", *p3.AGENTS):
                    sm = R.scope(scope)
                    rows += s_rows(sens, m, scope, alpha, O, R, cell(R, sm & (R.pop == "S")), names=("pfa_run", "pfa_task"))
                    rows += f_rows(sens, m, scope, alpha, O, R, cell(R, sm & (R.pop == "F+")), names=("detect",))
    return rows


def length_position_section(R, OUT):
    """Độ nhạy 5a (run F⁺ mà B0 không báo), 5b (tam phân vị của T) và 9 (vị trí báo động; τ = 1 riêng), cho M1, M2, B0–B4."""
    rows, fp = [], R.pop == "F+"
    q1, q2 = np.quantile(R.T[fp], [1 / 3, 2 / 3])
    groups = {"T_low": R.T <= q1, "T_mid": (R.T > q1) & (R.T <= q2), "T_high": R.T > q2}
    for scope in ("all", *p3.AGENTS):
        sm = R.scope(scope)
        cs, cf = cell(R, sm & (R.pop == "S")), cell(R, sm & fp)
        for m in RQ2:
            for alpha in p3.ALPHAS:
                O = OUT[(m, alpha)]
                a = np.stack([o[0][cf["ix"]] for o in O])
                det = (a > 0) & (a >= R.tau[cf["ix"]])
                silent = np.stack([(o[0] == 0)[cf["ix"]] for o in OUT[("B0", alpha)]])  # P4-D12 mục 5a: (T, U) ≤ (h, u_h) của B0
                rows.append(row("sens5a", m, scope, alpha, "detect_b0_silent", *metrics.ratio(det & silent, silent, cf["idx"], cf["n"], cf["W"]), c=cf))
                for name, g in groups.items():
                    g = np.broadcast_to(g[cf["ix"]], det.shape)
                    rows.append(row("sens5b", m, scope, alpha, f"detect_{name}", *metrics.ratio(det & g, g, cf["idx"], cf["n"], cf["W"]), c=cf,
                                    q1=float(q1), q2=float(q2)))
                for pop, c in (("S", cs), ("F+", cf)):  # mục 9: a/T của run có báo động (không tính run lỗi: không có vị trí)
                    a_ = np.stack([o[0][c["ix"]] for o in O])
                    b = (10 * a_ + R.T[c["ix"]] - 1) // R.T[c["ix"]]  # ⌈10·a/T⌉: khoảng (0; 0,1], …, (0,9; 1]
                    rows += [row("position", m, scope, alpha, f"{pop}_bin{i}", *metrics.ratio((a_ > 0) & (b == i), a_ > 0, c["idx"], c["n"], c["W"]), c=c)
                             for i in range(1, 11)]
                for name, g in (("_tau1", R.tau == 1), ("_tau_gt1", R.tau > 1)):
                    rows += f_rows("position", m, scope, alpha, O, R, cf, names=("detect", "premature", "missed", "edd_median"), subset=g & fp, suffix=name)
    return rows


def contrast_section(P, p3_final, margins, R):
    """Độ nhạy 6 (M1, M2): trung bình ℓ trên [τ, τ+4] trừ trên [τ−5, τ−1], run F⁺ có τ ≥ 6 và T ≥ τ + 4; không phụ thuộc α."""
    rows, pis = [], fit_params(p3_final)
    keep = (R.pop == "F+") & (R.tau >= 6) & (R.T >= R.tau + 4)
    for m in ("M1", "M2"):
        vals = []
        for s in p3.SEEDS:
            v = np.zeros(len(R.runs))
            for i in np.flatnonzero(keep):
                r = R.runs[i]
                k, tau = r["fold"], r["tau"]
                lp, c = math.log(pis[(m, k, s)] / (1 - pis[(m, k, s)])), P["selected"][m][str(k)]["c"]
                ell = [max(min(x - lp, c), -c) for x in margins[(m, s, k)][r["traj_id"]]]
                v[i] = np.mean(ell[tau - 1:tau + 4]) - np.mean(ell[tau - 6:tau - 1])
            vals.append(v)
        for scope in ("all", *p3.AGENTS):
            c = cell(R, R.scope(scope) & (R.pop == "F+"))
            k_ = np.broadcast_to(keep[c["ix"]], (len(vals), len(c["ix"]))).astype(float)
            rows.append(row("sens6", m, scope, None, "contrast", *metrics.ratio(np.stack([v[c["ix"]] for v in vals]) * k_, k_, c["idx"], c["n"], c["W"]), c=c))
    return rows


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return math.nan  # như pandas.to_numeric(errors="coerce") của P0


def faap_join(df, recs):
    """P4-D13: quy tắc của P0 — phần TB, khóa (task, scaffold, model), đúng 1 ứng viên có step_count = m trên MỌI dòng của bảng run.

    → {traj_id: (t_err, t_commit, t_surface)} (NaN = thiếu).
    """
    by = defaultdict(list)
    for r in df[df["bench"] == "TB"].itertuples(index=False):
        by[(r.task_name, r.agent, r.model)].append(r)
    out = {}
    for a in recs:
        task, sc, mo = a["case_id"].split("__")
        same = [r for x in FAAP_MO[mo] for r in by[(task, FAAP_AG[sc], x)] if int(r.step_count) == a["m"]]
        if len(same) == 1:
            out[same[0].traj_id] = tuple(_num(a.get(k)) for k in ("t_err", "t_commit", "t_surface"))
    return out


def faap_section(df, R, OUT, faap):
    """Độ nhạy 7 (P4-D13): τ′ = t_err; báo trước t_commit; sàn t_surface − t_err. Chỉ ghi số tổng hợp."""
    recs = json.loads(pathlib.Path(faap).read_text(encoding="utf-8"))
    j = faap_join(df, recs)
    te, tc, ts = (np.array([j.get(r["traj_id"], (math.nan,) * 3)[i] for r in R.runs]) for i in range(3))
    failed = np.isin(R.pop, ("F+", "F0"))
    pe = failed & np.isfinite(te) & (te >= 1) & (te <= R.T)
    pc = failed & np.isfinite(tc)
    te_i, tc_i = np.nan_to_num(te).astype(np.int64), np.nan_to_num(tc).astype(np.int64)
    rows = []
    for scope in ("all", "OpenHands", "Terminus2", "mini-SWE-agent"):
        sm = R.scope(scope)
        ce, cc = cell(R, sm & pe), cell(R, sm & pc)
        both = sm & failed & np.isfinite(te) & np.isfinite(ts)
        fl = (ts - te)[both]
        for name, v in (("floor_median", np.median(fl) if len(fl) else math.nan), ("floor_mean", fl.mean() if len(fl) else math.nan),
                        ("floor_iqr", np.subtract(*np.percentile(fl, [75, 25])) if len(fl) else math.nan)):
            rows.append(row("faap", "", scope, None, name, [float(v)], n_runs=int(both.sum())))
        for m in RQ2:
            for alpha in p3.ALPHAS:
                O = OUT[(m, alpha)]
                if ce["n"]:
                    ix, idx, n, W = ce["ix"], ce["idx"], ce["n"], ce["W"]
                    a, t_ = np.stack([o[0][ix] for o in O]), te_i[ix]
                    det, one, f0 = (a > 0) & (a >= t_), np.ones(a.shape), np.broadcast_to(R.pop[ix] == "F0", a.shape)
                    for name, pb in (("detect_terr", metrics.ratio(det, one, idx, n, W)), ("premature_terr", metrics.ratio((a > 0) & (a < t_), one, idx, n, W)),
                                     ("missed_terr", metrics.ratio(a == 0, one, idx, n, W)), ("edd_terr_median", metrics.quantile(a - t_, det, idx, W, 50)),
                                     ("edd_terr_mean", metrics.ratio((a - t_) * det, det, idx, n, W)), ("edd_terr_iqr", metrics.iqr(a - t_, det, idx, W)),
                                     ("detect_terr_f0", metrics.ratio(det & f0, f0, idx, n, W))):
                        rows.append(row("faap", m, scope, alpha, name, *pb, c=ce))
                if cc["n"]:
                    ix, idx, n, W = cc["ix"], cc["idx"], cc["n"], cc["W"]
                    a, t_ = np.stack([o[0][ix] for o in O]), tc_i[ix]
                    before = (a > 0) & (a < t_)
                    for name, pb in (("before_tcommit", metrics.ratio(before, np.ones(a.shape), idx, n, W)),
                                     ("lead_median", metrics.quantile(t_ - a, before, idx, W, 50)),
                                     ("lead_mean", metrics.ratio((t_ - a) * before, before, idx, n, W)), ("lead_iqr", metrics.iqr(t_ - a, before, idx, W))):
                        rows.append(row("faap", m, scope, alpha, name, *pb, c=cc))
    info = {"records": len(recs), "joined": len(j), "joined_include": int(sum(r["traj_id"] in j for r in R.runs)),
            "terr_population": int(pe.sum()), "tcommit_population": int(pc.sum())}
    return rows, info


def rq3_section(pr, runs, R):
    """P4-D7: ngưỡng (a) từ hiệu chỉnh nguồn, (b) từ n task đích (20 lần rút mỗi seed); metric trên run đích của fold test, gộp 5 fold."""
    rows, feasible = [], {}
    for t in p3.AGENTS:
        ro = {k: p4.rq3_roles(k, t) for k in range(5)}
        test = [r for r in runs if r["agent"] == t]
        src = {k: p4.allowed([r for r in runs if r["agent"] != t and r["fold"] in ro[k]["cal"] and r["pop"] == "S"], ro[k]["cal"], ro[k]["src"],
                             ("S",), "src_cal") for k in range(5)}
        tgt = {k: p4.allowed([r for r in runs if r["agent"] == t and r["fold"] in ro[k]["cal"] and r["pop"] == "S"], ro[k]["cal"], (t,), ("S",),
                             "tgt_cal") for k in range(5)}
        tasks = {k: sorted({r["task_name"] for r in tgt[k]}) for k in range(5)}
        low = min(len(x) for x in tasks.values())
        feasible[t] = {"used": [n for n in RQ3_N if n <= low], "skipped": [n for n in RQ3_N if n > low], "min_tasks": low}
        rows += [{"section": "rq3_n", "scope": t, "metric": "used" if n <= low else "skipped", "mean": n, "n_tasks": low} for n in RQ3_N]
        cs, cf = cell(R, (R.agent == t) & (R.pop == "S")), cell(R, (R.agent == t) & (R.pop == "F+"))
        stats_of = lambda s: (lambda r: pr[(t, s, r["fold"], "test")][r["traj_id"]])
        for alpha in p3.ALPHAS:
            O = []
            for s in p3.SEEDS:
                thr = {k: p3.calibrate(src[k], pr[(t, s, k, "src_cal")], s, alpha, k)[0] for k in range(5)}
                rows += [{"section": "threshold_rq3", "method": "a", "scope": t, "alpha": alpha, "seed": s, "outer": k, "h": h, "u_h": u}
                         for k, (h, u) in thr.items()]
                O.append(outcomes(R, test, stats_of(s), lambda r, thr=thr: thr[r["fold"]], s))
            rows += s_rows("rq3a", "M1", t, alpha, O, R, cs, names=("pfa_task",)) + f_rows("rq3a", "M1", t, alpha, O, R, cf, names=("detect",))
            for n in feasible[t]["used"]:
                vals = defaultdict(list)
                for s in p3.SEEDS:
                    for j in range(RQ3_DRAWS):
                        thr = {}
                        for k in range(5):
                            pick = set(random.Random(f"rq3:{t}:{k}:{n}:{s}:{j}").sample(tasks[k], n))
                            thr[k] = p3.calibrate([r for r in tgt[k] if r["task_name"] in pick], pr[(t, s, k, "tgt_cal")], s, alpha, k)[0]
                            rows.append({"section": "threshold_rq3", "method": f"b n={n} draw={j}", "scope": t, "alpha": alpha, "seed": s, "outer": k,
                                         "h": thr[k][0], "u_h": thr[k][1]})
                        o = [outcomes(R, test, stats_of(s), lambda r, thr=thr: thr[r["fold"]], s)]
                        vals["pfa_task"].append(s_rows("x", "", t, alpha, o, R, cs, names=("pfa_task",))[0]["s0"])
                        vals["detect"].append(f_rows("x", "", t, alpha, o, R, cf, names=("detect",))[0]["s0"])
                rows += [{"section": "rq3b", "method": "M1", "scope": t, "alpha": alpha, "metric": name, "n": n, "mean": float(np.mean(v)),
                          "sd": float(np.std(v, ddof=1)), "n_draws": len(v), "n_runs": len(cs["ix"]) if name == "pfa_task" else len(cf["ix"])}
                         for name, v in vals.items()]
    if RQ3_USED is not None and {t: v["used"] for t, v in feasible.items()} != RQ3_USED:
        raise RuntimeError(f"n khả thi của RQ3 lệch thiết kế (P4-D7): {feasible}")
    return rows, feasible


def oracle_section(preds, runs, R):
    """P4-D19 (chỉ mô tả): ngưỡng oracle trên run S của chính fold test để PFA theo trọng số task ≤ β; tỷ lệ phát hiện ở ngưỡng đó."""
    rows = []
    for m in RQ2:
        for beta in p3.ALPHAS:
            O = []
            for s in p3.SEEDS:
                thr = {}
                for k in range(5):
                    st = preds[(m, s, k)]
                    for a in p3.AGENTS:
                        S = [r for r in runs if r["fold"] == k and r["agent"] == a and r["pop"] == "S"]
                        thr[(k, a)], pfa = metrics.oracle_threshold([(p3.max_stat(st[r["traj_id"]]), tie_u(s, r["traj_id"])) for r in S],
                                                                    [r["task_name"] for r in S], [st[r["traj_id"]] is None for r in S], beta)
                        rows.append({"section": "threshold_oracle", "method": m, "scope": a, "alpha": beta, "seed": s, "outer": k,
                                     "h": thr[(k, a)][0], "u_h": thr[(k, a)][1], "mean": pfa, "n_runs": len(S)})
                O.append(outcomes(R, [r for r in runs if r["pop"] in ("S", "F+")], lambda r, s=s: preds[(m, s, r["fold"])][r["traj_id"]],
                                  lambda r, thr=thr: thr[(r["fold"], r["agent"])], s))
            for scope in ("all", *p3.AGENTS):
                sm = R.scope(scope)
                for r_ in (s_rows("oracle", m, scope, beta, O, R, cell(R, sm & (R.pop == "S")), names=("pfa_task",)) +
                           f_rows("oracle", m, scope, beta, O, R, cell(R, sm & (R.pop == "F+")), names=("detect",))):
                    r_.update(lo=None, hi=None, boot_dropped=None)  # không CI: ngưỡng phải đặt lại ở mỗi lần rút
                    rows.append(r_)
    return rows


def evaluate(p3_final, ablate_final, rq3_run, processed=p3.PROCESSED, faap=FAAP, results_root=p3.ROOT / "results"):
    """E1 (§4.5): một run ghi mọi section của P4-D17; không in metric nào."""
    started, start = p3._now(), p3._git_state()
    df, runs = load_runs(processed)
    R = Runs(runs)
    P, A, Q = _params(p3_final), _params(ablate_final), _params(rq3_run)
    if set(P["methods"]) != set(P3_METHODS) or set(A["variants"]) != set(p4.VARIANTS):
        raise SystemExit("run đầu vào thiếu phương pháp hoặc biến thể (P4-D15)")
    paths = {"p3": pred_path(p3_final, P), "ablate": pred_path(ablate_final, A), "rq3": pred_path(rq3_run, Q)}
    preds = {**p3.read_preds(paths["p3"]), **p3.read_preds(paths["ablate"])}

    rows, check, TH = [], {}, {}  # 1–2. tự kiểm ngưỡng của P3 và T2 (P4-D15)
    for run, methods in ((p3_final, P["methods"]), (ablate_final, A["variants"])):
        got, want = thresholds(preds, runs, methods), recorded_thresholds(run)
        bad = sum(got.get(key) != v for key, v in want.items()) + len(set(got) ^ set(want))
        check[str(run)] = {"cells": len(want), "mismatch": bad}
        rows.append({"section": "selfcheck", "method": ",".join(methods), "metric": "threshold_mismatch", "mean": bad, "n_runs": len(want)})
        if bad:
            raise RuntimeError(f"tự kiểm P4-D15: {bad}/{len(want)} ô ngưỡng của {run} không tái lập được")
        TH.update(got)

    pis, margins = fit_params(p3_final), read_lists(paths["p3"], "margins", ("M1", "M2"))  # 3. A4 (P4-D3)
    for (m, s, k), d in margins.items():
        if m == "M1":
            lp = math.log(pis[("M1", k, s)] / (1 - pis[("M1", k, s)]))
            preds[("A4", s, k)] = {t: None if preds[("M1", s, k)][t] is None else [x - lp for x in v] for t, v in d.items()}
    a4 = thresholds(preds, runs, ("A4",))
    TH.update(a4)
    rows += [{"section": "threshold_a4", "method": "A4", "seed": s, "outer": k, "scope": a, "alpha": al, "h": h, "u_h": u, "n_runs": nn, "metric": why}
             for (_, s, k, a, al), ((h, u), nn, why) in sorted(a4.items())]

    channels = read_lists(paths["p3"], "channels", ("B3",), role="test")  # 4. báo động trên fold test (P4-D8)
    OUT = {}
    for m in (*P3_METHODS, *p4.VARIANTS, "A4"):
        for alpha in p3.ALPHAS:
            OUT[(m, alpha)] = []
            for s in p3.SEEDS:
                hat = (b3_hat({t: v for k in range(5) for t, v in channels[("B3", s, k)].items()}) if m == "B3" else
                       (lambda r, st, x: tau_hat(st, x)) if m in CUSUM else None)
                OUT[(m, alpha)].append(outcomes(R, runs, lambda r, s=s: preds[(m, s, r["fold"])][r["traj_id"]],
                                                lambda r, s=s, alpha=alpha: TH[(m, s, r["fold"], r["agent"], alpha)][0], s, hat))
    b1p = outcomes(R, runs, lambda r: preds[("B1", 0, r["fold"])][r["traj_id"]], lambda r: None, 0)  # P4-D4: không ngưỡng, không U
    OUT.update({(B1P, alpha): [b1p] * len(p3.SEEDS) for alpha in p3.ALPHAS})
    failed = {f"{m} {pop}": int(sum(o[1][R.pop == pop].sum() for o in OUT[(m, 0.1)])) for m in (*P3_METHODS, *p4.VARIANTS, "A4") for pop in ("S", "F+", "F0")}

    rows += main_section(R, OUT) + f1_section(R, OUT) + expected_section(runs, TH) + perm_section(R, OUT)  # 5–6.
    rows += calib_section(preds, runs, R) + length_position_section(R, OUT) + contrast_section(P, p3_final, margins, R)  # 7.
    faap_rows, faap_info = faap_section(df, R, OUT, faap)
    rq3_rows, feasible = rq3_section(p4.read_rq3(paths["rq3"]), runs, R)  # 8.
    rows += faap_rows + rq3_rows + oracle_section(preds, runs, R)

    fp = R.pop == "F+"  # 9. cờ A20 (P4-D14)
    a20 = float(np.mean([((a > 0) & (a < R.tau) & fp).sum() / max(1, ((a > 0) & fp).sum()) for a, _, _ in OUT[("M1", 0.1)]]))
    flags = [f"{r['method']} {r['scope']} alpha={r['alpha']}" for r in rows if r["section"] == "metric" and r["metric"] == "pfa_task"
             and r["scope"] in p3.AGENTS and r["lo"] is not None and r["lo"] > r["alpha"]]
    params = {"inputs": {"p3_final": str(p3_final), "ablate_final": str(ablate_final), "rq3": str(rq3_run)},
              "inputs_sha256": {"runs.parquet": p3.sha256(os.path.join(processed, "runs.parquet")), "faap": p3.sha256(faap),
                                **{k: p3.sha256(v) for k, v in paths.items()}},
              "input_commits": {k: {"commit": prm["code_commit"], "code_dirty": prm["code_dirty"],
                                    "diff_stat_to_head": p3._git("diff", "--stat", prm["code_commit"], "HEAD", "--", "qcd")}
                                for k, prm in (("p3_final", P), ("ablate_final", A), ("rq3", Q))},
              "selfcheck": check, "failed_runs": failed, "rq3_feasible_n": feasible, "pfa_flags": flags, "a20_ratio": a20, "a20_flag": a20 > 0.5,
              "faap": faap_info, "h_inf": {m: sum(1 for key, v in TH.items() if key[0] == m and v[0][0] == math.inf) for m in (*P3_METHODS, *p4.VARIANTS, "A4")},
              "h_zero": {m: sum(1 for key, v in TH.items() if key[0] == m and v[0][0] == 0) for m in (*P3_METHODS, *p4.VARIANTS, "A4")},
              "reps": metrics.REPS, "perms": metrics.PERMS, "versions_extra": extra_versions()}
    return p3.write_run("p4-eval", rows, params, started, results_root, start=start)


def warnings(run):
    """P4-D14: cảnh báo in ra sau khi E1 đã ghi xong run; không kèm số (§4.1)."""
    return ["CẢNH BÁO A20: báo trước τ chiếm quá nửa số báo động của M1 trên run F⁺; xem a20_flag trong params.json"] if _params(run)["a20_flag"] else []


# ---------- E2: độ trễ (P4-D16) ----------

def replay(task, agent, steps, model, logit_pi, delta, c):
    """Phát lại một run qua đường suy luận của plugin → [(W_k, giây tính feature, giây chấm điểm)] theo step."""
    from qcd import gbdt
    from qcd.features import CONTENT_DERIVED, FEATURES, Tracker
    tr, w, out = Tracker(task), 0.0, []
    for step in steps:
        t0 = time.perf_counter()
        f = tr.update(step)
        if agent == "mini-SWE-agent":  # như features.main: để trống feature suy từ nội dung sửa SAU update (#11, #13)
            f.update(dict.fromkeys(CONTENT_DERIVED))
        t1 = time.perf_counter()
        w = max(0.0, w + max(min(gbdt.margin(model, [f[k] for k in FEATURES]) - logit_pi, c), -c) - delta)  # như llr_stats + detect.cusum
        out.append((w, t1 - t0, time.perf_counter() - t1))
    return out


def latency(p3_final, processed=p3.PROCESSED, results_root=p3.ROOT / "results", note=""):
    """E2 (§4.6): mọi run `include` một lần, M1 seed 0 của outer fold chứa run; tự kiểm W_k với predictions.parquet ≤ 1e-6."""
    import pandas as pd
    import psutil
    from qcd import gbdt, textops
    from qcd.features import steps_from_frame
    started, start = p3._now(), p3._git_state()
    P = _params(p3_final)
    path, out_dir, pis, models = pred_path(p3_final, P), pathlib.Path(P["outputs"]), fit_params(p3_final), {}
    for k in range(5):
        f = out_dir / f"m1_outer{k}_seed0.json"
        if p3.sha256(f) != P["outputs_sha256"][f.name]:
            raise RuntimeError(f"{f}: sha256 không khớp params.json")
        cfg = P["selected"]["M1"][str(k)]
        models[k] = (gbdt.load(f), math.log(pis[("M1", k, 0)] / (1 - pis[("M1", k, 0)])), cfg["delta"], cfg["c"])
    ref = {r.traj_id: r.stats for r in pd.read_parquet(path, columns=["traj_id", "stats"], filters=[("method", "==", "M1"), ("seed", "==", 0),
                                                                                                    ("role", "==", "test")]).itertuples(index=False)}
    info = pd.read_parquet(os.path.join(processed, "runs.parquet"), columns=["traj_id", "agent", "task", "fold", "include"])
    info = info[info["include"]].set_index("traj_id")
    steps = pd.read_parquet(os.path.join(processed, "steps.parquet"), filters=[("traj_id", "in", list(info.index))]).sort_values(["traj_id", "k"])
    none, orig = [0], textops.ruff_findings

    def counted(code):  # đếm số lần ruff trả None (timeout hoặc lỗi): nguyên nhân cần kiểm đầu tiên nếu tự kiểm lệch
        res = orig(code)
        none[0] += res is None
        return res

    textops.ruff_findings, times, worst = counted, [], 0.0
    try:
        cpu0 = psutil.cpu_percent(interval=1)
        for tid, g in steps.groupby("traj_id", sort=False):
            r = info.loc[tid]
            res = replay(r.task or "", r.agent, steps_from_frame(g), *models[int(r.fold)])
            worst = max(worst, abs(len(res) - len(ref[tid])), *(abs(w - x) for (w, _, _), x in zip(res, ref[tid])))
            times += [(r.agent, tf, ts) for _, tf, ts in res]
        cpu1 = psutil.cpu_percent(interval=1)
    finally:
        textops.ruff_findings = orig
    if not worst <= LATENCY_TOL:
        raise RuntimeError(f"tự kiểm P4-D16: thống kê phát lại lệch {worst:.2e} > {LATENCY_TOL}; ruff trả None {none[0]} lần")
    tm = pd.DataFrame(times, columns=["agent", "feature", "score"]).assign(total=lambda d: d.feature + d.score)
    rows = [{"section": "time_ms", "scope": scope, "metric": f"{part}_p{q}", "value": float(x[part].quantile(q / 100)) * 1000, "n_steps": len(x)}
            for scope, x in [("all", tm)] + list(tm.groupby("agent")) for part in ("total", "feature", "score") for q in (50, 95, 99)]
    params = {"p3_final": str(p3_final), "inputs_sha256": {"predictions.parquet": P["outputs_sha256"]["predictions.parquet"],
              **{n: P["outputs_sha256"][n] for n in (f"m1_outer{k}_seed0.json" for k in range(5))}, **p3.input_hashes(processed)},
              "max_abs_diff": worst, "ruff_none": none[0], "cpu_percent_start": cpu0, "cpu_percent_end": cpu1, "note": note,
              "runs": len(info), "steps": len(tm), "versions_extra": extra_versions()}
    return p3.write_run("p4-latency", rows, params, started, results_root, start=start)


def main(argv=None):
    ap = argparse.ArgumentParser(description="P4 phần đánh giá (design P4 §4.5–§4.6).")
    ap.add_argument("cmd", choices=("evaluate", "latency"))
    ap.add_argument("--p3-final", required=True)
    ap.add_argument("--ablate-final")
    ap.add_argument("--rq3")
    ap.add_argument("--note", default="")
    ap.add_argument("--processed", default=str(p3.PROCESSED))
    a = ap.parse_args(argv)
    if a.cmd == "evaluate" and not (a.ablate_final and a.rq3):
        ap.error("evaluate cần --ablate-final và --rq3")
    if p3._git_state()[1]:
        raise SystemExit("qcd/ có thay đổi chưa commit: commit trước rồi mới chạy (CLAUDE.md §12)")
    if a.cmd == "evaluate":
        res = evaluate(a.p3_final, a.ablate_final, a.rq3, a.processed)
        print(res)
        for w in warnings(res):
            print(w)
    else:
        print(latency(a.p3_final, a.processed, note=a.note))


if __name__ == "__main__":
    main()
