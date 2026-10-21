# Thiết kế P3 — tune, train lại, hiệu chỉnh và hai điểm dừng

- **Ngày:** 2026-10-21.
- **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-21, quyết định #16. Plan thực thi: `plans/2026-10-21-p3-implementation.md`.
- **Căn cứ:**
  - Pre-registration Phần B, bản chốt (commit `36dbd4c`, code ghim `a18de8c`): `docs/2026-10-21-p2-design/preregistration-part-b.md`.
  - Phần A và amendment 1: `docs/2026-10-20-p0-probe/preregistration-part-a.md`, `docs/2026-10-20-p1-data-pipeline/preregistration-part-a-amendment-1.md`.
  - Plan nghiên cứu, mục P3: `plans/2026-10-20-research-plan-codetracebench.md`.
  - Thiết kế P2: `docs/2026-10-21-p2-design/design.md` (§3 lõi detector, §4 baseline, §8 chi phí).
- **Quan hệ với pre-registration:**
  - Thủ tục do Phần B quy định.
  - Hai chỗ Phần B ghi chưa đủ được làm rõ bằng **amendment 1 của Phần B** (`preregistration-part-b-amendment-1.md`, cùng thư mục, đã chốt):
    - đơn vị và phạm vi của điểm dừng (i);
    - xử lý run lỗi và cấu hình lỗi.
  - Amendment được commit **trước khi** chạy bất kỳ bước nào của P3.
  - Các mục còn lại ở §5 chỉ điền chi tiết cài đặt mà Phần B không ghi, không đổi thủ tục.
- **User đã chọn trong buổi thiết kế (2026-10-21):**
  - Điểm dừng (i) áp dụng cho mọi phương pháp có hiệu chỉnh conformal, ở seed 0, gộp 5 fold hiệu chỉnh (D11, amendment 1 E1).
  - Kiến trúc một bộ điều phối chung; luồng 3 bước, điểm dừng (ii) đặt trước B3 (§3, §4).
  - Các chi tiết cài đặt ở §5. Sau review (§10) có thêm D14–D16 và sửa D7, D8, D10, D11.

## 1. Phạm vi và tiêu chí xong

**P3 gồm:**
1. Tune mọi phương pháp bằng inner CV (Phần B §4), rồi chọn cấu hình cho từng outer fold.
2. Điểm dừng (ii) (Phần B §9).
3. Train lại ở mỗi outer fold × 5 seed; chấm thống kê theo step; đặt ngưỡng conformal (Phần B §3).
4. Điểm dừng (i) (Phần B §9, amendment 1 E1).
5. Xuất model M1 ra JSON, kèm parity với LightGBM.

**P3 không gồm (thuộc P4):** mọi metric trên fold test, kiểm định, ablation A1–A4, RQ3, phân tích độ nhạy, đo độ trễ.

B1′ không có bước hiệu chỉnh. Báo động của B1′ là bước đầu tiên có s_k(B1) ≥ 1 (`baselines.stuck_asis_alarm`), nên P4 suy ra từ thống kê của B1. Các giá trị r/4, r/3, r/6 cho đúng 1,0 khi r = 4, 3, 6, nên phép so ≥ 1 không bị lệch do số thực.

**Tiêu chí xong:**

| ID | Tiêu chí | Kiểm bằng |
|---|---|---|
| P3-1 | Bảng mục tiêu tune đủ 15 split × mọi cấu hình: M1 30, M2 24, B2 12, B3 30, B4 5 giá trị u_min × 4 scaffold, B0 và B1 mỗi phương pháp 1. Có cấu hình được chọn cho từng outer fold. | `table.csv` của 2 run `results/p3-tune/…` |
| P3-2 | Điểm dừng (ii) có kết quả: mục tiêu của M1, B0, B1 và kết luận dừng hay không. | run tune đợt 1 |
| P3-3 | Ngưỡng (h, u_h) và n cho 7 phương pháp × 5 seed × 5 outer fold × 4 scaffold × 2 mức α (1.400 ô). Đếm số ô h = +∞ (tách ô do thiếu task và ô do run lỗi) và số ô h = 0. | `results/p3-final/…/table.csv` |
| P3-4 | Điểm dừng (i): 7 phương pháp × 4 scaffold × 2 mức α ở seed 0. Mỗi ô có PFA theo trọng số task, CI 95%, số task và số fold được gộp, hoặc ghi "không kiểm được". | như trên |
| P3-5 | File dự đoán gồm mọi run S của fold hiệu chỉnh và mọi run của fold test, cho 7 phương pháp × 5 seed × 5 outer fold. File không có cột nhãn. sha256 ghi trong `params.json`. | file trên D:; `params.json`; test |
| P3-6 | 25 model M1 dạng JSON; parity ≤ 1e-6 trên cả 25 model. | `params.json`; bảng parity |
| P3-7 | Mọi test pass; code review bằng subagent mới xong trước khi chạy tune. | pytest; ghi chú review trong plan |
| P3-8 | Mọi run có `code_dirty: false`, và không có commit nào giữa `started_at` và `finished_at` của run (CLAUDE.md §12). | `params.json`; `git log` |
| P3-9 | Tính lại toàn bộ ngưỡng và điểm dừng (i) từ `predictions.parquet` đã ghi ra đĩa cho kết quả trùng khớp với kết quả trong bộ nhớ (D15). | kiểm trong run `final` |

## 2. Điều Phần B đã chốt (chỉ viện dẫn)

- Vai trò fold; dữ liệu train của từng phương pháp: §2.
- Thống kê theo step; báo động có phá thế hòa; hiệu chỉnh theo scaffold trên 1 run S mỗi task: §3.
- Ngân sách tune, mục tiêu tune, seed: §4. Không gian tham số: phụ lục.
- Điểm dừng (i), (ii); trường hợp h = +∞; phương pháp lỗi trên một run: §9.
- Sai lệch so với đăng ký: §10.
- Với M2, B0, B1, B2, B4, và với M1 khi cả feature_fraction lẫn bagging_fraction bằng 1, 5 seed cho cùng thống kê. Khi đó seed chỉ đổi việc rút run hiệu chỉnh và U. Đây là thiết kế của Phần B §4, không phải lựa chọn của P3.

## 3. Kiến trúc

### 3.1 Module

| File | Việc | Ghi chú |
|---|---|---|
| `qcd/models.py` (mới) | M1: `lightgbm.train`. M2: Pipeline của scikit-learn. Cả hai trả margin = logit p_k. `llr_stats(margins, logit_pi, delta, c)` = CUSUM của clip(margin − logit π, −c, c). | Dùng `detect.cusum`. Lấy logit trực tiếp từ margin để tránh logit(1,0) = ∞ khi p_k làm tròn thành 1. |
| `qcd/gbdt.py` (mới) | Suy luận Python thuần từ JSON của LightGBM (`dump_model`): margin = tổng giá trị lá, p = sigmoid(margin). Giá trị thiếu xử lý đúng như LightGBM (`missing_type` None/Zero/NaN, `default_left`; NaN ở nhánh có `missing_type` None được coi là 0). Cây chỉ có một lá được hỗ trợ. | Plugin P5 dùng; P3 dùng để kiểm parity. |
| `qcd/p3.py` (mới) | CLI `tune` và `final`: nạp dữ liệu, vai trò fold, bảng phương pháp, cache, ghi `results/`. | |
| `qcd/dubey_runner.py`, `qcd/dubey.py` (sửa) | Runner nhận danh sách job (cấu hình, seed). Episode được dựng một lần cho mọi job. Có tùy chọn không trả `channels`. Lỗi khi chấm một episode được trả về như run lỗi. `run_dubey` giữ nguyên giao diện (gọi lô 1 job). | Phần B, nhóm D, điểm 22 đã dự liệu việc này. Có test lô = lẻ. |

Không sửa: `features.py`, `detect.py`, `baselines.py`, `textops.py`, `labels.py`, `adapters.py`.

### 3.2 Giao diện phương pháp

Mỗi phương pháp khai báo:
- danh sách cấu hình có thứ tự; chỉ số trong danh sách là `config_id`;
- `fit(train_runs, config, seed)` → trạng thái (model, π, p0/p1, w…);
- `stats(trạng thái, runs)` → với mỗi run: list s_k, hoặc đánh dấu lỗi (D8).

B3 là ngoại lệ: fit và chấm điểm nằm trong một lần gọi runner cho nhiều job, nên bộ điều phối gọi B3 theo lô.

Hàm tính mục tiêu tune và hàm của điểm dừng (i) chỉ nhận run có vai trò train, validation hoặc hiệu chỉnh. Truyền run của fold test vào là lỗi (D13).

### 3.3 Dữ liệu vào

- **Run:** `runs.parquet`, chỉ lấy `include` = True. Có 2.765 run: S 1.214, F⁺ 1.012, F⁰ 539 (`results/p1-pipeline/20261020-230601_seed0`).
- **Feature:** `features.parquet` của run `results/p2-features/20261021-155710_seed0`. Khi nạp, kiểm sha256 khớp `outputs_sha256` trong `params.json` của run đó; lệch thì dừng.
- **Step:** `steps.parquet`, đọc qua `features.steps_from_frame`. Dùng cho B1, B3 (nội dung step) và B4 (ký hiệu).
- **Nhãn step** (Phần A §4):
  - y_k = 1 nếu run thuộc F⁺ và k ≥ τ;
  - y_k = 0 cho mọi step của S và step k < τ của F⁺;
  - F⁰ không dùng để train.
- **Cột của bảng run được dùng:**
  - `pop`, `tau`: nhãn;
  - `task_name`, `fold`: chia dữ liệu;
  - `agent`: ngưỡng, u_min và p0/p1 theo scaffold, đúng như Phần B.
  - Không cột nào đi vào feature (Phần A §8).

## 4. Luồng chạy

### 4.1 Vai trò fold

| Outer k (test) | Fold hiệu chỉnh | Fold train | 3 split inner (validation ← train) |
|---|---|---|---|
| 0 | 1 | 2, 3, 4 | 2 ← {3, 4}; 3 ← {2, 4}; 4 ← {2, 3} |
| 1 | 2 | 0, 3, 4 | 0 ← {3, 4}; 3 ← {0, 4}; 4 ← {0, 3} |
| 2 | 3 | 0, 1, 4 | 0 ← {1, 4}; 1 ← {0, 4}; 4 ← {0, 1} |
| 3 | 4 | 0, 1, 2 | 0 ← {1, 2}; 1 ← {0, 2}; 2 ← {0, 1} |
| 4 | 0 | 1, 2, 3 | 1 ← {2, 3}; 2 ← {1, 3}; 3 ← {1, 2} |

- 15 split đôi một khác nhau, nhưng chỉ dùng 10 cặp fold train. Ví dụ, cặp {3, 4} là tập train của split 2 ← {3, 4} (outer 0) và split 0 ← {3, 4} (outer 1).
- Vì fit là tất định, mỗi cặp fold train chỉ fit một lần cho mỗi cấu hình, rồi chấm các fold validation của mọi split dùng cặp đó. Mục tiêu của từng split không đổi.
- Theo đếm khi review (không lưu thành run, chỉ dùng để ước chi phí):
  - tập train của M1 mỗi cặp có 34,5–40,5 nghìn step;
  - mỗi split của B3 có 825–1.015 run, gồm run S để fit và run S ∪ F⁺ để chấm.

### 4.2 Bước 1 — `tune` đợt 1: M1, B0, B1

- **Mỗi khối (phương pháp, cặp fold train):**
  - fit trên cặp fold train: M1 dùng run S ∪ F⁺; B0 và B1 không fit;
  - chấm run S và F⁺ của các fold validation dùng cặp đó;
  - với mỗi split, tính mục tiêu bằng `detect.tune_objective`, với U = `tie_u(0, traj_id)`.
- **Chọn cấu hình M1 cho từng outer fold:** cấu hình có trung bình mục tiêu qua 3 split của outer fold đó lớn nhất. Hòa (D1) → `config_id` nhỏ hơn.
- **Điểm dừng (ii):**
  - M1 = trung bình qua 5 outer fold của mục tiêu ở cấu hình đã chọn.
  - B0, B1 = trung bình trên cùng 15 split.
  - M1 ≤ max(B0, B1) (so theo D1) → dừng, báo user, không chạy bước 2.
- Ghi run `results/p3-tune/<ts>_seed0`.

### 4.3 Bước 2 — `tune` đợt 2: M2, B2, B4, B3

- Như bước 1. B4 chọn u_min riêng cho từng scaffold (D5).
- B3 chạy theo lô: mỗi cặp fold train 1 lần gọi runner với 30 job, tổng 10 lần gọi. Số lần gọi chạy song song đặt bằng `--workers`.
- Bước này chỉ chạy khi `qcd/` trùng với `qcd/` của run bước 1, kiểm bằng `git diff`. Không trùng thì dừng.
- Ghi run `results/p3-tune/<ts>_seed0` thứ hai.

### 4.4 Bước 3 — `final`

- Đọc cấu hình đã chọn từ 2 run tune. Kiểm `qcd/` trùng với `qcd/` của 2 run đó.
- **Mỗi outer fold k × seed s ∈ {0, …, 4}, mỗi phương pháp:**
  - fit trên fold train của k, với dữ liệu train theo Phần B §2;
  - chấm mọi run S của fold hiệu chỉnh và mọi run (S, F⁺, F⁰) của fold test.
  - Số lần fit:
    - M1: 25 lần.
    - M2, B2, B4: tất định, mỗi outer fold fit 1 lần.
    - B3: mỗi outer fold 1 lần gọi runner với 5 job (5 seed), có `channels`.
    - B0, B1: không fit.
- **Ngưỡng:** cho mỗi phương pháp × seed × outer fold × scaffold × α:
  - lấy cặp (M_i, U_i) từ `one_run_per_task` (seed s) trên run S của scaffold đó trong fold hiệu chỉnh;
  - tính `conformal_threshold`.
- **Điểm dừng (i):** theo D11.
- **JSON và parity:** kiểm mỗi model M1 ngay sau khi fit (D9). Parity > 1e-6 → dừng cả run.
- **Tự kiểm:** theo D15.
- Ghi run `results/p3-final/<ts>_seed0`. File lớn để trên D: (D10).

### 4.5 Đầu ra

| Đầu ra | Nơi | Nội dung |
|---|---|---|
| Bảng mục tiêu tune | `results/p3-tune/…/table.csv` | phương pháp, outer, fold validation, `config_id`, scaffold (chỉ B4), mục tiêu, số run S và F⁺, thời gian |
| Cấu hình | `params.json` của run tune | danh sách cấu hình theo `config_id`; cấu hình chọn cho từng outer fold; kết quả điểm dừng (ii) |
| Ngưỡng; điểm dừng (i); parity; số run lỗi; tham số đã fit (π, p0/p1, w, u_min); số cột sau khi biến đổi của M2 | `results/p3-final/…/table.csv`, phân biệt bằng cột `section` | |
| Dự đoán | D:, `predictions.parquet` | mỗi dòng = 1 run × phương pháp × seed × outer fold: vai trò (cal/test), cờ lỗi, list s_k, list margin (M1, M2), list kênh (B3). Không có cột nhãn. |
| Model M1 | D:, `m1_outer{k}_seed{s}.json` | 25 file |

Plan nghiên cứu gọi đầu ra kiểm tra là `results/p3-sanity/…`. Ở đây điểm dừng (ii) nằm trong run tune đợt 1, điểm dừng (i) nằm trong run `final`.

## 5. Chi tiết cài đặt chốt trước khi chạy

**D1. Rút cấu hình (M1, B3); so hòa**
- Lưới là tích Descartes, các cột theo thứ tự ở phụ lục Phần B, giá trị trong mỗi cột theo thứ tự ghi ở đó.
  - M1: num_leaves, learning_rate, n_estimators, min_child_samples, feature_fraction, bagging_fraction, lambda_l2, δ, c. Lưới có 5.184 điểm.
  - B3: kênh, K, reservoir, leak, spectral radius, cusum_k. Lưới có 324 điểm.
- Danh sách = [cấu hình mặc định] + `random.Random(0).sample(phần còn lại của lưới, 29)`.
  - Mặc định của M1: num_leaves 31; learning_rate 0,1; n_estimators 100; min_child_samples 20; feature_fraction 1,0; bagging_fraction 1,0; lambda_l2 0; δ 0; c = ∞.
  - Mặc định của B3: e+m; K 8; reservoir 128; leak 0,3; spectral radius 0,9; cusum_k 0,5.
- M2 (24), B2 (12), B4 (5 mỗi scaffold): chạy hết, theo thứ tự tích Descartes.
- **So hòa:**
  - mục tiêu là trung bình của các tỷ số, nên hai giá trị bằng nhau trên giấy có thể lệch ở chữ số cuối;
  - mọi phép so (chọn cấu hình, chọn u_min, điểm dừng (ii)) dùng giá trị làm tròn 9 chữ số thập phân, như `detect.conformal_threshold`;
  - hai tỷ số khác nhau với mẫu số ≤ 1.012 lệch nhau hơn 1e-6, nên phép làm tròn không gộp nhầm hai giá trị khác nhau;
  - hòa → `config_id` nhỏ hơn (Phần B §4); với B4, hòa → u_min nhỏ hơn.

**D2. LightGBM 4.6.0 (M1)**
- `lightgbm.train(params, Dataset(X, y), num_boost_round = n_estimators)`.
- `params`:
  - lấy từ cấu hình: num_leaves, learning_rate, min_data_in_leaf = min_child_samples, feature_fraction, bagging_fraction, lambda_l2; bagging_freq = 1 nếu bagging_fraction < 1, ngược lại 0;
  - cố định: objective = binary, seed = s, deterministic = True, force_row_wise = True, num_threads = 4, verbose = −1.
- Không đặt trọng số lớp, không early stopping. Các tham số khác để mặc định của LightGBM.
- Giá trị thiếu để NaN; LightGBM tự xử lý.
- X gồm 49 cột theo thứ tự `features.FEATURES`, kiểu float64. Các dòng train sắp theo (`traj_id`, k), để kết quả không phụ thuộc thứ tự ghép fold.

**D3. M2 (scikit-learn 1.7.1)**
- Pipeline: `SimpleImputer(strategy="median", add_indicator=True)` → `StandardScaler` → `LogisticRegression(penalty="l2", C, solver="lbfgs", max_iter=1000)`.
- Trung vị, trung bình và độ lệch chuẩn đều fit trên tập train (phụ lục Phần B). Dòng train sắp như D2.
- margin = `decision_function`.
- Cách `SimpleImputer` xử lý, ghi để minh bạch:
  - cột không có giá trị nào trong tập train bị bỏ;
  - cột không thiếu trong tập train thì không có cờ thiếu, và giá trị thiếu lúc chấm được thay bằng trung vị.
  - Dữ liệu hiện tại không có cột nào thiếu 100% trên mọi scaffold (Phần B, nhóm D, điểm 20). Số cột sau khi biến đổi của mỗi lần fit được ghi lại.
- Fit không hội tụ: đếm và báo, không đổi thủ tục.
- Với mỗi cặp fold train, 4 lần fit (mỗi giá trị C một lần) dùng chung cho 6 tổ hợp (δ, c).

**D4. π và ℓ_k (M1, M2)**
- π = tỷ lệ step có y = 1 trong tập train của đúng lần fit đó.
- ℓ_k = clip(margin_k − logit π, −c, c); c = ∞ nghĩa là không chặn.
- s_k = `detect.cusum(ℓ, δ)`.

**D5. B4**
- **Warm-up:** w = `b4_warmup` trên độ dài các run S ∪ F⁺ của fold train.
  - Lý do: dùng cùng tập train với M1, M2 và B2. F⁰ không có τ nên không thuộc tập train của phương pháp nào.
  - Cái giá: phải dùng nhãn quần thể để chọn trace cho một baseline không dùng nhãn. Ảnh hưởng tới w rất nhỏ, vì w = ⌈0,1 × độ dài trung bình⌉.
- **Chọn u_min theo scaffold.** Với scaffold a:
  - mục tiêu của một split là `tune_objective` trên các run của a: tỷ lệ phát hiện trên run F⁺ của a, với ngưỡng trong mẫu đặt trên run S của a;
  - split không có run F⁺ nào của a thì bỏ khi lấy trung bình. Không split nào có → u_min = 2. Với dữ liệu hiện tại, mọi fold có ≥ 1 run F⁺ của mỗi scaffold (đếm khi review), nên nhánh này không xảy ra; nó chỉ để code không chia cho 0;
  - hòa → u_min nhỏ hơn.
- Phần B §4 viết rằng chọn u_min theo scaffold "cũng tối đa hóa mục tiêu gộp". Câu lý do này không đúng khi tỷ lệ F⁺ giữa các scaffold khác nhau giữa các inner fold. Quy tắc chọn vẫn giữ nguyên; câu lý do được đính chính ở amendment 1 E3.

**D6. B2**
- Step train lấy từ run S ∪ F⁺ của fold train:
  - trước thay đổi: mọi step của S và step k < τ của F⁺;
  - sau thay đổi: step k ≥ τ của F⁺.
- p0, p1 tính bằng `b2_fit`. Phạm vi ước lượng là gộp hoặc theo scaffold, tùy cấu hình.

**D7. B3 (runner theo lô)**
- **Request:** danh sách job {cấu hình, seed} và cờ `channels`.
  - Episode của tập fit và tập chấm được dựng một lần cho mỗi giá trị `extended` mà các job cần.
  - Mỗi job tạo `Standardizer` và monitor riêng, như code hiện tại.
  - Lỗi khi chấm một episode được bắt riêng và trả về như run lỗi (D8). Lỗi khi fit thuộc D14.
- **Tune:** mỗi cặp fold train 1 lần gọi, 30 job, không `channels`.
  - Fit trên run S của cặp fold train, sắp theo `traj_id` như runner hiện tại.
  - Chấm run S ∪ F⁺ của các fold validation dùng cặp đó.
- **Final:** mỗi outer fold 1 lần gọi, 5 job (cấu hình đã chọn × seed 0–4), có `channels`.
- **Song song:** chạy `--workers` lần gọi cùng lúc, mặc định 4. Mỗi tiến trình con đặt `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` = 1.
- **Test lô = lẻ** trên venv thật:
  - kỳ vọng trùng tuyệt đối;
  - chấp nhận lệch ≤ 1e-12, vì phép tính BLAS có thể lệch ở bit cuối;
  - review đã đọc code của tác giả và không thấy trạng thái ngẫu nhiên toàn cục hay chỗ sửa Episode.
- **Ghi cho P4:** τ̂ của B3 lấy từ kênh đạt max tại bước báo động (argmax theo kênh), không so bằng nhau giữa thống kê và kênh. Theo chú thích trong code của tác giả, hai đường tính lệch nhau khoảng 1e-15.

**D8. Phương pháp lỗi trên một run (Phần B §9; amendment 1 E2)**
- **Chỉ bắt ngoại lệ dự kiến:**
  - `ValueError` do NaN trong `detect`;
  - lỗi khi chấm một episode trong runner B3.
  - Ngoại lệ khác là lỗi code: dừng run.
- **Mã hóa:**
  - Run S lỗi: M = +∞ khi hiệu chỉnh và khi tính mục tiêu tune. Khi đo PFA, tính là có báo động, kể cả khi h = +∞.
  - Run F⁺ lỗi: không có báo động (thống kê rỗng), tức là bỏ lỡ. Không được mã hóa bằng +∞; nếu không, run F⁺ có τ = 1 sẽ bị tính là phát hiện được.
  - Run F⁰ lỗi: đếm riêng, không tính vào tỷ lệ báo động của F⁰.
- **Ngưỡng báo động lỗi (tripwire, chỉ để debug):**
  - dừng run nếu một phương pháp × vai trò lỗi trên hơn 1% số run;
  - hoặc nếu một phương pháp tất định (B0, B1, B2, B4) lỗi trên bất kỳ run nào.
  - Debug bằng `superpowers:systematic-debugging`. Sửa được lỗi code thì chạy lại. Không phải lỗi code thì báo user.
- Đếm theo phương pháp × vai trò; đếm riêng các ô mà run lỗi làm h = +∞.

**D9. JSON và parity**
- `booster.dump_model()` ghi ra JSON; `gbdt.py` đọc JSON đó. Ngưỡng và giá trị lá được ghi với 17 chữ số có nghĩa (review đã kiểm trên lightgbm 4.6.0).
- **Parity trong `final`:**
  - với mỗi model, lấy mọi step của 50 run rút bằng `random.Random(f"{k}:{s}")` từ fold test;
  - max |Δ margin| và max |Δ p| phải ≤ 1e-6;
  - vượt thì dừng run.
  - Phép kiểm này đọc feature của fold test, không đọc nhãn.
- **Test pytest:** model tổng hợp nhỏ phủ đủ 3 kiểu `missing_type`:
  - kiểu Zero cần `zero_as_missing=True`;
  - có NaN ở nhánh kiểu None (LightGBM coi là 0);
  - có cây chỉ một lá;
  - có model dừng trước n_estimators vì không còn nhánh nào tách được.

**D10. Lưu trữ, cache, nguồn gốc**
- **File lớn:** để trong `data/processed/codetracebench-aa213b8/p3/<tên run>/` (junction sang D:), không commit. sha256 ghi trong `params.json`.
- **Cache của `tune`:**
  - mỗi khối (phương pháp, cặp fold train) ghi 1 file JSON chứa mục tiêu của các split dùng cặp đó;
  - thư mục cache có khóa gồm commit và sha256 của bảng run, bảng step và bảng feature;
  - chỉ ghi khối khi cây sạch; chỉ dùng lại khối có cùng khóa;
  - `final` không cache, vì ngắn.
- **`params.json` ghi:**
  - `code_commit`, `code_dirty` (`git status --porcelain qcd`);
  - sha256 đầu vào (feature, bảng run, bảng step, các run tune) và đầu ra;
  - tham số CLI;
  - phiên bản lightgbm, scikit-learn, numpy;
  - `started_at`, `finished_at`.

**D11. Điểm dừng (i) (user chọn; amendment 1 E1)**
- **Phương pháp:** M1, M2, B0, B1, B2, B3, B4.
- **Seed:** dùng seed 0 cho model, cho việc rút run và cho U. Seed 1–4 được tính và báo, không dùng để quyết định dừng.
- **Chia đôi task.** Với outer fold k, fold hiệu chỉnh c = (k+1) mod 5:
  - lấy các task có ≥ 1 run S trong fold c, sắp theo tên;
  - xáo bằng `random.Random(f"0:{c}")`;
  - ⌈n/2⌉ task đầu là nửa hiệu chỉnh, phần còn lại là nửa đo.
- **Mỗi phương pháp, scaffold a, α ∈ {0,05; 0,1}, fold c:**
  - ngưỡng tính từ run S của a thuộc nửa hiệu chỉnh, 1 run mỗi task (seed 0);
  - với mỗi task t thuộc nửa đo, PFA_t = tỷ lệ run S của a thuộc t có báo động.
- **Gộp:**
  - chỉ gộp các fold có h hữu hạn;
  - PFA = trung bình PFA_t trên mọi task (của nửa đo, thuộc các fold được gộp) có run S của a;
  - CI 95% tính bằng bootstrap percentile theo task, 10.000 lần, `numpy.random.default_rng(0)`.
  - Không fold nào có h hữu hạn → ô ghi "không kiểm được", không phải "đạt".
  - Ở α = 0,05, trường hợp này gần như chắc chắn với SWE-agent và có khả năng cao với Terminus2. Nửa fold của SWE-agent có khoảng 7–12 task, của Terminus2 khoảng 10–16 task, trong khi cần ≥ 19 (`results/p2-design-stats/20261021-094740_seed0`).
  - Nửa fold chia theo task của mọi scaffold, nên số task của một scaffold trong mỗi nửa là ngẫu nhiên. Số thật được báo trong bảng.
- **Quy tắc dừng:** dừng nếu có ô (phương pháp, scaffold, α) mà cận dưới của CI > α.
- **Phản ứng khi điểm dừng kích hoạt** (định trước, amendment 1 E1):
  - debug bằng `superpowers:systematic-debugging`;
  - tìm thấy lỗi code: sửa, chạy lại P3 từ bước bị ảnh hưởng, ghi vào bài;
  - không tìm thấy lỗi: báo user, giữ nguyên ngưỡng và thủ tục, chạy tiếp, ghi vào bài;
  - mọi thay đổi thủ tục sau đó phải viết thành amendment mới, vì fold hiệu chỉnh là fold test của một outer fold khác.
- **Báo kèm:** số task, số fold được gộp, số ô h = +∞, và giá trị từng fold (chỉ mô tả).
- **Giới hạn** (ghi vào bài, §11).

**D12. Điểm dừng (ii):** như §4.2.

**D13. Thống kê của fold test**
- Ghi vào `predictions.parquet` cùng với thống kê của fold hiệu chỉnh.
- Không đoạn code nào của P3 tính metric từ run của fold test. Có test cho điều này:
  - `predictions.parquet` không có cột nhãn;
  - hàm mục tiêu tune và hàm của điểm dừng (i) báo lỗi khi nhận run có vai trò test.

**D14. Lỗi khi fit cả một cấu hình (amendment 1 E2)**
- Ví dụ: `b2_fit` chia cho 0 khi tập train không có step sau thay đổi nào có `p_err`.
- Khi tune: mục tiêu của cấu hình đó ở split đó = 0; đếm và báo.
- Khi `final`: dừng run, báo user.
- Riêng B3: lỗi khi fit làm hỏng cả lần gọi runner, nên áp dụng cho mọi job của lần gọi đó.

**D15. Tự kiểm sau khi ghi file**
- Trong `final`, sau khi ghi `predictions.parquet`, đọc lại file và tính lại:
  - toàn bộ 1.400 ngưỡng;
  - bảng điểm dừng (i).
- Kết quả phải trùng khớp với kết quả trong bộ nhớ; lệch thì dừng run.

**D16. Ngưỡng ở mức sàn**
- Ô có h = 0: khi đó run báo động ngay khi có s_k > 0, hoặc tại k = 1 nếu U > u_h.
- Đây là hành vi đúng của phá thế hòa (Phần B §3). Đếm số ô này và báo kèm, như với h = +∞.

## 6. Phương án đã cân nhắc

| Vấn đề | Phương án | Chọn | Lý do |
|---|---|---|---|
| Kiến trúc | (A) một bộ điều phối chung; (B) mỗi phương pháp một script; (C) `GridSearchCV` | (A), user duyệt | (A) bảo đảm "cùng thủ tục" (DoD-3) ngay trong cấu trúc code. (B) lặp logic fold và hiệu chỉnh 6 lần. (C) không hợp với fold cố định theo hash task, mục tiêu tự định nghĩa và B3 chạy trong venv khác. |
| Tăng tốc B3 | (a) gom cấu hình, dựng Episode một lần; (b) chạy song song; (c) cả hai; (d) giảm ngân sách | (c) | Theo design P2 §8, khoảng 60% thời gian một lần gọi là dựng Episode. (d) trái Phần B §4. |
| Đơn vị fit khi tune | (a) mỗi split; (b) mỗi cặp fold train | (b) | 15 split dùng 10 cặp. Fit tất định nên kết quả không đổi; số lần fit giảm một phần ba. |
| Thứ tự tune | (a) mọi phương pháp một lượt; (b) M1, B0, B1 trước, kiểm điểm dừng (ii) rồi mới chạy phần còn lại | (b), user duyệt | Bước rẻ có quyền phủ quyết bước đắt (CLAUDE.md §5). |
| Chấm fold test | (a) P3 ghi thống kê, P4 đọc; (b) P4 tự chấm | (a) | Với (b), B3 phải fit lại 5 lần gọi. P3 không tính metric nào trên fold test (D13). |
| Phạm vi điểm dừng (i) | (a) mọi phương pháp, seed 0, gộp fold; (b) chỉ M1; (c) mọi phương pháp × 5 seed | (a), user chọn | Thủ tục hiệu chỉnh dùng chung. Gộp fold vì nửa fold của SWE-agent chỉ có khoảng 7–12 task. (c) có 280 phép kiểm, dễ dừng vì báo nhầm. |
| Ghi cách hiểu điểm dừng (i) ở đâu | (a) chỉ trong thiết kế; (b) amendment của Phần B | (b) | Câu chữ của Phần B §9 ("fold hiệu chỉnh", "kiểm từng scaffold") có thể đọc là kiểm riêng từng fold. Gộp fold là đổi đơn vị so với cách đọc đó, nên phải công khai như một amendment, làm trước khi có dữ liệu. |
| Fold có h = +∞ khi gộp | (a) gộp cả (PFA = 0 theo định nghĩa); (b) chỉ gộp fold có h hữu hạn | (b) | (a) làm loãng phép kiểm. Việc h hữu hạn hay không chỉ phụ thuộc số task của nửa hiệu chỉnh, không phụ thuộc thống kê, nên (b) không làm lệch PFA. |
| Chạy dài bị ngắt | (a) cache theo khối; (b) không cache | (a) | Run 4–6 giờ trên laptop. |
| Dạng file dự đoán | (a) mỗi dòng 1 step; (b) mỗi dòng 1 run, cột dạng list | (b) | Khớp cách lõi detector đọc (list s_k của một run); ít dòng hơn. |
| Lưu B1′ | (a) riêng; (b) P4 suy từ B1 | (b) | `stuck_asis_alarm` là bước đầu tiên có s_k(B1) ≥ 1. |

## 7. Giả định và ẩn số

| Ẩn số | Ảnh hưởng | Giải quyết |
|---|---|---|
| Chi phí thật của B3. Mỗi step của ESN có phần chi phí Python cố định, nên reservoir nhỏ không rẻ hơn theo đúng tỷ lệ K·R². | Lịch chạy; có vượt 24 giờ CPU không | Đo ở bước đầu của plan, trên 3 cấu hình: nhỏ nhất, mặc định, lớn nhất (R 256, K 8, e+m+x). Vượt thì hỏi user. |
| Code Dubey có giữ nguyên kết quả khi chạy theo lô không | B3 lệch so với Phần B | Review đã đọc code và không thấy trạng thái ngẫu nhiên toàn cục hay chỗ sửa Episode. Vẫn giữ test lô = lẻ trên venv thật. |
| LightGBM có cho cùng model khi fit lại trên cùng máy không | Tái lập | Review đã thử: 2 lần fit cho cùng model. Vẫn giữ test. |
| RAM khi 4 tiến trình B3 chạy cùng lúc (request chứa toàn văn observation, khoảng 70 triệu ký tự mỗi split theo đếm khi review) | Tràn RAM | Đo ở bước đo thời gian; giảm `--workers` nếu cần. |
| Máy ngủ khi chạy qua đêm | Run dừng giữa chừng | User tắt chế độ ngủ; cache cho phép chạy tiếp. |
| Exchangeability (A6) | PFA vượt α trên fold test | Đo ở P4 (PFA trên fold test, có CI). Điểm dừng (i) không kiểm được A6, vì hai nửa exchangeable theo cách chia; nó chỉ bắt lỗi cài đặt. |
| Tỷ lệ run lỗi | Phần B §9 | Đếm và báo; tripwire ở D8. |
| LR không hội tụ | M2 sai | `max_iter` = 1000; đếm cảnh báo. |

## 8. Chi phí ước lượng và điểm dừng

| Bước | Ước lượng (thô) | Căn cứ |
|---|---|---|
| `tune` đợt 1 | M1: 300 lần fit LightGBM (10 cặp × 30 cấu hình), mỗi lần 34,5–40,5 nghìn step × 49 feature, tổng 20–40 phút. B0, B1: vài phút. | Ước thô. |
| `tune` đợt 2 | M2 (40 lần fit), B2, B4: khoảng 15 phút. B3: 10 lần gọi × 30 job, ước 6–12 giờ CPU; với 4 tiến trình là 2–4 giờ thực. | Một lần gọi 100 run ở cấu hình mặc định mất 16 s, 60% là dựng Episode (đo khi code review P2, design P2 §8, không lưu thành run). Ước này giả định chi phí tỷ lệ K·R², điều mà phần chi phí Python cố định mỗi step làm sai lệch. Vì vậy phải đo lại. |
| `final` | M1 25 lần fit; B3 5 lần gọi (25 job, có `channels`); các phương pháp khác: dưới 1 giờ. | |
| **Tổng** | Khoảng 4–6 giờ thực; nên chạy qua đêm. | |

**Điểm dừng:**
- **Bước đo thời gian (đầu plan):** B3 ngoại suy vượt 24 giờ CPU, hoặc RAM vượt 12 GB với 4 tiến trình → dừng, hỏi user.
- **Điểm dừng (ii) trúng:** báo user, không chạy bước 2.
- **Điểm dừng (i) trúng:** phản ứng đã định ở D11.
- **Tripwire lỗi (D8) hoặc lỗi fit ở `final` (D14):** dừng, debug.
- **Parity vượt 1e-6, hoặc tự kiểm D15 lệch:** dừng, sửa.

## 9. Test và review

**Test (TDD, chạy trên dữ liệu tổng hợp trừ khi ghi khác):**
- **Chống rò nhãn:**
  - các tập train, validation, hiệu chỉnh và test không giao nhau ở mức task;
  - fold test không bao giờ lọt vào dữ liệu fit của bất kỳ phương pháp nào;
  - trung vị và hệ số chuẩn hóa của M2, π, p0/p1 và w chỉ tính trên tập train;
  - B3 chỉ fit trên run S;
  - tập hiệu chỉnh chỉ chứa run S;
  - `predictions.parquet` không có cột nhãn; hàm mục tiêu tune và hàm của điểm dừng (i) báo lỗi khi nhận run của fold test.
- **Logic:**
  - rút cấu hình tất định, cấu hình mặc định đứng đầu, không lặp;
  - nhóm split theo cặp fold train cho cùng mục tiêu như fit riêng từng split;
  - chọn cấu hình theo trung bình 3 split; so hòa theo D1;
  - chọn u_min theo scaffold;
  - điểm dừng (ii);
  - chia đôi task, gộp fold có h hữu hạn, ô "không kiểm được" của điểm dừng (i);
  - mã hóa run lỗi: run F⁺ lỗi có τ = 1 vẫn là bỏ lỡ; run S lỗi là có báo động kể cả khi h = +∞;
  - tripwire lỗi;
  - cache từ chối khi khác khóa.
- **Model:**
  - `llr_stats` khi c = ∞ và c = 3;
  - LightGBM tất định;
  - parity của `gbdt.py` trên model tổng hợp, phủ các trường hợp ở D9.
- **Runner B3:** lô = lẻ, chạy trên venv thật với mẫu nhỏ.

**Review:**
- Code review bằng subagent mới, model mạnh nhất, trên toàn bộ phần code P3, trước khi chạy `tune`. Theo CLAUDE.md §8, code pipeline phải được review trước khi lấy số liệu.
- Kiểm `verification-before-completion` trước khi báo xong.

## 10. Kết quả review 3 vòng (CLAUDE.md §6)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục | Kết quả | Bằng chứng |
|---|---|---|
| Số liệu khớp run | Khớp. | 2.765 run (S 1.214, F⁺ 1.012, F⁰ 539) và 15 run F⁺ của SWE-agent: `results/p1-pipeline/20261020-230601_seed0/table.csv`. Số task S mỗi fold, dùng để tính cỡ nửa fold: `results/p2-design-stats/20261021-094740_seed0/table.csv`. 16 s mỗi 100 run và 60%: design P2 §8. |
| Số đếm không có run | Đã ghi rõ. | Số step của tập train mỗi cặp, số run mỗi split của B3, số ký tự observation: đếm khi review, chỉ dùng để ước chi phí. Không đưa vào bài. |
| Số học | Đúng. | Lưới M1 = 4·2·3·3·2·2·3·3·2 = 5.184; lưới B3 = 2·2·3·3·3·3 = 324; số ô ngưỡng = 7·5·5·4·2 = 1.400; số phép kiểm nếu dùng 5 seed = 7·4·2·5 = 280. |
| Trích dẫn | Không có trích dẫn mới. | — |
| Logic | Đã sửa một lỗi. | Bản trước mã hóa run lỗi theo một cách chung, nên run F⁺ lỗi có τ = 1 có thể bị tính là phát hiện được (D8). Đối chiếu `detect.py`: r = ⌈(n+1)(1−α)⌉ khớp Phần B §3; `tune_objective` khớp Phần B §4. |
| Ước lượng hay số đo | Đã ghi rõ. | Mọi con số ở §8 ghi "ước thô" kèm căn cứ. |

### Vòng 2 — Thẩm định thiết kế

| Câu hỏi | Kết quả |
|---|---|
| Có cách đơn giản hơn không | Đã cân nhắc bỏ cache và bỏ chạy song song. Cả hai đều rẻ để cài, còn run thì dài, nên giữ. Gộp fit theo cặp fold train giảm số lần fit mà không đổi kết quả. |
| Tiêu chí xong đo được không | P3-1 đến P3-9 đều trỏ tới file, bảng hoặc test cụ thể. |
| Lỗ hổng phương pháp | Rò nhãn: mọi đường fit và chọn cấu hình chỉ dùng fold train (vòng 3 kiểm độc lập). Thay đổi sau khi thấy kết quả của điểm dừng: bắt buộc viết amendment (D11). Baseline được tune bằng cùng thủ tục và ngân sách đã đăng ký. |
| Nhất quán với quyết định đã chốt | #13 (Phần B commit trước mọi metric theo nhãn: đã commit ở `36dbd4c`); #14 (u_min theo scaffold); #15 (giữ B4); #8 (GBDT xuất JSON). Riêng đơn vị của điểm dừng (i) cần amendment 1, chờ user duyệt. |

### Vòng 3 — Phản biện (subagent độc lập, context sạch)

Subagent đọc thiết kế, Phần A, Phần B, plan nghiên cứu, thiết kế P2, code `qcd/` và code của Dubey. Kết quả: không có lỗi Critical, 4 lỗi Important, 9 lỗi Minor. Cách xử lý:

| Phát hiện | Mức | Xử lý |
|---|---|---|
| Ở α = 0,05, điểm dừng (i) không thể kích hoạt cho Terminus2 và SWE-agent, vì h = +∞ ở mọi fold. Mình sửa lại: điều này đúng nếu mỗi nửa có đúng một nửa số task; với Terminus2, phép chia ngẫu nhiên đôi khi cho nửa có ≥ 19 task. | Important | Ghi "không kiểm được" thay vì "đạt"; chỉ gộp fold có h hữu hạn; nêu ở giới hạn (D11, §11). |
| CI của điểm dừng (i) không phản ánh độ biến thiên của nửa hiệu chỉnh; khả năng báo nhầm ở ít nhất một ô có thể tới khoảng 10–30% (ước lý tưởng của reviewer, không tính trên dữ liệu dự án); chưa định trước phản ứng | Important | Định trước phản ứng (D11, amendment 1 E1); thêm tự kiểm D15; nêu ở giới hạn. |
| Gộp fold đổi đơn vị so với câu chữ của Phần B §9 | Important | Viết amendment 1 E1, làm trước khi có dữ liệu. |
| Bắt ngoại lệ theo từng run có thể che lỗi hệ thống; run F⁺ lỗi phải mã hóa là không báo động | Important | Chỉ bắt ngoại lệ dự kiến; mã hóa riêng run S, F⁺, F⁰; thêm tripwire (D8). |
| Lỗi khi fit cả một cấu hình chưa có quy tắc | Minor | D14, amendment 1 E2. |
| Warm-up của B4 dùng nhãn quần thể; câu lý do ở Phần B §4 về u_min sai | Minor | Ghi lý do (D5); đính chính câu lý do ở amendment 1 E3. |
| So hòa bằng số thực | Minor | Làm tròn 9 chữ số (D1). |
| Ngưỡng ở mức sàn | Minor | Đếm và báo (D16). |
| Test parity thiếu các trường hợp `zero_as_missing`, cây một lá, dừng sớm | Minor | Thêm vào D9. |
| Cách `SimpleImputer` xử lý cột thiếu | Minor | Ghi rõ ở D3; ghi số cột sau khi biến đổi. |
| Sai số cho test lô = lẻ; cách lấy τ̂ của B3 | Minor | Chốt ≤ 1e-12; ghi cho P4 (D7). |
| Khóa cache chỉ có commit | Minor | Thêm sha256 đầu vào; chỉ ghi khi cây sạch (D10). |
| Điểm dừng (ii) là phép phủ quyết yếu: M1 chọn tốt nhất trong 30 cấu hình, B0 và B1 không tune | Minor | Nêu ở giới hạn (§11). Thủ tục đã đăng ký, không đổi. |

Các câu hỏi vòng 3:
1. **Câu hỏi khó nhất của hội đồng:** "Điểm dừng (i) là phép kiểm thực nghiệm duy nhất về kiểm soát PFA trước fold test. Nó gần như không thể kích hoạt cho 2/4 scaffold ở α = 0,05. CI của nó bỏ qua độ biến thiên của nửa hiệu chỉnh, và nó không phát hiện được vi phạm A6. Vậy qua được nó chứng minh gì?" Trả lời: nó chỉ bắt lỗi cài đặt thô. Kiểm soát PFA được đánh giá ở P4 trên fold test. Cả hai điều này ghi ở §11.
2. **Giả định chưa kiểm chứng:** chi phí B3 và RAM (đo ở bước đầu của plan); tính tất định khi chạy theo lô (có test).
3. **Mâu thuẫn với văn bản khác:** chỉ có đơn vị của điểm dừng (i), xử lý bằng amendment 1. Reviewer xác nhận mục tiêu tune, cách chọn cấu hình, seed, hiệu chỉnh và điểm dừng (ii) khớp Phần B.
4. **Chỗ "nghe xuôi tai nhưng chưa có bằng chứng":**
   - ước chi phí: sẽ đo lại;
   - câu "điểm dừng (i) xử lý A6": đã sửa ở §7;
   - câu "P3 không đọc thống kê fold test": thêm test (D13).

## 11. Giới hạn cần nêu trong bài

- **Điểm dừng (i):**
  - chỉ bắt lỗi cài đặt thô;
  - CI chỉ phản ánh độ biến thiên của nửa đo;
  - không phát hiện được vi phạm exchangeability, vì hai nửa exchangeable theo cách chia;
  - ở α = 0,05, SWE-agent và nhiều khả năng cả Terminus2 không kiểm được.
- **Điểm dừng (ii):** so cấu hình tốt nhất trong 30 cấu hình của M1 (ước lượng lạc quan) với B0 và B1 không cần tune, nên đây là phép phủ quyết yếu.
- **Câu lý do ở Phần B §4** về việc chọn u_min theo scaffold là sai; quy tắc vẫn giữ (amendment 1 E3).
- **Warm-up của B4** dùng nhãn quần thể để chọn trace (D5).
