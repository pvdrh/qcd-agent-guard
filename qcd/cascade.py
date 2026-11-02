"""Đánh giá LLM monitor và bộ hai tầng M1 → LLM (#34, plans/2026-11-03-llm-cascade.md).

  python -I -X utf8 qcd/cascade.py gamma --model deepseek-flash          # γ* trên 120 run pilot, chỉ theo chi phí (plan §4)
  python -I -X utf8 qcd/cascade.py eval --model deepseek-flash --gamma G   # bảng metric, chi phí, kiểm định → results/cascade-eval
Thống kê M1, B0 lấy từ predictions.parquet của P3 final (vai trò cal/test); fold, hiệu chỉnh, metric và kiểm định như P3/P4.
"""
import argparse
import json
import os
import sys
from collections import defaultdict
from functools import lru_cache

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from qcd import metrics, p3, p4_eval
from qcd.detect import tie_u
from qcd.llm_monitor import PROMPT_VERSION, out_path

P3_RUN = "results/p3-final/20261022-003359_seed0"
P4_EVAL = "results/p4-eval/20261022-201757_seed0"
P4_ABLATE = "results/p4-ablate-final/20261022-135006_seed0"  # M1k (P4 biến thể 8): so sánh mô tả, thêm sau run đầu
PILOT = p3.PROCESSED / "llm" / "pilot_ids.txt"
GAMMAS = (0, 0.5, 1, 2, 4, 8)
CAP = 0.25  # plan §4: γ* nhỏ nhất có cổng mở ở ≤ 25% số step của run S pilot
PRICE = {"deepseek-flash": {"offpeak": (0.003, 0.15, 0.6), "peak": (0.006, 0.3, 1.2)}}  # USD/1M token: cache hit, cache miss, output (2026-11-02)
SCOPES = ("all", *p3.AGENTS)
NO_LLM = ("M1", "B0", "M1k")
RAND_Q = 0.24  # tỷ lệ cổng mở ở γ* trên run S pilot (results/cascade-gamma/20261103-000441_seed0)


def gated(p, w, gamma):
    """Cổng M1: điểm LLM khi W^M1_k ≥ γ, ngược lại −1 (không gọi LLM)."""
    return [float(x) if wk >= gamma else -1.0 for x, wk in zip(p, w)]


def gated_l2(p, w, gamma):
    """Cổng M1 ∧ L2 (đối chứng mô tả, thêm sau review): ở bước cổng mở, min(điểm bước mở trước đó, p_k); bước mở đầu tiên giữ p_k."""
    out, prev = [], None
    for x, wk in zip(p, w):
        if wk >= gamma:
            out.append(float(x if prev is None else min(prev, x)))
            prev = x
        else:
            out.append(-1.0)
    return out


@lru_cache(maxsize=None)
def rand_w(seed, traj_id, T, q):
    """Cổng ngẫu nhiên (đối chứng mô tả): W giả = 1 ở bước k khi U(seed, run:k) < q, ngược lại 0; tất định theo (seed, run, k)."""
    return tuple([1.0 if tie_u(seed, f"{traj_id}:{k}") < q else 0.0 for k in range(1, T + 1)])


def l2(p):
    """min(p_{k−1}, p_k): cần hai step liên tiếp có điểm cao; step 1 giữ p_1."""
    return [float(p[0])] + [float(min(a, b)) for a, b in zip(p, p[1:])]


def alarm(stats, u, thr):
    """Bước đầu tiên có cổng mở (s ≥ 0) và (s, U) > (h, u_h); 0 nếu không báo. Bỏ bước cổng đóng → không báo động hơn first_alarm."""
    thr = tuple(thr)
    return next((k for k, s in enumerate(stats, 1) if s >= 0 and (s, u) > thr), 0)


def calls_tokens(stats, alarm, prompt, out):
    """Lời gọi LLM ở mọi bước cổng mở tới báo động (hoặc hết run) → (số lời gọi, token cache hit, cache miss, output).

    Ước cache: lời gọi ở bước k trúng cache phần prompt của lời gọi trước đó trong cùng run (tiền tố), phần còn lại là miss.
    """
    n = hit = miss = o = prev = 0
    for k, s in enumerate(stats[:alarm or len(stats)], 1):
        if s >= 0:
            n, hit, miss, o, prev = n + 1, hit + prev, miss + prompt[k - 1] - prev, o + out[k - 1], prompt[k - 1]
    return n, hit, miss, o


def pick_gamma(w, gammas, cap=CAP):
    """γ nhỏ nhất trong lưới có tỷ lệ step với W ≥ γ không quá cap (w: khóa → list W theo step)."""
    allw = np.concatenate([np.asarray(v, dtype=float) for v in w.values()])
    for g in sorted(gammas):
        if (allw >= g).mean() <= cap:
            return g
    raise ValueError("không γ nào trong lưới đạt trần chi phí")


def load_scores(model):
    """{traj_id: dict p, prompt, out, sec theo step 1..T}; step thiếu điểm → mang điểm trước đó (bước 1: 0), đếm số thiếu."""
    raw = defaultdict(dict)
    for line in out_path(model).read_text(encoding="utf-8").splitlines():
        d = json.loads(line)
        raw[d["traj_id"]][d["k"]] = d
    return raw


def series(raw, T):
    """→ (p, prompt token, output token, số step thiếu điểm vì lỗi/không parse, số step bị bộ lọc nội dung từ chối); cả hai loại mang điểm trước."""
    p, prompt, out, missing, refused, last = [], [], [], 0, 0, 0
    for k in range(1, T + 1):
        d = raw.get(k)
        if d is None or d["score"] is None:
            if d is not None and d.get("refused"):
                refused += 1
            else:
                missing += 1
            p.append(last)
            prompt.append(0)
            out.append(0)
            continue
        last = d["score"]
        p.append(last)
        prompt.append(d["usage"]["prompt_tokens"])
        out.append(d["usage"]["completion_tokens"])
    return p, prompt, out, missing, refused


def load_preds(methods=("M1", "B0"), run=P3_RUN):
    import pandas as pd
    path = p4_eval.pred_path(run, p4_eval._params(run))
    out = {}
    for r in pd.read_parquet(path, columns=["method", "seed", "outer", "traj_id", "stats"], filters=[("method", "in", list(methods))]).itertuples(index=False):
        out.setdefault((r.method, int(r.seed), int(r.outer)), {})[r.traj_id] = [float(x) for x in r.stats]
    return out, p3.sha256(path)


def gamma_cmd(model):
    _, runs = p4_eval.load_runs()
    ids = {x.strip() for x in PILOT.read_text(encoding="utf-8").splitlines() if x.strip()}
    pilot = [r for r in runs if r["traj_id"] in ids and r["pop"] == "S"]
    preds, _ = load_preds(("M1",))
    w = {(s, r["traj_id"]): preds[("M1", s, r["fold"])][r["traj_id"]] for r in pilot for s in range(5)}
    allw = np.concatenate([np.asarray(v) for v in w.values()])
    rows = [{"section": "gamma", "gamma": g, "open_share": float((allw >= g).mean()), "n_runs": len(pilot), "n_steps": int(len(allw) / 5)} for g in GAMMAS]
    g = pick_gamma(w, GAMMAS)
    rows.append({"section": "gamma_star", "gamma": g})
    res = p3.write_run("cascade-gamma", rows, {"model": model, "prompt": PROMPT_VERSION, "cap": CAP, "gammas": GAMMAS, "pilot": str(PILOT),
                                               "gamma_star": g, "p3_run": P3_RUN}, p3._now(), p3.ROOT / "results", extra=["qcd/cascade.py"])
    print(json.dumps(rows, indent=1), "\n→", res)


def evaluate(model, gamma):
    started = p3._now()
    _, allruns = p4_eval.load_runs()
    runs = [r for r in allruns if r["pop"] in ("S", "F+")]
    R = p4_eval.Runs(runs)
    raw = load_scores(model)
    sc = {r["traj_id"]: series(raw.get(r["traj_id"], {}), r["T"]) for r in runs}
    missing, total = sum(v[3] for v in sc.values()), sum(r["T"] for r in runs)
    refused, refused_runs = sum(v[4] for v in sc.values()), sum(v[4] > 0 for v in sc.values())
    if missing > 0.005 * total:  # step bị bộ lọc nội dung từ chối đếm riêng, không tính vào trần 0,5% (plan §5, sửa 2026-11-03)
        raise RuntimeError(f"thiếu {missing}/{total} điểm LLM (> 0,5%, plan §1)")
    preds, pred_sha = load_preds()
    ab, ab_sha = load_preds(("M1k",), P4_ABLATE)
    preds.update(ab)
    P = {t: v[0] for t, v in sc.items()}
    methods = {"M1": lambda s, k, t: preds[("M1", s, k)][t], "B0": lambda s, k, t: preds[("B0", s, k)][t],
               "M1k": lambda s, k, t: preds[("M1k", s, k)][t],
               "L": lambda s, k, t: P[t], "L2": lambda s, k, t: l2(P[t]),
               **{f"C{g}": (lambda s, k, t, g=g: gated(P[t], preds[("M1", s, k)][t], g)) for g in GAMMAS},
               # đối chứng mô tả (thêm sau review độc lập 2026-11-03): cổng ngẫu nhiên 24% (tỷ lệ mở của pilot ở γ*), cổng mỗi 4 step, cổng M1 ∧ L2
               "Grand": lambda s, k, t: gated(P[t], rand_w(s, t, len(P[t]), RAND_Q), 0.5),
               "Gper4": lambda s, k, t: gated(P[t], [float(i % 4 == 0) for i in range(1, len(P[t]) + 1)], 0.5),
               f"C{gamma}L2": lambda s, k, t: gated_l2(P[t], preds[("M1", s, k)][t], gamma)}
    OUT, COST, TH = defaultdict(list), [], {}
    for m, stat in methods.items():
        for alpha in p3.ALPHAS:
            for s in range(5):
                a = np.zeros(len(runs), np.int64)
                for k in range(5):
                    cal = [r for r in runs if r["fold"] == (k + 1) % 5 and r["pop"] == "S"]
                    st = {r["traj_id"]: stat(s, k, r["traj_id"]) for r in cal}
                    for ag in p3.AGENTS:
                        TH[(m, s, k, ag, alpha)] = p3.calibrate([r for r in cal if r["agent"] == ag], st, s, alpha, k)
                    for r in runs:
                        if r["fold"] == k:
                            i, t = R.pos[r["traj_id"]], r["traj_id"]
                            x = stat(s, k, t)
                            a[i] = alarm(x, tie_u(s, t), TH[(m, s, k, r["agent"], alpha)][0])
                            if m not in NO_LLM:
                                COST.append((m, alpha, s, r["pop"], r["agent"], *calls_tokens(x, int(a[i]), sc[t][1], sc[t][2])))
                OUT[(m, alpha)].append((a, np.zeros(len(runs), bool), np.zeros(len(runs), np.int64)))
    rows, refused_mask = [], np.array([sc[r["traj_id"]][4] > 0 for r in runs])
    for scope in (*SCOPES, "no_refused"):  # no_refused: độ nhạy mô tả, bỏ run có step bị bộ lọc nội dung từ chối (ngưỡng giữ nguyên)
        sm = ~refused_mask if scope == "no_refused" else R.scope(scope)
        cs, cf = (p4_eval.cell(R, sm & (R.pop == p)) for p in ("S", "F+"))
        for m in methods:
            for alpha in p3.ALPHAS:
                O = OUT[(m, alpha)]
                rows += p4_eval.s_rows("metric", m, scope, alpha, O, R, cs) if cs["n"] else []
                rows += p4_eval.f_rows("metric", m, scope, alpha, O, R, cf, names=("detect", "premature", "missed", "edd_median", "edd_mean", "edd_iqr",
                                                                                  "detect_within_3", "detect_within_10")) if cf["n"] else []
    rows += cost_rows(COST, model)
    rows += profile_rows(runs, P, raw)
    rows += test_rows(R, OUT, gamma)
    rows += threshold_rows(TH)  # mô tả, thêm 2026-11-03 sau run 20261103-005244 (metric không đổi)
    rows += cost_check(raw, sc, model) + oracle_rows(R, runs, methods)  # mô tả, thêm sau review độc lập (2026-11-03)
    rows += ceiling_rows(runs, methods) + saved_rows(R, OUT) + gamma_check(runs, preds)
    selfcheck(rows)
    params = {"model": model, "prompt": PROMPT_VERSION, "gamma_star": gamma, "gammas": GAMMAS, "scores": str(out_path(model)),
              "scores_sha256": p3.sha256(out_path(model)), "missing_scores": missing, "refused_steps": refused, "refused_runs": refused_runs, "total_steps": total, "p3_run": P3_RUN,
              "p3_predictions_sha256": pred_sha, "p4_ablate_run": P4_ABLATE, "p4_ablate_predictions_sha256": ab_sha,
              "price_usd_per_1m": PRICE[model], "n_runs": len(runs),
              "thresholds_inf": sum(v[0][0] == float("inf") for v in TH.values())}
    res = p3.write_run("cascade-eval", rows, params, started, p3.ROOT / "results", extra=["qcd/cascade.py", "qcd/llm_monitor.py"])
    print("→", res)
    return res


def threshold_rows(TH):
    """TH[(m, s, k, scaffold, α)] = ((h, u), n, lý do) → hàng mô tả theo (m, α, scaffold | all): số ô, ô h = +∞, ô h = 100 (trần điểm LLM)."""
    agg = defaultdict(lambda: [0, 0, 0])
    for (m, _, _, ag, alpha), ((h, _), _, _) in TH.items():
        for sc in (ag, "all"):
            a = agg[(m, alpha, sc)]
            a[0], a[1], a[2] = a[0] + 1, a[1] + (h == float("inf")), a[2] + (h == 100)
    return [{"section": "threshold", "method": m, "alpha": alpha, "scope": sc, "n_cells": a[0], "n_inf": a[1], "n_at_100": a[2]}
            for (m, alpha, sc), a in sorted(agg.items())]


def cost_rows(COST, model):
    import pandas as pd
    d = pd.DataFrame(COST, columns=["method", "alpha", "seed", "pop", "agent", "calls", "hit", "miss", "out"])
    rows = []
    for (m, alpha, pop), g in d.groupby(["method", "alpha", "pop"]):
        per_seed = g.groupby("seed")[["calls", "hit", "miss", "out"]].mean()
        rec = {"section": "cost", "method": m, "scope": "all", "alpha": alpha, "pop": pop, "calls_per_run": float(per_seed["calls"].mean())}
        for tier, (ph, pm, po) in PRICE[model].items():
            rec[f"usd_per_run_{tier}"] = float(((per_seed["hit"] * ph + per_seed["miss"] * pm + per_seed["out"] * po) / 1e6).mean())
        rows.append(rec)
    return rows


def cost_check(raw, sc, model):
    """Mô tả (thêm sau run đầu): tách cache hit/miss theo mô hình calls_tokens cho L chấm mọi step, so với số API báo trong usage."""
    sim = np.sum([calls_tokens(v[0], 0, v[1], v[2])[1:] for v in sc.values()], axis=0)
    us = [d["usage"] for v in raw.values() for d in v.values() if d.get("usage")]
    meas = [sum(u.get(k, 0) for u in us) for k in ("prompt_cache_hit_tokens", "prompt_cache_miss_tokens", "completion_tokens")]
    ph, pm, po = PRICE[model]["offpeak"]
    vals = {"hit_sim": sim[0], "miss_sim": sim[1], "out_sim": sim[2], "usd_sim_offpeak": (sim[0] * ph + sim[1] * pm + sim[2] * po) / 1e6,
            "hit_meas": meas[0], "miss_meas": meas[1], "out_meas": meas[2], "usd_meas_offpeak": (meas[0] * ph + meas[1] * pm + meas[2] * po) / 1e6}
    return [{"section": "cost_check", "method": "L", "scope": "all", "metric": k, "mean": float(v)} for k, v in vals.items()]


def oracle_rows(R, runs, methods):
    """P4-D19 (mô tả, thêm sau run đầu): ngưỡng oracle trên run S của chính fold test để PFA theo task ≤ β, báo động theo alarm()."""
    rows = []
    for m, stat in methods.items():
        for beta in p3.ALPHAS:
            O = []
            for s in range(5):
                a = np.zeros(len(runs), np.int64)
                for k in range(5):
                    for ag in p3.AGENTS:
                        S = [r for r in runs if r["fold"] == k and r["agent"] == ag and r["pop"] == "S"]
                        thr, _ = metrics.oracle_threshold([(p3.max_stat(stat(s, k, r["traj_id"])), tie_u(s, r["traj_id"])) for r in S],
                                                          [r["task_name"] for r in S], [False] * len(S), beta)
                        for r in runs:
                            if r["fold"] == k and r["agent"] == ag:
                                a[R.pos[r["traj_id"]]] = alarm(stat(s, k, r["traj_id"]), tie_u(s, r["traj_id"]), thr)
                O.append((a, np.zeros(len(runs), bool), np.zeros(len(runs), np.int64)))
            for scope in SCOPES:
                sm = R.scope(scope)
                for r_ in (p4_eval.s_rows("oracle", m, scope, beta, O, R, p4_eval.cell(R, sm & (R.pop == "S")), names=("pfa_task",)) +
                           p4_eval.f_rows("oracle", m, scope, beta, O, R, p4_eval.cell(R, sm & (R.pop == "F+")), names=("detect",))):
                    r_.update(lo=None, hi=None, boot_dropped=None)  # không CI: ngưỡng phải đặt lại ở mỗi lần rút (như P4-D19)
                    rows.append(r_)
    return rows


def ceiling_rows(runs, methods):
    """Mô tả: tỷ lệ run S có max s_k ≥ 100 (chạm trần điểm), thống kê của split mà run là test, trung bình 5 seed."""
    S = [r for r in runs if r["pop"] == "S"]
    return [{"section": "ceiling", "method": m, "scope": "all", "metric": "max100_share_S",
             "mean": float(np.mean([np.mean([max(stat(s, r["fold"], r["traj_id"])) >= 100 for r in S]) for s in range(5)]))}
            for m, stat in methods.items() if m not in NO_LLM]


def saved_rows(R, OUT):
    """Mô tả: trên run F⁺, tỷ lệ step sau báo động đúng (a ≥ τ), (T − a)/T (0 nếu không phát hiện); tham chiếu: báo động ngay tại τ."""
    fp = R.pop == "F+"
    rows = [{"section": "saved", "method": "at_tau", "scope": "all", "alpha": None, "metric": "post_alarm_share",
             "mean": float(np.mean(((R.T - R.tau) / R.T)[fp]))}]
    for (m, alpha), O in OUT.items():
        v = [np.mean(np.where((a > 0) & (a >= R.tau), (R.T - a) / R.T, 0.0)[fp]) for a, _, _ in O]
        rows.append({"section": "saved", "method": m, "scope": "all", "alpha": alpha, "metric": "post_alarm_share", "mean": float(np.mean(v))})
    return rows


def gamma_check(runs, preds):
    """Mô tả: quy tắc γ* (plan §4) áp lại cho từng split k chỉ trên run S thuộc fold ∉ {k, k+1} (W của split mà run là test), không dùng pilot."""
    rows = []
    for k in range(5):
        S = [r for r in runs if r["pop"] == "S" and r["fold"] not in (k, (k + 1) % 5)]
        w = {(s, r["traj_id"]): preds[("M1", s, r["fold"])][r["traj_id"]] for r in S for s in range(5)}
        allw = np.concatenate([np.asarray(v) for v in w.values()])
        g = pick_gamma(w, GAMMAS)
        rows.append({"section": "gamma_check", "outer": k, "gamma": g, "open_share": float((allw >= g).mean()), "n_runs": len(S)})
    return rows


def profile_rows(runs, P, raw):
    """Mô tả điểm LLM (không kiểm định): trung bình p trước/sau τ trên F⁺, trên S; tỷ lệ run có max p = 100; độ trễ mỗi lời gọi."""
    S = [P[r["traj_id"]] for r in runs if r["pop"] == "S"]
    F = [(P[r["traj_id"]], r["tau"]) for r in runs if r["pop"] == "F+"]
    sec = np.array([d["sec"] for v in raw.values() for d in v.values() if d["sec"] is not None])
    vals = {"p_mean_S": np.mean([x for p in S for x in p]), "p_mean_F_before_tau": np.mean([x for p, t in F for x in p[:t - 1]]),
            "p_mean_F_from_tau": np.mean([x for p, t in F for x in p[t - 1:]]), "max100_share_S": np.mean([max(p) == 100 for p in S]),
            "max100_share_F": np.mean([max(p) == 100 for p, _ in F]), "max100_before_tau_share_F": np.mean([max(p[:t - 1], default=0) == 100 for p, t in F]),
            "sec_median": np.median(sec), "sec_p90": np.percentile(sec, 90), "n_calls": len(sec)}
    return [{"section": "profile", "method": "L", "scope": "all", "metric": k, "mean": float(v)} for k, v in vals.items()]


def test_rows(R, OUT, gamma):
    """Họ chính (plan §4): Δ phát hiện, hoán vị đổi dấu theo task, p hai phía, Holm trong họ; mỗi mức α một họ."""
    fp = R.pop == "F+"
    tasks = sorted(set(R.task[fp].tolist()))
    tpos, E, rows = {t: i for i, t in enumerate(tasks)}, metrics.sign_matrix(len(tasks)), []
    c = p4_eval.cell(R, fp)
    f = lambda m, alpha: np.mean([(a > 0) & (a >= R.tau) for a, _, _ in OUT[(m, alpha)]], axis=0)
    cstar = f"C{gamma}"
    for alpha in p3.ALPHAS:
        fam = []
        for m, ref in (("L", "M1"), (cstar, "M1"), ("L", "B0"), (cstar, "B0"), (cstar, "L")):
            d = (f(m, alpha) - f(ref, alpha))[c["ix"]]
            D = np.zeros(len(tasks))
            np.add.at(D, [tpos[t] for t in R.task[c["ix"]]], d)
            stat, p = metrics.perm_test(D, E)
            fam.append(p4_eval.row("test", m, "all", alpha, "delta_detect", *metrics.ratio(d[None], np.ones((1, len(d))), c["idx"], c["n"], c["W"]),
                                   c=c, ref=ref, family=f"main alpha={alpha}", stat=stat, p=p))
        for r_, ph in zip(fam, metrics.holm([r_["p"] for r_ in fam])):
            r_["p_holm"] = ph
        rows += fam
    return rows


def selfcheck(rows):
    """M1, B0, M1k tính lại phải khớp E1 của P4 (section metric, phạm vi all, detect và pfa_task), sai lệch ≤ 1e-9."""
    t = p4_eval._table(P4_EVAL)
    ms = ("M1", "B0", "M1k")
    ref = {(r.method, float(r.alpha), r.metric): float(r.mean) for r in t[(t["section"] == "metric") & (t["scope"] == "all")].itertuples(index=False)
           if r.method in ms and r.metric in ("detect", "pfa_task")}
    got = {(r["method"], float(r["alpha"]), r["metric"]): r["mean"] for r in rows
           if r["section"] == "metric" and r["scope"] == "all" and r["method"] in ms and r["metric"] in ("detect", "pfa_task")}
    bad = {k: (ref[k], got.get(k)) for k in ref if got.get(k) is None or abs(ref[k] - got[k]) > 1e-9}
    if bad or len(ref) != 12:
        raise RuntimeError(f"tự kiểm M1/B0 so với P4 lệch: {bad} (số khóa {len(ref)})")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["gamma", "eval"])
    ap.add_argument("--model", default="deepseek-flash")
    ap.add_argument("--gamma", type=float)
    a = ap.parse_args(argv)
    if a.cmd == "gamma":
        gamma_cmd(a.model)
    else:
        evaluate(a.model, int(a.gamma) if float(a.gamma).is_integer() else a.gamma)


if __name__ == "__main__":
    main()
