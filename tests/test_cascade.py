import pytest

from qcd.cascade import calls_tokens, gated, l2, pick_gamma


def test_gated_closes_where_m1_below_gamma():
    assert gated([10, 80, 90], [0.0, 2.0, 1.0], 1.5) == [-1.0, 80.0, -1.0]
    assert gated([10, 80], [0.0, 0.0], 0) == [10.0, 80.0]  # γ = 0: cổng luôn mở (W ≥ 0)


def test_l2_needs_two_consecutive_high_scores():
    assert l2([90, 10, 90, 95]) == [90.0, 10.0, 10.0, 90.0]


def test_calls_tokens_counts_open_steps_until_alarm():
    stats = [-1.0, 50.0, -1.0, 70.0, 80.0]  # cổng mở ở bước 2, 4, 5
    prompt, out = [100, 200, 300, 400, 500], [1, 1, 1, 1, 1]
    n, hit, miss, o = calls_tokens(stats, alarm=4, prompt=prompt, out=out)
    assert n == 2 and hit == 200 and miss == 200 + 200 and o == 2  # bước 2: miss 200; bước 4: hit 200 (tiền tố của bước 2), miss 200
    assert calls_tokens(stats, alarm=0, prompt=prompt, out=out)[0] == 3  # không báo động: tới hết run


def test_pick_gamma_is_smallest_with_open_share_at_most_cap():
    w = {"a": [0.0, 0.0, 3.0, 5.0], "b": [0.0, 1.0, 1.0, 9.0]}  # 8 step
    assert pick_gamma(w, (0, 1, 2, 4), cap=0.25) == 4  # γ=2: 3/8 mở; γ=4: 2/8
    with pytest.raises(ValueError):
        pick_gamma(w, (0, 1), cap=0.25)


def test_series_counts_refused_apart_from_missing_and_carries_score():
    from qcd.cascade import series
    u = {"prompt_tokens": 10, "completion_tokens": 1}
    raw = {1: {"score": 20, "usage": u}, 2: {"score": None, "usage": u}, 4: {"score": None, "refused": True, "usage": None}}
    p, prompt, out, missing, refused = series(raw, 4)
    assert p == [20, 20, 20, 20] and missing == 2 and refused == 1 and prompt == [10, 0, 0, 0]


def test_threshold_rows_count_infinite_and_ceiling_cells():
    from qcd.cascade import threshold_rows
    inf = float("inf")
    TH = {("L", 0, 0, "A", 0.1): ((100.0, 0.3), 30, ""), ("L", 0, 1, "A", 0.1): ((inf, inf), 15, "few"),
          ("L", 0, 0, "B", 0.1): ((70.0, 0.5), 40, "")}
    r = {x["scope"]: x for x in threshold_rows(TH)}
    assert (r["all"]["n_cells"], r["all"]["n_inf"], r["all"]["n_at_100"]) == (3, 1, 1)
    assert (r["A"]["n_cells"], r["A"]["n_inf"], r["A"]["n_at_100"]) == (2, 1, 1) and r["B"]["n_at_100"] == 0


def test_cost_check_compares_simulated_and_measured_cache_split():
    from qcd.cascade import cost_check
    u = lambda p, h: {"prompt_tokens": p, "completion_tokens": 1, "prompt_cache_hit_tokens": h, "prompt_cache_miss_tokens": p - h}
    raw = {"r": {1: {"score": 5, "usage": u(100, 0)}, 2: {"score": 7, "usage": u(150, 64)}}}
    sc = {"r": ([5, 7], [100, 150], [1, 1], 0, 0)}
    r = {x["metric"]: x["mean"] for x in cost_check(raw, sc, "deepseek-flash")}
    assert (r["hit_sim"], r["miss_sim"], r["hit_meas"], r["miss_meas"]) == (100, 150, 64, 186)  # mô phỏng: bước 2 trúng cả prompt bước 1
    assert abs(r["usd_meas_offpeak"] - (64 * 0.003 + 186 * 0.15 + 2 * 0.6) / 1e6) < 1e-15


def test_gated_l2_takes_min_over_last_two_open_steps():
    from qcd.cascade import gated_l2
    # cổng mở ở bước 1, 3, 4: bước 3 so với bước 1 (bước mở trước đó), không với bước 2 (không gọi LLM)
    assert gated_l2([90, 99, 80, 95], [1.0, 0.0, 1.0, 1.0], 0.5) == [90.0, -1.0, 80.0, 80.0]


def test_rand_w_is_deterministic_and_opens_about_q():
    from qcd.cascade import rand_w
    w = rand_w(0, "run-a", 4000, 0.24)
    assert w == rand_w(0, "run-a", 4000, 0.24) and w != rand_w(1, "run-a", 4000, 0.24)
    assert set(w) <= {0.0, 1.0} and abs(sum(w) / 4000 - 0.24) < 0.03
