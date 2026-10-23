# arXiv v1 — Plan chương 05: Phương pháp

- **Ngày lập:** 2026-10-23. **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-23. User viết "duyệt chương 5" sau lượt trình C3 của Task 6; hiểu là duyệt plan này, gồm ba điểm đã nêu khi trình: phụ lục nhận thêm nội dung (mục 1, ranh giới), không nối τ̂ với Moustakides (mục 2, điểm 1), ước lượng độ dài 2.100–2.400 từ (mục 1).
- **Plan tổng:** `plans/2026-10-23-arxiv-v1.md`, Task 6. **Outline:** `manuscript/outline.md`, mục 05 (duyệt 2026-10-23).
- **Tệp sẽ tạo:**
  - `manuscript/vi/05-phuong-phap.md`;
  - Hình 2: `manuscript/figures/hinh-pipeline.html` (nguồn của skill vẽ) và `manuscript/figures/hinh-pipeline.svg` (bản xuất).
- **Tệp sẽ sửa:** glossary, `manuscript/claims.md`, `manuscript/citations.md`, `manuscript/refs.bib`, `manuscript/review-log.md`.
- **Chương trước:** 04 — Bài toán (commit `8441aa3`). Tóm tắt trình cùng plan này.

## 1. Mục tiêu và tiêu chí xong

**Mục tiêu:**
- Mô tả M1 đủ để cài lại: feature, bộ chấm điểm, LLR, CUSUM, ngưỡng conformal, τ̂, suy luận không cần thư viện học máy.
- Mọi công thức khớp code đã chạy, theo các dòng ghi ở brief Task 6.
- Chương chỉ có một nhóm số đo: kết quả parity của run P3. Mọi số khác là hằng số của thủ tục.

**Ý chính theo mục** (mỗi ý kèm nguồn):

*Mở chương (1 câu).*
- M1 gồm năm khâu: feature online → GBDT → LLR → CUSUM → ngưỡng conformal theo scaffold. Commit code ghim nêu ở 6.9.

*5.1 Tổng quan (Hình 2)*
- Tại mỗi step k:
  - tính 49 feature từ step 1..k;
  - GBDT cho margin_k;
  - đổi margin_k thành ℓ_k;
  - cập nhật W_k;
  - so (W_k, U) với (h, u_h) của scaffold.
  - Nguồn: Phần B §1, §3.
- Detector không gọi LLM lúc chạy: feature chỉ dùng regex, đếm và ruff. Offline và online dùng cùng một đường code. Nguồn: design P2 §2.1.
- Hình 2 là sơ đồ pipeline, có thêm nhánh "tập hiệu chỉnh → (h, u_h)".

*5.2 Feature ba kênh*
- **Bảng 1** (thân bài, viết tay), cột "kênh, nhóm, số feature, đo gì":
  - kênh artifact code: nhóm A-edit (19 feature) và A-test (8 feature);
  - kênh process: 18 feature;
  - kênh bám yêu cầu: 4 feature;
  - cộng 49 feature.
  - Nguồn: design P2 §2.3; `qcd/features.py:21–31`.
- **Không có bộ đếm cộng dồn từ đầu run:**
  - đếm lặp chỉ trong cửa sổ tối đa 20 step;
  - khoảng cách bị chặn ở 50;
  - feature "từ đầu run" chỉ là cờ 0/1.
  - Lý do: bộ đếm cộng dồn đóng vai trò đồng hồ, mà run F⁺ dài hơn run S.
  - Chỉ số step k không phải feature; biến thể thêm k chỉ dùng cho độ nhạy (6.4).
  - Nguồn: design P2 §2.3; #8.
- **A-edit:**
  - thao tác sửa lấy từ tham số của tool sửa file và từ lệnh shell (heredoc, `sed -i`, …);
  - ruff 0.15.12 (mã cú pháp, F, S) chạy trên nội dung mới của file `.py` [@ruff];
  - với đoạn code, chỉ đếm các mã "an toàn với đoạn", chọn bằng một probe không dùng nhãn.
  - Nguồn: design P2 §2.2–§2.4.
- **mini-SWE-agent:** 12 feature suy ra từ nội dung sửa được để trống, vì scaffold này không đạt ngưỡng G3 đã đăng ký (6.4). Nguồn: #11; Phần B (ba điểm user chọn); design P2 §1, điểm 7; design P4, P4-D16.
- **A-test, process, bám yêu cầu**, mỗi nhóm một câu:
  - A-test: lần chạy test và dòng tổng kết của 7 framework;
  - process: loại step; lỗi theo exit code hoặc mẫu lỗi; lặp theo khóa action (#14); tỷ lệ chu trình trong 10 step;
  - bám yêu cầu: tỷ lệ token chung giữa action và mô tả task.
  - Giá trị thiếu để NaN.
- **Tách step:** một câu, trỏ sang phụ lục.
  - Câu này giữ điều đã trỏ ở chương 04 ("cách tách step theo scaffold: mục 5.2").
  - Kèm điểm online của Terminus2: màn hình sau một episode chỉ gắn vào lệnh cuối của episode đó.
  - Nguồn: data card §3; #15.
- Định nghĩa đủ 49 feature đặt ở phụ lục (mục 2, điểm 4).

*5.3 Bộ chấm điểm, LLR và CUSUM*
- **Dữ liệu train:** step của run S và F⁺ trong các fold train.
  - Nhãn step: y = 1 khi run thuộc F⁺ và k ≥ τ; còn lại y = 0.
  - F⁰ không dùng.
  - Nguồn: Phần A §4; Phần B §2.
- **Bộ chấm điểm:** LightGBM 4.6.0, objective binary, không đặt trọng số lớp, không early stopping [@ke2017]. Tham số được tune ở 6.3. Nguồn: design P3 D2.
- **LLR:**
  - π là tỷ lệ step có y = 1 trong tập train của đúng lần fit đó;
  - ℓ_k = clip(margin_k − logit π, −c, c), với margin_k = logit p_k.
  - Nguồn: Phần B §3; design P3 D4; `qcd/models.py:48–50` (`llr_stats`).
- **Vì sao gọi là LLR:** suy diễn một dòng từ định lý Bayes. Nếu p_k là xác suất hậu nghiệm đúng, thì logit p_k − logit π = log [f₁(x_k) / f₀(x_k)].
  - Bộ chấm điểm không được hiệu chỉnh xác suất riêng, và các step trong một run không độc lập. Vì vậy ℓ_k chỉ là xấp xỉ.
  - Giới hạn này đưa vào 9.2, ghi ở plan chương 09.
- **Chặn ±c và drift δ:**
  - mô tả đúng tác dụng toán học: ±c giới hạn ảnh hưởng của một step, còn δ được trừ ở mỗi step;
  - c ∈ {3, ∞} và δ ∈ {0; 0,5; 1} được tune (6.3).
- **CUSUM:** W_0 = 0; W_k = max(0, W_{k−1} + ℓ_k − δ); s_k = W_k [@page1954]. Nguồn: Phần B §3; `qcd/detect.py:11–17` (`cusum`).
- Thống kê có NaN được tính là run lỗi (6.6). Nguồn: amendment 1 của Phần B, E2.

*5.4 Ngưỡng split conformal theo scaffold* (cung cấp điều kiện mà 4.3 đã trỏ tới)
- **Tập hiệu chỉnh:** run S của scaffold trong fold hiệu chỉnh, mỗi task rút 1 run theo seed; n là số task. Nguồn: Phần B §3; #13; `qcd/detect.py:31–36` (`one_run_per_task`).
- **Ngưỡng:**
  - điểm số của run i là M_i = max_k s_k; mỗi run có cặp (M_i, U_i);
  - r = ⌈(n+1)(1−α)⌉;
  - (h, u_h) là cặp nhỏ thứ r nếu r ≤ n, ngược lại là (+∞, 1).
  - Nguồn: Phần B §3; `qcd/detect.py:39–47` (`conformal_threshold`).
- **Vì sao PFA bị chặn:**
  - Run có báo động khi và chỉ khi (M, U) > (h, u_h).
  - Theo bổ đề phân vị mẫu, nếu cặp của run mới exchangeable với các cặp hiệu chỉnh thì xác suất báo động không vượt α [@lei2018, eq. (2)].
  - U làm các cặp khác nhau, thay cho giả định phân phối liên tục [@lei2018, Remark 1].
  - Nguồn: design P2 §3.
- **Điều kiện của đảm bảo:**
  - fold chia bằng hash tên task, nên task vào fold hiệu chỉnh hay fold test như một phép chia ngẫu nhiên;
  - mỗi task một run ở tập hiệu chỉnh; phía test lấy ngẫu nhiên một task, rồi một run S của task đó. Vì vậy đại lượng được đảm bảo là PFA theo trọng số task;
  - đảm bảo là biên, lấy trên cả phép rút tập hiệu chỉnh [@lei2018, Remark 3];
  - exchangeability không kiểm định được (9.4).
  - Nguồn: design P2 §3; amendment 2 E8.
- **Khi nào h = +∞:** h = +∞ khi n < 1/α − 1, tức n < 19 ở α = 0,05 và n < 9 ở α = 0,1. Điều này suy trực tiếp từ điều kiện r ≤ n.
- **Phá thế hòa:**
  - Thống kê rời rạc (B0, StuckDetector) không phá thế hòa sẽ dùng ít hơn α, nên so sánh giữa các phương pháp sẽ không cùng mức.
  - Mọi phương pháp dùng cùng thủ tục và cùng tập hiệu chỉnh, trừ B1′.
  - Nguồn: design P2 §3; Phần B §3.

*5.5 Ước lượng điểm thay đổi τ̂*
- τ̂ = 1 + max{j < a : s_j = 0}, với s_0 = 0, tức step đầu của đoạn W dương cuối cùng trước báo động. Nguồn: design P2 §3; `qcd/detect.py:65–67` (`tau_hat`).
- τ̂ chỉ có ở M1, M2, B2, B3. Với B3, τ̂ tính trên CUSUM của kênh đạt max tại a; hòa thì lấy kênh có chỉ số nhỏ nhất. Nguồn: amendment 2 E3.4.
- Không nối τ̂ với ước lượng hợp lý cực đại của Moustakides (mục 2, điểm 1).

*5.6 Suy luận GBDT bằng Python thuần*
- **Cách chạy:**
  - model được xuất ra JSON (`dump_model`);
  - `qcd/gbdt.py` tính margin bằng tổng giá trị lá, xử lý giá trị thiếu đúng như LightGBM;
  - module chỉ dùng thư viện chuẩn, để có thể chạy trong hook mà không cần cài LightGBM. Plugin thuộc bản sau.
  - Nguồn: design P3 D9; docstring `qcd/gbdt.py`.
- **Parity** (run P3):
  - 25 model (5 seed × 5 outer fold), mỗi model kiểm trên mọi step của 50 run rút từ fold test;
  - chênh lệch margin lớn nhất bằng 0; chênh lệch xác suất lớn nhất dưới 10⁻¹⁵;
  - ngưỡng đặt trước là 10⁻⁶.
  - Nguồn: P3 `table.csv`, section `parity` (25 hàng; `max_d_margin` = 0,0; `max_d_prob` ≤ 1,67·10⁻¹⁶); design P3 D9.
- Độ trễ đo bằng `gbdt.py` (E2); phép kiểm phát lại nêu ở 7.6.

*5.7 Biến thể M2*
- M2 giống M1, chỉ khác bộ chấm điểm: logistic regression L2.
  - Giá trị thiếu thay bằng trung vị, kèm cờ thiếu.
  - Feature được chuẩn hóa; mọi bước biến đổi fit trên tập train.
- M2 chỉ được mô tả, không kiểm định.
- Nguồn: Phần B §1, §6; design P3 D3.

**Ranh giới với chương khác:**
- Không gian tham số, cấu hình được chọn và thủ tục tune: 6.3 và phụ lục.
- Baseline B0–B4: 6.3. Biến thể A1–A4, M1k: 6.4. Độ trễ: 6.8 và 7.6.
- Nền tảng của CUSUM và conformal (điều kiện tối ưu, exchangeability): 2.1, 2.2.
- Phụ lục (Task 15) nhận thêm:
  - định nghĩa đủ 49 feature;
  - bảng quy tắc tách step theo scaffold (data card §3);
  - quy tắc ảnh chụp màn hình Terminus2 (#15);
  - cách tách lệnh shell và probe ruff (design P2 §2.2, §2.4).

**Độ dài:**
- Đích 1.800 từ, theo outline.
- Ước lượng bản đầu: 2.100–2.400 từ. Căn cứ là chương 04:
  - bản đầu dài khoảng 1,8 lần ước lượng của plan;
  - bản cuối dài khoảng 1,3 lần ước lượng đó.
  - Lần này viết gọn ngay từ bản đầu.
- Cắt theo thứ tự đã định:
  1. chi tiết parity chuyển sang 6.8 hoặc phụ lục;
  2. M2 còn 2 câu;
  3. bớt cột "đo gì" của Bảng 1.
- Sau khi cắt mà vẫn hơn 2.520 từ (+40%): báo user trước khi review, như ở chương 04.

**Bảng, hình:**
- **Bảng 1:** thân bài, mục 5.2, viết tay, 4 hàng.
  - Số feature là hằng số của code, không phải kết quả, nên không cần script.
- **Hình 2:** thân bài, mục 5.1, sơ đồ pipeline khoảng 7 nút.
  - Vẽ bằng skill `diagram-design`, profile `paper-qcd` (marker đã có trong repo).
  - Không chứa số liệu.
- Số thứ tự bảng và hình là tạm thời; chốt ở Task 16.

**Claim** (`claims.md`):
- `49 feature`: Phần B.
- `19 feature`, `8 feature`, `18 feature`, `4 feature`: design P2 §2.3.
- `12 feature`: design P4, P4-D16.
- Số parity (25 model, 50 run, 10⁻¹⁵, 10⁻⁶) là giá trị lớn nhất qua 25 hàng, nên không ghim được vào đúng 1 hàng. Các số này đi qua danh sách kiểm tay, và review vòng 1 ghi nguồn của từng số.
- `check_numbers.py`: không sửa. Các số 12, 19, 20, 25, 50 đã có trong nguồn hiện tại (kiểm khi lập plan). Nếu C6 báo số không có trong nguồn, thêm tài liệu thiết kế vào `TEXT` hoặc thêm vào `ALLOW`, kèm lý do.

**Trích dẫn mới** (4 khóa, thông tin thư mục theo `nen-tang.md`, trạng thái "chưa xác minh"):

| Khóa | Bài viết dùng gì |
|---|---|
| `page1954` | Nguồn gốc của thủ tục CUSUM. Không mô tả công thức như thể đã đọc bài gốc |
| `ke2017` | LightGBM là GBDT (tr. 1) |
| `lei2018` | Bổ đề phân vị mẫu, eq. (2), tr. 2; phá thế hòa, Remark 1, tr. 3; đảm bảo biên, Remark 3, tr. 4 |
| `ruff` | Phần mềm, phiên bản 0.15.12 |

**Glossary** (sửa ở C5, trước khi viết):
- **Thêm:** kênh (artifact code, process, bám yêu cầu); A-edit; A-test; khóa action; margin; drift δ; chặn ±c; nhãn step y; parity.
- **Sửa:** mục LLR thành ℓ_k = clip(margin_k − logit π, −c, c), đúng Phần B §3. Mục hiện tại thiếu phần chặn.

**Ký hiệu chương này cung cấp:** x_k, p_k, margin_k, π, ℓ_k, c, δ, W_k, M_i, U_i, n, r, τ̂.

**Xong khi** chu trình C5–C9 đạt:
- `check_numbers.py` báo lỗi: 0;
- review vòng 1 ghi dòng code cho `llr_stats`, `cusum`, `conformal_threshold`, `tau_hat` và `one_run_per_task`;
- `python -m pytest -q tests/` pass, và test tích hợp có chạy;
- đã commit.

## 2. Giả định và ẩn số

1. **Liên hệ τ̂ với Moustakides (1986): đã giải quyết là không nêu.**
   - Trang 9 (tạp chí 1387) ghi: "the largest n ≤ N_P for which S_n ≤ 1 is the maximum likelihood estimate of the change time m".
   - Theo cách đánh chỉ số của chính bài đó (m là quan sát đầu tiên có phân phối F1), câu này lệch một đơn vị so với τ̂ = j + 1.
   - Tính chất hợp lý cực đại cũng cần dữ liệu i.i.d. và mật độ đã biết. Trong khi đó ℓ_k là đại lượng học được, có chặn và có δ.
   - Vì vậy 5.5 chỉ định nghĩa τ̂ theo cách tính, không nêu Moustakides.
2. **ℓ_k chỉ xấp xỉ LLR.**
   - Chương viết câu có điều kiện, kèm một dòng suy diễn từ định lý Bayes.
   - Giới hạn này đưa vào 9.2, ghi ở plan chương 09.
3. **Ngưỡng h = +∞:** số 19 và 9 suy từ điều kiện r ≤ n. Số 19 đã có trong nguồn của script.
4. **Phụ lục nhận thêm nội dung** (ranh giới ở mục 1):
   - Outline đã duyệt chưa ghi các nội dung này ở phụ lục.
   - User duyệt plan này nghĩa là đồng ý mở rộng phạm vi phụ lục. Task 15 ghi lại điều này khi lập plan.
5. **Trỏ từ chương 04 tới 5.2 vẫn đúng:** 5.2 có câu về tách step và trỏ sang phụ lục.
6. **Độ dài là ước lượng** (mục 1). `wc -w` đếm âm tiết và cả ký hiệu trong công thức.
7. **Parity là số đo, không phải hằng số.**
   - Lấy từ run P3 (`code_dirty: false`, commit `0940957`).
   - Câu viết rõ đây là kết quả của run nào.
8. **Phần B §3 ghi p_k, còn code dùng margin.** Với objective binary, margin = logit p_k, nên hai cách viết tương đương. Review vòng 1 kiểm.

## 3. Phương án trình bày đã cân nhắc

| Phương án | Ưu | Nhược | Chọn |
|---|---|---|---|
| A. Thân bài mô tả kênh, có Bảng 1 (4 hàng) và Hình 2; định nghĩa đủ 49 feature và quy tắc tách step ở phụ lục | Gần đích độ dài; đủ để hiểu và đủ để tra | Người đọc phải lật sang phụ lục để xem định nghĩa từng feature | **Chọn** |
| B. Bảng 49 feature ngay ở thân bài | Đủ mọi định nghĩa tại chỗ | Thêm khoảng 700 từ, vượt đích xa | Không |
| C. Không bảng, chỉ văn xuôi | Gọn nhất | Khó tra số feature của từng nhóm, trong khi RQ1 bỏ theo nhóm | Không |

- **Bảng 1 viết tay, không sinh bằng script.** Số feature là hằng số của code, được ghim bằng claim vào design P2.
- **Có Hình 2.** Sơ đồ giúp đọc 5.3–5.4. Bỏ hình thì tiết kiệm công vẽ nhưng mất phần trực quan; profile vẽ đã dựng xong ở chương 04.

## 4. Các bước

- **C4:** không có code. Bảng viết tay, hình không chứa số liệu, `check_numbers.py` không sửa.
- **C5:**
  1. Sửa glossary như mục 1.
  2. Thêm 4 khóa vào `refs.bib` và `citations.md`.
  3. Thêm claim vào `claims.md`.
  4. Vẽ Hình 2:
     - gọi skill `diagram-design`;
     - đọc type reference phù hợp, dạng data flow trái sang phải;
     - xuất SVG; tự xem bản render trước khi nhúng.
  5. Viết `manuscript/vi/05-phuong-phap.md`, mỗi câu một dòng.
- **C6–C9:** theo plan tổng.
  - Lệnh kiểm: `python -I -X utf8 manuscript/scripts/check_numbers.py`.
  - Lệnh test: `python -m pytest -q tests/`.
- **Sau C9:**
  - chạy task-done cho Task 6;
  - sang Task 7, làm C1–C2 cho chương 06;
  - dừng ở C3 của chương 06, trình kèm tóm tắt chương 05.

## 5. Điểm dừng

- **Công thức lệch code ảnh hưởng số:** công thức trong tài liệu lệch code đã chạy (`llr_stats`, `cusum`, `conformal_threshold`, `tau_hat`), và chỗ lệch ảnh hưởng số liệu → dừng, báo user.
- **Hình hỏng:** skill không xuất được SVG dùng được → bỏ Hình 2, ghi Ruling, báo ở C3 của chương 06.
- **Quá dài:** sau khi cắt vẫn hơn 2.520 từ → báo user trước khi review.

## 6. Pre-mortem

- **Nguy cơ chính: mô tả không đủ để cài lại, hoặc công thức lệch code.**
  - Ví dụ:
    - viết ℓ_k = logit p_k − logit π mà quên phần chặn;
    - viết n là số run thay vì số task;
    - viết M_i là thống kê tại báo động thay vì max của cả run.
  - Đã phòng: review vòng 1 đối chiếu từng công thức với dòng code; câu chữ bám Phần B §3.
- **Nguy cơ thứ hai: overclaim về CUSUM hay LLR.**
  - Ví dụ: "CUSUM tối ưu", "ℓ_k là LLR".
  - Đã phòng: câu về LLR có điều kiện; không dùng chữ "tối ưu"; điều kiện tối ưu cổ điển để ở 2.1.
- **Nguy cơ thứ ba: chương phình ra.** Đã phòng bằng ranh giới và thứ tự cắt đã định ở mục 1.

## 7. Review 3 vòng (dạng gọn)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| Các mục nguồn được trỏ tới | Phần A §4; Phần B §1–§3, §6, phụ lục; amendment 1 của Phần B, E2; amendment 2 E3.4, E8; design P2 §1, §2.1–§2.4, §3; design P3 D2–D4, D9; design P4, P4-D1, P4-D16; data card §3; #8, #11, #13, #14, #15; `nen-tang.md` (page1954, ke2017, lei2018, moustakides1986, ruff) | Đều có, đã đọc ở C1 |
| Số feature | `qcd/features.py:21–31` (`FEATURES_P` 9 + 9 = 18, `FEATURES_AEDIT` 19, `FEATURES_ATEST` 8, `FEATURES_R` 4; tổng 49); design P2 §2.3; P4-D1 | Khớp |
| LLR | `qcd/models.py:48–50`: `max(min(m − logit_pi, c), −c)`, rồi `cusum(·, δ)` | Khớp Phần B §3, design P3 D4 |
| CUSUM | `qcd/detect.py:11–17`: W_k = max(0, W_{k−1} + x − δ), NaN báo lỗi | Khớp |
| Ngưỡng | `qcd/detect.py:39–47`: cặp nhỏ thứ ⌈(n+1)(1−α)⌉, làm tròn 9 chữ số; (∞, 1) khi r > n. `one_run_per_task` (31–36): `random.Random(f"{seed}:{task}")` | Khớp Phần B §3 |
| τ̂ | `qcd/detect.py:65–67` | Khớp design P2 §3 |
| Parity | P3 `table.csv` section `parity`: 25 hàng, seed 0–4 × outer 0–4, `max_d_margin` 0,0, `max_d_prob` 1,11·10⁻¹⁶ đến 1,67·10⁻¹⁶, 1.666–2.919 step mỗi model. Run P3 có `code_dirty: false` | Khớp; ghi nguồn khi viết |
| Moustakides | PDF tr. 9 (tạp chí 1387), đã xem ảnh trang | Lệch chỉ số như mục 2, điểm 1 → không nêu |
| Số trong plan | 20, 50, 10 (cửa sổ, chặn; design P2 §2.3); 7 framework test (design P2 §2.3); c ∈ {3, ∞}, δ ∈ {0; 0,5; 1} (Phần B, phụ lục); 19 và 9 (suy từ r ≤ n) | Khớp |

### Vòng 2 — Thẩm định

- **Đủ bảy mục của outline 05 (5.1–5.7).**
  - Thay đổi duy nhất: định nghĩa đủ 49 feature và quy tắc tách step chuyển sang phụ lục; 5.2 giữ phần tóm tắt và câu trỏ.
  - Thay đổi này mở rộng phạm vi phụ lục so với outline, và được trình user ở lượt duyệt này.
- **Nhất quán với các quyết định:**
  - #8: không dùng chỉ số step tuyệt đối;
  - #11: mini-SWE-agent để trống 12 feature;
  - #13: mỗi task 1 run;
  - #14: khóa action;
  - #15: màn hình Terminus2;
  - #21: không claim, không kết luận phương pháp nào thắng.
- **Phương án đơn giản hơn** là phương án C (không bảng). Không chọn, lý do ở mục 3.

### Vòng 3 — Phản biện

1. **Câu hỏi khó nhất:** vì sao gọi ℓ_k là LLR khi bộ chấm điểm không được hiệu chỉnh xác suất và các step không độc lập?
   - Chương nêu một dòng suy diễn kèm điều kiện, và nói rõ ℓ_k chỉ là xấp xỉ.
   - Thêm giới hạn này vào 9.2.
   - PFA không phụ thuộc giả định này, vì ngưỡng conformal chỉ cần exchangeability của điểm số cả run.
2. **Ngưỡng có còn đúng khi model đổi giữa các outer fold?**
   - Mỗi outer fold hiệu chỉnh bằng chính model của fold đó, nên đảm bảo đặt theo từng outer fold và từng scaffold.
   - Kết quả gộp 5 fold là mô tả, đúng amendment 2 E8.
3. **Feature có rò thông tin tương lai không?**
   - Phần A §8 cấm các trường và tệp kết quả.
   - Màn hình Terminus2 chỉ gắn vào lệnh cuối của episode.
   - Không có bộ đếm cộng dồn.
   - Phép phát lại ở E2 cho W_k khớp P3 (7.6).
4. **Chỗ nghe xuôi nhưng chưa có bằng chứng:**
   - câu "không gọi LLM lúc chạy" đúng với code (`qcd/features.py` chỉ dùng thư viện chuẩn và ruff), nhưng cần một câu trỏ tới design P2 §2.1;
   - câu "chạy được trong hook" chỉ là mục đích thiết kế. Plugin chưa được đánh giá trong bản này, nên chương ghi rõ "thuộc bản sau".
