# 4. Bài toán

Chương này định nghĩa dữ liệu, điểm thay đổi, quy tắc báo động và metric, theo pre-registration của bài: Phần A (dữ liệu), Phần B (thủ tục đánh giá) và các amendment (mục 6.9).

## 4.1 Run, step và tính online

Dữ liệu là split `full` của CodeTraceBench [@li2026codetracer].
Một run là một lần một agent (scaffold cùng model) giải một task, ứng với một trajectory duy nhất của manifest (Phần A §1; amendment 1 của Phần A).
Mỗi run thuộc một trong 4 scaffold (mini-SWE-agent và SWE-agent [@yang2024sweagent], Terminus2 [@merrill2026terminalbench], OpenHands [@wang2025openhands]) và một trong hai nhóm task, SWE hoặc TB (TerminalBench).
Step là một hành động của agent kèm observation môi trường trả về; các step đánh số 1, …, T, với T là số step của run (cách tách step theo scaffold: mục 5.2).
Chỉ dùng run aligned, tức run có số step tái dựng từ artifact bằng trường `step_count` của manifest, vì chỉ số step trong nhãn là vị trí trên chuỗi step này (Phần A §2).

Detector làm việc online: thống kê tại step k chỉ dùng step 1, …, k, và không dùng nhãn, kết quả hay metadata của run trong manifest, kể cả `step_count` (Phần A §8).
Đánh giá phát lại các run đã ghi: detector không chạy cùng agent lúc thu thập dữ liệu, và bài không mô phỏng việc dừng run sau báo động.

## 4.2 Điểm thay đổi τ và quần thể

CodeTraceBench chia mỗi trajectory thành các stage có thứ tự và gán nhãn cho step, gồm `incorrect` và `unuseful` [@li2026codetracer, tr. 6, 11].
Điểm thay đổi là τ = min(`incorrect_step_ids`) trên mọi stage, tức step đầu tiên bị gán `incorrect`; nhãn `unuseful` không được tính (Phần A §3).
Đây là định nghĩa vận hành của bài, không phải "error-critical step" của CodeTracer, vốn là "the earliest decision that triggers the downstream cascade" [@li2026codetracer, tr. 14].
Manifest không có trường ghi error-critical step, và bài CodeTracer không nói step này trùng với step `incorrect` đầu tiên.
Nguồn gốc và giới hạn của nhãn được bàn ở mục 2.3 và mục 9.2.

Mỗi run thuộc một trong ba quần thể (Phần A §4):

- S: `solved` = True;
- F⁺: `solved` = False và có ít nhất một step `incorrect`;
- F⁰: `solved` = False và không có step `incorrect` nào.

Run có `solved` không xác định bị loại.
Gọi G là tập mọi step `incorrect` của run; run S cũng có thể có G khác rỗng, và S0 là các run S có G rỗng.
Run F⁰ không có τ nên không vào tỷ lệ phát hiện và độ trễ; với F⁰, bài chỉ báo tỷ lệ run có báo động.
Một run được giữ khi có ít nhất 5 step, aligned, và τ ≤ T nếu có τ; run có τ = 1 vẫn được giữ, và được báo riêng (Phần A §5).
Cách xử lý các run trùng trajectory và số run sau lọc nêu ở mục 6.1.

## 4.3 Thống kê, báo động và PFA

Mọi detector, gồm phương pháp đề xuất và các baseline, quy về một thống kê theo step s_1, …, s_T tính online.
Mỗi run nhận một số U ~ Uniform(0, 1), sinh cố định từ seed và run, để phá thế hòa.
Báo động đầu tiên là a = min{k : (s_k, U) > (h, u_h)}, với cặp được so theo thứ tự từ điển; không có k nào thỏa thì run không có báo động (Phần B §3).
Ngưỡng (h, u_h) đặt riêng cho từng scaffold và từng α ∈ {0,05; 0,1}, trên run S của tập hiệu chỉnh (mục 5.4).
Khi tập hiệu chỉnh có quá ít task so với α, h = +∞ và scaffold đó không có báo động.
Quy tắc này áp cho mọi detector, trừ tham chiếu B1′ không kiểm soát α (mục 6.3); cách tính các run mà detector gặp lỗi nêu ở mục 6.6.

Trên run S, mọi báo động là báo động giả, kể cả khi run có step `incorrect`.
Với mỗi task t có run S, gọi n_t là số run S và A_t là số run S có báo động; m là số task như vậy.
PFA theo run là Σ_t A_t / Σ_t n_t, và PFA theo trọng số task là (1/m) Σ_t A_t / n_t (Phần B §5).
Đại lượng được đảm bảo không vượt α là PFA theo trọng số task, theo nghĩa sau: lấy ngẫu nhiên một task chưa dùng khi huấn luyện hay hiệu chỉnh, rồi một run S của task đó; xác suất run này có báo động, tính cả trên phép rút tập hiệu chỉnh, không vượt α.
Đây là đảm bảo biên, đặt cho từng scaffold, với điều kiện nêu ở mục 5.4; ở phạm vi gộp, theo SWE/TB và trên tập con `verified`, PFA chỉ có ý nghĩa mô tả.
Vì xác suất lấy trên hỗn hợp task của scaffold, đảm bảo không áp cho từng nhóm task con: PFA trên một nhóm task có thể lệch xa α (mục 7.1, mục 9.4).
PFA theo run được báo cáo kèm nhưng không có đảm bảo; trong đại lượng này, task có nhiều run S chiếm tỷ trọng lớn hơn.
PFA trên S0 là metric phụ.

## 4.4 Kết cục trên run F⁺, độ trễ và định vị

Trên mỗi run F⁺, báo động đầu tiên a cho đúng một trong ba kết cục (Phần B §5; Hình 1):

- phát hiện: a ≥ τ;
- báo sớm: a < τ;
- bỏ lỡ: không có báo động.

Ba tỷ lệ tương ứng cộng lại bằng 1; tỷ lệ phát hiện là tỷ lệ run F⁺ có kết cục phát hiện.
Báo sớm không tính vào PFA, vốn chỉ đo trên run S; tỷ lệ báo sớm được báo cáo riêng.

![Hình 1. Sơ đồ minh họa, không chứa số liệu: kết cục của báo động đầu tiên a trên một run S và ba run F⁺. Đoạn đậm là các step từ τ tới T.](../figures/hinh-ket-cuc.svg)

Phát hiện-trong-d là tỷ lệ run F⁺ có τ ≤ a ≤ τ + d, với d ∈ {0, 1, 3, 5, 10}; mẫu số là mọi run F⁺.
Trên run phát hiện, độ trễ phát hiện, gọi tắt là độ trễ, là a − τ, báo bằng trung vị, trung bình và khoảng tứ phân vị (IQR).
Phần B gọi đại lượng này là EDD, nhưng ở đây đó là phân bố thực nghiệm trên các run phát hiện, không phải độ trễ kỳ vọng của QCD cổ điển (mục 2.1).
Định vị chỉ tính cho các detector dạng CUSUM (M1, M2, B2, B3), vì chỉ chúng có ước lượng τ̂ (mục 5.5).
Trên run phát hiện, định vị gồm tỷ lệ τ̂ ∈ G và tỷ lệ |τ̂ − τ| ≤ 0, 1, 3.
EDD ghép cặp, vị trí báo động so với T và F1 được định nghĩa ở mục 6.6.

## 4.5 Ràng buộc và tiêu chí so sánh

Ràng buộc của bài toán: ở mỗi scaffold và mỗi α, PFA theo trọng số task không vượt α.
Dưới ràng buộc này, endpoint chính là tỷ lệ phát hiện gộp mọi scaffold ở α = 0,1, so phương pháp đề xuất M1 với từng baseline; các so sánh ở α = 0,05 là họ kiểm định phụ (Phần B §6; mục 6.7).
Endpoint chính không phạt độ trễ: mọi báo động từ τ tới T đều tính là phát hiện; độ trễ chỉ được báo ở dạng mô tả, và hệ quả của lựa chọn này bàn ở mục 9.2.
Các phương pháp được so ở cùng α danh nghĩa, trong khi PFA thực đạt có thể khác nhau; mục 7.4 so tỷ lệ phát hiện khi PFA được đặt khớp nhau, ở dạng mô tả.

Khác với QCD cổ điển (mục 2.1), run ở đây hữu hạn; ràng buộc đặt trên xác suất có báo động trong một run S thay vì trên ARL₀; và τ định nghĩa bằng nhãn, không giả định đã biết phân phối của step trước và sau τ.
Chương 05 mô tả một thống kê s_k và cách đặt ngưỡng (h, u_h) thỏa ràng buộc trên.
