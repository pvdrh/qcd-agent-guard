"""Amendment 3 của Phần B — biến thể M1-out (X5) và các phân tích khám phá X1–X5 sau khi mở fold test.

Thiết kế: docs/2026-10-26-amendment-3/design.md (quyết định #24); định nghĩa: preregistration-part-b-amendment-3.md (F1–F6).
  python -I -X utf8 qcd/amend3.py tune
  python -I -X utf8 qcd/amend3.py final --tune results/p4-amend3-tune/<run>
  python -I -X utf8 qcd/amend3.py eval --p3-final results/p3-final/<run> --final results/p4-amend3-final/<run> [--e1 results/p4-eval/<run>]
`eval` chỉ in đường dẫn run, không in metric nào.
"""
import argparse
import json
import math
import os
import pathlib
import sys
import time
from collections import defaultdict

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from qcd import metrics, p3, p4, p4_eval
from qcd.detect import INF, first_alarm, insample_threshold, outer_roles, tie_u

OUT_ID = "M1out"
POPS = ("S", "F+", "F0")


def outcome_runs(runs):
    """F6.1–F6.2: bản sao run với y = 1 ở mọi step của run thất bại (F⁺, F⁰), 0 ở run S; tau = None. Run gốc không đổi."""
    return [{**r, "tau": None, "y": np.full(len(r["X"]), float(r["pop"] != "S"))} for r in runs]


def objective_out(val, stats, outer, agent=None):
    """F6.3: tỷ lệ run thất bại (F⁺ ∪ F⁰) có báo động, ngưỡng trong mẫu theo scaffold trên mọi run S; không đọc tau.

    Run lỗi (F1.5): S → M = +∞; F⁺ lỗi → không báo động; F⁰ lỗi → bị loại. Run của fold test hoặc hiệu chỉnh → ValueError (D13).
    """
    if any(r["fold"] in (outer, (outer + 1) % 5) for r in val):
        raise ValueError("hàm mục tiêu tune nhận run của fold test hoặc fold hiệu chỉnh (D13)")
    pairs = defaultdict(list)
    for r in val:
        if r["pop"] == "S":
            pairs[r["agent"]].append((p3.max_stat(stats[r["traj_id"]]), tie_u(0, r["traj_id"])))
    thr = {a: insample_threshold(p) for a, p in pairs.items()}
    bad = [r for r in val if r["pop"] != "S" and not (r["pop"] == "F0" and stats[r["traj_id"]] is None)]
    if not bad:
        return None
    hit = lambda r: (stats[r["traj_id"]] is not None
                     and first_alarm(stats[r["traj_id"]], tie_u(0, r["traj_id"]), thr.get(r["agent"], (INF, 1.0))) is not None)
    return sum(map(hit, bad)) / len(bad)


def ties(rows):
    """U3: số cấu hình có mục tiêu trung bình (làm tròn 9 chữ số như D1) bằng giá trị lớn nhất, theo outer."""
    acc = defaultdict(lambda: defaultdict(list))
    for r in rows:
        if r["objective"] is not None:
            acc[r["outer"]][r["config_id"]].append(r["objective"])
    out = {}
    for k, sc in sorted(acc.items()):
        means = [round(sum(v) / len(v), 9) for v in sc.values()]
        out[str(k)] = means.count(max(means))
    return out


def tune(runs, inputs, workdir, results_root=p3.ROOT / "results"):
    """T1 (design §2.2): M1-out × cặp fold train qua p3.tune_block("M1", …, pops=POPS, obj=objective_out); chọn cấu hình theo outer."""
    started, start = p3._now(), p3._git_state()
    cache, rows, failed, t0, orun = p4._cache(workdir, inputs, start), [], defaultdict(int), time.perf_counter(), outcome_runs(runs)
    for pair, ks in sorted(p3.splits().items()):
        f = cache / f"{OUT_ID}-{pair[0]}{pair[1]}.json" if cache else None
        out = p4._cached(f, lambda: p3.tune_block("M1", orun, pair, ks, pops=POPS, obj=objective_out))
        rows += [{**r, "method": OUT_ID} for r in out["rows"]]
        for pop, n in out["failed_runs"].items():
            failed[pop] += n
    params = {"method": OUT_ID, "pops": list(POPS), "configs": p3.configs("M1"), "selected": p3.select_all(rows), "ties": ties(rows),
              "failed_runs": dict(failed), "seconds": round(time.perf_counter() - t0, 1), "inputs_sha256": inputs,
              "cache": str(cache) if cache else None}
    return p3.write_run("p4-amend3-tune", rows, params, started, results_root, start=start)


def final(tune_run, runs, inputs, workdir, results_root=p3.ROOT / "results"):
    """T2 (design §2.2): train lại M1-out × outer × 5 seed trên S ∪ F⁺ ∪ F⁰; ngưỡng và điểm dừng (i) như P3 (F6.4)."""
    import pandas as pd
    started, start = p3._now(), p3._git_state()
    head = json.loads((pathlib.Path(tune_run) / "params.json").read_text(encoding="utf-8"))
    if head.get("method") != OUT_ID or "ties" not in head:  # kiểm loại run trước khi so đầu vào, để lỗi nói đúng nguyên nhân
        raise SystemExit(f"{tune_run}: không phải run tune của amendment 3")
    prev = p3._prev(tune_run, inputs)
    sha = {f"{tune_run}/{n}": p3.sha256(pathlib.Path(tune_run) / n) for n in ("params.json", "table.csv")}
    out_dir, cfgs, orun = p3._new_dir(workdir, "amend3-final-{}"), p3.configs("M1"), outcome_runs(runs)
    preds, prows, rows, failed = {}, [], [], defaultdict(int)
    for k in range(5):
        roles = outer_roles(k)
        cal, test = p3.pick(orun, (roles["cal"],), ("S",)), p3.pick(orun, (k,), POPS)
        res = p3.method_stats("M1", [cfgs[prev["selected"][OUT_ID][str(k)]]], p3.pick(orun, roles["train"], POPS), cal + test, p3.SEEDS)
        for s in p3.SEEDS:
            out = res[(0, s)]
            for role, rs in (("cal S", cal), *((f"test {p}", [r for r in test if r["pop"] == p]) for p in POPS)):
                failed[role] += p3.tripwire(OUT_ID, role, {r["traj_id"]: out["stats"][r["traj_id"]] for r in rs})
            preds[(OUT_ID, s, k)] = out["stats"]
            for role, rs in (("cal", cal), ("test", test)):
                for r in rs:
                    st = out["stats"][r["traj_id"]]
                    prows.append({"method": OUT_ID, "seed": s, "outer": k, "role": role, "traj_id": r["traj_id"], "failed": st is None,
                                  "stats": None if st is None else [float(x) for x in st],
                                  "margins": [float(x) for x in out["margins"][r["traj_id"]]]})
            rows += [{"section": "fit", "method": OUT_ID, "outer": k, "seed": s, "param": p, "value": json.dumps(x, default=str)}
                     for p, x in out["fit"].items()]
    tab = p3.tables(preds, runs)
    pred_path = out_dir / "predictions.parquet"
    pd.DataFrame(prows).to_parquet(pred_path, index=False)
    if p3.tables(p3.read_preds(pred_path), runs) != tab:
        raise RuntimeError("tự kiểm D15: tính lại từ predictions.parquet không khớp kết quả trong bộ nhớ")
    th = [r for r in tab if r["section"] == "threshold"]
    trigger = [r for r in tab if r["section"] == "stop_i" and r["seed"] == 0 and r["status"] == "trigger"]
    params = {"tune_run": str(tune_run), "method": OUT_ID, "methods": [OUT_ID],
              "selected": {OUT_ID: {str(k): cfgs[prev["selected"][OUT_ID][str(k)]] for k in range(5)}},
              "inputs_sha256": {**inputs, **sha}, "outputs": str(out_dir), "outputs_sha256": {"predictions.parquet": p3.sha256(pred_path)},
              "failed_runs": dict(failed), "h_inf": {w: sum(r["inf_reason"] == w for r in th) for w in ("few", "failed")},
              "h_zero": sum(r["h"] == 0 for r in th),
              "stop_i_trigger": [f"{r['method']} {r['scaffold']} alpha={r['alpha']}" for r in trigger]}
    return p3.write_run("p4-amend3-final", tab + rows, params, started, results_root, start=start)


# ---------- X1–X5 (amendment 3 F2–F6) ----------

X_METHODS = ("M1", "M2", "B0", "B1", "B2", "B3", "B4", OUT_ID)
ELL = ("M1", "M2", OUT_ID)  # phương pháp có ℓ_k (F4.1)
D_SHIFT = (-3, -2, -1, 0, 1, 2, 3)  # F5.2
X2_SCOPES = ("all", "OpenHands", "Terminus2", "mini-SWE-agent")  # F3.5: SWE-agent không có nhóm (scaffold, task) hợp lệ
TIERS = ("low", "mid", "high")


def _alarm(R, O):
    """F1.5, seed × run: báo động khi a > 0; run S lỗi tính là có báo động, run F⁺ hay F⁰ lỗi thì không."""
    return np.stack([(a > 0) | (f & (R.pop == "S")) for a, f, _ in O])


def x1_section(R, OUT, q1, q2, methods):
    """F2: mỗi tầng (a) PFA theo run trên S, (b) tỷ lệ F⁺ có báo động, (c) Δ = (b) − (a) trên danh sách task chung S ∪ F⁺; (d) phát hiện như 5b."""
    rows, fp = [], R.pop == "F+"
    tiers = dict(zip(TIERS, (R.T <= q1, (R.T > q1) & (R.T <= q2), R.T > q2)))
    for scope in ("all", *p3.AGENTS):
        sm = R.scope(scope)
        cf = p4_eval.cell(R, sm & fp)
        for t, g in tiers.items():
            c = p4_eval.cell(R, sm & g & ((R.pop == "S") | fp))
            for pop in ("S", "F+", "F0"):
                mk = sm & g & (R.pop == pop)
                if mk.any():
                    rows.append({"section": "x1", "method": "", "scope": scope, "metric": "median_T", "pop": pop, "tier": t,
                                 "mean": float(np.median(R.T[mk])), "n_runs": int(mk.sum())})
            if not c["n"]:
                continue
            isS, isF = (R.pop[c["ix"]] == "S").astype(float), fp[c["ix"]].astype(float)
            tk = R.task[c["ix"]]
            ex = dict(c=c, n_S=int(isS.sum()), n_F=int(isF.sum()), n_tasks_S=len(set(tk[isS.astype(bool)])),
                      n_tasks_F=len(set(tk[isF.astype(bool)])), q1=float(q1), q2=float(q2))
            for m in methods:
                for alpha in p3.ALPHAS:
                    O = OUT[(m, alpha)]
                    al = _alarm(R, O)[:, c["ix"]].astype(float)
                    (ps, bs), (pf, bf) = (metrics.ratio(al * w, np.broadcast_to(w, al.shape), c["idx"], c["n"], c["W"]) for w in (isS, isF))
                    rows += [p4_eval.row("x1", m, scope, alpha, f"pfa_run_T_{t}", ps, bs, **ex),
                             p4_eval.row("x1", m, scope, alpha, f"f_alarm_T_{t}", pf, bf, **ex),
                             p4_eval.row("x1", m, scope, alpha, f"delta_T_{t}", pf - ps, bf - bs, **ex)]
                    if not cf["n"]:  # phạm vi không có run F⁺: không có hàng phát hiện
                        continue
                    a = np.stack([o[0][cf["ix"]] for o in O])
                    det, gg = (a > 0) & (a >= R.tau[cf["ix"]]), np.broadcast_to(g[cf["ix"]], a.shape)
                    rows.append(p4_eval.row("x1", m, scope, alpha, f"detect_T_{t}", *metrics.ratio(det & gg, gg, cf["idx"], cf["n"], cf["W"]),
                                            c=cf, q1=float(q1), q2=float(q2)))
    return rows


def run_scores(R, preds, m, s):
    """F3.1: M_r = max thống kê theo step của run (dự đoán của outer chứa run); run S lỗi → +∞, run F⁺ hay F⁰ lỗi → −∞."""
    out = np.empty(len(R.runs))
    for i, r in enumerate(R.runs):
        st = preds[(m, s, r["fold"])][r["traj_id"]]
        out[i] = (math.inf if r["pop"] == "S" else -math.inf) if st is None else max(st)
    return out


def x2_parts(M, T, tix, cells, Wb):
    """F3 trên một seed → {wn, wd, cn, cd, sn, sd}: tử và mẫu (theo hàng của Wb) của cặp cùng task (trọng số w_t),
    khác task (trọng số w_t(i)·w_t(j)) và cùng task có T_F⁺ < T_S (trọng số w_t).

    M, T, tix: theo run (tix: chỉ số task trong danh sách rút); cells: [(chỉ số run F⁺, chỉ số run S)] của từng ô (scaffold, fold);
    Wb: lần rút × task (hàng đơn vị cho ước lượng điểm).
    """
    acc = {k: np.zeros(len(Wb)) for k in ("wn", "wd", "cn", "cd", "sn", "sd")}
    for F, S in cells:
        if not len(F) or not len(S):
            continue
        C = (M[F][:, None] > M[S][None, :]) + 0.5 * (M[F][:, None] == M[S][None, :])
        same = (tix[F][:, None] == tix[S][None, :]).astype(float)
        short = same * (T[F][:, None] < T[S][None, :])
        wF, wS = Wb[:, tix[F]], Wb[:, tix[S]]
        acc["wn"] += (wF @ (C * same)).sum(1)
        acc["wd"] += (wF @ same).sum(1)
        acc["sn"] += (wF @ (C * short)).sum(1)
        acc["sd"] += (wF @ short).sum(1)
        acc["cn"] += ((wF @ (C * (1 - same))) * wS).sum(1)
        acc["cd"] += ((wF @ (1 - same)) * wS).sum(1)
    return acc


def x2_values(p):
    """F3.3–F3.4: A_trong, A_ngoài, A_gộp = w·A_trong + (1 − w)·A_ngoài, w, A_ngắn; mẫu số 0 → NaN."""
    with np.errstate(invalid="ignore", divide="ignore"):
        return {"auc_within": p["wn"] / p["wd"], "auc_cross": p["cn"] / p["cd"], "auc_pooled": (p["wn"] + p["cn"]) / (p["wd"] + p["cd"]),
                "w_within": p["wd"] / (p["wd"] + p["cd"]), "auc_short": p["sn"] / p["sd"]}


def x2_section(R, preds, methods):
    """F3: AUROC trong nhóm (scaffold, task) và ngoài nhóm, theo ô (scaffold, fold); CI bootstrap theo task (F3.7)."""
    rows, fold = [], np.array([r["fold"] for r in R.runs])
    M = {(m, s): run_scores(R, preds, m, s) for m in methods for s in p3.SEEDS}
    for scope in X2_SCOPES:
        sm = R.scope(scope)
        c = p4_eval.cell(R, sm & np.isin(R.pop, ("S", "F+")))
        tix = np.full(len(R.runs), -1)
        tix[c["ix"]] = c["idx"]
        cells = [tuple(np.flatnonzero(sm & (R.agent == a) & (fold == k) & (R.pop == p)) for p in ("F+", "S")) for a in p3.AGENTS for k in range(5)]
        unit = np.ones((1, c["n"]))
        n = x2_parts(np.zeros(len(R.runs)), R.T, tix, cells, unit)
        counts = {"n_pairs_within": int(n["wd"][0]), "n_pairs_cross": int(n["cd"][0]), "n_pairs_short": int(n["sd"][0])}
        for m in methods:
            pts = [x2_values(x2_parts(M[(m, s)], R.T, tix, cells, unit)) for s in p3.SEEDS]
            boots = [x2_values(x2_parts(M[(m, s)], R.T, tix, cells, c["W"])) for s in p3.SEEDS]
            rows += [p4_eval.row("x2", m, scope, None, k, np.array([p[k][0] for p in pts]), np.stack([b[k] for b in boots], 1), c=c, **counts)
                     for k in pts[0]]
    return rows


def h(e, t):
    """Hiệu của độ nhạy 6 tại t (1-based): trung bình ℓ trên [t, t+4] trừ trên [t−5, t−1]."""
    return float(np.mean(e[t - 1:t + 4]) - np.mean(e[t - 6:t - 1]))


def fake_tau(T, rho):
    """F4.3: τ̃ = max(6, ⌊ρ·T + ½⌋)."""
    return np.maximum(6, np.floor(rho * np.asarray(T) + 0.5)).astype(np.int64)


def ell_fn(selected, pis, margins):
    """F4.1: ℓ_k = clip(margin − logit π, ±c), c của cấu hình đã chọn ở outer, π của đúng lần fit (outer, seed); như contrast_section của E1."""
    def ell(m, s, r):
        k = r["fold"]
        lp, c = math.log(pis[(m, k, s)] / (1 - pis[(m, k, s)])), selected[m][str(k)]["c"]
        return [max(min(x - lp, c), -c) for x in margins[(m, s, k)][r["traj_id"]]]
    return ell


def x3_section(R, ell, rho, methods=ELL):
    """F4: độ nhạy 6 (tự kiểm), (ii) H_thật, H_giả tại τ − 10 và D trên F⁺ có τ ≥ 16; (i) τ giả trên S; (iii) hồ sơ ℓ theo k − τ."""
    rows, fp, S = [], R.pop == "F+", R.pop == "S"
    keep6 = fp & (R.tau >= 6) & (R.T >= R.tau + 4)
    keep2 = fp & (R.tau >= 16) & (R.T >= R.tau + 4)
    tt = fake_tau(R.T, rho)
    keep1 = S & (R.T >= tt + 4)
    sets = {"sens6": (keep6, fp), "h_true": (keep2, fp), "h_fake": (keep2, fp), "d": (keep2, fp), "s_fake": (keep1, S),
            **{f"prof_{j}": (keep2, fp) for j in range(-15, 5)}}
    for m in methods:
        V = {k: [] for k in sets}
        for s in p3.SEEDS:
            v = {k: np.zeros(len(R.runs)) for k in sets}
            for i in np.flatnonzero(keep6 | keep1):
                r = R.runs[i]
                e = ell(m, s, r)
                if not np.all(np.isfinite(e)):
                    raise RuntimeError(f"X3: ℓ không hữu hạn ở run {r['traj_id']} ({m}, seed {s}) — cần mục 'Làm rõ trước E3' trong amendment")
                if keep1[i]:
                    v["s_fake"][i] = h(e, int(tt[i]))
                    continue
                t = r["tau"]
                v["sens6"][i] = h(e, t)
                if keep2[i]:
                    v["h_true"][i], v["h_fake"][i] = h(e, t), h(e, t - 10)
                    v["d"][i] = v["h_true"][i] - v["h_fake"][i]
                    for j in range(-15, 5):
                        v[f"prof_{j}"][i] = e[t + j - 1]
            for k in sets:
                V[k].append(v[k])
        for scope in ("all", *p3.AGENTS):
            sm = R.scope(scope)
            for name, (keep, pop) in sets.items():
                c = p4_eval.cell(R, sm & pop)
                if not c["n"]:
                    continue
                k_ = np.broadcast_to(keep[c["ix"]], (len(p3.SEEDS), len(c["ix"]))).astype(float)
                rows.append(p4_eval.row("x3", m, scope, None, name, *metrics.ratio(np.stack([x[c["ix"]] for x in V[name]]) * k_, k_, c["idx"], c["n"], c["W"]),
                                        c=c, n_kept=int(keep[c["ix"]].sum())))
    return rows


def x4_section(R, OUT, methods):
    """F5: τ_d = τ + d trên tập cố định 4 ≤ τ ≤ T − 3; d = 0 trên mọi F⁺ (hậu tố _full) để tự kiểm với E1; Δ M1 − B0 như Phần B §6."""
    rows, fp = [], R.pop == "F+"
    fixed = fp & (R.tau >= 4) & (R.tau <= R.T - 3)
    c = p4_eval.cell(R, fp)
    ix, idx, n, W = c["ix"], c["idx"], c["n"], c["W"]
    for alpha in p3.ALPHAS:
        for m in methods:
            a = np.stack([o[0][ix] for o in OUT[(m, alpha)]])
            for d in D_SHIFT:
                for subset, suffix in ((fixed, ""), *(((fp, "_full"),) if d == 0 else ())):
                    g = np.broadcast_to(subset[ix], a.shape)
                    td = R.tau[ix] + d
                    det, pre, one = (a > 0) & (a >= td) & g, (a > 0) & (a < td) & g, g.astype(float)
                    vals = {"detect": metrics.ratio(det, one, idx, n, W), "premature": metrics.ratio(pre, one, idx, n, W),
                            "detect_within_3": metrics.ratio(det & (a - td <= 3), one, idx, n, W),
                            "edd_median": metrics.quantile(a - td, det, idx, W, 50)}
                    rows += [p4_eval.row("x4", m, "all", alpha, f"{k}_d{d}{suffix}", *v, c=c, n_fixed=int(fixed.sum())) for k, v in vals.items()]
        if "M1" in methods and "B0" in methods:
            g = fixed[ix].astype(float)
            for d in D_SHIFT:
                fr = {m: np.mean([(o[0] > 0) & (o[0] >= R.tau + d) for o in OUT[(m, alpha)]], axis=0) for m in ("M1", "B0")}
                rows.append(p4_eval.row("x4", "M1", "all", alpha, f"delta_detect_d{d}", *metrics.ratio(((fr["M1"] - fr["B0"])[ix] * g)[None], g[None], idx, n, W),
                                        c=c, ref="B0", n_fixed=int(fixed.sum())))
    return rows


def x5_section(R, OUT):
    """F6.5–F6.6: metric RQ2 của M1-out (trừ định vị, F1), báo động trên F⁰, báo động trên run thất bại (M1, M1-out), EDD ghép cặp và Δ phát hiện so với M1."""
    rows, fp, f0 = [], R.pop == "F+", R.pop == "F0"
    for scope in ("all", *p3.AGENTS):
        sm = R.scope(scope)
        cs, cf, c0, cb = (p4_eval.cell(R, sm & mk) for mk in (R.pop == "S", fp, f0, fp | f0))
        for alpha in p3.ALPHAS:
            O = OUT[(OUT_ID, alpha)]
            rows += p4_eval.s_rows("x5", OUT_ID, scope, alpha, O, R, cs, cp=True) if cs["n"] else []
            rows += p4_eval.f_rows("x5", OUT_ID, scope, alpha, O, R, cf) if cf["n"] else []
            if c0["n"]:  # F⁰ lỗi bị loại khỏi cả tử và mẫu (amendment 1 E2.3)
                a, ok = np.stack([o[0][c0["ix"]] for o in O]), ~np.stack([o[1][c0["ix"]] for o in O])
                rows.append(p4_eval.row("x5", OUT_ID, scope, alpha, "f0_alarm", *metrics.ratio((a > 0) & ok, ok, c0["idx"], c0["n"], c0["W"]), c=c0))
            if cb["n"]:
                for m in ("M1", OUT_ID):
                    a, fl = (np.stack([o[j][cb["ix"]] for o in OUT[(m, alpha)]]) for j in (0, 1))
                    ok = ~(fl & f0[cb["ix"]])
                    rows.append(p4_eval.row("x5", m, scope, alpha, "fail_alarm", *metrics.ratio((a > 0) & ok, ok, cb["idx"], cb["n"], cb["W"]), c=cb))
            if cf["n"]:
                pairs = list(zip(OUT[("M1", alpha)], O))
                both = np.stack([((am > 0) & (am >= R.tau) & (ab > 0) & (ab >= R.tau))[cf["ix"]] for (am, _, _), (ab, _, _) in pairs])
                diff = np.stack([(am - ab)[cf["ix"]] for (am, _, _), (ab, _, _) in pairs])
                rows.append(p4_eval.row("x5", "M1", scope, alpha, "edd_diff_median", *metrics.quantile(diff, both, cf["idx"], cf["W"], 50), c=cf, ref=OUT_ID))
                fr = lambda mm: np.mean([(o[0] > 0) & (o[0] >= R.tau) for o in OUT[(mm, alpha)]], axis=0)
                d = (fr("M1") - fr(OUT_ID))[cf["ix"]]
                rows.append(p4_eval.row("x5", "M1", scope, alpha, "delta_detect", *metrics.ratio(d[None], np.ones((1, len(d))), cf["idx"], cf["n"], cf["W"]),
                                        c=cf, ref=OUT_ID))
    return rows


def regress(rows, e1, methods):
    """DoD 4: hàng tính bằng code mới khớp hàng E1 (mean, lo, hi, s0–s4, làm tròn 9 chữ số); ô α trống khớp alpha None."""
    import pandas as pd
    todo = []
    for r in rows:
        sec, met = r["section"], r["metric"]
        if r["method"] not in methods:
            continue
        if sec == "x1" and met.startswith("detect_T_"):
            todo.append((r, "sens5b", met))
        elif sec == "x4" and met.endswith("_d0_full"):
            todo.append((r, "metric", met.removesuffix("_d0_full")))
        elif sec == "x3" and met == "sens6" and r["method"] in ("M1", "M2"):
            todo.append((r, "sens6", "contrast"))
    same = lambda x, y: (x is None and pd.isna(y)) or (x is not None and not pd.isna(y) and round(float(x), 9) == round(float(y), 9))
    bad = []
    for r, sec, met in todo:
        al = e1.alpha.isna() if r["alpha"] is None else e1.alpha == r["alpha"]
        hit = e1[(e1.section == sec) & (e1.metric == met) & (e1.method == r["method"]) & (e1.scope == r["scope"]) & al]
        if len(hit) != 1:
            bad.append(f"{r['section']} {r['method']} {r['scope']} {r['alpha']} {r['metric']}: {len(hit)} hàng E1")
            continue
        bad += [f"{r['section']} {r['method']} {r['scope']} {r['alpha']} {r['metric']} {col}" for col in ("mean", "lo", "hi", *(f"s{i}" for i in range(5)))
                if not same(r.get(col), hit.iloc[0][col])]
    return len(todo), bad


E1 = p3.ROOT / "results" / "p4-eval" / "20261022-201757_seed0"


def evaluate(p3_final, final_run, e1_run=E1, processed=p3.PROCESSED, results_root=p3.ROOT / "results"):
    """E3 (design §3 bước 6): một run ghi mọi section x1–x5 sau khi tự kiểm ngưỡng và hồi quy với E1; không in metric nào."""
    import pandas as pd
    started, start = p3._now(), p3._git_state()
    _, runs = p4_eval.load_runs(processed)
    R = p4_eval.Runs(runs)
    P, F = p4_eval._params(p3_final), p4_eval._params(final_run)
    if F.get("methods") != [OUT_ID]:
        raise SystemExit(f"{final_run}: không phải run final của amendment 3")
    paths = {"p3": p4_eval.pred_path(p3_final, P), "final": p4_eval.pred_path(final_run, F)}
    preds = {**p3.read_preds(paths["p3"]), **p3.read_preds(paths["final"])}

    check, TH = {}, {}  # F1.2: ngưỡng tính lại khớp ngưỡng đã ghi
    for run, ms in ((p3_final, P["methods"]), (final_run, [OUT_ID])):
        got, want = p4_eval.thresholds(preds, runs, ms), p4_eval.recorded_thresholds(run)
        bad = sum(got.get(key) != v for key, v in want.items()) + len(set(got) ^ set(want))
        check[str(run)] = {"cells": len(want), "mismatch": bad}
        if bad:
            raise RuntimeError(f"tự kiểm F1.2: {bad}/{len(want)} ô ngưỡng của {run} không tái lập được")
        TH.update(got)

    OUT = {(m, alpha): [p4_eval.outcomes(R, runs, lambda r, s=s, m=m: preds[(m, s, r["fold"])][r["traj_id"]],
                                         lambda r, s=s, m=m, alpha=alpha: TH[(m, s, r["fold"], r["agent"], alpha)][0], s) for s in p3.SEEDS]
           for m in X_METHODS for alpha in p3.ALPHAS}
    e1 = pd.read_csv(pathlib.Path(e1_run) / "table.csv", low_memory=False)
    q = e1[(e1.section == "sens5b") & (e1.method == "M1") & (e1.scope == "all") & (e1.metric == "detect_T_low")].iloc[0]
    fp = R.pop == "F+"
    keep6 = fp & (R.tau >= 6) & (R.T >= R.tau + 4)
    rho = float(np.median(R.tau[keep6] / R.T[keep6]))  # F4.3: trung vị chính xác
    ell = ell_fn({**P["selected"], **F["selected"]}, {**p4_eval.fit_params(p3_final), **p4_eval.fit_params(final_run)},
                 {**p4_eval.read_lists(paths["p3"], "margins", ("M1", "M2")), **p4_eval.read_lists(paths["final"], "margins", (OUT_ID,))})

    rows = (x1_section(R, OUT, q["q1"], q["q2"], X_METHODS) + x2_section(R, preds, X_METHODS) + x3_section(R, ell, rho, ELL)
            + x4_section(R, OUT, X_METHODS) + x5_section(R, OUT))
    n_reg, reg_bad = regress(rows, e1, tuple(m for m in X_METHODS if m != OUT_ID))
    if n_reg == 0:
        raise RuntimeError("tự kiểm hồi quy DoD 4: không so được hàng E1 nào")
    if reg_bad:
        raise RuntimeError(f"tự kiểm hồi quy DoD 4: {len(reg_bad)}/{n_reg} hàng không khớp E1, ví dụ {reg_bad[0]}")

    params = {"inputs": {"p3_final": str(p3_final), "final": str(final_run), "e1": str(e1_run)},
              "inputs_sha256": {"runs.parquet": p3.sha256(os.path.join(processed, "runs.parquet")), "e1_table": p3.sha256(pathlib.Path(e1_run) / "table.csv"),
                                **{k: p3.sha256(v) for k, v in paths.items()}},
              "input_commits": {k: {"commit": prm["code_commit"], "code_dirty": prm["code_dirty"],
                                    "diff_stat_to_head": p3._git("diff", "--stat", prm["code_commit"], "HEAD", "--", "qcd")}
                                for k, prm in (("p3_final", P), ("final", F))},
              "selfcheck": {"thresholds": check, "regression": {"rows": n_reg, "mismatch": 0}},
              "methods": list(X_METHODS), "rho": rho, "q1": float(q["q1"]), "q2": float(q["q2"]),
              "n_sets": {"x3_sens6": int(keep6.sum()), "x3_ii": int((fp & (R.tau >= 16) & (R.T >= R.tau + 4)).sum()),
                         "x3_i": int(((R.pop == "S") & (R.T >= fake_tau(R.T, rho) + 4)).sum()), "x4_fixed": int((fp & (R.tau >= 4) & (R.tau <= R.T - 3)).sum())},
              "failed_runs": {f"{m} {pop}": int(sum(o[1][R.pop == pop].sum() for o in OUT[(m, 0.1)])) for m in X_METHODS for pop in ("S", "F+", "F0")},
              "reps": metrics.REPS, "versions_extra": p4_eval.extra_versions()}
    return p3.write_run("p4-amend3-eval", rows, params, started, results_root, start=start)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Amendment 3 (design docs/2026-10-26-amendment-3/design.md).")
    ap.add_argument("cmd", choices=("tune", "final", "eval"))
    ap.add_argument("--tune", help="run tune (bắt buộc với final)")
    ap.add_argument("--p3-final", help="run P3 final (bắt buộc với eval)")
    ap.add_argument("--final", help="run final của amendment 3 (bắt buộc với eval)")
    ap.add_argument("--e1", default=str(E1))
    ap.add_argument("--processed", default=str(p3.PROCESSED))
    a = ap.parse_args(argv)
    if (a.cmd == "final") != bool(a.tune) or (a.cmd == "eval") != bool(a.p3_final and a.final) or (a.cmd != "eval" and (a.p3_final or a.final)):
        ap.error("tune | final --tune <run> | eval --p3-final <run> --final <run> [--e1 <run>]")
    if p3._git_state()[1]:
        raise SystemExit("qcd/ có thay đổi chưa commit: commit trước rồi mới chạy (CLAUDE.md §12)")
    if a.cmd == "eval":
        print(evaluate(a.p3_final, a.final, a.e1, a.processed))
        return
    runs, inputs, work = p3.load(a.processed), p3.input_hashes(a.processed), pathlib.Path(a.processed, "p4")
    if a.cmd == "tune":
        print(tune(runs, inputs, work))
        return
    res = final(a.tune, runs, inputs, work)
    print(res)
    if json.loads((res / "params.json").read_text(encoding="utf-8"))["stop_i_trigger"]:
        raise SystemExit(p3.EXIT_STOP_I)  # D2: debug lỗi code như amendment 2 E2.4


if __name__ == "__main__":
    main()
