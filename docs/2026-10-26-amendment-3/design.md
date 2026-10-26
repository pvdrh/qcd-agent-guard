# Thiết kế amendment 3: phân tích khám phá X1–X5 và đưa vào bản arXiv v1

- **Ngày:** 2026-10-26.
- **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-26: user trả lời "Duyệt, viết plan" sau khi đọc bản sửa theo review vòng 3 (#24). Plan thực thi: `plans/2026-10-26-amendment-3.md`.
- **Căn cứ:**
  - Đánh giá "kết quả này đã đủ để viết báo chưa" (phiên 2026-10-26). Các câu phản biện khó nhất được nêu:
    - M1 không phân biệt được với B0 ở endpoint chính;
    - tín hiệu của M1 có thể đến từ độ dài run hoặc độ khó task;
    - M1 phát hiện τ hay chỉ dự đoán run thất bại;
    - báo động đến muộn.
  - Các câu "chưa" trong bản Việt đã duyệt: mục 8.2 (dòng 39, 40, 44), mục 9.2 (dòng 29, 33, 44).
  - **Amendment 3** (cùng thư mục, bản nháp): định nghĩa F1–F6. Thiết kế này chỉ dẫn chiếu tới đó, không chép lại.
  - Phần B, amendment 1 và amendment 2. Thiết kế P3 (D1–D16) và thiết kế P4 (P4-D1–P4-D19), dùng lại trừ chỗ ghi khác.
  - Quyết định #20, #21, #22 và #24.
- **User đã chọn** (AskUserQuestion, 2026-10-26):
  1. Dừng bản arXiv v1 để gộp phần bổ sung vào v1. Claude đã khuyến nghị đăng v1 trước rồi đưa phần bổ sung vào v2.
  2. Phạm vi: Claude đề xuất X1–X5 và user duyệt. Không làm X6 (hiệu chỉnh theo scaffold × nhóm task).
  3. M1-out được tune theo mục tiêu không dùng τ.
  4. P5 (plugin, RQ4) không vào v1; để cho v2 và bản tạp chí.
  5. Làm amendment 3 trước, P5 sau.

## 1. Phạm vi và tiêu chí xong

**Gồm:**
- X1–X5 theo amendment 3, F2–F6;
- báo cáo số liệu;
- đưa kết quả vào bản thảo tiếng Việt;
- review và user duyệt lại.

**Không gồm:**
- P5;
- X6;
- debug B3 ở mini-SWE-agent;
- monitor dùng LLM, vì trái ràng buộc $0 (#7);
- dataset thứ hai;
- sửa M1;
- chạy lại E1.

**Tiêu chí xong (DoD), mỗi điểm kiểm được:**
1. Amendment 3 ở trạng thái ĐÃ CHỐT trong một commit riêng. Thời điểm của commit đó phải trước `started_at` của run T1.
2. Có `qcd/amend3.py` và `tests/test_amend3.py`. `python -m pytest -q tests/` pass, và các test cũ không bị sửa.
3. Có ba run, cả ba ghi `code_dirty: false`:
   - `results/p4-amend3-tune/…`
   - `results/p4-amend3-final/…`
   - `results/p4-amend3-eval/…`
4. Run eval tự kiểm và ghi kết quả vào `params.json`:
   - ngưỡng lệch 0 ô so với `p3-final`;
   - tính lại các hàng sau bằng code mới, rồi so với bảng E1 tới 9 chữ số:
     - tỷ lệ phát hiện của 5b, với M1, M2, B0–B4;
     - các metric F⁺ trên toàn bộ run F⁺ ở d = 0, với M1, M2, B0–B4;
     - hiệu ℓ của 6, với M1, M2.
5. Có báo cáo `docs/2026-10-26-amendment-3/report.md`, đủ mọi hàng của F2–F6, kể cả các ô bất lợi cho M1. ⏸ User duyệt.
6. Bản thảo đã sửa:
   - thêm mục 7.8;
   - sửa các mục 1.4, 6.6, 6.9, 8.2, 8.3, 9.2, 9.5, chương 10, tóm tắt và phụ lục.
   
   Sau khi sửa: `check_numbers` báo lỗi 0 với nguồn mới, `test_manuscript` pass, đã review 3 vòng và review độc lập các chương sửa. ⏸ User duyệt lại.
7. Ghi #24 vào `decisions.md`. Plan arXiv ghi trạng thái tạm dừng và điểm tiếp tục. Cập nhật trạng thái ở CLAUDE.md §0.

## 2. Kiến trúc

### 2.1 Module

- **`qcd/amend3.py`** (mới), ba lệnh:
  - `tune`;
  - `final --tune <run>`;
  - `eval --p3-final <run> --final <run>`.

  Module dùng lại:
  - từ `p3`: `load`, `configs`, `splits`, `pick`, `method_stats`, `tables`, `select_all`, `write_run`, `_git_state`;
  - từ `p4`: `_cache` và `_cached`;
  - từ `p4_eval`: `load_runs`, `pred_path`, `thresholds`, `recorded_thresholds`, `read_lists`, `outcomes`, `cell`, `row`, `fit_params`;
  - từ `metrics`: `boot_counts`, `ratio`, `quantile`, `summary`;
  - từ `detect`: `insample_threshold`, `first_alarm`, `tie_u`.
- **`qcd/p3.py`:** `tune_block` có thêm hai tham số tùy chọn, `pops` (mặc định `("S", "F+")`) và `obj` (mặc định `objective`). Mọi lời gọi cũ giữ nguyên hành vi. Ngoài chỗ này, `p3.py` không đổi.
  - `pops` phải được truyền vào cả ba lời gọi `pick`: tập train, tập validation và tập chấm.
  - Tripwire duyệt mọi quần thể trong `pops`.
  - Nếu sót một lời gọi, F⁰ sẽ lặng lẽ rời khỏi tập validation. Test 3 ở §8 bắt lỗi này.
- **`qcd/p4_eval.py` không sửa,** để run E1 vẫn tái lập được từ commit hiện tại.
- **`manuscript/scripts/make_tables.py` và `check_numbers.py`:** thêm bảng của X1–X5 và khóa nguồn mới trong `TABLES`. Glob `RUNS` hiện có đã khớp `results/p4-amend3-*`.

### 2.2 M1-out (amendment 3 F6)

- **`outcome_runs(runs)`:** trả bản sao của các run, với y = 1 ở mọi step nếu `pop` ∈ {F⁺, F⁰} và y = 0 nếu `pop` = S. Đặt `tau = None` để không đường code nào đọc được τ. Run gốc không đổi.
- **`objective_out(val, stats, outer)`:**
  - giữ guard D13 như `p3.objective`;
  - ngưỡng trong mẫu theo scaffold, tính trên mọi run S bằng `detect.insample_threshold`;
  - trả tỷ lệ run thất bại có báo động;
  - không đọc `tau`.
- **Tune:** với mọi cặp của `p3.splits()`, gọi `p3.tune_block("M1", outcome_runs(runs), pair, ks, pops=("S", "F+", "F0"), obj=objective_out)`, rồi chọn cấu hình bằng `p3.select_all`. Có cache như `p4.ablate_tune`.
- **Final:** như `p4.ablate_final`, khác ở chỗ train trên S ∪ F⁺ ∪ F⁰. Ngưỡng, bảng và điểm dừng (i) đi qua `p3.tables`. Ghi `predictions.parquet` cùng schema, với `method = "M1out"`.

### 2.3 Eval (amendment 3 F2–F6)

- **Đầu vào:** dự đoán của `p3-final` (M1, M2, B0–B4) và của M1-out. Kiểm sha256 theo P4-D15.
- **Ngưỡng:** tính bằng `p4_eval.thresholds`, rồi tự kiểm với ngưỡng đã ghi ở từng run nguồn.
- **Các phần X1–X5:** mỗi phần một hàm, ghi vào `table.csv` với cùng cột như E1, cột `section` mang giá trị `x1`–`x5`.
- **Tự kiểm hồi quy:** dùng các hàm mới tính lại những hàng E1 đã có, như DoD 4:
  - tỷ lệ phát hiện của 5b, từ hàm X1;
  - d = 0 trên toàn bộ run F⁺, từ hàm X4;
  - hiệu ℓ của 6, từ hàm X3.
  
  Nếu lệch so với bảng E1 thì báo `RuntimeError` và không ghi run.
- **Δ_tầng của X1:** E1 dựng danh sách task và trọng số bằng `cell()`, riêng cho từng quần thể. X1 cần một danh sách task chung cho S ∪ F⁺, nên dùng một hàm riêng: mỗi lần rút bootstrap tính cả (a) lẫn (b) trên cùng trọng số task.
- **AUROC của X2:** tính riêng trong từng ô (scaffold, fold), vì các run trong ô được chấm bằng cùng một mô hình.
  - Cặp cùng task là tổng theo task của số cặp thuận và số cặp. Bootstrap theo task vì vậy chỉ là tổng có trọng số w_t.
  - Cặp khác task dùng thống kê Mann–Whitney có trọng số w_t(i)·w_t(j): sắp các run một lần theo M, rồi lấy tổng tích lũy trọng số của run S; trừ đi phần cùng task.

## 3. Luồng chạy và mốc đóng băng

1. User duyệt thiết kế này, rồi duyệt plan.
2. Commit amendment 3 ở trạng thái ĐÃ CHỐT, trong một commit riêng.
3. Viết code theo TDD và commit. Mọi lựa chọn cài đặt mà amendment chưa ghi đều được chốt trong plan, trước bước 6.
4. T1 `amend3 tune` → `results/p4-amend3-tune/…`
5. T2 `amend3 final --tune <T1>` → `results/p4-amend3-final/…`, kèm điểm dừng (i).
6. E3 `amend3 eval` → `results/p4-amend3-eval/…`. Đây là lần đầu X1–X5 được tính.
7. Viết báo cáo và bảng bằng script từ `table.csv`, như P4. ⏸ User duyệt số liệu.
8. Sửa bản thảo theo từng chương, chạy `check_numbers`, review 3 vòng, rồi review độc lập. ⏸ User duyệt lại.
9. Quay lại plan arXiv ở Task 17, bước 3.

**Sau E3:**
- Lỗi code là chỗ code lệch câu chữ của amendment 3. Sửa lỗi code thì chạy lại thành run mới và ghi cả hai run.
- Mọi đổi khác về định nghĩa, phạm vi hay phân tích phải viết thành amendment 4.

## 4. Phương án đã cân nhắc

| Điểm | Phương án | Chọn | Lý do |
|---|---|---|---|
| Thời điểm | (a) đăng v1 trước, bổ sung ở v2; (b) gộp vào v1; (c) chạy song song, v1 không gồm | (b), user chọn | Claude khuyến nghị (a). (c) bị loại vì khi đăng, v1 sẽ ghi "chưa tính" cho số đã có. |
| Nhóm của X2 | (a) (scaffold, task), điểm M thô; (b) (model, task), điểm p-value theo scaffold; (c) task; (d) (scaffold, model, task) | (a) | Ở (a), cùng task nghĩa là cùng fold, nên cùng mô hình và so trực tiếp được; có 493 cặp. (b) chỉ có 256 cặp, mọi cặp đều khác scaffold, và độ phân giải của p phụ thuộc cỡ tập hiệu chỉnh: SWE-agent có p_min 0,042–0,063, OpenHands có p_min ≤ 0,012. (d) không có nhóm nào. Bản nháp đầu chọn (b); review vòng 3 đổi sang (a). |
| Đối chứng độ dài của X2 | (a) A_ngắn trên các cặp mà run F⁺ ngắn hơn; (b) chỉ so A_trong với của B0 | (a) | (b) không chứng minh được tín hiệu ngoài độ dài; trên tập của (a), B0 bằng 0 theo cấu tạo. |
| X1 | (a) chỉ PFA trên S theo tầng; (b) Δ_tầng = báo động trên F⁺ − PFA trên S, đối chiếu với B0 | (b) | Với (a), max CUSUM dưới H0 tăng theo T, nên PFA tăng theo tầng ở mọi phương pháp và kết luận đã định trước. Bản nháp đầu chọn (a). |
| Phân tích chính của X3 | (a) τ giả trên run S; (b) τ lùi 10 step trên run F⁺, đọc qua hiệu ghép cặp | (b) là chính, (a) là phụ | Run S không đi xuống, nên (a) gần 0 dưới cả hai giả thuyết. |
| Kẹp biên ở X4 | (a) kẹp τ + d vào [1, T]; (b) dùng tập run cố định 4 ≤ τ ≤ T − 3 | (b) | (a) làm đổi thành phần mẫu theo d (97 run ở d = −3, 76 run ở d = +3), và khi τ_d = T thì phát hiện chỉ còn là báo động ở step cuối. |
| Kiểm định ở X5 | (a) không kiểm định, chỉ mô tả; (b) sign-flip, một họ gồm 2 mức α; (c) thêm biến thể M1-out-τtune (nhãn kết cục, tune theo mục tiêu τ), khoảng 15 phút CPU | (a), user chọn ngày 2026-10-26 | So sánh tỷ lệ phát hiện nghiêng về M1 theo cấu tạo (amendment 3 F6.7). (b) còn lệch Phần B §6, vốn tách mỗi α một họ và đọc theo p Holm. (c) tách được tác động của nhãn khỏi mục tiêu tune, nhưng đổi lựa chọn của user và thêm một biến thể. |
| Mục tiêu tune của X5 | (a) không dùng τ; (b) dùng τ như M1 | (a), user chọn | (a) mô phỏng monitor làm ra khi không có nhãn step. Đổi lại, hiệu so với M1 gộp cả nhãn train lẫn mục tiêu tune; bài phải nêu điều này. |
| Tập train của X5 | (a) S ∪ F⁺ ∪ F⁰; (b) S ∪ F⁺ | (a) | Không có nhãn step thì không tách được F⁺ khỏi F⁰; (b) ngầm dùng τ để chọn run. |
| τ giả của X3 | (a) vị trí tương đối ρ cố định; (b) rút ngẫu nhiên theo phân bố τ/T | (a) | Tất định, không thêm seed. |
| Đặt code | (a) module mới cộng tham số tùy chọn ở `p3.tune_block`; (b) sửa `p4_eval`; (c) chép `tune_block` | (a) | (b) làm run E1 khó tái lập; (c) trùng code. |
| X6, hiệu chỉnh theo nhóm task | làm; không làm | không làm | Đây là biến thể phương pháp, không phải phép chẩn đoán. SWE-agent chỉ có 15–23 task hiệu chỉnh mỗi fold, nên chia nhỏ hơn sẽ làm tăng số ô h = +∞. |

## 5. Giả định và ẩn số

| ID | Giả định hoặc ẩn số | Nếu sai | Cách giải quyết |
|---|---|---|---|
| U1 | Thêm `pops` và `obj` vào `tune_block` không đổi kết quả của các lời gọi cũ. | Run tune cũ không tái lập được. | Test so kết quả của lời gọi mặc định với lời gọi truyền đúng giá trị mặc định; suite cũ phải pass. |
| U2 | Thời gian chạy T1 + T2 dưới 30 phút. Ước từ `p4-ablate-tune` (31 phút cho 6 biến thể) và `p4-ablate-final` (4 phút); M1-out train trên nhiều hơn khoảng 28% số step, vì thêm F⁰ (26.339 step so với 92.886 step của S ∪ F⁺). | Chậm hơn. | Không phải điểm dừng; chỉ ghi lại. |
| U3 | Mục tiêu tune của M1-out không bằng nhau ở mọi cấu hình. | Luôn chọn cấu hình 0 theo D1. | Ghi số cấu hình có mục tiêu hòa. |
| U4 | Tầng cao của X1 có đủ run S. Thực tế: 134 run gộp, 16 ở SWE-agent, 5 ở mini-SWE-agent. | CI rộng; một số ô theo scaffold không xác định. | Báo số run; quy tắc "không xác định" như amendment 2 E1. |
| U5 | Trong nhóm (scaffold, task), model vẫn thay đổi. X2 chỉ có 493 cặp, và SWE-agent không có nhóm nào. | Diễn giải quá mức. | Ghi trong cách đọc F3.8 và ở chương 09. |
| U6 | "Chưa thấy" của amendment là trung thực. X1 gần với độ nhạy 9 (vị trí báo động trên run S), nhưng chưa ai xem độ nhạy 9 theo tầng độ dài. | Bị coi là chọn phân tích sau khi thấy số. | Amendment nêu rõ những gì đã thấy gần nhất. |
| U7 | Tóm tắt đang có 298/300 từ. | Không còn chỗ cho kết quả mới. | Cắt chỗ khác; nếu cần quyết định về câu chữ thì hỏi user ở checkpoint. |

Các ẩn số đã giải quyết trước khi thiết kế, bằng mô tả dữ liệu ghi ở amendment 3:
- số nhóm của X2;
- số run S theo tầng của X1;
- số run đủ điều kiện của X3;
- `predictions.parquet` có đủ `stats`, `margins` và `channels`, nên không phải train lại M1.

## 6. Chi phí ước lượng và điểm dừng

**Chi phí:**
- CPU: T1 + T2 dưới khoảng 30 phút (U2); E3 khoảng 10 phút (E1 mất 5 phút cho nhiều phần hơn).
- Viết:
  - báo cáo;
  - mục 7.8 mới;
  - sửa khoảng 9 mục khác;
  - bảng phụ lục;
  - một lượt review độc lập.

**Điểm dừng:**
- **D1.** Tự kiểm hồi quy hoặc tự kiểm ngưỡng lệch: dừng, debug bằng `superpowers:systematic-debugging`.
- **D2.** Điểm dừng (i) của M1-out kích hoạt ở seed 0: xử lý như amendment 2 E2.4, tức tìm lỗi code; không thấy lỗi thì báo user và chạy tiếp.
- **D3.** ⏸ Sau báo cáo, trước khi sửa bản thảo.
- **D4.** ⏸ Sau khi sửa bản thảo.
- Kết quả bất lợi cho M1 **không** phải điểm dừng.

## 7. Pre-mortem

**Khả năng thất bại cao nhất:** một định nghĩa còn mơ hồ chỉ lộ ra lúc cài đặt, và khi đó dễ chọn cách hiểu sau khi đã thấy số. Cách phòng:
- amendment ghi công thức đầy đủ;
- code được test trên dữ liệu đồ chơi có đáp số tính tay trước E3;
- mọi lựa chọn cài đặt còn lại được chốt trong plan và ghi vào ledger trước E3;
- sau E3 chỉ còn đường amendment 4.

**Khả năng thứ hai:** sửa nhiều chương cùng lúc làm lệch số và lệch giọng văn giữa các chương. Cách phòng: `check_numbers`, review độc lập với context sạch, và sửa theo danh sách mục cố định ở DoD 6.

**Khả năng thứ ba:** kết quả cho thấy tín hiệu của M1 chủ yếu đến từ độ dài run, buộc phải viết lại phần định vị đóng góp (chương 01, 10, tóm tắt). Đây không phải thất bại của plan. Cách viết lại sẽ do user quyết ở ⏸ D3.

## 8. Test (`tests/test_amend3.py`, TDD)

1. `outcome_runs`: y đúng theo `pop`; `tau` bằng None; run gốc không đổi.
2. `objective_out`:
   - guard D13;
   - kết quả không đổi khi đổi `tau` hoặc đổi nhãn F⁺ ↔ F⁰;
   - ngưỡng theo scaffold đúng trên dữ liệu đồ chơi;
   - run lỗi xử lý theo F1.5.
3. `tune_block`:
   - lời gọi mặc định cho kết quả bằng lời gọi truyền đúng giá trị mặc định (U1);
   - khi `pops` gồm F0: tập validation chứa run F⁰, và mục tiêu đổi khi báo động trên một run F⁰ đổi.
4. X1:
   - gán tầng đúng tại biên q1 và q2;
   - Δ_tầng khớp đáp số tính tay;
   - lần rút với trọng số đơn vị cho lại ước lượng điểm;
   - (a) và (b) dùng chung một trọng số task.
5. X2:
   - hòa tính ½; M = ±∞ của run lỗi;
   - A_trong, A_ngoài, A_gộp khớp tính tay, kể cả đẳng thức A_gộp = w·A_trong + (1 − w)·A_ngoài;
   - A_ngắn chỉ gồm cặp có T_F⁺ < T_S;
   - trọng số bootstrap là w_t cho cặp cùng task và w_t(i)·w_t(j) cho cặp khác task;
   - Mann–Whitney nhanh khớp cách đếm cặp trực tiếp.
6. X3:
   - τ̃ đúng công thức, kể cả biên max(6, ·);
   - chỉ số cửa sổ của H_thật và H_giả đúng;
   - điều kiện giữ run đúng;
   - D là hiệu ghép cặp trên cùng run.
7. X4:
   - tập run cố định không đổi theo d;
   - d = 0 trùng `outcomes` hiện có.
8. Hồi quy trên dữ liệu thật, theo kiểu `test_p4_real.py` và bỏ qua khi thiếu dữ liệu: các hàng ở DoD 4 khớp E1.

## 9. Ảnh hưởng tới bản thảo và tới plan arXiv

**Plan arXiv** `plans/2026-10-23-arxiv-v1.md`:
- Tạm dừng sau Task 17 bước 2.
- Bước 3 (user tự tra citation) có thể làm song song, vì không phụ thuộc phần bổ sung.
- Task 18–21 chờ plan này xong.
- User phải duyệt lại các chương có sửa (phần duyệt của Task 16).
- Global Constraint "không amendment 3, không run mới" được #24 thay trong phạm vi plan này.

**Các mục bản thảo dự kiến đổi:**
- 7.8 (mới): X1–X5, gắn nhãn khám phá;
- 8.2 và 8.3: thay các câu "chưa" bằng số;
- 9.2: bỏ các giới hạn đã được trả lời, thêm giới hạn của chính X1–X5 (U5; F6.3 gộp nhãn train với mục tiêu tune);
- 6.6: định nghĩa ngắn của X1–X5;
- 6.9 và 9.5: thêm dòng amendment 3;
- 1.4, chương 10 và tóm tắt: một đến hai câu;
- phụ lục: bảng đầy đủ.

**Nguồn số liệu:**
- Thêm run eval vào §5.2 của design arXiv và vào `TABLES` của `check_numbers.py`.
- Claim mới được ghim trong `claims.md`.

## 10. Kết quả review 3 vòng (CLAUDE.md §6)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục | Kết quả | Bằng chứng |
|---|---|---|
| Số liệu | Đúng sau 1 lần sửa: phần F⁰ thêm khoảng 28% số step, không phải 20% (U2). | Mọi số mô tả trong amendment 3 tính lại từ `runs.parquet` (`include`), do Claude tính rồi reviewer vòng 3 tính lại độc lập: tầng, trung vị T, nhóm, cặp, ρ, số run đủ điều kiện. q1 = 24, q2 = 49 và hiệu 1,024 [0,909; 1,144] khớp `results/p4-eval/20261022-201757_seed0/table.csv` (hàng `sens5b`, `sens6`). Số run S theo (scaffold, fold) khớp lý do của §4. Thời gian chạy lấy từ `started_at` / `finished_at` của `p4-ablate-tune`, `p4-ablate-final` và E1. |
| Trích dẫn | Disentangling chỉ được nhắc như nguồn của câu hỏi; không viết rằng X2 là đại lượng A_within của bài đó. | Citation này đang ở trạng thái "chưa xác minh" trong bước 3 của Task 17. Đẳng thức A_gộp = w·A_trong + (1 − w)·A_ngoài là đẳng thức của trung bình có trọng số, không cần nguồn. |
| Logic và overclaim | Sửa ba cách đọc đã định trước kết luận hoặc overclaim: X1, X2 (so A_trong với B0) và X5. | Amendment 3: F2.5, F3.8, F6.7. |
| Nguồn số liệu | Chưa có số kết quả nào. Mọi số trong thiết kế là mô tả dữ liệu hoặc số đã có của E1. | Như trên. |

### Vòng 2 — Thẩm định thiết kế

- **Có cách đơn giản hơn không?** X1–X4 chỉ tính lại trên dự đoán đã lưu. Chỉ X5 cần train. Code dùng lại `p3`, `p4` và `p4_eval`; `p3.tune_block` chỉ thêm hai tham số tùy chọn.
- **Thiết kế có đủ 6 phần theo §5 không?** Đủ: DoD ở §1, giả định ở §5, phương án ở §4, các bước ở §3, chi phí và điểm dừng ở §6, pre-mortem ở §7.
- **Lỗ hổng phương pháp đã tìm và sửa:**
  - Ở X5, M1 và M1-out được tune theo hai mục tiêu khác nhau. Đã ghi vào F6.7.
  - Mọi phân tích đều sau khi mở fold test. Đã gắn nhãn khám phá, bỏ kiểm định và ghi "đã thấy".
- **Nhất quán với các quyết định:**
  - #24 thay #21 điểm 1 và 3.
  - #17 / E8: PFA theo tầng không đối chiếu với α (F1.4).
  - Amendment 2 E9.2, E9.3: M1 không bị sửa; M1-out là biến thể hậu nghiệm.

### Vòng 3 — Phản biện (subagent độc lập, context sạch, chỉ đọc)

Reviewer kiểm lại mọi số mô tả và không thấy chỗ lệch. Bảy nhóm vấn đề được nêu, xếp theo mức nghiêm trọng, cùng cách xử lý:

1. **X2 dùng nhóm (model, task) với p-value.**
   - Vấn đề: chỉ 256 cặp, mọi cặp khác scaffold, độ phân giải p phụ thuộc cỡ tập hiệu chỉnh, và cách đọc overclaim.
   - **Đã sửa:**
     - đổi sang nhóm (scaffold, task) với M thô (493 cặp);
     - thêm A_ngoài, w và A_ngắn;
     - bỏ câu "M1 > B0 nghĩa là dùng thông tin ngoài độ dài".
2. **X5 nghiêng về M1 theo cấu tạo; kiểm định lệch Phần B §6.**
   - **Đã sửa:**
     - ghi rõ độ nghiêng này;
     - chuyển X5 thành chỉ mô tả;
     - đổi các phép đọc chính sang báo sớm, F⁰, X2 và X3.
   - **Chưa đổi, chờ user:** phương án thêm M1-out-τtune (§4).
3. **X1 có kết luận định trước và so hai biến cố khác nhau.**
   - **Đã sửa:**
     - đổi sang Δ_tầng, bootstrap trên danh sách task chung;
     - đối chiếu với B0 ở tầng thấp và tầng giữa;
     - ghi trung vị T theo tầng;
     - ghi rằng PFA theo tầng không đối chiếu với α.
4. **X3 (i) yếu.**
   - **Đã sửa:**
     - đặt (ii) làm phân tích chính, với hiệu ghép cặp D;
     - thêm hồ sơ ℓ theo k − τ;
     - giữ (i) làm phụ, kèm cách đọc giới hạn;
     - ghi rõ hiệu ứng đầu run khi τ = 16.
5. **X4 không đo nhiễu nhãn, và việc kẹp biên làm đổi mẫu.**
   - **Đã sửa:**
     - dùng tập cố định 4 ≤ τ ≤ T − 3 (839 run);
     - đổi cách đọc;
     - định nghĩa Δ theo Phần B §6.
6. **Các chỗ mơ hồ dễ dẫn tới chọn cách hiểu sau khi thấy số.**
   - **Đã sửa:**
     - trọng số bootstrap (F3.7);
     - M của run lỗi (F1.5);
     - AUROC tính theo seed rồi lấy trung bình (F1.3);
     - ρ dùng giá trị chính xác (F4.3);
     - run F⁰ lỗi (F1.5, F6.3);
     - EDD ghép cặp của M1-out chỉ so với M1 (F6.5);
     - điểm dừng (ii) không áp dụng (F6.3).
7. **Danh sách tự kiểm hồi quy lệch nhau, và nguy cơ F⁰ lặng lẽ rời khỏi tập validation khi tune.**
   - **Đã sửa:**
     - thống nhất danh sách ở DoD 4 và §2.3;
     - `pops` truyền vào cả ba lời gọi `pick`;
     - thêm test 3 ở §8.

### Giới hạn còn lại sau review

- X2 chỉ có 493 cặp, SWE-agent không có nhóm nào, và model thay đổi trong nhóm.
- X5 không tách được tác động của nhãn τ khỏi tác động của mục tiêu tune, trừ khi user chọn thêm M1-out-τtune.
- X3 (ii) không phân biệt được "nhảy tại τ" với "xu hướng tăng tốc gần τ". Hồ sơ (iii) chỉ giúp nhìn thấy, không kết luận.
- Mọi phân tích đều sau khi mở fold test, nên chỉ có tính khám phá.
