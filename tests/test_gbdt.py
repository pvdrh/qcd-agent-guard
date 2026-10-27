import json
import math

import numpy as np

from qcd import gbdt


def _data(n, seed):
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, 4))
    X[rng.random(n) < 0.3, 0] = np.nan  # có NaN lúc train → nhánh missing_type NaN
    X[:, 2] = 1.0  # feature hằng
    X[rng.random(n) < 0.3, 3] = 0.0
    return X, (np.nan_to_num(X[:, 0]) + X[:, 3] + rng.normal(size=n) > 0).astype(float)


def _model(X, y, rounds=30, **kw):
    import lightgbm as lgb
    b = lgb.train({"objective": "binary", "num_leaves": 7, "min_data_in_leaf": 5, "verbose": -1, "seed": 0, "deterministic": True,
                   "force_row_wise": True, "num_threads": 1, **kw}, lgb.Dataset(X, y), rounds)
    return b, json.loads(json.dumps(b.dump_model()))  # đi qua chuỗi JSON như khi đọc từ file


def _missing_types(d):
    out, todo = set(), [t["tree_structure"] for t in d["tree_info"]]
    while todo:
        n = todo.pop()
        if "leaf_value" not in n:
            out.add(n["missing_type"])
            todo += [n["left_child"], n["right_child"]]
    return out


def _check(b, d, X):
    xs = X.tolist()
    assert max(abs(a - gbdt.margin(d, x)) for a, x in zip(b.predict(X, raw_score=True), xs)) <= 1e-12
    assert max(abs(a - gbdt.prob(d, x)) for a, x in zip(b.predict(X), xs)) <= 1e-12


def test_parity_with_nan_and_none_splits():
    b, d = _model(*_data(2000, 0))
    X, _ = _data(500, 1)
    X[::7, 1] = np.nan  # NaN ở feature không thiếu lúc train: nhánh None coi là 0
    assert {"NaN", "None"} <= _missing_types(d)
    _check(b, d, X)


def test_parity_with_zero_as_missing():
    b, d = _model(*_data(2000, 2), zero_as_missing=True)
    assert "Zero" in _missing_types(d)
    _check(b, d, _data(500, 3)[0])


def test_single_leaf_trees_and_early_stop():
    X = np.ones((200, 3))
    b, d = _model(X, (np.random.default_rng(4).random(200) < 0.3).astype(float), rounds=50)
    assert len(d["tree_info"]) < 50 and "leaf_value" in d["tree_info"][0]["tree_structure"]
    _check(b, d, X[:5])


def test_none_is_missing_and_large_margins_do_not_overflow():
    b, d = _model(*_data(2000, 0))
    assert gbdt.margin(d, [None, 0.5, 1.0, 0.0]) == gbdt.margin(d, [math.nan, 0.5, 1.0, 0.0])
    leaf = lambda v: {"tree_info": [{"tree_structure": {"leaf_value": v}}]}
    assert gbdt.prob(leaf(-800.0), []) == 0.0 and gbdt.prob(leaf(800.0), []) == 1.0


def _toy():
    leaf = lambda v: {"leaf_value": v}
    node = lambda f, t, mt, dl, l, r: {"split_feature": f, "threshold": t, "decision_type": "<=", "missing_type": mt, "default_left": dl,
                                       "left_child": l, "right_child": r}
    return {"tree_info": [{"tree_structure": node(0, 0.5, "NaN", True, node(1, 2.0, "Zero", False, leaf(0.1), leaf(-0.2)), leaf(0.3))},
                          {"tree_structure": leaf(0.05)},
                          {"tree_structure": node(1, -1.0, "None", True, leaf(1.0), leaf(-1.0))}]}


def test_margin_c_equals_margin_on_random_inputs_with_missing():
    import random
    m, trees, rng = _toy(), gbdt.compact(_toy()), random.Random(0)
    for _ in range(500):
        x = [rng.choice([None, math.nan, 0.0, 1e-36, rng.uniform(-3, 3)]) for _ in range(2)]
        assert gbdt.margin_c(trees, x) == gbdt.margin(m, x)
