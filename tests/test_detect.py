import random

from qcd.detect import (conformal_threshold, cusum, first_alarm, insample_threshold, one_run_per_task, outcome, outer_roles,
                        tau_hat, tie_u, tune_objective)

INF = float("inf")


def test_cusum():
    assert cusum([1, -2, 3]) == [1, 0, 3] and cusum([1, -2, 3], 0.5) == [0.5, 0, 2.5]


def test_conformal_threshold_finite_only_with_enough_tasks():
    p = lambda n: [(float(i), 0.5) for i in range(n)]
    assert conformal_threshold(p(19), 0.05)[0] == 18.0 and conformal_threshold(p(18), 0.05)[0] == INF
    assert conformal_threshold(p(9), 0.1)[0] == 8.0 and conformal_threshold(p(8), 0.1)[0] == INF


def test_insample_threshold():
    p = [(float(i), 0.5) for i in range(10)]
    assert insample_threshold(p) == (8.0, 0.5) and insample_threshold(p[:1]) == (0.0, 0.5) and insample_threshold([]) == (INF, 1.0)


def test_tune_objective_is_strict_detection_rate_on_f_plus():
    """Dữ liệu tổng hợp. Ngưỡng của A = cặp nhỏ thứ ⌈0,9·10⌉ = (8, 0,5); B không có run S nên h = ∞; F0 không vào mẫu số."""
    run = lambda stats, agent, pop, tau: {"stats": stats, "u": 0.5, "agent": agent, "pop": pop, "tau": tau}
    s = [run([float(i)], "A", "S", None) for i in range(10)]
    f = [run([0, 9, 9], "A", "F+", 2), run([9, 9], "A", "F+", 2), run([0, 0], "A", "F+", 1), run([99], "B", "F+", 1)]
    assert tune_objective(s + f + [run([99], "A", "F0", None)]) == 0.25


def test_first_alarm_uses_tie_breaking():
    assert first_alarm([0, 1, 2, 1], 0.1, (1.5, 0.3)) == 3
    assert first_alarm([0, 1, 2], 0.7, (2.0, 0.5)) == 3 and first_alarm([0, 1, 2], 0.2, (2.0, 0.5)) is None
    assert first_alarm([5, 6], 0.9, (INF, 1.0)) is None


def test_outcome_and_tau_hat():
    assert [outcome(3, 5), outcome(5, 5), outcome(None, 5)] == ["premature", "detected", "missed"]
    assert tau_hat([1, 0, 2, 3], 4) == 3 and tau_hat([1, 2, 3], 3) == 1


def test_roles_and_sampling():
    assert outer_roles(4) == {"test": 4, "cal": 0, "train": [1, 2, 3]}
    runs = [("a1", "A"), ("a2", "A"), ("b1", "B")]
    sel = one_run_per_task(runs, 0)
    assert len(sel) == 2 and "b1" in sel and sel == one_run_per_task(runs, 0)
    assert {one_run_per_task([("a1", "A"), ("a2", "A")], s)[0] for s in range(20)} == {"a1", "a2"}  # seed đổi thì rút khác
    assert 0 <= tie_u(0, "x") < 1 and tie_u(0, "x") != tie_u(1, "x") and tie_u(0, "x") == tie_u(0, "x")


def _realized_pfa(alpha, tie_break, reps=200, n_cal=50, n_test=2000):
    """Thống kê rời rạc (max ∈ {0, 1, 2}, xác suất 0,5/0,3/0,2): PFA thực trung bình qua nhiều lần hiệu chỉnh."""
    rng, vals = random.Random(0), [0.0, 1.0, 2.0]
    draw = lambda: rng.choices(vals, [0.5, 0.3, 0.2])[0]
    total = 0.0
    for _ in range(reps):
        cal = [(draw(), rng.random() if tie_break else 0.0) for _ in range(n_cal)]
        thr = conformal_threshold(cal, alpha)
        test = [(draw(), rng.random() if tie_break else 0.0) for _ in range(n_test)]
        total += sum(first_alarm([m], u, thr) is not None for m, u in test) / n_test
    return total / reps


def test_tie_breaking_makes_discrete_statistics_use_alpha():
    assert 0.08 <= _realized_pfa(0.1, tie_break=True) <= 0.105
    assert _realized_pfa(0.1, tie_break=False) < 0.05  # không phá hòa: thống kê rời rạc dùng ít hơn α nhiều


def test_first_alarm_accepts_threshold_read_back_from_json():
    """V43: ngưỡng lưu qua JSON thành list; so sánh tuple với list không được ném lỗi."""
    assert first_alarm([0, 20], 0.7, [18.0, 0.5]) == 2 and first_alarm([0, 1], 0.7, [INF, 1.0]) is None


def test_nan_is_rejected_loudly():
    """V45: NaN không được âm thầm đặt lại CUSUM hoặc làm ngưỡng phụ thuộc thứ tự."""
    import pytest
    with pytest.raises(ValueError):
        cusum([1.0, float("nan")])
    with pytest.raises(ValueError):
        conformal_threshold([(float("nan"), 0.3)] + [(float(i), 0.5) for i in range(19)], 0.05)


def test_nan_from_inf_and_in_statistics_is_rejected():
    """Review cuối M4: inf − inf trong CUSUM, NaN trong s_k của first_alarm và trong max của run S đều phải báo lỗi (Phần B điểm 14)."""
    import pytest
    with pytest.raises(ValueError):
        cusum([INF, -INF, 1.0])
    with pytest.raises(ValueError):
        first_alarm([0.0, float("nan"), 5.0], 0.5, (1.0, 0.5))
    with pytest.raises(ValueError):
        tune_objective([{"pop": "S", "agent": "a", "stats": [1.0, float("nan")], "u": 0.5},
                        {"pop": "F+", "agent": "a", "stats": [2.0], "u": 0.5, "tau": 1}])
