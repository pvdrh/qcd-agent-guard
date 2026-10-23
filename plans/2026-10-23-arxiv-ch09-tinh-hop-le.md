# arXiv v1 — Plan chương 09: Tính hợp lệ

- **Ngày lập:** 2026-10-23. **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-23. User trả lời "duyệt" ở lượt trình C3 của Task 12; lượt trình đã nói trước rằng chỉ "duyệt" thì dùng phương án (a) cho cả V1–V4 (mục 2): V1 chỉ nêu đe dọa; V2 có một câu ở 9.4; V3 và V4 nêu thành đe dọa ở 9.2.
- **Plan tổng:** `plans/2026-10-23-arxiv-v1.md`, Task 12. **Outline:** `manuscript/outline.md`, mục 09 (duyệt 2026-10-23).
- **Tệp sẽ tạo:** `manuscript/vi/09-tinh-hop-le.md`.
- **Tệp sẽ sửa:** glossary, `claims.md`, `citations.md` (thêm chương 09 vào các dòng đã có), `review-log.md`.
- **Chương trước:** 08 — Thảo luận (commit `297a8a2`). Tóm tắt trình cùng plan này.
- **Riêng chương này (brief Task 12):**
  - chia theo internal, construct, external, conclusion validity;
  - có mục riêng cho các thay đổi xảy ra sau khi đã mở fold test (#19);
  - có hai giới hạn của design §3: chưa so trực tiếp với CURA, PrefixGuard, EarlyEval; chưa đo giá trị của nhãn τ so với nhãn kết cục run;
  - có khoảng cách giữa giả định của lý thuyết CUSUM và dữ liệu thật (chương 02).

## 1. Mục tiêu và tiêu chí xong

**Mục tiêu:**
- Nêu đủ các mối đe dọa tới tính hợp lệ, xếp theo bốn loại, không né tránh (CLAUDE.md §2).
- Mỗi mối đe dọa viết theo ba vế: đe dọa là gì; bài đã làm gì để giảm, nếu có; phần còn lại. Nếu biết chiều lệch (có lợi cho M1 hay cho baseline) thì nêu, kèm nguồn.
- Chương không đánh giá đe dọa nào "nhỏ" hay "không đáng kể", và không nói các đe dọa có làm đổi kết luận hay không. Kết luận do user chốt ở chương 10 (CLAUDE.md §4).

**Nguồn:**
- báo cáo P4 §1.3, §1.4, §9; thiết kế P3 §11; thiết kế P4 §11; plan tổng thể §6 (pre-mortem); data card §7;
- #14, #15, #17, #19, #22; design arXiv §3; Bảng 4 ở mục 6.9;
- ghi chú đọc toàn văn: Doomed from the Start (tr. 11), Dubey (tr. 4, 12), Traverse (tr. 7), Executable Prefix Values (tr. 1, 5);
- mục "Việc cho chương khác" của các chương 02–08 trong `review-log.md`.

**Ý chính theo mục:**

| Mục | Mối đe dọa (mỗi dòng một gạch đầu dòng trong chương) | Nguồn |
|---|---|---|
| 9.1 Internal | Tune cùng thủ tục, cùng ngân sách tối đa 30 cấu hình; B0, B1, B4 ít tham số hơn do định nghĩa | Mục 6.3 |
| | Điểm dừng (i) của P3: không kích hoạt ở seed 0; kích hoạt ở ô B1 / mini-SWE-agent / α = 0,1 ở seed 1 và 2. Giới hạn: chỉ bắt lỗi cài đặt thô, CI chỉ phản ánh nửa đo, không phát hiện vi phạm exchangeability, không kiểm được SWE-agent và Terminus2 ở α = 0,05 | #17; thiết kế P3 §11; mục 6.3 |
| | Điểm dừng (ii) so cấu hình tốt nhất của M1 với B0, B1 không tune, nên là phép phủ quyết yếu | Thiết kế P3 §11 |
| | Độ lệch chuẩn theo seed: M1 ở outer 1, 2 và M2, B0, B1, B2, B4 ở mọi outer có cùng model qua 5 seed, nên sd chỉ đến từ hiệu chỉnh | Báo cáo P4 §9 |
| | Sửa code trước khi mở fold test: sau code review P2 (#14, #15), runner B3, code review P4 (Bảng 4, dòng 2, 3, 8); warm-up của B4 dùng nhãn quần thể để chọn trace | Mục 6.9; thiết kế P3, D5 |
| 9.2 Construct | τ là định nghĩa vận hành; nhãn do tác giả CodeTracer gán; κ = 0,73 chỉ trên error-critical step, 15% trajectory; 13/33 nhóm trùng gán khác nhau | Mục 2.3, 4.2, 6.1 |
| | Mốc lỗi khác: t_err của Failure as a Process không nhất thiết là lỗi đầu tiên; định nghĩa lỗi của Traverse có thêm điều kiện "sends the task away from any path that could still solve it", chưa đối chiếu với τ; Executable Prefix Values (V1) | Mục 3.1, 3.4; Traverse tr. 7; #23 |
| | Ghép Failure as a Process: chỉ số step chỉ kiểm khớp ở OpenHands | Mục 8.3; báo cáo P4 §9 |
| | Endpoint không phạt độ trễ; phát hiện-trong-3 chỉ 0,014–0,020 | Mục 4.5, 8.1 |
| | Báo sớm trên run F⁺ không bị ràng buộc bởi α; pre-registration không ghi lý do | Mục 4.4; review chương 04, vòng 3 |
| | Đại lượng được đảm bảo là PFA theo trọng số task; PFA theo run chỉ được báo cáo | Mục 4.3 |
| | F1 theo README có trần thấp (0,406; 0,229) | Mục 7.5 |
| | A4 khác M1 cả ở phần chặn ±c | Mục 6.4; báo cáo P4 §9 |
| | ℓ_k chỉ xấp xỉ LLR (xác suất không hiệu chỉnh riêng, step không độc lập); khoảng cách với điều kiện của Lorden và Moustakides | Mục 2.1, 5.3 |
| | B4 là bản cài lại, lệch số công bố (recall thấp hơn 5,9–22,8 điểm %), bài gốc thiếu công thức và bảng ánh xạ lệnh; B3 chạy không có kênh log-prob và latency | #15; mục 6.3; ghi chú Dubey tr. 4, 12 |
| | Feature đo trên dữ liệu thiếu: không có exit code ở SWE-agent, Terminus2; không có toàn văn file sau khi sửa; 12 feature trống ở mini-SWE-agent; quy tắc màn hình Terminus2 còn bỏ sót một phần lỗi mới | Data card §7; mục 5.2; #15 |
| | Nhiễu do độ dài run và độ khó task: một phần tín hiệu của M1 gắn với độ dài run; bài không đo khả năng phân biệt giữa các run của cùng một task, nên không loại trừ được việc M1 học độ khó task (câu trỏ về 8.2, kèm Disentangling) | Mục 8.2; mục 3.4 |
| | V3: vị trí báo động chịu ảnh hưởng của việc cộng dồn. V4: tỷ lệ phát hiện tăng theo độ dài có thể một phần vì run dài có nhiều step sau τ hơn | Mục 8.2; review chương 08 |
| | Chưa đo giá trị của nhãn τ so với nhãn kết cục run | Design arXiv §3; mục 3.5 |
| 9.3 External | Một dataset, họ SWE-bench và TerminalBench, 4 scaffold; không có harness Claude Code | Mục 2.3, 6.1 |
| | SWE-agent có 15 run F⁺ (15 task); ở RQ3, SWE-agent có 94 run S | Mục 7.1; E1 `rq3a` |
| | Lọc dữ liệu: run dưới 5 step bị loại, nên đảm bảo chỉ phát biểu cho quần thể được giữ; lọc aligned bỏ 197 run mini-SWE-agent trên TB, đa số thất bại; task mang hai tên (1 trường hợp) | Plan tổng thể §6; mục 6.1, 6.2 |
| | RQ3: lưới n bị cắt (Terminus2, SWE-agent chỉ có n = 20); mô hình RQ3 train trên ít dữ liệu hơn | Mục 7.3; báo cáo P4 §9 |
| | Nhãn Failure as a Process chỉ có ở phần TB | Mục 6.6, 8.3 |
| | Độ trễ tính toán: một laptop, phát lại, chỉ M1, chưa gồm adapter và hook; không có số tài nguyên của baseline; RQ4 để bản sau | Mục 6.8, 8.5 |
| | Chưa so trực tiếp với CURA, PrefixGuard, EarlyEval | Design arXiv §3; mục 3.5 |
| 9.4 Conclusion | Kiểm định và CI có điều kiện theo 5 outer fold cố định, mô hình đã train và tập hiệu chỉnh | Mục 6.7; báo cáo P4 §9 |
| | Clopper–Pearson coi các run là độc lập, nên chỉ danh nghĩa | Báo cáo P4 §9 |
| | Đảm bảo biên theo scaffold không kiểm định được với 5 tập hiệu chỉnh cố định; exchangeability không kiểm định được | Mục 5.4; báo cáo P4 §1.4 |
| | Tập hiệu chỉnh nhỏ: coverage có điều kiện phân tán; theo tác giả Doomed from the Start, recall thực đạt dưới mục tiêu khi tập hiệu chỉnh nhỏ; SWE-agent có 15–23 task hiệu chỉnh | Mục 2.2, 7.1; ghi chú Doomed tr. 11 |
| | SWE-agent ở α = 0,05: h = +∞ ở outer 0–2 (15/200 ô mỗi phương pháp), không báo động | Mục 7.1 |
| | 10 ô baseline của #17 có PFA điểm > α trên nửa đo của P3; 9/56 ô có PFA điểm > α trên fold test, cận dưới CI ≤ α. Chiều lệch theo #17: nếu PFA thật cao hơn α thì baseline được lợi | #17; mục 7.1; báo cáo P4 §1.4 |
| | V2: đảm bảo PFA là hệ quả của bổ đề phân vị mẫu, không phải kết quả lý thuyết mới | Plan tổng thể §6; mục 5.4 |
| 9.5 Sai lệch | Trỏ về Bảng 4 (mục 6.9); không có amendment 3; M1 không sửa sau khi thấy fold test | Mục 6.9; amendment 2 E9 |
| | Đoạn riêng cho ba thay đổi sau khi mở fold test: sửa `render_report.py` (lỗi code theo E9.1, không số nào đổi); tiêu chí của mục 7.7 chọn sau khi thấy E1 (phần trình bày); run mô tả `p1-describe-arxiv` (không đọc kết quả của phương pháp nào) | Bảng 4, dòng 9–11; #19; #22 |

- **Chuyển sang 10 (1 câu):** chương 10 phát biểu kết luận trong phạm vi các giới hạn trên.

**Độ dài:**
- Đích 1.200 từ (outline). Ngưỡng dừng 1.680 từ (+40%).
- Có khoảng 35 mối đe dọa, nên mỗi mục chỉ một câu và trỏ sang chương có chi tiết.
- **Thứ tự cắt:**
  1. mục đã đủ ở chương khác chỉ còn câu trỏ (ví dụ F1: mục 7.5);
  2. 9.5 chỉ còn câu trỏ Bảng 4 và đoạn về thay đổi sau khi mở fold test;
  3. gộp các mục về nhãn thành một đoạn.

**Bảng, hình:** không có (phương án A, mục 4).

**Claim:**
- Số nêu lại dùng cùng mẫu claim với chương gốc: 13/33 nhóm, κ = 0,73, 15% trajectory, 0,014–0,020, 197 run, 15 run F⁺ (15 task), n = 20, 5,9–22,8 điểm %, 15–23 task, 15/200 ô, 9/56 ô, 10 ô, 0,406, 0,229.
- Claim mới duy nhất: 94 run S của SWE-agent ở RQ3, ghim vào E1 (`section=rq3a; scope=SWE-agent; metric=pfa_task; alpha=0.1`, cột `n_runs`).
- Không số mới, không phân tích mới (#21).

**Trích dẫn:**
- Thêm "09" vào các dòng đã có: `li2026codetracer`, `zhao2026faap`, `rahman2026traverse`, `shen2026prefixvalues`, `esfandyaridoulabi2026disentangling`, `ruan2026doomed`, `dubey2026`, `cho2026`, `lorden1971`, `moustakides1986`, `kumar2026cura`, `huang2026prefixguard`, `shi2026earlyeval`.
- Không có khóa mới.

**Glossary** (sửa ở C5): threats to validity; internal validity; construct validity; external validity; conclusion validity. Giữ thuật ngữ tiếng Anh, lần đầu kèm giải thích tiếng Việt (quy ước của glossary).

**Xong khi:**
- chu trình C5–C9 đạt;
- mọi chỗ trỏ tới 9.x ở mục 3 có nội dung tương ứng;
- mọi việc mà review-log các chương 02–08 để lại cho chương 09 đã làm, hoặc ghi lý do không làm;
- V1–V4 đúng phương án user chọn;
- `check_numbers.py` báo lỗi: 0; grep C6 giải trình đủ;
- `python -m pytest -q tests/` pass; đã commit.

## 2. Câu cần user chọn (C3)

Chương 09 phần lớn là nêu sự kiện. Bốn chỗ dưới đây có thể đọc thành diễn giải, nên user chọn. **Nếu bạn chỉ trả lời "duyệt", mình dùng (a) ở cả bốn chỗ.**

### V1 — Nhãn lỗi đầu tiên so với bước quyết định (9.2)

**Căn cứ:** chương 03, mục 3.4 (theo tác giả Executable Prefix Values): ở 66% nhãn "lỗi đầu tiên" của các LLM làm giám khảo, xác suất thành công không giảm tại bước được gán; trên 40 trajectory do một người gán, một phần nhãn nằm sau điểm không quay lại.

- **(a)** "Theo Executable Prefix Values, nhãn lỗi đầu tiên, do LLM hay do một người gán, nhiều khi không trùng bước mà xác suất thành công giảm (mục 3.4); bài không đo độ lệch này cho τ."
- **(b)** Như (a), thêm: "Nếu τ lệch khỏi bước đó, độ trễ và tỷ lệ báo sớm tính theo τ cũng lệch theo, theo chiều chưa biết."

### V2 — Đảm bảo PFA không phải kết quả lý thuyết mới (9.4)

**Căn cứ:** plan tổng thể §6 (pre-mortem, mục overclaim) yêu cầu bản thảo nêu rõ điều này; mục 5.4 dẫn bổ đề của Lei et al.

- **(a)** Một câu ở 9.4: "Đảm bảo PFA là hệ quả của bổ đề phân vị mẫu (mục 5.4), không phải kết quả lý thuyết mới của bài."
- **(b)** Không viết ở 09; để câu này ở phần đóng góp của chương 01 (Task 13).

### V3 — Vị trí báo động và việc cộng dồn (9.2)

**Căn cứ:** mục 8.2, dòng 35 (độ nhạy 9): báo động của M1 trên run S không rơi vào khoảng a/T đầu tiên và tập trung ở các khoảng cuối. Thống kê CUSUM cộng dồn theo step, nên chính cơ chế này cũng đẩy báo động về sau. Ở checkpoint sau C7 của chương 08, user giữ dòng 35 ở dạng chỉ mô tả.

- **(a)** Nêu thành đe dọa ở 9.2: "Phân bố vị trí báo động (mục 8.2) chịu ảnh hưởng của việc cộng dồn, nên không tách được phần do tín hiệu và phần do cơ chế của CUSUM."
- **(b)** Không nêu ở 09.

### V4 — Độ dài run và số step sau τ (9.2)

**Căn cứ:** mục 8.2, dòng 29–30 (độ nhạy 5b). Ở checkpoint sau C7 của chương 08, user không thêm cách giải thích này vào chương 08.

- **(a)** Nêu thành đe dọa ở 9.2: "Tỷ lệ phát hiện tăng theo độ dài run có thể một phần vì run dài có nhiều step sau τ hơn để thống kê vượt ngưỡng; bài chưa tách được hai cách giải thích."
- **(b)** Không nêu ở 09.

Với V3 và V4, (a) là nêu thêm giới hạn, không thêm kết luận. Đây là cách đọc thận trọng hơn cho một chương về giới hạn, nhưng ngược với lựa chọn không thêm ở chương 08, nên user quyết.

## 3. Giả định và ẩn số

1. **V1–V4:** user chọn ở C3. Đây là ẩn số duy nhất chặn bước viết.
2. **Mọi chỗ trỏ tới chương 09** (C1, `grep "mục 9\." manuscript/vi/0*.md`) phải có nội dung:

   | Chỗ trỏ | Nội dung | Mục |
   |---|---|---|
   | 02, dòng 19 | Khoảng cách giữa điều kiện của Lorden, Moustakides và bài toán | 9.2 |
   | 02, dòng 35 | Coverage có điều kiện phân tán khi tập hiệu chỉnh nhỏ | 9.4 |
   | 02, dòng 62; 04, dòng 22 | Giới hạn của nhãn | 9.2 |
   | 03, dòng 97 | Disentangling, Executable Prefix Values, t_err | 9.2 |
   | 04, dòng 77 | Endpoint không phạt độ trễ | 9.2 |
   | 05, dòng 66 | ℓ_k chỉ xấp xỉ LLR | 9.2 |
   | 05, dòng 93 | Exchangeability không kiểm định được | 9.4 |
   | 06, dòng 15 | 13/33 nhóm, nhiễu nhãn | 9.2 |
   | 06, dòng 24, 31 | Lọc aligned; task mang hai tên | 9.3 |
   | 06, dòng 56 | B4 lệch số công bố, không có tiêu chí đạt | 9.2 |
   | 06, dòng 70 | Hai điểm dừng của P3 | 9.1 |
   | 06, dòng 136 | Kiểm định có điều kiện theo fold và mô hình | 9.4 |
   | 06, dòng 144 | Độ trễ đo bằng phát lại; RQ4 | 9.3 |
   | 06, dòng 166 | Mười ô của #17 | 9.4 |
   | 07, dòng 61 | Mô hình RQ3 train trên ít dữ liệu hơn | 9.3 |
   | 08, dòng 50 | Chỉ số step ghép với Failure as a Process | 9.2 |

   Chương 03, dòng 97 hứa dùng Disentangling ở 9.2. Disentangling đã được bàn ở 8.2; ở 9.2 chỉ cần một câu trỏ về 8.2, để giữ đúng chỗ trỏ.
3. **Việc review-log để lại cho chương 09** (chương 02–08) đều có trong bảng mục 1. Riêng câu hỏi của review chương 04 ("vì sao báo sớm không bị ràng buộc") được nêu như một giới hạn: pre-registration không ghi lý do, nên chương không tự thêm lý do.
4. **Không phân tích mới (#21):** chiều lệch chỉ nêu khi đã có nguồn ghi (ví dụ #17); không ước lượng độ lớn của đe dọa nào.
5. **Số 94 run S:** lấy từ cột `n_runs` của E1 `rq3a`. C4 kiểm lọc ra đúng 1 hàng.

## 4. Phương án trình bày đã cân nhắc

| Phương án | Ưu | Nhược | Chọn |
|---|---|---|---|
| A. Văn xuôi theo bốn loại; mỗi đe dọa một gạch đầu dòng ba vế (đe dọa, cách giảm, phần còn lại) | Đúng dạng mục threats to validity của tạp chí SE; dễ trỏ từ các chương khác | Dài hơn bảng | **Chọn** |
| B. Một bảng chung (loại, đe dọa, cách giảm, phần còn lại, mục chi tiết) | Gọn, dễ quét | Ô bảng dài, khó đọc khi in; bảng thứ 13 của bài | Không |
| C. Văn xuôi cộng một bảng tóm tắt | Đủ cả hai | Lặp nội dung, dài | Không |

## 5. Các bước

- **C3 ⏸:**
  - user chọn V1–V4 (mặc định (a));
  - user duyệt plan và nhận xét chương 08.
- **C4:** không có code. Viết claim trước (claim nêu lại và claim "94 run S"); chạy `check_numbers.py` để chắc mỗi lọc ra đúng 1 hàng.
- **C5:**
  - glossary (5 dòng);
  - thêm "09" vào các dòng citation;
  - viết chương, mỗi câu một dòng.
- **C6–C7:** theo plan tổng. Vòng 1 đối chiếu từng gạch đầu dòng với nguồn, và từng chỗ trỏ ở bảng mục 3.
- **C8–C9:** pytest, commit.
- **Sau đó:** task-done Task 12; sang Task 13, làm C1–C2 cho chương 01; dừng ở C3 của chương 01.

## 6. Điểm dừng

- **Số không ghim được claim:** bỏ số đó hoặc báo user, không tự tính.
- **Đe dọa chỉ trả lời được bằng phân tích mới:** không làm (#21); chỉ nêu đe dọa.
- **Câu đánh giá mức nghiêm trọng** ("nhỏ", "không đáng kể", "không làm đổi kết luận"): không viết. Nếu thấy cần, đưa vào lượt trình sau C7 để user chọn.
- **Quá dài:** sau 3 bước cắt vẫn hơn 1.680 từ thì báo user trước khi review.

## 7. Pre-mortem

- **Nguy cơ chính: sót một đe dọa mà chương khác đã hứa bàn ở 09,** để lại một chỗ trỏ rỗng.
  - Đã phòng: bảng chỗ trỏ ở mục 3; vòng 1 của C7 đối chiếu từng dòng.
- **Nguy cơ thứ hai: chương 09 thành nơi đưa diễn giải mới,** hoặc đánh giá mức nghiêm trọng thay user.
  - Đã phòng: V1–V4 do user chọn; điểm dừng 3.
- **Nguy cơ thứ ba: lặp lại chương 02–08 làm chương dài.**
  - Đã phòng: mỗi đe dọa một câu, chi tiết để ở chương gốc; thứ tự cắt ở mục 1.

## 8. Review 3 vòng (dạng gọn)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| Danh sách đe dọa của nguồn | Báo cáo P4 §9 (dòng 288–326); thiết kế P4 §11 (dòng 607–); thiết kế P3 §11 (dòng 457–); plan tổng thể §6 (dòng 291–); data card §7 (dòng 182–) | Mọi mục có trong bảng mục 1 |
| Quyết định | #14, #15, #17, #19 (`decisions.md`, dòng 254–402); #22, #23 | Khớp |
| Bảng sai lệch | Mục 6.9, Bảng 4, dòng 1–11; dòng 9–11 xảy ra sau E1 | Khớp |
| Chỗ trỏ tới 9.x | `grep` trên chương 02–08 (bảng mục 3) | 18 chỗ ở 7 chương, đều có mục tương ứng |
| Câu về Executable Prefix Values (V1) | Ghi chú 2610.17633: 162 nhãn của 4 judge, 67 nằm trước khoảng quyết định; 66% không có độ giảm tại bước được gán (tr. 1, 5) | Câu "nhãn thường nằm sau bước quyết định" (K8(b) trong plan chương 08) không chính xác; V1 viết theo mục 3.4 ("nhiều khi không trùng") |
| Số nêu lại | Claim của chương 02, 06, 07, 08 | Đã có claim, trừ "94 run S" (claim mới trên E1) |

### Vòng 2 — Thẩm định

- **Đủ yêu cầu của outline 09 và brief Task 12:** bốn loại đe dọa; mục riêng cho thay đổi sau khi mở fold test (9.5); hai giới hạn của design §3 (9.2, 9.3); khoảng cách với lý thuyết CUSUM (9.2).
- **Nhất quán:**
  - chương 06, mục 6.9: 9.5 chỉ trỏ về Bảng 4, không lặp;
  - chương 08: 9.2 không lặp số của 8.2, 8.3, chỉ nêu đe dọa;
  - #11 (nhãn Failure as a Process chỉ dùng để đánh giá), #13, #17 (chiều lệch có lợi cho baseline), #19, #21 (không phân tích mới), #22, #23.
- **Có phương án đơn giản hơn không:** phương án B (một bảng) ngắn hơn, nhưng ô bảng dài và khó trỏ tới từng đe dọa.

### Vòng 3 — Phản biện

1. **"Có đe dọa nào làm M1 trông tốt hơn thực tế không?"** Chương nêu chiều lệch khi đã có nguồn ghi: mười ô của #17 (nếu PFA thật cao hơn α thì baseline được lợi); điểm dừng (ii) dùng ước lượng lạc quan của M1; B3, B4 yếu hơn bản gốc (B3 thiếu kênh, B4 lệch số công bố). Các đe dọa chưa biết chiều được ghi là chưa biết.
2. **"Đảm bảo PFA có đúng ở scaffold ít task không?"** 9.4: đảm bảo biên, tập hiệu chỉnh nhỏ, h = +∞ ở SWE-agent khi α = 0,05.
3. **"τ có ý nghĩa thực tế không?"** 9.2: định nghĩa vận hành, độ tin cậy chưa đo trên τ, các mốc lỗi khác; chưa so với nhãn kết cục run.
4. **"Kết quả có dùng được cho Claude Code không?"** 9.3: CodeTraceBench không có harness Claude Code; RQ4 để bản sau.
5. **Từ khóa C6 dự kiến:** "đầu tiên" trong "step `incorrect` đầu tiên" và "lỗi đầu tiên" là thuật ngữ; không dự kiến từ khóa khác.
