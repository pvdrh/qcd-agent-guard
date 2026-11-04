import math
import random
from types import SimpleNamespace

import numpy as np

from qcd.cascade import alarm, calls_tokens
from qcd.cascade_post import (cluster_ci, detect_before_end, exact_oracle, flat_alarm, flat_calls, flat_prepost, interp_at, lcs, lm,
                              pick_k0, rand_u, strat_diff, subsets, time_gate, wthreshold, cut_rows, EXTRA)
from qcd import p3, p4_eval
from qcd.detect import conformal_threshold, tie_u

INF = float("inf")


def _runs(rng, n=300):
    """Chuỗi tổng hợp: điểm 0–100 nhiều hòa ở 100, bước cổng đóng −1, τ ∈ [1, T]."""
    out = []
    for _ in range(n):
        T = rng.randint(1, 12)
        s = [-1.0 if rng.random() < 0.3 else float(rng.choice([0, 20, 50, 99, 100, 100])) for _ in range(T)]
        out.append((s, rng.randint(1, T), rng.random()))
    return out


def _thr(rng):
    return rng.choice([(INF, 1.0), (-1.0, rng.random()), (100.0, rng.random()), (50.0, rng.random()), (99.0, 0.0)])


def _flat(runs):
    s = np.concatenate([np.asarray(x, float) for x, _, _ in runs])
    T = np.array([len(x) for x, _, _ in runs])
    return s, np.concatenate([[0], np.cumsum(T)[:-1]]), T


def test_flat_alarm_matches_cascade_alarm():
    rng = random.Random(0)
    runs = _runs(rng)
    s, starts, T = _flat(runs)
    u = np.array([x for _, _, x in runs])
    thr = [_thr(rng) for _ in runs]
    a = flat_alarm(s, starts, T, u, np.array([h for h, _ in thr]), np.array([v for _, v in thr]))
    assert a.tolist() == [alarm(x, ui, t) for (x, _, ui), t in zip(runs, thr)]


def test_flat_calls_matches_calls_tokens():
    rng = random.Random(1)
    runs = _runs(rng)
    s, starts, T = _flat(runs)
    a = np.array([rng.choice([0, rng.randint(1, len(x))]) for x, _, _ in runs])
    ones = lambda x: [1] * len(x)
    assert flat_calls(s, starts, T, a).tolist() == [calls_tokens(x, int(ai), ones(x), ones(x))[0] for (x, _, _), ai in zip(runs, a)]


def test_flat_prepost_gives_same_outcome_as_alarm():
    """Phát hiện ⇔ không bước mở nào trước τ vượt ngưỡng và có bước mở từ τ vượt; sớm ⇔ có bước mở trước τ vượt."""
    rng = random.Random(2)
    runs = _runs(rng)
    s, starts, T = _flat(runs)
    tau = np.array([t for _, t, _ in runs])
    pre, post, M = flat_prepost(s, starts, T, tau)
    assert M.tolist() == [max(x) for x, _, _ in runs]
    for i, (x, t, ui) in enumerate(runs):
        thr = _thr(rng)
        a = alarm(x, ui, thr)
        exc = lambda v: not math.isnan(v) and (v, ui) > thr
        want = "missed" if a == 0 else "premature" if a < t else "detected"
        got = "premature" if exc(pre[i]) else "detected" if exc(post[i]) else "missed"
        assert got == want, (x, t, ui, thr)


def test_wthreshold_equals_conformal_threshold_on_expanded_multiset():
    rng = np.random.default_rng(0)
    pairs = sorted((float(m), float(u)) for m, u in zip(rng.choice([0, 50, 100], 15), rng.random(15)))
    counts = rng.integers(0, 3, size=(40, 15)).astype(float)
    counts[0] = 0  # không còn task nào → h = +∞
    for alpha in (0.05, 0.1, 0.5):
        h, uh = wthreshold(pairs, counts, alpha)
        for b in range(len(counts)):
            want = conformal_threshold([p for p, c in zip(pairs, counts[b]) for _ in range(int(c))], alpha)
            assert (h[b], uh[b]) == want


def test_exact_oracle_hits_beta_exactly():
    rng = random.Random(3)
    mplus = [None if rng.random() < 0.2 else float(rng.choice([0, 50, 100])) for _ in range(40)]
    u = [rng.random() for _ in mplus]
    tasks = [f"t{rng.randint(0, 14)}" for _ in mplus]
    per = {t: tasks.count(t) for t in set(tasks)}

    def pfa(thr):
        al = {t: 0 for t in per}
        for m, ui, t in zip(mplus, u, tasks):
            al[t] += m is not None and (m, ui) > thr
        return sum(al[t] / per[t] for t in per) / len(per)

    for beta in (0.0, 0.05, 0.1, 0.3):
        thr_a, thr_b, lam = exact_oracle(mplus, u, tasks, beta)
        assert pfa(thr_a) <= beta < pfa(thr_b) and 0 <= lam < 1
        assert math.isclose((1 - lam) * pfa(thr_a) + lam * pfa(thr_b), beta, abs_tol=1e-12)
    assert exact_oracle(mplus, u, tasks, 1.0)[2] == 0.0  # β = 1: mọi run có bước mở đều báo, không cần trộn


def test_time_gate_opens_from_k0():
    assert time_gate([10, 20, 30, 40], 3) == [-1.0, -1.0, 30.0, 40.0]
    assert time_gate([10, 20], 1) == [10.0, 20.0]


def test_lm_keeps_score_order_and_breaks_ties_by_running_mean():
    v = lm([100, 50, 100])
    assert v == [100 + 100 / 101, 50 + 75 / 101, 100 + (250 / 3) / 101]
    assert lm([99, 100])[0] < lm([0, 100])[1]  # p = 99 với trung bình cao vẫn dưới p = 100 với trung bình thấp


def test_lcs_accumulates_above_half():
    assert lcs([100, 100, 0, 0, 0]) == [0.5, 1.0, 0.5, 0.0, 0.0]


def test_pick_k0_smallest_with_open_share_at_most_cap():
    assert pick_k0([4, 8], cap=0.25) == 6  # 12 step; k0 = 5: 4/12 mở; k0 = 6: 3/12


def test_rand_u_draw_zero_reproduces_main_random_gate():
    assert rand_u(2, 0, "r1", 3) == [tie_u(2, f"r1:{k}") for k in (1, 2, 3)]
    assert rand_u(2, 1, "r1", 3) == [tie_u("2#1", f"r1:{k}") for k in (1, 2, 3)]


def test_strat_diff_weights_strata_by_incorrect_count_and_drops_one_group_strata():
    # tầng 0: inc [1, 1], không [0, 1] → 0,5 (trọng số 2); tầng 1: inc [1], không [0, 0, 0] → 1 (trọng số 1); tầng 2 chỉ có nhóm "không" → bỏ
    al = np.array([[1, 1, 0, 1, 1, 0, 0, 0, 1], [0] * 9], float)
    inc = np.array([1, 1, 0, 0, 1, 0, 0, 0, 0], bool)
    strata = np.array([0, 0, 0, 0, 1, 1, 1, 1, 2])
    idx = np.arange(9)
    W = np.ones((2, 9))
    W[1, 3] = 0  # lần rút 2 bỏ task của run "không" có báo động ở tầng 0 → tầng 0 thành 1 − 0 = 1
    pt, boot = strat_diff(al, inc, strata, idx, 9, W)
    assert np.allclose(pt, [2 / 3, 0.0])
    assert np.allclose(boot[0], pt)
    assert np.allclose(boot[1], [1.0, 0.0])


def test_interp_at_interpolates_inside_increasing_curve_else_nan():
    x, y = [0.01, 0.03, 0.05], [0.1, 0.3, 0.4]
    assert math.isclose(interp_at(x, y, 0.04), 0.35)
    assert math.isnan(interp_at(x, y, 0.06))
    assert math.isnan(interp_at([0.01, 0.03, 0.03], y, 0.02))


def test_detect_before_end_counts_correct_alarms_before_the_last_three_steps():
    a = np.array([7, 8, 0, 3, 10, 5])
    tau = np.array([5, 5, 2, 4, 10, 6])
    T = np.array([10, 10, 9, 9, 12, 8])
    # a = T − 3 tính; a = T − 2 không; không báo; báo sớm (a < τ); a = τ = T − 2 không; a < τ
    assert detect_before_end(a, tau, T).tolist() == [True, False, False, False, False, False]


def test_cluster_ci_resamples_whole_groups():
    v = np.array([1.0, 1.0, 0.0, 0.0])
    g = np.array([0, 0, 1, 1])
    lo, hi = cluster_ci(np.ones(4), g, reps=200, seed=0)
    assert lo == hi == 1.0
    lo, hi = cluster_ci(v, g, reps=2000, seed=0)
    assert lo == 0.0 and hi == 1.0  # chỉ có hai cụm: mỗi lần rút cho 0, 0,5 hoặc 1


def _fake_X():
    """2 scaffold × 2 họ × 5 fold; mỗi ô–fold 3 task, mỗi task 2 run S và 1 run F⁺."""
    runs = []
    for f in range(5):
        for ag in ("OpenHands", "mini-SWE-agent"):
            for b in ("SWE", "TB"):
                for j in range(3):
                    task = f"{b}-{ag}-{f}-{j}"
                    for i, pop in enumerate(("S", "S", "F+")):
                        runs.append({"traj_id": f"{task}#{i}", "task_name": task, "fold": f, "agent": ag, "bench": b, "pop": pop, "T": 2 + i})
    R = SimpleNamespace(T=np.array([r["T"] for r in runs]), pop=np.array([r["pop"] for r in runs]), tau=np.ones(len(runs), np.int64),
                        pos={r["traj_id"]: i for i, r in enumerate(runs)})
    return SimpleNamespace(runs=runs, R=R)


def test_subsets_by_scaffold_and_family_split_test_runs_and_calibration_draws_by_cell():
    X = _fake_X()
    by_ag, by_cell = subsets(X), subsets(X, key=lambda r: (r["agent"], r["bench"]))
    for k in range(5):
        a, c = by_ag[k], by_cell[k]
        assert np.array_equal(a.idx, c.idx)
        ids = lambda sb, j: [X.runs[sb.idx[i]]["traj_id"] for i in j]
        assert sorted(sum((ids(c, j) for j in c.test.values()), [])) == sorted(r["traj_id"] for r in X.runs if r["fold"] == k)
        for (ag, b), j in c.test.items():
            assert {(X.runs[c.idx[i]]["agent"], X.runs[c.idx[i]]["bench"]) for i in j} == {(ag, b)}
        for s in range(5):
            for (ag, b) in c.test:
                want = [t for t in ids(a, a.cal[(s, ag)]) if X.runs[X.R.pos[t]]["bench"] == b]
                assert ids(c, c.cal[(s, (ag, b))]) == want and len(want) == 3


def test_cut_rows_counts_detections_inside_each_cut_and_tau_inside_excluded_window():
    R = SimpleNamespace(tau=np.array([1, 2, 3, 1]), T=np.array([4, 4, 5, 3]), task=np.array(["a", "a", "b", "b"]), pop=np.array(["F+"] * 4))
    c = p4_eval.cell(R, np.ones(4, bool))
    O = {(m, al): [np.array([4, 2, 3, 0]) if m == "L" else np.zeros(4, np.int64)] * 5 for m in EXTRA for al in p3.ALPHAS}
    got = {(r["metric"], r["cut"], r.get("method"), r.get("ref")): r["mean"] for r in cut_rows(R, O, c) if r.get("alpha", 0.1) == 0.1}
    assert got[("detect_before_end", "last1", "L", None)] == 0.5 and got[("detect_before_end", "rel20", "L", None)] == 0.5
    assert got[("detect_before_end", "last3", "L", None)] == 0.0
    assert got[("delta_detect_before_end", "last1", "L", "M1")] == 0.5
    assert got[("tau_in_cut_share", "last1", None, None)] == 0.0 and got[("tau_in_cut_share", "last3", None, None)] == 0.75
