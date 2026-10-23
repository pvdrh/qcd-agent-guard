# arXiv v1 — Plan chương 04: Bài toán

- **Ngày lập:** 2026-10-23. **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-23. User viết "duyệt chương 5"; hiểu là checkpoint của Task 5, tức plan này. Hình 1 dùng bộ màu đề xuất ở mục 2, điểm 4.
- **Plan tổng:** `plans/2026-10-23-arxiv-v1.md`, Task 5. **Outline:** `manuscript/outline.md`, mục 04 (duyệt 2026-10-23).
- **Tệp sẽ tạo:**
  - `manuscript/vi/04-bai-toan.md`;
  - Hình 1: `manuscript/figures/hinh-ket-cuc.html` (nguồn của skill vẽ) và `manuscript/figures/hinh-ket-cuc.svg` (bản xuất).
- **Chương trước:** không có. Đây là chương viết đầu tiên.

## 1. Mục tiêu và tiêu chí xong

**Mục tiêu:**
- Định nghĩa run, quần thể, τ, báo động và các metric, làm ký hiệu chung cho mọi chương sau.
- Mỗi định nghĩa trùng nghĩa với câu chữ của pre-registration.
- Chương không có số kết quả.

**Ý chính theo mục** (mỗi ý kèm nguồn):

*Mở chương (2 câu).*
- Chương định nghĩa đơn vị dữ liệu, điểm thay đổi, quy tắc báo động và metric.
- Các định nghĩa lấy theo Phần A, Phần B và các amendment; mốc commit của các tài liệu này nêu ở 6.9.

*4.1 Run, step và tính online*
- Run là một lần một agent (scaffold cộng model) giải một task, ứng với một dòng manifest của split `full` của CodeTraceBench [@li2026codetracer]. Đơn vị là một trajectory duy nhất: các dòng có file trajectory giống hệt nhau tính là một run. Nguồn: Phần A §1; amendment 1 của Phần A, D2.
- Mỗi run thuộc một trong 4 scaffold (mini-SWE-agent, SWE-agent, Terminus2, OpenHands) và một trong hai nhóm task, SWE và TB. Nguồn: Phần A §1, §2.
- Step là một hành động của agent cùng observation mà môi trường trả về, đánh số 1..T theo thứ tự trong trajectory; T là số step của run. Quy tắc tách step của từng scaffold không đặt ở chương này. Nguồn: Phần A §2; amendment 1 của Phần A, D3.
- Run **aligned** khi số step tái dựng từ artifact bằng `step_count` của manifest. Chỉ run aligned được dùng, vì chỉ số step trong nhãn đánh trên chuỗi step này. Nguồn: Phần A §2.
- **Online:**
  - thống kê tại step k chỉ dùng step 1..k, và được cập nhật khi step k đã có observation;
  - detector không dùng các trường nhãn, kết quả của manifest, cũng không dùng các file kết quả trong artifact.
  - Nguồn: Phần A §8; design P2 §2.1.
- Đánh giá phát lại các run đã ghi. "Online" nói về thông tin detector được dùng; detector không chạy cùng agent lúc thu thập dữ liệu, và bài không mô phỏng việc dừng run sau báo động. Nguồn: Phần B §5 (chỉ xét báo động đầu tiên); cách đánh giá ở 6.

*4.2 Điểm thay đổi τ và quần thể*
- CodeTraceBench chia mỗi trajectory thành các stage có thứ tự và gán nhãn bước, gồm nhãn `incorrect` và `unuseful` [@li2026codetracer]. Nguồn: ghi chú CodeTracer, tr. 6 ("segmented into ordered stages") và tr. 11 ("labels such as 'incorrect,' 'unuseful,' and 'error critical'").
- τ = min(`incorrect_step_ids`) trên mọi stage, tức là bước đầu tiên bị gán `incorrect`; nhãn `unuseful` không tính. Nguồn: Phần A §3.
- τ là định nghĩa vận hành của bài, không phải "error-critical step" của CodeTracer. Phần A §3 yêu cầu bản thảo nêu rõ điểm này.
  - Bài CodeTracer gọi error-critical step là "the earliest decision that triggers the downstream cascade" (tr. 14).
  - Manifest không có trường error-critical.
  - Bài không nói error-critical step trùng với bước `incorrect` đầu tiên.
  - Cách nhãn được tạo và giới hạn của nhãn: trỏ sang 2.3 và 9.2.
  - Nguồn: Phần A §3; ghi chú CodeTracer, tr. 14 và mục "Bước lỗi đầu tiên".
- **Quần thể:**
  - S: `solved` = True.
  - F⁺: `solved` = False và có ít nhất một bước `incorrect`.
  - F⁰: `solved` = False và không có bước `incorrect` nào.
  - Run có `solved` không rõ không thuộc quần thể nào và bị loại.
  - Nguồn: Phần A §4; amendment 1 của Phần A, D1.
- G là tập mọi bước `incorrect` của run. Run S cũng có thể có bước `incorrect`; S0 là các run S có G rỗng. Nguồn: Phần A §4; Phần B §5.
- F⁰ không có τ, nên không vào tỷ lệ phát hiện và độ trễ; với F⁰ chỉ báo tỷ lệ run có báo động. Nguồn: Phần A §4; Phần B §5.
- **Bộ lọc:**
  - run có ít nhất 5 step, aligned, và τ ≤ `step_count` khi run có τ;
  - run có τ = 1 vẫn giữ, và được báo riêng;
  - trong một nhóm run trùng, nếu mọi run cùng τ và cùng quần thể thì giữ một run; ngược lại loại cả nhóm.
  - Số run sau lọc nêu ở 6.1.
  - Nguồn: Phần A §5; amendment 1 của Phần A, D2.

*4.3 Thống kê, báo động và PFA*
- Mọi detector, kể cả đề xuất và baseline, quy về một thống kê theo step s_1, …, s_T tính online. Nguồn: design P2 §3.
- **Báo động:**
  - Mỗi run nhận một số U ~ Uniform(0, 1), sinh từ seed và run, để phá thế hòa.
  - Báo động đầu tiên là a = min{k : (s_k, U) > (h, u_h)}, so theo thứ tự từ điển. Không có k nào thỏa thì run không có báo động.
  - Ngoại lệ: B1′, một tham chiếu không kiểm soát α (6.3).
  - Nguồn: Phần B §3; `qcd/detect.py`, hàm `first_alarm`.
- (h, u_h) là ngưỡng riêng của từng scaffold và từng α ∈ {0,05; 0,1}, đặt trên run S của tập hiệu chỉnh (5.4). h = +∞ nghĩa là scaffold đó không có báo động. Nguồn: Phần B §3, §9.
- **Run lỗi** (detector gặp ngoại lệ dự kiến): trên S tính là có báo động; trên F⁺ tính là bỏ lỡ; trên F⁰ không tính. Nguồn: Phần B §9; amendment 1 của Phần B, E2.
- **PFA theo run:** tỷ lệ run S có báo động. Đây là metric #8 đã chốt. Nguồn: Phần B §5.
- **PFA theo trọng số task:** trung bình, qua các task có run S, của tỷ lệ run S có báo động trong task đó. Viết kèm công thức. Nguồn: Phần B §5.
- **Đại lượng được đảm bảo:**
  - PFA theo trọng số task ≤ α, theo nghĩa biên: lấy ngẫu nhiên một task chưa dùng khi huấn luyện hay hiệu chỉnh, rồi lấy ngẫu nhiên một run S của task đó; xác suất run này có báo động, tính cả trên phép rút tập hiệu chỉnh, không vượt α.
  - Đảm bảo đặt cho từng scaffold. Ở phạm vi gộp, SWE/TB và `verified`, PFA chỉ có ý nghĩa mô tả.
  - Điều kiện của đảm bảo nêu ở 5.4.
  - Nguồn: design P2 §3; Phần B §5; amendment 2 E8.1.
- PFA theo run được báo cạnh đó nhưng không có đảm bảo; trong PFA theo run, task có nhiều run S chiếm tỷ trọng lớn hơn. PFA trên S0 là metric phụ. Nguồn: Phần B §5; câu về tỷ trọng suy trực tiếp từ hai định nghĩa.

*4.4 Kết cục trên run F⁺, độ trễ và định vị*
- **Ba kết cục, tổng bằng 1** (Hình 1):
  - phát hiện: a ≥ τ;
  - báo sớm: a < τ;
  - bỏ lỡ: không có báo động.
  - Nguồn: Phần B §5; `qcd/detect.py`, hàm `outcome`.
- Báo sớm không tính vào PFA, vì PFA chỉ đo trên run S. Tỷ lệ báo sớm được báo như một kết cục riêng. Nguồn: Phần B §5.
- **Phát hiện-trong-d:** tỷ lệ run F⁺ có τ ≤ a ≤ τ + d, với d ∈ {0, 1, 3, 5, 10}. Mẫu số là mọi run F⁺. Nguồn: Phần B §5.
- **Độ trễ:**
  - Độ trễ là a − τ, tính trên run phát hiện; báo trung vị, trung bình và IQR.
  - Phần B gọi đại lượng này là EDD. Đây là phân bố thực nghiệm của độ trễ trên run phát hiện, không phải độ trễ kỳ vọng theo các tiêu chí cổ điển (trỏ sang 2.1).
  - EDD ghép cặp: so với từng baseline, trung vị của hiệu độ trễ trên các run cả hai cùng phát hiện.
  - Nguồn: Phần B §5; amendment 2 E3.3.
- **Vị trí báo động:**
  - tỷ lệ run phát hiện có a = T, mẫu số là số run phát hiện;
  - số step còn lại T − a, trên run phát hiện.
  - Nguồn: Phần B §5; amendment 2 E3.1, E3.2.
- **Định vị:**
  - chỉ có ở detector dạng CUSUM (M1, M2, B2, B3), vì chỉ các detector này có ước lượng τ̂ (5.5);
  - trên run phát hiện: tỷ lệ τ̂ ∈ G, và tỷ lệ |τ̂ − τ| ≤ 0, 1, 3;
  - F1 theo README của CodeTraceBench đặt ở phụ lục.
  - Nguồn: Phần B §5; design P2 §3; amendment 2 E3.4, E3.5.

*4.5 Ràng buộc và tiêu chí so sánh*
- Ràng buộc: ở từng scaffold và từng α, PFA theo trọng số task ≤ α (4.3). Nguồn: design P2 §3.
- **Tiêu chí so sánh chính:**
  - tỷ lệ phát hiện gộp mọi scaffold ở α = 0,1 (endpoint chính); các so sánh ở α = 0,05 là họ kiểm định phụ;
  - tỷ lệ phát hiện cũng là mục tiêu tune (6.3).
  - Nguồn: Phần B §4, §6.
- **Endpoint không phạt độ trễ:** mọi báo động từ τ tới T đều tính là phát hiện. Độ trễ chỉ được báo ở dạng mô tả (4.4). Hệ quả bàn ở 9.2. Nguồn: báo cáo P4 §9.
- Các phương pháp được so ở cùng α danh nghĩa, trong khi PFA thực đạt có thể khác nhau. Phân tích ở PFA khớp nhau (BC6) được mô tả ở 6 và 7.4. Nguồn: amendment 2 E10.
- **Khác bài toán QCD cổ điển** (2.1):
  - run hữu hạn;
  - ràng buộc đặt trên xác suất có báo động trong một run S, không trên ARL₀;
  - τ định nghĩa bằng nhãn, và bài không giả định phân phối của step trước và sau τ là đã biết.
  - Nguồn: suy từ các định nghĩa trên. Phần mô tả bài toán cổ điển kèm trích dẫn thuộc chương 02.
- Chuyển sang 05: cần một thống kê s_k và một ngưỡng thỏa ràng buộc trên.

**Ranh giới với chương khác:**
- Cách tính τ̂, cách đặt ngưỡng conformal và điều kiện của đảm bảo thuộc 05.
- Quy tắc tách step theo scaffold thuộc 05 hoặc phụ lục, do plan chương 05 chốt.
- Số run, CI, cách gộp seed và phạm vi báo cáo thuộc 06.
- Bàn về hệ quả của định nghĩa thuộc 08 và 09.

**Độ dài:**
- Đích 900 từ (`wc -w`), ước lượng 950–1.080 từ, tức trong mức +20%.
- Vượt 1.080 từ thì cắt câu. Hai câu có thể chuyển sang 6.1 và 6.6 nếu cần: quy tắc nhóm run trùng và quy tắc run lỗi.

**Bảng, hình:**
- Hình 1 (thân bài, mục 4.4) là sơ đồ khái niệm gồm 4 dòng thời gian:
  - một run S có báo động giả;
  - ba run F⁺: báo sớm; phát hiện với độ trễ a − τ; bỏ lỡ.
- Hình không chứa số liệu; chú thích ghi "sơ đồ minh họa".
- Vẽ bằng skill `diagram-design`, nhãn tiếng Việt. Nguồn HTML và SVG lưu ở `manuscript/figures/`.
- Không có bảng.

**Claim:**
- Không có, vì chương không có số kết quả.
- Số trong định nghĩa (5 step, d ∈ {0, 1, 3, 5, 10}, α) đi qua danh sách kiểm tay. Review vòng 1 ghi nguồn của từng số.

**Trích dẫn:**
- Một khóa: `li2026codetracer` (bài CodeTracer, arXiv 2604.11641). Bài viết dùng ba điều:
  - stage và nhãn (tr. 6, 11);
  - định nghĩa error-critical step (tr. 14);
  - bài không đồng nhất error-critical step với bước `incorrect` đầu tiên (ghi chú, mục "Bước lỗi đầu tiên").
- Thêm khóa vào `refs.bib`, và một dòng "chưa xác minh" vào `citations.md`.
- Danh sách tác giả theo trang abstract arXiv và khối citation của card (16 người). PDF v3 ghi 17 người (thêm Zizheng Zhan); `citations.md` ghi chênh lệch này.

**Glossary** (sửa ở C5, trước khi viết):
- **Thêm:**
  - run, task, scaffold, step, aligned;
  - quần thể S, S0, F⁺, F⁰;
  - bỏ lỡ (missed detection), phát hiện-trong-d (detection within d);
  - PFA theo run (per-run PFA), PFA theo trọng số task (task-weighted PFA);
  - đảm bảo biên (marginal guarantee), phá thế hòa ngẫu nhiên (randomized tie-breaking);
  - định vị (localization), endpoint chính (primary endpoint).
- **Sửa:**
  - PFA: bỏ "Đề xuất dùng theo từng session". Thay bằng "Trong bài: PFA theo run và PFA theo trọng số task, đo trên run S (Phần B §5)".
  - τ̂: bỏ "Detector khác: chính bước báo động". Thay bằng "Chỉ có ở detector dạng CUSUM (M1, M2, B2, B3); detector khác không có τ̂ (Phần B §5; design P2 §3)". Lý do: mục cũ lệch tài liệu đã đăng ký (mục 2, điểm 2).
  - EDD: thêm "Trong bài: phân bố thực nghiệm của a − τ trên run phát hiện (Phần B §5)".
  - Calibration bank: "Tập session 'khỏe'" thành "Run S của một scaffold trong fold hiệu chỉnh, mỗi task 1 run (Phần B §3)".
  - Session: thêm "Với dữ liệu CodeTraceBench, bài dùng 'run'".

**Ký hiệu chương này cung cấp cho các chương sau:**
- run, task, scaffold, step, T, k;
- τ, G, S, S0, F⁺, F⁰;
- s_k, U, (h, u_h), a, α;
- PFA theo run, PFA theo trọng số task;
- phát hiện, báo sớm, bỏ lỡ, phát hiện-trong-d;
- độ trễ a − τ (EDD), τ̂, định vị.

**Xong khi** chu trình C5–C9 đạt:
- `check_numbers.py` báo lỗi: 0;
- review vòng 1 có:
  - nguồn cho mọi số kiểm tay;
  - với mỗi định nghĩa: câu gốc ở Phần A hoặc Phần B, và hàm trong code nếu định nghĩa có code tương ứng;
- `python -m pytest -q tests/` pass, và test tích hợp `test_manuscript_passes_number_and_cite_checks` có chạy;
- đã commit.

## 2. Giả định và ẩn số

1. **Phần A §5 và code lệch câu chữ, không lệch số liệu:**
   - Phần A §5 ghi "τ ≤ `step_count`; run vi phạm bị loại khỏi F⁺". Hàm `include` trong `qcd/labels.py` loại mọi run vi phạm, kể cả run S có bước `incorrect`.
   - Đếm trên `runs.parquet` của bản build P1: 0 run có τ > `step_count` trong các run đạt các điều kiện lọc khác. Vì vậy hai cách đọc cho cùng một tập run.
   - Chương viết bộ lọc áp cho mọi run, khớp code và khớp danh sách bộ lọc của Phần A.
   - Phần A §5 còn yêu cầu báo số run vi phạm, nhưng chưa run nào trong `results/` ghi số này. Plan chương 06 quyết cách nêu. Claude không đưa số 0 vào bài khi chưa có nguồn ghi lại (CLAUDE.md §4).
2. **Glossary lệch tài liệu đã đăng ký về τ̂:**
   - Glossary ghi "Detector khác: chính bước báo động".
   - Design P2 §3 ghi detector khác không có τ̂. Phần B §5 và amendment 2 E3.4 chỉ tính định vị cho M1, M2, B2, B3; amendment 2 E2.3 ghi A4 không có τ̂.
   - Glossary không phải tài liệu đăng ký, nên sửa glossary theo tài liệu đăng ký (mục 1).
3. **Nguồn gốc nhãn:**
   - Card ghi "human-verified step-level annotations"; bài ghi "All annotations are performed by the authors of this paper" (tr. 3).
   - Chương 04 không mô tả ai gán nhãn. Mục 2.3 mô tả, theo đúng câu chữ của từng nguồn.
4. **Phong cách hình (cần user chọn):**
   - Lần đầu dùng, skill `diagram-design` hỏi bộ màu và font.
   - Bộ mặc định của skill dùng màu cam, nền xám nhạt và web font. Bộ này không hợp với hình in trong bài báo.
   - Đề xuất bộ màu học thuật, in đen trắng vẫn đọc được:
     - nền trắng `#ffffff`, chữ đen `#000000`;
     - xám `#555555` cho phần phụ;
     - một màu nhấn đỏ sẫm `#b2182b` cho báo động;
     - font Arial, có đủ dấu tiếng Việt.
   - Lưu bộ này thành profile `paper-qcd` để Hình 2–3 dùng lại.
   - Tác động ngoài repo:
     - skill ghi bộ màu vào style guide của chính skill;
     - profile lưu ở `~/.diagram-design/profiles/`;
     - repo thêm tệp `.diagram-design` một dòng (`profile: paper-qcd`).
5. **Độ dài là ước lượng.** `wc -w` đếm từng âm tiết tiếng Việt, và mỗi token của công thức cũng được tính.
6. **Bảng quy tắc tách step theo scaffold** không đặt ở chương 04. Plan chương 05 chốt đặt ở 5.2 hay ở phụ lục.
7. **Ký hiệu d:**
   - Phần B dùng d cho cả cửa sổ của phát hiện-trong-d lẫn độ trễ (d = a − τ).
   - Chương dùng d chỉ cho cửa sổ, còn độ trễ viết a − τ.
   - Nghĩa không đổi.
8. **Tác giả bài CodeTracer:** chọn 16 người theo trang arXiv và card. User tra ở Task 17. Nếu sai, chi phí là một tên tác giả.

## 3. Phương án trình bày đã cân nhắc

| Phương án | Ưu | Nhược | Chọn |
|---|---|---|---|
| A. Văn xuôi, công thức Unicode, Hình 1 khái niệm | Gọn; kết cục trực quan; dùng lại ở 06–09 | Tốn một lượt dựng phong cách hình | **Chọn** |
| B. Như A, thêm bảng ký hiệu | Tra nhanh | Trùng văn xuôi, thêm khoảng 100 từ | Không; bản Anh xét lại nếu tạp chí cần |
| C. Không hình, dùng bảng ba kết cục | Rẻ | Kết cục là khái niệm dùng ở nhiều chương; hình rõ hơn bảng | Không |

- **Công thức:**
  - Viết Unicode như pre-registration, để đối chiếu câu chữ trực tiếp, và để script kiểm số đọc được.
  - LaTeX dạng `$…$` dễ chuyển sang bản Anh hơn, nhưng làm khó việc đối chiếu.
  - Bản Anh chuyển công thức sang LaTeX ở Task 19.
- **Chi phí dựng phong cách hình** không mất: Hình 2 ở chương 05 cũng dùng skill này.

## 4. Các bước

- **C4:** không có code.
  - Hình 1 không có số liệu, nên không cần script hay test.
  - Theo quy ước của outline, chỉ bảng và hình kết quả mới sinh bằng script.
- **C5:**
  1. Sửa glossary như mục 1.
  2. Thêm `li2026codetracer` vào `refs.bib` và `citations.md`.
  3. Vẽ Hình 1:
     - gọi skill `diagram-design` với phong cách user chọn (mục 2, điểm 4);
     - xuất SVG;
     - lưu nguồn và SVG ở `manuscript/figures/`.
  4. Viết `manuscript/vi/04-bai-toan.md` theo mục 1, mỗi câu một dòng. Hình nhúng bằng `![…](../figures/hinh-ket-cuc.svg)`.
- **C6–C9:** theo plan tổng.
  - Lệnh kiểm: `python -I -X utf8 manuscript/scripts/check_numbers.py`.
  - Lệnh test: `python -m pytest -q tests/`.
  - Grep từ khẳng định trên `manuscript/vi/04-*.md`.
- **Sau C9:**
  - chạy task-done cho Task 5 với `python -m pytest -q tests/`;
  - sang Task 6, làm C1–C2 cho chương 05;
  - dừng ở C3 của chương 05, trình kèm tóm tắt chương 04.

## 5. Điểm dừng

- **Lệch có ảnh hưởng số liệu:** định nghĩa lệch giữa Phần A, Phần B, amendment hay code, và chỗ lệch ảnh hưởng số liệu → dừng, báo user (điểm dừng 2 của plan tổng).
  - Hai chỗ lệch tìm ở C1 không ảnh hưởng số (mục 2, điểm 1–2), và được báo ở lượt duyệt plan này.
- **Hình hỏng:** skill không xuất được SVG dùng được → thay Hình 1 bằng bảng ba kết cục, ghi Ruling, báo ở C3 của chương 05.
- **Quá dài:** chương còn hơn 1.300 từ sau khi cắt (lệch hơn 40% so với đích) → báo user trước khi review.

## 6. Pre-mortem

- **Nguy cơ chính: định nghĩa trong bài lệch nhẹ so với cái code đã tính, hoặc câu về đảm bảo PFA rộng hơn thực tế.**
  - Ví dụ: viết "PFA ≤ α" mà không nói là PFA theo trọng số task, theo từng scaffold, theo nghĩa biên.
  - Đã phòng:
    - C1 đã đối chiếu các định nghĩa với code;
    - vòng 1 có bảng: định nghĩa ↔ câu gốc ↔ hàm trong code;
    - câu về đảm bảo bám gần nguyên văn design P2 §3.
- **Nguy cơ thứ hai: chương phình ra vì lặp nội dung của 05 và 06.** Ranh giới đã ghi ở mục 1.

## 7. Review 3 vòng (dạng gọn)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| Các mục nguồn được trỏ tới | Phần A §1–§5, §8; amendment 1 của Phần A, D1–D3; Phần B §3–§6, §9; amendment 1 của Phần B, E2; amendment 2 E2.3, E3, E8, E10; design P2 §2.1, §3; báo cáo P4 §9; ghi chú CodeTracer tr. 3, 6, 11, 14 | Đều có, đã đọc ở C1 |
| Báo động và ngưỡng | `qcd/detect.py`: `first_alarm` (dòng 55–58); `conformal_threshold` (45–47): cặp nhỏ thứ r = ⌈(n+1)(1−α)⌉, (∞, 1) khi r > n | Khớp Phần B §3 |
| Kết cục, τ̂ | `outcome` (61–62); `tau_hat` (65–67): τ̂ = 1 + max{j < a : s_j = 0} | Khớp Phần B §5, design P2 §3 |
| PFA | `qcd/p4_eval.py`, `s_rows` (dòng 192): run lỗi trên S tính là có báo động; `pfa_run` là tỷ lệ gộp, `pfa_task` là trung bình theo task | Khớp Phần B §5, §9 |
| Kết cục trên F⁺ | `f_rows` (dòng 208): phát hiện a ≥ τ, báo sớm a < τ, bỏ lỡ; phát hiện-trong-d với mẫu số mọi F⁺; EDD, T − a, định vị trên run phát hiện; a = T với mẫu số là số run phát hiện | Khớp Phần B §5, amendment 2 E3 |
| τ, quần thể, bộ lọc, trùng lặp | `qcd/labels.py` (`tau`, `population`, `include`); `qcd/build.py` (`dedup`) | Khớp Phần A §3–§5, amendment 1 D1–D2. Riêng bộ lọc τ ≤ `step_count`: lệch câu chữ, 0 run bị ảnh hưởng (mục 2, điểm 1) |
| Glossary | Mục τ̂ so với design P2 §3, Phần B §5 | Lệch; sửa ở C5 (mục 2, điểm 2) |
| Số trong plan | 4 scaffold (Phần A §2); ít nhất 5 step (Phần A §5); d ∈ {0, 1, 3, 5, 10} (Phần B §5); α ∈ {0,05; 0,1} (Phần B §3) | Khớp; không có số kết quả |

### Vòng 2 — Thẩm định

- Đủ năm ý của outline mục 04 (4.1–4.5).
- Thêm một ý ngoài outline: "online" nghĩa là gì khi đánh giá phát lại run đã ghi. Ý này cần để tránh hiểu nhầm rằng detector đã chạy cùng agent.
- Nhất quán với:
  - #21: chương chỉ định nghĩa, không có claim;
  - #11: chương không nhắc nhãn Failure as a Process;
  - #13: hiệu chỉnh trên 1 run S mỗi task.
- Phương án đơn giản hơn là bỏ hình (phương án C). Không chọn, lý do ở mục 3.

### Vòng 3 — Phản biện

1. **Câu hỏi khó nhất:** vì sao báo động trước τ trên run thất bại không tính là báo động giả, và vì sao ràng buộc chỉ đặt trên run S?
   - Chương 04 nêu định nghĩa và hệ quả: báo sớm không bị ràng buộc, và được báo riêng.
   - Pre-registration không ghi lý do của lựa chọn này. Chương không tự thêm lý do.
   - Đề xuất: thêm điểm này vào 9.2 (construct validity), ghi ở plan chương 09.
2. **Đảm bảo biên còn đúng không khi task giữa các fold không exchangeable?** Mục 5.4 nêu điều kiện; mục 9.4 nêu giới hạn, đã có trong outline.
3. **"EDD" ở đây có phải EDD của lý thuyết QCD không?** Chương định nghĩa rõ, và trỏ sang 2.1.
4. **Chỗ nghe xuôi nhưng chưa có bằng chứng:**
   - Câu "bài CodeTracer không nói error-critical step trùng với bước `incorrect` đầu tiên" là khẳng định phủ định.
   - Căn cứ là lượt đọc toàn văn tr. 1–23 (ghi chú CodeTracer).
   - Câu này viết kèm "trong bài", và ghi vào `citations.md` để user tra ở Task 17.
