"""M1 (LightGBM) và M2 (logistic regression): chấm điểm từng step → margin = logit p_k; thống kê LLR-CUSUM.

Phần B §3 và phụ lục; design P3 D2–D4.
"""
import warnings

from qcd.detect import cusum
from qcd.features import FEATURES

SCORER_KEYS = ("num_leaves", "learning_rate", "n_estimators", "min_child_samples", "feature_fraction", "bagging_fraction", "lambda_l2")


def m1_fit(X, y, cfg, seed, threads=4):
    """D2: LightGBM binary; cfg có SCORER_KEYS (δ, c của cấu hình dùng ở llr_stats)."""
    import lightgbm as lgb
    params = {"objective": "binary", "num_leaves": cfg["num_leaves"], "learning_rate": cfg["learning_rate"],
              "min_data_in_leaf": cfg["min_child_samples"], "feature_fraction": cfg["feature_fraction"],
              "bagging_fraction": cfg["bagging_fraction"], "bagging_freq": 1 if cfg["bagging_fraction"] < 1 else 0,
              "lambda_l2": cfg["lambda_l2"], "seed": seed, "deterministic": True, "force_row_wise": True,
              "num_threads": threads, "verbose": -1}
    names = list(FEATURES) if X.shape[1] == len(FEATURES) else "auto"  # biến thể P4 có số cột khác 49 (design P4 P4-D1)
    return lgb.train(params, lgb.Dataset(X, y, feature_name=names), num_boost_round=cfg["n_estimators"])


def m1_margin(booster, X):
    return booster.predict(X, raw_score=True)


def m2_fit(X, y, C):
    """D3: điền trung vị + cờ thiếu → chuẩn hóa → LR L2; mọi thống kê fit trên tập train. → (pipeline, hội tụ hay không)."""
    from sklearn.exceptions import ConvergenceWarning
    from sklearn.impute import SimpleImputer
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    model = make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler(),
                          LogisticRegression(penalty="l2", C=C, solver="lbfgs", max_iter=1000))
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always", ConvergenceWarning)
        model.fit(X, y)
    return model, not any(issubclass(w.category, ConvergenceWarning) for w in caught)


def m2_margin(model, X):
    return model.decision_function(X)


def llr_stats(margins, logit_pi, delta, c):
    """D4: s_k = CUSUM(ℓ, δ) với ℓ_k = clip(margin_k − logit π, −c, c); c = ∞ là không chặn."""
    return cusum([max(min(float(m) - logit_pi, c), -c) for m in margins], delta)  # giá trị đứng trước: NaN đi tiếp tới CUSUM (D8)
