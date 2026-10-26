# 8. Thảo luận

Chương này diễn giải kết quả của chương 07: số liệu cho thấy điều gì và chưa cho thấy điều gì.
Số nêu lại giữ quy ước của chương 07 về cách gộp seed, CI và cụm "khác biệt có ý nghĩa" (mục 6.6, mục 6.7).
Các phân tích độ nhạy được gọi theo số thứ tự trong danh sách đăng ký trước (Phần B §8); kết quả đầy đủ nằm ở phụ lục.

## 8.1 Đọc kết quả

Với RQ2, ở endpoint chính (α = 0,1), tỷ lệ phát hiện của M1 cao hơn B1, B2 và B3 với khác biệt có ý nghĩa; với B0 và B4, chênh lệch không có ý nghĩa sau hiệu chỉnh Holm (p Holm = 0,08998 với cả hai), nên số liệu không phân biệt được M1 với hai baseline này.
Ở α = 0,05, khác biệt với B4 có ý nghĩa (p Holm = 0,00210), còn với B0 thì không (p Holm = 0,18996).

Kết quả gộp không lặp lại đều ở mọi phạm vi (mục 7.1).
Ở α = 0,1, chênh lệch gộp với B3 và với B0 đến chủ yếu từ mini-SWE-agent, nơi B3 phát hiện ít hơn cả B0; nguyên nhân chưa được tìm, và B3 còn chạy thiếu kênh content-grounding g của cấu hình đầy đủ (mục 9.2).
Trên tập con `verified` và trên task SWE, M1 phát hiện ít hơn B0 và B3.
Đảm bảo PFA đặt theo scaffold, trên hỗn hợp task của scaffold đó: trên task TB, nơi có phần lớn run F⁺, PFA theo trọng số task của M1 là 0,169 [0,131; 0,209] ở α = 0,1 (mục 7.1, mục 9.4).

Với RQ1, bỏ riêng một kênh (A1, A2 hoặc A3) không làm tỷ lệ phát hiện thay đổi có ý nghĩa ở cả hai mức α; dữ liệu không xác định được đóng góp riêng của từng kênh.
Ở α = 0,05, M1 phát hiện nhiều hơn A4 với khác biệt có ý nghĩa (Δ = 0,033 [0,012; 0,054], p Holm = 0,01128); ở α = 0,1 thì không (p Holm = 0,35700).
Vì A4 khác M1 cả ở phần chặn ±c ở hai outer fold, và có PFA thực đạt thấp hơn M1 (mục 7.2), hiệu này không quy riêng được cho việc cộng dồn.

Với RQ3, PFA khi dùng ngưỡng đặt từ scaffold nguồn phụ thuộc scaffold đích (mục 7.3).
PFA vượt α, với cận dưới CI lớn hơn α, ở Terminus2 ở cả hai mức α và ở mini-SWE-agent khi α = 0,1; ở OpenHands, PFA gần 0 và tỷ lệ phát hiện thấp hơn khi hiệu chỉnh lại.
Ở SWE-agent, CI của PFA chứa α: 0,089 [0,038; 0,149] ở α = 0,1 và 0,040 [0,011; 0,079] ở α = 0,05; mini-SWE-agent khi α = 0,05 cũng vậy, với 0,053 [0,028; 0,081].
Như vậy, khi α = 0,1, ngưỡng đặt từ scaffold nguồn cho PFA vượt α ở hai trong bốn scaffold đích và quá bảo thủ ở một scaffold.
Hiệu chỉnh lại trên run S của scaffold đích đưa PFA trung bình về 0,072–0,097 ở α = 0,1 và 0,031–0,051 ở α = 0,05 ở cả bốn scaffold, như đảm bảo theo cấu trúc (mục 6.5); một lần hiệu chỉnh đơn lẻ với 20 task phân tán hơn các trung bình này (mục 7.3).

Endpoint chính không phạt độ trễ: mọi báo động từ τ tới T đều tính là phát hiện (mục 4.5).
Mọi phương pháp chủ yếu báo động muộn so với τ: ở α = 0,1, phát hiện-trong-3 chỉ là 0,014–0,020 với M1, M2 và B0–B4, với M1 ở đầu dưới của khoảng này, và trung vị độ trễ của M1 là 15,0 step.

## 8.2 Nhiễu do độ dài run và độ khó task

Mục này xét hai cách giải thích khác cho tỷ lệ phát hiện của M1: độ dài run và độ khó task.
Các phân tích X1–X3 nhắc ở mục này là khám phá, đăng ký sau khi mở fold test (mục 7.8).

Một phần tín hiệu của M1 gắn với độ dài run: tỷ lệ phát hiện tăng theo độ dài, và thêm chỉ số step làm feature thì tỷ lệ phát hiện tăng.
Ở α = 0,1, khi chia run F⁺ thành ba nhóm theo tam phân vị của độ dài, tỷ lệ phát hiện của M1 lần lượt là 0,096 [0,067; 0,128], 0,317 [0,262; 0,372] và 0,424 [0,361; 0,485] (độ nhạy 5b).
Ở nhóm run dài nhất, M1 phát hiện ít hơn B0 (0,593), B3 (0,504), M2 (0,442) và B4 (0,437) (Bảng A15).
Biến thể M1k, thêm chỉ số step k làm feature, phát hiện 0,329 [0,293; 0,366] so với 0,276 của M1, ở PFA theo trọng số task 0,070 so với 0,072 (chỉ mô tả).
Trên các run F⁺ ngắn tới mức B0 không thể báo động, M1 phát hiện 0,180 [0,146; 0,215] (độ nhạy 5a).
Phân tích X1 xét cả vế S: ở α = 0,1, phạm vi gộp, Δ_tầng của M1 là 0,062 [0,028; 0,098] ở tầng thấp và 0,267 [0,204; 0,331] ở tầng giữa, so với 0,000 và 0,121 của B0.
Theo cách đọc, Δ_tầng của M1 cao hơn mức nền của B0 nghĩa là M1 tách run F⁺ khỏi run S trong cùng mức độ dài ở hai tầng này; phép so chỉ dùng điểm ước lượng gộp, và theo scaffold, ở α = 0,1, có 3 trong 8 ô mà M1 không lớn hơn B0.
Ở tầng cao, trung vị T của F⁺ lớn hơn của S (82 so với 65), nên vẫn lẫn độ dài.
Độ nhạy 6 cho thấy ℓ_k của M1 trên [τ, τ + 4] cao hơn trên [τ − 5, τ − 1], với hiệu trung bình 1,024 [0,909; 1,144] ở phạm vi gộp (Bảng A16).
Đối chứng X3 cho D = 0,075 [−0,064; 0,215] với M1, và hiệu tại τ giả trên run S là 0,849 [0,771; 0,925]; theo cách đọc, dữ liệu không tách được thay đổi tại τ khỏi xu hướng của ℓ trong run thất bại, và ℓ có xu hướng tăng theo k ngay cả khi run không thất bại.

Các phân tích đã đăng ký chưa cho biết M1 có dựa vào mô tả task hay không: bỏ kênh bám yêu cầu (A3), kênh duy nhất dùng mô tả task, không làm tỷ lệ phát hiện thay đổi có ý nghĩa (p Holm = 1,00000 ở α = 0,1), và tỷ lệ báo sớm gần như không đổi (0,066 [0,049; 0,084] với M1, 0,062 [0,046; 0,079] với A3; chỉ mô tả), nhưng một kết quả không có ý nghĩa không chứng minh được M1 không dùng tín hiệu này.
Về vị trí, khi chia a/T thành mười khoảng đều nhau, tỷ lệ báo động của M1 trên run S ở α = 0,1 rơi vào khoảng đầu tiên, (0; 0,1], là 0,000, còn ba khoảng cuối là 0,198, 0,172 và 0,184 (độ nhạy 9); khoảng đầu tiên cũng bằng 0,000 với M2, B0, B2, B3 và B4, nên số này không tách được các cách giải thích.
Phân tích X2 hỏi M1 có học độ khó task hay không: trên 493 cặp cùng nhóm, A_trong của M1 là 0,630 [0,577; 0,684], còn A_ngoài là 0,738 [0,708; 0,769].
Amendment 3 không khai báo cách kết luận từ hiệu A_trong − A_ngoài, nên câu hỏi này vẫn mở.
Trên 194 cặp có run F⁺ ngắn hơn, A_ngắn của M1 là 0,330 [0,259; 0,406]; theo cách đọc G1 (amendment 4, đăng ký sau khi đã thấy số), số liệu trên tập cặp này không cho thấy tín hiệu ngoài độ dài theo nghĩa của amendment 3; cách đọc này không nói về báo động online theo ngưỡng, phần đó thuộc X1.
Disentangling khuyến nghị báo AUROC tính trong cùng một cặp (model, task) bên cạnh AUROC gộp [@esfandyaridoulabi2026disentangling, tr. 5, 17]; lý do đã nêu ở mục 3.4.
X2 dùng nhóm (scaffold, task), không phải nhóm (model, task) (mục 9.2).

## 8.3 Tính hợp lệ của τ

τ là định nghĩa vận hành: step `incorrect` đầu tiên theo nhãn của CodeTraceBench (mục 4.2).
Độ tin cậy của mốc này chưa được đo trực tiếp, vì hệ số κ mà bài gốc báo đo trên nhãn error-critical step, không đo trên τ (mục 2.3).
Các công trình khác đặt mốc lỗi theo cách khác.
Failure as a Process gán t_err là lỗi quyết định, "not necessarily the first error to appear" [@zhao2026faap, tr. 4].
Executable Prefix Values lấy mốc là step quyết định, nơi xác suất thành công của agent giảm nhiều nhất, ước bằng cách chạy lại agent từ các trạng thái trung gian của trajectory, bên cạnh mốc điểm không quay lại nêu ở mục 3.4 [@shen2026prefixvalues, tr. 2–3].

Kết quả phụ thuộc định nghĩa điểm thay đổi.
Độ nhạy 7 thay τ bằng τ′ = t_err trên 632 run thất bại (F⁺ và F⁰; 84 task) của phần TB ghép được với Failure as a Process.
Với τ′ = t_err, ở α = 0,1, M1 phát hiện 0,285 [0,232; 0,341] số run thất bại, so với 0,233 [0,187; 0,281] của B0 (chỉ mô tả).
Cũng ở α = 0,1, tỷ lệ run thất bại có báo động trước t_commit, trường mà README của repo tác giả cho là ứng với t_lock (phụ lục E), là 0,090 với M1, so với 0,070 của B0, 0,120 của B2 và 0,139 của B4 (Bảng A17).
Chỉ số step của hai nguồn chỉ được kiểm khớp nội dung ở OpenHands (chương 09).

Phân tích khám phá X4, đăng ký sau khi mở fold test, dịch τ đi d step: ở α = 0,1, M1 phát hiện 0,303 [0,261; 0,343] khi d = −3 và 0,280 [0,241; 0,319] khi d = +3; CI của hiệu với B0 chứa 0 ở mọi d, và X4 không mô hình hóa nhiễu nhãn ngẫu nhiên (mục 7.8).

## 8.4 Số LLM đã công bố

Bảng 13 nêu số đã công bố của hai phương pháp dùng LLM trên trajectory của coding agent; mọi số là số theo tác giả, không do bài chạy lại.

Bảng 13. Số đã công bố của hai phương pháp dùng LLM (viết tay từ các ghi chú đọc toàn văn).

| Công trình | Phương pháp | Metric | Số theo tác giả | Thiết lập | Lý do không so trực tiếp |
|---|---|---|---|---|---|
| CodeTracer [@li2026codetracer, tr. 7] | CodeTracer với GPT-5 | Macro F1 định vị các step `incorrect` | 48,02 | Offline, đọc cả trajectory sau khi run kết thúc; tập đánh giá không nêu rõ | Đo độ trùng giữa tập step dự đoán và tập step `incorrect`, không đo báo động online so với τ |
| Failure as a Process [@zhao2026faap, tr. 4, 6] | Prefix monitor là LLM | Recall khi chỉ có tên task, khi thêm yêu cầu của task; precision | 18,2%, 28,8%; 82% | 2.659 prefix của 600 trajectory Terminal-Bench, cắt theo tỷ lệ của t_lock | Nhãn dương theo t_lock; đơn vị là prefix lấy mẫu, không phải run; vị trí cắt suy từ nhãn |

Các số này không đặt cạnh số của chương 07, vì khác metric, dữ liệu và định nghĩa nhãn; vì cùng lý do, F1 theo README ở mục 7.5 không được so với F1 của CodeTracer.

## 8.5 Điểm vận hành và chi phí

Điểm vận hành (operating point) là cặp PFA và tỷ lệ phát hiện mà một ngưỡng tạo ra; trong bài, ngưỡng đặt theo α.
Ở α = 0,1, M1 không báo động trên khoảng hai phần ba số run F⁺ (bỏ lỡ 0,658 [0,617; 0,700]).
Giá trị sử dụng của điểm vận hành này phụ thuộc chi phí của báo động giả và của bỏ lỡ trong từng cách dùng, mà bài không đo.

Ở endpoint chính, số liệu không phân biệt được M1 với B0, vốn không cần feature hay train.
Khác biệt mô tả giữa hai phương pháp nằm ở thời điểm báo động: trên các run cả hai cùng phát hiện, trung vị hiệu độ trễ của M1 so với B0 là −7,900 [−12,100; −5,000] step ở α = 0,1 (Bảng A11), tức M1 báo động sớm hơn.
Bài chưa đánh giá hành động sau báo động, như cảnh báo, dừng run hay chuyển cho người, nên chưa đo được giá trị của khác biệt này khi triển khai.

Độ trễ tính toán đo bằng phát lại (p95 21,88 ms mỗi step) nhỏ hơn ngân sách p95 ≤ 200 ms mỗi tool call của RQ4 (Phần B §7).
Tuy vậy, đây chưa phải số của plugin: phép đo chưa gồm adapter đọc payload và hook, vốn thuộc bản sau của bài (mục 6.8).

Chương 09 gom các giới hạn đã nhắc ở trên, cùng các giới hạn khác, theo bốn loại đe dọa tới tính hợp lệ.
