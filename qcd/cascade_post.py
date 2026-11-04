"""Bậc 2 sau review độc lập (#38, plans/2026-11-03-post-review-analyses.md): phân tích hậu nghiệm trên điểm LLM đã có, và test–retest.

  python -I -X utf8 qcd/cascade_post.py all      # mục 4A–4G → results/cascade-post
  python -I -X utf8 qcd/cascade_post.py retest   # mục 4H → results/cascade-retest
  python -I -X utf8 qcd/cascade_post.py qual     # mục 4I: in đoạn trajectory của 30 run mẫu (không ghi run)
  python -I -X utf8 qcd/cascade_post.py supp     # plans/2026-11-03-ktp-supplement.md S1–S6 → results/cascade-supp
  python -I -X utf8 qcd/cascade_post.py extra    # plans/2026-11-03-manuscript-b.md §9 → results/cascade-extra
  python -I -X utf8 qcd/cascade_post.py rev      # plans/2026-11-04-reviewer-analyses.md §4 → results/cascade-rev
  python -I -X utf8 qcd/cascade_post.py revx     # plans/2026-11-04-reviewer-analyses.md §9 → results/cascade-revx
Mọi biến thể, tham số, họ kiểm định chốt trong plan §4 trước khi chạy. Thống kê, fold, hiệu chỉnh như run chính
results/cascade-eval/20261103-013308_seed0; trước khi ghi số mới phải tái tạo đúng mọi detector của run đó (plan DoD 1).
"""
import json
import math
import os
import random
import sys
import time
from collections import Counter, defaultdict
from types import SimpleNamespace

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from qcd import cascade as C
from qcd import metrics, p3, p4_eval
from qcd.detect import conformal_threshold, cusum, one_run_per_task, tie_u
from qcd.llm_monitor import out_path

INF = float("inf")
BIG = np.iinfo(np.int64).max


# ---------- thống kê mới (plan §4A, §4B, §4D) ----------

def time_gate(p, k0):
    """Cổng thời gian Gt: điểm LLM ở bước k ≥ k0, ngược lại −1 (không gọi LLM)."""
    return [float(x) if k >= k0 else -1.0 for k, x in enumerate(p, 1)]


def lm(p):
    """Lm: p_k + m̄_k/101, m̄_k = trung bình p_1..p_k; giữ thứ tự theo p_k (số nguyên), phá hòa bằng m̄_k."""
    out, tot = [], 0.0
    for k, x in enumerate(p, 1):
        tot += x
        out.append(x + (tot / k) / 101)
    return out


def lcs(p, c=0.5):
    """Lcs: CUSUM của p_k/100 − c, c = 0,5 cố định (plan §4D)."""
    return cusum([x / 100 for x in p], delta=c)


def pick_k0(T, cap):
    """k0 nhỏ nhất để tỷ lệ step có k ≥ k0 (trên các run có độ dài T) không quá cap — cùng quy tắc với γ* (cascade.pick_gamma)."""
    total = sum(T)
    return next(k0 for k0 in range(1, max(T) + 2) if sum(max(0, t - k0 + 1) for t in T) <= cap * total)


def rand_u(seed, d, traj_id, T):
    """U theo bước của cổng ngẫu nhiên, lần rút d; d = 0 trùng cascade.rand_w của run chính."""
    key = seed if d == 0 else f"{seed}#{d}"
    return [tie_u(key, f"{traj_id}:{k}") for k in range(1, T + 1)]


# ---------- đánh giá vector hóa trên chuỗi nối (mọi run nối liền, run i bắt đầu ở starts[i], dài T[i] ≥ 1) ----------

def _steps(starts, T):
    run = np.repeat(np.arange(len(T)), T)
    return run, np.arange(int(np.sum(T))) - np.repeat(starts, T) + 1


def flat_alarm(s, starts, T, u, h, uh):
    """Như cascade.alarm cho từng run: bước đầu tiên có s ≥ 0 và (s, U) > (h, u_h); 0 nếu không báo."""
    run, k = _steps(starts, T)
    exc = (s >= 0) & ((s > h[run]) | ((s == h[run]) & (u[run] > uh[run])))
    first = np.minimum.reduceat(np.where(exc, k, BIG), starts)
    return np.where(first == BIG, 0, first)


def mask_last(s, starts, T, last):
    """Che `last` bước cuối của mỗi run: bước k > T − last thành −1 như bước cổng đóng (plans/2026-11-04-robustness-grid.md §4, đối xứng)."""
    run, k = _steps(starts, T)
    return np.where(k > (np.asarray(T) - last)[run], -1.0, s)


def fa_end_share(a, T, last):
    """Tỷ lệ báo động (a > 0) rơi vào `last` bước cuối (a > T − last) trên các run có báo động; NaN khi không run nào báo."""
    al = a > 0
    return float((al & (a > T - last)).sum() / al.sum()) if al.any() else math.nan


def flat_calls(s, starts, T, a):
    """Như cascade.calls_tokens (số lời gọi): số bước mở (s ≥ 0) tới báo động a, hoặc tới hết run khi a = 0."""
    run, k = _steps(starts, T)
    lim = np.where(a > 0, a, T)
    return np.add.reduceat(((s >= 0) & (k <= lim[run])).astype(np.int64), starts)


def flat_prepost(s, starts, T, tau):
    """(pre⁺, post⁺, M): max s trên bước mở trước τ / từ τ (NaN khi không có bước mở), M = max s cả run (như p3.max_stat).

    Với ngưỡng cố định: sớm ⇔ (pre⁺, U) > ngưỡng; phát hiện ⇔ không sớm và (post⁺, U) > ngưỡng. Run S: τ = 1.
    """
    idx = np.empty(2 * len(T), np.int64)
    idx[0::2], idx[1::2] = starts, starts + tau - 1
    v = np.maximum.reduceat(s, idx)
    pre, post = v[0::2], v[1::2]
    return (np.where((tau > 1) & (pre >= 0), pre, np.nan), np.where(post >= 0, post, np.nan), np.maximum.reduceat(s, starts))


def exceed(x, u, h, uh):
    """(x, U) > (h, u_h) theo thứ tự từ điển; x = NaN (không có bước mở) → False. Hỗ trợ broadcast (lần rút × run)."""
    return ~np.isnan(x) & ((x > h) | ((x == h) & (u > uh)))


# ---------- ngưỡng ----------

def wthreshold(pairs, counts, alpha):
    """Ngưỡng conformal trên multiset: cặp thứ i (đã sắp tăng) lặp counts[b, i] lần → (h, u_h) theo từng hàng b.

    Như detect.conformal_threshold: cặp nhỏ thứ r = ⌈(n+1)(1−α)⌉ (làm tròn 9 chữ số), (+∞, 1) khi r > n.
    """
    H, U = np.array([p[0] for p in pairs], float), np.array([p[1] for p in pairs], float)
    n = counts.sum(1).astype(np.int64)
    r = np.array([math.ceil(round((x + 1) * (1 - alpha), 9)) for x in n])
    j = (np.cumsum(counts, 1) < r[:, None]).sum(1)
    ok = (r >= 1) & (r <= n)
    j = np.minimum(j, max(len(pairs) - 1, 0))
    return (np.where(ok, H[j] if len(pairs) else INF, INF), np.where(ok, U[j] if len(pairs) else 1.0, 1.0))


def exact_oracle(mplus, u, tasks, beta):
    """Ngưỡng oracle khớp PFA đúng β (plan §4C): trộn ngẫu nhiên hai ngưỡng kề nhau → (ngưỡng A, ngưỡng B, λ).

    Dùng ngưỡng B với xác suất λ, A với 1 − λ: PFA theo task (A) ≤ β < PFA(B) và (1 − λ)·PFA(A) + λ·PFA(B) = β.
    mplus: max s trên bước mở của mỗi run S (None khi không có bước mở: không bao giờ báo động, như cascade.alarm).
    """
    per = Counter(tasks)
    cand = sorted(((x, ui), t) for x, ui, t in zip(mplus, u, tasks) if x is not None)
    al = Counter(t for _, t in cand)
    pfa = lambda: sum(al[t] / per[t] for t in per) / len(per)
    prev, prev_pfa = (-INF, -INF), pfa()
    if prev_pfa <= beta:
        return prev, prev, 0.0
    for pair, t in cand:
        al[t] -= 1
        cur = pfa()
        if cur <= beta:
            return pair, prev, (beta - cur) / (prev_pfa - cur)
        prev, prev_pfa = pair, cur
    raise AssertionError("không tới được: bỏ hết ứng viên thì PFA = 0 ≤ β")


def strat_diff(al, inc, strata, idx, n, W):
    """Hiệu báo động (có − không có `incorrect`) phân tầng (plan bổ sung S3) → (giá trị từng seed, lần rút × seed).

    Mỗi tầng có cả hai nhóm góp hiệu tỷ lệ của nó, trọng số = số run có `incorrect` của tầng; bootstrap tính lại cả tỷ lệ và trọng số
    với trọng số task W[b] (al: seed × run; idx: task của run).
    """
    al = np.atleast_2d(np.asarray(al, float))

    def one(Wm):
        tot, wsum = np.zeros((len(Wm), len(al))), np.zeros((len(Wm), 1))
        for st in np.unique(strata):
            (n1, d1), (n0, d0) = ((Wm @ metrics._by_task(al * m, idx, n).T, Wm @ np.bincount(idx, weights=m.astype(float), minlength=n))
                                  for m in ((strata == st) & inc, (strata == st) & ~inc))
            ok = (d1 > 0) & (d0 > 0)
            with np.errstate(invalid="ignore", divide="ignore"):
                diff = np.where(ok[:, None], n1 / d1[:, None] - n0 / d0[:, None], 0.0)
            w = np.where(ok, d1, 0.0)[:, None]
            tot, wsum = tot + w * diff, wsum + w
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(wsum > 0, tot / wsum, np.nan)

    return one(np.ones((1, n)))[0], one(W)


def interp_at(x, y, target):
    """Nội suy tuyến tính y tại x = target (plan bổ sung S5); NaN khi x không tăng chặt hoặc target nằm ngoài [x₀, x_last]."""
    x = np.asarray(x, float)
    return float(np.interp(target, x, y)) if np.all(np.diff(x) > 0) and x[0] <= target <= x[-1] else math.nan


def detect_before_end(a, tau, T, last=3):
    """Báo động đúng (a ≥ τ) không rơi vào `last` bước cuối (a ≤ T − last); plan sửa bản thảo B §9 (a)."""
    a, tau, T = (np.asarray(x) for x in (a, tau, T))
    return (a > 0) & (a >= tau) & (a <= T - last)


def cluster_ci(vals, groups, reps=2000, seed=0):
    """CI 95% percentile của trung bình `vals` khi rút có hoàn lại cả cụm (`groups`), như CI của R1 trong retest_cmd."""
    vals, groups = np.asarray(vals, float), np.asarray(groups)
    ids, inv = np.unique(groups, return_inverse=True)
    s, n = np.bincount(inv, weights=vals), np.bincount(inv)
    W = metrics.boot_counts(len(ids), reps, seed)
    return tuple(float(x) for x in np.percentile((W @ s) / (W @ n), [2.5, 97.5]))


# ---------- dữ liệu và detector ----------

MAIN = "results/cascade-eval/20261103-013308_seed0"
GSTAR = 0.5
K0_GRID = (1, 2, 3, 5, 8, 12, 16, 20, 25, 30, 40)
Q_GRID = (0.05, 0.1, 0.15, 0.2, 0.24, 0.3, 0.4, 0.5, 0.75)
DRAWS, BOOT = 100, 2000
BETAS = tuple(i / 100 for i in range(1, 21))
MAIN14 = ("M1", "B0", "M1k", "L", "L2", *(f"C{g}" for g in C.GAMMAS), "Grand", "Gper4", f"C{GSTAR}L2")
NEW = ("Gt", "CK", "Lm", "Lcs")
CORE = ("M1", "M1k", "B0", "L", "L2", f"C{GSTAR}")
DEEPSEEK = ("DeepSeek/DeepSeek-V3.2", "DeepSeek/DeepSeekChat")
CS = f"C{GSTAR}"
MAIN5 = (("L", "M1"), (CS, "M1"), ("L", "B0"), (CS, "B0"), (CS, "L"))
P1 = ((CS, "M1k"), ("L", "M1k"), (CS, "Gt"), (CS, "Grand_bar"))
P2 = (("Lm", "L"), ("Lcs", "L"))


def load(model="deepseek-flash"):
    df, allruns = p4_eval.load_runs()
    runs = [r for r in allruns if r["pop"] in ("S", "F+")]
    raw = C.load_scores(model)
    sc = {r["traj_id"]: C.series(raw.get(r["traj_id"], {}), r["T"]) for r in runs}
    preds, pred_sha = C.load_preds()
    ab, ab_sha = C.load_preds(("M1k",), C.P4_ABLATE)
    preds.update(ab)
    pilot = {x.strip() for x in C.PILOT.read_text(encoding="utf-8").splitlines() if x.strip()}
    X = SimpleNamespace(runs=runs, R=p4_eval.Runs(runs), raw=raw, sc=sc, P={t: v[0] for t, v in sc.items()}, preds=preds, pred_sha=pred_sha,
                        ab_sha=ab_sha, model_of=dict(zip(df["traj_id"], df["model"])), pilot=pilot,
                        U=[np.array([tie_u(s, r["traj_id"]) for r in runs]) for s in range(5)])
    X.k0, X.k0_share = gate_rule_time(X)
    X.gk, X.gk_share = gate_rule_m1k(X)
    X.SUB = subsets(X)
    folds = [sorted({r["task_name"] for r in runs if r["fold"] == f}) for f in range(5)]
    pos = [{t: i for i, t in enumerate(fl)} for fl in folds]
    X.ftasks, X.tidx = folds, np.array([pos[r["fold"]][r["task_name"]] for r in runs])
    X.nS = [np.bincount(X.tidx[(X.R.pop == "S") & (np.array([r["fold"] for r in runs]) == f)], minlength=len(folds[f])) for f in range(5)]
    return X


def gate_rule_time(X):
    """k0 của Gt theo quy tắc γ* (plan §4A): 60 run S pilot, tỷ lệ step mở ≤ 25%."""
    T = [r["T"] for r in X.runs if r["traj_id"] in X.pilot and r["pop"] == "S"]
    k0 = pick_k0(T, C.CAP)
    return k0, sum(max(0, t - k0 + 1) for t in T) / sum(T)


def gate_rule_m1k(X):
    """γ_K của cổng M1k (mô tả): như cascade.gamma_cmd, W^{M1k} của split mà run pilot là test."""
    S = [r for r in X.runs if r["traj_id"] in X.pilot and r["pop"] == "S"]
    w = {(s, r["traj_id"]): X.preds[("M1k", s, r["fold"])][r["traj_id"]] for r in S for s in range(5)}
    g = C.pick_gamma(w, C.GAMMAS)
    return g, float((np.concatenate([np.asarray(v) for v in w.values()]) >= g).mean())


def stat_fns(X):
    P, pr = X.P, X.preds
    m1 = lambda s, k, t: pr[("M1", s, k)][t]
    return {"M1": m1, "B0": lambda s, k, t: pr[("B0", s, k)][t], "M1k": lambda s, k, t: pr[("M1k", s, k)][t],
            "L": lambda s, k, t: P[t], "L2": lambda s, k, t: C.l2(P[t]),
            **{f"C{g}": (lambda s, k, t, g=g: C.gated(P[t], m1(s, k, t), g)) for g in C.GAMMAS},
            "Grand": lambda s, k, t: C.gated(P[t], C.rand_w(s, t, len(P[t]), C.RAND_Q), 0.5),
            "Gper4": lambda s, k, t: C.gated(P[t], [float(i % 4 == 0) for i in range(1, len(P[t]) + 1)], 0.5),
            f"C{GSTAR}L2": lambda s, k, t: C.gated_l2(P[t], m1(s, k, t), GSTAR),
            "Gt": lambda s, k, t: time_gate(P[t], X.k0), "CK": lambda s, k, t: C.gated(P[t], pr[("M1k", s, k)][t], X.gk),
            "Lm": lambda s, k, t: lm(P[t]), "Lcs": lambda s, k, t: lcs(P[t]),
            **{f"Gt{k0}": (lambda s, k, t, k0=k0: time_gate(P[t], k0)) for k0 in K0_GRID},
            **{f"CK{g}": (lambda s, k, t, g=g: C.gated(P[t], pr[("M1k", s, k)][t], g)) for g in C.GAMMAS}}


def slow(X, fns, names):
    """Đường tham chiếu: đúng vòng lặp của cascade.evaluate (p3.calibrate, cascade.alarm) → OUT, TH, số lời gọi mỗi run."""
    runs, R = X.runs, X.R
    OUT, TH, CALLS = {}, {}, {}
    for m in names:
        stat = fns[m]
        for alpha in p3.ALPHAS:
            O = []
            for s in range(5):
                a, n = np.zeros(len(runs), np.int64), np.zeros(len(runs), np.int64)
                for k in range(5):
                    cal = [r for r in runs if r["fold"] == (k + 1) % 5 and r["pop"] == "S"]
                    st = {r["traj_id"]: stat(s, k, r["traj_id"]) for r in cal}
                    for ag in p3.AGENTS:
                        TH[(m, s, k, ag, alpha)] = p3.calibrate([r for r in cal if r["agent"] == ag], st, s, alpha, k)
                    for r in runs:
                        if r["fold"] == k:
                            i, t = R.pos[r["traj_id"]], r["traj_id"]
                            x = stat(s, k, t)
                            a[i] = C.alarm(x, tie_u(s, t), TH[(m, s, k, r["agent"], alpha)][0])
                            n[i] = sum(1 for v in x[:a[i] or len(x)] if v >= 0)
                O.append((a, np.zeros(len(runs), bool), np.zeros(len(runs), np.int64)))
                CALLS[(m, alpha, s)] = n
            OUT[(m, alpha)] = O
    return OUT, TH, CALLS


def subsets(X, key=lambda r: r["agent"]):
    """Theo split k: run thuộc fold test k và run S của fold hiệu chỉnh k+1, nối liền; chỉ số run test theo nhóm hiệu chỉnh (mặc định scaffold);
    run S hiệu chỉnh đã rút theo seed."""
    out, groups = {}, sorted({key(r) for r in X.runs})
    for k in range(5):
        c = (k + 1) % 5
        idx = np.array([i for i, r in enumerate(X.runs) if r["fold"] == k or (r["fold"] == c and r["pop"] == "S")])  # thống kê M1 chỉ có cho vai trò test và hiệu chỉnh
        loc = {int(i): j for j, i in enumerate(idx)}
        T = X.R.T[idx]
        test = {g: np.array([j for j, i in enumerate(idx) if X.runs[i]["fold"] == k and key(X.runs[i]) == g], np.int64) for g in groups}
        cal = {}
        for g in groups:
            pool = [(r["traj_id"], r["task_name"]) for r in X.runs if r["fold"] == c and r["pop"] == "S" and key(r) == g]
            for s in range(5):
                cal[(s, g)] = np.array(sorted(loc[X.R.pos[t]] for t in one_run_per_task(pool, s)), np.int64)
        out[k] = SimpleNamespace(idx=idx, T=T, tau=np.where(X.R.pop[idx] == "F+", X.R.tau[idx], 1), starts=np.concatenate([[0], np.cumsum(T)[:-1]]),
                                 test=test, alltest=np.concatenate(list(test.values())), cal=cal)
    return out


def flats(X, stat):
    """flat_of(s, k): thống kê nối liền của các run trong SUB[k]."""
    return lambda s, k: np.concatenate([np.asarray(stat(s, k, X.runs[i]["traj_id"]), float) for i in X.SUB[k].idx])


def fast_alarm(X, flat_of, s, alpha, sub=None):
    """Như slow() cho một seed, vector hóa → (a, số lời gọi) theo thứ tự run; sub = subsets(X, key) để hiệu chỉnh theo nhóm khác scaffold."""
    a, calls = np.zeros(len(X.runs), np.int64), np.zeros(len(X.runs), np.int64)
    for k in range(5):
        sb = (sub or X.SUB)[k]
        x = flat_of(s, k)
        M, u = np.maximum.reduceat(x, sb.starts), X.U[s][sb.idx]
        h, uh = np.full(len(sb.idx), INF), np.ones(len(sb.idx))
        for g in sb.test:
            c = sb.cal[(s, g)]
            h[sb.test[g]], uh[sb.test[g]] = conformal_threshold(list(zip(M[c].tolist(), u[c].tolist())), alpha)
        al = flat_alarm(x, sb.starts, sb.T, u, h, uh)
        t = sb.alltest
        a[sb.idx[t]], calls[sb.idx[t]] = al[t], flat_calls(x, sb.starts, sb.T, al)[t]
    return a, calls


def point(X, a, calls=None):
    """(phát hiện, PFA theo task, lời gọi/run S, lời gọi/run F⁺) của một seed — như p4_eval.f_rows/s_rows (điểm, không CI)."""
    R = X.R
    fp, sp = R.pop == "F+", R.pop == "S"
    det = float(((a > 0) & (a >= R.tau))[fp].mean())
    al = (a > 0)[sp].astype(float)
    names, inv = np.unique(R.task[sp], return_inverse=True)
    pfa = float((np.bincount(inv, weights=al) / np.bincount(inv)).mean())
    return det, pfa, (None if calls is None else float(calls[sp].mean())), (None if calls is None else float(calls[fp].mean()))


def boot_counts_folds(X, B=BOOT, seed=0):
    """Bootstrap tính lại calibration (plan §4E): trong mỗi fold rút lại task có hoàn lại, cỡ fold giữ nguyên → W[f] (lần rút × task)."""
    rng = np.random.default_rng(seed)
    out = []
    for f in range(5):
        n = len(X.ftasks[f])
        idx = rng.integers(0, n, size=(B, n))
        out.append(np.stack([np.bincount(r, minlength=n) for r in idx]).astype(float))
    return out


def boot_seed(X, flat_of, Wf, alpha, s, sub=None, last=None):
    """Một seed: ở mỗi lần rút, ngưỡng tính lại từ run S hiệu chỉnh (lặp theo số lần task được rút) → (phát hiện, PFA theo task) theo lần rút.

    sub = subsets(X, key): hiệu chỉnh theo nhóm khác scaffold; last (theo run): chỉ tính phát hiện có a ≤ T − last, ngưỡng và PFA giữ nguyên
    (credit-only, plans/2026-11-04-robustness-grid.md §4).
    """
    R, B = X.R, len(Wf[0])
    num, den, pnum, pden = np.zeros(B), np.zeros(B), np.zeros(B), np.zeros(B)
    for k in range(5):
        sb, c_f = (sub or X.SUB)[k], (k + 1) % 5
        x = flat_of(s, k)
        pre, post, M = flat_prepost(x, sb.starts, sb.T, sb.tau)
        postf = post if last is None else flat_prepost(mask_last(x, sb.starts, sb.T, last[sb.idx]), sb.starts, sb.T, sb.tau)[1]  # chỉ cho F⁺
        u = X.U[s][sb.idx]
        A = np.zeros((B, len(X.ftasks[k])))
        for g, te in sb.test.items():
            c = sb.cal[(s, g)]
            c = c[np.lexsort((u[c], M[c]))]
            h, uh = wthreshold(list(zip(M[c].tolist(), u[c].tolist())), Wf[c_f][:, X.tidx[sb.idx[c]]], alpha)
            h, uh = h[:, None], uh[:, None]
            F, S = te[R.pop[sb.idx[te]] == "F+"], te[R.pop[sb.idx[te]] == "S"]
            d = ~exceed(pre[F], u[F], h, uh) & exceed(postf[F], u[F], h, uh)
            w = Wf[k][:, X.tidx[sb.idx[F]]]
            num, den = num + (d * w).sum(1), den + w.sum(1)
            oh = np.zeros((len(S), len(X.ftasks[k])))
            oh[np.arange(len(S)), X.tidx[sb.idx[S]]] = 1
            A += exceed(post[S], u[S], h, uh).astype(float) @ oh
        st = np.flatnonzero(X.nS[k])
        pnum, pden = pnum + (Wf[k][:, st] * A[:, st] / X.nS[k][st]).sum(1), pden + Wf[k][:, st].sum(1)
    return num / den, pnum / pden


def oracle_seed(X, flat_of, s, betas, sub=None):
    """Oracle khớp PFA đúng β trong từng ô (seed, fold test, nhóm của sub; mặc định scaffold) → {β: (phát hiện, PFA theo task gộp)};
    kỳ vọng theo trộn ngẫu nhiên."""
    R = X.R
    dsum = {b: np.zeros(len(X.runs)) for b in betas}
    asum = {b: np.zeros(len(X.runs)) for b in betas}
    for k in range(5):
        sb = (sub or X.SUB)[k]
        pre, post, _ = flat_prepost(flat_of(s, k), sb.starts, sb.T, sb.tau)
        u = X.U[s][sb.idx]
        for te in sb.test.values():
            F, S = te[R.pop[sb.idx[te]] == "F+"], te[R.pop[sb.idx[te]] == "S"]
            mplus = [None if math.isnan(v) else v for v in post[S].tolist()]
            for b in betas:
                ta, tb, lam = exact_oracle(mplus, u[S].tolist(), R.task[sb.idx[S]].tolist(), b)
                det = lambda t: (~exceed(pre[F], u[F], *t) & exceed(post[F], u[F], *t)).astype(float)
                al = lambda t: exceed(post[S], u[S], *t).astype(float)
                dsum[b][sb.idx[F]] = (1 - lam) * det(ta) + lam * det(tb)
                asum[b][sb.idx[S]] = (1 - lam) * al(ta) + lam * al(tb)
    fp, sp = R.pop == "F+", R.pop == "S"
    _, inv = np.unique(R.task[sp], return_inverse=True)
    return {b: (float(dsum[b][fp].mean()), float((np.bincount(inv, weights=asum[b][sp]) / np.bincount(inv)).mean())) for b in betas}


# ---------- tự kiểm (plan DoD 1, bước 2) ----------

def main_selfcheck(X, OUT, CALLS):
    """Đường tham chiếu phải tái tạo run chính: detect, premature, missed, pfa_run, pfa_task (phạm vi all) và lời gọi/run, sai lệch ≤ 1e-9."""
    t, R = p4_eval._table(MAIN), X.R
    cs, cf = (p4_eval.cell(R, R.pop == p) for p in ("S", "F+"))
    got, ref = {}, {}
    for m in MAIN14:
        for alpha in p3.ALPHAS:
            O = OUT[(m, alpha)]
            for r_ in p4_eval.s_rows("metric", m, "all", alpha, O, R, cs, names=("pfa_run", "pfa_task")) + \
                      p4_eval.f_rows("metric", m, "all", alpha, O, R, cf, names=("detect", "premature", "missed")):
                got[(m, alpha, r_["metric"])] = r_["mean"]
            if m not in C.NO_LLM:
                for pop in ("S", "F+"):
                    got[(m, alpha, f"calls_{pop}")] = float(np.mean([CALLS[(m, alpha, s)][R.pop == pop].mean() for s in range(5)]))
    for r in t.itertuples(index=False):
        if r.method in MAIN14 and r.section == "metric" and r.scope == "all" and r.metric in ("detect", "premature", "missed", "pfa_run", "pfa_task"):
            ref[(r.method, float(r.alpha), r.metric)] = float(r.mean)
        elif r.method in MAIN14 and r.section == "cost":
            ref[(r.method, float(r.alpha), f"calls_{r.pop}")] = float(r.calls_per_run)
    bad = {k: (ref.get(k), got.get(k)) for k in set(ref) | set(got) if k not in ref or k not in got or abs(ref[k] - got[k]) > 1e-9}
    if bad:
        raise RuntimeError(f"không tái tạo được run chính: {sorted(bad.items())[:10]} … ({len(bad)} khóa)")
    return len(ref), max(abs(ref[k] - got[k]) for k in ref)


def fast_selfcheck(X, fns, OUT, CALLS, names):
    """Đường vector hóa phải cho đúng a và số lời gọi của đường tham chiếu, mọi run, seed, α."""
    for m in names:
        fo = flats(X, fns[m])
        for alpha in p3.ALPHAS:
            for s in range(5):
                a, calls = fast_alarm(X, fo, s, alpha)
                if not (np.array_equal(a, OUT[(m, alpha)][s][0]) and np.array_equal(calls, CALLS[(m, alpha, s)])):
                    raise RuntimeError(f"đường vector hóa lệch: {m} α={alpha} seed {s}")
    return len(names)


def boot_identity(X, fns, OUT, names):
    """Bootstrap với ma trận đếm toàn 1 phải trả đúng phát hiện và PFA theo task của từng seed."""
    W1 = [np.ones((1, len(X.ftasks[f]))) for f in range(5)]
    for m in names:
        fo = flats(X, fns[m])
        for alpha in p3.ALPHAS:
            for s in range(5):
                d, p = boot_seed(X, fo, W1, alpha, s)
                det, pfa, _, _ = point(X, OUT[(m, alpha)][s][0])
                if abs(d[0] - det) > 1e-12 or abs(p[0] - pfa) > 1e-12:
                    raise RuntimeError(f"bootstrap đồng nhất lệch: {m} α={alpha} seed {s}: {d[0]} vs {det}, {p[0]} vs {pfa}")
    return len(names)


def check():
    """Bước 2 của plan: tự kiểm trên dữ liệu thật và đo thời gian; không ghi run."""
    t0 = time.time()
    X = load()
    fns = stat_fns(X)
    print(f"nạp {time.time() - t0:.0f}s; k0 = {X.k0} (mở {X.k0_share:.3f}), γ_K = {X.gk} (mở {X.gk_share:.3f})", flush=True)
    names = MAIN14 + NEW
    t1 = time.time()
    OUT, TH, CALLS = slow(X, fns, names)
    print(f"đường tham chiếu {len(names)} detector: {time.time() - t1:.0f}s", flush=True)
    print("tái tạo run chính (số khóa, lệch lớn nhất):", main_selfcheck(X, OUT, CALLS), flush=True)
    t1 = time.time()
    print("đường vector hóa khớp:", fast_selfcheck(X, fns, OUT, CALLS, names), f"detector, {time.time() - t1:.0f}s", flush=True)
    print("bootstrap đồng nhất khớp:", boot_identity(X, fns, OUT, CORE + ("Gt", "Lm", "Lcs")), "detector", flush=True)
    t1 = time.time()
    us = [np.array(rand_u(0, 1, r["traj_id"], r["T"])) for r in X.runs]
    t_hash = time.time() - t1
    LF = {k: np.concatenate([np.asarray(X.P[X.runs[i]["traj_id"]], float) for i in X.SUB[k].idx]) for k in range(5)}
    FU = {k: np.concatenate([us[i] for i in X.SUB[k].idx]) for k in range(5)}
    t1 = time.time()
    for q in Q_GRID:
        for alpha in p3.ALPHAS:
            fast_alarm(X, lambda s_, k: np.where(FU[k] < q, LF[k], -1.0), 0, alpha)
    t_draw = time.time() - t1
    Wf = boot_counts_folds(X, B=50)
    t1 = time.time()
    boot_seed(X, flats(X, fns[CS]), Wf, 0.1, 0)
    t_boot = (time.time() - t1) * BOOT / 50
    t1 = time.time()
    oracle_seed(X, flats(X, fns["L"]), 0, BETAS)
    t_or = time.time() - t1
    est = 5 * DRAWS * (t_hash + t_draw) + (5 * DRAWS * 2 + 5 * 2 * 9) * t_boot + 5 * 9 * t_or
    print(f"thời gian: băm U {t_hash:.1f}s, 1 lần rút × 9 q × 2 α {t_draw:.1f}s, boot_seed (B={BOOT}) {t_boot:.1f}s, oracle 1 seed {t_or:.1f}s → ước toàn bộ ≈ {est / 60:.0f} phút",
          flush=True)


# ---------- các hàng của run cascade-post (plan §4A–§4G) ----------

def metric_rows(X, OUT, CALLS, names):
    R, rows = X.R, []
    for scope in ("all", *p3.AGENTS):
        sm = R.scope(scope)
        cs, cf = (p4_eval.cell(R, sm & (R.pop == p)) for p in ("S", "F+"))
        for m in names:
            for alpha in p3.ALPHAS:
                O = OUT[(m, alpha)]
                rows += p4_eval.s_rows("metric", m, scope, alpha, O, R, cs, names=("pfa_run", "pfa_task"))
                rows += p4_eval.f_rows("metric", m, scope, alpha, O, R, cf, names=("detect", "premature", "missed", "edd_median", "last_step"))
                if scope == "all" and m not in C.NO_LLM:
                    rows += [{"section": "calls", "method": m, "scope": "all", "alpha": alpha, "metric": f"calls_{pop}",
                              "mean": float(np.mean([CALLS[(m, alpha, s)][R.pop == pop].mean() for s in range(5)]))} for pop in ("S", "F+")]
    return rows


def group_masks(X):
    R = X.R
    model = np.array([X.model_of[r["traj_id"]] for r in X.runs])
    g = {"SWE": R.bench == "SWE", "TB": R.bench == "TB", "provider:deepseek": np.isin(model, DEEPSEEK), "provider:other": ~np.isin(model, DEEPSEEK)}
    g.update({f"model:{m}": model == m for m in sorted(set(model))})
    return g


def subgroup_rows(X, OUT, names, masks=None):
    R, rows = X.R, []
    for scope, sm in (masks or group_masks(X)).items():
        cs, cf = (p4_eval.cell(R, sm & (R.pop == p)) for p in ("S", "F+"))
        for m in names:
            for alpha in p3.ALPHAS:
                rows += p4_eval.s_rows("subgroup", m, scope, alpha, OUT[(m, alpha)], R, cs, names=("pfa_task",)) if cs["n"] else []
                rows += p4_eval.f_rows("subgroup", m, scope, alpha, OUT[(m, alpha)], R, cf, names=("detect",)) if cf["n"] else []
    return rows


def label_rows(X, OUT, names):
    """Plan §4D (X8, D5): run S có / không có bước `incorrect`: PFA của từng detector; tỷ lệ max p = 100 (điểm LLM)."""
    R, rows = X.R, []
    sp = R.pop == "S"
    for scope, sm in (("S_no_incorrect", sp & R.s0), ("S_with_incorrect", sp & ~R.s0)):
        c = p4_eval.cell(R, sm)
        for m in names:
            for alpha in p3.ALPHAS:
                rows += p4_eval.s_rows("labels", m, scope, alpha, OUT[(m, alpha)], R, c, names=("pfa_run", "pfa_task"))
        rows.append({"section": "labels", "method": "L", "scope": scope, "metric": "max100_share", "n_runs": int(sm.sum()),
                     "mean": float(np.mean([max(X.P[X.runs[i]["traj_id"]]) == 100 for i in np.flatnonzero(sm)]))})
    return rows


def timing_rows(X, OUT, names):
    """Plan §4G: vị trí báo động trên run F⁺ được phát hiện; phần run tiết kiệm được (§4E); phân phối τ/T."""
    R, rows = X.R, []
    c = p4_eval.cell(R, R.pop == "F+")
    ix, idx, n, W = c["ix"], c["idx"], c["n"], c["W"]
    tau, T = R.tau[ix], R.T[ix]
    for m in names:
        for alpha in p3.ALPHAS:
            a = np.stack([o[0][ix] for o in OUT[(m, alpha)]])
            det = (a > 0) & (a >= tau)
            rel = (a - tau) / (T - tau + 1)
            rows.append(p4_eval.row("timing", m, "all", alpha, "near_end_share", *metrics.ratio(det & (a >= T - 2), det, idx, n, W), c=c))
            rows.append(p4_eval.row("timing", m, "all", alpha, "rel_pos_median", *metrics.quantile(rel, det, idx, W, 50), c=c))
            rows.append(p4_eval.row("timing", m, "all", alpha, "rel_pos_iqr", *metrics.iqr(rel, det, idx, W), c=c))
            v = np.where(det, (T - a) / T, 0.0)
            rows.append(p4_eval.row("saved", m, "all", alpha, "post_alarm_share", *metrics.ratio(v, np.ones_like(v), idx, n, W), c=c))
    r = tau / T
    rows += [{"section": "timing", "method": "", "scope": "all", "metric": k, "mean": float(v), "n_runs": len(ix)} for k, v in
             (("tau_over_T_median", np.median(r)), ("tau_over_T_q25", np.quantile(r, 0.25)), ("tau_over_T_q75", np.quantile(r, 0.75)),
              ("tau_eq_T_share", np.mean(tau == T)), ("tau_eq_1_share", np.mean(tau == 1)))]
    return rows


def det_frac(X, a_list):
    """f_r: tỷ lệ (seed, lần rút) phát hiện được run r (a ≥ τ)."""
    return np.mean([(a > 0) & (a >= X.R.tau) for a in a_list], axis=0)


def family_rows(X, Fr, pairs, alpha, fam):
    """Họ hậu nghiệm (plan §4J): hoán vị đổi dấu theo task, p hai phía, Holm trong họ — như cascade.test_rows."""
    R = X.R
    fp = R.pop == "F+"
    tasks = sorted(set(R.task[fp].tolist()))
    tpos, E, c, rows = {t: i for i, t in enumerate(tasks)}, metrics.sign_matrix(len(tasks)), p4_eval.cell(R, fp), []
    for m, ref in pairs:
        d = (Fr[(m, alpha)] - Fr[(ref, alpha)])[c["ix"]]
        D = np.zeros(len(tasks))
        np.add.at(D, [tpos[t] for t in R.task[c["ix"]]], d)
        stat, p = metrics.perm_test(D, E)
        rows.append(p4_eval.row("test_post", m, "all", alpha, "delta_detect", *metrics.ratio(d[None], np.ones((1, len(d))), c["idx"], c["n"], c["W"]),
                                c=c, ref=ref, family=f"{fam} alpha={alpha}", stat=stat, p=p))
    for r_, ph in zip(rows, metrics.holm([r_["p"] for r_ in rows])):
        r_["p_holm"] = ph
    return rows


def scaffold_split_rows(X, Fr, pairs):
    """P1 tách theo scaffold (mô tả, X2): Δ phát hiện kèm CI bootstrap theo task."""
    R, rows = X.R, []
    for ag in p3.AGENTS:
        c = p4_eval.cell(R, (R.pop == "F+") & (R.agent == ag))
        for alpha in p3.ALPHAS:
            for m, ref in pairs:
                d = (Fr[(m, alpha)] - Fr[(ref, alpha)])[c["ix"]]
                rows.append(p4_eval.row("p1_scaffold", m, ag, alpha, "delta_detect",
                                        *metrics.ratio(d[None], np.ones((1, len(d))), c["idx"], c["n"], c["W"]), c=c, ref=ref))
    return rows


def frontier_rows(X, fns):
    """Đường lời gọi–phát hiện (mô tả) của các cổng tất định: C_γ, Gper4, Gt theo k0, cổng M1k theo γ."""
    rows = []
    for m in (*(f"C{g}" for g in C.GAMMAS), "Gper4", *(f"Gt{k0}" for k0 in K0_GRID), *(f"CK{g}" for g in C.GAMMAS)):
        fo = flats(X, fns[m])
        for alpha in p3.ALPHAS:
            v = np.array([point(X, *fast_alarm(X, fo, s, alpha)) for s in range(5)], float)
            rows.append({"section": "frontier", "method": m, "scope": "all", "alpha": alpha, "detect": v[:, 0].mean(), "pfa_task": v[:, 1].mean(),
                         "calls_S": v[:, 2].mean(), "calls_F+": v[:, 3].mean()})
    return rows


def grand_loop(X, OUT, Wf):
    """Cổng ngẫu nhiên (plan §4B): 100 lần rút × 9 q × 5 seed × 2 α; ở q = 0,24 thêm f_r và bootstrap tính lại calibration của Grand̄."""
    LF = {k: np.concatenate([np.asarray(X.P[X.runs[i]["traj_id"]], float) for i in X.SUB[k].idx]) for k in range(5)}
    res = defaultdict(list)
    a24 = {alpha: [] for alpha in p3.ALPHAS}
    bd = {alpha: np.zeros((5, len(Wf[0]))) for alpha in p3.ALPHAS}
    bp = {alpha: np.zeros((5, len(Wf[0]))) for alpha in p3.ALPHAS}
    for s in range(5):
        for d in range(DRAWS):
            us = [np.array(rand_u(s, d, r["traj_id"], r["T"])) for r in X.runs]
            FU = {k: np.concatenate([us[i] for i in X.SUB[k].idx]) for k in range(5)}
            for q in Q_GRID:
                fo = lambda s_, k, q=q: np.where(FU[k] < q, LF[k], -1.0)
                for alpha in p3.ALPHAS:
                    a, calls = fast_alarm(X, fo, s, alpha)
                    res[(q, alpha)].append((s, d, *point(X, a, calls)))
                    if q == C.RAND_Q:
                        if d == 0 and not np.array_equal(a, OUT[("Grand", alpha)][s][0]):
                            raise RuntimeError(f"lần rút 0 không trùng Grand của run chính (α={alpha}, seed {s})")
                        a24[alpha].append(a)
                        x, y = boot_seed(X, fo, Wf, alpha, s)
                        bd[alpha][s] += x / DRAWS
                        bp[alpha][s] += y / DRAWS
        print(f"cổng ngẫu nhiên: xong seed {s}", flush=True)
    rows = []
    for (q, alpha), v in sorted(res.items()):
        v = np.array(v, float)
        per_draw = np.array([v[v[:, 1] == d][:, 2:].mean(0) for d in range(DRAWS)])  # trung bình qua seed, theo lần rút
        lo, hi = np.percentile(per_draw, [2.5, 97.5], axis=0)
        rows.append({"section": "frontier", "method": f"Grand{q}", "scope": "all", "alpha": alpha, "detect": per_draw[:, 0].mean(),
                     "pfa_task": per_draw[:, 1].mean(), "calls_S": per_draw[:, 2].mean(), "calls_F+": per_draw[:, 3].mean(),
                     "detect_draw_lo": lo[0], "detect_draw_hi": hi[0], "n_draws": DRAWS})
    return rows, {alpha: det_frac(X, a24[alpha]) for alpha in p3.ALPHAS}, bd, bp


def recal_rows(B_det, B_pfa, P_det, P_pfa, contrasts):
    """Plan §4E: CI 95% percentile (bootstrap tính lại calibration) của phát hiện, PFA theo task và Δ phát hiện; trung bình qua 5 seed."""
    rows = []
    for (m, alpha), b in sorted(B_det.items()):
        for metric, pt, bb in (("detect", P_det[(m, alpha)], b), ("pfa_task", P_pfa[(m, alpha)], B_pfa[(m, alpha)])):
            lo, hi = np.percentile(bb.mean(0), [2.5, 97.5])
            rows.append({"section": "recal", "method": m, "scope": "all", "alpha": alpha, "metric": metric, "mean": pt, "lo": lo, "hi": hi})
    for alpha in p3.ALPHAS:
        for m, ref in contrasts:
            lo, hi = np.percentile((B_det[(m, alpha)] - B_det[(ref, alpha)]).mean(0), [2.5, 97.5])
            rows.append({"section": "recal", "method": m, "ref": ref, "scope": "all", "alpha": alpha, "metric": "delta_detect",
                         "mean": P_det[(m, alpha)] - P_det[(ref, alpha)], "lo": lo, "hi": hi})
    return rows


def run_all():
    started = p3._now()
    X = load()
    fns = stat_fns(X)
    names = MAIN14 + NEW
    OUT, TH, CALLS = slow(X, fns, names)
    n_ref, max_diff = main_selfcheck(X, OUT, CALLS)
    fast_selfcheck(X, fns, OUT, CALLS, names)
    RECAL = CORE + ("Gt", "Lm", "Lcs")
    boot_identity(X, fns, OUT, RECAL)
    print("tự kiểm xong", flush=True)
    rows = [{"section": "selfcheck", "metric": "main_run_keys", "mean": n_ref}, {"section": "selfcheck", "metric": "main_run_max_abs_diff", "mean": max_diff},
            {"section": "gate_rule", "method": "Gt", "metric": "k0", "mean": X.k0, "open_share_pilot_S": X.k0_share},
            {"section": "gate_rule", "method": "CK", "metric": "gamma", "mean": X.gk, "open_share_pilot_S": X.gk_share}]
    rows += metric_rows(X, OUT, CALLS, names)
    rows += subgroup_rows(X, OUT, CORE + ("Gt",))
    rows += label_rows(X, OUT, CORE + ("Gt", "Lm", "Lcs"))
    rows += timing_rows(X, OUT, CORE + ("Gt", "Lm", "Lcs"))
    rows += p4_eval.expected_section(X.runs, TH)
    rows += frontier_rows(X, fns)
    print("frontier xong", flush=True)
    Wf = boot_counts_folds(X)
    g_rows, g_fr, g_bd, g_bp = grand_loop(X, OUT, Wf)
    rows += g_rows
    Fr = {(m, alpha): det_frac(X, [o[0] for o in OUT[(m, alpha)]]) for m in names for alpha in p3.ALPHAS}
    Fr.update({("Grand_bar", alpha): g_fr[alpha] for alpha in p3.ALPHAS})
    for alpha in p3.ALPHAS:
        rows += family_rows(X, Fr, P1, alpha, "P1") + family_rows(X, Fr, P2, alpha, "P2")
    rows += scaffold_split_rows(X, Fr, P1)
    B_det, B_pfa, P_det, P_pfa = {}, {}, {}, {}
    for m in RECAL:
        fo = flats(X, fns[m])
        for alpha in p3.ALPHAS:
            bb = [boot_seed(X, fo, Wf, alpha, s) for s in range(5)]
            B_det[(m, alpha)], B_pfa[(m, alpha)] = np.stack([x for x, _ in bb]), np.stack([y for _, y in bb])
            pt = np.array([point(X, o[0])[:2] for o in OUT[(m, alpha)]])
            P_det[(m, alpha)], P_pfa[(m, alpha)] = float(pt[:, 0].mean()), float(pt[:, 1].mean())
    for alpha in p3.ALPHAS:
        g = [r_ for r_ in g_rows if r_["method"] == f"Grand{C.RAND_Q}" and r_["alpha"] == alpha][0]
        B_det[("Grand_bar", alpha)], B_pfa[("Grand_bar", alpha)] = g_bd[alpha], g_bp[alpha]
        P_det[("Grand_bar", alpha)], P_pfa[("Grand_bar", alpha)] = g["detect"], g["pfa_task"]
    rows += recal_rows(B_det, B_pfa, P_det, P_pfa, MAIN5 + P1 + P2)
    print("bootstrap tính lại calibration xong", flush=True)
    for m in RECAL:
        fo = flats(X, fns[m])
        orc = [oracle_seed(X, fo, s, BETAS) for s in range(5)]
        rows += [{"section": "oracle_exact", "method": m, "scope": "all", "alpha": b, "detect": float(np.mean([o[b][0] for o in orc])),
                  "pfa_task": float(np.mean([o[b][1] for o in orc]))} for b in BETAS]
    params = {"plan": "plans/2026-11-03-post-review-analyses.md", "main_run": MAIN, "model": "deepseek-flash", "prompt": C.PROMPT_VERSION,
              "gamma_star": GSTAR, "k0": X.k0, "k0_open_share": X.k0_share, "gamma_K": X.gk, "gamma_K_open_share": X.gk_share, "cap": C.CAP,
              "k0_grid": K0_GRID, "q_grid": Q_GRID, "q_star": C.RAND_Q, "draws": DRAWS, "boot_reps": BOOT, "boot_seed": 0, "betas": BETAS,
              "families": {"P1": P1, "P2": P2}, "selfcheck_keys": n_ref, "selfcheck_max_abs_diff": max_diff,
              "scores": str(C.out_path("deepseek-flash")), "scores_sha256": p3.sha256(C.out_path("deepseek-flash")),
              "p3_predictions_sha256": X.pred_sha, "p4_ablate_predictions_sha256": X.ab_sha, "n_runs": len(X.runs)}
    res = p3.write_run("cascade-post", rows, params, started, p3.ROOT / "results", extra=["qcd/cascade_post.py", "qcd/cascade.py"])
    print("→", res)


# ---------- run bổ sung cho các số [KTP] (plans/2026-11-03-ktp-supplement.md) ----------

POST = "results/cascade-post/20261103-162445_seed0"
SUPP = ("M1", "M1k", "B0", "L", "L2", CS, "Gt")
MINI = "mini-SWE-agent"


def supp_cmd():
    """S1–S6 của plan bổ sung → results/cascade-supp. Tự kiểm với run cascade-post trước khi ghi; lệch thì dừng."""
    started = p3._now()
    X = load()
    fns = stat_fns(X)
    OUT, TH, _ = slow(X, fns, SUPP)
    R, rows = X.R, []
    post = p4_eval._table(POST)
    num = lambda v: float(v) if v != "" else math.nan
    post["a"] = post.alpha.map(num)
    sp, fp = R.pop == "S", R.pop == "F+"
    fold = np.array([r["fold"] for r in X.runs])
    one = lambda sec, ag, metric, v, alpha=None, **kw: rows.append({"section": sec, "method": "Gt", "scope": ag, "alpha": alpha, "metric": metric,
                                                                    "mean": v, **kw})
    # S1: cổng thời gian theo scaffold
    for ag in p3.AGENTS:
        m = sp & (R.agent == ag)
        T = R.T[m]
        Tp = [r["T"] for r in X.runs if r["traj_id"] in X.pilot and r["pop"] == "S" and r["agent"] == ag]
        k0a = pick_k0(Tp, C.CAP)
        c05 = [sum(sum(1 for v in fns[CS](s, fold[i], X.runs[i]["traj_id"]) if v >= 0) for i in np.flatnonzero(m)) / T.sum() for s in range(5)]
        for metric, v in (("open_share_S_Gt", np.maximum(0, T - X.k0 + 1).sum() / T.sum()), ("open_share_S_C0.5", np.mean(c05)),
                          ("T_median_S", np.median(T)), ("T_ge_k0_share_S", np.mean(T >= X.k0)), ("k0_scaffold_pilot", k0a),
                          ("k0_scaffold_open_share_pilot", sum(max(0, t - k0a + 1) for t in Tp) / sum(Tp))):
            one("gt_scaffold", ag, metric, float(v), n_runs=int(m.sum()))
        for alpha in p3.ALPHAS:
            hs = [TH[("Gt", s, k, ag, alpha)][0][0] for s in range(5) for k in range(5)]
            for metric, h in (("h_neg1_cells", -1.0), ("h_100_cells", 100.0), ("h_inf_cells", INF)):
                one("gt_scaffold", ag, metric, sum(x == h for x in hs), alpha, n_cells=len(hs))
            a = np.stack([o[0] for o in OUT[("Gt", alpha)]])[:, R.agent == ag]
            a = a[a > 0]
            one("gt_scaffold", ag, "alarm_at_k0_share", float(np.mean(a == X.k0)) if a.size else math.nan, alpha, n_alarms=int(a.size))
    # S2: Δ(C₀.₅ − Gt) khi bỏ mini-SWE-agent
    Fr = {(m, alpha): det_frac(X, [o[0] for o in OUT[(m, alpha)]]) for m in (CS, "Gt") for alpha in p3.ALPHAS}
    for alpha in p3.ALPHAS:
        d = Fr[(CS, alpha)] - Fr[("Gt", alpha)]
        ref = post[(post.section == "test_post") & (post.method == CS) & (post.ref == "Gt") & (post.a == alpha)]
        if len(ref) != 1 or abs(d[fp].mean() - float(ref["mean"].iloc[0])) > 1e-12:
            raise RuntimeError(f"Δ(C0.5 − Gt) gộp không trùng cascade-post (α={alpha})")
        c = p4_eval.cell(R, fp & (R.agent != MINI))
        dc = d[c["ix"]][None]
        rows.append(p4_eval.row("gt_delta", CS, f"excl:{MINI}", alpha, "delta_detect", *metrics.ratio(dc, np.ones_like(dc), c["idx"], c["n"], c["W"]),
                                c=c, ref="Gt"))
        rows.append({"section": "gt_delta", "method": CS, "ref": "Gt", "scope": MINI, "alpha": alpha, "metric": "mini_share",
                     "mean": float(d[fp & (R.agent == MINI)].sum() / d[fp].sum())})
    # S3: hiệu ứng nhãn phân tầng theo scaffold × tứ phân vị T
    c = p4_eval.cell(R, sp)
    ix = c["ix"]
    inc = ~R.s0[ix]
    strata = np.zeros(len(ix), np.int64)
    for j, ag in enumerate(p3.AGENTS):
        m = R.agent[ix] == ag
        strata[m] = 4 * j + np.searchsorted(np.quantile(R.T[ix][m], [0.25, 0.5, 0.75]), R.T[ix][m], side="right")
        for g, gm in (("S_with_incorrect", inc), ("S_no_incorrect", ~inc)):
            rows.append({"section": "labels_T", "scope": ag, "metric": f"T_median_{g}", "mean": float(np.median(R.T[ix][m & gm])), "n_runs": int((m & gm).sum())})
    for m_ in ("M1", "M1k", "B0", "L", CS):
        for alpha in p3.ALPHAS:
            al = np.stack([(o[0] > 0)[ix] for o in OUT[(m_, alpha)]]).astype(float)
            raw = strat_diff(al, inc, np.zeros(len(ix), np.int64), c["idx"], c["n"], c["W"])
            lab = post[(post.section == "labels") & (post.method == m_) & (post.metric == "pfa_run") & (post.a == alpha)]
            ref = {s: float(v) for s, v in zip(lab.scope, lab["mean"])}
            if abs(raw[0].mean() - (ref["S_with_incorrect"] - ref["S_no_incorrect"])) > 1e-12:
                raise RuntimeError(f"hiệu nhãn thô không trùng cascade-post ({m_}, α={alpha})")
            rows.append(p4_eval.row("labels_strat", m_, "S", alpha, "diff_raw", *raw, c=c))
            rows.append(p4_eval.row("labels_strat", m_, "S", alpha, "diff_strat", *strat_diff(al, inc, strata, c["idx"], c["n"], c["W"]), c=c))
    # S4: backbone trong TB; thành phần run theo backbone × họ task
    model = np.array([X.model_of[r["traj_id"]] for r in X.runs])
    rows += subgroup_rows(X, OUT, ("M1", "M1k", "B0", "L", "L2", CS), {f"TB&model:{m}": (R.bench == "TB") & (model == m) for m in sorted(set(model))})
    rows += [{"section": "composition", "scope": f"model:{m}", "metric": f"n_{p}_{b}", "mean": int(((model == m) & (R.bench == b) & (R.pop == p)).sum())}
             for m in sorted(set(model)) for b in ("SWE", "TB") for p in ("S", "F+")]
    # S5: oracle nội suy theo PFA gộp (từ bảng cascade-post)
    o = post[post.section == "oracle_exact"]
    curve = lambda m: o[o.method == m].assign(b=o.alpha.astype(float)).sort_values("b")
    for m_, ref in (("L", "M1"), ("L", "M1k"), (CS, "M1"), (CS, "M1k")):
        x = curve(ref)
        for beta in (0.05, 0.1):
            mine = curve(m_)
            mine = mine[np.isclose(mine.b, beta)]
            target, det = float(mine.pfa_task.iloc[0]), float(mine.detect.iloc[0])
            v = interp_at(x.pfa_task.astype(float), x.detect.astype(float), target)
            rows.append({"section": "oracle_matched", "method": m_, "ref": ref, "scope": "all", "alpha": beta, "metric": "detect_ref_at_pfa",
                         "mean": v, "target_pfa": target, "detect_method": det, "delta": det - v,
                         "ref_curve_increasing": bool(np.all(np.diff(x.pfa_task.astype(float)) > 0))})
    # S6: lệch tâm của bootstrap tính lại calibration (từ bảng cascade-post)
    for r in post[post.section == "recal"].itertuples(index=False):
        rows.append({"section": "recal_shift", "method": r.method, "ref": r.ref, "scope": "all", "alpha": float(r.alpha), "metric": r.metric,
                     "mean": (num(r.lo) + num(r.hi)) / 2 - num(r.mean)})
    post_csv = p3.ROOT / POST / "table.csv"
    params = {"plan": "plans/2026-11-03-ktp-supplement.md", "main_run": MAIN, "post_run": POST, "post_table_sha256": p3.sha256(post_csv),
              "model": "deepseek-flash", "prompt": C.PROMPT_VERSION, "gamma_star": GSTAR, "k0": X.k0, "cap": C.CAP, "methods": SUPP,
              "strata": "scaffold × tứ phân vị T trên run S của scaffold (np.quantile 0,25/0,5/0,75; searchsorted right)",
              "selfcheck": "Δ(C0.5 − Gt) gộp trùng test_post; hiệu nhãn thô trùng labels pfa_run (≤ 1e-12)",
              "scores_sha256": p3.sha256(C.out_path("deepseek-flash")), "p3_predictions_sha256": X.pred_sha,
              "p4_ablate_predictions_sha256": X.ab_sha, "n_runs": len(X.runs)}
    res = p3.write_run("cascade-supp", rows, params, started, p3.ROOT / "results", extra=["qcd/cascade_post.py", "qcd/cascade.py"])
    print("→", res)


# ---------- run nhỏ sau checkpoint (plans/2026-11-03-manuscript-b.md §9) ----------

EXTRA = ("M1", "M1k", "B0", "L", "L2", CS)
RETEST_RUN = "results/cascade-retest/20261103-185306_seed0"


def extra_cmd():
    """(a) phát hiện không tính báo động ở 3 bước cuối; (b) độ trùng điểm chấm lại trên bước có điểm > 0 → results/cascade-extra."""
    started = p3._now()
    X = load()
    OUT, _, _ = slow(X, stat_fns(X), EXTRA)
    R, rows = X.R, []
    main = p4_eval._table(MAIN)
    main["a"] = main.alpha.map(lambda v: float(v) if v != "" else math.nan)
    c = p4_eval.cell(R, R.pop == "F+")
    ix = c["ix"]
    tau, T = R.tau[ix], R.T[ix]
    D = {}
    for m in EXTRA:
        for alpha in p3.ALPHAS:
            a = np.stack([o[0][ix] for o in OUT[(m, alpha)]])
            ref = main[(main.section == "metric") & (main.method == m) & (main.scope == "all") & (main.metric == "detect") & (main.a == alpha)]
            if abs(((a > 0) & (a >= tau)).mean(1).mean() - float(ref["mean"].iloc[0])) > 1e-12:
                raise RuntimeError(f"phát hiện tính lại không trùng run chính ({m}, α={alpha})")
            D[(m, alpha)] = detect_before_end(a, tau, T).astype(float)
            rows.append(p4_eval.row("late", m, "all", alpha, "detect_before_last3", *metrics.ratio(D[(m, alpha)], np.ones_like(D[(m, alpha)]), c["idx"],
                                                                                                       c["n"], c["W"]), c=c))
    for alpha in p3.ALPHAS:
        for m, ref in (("L", "M1"), (CS, "M1"), ("L", "M1k"), (CS, "M1k")):
            d = D[(m, alpha)] - D[(ref, alpha)]
            rows.append(p4_eval.row("late", m, "all", alpha, "delta_detect_before_last3", *metrics.ratio(d, np.ones_like(d), c["idx"], c["n"], c["W"]),
                                    c=c, ref=ref))
    rows.append({"section": "late", "scope": "all", "metric": "tau_in_last3_share", "mean": float(np.mean(tau > T - 3)), "n_runs": len(ix)})
    path = out_path("deepseek-flash", RETEST)
    raw2 = defaultdict(dict)
    for line in path.read_text(encoding="utf-8").splitlines():
        d = json.loads(line)
        raw2[d["traj_id"]][d["k"]] = d
    pairs = [(t, X.raw[t][k]["score"], d["score"]) for t, v in raw2.items() for k, d in v.items()
             if X.raw.get(t, {}).get(k, {}).get("score") is not None and d["score"] is not None]
    r1 = np.mean([a_ == b_ for _, a_, b_ in pairs])
    rt = p4_eval._table(RETEST_RUN)
    if abs(r1 - float(rt[rt.metric == "R1_exact_agree"]["mean"].iloc[0])) > 1e-12:
        raise RuntimeError("R1 tính lại không trùng run retest")
    nz = [(t, float(a_ == b_)) for t, a_, b_ in pairs if a_ > 0 or b_ > 0]
    lo, hi = cluster_ci([e for _, e in nz], [t for t, _ in nz], BOOT, 0)
    rows.append({"section": "retest_nonzero", "metric": "R1_exact_agree_nonzero", "mean": float(np.mean([e for _, e in nz])), "lo": lo, "hi": hi,
                 "n_steps": len(nz), "n_runs": len({t for t, _ in nz})})
    params = {"plan": "plans/2026-11-03-manuscript-b.md §9", "main_run": MAIN, "retest_run": RETEST_RUN, "methods": EXTRA, "last_steps": 3,
              "definition_a": "F+ run có a ≥ τ và a ≤ T − 3; trung bình 5 seed; CI bootstrap theo task (p4_eval.cell, metrics.REPS)",
              "definition_b": "bước có điểm ở cả hai lần và > 0 ở ít nhất một lần; CI rút cả run có hoàn lại (cluster_ci, BOOT lần, seed 0)",
              "selfcheck": "phát hiện không giới hạn trùng run chính; R1 trùng run retest (≤ 1e-12)", "boot_reps_task": metrics.REPS, "boot_reps_run": BOOT,
              "retest_scores_sha256": p3.sha256(path), "scores_sha256": p3.sha256(C.out_path("deepseek-flash")), "p3_predictions_sha256": X.pred_sha,
              "p4_ablate_predictions_sha256": X.ab_sha, "n_runs": len(X.runs)}
    res = p3.write_run("cascade-extra", rows, params, started, p3.ROOT / "results", extra=["qcd/cascade_post.py", "qcd/cascade.py"])
    print("→", res)


EXTRA_RUN = "results/cascade-extra/20261103-195545_seed0"
PAIRS4 = (("L", "M1"), (CS, "M1"), ("L", "M1k"), (CS, "M1k"))
CUTS = (("last1", 1), ("last3", 3), ("last5", 5), ("rel10", 0.1), ("rel20", 0.2))


def rev_cmd():
    """plans/2026-11-04-reviewer-analyses.md §4: (A) hiệu chỉnh theo scaffold × họ task; (B) ngưỡng báo động muộn → results/cascade-rev."""
    started = p3._now()
    X = load()
    fns = stat_fns(X)
    OUT, _, CALLS = slow(X, fns, EXTRA)
    R, rows, n0 = X.R, [], len(X.runs)
    fp = R.pop == "F+"
    main = p4_eval._table(MAIN)
    main["a"] = main.alpha.map(lambda v: float(v) if v != "" else math.nan)
    for m in EXTRA:  # tự kiểm 1
        for alpha in p3.ALPHAS:
            a = np.stack([o[0] for o in OUT[(m, alpha)]])
            ref = main[(main.section == "metric") & (main.method == m) & (main.scope == "all") & (main.metric == "detect") & (main.a == alpha)]
            if abs(((a > 0) & (a >= R.tau))[:, fp].mean(1).mean() - float(ref["mean"].iloc[0])) > 1e-12:
                raise RuntimeError(f"phát hiện tính lại không trùng run chính ({m}, α={alpha})")
    fast_selfcheck(X, fns, OUT, CALLS, EXTRA)  # tự kiểm 2
    # (A) hiệu chỉnh theo ô (scaffold, họ task)
    SUB2 = subsets(X, key=lambda r: (r["agent"], r["bench"]))
    for k in range(5):  # tự kiểm 3
        a_, c_ = X.SUB[k], SUB2[k]
        if not np.array_equal(a_.idx, c_.idx) or sorted(np.concatenate(list(c_.test.values())).tolist()) != sorted(a_.alltest.tolist()):
            raise RuntimeError(f"run test theo ô không chia đúng fold {k}")
        for s in range(5):
            if sorted(np.concatenate([c_.cal[(s, g)] for g in c_.test]).tolist()) != sorted(np.concatenate([a_.cal[(s, g)] for g in a_.test]).tolist()):
                raise RuntimeError(f"tập hiệu chỉnh theo ô khác tập theo scaffold (fold {k}, seed {s})")
    OUT2 = {(m, alpha): [(fast_alarm(X, flats(X, fns[m]), s, alpha, SUB2)[0], np.zeros(n0, bool), np.zeros(n0, np.int64)) for s in range(5)]
            for m in EXTRA for alpha in p3.ALPHAS}
    masks = {"all": np.ones(n0, bool), "SWE": R.bench == "SWE", "TB": R.bench == "TB"}
    for cal, O, sub in (("scaffold", OUT, X.SUB), ("cell", OUT2, SUB2)):
        rows += [{**r_, "section": "cellcal", "calibration": cal} for r_ in subgroup_rows(X, O, EXTRA, masks)]
        for scope, sm in masks.items():
            c = p4_eval.cell(R, sm & fp)
            for alpha in p3.ALPHAS:
                det = {m: np.stack([((o[0] > 0) & (o[0] >= R.tau))[c["ix"]] for o in O[(m, alpha)]]).astype(float) for m in EXTRA}
                for m, ref in PAIRS4:
                    d = det[m] - det[ref]
                    rows.append(p4_eval.row("cellcal", m, scope, alpha, "delta_detect", *metrics.ratio(d, np.ones_like(d), c["idx"], c["n"], c["W"]),
                                            c=c, ref=ref, calibration=cal))
        for alpha in p3.ALPHAS:
            inf = [(k, g) for k in range(5) for g in sub[k].test if conformal_threshold([(0.0, 0.0)] * len(sub[k].cal[(0, g)]), alpha)[0] == INF]
            nf = sum(int(fp[sub[k].idx[sub[k].test[g]]].sum()) for k, g in inf)
            rows.append({"section": "cellcal", "calibration": cal, "alpha": alpha, "metric": "inf_threshold_cells", "mean": len(inf),
                         "n_cells": sum(len(sub[k].test) for k in range(5)), "fplus_runs_in_inf_cells": nf,
                         "cells": ";".join(f"{k}:{g}" for k, g in inf)})
    # (B) ngưỡng báo động muộn, hiệu chỉnh theo scaffold như run chính
    c = p4_eval.cell(R, fp)
    ix, tau, T = c["ix"], R.tau[c["ix"]], R.T[c["ix"]]
    for name, cut in CUTS:
        last = cut if isinstance(cut, int) else np.ceil(cut * T).astype(np.int64)
        D = {}
        for m in EXTRA:
            for alpha in p3.ALPHAS:
                D[(m, alpha)] = detect_before_end(np.stack([o[0][ix] for o in OUT[(m, alpha)]]), tau, T, last).astype(float)
                rows.append(p4_eval.row("late_cut", m, "all", alpha, "detect_before_end",
                                        *metrics.ratio(D[(m, alpha)], np.ones_like(D[(m, alpha)]), c["idx"], c["n"], c["W"]), c=c, cut=name))
        for alpha in p3.ALPHAS:
            for m, ref in PAIRS4:
                d = D[(m, alpha)] - D[(ref, alpha)]
                rows.append(p4_eval.row("late_cut", m, "all", alpha, "delta_detect_before_end",
                                        *metrics.ratio(d, np.ones_like(d), c["idx"], c["n"], c["W"]), c=c, ref=ref, cut=name))
        rows.append({"section": "late_cut", "scope": "all", "metric": "tau_in_cut_share", "cut": name, "mean": float(np.mean(tau > T - last)),
                     "n_runs": len(ix)})
    ext = p4_eval._table(EXTRA_RUN)  # tự kiểm 4
    ext["a"] = ext.alpha.map(lambda v: float(v) if v != "" else math.nan)
    old = {"detect_before_end": "detect_before_last3", "delta_detect_before_end": "delta_detect_before_last3", "tau_in_cut_share": "tau_in_last3_share"}
    for r_ in (r_ for r_ in rows if r_["section"] == "late_cut" and r_["cut"] == "last3"):
        e = ext[ext.metric == old[r_["metric"]]]
        if "alpha" in r_:
            e = e[(e.method == r_["method"]) & (e.a == r_["alpha"])]
            if "ref" in r_:
                e = e[e.ref == r_["ref"]]
        if len(e) != 1 or any(abs(float(e[k].iloc[0]) - r_[k]) > 1e-12 for k in ("mean", "lo", "hi") if r_.get(k) is not None):
            raise RuntimeError(f"ngưỡng 3 bước không trùng run cascade-extra: {r_}")
    params = {"plan": "plans/2026-11-04-reviewer-analyses.md §4", "main_run": MAIN, "extra_run": EXTRA_RUN, "methods": EXTRA, "pairs": PAIRS4,
              "cells": "(scaffold, họ task); ngưỡng conformal_threshold trên run S hiệu chỉnh của ô, cùng fold (k+1) mod 5 và cùng run rút theo seed",
              "cuts": dict(CUTS), "definition_cut": "F+ run có a ≥ τ và a ≤ T − c; c tuyệt đối hoặc ⌈f·T⌉; trung bình 5 seed; CI bootstrap theo task",
              "selfcheck": "1 slow trùng phát hiện run chính; 2 fast_alarm trùng slow; 3 ô chia đúng run test và tập hiệu chỉnh; 4 c = 3 trùng cascade-extra",
              "boot_reps_task": metrics.REPS, "scores_sha256": p3.sha256(C.out_path("deepseek-flash")), "p3_predictions_sha256": X.pred_sha,
              "p4_ablate_predictions_sha256": X.ab_sha, "n_runs": n0}
    res = p3.write_run("cascade-rev", rows, params, started, p3.ROOT / "results", extra=["qcd/cascade_post.py", "qcd/cascade.py"])
    print("→", res)


REV_RUN = "results/cascade-rev/20261104-094545_seed0"


def cut_rows(R, O, c, scope="all", **extra):
    """Mốc cắt CUTS trên run F⁺ của cell c: phát hiện và Δ của PAIRS4 (CI bootstrap theo task), tỷ lệ τ trong vùng loại; O[(m, α)] = a theo seed."""
    ix, rows = c["ix"], []
    tau, T = R.tau[ix], R.T[ix]
    for name, cut in CUTS:
        last = cut if isinstance(cut, int) else np.ceil(cut * T).astype(np.int64)
        D = {k: detect_before_end(np.stack([a[ix] for a in v]), tau, T, last).astype(float) for k, v in O.items()}
        for (m, alpha), d in D.items():
            rows.append(p4_eval.row("late_cut", m, scope, alpha, "detect_before_end",
                                    *metrics.ratio(d, np.ones_like(d), c["idx"], c["n"], c["W"]), c=c, cut=name, **extra))
        for alpha in p3.ALPHAS:
            for m, ref in PAIRS4:
                d = D[(m, alpha)] - D[(ref, alpha)]
                rows.append(p4_eval.row("late_cut", m, scope, alpha, "delta_detect_before_end",
                                        *metrics.ratio(d, np.ones_like(d), c["idx"], c["n"], c["W"]), c=c, ref=ref, cut=name, **extra))
        rows.append({"section": "late_cut", "metric": "tau_in_cut_share", "cut": name, "mean": float(np.mean(tau > T - last)), "n_runs": len(ix),
                     "scope": scope, **extra})
    return rows


def revx_cmd():
    """plans/2026-11-04-reviewer-analyses.md §9 mục C: mốc cắt báo động muộn dưới hiệu chỉnh theo ô (scaffold × họ task) → results/cascade-revx."""
    started = p3._now()
    X = load()
    fns = stat_fns(X)
    R, rows, fp = X.R, [], X.R.pop == "F+"
    SUB2 = subsets(X, key=lambda r: (r["agent"], r["bench"]))
    A1 = {(m, alpha): [fast_alarm(X, flats(X, fns[m]), s, alpha)[0] for s in range(5)] for m in EXTRA for alpha in p3.ALPHAS}
    A2 = {(m, alpha): [fast_alarm(X, flats(X, fns[m]), s, alpha, SUB2)[0] for s in range(5)] for m in EXTRA for alpha in p3.ALPHAS}
    rev = p4_eval._table(REV_RUN)
    rev["a"] = rev.alpha.map(lambda v: float(v) if v != "" else math.nan)

    def same(got, ref, what):
        if len(ref) != 1 or any(abs(float(ref[k].iloc[0]) - got[k]) > 1e-12 for k in ("mean", "lo", "hi") if got.get(k) is not None):
            raise RuntimeError(f"{what} không trùng run cascade-rev: {got}")

    for r_ in cut_rows(R, A1, p4_eval.cell(R, fp)):  # tự kiểm 2
        e = rev[(rev.section == "late_cut") & (rev.cut == r_["cut"]) & (rev.metric == r_["metric"])]
        if "alpha" in r_:
            e = e[(e.method == r_["method"]) & (e.a == r_["alpha"]) & (e.ref == r_.get("ref", ""))]
        same(r_, e, "mốc cắt theo scaffold")
    for scope, sm in (("all", np.ones(len(X.runs), bool)), ("SWE", R.bench == "SWE"), ("TB", R.bench == "TB")):
        c = p4_eval.cell(R, sm & fp)
        for m in EXTRA:  # tự kiểm 1
            for alpha in p3.ALPHAS:
                got = p4_eval.f_rows("x", m, scope, alpha, [(a, None, None) for a in A2[(m, alpha)]], R, c, names=("detect",))[0]
                same(got, rev[(rev.section == "cellcal") & (rev.calibration == "cell") & (rev.method == m) & (rev.scope == scope)
                              & (rev.a == alpha) & (rev.metric == "detect")], "phát hiện theo ô")
        rows += cut_rows(R, A2, c, scope=scope, calibration="cell")
    params = {"plan": "plans/2026-11-04-reviewer-analyses.md §9 mục C", "rev_run": REV_RUN, "methods": EXTRA, "pairs": PAIRS4, "cuts": dict(CUTS),
              "cells": "(scaffold, họ task), như mục A của run cascade-rev", "scopes": ["all", "SWE", "TB"],
              "definition_cut": "F+ run có a ≥ τ và a ≤ T − c; c tuyệt đối hoặc ⌈f·T⌉; trung bình 5 seed; CI bootstrap theo task",
              "selfcheck": "1 phát hiện theo ô không cắt trùng cascade-rev (cellcal/cell/detect); 2 cut_rows trên báo động theo scaffold trùng mọi hàng late_cut của cascade-rev",
              "boot_reps_task": metrics.REPS, "scores_sha256": p3.sha256(C.out_path("deepseek-flash")), "p3_predictions_sha256": X.pred_sha,
              "p4_ablate_predictions_sha256": X.ab_sha, "n_runs": len(X.runs)}
    res = p3.write_run("cascade-revx", rows, params, started, p3.ROOT / "results", extra=["qcd/cascade_post.py", "qcd/cascade.py"])
    print("→", res)


# ---------- lưới độ bền (plans/2026-11-04-robustness-grid.md) ----------

PAIRS7 = (("L", "M1"), ("L2", "M1"), (CS, "M1"), ("L", "M1k"), ("L2", "M1k"), (CS, "M1k"), ("B0", "M1k"))
REVX_RUN = "results/cascade-revx/20261104-095756_seed0"


def grid_cmd():
    """Plan lưới §4: 7 cặp × {theo scaffold, theo ô} × {mọi báo động, credit-only, đối xứng} × mốc cắt × α, mỗi ô hai loại khoảng;
    vị trí báo động nhầm trên S; oracle khớp PFA theo ô → results/cascade-grid."""
    started = p3._now()
    X = load()
    fns = stat_fns(X)
    R, n0 = X.R, len(X.runs)
    fp, sp = R.pop == "F+", R.pop == "S"
    c = p4_eval.cell(R, fp)
    ix, tau, T = c["ix"], R.tau[c["ix"]], R.T[c["ix"]]
    SUB2 = subsets(X, key=lambda r: (r["agent"], r["bench"]))
    Wf = boot_counts_folds(X)
    lastc = {n: np.full(n0, x) if isinstance(x, int) else np.ceil(x * R.T).astype(np.int64) for n, x in CUTS}
    ratio = lambda d: metrics.ratio(d, np.ones_like(d), c["idx"], c["n"], c["W"])
    pct = lambda b: tuple(np.percentile(b.mean(0), [2.5, 97.5]))  # như recal_rows: trung bình 5 seed ở mỗi lần rút
    rows = []
    for cal, sub in (("scaffold", X.SUB), ("cell", SUB2)):
        for count, cut in [("all", "")] + [(k, n) for k in ("credit", "sym") for n, _ in CUTS]:
            last = lastc.get(cut)
            DET, BD, BP, PF = {}, {}, {}, {}
            for m in EXTRA:
                fo = flats(X, fns[m])
                if count == "sym":  # che c bước cuối của mọi run, kể cả run hiệu chỉnh
                    fo = (lambda f_: lambda s, k: mask_last(f_(s, k), X.SUB[k].starts, X.SUB[k].T, last[X.SUB[k].idx]))(fo)
                for alpha in p3.ALPHAS:
                    A = [fast_alarm(X, fo, s, alpha, sub)[0] for s in range(5)]
                    a = np.stack([x[ix] for x in A])
                    DET[(m, alpha)] = (detect_before_end(a, tau, T, last[ix]) if count == "credit" else (a > 0) & (a >= tau)).astype(float)
                    PF[(m, alpha)] = float(np.mean([point(X, x)[1] for x in A]))
                    bb = [boot_seed(X, fo, Wf, alpha, s, sub, last if count == "credit" else None) for s in range(5)]
                    BD[(m, alpha)], BP[(m, alpha)] = np.stack([x for x, _ in bb]), np.stack([y for _, y in bb])
                    if count == "all":
                        for n, _ in CUTS:
                            rows.append({"section": "fa_end", "calibration": cal, "method": m, "alpha": alpha, "cut": n, "metric": "fa_end_share",
                                         "mean": float(np.nanmean([fa_end_share(x[sp], R.T[sp], lastc[n][sp]) for x in A]))})
            key = {"calibration": cal, "count": count, "cut": cut}
            for alpha in p3.ALPHAS:
                for m in EXTRA:
                    rows.append(p4_eval.row("grid", m, "all", alpha, "detect", *ratio(DET[(m, alpha)]), c=c, **key, rlo_hi=pct(BD[(m, alpha)])))
                    rows.append({"section": "grid", "method": m, "scope": "all", "alpha": alpha, "metric": "pfa_task", "mean": PF[(m, alpha)], **key,
                                 "rlo_hi": pct(BP[(m, alpha)])})
                for m, ref in PAIRS7:
                    rows.append(p4_eval.row("grid", m, "all", alpha, "delta_detect", *ratio(DET[(m, alpha)] - DET[(ref, alpha)]), c=c, ref=ref, **key,
                                            rlo_hi=pct(BD[(m, alpha)] - BD[(ref, alpha)])))
        print(f"lưới: xong hiệu chỉnh {cal}", flush=True)
    for r_ in rows:
        if "rlo_hi" in r_:
            r_["rlo"], r_["rhi"] = (float(v) for v in r_.pop("rlo_hi"))
    for cal, sub in (("scaffold", X.SUB), ("cell", SUB2)):  # lần rút có ngưỡng vô hạn (ô hiệu chỉnh quá nhỏ)
        for alpha in p3.ALPHAS:
            inf = [np.array([math.ceil(round((x + 1) * (1 - alpha), 9)) > x for x in Wf[(k + 1) % 5][:, X.tidx[sub[k].idx[sub[k].cal[(s, g)]]]].sum(1)])
                   for k in range(5) for g in sub[k].test for s in range(5)]
            rows.append({"section": "inf_draws", "calibration": cal, "alpha": alpha, "metric": "inf_share", "mean": float(np.mean(inf)), "n_cells": len(inf)})
    ORC = {}
    for m in EXTRA:
        for nm_, sub in (("scaffold", None), ("cell", SUB2)):
            orc = [oracle_seed(X, flats(X, fns[m]), s, BETAS, sub) for s in range(5)]
            ORC[(nm_, m)] = {b: (float(np.mean([o[b][0] for o in orc])), float(np.mean([o[b][1] for o in orc]))) for b in BETAS}
        rows += [{"section": "oracle_cell", "method": m, "scope": "all", "alpha": b, "detect": d, "pfa_task": p_} for b, (d, p_) in ORC[("cell", m)].items()]
    # tự kiểm (plan lưới §4): 1 khoảng cố định trùng cascade-rev/revx; 2 bootstrap mặc định trùng recal của cascade-post; 3 oracle theo scaffold trùng
    G = [r_ for r_ in rows if r_["section"] == "grid"]
    rev, revx, post = (p4_eval._table(x) for x in (REV_RUN, REVX_RUN, POST))
    for t in (rev, revx, post):
        t["a"] = t.alpha.map(lambda v: float(v) if v != "" else math.nan)

    def same(got, ref, keys, what):
        if len(ref) != 1 or any(abs(float(ref[k].iloc[0]) - got[k2]) > 1e-12 for k, k2 in keys):
            raise RuntimeError(f"tự kiểm {what}: {got} / {ref.to_dict('records')}")

    for g in G:
        pair = g.get("ref", "")
        if g["metric"] == "pfa_task" or (pair and (g["method"], pair) not in PAIRS4) or g["count"] == "sym":
            continue
        if g["count"] == "all":
            e = rev[(rev.section == "cellcal") & (rev.calibration == g["calibration"]) & (rev.scope == "all") & (rev.method == g["method"]) & (rev.a == g["alpha"])
                    & (rev.metric == g["metric"]) & (rev.ref == pair)]
        else:
            t = rev[rev.section == "late_cut"] if g["calibration"] == "scaffold" else revx[(revx.scope == "all") & (revx.calibration == "cell")]
            e = t[(t.cut == g["cut"]) & (t.method == g["method"]) & (t.a == g["alpha"]) & (t.ref == pair)
                  & (t.metric == ("delta_detect_before_end" if pair else "detect_before_end"))]
        same(g, e, (("mean", "mean"), ("lo", "lo"), ("hi", "hi")), "1")
    rc = post[post.section == "recal"]
    for g in G:
        if g["calibration"] != "scaffold" or g["count"] != "all" or (g.get("ref") and (g["method"], g["ref"]) not in PAIRS4):
            continue
        e = rc[(rc.method == g["method"]) & (rc.a == g["alpha"]) & (rc.metric == g["metric"]) & (rc.ref == g.get("ref", ""))]
        same(g, e, (("mean", "mean"), ("lo", "rlo"), ("hi", "rhi")), "2")
    oe = post[post.section == "oracle_exact"]
    for m in EXTRA:
        for b, (d, p_) in ORC[("scaffold", m)].items():
            same({"detect": d, "pfa_task": p_}, oe[(oe.method == m) & (oe.a == b)], (("detect", "detect"), ("pfa_task", "pfa_task")), "3")
    print("tự kiểm lưới xong", flush=True)
    params = {"plan": "plans/2026-11-04-robustness-grid.md", "main_run": MAIN, "rev_run": REV_RUN, "revx_run": REVX_RUN, "post_run": POST,
              "methods": EXTRA, "pairs": PAIRS7, "cuts": dict(CUTS), "counts": ["all", "credit", "sym"], "calibrations": ["scaffold", "cell"],
              "definition": {"credit": "phát hiện a ∈ [τ, T − c], ngưỡng và PFA của mọi báo động", "sym": "mọi run (S, F⁺, hiệu chỉnh) che bước k > T − c, "
                             "hiệu chỉnh lại; phát hiện a ≥ τ", "rlo_rhi": "bootstrap hiệu chỉnh lại (S2.5): Wf seed 0, B = 2000, percentile của trung bình 5 seed"},
              "selfcheck": "1 khoảng cố định của PAIRS4 và phát hiện (mọi báo động, credit-only) trùng cascade-rev/revx; 2 rlo/rhi theo scaffold, mọi báo động "
                           "trùng recal của cascade-post; 3 oracle theo scaffold trùng oracle_exact của cascade-post",
              "boot_reps_task": metrics.REPS, "boot_reps_recal": BOOT, "betas": BETAS, "scores_sha256": p3.sha256(C.out_path("deepseek-flash")),
              "p3_predictions_sha256": X.pred_sha, "p4_ablate_predictions_sha256": X.ab_sha, "n_runs": n0}
    res = p3.write_run("cascade-grid", rows, params, started, p3.ROOT / "results", extra=["qcd/cascade_post.py", "qcd/cascade.py"])
    print("→", res)


# ---------- test–retest (plan §4H) ----------

RETEST = "retest"
RETEST_SHARE = 0.25


def retest_order(X):
    """Mẫu chấm lại: xáo run trong từng tầng scaffold × quần thể bằng Random(0), lấy ⌈25%⌉ mỗi tầng, xen kẽ theo thứ hạng tương đối."""
    keyed = []
    for ag in p3.AGENTS:
        for pop in ("S", "F+"):
            ids = sorted(r["traj_id"] for r in X.runs if r["agent"] == ag and r["pop"] == pop)
            random.Random(0).shuffle(ids)
            take = math.ceil(RETEST_SHARE * len(ids))
            keyed += [((i + 0.5) / take, ag, pop, t) for i, t in enumerate(ids[:take])]
    return [t for *_, t in sorted(keyed)]


def order_cmd():
    X = load()
    ids = retest_order(X)
    path = out_path("deepseek-flash", RETEST).parent / "order.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(ids) + "\n", encoding="utf-8")
    print(len(ids), "run →", path)


def kappa(a, b):
    """Cohen's κ của hai chỉ báo 0/1."""
    a, b = np.asarray(a, bool), np.asarray(b, bool)
    po = np.mean(a == b)
    pe = a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean())
    return float((po - pe) / (1 - pe)) if pe < 1 else math.nan


def retest_cmd():
    """R1–R5 (plan §4H) → results/cascade-retest."""
    from scipy.stats import binomtest, spearmanr
    started = p3._now()
    X = load()
    path = out_path("deepseek-flash", RETEST)
    raw2 = defaultdict(dict)
    for line in path.read_text(encoding="utf-8").splitlines():
        d = json.loads(line)
        raw2[d["traj_id"]][d["k"]] = d
    T = {r["traj_id"]: r["T"] for r in X.runs}
    pairs = [(t, k, X.raw[t][k]["score"], d["score"]) for t, v in raw2.items() for k, d in v.items()
             if X.raw.get(t, {}).get(k, {}).get("score") is not None and d["score"] is not None]
    runs_c = sorted(t for t, v in raw2.items() if len(v) == T[t])  # chấm lại đủ mọi bước (kể cả bước bị từ chối)
    a = np.array([p for *_, p, _ in pairs], float)
    b = np.array([q for *_, q in pairs], float)
    by_run = defaultdict(list)
    for i, (t, *_rest) in enumerate(pairs):
        by_run[t].append(i)
    rid = list(by_run)
    rng = np.random.default_rng(0)
    eq = (a == b).astype(float)
    bs = []
    for _ in range(BOOT):
        pick = np.concatenate([by_run[rid[j]] for j in rng.integers(0, len(rid), len(rid))])
        bs.append(eq[pick].mean())
    lo, hi = np.percentile(bs, [2.5, 97.5])
    rows = [{"section": "retest", "metric": "R1_exact_agree", "mean": float(eq.mean()), "lo": lo, "hi": hi, "n_steps": len(eq), "n_runs": len(rid)},
            {"section": "retest", "metric": "R2_within5", "mean": float(np.mean(np.abs(a - b) <= 5)), "n_steps": len(eq)},
            {"section": "retest", "metric": "R2_spearman", "mean": float(spearmanr(a, b).statistic), "n_steps": len(eq)},
            {"section": "retest", "metric": "R2_mean_abs_diff", "mean": float(np.mean(np.abs(a - b))), "n_steps": len(eq)},
            {"section": "retest", "metric": "R3_kappa_100", "mean": kappa(a == 100, b == 100), "n_steps": len(eq)},
            {"section": "retest", "metric": "R3_share100_orig", "mean": float(np.mean(a == 100)), "n_steps": len(eq)},
            {"section": "retest", "metric": "R3_share100_retest", "mean": float(np.mean(b == 100)), "n_steps": len(eq)}]
    rows += [{"section": "retest", "metric": k, "mean": v, "n_steps": len(eq)} for k, v in  # plan bổ sung S7
             (("R2_up_share", float(np.mean(b > a))), ("R2_down_share", float(np.mean(b < a))), ("R3_n_distinct_orig", len(np.unique(a))),
              ("R3_n_distinct_retest", len(np.unique(b))), ("R3_share0_orig", float(np.mean(a == 0))), ("R3_share0_retest", float(np.mean(b == 0))))]
    Pre = {t: C.series(raw2[t], T[t])[0] for t in runs_c}
    for name, P in (("orig", X.P), ("retest", Pre)):
        S_c = [t for t in runs_c if X.runs[X.R.pos[t]]["pop"] == "S"]
        rows.append({"section": "retest", "metric": f"R3_max100_share_S_{name}", "mean": float(np.mean([max(P[t]) == 100 for t in S_c])), "n_runs": len(S_c)})
    o100, r100 = (np.array([max(P[t]) == 100 for t in S_c]) for P in (X.P, Pre))
    n10, n01 = int((o100 & ~r100).sum()), int((~o100 & r100).sum())
    rows += [{"section": "retest", "metric": k, "mean": v, "n_runs": len(S_c)} for k, v in
             (("R3_max100_S_orig_only", n10), ("R3_max100_S_retest_only", n01),
              ("R3_max100_S_mcnemar_p", binomtest(n01, n01 + n10, 0.5).pvalue if n01 + n10 else math.nan))]
    fns = stat_fns(X)
    OUT, TH, _ = slow(X, fns, ("L", "L2", CS))
    re_fns = {"L": lambda s, k, t: Pre[t], "L2": lambda s, k, t: C.l2(Pre[t]),
              CS: lambda s, k, t: C.gated(Pre[t], X.preds[("M1", s, k)][t], GSTAR)}
    pos = [X.R.pos[t] for t in runs_c]
    pop = X.R.pop[pos]
    for m in ("L", "L2", CS):
        for alpha in p3.ALPHAS:
            flips, fl_s, fl_f, d0, d1, f0, f1 = [], [], [], [], [], [], []
            for s in range(5):
                a0 = OUT[(m, alpha)][s][0][pos]
                a1 = np.array([C.alarm(re_fns[m](s, X.runs[i]["fold"], t), tie_u(s, t), TH[(m, s, X.runs[i]["fold"], X.runs[i]["agent"], alpha)][0])
                               for i, t in zip(pos, runs_c)])
                tau = X.R.tau[pos]
                cls = lambda a_: np.where(pop == "S", (a_ > 0).astype(int), np.where(a_ == 0, 2, np.where(a_ < tau, 3, 4)))
                flips.append(np.mean(cls(a0) != cls(a1)))
                fp, sp = pop == "F+", pop == "S"
                fl_s.append(np.mean((cls(a0) != cls(a1))[sp]))
                fl_f.append(np.mean((cls(a0) != cls(a1))[fp]))
                d0.append(np.mean(((a0 > 0) & (a0 >= tau))[fp]))
                d1.append(np.mean(((a1 > 0) & (a1 >= tau))[fp]))
                f0.append(np.mean((a0 > 0)[sp]))
                f1.append(np.mean((a1 > 0)[sp]))
            rows += [{"section": "retest", "method": m, "alpha": alpha, "metric": k, "mean": float(np.mean(v)), "n_runs": len(pos)} for k, v in
                     (("R4_outcome_flip", flips), ("R4_outcome_flip_S", fl_s), ("R4_outcome_flip_F+", fl_f), ("R5_detect_orig", d0),
                      ("R5_detect_retest", d1), ("R5_pfa_run_orig", f0), ("R5_pfa_run_retest", f1))]
    logs = [json.loads(x) for x in (path.parent / "run_log.jsonl").read_text(encoding="utf-8").splitlines()]
    seen = Counter((d.get("model"), d.get("fingerprint")) for v in raw2.values() for d in v.values() if d.get("score") is not None)
    refused = sum(1 for v in raw2.values() for d in v.values() if d.get("refused"))
    params = {"plan": "plans/2026-11-03-post-review-analyses.md", "supplement_plan": "plans/2026-11-03-ktp-supplement.md", "main_run": MAIN,
              "retest_scores": str(path), "retest_scores_sha256": p3.sha256(path),
              "scores_sha256": p3.sha256(C.out_path("deepseek-flash")), "order_file": str(path.parent / "order.txt"), "n_runs_scored": len(raw2),
              "n_runs_complete": len(runs_c), "n_steps_compared": len(eq), "refused_steps_retest": refused,
              "models_fingerprints": {f"{m}|{f}": n for (m, f), n in seen.items()}, "scoring_logs": logs, "boot_reps": BOOT}
    res = p3.write_run("cascade-retest", rows, params, started, p3.ROOT / "results", extra=["qcd/cascade_post.py", "qcd/llm_monitor.py"])
    print("→", res)


# ---------- phân tích định tính (plan §4I) ----------

def qual_cmd():
    """In đoạn trajectory của 30 run mẫu (C₀.₅, α = 0,1, seed 0): 10 báo động giả, 10 phát hiện, 10 bỏ sót. Không ghi run."""
    import pandas as pd
    from qcd.llm_monitor import fmt_step
    X = load()
    fns = stat_fns(X)
    OUT, _, _ = slow(X, fns, (CS,))
    a = OUT[(CS, 0.1)][0][0]
    R = X.R
    groups = {"false_alarm": np.flatnonzero((R.pop == "S") & (a > 0)), "detected": np.flatnonzero((R.pop == "F+") & (a > 0) & (a >= R.tau)),
              "missed": np.flatnonzero((R.pop == "F+") & (a == 0))}
    pick = {g: sorted(random.Random(0).sample(sorted(ix.tolist()), 10)) for g, ix in groups.items()}
    ids = [X.runs[i]["traj_id"] for v in pick.values() for i in v]
    steps = pd.read_parquet(p3.PROCESSED / "steps.parquet", filters=[("traj_id", "in", ids)])
    by = {t: g.sort_values("k").to_dict("records") for t, g in steps.groupby("traj_id")}
    for g, v in pick.items():
        for i in v:
            r, t = X.runs[i], X.runs[i]["traj_id"]
            k_ = a[i] if a[i] > 0 else (r["tau"] or 1)
            p = X.P[t]
            print(f"\n===== {g} | {t} | {r['agent']} | {r['bench']} | {X.model_of[t]} | T={r['T']} τ={r['tau']} a={a[i]} "
                  f"incorrect={sorted(r['G'])}\np: {p}\nM1 W(seed 0): {[round(x, 2) for x in X.preds[('M1', 0, r['fold'])][t]]}")
            for k in range(max(1, k_ - 2), k_ + 1):  # hai bước trước và bước báo động (hoặc τ khi bỏ sót)
                print(fmt_step(k, by[t][k - 1])[:1500])


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["check", "all", "order", "retest", "qual", "supp", "extra", "rev", "revx", "grid"])
    a = ap.parse_args(argv)
    {"check": check, "all": run_all, "order": order_cmd, "retest": retest_cmd, "qual": qual_cmd, "supp": supp_cmd, "extra": extra_cmd, "rev": rev_cmd, "revx": revx_cmd,
     "grid": grid_cmd}[a.cmd]()


if __name__ == "__main__":
    main()
