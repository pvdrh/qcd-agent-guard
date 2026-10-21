"""Suy luận GBDT bằng Python thuần từ JSON của LightGBM (`Booster.dump_model()`), không cần cài lightgbm.

Plugin (P5) dùng module này; P3 dùng để kiểm parity (design P3 D9). Nhánh số theo NumericalDecision của LightGBM 4.6.0:
- giá trị thiếu (None/NaN) ở nhánh có missing_type khác "NaN" được coi là 0;
- missing_type "Zero" bắt |x| ≤ 1e-35, "NaN" bắt NaN; giá trị bị bắt đi theo default_left;
- còn lại x ≤ threshold → nhánh trái.
Margin = tổng giá trị lá, cộng tuần tự theo thứ tự cây như LightGBM (math.fsum lệch khoảng 1e-14).
"""
import json
import math

ZERO = 1e-35  # kZeroThreshold của LightGBM


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _leaf(node, x):
    while "leaf_value" not in node:
        if node["decision_type"] != "<=":
            raise ValueError(f"nhánh {node['decision_type']} không được hỗ trợ (chỉ feature số)")
        v = x[node["split_feature"]]
        v = math.nan if v is None else float(v)
        mt = node["missing_type"]
        if math.isnan(v) and mt != "NaN":
            v = 0.0
        if (mt == "Zero" and abs(v) <= ZERO) or (mt == "NaN" and math.isnan(v)):
            left = node["default_left"]
        else:
            left = v <= node["threshold"]
        node = node["left_child"] if left else node["right_child"]
    return node["leaf_value"]


def margin(model, x):
    """x: giá trị feature theo thứ tự model["feature_names"] (None/NaN = thiếu) → logit p."""
    return sum(_leaf(t["tree_structure"], x) for t in model["tree_info"])


def prob(model, x):
    m = margin(model, x)
    return 1 / (1 + math.exp(-m)) if m >= 0 else math.exp(m) / (1 + math.exp(m))  # không tràn số khi |m| lớn
