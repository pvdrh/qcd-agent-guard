# Thiết kế P4 — thực nghiệm chính RQ1–RQ3 trên fold test

- **Ngày:** 2026-10-22.
- **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-22, quyết định #18. Plan thực thi: `plans/2026-10-22-p4-implementation.md`.
- **Căn cứ:**
  - Pre-registration Phần A và amendment 1: `docs/2026-10-20-p0-probe/preregistration-part-a.md`, `docs/2026-10-20-p1-data-pipeline/preregistration-part-a-amendment-1.md`.
  - Pre-registration Phần B, bản chốt (commit `36dbd4c`): `docs/2026-10-21-p2-design/preregistration-part-b.md`; amendment 1: `docs/2026-10-21-p3-design/preregistration-part-b-amendment-1.md`.
  - **Amendment 2 của Phần B** (cùng thư mục, bản nháp): mọi chỗ Phần B ghi chưa đủ cho P4, cộng một phân tích mô tả đăng ký thêm (E10).
  - Plan nghiên cứu, mục P4: `plans/2026-10-20-research-plan-codetracebench.md`.
  - Thiết kế P3 (`docs/2026-10-21-p3-design/design.md`): P4 dùng lại các chi tiết cài đặt D1–D16 của P3, trừ chỗ ghi khác ở §5.
  - Quyết định #11, #13–#17.
- **Quan hệ với pre-registration:**
  - Chỗ Phần B ghi chưa đủ được làm rõ ở amendment 2, commit **trước** khi tính bất kỳ metric nào trên fold test.
  - Ngoài danh sách đóng của Phần B (§5–§8), P4 chỉ thêm hai thứ, đều chỉ mô tả và đăng ký trước khi thấy kết quả trên fold test:
    - phát hiện ở PFA khớp nhau (P4-D19, amendment 2 E10), do user chọn;
    - trần chặt của F1 theo README (P4-D9, amendment 2 E3.5).
- **User đã chọn trong buổi thiết kế (2026-10-22):**
  1. Đóng băng mọi dự đoán (ablation, độ nhạy 8, RQ3) trước, rồi mới mở fold test trong một run đánh giá (§4.1).
  2. CI tính cho trung bình 5 seed: bootstrap theo cụm task, mỗi lần rút lại thì tính metric từng seed rồi lấy trung bình. Clopper–Pearson tính theo từng seed (P4-D10).
  3. Kiến trúc dùng lại các khối của `qcd/p3.py` (§3).
  4. Hai ablation mô tả (bỏ A-edit, bỏ A-test) và độ nhạy 8 (thêm chỉ số bước k) được tune lại như A1–A3 (P4-D1).
  5. RQ3 (b) chỉ dùng n đủ task ở cả 5 fold (P4-D7).
  6. Thêm phân tích mô tả phát hiện ở PFA khớp nhau (P4-D19).
  7. Duyệt các điểm còn lại của phần 2 thiết kế; sau review vòng 3, các điểm này được sửa như ghi ở §10.

## 1. Phạm vi và tiêu chí xong

**P4 gồm:**
1. RQ1: ablation A1–A4, kèm hai ablation mô tả.
2. RQ2: M1 so với B0–B4. M2 và B1′ chỉ mô tả. PFA trên fold test cho mọi phương pháp (#17).
3. RQ3: leave-one-scaffold-out, hai cách đặt ngưỡng.
4. Phân tích độ nhạy 1–10 (Phần B §8); F1 theo README (phụ lục); tỷ lệ báo động trên F⁰.
5. Phát hiện ở PFA khớp nhau (P4-D19).
6. Độ trễ tính toán ms mỗi step.
7. Bảng tham chiếu số LLM đã công bố, ghi "theo tác giả".
8. Báo cáo số liệu P4.

**P4 không gồm:** RQ4 và độ trễ của plugin (P5); viết chương (P6); kết luận phương pháp nào tốt hơn (CLAUDE.md §4: thuộc người viết).

**Tiêu chí xong:**

| ID | Tiêu chí | Kiểm bằng |
|---|---|---|
| P4-1 | Bảng tune của 6 biến thể M1 (P4-D1): 6 × 30 cấu hình × 15 split. Có cấu hình chọn cho từng outer fold. | `results/p4-ablate-tune/…/table.csv`, `params.json` |
| P4-2 | Dự đoán của 6 biến thể × 5 seed × 5 outer fold: mọi run S của fold hiệu chỉnh và mọi run của fold test, không có cột nhãn. 1.200 ô ngưỡng (6 × 5 × 5 × 4 × 2). Có điểm dừng (i) (P4-D2). Tự kiểm như D15 của P3. | `results/p4-ablate-final/…`; file trên D:; sha256 trong `params.json` |
| P4-3 | RQ3: bảng tune 5 fold test × 4 scaffold đích × 2 split × 30 cấu hình; cấu hình chọn cho 20 cặp (k, t); dự đoán của 20 cặp × 5 seed cho 3 vai trò (P4-D5). | `results/p4-rq3/…` |
| P4-4 | Thiết kế và amendment 2 được user duyệt, ghi quyết định #18, rồi commit. Toàn bộ code P4, kể cả code đánh giá, được commit; test pass; code review bằng subagent mới xong **trước** run T1. | `git log`; `started_at` trong `params.json` của mọi run P4 |
| P4-5 | Run đánh giá E1: mọi bước tự kiểm pass (P4-D15); có đủ mọi section ở P4-D17. | `results/p4-eval/…` |
| P4-6 | Bốn họ kiểm định (RQ2 và RQ1, mỗi câu hai mức α): mỗi so sánh có thống kê, p, p Holm, Δ và CI của Δ. | section `test` của E1 |
| P4-7 | RQ3: cách (a) theo từng seed; cách (b) với mỗi n khả thi × 100 cặp (seed, lần rút). | section `rq3a`, `rq3b` của E1 |
| P4-8 | Độ trễ: p50/p95/p99 gộp và theo scaffold; thống kê M1 tính lại khi phát lại khớp `predictions.parquet` của P3 (≤ 1e-6). | `results/p4-latency/…` |
| P4-9 | Mọi run có `code_dirty: false`, và không có commit nào giữa `started_at` và `finished_at` của run (CLAUDE.md §12). | `params.json`; `git log` |
| P4-10 | Báo cáo số liệu:<br>- các bảng chính ở §4.7 sinh bằng script từ `table.csv` của E1 và E2;<br>- bảng tham chiếu LLM có cột "thiết lập" (offline/online, tập dữ liệu, dự đoán một tập bước hay một bước) và lý do không so trực tiếp (#13.4), citation đánh dấu "chưa xác minh";<br>- mọi thay đổi `qcd/` sau code review được liệt kê;<br>- review 3 vòng; user duyệt. | `docs/<ngày>-p4-results/` |

## 2. Điều đã chốt (chỉ viện dẫn)

- **Phần B:** phương pháp §1; vai trò dữ liệu §2; thống kê, báo động, hiệu chỉnh §3; tune §4; metric §5; endpoint và kiểm định §6; RQ1–RQ3 §7; độ nhạy §8; quy tắc §9; sai lệch §10.
- **Amendment 1 của Phần B:** E1 (điểm dừng (i)); E2 (run lỗi, cấu hình lỗi).
- **Thiết kế P3:**
  - D1 (rút cấu hình; so hòa làm tròn 9 chữ số);
  - D2 (tham số LightGBM);
  - D4 (π, ℓ_k);
  - D8 (mã hóa run lỗi, tripwire);
  - D10 (lưu trữ, cache, nguồn gốc);
  - D13 (hàm tune và hàm hiệu chỉnh từ chối run của fold test);
  - D14 (lỗi fit);
  - D15 (tự kiểm sau khi ghi);
  - D16 (ngưỡng ở mức sàn).
- **Dữ liệu của P3 được dùng lại:**
  - Run final `results/p3-final/20261022-003359_seed0`.
  - Dự đoán của 7 phương pháp × 5 seed × 5 outer fold nằm ở `data/processed/codetracebench-aa213b8/p3/final-20261022-001051/predictions.parquet`. Mỗi dòng gồm vai trò, cờ lỗi, list s_k, list margin (M1, M2) và list kênh (B3).
  - 25 model M1 dạng JSON.
  - π của từng lần fit: section `fit` của `table.csv`.
  - Cấu hình đã chọn: `params.json` của run final.

## 3. Kiến trúc

### 3.1 Module

| File | Việc | Ghi chú |
|---|---|---|
| `qcd/p4.py` (mới) | Phần train: CLI `ablate tune`, `ablate final`, `rq3`. Biến thể M1; vai trò fold và các hàm chặn của RQ3. | Dùng lại của `p3.py`: `configs`, `tune_block`, `method_stats`, `select`, `select_all`, `tables`, `tripwire`, `write_run`, `_prev`, `_same_qcd`, `_key`, `_new_dir`. |
| `qcd/metrics.py` (mới) | Hàm thuần: tỷ số và trung bình theo task có bootstrap; phân vị có trọng số; gộp seed và CI; Clopper–Pearson; kiểm định hoán vị đổi dấu; Holm; kỳ vọng PFA (P4-D18); ngưỡng oracle (P4-D19). | Không đọc file; test trên dữ liệu tổng hợp. |
| `qcd/p4_eval.py` (mới) | Phần đánh giá: CLI `evaluate` (E1) và `latency` (E2); báo động trên fold test; metric theo section; ghép FaaP. | Tách khỏi `p4.py`, để `git diff` chứng minh được code train không đổi khi sửa code đánh giá (P4-D15). |
| `qcd/models.py` (sửa 1 dòng) | `m1_fit` chỉ gắn 49 tên của `FEATURES` khi X có đúng 49 cột. Ma trận có số cột khác dùng tên tự động của LightGBM. | Bản hiện tại gắn cứng 49 tên, nên LightGBM báo lỗi với biến thể. Đường của M1 không đổi; có test hồi quy (P4-D1). |

- **Không sửa:** `p3.py`, `detect.py`, `gbdt.py`, `features.py`, `baselines.py`, `dubey*.py`.
- **Biến thể của M1** là M1 chạy trên bản sao của danh sách run, với ma trận `X` đã bỏ hoặc thêm cột. Chúng đi qua đúng `tune_block` và `method_stats("M1", …)` của P3, nên thủ tục tune, fit và hiệu chỉnh trùng với M1 (DoD-3 của plan).
  - `tune_block` ghi cột `method` = "M1", nên `p4` đổi nhãn hàng thành ID biến thể trước khi gọi `select_all`.

### 3.2 Phương pháp được đánh giá

| ID | Nguồn dự đoán | Vai trò |
|---|---|---|
| M1, M2, B0, B1, B2, B3, B4 | P3 | RQ2 (M2 chỉ mô tả) |
| B1′ | suy từ thống kê B1 của P3 (P4-D4) | RQ2, mô tả, không kiểm soát α |
| A1, A2, A3 | T2 | RQ1, kiểm định |
| A4 | suy từ margin M1 của P3 (P4-D3) | RQ1, kiểm định |
| A1e, A1t | T2 | RQ1, mô tả |
| M1k | T2 | độ nhạy 8, mô tả |
| M1 nguồn → t | T3 | RQ3 |

### 3.3 Dữ liệu vào

- **T1–T3 và E2:** `p3.load()`, gồm bảng run, feature (kiểm sha256 với run feature đã ghim) và step.
- **E1** không cần feature hay step. Đọc:
  - `runs.parquet`, **mọi dòng**, với các cột `traj_id`, `agent`, `model`, `bench`, `task_name`, `fold`, `pop`, `tau`, `incorrect_steps`, `verified`, `step_count`, `n_steps`, `include`.
    - Ghép FaaP dùng mọi dòng (P4-D13). Mọi metric chỉ dùng run `include`.
  - Các file dự đoán, kiểm sha256 với `params.json` của run tạo ra chúng.
  - `table.csv` và `params.json` của run final P3 và run T2.
  - Nhãn FaaP `data/raw/faap/ea0a3af/data/traj_data_v2_all89tasks.json`, ghi sha256. Theo quyết định #11, nhãn này chỉ dùng để đánh giá, không ghi ra file nào theo từng run.

## 4. Luồng chạy

### 4.1 Thứ tự và mốc đóng băng

1. User duyệt thiết kế, amendment 2 và plan thực thi. Ghi quyết định #18, cập nhật CLAUDE.md §0, commit.
2. Viết toàn bộ code theo TDD, gồm cả code đánh giá. Code review bằng subagent mới; sửa; commit.
3. T1 → T2. T3 chạy độc lập với T1 và T2.
4. **Mốc đóng băng:** T2 và T3 xong. Chưa có số nào trên fold test.
5. E1 (một run). E2 (cần máy rảnh; hỏi user trước khi chạy).
6. Báo cáo số liệu.

**Quy tắc sau mốc đóng băng** (amendment 2 E9):
- **Thay đổi `qcd/`** sau bước 2 được ghi lý do trong commit message và liệt kê trong báo cáo P4.
- **"Lỗi code" của E1** chỉ gồm chỗ code lệch câu chữ đã đăng ký: Phần B, amendment 1–2 hoặc thiết kế này, trích đúng mục.
  - Sửa lỗi code: commit, chạy lại E1 thành run mới. Không sửa kết quả đã ghi (CLAUDE.md §12). Báo cáo ghi cả hai run và chỗ sửa.
  - Mọi thay đổi khác sau khi E1 đã chạy (định nghĩa, phạm vi, phân tích mới) phải viết thành amendment 3, ghi rõ "đã thấy kết quả trên fold test", và được báo cáo cạnh kết quả theo bản đăng ký.
- **E1 chưa in metric nào ra màn hình** cho tới khi đã ghi xong mọi section. Như vậy không thể dừng run giữa chừng vì đã thấy một số.
- **Bảng chính** của báo cáo được chốt ở §4.7, trước E1.
- **Ghi nguồn gốc:** E1 ghi commit của mọi run đầu vào, cùng `git diff --stat` của `qcd/` giữa các commit đó và HEAD.

### 4.2 T1 — `ablate tune`

- Với mỗi biến thể của P4-D1 và mỗi cặp fold train: `tune_block("M1", runs_biến_thể, cặp, split)`, rồi đổi nhãn hàng.
  - Cùng 30 cấu hình với M1 (`configs("M1")`), cùng 15 split, cùng mục tiêu, cùng cách chọn theo outer fold (`select_all`).
- Cache theo khối (biến thể, cặp fold train), như D10 của P3. Khóa gồm tên biến thể.
- Không có điểm dừng (ii): Phần B chỉ đặt điểm dừng này cho M1.
- Ghi `results/p4-ablate-tune/<ts>_seed0`.

### 4.3 T2 — `ablate final --tune <run T1>`

- Kiểm `qcd/` trùng với run T1.
- Với mỗi biến thể × outer fold k:
  - `method_stats("M1", [cấu hình đã chọn], fold train, run S của fold hiệu chỉnh + mọi run của fold test, seed 0–4)`;
  - tripwire như D8 của P3.
- Ngưỡng và điểm dừng (i) tính bằng `p3.tables` (P4-D2).
- Ghi `predictions.parquet` cùng schema với P3 (cột `method` = ID biến thể), trên D: ở `p4/ablate-final-<ts>/`. Tự kiểm như D15 của P3.
- Lỗi fit ở bước này → dừng, hỏi user (amendment 1 E2.4).
- Ghi `results/p4-ablate-final/<ts>_seed0`.

### 4.4 T3 — `rq3`

- Với mỗi fold test k và scaffold đích t: tune (P4-D6), chọn cấu hình, fit 5 seed, rồi chấm 3 vai trò (P4-D5).
- Cache theo khối (k, t).
- Không tính ngưỡng ở bước này. Ngưỡng của RQ3 tính ở E1 (P4-D7).
- Ghi `predictions.parquet` trên D: ở `p4/rq3-<ts>/`, và `results/p4-rq3/<ts>_seed0`.
- Một run S của scaffold nguồn trong fold hiệu chỉnh xuất hiện ở 3 scaffold đích. Vì vậy dự đoán RQ3 được đọc theo khóa (đích, seed, outer, vai trò). Không dùng `p3.read_preds`, vì hàm này khóa theo (phương pháp, seed, outer) và sẽ ghi đè.

### 4.5 E1 — `p4_eval.py evaluate --p3-final <run> --ablate-final <run> --rq3 <run>`

Thứ tự trong run:
1. Nạp dữ liệu; kiểm sha256 (P4-D15).
2. **Tự kiểm:** tính lại từ dự đoán 1.400 ngưỡng của P3 và 1.200 ngưỡng của T2. Kết quả phải trùng từng ô với `table.csv` của hai run đó. Lệch → dừng run.
3. Ngưỡng của A4 và RQ3 (P4-D3, P4-D7).
4. Báo động trên fold test của mọi phương pháp × seed × α (P4-D8).
5. Metric §5 cho mọi phương pháp × α × phạm vi (P4-D9, P4-D10). Kỳ vọng PFA (P4-D18).
6. Kiểm định (P4-D11).
7. Độ nhạy 1, 2, 5–7, 9, 10 (P4-D12, P4-D13). Độ nhạy 3, 4 và 8 đã nằm trong phạm vi báo cáo và tập phương pháp của bước 5.
8. F1 phụ lục; RQ3 (P4-D7); phát hiện ở PFA khớp nhau (P4-D19).
9. Cờ A20 (P4-D14).

Ghi `results/p4-eval/<ts>_seed0`.

### 4.6 E2 — `p4_eval.py latency --p3-final <run>`

- Phát lại mọi run, đo ms mỗi step (P4-D16).
- Trước khi chạy, hỏi user để máy rảnh.
- Ghi `results/p4-latency/<ts>_seed0`.

### 4.7 Báo cáo và bảng chính (chốt trước E1)

- **Thư mục** `docs/<ngày>-p4-results/`:
  - `report.md`: bảng sinh bằng script `docs/2026-10-22-p4-design/scripts/render_report.py` (commit cùng code, trước E1) từ `table.csv` của E1 và E2, có đường dẫn run ở chú thích mỗi bảng;
  - `llm-reference.md`: bảng tham chiếu LLM (P4-10).
- **Bảng chính:**
  1. **RQ2, phạm vi gộp**, α = 0,1 và 0,05. Phương pháp M1, M2, B0–B4, B1′. Metric: PFA theo run, PFA theo trọng số task, phát hiện, báo sớm, bỏ lỡ, trung vị EDD.
  2. **Kiểm định:** 4 họ.
  3. **RQ2 theo scaffold:** PFA theo trọng số task (kèm kỳ vọng ở P4-D18) và phát hiện, hai mức α.
  4. **RQ1:** M1, A1–A4, A1e, A1t, M1k, với phát hiện và PFA theo trọng số task. A1 có thêm phạm vi G3.
  5. **RQ3:** cách (a) và (b) theo scaffold đích.
  6. **Phát hiện ở PFA khớp nhau** (P4-D19).
  7. **Định vị:** M1, M2, B2, B3.
  8. **Độ trễ.**
- **Phụ lục:** phát hiện-trong-d, a = T, T − a, EDD ghép cặp, F⁰, S0, độ nhạy 1–10, F1 theo README, phạm vi SWE/TB/`verified`, Clopper–Pearson từng seed, giá trị từng seed.
- Báo cáo trình bày số, không kết luận phương pháp nào tốt hơn (CLAUDE.md §4). Review 3 vòng theo CLAUDE.md §6.

## 5. Chi tiết cài đặt

**P4-D1. Biến thể của M1**

| ID | Feature (theo nhóm của `features.py`) | Số cột |
|---|---|---|
| A1 | bỏ A-edit (`FEATURES_AEDIT`, 19) và A-test (`FEATURES_ATEST`, 8) | 22 |
| A2 | bỏ process (`FEATURES_P`, 18) | 31 |
| A3 | bỏ bám yêu cầu (`FEATURES_R`, 4) | 45 |
| A1e | bỏ A-edit | 30 |
| A1t | bỏ A-test | 41 |
| M1k | thêm cột k = 1, …, T (float) sau 49 cột | 50 |

- Thứ tự cột giữ theo `features.FEATURES`.
- Mọi biến thể được tune lại với cùng ngân sách và thủ tục như M1 (Phần B §4; amendment 2 E2.1 với A1e, A1t, M1k).
- Biến thể không xuất JSON và không kiểm parity, vì không được đóng gói vào plugin.
- **Test hồi quy cho sửa `models.py`:** fit lại một model M1 của P3 (outer 0, seed 0) bằng `method_stats`. sha256 của JSON `dump_model` phải trùng `m1_outer0_seed0.json` trong `outputs_sha256` của run final P3. Test này đọc dữ liệu train thật, không đọc fold test.

**P4-D2. Điểm dừng (i) của biến thể**
- Tính bằng `p3.tables` và ghi vào `table.csv`, như P3.
- Ô kích hoạt ở seed 0 → T2 ghi cờ và thoát mã 11.
  - Phản ứng như amendment 1 E1.7: debug tìm lỗi code bằng `superpowers:systematic-debugging`.
  - Không thấy lỗi: báo user, giữ nguyên thủ tục, chạy tiếp.
- Đây là phép kiểm lỗi cài đặt duy nhất của biến thể trước mốc đóng băng, nên giữ phản ứng như P3 (amendment 2 E2.4).

**P4-D3. A4 (bỏ phần cộng dồn)**
- s_k = margin_k − logit π, không chặn (Phần B §3). Margin là margin M1 của P3; π là π của lần fit M1 ở (outer, seed), đọc từ section `fit` của P3.
- Hiệu chỉnh bằng `p3.calibrate` trên run S của fold hiệu chỉnh, như mọi phương pháp.
- A4 không cộng dồn nên không có τ̂, và không tính định vị hay F1.
- A4 khác M1 ở cả hai chỗ: không cộng dồn, và không chặn ở ±c. Ở outer có cấu hình M1 với c = 3, hiệu M1 − A4 gồm cả phần do chặn (§11).

**P4-D4. B1′**
- Báo động là bước đầu tiên có s_k(B1) ≥ 1, tương đương `baselines.stuck_asis_alarm` (thiết kế P3 §1).
- Không có ngưỡng và U, nên kết quả giống nhau ở mọi seed và mọi α; độ lệch chuẩn bằng 0. Bảng ghi "không kiểm soát α".

**P4-D5. Vai trò fold của RQ3** (Phần B §7)
- Với fold test k và scaffold đích t, nguồn N = 3 scaffold còn lại:
  - fold tune: (k+3) mod 5 và (k+4) mod 5, chỉ run S ∪ F⁺ của N;
  - fold hiệu chỉnh: (k+1) mod 5 và (k+2) mod 5, chỉ run S. Chia làm hai tập: hiệu chỉnh nguồn (run của N) và hiệu chỉnh đích (run của t);
  - fold test: k, mọi run (S, F⁺, F⁰) của t.
- **Chặn theo danh sách trắng**, đặt trong `p4` trước khi gọi các hàm của `p3`. Lý do: guard của `p3.objective` chỉ chặn fold k và k+1; guard của `p3.calibrate` chỉ chặn fold k và không kiểm quần thể.
  - Fit và tune: mọi run phải thuộc fold {k+3, k+4} và scaffold ∈ N.
  - Hiệu chỉnh: mọi run phải là S và thuộc fold {k+1, k+2}.
  - Vi phạm → `ValueError`.
- `predictions.parquet` có cột `target`; `role` ∈ {`src_cal`, `tgt_cal`, `test`}; `outer` = k.

**P4-D6. Tune của RQ3**
- Hai split: `tune_block("M1", run của N, (k+3,), [(k, k+4)])` và ngược lại.
- Mục tiêu theo Phần B §4: ngưỡng trong mẫu theo từng scaffold nguồn trên run S của fold validation, rồi tính tỷ lệ phát hiện trên run F⁺ của N, với U = `tie_u(0, ·)`.
- Cấu hình được chọn bằng `p3.select` trên 2 split (hòa và split không có F⁺: như D1 của P3).
- Fit cuối: run S ∪ F⁺ của N trên cả hai fold tune, seed 0–4; π tính trên tập đó.

**P4-D7. Ngưỡng và metric của RQ3** (α ∈ {0,05; 0,1})
- **(a) Nguồn:** `p3.calibrate` trên run S của hiệu chỉnh nguồn. Hàm này rút mỗi task 1 run (seed s), gộp mọi scaffold nguồn. Một task có run ở nhiều scaffold nguồn vẫn chỉ góp 1 run.
- **(b) Đích:**
  - Gọi task đích là các task có ≥ 1 run S của t trong hai fold hiệu chỉnh, sắp theo tên.
  - Với mỗi seed s và lần rút j ∈ {0, …, 19}:
    - rút n task bằng `random.Random(f"rq3:{t}:{k}:{n}:{s}:{j}").sample(task đích, n)`;
    - gọi `p3.calibrate` trên run S của các task đó (mỗi task 1 run, seed s).
  - **n khả thi** (user chọn): n ∈ {20, 50, 100, 200, 500} với n ≤ số task đích ở **mọi** k.
    - Số task đích của (k, t) bằng tổng số task có run S của t ở hai fold hiệu chỉnh, vì fold chia theo task. Nguồn: `results/p2-design-stats/20261021-094740_seed0`, section `clustering`, `S_tasks_fold*`.
    - Số nhỏ nhất qua 5 fold: OpenHands 132, mini-SWE-agent 77, Terminus2 44, SWE-agent 32. Vì vậy:
      - OpenHands dùng n = 20, 50, 100;
      - mini-SWE-agent dùng 20, 50;
      - Terminus2 và SWE-agent chỉ dùng 20.
    - E1 đếm lại, ghi danh sách n khả thi và n bị bỏ (kèm lý do) vào `params.json`. Lệch với danh sách trên → dừng.
- **Metric** trên run của t ở fold test, gộp 5 fold (Phần B §7): PFA theo trọng số task và tỷ lệ phát hiện.
  - (a): trung bình ± độ lệch chuẩn qua 5 seed, kèm CI theo P4-D10.
  - (b): trung bình ± độ lệch chuẩn qua 100 cặp (seed, lần rút), không CI.

**P4-D8. Báo động trên fold test**
- Ngưỡng của (phương pháp, seed, outer, scaffold, α) áp dụng cho mọi run của scaffold đó trong fold test; báo động là `first_alarm`.
- h = +∞ → không báo động (Phần B §9).
- **Run lỗi** (amendment 1 E2; D8 của P3):
  - run S lỗi tính là có báo động, kể cả khi h = +∞;
  - run F⁺ lỗi là bỏ lỡ;
  - run F⁰ lỗi bị loại khỏi tỷ lệ báo động của F⁰.
  - Số run lỗi được báo theo phương pháp × quần thể.

**P4-D9. Định nghĩa metric** (Phần B §5; chỗ làm rõ ở amendment 2 E3)
- **Phạm vi báo cáo:**
  - 8 phạm vi: gộp; từng scaffold (4); SWE; TB; `verified`;
  - thêm phạm vi **G3** (OpenHands, SWE-agent, Terminus2) cho M1 và các phương pháp của RQ1, vì A1 được kiểm định trên tập này (Phần B §7).
  - Kiểm định chỉ làm trên phạm vi gộp, riêng A1 làm trên G3. Các phạm vi khác chỉ mô tả.
- **Trên S:**
  - PFA theo run: số run S có báo động / số run S;
  - PFA theo trọng số task: trung bình, qua các task có ≥ 1 run S trong phạm vi, của tỷ lệ run S có báo động trong task đó;
  - PFA trên S0: như PFA theo run, trên run S có `incorrect_steps` rỗng.
- **Trên F⁺**, với a là báo động đầu tiên:
  - phát hiện (a ≥ τ), báo sớm (a < τ), bỏ lỡ; ba tỷ lệ cộng lại bằng 1;
  - phát hiện-trong-d, d ∈ {0, 1, 3, 5, 10}, mẫu số là mọi run F⁺;
  - **a = T:** tỷ lệ trong số run phát hiện có a = T, kèm số đếm;
  - **EDD** = a − τ trên run phát hiện: trung vị, trung bình, IQR (phân vị 75 − phân vị 25, `numpy.percentile` mặc định);
  - **EDD ghép cặp:** M1 so với từng phương pháp B0–B4, ở phạm vi gộp và 4 scaffold, cả hai mức α. Ở mỗi seed, lấy trung vị của hiệu EDD (M1 − baseline) trên các run cả hai cùng phát hiện; báo trung bình ± độ lệch chuẩn qua seed;
  - **T − a** trên run phát hiện: trung vị, trung bình, IQR.
- **F⁰:** tỷ lệ run có báo động.
- **Định vị** trên run phát hiện, chỉ cho các detector dạng CUSUM mà Phần B §5 liệt kê: M1, M2, B2, B3.
  - τ̂ = `detect.tau_hat`.
  - Với B3: lấy kênh đạt max tại bước báo động (hòa → kênh có chỉ số nhỏ nhất), rồi tính τ̂ trên CUSUM của kênh đó (ghi chú D7 của P3).
  - Báo tỷ lệ τ̂ ∈ G và tỷ lệ |τ̂ − τ| ≤ 0, ≤ 1, ≤ 3.
- **F1 theo README** (phụ lục), cùng 4 phương pháp như định vị, cả hai mức α:
  - tính trên 913 run `verified` được giữ, mọi quần thể;
  - P = {τ̂} nếu có báo động (kể cả báo sớm); P = ∅ nếu không có báo động, hoặc nếu run lỗi (run lỗi không có τ̂);
  - G = `incorrect_steps`;
  - F1 = 0 khi P hoặc G rỗng; ngược lại F1 = 2·prec·rec / (prec + rec), với prec = |P ∩ G| / |P| và rec = |P ∩ G| / |G|; lấy trung bình qua các run;
  - kèm hai trần, không phụ thuộc phương pháp:
    - trần đã đăng ký: tỷ lệ run có G khác rỗng;
    - trần chặt khi P có một phần tử: trung bình của 2/(|G| + 1) trên các run, với run có G rỗng tính là 0 (amendment 2 E3.5).
- Độ lệch chuẩn qua seed dùng `ddof` = 1.

**P4-D10. Gộp seed, CI và trường hợp không xác định** (amendment 2 E1)
- Mỗi metric tính riêng từng seed. Báo trung bình và độ lệch chuẩn qua 5 seed, kèm giá trị từng seed.
- **Danh sách task để bootstrap** là các task trong phạm vi có ≥ 1 run thuộc quần thể ở mẫu số của metric, sắp theo tên:
  - S (các loại PFA);
  - F⁺ (phát hiện và mọi metric tính trên run phát hiện: EDD, a = T, T − a, định vị, EDD ghép cặp);
  - F⁰;
  - mọi quần thể (F1);
  - với độ nhạy 7: run thất bại ghép được có t_err, hoặc có t_commit (P4-D13).
  - Danh sách không phụ thuộc phương pháp hay seed. Vì vậy mọi phương pháp trong cùng (phạm vi, quần thể) dùng chung các lần rút.
- **CI 95% của trung bình 5 seed:**
  - bootstrap percentile theo cụm task, 10.000 lần, `numpy.random.default_rng(0)` cho mỗi (phạm vi, quần thể);
  - mỗi lần: rút có hoàn lại các task trong danh sách; tính metric ở từng seed trên các run của các task được rút (kể cả lặp); lấy trung bình qua seed.
- **Không xác định.** Metric tính trên run phát hiện không xác định ở một seed khi seed đó không có run phát hiện nào (EDD ghép cặp: không có run chung).
  - Ước lượng điểm chỉ báo khi metric xác định ở cả 5 seed. Ngược lại, ghi "không xác định" kèm số seed xác định và giá trị từng seed.
  - Một lần rút bootstrap bị bỏ khi có ≥ 1 seed không xác định; số lần bỏ được ghi lại. Bỏ > 5% số lần rút → không báo CI.
- **Clopper–Pearson:** theo từng seed, cho PFA theo run.
  - CI chính xác bằng `scipy.stats.beta`; x = 0 → cận dưới 0; x = n → cận trên 1.
  - Ghi ở section `cp`, mỗi seed một dòng. CI này coi các run là độc lập nên chỉ có ý nghĩa danh nghĩa (Phần B §5).

**P4-D11. Kiểm định** (Phần B §6, §7; amendment 2 E4)
- **Họ:**
  - RQ2, α = 0,1 (họ chính) và α = 0,05: M1 so với B0, B1, B2, B3, B4, trên mọi run F⁺;
  - RQ1, α = 0,1 và α = 0,05: M1 so với A1 (chỉ run F⁺ của G3), A2, A3, A4 (mọi run F⁺).
  - Holm riêng từng họ.
- **Thống kê:**
  - f_r = tỷ lệ seed phát hiện được run r; d_r = f_r(M1) − f_r(so sánh);
  - D_t = Σ d_r trên các run F⁺ của task t trong tập so sánh; thống kê là Σ_t D_t.
- **Hoán vị:**
  - ma trận dấu 100.000 × (số task có ≥ 1 run F⁺, sắp theo tên), rút bằng `numpy.random.default_rng(0)`, dùng chung cho mọi so sánh. Task không có run trong tập so sánh có D_t = 0, nên không đổi thống kê;
  - p = (1 + #{|T*| ≥ |T_obs|}) / 100.001;
  - phép so làm tròn 9 chữ số, vì D_t là bội của 0,2 cộng dồn bằng số thực.
- **Holm:** p(i) đã hiệu chỉnh = max_{j ≤ i} min(1, (m − j + 1) · p(j)), với p sắp tăng dần.
- **Δ:** trung bình d_r trên tập so sánh, kèm CI 95% bootstrap percentile theo cụm task (task F⁺ của tập so sánh), 10.000 lần, `default_rng(0)`.
- "Khác biệt có ý nghĩa" khi p Holm < 0,05 (Phần B §6). Báo cáo ghi đúng câu chữ này, không diễn giải thêm.

**P4-D12. Phân tích độ nhạy** (Phần B §8; amendment 2 E5)
- **Tập phương pháp:** mục 1, 2, 5, 7 và 9 chạy cho M1, M2, B0–B4. Mục 6 chỉ cho M1 và M2.
- **Phạm vi và α:** mục 1, 2, 5, 6 và 9 báo ở phạm vi gộp và 4 scaffold, cả hai mức α.
- **1. Hiệu chỉnh trên mọi run S:** ngưỡng conformal trên mọi run S của scaffold trong fold hiệu chỉnh, không rút 1 run mỗi task. Báo PFA theo run, PFA theo trọng số task và tỷ lệ phát hiện.
- **2. Hiệu chỉnh gộp scaffold:** `p3.calibrate` trên run S của mọi scaffold trong fold hiệu chỉnh, mỗi task 1 run; một ngưỡng chung cho mọi scaffold. Báo cùng các metric như mục 1. PFA theo từng scaffold là đại lượng cần xem, vì gộp scaffold bỏ điều kiện theo scaffold của đảm bảo.
- **3, 4:** là phạm vi báo cáo và PFA trên S0 ở P4-D9.
- **5a.** Tập run F⁺ mà B0 không báo động ở cùng seed, α, outer và ngưỡng của scaffold, tức (T, U) ≤ (h, u_h) của B0. Báo tỷ lệ phát hiện của từng phương pháp trên tập đó, tính theo từng seed.
- **5b.** Ngưỡng tam phân vị `numpy.quantile(T, [1/3, 2/3])` tính một lần trên mọi run F⁺ được giữ. Ba nhóm: T ≤ q1, q1 < T ≤ q2, T > q2. Báo tỷ lệ phát hiện mỗi nhóm.
- **6. Độ tương phản quanh τ:**
  - trên run F⁺ có τ ≥ 6 và T ≥ τ + 4;
  - ℓ_k = clip(margin_k − logit π, −c, c), với c của cấu hình đã chọn ở outer đó và π của (outer, seed);
  - hiệu mỗi run = trung bình ℓ trên k ∈ [τ, τ+4] trừ trung bình trên [τ−5, τ−1];
  - metric = trung bình qua các run; CI theo P4-D10.
- **7.** Phần ghép được với FaaP: P4-D13.
- **8.** Biến thể M1k: P4-D1, chỉ mô tả.
- **9. Vị trí báo động:**
  - phân bố a/T trên run có báo động, riêng S và F⁺: tỷ lệ rơi vào 10 khoảng (0; 0,1], …, (0,9; 1]. Run lỗi không có vị trí báo động nên không tính;
  - metric của F⁺ tính riêng cho nhóm τ = 1 và nhóm τ > 1;
  - tỷ lệ báo sớm của M1 so với A3 (A20), chỉ mô tả.
- **10.** B1 và B1′ trên OpenHands: phạm vi scaffold của P4-D9, kèm caveat ở design P2 §7 (run OpenHands có thể đã bị chính StuckDetector dừng).

**P4-D13. Ghép FaaP (độ nhạy 7)**
- **Quy tắc ghép của P0** (`docs/2026-10-20-p0-probe/scripts/faap_join.py`):
  - chỉ xét phần TB;
  - khóa `case_id` = task__scaffold__model ↔ (`task_name`, `agent`, `model`), theo bảng ánh xạ của script P0;
  - ghép khi có đúng 1 run ứng viên có `step_count` = m.
  - Ứng viên lấy trên mọi dòng của bảng run, không chỉ run `include`, để "duy nhất" có cùng nghĩa như ở P0. Sau đó chỉ giữ run `include`.
  - `t_err`, `t_commit`, `t_surface` ép kiểu bằng `pandas.to_numeric(errors="coerce")`, như P0.
  - Ánh xạ "deepseek-v3.2" ứng với hai nhãn model (DeepSeek-V3.2, DeepSeekChat). Các trajectory trùng theo amendment 1 D2 của Phần A vì vậy có ≥ 2 ứng viên cùng m và không được ghép, như ở P0.
- **τ′ = t_err**, xét trên run thất bại (F⁺ ∪ F⁰) có 1 ≤ t_err ≤ T:
  - phát hiện, báo sớm, bỏ lỡ và EDD theo τ′;
  - riêng F⁰: tỷ lệ phát hiện theo τ′, chỉ mô tả.
- **t_commit:** trên run thất bại có t_commit, tỷ lệ run có a < t_commit, và lead time t_commit − a của các run đó (trung vị, trung bình, IQR).
- **Sàn quan sát được:** t_surface − t_err trên run có cả hai trường (trung vị, trung bình, IQR). Đại lượng này không phụ thuộc phương pháp.
- **Phạm vi:** gộp và từng scaffold có trong phần ghép (OpenHands, Terminus2, mini-SWE-agent); cả hai mức α.
- `table.csv` chỉ ghi số tổng hợp, không ghi giá trị FaaP của từng run.

**P4-D14. Cờ A20** (plan, giả định A20; amendment 2 E5.7)
- Với M1 ở α = 0,1: r = báo sớm / (báo sớm + phát hiện) trên mọi run F⁺, lấy trung bình 5 seed.
- r > 0,5 → `params.json` ghi `a20_flag: true` và in cảnh báo. Mình báo user trước khi viết báo cáo. Run không dừng.
- **Hệ quả đã định:**
  - A3 (bỏ kênh bám yêu cầu, chứa feature mô tả task) đã là biến thể được đăng ký cho câu hỏi này. Báo cáo đặt A3 cạnh M1.
  - Bài này không sửa M1 vì cờ A20. Nếu sau này có biến thể mới, nó được gắn nhãn hậu nghiệm và báo cạnh M1 đã chốt (Phần B §10).

**P4-D15. Tự kiểm và nguồn gốc của E1**
- **sha256** của mọi file dự đoán phải khớp `outputs_sha256` của run tạo ra nó; lệch → dừng.
- **Ngưỡng tính lại:** chỉ so các hàng `section = threshold`.
  - `table.csv` của P3 và T2 được đọc dạng chuỗi (`pandas.read_csv(..., dtype=str, keep_default_na=False)`), rồi `float()` từng ô: lý do "" của h hữu hạn không thành NaN, và số thực đọc lại chính xác như khi ghi.
  - So bằng nhau tuyệt đối trên n, h, u_h và lý do h = +∞, cho 1.400 ô của P3 và 1.200 ô của T2. Lệch → dừng.
- Mọi ngưỡng đều tính bằng hàm chỉ nhận run S của fold hiệu chỉnh (D13 của P3; P4-D5).
- **`params.json` ghi:**
  - commit và `code_dirty` của mọi run đầu vào, cùng `git diff --stat` của `qcd/` từ các commit đó tới HEAD. Code đánh giá nằm ở `p4_eval.py` và `metrics.py`, nên diff chạm `p4.py`, `p3.py` hay `models.py` mới là đổi code train;
  - số ô h = +∞ và h = 0 theo phương pháp;
  - số run lỗi theo phương pháp × quần thể;
  - danh sách n khả thi của RQ3 (P4-D7);
  - danh sách ô (phương pháp, scaffold, α) có cận dưới CI của PFA theo trọng số task > α (P4-D18).

**P4-D16. Độ trễ** (Phần B §5; amendment 2 E7)
- **Phương pháp:** chỉ M1, vì đây là phương pháp được đóng gói vào plugin.
- **Phát lại** mọi run `include` một lần, dùng M1 seed 0 của outer fold chứa run đó: model `m1_outer{k}_seed0.json`, π và (δ, c) của lần fit đó.
- **Mỗi step đo 3 thao tác:**
  1. `Tracker.update(step)`, gồm ruff. Với mini-SWE-agent, 12 feature `CONTENT_DERIVED` được để trống **sau** `update`, đúng như `features.main`. Thời gian đo gồm cả phần ruff chạy cho các feature bị để trống đó, cùng cách đo với `results/p2-features`.
  2. `gbdt.margin` trên 49 feature (None → NaN).
  3. Cập nhật ℓ_k và W_k.
- Đồng hồ là `time.perf_counter`. Báo p50, p95, p99 của tổng ba thao tác, gộp và theo scaffold. Báo riêng phần feature và phần chấm điểm.
- **Tự kiểm:** W_k phát lại phải khớp thống kê M1 (seed 0, vai trò test) trong `predictions.parquet` của P3, sai số ≤ 1e-6 trên mọi step. Lệch → dừng, debug.
  - Phép kiểm phủ phần tính feature online và `gbdt.py`. Nó không phủ adapter đọc payload của hook hay chính hook; các phần này thuộc P5.
  - ruff chạy bằng subprocess với `timeout` = 10 s và trả None khi lỗi, nên máy quá tải có thể làm feature lệch. Số lần ruff trả None được đếm. Đây là nguyên nhân cần kiểm đầu tiên nếu tự kiểm lệch.
- `params.json` ghi tải CPU lúc bắt đầu và kết thúc, cùng ghi chú của user về máy.

**P4-D17. Đầu ra của E1**
- `table.csv` dạng dài, mỗi dòng một ô, phân biệt bằng cột `section`:
  - metric: `metric`, `cp`, `edd_paired`, `test`, `pfa_expected`;
  - độ nhạy: `sens1`, `sens2`, `sens5a`, `sens5b`, `sens6`, `faap`, `position`;
  - phụ lục và RQ3: `f1`, `rq3a`, `rq3b`, `rq3_n`;
  - ngưỡng: `oracle`, `threshold_a4`, `threshold_rq3`, `threshold_oracle`;
  - tự kiểm: `selfcheck`.
- **Cột:**
  - `section`, `method`, `ref` (phương pháp so sánh), `scope`, `alpha`, `metric`;
  - `mean`, `sd`, `lo`, `hi`, `s0`–`s4`;
  - `seed` (section `cp`), `n_seeds_defined`, `n_runs`, `n_tasks`, `boot_dropped`;
  - riêng `test`: `stat`, `p`, `p_holm`, `family`.
- Không có dòng nào theo từng run.

**P4-D18. Cách đọc PFA trên fold test** (#17; amendment 2 E8)
- Đảm bảo của Phần B (design P2 §3) là đảm bảo biên theo **từng scaffold**, lấy kỳ vọng qua tập hiệu chỉnh và tập test. Các phạm vi gộp, SWE/TB và `verified` không có đảm bảo; PFA ở đó chỉ mô tả.
- **Kỳ vọng tham chiếu.** Với ngưỡng là cặp nhỏ thứ r trong n cặp và phá thế hòa bằng U, nếu run exchangeable thì xác suất báo động của một run mới đúng bằng 1 − r/(n+1) (bằng 0 khi h = +∞).
  - Mỗi ô (phương pháp, scaffold, α) báo e = trung bình qua 5 outer của 1 − r_k/(n_k+1), trọng số là số task test có run S của scaffold đó ở fold k. Section `pfa_expected`.
  - e chỉ phụ thuộc n và α, nên giống nhau cho mọi phương pháp. e sát α, nên PFA điểm > α có thể xuất hiện ở nhiều ô chỉ do nhiễu.
- **Gắn cờ** "vượt α ngoài nhiễu lấy mẫu test" chỉ khi cận dưới CI (P4-D10) của PFA theo trọng số task > α, ở ô (phương pháp, scaffold, α).
  - CI là CI có điều kiện theo 5 tập hiệu chỉnh cố định, nên cờ này không phải kiểm định đảm bảo biên, cũng không phải kiểm định A6. Báo cáo ghi đúng như vậy.

**P4-D19. Phát hiện ở PFA khớp nhau** (user chọn; amendment 2 E10; chỉ mô tả)
- **Phương pháp:** M1, M2, B0–B4. B1′ không có ngưỡng nên không có.
- **Ngưỡng oracle.** Với mỗi (phương pháp, seed, outer k, scaffold a) và mức đích β ∈ {0,05; 0,1}:
  - ứng viên ngưỡng là các cặp (M_i, U_i) của run S của a ở fold test k, cộng (+∞, 1). Run S lỗi có M = +∞ và luôn tính là có báo động (P4-D8);
  - chọn ứng viên nhỏ nhất theo thứ tự từ điển mà PFA theo trọng số task trên chính các run S đó ≤ β;
  - ghi ngưỡng ở section `threshold_oracle`.
- **Metric:**
  - tỷ lệ phát hiện trên run F⁺ của a ở fold k với ngưỡng đó, gộp 5 fold;
  - phạm vi: 4 scaffold, và gộp (mỗi scaffold dùng ngưỡng oracle của mình);
  - kèm PFA theo trọng số task thực đạt (≤ β theo cách chọn);
  - trung bình ± độ lệch chuẩn qua 5 seed, không CI và không kiểm định. CI cần đặt lại ngưỡng ở mỗi lần rút bootstrap.
- **Ghi rõ trong bài:** ngưỡng dùng run S của chính fold test, nên không có đảm bảo nào và không triển khai được. Phân tích này chỉ để tách phần chênh lệch tỷ lệ phát hiện do chênh lệch PFA.
  - Ở SWE-agent, mỗi fold test chỉ có khoảng 15–23 task S, nên PFA đạt được đi theo bậc khoảng 0,05. Ở β = 0,05, ngưỡng thường phải cao hơn mọi run S.

## 6. Phương án đã cân nhắc

| Vấn đề | Phương án | Chọn | Lý do |
|---|---|---|---|
| Thứ tự mở fold test | (a) đóng băng mọi dự đoán trước; (b) đánh giá RQ2 trước, train ablation và RQ3 sau | (a), user chọn | Không mô hình nào được tune hay train sau khi đã thấy số trên fold test. (b) hợp lệ về hình thức, nhưng phản biện có thể hỏi về các bước train làm sau khi biết kết quả chính. |
| Khi nào viết code đánh giá | (a) trước T1, chung một lần code review; (b) sau T3 | (a) | Code đánh giá được chốt khi chưa có dự đoán mới nào. Chỉ cần một lần code review. |
| Kiến trúc | (A) dùng lại khối của `p3.py`; (B) viết độc lập; (C) train và đánh giá trong cùng một run | (A), user duyệt | (A) bảo đảm biến thể đi qua đúng thủ tục của M1. (B) lặp logic, dễ lệch khỏi P3. (C) phá mốc đóng băng; mỗi lần sửa code đánh giá lại phải train lại. |
| Tách module đánh giá | (a) `p4_eval.py` riêng; (b) chung `p4.py` | (a) | Sau mốc đóng băng, `git diff` cho thấy ngay code train có đổi hay không (P4-D15). |
| Biến thể với `m1_fit` | (a) sửa 1 dòng để chỉ gắn tên khi X có 49 cột; (b) thay cột bị bỏ bằng NaN; (c) viết hàm fit riêng cho biến thể | (a) | (b) đổi nghĩa của `feature_fraction` (lấy mẫu cả cột rỗng) và không làm được M1k. (c) lặp D2 của P3. (a) không đổi đường M1; có test hồi quy sha256 (P4-D1). |
| CI so với seed | (a) bootstrap cho trung bình 5 seed; (b) CI từng seed, bảng chính dùng seed 0 | (a), user chọn | CI khớp đại lượng được báo và nhất quán với f_r ở Phần B §6. |
| Tune biến thể mô tả và M1k | (a) tune lại; (b) dùng cấu hình của M1 | (a), user chọn | Cấu hình của M1 được chọn cho bộ feature của M1, nên (b) bất lợi một cách có hệ thống cho biến thể. Chi phí thêm khoảng 25 phút. |
| n của RQ3 (b) | (a) chỉ n đủ ở cả 5 fold; (b) dùng cả fold đủ task | (a), user chọn | Mỗi n gộp đủ 5 fold test, nên các n so được với nhau. |
| PFA khác nhau giữa phương pháp | (a) thêm phân tích mô tả ở PFA khớp nhau, đăng ký trước E1; (b) chỉ ghi giới hạn | (a), user chọn | Trả lời câu hỏi khó nhất của phản biện vòng 3. Đăng ký trước khi thấy số nên không phải phân tích hậu nghiệm. |
| A4 | (a) suy từ margin M1 đã lưu; (b) fit lại | (a) | Phần B §4: A4 dùng bộ chấm điểm của M1. Fit lại cho cùng model (LightGBM tất định, D2 của P3). |
| Ngưỡng của A4 và RQ3 | (a) tính trong E1; (b) tính trong run train | (a) | RQ3 (b) có khoảng 7.000 ngưỡng (5 fold × 7 cặp (t, n) × 5 seed × 20 lần rút × 2 mức α). Hàm hiệu chỉnh chỉ nhận run S của fold hiệu chỉnh (P4-D5), nên tính trong E1 không đụng nhãn của fold test. |
| JSON và parity của biến thể | (a) có; (b) không | (b) | Biến thể không đóng gói vào plugin. |
| Độ trễ | (a) phát lại mọi run; (b) lấy mẫu | (a) | Có thêm phép kiểm feature online và `gbdt.py` trên toàn bộ dữ liệu (P4-D16). Chi phí khoảng bằng lần tính bảng feature. |
| Báo cáo | (a) bảng sinh bằng script từ `table.csv`, danh sách bảng chính chốt trước E1; (b) chép tay, chọn bảng sau | (a) | Tránh lỗi chép; vòng 1 của review đối chiếu được tự động; bảng chính không được chọn sau khi thấy số. |

## 7. Giả định và ẩn số

| Ẩn số | Ảnh hưởng | Giải quyết |
|---|---|---|
| Chi phí T3 (1.200 lần fit nhỏ, mỗi lần trên khoảng một fold của 3 scaffold) | Lịch chạy | Đo sau khối (k, t) đầu tiên. Ngoại suy > 3 giờ → hỏi user. |
| Thời gian E1 (bootstrap 10.000 lần × 5 seed trên vài nghìn ô, gồm trung vị có trọng số) | Lịch chạy | Viết vector hóa. Trước khi chạy thật, đo trên dữ liệu tổng hợp cỡ thật (2.765 run). Ngoại suy > 2 giờ → tối ưu trước khi chạy, không giảm số lần rút. |
| `m1_fit` gắn cứng 49 tên cột (phát hiện ở review vòng 3) | Biến thể lỗi ngay ở T1 | Sửa 1 dòng, có test hồi quy (P4-D1). |
| Feature tính lại khi phát lại có trùng `features.parquet` không: ruff 0.15.12; `features.py` không đổi từ `a18de8c`; mini-SWE-agent để trống feature sau `update`; ruff timeout khi máy bận | Độ trễ đo trên đường code khác với đường đã dùng | Tự kiểm và đếm ruff trả None (P4-D16). |
| Metric tính trên run phát hiện không xác định ở một số seed (nơi dễ gặp: SWE-agent ở α = 0,05 có h = +∞ ở outer 0–2 cho mọi phương pháp, và chỉ có 15 run F⁺) | Không báo được ước lượng hay CI | Quy tắc định trước ở P4-D10. |
| Chỉ số step của FaaP có trùng chỉ số step của mình không | Độ nhạy 7 | P0: m = `step_count` ở 100% run ghép được; đoạn bằng chứng nằm đúng step chỉ được kiểm ở OpenHands (48/48). Ghi giới hạn (§11). |
| Máy dùng chung với tải khác của user | Độ trễ bị nhiễu | Hỏi user trước E2; ghi tải CPU (P4-D16). |
| RAM khi E1 đọc mọi dự đoán (P3: 139.265 dòng; T2: 6 biến thể × 25 lần chấm; T3) | Tràn RAM | Đọc theo cột, theo phương pháp. Đo RAM ở lần chạy thử trên dữ liệu tổng hợp. |
| Biến thể lỗi fit khi train lại (ví dụ A2 bỏ 18 cột process) | Dừng ở T2 | Theo amendment 1 E2.4: dừng, hỏi user. |
| Exchangeability (A6) | PFA trên fold test vượt α | P4 báo PFA cạnh kỳ vọng và cờ ở P4-D18. Không phát biểu đã "kiểm định" A6. |

## 8. Chi phí ước lượng và điểm dừng

| Bước | Ước lượng (thô) | Căn cứ |
|---|---|---|
| T1 | ≤ 46 phút | Tune M1 ở P3 mất 454,7 s cho 300 lần fit với 49 cột (`results/p3-tune/20261021-223406_seed0`). Ở đây có 6 biến thể, phần lớn ít cột hơn. |
| T2 | khoảng 30 phút | 6 × 25 lần fit trên 3 fold. Final của P3, gồm cả B3, mất 23 phút (`results/p3-final/20261022-003359_seed0`). |
| T3 | 0,5–1 giờ | 1.200 lần fit trên khoảng 1/5 dữ liệu, cộng 100 lần fit trên 2 fold. |
| E1 | ≤ 1 giờ | Ước thô; đo trước trên dữ liệu tổng hợp. |
| E2 | 0,5–1 giờ | Khoảng bằng thời gian tính bảng feature, cộng `gbdt.py` thuần Python. |
| **Tổng** | khoảng 3–4 giờ máy | Chưa gồm thời gian viết code và review. |

**Điểm dừng:**
- Kết quả âm tính **không** phải điểm dừng (plan §5). Mọi phân tích đã đăng ký đều được báo cáo (Phần B §10).
- Tripwire lỗi (D8 của P3) ở T2 hoặc T3 → dừng, debug bằng `superpowers:systematic-debugging`.
- Lỗi fit ở T2 hoặc ở fit cuối của T3 → dừng, hỏi user (amendment 1 E2.4).
- Điểm dừng (i) của biến thể kích hoạt ở seed 0 → debug theo P4-D2.
- E1 không tái lập được ngưỡng của P3 hoặc T2, sha256 lệch, hoặc danh sách n khả thi lệch → dừng, debug.
- E2 lệch thống kê > 1e-6 → dừng, debug.
- T3 ngoại suy > 3 giờ, hoặc E1 ngoại suy > 2 giờ → hỏi user.
- Cờ A20 → báo user trước khi viết báo cáo; run không dừng (P4-D14).

## 9. Test và review

**Test (TDD, trên dữ liệu tổng hợp trừ khi ghi khác):**
- **`m1_fit`:** ma trận 49 cột giữ tên `FEATURES`; ma trận 22 và 50 cột fit được. Test hồi quy sha256 trên dữ liệu train thật (P4-D1).
- **Biến thể:** tập cột của từng biến thể đúng như P4-D1; cột k của M1k = 1, …, T; danh sách run gốc không bị sửa; hàng tune được đổi nhãn trước `select_all`.
- **RQ3:**
  - fit, validation, hiệu chỉnh và test không giao nhau ở mức task và fold;
  - run của t không lọt vào fit hay tune;
  - các hàm chặn theo danh sách trắng báo lỗi đúng chỗ, kể cả run F⁺ hay F⁰ đưa vào hiệu chỉnh;
  - dự đoán đọc theo khóa (đích, seed, outer, vai trò), không ghi đè;
  - các lần rút của (b) tất định, đúng n task, mỗi task 1 run;
  - quy tắc n khả thi.
- **Metric:**
  - ba kết cục cộng lại bằng 1;
  - phát hiện-trong-d; a = T; EDD; T − a; EDD ghép cặp, kể cả khi tập run chung rỗng;
  - định vị, kể cả τ̂ của B3 lấy theo kênh đạt max;
  - F1 theo README, kể cả trường hợp P hoặc G rỗng và run lỗi; hai trần;
  - B1′; A4; S0; F⁰;
  - mã hóa run lỗi: S lỗi có báo động kể cả khi h = +∞; F⁺ lỗi là bỏ lỡ; F⁰ lỗi bị loại;
  - kỳ vọng 1 − r/(n+1); ngưỡng oracle (chọn ứng viên nhỏ nhất đạt PFA ≤ β; trường hợp phải chọn (+∞, 1)).
- **Thống kê:**
  - bootstrap trung bình 5 seed: tất định với seed 0; danh sách task theo quần thể; quy tắc không xác định và bỏ lần rút;
  - Clopper–Pearson khớp giá trị đã biết, kể cả x = 0 và x = n;
  - p của hoán vị theo công thức (1 + đếm) / (N + 1), với ví dụ tính tay; cột D_t = 0 không đổi p;
  - Holm khớp ví dụ tính tay.
- **Độ nhạy:** 5a chọn đúng tập run B0 không báo; 5b ngưỡng tam phân vị; 6 chọn đúng cửa sổ quanh τ; ghép FaaP theo quy tắc duy nhất, kể cả trường hợp 2 ứng viên cùng m.
- **Tự kiểm:** E1 dừng khi một ngưỡng lệch, sha256 lệch hoặc danh sách n lệch; đọc `table.csv` giữ lý do ""; E2 dừng khi thống kê lệch.
- **Đầu cuối:** `ablate tune` → `ablate final` → `rq3` → `evaluate` trên dữ liệu tổng hợp nhỏ, ghi đủ các section ở P4-D17; E1 không in metric trước khi ghi xong.

**Review:**
- Code review bằng subagent mới, model mạnh nhất, trên toàn bộ code P4, trước T1 (CLAUDE.md §8).
- `superpowers:verification-before-completion` trước khi báo xong từng mốc.
- Báo cáo số liệu: review 3 vòng (CLAUDE.md §6). Vòng 1 đối chiếu số bằng script, vì bảng sinh từ `table.csv`.

## 10. Kết quả review 3 vòng (CLAUDE.md §6)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục | Kết quả | Bằng chứng |
|---|---|---|
| Số liệu khớp run | Khớp. | 454,7 s: `params.json` của `results/p3-tune/20261021-223406_seed0`. 23 phút: `started_at` 00:10:51 và `finished_at` 00:34:01 của `results/p3-final/20261022-003359_seed0`. 1.400 ô ngưỡng và 139.265 dòng dự đoán: run final P3. Số task đích của RQ3: tổng `S_tasks_fold*` của `results/p2-design-stats/20261021-094740_seed0`, đối chiếu từng ô với lệnh đếm khi thiết kế (ví dụ OpenHands, k = 1: 64 + 68 = 132). |
| Số học | Đúng. | Số cột biến thể từ cỡ nhóm 18/19/8/4 của `features.py`: 22, 31, 45, 30, 41, 50. 6 × 5 × 5 × 4 × 2 = 1.200. 5 × 7 × 5 × 20 × 2 = 7.000. 5 × 4 × 2 × 30 = 1.200 lần fit tune RQ3. |
| Số không có run | Đã ghi rõ. | 913 run `verified` được giữ và 15 run F⁺ của SWE-agent đếm từ `runs.parquet` khi thiết kế; E1 đếm lại. Mọi chi phí ở §8 ghi "ước thô" kèm căn cứ. |
| Trích dẫn | Không có trích dẫn mới. | — |
| Logic | Đã sửa 3 chỗ. | (1) Bản trước mở rộng định vị và F1 sang biến thể, ngoài danh sách của Phần B §5. (2) So ngưỡng "bằng nhau tuyệt đối" cần đọc CSV ở chế độ round-trip. (3) Số task đếm khi thiết kế chưa dẫn về run nào; nay dẫn về `p2-design-stats`. |

### Vòng 2 — Thẩm định thiết kế

| Câu hỏi | Kết quả |
|---|---|
| Có cách đơn giản hơn không | A4 và B1′ suy từ dự đoán đã có, không train lại. Ngưỡng RQ3 tính trong E1, không cần run riêng. Biến thể dùng lại `tune_block` và `method_stats`. |
| Tiêu chí xong đo được không | P4-1 đến P4-10 đều trỏ tới file, section hoặc test cụ thể. |
| Lỗ hổng phương pháp | Rò nhãn: mọi ngưỡng chỉ dùng run S của fold hiệu chỉnh; RQ3 có danh sách trắng theo fold và scaffold. Đổi phân tích sau khi thấy số: mốc đóng băng và quy tắc ở §4.1. Baseline được tune ở P3 bằng cùng thủ tục. Biến thể tune lại cùng ngân sách. |
| Nhất quán với quyết định đã chốt | #11 (FaaP chỉ để đánh giá), #13 (kiểm định hoán vị đổi dấu, hiệu chỉnh 1 run mỗi task), #15 (B4 lệch số công bố), #17 (PFA trên fold test cho mọi phương pháp). |

### Vòng 3 — Phản biện (subagent độc lập, context sạch)

Subagent đọc thiết kế, amendment 2, Phần A, Phần B, amendment 1, plan nghiên cứu, thiết kế P3, các quyết định và code `qcd/`. Subagent không đọc `data/` và không chạy code.

Kết quả: không có lỗi Critical, 6 lỗi Important, 17 lỗi Minor. Mình kiểm lại các lỗi Important bằng cách đọc code; cả 6 đều đúng. Cách xử lý:

| Phát hiện | Mức | Xử lý |
|---|---|---|
| `m1_fit` gắn cứng 49 tên cột (`models.py:21`), nên mọi biến thể lỗi ngay ở T1, trái với câu "không sửa `models.py`" | Important | Sửa 1 dòng, có test hồi quy sha256 (§3.1, P4-D1). |
| Phát lại để đo độ trễ chưa để trống feature của mini-SWE-agent sau `update` (`features.py:242–243`), nên tự kiểm sẽ lệch; ruff timeout có thể làm feature đổi theo tải máy | Important | P4-D16. |
| "Danh sách task" của bootstrap có hai cách hiểu, nên câu "mọi phương pháp dùng chung các lần rút" có thể sai | Important | Danh sách theo quần thể ở mẫu số, không phụ thuộc phương pháp hay seed (P4-D10). |
| Chưa có quy tắc khi metric chỉ xác định ở một số seed | Important | P4-D10. |
| Mốc đóng băng còn cửa hở: chưa định nghĩa "lỗi"; "ledger" không phải bản ghi lâu dài; plan A20 cho phép bỏ feature sau khi thấy số; bảng chính chọn sau E1 | Important | §4.1, P4-D14, §4.7, amendment 2 E9. |
| "P4 đo A6" chưa có tiêu chí; đảm bảo là đảm bảo biên theo scaffold, và kỳ vọng 1 − r/(n+1) sát α | Important | P4-D18, amendment 2 E8. |
| E1 lọc `include` trước khi ghép FaaP, thiếu cột `model` và `step_count`; chưa ép kiểu; cặp nhãn DeepSeek | Minor | §3.3, P4-D13. |
| Dùng lại `tune_block` phải đổi nhãn hàng; `read_preds` ghi đè dự đoán RQ3; guard của P3 là danh sách đen | Minor | §3.1, §4.4, P4-D5. |
| Ma trận dấu "dùng chung" khi số task khác nhau | Minor | Cột là mọi task F⁺; D_t = 0 cho task ngoài tập so sánh (P4-D11). |
| EDD ghép cặp chưa ghi cặp, phạm vi, tập rỗng | Minor | P4-D9, P4-D10. |
| Lý do "" đọc lại thành NaN; chỉ nên so hàng threshold | Minor | P4-D15. |
| Clopper–Pearson ở x = 0 hoặc x = n; chưa có chỗ ghi CP từng seed | Minor | P4-D10, section `cp`. |
| F1: run lỗi, mức α, gộp seed; trần lỏng | Minor | P4-D9, thêm trần chặt (amendment 2 E3.5). |
| Độ nhạy 1, 2, 9 chưa ghi phạm vi và α | Minor | P4-D12. |
| Thiếu phạm vi G3 cho các dòng RQ1 | Minor | P4-D9. |
| Độ trễ chỉ đo M1; câu "phủ đường plugin" nói quá | Minor | P4-D16, §11. |
| Bảng tham chiếu LLM thiếu cột "thiết lập" và lý do | Minor | P4-10. |
| Câu chữ của amendment 2 lệch thiết kế ở vài chỗ | Minor | Sửa amendment 2. |
| Amendment 2 chưa ghi đủ những gì đã thấy (số task theo fold × scaffold; PFA nửa đo của mọi fold; mục tiêu inner CV); "chưa thấy metric trên fold test" chỉ đúng theo vai trò outer | Minor | Sửa phần "Thời điểm" của amendment 2. |
| Thiếu 3 giới hạn: RQ3 lẫn với lượng dữ liệu train; SWE-agent ở α = 0,05 có h = +∞; A4 khác M1 cả ở phần chặn | Minor | §11. |
| Điểm dừng (i) của biến thể là phép kiểm lỗi code duy nhất trước mốc đóng băng | Minor | P4-D2: phản ứng như amendment 1 E1.7. |
| `git diff --stat` không chứng minh code train không đổi nếu train và đánh giá chung một file | Minor | Tách `p4_eval.py` (§3.1). |
| Thiết kế chưa có pre-mortem và bước ghi quyết định #18 | Minor | Pre-mortem đặt ở plan thực thi, như P3; bước #18 ở §4.1. |

**Câu hỏi khó nhất của phản biện:** ở cùng α danh nghĩa, các phương pháp có ở cùng điểm vận hành không? Nếu PFA trên fold test khác nhau, chênh lệch ở endpoint chính một phần là chênh lệch PFA.
- Trả lời: PFA được báo cạnh tỷ lệ phát hiện, kèm kỳ vọng và cờ (P4-D18).
- User chọn thêm phân tích mô tả ở PFA khớp nhau, đăng ký trước E1 (P4-D19).

**Các câu hỏi phản biện còn lại** (trả lời của subagent, mình đã kiểm):
1. **Giả định chưa kiểm:**
   - `m1_fit` với ma trận khác 49 cột: đã sửa.
   - Feature phát lại khớp `features.parquet`: có tự kiểm.
   - Chi phí E1: đo trên dữ liệu tổng hợp trước khi chạy.
2. **Mâu thuẫn với tài liệu khác:**
   - Plan ở A20 ghi "cân nhắc bỏ feature mô tả task". Thiết kế này định trước: không sửa M1 vì cờ A20, mà báo A3 cạnh M1 (P4-D14). Khi ghi quyết định #18, mình cập nhật dòng A20 của plan tổng thể cho khớp.
3. **Chỗ "nghe xuôi tai nhưng chưa có bằng chứng":**
   - "biến thể trùng thủ tục với M1": cần sửa `m1_fit` mới đúng;
   - "phủ đường plugin": đã thu hẹp câu chữ;
   - "`git diff --stat` chứng minh code train không đổi": đã tách module.

## 11. Giới hạn cần nêu trong bài

- **RQ3:**
  - Lưới n bị cắt: không scaffold nào đủ task cho n = 200 hoặc 500; Terminus2 và SWE-agent chỉ có n = 20.
  - SWE-agent chỉ có 15 run F⁺ được giữ, nên tỷ lệ phát hiện khi SWE-agent là scaffold đích chỉ có ý nghĩa mô tả.
  - Mô hình RQ3 train trên 2 fold của 3 scaffold, trong khi M1 chính train trên 3 fold của 4 scaffold. Chênh lệch giữa RQ3 và kết quả chính vì vậy lẫn giữa "chuyển scaffold" và "ít dữ liệu train". Phép so sạch của RQ3 là giữa hai cách đặt ngưỡng (a) và (b).
- **SWE-agent ở α = 0,05** có h = +∞ ở outer 0–2 cho mọi phương pháp, do thiếu task hiệu chỉnh (105/1.400 ô của P3). Ở các fold này không phương pháp nào báo động.
- **A4** khác M1 ở cả phần cộng dồn lẫn phần chặn ±c, nên hiệu M1 − A4 không tách riêng được phần cộng dồn.
- **M1 ở outer 1 và 2** cho cùng một model qua 5 seed (`feature_fraction` = `bagging_fraction` = 1,0). Ở hai outer này, độ lệch chuẩn theo seed chỉ đến từ hiệu chỉnh (rút run, U). Điều tương tự đúng với M2, B0, B1, B2, B4 ở mọi outer (thiết kế P3 §2), và có thể đúng với biến thể và RQ3 tùy cấu hình được chọn.
- **PFA:**
  - Clopper–Pearson coi các run là độc lập, nên chỉ có ý nghĩa danh nghĩa (Phần B §5).
  - Đảm bảo PFA là đảm bảo biên theo scaffold. CI của PFA là CI có điều kiện theo 5 tập hiệu chỉnh cố định, nên không kiểm định được đảm bảo biên hay A6 (P4-D18).
  - Trên fold hiệu chỉnh ở P3, 10 ô baseline có PFA điểm > α ở seed 0, và một ô kích hoạt điểm dừng (i) ở seed 1–2 (#17). Báo cáo đặt các ô này cạnh PFA trên fold test.
- **Điểm vận hành:** endpoint chính so tỷ lệ phát hiện ở cùng α danh nghĩa. Phân tích ở PFA khớp nhau (P4-D19) dùng ngưỡng oracle trên chính fold test, nên chỉ mô tả và không triển khai được.
- **FaaP:** chỉ số step chỉ được kiểm nội dung ở OpenHands; FaaP chỉ có phần TB. Nhãn FaaP không có license, nên chỉ dùng để đánh giá.
- **Độ trễ:**
  - chỉ đo cho M1, trên laptop của user (i5-8300H), bằng cách phát lại;
  - không phủ adapter đọc payload hay hook; độ trễ của plugin thuộc RQ4 (P5);
  - không đo chi phí mỗi step của baseline, nên phần đánh đổi độ chính xác và tài nguyên (CLAUDE.md §3) chỉ có số của M1.
- **F1 theo README** có trần thấp: nhiều run không có bước `incorrect`, và P chỉ có một bước nên F1 tối đa mỗi run là 2/(|G| + 1). Không đặt F1 cạnh số đã công bố như một phép so sánh.
- **B4** là bản cài lại lệch số công bố (quyết định #15).
