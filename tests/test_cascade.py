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
