# Learning curve của M1 (X6, amendment 7) — Plan thực thi

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

- **Ngày lập:** 2026-11-02.
- **Trạng thái:** ĐÃ DUYỆT 2026-11-02 (user chọn Native; #32). Xong 2026-11-02: báo cáo được duyệt (#33).
- **Nhánh:** main, như các plan trước.
- **Quan hệ với plan khác:**
  - Plan P5 (`plans/2026-10-26-p5-plugin-rq4.md`) đang chờ user ở Task 15.
  - Plan arXiv tạm dừng ở Task 17 bước 3.
  - Plan này độc lập với cả hai. Nó không sửa file nào có sẵn trong `qcd/` và không đụng code P5 (#27, #29).

**Goal:** Đo xem tỷ lệ phát hiện của M1 có còn tăng khi lượng dữ liệu train tăng không, bằng cách train M1 trên 25/50/75/100% dữ liệu train (theo task) với đúng thủ tục P3.

**Architecture:**
- Một module mới `qcd/amend7.py` với ba lệnh `tune`, `final`, `eval`, theo khuôn của `qcd/amend3.py`. Module dùng lại `p3.tune_block`, `p3.method_stats`, `p3.tables` và các hàm metric của `p4_eval`.
- Điểm 100% chính là M1 của P3. Run final tự kiểm điểm này với dự đoán đã ghi của P3, trước khi fit các tỷ lệ khác.
- Run eval tự kiểm ngưỡng, rồi tự kiểm hồi quy LC100 với hàng M1 của E1.

**Tech Stack:** Python 3.10, numpy, pandas, pyarrow, LightGBM 4.6.0 (qua `p3.method_stats`), pytest.

**Spec:**
- Định nghĩa L1–L5: `docs/2026-11-02-learning-curve/preregistration-part-b-amendment-7.md`.
- Khi plan lệch amendment thì amendment thắng.

## Global Constraints

- **Thứ tự bắt buộc:**
  1. Amendment 7 ở trạng thái ĐÃ CHỐT được commit (Task 1).
  2. Code và test được commit (Task 2–3).
  3. Rồi mới chạy tune → final → eval (Task 4–6).
- **Không tính hay in metric nào của LC25/LC50/LC75** trước khi run eval ghi xong. `eval` chỉ in đường dẫn run.
- **Run:**
  - Không sửa tay `results/`.
  - Mọi run ghi `code_dirty: false`.
  - Không commit và không sửa `qcd/` khi run đang chạy (CLAUDE.md §12).
- **Phạm vi code:** chỉ thêm `qcd/amend7.py` và `tests/test_amend7.py`. Không sửa file nào có sẵn trong `qcd/`.
- **Sau run eval:**
  - Lỗi code (lệch câu chữ amendment 7) thì sửa và chạy lại thành run mới, ghi cả hai run.
  - Mọi thay đổi khác về định nghĩa hay cách đọc cần amendment 8. Việc này phải hỏi user.
- **Trình bày:**
  - X6 luôn kèm nhãn "khám phá, đăng ký sau khi mở fold test".
  - Câu đọc chọn đúng theo quy tắc L5, kể cả khi bất lợi cho M1.
  - Claude không kết luận "nên" hay "không nên" thêm dữ liệu. Báo cáo nêu hệ quả của từng nhánh đọc; quyết định thuộc về user (CLAUDE.md §4).
- **Commit:** conventional commits, mô tả tiếng Việt, kết thúc bằng `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Không push.

## Review Focus

1. **Rò rỉ fold:** tập con chỉ được áp vào fold train. Fold hiệu chỉnh và fold test phải đầy đủ ở mọi tỷ lệ. Test ở Task 2 kiểm tập run chấm điểm của LC25 bằng đúng tập của LC100.
2. **Tập con không lồng nhau hoặc không tất định:** đường cong sẽ nhiễu vì tập con thay đổi chứ không vì lượng dữ liệu. Test kiểm tính lồng nhau, tính tất định và số task ⌈f·n⌉ mỗi fold.
3. **LC100 lệch M1 của P3:** nếu lệch thì mọi so sánh với 100% sai. Run final tự kiểm (L3.1), run eval kiểm hồi quy với E1 (L4.3); test kiểm cả nhánh lỗi của hai phép kiểm.
4. **Tune ở tỷ lệ nhỏ không có F⁺ trong fold validation:** khi đó mục tiêu trả `None`, và `p3.select` bỏ split đó (D1). Với dữ liệu thật, mỗi fold còn khoảng 50 run F⁺ ở 25%, nên trường hợp này không xảy ra (amendment 7, bảng đếm). Test tổng hợp chạy qua đường này.
5. **Lượt rút ghép sai với seed:** seed s phải fit trên L(f, s). Test spy `method_stats` kiểm tập task của mỗi lần fit.

---

## Phần A — Sáu mục theo CLAUDE.md §5

### A1. Mục tiêu và tiêu chí nghiệm thu (DoD)

**Mục tiêu:** trả lời một câu hỏi khám phá: trong khoảng 50–100% dữ liệu train, tỷ lệ phát hiện của M1 có tăng theo lượng dữ liệu không. Câu trả lời giúp user quyết định có đi tìm thêm dữ liệu cùng loại hay không.

**DoD (kiểm từng mục):**
1. Amendment 7 ĐÃ CHỐT được commit. Thời điểm commit sớm hơn `started_at` của run tune. Kiểm bằng `git log` và `params.json`.
2. `python -m pytest -q tests/` xanh toàn bộ, gồm `tests/test_amend7.py`.
3. Có ba run, mỗi run ghi `code_dirty: false`:
   - `results/amend7-tune/<run>`;
   - `results/amend7-final/<run>`: `lc100_max_abs_diff` ≤ 1e-9, `stop_i_trigger` rỗng, hoặc đã xử lý theo L3.4;
   - `results/amend7-eval/<run>`: tự kiểm ngưỡng 0 ô lệch, tự kiểm hồi quy 0 giá trị lệch.
4. Báo cáo `docs/2026-11-02-learning-curve/report.md` có:
   - bảng detect và pfa_task theo f ∈ {25, 50, 75, 100}% × α;
   - g và g₂ kèm CI;
   - câu đọc chọn theo L5;
   - số của B0 dẫn từ E1;
   - kết quả review 3 vòng.
   - Mọi số đối chiếu được với `table.csv` của run eval.
5. `decisions.md` có hai mục: #32 khi user duyệt plan, #33 khi user duyệt báo cáo.

### A2. Giả định và ẩn số

| # | Giả định / ẩn số | Ảnh hưởng | Đã xử lý thế nào |
|---|---|---|---|
| U1 | Thời gian tune tăng gần tuyến tính theo lượng dữ liệu | Ước lượng chi phí | P3 tune M1 trên 100% mất 454,7 s. Ước lượng (0,25 + 0,5 + 0,75) × 455 s × 5 lượt rút ≈ 57 phút. Điểm dừng ở A5 |
| U2 | Mỗi `task_name` thuộc đúng một fold | Định nghĩa L1 theo fold | Đã kiểm 2026-11-02: 0 task nằm ở hơn một fold |
| U3 | Ở 25%, fold validation vẫn có F⁺ | Tune xác định được | Đã đếm: mỗi fold có 171–228 run F⁺, nên ở 25% còn khoảng 43–57 run |
| U4 | `method_stats` với `seeds=(s,)` cho đúng model như khi P3 fit cả 5 seed | Tự kiểm LC100 | Đã đọc code: M1 fit riêng theo khóa (cấu hình, seed). Tự kiểm L3.1 xác nhận trên dữ liệu thật |
| U5 | `p3-final` lưu cấu hình đã chọn dạng dict trong `params.json` | LC100 đọc cấu hình | Đã kiểm: `selected.M1` có cấu hình của cả 5 outer |
| U6 | Hàng M1 của E1 nằm ở section `metric` | Tự kiểm hồi quy | Đã kiểm: section `metric`, α 0,1: detect 0,275692; pfa_task 0,071639 |
| U7 | Độ nhạy: CI của g rộng bao nhiêu | Cách đọc | Chưa biết trước. Tham khảo: hiệu ghép cặp M1 − M1-out ở X5 có CI rộng khoảng 0,04. g có thêm biến thiên do lấy mẫu, nên CI có thể rộng hơn. Một mức tăng dưới khoảng 0,02–0,03 nhiều khả năng không phân biệt được với 0. Câu đọc L5 nhánh "chứa 0" đã ghi giới hạn này. **Sau run (review cuối):** giả định "5 lượt rút đưa biến thiên do lấy mẫu vào CI" sai. CI của g theo L4.2 là bootstrap theo task trên p_r đã lấy trung bình 5 lượt rút, nên không gồm biến thiên giữa lượt rút. Báo cáo ghi giới hạn này (report §5, ý 3) |
| U8 | X6 có vào bản thảo không | Phạm vi viết | Không quyết ở plan này. User quyết sau khi duyệt báo cáo; khi đó cần plan sửa chương riêng |

### A3. Phương án đã cân nhắc

| Phương án | Ưu | Nhược | Chọn? |
|---|---|---|---|
| **Tune lại ở mỗi (f, lượt rút)** | Công bằng với tỷ lệ nhỏ: model nhỏ hơn có thể hợp hơn khi ít dữ liệu | Thêm khoảng 1 giờ CPU; hiệu gộp tác động của việc tune lại | **Chọn.** Chi phí thấp; giới hạn đã ghi trong câu đọc L5 |
| Giữ cấu hình P3 cho mọi f | Rẻ nhất (chỉ có final) | Cấu hình chọn cho 100% có thể quá lớn với 25%, làm đường cong dốc giả, nghiêng về kết luận "thêm dữ liệu có ích" | Không |
| Chỉ một lượt rút | Rẻ hơn 5 lần ở bước tune | Bỏ qua biến thiên do lấy mẫu dữ liệu, CI hẹp giả | Không |
| Thêm tỷ lệ 10% | Đường cong dài hơn | Mỗi fold chỉ còn khoảng 20 run F⁺, tune dễ bất định | Không |
| Đánh giá trên fold validation thay vì fold test | Không đụng fold test | Fold test đã mở từ E1; dùng đúng thủ tục outer thì điểm 100% trùng M1 và so được với RQ2 | Không |
| Learning curve cho cả M2 hoặc biến thể khác | Rộng hơn | Câu hỏi của user chỉ về M1 (YAGNI) | Không |

### A4. Các bước có checkpoint

| Bước | Đầu ra kiểm chứng được | Phụ thuộc | Chi phí |
|---|---|---|---|
| Task 1: chốt amendment 7 | commit "chốt amendment 7"; #32 trong `decisions.md` | user duyệt plan | vài phút |
| Task 2: code và test (TDD) | `pytest` xanh | Task 1 | khoảng 1 giờ |
| Task 3: code review | review không còn lỗi Critical/Important | Task 2 | khoảng 30 phút |
| Task 4: run tune | `results/amend7-tune/<run>` | Task 3 | ≈ 1 giờ CPU |
| Task 5: run final | `results/amend7-final/<run>`, `lc100_max_abs_diff` ≤ 1e-9 | Task 4 | ≈ 5 phút |
| Task 6: run eval | `results/amend7-eval/<run>`, tự kiểm qua | Task 5 | ≈ 5 phút |
| Task 7: báo cáo, review 3 vòng | `report.md`; user duyệt; #33 | Task 6 | khoảng 1 giờ |

Bước rẻ đi trước bước đắt:
- Test tổng hợp ở Task 2 chạy trọn cả ba lệnh trên dữ liệu nhỏ, nên lỗi luồng lộ ra trước khi tốn 1 giờ CPU.
- Ở Task 5, LC100 chạy trước. Lệch thì dừng ngay, chưa fit tỷ lệ nào khác.

### A5. Chi phí ước lượng và điểm dừng

- **Chi phí:** khoảng 70 phút CPU trên máy i5-8300H, cộng khoảng 3 giờ làm việc (code, review, báo cáo). Không tốn tiền API, không tải dữ liệu.
- **Điểm dừng:**
  - **D1:** run tune chạy quá 3 giờ → dừng, kiểm thời gian từng khối (`seconds` trong cache), báo user trước khi chạy tiếp.
  - **D2:** `lc100_max_abs_diff` > 1e-9, hoặc tự kiểm hồi quy ở eval lệch → lỗi code. Dừng, debug bằng skill `superpowers:systematic-debugging`, không chạy tiếp.
  - **D3:** fit lỗi ở bất kỳ (f, outer, seed) nào → dừng, báo user (như D14 của P3).
  - **D4:** điểm dừng (i) kích hoạt → xử lý theo L3.4.
- **Không phải điểm dừng:** kết quả bất lợi cho M1, hoặc g không phân biệt được với 0.

### A6. Pre-mortem

Kịch bản thất bại khả dĩ nhất: g có CI rộng chứa 0 (U7), và kết quả bị đọc thành "thêm dữ liệu chắc chắn không giúp". Điều này vượt quá dữ liệu. Plan phòng bằng câu đọc L5 viết trước, có câu "không loại trừ được một mức tăng nằm trong CI", và bằng việc báo cáo luôn ghi CI của g.

Kịch bản thứ hai: lỗi code làm rò rỉ fold hiệu chỉnh hoặc fold test vào train ở tỷ lệ nhỏ. Kết quả khi đó đẹp giả. Plan phòng ở ba chỗ:
- test spy ở Task 2;
- `train` trong `final` chỉ lọc từ `p3.pick(runs, roles["train"])`, còn `cal` và `test` lấy từ `runs` đầy đủ (guard fold riêng ở bản đầu luôn đúng nên đã bỏ sau code review, Task 3);
- guard D13 sẵn có trong `p3.objective` và `p3.calibrate`.

Kịch bản thứ ba: LightGBM không tất định giữa hai lần chạy, làm tự kiểm LC100 thất bại dù code đúng. Nếu xảy ra, phải debug, không được nới ngưỡng 1e-9. Nới ngưỡng là đổi amendment, cần hỏi user.

---

## Phần B — Task

### Task 1: Chốt amendment 7

**Files:**
- Modify: `docs/2026-11-02-learning-curve/preregistration-part-b-amendment-7.md` (dòng Trạng thái)
- Modify: `docs/2026-10-19-advisor-decisions/decisions.md` (thêm #32)
- Modify: `plans/2026-11-02-learning-curve.md` (dòng Trạng thái, ngày duyệt)

- [ ] **Step 1:** Đổi dòng Trạng thái của amendment 7 thành `ĐÃ CHỐT <ngày> (user duyệt cùng plan plans/2026-11-02-learning-curve.md, #32).`
- [ ] **Step 2:** Thêm #32 vào cuối `decisions.md`:
  - quyết định: làm X6 (learning curve của M1) theo amendment 7;
  - phương án đã cân nhắc: theo A3;
  - lý do: user hỏi liệu ít dữ liệu có phải lý do M1 không phân biệt được với B0 (2026-11-02);
  - hệ quả: thêm `qcd/amend7.py`; không đổi số nào đã có; X6 có vào bản thảo hay không thì quyết sau báo cáo.
- [ ] **Step 3:** Ghi ngày duyệt vào plan.
- [ ] **Step 4:** Commit:

```bash
git add docs/2026-11-02-learning-curve/preregistration-part-b-amendment-7.md docs/2026-10-19-advisor-decisions/decisions.md plans/2026-11-02-learning-curve.md
git commit -m "docs(decisions): #32 chốt amendment 7 (learning curve M1, X6)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 2: `qcd/amend7.py` và test (TDD)

**Files:**
- Create: `qcd/amend7.py`
- Create: `tests/test_amend7.py`

**Interfaces:**
- Consumes:
  - `p3.splits()`, `p3.tune_block(method, runs, pair, ks)`, `p3.select_all(rows)`, `p3.method_stats(method, cfgs, train, score, seeds)`;
  - `p3.tables(preds, runs)`, `p3.read_preds(path)`, `p3.pick`, `p3.tripwire`, `p3.write_run`, `p3._prev`, `p3._new_dir`, `p3._now`, `p3._git_state`;
  - `p4._cache`, `p4._cached`;
  - `p4_eval.load_runs`, `p4_eval.Runs`, `p4_eval.thresholds`, `p4_eval.recorded_thresholds`, `p4_eval.outcomes`, `p4_eval.cell`, `p4_eval.s_rows`, `p4_eval.f_rows`, `p4_eval.row`, `p4_eval.pred_path`, `p4_eval._params`;
  - `metrics.ratio`.
- Produces:
  - `keep_tasks(runs, f, d) -> set[str]`;
  - `subset(runs, f, d) -> list[dict]`;
  - `max_diff(a, b) -> float`;
  - `regress(rows, e1) -> list[str]`;
  - `tune(...)`, `final(...)`, `evaluate(...)`: mỗi hàm trả `pathlib.Path` của run;
  - `main(argv)`.

- [ ] **Step 1: Viết test trước** (`tests/test_amend7.py`):

```python
"""Amendment 7 (docs/2026-11-02-learning-curve/preregistration-part-b-amendment-7.md): tập con train, tự kiểm LC100, hồi quy E1, trên dữ liệu tổng hợp."""
import json
import math
import pathlib
import shutil

import pandas as pd
import pytest

from qcd import amend7, metrics, p3
from test_p3 import _runs


@pytest.fixture(scope="module")
def runs():
    return _runs()


def test_keep_tasks_is_nested_deterministic_and_takes_ceil_per_fold(runs):
    n = {j: len({r["task_name"] for r in runs if r["fold"] == j and r["pop"] in ("S", "F+")}) for j in range(5)}
    for d in range(2):
        prev = set()
        for f in amend7.FRACS:
            keep = amend7.keep_tasks(runs, f, d)
            assert keep == amend7.keep_tasks(runs, f, d)  # tất định
            assert prev <= keep  # lồng nhau (L1.4)
            for j in range(5):
                got = {r["task_name"] for r in runs if r["fold"] == j and r["task_name"] in keep}
                assert len(got) == math.ceil(f * n[j])  # L1.3
            prev = keep
    assert amend7.keep_tasks(runs, 0.5, 0) != amend7.keep_tasks(runs, 0.5, 1)  # lượt rút khác → tập khác
    assert amend7.keep_tasks(runs, 1.0, 0) == {r["task_name"] for r in runs if r["pop"] in ("S", "F+")}


def test_subset_keeps_whole_tasks_without_f0(runs):
    sub = amend7.subset(runs, 0.5, 0)
    keep = amend7.keep_tasks(runs, 0.5, 0)
    assert {r["pop"] for r in sub} <= {"S", "F+"}
    assert {r["traj_id"] for r in sub} == {r["traj_id"] for r in runs if r["task_name"] in keep and r["pop"] in ("S", "F+")}


def test_max_diff():
    a = {"x": [0.0, 1.0], "y": None}
    assert amend7.max_diff(a, {"x": [0.0, 1.0], "y": None}) == 0.0
    assert amend7.max_diff(a, {"x": [0.0, 1.5], "y": None}) == 0.5
    assert amend7.max_diff(a, {"x": [0.0, 1.0], "y": [1.0]}) == math.inf  # khác chỗ None
    assert amend7.max_diff(a, {"x": [0.0], "y": None}) == math.inf  # khác độ dài
    assert amend7.max_diff(a, {"x": [0.0, 1.0]}) == math.inf  # khác tập run


def test_regress_flags_mismatch_and_missing_rows():
    s = lambda v: {f"s{i}": v for i in range(5)}
    e1 = pd.DataFrame([{"section": "metric", "method": "M1", "scope": "all", "alpha": a, "metric": m, "mean": 0.2, "lo": 0.1, "hi": 0.3, **s(0.2)}
                       for a in (0.05, 0.1) for m in ("detect", "pfa_task")])
    ok = [{"section": "x6", "method": "LC100", "scope": "all", "alpha": a, "metric": m, "mean": 0.2, "lo": 0.1, "hi": 0.3, **s(0.2)}
          for a in (0.05, 0.1) for m in ("detect", "pfa_task")]
    assert amend7.regress(ok, e1) == []
    assert len(amend7.regress([{**ok[0], "hi": 0.3 + 1e-6}, *ok[1:]], e1)) == 1
    assert amend7.regress(ok[1:], e1) == ["cần 4 hàng LC100, có 3"]


from test_p4_eval import e2e  # noqa: E402,F401 — fixture: P3 và E1 trên dữ liệu tổng hợp (REPS = 200)


@pytest.fixture(scope="module")
def am7(e2e, tmp_path_factory):
    d = tmp_path_factory.mktemp("am7")
    real, seen = p3.configs, []
    real_ms = p3.method_stats

    def spy(method, cfgs, train, score, *a, **kw):
        seen.append(({r["traj_id"] for r in train}, {r["traj_id"] for r in score}, a, kw))
        return real_ms(method, cfgs, train, score, *a, **kw)

    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(p3, "configs", lambda m: real(m)[:2])
        mp.setattr(metrics, "REPS", 200)  # bằng REPS của E1 trong e2e
        inp, work, res = {"x": "1"}, d / "work", d / "res"
        tune = amend7.tune(e2e["runs"], inp, work, res)
        mp.setattr(p3, "method_stats", spy)
        fin = amend7.final(tune, e2e["runs"], inp, work, res, p3_final=e2e["fin"])
        mp.setattr(p3, "method_stats", real_ms)
        ev = amend7.evaluate(fin, e2e["ev"], processed=e2e["d"], results_root=res)
    return {"tune": tune, "fin": fin, "ev": ev, "seen": seen, "work": work, "res": res}


def test_final_fits_on_train_folds_of_the_seed_draw_and_scores_full_folds(am7, e2e):
    runs = e2e["runs"]
    by = {r["traj_id"]: r for r in runs}
    seen = am7["seen"]
    assert len(seen) == 4 * 5 * 5  # (LC100, LC25, LC50, LC75) × seed × outer
    for i, (train, score, a, _) in enumerate(seen):
        f = (1.0, *amend7.FRACS)[i // 25]
        s, k = a[0][0], i % 5  # thứ tự gọi: f → seed → outer
        folds = {by[t]["fold"] for t in train}
        assert k not in folds and (k + 1) % 5 not in folds  # không fold test, không fold hiệu chỉnh
        keep = amend7.keep_tasks(runs, f, s)
        assert all(by[t]["task_name"] in keep and by[t]["pop"] in ("S", "F+") for t in train)
        full = {r["traj_id"] for r in runs if (r["fold"] == (k + 1) % 5 and r["pop"] == "S") or r["fold"] == k}
        assert score == full  # fold hiệu chỉnh và fold test đầy đủ ở mọi f
    prm = json.loads((am7["fin"] / "params.json").read_text(encoding="utf-8"))
    assert prm["lc100_max_abs_diff"] <= amend7.TOL and prm["methods"] == ["LC100", "LC25", "LC50", "LC75"]


def test_final_stops_when_lc100_differs_from_p3(am7, e2e, tmp_path):
    bad = tmp_path / "p3-copy"
    shutil.copytree(e2e["fin"], bad)
    prm = json.loads((bad / "params.json").read_text(encoding="utf-8"))
    src = pd.read_parquet(pathlib.Path(prm["outputs"]) / "predictions.parquet")
    i = src.index[(src.method == "M1") & src.stats.notna()][0]
    src.at[i, "stats"] = [x + 1e-6 for x in src.at[i, "stats"]]
    out = tmp_path / "preds"
    out.mkdir()
    src.to_parquet(out / "predictions.parquet", index=False)
    prm["outputs"], prm["outputs_sha256"] = str(out), {"predictions.parquet": p3.sha256(out / "predictions.parquet")}
    (bad / "params.json").write_text(json.dumps(prm), encoding="utf-8")
    real = p3.configs
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(p3, "configs", lambda m: real(m)[:2])
        with pytest.raises(RuntimeError, match="L3.1"):
            amend7.final(am7["tune"], e2e["runs"], {"x": "1"}, am7["work"], am7["res"], p3_final=bad)


def test_eval_writes_x6_rows_and_passes_self_checks(am7):
    tab = pd.read_csv(am7["ev"] / "table.csv")
    assert set(tab.section) == {"x6"} and "traj_id" not in tab.columns
    for alpha in p3.ALPHAS:
        t = tab[tab.alpha == alpha]
        assert set(t[t.metric == "detect"].method) == {"LC25", "LC50", "LC75", "LC100"}
        assert set(t[t.metric == "pfa_task"].method) == {"LC25", "LC50", "LC75", "LC100"}
        g = t[t.metric == "g"].iloc[0]
        det = t[t.metric == "detect"].set_index("method")["mean"]
        assert g["mean"] == pytest.approx(det["LC100"] - det["LC50"])  # g = hiệu tỷ lệ phát hiện (L4.2)
    prm = json.loads((am7["ev"] / "params.json").read_text(encoding="utf-8"))
    assert prm["selfcheck"] == {"thresholds_mismatch": 0, "regression_mismatch": 0}


def test_eval_stops_when_e1_row_is_not_reproduced(am7, e2e, tmp_path):
    bad = tmp_path / "e1-copy"
    shutil.copytree(e2e["ev"], bad)
    t = pd.read_csv(bad / "table.csv", dtype=str, keep_default_na=False)
    i = t.index[(t.section == "metric") & (t.method == "M1") & (t.scope == "all") & (t.metric == "detect")][0]
    t.loc[i, "mean"] = repr(float(t.loc[i, "mean"]) + 1e-6)
    t.to_csv(bad / "table.csv", index=False)
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(metrics, "REPS", 200)
        with pytest.raises(RuntimeError, match="L4.3"):
            amend7.evaluate(am7["fin"], bad, processed=e2e["d"], results_root=tmp_path)


def test_main_requires_matching_arguments():
    for argv in (["final"], ["eval"], ["tune", "--final", "x"]):
        with pytest.raises(SystemExit) as e:
            amend7.main(argv)
        assert e.value.code == 2
```

  Ghi chú cho người cài: thứ tự lời gọi `method_stats` trong `final` là f (LC100, LC25, LC50, LC75) → seed → outer. Test dựa vào thứ tự này, và đọc seed từ đối số vị trí thứ năm `(s,)`.

- [ ] **Step 2: Chạy test, xác nhận thất bại**

Run: `python -m pytest -q tests/test_amend7.py`
Expected: FAIL với `ModuleNotFoundError: No module named 'qcd.amend7'` (hoặc lỗi import tương đương).

- [ ] **Step 3: Viết `qcd/amend7.py`**

```python
"""Amendment 7 của Phần B — learning curve của M1 (X6), khám phá, đăng ký sau khi mở fold test.

Định nghĩa: docs/2026-11-02-learning-curve/preregistration-part-b-amendment-7.md (L1–L5); plan: plans/2026-11-02-learning-curve.md.
  python -I -X utf8 qcd/amend7.py tune
  python -I -X utf8 qcd/amend7.py final --tune results/amend7-tune/<run>
  python -I -X utf8 qcd/amend7.py eval --final results/amend7-final/<run>
`eval` chỉ in đường dẫn run, không in metric nào.
"""
import argparse
import hashlib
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

from qcd import metrics, p3, p4, p4_eval
from qcd.detect import outer_roles

FRACS = (0.25, 0.5, 0.75)  # L1.3; f = 1 là M1 của P3 (L3.1)
P3_FINAL = p3.ROOT / "results" / "p3-final" / "20261022-003359_seed0"
E1 = p3.ROOT / "results" / "p4-eval" / "20261022-201757_seed0"
TOL = 1e-9  # L3.1


def mid(f):
    return f"LC{round(f * 100)}"


def keep_tasks(runs, f, d):
    """L1.2–L1.3: mỗi fold, xếp task theo sha256("x6:{d}:{task}") rồi giữ ⌈f·n⌉ task đầu → tập task giữ lại."""
    by = defaultdict(set)
    for r in runs:
        if r["pop"] in ("S", "F+"):
            by[r["fold"]].add(r["task_name"])
    keep = set()
    for ts in by.values():
        ranked = sorted(ts, key=lambda t: hashlib.sha256(f"x6:{d}:{t}".encode()).hexdigest())
        keep.update(ranked[:math.ceil(round(f * len(ranked), 9))])
    return keep


def subset(runs, f, d):
    """L1.1, L1.5: run S ∪ F⁺ của task giữ lại; chỉ dùng cho tune và fit."""
    keep = keep_tasks(runs, f, d)
    return [r for r in runs if r["pop"] in ("S", "F+") and r["task_name"] in keep]


def max_diff(a, b):
    """L3.1: sai lệch tuyệt đối lớn nhất giữa hai {traj_id: list | None}; khác tập run, khác chỗ None hay khác độ dài → inf."""
    if set(a) != set(b) or any((a[t] is None) != (b[t] is None) or (a[t] is not None and len(a[t]) != len(b[t])) for t in a):
        return math.inf
    return max((abs(u - v) for t in a if a[t] is not None for u, v in zip(a[t], b[t])), default=0.0)


def tune(runs, inputs, workdir, results_root=p3.ROOT / "results"):
    """L2: mỗi (f, d) tune M1 như P3 trên subset(runs, f, d); chọn cấu hình theo outer."""
    started, start = p3._now(), p3._git_state()
    cache, rows, selected, seconds, counts = p4._cache(workdir, inputs, start), [], {}, {}, {}
    for f in FRACS:
        for d in p3.SEEDS:
            key, sr, t0, block = f"{mid(f)}:{d}", subset(runs, f, d), time.perf_counter(), []
            for pair, ks in sorted(p3.splits().items()):
                c = cache / f"amend7-{mid(f)}-d{d}-{pair[0]}{pair[1]}.json" if cache else None
                block += p4._cached(c, lambda: p3.tune_block("M1", sr, pair, ks))["rows"]
            selected[key] = p3.select_all(block)["M1"]
            rows += [{**r, "method": mid(f), "draw": d} for r in block]
            counts[key] = {pop: sum(r["pop"] == pop for r in sr) for pop in ("S", "F+")}
            seconds[key] = round(time.perf_counter() - t0, 1)
    params = {"fracs": list(FRACS), "draws": list(p3.SEEDS), "configs": p3.configs("M1"), "selected": selected, "n_runs": counts,
              "seconds": seconds, "inputs_sha256": inputs, "cache": str(cache) if cache else None}
    return p3.write_run("amend7-tune", rows, params, started, results_root, start=start)


def final(tune_run, runs, inputs, workdir, results_root=p3.ROOT / "results", p3_final=P3_FINAL):
    """L3: LC100 (cấu hình P3) tự kiểm với M1 của P3 trước; rồi mỗi f × seed s × outer fit trên fold train của L(f, s)."""
    import pandas as pd
    started, start = p3._now(), p3._git_state()
    prev = p3._prev(tune_run, inputs)
    if prev.get("fracs") != list(FRACS):
        raise SystemExit(f"{tune_run}: không phải run tune của amendment 7")
    P = p4_eval._params(p3_final)
    ref_path = p4_eval.pred_path(p3_final, P)
    ref = p3.read_preds(ref_path)
    sha = {**{f"{tune_run}/{n}": p3.sha256(pathlib.Path(tune_run) / n) for n in ("params.json", "table.csv")},
           f"{p3_final}/predictions.parquet": p3.sha256(ref_path)}
    cfgs, out_dir = p3.configs("M1"), p3._new_dir(workdir, "amend7-final-{}")
    preds, prows, rows, failed, chosen, worst = {}, [], [], defaultdict(int), {}, 0.0
    for f in (1.0, *FRACS):  # LC100 trước: tự kiểm L3.1 dừng trước khi fit tỷ lệ khác
        m = mid(f)
        for s in p3.SEEDS:
            keep = None if f == 1.0 else keep_tasks(runs, f, s)
            for k in range(5):
                roles = outer_roles(k)
                cal, test = p3.pick(runs, (roles["cal"],), ("S",)), p3.pick(runs, (k,), ("S", "F+", "F0"))
                train = [r for r in p3.pick(runs, roles["train"]) if keep is None or r["task_name"] in keep]
                if any(r["fold"] not in roles["train"] for r in train):
                    raise ValueError(f"{m} outer {k}: run ngoài fold train (L1.5)")
                cfg = P["selected"]["M1"][str(k)] if f == 1.0 else cfgs[prev["selected"][f"{m}:{s}"][str(k)]]
                out = p3.method_stats("M1", [cfg], train, cal + test, (s,))[(0, s)]
                if "error" in out:
                    raise RuntimeError(f"{m} outer {k} seed {s}: fit lỗi ({out['error']}); dừng, báo user (D3 của plan)")
                if f == 1.0:
                    worst = max(worst, max_diff(out["stats"], ref[("M1", s, k)]))
                    if worst > TOL:
                        raise RuntimeError(f"tự kiểm L3.1: LC100 lệch M1 của P3 ({worst}) ở outer {k} seed {s}; debug trước khi chạy tiếp")
                for role, rs in (("cal S", cal), *((f"test {p}", [r for r in test if r["pop"] == p]) for p in ("S", "F+", "F0"))):
                    failed[f"{m} {role}"] += p3.tripwire(m, role, {r["traj_id"]: out["stats"][r["traj_id"]] for r in rs})
                preds[(m, s, k)] = out["stats"]
                chosen[f"{m}:{s}:{k}"] = {"config": cfg, "n_S": sum(r["pop"] == "S" for r in train), "n_F+": sum(r["pop"] == "F+" for r in train)}
                for role, rs in (("cal", cal), ("test", test)):
                    for r in rs:
                        st = out["stats"][r["traj_id"]]
                        prows.append({"method": m, "seed": s, "outer": k, "role": role, "traj_id": r["traj_id"], "failed": st is None,
                                      "stats": None if st is None else [float(x) for x in st]})
                rows += [{"section": "fit", "method": m, "outer": k, "seed": s, "param": p, "value": json.dumps(x, default=str)}
                         for p, x in out["fit"].items()]
    tab = p3.tables(preds, runs)
    pred_path = out_dir / "predictions.parquet"
    pd.DataFrame(prows).to_parquet(pred_path, index=False)
    if p3.tables(p3.read_preds(pred_path), runs) != tab:
        raise RuntimeError("tự kiểm D15: tính lại từ predictions.parquet không khớp kết quả trong bộ nhớ")
    th = [r for r in tab if r["section"] == "threshold"]
    trigger = [r for r in tab if r["section"] == "stop_i" and r["seed"] == 0 and r["status"] == "trigger"]
    params = {"tune_run": str(tune_run), "p3_final": str(p3_final), "fracs": list(FRACS), "methods": [mid(f) for f in (1.0, *FRACS)],
              "chosen": chosen, "lc100_max_abs_diff": worst, "inputs_sha256": {**inputs, **sha}, "outputs": str(out_dir),
              "outputs_sha256": {"predictions.parquet": p3.sha256(pred_path)}, "failed_runs": dict(failed),
              "h_inf": {w: sum(r["inf_reason"] == w for r in th) for w in ("few", "failed")}, "h_zero": sum(r["h"] == 0 for r in th),
              "stop_i_trigger": [f"{r['method']} {r['scaffold']} alpha={r['alpha']}" for r in trigger]}
    return p3.write_run("amend7-final", tab + rows, params, started, results_root, start=start)


def regress(rows, e1):
    """L4.3: 4 hàng detect và pfa_task của LC100 trùng hàng `metric` của M1 ở E1 (mean, lo, hi, s0–s4, 9 chữ số) → danh sách lệch."""
    mine = [r for r in rows if r["method"] == "LC100" and r["metric"] in ("detect", "pfa_task")]
    if len(mine) != 4:
        return [f"cần 4 hàng LC100, có {len(mine)}"]
    bad = []
    for r in mine:
        hit = e1[(e1.section == "metric") & (e1.method == "M1") & (e1.scope == "all") & (e1.alpha == r["alpha"]) & (e1.metric == r["metric"])]
        if len(hit) != 1:
            bad.append(f"{r['alpha']} {r['metric']}: {len(hit)} hàng E1")
            continue
        bad += [f"{r['alpha']} {r['metric']} {col}" for col in ("mean", "lo", "hi", *(f"s{i}" for i in range(5)))
                if round(float(r[col]), 9) != round(float(hit.iloc[0][col]), 9)]
    return bad


def evaluate(final_run, e1_run=E1, processed=p3.PROCESSED, results_root=p3.ROOT / "results"):
    """L4: tự kiểm ngưỡng; detect và pfa_task theo f; g, g₂ ghép cặp; hồi quy LC100 với E1. Không in metric nào."""
    import pandas as pd
    started, start = p3._now(), p3._git_state()
    _, runs = p4_eval.load_runs(processed)
    R, F = p4_eval.Runs(runs), p4_eval._params(final_run)
    if F.get("fracs") != list(FRACS):
        raise SystemExit(f"{final_run}: không phải run final của amendment 7")
    path = p4_eval.pred_path(final_run, F)
    preds, ms = p3.read_preds(path), F["methods"]
    TH, want = p4_eval.thresholds(preds, runs, ms), p4_eval.recorded_thresholds(final_run)
    bad = sum(TH.get(key) != v for key, v in want.items()) + len(set(TH) ^ set(want))
    if bad:
        raise RuntimeError(f"tự kiểm ngưỡng: {bad}/{len(want)} ô của {final_run} không tái lập được")
    OUT = {(m, alpha): [p4_eval.outcomes(R, runs, lambda r, s=s, m=m: preds[(m, s, r["fold"])][r["traj_id"]],
                                         lambda r, s=s, m=m, alpha=alpha: TH[(m, s, r["fold"], r["agent"], alpha)][0], s) for s in p3.SEEDS]
           for m in ms for alpha in p3.ALPHAS}
    cs, cf, rows = p4_eval.cell(R, R.pop == "S"), p4_eval.cell(R, R.pop == "F+"), []
    for alpha in p3.ALPHAS:
        for m in ms:
            rows += p4_eval.s_rows("x6", m, "all", alpha, OUT[(m, alpha)], R, cs, names=("pfa_task",))
            rows += p4_eval.f_rows("x6", m, "all", alpha, OUT[(m, alpha)], R, cf, names=("detect",))
        p = {m: np.mean([(a > 0) & (a >= R.tau) for a, _, _ in OUT[(m, alpha)]], axis=0)[cf["ix"]] for m in ms}
        for name, hi, lo in (("g", "LC100", "LC50"), ("g2", "LC50", "LC25")):  # L4.2, ghép cặp như X5
            d = p[hi] - p[lo]
            rows.append(p4_eval.row("x6", hi, "all", alpha, name, *metrics.ratio(d[None], np.ones((1, len(d))), cf["idx"], cf["n"], cf["W"]),
                                    c=cf, ref=lo))
    e1 = pd.read_csv(pathlib.Path(e1_run) / "table.csv", low_memory=False)
    reg = regress(rows, e1)
    if reg:
        raise RuntimeError(f"tự kiểm hồi quy L4.3: {len(reg)} giá trị LC100 không khớp M1 của E1, ví dụ {reg[0]}")
    params = {"inputs": {"final": str(final_run), "e1": str(e1_run)},
              "inputs_sha256": {"runs.parquet": p3.sha256(os.path.join(processed, "runs.parquet")), "predictions": p3.sha256(path),
                                "e1_table": p3.sha256(pathlib.Path(e1_run) / "table.csv")},
              "methods": ms, "selfcheck": {"thresholds_mismatch": 0, "regression_mismatch": 0}, "reps": metrics.REPS}
    return p3.write_run("amend7-eval", rows, params, started, results_root, start=start)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Amendment 7 (docs/2026-11-02-learning-curve/preregistration-part-b-amendment-7.md).")
    ap.add_argument("cmd", choices=("tune", "final", "eval"))
    ap.add_argument("--tune", help="run tune (bắt buộc với final)")
    ap.add_argument("--final", help="run final (bắt buộc với eval)")
    ap.add_argument("--processed", default=str(p3.PROCESSED))
    a = ap.parse_args(argv)
    if (a.cmd == "final") != bool(a.tune) or (a.cmd == "eval") != bool(a.final):
        ap.error("tune | final --tune <run> | eval --final <run>")
    if p3._git_state()[1]:
        raise SystemExit("qcd/ có thay đổi chưa commit: commit trước rồi mới chạy (CLAUDE.md §12)")
    if a.cmd == "eval":
        print(evaluate(a.final, processed=a.processed))
        return
    runs, inputs, work = p3.load(a.processed), p3.input_hashes(a.processed), pathlib.Path(a.processed, "p4")
    if a.cmd == "tune":
        print(tune(runs, inputs, work))
        return
    res = final(a.tune, runs, inputs, work)
    print(res)
    if json.loads((res / "params.json").read_text(encoding="utf-8"))["stop_i_trigger"]:
        raise SystemExit(p3.EXIT_STOP_I)  # L3.4: debug lỗi code như amendment 2 E2.4


if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Chạy test, xác nhận qua**

Run: `python -m pytest -q tests/test_amend7.py`
Expected: PASS hết. Nếu fixture tổng hợp làm LightGBM fit lỗi ở 25% (ít task), xem lỗi trước; không nới điều kiện của code thật để test qua.

- [ ] **Step 5: Chạy toàn bộ test**

Run: `python -m pytest -q tests/`
Expected: PASS hết, không test cũ nào đổi kết quả.

- [ ] **Step 6: Commit**

```bash
git add qcd/amend7.py tests/test_amend7.py
git commit -m "feat(amend7): learning curve M1 (X6): tune, final tự kiểm LC100, eval hồi quy E1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 3: Code review trước khi chạy

- [ ] **Step 1:** Review diff của Task 2 bằng skill `code-review` (CLAUDE.md §8). Đối chiếu từng hàm với L1–L4 của amendment 7.
- [ ] **Step 2:** Sửa mọi lỗi Critical/Important, chạy lại `python -m pytest -q tests/`, commit `fix(amend7): …`.

### Task 4: Run tune

- [ ] **Step 1:** Kiểm cây sạch: `git status --porcelain qcd/` rỗng.
- [ ] **Step 2:** Chạy nền:

Run: `python -I -X utf8 qcd/amend7.py tune`
Expected: in đường dẫn `results/amend7-tune/<run>`. Thời gian ước lượng khoảng 1 giờ; quá 3 giờ thì áp D1.

- [ ] **Step 3:** Kiểm `params.json`: `code_dirty: false`; `selected` có 15 khóa (3 tỷ lệ × 5 lượt rút), mỗi khóa đủ 5 outer; `n_runs` ở f = 0,25 khoảng 1/4 số run.

### Task 5: Run final

- [ ] **Step 1:**

Run: `python -I -X utf8 qcd/amend7.py final --tune results/amend7-tune/<run>`
Expected: in đường dẫn `results/amend7-final/<run>`, mã thoát 0. Mã 11 nghĩa là điểm dừng (i) kích hoạt: áp D4.

- [ ] **Step 2:** Kiểm `params.json`: `lc100_max_abs_diff` ≤ 1e-9; `code_dirty: false`; `failed_runs`, `h_inf`.

### Task 6: Run eval

- [ ] **Step 1:**

Run: `python -I -X utf8 qcd/amend7.py eval --final results/amend7-final/<run>`
Expected: in đường dẫn `results/amend7-eval/<run>`. Tự kiểm lệch thì áp D2.

### Task 7: Báo cáo và review 3 vòng

**Files:**
- Create: `docs/2026-11-02-learning-curve/report.md`
- Modify: `docs/2026-10-19-advisor-decisions/decisions.md` (#33 sau khi user duyệt)

- [ ] **Step 1:** Viết báo cáo từ `table.csv` của run eval:
  - bảng detect và pfa_task theo f × α (mean ± sd [CI]);
  - g, g₂ kèm CI;
  - B0 dẫn từ E1: detect 0,245 ở α = 0,1;
  - câu đọc chọn theo L5, thay ⟨g⟩ và ⟨CI⟩;
  - số run S/F⁺ của từng tỷ lệ, lấy từ `n_runs` của run tune;
  - mục "Hệ quả cho bước tiếp theo", nêu cả hai nhánh mà không chọn thay user:
    - nếu g > 0: cân nhắc thêm dữ liệu train bằng nhãn kết cục (X5);
    - nếu không: nút thắt nhiều khả năng ở tín hiệu và feature.
- [ ] **Step 2:** Vẽ một hình learning curve (skill `dataviz`): trục x là tỷ lệ dữ liệu, trục y là tỷ lệ phát hiện kèm CI; đường ngang là B0. Hình chỉ là phụ; bảng là nguồn số.
- [ ] **Step 3:** Review 3 vòng (CLAUDE.md §6), ghi kết quả vào cuối báo cáo:
  - vòng 1: đối chiếu từng số với `table.csv`;
  - vòng 2: thiết kế và các giới hạn của L5;
  - vòng 3: câu hỏi phản biện khó nhất.
- [ ] **Step 4:** Commit báo cáo, trình user duyệt.
- [ ] **Step 5:** Sau khi user duyệt: thêm #33 vào `decisions.md` (duyệt báo cáo X6; X6 có vào bản thảo không), cập nhật CLAUDE.md §0 (trạng thái), commit.

---

## Review 3 vòng của plan (CLAUDE.md §6)

**Vòng 1 — đúng/sai, có bằng chứng:**
1. **Số liệu:**
   - Bảng đếm theo fold trong amendment 7: chạy trên `runs.parquet` ngày 2026-11-02 (S ∪ F⁺, `include`), cột `task_name`, `fold`, `pop`.
   - 454,7 s: `results/p3-tune/20261021-223406_seed0/params.json` (`seconds.M1`).
   - M1 detect 0,275692 và pfa_task 0,071639 ở α = 0,1: `results/p4-eval/20261022-201757_seed0/table.csv`, section `metric`.
   - 0,211 và 0,273 của TB2: `docs/2026-10-27-p5-results/bang.md` Bảng 3.
   - M1k 0,329: bảng RQ1 của bản thảo (đã duyệt #20).
2. **Trích dẫn:** không có trích dẫn ngoài.
3. **Logic:**
   - g ghép cặp theo run, dùng `metrics.ratio` với tử số là hiệu, mẫu số là 1, giống `delta_detect` của X5 (`qcd/amend3.py:351-354`).
   - Tập con chỉ áp vào fold train: trong `final`, `train` lọc từ `p3.pick(runs, roles["train"])`; `cal` và `test` lấy từ `runs` đầy đủ.
   - Trong `tune`, `tune_block` chỉ chọn fold trong cặp fold train và fold validation (`p3.splits`), không chạm fold hiệu chỉnh hay fold test (guard D13 trong `p3.objective`).
4. **Nguồn số:** mọi số trong plan là số đã đo từ run thật hoặc từ đếm nhãn. Không có số minh họa. Ước lượng thời gian ghi rõ là ước lượng.

**Vòng 2 — thẩm định thiết kế:**
1. **Phương án đơn giản hơn:** giữ cấu hình P3 cho mọi f rẻ hơn, nhưng thiên lệch theo một chiều đã biết (A3). Phương án chọn tốn thêm khoảng 1 giờ CPU, đáng giá.
2. **Đủ 6 phần theo §5:** A1–A6.
   - DoD đo được bằng file và trường cụ thể.
   - Các ẩn số ảnh hưởng thiết kế (U2–U6) đã kiểm trước. U1 có điểm dừng D1. U7 là ẩn số về kết quả, không phải về thiết kế, và đã có câu đọc. U8 để user quyết sau.
3. **Phương pháp luận:**
   - Không rò rỉ (Review Focus 1, test spy).
   - Không đổi metric: detect và pfa_task là metric của RQ2, định nghĩa từ Phần B.
   - Tune công bằng ở mọi tỷ lệ.
   - Có nhiều seed và lượt rút (§3).
   - Không kiểm định vì đây là khám phá; CI chỉ mô tả.
4. **Nhất quán với quyết định đã chốt:**
   - #7: không tốn tiền, không người gán nhãn.
   - #24/#25: X6 theo khuôn X1–X5.
   - #27/#29: không đụng code P5.
   - Phần B §10: thay đổi thủ tục đánh giá phải viết thành amendment, nên có amendment 7.

**Vòng 3 — phản biện:**
1. **Câu hỏi khó nhất:** "Learning curve phẳng có chứng minh feature yếu không?"
   - Không. Nó chỉ cho thấy thêm dữ liệu cùng loại trong khoảng đã đo không làm tăng tỷ lệ phát hiện.
   - Ngược lại, đường cong dốc cũng không chứng minh thêm dữ liệu khác loại sẽ giúp.
   - Cả hai giới hạn đã nằm trong câu đọc L5.
2. **Giả định chưa kiểm:**
   - U1 (thời gian) có điểm dừng.
   - Tính tất định của LightGBM được kiểm bằng L3.1.
   - **Edge case:** ở 25%, một số scaffold như SWE-agent gần như không có run F⁺ trong train (fold 2 chỉ có 1 run F⁺ SWE-agent ở 100%). Model vẫn train gộp mọi scaffold như M1, và ngưỡng vẫn hiệu chỉnh theo scaffold trên fold hiệu chỉnh đầy đủ. Vì vậy điều này không phá đảm bảo PFA, nhưng có thể làm tỷ lệ phát hiện của SWE-agent nhiễu. X6 chỉ báo phạm vi gộp, nên không tách được hiệu ứng này. Báo cáo ghi giới hạn này.
3. **Mâu thuẫn với chương khác:** không đổi số nào đã có. Nếu X6 vào bản thảo, mục 7.8 (phân tích khám phá) và mục 9.2 (giới hạn) cần thêm đoạn, theo plan sửa chương riêng (U8).
4. **Chỗ "nghe xuôi tai nhưng chưa có bằng chứng":** câu "M1-DS thấp hơn M1-6 trên TB2 vì ít dữ liệu" ở phần động cơ chỉ là quan sát mô tả, bị nhiễu bởi thành phần model nguồn. Amendment 7 ghi nó ở mục "Đã thấy", không dùng làm căn cứ.

**Đã sửa trong lúc review:**
- Thêm danh sách trắng fold vào `final` (vòng 1, mục 3). Sau code review ở Task 3, guard này bị bỏ vì luôn đúng theo cấu tạo.
- Thêm edge case SWE-agent (vòng 3).
- Thêm câu "không nới ngưỡng 1e-9" vào pre-mortem.
