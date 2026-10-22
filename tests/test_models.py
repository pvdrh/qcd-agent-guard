import math

import numpy as np
import pytest

from qcd.features import FEATURES
from qcd.models import llr_stats, m1_fit, m1_margin, m2_fit, m2_margin

CFG = {"num_leaves": 7, "learning_rate": 0.1, "n_estimators": 20, "min_child_samples": 5, "feature_fraction": 0.7,
       "bagging_fraction": 0.7, "lambda_l2": 1.0}


def _xy(n=400, seed=0):
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, len(FEATURES)))
    X[rng.random((n, len(FEATURES))) < 0.2] = np.nan
    return X, (np.nan_to_num(X[:, 0]) + rng.normal(size=n) > 0).astype(float)


def test_llr_stats_clips_then_accumulates():
    assert llr_stats([2.0, -5.0, 1.0], 0.0, 0.0, math.inf) == [2.0, 0.0, 1.0]
    assert llr_stats([5.0, 5.0], 1.0, 0.5, 3.0) == [2.5, 5.0]  # ℓ = clip(4) = 3, trừ δ = 0,5
    assert llr_stats([-9.0], 0.0, 0.0, 3.0) == [0.0]


def test_llr_stats_rejects_nan_margin():
    """D8: NaN phải tới được CUSUM để thành run lỗi; clip không được biến NaN thành +c."""
    for c in (3.0, math.inf):
        with pytest.raises(ValueError, match="NaN"):
            llr_stats([0.0, math.nan, 0.0], 0.0, 0.0, c)


def test_m1_is_deterministic_and_seed_drives_bagging():
    X, y = _xy()
    a = m1_fit(X, y, CFG, 0)
    assert a.model_to_string() == m1_fit(X, y, CFG, 0).model_to_string()
    assert m1_margin(a, X).shape == (len(X),)
    assert not np.array_equal(m1_margin(a, X), m1_margin(m1_fit(X, y, CFG, 1), X))


def test_m2_statistics_come_from_training_data():
    X, y = _xy()
    model, converged = m2_fit(X, y, 1.0)
    assert converged and np.allclose(model[0].statistics_, np.nanmedian(X, axis=0))
    assert model[-1].coef_.shape[1] == 2 * len(FEATURES)  # cột nào cũng có thiếu → mỗi cột thêm 1 cờ thiếu
    assert m2_margin(model, X[:3]).shape == (3,)


def test_m1_fit_accepts_other_widths_and_keeps_feature_names_at_49():
    """Design P4 P4-D1: biến thể có 22–50 cột; ma trận 49 cột giữ tên FEATURES như P3."""
    X, y = _xy()
    for width in (22, 49, 50):
        b = m1_fit(np.resize(X, (len(X), width)), y, CFG, 0)
        assert b.num_feature() == width and (b.feature_name() == list(FEATURES)) == (width == 49)
