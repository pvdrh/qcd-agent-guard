# P3 — Plan thực thi: tune, train lại, hiệu chỉnh, hai điểm dừng

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

- **Ngày lập:** 2026-10-21.
- **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-21. Cách thực thi: native (mình làm tuần tự trong phiên). Có code review độc lập ở Task 8, trước mọi run.
- **Spec:**
  - thiết kế `docs/2026-10-21-p3-design/design.md`;
  - amendment 1 của Phần B `docs/2026-10-21-p3-design/preregistration-part-b-amendment-1.md`;
  - cả hai được duyệt ở quyết định #16.
  - Thủ tục gốc: Phần B `docs/2026-10-21-p2-design/preregistration-part-b.md` (commit `36dbd4c`).
  - Người thực thi đọc cả spec lẫn plan.
- **Plan tổng thể:** `plans/2026-10-20-research-plan-codetracebench.md`, mục P3.
- **Đã chạy thử trước khi trình duyệt:**
  - Toàn bộ code trong plan đã chạy trên một bản sao của repo trong scratchpad: 23 test mới pass trên dữ liệu tổng hợp.
  - `load()` chạy trên dữ liệu thật: 2.765 run, 119.225 step, quần thể khớp run P1.
  - Khi thực thi vẫn theo TDD: viết test, thấy test fail, rồi mới viết code.

**Goal:** Tune mọi phương pháp bằng inner CV, train lại mỗi outer fold × 5 seed, đặt ngưỡng conformal, kiểm hai điểm dừng và xuất M1 ra JSON. Không tính metric nào trên fold test.

**Architecture:**
- `qcd/models.py`: M1 (LightGBM) và M2 (LR). Cả hai trả margin = logit p_k; `llr_stats` biến margin thành CUSUM.
- `qcd/gbdt.py`: suy luận từ JSON bằng Python thuần, dùng cho plugin và parity.
- `qcd/dubey.py` + `qcd/dubey_runner.py`: B3 chạy theo lô, Episode dựng một lần cho mọi job.
- `qcd/p3.py`: một bộ điều phối chung cho 7 phương pháp, gồm hai lệnh `tune` (đợt 1, đợt 2) và `final`.
  - Mọi phương pháp đi qua cùng hàm mục tiêu, cùng hàm hiệu chỉnh và cùng hai điểm dừng.

**Tech Stack:**
- Python 3.10.0; numpy 1.26.4; pandas 2.3.1; pyarrow 21.0.0; lightgbm 4.6.0; scikit-learn 1.7.1; psutil 7.2.2.
  - Tất cả đã cài sẵn; không thêm dependency.
- Venv Dubey: Python 3.13, code của tác giả ở `d756e2d`.

## Global Constraints

- **Không sửa** `qcd/features.py`, `detect.py`, `baselines.py`, `textops.py`, `labels.py`, `adapters.py`. Phần B ghim `a18de8c`.
  - Chỉ thêm file mới, và sửa `qcd/dubey.py`, `qcd/dubey_runner.py` theo đúng Task 3.
- **Thủ tục:**
  - Mọi thay đổi thủ tục đánh giá phải viết thành amendment, có user duyệt (Phần B §10).
  - Chi tiết cài đặt theo design P3 §5 (D1–D16) và amendment 1 (E1–E3).
- **Không tính metric nào trên fold test** (D13). Fold test chỉ được chấm rồi ghi vào `predictions.parquet`.
- **Lệnh đọc dữ liệu** chạy dạng `python -I -X utf8 …`. `qcd/p3.py` tự chèn gốc repo vào `sys.path`, như `qcd/features.py`.
- **Run kết quả** (CLAUDE.md §12):
  - commit code trước rồi mới chạy;
  - trong lúc run đang chạy: không commit, không sửa `qcd/`;
  - run chỉ hợp lệ khi `params.json` ghi `code_dirty: false`;
  - kết quả ghi vào `results/<thí-nghiệm>/YYYYMMDD-HHMMSS_seed0/` (`params.json`, `table.csv`, `env.txt`); không sửa tay.
- **File lớn** (dự đoán, model JSON) để trong `data/processed/codetracebench-aa213b8/p3/` (junction sang D:), không commit. sha256 ghi trong `params.json`.
- **Seed** 0–4; tune dùng seed 0. **α** ∈ {0,05; 0,1}. Parity ≤ 1e-6.
- **Commit:** theo conventional commits, mô tả tiếng Việt, kết thúc bằng dòng `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Push chỉ khi user yêu cầu.
- **Lệnh test:** `python -m pytest -q tests/`.

## Review Focus

Năm loại đầu vào hoặc tình huống mà spec ngụ ý nhưng dễ gây lỗi nhất; mỗi dòng đã có test ở task tương ứng:

1. **Run lỗi trên dữ liệu thật** (NaN trong thống kê, episode hỏng của B3):
   - run F⁺ lỗi có τ = 1 phải là bỏ lỡ, không phải phát hiện;
   - run S lỗi là có báo động, kể cả khi h = +∞;
   - lỗi fit chỉ hỏng job đó.
   - Test: Task 3 (`test_fit_error_is_per_job_and_bad_episode_is_per_run`), Task 5 (`test_failed_runs_are_encoded_per_population`, `test_tripwire_stops_on_failures`).
2. **Fold hiệu chỉnh thiếu scaffold hoặc ít task**, và run lỗi làm h = +∞: phải ghi rõ lý do ("few" hay "failed"); ô của điểm dừng (i) không có fold hữu hạn ghi "untestable". Test: Task 6 (`test_calibrate_reports_why_threshold_is_infinite`, `test_halves_and_pooled`).
3. **Run dài bị ngắt rồi chạy lại:** chỉ dùng lại khối cache cùng commit và cùng đầu vào; khác thì tính lại. Test: Task 5 (`test_cache_reuses_blocks_only_for_same_key`).
4. **`qcd/` đổi giữa các đợt chạy:** `tune 2` và `final` phải từ chối. Test: Task 5 (`test_same_qcd_refuses_unknown_commit`).
5. **Hòa do sai số số thực** khi chọn cấu hình và ở điểm dừng (ii): so sau khi làm tròn 9 chữ số, hòa → id nhỏ. Test: Task 5 (`test_select_rounds_ties_and_prefers_lower_id`).

---

## 1. Mục tiêu và tiêu chí nghiệm thu (DoD)

Tiêu chí của thiết kế (design P3 §1, P3-1 đến P3-9) là DoD của plan này. Thêm:

| ID | Tiêu chí | Kiểm chứng bằng |
|---|---|---|
| T1 | Mọi test pass: 175 test cũ, 23 test mới trên dữ liệu tổng hợp và 1 test trên dữ liệu thật. | `python -m pytest -q tests/` |
| T2 | Có run đo thời gian B3. Ước tính không vượt 24 giờ CPU và 12 GB RAM, hoặc user đã quyết lịch chạy. | `results/p3-b3-timing/<run>` |
| T3 | Code review độc lập xong trước khi chạy tune. Mọi phát hiện Critical/Important đã sửa theo TDD; phát hiện còn lại ghi lý do. | Ghi chú review trong ledger; commit sửa |
| T4 | 2 run `p3-tune` và 1 run `p3-final`, cùng `qcd/`, `code_dirty: false`, không commit nào giữa `started_at` và `finished_at`. Điểm dừng (ii) và (i) có kết quả. | `params.json`; `git log` |
| T5 | Plan tổng thể (mục P3), `CLAUDE.md` và README ghi trạng thái và run của P3. | `git diff` |

**Không thuộc DoD:** mọi metric trên fold test, kiểm định, ablation, RQ3 (thuộc P4).

## 2. Giả định và ẩn số

| ID | Giả định / ẩn số | Ảnh hưởng nếu sai | Giải quyết ở đâu | Dự phòng |
|---|---|---|---|---|
| U1 | Chi phí và RAM thật của B3 | Lịch chạy | Đo thăm dò trước khi lập plan (§6). Task 7 đo lại thành run. | Vượt 24 giờ CPU hoặc 12 GB RAM → hỏi user. Không giảm ngân sách tune (Phần B §4). |
| U2 | Runner theo lô cho cùng số với runner đã ghim | B3 lệch Phần B | Task 3: test so với runner ở `a18de8c`, sai số ≤ 1e-12. Đã qua khi chạy thử. | Lệch → dừng, debug. |
| U3 | Máy bật liên tục trong lúc chạy dài | Run dừng giữa chừng | Checkpoint với user trước Task 9 | Cache theo khối (D10) cho phép chạy tiếp. |
| U4 | Điểm dừng (ii) kích hoạt | Không chạy đợt 2 | Task 9 | Báo user; không tự đổi metric (Phần B §9). |
| U5 | Điểm dừng (i) kích hoạt | Phải debug | Task 11 | Phản ứng định trước ở amendment 1 E1.7. |
| U6 | Run lỗi hoặc cấu hình lỗi trên dữ liệu thật | Tripwire dừng run | Task 9–11 | Debug; không phải lỗi code thì báo user. |

## 3. Phương án đã cân nhắc

Phương án về kiến trúc, B3 và điểm dừng (i) nằm ở design P3 §6. Ở mức plan:

| Vấn đề | Phương án | Chọn | Lý do |
|---|---|---|---|
| Thứ tự review và chạy | (a) review cuối nhánh sau khi chạy; (b) code review độc lập trước khi chạy | (b) | Lỗi tìm ra sau khi chạy buộc chạy lại nhiều giờ. Review cuối của executing-plans chỉ còn phần tài liệu và kết quả. |
| Lỗi khi fit một job của B3 | (a) hỏng cả lần gọi runner (câu chữ D14 của design); (b) bắt theo job | (b) | Đúng với amendment 1 E2.4 ("lỗi khi fit cả một cấu hình"): một cấu hình lỗi không kéo theo 29 cấu hình khác. Đây là cách cài, không đổi thủ tục. |
| Lúc chạy dài | (a) chạy ngay sau review; (b) hỏi user lúc bắt đầu | (b) | Máy của user bận nhiều giờ; một checkpoint duy nhất trước Task 9. |
| Cách thực thi | (a) native; (b) subagent cho từng task | (a), khuyến nghị | Các task phụ thuộc chặt vào giao diện chung của `qcd/p3.py`; review độc lập có ở Task 8. |

## 4. Cấu trúc file

| File | Trách nhiệm | Task |
|---|---|---|
| `qcd/gbdt.py` (mới) | Suy luận từ JSON của LightGBM | 1 |
| `qcd/models.py` (mới) | M1, M2, `llr_stats` | 2 |
| `qcd/dubey.py`, `qcd/dubey_runner.py` (sửa) | B3 theo lô | 3 |
| `qcd/p3.py` (mới) | Cấu hình, fold, nạp dữ liệu, thống kê 7 phương pháp, tune, final | 4, 5, 6 |
| `tests/test_gbdt.py`, `tests/test_models.py`, `tests/test_p3.py`, `tests/test_p3_real.py` (mới); `tests/test_dubey.py` (thêm) | Test | 1–6 |
| `docs/2026-10-21-p3-design/scripts/b3_timing.py` (mới) | Đo thời gian B3 | 7 |

---

## 5. Các task

Thứ tự phụ thuộc: 1, 2, 3 độc lập → 4 → 5 → 6 → 7 → 8 → checkpoint user → 9 → 10 → 11 → 12.

### Task 1: Suy luận GBDT từ JSON (`qcd/gbdt.py`)

**Files:** Create `qcd/gbdt.py`, `tests/test_gbdt.py`

**Interfaces:**
- Consumes: JSON của `lightgbm.Booster.dump_model()`.
- Produces:
  - `gbdt.load(path) -> dict`;
  - `gbdt.margin(model: dict, x: list[float | None]) -> float`;
  - `gbdt.prob(model: dict, x) -> float`.

- [ ] **Bước 1: Viết test fail** — `tests/test_gbdt.py`:

```python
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
```

- [ ] **Bước 2: Chạy, thấy fail.** `python -m pytest -q tests/test_gbdt.py`. Expected: lỗi khi thu thập test, `ModuleNotFoundError: No module named 'qcd.gbdt'`.
- [ ] **Bước 3: Viết code** — `qcd/gbdt.py`:

```python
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
```

- [ ] **Bước 4: Chạy, thấy pass.** `python -m pytest -q tests/test_gbdt.py`. Expected: `4 passed`.
- [ ] **Bước 5: Commit:** `feat(p3): suy luận GBDT bằng Python thuần từ JSON của LightGBM`.

### Task 2: M1, M2 và LLR-CUSUM (`qcd/models.py`)

**Files:** Create `qcd/models.py`, `tests/test_models.py`

**Interfaces:**
- Consumes: `qcd.detect.cusum`, `qcd.features.FEATURES`.
- Produces:
  - `SCORER_KEYS` (7 khóa của LightGBM);
  - `m1_fit(X, y, cfg, seed, threads=4) -> lightgbm.Booster`; `m1_margin(booster, X) -> np.ndarray`;
  - `m2_fit(X, y, C) -> (Pipeline, bool hội tụ)`; `m2_margin(model, X) -> np.ndarray`;
  - `llr_stats(margins, logit_pi, delta, c) -> list[float]`.

- [ ] **Bước 1: Viết test fail** — `tests/test_models.py`:

```python
import math

import numpy as np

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
```

- [ ] **Bước 2: Chạy, thấy fail.** `python -m pytest -q tests/test_models.py`. Expected: `ModuleNotFoundError: No module named 'qcd.models'`.
- [ ] **Bước 3: Viết code** — `qcd/models.py`:

```python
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
    return lgb.train(params, lgb.Dataset(X, y, feature_name=list(FEATURES)), num_boost_round=cfg["n_estimators"])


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
    return cusum([max(-c, min(c, float(m) - logit_pi)) for m in margins], delta)
```

- [ ] **Bước 4: Chạy, thấy pass.** `python -m pytest -q tests/test_models.py`. Expected: `3 passed`.
- [ ] **Bước 5: Commit:** `feat(p3): M1 (LightGBM), M2 (LR) và thống kê LLR-CUSUM`.

### Task 3: Runner Dubey theo lô (`qcd/dubey.py`, `qcd/dubey_runner.py`)

**Files:** Modify `qcd/dubey.py` (thay hàm `run_dubey`), `qcd/dubey_runner.py` (thay toàn bộ), `tests/test_dubey.py` (thêm 3 test).

**Interfaces:**
- Consumes: `DUBEY_REPO`, `DUBEY_PY`, `RUNNER`, `DUBEY_COMMIT` (đã có).
- Produces:
  - `THREADS_1: dict` (biến môi trường cho tiến trình con);
  - `run_dubey_batch(fit, score, jobs, channels) -> list[dict]`:
    - mỗi phần tử là `{"runs": {traj_id: {"stat": [...], "channels"?: [[...]]} | {"error": str}}}`, hoặc `{"error": str}` khi fit của job đó lỗi;
  - `run_dubey(fit, score, config, seed)` giữ giao diện cũ (1 job, có kênh; fit lỗi → `RuntimeError`).

- [ ] **Bước 1: Viết test fail** — thêm vào `tests/test_dubey.py`, ngay sau dòng `CFG = …`:

```python
PINNED = "a18de8c"  # commit code mà Phần B ghim
```

và cuối file:

```python
@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_batch_equals_single_jobs():
    """Một lần gọi nhiều job (dùng chung Episode, monitor chạy nối tiếp) cho đúng số của từng job gọi riêng (design P3 D7)."""
    from qcd.dubey import run_dubey_batch
    fit, score = _episodes(20, 1), _episodes(3, 2)
    jobs = [{"config": CFG, "seed": 0}, {"config": {**CFG, "channels": ["e", "m", "x"], "K": 2}, "seed": 3}]
    for job, got in zip(jobs, run_dubey_batch(fit, score, jobs, True)):
        want = run_dubey(fit, score, job["config"], job["seed"])
        for k, w in want.items():
            g = got["runs"][k]
            assert max(abs(a - b) for a, b in zip(g["stat"], w["stat"])) <= 1e-12 and len(g["stat"]) == len(w["stat"])
            assert all(max(abs(a - b) for a, b in zip(gc, wc)) <= 1e-12 for gc, wc in zip(g["channels"], w["channels"]))


@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_batch_runner_matches_pinned_runner(tmp_path):
    """Runner theo lô cho cùng số với runner ở commit Phần B ghim (a18de8c), 1 job có kênh."""
    import json
    import subprocess
    from pathlib import Path
    from qcd.dubey import DUBEY_REPO, THREADS_1
    root = Path(__file__).resolve().parents[1]
    old = tmp_path / "old_runner.py"
    old.write_text(subprocess.run(["git", "show", f"{PINNED}:qcd/dubey_runner.py"], capture_output=True, text=True, encoding="utf-8",
                                  cwd=root, check=True).stdout, encoding="utf-8")
    fit, score = _episodes(20, 1), _episodes(3, 2)
    req, resp = tmp_path / "req.json", tmp_path / "resp.json"
    req.write_text(json.dumps({"repo": DUBEY_REPO, "fit": fit, "score": score, "config": CFG, "seed": 0}), encoding="utf-8")
    subprocess.run([DUBEY_PY, "-I", "-X", "utf8", str(old), str(req), str(resp)], check=True, capture_output=True,
                   env={**os.environ, **THREADS_1})
    want, got = json.loads(resp.read_text(encoding="utf-8")), run_dubey(fit, score, CFG, 0)
    assert sorted(got) == sorted(want)
    for k, w in want.items():
        assert max(abs(a - b) for a, b in zip(got[k]["stat"], w["stat"])) <= 1e-12


@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_fit_error_is_per_job_and_bad_episode_is_per_run():
    """Amendment 1 E2: fit lỗi chỉ hỏng job đó; episode hỏng chỉ hỏng run đó."""
    from qcd.dubey import run_dubey_batch
    score = _episodes(2, 2)
    score["bad"] = [dict(s, latency_s=-1.0) for s in next(iter(score.values()))]  # TraceSchemaError khi dựng Episode
    good, bad = run_dubey_batch(_episodes(8, 1), score, [{"config": CFG, "seed": 0}, {"config": {**CFG, "K": 0}, "seed": 0}], False)
    assert "K must be >= 1" in bad["error"] and "TraceSchemaError" in good["runs"]["bad"]["error"]
    assert all(len(v["stat"]) == 12 and "channels" not in v for k, v in good["runs"].items() if k != "bad")
```

- [ ] **Bước 2: Chạy, thấy fail.** `python -m pytest -q tests/test_dubey.py`. Expected: 3 test mới fail (`ImportError: cannot import name 'run_dubey_batch'` / `'THREADS_1'`), 6 test cũ pass.
- [ ] **Bước 3: Viết code.**
  - Trong `qcd/dubey.py`, thay toàn bộ hàm `run_dubey` (từ `def run_dubey(` tới hết file) bằng đoạn dưới. Sửa bằng công cụ Edit, không dùng heredoc của Bash, vì heredoc làm mất dấu `\` trong `\n`.

```python
THREADS_1 = {"OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1"}  # tiến trình con chạy song song (D7)


def run_dubey_batch(fit, score, jobs, channels):
    """Fit ChannelMaxESNMonitor(cusum=True) trên `fit` (chỉ run S) cho từng job {"config", "seed"}, chấm `score` (design P3 D7).

    → list theo jobs: {"runs": {traj_id: {"stat", "channels"?} | {"error"}}}, hoặc {"error"} khi fit của job đó lỗi.
    """
    git = lambda *a: subprocess.run(["git", "-C", DUBEY_REPO, *a], capture_output=True, text=True).stdout.strip()
    if git("rev-parse", "HEAD") != DUBEY_COMMIT or git("status", "--porcelain"):
        raise RuntimeError(f"code Dubey ở {DUBEY_REPO} không đúng commit đã ghim {DUBEY_COMMIT} hoặc có thay đổi chưa commit")
    with tempfile.TemporaryDirectory(prefix="dubey-") as d:
        req, resp = os.path.join(d, "request.json"), os.path.join(d, "response.json")
        with open(req, "w", encoding="utf-8") as f:
            json.dump({"repo": DUBEY_REPO, "fit": fit, "score": score, "jobs": jobs, "channels": channels}, f, ensure_ascii=False)
        # -X utf8: stdio của tiến trình con là UTF-8 (mặc định cp1252 trên Windows dưới -I)
        r = subprocess.run([DUBEY_PY, "-I", "-X", "utf8", RUNNER, req, resp], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", env={**os.environ, **THREADS_1})
        if r.returncode:
            raise RuntimeError(f"dubey_runner thất bại (exit {r.returncode}):\n{r.stderr[-3000:]}")
        with open(resp, encoding="utf-8") as f:
            return json.load(f)


def run_dubey(fit, score, config, seed):
    """Một job, có kênh → {traj_id: {"stat": thống kê theo step (max qua kênh), "channels": CUSUM từng kênh} | {"error"}}.

    Fit lỗi → RuntimeError.
    """
    out = run_dubey_batch(fit, score, [{"config": config, "seed": seed}], True)[0]
    if "error" in out:
        raise RuntimeError(f"dubey_runner: fit lỗi: {out['error']}")
    return out["runs"]
```

  - Thay toàn bộ `qcd/dubey_runner.py`:

```python
"""Chạy TRONG venv Dubey (Python 3.13), chỉ dùng thư viện chuẩn + package của tác giả @ d756e2d.

python -I dubey_runner.py <request.json> <response.json>
request: {"repo", "fit": {id: [step]}, "score": {id: [step]}, "jobs": [{"config": {"channels", K, ...}, "seed"}], "channels": bool}
response: list theo jobs; mỗi phần tử {"runs": {id: {"stat", "channels"?} | {"error"}}} hoặc {"error"} khi fit của job lỗi.
"""
import json
import sys


def main(req_path, resp_path):
    with open(req_path, encoding="utf-8") as f:
        req = json.load(f)
    sys.path.insert(0, req["repo"])
    from derail.common import Standardizer
    from derail.monitor.esn import ChannelMaxESNMonitor
    from derail.telemetry.adapter import episode_from_trace

    built = {}  # Episode dựng một lần cho mọi job (design P3 D7)

    def episode(part, k, extended):
        if (part, k, extended) not in built:
            built[(part, k, extended)] = episode_from_trace(req[part][k], k, extended=extended)
        return built[(part, k, extended)]

    out = []
    for job in req["jobs"]:
        cfg = dict(job["config"])
        channels = tuple(cfg.pop("channels"))
        extended = "x" in channels  # kênh x chỉ có khi dựng Episode mở rộng
        try:  # lỗi khi fit = cấu hình lỗi (Phần B amendment 1 E2)
            # sắp theo id: tác giả tách 85/15 theo vị trí trong list, nên thứ tự dict của caller không được đổi kết quả
            fit = [episode("fit", k, extended) for k in sorted(req["fit"])]
            mon = ChannelMaxESNMonitor(Standardizer().fit(fit), cusum=True, seed=job["seed"], channels=channels, **cfg)
            mon.fit(fit)
        except Exception as e:
            out.append({"error": f"{type(e).__name__}: {e}"})
            continue
        runs = {}
        for k in req["score"]:
            try:  # lỗi khi chấm một episode = run lỗi
                ep = episode("score", k, extended)
                runs[k] = {"stat": [float(x) for x in mon.score_episode(ep)]}  # score_step từng bước = max qua kênh
                if req["channels"]:
                    runs[k]["channels"] = [[float(x) for x in sub.score_episode_components(ep)["fused"]] for sub in mon.subs]
            except Exception as e:
                runs[k] = {"error": f"{type(e).__name__}: {e}"}
        out.append({"runs": runs})
    with open(resp_path, "w", encoding="utf-8") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main(*sys.argv[1:3])
```

- [ ] **Bước 4: Chạy, thấy pass.** `python -m pytest -q tests/test_dubey.py tests/test_smoke_real.py`. Expected: mọi test pass (9 + 2). Hai test cũ về lỗi (`K must be >= 1`, `kênh`) vẫn pass, vì `run_dubey` đổi lỗi fit thành `RuntimeError` có thông báo gốc.
- [ ] **Bước 5: Commit:** `feat(p3): runner Dubey chạy theo lô; lỗi fit theo job, lỗi chấm theo run`.

### Task 4: `qcd/p3.py` phần 1 — cấu hình, fold, nạp dữ liệu, thống kê 7 phương pháp

**Files:** Create `qcd/p3.py`, `tests/test_p3.py`, `tests/test_p3_real.py`

**Interfaces:**
- Consumes:
  - Task 1–3: `gbdt`, `models`, `run_dubey_batch`;
  - `detect.outer_roles`, `one_run_per_task`, `conformal_threshold`, `first_alarm`, `tie_u`, `tune_objective`;
  - `baselines.*`; `features.FEATURES`, `steps_from_frame`; `dubey.to_dubey_steps`.
- Produces:
  - hằng: `AGENTS`, `STAGES`, `METHODS`, `DETERMINISTIC`, `SEEDS`, `ALPHAS`, `LABELS`, `M1_GRID`, `M1_DEFAULT`, `B3_GRID`, `B3_DEFAULT`, `PROCESSED`, `ROOT`;
  - `FitError`;
  - `product(grid) -> list[dict]`; `configs(method) -> list[dict]`;
  - `splits() -> {(f1, f2): [(outer, val_fold)]}`; `pick(runs, folds, pops=("S","F+")) -> list[run]`;
  - `sha256(path)`; `input_hashes(processed)`;
  - `load(processed) -> list[run]`. Mỗi run là dict có khóa `traj_id, agent, task_name, fold, pop, tau, X, y, perr, b1, b4sym, dubey`.
  - `b2_params(train, rule, scope) -> {agent: (p0, p1)}`;
  - `method_stats(method, cfgs, train, score, seeds=(0,), channels=False) -> {(i, seed): {"stats": {traj_id: list | None}, "fit": dict, ...} | {"error": str}}`.

- [ ] **Bước 1: Viết test fail** — `tests/test_p3.py`. Task 5 và 6 sẽ thêm test vào file này.

```python
"""P3 trên dữ liệu tổng hợp (design P3 §9): cấu hình, fold, mục tiêu, điểm dừng, chống rò nhãn, chạy trọn tune + final."""
import json
import math
import os

import numpy as np
import pandas as pd
import pytest

from qcd import p3
from qcd.adapters import Step
from qcd.baselines import b4_symbol, stuck_stats
from qcd.detect import INF, tune_objective
from qcd.dubey import DUBEY_PY, to_dubey_steps
from qcd.features import FEATURES


def _runs(n_tasks=60, seed=0):
    """Run tổng hợp đủ khóa như p3.load(); fold = chỉ số task mod 5; F⁺ có tín hiệu mạnh ở feature 0 từ τ."""
    rng = np.random.default_rng(seed)
    out = []
    for t in range(n_tasks):
        for a in p3.AGENTS:
            for j in range(int(rng.integers(1, 3))):
                T, pop = int(rng.integers(6, 15)), str(rng.choice(["S", "S", "F+", "F0"]))
                tau = int(rng.integers(2, T + 1)) if pop == "F+" else None
                X = rng.normal(size=(T, len(FEATURES)))
                X[rng.random((T, len(FEATURES))) < 0.1] = np.nan
                if tau:
                    X[tau - 1:, 0] = 4.0
                perr = [float(x > 1.5) for x in np.nan_to_num(X[:, 0])]
                steps = [Step("shell", "bash", f"ls {int(rng.integers(0, 3))}", obs=f"o{int(rng.integers(0, 2))}") for _ in range(T)]
                out.append({"traj_id": f"t{t:03d}-{a}-{j}", "agent": a, "task_name": f"task{t}", "fold": t % 5, "pop": pop, "tau": tau,
                            "X": X, "y": None if pop == "F0" else (np.arange(1, T + 1) >= (tau or T + 1)).astype(float),
                            "perr": perr, "b1": stuck_stats(steps), "b4sym": [b4_symbol(s) for s in steps],
                            "dubey": to_dubey_steps(f"task {t}", steps, perr)})
    return sorted(out, key=lambda r: r["traj_id"])


@pytest.fixture(scope="module")
def runs():
    return _runs()


@pytest.fixture
def two_configs(monkeypatch):
    real = p3.configs
    monkeypatch.setattr(p3, "configs", lambda m: real(m)[:2])


def test_configs_follow_registered_budget():
    m1, b3 = p3.configs("M1"), p3.configs("B3")
    assert len(m1) == len(b3) == 30 and m1[0] == p3.M1_DEFAULT and b3[0] == p3.B3_DEFAULT
    assert len({json.dumps(c, sort_keys=True) for c in m1}) == 30 and m1 == p3.configs("M1")  # không lặp, tất định
    assert len(p3.product(p3.M1_GRID)) == 5184 and len(p3.product(p3.B3_GRID)) == 324
    assert [len(p3.configs(m)) for m in ("M2", "B2", "B4", "B0", "B1")] == [24, 12, 5, 1, 1]


def test_splits_use_ten_train_pairs_and_never_test_or_cal():
    sp = p3.splits()
    assert len(sp) == 10 and sum(map(len, sp.values())) == 15
    for pair, ks in sp.items():
        for k, v in ks:
            roles = p3.outer_roles(k)
            assert set(pair) | {v} == set(roles["train"]) and not set(pair) & {k, roles["cal"], v}


def test_b2_fit_error_when_p0_is_zero(runs):
    train = [dict(r, perr=[0.0] * len(r["perr"])) for r in p3.pick(runs, (0, 1))]
    with pytest.raises(p3.FitError):
        p3.b2_params(train, 1.5, "pooled")  # p0 = 0 → p1 = 1,5 · p0 = 0
    out = p3.method_stats("B2", [{"rule": 1.5, "scope": "pooled"}], train, p3.pick(runs, (2,)))
    assert "error" in out[(0, 0)]
```

  - và `tests/test_p3_real.py`:

```python
"""p3.load() trên dữ liệu thật: số run và quần thể khớp run P1 (results/p1-pipeline/20261020-230601_seed0)."""
from collections import Counter

import pytest

from qcd import p3

pytestmark = pytest.mark.skipif(not p3.PROCESSED.is_dir(), reason="chưa có dữ liệu đã xử lý")


def test_load_matches_p1_counts():
    runs = p3.load()
    assert len(runs) == 2765 and Counter(r["pop"] for r in runs) == {"S": 1214, "F+": 1012, "F0": 539}
    assert sum(len(r["X"]) for r in runs) == 119225
    assert all(r["X"].shape[1] == len(p3.FEATURES) and len(r["b1"]) == len(r["X"]) == len(r["dubey"]) for r in runs)
```

- [ ] **Bước 2: Chạy, thấy fail.** `python -m pytest -q tests/test_p3.py tests/test_p3_real.py`. Expected: `ModuleNotFoundError: No module named 'qcd.p3'`.
- [ ] **Bước 3: Viết code** — tạo `qcd/p3.py`:

```python
"""P3 — tune bằng inner CV, train lại, hiệu chỉnh conformal và hai điểm dừng.

Thiết kế: docs/2026-10-21-p3-design/design.md (quyết định #16); Phần B và amendment 1 của Phần B.
  python -I -X utf8 qcd/p3.py tune 1 [--workers 4]
  python -I -X utf8 qcd/p3.py tune 2 --after results/p3-tune/<run đợt 1> [--workers 4]
  python -I -X utf8 qcd/p3.py final --tune results/p3-tune/<run đợt 1> results/p3-tune/<run đợt 2> [--workers 4]
Fold test chỉ được chấm và ghi vào predictions.parquet cho P4; P3 không tính metric nào trên fold test (D13).
"""
import argparse
import datetime
import hashlib
import itertools
import json
import math
import os
import pathlib
import platform
import random
import subprocess
import sys
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from qcd import gbdt
from qcd.baselines import b2_fit, b2_stats, b4_stats, b4_symbol, b4_warmup, stat_b0, stuck_stats
from qcd.detect import INF, conformal_threshold, first_alarm, one_run_per_task, outer_roles, tie_u, tune_objective
from qcd.dubey import run_dubey_batch, to_dubey_steps
from qcd.features import FEATURES, steps_from_frame
from qcd.models import SCORER_KEYS, llr_stats, m1_fit, m1_margin, m2_fit, m2_margin

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed" / "codetracebench-aa213b8"
FEATURE_RUN = "results/p2-features/20261021-155710_seed0"
AGENTS = ("OpenHands", "SWE-agent", "Terminus2", "mini-SWE-agent")
STAGES = {1: ("M1", "B0", "B1"), 2: ("M2", "B2", "B4", "B3")}
METHODS = STAGES[1] + STAGES[2]
DETERMINISTIC = ("B0", "B1", "B2", "B4")
SEEDS, ALPHAS, PARITY_RUNS, PARITY_TOL = range(5), (0.05, 0.1), 50, 1e-6
LABELS = {"pop", "tau", "solved", "incorrect_steps", "y"}

M1_GRID = {"num_leaves": (7, 15, 31, 63), "learning_rate": (0.03, 0.1), "n_estimators": (100, 300, 600),
           "min_child_samples": (20, 50, 100), "feature_fraction": (0.7, 1.0), "bagging_fraction": (0.7, 1.0),
           "lambda_l2": (0, 1, 10), "delta": (0, 0.5, 1), "c": (3, INF)}
M1_DEFAULT = {"num_leaves": 31, "learning_rate": 0.1, "n_estimators": 100, "min_child_samples": 20, "feature_fraction": 1.0,
              "bagging_fraction": 1.0, "lambda_l2": 0, "delta": 0, "c": INF}
B3_GRID = {"channels": (("e", "m"), ("e", "m", "x")), "K": (4, 8), "reservoir_size": (64, 128, 256), "leak_rate": (0.1, 0.3, 0.5),
           "spectral_radius": (0.8, 0.9, 0.99), "cusum_k": (0.25, 0.5, 1.0)}
B3_DEFAULT = {"channels": ("e", "m"), "K": 8, "reservoir_size": 128, "leak_rate": 0.3, "spectral_radius": 0.9, "cusum_k": 0.5}


class FitError(Exception):
    """Fit cả một cấu hình thất bại (Phần B amendment 1 E2.4)."""


def product(grid):
    return [dict(zip(grid, v)) for v in itertools.product(*grid.values())]


def configs(method):
    """Danh sách cấu hình có thứ tự (chỉ số = config_id), D1: M1, B3 = mặc định + 29 rút bằng Random(0); còn lại chạy hết lưới."""
    if method in ("M1", "B3"):
        grid, default = (M1_GRID, M1_DEFAULT) if method == "M1" else (B3_GRID, B3_DEFAULT)
        return [default] + random.Random(0).sample([g for g in product(grid) if g != default], 29)
    if method == "M2":
        return product({"C": (0.01, 0.1, 1, 10), "delta": (0, 0.5, 1), "c": (3, INF)})
    if method == "B2":
        return product({"rule": ("mle", 1.25, 1.5, 2, 3, 4), "scope": ("pooled", "scaffold")})
    if method == "B4":
        return product({"u_min": (2, 3, 4, 5, 6)})
    return [{}]  # B0, B1: không có tham số


def splits():
    """15 split inner → {cặp fold train: [(outer k, fold validation v)]} (§4.1); fit theo cặp dùng chung cho các split."""
    out = defaultdict(list)
    for k in range(5):
        train = outer_roles(k)["train"]
        for v in train:
            out[tuple(f for f in train if f != v)].append((k, v))
    return dict(out)


def pick(runs, folds, pops=("S", "F+")):
    return [r for r in runs if r["fold"] in folds and r["pop"] in pops]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def input_hashes(processed):
    return {n: sha256(os.path.join(processed, n)) for n in ("runs.parquet", "steps.parquet", "features.parquet")}


def load(processed=PROCESSED):
    """Run `include` (sắp theo traj_id) → list dict; kiểm sha256 của features.parquet với run feature đã ghim (§3.3)."""
    import pandas as pd
    feats_path = os.path.join(processed, "features.parquet")
    want = json.loads((ROOT / FEATURE_RUN / "params.json").read_text(encoding="utf-8"))["outputs_sha256"]["features.parquet"]
    if sha256(feats_path) != want:
        raise RuntimeError(f"features.parquet không khớp sha256 ghi trong {FEATURE_RUN}")
    runs = pd.read_parquet(os.path.join(processed, "runs.parquet"),
                           columns=["traj_id", "agent", "task_name", "fold", "pop", "tau", "task", "n_steps", "include"])
    runs = runs[runs["include"]].sort_values("traj_id")
    ids = sorted(runs["traj_id"])
    feats = pd.read_parquet(feats_path)
    feats = feats[feats["traj_id"].isin(set(ids))].sort_values(["traj_id", "k"])
    steps = pd.read_parquet(os.path.join(processed, "steps.parquet"), filters=[("traj_id", "in", ids)]).sort_values(["traj_id", "k"])
    fx, sx = dict(iter(feats.groupby("traj_id", sort=False))), dict(iter(steps.groupby("traj_id", sort=False)))
    out = []
    for r in runs.itertuples(index=False):
        f, st = fx[r.traj_id], steps_from_frame(sx[r.traj_id])
        T = len(f)
        if T != r.n_steps or len(st) != T or list(f["k"]) != list(range(1, T + 1)):
            raise RuntimeError(f"{r.traj_id}: số step của feature/step/bảng run không khớp")
        tau = int(r.tau) if r.pop == "F+" else None
        perr = f["p_err"].tolist()
        out.append({"traj_id": r.traj_id, "agent": r.agent, "task_name": r.task_name, "fold": int(r.fold), "pop": r.pop, "tau": tau,
                    "X": f[list(FEATURES)].to_numpy(dtype=float),
                    "y": None if r.pop == "F0" else (np.arange(1, T + 1) >= (tau or T + 1)).astype(float),
                    "perr": perr, "b1": stuck_stats(st), "b4sym": [b4_symbol(s) for s in st],
                    "dubey": to_dubey_steps(r.task or "", st, perr)})
    return out


def _split(values, runs):
    out, i = {}, 0
    for r in runs:
        out[r["traj_id"]] = values[i:i + len(r["X"])]
        i += len(r["X"])
    return out


def _llr(margins, logit_pi, cfg):
    """Thống kê M1/M2 từng run; NaN trong CUSUM → run lỗi (None), D8."""
    out = {}
    for tid, m in margins.items():
        try:
            out[tid] = llr_stats(m, logit_pi, cfg["delta"], cfg["c"])
        except ValueError:
            out[tid] = None
    return out


def b2_params(train, rule, scope):
    """D6: (p0, p1) cho từng scaffold, ước gộp hoặc theo scaffold trên step S ∪ F⁺ của tập train."""
    def fit(rs):
        pre, post = [], []
        for r in rs:
            for k, e in enumerate(r["perr"], 1):
                (post if r["tau"] is not None and k >= r["tau"] else pre).append(e)
        try:
            p0, p1 = b2_fit(pre, post, rule)
        except ZeroDivisionError as e:
            raise FitError(f"B2 {rule}/{scope}: không có step có p_err để ước p0/p1") from e
        if not (0 < p0 < 1 and 0 < p1 < 1):
            raise FitError(f"B2 {rule}/{scope}: p0 = {p0}, p1 = {p1} nằm ngoài (0, 1)")
        return p0, p1
    if scope == "pooled":
        return dict.fromkeys(AGENTS, fit(train))
    return {a: fit([r for r in train if r["agent"] == a]) for a in AGENTS}


def method_stats(method, cfgs, train, score, seeds=(0,), channels=False):
    """Fit mọi (cấu hình, seed) trên `train` (run S ∪ F⁺; B3 chỉ lấy run S), chấm `score`.

    → {(i, seed): {"stats": {traj_id: list | None}, "fit": {...}, ...}} hoặc {(i, seed): {"error": str}} khi fit lỗi (D14).
    None trong "stats" = phương pháp lỗi trên run đó (D8).
    """
    out = {}
    if method in ("M1", "M2"):
        X, y = np.concatenate([r["X"] for r in train]), np.concatenate([r["y"] for r in train])
        pi = float(y.mean())
        Xs, fits = np.concatenate([r["X"] for r in score]), {}
        for i, cfg in enumerate(cfgs):
            for s in seeds:
                if method == "M1":
                    key = (tuple(cfg[k] for k in SCORER_KEYS), s)
                    if key not in fits:
                        b = m1_fit(X, y, cfg, s)
                        fits[key] = (b, _split(m1_margin(b, Xs), score), {"pi": pi})
                else:
                    key = cfg["C"]  # LR tất định: seed không đổi model
                    if key not in fits:
                        model, ok = m2_fit(X, y, cfg["C"])
                        fits[key] = (model, _split(m2_margin(model, Xs), score),
                                     {"pi": pi, "converged": ok, "width": int(model[-1].coef_.shape[1])})
                model, margins, info = fits[key]
                out[(i, s)] = {"stats": _llr(margins, math.log(pi / (1 - pi)), cfg), "margins": margins, "fit": info, "model": model}
        return out
    if method in ("B0", "B1"):
        st = {r["traj_id"]: (stat_b0(len(r["X"])) if method == "B0" else r["b1"]) for r in score}
        return {(0, s): {"stats": st, "fit": {}} for s in seeds}
    if method == "B2":
        for i, cfg in enumerate(cfgs):
            try:
                p = b2_params(train, cfg["rule"], cfg["scope"])
                res = {"stats": {r["traj_id"]: b2_stats(r["perr"], *p[r["agent"]]) for r in score}, "fit": {"p0_p1": p}}
            except FitError as e:
                res = {"error": str(e)}
            out.update({(i, s): res for s in seeds})
        return out
    if method == "B4":
        w = b4_warmup([len(r["X"]) for r in train])
        for i, cfg in enumerate(cfgs):
            u = cfg["u_min"]  # tune: một số; final: {scaffold: u_min}
            res = {"stats": {r["traj_id"]: b4_stats(r["b4sym"], w, u if isinstance(u, int) else u[r["agent"]]) for r in score},
                   "fit": {"w": w, "u_min": u}}
            out.update({(i, s): res for s in seeds})
        return out
    if method == "B3":
        keys = [(i, s) for i in range(len(cfgs)) for s in seeds]
        res = run_dubey_batch({r["traj_id"]: r["dubey"] for r in train if r["pop"] == "S"}, {r["traj_id"]: r["dubey"] for r in score},
                              [{"config": cfgs[i], "seed": s} for i, s in keys], channels)
        for key, job in zip(keys, res):
            if "error" in job:
                out[key] = {"error": job["error"]}
                continue
            runs = job["runs"]
            bad = {t for t, v in runs.items() if "error" in v or any(map(math.isnan, v["stat"]))}
            out[key] = {"stats": {t: None if t in bad else v["stat"] for t, v in runs.items()}, "fit": {},
                        "channels": {t: None if t in bad else v["channels"] for t, v in runs.items()} if channels else None}
        return out
    raise ValueError(f"phương pháp không có: {method}")
```

- [ ] **Bước 4: Chạy, thấy pass.** `python -m pytest -q tests/test_p3.py tests/test_p3_real.py`. Expected: `4 passed`. Test trên dữ liệu thật mất khoảng 30 s; khi chạy thử, `load()` mất 28,7 s.
- [ ] **Bước 5: Commit:** `feat(p3): cấu hình, fold, nạp dữ liệu và thống kê của 7 phương pháp`.

### Task 5: `qcd/p3.py` phần 2 — mục tiêu, chọn cấu hình, điểm dừng (ii), lệnh `tune`

**Files:** Modify `qcd/p3.py` (thêm cuối file), `tests/test_p3.py` (thêm cuối file).

**Interfaces:**
- Consumes: Task 4.
- Produces:
  - `encode(r, stats, seed) -> dict`; `alarmed(stats, u, thr) -> bool`;
  - `objective(val, stats, outer, agent=None) -> float | None`;
  - `select(scores) -> int`; `select_all(rows) -> {method: {outer: id | {agent: id}}}`;
  - `stop_ii(rows, sel) -> {"M1", "B0", "B1", "stop"}`;
  - `tripwire(method, role, stats) -> int`;
  - `tune_block(method, runs, pair, ks) -> {"rows", "failed_runs", "fit_errors", "not_converged", "seconds"}`;
  - `_git_state()`, `_same_qcd(commit)`, `_key(commit, inputs)`, `_now()`;
  - `write_run(name, rows, params, started, results_root) -> Path`;
  - `tune(stage, runs, inputs, workdir, results_root=ROOT/"results", workers=4, after=None, methods=None) -> Path`.

- [ ] **Bước 1: Viết test fail** — thêm vào cuối `tests/test_p3.py`:

```python
def test_select_rounds_ties_and_prefers_lower_id():
    assert p3.select({0: [0.1, 0.2, 0.3], 1: [0.3, 0.2, 0.1 + 1e-12]}) == 0  # bằng nhau sau làm tròn 9 chữ số → id nhỏ (D1)
    assert p3.select({0: [0.1, 0.1, 0.1], 1: [0.2, 0.2, 0.2]}) == 1
    assert p3.select({0: [None, 0.5, None], 1: [0.4, 0.4, 0.4]}) == 0  # bỏ split không xác định khi lấy trung bình (D5)
    assert p3.select({0: [None] * 3, 1: [None] * 3}) == 0  # không split nào có F⁺ → id 0 (u_min = 2)


def test_failed_runs_are_encoded_per_population():
    s, f = {"traj_id": "s", "pop": "S", "agent": "A", "tau": None}, {"traj_id": "f", "pop": "F+", "agent": "A", "tau": 1}
    assert p3.encode(s, None, 0)["stats"] == [INF] and p3.encode(f, None, 0)["stats"] == []
    enc = [p3.encode(dict(s, traj_id=f"s{i}"), [float(i)], 0) for i in range(10)] + [p3.encode(f, None, 0)]
    assert tune_objective(enc) == 0.0  # F⁺ lỗi có τ = 1 là bỏ lỡ, không phải phát hiện (D8)
    assert p3.alarmed(None, 0.5, (INF, 1.0)) and not p3.alarmed([1.0], 0.5, (INF, 1.0))  # S lỗi: báo động kể cả khi h = +∞


def test_tripwire_stops_on_failures():
    ok = {f"r{i}": [0.0] for i in range(200)}
    assert p3.tripwire("M1", "x", {**ok, "bad": None}) == 1  # 1/201 < 1%
    with pytest.raises(RuntimeError, match="tripwire"):
        p3.tripwire("B4", "x", {**ok, "bad": None})  # phương pháp tất định: lỗi nào cũng dừng
    with pytest.raises(RuntimeError, match="tripwire"):
        p3.tripwire("M1", "x", {**ok, **{f"b{i}": None for i in range(3)}})  # 3/203 > 1%


def test_objective_rejects_test_and_cal_folds(runs):
    val = p3.pick(runs, (2,))
    stats = {r["traj_id"]: [0.0] for r in val}
    assert p3.objective(val, stats, 0) is not None  # outer 0: fold 2 là fold train
    for outer in (2, 1):  # fold test của outer 2; fold hiệu chỉnh của outer 1
        with pytest.raises(ValueError, match="D13"):
            p3.objective(val, stats, outer)
    assert p3.objective([r for r in val if r["pop"] == "S"], stats, 0) is None  # không có F⁺ → không xác định


def test_same_qcd_refuses_unknown_commit():
    with pytest.raises(SystemExit, match="qcd/"):
        p3._same_qcd("0" * 40)


def test_cache_reuses_blocks_only_for_same_key(runs, tmp_path, two_configs, monkeypatch):
    monkeypatch.setattr(p3, "_git_state", lambda: ("c" * 40, False))  # cây sạch → dùng cache
    calls = []
    real = p3.method_stats
    monkeypatch.setattr(p3, "method_stats", lambda *a, **kw: calls.append(a[0]) or real(*a, **kw))
    p3.tune(1, runs, {"x": "1"}, tmp_path / "work", tmp_path / "res", methods=("B0",))
    n = len(calls)
    p3.tune(1, runs, {"x": "1"}, tmp_path / "work", tmp_path / "res2", methods=("B0",))
    assert n == 10 and len(calls) == n  # lần 2: mọi khối đọc từ cache
    p3.tune(1, runs, {"x": "2"}, tmp_path / "work", tmp_path / "res3", methods=("B0",))
    assert len(calls) == 2 * n  # đầu vào khác → khóa khác → tính lại


@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_b3_block_runs_through_runner(runs, two_configs):
    pair, ks = next(iter(sorted(p3.splits().items())))
    out = p3.tune_block("B3", runs, pair, ks)
    assert len(out["rows"]) == 2 * len(ks) and out["fit_errors"] == 0
    assert all(r["objective"] is not None for r in out["rows"])
```

- [ ] **Bước 2: Chạy, thấy fail.** `python -m pytest -q tests/test_p3.py`. Expected: 7 test mới fail với `AttributeError: module 'qcd.p3' has no attribute …`; 3 test của Task 4 pass.
- [ ] **Bước 3: Viết code** — thêm vào cuối `qcd/p3.py`:

```python
def encode(r, stats, seed):
    """D8: run S lỗi → M = +∞; run F⁺ lỗi → thống kê rỗng (bỏ lỡ). Không mã hóa F⁺ lỗi bằng +∞: run τ = 1 sẽ thành phát hiện."""
    if stats is None:
        stats = [INF] if r["pop"] == "S" else []
    return {"pop": r["pop"], "agent": r["agent"], "tau": r["tau"], "stats": stats, "u": tie_u(seed, r["traj_id"])}


def alarmed(stats, u, thr):
    """Amendment 1 E2: run S lỗi luôn tính là có báo động, kể cả khi h = +∞."""
    return stats is None or first_alarm(stats, u, thr) is not None


def objective(val, stats, outer, agent=None):
    """Mục tiêu tune (Phần B §4) trên run S ∪ F⁺ của một fold validation; agent: chỉ run của scaffold đó (B4, D5).

    → None khi không có run F⁺. Nhận run của fold test hoặc fold hiệu chỉnh của outer → ValueError (D13).
    """
    if any(r["fold"] in (outer, (outer + 1) % 5) for r in val):
        raise ValueError("hàm mục tiêu tune nhận run của fold test hoặc fold hiệu chỉnh (D13)")
    val = [r for r in val if agent is None or r["agent"] == agent]
    if not any(r["pop"] == "F+" for r in val):
        return None
    return tune_objective([encode(r, stats[r["traj_id"]], 0) for r in val])


def select(scores):
    """{config_id: [mục tiêu từng split; None = không xác định]} → id có trung bình lớn nhất.

    D1: so sau khi làm tròn 9 chữ số, hòa → id nhỏ hơn; split None bị bỏ; không id nào có giá trị → 0 (B4: u_min = 2).
    """
    means = {i: round(sum(v) / len(v), 9) for i, xs in scores.items() if (v := [x for x in xs if x is not None])}
    if not means:
        return 0
    best = max(means.values())
    return min(i for i, m in means.items() if m == best)


def select_all(rows):
    """Bảng tune → {phương pháp: {outer: config_id}}; B4: {outer: {scaffold: config_id}}."""
    acc = defaultdict(lambda: defaultdict(list))
    for r in rows:
        acc[(r["method"], r["outer"], r["scaffold"])][r["config_id"]].append(r["objective"])
    out = defaultdict(dict)
    for (m, k, a), scores in sorted(acc.items()):
        if a:
            out[m].setdefault(k, {})[a] = select(scores)
        else:
            out[m][k] = select(scores)
    return dict(out)


def stop_ii(rows, sel):
    """Phần B §9 (ii): M1 (cấu hình đã chọn) so với max(B0, B1), trung bình trên cùng 15 split; so theo D1."""
    def mean(m, cfg_of):
        xs = [r["objective"] for r in rows if r["method"] == m and r["config_id"] == cfg_of(r["outer"])]
        assert len(xs) == 15, (m, len(xs))
        return sum(xs) / len(xs)
    m1, b0, b1 = mean("M1", lambda k: sel["M1"][k]), mean("B0", lambda k: 0), mean("B1", lambda k: 0)
    return {"M1": m1, "B0": b0, "B1": b1, "stop": round(m1, 9) <= round(max(b0, b1), 9)}


def tripwire(method, role, stats):
    """D8: dừng khi một phương pháp × vai trò lỗi trên > 1% số run, hoặc phương pháp tất định lỗi trên bất kỳ run nào."""
    failed = sum(v is None for v in stats.values())
    if failed and (method in DETERMINISTIC or failed > 0.01 * len(stats)):
        raise RuntimeError(f"tripwire: {method} lỗi trên {failed}/{len(stats)} run ({role}); debug trước khi chạy tiếp")
    return failed


def tune_block(method, runs, pair, ks):
    """Khối (phương pháp, cặp fold train) của tune: fit trên cặp, chấm các fold validation dùng cặp → hàng bảng tune."""
    t0 = time.perf_counter()
    cfgs = configs(method)
    vals = {(k, v): pick(runs, (v,)) for k, v in ks}
    score = [r for v in sorted({v for _, v in ks}) for r in pick(runs, (v,))]
    res = method_stats(method, cfgs, pick(runs, pair), score)
    rows, failed, errors = [], defaultdict(int), 0
    for i in range(len(cfgs)):
        out = res[(i, 0)]
        errors += "error" in out
        if "error" not in out:
            for pop in ("S", "F+"):
                failed[pop] += tripwire(method, f"validation {pop}", {r["traj_id"]: out["stats"][r["traj_id"]] for r in score if r["pop"] == pop})
        for (k, v), val in vals.items():
            for a in (AGENTS if method == "B4" else ("",)):
                sub = [r for r in val if not a or r["agent"] == a]
                rows.append({"method": method, "outer": k, "val_fold": v, "config_id": i, "scaffold": a,
                             "objective": 0.0 if "error" in out else objective(val, out["stats"], k, a or None),  # amendment 1 E2.4
                             "n_S": sum(r["pop"] == "S" for r in sub), "n_F+": sum(r["pop"] == "F+" for r in sub),
                             "fit_error": out.get("error", "")})
    not_converged = sorted({cfgs[i]["C"] for i in range(len(cfgs)) if res[(i, 0)].get("fit", {}).get("converged") is False})  # M2, D3
    return {"rows": rows, "failed_runs": dict(failed), "fit_errors": errors, "not_converged": not_converged,
            "seconds": round(time.perf_counter() - t0, 1)}


def _git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, cwd=ROOT).stdout.strip()


def _git_state():
    return _git("rev-parse", "HEAD"), bool(_git("status", "--porcelain", "qcd"))


def _same_qcd(commit):
    """`qcd/` ở HEAD phải trùng `qcd/` của run trước (§4.3, §4.4)."""
    if subprocess.run(["git", "diff", "--quiet", commit, "HEAD", "--", "qcd"], cwd=ROOT, capture_output=True).returncode:
        raise SystemExit(f"qcd/ ở HEAD khác commit {commit[:7]} của run trước: chạy lại từ đầu")


def _key(commit, inputs):
    return hashlib.sha256((commit + json.dumps(inputs, sort_keys=True)).encode()).hexdigest()[:16]


def _now():
    return datetime.datetime.now().isoformat(timespec="seconds")


def write_run(name, rows, params, started, results_root):
    """results/<name>/<ts>_seed0 gồm table.csv, params.json, env.txt (CLAUDE.md §12)."""
    import lightgbm
    import pandas as pd
    import sklearn
    res = pathlib.Path(results_root, name, datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "_seed0")
    res.mkdir(parents=True)
    pd.DataFrame(rows).to_csv(res / "table.csv", index=False)
    commit, dirty = _git_state()
    versions = {"lightgbm": lightgbm.__version__, "sklearn": sklearn.__version__, "numpy": np.__version__, "pandas": pd.__version__}
    params = {**params, "versions": versions, "code_commit": commit, "code_dirty": dirty, "started_at": started, "finished_at": _now()}
    (res / "params.json").write_text(json.dumps(params, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    (res / "env.txt").write_text(f"{platform.platform()}\n{platform.processor()}\ncpu_count={os.cpu_count()}\npython={sys.version}\n"
                                 + "".join(f"{k}={v}\n" for k, v in versions.items()), encoding="utf-8")
    return res


def tune(stage, runs, inputs, workdir, results_root=ROOT / "results", workers=4, after=None, methods=None):
    """Bước 1 (stage 1: M1, B0, B1 + điểm dừng (ii)) hoặc bước 2 (stage 2: M2, B2, B4, B3) của §4."""
    started, (commit, dirty) = _now(), _git_state()
    if stage == 2:
        prev = json.loads((pathlib.Path(after) / "params.json").read_text(encoding="utf-8"))
        _same_qcd(prev["code_commit"])
        if prev.get("stop_ii", {}).get("stop"):
            raise SystemExit("điểm dừng (ii) đã kích hoạt ở đợt 1: không chạy đợt 2 (Phần B §9)")
    methods = methods or STAGES[stage]
    cache = None if dirty else pathlib.Path(workdir, "cache-" + _key(commit, inputs))  # D10: chỉ dùng cache khi cây sạch

    def block(b):
        m, pair, ks = b
        f = cache / f"{m}-{pair[0]}{pair[1]}.json" if cache else None
        if f is not None and f.exists():
            return json.loads(f.read_text(encoding="utf-8"))
        out = tune_block(m, runs, pair, ks)
        if f is not None:
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(json.dumps(out), encoding="utf-8")
        return out

    blocks = [(m, pair, ks) for m in methods for pair, ks in sorted(splits().items())]
    order = [b for b in blocks if b[0] != "B3"] + [b for b in blocks if b[0] == "B3"]
    done = [block(b) for b in order if b[0] != "B3"]
    with ThreadPoolExecutor(workers) as ex:  # B3: mỗi khối là một tiến trình con (D7)
        done += list(ex.map(block, [b for b in order if b[0] == "B3"]))
    rows, failed, errors = [r for d in done for r in d["rows"]], defaultdict(int), defaultdict(int)
    for (m, *_), d in zip(order, done):
        failed[m] += sum(d["failed_runs"].values())
        errors[m] += d["fit_errors"]
    sel = select_all(rows)
    params = {"stage": stage, "methods": list(methods), "configs": {m: configs(m) for m in methods}, "selected": sel,
              "failed_runs": dict(failed), "fit_errors": dict(errors), "inputs_sha256": inputs, "workers": workers,
              "cache": str(cache) if cache else None, "after": str(after) if after else None,
              "m2_not_converged": [[list(pair), c] for (m, pair, _), d in zip(order, done) for c in d.get("not_converged", [])]}
    if set(STAGES[1]) <= set(methods):
        params["stop_ii"] = stop_ii(rows, sel)
    return write_run("p3-tune", rows, params, started, results_root)
```

- [ ] **Bước 4: Chạy, thấy pass.** `python -m pytest -q tests/test_p3.py`. Expected: `10 passed`. Khi chạy thử, các test mất khoảng 10 s; test B3 gọi venv thật.
- [ ] **Bước 5: Commit:** `feat(p3): mục tiêu tune, chọn cấu hình, điểm dừng (ii), lệnh tune có cache`.

### Task 6: `qcd/p3.py` phần 3 — lệnh `final`

**Files:** Modify `qcd/p3.py` (thêm cuối file), `tests/test_p3.py` (thêm cuối file).

**Interfaces:**
- Consumes: Task 4, 5.
- Produces:
  - `max_stat`;
  - `calibrate(cal, stats, seed, alpha) -> ((h, u_h), n, why)`;
  - `halves(cal, c) -> (set, set)`;
  - `pooled(pfas, alpha) -> (pfa, lo, hi, status)`;
  - `stop_i(preds, runs, seed) -> list[row]`; `tables(preds, runs) -> list[row]`;
  - `read_preds(path) -> {(method, seed, outer): {traj_id: list | None}}`;
  - `parity(booster, model, runs, k, s) -> row`; `chosen_config(method, sel_k)`;
  - `final(tune_runs, runs, inputs, workdir, results_root=…, workers=4, methods=METHODS) -> Path`; `main(argv=None)`.

- [ ] **Bước 1: Viết test fail** — thêm vào cuối `tests/test_p3.py`:

```python
def test_calibrate_reports_why_threshold_is_infinite():
    cal = [{"traj_id": f"r{i}", "task_name": f"t{i}"} for i in range(20)]
    stats = {r["traj_id"]: [float(i)] for i, r in enumerate(cal)}
    (h, _), n, why = p3.calibrate(cal, stats, 0, 0.05)
    assert n == 20 and h < INF and why == ""
    assert p3.calibrate([], stats, 0, 0.05)[2] == "few"  # scaffold không có run S trong fold hiệu chỉnh
    bad = {**stats, "r19": None}  # r = ⌈21 · 0,95⌉ = 20 = n: run lỗi (M = +∞) nằm đúng ở vị trí thứ 20
    assert p3.calibrate(cal, bad, 0, 0.05)[0][0] == INF and p3.calibrate(cal, bad, 0, 0.05)[2] == "failed"


def test_halves_and_pooled(runs):
    cal = p3.pick(runs, (1,), ("S",))
    first, second = p3.halves(cal, 1)
    tasks = {r["task_name"] for r in cal}
    assert first | second == tasks and not first & second and len(first) == math.ceil(len(tasks) / 2)
    assert p3.halves(cal, 1) == (first, second)
    assert p3.pooled([], 0.1)[3] == "untestable" and p3.pooled([1.0] * 30, 0.1)[3] == "trigger"
    pfa, lo, hi, status = p3.pooled([0.0] * 27 + [1.0] * 3, 0.1)
    assert status == "pass" and pfa == pytest.approx(0.1) and lo < 0.1 < hi


def test_tune_and_final_end_to_end(runs, tmp_path, two_configs, monkeypatch):
    seen = []
    real = p3.method_stats

    def spy(method, cfgs, train, score, *a, **kw):
        seen.append(({r["fold"] for r in train}, {r["fold"] for r in score}, {r["pop"] for r in train}))
        return real(method, cfgs, train, score, *a, **kw)

    monkeypatch.setattr(p3, "method_stats", spy)
    work, res = tmp_path / "work", tmp_path / "results"
    t1 = p3.tune(1, runs, {"x": "1"}, work, res)
    prm = json.loads((t1 / "params.json").read_text(encoding="utf-8"))
    assert set(prm["stop_ii"]) == {"M1", "B0", "B1", "stop"} and not prm["stop_ii"]["stop"]
    assert len(pd.read_csv(t1 / "table.csv")) == 15 * (2 + 1 + 1)
    t2 = p3.tune(2, runs, {"x": "1"}, work, res, after=t1, methods=("M2", "B2", "B4"))
    assert len(pd.read_csv(t2 / "table.csv")) == 15 * (2 + 2 + 2 * 4)
    assert json.loads((t2 / "params.json").read_text(encoding="utf-8"))["m2_not_converged"] == []  # D3: đếm fit không hội tụ
    for train, score, pops in seen:  # tune: fit trên 2 fold, chấm fold validation khác
        assert len(train) == 2 and not train & score and pops <= {"S", "F+"}
    seen.clear()
    methods = ("M1", "M2", "B0", "B1", "B2", "B4")
    fin = p3.final([t1, t2], runs, {"x": "1"}, work, res, methods=methods)
    for train, score, pops in seen:  # final: fit trên 3 fold train, chấm fold hiệu chỉnh + fold test
        assert len(train) == 3 and len(score) == 2 and not train & score and pops <= {"S", "F+"}
    tab, prm = pd.read_csv(fin / "table.csv"), json.loads((fin / "params.json").read_text(encoding="utf-8"))
    assert (tab.section == "threshold").sum() == len(methods) * 5 * 5 * 4 * 2
    par = tab[tab.section == "parity"]
    assert len(par) == 25 and par.max_d_margin.max() <= 1e-6 and par.max_d_prob.max() <= 1e-6
    pred = pd.read_parquet(prm["outputs"] + "/predictions.parquet")
    assert not p3.LABELS & set(pred.columns)  # D13: file dự đoán không có cột nhãn
    n_rows = sum(len(p3.pick(runs, ((k + 1) % 5,), ("S",))) + len(p3.pick(runs, (k,), ("S", "F+", "F0"))) for k in range(5))
    assert len(pred) == len(methods) * 5 * n_rows
    preds, fold = p3.read_preds(prm["outputs"] + "/predictions.parquet"), {r["traj_id"]: r["fold"] for r in runs}
    poisoned = {key: {t: [math.nan] if fold[t] == key[2] else v for t, v in d.items()} for key, d in preds.items()}
    assert p3.tables(poisoned, runs) == p3.tables(preds, runs)  # thống kê fold test thành NaN: ngưỡng, điểm dừng (i) không đổi (D13)
```

- [ ] **Bước 2: Chạy, thấy fail.** `python -m pytest -q tests/test_p3.py`. Expected: 3 test mới fail với `AttributeError: module 'qcd.p3' has no attribute 'calibrate'` / `'halves'` / `'final'`.
- [ ] **Bước 3: Viết code** — thêm vào cuối `qcd/p3.py`:

```python
def max_stat(stats):
    return INF if stats is None else max(stats)


def calibrate(cal, stats, seed, alpha):
    """Phần B §3: 1 run S mỗi task (seed), cặp (M_i, U_i) → ((h, u_h), n, lý do h = +∞: "" | "few" | "failed")."""
    ids = one_run_per_task([(r["traj_id"], r["task_name"]) for r in cal], seed)
    thr = conformal_threshold([(max_stat(stats[t]), tie_u(seed, t)) for t in ids], alpha)
    n = len(ids)
    why = "" if thr[0] < INF else "few" if math.ceil(round((n + 1) * (1 - alpha), 9)) > n else "failed"
    return thr, n, why


def halves(cal, c):
    """Amendment 1 E1.4: task có run S trong fold hiệu chỉnh c, sắp theo tên, xáo bằng Random(f"0:{c}") → (nửa hiệu chỉnh, nửa đo)."""
    tasks = sorted({r["task_name"] for r in cal})
    random.Random(f"0:{c}").shuffle(tasks)
    cut = math.ceil(len(tasks) / 2)
    return set(tasks[:cut]), set(tasks[cut:])


def pooled(pfas, alpha, reps=10_000):
    """PFA theo trọng số task gộp các fold; CI 95% bootstrap percentile theo task, seed 0 → (pfa, lo, hi, trạng thái)."""
    if not pfas:
        return None, None, None, "untestable"
    v = np.array(pfas, dtype=float)
    boot = v[np.random.default_rng(0).integers(0, len(v), size=(reps, len(v)))].mean(axis=1)
    lo, hi = np.percentile(boot, [2.5, 97.5])
    return float(v.mean()), float(lo), float(hi), "trigger" if lo > alpha else "pass"


def stop_i(preds, runs, seed):
    """Điểm dừng (i) (Phần B §9, amendment 1 E1) cho một seed: mỗi (phương pháp, scaffold, α), gộp nửa đo của các fold có h hữu hạn."""
    rows = []
    for m in sorted({key[0] for key in preds}):
        for a in AGENTS:
            for alpha in ALPHAS:
                pfas, folds, inf_failed = [], 0, 0
                for k in range(5):
                    c = (k + 1) % 5
                    cal = [r for r in runs if r["fold"] == c and r["pop"] == "S"]
                    first, second = halves(cal, c)
                    st = preds[(m, seed, k)]
                    thr, _, why = calibrate([r for r in cal if r["agent"] == a and r["task_name"] in first], st, seed, alpha)
                    inf_failed += why == "failed"
                    if thr[0] == INF:
                        continue
                    folds += 1
                    by = defaultdict(list)
                    for r in cal:
                        if r["agent"] == a and r["task_name"] in second:
                            by[r["task_name"]].append(alarmed(st[r["traj_id"]], tie_u(seed, r["traj_id"]), thr))
                    pfas += [sum(x) / len(x) for x in by.values()]
                pfa, lo, hi, status = pooled(pfas, alpha)
                rows.append({"section": "stop_i", "method": m, "seed": seed, "scaffold": a, "alpha": alpha, "tasks": len(pfas),
                             "folds": folds, "inf_failed": inf_failed, "pfa": pfa, "lo": lo, "hi": hi, "status": status})
    return rows


def tables(preds, runs):
    """Ngưỡng (phương pháp × seed × outer × scaffold × α) và điểm dừng (i) mọi seed (seed 0 quyết định); chỉ đọc run S của fold hiệu chỉnh."""
    rows = []
    for m, s, k in sorted(preds):
        cal = [r for r in runs if r["fold"] == (k + 1) % 5 and r["pop"] == "S"]
        for a in AGENTS:
            for alpha in ALPHAS:
                (h, u), n, why = calibrate([r for r in cal if r["agent"] == a], preds[(m, s, k)], s, alpha)
                rows.append({"section": "threshold", "method": m, "seed": s, "outer": k, "scaffold": a, "alpha": alpha, "n": n,
                             "h": h, "u_h": u, "inf_reason": why})
    for s in sorted({key[1] for key in preds}):
        rows += stop_i(preds, runs, s)
    return rows


def read_preds(path):
    import pandas as pd
    out = defaultdict(dict)
    for r in pd.read_parquet(path, columns=["method", "seed", "outer", "traj_id", "stats"]).itertuples(index=False):
        out[(r.method, int(r.seed), int(r.outer))][r.traj_id] = None if r.stats is None else [float(x) for x in r.stats]
    return dict(out)


def parity(booster, model, runs, k, s):
    """D9: margin và xác suất của gbdt.py so với LightGBM trên mọi step của 50 run rút từ fold test (chỉ đọc feature)."""
    pool = sorted(r["traj_id"] for r in runs if r["fold"] == k)
    chosen = set(random.Random(f"{k}:{s}").sample(pool, min(PARITY_RUNS, len(pool))))
    X = np.concatenate([r["X"] for r in runs if r["traj_id"] in chosen])
    xs = X.tolist()
    dm = max(abs(a - gbdt.margin(model, x)) for a, x in zip(booster.predict(X, raw_score=True), xs))
    dp = max(abs(a - gbdt.prob(model, x)) for a, x in zip(booster.predict(X), xs))
    if max(dm, dp) > PARITY_TOL:
        raise RuntimeError(f"parity M1 outer {k} seed {s}: lệch {max(dm, dp):.2e} > {PARITY_TOL} (D9)")
    return {"section": "parity", "outer": k, "seed": s, "steps": len(xs), "max_d_margin": dm, "max_d_prob": dp}


def chosen_config(method, sel_k):
    cfgs = configs(method)
    return {"u_min": {a: cfgs[i]["u_min"] for a, i in sel_k.items()}} if method == "B4" else cfgs[sel_k]


def final(tune_runs, runs, inputs, workdir, results_root=ROOT / "results", workers=4, methods=METHODS):
    """Bước 3 (§4.4): train lại mỗi outer fold × 5 seed, chấm fold hiệu chỉnh + fold test, ngưỡng, điểm dừng (i), parity, tự kiểm."""
    import pandas as pd
    started, sel, sha = _now(), {}, {}
    for t in tune_runs:
        prev = json.loads((pathlib.Path(t) / "params.json").read_text(encoding="utf-8"))
        _same_qcd(prev["code_commit"])
        if prev.get("stop_ii", {}).get("stop"):
            raise SystemExit(f"{t}: điểm dừng (ii) đã kích hoạt (Phần B §9)")
        sel.update(prev["selected"])
        sha.update({f"{t}/{n}": sha256(pathlib.Path(t) / n) for n in ("params.json", "table.csv")})
    if set(methods) - set(sel):
        raise SystemExit(f"thiếu cấu hình đã chọn của {sorted(set(methods) - set(sel))}")
    out_dir = pathlib.Path(workdir, "final-" + datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
    out_dir.mkdir(parents=True)

    def job(mk):
        m, k = mk
        roles = outer_roles(k)
        cal, test = pick(runs, (roles["cal"],), ("S",)), pick(runs, (k,), ("S", "F+", "F0"))
        res = method_stats(m, [chosen_config(m, sel[m][str(k)])], pick(runs, roles["train"]), cal + test, SEEDS, channels=m == "B3")
        return m, k, cal, test, res

    todo = [(m, k) for m in methods for k in range(5)]
    done = [job(mk) for mk in todo if mk[0] != "B3"]
    with ThreadPoolExecutor(workers) as ex:  # B3: mỗi outer fold là một tiến trình con (D7)
        done += list(ex.map(job, [mk for mk in todo if mk[0] == "B3"]))
    preds, prows, rows, failed = {}, [], [], defaultdict(int)
    for m, k, cal, test, res in done:
        for s in SEEDS:
            out = res[(0, s)]
            if "error" in out:
                raise RuntimeError(f"{m} outer {k} seed {s}: fit lỗi ({out['error']}); dừng, báo user (D14)")
            for role, rs in (("cal S", cal), ("test S", [r for r in test if r["pop"] == "S"]),
                             ("test F+", [r for r in test if r["pop"] == "F+"]), ("test F0", [r for r in test if r["pop"] == "F0"])):
                failed[f"{m} {role}"] += tripwire(m, role, {r["traj_id"]: out["stats"][r["traj_id"]] for r in rs})
            preds[(m, s, k)] = out["stats"]
            for role, rs in (("cal", cal), ("test", test)):
                for r in rs:
                    tid = r["traj_id"]
                    st = out["stats"][tid]
                    prows.append({"method": m, "seed": s, "outer": k, "role": role, "traj_id": tid, "failed": st is None,
                                  "stats": None if st is None else [float(x) for x in st],
                                  "margins": [float(x) for x in out["margins"][tid]] if out.get("margins") else None,
                                  "channels": out["channels"][tid] if out.get("channels") else None})
            rows += [{"section": "fit", "method": m, "outer": k, "seed": s, "param": p, "value": json.dumps(v, default=str)}
                     for p, v in out["fit"].items()]
            if m == "M1":
                path = out_dir / f"m1_outer{k}_seed{s}.json"
                path.write_text(json.dumps(out["model"].dump_model()), encoding="utf-8")
                rows.append(parity(out["model"], gbdt.load(path), runs, k, s))
                sha[path.name] = sha256(path)
    tab = tables(preds, runs)
    pred_path = out_dir / "predictions.parquet"
    pd.DataFrame(prows).to_parquet(pred_path, index=False)
    if tables(read_preds(pred_path), runs) != tab:
        raise RuntimeError("tự kiểm D15: tính lại từ predictions.parquet không khớp kết quả trong bộ nhớ")
    th = [r for r in tab if r["section"] == "threshold"]
    trigger = [r for r in tab if r["section"] == "stop_i" and r["seed"] == 0 and r["status"] == "trigger"]
    params = {"tune_runs": [str(t) for t in tune_runs], "methods": list(methods),
              "selected": {m: {str(k): chosen_config(m, sel[m][str(k)]) for k in range(5)} for m in methods},
              "inputs_sha256": {**inputs, **{n: v for n, v in sha.items() if not n.startswith("m1_")}}, "outputs": str(out_dir),
              "outputs_sha256": {"predictions.parquet": sha256(pred_path), **{n: v for n, v in sha.items() if n.startswith("m1_")}},
              "failed_runs": dict(failed), "h_inf": {w: sum(r["inf_reason"] == w for r in th) for w in ("few", "failed")},
              "h_zero": sum(r["h"] == 0 for r in th),
              "stop_i_trigger": [f"{r['method']} {r['scaffold']} alpha={r['alpha']}" for r in trigger], "workers": workers}
    return write_run("p3-final", tab + rows, params, started, results_root)


def main(argv=None):
    ap = argparse.ArgumentParser(description="P3: tune, train lại, hiệu chỉnh (design P3).")
    ap.add_argument("cmd", choices=("tune", "final"))
    ap.add_argument("stage", nargs="?", type=int, choices=(1, 2))
    ap.add_argument("--after", help="run tune đợt 1 (bắt buộc với tune 2)")
    ap.add_argument("--tune", nargs=2, help="2 run tune (bắt buộc với final)")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--processed", default=str(PROCESSED))
    a = ap.parse_args(argv)
    if (a.cmd == "tune" and (a.stage is None or (a.stage == 2) != bool(a.after))) or (a.cmd == "final" and not a.tune):
        ap.error("tune 1 | tune 2 --after <run> | final --tune <run 1> <run 2>")
    if _git_state()[1]:
        raise SystemExit("qcd/ có thay đổi chưa commit: commit trước rồi mới chạy (CLAUDE.md §12)")
    runs, inputs, work = load(a.processed), input_hashes(a.processed), pathlib.Path(a.processed, "p3")
    if a.cmd == "tune":
        res = tune(a.stage, runs, inputs, work, workers=a.workers, after=a.after)
        print(res)
        if json.loads((res / "params.json").read_text(encoding="utf-8")).get("stop_ii", {}).get("stop"):
            raise SystemExit(2)  # điểm dừng (ii): dừng, báo user
    else:
        res = final(a.tune, runs, inputs, work, workers=a.workers)
        print(res)
        if json.loads((res / "params.json").read_text(encoding="utf-8"))["stop_i_trigger"]:
            raise SystemExit(3)  # điểm dừng (i): debug theo amendment 1 E1.7


if __name__ == "__main__":
    main()
```

- [ ] **Bước 4: Chạy, thấy pass.** `python -m pytest -q tests/test_p3.py`. Expected: `13 passed`, khoảng 25 s khi chạy thử. Sau đó chạy cả bộ: `python -m pytest -q tests/`. Expected: mọi test pass (175 cũ + 24 mới).
- [ ] **Bước 5: Commit:** `feat(p3): lệnh final: ngưỡng, điểm dừng (i), parity, tự kiểm`.

### Task 7: Đo thời gian và RAM của B3 trên dữ liệu thật

**Files:** Create `docs/2026-10-21-p3-design/scripts/b3_timing.py`

**Interfaces:** Consumes `p3.load`, `p3.splits`, `p3.pick`, `p3.B3_DEFAULT`, `p3.write_run`, `p3._now`, `dubey.run_dubey_batch`.

- [ ] **Bước 1: Viết script** — `docs/2026-10-21-p3-design/scripts/b3_timing.py`:

```python
"""Đo thời gian và RAM của B3 trên một khối tune thật, trước khi chạy tune đợt 2 (design P3 §8; plan P3 Task 7).

python -I -X utf8 docs/2026-10-21-p3-design/scripts/b3_timing.py
Không tính metric nào: chỉ đo run_dubey_batch trên cặp fold train có 2 fold validation, với 3 cấu hình (nhỏ, mặc định, lớn).
"""
import pathlib
import sys
import threading
import time

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))  # -I không thêm thư mục nào vào sys.path

import psutil  # noqa: E402

from qcd import p3  # noqa: E402
from qcd.dubey import run_dubey_batch  # noqa: E402

SMALL = {"channels": ["e", "m"], "K": 4, "reservoir_size": 64, "leak_rate": 0.3, "spectral_radius": 0.9, "cusum_k": 0.5}
DEFAULT = dict(p3.B3_DEFAULT, channels=list(p3.B3_DEFAULT["channels"]))
LARGE = {"channels": ["e", "m", "x"], "K": 8, "reservoir_size": 256, "leak_rate": 0.3, "spectral_radius": 0.9, "cusum_k": 0.5}


def _peak(stop, out):
    me = psutil.Process()
    while not stop.is_set():
        for c in me.children(recursive=True):
            try:
                out[0] = max(out[0], c.memory_info().rss)
            except psutil.Error:
                pass
        time.sleep(0.5)


def main():
    started = p3._now()
    runs = p3.load()
    pair, ks = max(sorted(p3.splits().items()), key=lambda kv: len(kv[1]))
    fit = {r["traj_id"]: r["dubey"] for r in p3.pick(runs, pair) if r["pop"] == "S"}
    score = {r["traj_id"]: r["dubey"] for v in sorted({v for _, v in ks}) for r in p3.pick(runs, (v,))}
    rows = []
    for case, jobs in (("small", [SMALL]), ("default", [DEFAULT]), ("large", [LARGE]), ("batch3", [SMALL, DEFAULT, LARGE])):
        stop, peak = threading.Event(), [0]
        th = threading.Thread(target=_peak, args=(stop, peak))
        th.start()
        t0 = time.perf_counter()
        res = run_dubey_batch(fit, score, [{"config": c, "seed": 0} for c in jobs], False)
        sec = time.perf_counter() - t0
        stop.set()
        th.join()
        rows.append({"case": case, "jobs": len(jobs), "seconds": round(sec, 1), "peak_child_rss_mb": peak[0] // 2**20,
                     "fit_errors": sum("error" in j for j in res)})
    per_job = rows[-1]["seconds"] / 3  # lô 3 job: chi phí trung bình mỗi job, gồm phần dựng Episode chia đều (ước rộng tay)
    cpu_h = len(p3.splits()) * 30 * per_job / 3600  # 10 khối × 30 cấu hình
    ram_gb = (4 * max(r["peak_child_rss_mb"] for r in rows) + psutil.Process().memory_info().rss // 2**20) / 1024
    rows += [{"case": "estimate_tune2_b3_cpu_hours", "jobs": 300, "seconds": round(cpu_h, 2)},
             {"case": "estimate_wall_hours_4_workers", "jobs": 300, "seconds": round(cpu_h / 4, 2)},
             {"case": "estimate_ram_gb_4_workers", "jobs": None, "seconds": round(ram_gb, 1)}]
    params = {"pair": list(pair), "splits": [list(x) for x in ks], "fit_runs": len(fit), "score_runs": len(score),
              "score_steps": sum(len(v) for v in score.values()), "configs": {"small": SMALL, "default": DEFAULT, "large": LARGE},
              "stop_if": {"cpu_hours_gt": 24, "ram_gb_gt": 12}}
    print(p3.write_run("p3-b3-timing", rows, params, started, ROOT / "results"))


if __name__ == "__main__":
    main()
```

- [ ] **Bước 2: Commit script:** `feat(p3): script đo thời gian và RAM của B3`. Sau commit, `git status --porcelain qcd` phải rỗng.
- [ ] **Bước 3: Chạy:** `python -I -X utf8 docs/2026-10-21-p3-design/scripts/b3_timing.py`. Ước khoảng 10 phút, theo phép đo thăm dò ở §6. Trong lúc chạy không commit.
- [ ] **Bước 4: Đọc `table.csv`.**
  - Expected: `fit_errors` = 0 ở mọi dòng; `params.json` có `code_dirty: false`.
  - Nếu `estimate_tune2_b3_cpu_hours` > 24 hoặc `estimate_ram_gb_4_workers` > 12: **dừng, hỏi user** bằng AskUserQuestion. Các lựa chọn chỉ là lịch chạy: chạy qua đêm, hoặc giảm `--workers` vì RAM. Không giảm ngân sách tune; muốn giảm thì phải có amendment do user quyết.
- [ ] **Bước 5: Commit kết quả:** `feat(p3): run đo thời gian B3 (results/p3-b3-timing)`.

### Task 8: Code review độc lập trước khi chạy

- [ ] **Bước 1:** Gọi skill `code-review` (hoặc một subagent mới, model mạnh nhất, theo `superpowers:requesting-code-review`) trên diff `7199213..HEAD`. Đưa kèm:
  - design P3, amendment 1, plan này;
  - mục Review Focus;
  - yêu cầu kiểm riêng:
    - mọi đường đi tới dữ liệu fit (rò fold test hoặc fold hiệu chỉnh);
    - cách mã hóa run lỗi;
    - quy tắc chọn cấu hình so với Phần B §4;
    - điểm dừng (i) so với amendment 1 E1.
- [ ] **Bước 2: Sửa** từng phát hiện Critical/Important theo TDD: viết test tái hiện, thấy fail, sửa, rồi chạy `python -m pytest -q tests/`.
  - Phát hiện nào đụng tới thủ tục (không chỉ là lỗi cài đặt) thì **dừng, hỏi user**, vì cần amendment.
  - Phát hiện Minor: ghi vào ledger kèm lý do không sửa.
- [ ] **Bước 3:** Nếu có sửa code B3 thì chạy lại Task 7 thành run mới.
- [ ] **Bước 4: Commit:** `fix(p3): sửa theo code review` (nếu có sửa).

### Checkpoint với user trước khi chạy dài

- [ ] Báo user:
  - ước tính thời gian (Task 7);
  - kết quả code review;
  - máy phải bật liên tục, tắt chế độ ngủ; không commit trong khoảng chạy.
- [ ] Hỏi user chạy ngay hay chờ.

### Task 9: Chạy `tune` đợt 1 và điểm dừng (ii)

- [ ] **Bước 1:** Kiểm `git status --porcelain qcd` rỗng. Chạy nền: `python -I -X utf8 qcd/p3.py tune 1 --workers 4`. Ước 20–40 phút.
- [ ] **Bước 2:** Đọc `params.json` của run vừa ghi:
  - `stop_ii`;
  - `failed_runs`, `fit_errors`;
  - `code_dirty: false`.
  - Expected: exit code 0.
  - **Exit code 10** (điểm dừng (ii) kích hoạt; sửa sau code review vì mã 2 trùng mã lỗi cú pháp lệnh của argparse): dừng plan, báo user ba số M1, B0, B1 (Phần B §9). Không tự đổi metric hay feature.
- [ ] **Bước 3: Commit run:** `feat(p3): run tune đợt 1 (M1, B0, B1; điểm dừng (ii))`.

### Task 10: Chạy `tune` đợt 2 (gồm B3)

- [ ] **Bước 1:** Chạy nền: `python -I -X utf8 qcd/p3.py tune 2 --after results/p3-tune/<run Task 9> --workers 4`. Thời gian lấy theo Task 7. Bị ngắt thì chạy lại đúng lệnh này: các khối đã xong được đọc từ cache.
- [ ] **Bước 2:** Đọc `params.json`:
  - `fit_errors` (B2, B3);
  - `failed_runs`;
  - `code_dirty: false`;
  - `selected` có đủ M2, B2, B4, B3.
  - Tripwire dừng run → `superpowers:systematic-debugging`; không phải lỗi code thì báo user.
- [ ] **Bước 3: Commit run:** `feat(p3): run tune đợt 2 (M2, B2, B4, B3)`.

### Task 11: Chạy `final` và điểm dừng (i)

- [ ] **Bước 1:** Chạy nền: `python -I -X utf8 qcd/p3.py final --tune results/p3-tune/<run Task 9> results/p3-tune/<run Task 10> --workers 4`. Ước dưới 1 giờ.
  - Tập fit và tập chấm của B3 ở `final` lớn hơn khi tune. Nếu Task 7 ước RAM > 10 GB thì dùng `--workers 3`.
- [ ] **Bước 2:** Đọc `params.json` và các section của `table.csv`:
  - `parity`: 25 dòng ≤ 1e-6;
  - `h_inf`, `h_zero`, `failed_runs`;
  - section `stop_i` của seed 0.
  - **Exit code 11** (điểm dừng (i) kích hoạt; sửa sau code review): làm theo amendment 1 E1.7:
    - debug bằng `superpowers:systematic-debugging`;
    - lỗi code → sửa, chạy lại từ bước bị ảnh hưởng;
    - không có lỗi → báo user, giữ ngưỡng, đi tiếp.
- [ ] **Bước 3:** Kiểm DoD T4: `git log --since=<started_at> --until=<finished_at>` của từng run phải rỗng.
- [ ] **Bước 4: Commit run:** `feat(p3): run final (ngưỡng, điểm dừng (i), parity; dự đoán trên D:)`.

### Task 12: Cập nhật tài liệu và báo user

- [ ] **Bước 1: Cập nhật:**
  - plan tổng thể, mục P3: thêm dòng trạng thái, gồm run, kết quả hai điểm dừng và đường dẫn file dự đoán;
  - `CLAUDE.md` §0: trạng thái P3;
  - `README.md`: lệnh chạy P3.
  - Mọi số lấy từ `params.json` / `table.csv` của run (CLAUDE.md §4).
- [ ] **Bước 2: Kiểm `verification-before-completion`:** đối chiếu P3-1 đến P3-9 của design với file thật.
- [ ] **Bước 3: Commit:** `docs(p3): trạng thái P3 sau khi chạy`.
- [ ] **Bước 4: Báo user:**
  - kết quả hai điểm dừng;
  - số run lỗi, số ô h = +∞;
  - cấu hình được chọn;
  - thời gian chạy.
  - Không có metric nào trên fold test. P4 cần plan riêng.

---

## 6. Chi phí ước lượng và điểm dừng

**Đo thăm dò trước khi lập plan** (2026-10-21, không lưu thành run, chỉ dùng để lên lịch; Task 7 đo lại thành run):
- `load()` trên dữ liệu thật: 28,7 s; RAM của tiến trình chính 1,45 GB.
- B3 trên cặp fold train (0, 1): fit trên 560 run S, chấm 838 run (35.057 step).

  | Trường hợp | Thời gian | RAM đỉnh của tiến trình con |
  |---|---|---|
  | 1 job, cấu hình nhỏ | 69,4 s | 1,6 GB |
  | 1 job, cấu hình mặc định | 75,5 s | 1,8 GB |
  | 1 job, cấu hình lớn | 154,0 s | 1,9 GB |
  | Lô 3 job | 250,7 s | 1,8 GB |

- **Ngoại suy rộng tay** cho B3 ở `tune` đợt 2:
  - 10 khối × 30 job × (250,7 s / 3) ≈ 7 giờ CPU, khoảng 2 giờ thực với 4 tiến trình;
  - RAM khoảng 4 × 1,8 GB cộng tiến trình chính (1,5 GB), tức 9–10 GB;
  - cả hai dưới ngưỡng dừng (24 giờ CPU, 12 GB).
  - Cặp fold đo có 2 fold validation, nên chấm nhiều run hơn phần lớn các khối khác; vì vậy ước lượng nghiêng về phía cao.

**CPU** (ước lượng thô):

| Việc | Ước lượng |
|---|---|
| Task 1–6 (code + test) | Bộ test mới chạy khoảng 40 s. |
| Task 7 (đo B3) | Khoảng 10 phút (4 lần gọi mất khoảng 9 phút khi đo thăm dò) |
| Task 9 (`tune 1`) | 20–40 phút: 300 lần fit LightGBM, mỗi lần 34,5–40,5 nghìn step |
| Task 10 (`tune 2`) | M2, B2, B4: khoảng 15 phút. B3: khoảng 7 giờ CPU, tức khoảng 2 giờ thực với 4 tiến trình. |
| Task 11 (`final`) | Dưới 1 giờ (B3: 25 job có kênh, tập fit và tập chấm lớn hơn khi tune) |
| **Tổng thời gian thực của Task 9–11** | **Khoảng 3–4 giờ**, chạy liền một mạch hoặc qua đêm |

**Công sức user:**
- duyệt plan này;
- checkpoint trước Task 9;
- được báo khi chạm điểm dừng.

**Điểm dừng:**
- Task 7: ước B3 vượt 24 giờ CPU hoặc 12 GB RAM → hỏi user.
- Task 8: phát hiện review đụng tới thủ tục → hỏi user (cần amendment).
- Task 9: điểm dừng (ii) → báo user, dừng plan.
- Task 10, 11: tripwire lỗi, lỗi fit ở `final`, parity > 1e-6, tự kiểm D15 lệch → debug; không phải lỗi code thì báo user.
- Task 11: điểm dừng (i) → amendment 1 E1.7.

## 7. Pre-mortem

**Nguyên nhân có khả năng cao nhất khiến P3 thất bại: một lỗi âm thầm trong vai trò fold, khiến dữ liệu fold test hoặc fold hiệu chỉnh lọt vào fit hay chọn cấu hình.** Kết quả khi đó lạc quan giả, mà không có số nào báo động. Plan phòng ở 3 chỗ:
- test spy ở Task 6 kiểm mọi lần fit (tune và final) không chạm fold test hay fold hiệu chỉnh;
- hàm mục tiêu báo lỗi khi nhận run của fold test hoặc fold hiệu chỉnh; test "thống kê fold test thành NaN thì ngưỡng không đổi";
- code review độc lập ở Task 8 kiểm riêng đường đi của dữ liệu fit.

**Nguyên nhân thứ hai: run dài hỏng giữa chừng** (máy ngủ, Windows update, tràn RAM khi 4 tiến trình B3 cùng chạy). Plan phòng bằng:
- đo RAM ở Task 7;
- cache theo khối ở `tune`;
- checkpoint với user trước khi chạy.

**Nguyên nhân thứ ba: thay đổi code sau khi đã thấy kết quả tune** (ví dụ sửa sau điểm dừng (ii)). Plan phòng bằng:
- `tune 2` và `final` từ chối khi `qcd/` khác run trước;
- mọi thay đổi thủ tục phải có amendment do user duyệt;
- nếu M1 bị sửa thì bản M1 đã chốt vẫn được báo cáo (Phần B §10).

## 8. Kết quả review 3 vòng (CLAUDE.md §6)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Kết quả | Bằng chứng / xử lý |
|---|---|---|
| Code chạy được | Đạt | Chạy thử trên bản sao của repo trong scratchpad, 2026-10-21. `test_gbdt` 4, `test_models` 3, `test_dubey` 9 (3 mới), `test_p3` 13: đều pass. Cả bộ test của bản sao: 185 pass, 12 skip vì bản sao không có `data/`, 1 fail vì bản sao không có `docs/` (một test cũ đọc `docs/2026-10-21-fsm-validation/fsm_validate.py`). So tự động từng khối code của plan với file đã chạy: trùng hoàn toàn. |
| Đã sửa trong lúc chạy thử | 3 chỗ | (1) Thứ tự kết quả B3 khi gộp tham số của `tune` không khớp thứ tự khối nếu B3 không đứng cuối: dùng danh sách `order`. (2) `tune` đợt 1 chỉ tính điểm dừng (ii) khi có đủ M1, B0, B1. (3) Thêm đếm fit M2 không hội tụ (D3), trước đó bị bỏ sót. |
| Số liệu | Đạt | 2.765 run, S/F⁺/F⁰ = 1.214/1.012/539: `results/p1-pipeline/20261020-230601_seed0`. 119.225 step, 28,7 s nạp dữ liệu, thời gian và RAM của B3: đo thăm dò, không lưu run; Task 4 và Task 7 kiểm lại. 175 test hiện có: `pytest --collect-only`. Lưới 5.184 và 324; 1.400 ô ngưỡng. |
| Phiên bản | Đạt | lightgbm 4.6.0, scikit-learn 1.7.1, psutil 7.2.2, numpy 1.26.4, pandas 2.3.1 (`pip list`, 2026-10-21). |
| Đo hay minh họa | Đạt | Mọi con số chi phí ghi rõ là ước lượng thô hoặc đo thăm dò. |

### Vòng 2 — Thẩm định thiết kế

- **Đủ 6 phần theo §5:** §1 DoD, §2 ẩn số, §3 phương án, §5 các task có checkpoint, §6 chi phí và điểm dừng, §7 pre-mortem.
- **DoD đo được:** T1–T5 và P3-1 đến P3-9 của thiết kế đều trỏ tới lệnh, file hoặc `git log`.
- **Ẩn số:**
  - chi phí và RAM của B3 đã đo thăm dò, và được đo lại ở Task 7, trước bước đắt;
  - máy bận nhiều giờ: có checkpoint với user trước Task 9.
- **Rò nhãn:** có ba lớp:
  - test spy cho mọi lần fit;
  - hàm mục tiêu từ chối run của fold test và fold hiệu chỉnh;
  - test "thống kê fold test thành NaN thì ngưỡng không đổi".
  - Thêm code review độc lập ở Task 8.
- **Nhất quán với quyết định:**
  - #16 (thiết kế, amendment 1); Phần B §4 (ngân sách, mục tiêu, seed) và §9 (hai điểm dừng); #13 (Phần B đã commit trước mọi metric theo nhãn).
  - Một chỗ cài đặt khác câu chữ của D14: B3 bắt lỗi fit theo từng job thay vì hỏng cả lần gọi. Cách này đúng hơn với amendment 1 E2.4 và không đổi thủ tục; đã ghi ở §3.

### Vòng 3 — Phản biện

1. **"Code đã viết sẵn trong plan thì TDD còn ý nghĩa gì?"**
   - Test vẫn viết trước và phải thấy fail. Chúng bắt lỗi chép code và giữ hành vi khi sửa sau review.
   - Điểm yếu thật: test và code cùng một tác giả, nên có chung điểm mù. Vì vậy code review độc lập ở Task 8 đặt trước mọi run.
2. **"Điểm dừng (ii) dùng số inner CV, mà các fold đó là fold test của outer khác. Thấy các số này có làm lệch quyết định nào không?"**
   - Chỉ quyết định dừng hay đi tiếp đã đăng ký dùng chúng.
   - `tune 2` và `final` từ chối nếu `qcd/` đổi, nên không sửa code âm thầm sau khi thấy số được.
3. **Giả định và edge case chưa kiểm:**
   - Ước chi phí B3 lấy từ 3 cấu hình và một cặp fold: Task 7 đo lại.
   - RAM ở `final` lớn hơn khi tune: Task 11 có lựa chọn `--workers 3`.
   - Run lỗi trên dữ liệu thật chưa thấy lần nào: tripwire và cách mã hóa theo quần thể đã có test.
4. **Mâu thuẫn với tài liệu khác:**
   - Plan tổng thể gọi đầu ra kiểm tra là `results/p3-sanity`; plan này dùng `p3-tune` và `p3-final`, ánh xạ ghi ở design §4.5.
   - Câu chữ D14 về B3 nói ở trên.
5. **"Nghe xuôi tai nhưng chưa có bằng chứng":**
   - "Chạy theo lô cho cùng số": đã có test so với runner ở `a18de8c`, sai số ≤ 1e-12, pass khi chạy thử.
   - "LightGBM tất định": có test fit 2 lần ra cùng model.
