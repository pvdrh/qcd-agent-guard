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
F_ALL = ("detect", "premature", "missed", *(f"detect_within_{d}" for d in DS), "last_step", "edd_median", "edd_mean", "edd_iqr",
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
