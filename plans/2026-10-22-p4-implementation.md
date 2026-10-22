# P4 — Plan thực thi: ablation, RQ3, đánh giá trên fold test, độ trễ

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

- **Ngày lập:** 2026-10-22.
- **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-22. Cách thực thi: native (mình làm tuần tự trong phiên), như P3. Có code review độc lập ở Task 9, trước mọi run.
- **Spec:**
  - thiết kế `docs/2026-10-22-p4-design/design.md`;
  - amendment 2 của Phần B `docs/2026-10-22-p4-design/preregistration-part-b-amendment-2.md`;
  - cả hai được duyệt ở quyết định #18.
  - Thủ tục gốc: Phần B `docs/2026-10-21-p2-design/preregistration-part-b.md` (commit `36dbd4c`) và amendment 1 `docs/2026-10-21-p3-design/preregistration-part-b-amendment-1.md`.
  - Người thực thi đọc cả spec lẫn plan.
- **Plan tổng thể:** `plans/2026-10-20-research-plan-codetracebench.md`, mục P4.
- **Đã chạy thử trước khi trình duyệt** (2026-10-22, trên bản sao của repo trong scratchpad, dữ liệu nối qua junction chỉ đọc):
  - Toàn bộ code của plan chạy được: 29 test mới pass; cả bộ test của bản sao 245 pass.
  - Code trong plan được chèn tự động từ chính các file đã chạy, rồi trích ngược ra để đối chiếu: trùng từng ký tự (§8, vòng 1).
  - Hai phép kiểm trên dữ liệu thật, không tính metric nào:
    - fit lại M1 outer 0 seed 0 bằng `m1_fit` đã sửa cho đúng sha256 của `m1_outer0_seed0.json` của P3;
    - phát lại 12 run (3 run mỗi scaffold, gồm mini-SWE-agent) qua `Tracker` + `gbdt.py` + CUSUM khớp thống kê M1 của P3, sai số ≤ 1e-6.
  - Đo thời gian các section vectơ của E1 trên 2.765 run tổng hợp (không phải dữ liệu thật): metric chính 389 s; kiểm định 4,8 s; độ nhạy 5 và 9 32 s; F1 0,2 s. Mỗi lần gọi `first_alarm` mất 0,021 ms.
  - Khi thực thi vẫn theo TDD: viết test, thấy test fail, rồi mới viết code.
- **Sửa tài liệu khi lập plan** (trước mọi bước của P4; không đổi thủ tục, chỉ ghi khớp với code):
  - design §3.1 (nội dung `metrics.py`, `p4_eval.py`), §4.7 (đường dẫn script sinh bảng), P4-D10 (danh sách task của độ nhạy 7), P4-D12 mục 9 (run lỗi không có vị trí), P4-D17 (section `edd_paired`);
  - amendment 2 E1.2 (danh sách task của độ nhạy 7).

**Goal:** Train các biến thể M1 và mô hình RQ3, đóng băng mọi dự đoán, rồi mở fold test trong một run đánh giá duy nhất tính mọi metric, kiểm định và phân tích đã đăng ký; đo độ trễ; viết báo cáo số liệu.

**Architecture:**
- `qcd/p4.py`: phần train (biến thể M1, RQ3), dùng lại `tune_block`, `method_stats`, `tables` của `qcd/p3.py`.
- `qcd/metrics.py`: hàm thuần (tỷ số có bootstrap, phân vị có trọng số, CI của trung bình 5 seed, Clopper–Pearson, hoán vị, Holm, kỳ vọng PFA, ngưỡng oracle).
- `qcd/p4_eval.py`: phần đánh giá (E1 `evaluate`, E2 `latency`). Tách khỏi `p4.py` để `git diff` cho thấy code train có đổi hay không.
- `qcd/models.py`: sửa 1 dòng để biến thể có số cột khác 49 fit được.
- `docs/2026-10-22-p4-design/scripts/render_report.py`: sinh bảng báo cáo; viết và commit trước E1.

**Tech Stack:**
- Python 3.10.0; numpy 1.26.4; pandas 2.3.1; pyarrow 21.0.0; lightgbm 4.6.0; scikit-learn 1.7.1; scipy 1.15.3; psutil 7.2.2.
  - Tất cả đã cài sẵn; không thêm dependency.

## Global Constraints

- **Không sửa** `qcd/p3.py`, `detect.py`, `gbdt.py`, `features.py`, `baselines.py`, `textops.py`, `labels.py`, `adapters.py`, `dubey.py`, `dubey_runner.py`. Chỉ thay đúng 1 dòng của `qcd/models.py` (thành 2 dòng, Task 1).
- **Thủ tục:**
  - Chi tiết cài đặt theo design P4 (P4-D1 đến P4-D19) và amendment 2 (E1–E10).
  - Mọi thay đổi thủ tục trước E1 phải viết thành amendment, có user duyệt (Phần B §10). Sau E1 theo amendment 2 E9: "lỗi code" chỉ là chỗ code lệch câu chữ đã đăng ký; thay đổi khác là amendment 3, ghi "đã thấy kết quả trên fold test".
- **Không tính metric nào trên fold test trước E1.**
  - T1–T3 chỉ chấm và ghi dự đoán.
  - Test chạy trên dữ liệu tổng hợp. Test trên dữ liệu thật chỉ đọc dữ liệu train, feature, step và dự đoán đã ghi; không đọc nhãn của fold test.
  - E1 không in metric nào ra màn hình trước khi ghi xong mọi section.
- **Lệnh đọc dữ liệu** chạy dạng `python -I -X utf8 …`. `qcd/p4.py` và `qcd/p4_eval.py` tự chèn gốc repo vào `sys.path`, như `qcd/p3.py`.
- **Run kết quả** (CLAUDE.md §12):
  - commit code trước rồi mới chạy; trong lúc run đang chạy không commit, không sửa `qcd/`;
  - run chỉ hợp lệ khi `params.json` ghi `code_dirty: false`;
  - kết quả ghi vào `results/<thí-nghiệm>/YYYYMMDD-HHMMSS_seed0/` (`params.json`, `table.csv`, `env.txt`); không sửa tay.
- **File lớn** (dự đoán) để trong `data/processed/codetracebench-aa213b8/p4/` (junction sang D:), không commit. sha256 ghi trong `params.json`.
- **Seed** 0–4; tune dùng seed 0. **α** ∈ {0,05; 0,1}. Bootstrap 10.000 lần, hoán vị 100.000 lần, `numpy.random.default_rng(0)`.
- **Commit:** conventional commits, mô tả tiếng Việt, kết thúc bằng dòng `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Push chỉ khi user yêu cầu.
- **Lệnh test:** `python -m pytest -q tests/`.

## Review Focus

Năm loại đầu vào hoặc tình huống mà spec ngụ ý nhưng dễ gây lỗi nhất; mỗi dòng đã có test ở task tương ứng:

1. **Run lỗi khi đánh giá:** run S lỗi phải tính là có báo động kể cả khi h = +∞; run F⁺ lỗi là bỏ lỡ; run F⁰ lỗi bị loại. Test: Task 5 (`test_outcomes_encode_failed_runs_and_b1p`).
2. **Metric chỉ xác định ở một số seed** (phạm vi nhỏ, ví dụ SWE-agent ở α = 0,05 có h = +∞ ở outer 0–2): không báo ước lượng điểm; bỏ lần rút có seed không xác định; bỏ > 5% thì không báo CI. Test: Task 2 (`test_summary_needs_every_seed_and_drops_undefined_replicates`).
3. **Một run S nguồn xuất hiện ở nhiều scaffold đích của RQ3:** dự đoán không được ghi đè. Test: Task 4 (`test_rq3_keeps_target_and_test_folds_out_of_fitting`).
4. **Đọc lại `table.csv`** làm mất lý do "" hoặc lệch số thực, khiến tự kiểm báo sai hoặc bỏ sót: lệch dù 1e-9 cũng phải dừng. Test: Task 6 (`test_e1_writes_every_section_without_per_run_rows`, `test_e1_stops_when_a_recorded_threshold_or_hash_differs`).
5. **Feature phát lại lệch bảng feature** (mini-SWE-agent để trống sau `update`; ruff timeout): tự kiểm của E2 phải bắt được. Test: Task 7 (`test_replay_matches_p3_m1_statistics`, trên dữ liệu thật).

---

## 1. Mục tiêu và tiêu chí nghiệm thu (DoD)

Tiêu chí của thiết kế (design P4 §1, P4-1 đến P4-10) là DoD của plan này. Thêm:

| ID | Tiêu chí | Kiểm chứng bằng |
|---|---|---|
| T1 | Mọi test pass: 216 test cũ và 29 test mới (2 test trên dữ liệu thật). | `python -m pytest -q tests/` |
| T2 | Code review độc lập xong trước T1. Phát hiện Critical/Important đã sửa theo TDD; phát hiện còn lại ghi lý do. | Ghi chú review; commit sửa |
| T3 | 5 run (`p4-ablate-tune`, `p4-ablate-final`, `p4-rq3`, `p4-eval`, `p4-latency`) có `code_dirty: false`, không commit nào giữa `started_at` và `finished_at`. Run T1–T3 có `started_at` sau commit của amendment 2 và trước `started_at` của E1. | `params.json`; `git log` |
| T4 | Báo cáo số liệu, bảng tham chiếu LLM, plan tổng thể (mục P4), `CLAUDE.md` và README cập nhật. Mọi số trong báo cáo trỏ về run (CLAUDE.md §4). | `docs/<ngày>-p4-results/`; `git diff` |

**Không thuộc DoD:** kết luận phương pháp nào tốt hơn (CLAUDE.md §4); viết chương (P6); RQ4 (P5).

## 2. Giả định và ẩn số

| ID | Giả định / ẩn số | Ảnh hưởng nếu sai | Giải quyết ở đâu | Dự phòng |
|---|---|---|---|---|
| U1 | Chi phí T3 (1.200 lần fit nhỏ) | Lịch chạy | Ước 15–30 phút từ tốc độ tune của P3 (1,5 s mỗi lần fit trên 2 fold đầy đủ; T3 fit trên khoảng 3/8 số step). Task 12 đo sau 15 phút bằng số file cache. | Ngoại suy > 3 giờ → hỏi user. |
| U2 | Thời gian E1 | Lịch chạy | Đã đo trên dữ liệu tổng hợp cỡ thật: các section vectơ khoảng 7 phút; khoảng 2 triệu lần gọi `first_alarm` thêm khoảng 45 s. Ước tổng 10–20 phút. | Ngoại suy > 2 giờ → tối ưu, không giảm số lần rút. |
| U3 | RAM khi E1 đọc mọi dự đoán (P3 139.265 dòng, T2 khoảng 119 nghìn dòng, T3 khoảng 60 nghìn dòng, dạng list Python) | Tràn RAM, nhất là khi user chạy việc khác song song | Ước 1–2 GB. Task 13 kiểm RAM trống trước khi chạy. | < 4 GB trống → hỏi user. |
| U4 | Máy rảnh khi đo độ trễ | Số đo bị nhiễu | Task 14 hỏi user trước; ghi tải CPU vào `params.json`. | Máy bận → chờ. |
| U5 | Biến thể lỗi fit ở T2, hoặc tripwire ở T2/T3 | Dừng run | Task 11, 12 | Amendment 1 E2.4: dừng, hỏi user; tripwire → debug. |
| U6 | Điểm dừng (i) của biến thể kích hoạt ở seed 0 | Phải debug | Task 11 (thoát mã 11) | P4-D2: debug như amendment 1 E1.7. |
| U7 | Cờ A20 bật | Diễn giải | Task 13 | P4-D14: báo user, đặt A3 cạnh M1; không sửa M1. |

## 3. Phương án đã cân nhắc

Phương án về thiết kế nằm ở design P4 §6. Ở mức plan:

| Vấn đề | Phương án | Chọn | Lý do |
|---|---|---|---|
| Code trong plan | (a) chèn tự động từ file đã chạy thử; (b) chép tay | (a) | Không lệch giữa plan và code đã chạy; đối chiếu được tự động. |
| Thứ tự review và chạy | (a) review cuối nhánh sau khi chạy; (b) code review độc lập trước T1 | (b) | E1 chỉ nên chạy một lần. Lỗi tìm ra sau E1 buộc chạy lại và phải giải trình trong bài. |
| Ba run train | (a) chạy song song; (b) tuần tự T1 → T2 → T3 | (b) | Mỗi lần fit LightGBM dùng 4 luồng; chạy song song tranh CPU mà không nhanh hơn bao nhiêu. |
| Cách thực thi | (a) native; (b) subagent cho từng task | (a), khuyến nghị | Các task phụ thuộc chặt vào giao diện chung (`p4.py`, `metrics.py`, `p4_eval.py`); có code review độc lập ở Task 9. |

## 4. Cấu trúc file

| File | Trách nhiệm | Task |
|---|---|---|
| `qcd/models.py` (thay 1 dòng) | Tên cột của `m1_fit` | 1 |
| `qcd/metrics.py` (mới) | Hàm metric thuần | 2 |
| `qcd/p4.py` (mới) | Biến thể M1 (`ablate tune`, `ablate final`), RQ3 (`rq3`) | 3, 4 |
| `qcd/p4_eval.py` (mới) | E1 `evaluate`, E2 `latency`, ghép FaaP | 5, 6, 7 |
| `docs/2026-10-22-p4-design/scripts/render_report.py` (mới) | Sinh bảng chính và phụ lục | 8 |
| `tests/test_models.py` (thêm), `tests/test_metrics.py`, `tests/test_p4.py`, `tests/test_p4_eval.py`, `tests/test_p4_real.py` (mới) | Test | 1–8 |

---

## 5. Các task

Thứ tự phụ thuộc: 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 (code review) → checkpoint user → 10 (T1) → 11 (T2) → 12 (T3) → mốc đóng băng → 13 (E1) → 14 (E2) → 15 (báo cáo) → 16 (tài liệu).

### Task 1: Tên cột của `m1_fit` (`qcd/models.py`) và test hồi quy

**Files:** Modify `qcd/models.py:21`; Modify `tests/test_models.py` (thêm cuối file); Create `tests/test_p4_real.py`.

**Interfaces:**
- Produces: `m1_fit(X, y, cfg, seed, threads=4)` nhận X có số cột bất kỳ; X có đúng 49 cột vẫn mang tên `FEATURES` như P3.

- [ ] **Bước 1: Viết test fail** — thêm vào cuối `tests/test_models.py`:

```python
def test_m1_fit_accepts_other_widths_and_keeps_feature_names_at_49():
    """Design P4 P4-D1: biến thể có 22–50 cột; ma trận 49 cột giữ tên FEATURES như P3."""
    X, y = _xy()
    for width in (22, 49, 50):
        b = m1_fit(np.resize(X, (len(X), width)), y, CFG, 0)
        assert b.num_feature() == width and (b.feature_name() == list(FEATURES)) == (width == 49)
```

- [ ] **Bước 2: Chạy test, thấy fail.**
  - Run: `python -m pytest -q tests/test_models.py::test_m1_fit_accepts_other_widths_and_keeps_feature_names_at_49`
  - Expected: FAIL với `ValueError` từ `lightgbm/basic.py` (số tên cột khác số cột).

- [ ] **Bước 3: Thay 1 dòng bằng 2 dòng** trong `qcd/models.py`, hàm `m1_fit`. Thay:

```python
    return lgb.train(params, lgb.Dataset(X, y, feature_name=list(FEATURES)), num_boost_round=cfg["n_estimators"])
```

bằng:

```python
    names = list(FEATURES) if X.shape[1] == len(FEATURES) else "auto"  # biến thể P4 có số cột khác 49 (design P4 P4-D1)
    return lgb.train(params, lgb.Dataset(X, y, feature_name=names), num_boost_round=cfg["n_estimators"])
```

- [ ] **Bước 4: Chạy test, thấy pass.**
  - Run: `python -m pytest -q tests/test_models.py`
  - Expected: 5 passed.

- [ ] **Bước 5: Test hồi quy trên dữ liệu thật** — tạo `tests/test_p4_real.py`:

```python
"""P4 trên dữ liệu thật, không tính metric nào: hồi quy của m1_fit (design P4 P4-D1)."""
import hashlib
import json

import pytest

from qcd import p3

pytestmark = pytest.mark.skipif(not p3.PROCESSED.is_dir(), reason="chưa có dữ liệu đã xử lý")
P3_FINAL = p3.ROOT / "results" / "p3-final" / "20261022-003359_seed0"


@pytest.fixture(scope="module")
def runs():
    return p3.load()


def test_m1_refit_reproduces_p3_model(runs):
    """Fit lại M1 outer 0 seed 0 (chỉ fold train) phải cho đúng model P3 đã ghi: sửa tên cột của m1_fit không đổi đường M1."""
    prm = json.loads((P3_FINAL / "params.json").read_text(encoding="utf-8"))
    train = p3.pick(runs, p3.outer_roles(0)["train"])
    model = p3.method_stats("M1", [prm["selected"]["M1"]["0"]], train, train[:1])[(0, 0)]["model"]
    sha = hashlib.sha256(json.dumps(model.dump_model()).encode("utf-8")).hexdigest()
    assert sha == prm["outputs_sha256"]["m1_outer0_seed0.json"]
```

  - Run: `python -m pytest -q tests/test_p4_real.py`
  - Expected: 1 passed, khoảng 1 phút (nạp dữ liệu 30 s, fit trên 3 fold train). Test này pass cả trước lẫn sau khi sửa: nó giữ cho đường M1 không đổi, không phải test RED.

- [ ] **Bước 6: Commit:** `git add qcd/models.py tests/test_models.py tests/test_p4_real.py` rồi `fix(models): m1_fit nhận ma trận có số cột khác 49 cho biến thể P4`.

### Task 2: Hàm metric thuần (`qcd/metrics.py`)

**Files:** Create `qcd/metrics.py`, `tests/test_metrics.py`.

**Interfaces:**
- Produces (mọi mảng "theo seed" có dạng seed × run; `idx` là chỉ số task của run; W là ma trận lần rút × task):
  - `REPS = 10_000`, `PERMS = 100_000` (đọc lúc gọi hàm, test đổi được);
  - `boot_counts(n, reps=None, seed=0) -> ndarray (reps, n)`;
  - `ratio(num, den, idx, n, W) -> (point (seed,), boot (reps, seed))`; mẫu số 0 → NaN;
  - `task_mean(num, den, idx, n, W)` cùng dạng; mọi task phải có mẫu số > 0;
  - `wquantile(v, w, q) -> (reps,)`; `quantile(vals, masks, idx, W, q)`; `iqr(vals, masks, idx, W)`;
  - `summary(point, boot) -> dict` với khóa `n_seeds_defined`, `s0`…, `mean`, `sd`, `lo`, `hi`, `boot_dropped`;
  - `clopper_pearson(x, n) -> (lo, hi)`;
  - `sign_matrix(n_tasks, perms=None, seed=0) -> int8 (perms, n_tasks)`; `perm_test(D, E, chunk=10_000) -> (stat, p)`;
  - `holm(ps) -> list`; `expected_pfa(n, alpha) -> float`;
  - `oracle_threshold(pairs, tasks, failed, beta) -> ((h, u), pfa)`.

- [ ] **Bước 1: Viết test fail** — tạo `tests/test_metrics.py`:

```python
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
```

- [ ] **Bước 2: Chạy test, thấy fail.**
  - Run: `python -m pytest -q tests/test_metrics.py`
  - Expected: FAIL với `ImportError: cannot import name 'metrics' from 'qcd'`.

- [ ] **Bước 3: Viết code** — tạo `qcd/metrics.py`:

```python
"""Metric của P4 (design P4 §5: P4-D9–D11, D18, D19; amendment 2 của Phần B): hàm thuần, không đọc file.

Quy ước: mỗi phương pháp × seed × α cho hai mảng theo run, `a` (bước báo động đầu tiên, 0 = không báo) và `fail` (run lỗi).
Giá trị theo seed là mảng (seed × run); bootstrap theo cụm task dùng ma trận W (lần rút × task) đếm số lần mỗi task được rút.
"""
import math

import numpy as np

REPS, PERMS = 10_000, 100_000


def boot_counts(n, reps=None, seed=0):
    """W[b, t] = số lần task t được rút ở lần b (rút có hoàn lại n task), numpy.random.default_rng(seed) (P4-D10)."""
    reps = reps or REPS
    idx = np.random.default_rng(seed).integers(0, n, size=(reps, n))
    return np.bincount((idx + n * np.arange(reps)[:, None]).ravel(), minlength=reps * n).reshape(reps, n).astype(np.float64)


def _by_task(x, idx, n):
    return np.stack([np.bincount(idx, weights=v, minlength=n) for v in np.asarray(x, dtype=float)])


def ratio(num, den, idx, n, W):
    """Σnum / Σden ở từng seed (num, den: seed × run; idx: task của run) → (giá trị từng seed, lần rút × seed); mẫu số 0 → NaN."""
    tn, td = _by_task(num, idx, n), _by_task(den, idx, n)
    bn, bd = W @ tn.T, W @ td.T
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(td.sum(1) > 0, tn.sum(1) / td.sum(1), np.nan), np.where(bd > 0, bn / bd, np.nan)


def task_mean(num, den, idx, n, W):
    """Trung bình theo task của Σnum/Σden trong task (PFA theo trọng số task); mọi task trong danh sách phải có mẫu số > 0."""
    tn, td = _by_task(num, idx, n), _by_task(den, idx, n)
    if (td <= 0).any():
        raise ValueError("task không có run ở mẫu số (P4-D10: danh sách task theo quần thể)")
    p = tn / td
    return p.mean(1), (W @ p.T) / n


def wquantile(v, w, q):
    """Phân vị q (0–100) của mẫu mà v[i] lặp w[b, i] lần, nội suy tuyến tính như numpy.percentile mặc định → (hàng của w,); mẫu rỗng → NaN."""
    if not len(v):
        return np.full(len(w), np.nan)
    o = np.argsort(v, kind="stable")
    v, cw = np.asarray(v, dtype=float)[o], np.cumsum(w[:, o], axis=1)
    n = cw[:, -1]
    h = (n - 1) * q / 100
    lo = np.floor(h)
    i = np.minimum((cw <= lo[:, None]).sum(1), len(v) - 1)
    j = np.minimum((cw <= lo[:, None] + 1).sum(1), len(v) - 1)
    out = v[i] + (h - lo) * (v[j] - v[i])
    out[n == 0] = np.nan
    return out


def quantile(vals, masks, idx, W, q):
    """Phân vị q của vals trên run có mask, ở từng seed → (giá trị từng seed, lần rút × seed); seed không có run → NaN."""
    point, boot = [], []
    for v, m in zip(vals, masks):
        v, m = np.asarray(v, dtype=float), np.asarray(m, dtype=bool)
        point.append(float(np.percentile(v[m], q)) if m.any() else math.nan)
        boot.append(wquantile(v[m], W[:, idx[m]], q))
    return np.array(point), np.stack(boot, 1)


def iqr(vals, masks, idx, W):
    (p75, b75), (p25, b25) = quantile(vals, masks, idx, W, 75), quantile(vals, masks, idx, W, 25)
    return p75 - p25, b75 - b25


def summary(point, boot):
    """P4-D10: trung bình ± độ lệch chuẩn (ddof 1) qua seed, chỉ khi xác định ở mọi seed; CI percentile 95% của trung bình qua seed.

    Lần rút có seed không xác định bị bỏ; bỏ > 5% số lần rút → không báo CI.
    """
    point = np.asarray(point, dtype=float)
    ok = ~np.isnan(point)
    out = {"n_seeds_defined": int(ok.sum()), **{f"s{i}": None if math.isnan(x) else float(x) for i, x in enumerate(point)},
           "mean": None, "sd": None, "lo": None, "hi": None, "boot_dropped": None}
    if not ok.all():
        return out
    out.update(mean=float(point.mean()), sd=float(point.std(ddof=1)) if len(point) > 1 else None)
    if boot is not None:
        keep = ~np.isnan(boot).any(1)
        out["boot_dropped"] = int((~keep).sum())
        if out["boot_dropped"] <= 0.05 * len(boot):
            out["lo"], out["hi"] = (float(x) for x in np.percentile(boot[keep].mean(1), [2.5, 97.5]))
    return out


def clopper_pearson(x, n, level=0.95):
    """CI chính xác của tỷ lệ x/n; x = 0 → cận dưới 0, x = n → cận trên 1 (P4-D10)."""
    from scipy.stats import beta
    a = (1 - level) / 2
    return (0.0 if x == 0 else float(beta.ppf(a, x, n - x + 1)), 1.0 if x == n else float(beta.ppf(1 - a, x + 1, n - x)))


def sign_matrix(n_tasks, perms=None, seed=0):
    """Ma trận dấu ±1 (perms × task) cho kiểm định hoán vị đổi dấu, numpy.random.default_rng(seed), dùng chung mọi so sánh (P4-D11)."""
    perms = perms or PERMS
    return np.random.default_rng(seed).integers(0, 2, size=(perms, n_tasks), dtype=np.int8) * 2 - 1


def perm_test(D, E, chunk=10_000):
    """Phần B §6: thống kê Σ_t D_t; p hai phía = (1 + #{|T*| ≥ |T_obs|}) / (N + 1), so sau khi làm tròn 9 chữ số → (thống kê, p)."""
    D = np.asarray(D, dtype=float)
    obs, hits = round(abs(float(D.sum())), 9), 0
    for i in range(0, len(E), chunk):
        hits += int((np.round(np.abs(E[i:i + chunk].astype(np.float64) @ D), 9) >= obs).sum())
    return float(D.sum()), (1 + hits) / (len(E) + 1)


def holm(ps):
    """p hiệu chỉnh Holm, cùng thứ tự với đầu vào: p(i) = max_{j ≤ i} min(1, (m − j + 1) · p(j)) trên p sắp tăng dần."""
    out, run = [0.0] * len(ps), 0.0
    for j, i in enumerate(sorted(range(len(ps)), key=lambda i: ps[i])):
        run = max(run, min(1.0, (len(ps) - j) * ps[i]))
        out[i] = run
    return out


def expected_pfa(n, alpha):
    """P4-D18: 1 − r/(n+1) với r = ⌈(n+1)(1−α)⌉ (làm tròn 9 chữ số như detect.conformal_threshold); r > n (h = +∞) → 0."""
    r = math.ceil(round((n + 1) * (1 - alpha), 9))
    return 0.0 if r > n else 1 - r / (n + 1)


def oracle_threshold(pairs, tasks, failed, beta):
    """P4-D19: ngưỡng nhỏ nhất trong các cặp (M_i, U_i) của run S cộng (+∞, 1) mà PFA theo trọng số task ≤ β → (ngưỡng, PFA đạt).

    Run lỗi (failed[i]) luôn tính là có báo động (P4-D8) và không làm ứng viên.
    """
    if not tasks:
        raise ValueError("không có run S để đặt ngưỡng oracle")
    per = {t: tasks.count(t) for t in set(tasks)}
    alarmed = dict(per)  # ngưỡng thấp hơn mọi cặp: mọi run S đều báo động
    pfa = lambda: sum(alarmed[t] / per[t] for t in per) / len(per)
    for pair, t in sorted((p, t) for p, t, f in zip(pairs, tasks, failed) if not f):
        alarmed[t] -= 1  # ngưỡng = pair: run này (và mọi run có cặp nhỏ hơn) không còn báo động
        if pfa() <= beta:
            return tuple(pair), pfa()
    return (math.inf, 1.0), pfa()
```

- [ ] **Bước 4: Chạy test, thấy pass.**
  - Run: `python -m pytest -q tests/test_metrics.py`
  - Expected: 10 passed.

- [ ] **Bước 5: Commit:** `feat(p4): hàm metric thuần (bootstrap theo task, phân vị có trọng số, hoán vị, Holm, oracle)`.

### Task 3: `qcd/p4.py` phần 1 — biến thể M1, `ablate tune`, `ablate final`

**Files:** Create `qcd/p4.py` (phần đầu), `tests/test_p4.py` (phần đầu).

**Interfaces:**
- Consumes: Task 1; `p3.tune_block`, `p3.method_stats`, `p3.select_all`, `p3.tables`, `p3.read_preds`, `p3.tripwire`, `p3.write_run`, `p3._prev`.
- Produces:
  - `DROP: dict[str, tuple]`, `VARIANTS = ("A1", "A2", "A3", "A1e", "A1t", "M1k")`;
  - `variant_runs(runs, v) -> list[dict]`;
  - `ablate_tune(runs, inputs, workdir, results_root=…, variants=VARIANTS) -> Path` (run `results/p4-ablate-tune/…`);
  - `ablate_final(tune_run, runs, inputs, workdir, results_root=…) -> Path` (run `results/p4-ablate-final/…`; `predictions.parquet` cùng schema P3, cột `method` = ID biến thể).

- [ ] **Bước 1: Viết test fail** — tạo `tests/test_p4.py`:

```python
"""P4 phần train trên dữ liệu tổng hợp (design P4 §9): biến thể M1, vai trò fold và danh sách trắng của RQ3, chạy trọn ablate và rq3."""
import json

import numpy as np
import pandas as pd
import pytest

from qcd import p3, p4
from qcd.features import FEATURES, FEATURES_AEDIT, FEATURES_ATEST
from test_p3 import _runs


@pytest.fixture(scope="module")
def runs():
    return _runs()


@pytest.fixture
def two_configs(monkeypatch):
    real = p3.configs
    monkeypatch.setattr(p3, "configs", lambda m: real(m)[:2])


def _spy(monkeypatch):
    seen, real = [], p3.method_stats

    def spy(method, cfgs, train, score, *a, **kw):
        seen.append((train, score))
        return real(method, cfgs, train, score, *a, **kw)

    monkeypatch.setattr(p3, "method_stats", spy)
    return seen


def test_variant_columns_follow_drop_lists_and_keep_originals(runs):
    r0 = {**runs[0], "X": np.tile(np.arange(len(FEATURES), dtype=float), (5, 1))}  # cột i mang giá trị i
    for v, width in (("A1", 22), ("A2", 31), ("A3", 45), ("A1e", 30), ("A1t", 41), ("M1k", 50)):
        X = p4.variant_runs([r0], v)[0]["X"]
        assert X.shape == (5, width)
        assert [FEATURES[int(i)] for i in X[0, :min(width, len(FEATURES))]] == [f for f in FEATURES if f not in p4.DROP[v]]
    assert p4.variant_runs([r0], "M1k")[0]["X"][:, -1].tolist() == [1, 2, 3, 4, 5]
    assert r0["X"].shape == (5, 49) and set(p4.DROP["A1"]) == set(FEATURES_AEDIT) | set(FEATURES_ATEST)


def test_ablate_tune_and_final_end_to_end(runs, tmp_path, two_configs, monkeypatch):
    seen = _spy(monkeypatch)
    work, res = tmp_path / "work", tmp_path / "results"
    t1 = p4.ablate_tune(runs, {"x": "1"}, work, res, variants=("A1", "M1k"))
    tab, prm = pd.read_csv(t1 / "table.csv"), json.loads((t1 / "params.json").read_text(encoding="utf-8"))
    assert len(tab) == 2 * 15 * 2 and set(tab.method) == {"A1", "M1k"} and set(prm["selected"]) == {"A1", "M1k"}  # hàng đã đổi nhãn
    assert {train[0]["X"].shape[1] for train, _ in seen} == {22, 50}
    seen.clear()
    fin = p4.ablate_final(t1, runs, {"x": "1"}, work, res)
    for train, score in seen:  # fit trên 3 fold train, chấm fold hiệu chỉnh + fold test
        tf, sf = {r["fold"] for r in train}, {r["fold"] for r in score}
        assert len(tf) == 3 and len(sf) == 2 and not tf & sf and {r["pop"] for r in train} <= {"S", "F+"}
    tab, prm = pd.read_csv(fin / "table.csv"), json.loads((fin / "params.json").read_text(encoding="utf-8"))
    assert (tab.section == "threshold").sum() == 2 * 5 * 5 * 4 * 2 and (tab.section == "fit").sum() == 2 * 5 * 5
    path = prm["outputs"] + "/predictions.parquet"
    pred = pd.read_parquet(path)
    assert not p3.LABELS & set(pred.columns) and set(pred.method) == {"A1", "M1k"} and pred.margins.notna().all()
    assert p3.sha256(path) == prm["outputs_sha256"]["predictions.parquet"] and isinstance(prm["stop_i_trigger"], list)
```

- [ ] **Bước 2: Chạy test, thấy fail.**
  - Run: `python -m pytest -q tests/test_p4.py`
  - Expected: FAIL với `ImportError: cannot import name 'p4' from 'qcd'`.

- [ ] **Bước 3: Viết code** — tạo `qcd/p4.py`:

```python
"""P4 phần train — biến thể M1 (ablation, thêm chỉ số bước k) và RQ3 leave-one-scaffold-out. Không tính metric nào.

Thiết kế: docs/2026-10-22-p4-design/design.md (quyết định #18) §4.2–§4.4; amendment 2 của Phần B.
  python -I -X utf8 qcd/p4.py ablate tune
  python -I -X utf8 qcd/p4.py ablate final --tune results/p4-ablate-tune/<run>
  python -I -X utf8 qcd/p4.py rq3
Dùng lại các khối của p3.py, nên biến thể và RQ3 đi qua đúng thủ tục tune, fit và hiệu chỉnh của M1.
"""
import argparse
import json
import math
import os
import pathlib
import sys
import time
from collections import defaultdict

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from qcd import p3
from qcd.detect import outer_roles
from qcd.features import FEATURES, FEATURES_AEDIT, FEATURES_ATEST, FEATURES_P, FEATURES_R

DROP = {"A1": FEATURES_AEDIT + FEATURES_ATEST, "A2": FEATURES_P, "A3": FEATURES_R, "A1e": FEATURES_AEDIT, "A1t": FEATURES_ATEST, "M1k": ()}
VARIANTS = tuple(DROP)  # P4-D1


def variant_runs(runs, v):
    """Bản sao run với X của biến thể v (P4-D1): bỏ cột theo DROP[v], giữ thứ tự FEATURES; M1k thêm cột k = 1..T. Run gốc không đổi."""
    keep = [i for i, f in enumerate(FEATURES) if f not in DROP[v]]
    out = []
    for r in runs:
        X = r["X"][:, keep]
        if v == "M1k":
            X = np.column_stack([X, np.arange(1, len(X) + 1, dtype=float)])
        out.append({**r, "X": X})
    return out


def _cache(workdir, inputs, start):
    """D10 của P3: chỉ dùng cache khi cây sạch; khóa theo cây qcd/ và đầu vào."""
    return None if start[1] else pathlib.Path(workdir, "cache-" + p3._key(p3._git("rev-parse", "HEAD:qcd"), inputs))


def _cached(f, compute):
    if f is not None and f.exists():
        return json.loads(f.read_text(encoding="utf-8"))
    out = compute()
    if f is not None:
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(out), encoding="utf-8")
    return out


def ablate_tune(runs, inputs, workdir, results_root=p3.ROOT / "results", variants=VARIANTS):
    """T1 (§4.2): mỗi biến thể × cặp fold train qua p3.tune_block("M1", …), đổi nhãn hàng thành ID biến thể, chọn cấu hình theo outer."""
    started, start = p3._now(), p3._git_state()
    cache, rows, failed, seconds = _cache(workdir, inputs, start), [], {}, {}
    for v in variants:
        vr, t0, failed[v] = variant_runs(runs, v), time.perf_counter(), {"S": 0, "F+": 0}
        for pair, ks in sorted(p3.splits().items()):
            f = cache / f"{v}-{pair[0]}{pair[1]}.json" if cache else None
            out = _cached(f, lambda: p3.tune_block("M1", vr, pair, ks))
            rows += [{**r, "method": v} for r in out["rows"]]
            for pop, n in out["failed_runs"].items():
                failed[v][pop] += n
        seconds[v] = round(time.perf_counter() - t0, 1)
    params = {"variants": list(variants), "drop": {v: list(DROP[v]) for v in variants}, "configs": p3.configs("M1"),
              "selected": p3.select_all(rows), "failed_runs": failed, "seconds": seconds, "inputs_sha256": inputs,
              "cache": str(cache) if cache else None}
    return p3.write_run("p4-ablate-tune", rows, params, started, results_root, start=start)


def ablate_final(tune_run, runs, inputs, workdir, results_root=p3.ROOT / "results"):
    """T2 (§4.3): train lại mỗi biến thể × outer × 5 seed; chấm fold hiệu chỉnh + fold test; ngưỡng và điểm dừng (i) như P3 (P4-D2)."""
    import pandas as pd
    started, start = p3._now(), p3._git_state()
    prev = p3._prev(tune_run, inputs)
    if "variants" not in prev:
        raise SystemExit(f"{tune_run}: không phải run ablate tune")
    sha = {f"{tune_run}/{n}": p3.sha256(pathlib.Path(tune_run) / n) for n in ("params.json", "table.csv")}
    out_dir = p3._new_dir(workdir, "ablate-final-{}")
    preds, prows, rows, failed, cfgs = {}, [], [], defaultdict(int), p3.configs("M1")
    for v in prev["variants"]:
        vr = variant_runs(runs, v)
        for k in range(5):
            roles = outer_roles(k)
            cal, test = p3.pick(vr, (roles["cal"],), ("S",)), p3.pick(vr, (k,), ("S", "F+", "F0"))
            res = p3.method_stats("M1", [cfgs[prev["selected"][v][str(k)]]], p3.pick(vr, roles["train"]), cal + test, p3.SEEDS)
            for s in p3.SEEDS:
                out = res[(0, s)]
                for role, rs in (("cal S", cal), ("test S", [r for r in test if r["pop"] == "S"]),
                                 ("test F+", [r for r in test if r["pop"] == "F+"]), ("test F0", [r for r in test if r["pop"] == "F0"])):
                    failed[f"{v} {role}"] += p3.tripwire(v, role, {r["traj_id"]: out["stats"][r["traj_id"]] for r in rs})
                preds[(v, s, k)] = out["stats"]
                for role, rs in (("cal", cal), ("test", test)):
                    for r in rs:
                        st = out["stats"][r["traj_id"]]
                        prows.append({"method": v, "seed": s, "outer": k, "role": role, "traj_id": r["traj_id"], "failed": st is None,
                                      "stats": None if st is None else [float(x) for x in st],
                                      "margins": [float(x) for x in out["margins"][r["traj_id"]]]})
                rows += [{"section": "fit", "method": v, "outer": k, "seed": s, "param": p, "value": json.dumps(x, default=str)}
                         for p, x in out["fit"].items()]
    tab = p3.tables(preds, runs)
    pred_path = out_dir / "predictions.parquet"
    pd.DataFrame(prows).to_parquet(pred_path, index=False)
    if p3.tables(p3.read_preds(pred_path), runs) != tab:
        raise RuntimeError("tự kiểm D15: tính lại từ predictions.parquet không khớp kết quả trong bộ nhớ")
    th = [r for r in tab if r["section"] == "threshold"]
    trigger = [r for r in tab if r["section"] == "stop_i" and r["seed"] == 0 and r["status"] == "trigger"]
    params = {"tune_run": str(tune_run), "variants": prev["variants"],
              "selected": {v: {str(k): cfgs[prev["selected"][v][str(k)]] for k in range(5)} for v in prev["variants"]},
              "inputs_sha256": {**inputs, **sha}, "outputs": str(out_dir), "outputs_sha256": {"predictions.parquet": p3.sha256(pred_path)},
              "failed_runs": dict(failed), "h_inf": {w: sum(r["inf_reason"] == w for r in th) for w in ("few", "failed")},
              "h_zero": sum(r["h"] == 0 for r in th),
              "stop_i_trigger": [f"{r['method']} {r['scaffold']} alpha={r['alpha']}" for r in trigger]}
    return p3.write_run("p4-ablate-final", tab + rows, params, started, results_root, start=start)
```

- [ ] **Bước 4: Chạy test, thấy pass.**
  - Run: `python -m pytest -q tests/test_p4.py`
  - Expected: 2 passed, khoảng 20 s.

- [ ] **Bước 5: Commit:** `feat(p4): biến thể M1 (ablation, thêm k) với ablate tune và ablate final`.

### Task 4: `qcd/p4.py` phần 2 — RQ3 và CLI

**Files:** Modify `qcd/p4.py` (thêm cuối file), `tests/test_p4.py` (thêm cuối file).

**Interfaces:**
- Consumes: Task 3.
- Produces:
  - `rq3_roles(k, t) -> {"tune": (f, f), "cal": (f, f), "test": k, "src": tuple}`;
  - `allowed(rs, folds, agents, pops, what) -> rs` (ValueError khi có run ngoài danh sách trắng);
  - `rq3_tune(runs, k, t) -> (rows, config_id)`;
  - `rq3(runs, inputs, workdir, results_root=…, targets=AGENTS) -> Path` (run `results/p4-rq3/…`; `predictions.parquet` có cột `target`, `role` ∈ {`src_cal`, `tgt_cal`, `test`});
  - `read_rq3(path) -> {(target, seed, outer, role): {traj_id: list | None}}`;
  - `main(argv=None)`.

- [ ] **Bước 1: Viết test fail** — thêm vào cuối `tests/test_p4.py`:

```python
def test_rq3_roles_partition_folds_and_exclude_target():
    for k in range(5):
        for t in p3.AGENTS:
            ro = p4.rq3_roles(k, t)
            assert sorted([*ro["tune"], *ro["cal"], ro["test"]]) == list(range(5)) and t not in ro["src"] and len(ro["src"]) == 3
    assert p4.rq3_roles(0, "OpenHands")["tune"] == (3, 4) and p4.rq3_roles(0, "OpenHands")["cal"] == (1, 2)


def test_allowed_rejects_runs_outside_whitelist(runs):
    ok = [r for r in runs if r["fold"] == 1 and r["agent"] == "OpenHands" and r["pop"] == "S"]
    assert p4.allowed(ok, (1,), ("OpenHands",), ("S",), "x") == ok
    for bad in ([r for r in runs if r["fold"] == 0], [r for r in runs if r["agent"] == "Terminus2"], [r for r in runs if r["pop"] == "F+"]):
        with pytest.raises(ValueError, match="danh sách trắng"):
            p4.allowed(ok + bad[:1], (1,), ("OpenHands",), ("S",), "x")


def test_rq3_keeps_target_and_test_folds_out_of_fitting(runs, tmp_path, two_configs, monkeypatch):
    seen = _spy(monkeypatch)
    res = p4.rq3(runs, {"x": "1"}, tmp_path / "work", tmp_path / "results", targets=("OpenHands", "Terminus2"))
    for train, score in seen:  # tune: fit 1 fold, chấm fold kia; final: fit 2 fold tune, chấm 2 fold hiệu chỉnh + fold test
        tf, sf = {r["fold"] for r in train}, {r["fold"] for r in score}
        assert not tf & sf and len(tf | sf) in (2, 5) and {r["pop"] for r in train} <= {"S", "F+"}
        assert len({r["agent"] for r in train}) == 3  # chỉ 3 scaffold nguồn
    prm = json.loads((res / "params.json").read_text(encoding="utf-8"))
    assert set(prm["selected"]) == {f"{k}:{t}" for k in range(5) for t in ("OpenHands", "Terminus2")}
    pr = p4.read_rq3(prm["outputs"] + "/predictions.parquet")
    assert len(pr) == 2 * 5 * 5 * 3  # (đích, seed, outer, vai trò): không ghi đè dù run S nguồn có ở 2 đích
    for (t, s, k, role), d in pr.items():
        rs = [r for r in runs if r["traj_id"] in d]
        if role == "test":
            assert {r["agent"] for r in rs} == {t} and {r["fold"] for r in rs} == {k}
        else:
            assert {r["pop"] for r in rs} == {"S"} and {r["fold"] for r in rs} <= set(p4.rq3_roles(k, t)["cal"])
            assert ({r["agent"] for r in rs} == {t}) == (role == "tgt_cal")
    src = {t: set(pr[(t, 0, 0, "src_cal")]) for t in ("OpenHands", "Terminus2")}
    assert src["OpenHands"] & src["Terminus2"]


def test_main_rejects_incomplete_commands():
    for argv in (["ablate"], ["ablate", "final"], ["rq3", "tune"]):
        with pytest.raises(SystemExit):
            p4.main(argv)
```

- [ ] **Bước 2: Chạy test, thấy fail.**
  - Run: `python -m pytest -q tests/test_p4.py`
  - Expected: FAIL với `AttributeError: module 'qcd.p4' has no attribute 'rq3_roles'`.

- [ ] **Bước 3: Viết code** — thêm vào cuối `qcd/p4.py`:

```python
def rq3_roles(k, t):
    """P4-D5: fold tune, fold hiệu chỉnh, fold test và 3 scaffold nguồn của (fold test k, scaffold đích t)."""
    return {"tune": ((k + 3) % 5, (k + 4) % 5), "cal": ((k + 1) % 5, (k + 2) % 5), "test": k, "src": tuple(a for a in p3.AGENTS if a != t)}


def allowed(rs, folds, agents, pops, what):
    """P4-D5: danh sách trắng theo fold, scaffold và quần thể; vi phạm → ValueError (guard của p3 chỉ là danh sách đen)."""
    bad = [r["traj_id"] for r in rs if r["fold"] not in folds or r["agent"] not in agents or r["pop"] not in pops]
    if bad:
        raise ValueError(f"RQ3 {what}: {len(bad)} run ngoài danh sách trắng (P4-D5), ví dụ {bad[0]}")
    return rs


def rq3_tune(runs, k, t):
    """P4-D6: inner CV 2 fold trên fold tune, chỉ run S ∪ F⁺ của scaffold nguồn → (hàng tune, config_id)."""
    ro = rq3_roles(k, t)
    src = allowed([r for r in runs if r["agent"] in ro["src"] and r["fold"] in ro["tune"] and r["pop"] in ("S", "F+")],
                  ro["tune"], ro["src"], ("S", "F+"), "tune")
    a, b = ro["tune"]
    rows = []
    for fit_fold, val_fold in ((a, b), (b, a)):
        rows += [{**r, "method": "M1", "target": t} for r in p3.tune_block("M1", src, (fit_fold,), [(k, val_fold)])["rows"]]
    by = defaultdict(list)
    for r in rows:
        by[r["config_id"]].append(r["objective"])
    return rows, p3.select(by)


def rq3(runs, inputs, workdir, results_root=p3.ROOT / "results", targets=p3.AGENTS):
    """T3 (§4.4): mỗi (k, t) tune, fit 5 seed trên fold tune của scaffold nguồn, chấm 3 vai trò; ngưỡng tính ở E1 (P4-D7)."""
    import pandas as pd
    started, start = p3._now(), p3._git_state()
    cache, cfgs, out_dir = _cache(workdir, inputs, start), p3.configs("M1"), p3._new_dir(workdir, "rq3-{}")
    rows, prows, selected, failed, seconds = [], [], {}, defaultdict(int), {}
    for k in range(5):
        for t in targets:
            t0, ro = time.perf_counter(), rq3_roles(k, t)
            f = cache / f"rq3-{k}-{t}.json" if cache else None
            tune_rows, cid = _cached(f, lambda: rq3_tune(runs, k, t))
            rows += [{"section": "tune", **r} for r in tune_rows]
            selected[f"{k}:{t}"] = cid
            fit = allowed([r for r in runs if r["agent"] in ro["src"] and r["fold"] in ro["tune"] and r["pop"] in ("S", "F+")],
                          ro["tune"], ro["src"], ("S", "F+"), "fit")
            parts = {"src_cal": allowed([r for r in runs if r["agent"] in ro["src"] and r["fold"] in ro["cal"] and r["pop"] == "S"],
                                        ro["cal"], ro["src"], ("S",), "src_cal"),
                     "tgt_cal": allowed([r for r in runs if r["agent"] == t and r["fold"] in ro["cal"] and r["pop"] == "S"],
                                        ro["cal"], (t,), ("S",), "tgt_cal"),
                     "test": [r for r in runs if r["agent"] == t and r["fold"] == k]}
            res = p3.method_stats("M1", [cfgs[cid]], fit, [r for rs in parts.values() for r in rs], p3.SEEDS)
            for s in p3.SEEDS:
                out = res[(0, s)]
                for role, rs in parts.items():
                    failed[f"{t} {role}"] += p3.tripwire("M1", f"rq3 {k} {t} {role}", {r["traj_id"]: out["stats"][r["traj_id"]] for r in rs})
                    for r in rs:
                        st = out["stats"][r["traj_id"]]
                        prows.append({"target": t, "seed": s, "outer": k, "role": role, "traj_id": r["traj_id"], "failed": st is None,
                                      "stats": None if st is None else [float(x) for x in st]})
                rows += [{"section": "fit", "target": t, "outer": k, "seed": s, "param": p, "value": json.dumps(x, default=str)}
                         for p, x in out["fit"].items()]
            seconds[f"{k}:{t}"] = round(time.perf_counter() - t0, 1)
    pred_path = out_dir / "predictions.parquet"
    pd.DataFrame(prows).to_parquet(pred_path, index=False)
    params = {"targets": list(targets), "configs": cfgs, "selected": selected, "selected_config": {key: cfgs[i] for key, i in selected.items()},
              "inputs_sha256": inputs, "outputs": str(out_dir), "outputs_sha256": {"predictions.parquet": p3.sha256(pred_path)},
              "failed_runs": dict(failed), "seconds": seconds, "cache": str(cache) if cache else None}
    return p3.write_run("p4-rq3", rows, params, started, results_root, start=start)


def read_rq3(path):
    """Dự đoán RQ3 → {(đích, seed, outer, vai trò): {traj_id: list | None}}. Không dùng p3.read_preds: một run S nguồn có ở 3 đích (§4.4)."""
    import pandas as pd
    out = defaultdict(dict)
    for r in pd.read_parquet(path, columns=["target", "seed", "outer", "role", "traj_id", "stats"]).itertuples(index=False):
        out[(r.target, int(r.seed), int(r.outer), r.role)][r.traj_id] = None if r.stats is None else [float(x) for x in r.stats]
    return dict(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="P4 phần train (design P4 §4.2–§4.4).")
    ap.add_argument("cmd", choices=("ablate", "rq3"))
    ap.add_argument("step", nargs="?", choices=("tune", "final"))
    ap.add_argument("--tune", help="run ablate tune (bắt buộc với ablate final)")
    ap.add_argument("--processed", default=str(p3.PROCESSED))
    a = ap.parse_args(argv)
    if (a.cmd == "ablate") != bool(a.step) or (a.step == "final") != bool(a.tune):
        ap.error("ablate tune | ablate final --tune <run> | rq3")
    if p3._git_state()[1]:
        raise SystemExit("qcd/ có thay đổi chưa commit: commit trước rồi mới chạy (CLAUDE.md §12)")
    runs, inputs, work = p3.load(a.processed), p3.input_hashes(a.processed), pathlib.Path(a.processed, "p4")
    if a.cmd == "rq3":
        print(rq3(runs, inputs, work))
    elif a.step == "tune":
        print(ablate_tune(runs, inputs, work))
    else:
        res = ablate_final(a.tune, runs, inputs, work)
        print(res)
        if json.loads((res / "params.json").read_text(encoding="utf-8"))["stop_i_trigger"]:
            raise SystemExit(p3.EXIT_STOP_I)  # P4-D2: debug lỗi code như amendment 1 E1.7


if __name__ == "__main__":
    main()
```

- [ ] **Bước 4: Chạy test, thấy pass.**
  - Run: `python -m pytest -q tests/test_p4.py`
  - Expected: 6 passed, khoảng 40 s.

- [ ] **Bước 5: Commit:** `feat(p4): RQ3 leave-one-scaffold-out (tune, fit, chấm 3 vai trò) và CLI`.

### Task 5: `qcd/p4_eval.py` phần 1 — nạp, tự kiểm, báo động, metric chính, kiểm định

**Files:** Create `qcd/p4_eval.py` (phần đầu), `tests/test_p4_eval.py` (phần đầu).

**Interfaces:**
- Consumes: Task 2, 4.
- Produces:
  - hằng số `P3_METHODS`, `RQ2`, `BASE`, `CUSUM`, `RQ1`, `B1P = "B1'"`, `G3`, `SCOPES`, `DS`, `RQ3_N`, `RQ3_DRAWS`, `RQ3_USED`, `LATENCY_TOL`, `F_ALL`, `FAAP`, `FAAP_AG`, `FAAP_MO`;
  - `load_runs(processed) -> (DataFrame mọi dòng, list run include)`; `pred_path(run, prm)`; `recorded_thresholds(run)`; `fit_params(run, param="pi")`;
  - `thresholds(preds, runs, methods) -> {(m, s, k, scaffold, α): ((h, u), n, lý do)}`; `read_lists(path, column, methods, role=None)`;
  - `Runs(runs)` (mảng thuộc tính, `scope(name)`); `outcomes(R, subset, stats_of, thr_of, seed, hat=None) -> (a, fail, τ̂)`; `b3_hat(channels)`;
  - `cell(R, mask)`; `row(...)`; `s_rows(...)`; `f_rows(...)`;
  - `main_section(R, OUT)`, `f1_section(R, OUT)`, `expected_section(runs, TH)`, `perm_section(R, OUT)` → list hàng.

- [ ] **Bước 1: Viết test fail** — tạo `tests/test_p4_eval.py`:

```python
"""P4 phần đánh giá trên dữ liệu tổng hợp (design P4 §9): mã hóa báo động, τ̂ của B3, ghép FaaP, tự kiểm, và E1 chạy trọn."""
import json
import math
import shutil

import numpy as np
import pandas as pd
import pytest

from qcd import metrics, p3, p4, p4_eval
from qcd.detect import first_alarm, tie_u
from test_p3 import _runs


def test_outcomes_encode_failed_runs_and_b1p():
    runs = [{"traj_id": "s", "pop": "S", "fold": 0}, {"traj_id": "f", "pop": "F+", "fold": 0}, {"traj_id": "x", "pop": "F+", "fold": 0}]
    R = p4_eval.Runs([{**r, "agent": "OpenHands", "bench": "TB", "task_name": "t", "tau": 1, "T": 3, "verified": False, "G": frozenset()}
                      for r in runs])
    stats = {"s": None, "f": None, "x": [0.0, 0.5, 2.0]}
    a, fail, _ = p4_eval.outcomes(R, R.runs, lambda r: stats[r["traj_id"]], lambda r: (1.0, 0.5), 0)
    assert fail.tolist() == [True, True, False] and a.tolist() == [0, 0, 3]
    assert p4_eval.outcomes(R, R.runs, lambda r: stats[r["traj_id"]], lambda r: None, 0)[0].tolist() == [0, 0, 3]  # B1′: s_k ≥ 1
    cs = p4_eval.cell(R, R.pop == "S")
    assert p4_eval.s_rows("m", "M", "all", 0.1, [(a, fail, a)] * 2, R, cs, names=("pfa_run",))[0]["mean"] == 1.0  # S lỗi = có báo động
    cf = p4_eval.cell(R, R.pop == "F+")
    row = p4_eval.f_rows("m", "M", "all", 0.1, [(a, fail, a)] * 2, R, cf, names=("missed",))[0]
    assert row["mean"] == 0.5  # F⁺ lỗi = bỏ lỡ


def test_b3_hat_uses_channel_at_max_and_lowest_index_on_tie():
    hat = p4_eval.b3_hat({"r": [[0.0, 1.0, 2.0, 0.0], [0.0, 0.0, 3.0, 1.0]], "t": [[0.0, 2.0], [0.0, 2.0]]})
    assert hat({"traj_id": "r"}, None, 3) == 3  # kênh 1 đạt max (3 > 2): τ̂ = 1 + bước 0 cuối trước báo động = 3
    assert hat({"traj_id": "t"}, None, 2) == 2 and p4_eval.b3_hat({"t": [[0.0, 2.0], [1.0, 2.0]]})({"traj_id": "t"}, None, 2) == 2
```

- [ ] **Bước 2: Chạy test, thấy fail.**
  - Run: `python -m pytest -q tests/test_p4_eval.py`
  - Expected: FAIL với `ImportError: cannot import name 'p4_eval' from 'qcd'`.

- [ ] **Bước 3: Viết code** — tạo `qcd/p4_eval.py`:

```python
"""P4 phần đánh giá — E1 `evaluate` (metric trên fold test, kiểm định, độ nhạy, F1, RQ3, PFA khớp nhau) và E2 `latency`.

Thiết kế: docs/2026-10-22-p4-design/design.md (quyết định #18) §4.5–§4.6, P4-D3–D19; amendment 2 của Phần B.
  python -I -X utf8 qcd/p4_eval.py evaluate --p3-final results/p3-final/<run> --ablate-final results/p4-ablate-final/<run> --rq3 results/p4-rq3/<run>
  python -I -X utf8 qcd/p4_eval.py latency --p3-final results/p3-final/<run> [--note "..."]
`evaluate` chỉ in đường dẫn run, không in metric nào trước khi ghi xong mọi section (§4.1).
"""
import argparse
import json
import math
import os
import pathlib
import random
import sys
import time
from collections import defaultdict

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from qcd import metrics, p3, p4
from qcd.detect import conformal_threshold, first_alarm, tau_hat, tie_u

P3_METHODS = p3.METHODS
RQ2 = ("M1", "M2", "B0", "B1", "B2", "B3", "B4")  # độ nhạy và PFA khớp nhau (P4-D12, P4-D19)
BASE = ("B0", "B1", "B2", "B3", "B4")
CUSUM = ("M1", "M2", "B2", "B3")  # định vị và F1 (P4-D9)
RQ1 = ("A1", "A2", "A3", "A4")
B1P = "B1'"
G3 = ("OpenHands", "SWE-agent", "Terminus2")
SCOPES = ("all", *p3.AGENTS, "SWE", "TB", "verified")
DS, RQ3_N, RQ3_DRAWS, LATENCY_TOL = (0, 1, 3, 5, 10), (20, 50, 100, 200, 500), 20, 1e-6
RQ3_USED = {"OpenHands": [20, 50, 100], "SWE-agent": [20], "Terminus2": [20], "mini-SWE-agent": [20, 50]}  # P4-D7, theo p2-design-stats
F_ALL = ("detect", "premature", "missed", *(f"detect_within_{d}" for d in DS), "last_step", "edd_median", "edd_mean", "edd_iqr",
         "remain_median", "remain_mean", "remain_iqr")
FAAP = p3.ROOT / "data" / "raw" / "faap" / "ea0a3af" / "data" / "traj_data_v2_all89tasks.json"
FAAP_AG = {"miniswe": "mini-SWE-agent", "openhands": "OpenHands", "terminus2": "Terminus2"}
FAAP_MO = {"claude": ["Anthropic/Claude-Sonnet-4-20250514-Thinking"], "deepseek-v3.2": ["DeepSeek/DeepSeek-V3.2", "DeepSeek/DeepSeekChat"],
           "gpt5": ["OpenAI/GPT-5"], "kimi": ["Moonshot/Kimi-K2-250905"], "qwen": ["Qwen/Qwen3-Coder-480B-A35B-Instruct"], "devstral": [],
           "gemini": []}  # bảng ánh xạ của docs/2026-10-20-p0-probe/scripts/faap_join.py


# ---------- nạp dữ liệu, tự kiểm ----------

def load_runs(processed=p3.PROCESSED):
    """§3.3: (bảng run mọi dòng, dùng cho ghép FaaP; list run `include` sắp theo traj_id)."""
    import pandas as pd
    df = pd.read_parquet(os.path.join(processed, "runs.parquet"), columns=["traj_id", "agent", "model", "bench", "task_name", "fold", "pop",
                                                                           "tau", "incorrect_steps", "verified", "step_count", "n_steps", "include"])
    runs = [{"traj_id": r.traj_id, "agent": r.agent, "bench": r.bench, "task_name": r.task_name, "fold": int(r.fold), "pop": r.pop,
             "tau": int(r.tau) if r.pop == "F+" else None, "T": int(r.n_steps), "verified": bool(r.verified),
             "G": frozenset(int(x) for x in (r.incorrect_steps if r.incorrect_steps is not None else ()))}
            for r in df[df["include"]].sort_values("traj_id").itertuples(index=False)]
    return df, runs


def _params(run):
    return json.loads((pathlib.Path(run) / "params.json").read_text(encoding="utf-8"))


def pred_path(run, prm):
    """P4-D15: sha256 của predictions.parquet phải khớp outputs_sha256 của run tạo ra nó."""
    path = pathlib.Path(prm["outputs"]) / "predictions.parquet"
    if p3.sha256(path) != prm["outputs_sha256"]["predictions.parquet"]:
        raise RuntimeError(f"{run}: sha256 của predictions.parquet không khớp params.json (P4-D15)")
    return path


def _table(run):
    """table.csv đọc dạng chuỗi: lý do "" không thành NaN, và float() đọc lại chính xác số đã ghi (P4-D15)."""
    import pandas as pd
    return pd.read_csv(pathlib.Path(run) / "table.csv", dtype=str, keep_default_na=False)


def recorded_thresholds(run):
    t = _table(run)
    return {(r.method, int(r.seed), int(float(r.outer)), r.scaffold, float(r.alpha)): ((float(r.h), float(r.u_h)), int(float(r.n)), r.inf_reason)
            for r in t[t["section"] == "threshold"].itertuples(index=False)}


def fit_params(run, param="pi"):
    """Section `fit` của table.csv → {(phương pháp, outer, seed): giá trị}."""
    t = _table(run)
    t = t[(t["section"] == "fit") & (t["param"] == param)]
    return {(r.method, int(float(r.outer)), int(r.seed)): json.loads(r.value) for r in t.itertuples(index=False)}


def thresholds(preds, runs, methods):
    """Ngưỡng (phương pháp, seed, outer, scaffold, α) → ((h, u_h), n, lý do), như p3.tables; chỉ đọc run S của fold hiệu chỉnh."""
    out = {}
    for (m, s, k), st in preds.items():
        if m in methods:
            cal = [r for r in runs if r["fold"] == (k + 1) % 5 and r["pop"] == "S"]
            for a in p3.AGENTS:
                for alpha in p3.ALPHAS:
                    out[(m, s, k, a, alpha)] = p3.calibrate([r for r in cal if r["agent"] == a], st, s, alpha, k)
    return out


def read_lists(path, column, methods, role=None):
    """Cột list của predictions.parquet (margins; channels là list các list) → {(phương pháp, seed, outer): {traj_id: list}}."""
    import pandas as pd
    filters = [("method", "in", list(methods))] + ([("role", "==", role)] if role else [])
    out = defaultdict(dict)
    for r in pd.read_parquet(path, columns=["method", "seed", "outer", "traj_id", column], filters=filters).itertuples(index=False):
        v = getattr(r, column)
        out[(r.method, int(r.seed), int(r.outer))][r.traj_id] = (None if v is None else [[float(y) for y in x] for x in v] if column == "channels"
                                                                  else [float(x) for x in v])
    return dict(out)


# ---------- báo động (P4-D8) ----------

class Runs:
    """Thuộc tính của run theo đúng thứ tự `runs`, dạng mảng numpy."""

    def __init__(self, runs):
        self.runs = runs
        col = lambda k, d=None: np.array([r[k] if r[k] is not None else d for r in runs])
        self.pop, self.agent, self.bench, self.task = col("pop"), col("agent"), col("bench"), col("task_name")
        self.tau, self.T, self.verified = col("tau", 0).astype(np.int64), col("T").astype(np.int64), col("verified").astype(bool)
        self.s0 = (self.pop == "S") & np.array([not r["G"] for r in runs])
        self.pos = {r["traj_id"]: i for i, r in enumerate(runs)}

    def scope(self, name):
        if name == "all":
            return np.ones(len(self.runs), bool)
        if name in ("SWE", "TB"):
            return self.bench == name
        if name == "verified":
            return self.verified
        return np.isin(self.agent, G3) if name == "G3" else self.agent == name


def outcomes(R, subset, stats_of, thr_of, seed, hat=None):
    """Báo động trên các run `subset` → (a, fail, τ̂) dài bằng R: a = báo động đầu tiên (0 = không), fail = run lỗi, τ̂ = 0 khi không tính.

    thr_of(r) = None: báo động là bước đầu tiên có s_k ≥ 1 (B1′, P4-D4). Run lỗi: S tính là có báo động, F⁺ là bỏ lỡ, F⁰ bị loại (ở caller).
    """
    a, fail, th = (np.zeros(len(R.runs), dtype) for dtype in (np.int64, bool, np.int64))
    for r in subset:
        i, st = R.pos[r["traj_id"]], stats_of(r)
        if st is None:
            fail[i] = True
            continue
        thr = thr_of(r)
        x = next((k for k, s in enumerate(st, 1) if s >= 1), None) if thr is None else first_alarm(st, tie_u(seed, r["traj_id"]), thr)
        a[i] = x or 0
        if x and hat:
            th[i] = hat(r, st, x)
    return a, fail, th


def b3_hat(channels):
    """D7 của P3: τ̂ của B3 tính trên CUSUM của kênh đạt max tại bước báo động; hòa → kênh có chỉ số nhỏ nhất."""
    def hat(r, st, x):
        ch = channels[r["traj_id"]]
        return tau_hat(ch[max(range(len(ch)), key=lambda c: (ch[c][x - 1], -c))], x)
    return hat


# ---------- metric (P4-D9, P4-D10) ----------

def cell(R, mask):
    """Run của (phạm vi, quần thể) và W theo danh sách task sắp theo tên, không phụ thuộc phương pháp hay seed (P4-D10)."""
    ix = np.flatnonzero(mask)
    names = sorted(set(R.task[ix].tolist()))
    pos = {t: i for i, t in enumerate(names)}
    return {"ix": ix, "idx": np.array([pos[t] for t in R.task[ix]], dtype=np.int64), "n": len(names),
            "W": metrics.boot_counts(len(names)) if names else None}


def row(section, method, scope, alpha, metric, point, boot=None, c=None, **extra):
    return {"section": section, "method": method, "scope": scope, "alpha": alpha, "metric": metric, **metrics.summary(point, boot),
            "n_runs": len(c["ix"]) if c else None, "n_tasks": c["n"] if c else None, **extra}


def s_rows(section, m, scope, alpha, O, R, c, names=("pfa_run", "pfa_task", "pfa_s0"), cp=False):
    """Trên S: PFA theo run, theo trọng số task, trên S0; cp: Clopper–Pearson từng seed (section `cp`)."""
    ix, idx, n, W = c["ix"], c["idx"], c["n"], c["W"]
    al = np.stack([((a > 0) | f)[ix] for a, f, _ in O]).astype(float)
    one, s0 = np.ones_like(al), R.s0[ix].astype(float)
    calc = {"pfa_run": lambda: metrics.ratio(al, one, idx, n, W), "pfa_task": lambda: metrics.task_mean(al, one, idx, n, W),
            "pfa_s0": lambda: metrics.ratio(al * s0, one * s0, idx, n, W)}
    rows = [row(section, m, scope, alpha, name, *calc[name](), c=c) for name in names]
    if cp:
        for s, x in enumerate(al):
            lo, hi = metrics.clopper_pearson(int(x.sum()), len(x))
            rows.append({"section": "cp", "method": m, "scope": scope, "alpha": alpha, "metric": "pfa_run", "seed": s,
                         "mean": float(x.mean()), "lo": lo, "hi": hi, "n_runs": len(x)})
    return rows


def f_rows(section, m, scope, alpha, O, R, c, names=F_ALL, loc=False, subset=None, suffix=""):
    """Trên F⁺ (hoặc tập con `subset` của F⁺): kết cục, phát hiện-trong-d, a = T, EDD, T − a; định vị nếu loc."""
    ix, idx, n, W = c["ix"], c["idx"], c["n"], c["W"]
    a, tau, T = np.stack([o[0][ix] for o in O]), R.tau[ix], R.T[ix]
    g = np.ones(len(ix), bool) if subset is None else subset[ix]
    det, pre, mis = (a > 0) & (a >= tau) & g, (a > 0) & (a < tau) & g, (a == 0) & g
    one = np.broadcast_to(g, a.shape).astype(float)
    calc = {"detect": lambda: metrics.ratio(det, one, idx, n, W), "premature": lambda: metrics.ratio(pre, one, idx, n, W),
            "missed": lambda: metrics.ratio(mis, one, idx, n, W), "last_step": lambda: metrics.ratio(det & (a == T), det, idx, n, W),
            **{f"detect_within_{d}": (lambda d=d: metrics.ratio(det & (a - tau <= d), one, idx, n, W)) for d in DS}}
    for name, v in (("edd", a - tau), ("remain", T - a)):
        calc.update({f"{name}_median": lambda v=v: metrics.quantile(v, det, idx, W, 50),
                     f"{name}_mean": lambda v=v: metrics.ratio(v * det, det, idx, n, W), f"{name}_iqr": lambda v=v: metrics.iqr(v, det, idx, W)})
    rows = [row(section, m, scope, alpha, name + suffix, *calc[name](), c=c) for name in names]
    if loc:
        th = np.stack([o[2][ix] for o in O])
        inG = np.array([[t in R.runs[i]["G"] for i, t in zip(ix, th_s)] for th_s in th])
        rows.append(row(section, m, scope, alpha, "loc_in_G", *metrics.ratio(det & inG, det, idx, n, W), c=c))
        rows += [row(section, m, scope, alpha, f"loc_within_{d}", *metrics.ratio(det & (np.abs(th - tau) <= d), det, idx, n, W), c=c) for d in (0, 1, 3)]
    return rows


def main_section(R, OUT):
    """§5 cho mọi phương pháp × α × phạm vi; EDD ghép cặp; F⁰; Clopper–Pearson."""
    rows, rq1 = [], ("M1", *RQ1, *(v for v in p4.VARIANTS if v not in RQ1))  # M1, A1–A4, A1e, A1t, M1k
    for scope in (*SCOPES, "G3"):
        sm = R.scope(scope)
        cs, cf, c0 = (cell(R, sm & (R.pop == p)) for p in ("S", "F+", "F0"))
        for m in (rq1 if scope == "G3" else (*RQ2, B1P, *rq1[1:])):
            for alpha in p3.ALPHAS:
                O = OUT[(m, alpha)]
                rows += s_rows("metric", m, scope, alpha, O, R, cs, cp=True) if cs["n"] else []
                rows += f_rows("metric", m, scope, alpha, O, R, cf, loc=m in CUSUM) if cf["n"] else []
                if c0["n"]:  # F⁰: run lỗi bị loại khỏi cả tử và mẫu (amendment 1 E2.3)
                    a, ok = np.stack([o[0][c0["ix"]] for o in O]), ~np.stack([o[1][c0["ix"]] for o in O])
                    rows.append(row("metric", m, scope, alpha, "f0_alarm", *metrics.ratio((a > 0) & ok, ok, c0["idx"], c0["n"], c0["W"]), c=c0))
        if scope in ("all", *p3.AGENTS) and cf["n"]:  # EDD ghép cặp: M1 so với từng baseline (amendment 2 E3.3)
            for b in BASE:
                for alpha in p3.ALPHAS:
                    both = [((am > 0) & (am >= R.tau) & (ab > 0) & (ab >= R.tau))[cf["ix"]] for (am, _, _), (ab, _, _) in zip(OUT[("M1", alpha)], OUT[(b, alpha)])]
                    diff = [(am - ab)[cf["ix"]] for (am, _, _), (ab, _, _) in zip(OUT[("M1", alpha)], OUT[(b, alpha)])]
                    rows.append(row("edd_paired", "M1", scope, alpha, "edd_diff_median", *metrics.quantile(np.stack(diff), np.stack(both), cf["idx"],
                                                                                                          cf["W"], 50), c=cf, ref=b))
    return rows


def f1_section(R, OUT):
    """Phụ lục F1 theo README trên run `verified` (P4-D9): F1 = 2/(|G|+1) khi τ̂ ∈ G, ngược lại 0; không báo động hoặc run lỗi: P = ∅."""
    c = cell(R, R.scope("verified"))
    G = [R.runs[i]["G"] for i in c["ix"]]
    rows = []
    for m in CUSUM:
        for alpha in p3.ALPHAS:
            f1 = np.array([[2 / (len(g) + 1) if (not f[i] and a[i] > 0 and th[i] in g) else 0.0 for i, g in zip(c["ix"], G)]
                           for a, f, th in OUT[(m, alpha)]])
            rows.append(row("f1", m, "verified", alpha, "f1", *metrics.ratio(f1, np.ones_like(f1), c["idx"], c["n"], c["W"]), c=c))
    return rows + [row("f1", "", "verified", None, "ceiling_nonempty", [float(np.mean([bool(g) for g in G]))], c=c),
                   row("f1", "", "verified", None, "ceiling_single_step", [float(np.mean([2 / (len(g) + 1) if g else 0.0 for g in G]))], c=c)]


def expected_section(runs, TH):
    """P4-D18: kỳ vọng 1 − r/(n+1) theo scaffold, trọng số = số task test có run S của scaffold ở từng fold."""
    rows = []
    for a in p3.AGENTS:
        w = [len({r["task_name"] for r in runs if r["fold"] == k and r["agent"] == a and r["pop"] == "S"}) for k in range(5)]
        for alpha in p3.ALPHAS:
            e = [metrics.expected_pfa(TH[("M1", 0, k, a, alpha)][1], alpha) for k in range(5)]
            rows.append({"section": "pfa_expected", "method": "", "scope": a, "alpha": alpha, "metric": "pfa_task_expected",
                         "mean": sum(x * y for x, y in zip(w, e)) / sum(w), "n_tasks": sum(w)})
    return rows


def perm_section(R, OUT):
    """P4-D11: bốn họ (RQ2, RQ1 × hai mức α), hoán vị đổi dấu ở mức task, Holm trong họ, Δ kèm CI bootstrap theo task."""
    fp = R.pop == "F+"
    tasks = sorted(set(R.task[fp].tolist()))
    tpos, E, rows = {t: i for i, t in enumerate(tasks)}, metrics.sign_matrix(len(tasks)), []
    f = lambda m, alpha: np.mean([(a > 0) & (a >= R.tau) for a, _, _ in OUT[(m, alpha)]], axis=0)  # f_r: tỷ lệ seed phát hiện được run r
    for fam, refs in (("RQ2", BASE), ("RQ1", RQ1)):
        for alpha in p3.ALPHAS:
            fam_rows = []
            for b in refs:
                scope = "G3" if b == "A1" else "all"
                c = cell(R, fp & R.scope(scope))
                d = (f("M1", alpha) - f(b, alpha))[c["ix"]]
                D = np.zeros(len(tasks))
                np.add.at(D, [tpos[t] for t in R.task[c["ix"]]], d)
                stat, p = metrics.perm_test(D, E)
                fam_rows.append(row("test", "M1", scope, alpha, "delta_detect", *metrics.ratio(d[None], np.ones((1, len(d))), c["idx"], c["n"], c["W"]),
                                    c=c, ref=b, family=f"{fam} alpha={alpha}", stat=stat, p=p))
            for r_, ph in zip(fam_rows, metrics.holm([r_["p"] for r_ in fam_rows])):
                r_["p_holm"] = ph
            rows += fam_rows
    return rows
```

- [ ] **Bước 4: Chạy test, thấy pass.**
  - Run: `python -m pytest -q tests/test_p4_eval.py`
  - Expected: 2 passed.

- [ ] **Bước 5: Commit:** `feat(p4): đánh giá phần 1 (nạp, tự kiểm ngưỡng, báo động, metric §5, kiểm định)`.

### Task 6: `qcd/p4_eval.py` phần 2 — độ nhạy, FaaP, RQ3, PFA khớp nhau, `evaluate`

**Files:** Modify `qcd/p4_eval.py` (thêm cuối file), `tests/test_p4_eval.py` (thêm cuối file).

**Interfaces:**
- Consumes: Task 5.
- Produces:
  - `calib_section(preds, runs, R)`, `length_position_section(R, OUT)`, `contrast_section(P, p3_final, margins, R)`;
  - `faap_join(df, recs) -> {traj_id: (t_err, t_commit, t_surface)}`; `faap_section(df, R, OUT, faap) -> (rows, info)`;
  - `rq3_section(pr, runs, R) -> (rows, feasible)` (RuntimeError khi n khả thi lệch `RQ3_USED`);
  - `oracle_section(preds, runs, R)`;
  - `evaluate(p3_final, ablate_final, rq3_run, processed=…, faap=FAAP, results_root=…) -> Path` (run `results/p4-eval/…`).

- [ ] **Bước 1: Viết test fail** — thêm vào cuối `tests/test_p4_eval.py`:

```python
def test_faap_join_requires_exactly_one_candidate_with_same_length():
    df = pd.DataFrame([{"traj_id": "a", "bench": "TB", "task_name": "t1", "agent": "OpenHands", "model": "OpenAI/GPT-5", "step_count": 7},
                       {"traj_id": "b", "bench": "TB", "task_name": "t1", "agent": "OpenHands", "model": "OpenAI/GPT-5", "step_count": 8},
                       {"traj_id": "c", "bench": "TB", "task_name": "t2", "agent": "Terminus2", "model": "DeepSeek/DeepSeek-V3.2", "step_count": 5},
                       {"traj_id": "d", "bench": "TB", "task_name": "t2", "agent": "Terminus2", "model": "DeepSeek/DeepSeekChat", "step_count": 5},
                       {"traj_id": "e", "bench": "SWE", "task_name": "t3", "agent": "OpenHands", "model": "OpenAI/GPT-5", "step_count": 5}])
    recs = [{"case_id": "t1__openhands__gpt5", "m": 8, "t_err": 3, "t_commit": "x"},
            {"case_id": "t2__terminus2__deepseek-v3.2", "m": 5, "t_err": 2},  # trajectory trùng (DeepSeek-V3.2/Chat): 2 ứng viên → không ghép
            {"case_id": "t3__openhands__gpt5", "m": 5, "t_err": 1}]  # phần SWE không ghép
    j = p4_eval.faap_join(df, recs)
    assert list(j) == ["b"] and j["b"][0] == 3.0 and math.isnan(j["b"][1]) and math.isnan(j["b"][2])


AG_FAAP = {v: k for k, v in p4_eval.FAAP_AG.items()}


def _write_inputs(runs, d):
    """runs.parquet và nhãn FaaP tổng hợp cho E1; thêm một dòng không `include` để ghép FaaP thấy mọi dòng."""
    rng, rows, recs = np.random.default_rng(1), [], []
    for r in runs:
        T = len(r["X"])
        G = sorted({r["tau"], int(rng.integers(1, T + 1))}) if r["pop"] == "F+" else [int(rng.integers(1, T + 1))] if r["pop"] == "S" and rng.random() < 0.3 else []
        rows.append({"traj_id": r["traj_id"], "agent": r["agent"], "model": "OpenAI/GPT-5", "bench": "SWE" if r["agent"] == "SWE-agent" else "TB",
                     "task_name": r["task_name"], "fold": r["fold"], "pop": r["pop"], "tau": r["tau"], "incorrect_steps": G,
                     "verified": bool(rng.random() < 0.4), "step_count": T, "n_steps": T, "include": True})
        if r["pop"] != "S" and r["agent"] in AG_FAAP and rng.random() < 0.6:
            te = int(rng.integers(1, T + 1))
            recs.append({"case_id": f"{r['task_name']}__{AG_FAAP[r['agent']]}__gpt5", "m": T, "t_err": te, "t_commit": min(T, te + 2), "t_surface": te + 1})
    rows.append({**rows[0], "traj_id": "zz-excluded", "include": False, "n_steps": None})
    pd.DataFrame(rows).astype({"tau": "Int64", "n_steps": "Int64"}).to_parquet(d / "runs.parquet", index=False)
    (d / "faap.json").write_text(json.dumps(recs), encoding="utf-8")


@pytest.fixture(scope="module")
def e2e(tmp_path_factory):
    """P3 (không B3) → T1, T2 (biến thể A1, M1k) → T3 → E1, mọi bước với 2 cấu hình và số lần rút nhỏ."""
    d, runs = tmp_path_factory.mktemp("p4"), _runs()
    _write_inputs(runs, d)
    real = p3.configs
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(p3, "configs", lambda m: real(m)[:2])
        for mod, name, value in ((p4_eval, "P3_METHODS", ("M1", "B0", "B1", "M2", "B2", "B4")), (p4_eval, "RQ2", ("M1", "M2", "B0", "B1", "B2", "B4")),
                                 (p4_eval, "BASE", ("B0", "B1", "B2", "B4")), (p4_eval, "CUSUM", ("M1", "M2", "B2")), (p4_eval, "RQ1", ("A1", "A4")),
                                 (p4, "VARIANTS", ("A1", "M1k")), (p4_eval, "RQ3_N", (5, 10, 1000)), (p4_eval, "RQ3_DRAWS", 2), (p4_eval, "RQ3_USED", None),
                                 (metrics, "REPS", 200), (metrics, "PERMS", 1000)):
            mp.setattr(mod, name, value)
        work, res, inp = d / "work", d / "results", {"x": "1"}
        t1 = p3.tune(1, runs, inp, work, res)
        t2 = p3.tune(2, runs, inp, work, res, after=t1, methods=("M2", "B2", "B4"))
        fin = p3.final([t1, t2], runs, inp, work, res, methods=p4_eval.P3_METHODS)
        abl = p4.ablate_final(p4.ablate_tune(runs, inp, work, res, variants=p4.VARIANTS), runs, inp, work, res)
        rq3 = p4.rq3(runs, inp, work, res)
        ev = p4_eval.evaluate(fin, abl, rq3, processed=d, faap=d / "faap.json", results_root=res)
    return {"runs": runs, "fin": fin, "abl": abl, "rq3": rq3, "ev": ev, "d": d}


def test_e1_writes_every_section_without_per_run_rows(e2e):
    tab = pd.read_csv(e2e["ev"] / "table.csv")
    prm = json.loads((e2e["ev"] / "params.json").read_text(encoding="utf-8"))
    want = {"metric", "cp", "test", "pfa_expected", "sens1", "sens2", "sens5a", "sens5b", "sens6", "faap", "position", "f1", "rq3a", "rq3b", "rq3_n",
            "threshold_a4", "threshold_rq3", "threshold_oracle", "oracle", "selfcheck", "edd_paired"}
    assert set(tab.section) == want and "traj_id" not in tab.columns
    assert (tab[tab.section == "selfcheck"]["mean"] == 0).all() and all(v["mismatch"] == 0 for v in prm["selfcheck"].values())
    assert prm["rq3_feasible_n"]["OpenHands"]["used"] == [5, 10] and prm["rq3_feasible_n"]["OpenHands"]["skipped"] == [1000]
    assert isinstance(prm["a20_flag"], bool) and prm["faap"]["joined_include"] > 0
    m = tab[(tab.section == "metric") & tab.metric.isin(["detect", "premature", "missed"])]
    for _, g in m.groupby(["method", "scope", "alpha"]):  # ba kết cục cộng lại bằng 1 ở mọi seed
        for s in range(5):
            assert g[f"s{s}"].sum() == pytest.approx(1.0)
    b1p = tab[(tab.section == "metric") & (tab.method == "B1'") & (tab.metric == "pfa_run")]
    assert (b1p.sd == 0).all() and len(b1p) > 0  # P4-D4: B1′ không phụ thuộc seed


def test_e1_main_metric_matches_direct_computation(e2e):
    """Tỷ lệ phát hiện của M1 (seed 0, α = 0,1, gộp) tính lại trực tiếp từ dự đoán và ngưỡng đã ghi của P3."""
    tab = pd.read_csv(e2e["ev"] / "table.csv")
    preds = p3.read_preds(json.loads((e2e["fin"] / "params.json").read_text(encoding="utf-8"))["outputs"] + "/predictions.parquet")
    thr = p4_eval.recorded_thresholds(e2e["fin"])
    fplus = [r for r in e2e["runs"] if r["pop"] == "F+"]
    hits = [(first_alarm(preds[("M1", 0, r["fold"])][r["traj_id"]], tie_u(0, r["traj_id"]), thr[("M1", 0, r["fold"], r["agent"], 0.1)][0]) or 0) >= r["tau"]
            for r in fplus]
    got = tab[(tab.section == "metric") & (tab.method == "M1") & (tab.scope == "all") & (tab.alpha == 0.1) & (tab.metric == "detect")]
    assert got.s0.item() == pytest.approx(sum(hits) / len(fplus))


def test_e1_tests_follow_families_and_holm(e2e):
    t = pd.read_csv(e2e["ev"] / "table.csv")
    t = t[t.section == "test"]
    assert set(t.family) == {"RQ2 alpha=0.05", "RQ2 alpha=0.1", "RQ1 alpha=0.05", "RQ1 alpha=0.1"}
    assert (t.p_holm >= t.p - 1e-12).all() and (t.p > 0).all() and (t[t.ref == "A1"].scope == "G3").all()
    assert len(t[t.family == "RQ2 alpha=0.1"]) == 4 and len(t[t.family == "RQ1 alpha=0.1"]) == 2


def test_e1_stops_when_a_recorded_threshold_or_hash_differs(e2e, tmp_path):
    bad = tmp_path / "p3-final-copy"
    shutil.copytree(e2e["fin"], bad)
    tab = pd.read_csv(bad / "table.csv", dtype=str, keep_default_na=False)
    i = tab.index[tab.section == "threshold"][0]
    tab.loc[i, "u_h"] = repr(float(tab.loc[i, "u_h"]) + 1e-9)
    tab.to_csv(bad / "table.csv", index=False)
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(p4_eval, "P3_METHODS", ("M1", "B0", "B1", "M2", "B2", "B4"))
        mp.setattr(p4, "VARIANTS", ("A1", "M1k"))
        with pytest.raises(RuntimeError, match="tự kiểm"):
            p4_eval.evaluate(bad, e2e["abl"], e2e["rq3"], processed=e2e["d"], faap=e2e["d"] / "faap.json", results_root=tmp_path)
        prm = json.loads((e2e["abl"] / "params.json").read_text(encoding="utf-8"))
        prm["outputs_sha256"]["predictions.parquet"] = "0" * 64
        abl = tmp_path / "abl-copy"
        shutil.copytree(e2e["abl"], abl)
        (abl / "params.json").write_text(json.dumps(prm), encoding="utf-8")
        with pytest.raises(RuntimeError, match="sha256"):
            p4_eval.evaluate(e2e["fin"], abl, e2e["rq3"], processed=e2e["d"], faap=e2e["d"] / "faap.json", results_root=tmp_path)


def test_rq3_stops_when_feasible_n_differs_from_design(e2e, monkeypatch):
    """P4-D7: danh sách n khả thi đếm lại phải trùng danh sách của thiết kế; lệch → dừng."""
    _, runs = p4_eval.load_runs(e2e["d"])
    pr = p4.read_rq3(json.loads((e2e["rq3"] / "params.json").read_text(encoding="utf-8"))["outputs"] + "/predictions.parquet")
    monkeypatch.setattr(p4_eval, "RQ3_N", (5, 10, 1000))
    monkeypatch.setattr(p4_eval, "RQ3_DRAWS", 1)
    monkeypatch.setattr(p4_eval, "RQ3_USED", {t: [20] for t in p3.AGENTS})
    with pytest.raises(RuntimeError, match="n khả thi"):
        p4_eval.rq3_section(pr, runs, p4_eval.Runs(runs))
```

- [ ] **Bước 2: Chạy test, thấy fail.**
  - Run: `python -m pytest -q tests/test_p4_eval.py`
  - Expected: FAIL với `AttributeError: module 'qcd.p4_eval' has no attribute 'faap_join'` (và lỗi ở fixture `e2e`: chưa có `evaluate`).

- [ ] **Bước 3: Viết code** — thêm vào cuối `qcd/p4_eval.py`:

```python
def calib_section(preds, runs, R):
    """Độ nhạy 1 (hiệu chỉnh trên mọi run S) và 2 (gộp scaffold, mỗi task 1 run), cho M1, M2, B0–B4 (P4-D12)."""
    rows = []
    for sens in ("sens1", "sens2"):
        for m in RQ2:
            for alpha in p3.ALPHAS:
                O = []
                for s in p3.SEEDS:
                    thr = {}
                    for k in range(5):
                        cal, st = [r for r in runs if r["fold"] == (k + 1) % 5 and r["pop"] == "S"], preds[(m, s, k)]
                        pooled = p3.calibrate(cal, st, s, alpha, k)[0] if sens == "sens2" else None  # mục 2: một ngưỡng chung
                        for a in p3.AGENTS:
                            thr[(k, a)] = pooled or conformal_threshold([(p3.max_stat(st[r["traj_id"]]), tie_u(s, r["traj_id"])) for r in cal
                                                                         if r["agent"] == a], alpha)  # mục 1: mọi run S của scaffold
                    O.append(outcomes(R, runs, lambda r, s=s: preds[(m, s, r["fold"])][r["traj_id"]], lambda r, thr=thr: thr[(r["fold"], r["agent"])], s))
                for scope in ("all", *p3.AGENTS):
                    sm = R.scope(scope)
                    rows += s_rows(sens, m, scope, alpha, O, R, cell(R, sm & (R.pop == "S")), names=("pfa_run", "pfa_task"))
                    rows += f_rows(sens, m, scope, alpha, O, R, cell(R, sm & (R.pop == "F+")), names=("detect",))
    return rows


def length_position_section(R, OUT):
    """Độ nhạy 5a (run F⁺ mà B0 không báo), 5b (tam phân vị của T) và 9 (vị trí báo động; τ = 1 riêng), cho M1, M2, B0–B4."""
    rows, fp = [], R.pop == "F+"
    q1, q2 = np.quantile(R.T[fp], [1 / 3, 2 / 3])
    groups = {"T_low": R.T <= q1, "T_mid": (R.T > q1) & (R.T <= q2), "T_high": R.T > q2}
    for scope in ("all", *p3.AGENTS):
        sm = R.scope(scope)
        cs, cf = cell(R, sm & (R.pop == "S")), cell(R, sm & fp)
        for m in RQ2:
            for alpha in p3.ALPHAS:
                O = OUT[(m, alpha)]
                a = np.stack([o[0][cf["ix"]] for o in O])
                det = (a > 0) & (a >= R.tau[cf["ix"]])
                silent = np.stack([(o[0] == 0)[cf["ix"]] for o in OUT[("B0", alpha)]])  # P4-D12 mục 5a: (T, U) ≤ (h, u_h) của B0
                rows.append(row("sens5a", m, scope, alpha, "detect_b0_silent", *metrics.ratio(det & silent, silent, cf["idx"], cf["n"], cf["W"]), c=cf))
                for name, g in groups.items():
                    g = np.broadcast_to(g[cf["ix"]], det.shape)
                    rows.append(row("sens5b", m, scope, alpha, f"detect_{name}", *metrics.ratio(det & g, g, cf["idx"], cf["n"], cf["W"]), c=cf,
                                    q1=float(q1), q2=float(q2)))
                for pop, c in (("S", cs), ("F+", cf)):  # mục 9: a/T của run có báo động (không tính run lỗi: không có vị trí)
                    a_ = np.stack([o[0][c["ix"]] for o in O])
                    b = (10 * a_ + R.T[c["ix"]] - 1) // R.T[c["ix"]]  # ⌈10·a/T⌉: khoảng (0; 0,1], …, (0,9; 1]
                    rows += [row("position", m, scope, alpha, f"{pop}_bin{i}", *metrics.ratio((a_ > 0) & (b == i), a_ > 0, c["idx"], c["n"], c["W"]), c=c)
                             for i in range(1, 11)]
                for name, g in (("_tau1", R.tau == 1), ("_tau_gt1", R.tau > 1)):
                    rows += f_rows("position", m, scope, alpha, O, R, cf, names=("detect", "premature", "missed", "edd_median"), subset=g & fp, suffix=name)
    return rows


def contrast_section(P, p3_final, margins, R):
    """Độ nhạy 6 (M1, M2): trung bình ℓ trên [τ, τ+4] trừ trên [τ−5, τ−1], run F⁺ có τ ≥ 6 và T ≥ τ + 4; không phụ thuộc α."""
    rows, pis = [], fit_params(p3_final)
    keep = (R.pop == "F+") & (R.tau >= 6) & (R.T >= R.tau + 4)
    for m in ("M1", "M2"):
        vals = []
        for s in p3.SEEDS:
            v = np.zeros(len(R.runs))
            for i in np.flatnonzero(keep):
                r = R.runs[i]
                k, tau = r["fold"], r["tau"]
                lp, c = math.log(pis[(m, k, s)] / (1 - pis[(m, k, s)])), P["selected"][m][str(k)]["c"]
                ell = [max(min(x - lp, c), -c) for x in margins[(m, s, k)][r["traj_id"]]]
                v[i] = np.mean(ell[tau - 1:tau + 4]) - np.mean(ell[tau - 6:tau - 1])
            vals.append(v)
        for scope in ("all", *p3.AGENTS):
            c = cell(R, R.scope(scope) & (R.pop == "F+"))
            k_ = np.broadcast_to(keep[c["ix"]], (len(vals), len(c["ix"]))).astype(float)
            rows.append(row("sens6", m, scope, None, "contrast", *metrics.ratio(np.stack([v[c["ix"]] for v in vals]) * k_, k_, c["idx"], c["n"], c["W"]), c=c))
    return rows


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return math.nan  # như pandas.to_numeric(errors="coerce") của P0


def faap_join(df, recs):
    """P4-D13: quy tắc của P0 — phần TB, khóa (task, scaffold, model), đúng 1 ứng viên có step_count = m trên MỌI dòng của bảng run.

    → {traj_id: (t_err, t_commit, t_surface)} (NaN = thiếu).
    """
    by = defaultdict(list)
    for r in df[df["bench"] == "TB"].itertuples(index=False):
        by[(r.task_name, r.agent, r.model)].append(r)
    out = {}
    for a in recs:
        task, sc, mo = a["case_id"].split("__")
        same = [r for x in FAAP_MO[mo] for r in by[(task, FAAP_AG[sc], x)] if int(r.step_count) == a["m"]]
        if len(same) == 1:
            out[same[0].traj_id] = tuple(_num(a.get(k)) for k in ("t_err", "t_commit", "t_surface"))
    return out


def faap_section(df, R, OUT, faap):
    """Độ nhạy 7 (P4-D13): τ′ = t_err; báo trước t_commit; sàn t_surface − t_err. Chỉ ghi số tổng hợp."""
    recs = json.loads(pathlib.Path(faap).read_text(encoding="utf-8"))
    j = faap_join(df, recs)
    te, tc, ts = (np.array([j.get(r["traj_id"], (math.nan,) * 3)[i] for r in R.runs]) for i in range(3))
    failed = np.isin(R.pop, ("F+", "F0"))
    pe = failed & np.isfinite(te) & (te >= 1) & (te <= R.T)
    pc = failed & np.isfinite(tc)
    te_i, tc_i = np.nan_to_num(te).astype(np.int64), np.nan_to_num(tc).astype(np.int64)
    rows = []
    for scope in ("all", "OpenHands", "Terminus2", "mini-SWE-agent"):
        sm = R.scope(scope)
        ce, cc = cell(R, sm & pe), cell(R, sm & pc)
        both = sm & failed & np.isfinite(te) & np.isfinite(ts)
        fl = (ts - te)[both]
        for name, v in (("floor_median", np.median(fl) if len(fl) else math.nan), ("floor_mean", fl.mean() if len(fl) else math.nan),
                        ("floor_iqr", np.subtract(*np.percentile(fl, [75, 25])) if len(fl) else math.nan)):
            rows.append(row("faap", "", scope, None, name, [float(v)], n_runs=int(both.sum())))
        for m in RQ2:
            for alpha in p3.ALPHAS:
                O = OUT[(m, alpha)]
                if ce["n"]:
                    ix, idx, n, W = ce["ix"], ce["idx"], ce["n"], ce["W"]
                    a, t_ = np.stack([o[0][ix] for o in O]), te_i[ix]
                    det, one, f0 = (a > 0) & (a >= t_), np.ones(a.shape), np.broadcast_to(R.pop[ix] == "F0", a.shape)
                    for name, pb in (("detect_terr", metrics.ratio(det, one, idx, n, W)), ("premature_terr", metrics.ratio((a > 0) & (a < t_), one, idx, n, W)),
                                     ("missed_terr", metrics.ratio(a == 0, one, idx, n, W)), ("edd_terr_median", metrics.quantile(a - t_, det, idx, W, 50)),
                                     ("edd_terr_mean", metrics.ratio((a - t_) * det, det, idx, n, W)), ("edd_terr_iqr", metrics.iqr(a - t_, det, idx, W)),
                                     ("detect_terr_f0", metrics.ratio(det & f0, f0, idx, n, W))):
                        rows.append(row("faap", m, scope, alpha, name, *pb, c=ce))
                if cc["n"]:
                    ix, idx, n, W = cc["ix"], cc["idx"], cc["n"], cc["W"]
                    a, t_ = np.stack([o[0][ix] for o in O]), tc_i[ix]
                    before = (a > 0) & (a < t_)
                    for name, pb in (("before_tcommit", metrics.ratio(before, np.ones(a.shape), idx, n, W)),
                                     ("lead_median", metrics.quantile(t_ - a, before, idx, W, 50)),
                                     ("lead_mean", metrics.ratio((t_ - a) * before, before, idx, n, W)), ("lead_iqr", metrics.iqr(t_ - a, before, idx, W))):
                        rows.append(row("faap", m, scope, alpha, name, *pb, c=cc))
    info = {"records": len(recs), "joined": len(j), "joined_include": int(sum(r["traj_id"] in j for r in R.runs)),
            "terr_population": int(pe.sum()), "tcommit_population": int(pc.sum())}
    return rows, info


def rq3_section(pr, runs, R):
    """P4-D7: ngưỡng (a) từ hiệu chỉnh nguồn, (b) từ n task đích (20 lần rút mỗi seed); metric trên run đích của fold test, gộp 5 fold."""
    rows, feasible = [], {}
    for t in p3.AGENTS:
        ro = {k: p4.rq3_roles(k, t) for k in range(5)}
        test = [r for r in runs if r["agent"] == t]
        src = {k: p4.allowed([r for r in runs if r["agent"] != t and r["fold"] in ro[k]["cal"] and r["pop"] == "S"], ro[k]["cal"], ro[k]["src"],
                             ("S",), "src_cal") for k in range(5)}
        tgt = {k: p4.allowed([r for r in runs if r["agent"] == t and r["fold"] in ro[k]["cal"] and r["pop"] == "S"], ro[k]["cal"], (t,), ("S",),
                             "tgt_cal") for k in range(5)}
        tasks = {k: sorted({r["task_name"] for r in tgt[k]}) for k in range(5)}
        low = min(len(x) for x in tasks.values())
        feasible[t] = {"used": [n for n in RQ3_N if n <= low], "skipped": [n for n in RQ3_N if n > low], "min_tasks": low}
        rows += [{"section": "rq3_n", "scope": t, "metric": "used" if n <= low else "skipped", "mean": n, "n_tasks": low} for n in RQ3_N]
        cs, cf = cell(R, (R.agent == t) & (R.pop == "S")), cell(R, (R.agent == t) & (R.pop == "F+"))
        stats_of = lambda s: (lambda r: pr[(t, s, r["fold"], "test")][r["traj_id"]])
        for alpha in p3.ALPHAS:
            O = []
            for s in p3.SEEDS:
                thr = {k: p3.calibrate(src[k], pr[(t, s, k, "src_cal")], s, alpha, k)[0] for k in range(5)}
                rows += [{"section": "threshold_rq3", "method": "a", "scope": t, "alpha": alpha, "seed": s, "outer": k, "h": h, "u_h": u}
                         for k, (h, u) in thr.items()]
                O.append(outcomes(R, test, stats_of(s), lambda r, thr=thr: thr[r["fold"]], s))
            rows += s_rows("rq3a", "M1", t, alpha, O, R, cs, names=("pfa_task",)) + f_rows("rq3a", "M1", t, alpha, O, R, cf, names=("detect",))
            for n in feasible[t]["used"]:
                vals = defaultdict(list)
                for s in p3.SEEDS:
                    for j in range(RQ3_DRAWS):
                        thr = {}
                        for k in range(5):
                            pick = set(random.Random(f"rq3:{t}:{k}:{n}:{s}:{j}").sample(tasks[k], n))
                            thr[k] = p3.calibrate([r for r in tgt[k] if r["task_name"] in pick], pr[(t, s, k, "tgt_cal")], s, alpha, k)[0]
                            rows.append({"section": "threshold_rq3", "method": f"b n={n} draw={j}", "scope": t, "alpha": alpha, "seed": s, "outer": k,
                                         "h": thr[k][0], "u_h": thr[k][1]})
                        o = [outcomes(R, test, stats_of(s), lambda r, thr=thr: thr[r["fold"]], s)]
                        vals["pfa_task"].append(s_rows("x", "", t, alpha, o, R, cs, names=("pfa_task",))[0]["s0"])
                        vals["detect"].append(f_rows("x", "", t, alpha, o, R, cf, names=("detect",))[0]["s0"])
                rows += [{"section": "rq3b", "method": "M1", "scope": t, "alpha": alpha, "metric": name, "n": n, "mean": float(np.mean(v)),
                          "sd": float(np.std(v, ddof=1)), "n_draws": len(v), "n_runs": len(cs["ix"]) if name == "pfa_task" else len(cf["ix"])}
                         for name, v in vals.items()]
    if RQ3_USED is not None and {t: v["used"] for t, v in feasible.items()} != RQ3_USED:
        raise RuntimeError(f"n khả thi của RQ3 lệch thiết kế (P4-D7): {feasible}")
    return rows, feasible


def oracle_section(preds, runs, R):
    """P4-D19 (chỉ mô tả): ngưỡng oracle trên run S của chính fold test để PFA theo trọng số task ≤ β; tỷ lệ phát hiện ở ngưỡng đó."""
    rows = []
    for m in RQ2:
        for beta in p3.ALPHAS:
            O = []
            for s in p3.SEEDS:
                thr = {}
                for k in range(5):
                    st = preds[(m, s, k)]
                    for a in p3.AGENTS:
                        S = [r for r in runs if r["fold"] == k and r["agent"] == a and r["pop"] == "S"]
                        thr[(k, a)], pfa = metrics.oracle_threshold([(p3.max_stat(st[r["traj_id"]]), tie_u(s, r["traj_id"])) for r in S],
                                                                    [r["task_name"] for r in S], [st[r["traj_id"]] is None for r in S], beta)
                        rows.append({"section": "threshold_oracle", "method": m, "scope": a, "alpha": beta, "seed": s, "outer": k,
                                     "h": thr[(k, a)][0], "u_h": thr[(k, a)][1], "mean": pfa, "n_runs": len(S)})
                O.append(outcomes(R, [r for r in runs if r["pop"] in ("S", "F+")], lambda r, s=s: preds[(m, s, r["fold"])][r["traj_id"]],
                                  lambda r, thr=thr: thr[(r["fold"], r["agent"])], s))
            for scope in ("all", *p3.AGENTS):
                sm = R.scope(scope)
                for r_ in (s_rows("oracle", m, scope, beta, O, R, cell(R, sm & (R.pop == "S")), names=("pfa_task",)) +
                           f_rows("oracle", m, scope, beta, O, R, cell(R, sm & (R.pop == "F+")), names=("detect",))):
                    r_.update(lo=None, hi=None, boot_dropped=None)  # không CI: ngưỡng phải đặt lại ở mỗi lần rút
                    rows.append(r_)
    return rows


def evaluate(p3_final, ablate_final, rq3_run, processed=p3.PROCESSED, faap=FAAP, results_root=p3.ROOT / "results"):
    """E1 (§4.5): một run ghi mọi section của P4-D17; không in metric nào."""
    started, start = p3._now(), p3._git_state()
    df, runs = load_runs(processed)
    R = Runs(runs)
    P, A, Q = _params(p3_final), _params(ablate_final), _params(rq3_run)
    if set(P["methods"]) != set(P3_METHODS) or set(A["variants"]) != set(p4.VARIANTS):
        raise SystemExit("run đầu vào thiếu phương pháp hoặc biến thể (P4-D15)")
    paths = {"p3": pred_path(p3_final, P), "ablate": pred_path(ablate_final, A), "rq3": pred_path(rq3_run, Q)}
    preds = {**p3.read_preds(paths["p3"]), **p3.read_preds(paths["ablate"])}

    rows, check, TH = [], {}, {}  # 1–2. tự kiểm ngưỡng của P3 và T2 (P4-D15)
    for run, methods in ((p3_final, P["methods"]), (ablate_final, A["variants"])):
        got, want = thresholds(preds, runs, methods), recorded_thresholds(run)
        bad = sum(got.get(key) != v for key, v in want.items()) + len(set(got) ^ set(want))
        check[str(run)] = {"cells": len(want), "mismatch": bad}
        rows.append({"section": "selfcheck", "method": ",".join(methods), "metric": "threshold_mismatch", "mean": bad, "n_runs": len(want)})
        if bad:
            raise RuntimeError(f"tự kiểm P4-D15: {bad}/{len(want)} ô ngưỡng của {run} không tái lập được")
        TH.update(got)

    pis, margins = fit_params(p3_final), read_lists(paths["p3"], "margins", ("M1", "M2"))  # 3. A4 (P4-D3)
    for (m, s, k), d in margins.items():
        if m == "M1":
            lp = math.log(pis[("M1", k, s)] / (1 - pis[("M1", k, s)]))
            preds[("A4", s, k)] = {t: None if preds[("M1", s, k)][t] is None else [x - lp for x in v] for t, v in d.items()}
    a4 = thresholds(preds, runs, ("A4",))
    TH.update(a4)
    rows += [{"section": "threshold_a4", "method": "A4", "seed": s, "outer": k, "scope": a, "alpha": al, "h": h, "u_h": u, "n_runs": nn, "metric": why}
             for (_, s, k, a, al), ((h, u), nn, why) in sorted(a4.items())]

    channels = read_lists(paths["p3"], "channels", ("B3",), role="test")  # 4. báo động trên fold test (P4-D8)
    OUT = {}
    for m in (*P3_METHODS, *p4.VARIANTS, "A4"):
        for alpha in p3.ALPHAS:
            OUT[(m, alpha)] = []
            for s in p3.SEEDS:
                hat = (b3_hat({t: v for k in range(5) for t, v in channels[("B3", s, k)].items()}) if m == "B3" else
                       (lambda r, st, x: tau_hat(st, x)) if m in CUSUM else None)
                OUT[(m, alpha)].append(outcomes(R, runs, lambda r, s=s: preds[(m, s, r["fold"])][r["traj_id"]],
                                                lambda r, s=s, alpha=alpha: TH[(m, s, r["fold"], r["agent"], alpha)][0], s, hat))
    b1p = outcomes(R, runs, lambda r: preds[("B1", 0, r["fold"])][r["traj_id"]], lambda r: None, 0)  # P4-D4: không ngưỡng, không U
    OUT.update({(B1P, alpha): [b1p] * len(p3.SEEDS) for alpha in p3.ALPHAS})
    failed = {f"{m} {pop}": int(sum(o[1][R.pop == pop].sum() for o in OUT[(m, 0.1)])) for m in (*P3_METHODS, *p4.VARIANTS, "A4") for pop in ("S", "F+", "F0")}

    rows += main_section(R, OUT) + f1_section(R, OUT) + expected_section(runs, TH) + perm_section(R, OUT)  # 5–6.
    rows += calib_section(preds, runs, R) + length_position_section(R, OUT) + contrast_section(P, p3_final, margins, R)  # 7.
    faap_rows, faap_info = faap_section(df, R, OUT, faap)
    rq3_rows, feasible = rq3_section(p4.read_rq3(paths["rq3"]), runs, R)  # 8.
    rows += faap_rows + rq3_rows + oracle_section(preds, runs, R)

    fp = R.pop == "F+"  # 9. cờ A20 (P4-D14)
    a20 = float(np.mean([((a > 0) & (a < R.tau) & fp).sum() / max(1, ((a > 0) & fp).sum()) for a, _, _ in OUT[("M1", 0.1)]]))
    flags = [f"{r['method']} {r['scope']} alpha={r['alpha']}" for r in rows if r["section"] == "metric" and r["metric"] == "pfa_task"
             and r["scope"] in p3.AGENTS and r["lo"] is not None and r["lo"] > r["alpha"]]
    params = {"inputs": {"p3_final": str(p3_final), "ablate_final": str(ablate_final), "rq3": str(rq3_run)},
              "inputs_sha256": {"runs.parquet": p3.sha256(os.path.join(processed, "runs.parquet")), "faap": p3.sha256(faap),
                                **{k: p3.sha256(v) for k, v in paths.items()}},
              "input_commits": {k: {"commit": prm["code_commit"], "code_dirty": prm["code_dirty"],
                                    "diff_stat_to_head": p3._git("diff", "--stat", prm["code_commit"], "HEAD", "--", "qcd")}
                                for k, prm in (("p3_final", P), ("ablate_final", A), ("rq3", Q))},
              "selfcheck": check, "failed_runs": failed, "rq3_feasible_n": feasible, "pfa_flags": flags, "a20_ratio": a20, "a20_flag": a20 > 0.5,
              "faap": faap_info, "h_inf": {m: sum(1 for key, v in TH.items() if key[0] == m and v[0][0] == math.inf) for m in (*P3_METHODS, *p4.VARIANTS, "A4")},
              "reps": metrics.REPS, "perms": metrics.PERMS}
    return p3.write_run("p4-eval", rows, params, started, results_root, start=start)
```

- [ ] **Bước 4: Chạy test, thấy pass.**
  - Run: `python -m pytest -q tests/test_p4_eval.py`
  - Expected: 8 passed, khoảng 75 s (fixture `e2e` chạy P3 không có B3, T1–T3 và E1 trên dữ liệu tổng hợp, với 2 cấu hình, 200 lần rút bootstrap và 1.000 hoán vị).

- [ ] **Bước 5: Commit:** `feat(p4): đánh giá phần 2 (độ nhạy, FaaP, RQ3, PFA khớp nhau, lệnh evaluate)`.

### Task 7: `qcd/p4_eval.py` phần 3 — độ trễ (E2) và CLI

**Files:** Modify `qcd/p4_eval.py` (thêm cuối file), `tests/test_p4_eval.py` (thêm cuối file), `tests/test_p4_real.py` (thêm cuối file).

**Interfaces:**
- Consumes: Task 6.
- Produces:
  - `replay(task, agent, steps, model, logit_pi, delta, c) -> [(W_k, giây feature, giây chấm điểm)]`;
  - `latency(p3_final, processed=…, results_root=…, note="") -> Path` (run `results/p4-latency/…`);
  - `main(argv=None)`.

- [ ] **Bước 1: Viết test fail** — thêm vào cuối `tests/test_p4_eval.py`:

```python
def test_main_requires_inputs_for_evaluate():
    with pytest.raises(SystemExit):
        p4_eval.main(["evaluate", "--p3-final", "x"])
```

  và thêm vào cuối `tests/test_p4_real.py`:

```python
def test_replay_matches_p3_m1_statistics():
    """P4-D16 trên 3 run đầu (theo traj_id) mỗi scaffold: feature online + gbdt.py + CUSUM khớp thống kê M1 (seed 0, vai trò test) của P3.

    Chỉ đọc step, feature và thống kê đã ghi; không đọc nhãn.
    """
    import math
    import pathlib

    import pandas as pd

    from qcd import gbdt, p4_eval
    from qcd.features import steps_from_frame
    prm = json.loads((P3_FINAL / "params.json").read_text(encoding="utf-8"))
    out = pathlib.Path(prm["outputs"])
    info = pd.read_parquet(p3.PROCESSED / "runs.parquet", columns=["traj_id", "agent", "task", "fold", "include"])
    pick = info[info["include"]].sort_values("traj_id").groupby("agent").head(3).set_index("traj_id")
    ids = list(pick.index)
    steps = pd.read_parquet(p3.PROCESSED / "steps.parquet", filters=[("traj_id", "in", ids)]).sort_values(["traj_id", "k"])
    ref = {r.traj_id: r.stats for r in pd.read_parquet(out / "predictions.parquet", columns=["traj_id", "stats"],
                                                       filters=[("method", "==", "M1"), ("seed", "==", 0), ("role", "==", "test"),
                                                                ("traj_id", "in", ids)]).itertuples(index=False)}
    pis = p4_eval.fit_params(P3_FINAL)
    for tid, g in steps.groupby("traj_id"):
        r = pick.loc[tid]
        k, cfg = int(r.fold), prm["selected"]["M1"][str(r.fold)]
        res = p4_eval.replay(r.task or "", r.agent, steps_from_frame(g), gbdt.load(out / f"m1_outer{k}_seed0.json"),
                             math.log(pis[("M1", k, 0)] / (1 - pis[("M1", k, 0)])), cfg["delta"], cfg["c"])
        assert len(res) == len(ref[tid]) and max(abs(w - x) for (w, _, _), x in zip(res, ref[tid])) <= 1e-6, tid
    assert set(pick.agent) == set(p3.AGENTS)
```

- [ ] **Bước 2: Chạy test, thấy fail.**
  - Run: `python -m pytest -q tests/test_p4_eval.py::test_main_requires_inputs_for_evaluate tests/test_p4_real.py::test_replay_matches_p3_m1_statistics`
  - Expected: FAIL với `AttributeError: module 'qcd.p4_eval' has no attribute 'main'` và `… has no attribute 'replay'`.

- [ ] **Bước 3: Viết code** — thêm vào cuối `qcd/p4_eval.py`:

```python
# ---------- E2: độ trễ (P4-D16) ----------

def replay(task, agent, steps, model, logit_pi, delta, c):
    """Phát lại một run qua đường suy luận của plugin → [(W_k, giây tính feature, giây chấm điểm)] theo step."""
    from qcd import gbdt
    from qcd.features import CONTENT_DERIVED, FEATURES, Tracker
    tr, w, out = Tracker(task), 0.0, []
    for step in steps:
        t0 = time.perf_counter()
        f = tr.update(step)
        if agent == "mini-SWE-agent":  # như features.main: để trống feature suy từ nội dung sửa SAU update (#11, #13)
            f.update(dict.fromkeys(CONTENT_DERIVED))
        t1 = time.perf_counter()
        w = max(0.0, w + max(min(gbdt.margin(model, [f[k] for k in FEATURES]) - logit_pi, c), -c) - delta)  # như llr_stats + detect.cusum
        out.append((w, t1 - t0, time.perf_counter() - t1))
    return out


def latency(p3_final, processed=p3.PROCESSED, results_root=p3.ROOT / "results", note=""):
    """E2 (§4.6): mọi run `include` một lần, M1 seed 0 của outer fold chứa run; tự kiểm W_k với predictions.parquet ≤ 1e-6."""
    import pandas as pd
    import psutil
    from qcd import gbdt, textops
    from qcd.features import steps_from_frame
    started, start = p3._now(), p3._git_state()
    P = _params(p3_final)
    path, out_dir, pis, models = pred_path(p3_final, P), pathlib.Path(P["outputs"]), fit_params(p3_final), {}
    for k in range(5):
        f = out_dir / f"m1_outer{k}_seed0.json"
        if p3.sha256(f) != P["outputs_sha256"][f.name]:
            raise RuntimeError(f"{f}: sha256 không khớp params.json")
        cfg = P["selected"]["M1"][str(k)]
        models[k] = (gbdt.load(f), math.log(pis[("M1", k, 0)] / (1 - pis[("M1", k, 0)])), cfg["delta"], cfg["c"])
    ref = {r.traj_id: r.stats for r in pd.read_parquet(path, columns=["traj_id", "stats"], filters=[("method", "==", "M1"), ("seed", "==", 0),
                                                                                                    ("role", "==", "test")]).itertuples(index=False)}
    info = pd.read_parquet(os.path.join(processed, "runs.parquet"), columns=["traj_id", "agent", "task", "fold", "include"])
    info = info[info["include"]].set_index("traj_id")
    steps = pd.read_parquet(os.path.join(processed, "steps.parquet"), filters=[("traj_id", "in", list(info.index))]).sort_values(["traj_id", "k"])
    none, orig = [0], textops.ruff_findings

    def counted(code):  # đếm số lần ruff trả None (timeout hoặc lỗi): nguyên nhân cần kiểm đầu tiên nếu tự kiểm lệch
        res = orig(code)
        none[0] += res is None
        return res

    textops.ruff_findings, times, worst = counted, [], 0.0
    try:
        cpu0 = psutil.cpu_percent(interval=1)
        for tid, g in steps.groupby("traj_id", sort=False):
            r = info.loc[tid]
            res = replay(r.task or "", r.agent, steps_from_frame(g), *models[int(r.fold)])
            worst = max(worst, abs(len(res) - len(ref[tid])), *(abs(w - x) for (w, _, _), x in zip(res, ref[tid])))
            times += [(r.agent, tf, ts) for _, tf, ts in res]
        cpu1 = psutil.cpu_percent(interval=1)
    finally:
        textops.ruff_findings = orig
    if not worst <= LATENCY_TOL:
        raise RuntimeError(f"tự kiểm P4-D16: thống kê phát lại lệch {worst:.2e} > {LATENCY_TOL}; ruff trả None {none[0]} lần")
    tm = pd.DataFrame(times, columns=["agent", "feature", "score"]).assign(total=lambda d: d.feature + d.score)
    rows = [{"section": "time_ms", "scope": scope, "metric": f"{part}_p{q}", "value": float(x[part].quantile(q / 100)) * 1000, "n_steps": len(x)}
            for scope, x in [("all", tm)] + list(tm.groupby("agent")) for part in ("total", "feature", "score") for q in (50, 95, 99)]
    params = {"p3_final": str(p3_final), "inputs_sha256": {"predictions.parquet": P["outputs_sha256"]["predictions.parquet"],
              **{n: P["outputs_sha256"][n] for n in (f"m1_outer{k}_seed0.json" for k in range(5))}, **p3.input_hashes(processed)},
              "max_abs_diff": worst, "ruff_none": none[0], "cpu_percent_start": cpu0, "cpu_percent_end": cpu1, "note": note,
              "runs": len(info), "steps": len(tm)}
    return p3.write_run("p4-latency", rows, params, started, results_root, start=start)


def main(argv=None):
    ap = argparse.ArgumentParser(description="P4 phần đánh giá (design P4 §4.5–§4.6).")
    ap.add_argument("cmd", choices=("evaluate", "latency"))
    ap.add_argument("--p3-final", required=True)
    ap.add_argument("--ablate-final")
    ap.add_argument("--rq3")
    ap.add_argument("--note", default="")
    ap.add_argument("--processed", default=str(p3.PROCESSED))
    a = ap.parse_args(argv)
    if a.cmd == "evaluate" and not (a.ablate_final and a.rq3):
        ap.error("evaluate cần --ablate-final và --rq3")
    if p3._git_state()[1]:
        raise SystemExit("qcd/ có thay đổi chưa commit: commit trước rồi mới chạy (CLAUDE.md §12)")
    if a.cmd == "evaluate":
        print(evaluate(a.p3_final, a.ablate_final, a.rq3, a.processed))
    else:
        print(latency(a.p3_final, a.processed, note=a.note))


if __name__ == "__main__":
    main()
```

- [ ] **Bước 4: Chạy test, thấy pass.**
  - Run: `python -m pytest -q tests/test_p4_eval.py tests/test_p4_real.py`
  - Expected: 11 passed (test phát lại đọc 12 run thật, khoảng 5 s).

- [ ] **Bước 5: Commit:** `feat(p4): đo độ trễ bằng phát lại qua đường suy luận của plugin; CLI p4_eval`.

### Task 8: Script sinh bảng báo cáo (trước E1)

**Files:** Create `docs/2026-10-22-p4-design/scripts/render_report.py`; Modify `tests/test_p4_eval.py` (thêm cuối file).

**Interfaces:**
- Consumes: section và cột của `table.csv` E1 (P4-D17), E2 (`time_ms`).
- Produces: `bang-chinh.md` (Bảng 1–8 theo design §4.7) và `phu-luc.md` (mọi section trừ các section ngưỡng).

- [ ] **Bước 1: Viết test fail** — thêm vào cuối `tests/test_p4_eval.py`:

```python
def test_render_report_writes_main_tables_and_appendix(e2e, tmp_path):
    """Script sinh bảng (design P4 §4.7) chạy được trên output của E1; danh sách bảng cố định trong script."""
    import subprocess
    import sys
    script = p3.ROOT / "docs" / "2026-10-22-p4-design" / "scripts" / "render_report.py"
    subprocess.run([sys.executable, "-I", "-X", "utf8", str(script), str(tmp_path), str(e2e["ev"])], check=True, cwd=p3.ROOT, capture_output=True)
    main = (tmp_path / "bang-chinh.md").read_text(encoding="utf-8")
    assert all(f"## Bảng {i}" in main for i in (1, 2, 3, 4, 5, 6, 7)) and "## Bảng 8" not in main
    assert all(f"## {s}" in (tmp_path / "phu-luc.md").read_text(encoding="utf-8") for s in ("metric", "sens6", "faap", "f1"))
```

- [ ] **Bước 2: Chạy test, thấy fail.**
  - Run: `python -m pytest -q tests/test_p4_eval.py::test_render_report_writes_main_tables_and_appendix`
  - Expected: FAIL với `CalledProcessError` (script chưa có).

- [ ] **Bước 3: Viết script** — tạo `docs/2026-10-22-p4-design/scripts/render_report.py`:

```python
"""Sinh bảng chính và phụ lục của báo cáo P4 từ table.csv của run E1 (và E2), theo danh sách bảng chốt ở design P4 §4.7.

Chạy từ gốc repo (chỉ đọc results/):
  python -I -X utf8 docs/2026-10-22-p4-design/scripts/render_report.py <thư mục ra> results/p4-eval/<run> [results/p4-latency/<run>]
Ghi <thư mục ra>/bang-chinh.md và <thư mục ra>/phu-luc.md. Danh sách bảng cố định trong file này và được commit trước run E1.
"""
import pathlib
import sys

import pandas as pd

RQ2 = ["M1", "M2", "B0", "B1", "B2", "B3", "B4", "B1'"]
RQ1 = ["M1", "A1", "A2", "A3", "A4", "A1e", "A1t", "M1k"]
AGENTS = ["OpenHands", "SWE-agent", "Terminus2", "mini-SWE-agent"]
APPENDIX = ["metric", "cp", "edd_paired", "pfa_expected", "sens1", "sens2", "sens5a", "sens5b", "sens6", "faap", "position", "f1", "rq3_n"]


def fmt(r):
    """mean ± sd [lo; hi]; ô không xác định ghi số seed xác định (P4-D10)."""
    if r is None:
        return "—"
    if pd.isna(r.get("mean")):
        k = r.get("n_seeds_defined")
        return f"không xác định ({int(k)}/5 seed)" if not pd.isna(k) else "—"
    s = f"{r['mean']:.3f}" + (f" ± {r['sd']:.3f}" if not pd.isna(r.get("sd")) else "")
    return s + (f" [{r['lo']:.3f}; {r['hi']:.3f}]" if not pd.isna(r.get("lo")) else "")


def pick(t, **kw):
    m = t
    for k, v in kw.items():
        m = m[m[k].isna()] if v is None else m[m[k] == v]
    return None if m.empty else m.iloc[0].to_dict()


def table(header, rows):
    return "\n".join(["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows]) + "\n"


def main_tables(t, ev, lat):
    out, src = [], f"Nguồn: `{ev}/table.csv`."
    met = t[t.section == "metric"]
    cols = ["pfa_run", "pfa_task", "detect", "premature", "missed", "edd_median"]
    for alpha in (0.1, 0.05):
        out.append(f"## Bảng 1 — RQ2, phạm vi gộp, α = {alpha}\n\n{src}\n\n" + table(
            ["Phương pháp", *cols], [[m, *(fmt(pick(met, method=m, scope="all", alpha=alpha, metric=c)) for c in cols)] for m in RQ2]))
    tst = t[t.section == "test"]
    out.append(f"## Bảng 2 — Kiểm định (hoán vị đổi dấu ở mức task, Holm trong họ)\n\n{src}\n\n" + table(
        ["Họ", "So với", "Phạm vi", "Δ tỷ lệ phát hiện [CI]", "Thống kê", "p", "p Holm"],
        [[r.family, r.ref, r.scope, fmt(r._asdict()), f"{r.stat:.3f}", f"{r.p:.5f}", f"{r.p_holm:.5f}"] for r in tst.itertuples(index=False)]))
    exp = t[t.section == "pfa_expected"]
    for alpha in (0.1, 0.05):
        rows = [[m, *(fmt(pick(met, method=m, scope=a, alpha=alpha, metric=c)) for a in AGENTS for c in ("pfa_task", "detect"))] for m in RQ2]
        rows.append(["kỳ vọng 1 − r/(n+1)", *(x for a in AGENTS for x in (fmt(pick(exp, scope=a, alpha=alpha)), ""))])
        out.append(f"## Bảng 3 — RQ2 theo scaffold, α = {alpha}\n\n{src}\n\n" + table(
            ["Phương pháp", *(f"{a}: {c}" for a in AGENTS for c in ("pfa_task", "detect"))], rows))
    for alpha in (0.1, 0.05):
        out.append(f"## Bảng 4 — RQ1, α = {alpha}\n\n{src} A1 được kiểm định trên phạm vi G3.\n\n" + table(
            ["Biến thể", "detect (gộp)", "pfa_task (gộp)", "detect (G3)", "pfa_task (G3)"],
            [[m, *(fmt(pick(met, method=m, scope=s, alpha=alpha, metric=c)) for s in ("all", "G3") for c in ("detect", "pfa_task"))] for m in RQ1]))
    a3, b3 = t[t.section == "rq3a"], t[t.section == "rq3b"]
    out.append(f"## Bảng 5 — RQ3, cách (a): ngưỡng từ scaffold nguồn\n\n{src}\n\n" + table(
        ["Scaffold đích", *(f"α = {al}: {c}" for al in (0.1, 0.05) for c in ("pfa_task", "detect"))],
        [[a, *(fmt(pick(a3, scope=a, alpha=al, metric=c)) for al in (0.1, 0.05) for c in ("pfa_task", "detect"))] for a in AGENTS]))
    out.append(f"## Bảng 5b — RQ3, cách (b): ngưỡng từ n task đích (trung bình ± độ lệch chuẩn qua 100 lần rút)\n\n{src}\n\n" + table(
        ["Scaffold đích", "n", *(f"α = {al}: {c}" for al in (0.1, 0.05) for c in ("pfa_task", "detect"))],
        [[a, int(n), *(fmt(pick(b3, scope=a, n=n, alpha=al, metric=c)) for al in (0.1, 0.05) for c in ("pfa_task", "detect"))]
         for a in AGENTS for n in sorted(b3[b3.scope == a].n.unique())]))
    orc = t[t.section == "oracle"]
    for beta in (0.1, 0.05):
        out.append(f"## Bảng 6 — Phát hiện ở PFA khớp nhau (ngưỡng oracle trên run S của fold test), β = {beta}; chỉ mô tả\n\n{src}\n\n" + table(
            ["Phương pháp", *(f"{s}: {c}" for s in ("all", *AGENTS) for c in ("detect", "pfa_task"))],
            [[m, *(fmt(pick(orc, method=m, scope=s, alpha=beta, metric=c)) for s in ("all", *AGENTS) for c in ("detect", "pfa_task"))] for m in RQ2[:-1]]))
    loc = ["loc_in_G", "loc_within_0", "loc_within_1", "loc_within_3"]
    for alpha in (0.1, 0.05):
        out.append(f"## Bảng 7 — Định vị trên run phát hiện, phạm vi gộp, α = {alpha}\n\n{src}\n\n" + table(
            ["Phương pháp", *loc], [[m, *(fmt(pick(met, method=m, scope="all", alpha=alpha, metric=c)) for c in loc)] for m in ("M1", "M2", "B2", "B3")]))
    if lat is not None:
        tl = pd.read_csv(pathlib.Path(lat) / "table.csv")
        cols = [f"{p}_p{q}" for p in ("total", "feature", "score") for q in (50, 95, 99)]
        out.append(f"## Bảng 8 — Độ trễ M1 (ms mỗi step)\n\nNguồn: `{lat}/table.csv`.\n\n" + table(
            ["Phạm vi", "Số step", *cols], [[s, int(g.n_steps.iloc[0]), *(f"{g[g.metric == c].value.item():.2f}" for c in cols)]
                                           for s, g in tl[tl.section == "time_ms"].groupby("scope", sort=False)]))
    return "# P4 — Bảng chính\n\n" + "\n".join(out)


def appendix(t, ev):
    out = [f"# P4 — Phụ lục\n\nNguồn: `{ev}/table.csv`. Mỗi section một bảng, đủ mọi hàng (trừ các section ngưỡng).\n"]
    for sec in APPENDIX:
        g = t[t.section == sec]
        cols = [c for c in ("method", "ref", "scope", "alpha", "metric", "seed", "n") if c in g and g[c].notna().any()]
        out.append(f"## {sec}\n\n" + table([*cols, "giá trị", "n_runs", "n_tasks"],
                                           [[*("" if pd.isna(r[c]) else r[c] for c in cols), fmt(r), *("" if pd.isna(r[c]) else int(r[c]) for c in ("n_runs", "n_tasks"))]
                                            for r in (x._asdict() for x in g.itertuples(index=False))]))
    return "\n".join(out)


if __name__ == "__main__":
    out_dir, ev, lat = pathlib.Path(sys.argv[1]), sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else None)
    t = pd.read_csv(pathlib.Path(ev) / "table.csv")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "bang-chinh.md").write_text(main_tables(t, ev, lat), encoding="utf-8")
    (out_dir / "phu-luc.md").write_text(appendix(t, ev), encoding="utf-8")
    print(out_dir)
```

- [ ] **Bước 4: Chạy cả bộ test.**
  - Run: `python -m pytest -q tests/`
  - Expected: 245 passed (216 test cũ + 29 test mới), khoảng 4–5 phút.

- [ ] **Bước 5: Commit:** `feat(p4): script sinh bảng báo cáo P4, chốt trước run đánh giá`.

### Task 9: Code review độc lập trước khi chạy

- [ ] **Bước 1:** Gọi skill `code-review` (hoặc một subagent mới, model mạnh nhất, theo `superpowers:requesting-code-review`) trên diff từ commit của plan này tới HEAD. Đưa kèm:
  - design P4, amendment 2, plan này, mục Review Focus;
  - yêu cầu kiểm riêng:
    - mọi đường đi tới dữ liệu fit của T1–T3 (rò fold test hoặc fold hiệu chỉnh; RQ3: rò scaffold đích);
    - mọi đường tính ngưỡng trong E1 chỉ đọc run S của fold hiệu chỉnh;
    - từng định nghĩa metric so với P4-D9 đến P4-D19 và amendment 2 E1–E10;
    - mã hóa run lỗi; quy tắc "không xác định"; CI của trung bình 5 seed;
    - kiểm định so với Phần B §6 (f_r, D_t, công thức p, Holm theo họ).
- [ ] **Bước 2: Sửa** từng phát hiện Critical/Important theo TDD: viết test tái hiện, thấy fail, sửa, rồi chạy `python -m pytest -q tests/`.
  - Phát hiện nào đụng tới thủ tục (không chỉ là lỗi cài đặt) thì **dừng, hỏi user**, vì cần amendment.
  - Phát hiện Minor: ghi lại kèm lý do không sửa.
- [ ] **Bước 3: Commit:** `fix(p4): sửa theo code review` (nếu có sửa).

### Checkpoint với user trước khi chạy

- [ ] Báo user:
  - kết quả code review;
  - ước tính: T1 ≤ 46 phút, T2 khoảng 10–30 phút, T3 15–60 phút, E1 10–20 phút, E2 10–30 phút (máy rảnh);
  - máy phải bật liên tục, tắt chế độ ngủ; không commit trong khoảng chạy.
- [ ] Hỏi user chạy ngay hay chờ.

### Task 10: Chạy T1 — `ablate tune`

- [ ] **Bước 1:** Kiểm `git status --porcelain qcd` rỗng. Chạy nền: `python -I -X utf8 qcd/p4.py ablate tune`. Ước ≤ 46 phút. Bị ngắt thì chạy lại đúng lệnh: các khối đã xong được đọc từ cache.
- [ ] **Bước 2:** Đọc `params.json`:
  - `selected` có đủ 6 biến thể × 5 outer;
  - `failed_runs`;
  - `code_dirty: false`.
  - Không đọc hay ghi số mục tiêu tune nào vào tài liệu ở bước này; chỉ kiểm cấu trúc.
- [ ] **Bước 3: Commit run:** `feat(p4): run ablate tune (6 biến thể M1)`.

### Task 11: Chạy T2 — `ablate final`

- [ ] **Bước 1:** Chạy nền: `python -I -X utf8 qcd/p4.py ablate final --tune results/p4-ablate-tune/<run Task 10>`. Ước 10–30 phút.
- [ ] **Bước 2:** Đọc `params.json`:
  - `failed_runs`, `h_inf`, `h_zero`;
  - `stop_i_trigger`;
  - `code_dirty: false`.
  - Tripwire hoặc lỗi fit → dừng: tripwire thì debug bằng `superpowers:systematic-debugging`; lỗi fit thì hỏi user (amendment 1 E2.4).
  - **Exit code 11** (điểm dừng (i) của biến thể kích hoạt ở seed 0): làm theo P4-D2, tức amendment 1 E1.7. Debug tìm lỗi code; lỗi code → sửa, chạy lại từ bước bị ảnh hưởng; không có lỗi → báo user, đi tiếp.
- [ ] **Bước 3: Commit run:** `feat(p4): run ablate final (6 biến thể × 5 outer × 5 seed; dự đoán trên D:)`.

### Task 12: Chạy T3 — `rq3`

- [ ] **Bước 1:** Chạy nền: `python -I -X utf8 qcd/p4.py rq3`.
- [ ] **Bước 2: Đo sớm:** sau khoảng 15 phút, đếm file `rq3-*.json` trong `data/processed/codetracebench-aa213b8/p4/cache-*/` (mỗi file là phần tune của một cặp (k, t)), rồi ngoại suy cho 20 cặp. Ngoại suy > 3 giờ → hỏi user (P4 design §8).
- [ ] **Bước 3:** Đọc `params.json`:
  - `selected` có đủ 20 cặp `k:t`;
  - `failed_runs`;
  - `code_dirty: false`.
- [ ] **Bước 4: Commit run:** `feat(p4): run rq3 (20 cặp fold × scaffold đích × 5 seed; dự đoán trên D:)`.

### Mốc đóng băng

- [ ] Kiểm và ghi lại trước khi chạy E1:
  - chưa có thư mục `results/p4-eval/`;
  - `git log` cho thấy commit của amendment 2 (`b54617c`, chốt ở `a53163a`) có trước `started_at` của 3 run T1–T3;
  - 3 run có `code_dirty: false`;
  - `git diff --stat <commit của run T1> HEAD -- qcd ':(exclude)qcd/p4_eval.py' ':(exclude)qcd/metrics.py'` rỗng: code train không đổi. Code đánh giá được sửa nếu có lý do ghi trong commit (sửa sau code review Task 9, ruling trong ledger).

### Task 13: Chạy E1 — `evaluate`

- [ ] **Bước 1:** Kiểm RAM trống ≥ 4 GB (`psutil.virtual_memory().available`). Ít hơn → hỏi user.
- [ ] **Bước 2:** Chạy nền: `python -I -X utf8 qcd/p4_eval.py evaluate --p3-final results/p3-final/20261022-003359_seed0 --ablate-final results/p4-ablate-final/<run Task 11> --rq3 results/p4-rq3/<run Task 12>`. Ước 10–20 phút. Lệnh chỉ in đường dẫn run.
- [ ] **Bước 3:** Đọc `params.json`:
  - `selfcheck`: mọi `mismatch` = 0;
  - `rq3_feasible_n` khớp `RQ3_USED`;
  - `failed_runs`, `h_inf`, `pfa_flags`;
  - `a20_flag`;
  - `input_commits`: với run T2 và T3, diff của `qcd/` tới HEAD chỉ có thể chạm `p4_eval.py`, `metrics.py` (code đánh giá), không chạm code train; với run P3, diff chỉ gồm 1 dòng của `models.py` và các file `metrics.py`, `p4.py`, `p4_eval.py`;
  - `code_dirty: false`.
  - Tự kiểm lệch → run đã dừng; debug bằng `superpowers:systematic-debugging`.
  - `a20_flag: true` → báo user trước khi viết báo cáo (P4-D14).
- [ ] **Bước 4: Commit run:** `feat(p4): run đánh giá E1 trên fold test`.
- [ ] **Bước 5:** Nếu sau bước này phát hiện lỗi code (theo định nghĩa ở amendment 2 E9.1): sửa theo TDD, commit, chạy lại E1 thành run mới; báo cáo ghi cả hai run. Thay đổi khác → dừng, hỏi user (amendment 3).

### Task 14: Chạy E2 — `latency`

- [ ] **Bước 1:** Hỏi user: máy có rảnh trong khoảng 10–30 phút tới không (đóng các việc nặng khác). Ghi câu trả lời vào `--note`.
- [ ] **Bước 2:** Chạy: `python -I -X utf8 qcd/p4_eval.py latency --p3-final results/p3-final/20261022-003359_seed0 --note "<ghi chú của user>"`.
- [ ] **Bước 3:** Đọc `params.json`: `max_abs_diff` ≤ 1e-6, `ruff_none`, `cpu_percent_start`/`end`, `code_dirty: false`.
  - Tự kiểm lệch → run đã dừng. Kiểm `ruff_none` trước (máy bận làm ruff timeout); rồi debug.
- [ ] **Bước 4: Commit run:** `feat(p4): run đo độ trễ M1`.

### Task 15: Báo cáo số liệu và bảng tham chiếu LLM

- [ ] **Bước 1: Sinh bảng:** `python -I -X utf8 docs/2026-10-22-p4-design/scripts/render_report.py docs/<ngày>-p4-results results/p4-eval/<run E1> results/p4-latency/<run E2>`.
- [ ] **Bước 2: Viết `docs/<ngày>-p4-results/report.md`:**
  - dẫn bảng chính từ `bang-chinh.md` (không chép tay số);
  - mỗi bảng có đường dẫn run;
  - nêu các ô PFA bị gắn cờ (P4-D18), cờ A20, số run lỗi, số ô h = +∞;
  - nêu các giới hạn ở design §11;
  - trình bày số, không kết luận phương pháp nào tốt hơn (CLAUDE.md §4); câu "khác biệt có ý nghĩa" chỉ dùng đúng như P4-D11.
- [ ] **Bước 3: Viết `docs/<ngày>-p4-results/llm-reference.md`:**
  - cột: nguồn, phương pháp, metric, số "theo tác giả", thiết lập (offline/online, tập dữ liệu, dự đoán một tập bước hay một bước), lý do không so trực tiếp (#13.4), trạng thái citation;
  - số CodeTracer lấy từ `docs/2026-10-21-p2-design/research-notes.md` §3; số monitor của Failure-as-a-Process lấy từ bài/repo gốc;
  - mọi citation ghi "chưa xác minh" cho tới khi user tự tra (CLAUDE.md §1).
- [ ] **Bước 4: Review 3 vòng** (CLAUDE.md §6), ghi kết quả vào cuối `report.md`. Vòng 1 đối chiếu mọi số với `table.csv` bằng script; vòng 3 bằng subagent context sạch.
- [ ] **Bước 5: Commit:** `docs(p4): báo cáo số liệu P4 và bảng tham chiếu LLM`.

### Task 16: Cập nhật tài liệu và báo user

- [ ] **Bước 1: Cập nhật:**
  - plan tổng thể, mục P4: dòng trạng thái (run, cờ, đường dẫn báo cáo);
  - `CLAUDE.md` §0: trạng thái P4;
  - `README.md`: lệnh chạy P4.
  - Mọi số lấy từ `params.json` / `table.csv` (CLAUDE.md §4).
- [ ] **Bước 2: Kiểm `verification-before-completion`:** đối chiếu P4-1 đến P4-10 của design và T1–T4 của plan với file thật.
- [ ] **Bước 3: Commit:** `docs(p4): trạng thái P4 sau khi chạy`.
- [ ] **Bước 4: Báo user:** đường dẫn báo cáo; cờ PFA và A20; số run lỗi; thời gian chạy; các bước tiếp theo (#6: chuẩn bị arXiv; P5).

---

## 6. Chi phí ước lượng và điểm dừng

**Đo khi lập plan** (2026-10-22, không lưu thành run, chỉ để lên lịch):
- E1, các section vectơ trên 2.765 run tổng hợp (task, quần thể và báo động đều ngẫu nhiên): metric chính 389 s; kiểm định 4,8 s; độ nhạy 5 và 9 32 s; F1 0,2 s.
- `first_alarm`: 0,021 ms mỗi lần gọi (55.300 lần trên thống kê tổng hợp).
- Test trên dữ liệu thật: fit lại một model M1 trên 3 fold train mất khoảng 1 phút, gồm 30 s nạp dữ liệu.

**CPU** (ước lượng thô):

| Việc | Ước lượng | Căn cứ |
|---|---|---|
| Task 1–8 (code + test) | Bộ test mới chạy khoảng 3 phút | Đo khi chạy thử |
| T1 (Task 10) | ≤ 46 phút | Tune M1 ở P3: 454,7 s cho 300 lần fit (`results/p3-tune/20261021-223406_seed0`); 6 biến thể |
| T2 (Task 11) | 10–30 phút | 150 lần fit trên 3 fold; final P3 (gồm B3) mất 23 phút |
| T3 (Task 12) | 15–60 phút | 1.200 lần fit trên khoảng 3/8 số step của P3, cộng 100 lần fit trên 2 fold |
| E1 (Task 13) | 10–20 phút | Đo ở trên |
| E2 (Task 14) | 10–30 phút | Khoảng bằng thời gian tính bảng feature, cộng `gbdt.py` |
| **Tổng thời gian máy của Task 10–14** | **Khoảng 1,5–3 giờ** | |

**Công sức user:**
- duyệt plan này;
- checkpoint trước Task 10;
- xác nhận máy rảnh trước Task 14;
- được báo khi chạm điểm dừng hoặc cờ A20;
- duyệt báo cáo (Task 15).

**Điểm dừng:**
- Task 9: phát hiện review đụng tới thủ tục → hỏi user (cần amendment).
- Task 10–12: tripwire, lỗi fit → debug hoặc hỏi user (amendment 1 E2.4); điểm dừng (i) của biến thể → P4-D2; T3 ngoại suy > 3 giờ → hỏi user.
- Mốc đóng băng: thiếu điều kiện nào → không chạy E1.
- Task 13: tự kiểm lệch → debug; RAM < 4 GB → hỏi user; cờ A20 → báo user.
- Task 14: tự kiểm lệch → debug (kiểm `ruff_none` trước).
- Kết quả âm tính **không** phải điểm dừng (plan tổng thể §5).

## 7. Pre-mortem

**Nguyên nhân có khả năng cao nhất khiến P4 thất bại: một lỗi âm thầm trong code đánh giá, chỉ lộ ra sau khi E1 đã mở fold test.** Khi đó phải chạy lại E1, và bài phải giải trình vì sao có hai run. Plan phòng ở 4 chỗ:
- test đầu cuối trên dữ liệu tổng hợp: ba kết cục cộng bằng 1 ở mọi ô; một metric tính lại trực tiếp từ dự đoán và ngưỡng đã ghi phải khớp;
- tự kiểm trong E1: 2.600 ô ngưỡng của P3 và T2 tái lập trùng tuyệt đối; sha256 của mọi file dự đoán; danh sách n khả thi;
- code review độc lập ở Task 9, kiểm từng định nghĩa metric so với P4-D9 đến P4-D19;
- định nghĩa "lỗi code" và quy tắc amendment 3 có từ trước (amendment 2 E9), nên sửa sau E1 không thành đổi phân tích âm thầm.

**Nguyên nhân thứ hai: so sánh ở endpoint chính bị lẫn với chênh lệch PFA giữa các phương pháp.** Plan phòng bằng:
- báo PFA cạnh tỷ lệ phát hiện, kèm kỳ vọng 1 − r/(n+1) và cờ (P4-D18);
- phân tích mô tả ở PFA khớp nhau, đăng ký trước E1 (P4-D19).

**Nguyên nhân thứ ba: diễn giải vượt dữ liệu trong báo cáo** (chọn bảng sau khi thấy số, viết "tốt hơn" khi chưa có kiểm định). Plan phòng bằng:
- danh sách bảng chính và script sinh bảng được commit trước E1;
- báo cáo không kết luận phương pháp nào tốt hơn (CLAUDE.md §4); review 3 vòng, vòng 3 bằng subagent context sạch.

**Nguyên nhân thứ tư: run dài hỏng giữa chừng** (máy ngủ, Windows update, RAM bị việc khác của user chiếm). Plan phòng bằng: cache theo khối ở T1 và T3; kiểm RAM trước E1; checkpoint với user trước khi chạy.

## 8. Kết quả review 3 vòng (CLAUDE.md §6)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Kết quả | Bằng chứng / xử lý |
|---|---|---|
| Code chạy được | Đạt | Chạy thử trên bản sao của repo trong scratchpad, 2026-10-22. Các file test mới: `test_metrics` 10, `test_models` 1 (mới), `test_p4` 6, `test_p4_eval` 10, `test_p4_real` 2; đều pass. Cả bộ test của bản sao: 245 passed trong 4 phút 23 giây. 4 cảnh báo đều là `DeprecationWarning` có sẵn của `tests/test_textops.py`. |
| Code trong plan trùng code đã chạy | Đạt | Code được chèn tự động từ file đã chạy. Script đối chiếu ghép lại các khối code của plan theo thứ tự task rồi so với từng file: `tests/test_models.py` (1 khối) trùng; `qcd/models.py` (1 khối) trùng; `tests/test_p4_real.py` (2 khối) trùng; `tests/test_metrics.py` (1 khối) trùng; `qcd/metrics.py` (1 khối) trùng; `tests/test_p4.py` (2 khối) trùng; `qcd/p4.py` (2 khối) trùng; `tests/test_p4_eval.py` (4 khối) trùng; `qcd/p4_eval.py` (3 khối) trùng; `docs/2026-10-22-p4-design/scripts/render_report.py` (1 khối) trùng. |
| Đã sửa trong lúc chạy thử | 6 chỗ | (1) `ratio` trả `inf` khi mẫu số 0 mà tử số dương; nay trả NaN, có test. (2) Bản nháp đầu của phần độ nhạy lồng vòng lặp sai; viết lại thành mỗi section một hàm. (3) Độ nhạy 2 tính ngưỡng gộp 4 lần cho mỗi fold; nay tính 1 lần. (4) Thiếu phép tự kiểm "danh sách n khả thi lệch thiết kế thì dừng" (P4-D7); đã thêm, kèm test. (5) Đổi tên `test_section` thành `perm_section` để không lẫn với hàm test của pytest. (6) Số lần rút bootstrap và hoán vị được đọc lúc gọi hàm, để test dùng số nhỏ. |
| Kiểm trên dữ liệu thật, không tính metric | Đạt | (a) Fit lại M1 outer 0 seed 0 cho đúng sha256 của `m1_outer0_seed0.json` (`test_m1_refit_reproduces_p3_model`). (b) Phát lại 12 run khớp thống kê M1 của P3, sai số ≤ 1e-6 (`test_replay_matches_p3_m1_statistics`). (c) 1.400 ô ngưỡng của P3 tính lại từ dự đoán trùng tuyệt đối với `table.csv` của run final P3: 0 ô lệch, 2.765 run (lệnh một dòng, không lưu thành run). |
| Số liệu | Đạt | 216 test hiện có: `pytest --collect-only` trên repo thật. 454,7 s và 23 phút: run P3 (dẫn ở §6). Cỡ nhóm feature 18/19/8/4: `qcd/features.py`. Thời gian E1 và `first_alarm`: đo khi lập plan, không lưu thành run. |
| Phiên bản | Đạt | scipy 1.15.3 (kiểm khi lập plan); các thư viện khác như run P3 (`env.txt` của `results/p3-final/20261022-003359_seed0`). |
| Đo hay minh họa | Đạt | Mọi con số chi phí ghi rõ là ước lượng thô hoặc đo khi lập plan. Bảng tổng hợp sinh từ dữ liệu giả chỉ để xem định dạng, không đưa vào bài. |

### Vòng 2 — Thẩm định thiết kế

- **Đủ 6 phần theo §5:** §1 DoD, §2 ẩn số, §3 phương án, §5 các task có checkpoint, §6 chi phí và điểm dừng, §7 pre-mortem.
- **DoD đo được:** T1–T4 và P4-1 đến P4-10 của thiết kế đều trỏ tới lệnh, file, section hoặc `git log`.
- **Ẩn số được giải quyết trước khi thực thi:**
  - `m1_fit` với ma trận khác 49 cột: đã sửa và có test hồi quy;
  - phát lại khớp bảng feature, kể cả mini-SWE-agent: đã kiểm trên 12 run thật;
  - ngưỡng đọc lại từ `table.csv` trùng tuyệt đối: đã kiểm trên 1.400 ô thật;
  - thời gian E1: đã đo trên dữ liệu tổng hợp cỡ thật.
  - Còn lại là ước lượng có điểm dừng: chi phí T3 (đo sớm ở Task 12), RAM của E1 (kiểm ở Task 13), máy rảnh cho E2 (hỏi ở Task 14).
- **Rò nhãn và fold test:**
  - test spy kiểm mọi lần fit của T2 và T3 (fold, quần thể, scaffold nguồn);
  - danh sách trắng của RQ3 trong `p4.allowed`;
  - mọi ngưỡng của E1 tính bằng `p3.calibrate` hoặc `conformal_threshold` trên run S của fold hiệu chỉnh;
  - không bước nào trước E1 tính metric trên fold test.
- **Nhất quán với quyết định:** #18 (thiết kế P4, amendment 2), #17 (PFA trên fold test cho mọi phương pháp), #13 (kiểm định hoán vị, hiệu chỉnh 1 run mỗi task), #11 (FaaP chỉ để đánh giá; `table.csv` không có dòng theo run).

### Vòng 3 — Phản biện

1. **"Code đánh giá được viết khi đã thấy kết quả P3 trên fold hiệu chỉnh. Có thể nó đã được chỉnh cho có lợi không?"**
   - Mọi định nghĩa trong code là định nghĩa của Phần B và amendment 2, chốt trước khi code. Amendment 2 ghi rõ đã thấy gì.
   - Code và script sinh bảng được commit và review trước T1, tức trước khi có bất kỳ dự đoán mới nào. Danh sách bảng chính cố định trong script.
2. **"E1 dùng ngưỡng tính lại hay ngưỡng đã ghi?"** Tính lại từ dự đoán, rồi bắt buộc trùng tuyệt đối với ngưỡng đã ghi. Lệch → dừng. Đã kiểm trên 1.400 ô thật.
3. **Giả định và trường hợp biên chưa kiểm trên dữ liệu thật:**
   - chi phí T3 và E2: ước lượng, có điểm dừng;
   - RAM của E1 khi đọc khoảng 320 nghìn dòng dự đoán dạng list: ước 1–2 GB, kiểm trước Task 13;
   - số run ghép được với FaaP sau amendment 1 của Phần A: P0 đếm 886 run trước amendment, E1 đếm lại và ghi ở `params.json`;
   - ô có metric không xác định ở một số seed: có quy tắc và test (Review Focus 2).
4. **Mâu thuẫn với tài liệu khác:**
   - Thiết kế ước E1 ≤ 1 giờ và T3 0,5–1 giờ; plan thu hẹp còn 10–20 phút và 15–60 phút nhờ số đo khi lập plan. Không mâu thuẫn, chỉ chính xác hơn.
   - Năm chỗ câu chữ của thiết kế và một chỗ của amendment 2 được sửa cho khớp code khi lập plan (đầu file). Không chỗ nào đổi thủ tục.
5. **Chỗ "nghe xuôi tai nhưng chưa có bằng chứng":**
   - "E1 không in metric": `evaluate` chỉ trả đường dẫn và `main` chỉ in đường dẫn (đọc code); không có lệnh `print` nào khác trong `p4_eval.py`.
   - "Code train không đổi sau mốc đóng băng": kiểm bằng `git diff --stat` ở mốc đóng băng và bằng `input_commits` trong `params.json` của E1; code đánh giá nằm ở file riêng.
   - "Phát lại phủ đường suy luận của plugin": chỉ phủ phần tính feature online và `gbdt.py`, không phủ adapter hay hook (design P4-D16, §11).

