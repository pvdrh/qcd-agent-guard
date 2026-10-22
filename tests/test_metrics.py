"""Hàm metric thuần của P4 (design P4 P4-D9–D11, D18, D19): bootstrap, phân vị có trọng số, kiểm định, ngưỡng oracle."""
import math

import numpy as np
import pytest

from qcd import metrics


def test_boot_counts_draw_n_tasks_per_replicate_deterministically():
    W = metrics.boot_counts(7, reps=500)
    assert W.shape == (500, 7) and (W.sum(1) == 7).all() and (W >= 0).all()
    assert np.array_equal(W, metrics.boot_counts(7, reps=500))
    idx = np.random.default_rng(0).integers(0, 7, size=(500, 7))  # cùng cách rút với p3.pooled
    assert np.array_equal(W[3], np.bincount(idx[3], minlength=7))


def test_ratio_and_task_mean_equal_point_estimate_on_identity_resample():
    idx, n = np.array([0, 0, 1, 2, 2, 2]), 3
    num = np.array([[1, 0, 1, 0, 0, 1], [1, 1, 1, 1, 1, 1]])
    den = np.ones_like(num)
    point, boot = metrics.ratio(num, den, idx, n, np.ones((1, n)))
    assert point.tolist() == pytest.approx([3 / 6, 1.0]) and boot[0].tolist() == pytest.approx(point.tolist())
    point, boot = metrics.task_mean(num, den, idx, n, np.ones((1, n)))
    assert point.tolist() == pytest.approx([(0.5 + 1 + 1 / 3) / 3, 1.0]) and boot[0].tolist() == pytest.approx(point.tolist())
    W = np.array([[2.0, 1.0, 0.0]])  # rút task 0 hai lần, task 1 một lần
    assert metrics.ratio(num[:1], den[:1], idx, n, W)[1][0, 0] == pytest.approx((2 * 1 + 1) / (2 * 2 + 1))
    assert np.isnan(metrics.ratio(num[:1], 0 * den[:1], idx, n, W)[1][0, 0])  # mẫu số 0 → không xác định
    with pytest.raises(ValueError):
        metrics.task_mean(num, np.array([[1, 1, 0, 1, 1, 1]] * 2), idx, n, W)


def test_wquantile_matches_numpy_on_repeated_sample():
    rng = np.random.default_rng(1)
    v = rng.integers(-5, 20, size=40).astype(float)
    w = rng.integers(0, 4, size=(200, 40)).astype(float)
    w[0] = 0  # mẫu rỗng
    for q in (25, 50, 75):
        got = metrics.wquantile(v, w, q)
        assert np.isnan(got[0])
        assert got[1:].tolist() == pytest.approx([np.percentile(np.repeat(v, row.astype(int)), q) for row in w[1:]])
    assert np.isnan(metrics.wquantile(np.array([]), np.ones((3, 0)), 50)).all()


def test_quantile_and_iqr_per_seed():
    idx = np.array([0, 1, 2, 3])
    vals = np.array([[1.0, 2.0, 3.0, 4.0], [5.0, 6.0, 7.0, 8.0]])
    masks = np.array([[True, True, True, True], [False, False, False, False]])
    point, boot = metrics.quantile(vals, masks, idx, np.ones((1, 4)), 50)
    assert point[0] == 2.5 and np.isnan(point[1]) and boot[0, 0] == 2.5 and np.isnan(boot[0, 1])
    assert metrics.iqr(vals[:1], masks[:1], idx, np.ones((1, 4)))[0][0] == pytest.approx(np.percentile([1, 2, 3, 4], 75) - 1.75)


def test_summary_needs_every_seed_and_drops_undefined_replicates():
    s = metrics.summary([0.1, 0.2, 0.3], np.array([[0.1, 0.2, 0.3]] * 100))
    assert s["mean"] == pytest.approx(0.2) and s["sd"] == pytest.approx(0.1) and s["lo"] == pytest.approx(0.2) and s["boot_dropped"] == 0
    s = metrics.summary([0.1, math.nan, 0.3], None)
    assert s["mean"] is None and s["n_seeds_defined"] == 2 and s["s1"] is None and s["s2"] == 0.3
    boot = np.array([[0.1, 0.2, 0.3]] * 100)
    boot[:5, 0] = np.nan  # 5% lần rút không xác định: vẫn báo CI
    assert metrics.summary([0.1, 0.2, 0.3], boot)["lo"] is not None
    boot[:6, 0] = np.nan  # 6% → không báo CI
    s = metrics.summary([0.1, 0.2, 0.3], boot)
    assert s["lo"] is None and s["boot_dropped"] == 6 and s["mean"] == pytest.approx(0.2)


def test_clopper_pearson_known_values_and_edges():
    assert metrics.clopper_pearson(5, 10) == pytest.approx((0.187086, 0.812914), abs=1e-6)
    assert metrics.clopper_pearson(0, 10)[0] == 0.0 and metrics.clopper_pearson(0, 10)[1] == pytest.approx(0.308497, abs=1e-6)
    assert metrics.clopper_pearson(10, 10) == pytest.approx((0.691503, 1.0), abs=1e-6)


def test_perm_test_formula_and_zero_columns():
    E = np.array([[1, 1], [1, -1], [-1, 1], [-1, -1]], dtype=np.int8)
    stat, p = metrics.perm_test([1.0, 1.0], E)
    assert stat == 2.0 and p == pytest.approx((1 + 2) / 5)  # |T*| ≥ 2 ở 2/4 hoán vị
    E3 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, 1], [-1, -1, 1]], dtype=np.int8)
    assert metrics.perm_test([1.0, 1.0, 0.0], E3) == metrics.perm_test([1.0, 1.0], E)  # task ngoài tập so sánh: D_t = 0
    S = metrics.sign_matrix(5, perms=1000)
    assert S.shape == (1000, 5) and set(np.unique(S)) == {-1, 1} and np.array_equal(S, metrics.sign_matrix(5, perms=1000))
    D = np.array([0.2, 0.2, 0.2, 0.0, 0.0])  # 0,2 cộng dồn bằng số thực: so sau khi làm tròn 9 chữ số
    hits = (np.round(np.abs(S.astype(float) @ D), 9) >= round(abs(D.sum()), 9)).sum()
    assert metrics.perm_test(D, S, chunk=300)[1] == (1 + hits) / 1001  # chia khối không đổi kết quả


def test_holm_hand_example():
    assert metrics.holm([0.01, 0.04, 0.03, 0.005]) == pytest.approx([0.03, 0.06, 0.06, 0.02])
    assert metrics.holm([0.5, 0.9]) == pytest.approx([1.0, 1.0])


def test_expected_pfa():
    assert metrics.expected_pfa(30, 0.1) == pytest.approx(3 / 31)
    assert metrics.expected_pfa(19, 0.05) == pytest.approx(0.05)
    assert metrics.expected_pfa(17, 0.05) == 0.0  # r = 18 > n: h = +∞


def test_oracle_threshold_picks_lowest_threshold_meeting_beta():
    pairs, tasks = [(1.0, 0.5), (3.0, 0.5), (2.0, 0.5)], ["A", "A", "B"]
    assert metrics.oracle_threshold(pairs, tasks, [False] * 3, 0.5) == ((2.0, 0.5), 0.25)
    assert metrics.oracle_threshold(pairs, tasks, [False] * 3, 0.2) == ((3.0, 0.5), 0.0)
    thr, pfa = metrics.oracle_threshold(pairs, tasks, [False, False, True], 0.2)  # run lỗi luôn báo động
    assert thr == (math.inf, 1.0) and pfa == 0.5
    with pytest.raises(ValueError):
        metrics.oracle_threshold([], [], [], 0.1)
