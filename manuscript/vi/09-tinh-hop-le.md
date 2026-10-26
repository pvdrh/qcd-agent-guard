# 9. Tính hợp lệ

Chương này nêu các mối đe dọa tới tính hợp lệ (threats to validity) theo bốn loại: internal, construct, external và conclusion validity.
Mỗi mục nêu đe dọa, cách bài đã giảm nếu có, và phần còn lại; chiều lệch chỉ được nêu khi đã có nguồn ghi.

## 9.1 Tính hợp lệ nội tại (internal validity)

Đe dọa ở đây là chênh lệch giữa các phương pháp đến từ cách tiến hành thực nghiệm.

- Mọi phương pháp, trừ B1′, dùng cùng thủ tục tune với tối đa 30 cấu hình và cùng tập hiệu chỉnh; B0, B1 và B4 dùng ít ngân sách hơn vì có ít hoặc không có tham số (mục 6.3).
- Tune chỉ làm ở α = 0,1, với ngưỡng trong mẫu trên mọi run S của fold validation, trong khi đánh giá đặt ngưỡng trên một run mỗi task; mọi so sánh ở α = 0,05, gồm kết quả có ý nghĩa của A4, dùng cấu hình tune cho α = 0,1 (mục 6.3).
- Điểm dừng (i) của P3 không kích hoạt ở seed 0, seed dùng để quyết định, nhưng kích hoạt ở ô B1 / mini-SWE-agent / α = 0,1 ở seed 1 và 2 (#17).
  Điểm dừng này chỉ bắt lỗi cài đặt thô: CI chỉ phản ánh biến thiên của nửa đo, cách chia hai nửa không lộ được vi phạm exchangeability, và ở α = 0,05 không kiểm được SWE-agent và Terminus2.
  Điểm dừng (ii) dùng mục tiêu tune của cấu hình được chọn cho M1, một ước lượng lạc quan, so với B0 và B1 không cần tune, nên chỉ là phép phủ quyết yếu.
- M1 ở outer 1 và 2, cùng M2, B0, B1, B2 và B4 ở mọi outer, cho cùng một mô hình qua 5 seed; ở các ô này, độ lệch chuẩn theo seed chỉ đến từ bước hiệu chỉnh.
- Các lần sửa code sau code review của P2 và P4, và runner của B3, đều xảy ra trước khi mở fold test (Bảng 5); lần sửa duy nhất sau đó nêu ở mục 9.5.
  Giai đoạn khởi động (warm-up) của B4 dùng nhãn quần thể để chọn trace của fold train.

## 9.2 Tính hợp lệ cấu trúc (construct validity)

Đe dọa ở đây là các đại lượng không đo đúng khái niệm cần đo.
Các phân tích X1–X5 nhắc ở mục này là khám phá, đăng ký sau khi mở fold test (mục 7.8).

- τ là định nghĩa vận hành (mục 4.2), và độ tin cậy của nó chưa được đo: theo tác giả CodeTracer, 15% trajectory được gán đôi, với κ = 0,73 trên nhãn error-critical step [@li2026codetracer, tr. 3]; 13/33 nhóm dòng manifest cùng nội dung trajectory được gán khác nhau (mục 6.1).
  Theo tác giả LongRCA Bench, trên một bộ nhãn theo step khác, các cặp người gán chỉ khớp chính xác 40,3% về step [@zhang2026longrca, tr. 4]; bài không đo độ khớp này cho τ.
  Các công trình khác đặt mốc lỗi khác: t_err của Failure as a Process không nhất thiết là lỗi đầu tiên [@zhao2026faap, tr. 4], và Traverse chỉ coi một step là lỗi khi step đó "sends the task away from any path that could still solve it" [@rahman2026traverse, tr. 7], vế mà định nghĩa `incorrect` trong prompt của CodeTracer không có (mục 2.3).
  Bài chưa đối chiếu τ với nhãn của Traverse, vì bộ dữ liệu này chưa có link công bố khi viết bài.
  Theo Executable Prefix Values, nhãn lỗi đầu tiên, do LLM hay do một người gán, nhiều khi không trùng step mà xác suất thành công giảm [@shen2026prefixvalues, tr. 1, 5]; bài không đo độ lệch này cho τ.
  Phép ghép với nhãn của Failure as a Process chỉ kiểm khớp chỉ số step ở OpenHands (mục 8.3).
  Sai số nhỏ của τ có thể ảnh hưởng tới báo sớm, độ trễ và định vị nhiều hơn tới tỷ lệ phát hiện, vì phần lớn báo động đến muộn so với τ.
  X4 dịch τ từ d = −3 tới d = +3: ở α = 0,1, báo sớm của M1 đi từ 0,054 [0,037; 0,072] tới 0,077 [0,058; 0,097], và phát hiện-trong-3 từ 0,015 [0,009; 0,022] tới 0,034 [0,024; 0,045]; X4 không mô hình hóa nhiễu nhãn ngẫu nhiên và không train lại trên τ đã dịch.
- Giá trị của nhãn τ so với nhãn kết cục run chỉ được xét qua X5, biến thể M1-out (mục 7.8).
  Nhãn train của M1 (y = 1 chỉ trên run F⁺, từ τ) và định nghĩa báo động giả (mọi báo động trên run S) đều phụ thuộc kết cục run, và quy trình gán nhãn khác nhau giữa run thành công và run thất bại (mục 2.3).
  Ở P0, 35% run `solved` có ít nhất một step `incorrect`, trên quần thể trước amendment 1 của Phần A (báo cáo P0).
  Vì vậy bài chưa tách được việc M1 phát hiện thay đổi tại τ khỏi việc dự đoán run sẽ thất bại: trên run F⁰, M1 báo động ở 0,210 số run, so với 0,260 của B0 (Bảng A10).
  Đối chứng X3 không tách được thay đổi tại τ khỏi xu hướng của ℓ trong run thất bại (D = 0,075 [−0,064; 0,215]), và không phân biệt được một bước nhảy tại τ với một xu hướng tăng nhanh dần gần τ.
  Hiệu tỷ lệ phát hiện M1 − M1-out là 0,013 [−0,008; 0,033] ở α = 0,1 và 0,027 [0,011; 0,043] ở α = 0,05; so sánh này nghiêng về M1 theo cấu tạo, nên hiệu không quy riêng được cho nhãn τ; hiệu còn gộp tác động của nhãn train với của mục tiêu tune.
- Endpoint chính không phạt độ trễ: ở α = 0,1, phát hiện-trong-3 chỉ là 0,014–0,020 với M1, M2 và B0–B4 (mục 4.5, mục 8.1).
  Endpoint còn tính báo động ở step cuối là phát hiện, và loại run F⁰ khỏi cả tỷ lệ phát hiện lẫn PFA; hai lựa chọn này lệch so sánh theo hai chiều ngược nhau.
  Trên run phát hiện, tỷ lệ báo động ở step cuối là 0,182 với B3 so với 0,037 với M1, còn trên F⁰, B0 báo động ở 0,260 so với 0,210 của M1 (Bảng A10).
- Ràng buộc α chỉ đặt trên run S; báo sớm trên run F⁺ được báo riêng mà không bị ràng buộc (mục 4.4), và pre-registration không ghi lý do.
- PFA theo run được báo cáo nhưng không có đảm bảo; đại lượng được đảm bảo là PFA theo trọng số task (mục 4.3).
- F1 theo README có trần thấp (mục 7.5); A4 khác M1 cả ở phần chặn ±c ở hai outer fold và có PFA thực đạt thấp hơn, nên không tách riêng được phần cộng dồn (mục 7.2).
- Bài toán không thỏa các điều kiện của kết quả tối ưu cho CUSUM [@lorden1971; @moustakides1986] (mục 2.1), và ℓ_k chỉ xấp xỉ tỷ số log-likelihood (LLR) (mục 5.3).
- Một phần tín hiệu của M1 gắn với độ dài run (mục 8.2).
  Khả năng phân biệt giữa các run của cùng một task, chỉ số mà Disentangling khuyến nghị [@esfandyaridoulabi2026disentangling, tr. 17], chỉ được đo qua X2: trong một nhóm (scaffold, task), model thay đổi; chỉ có 493 cặp, nên CI rộng; SWE-agent không có nhóm nào.
  Tỷ lệ phát hiện tăng theo độ dài run có thể một phần vì run dài có nhiều step sau τ hơn để thống kê vượt ngưỡng; phân bố vị trí báo động cũng chịu ảnh hưởng của việc cộng dồn.
  Bài chưa tách được phần do tín hiệu và phần do các cơ chế này.
  Các feature khoảng cách bị chặn ở 50, lớn hơn trung vị độ dài run, nên vẫn mang một phần thông tin thời gian (mục 5.2); X1 chỉ so điểm ước lượng của Δ_tầng, độ dài vẫn thay đổi trong mỗi tầng, và ở tầng cao vẫn lẫn độ dài (mục 7.8).
- B4 là bản cài lại và lệch số công bố; phép đối chiếu không có tiêu chí đạt, vì bài gốc thiếu công thức và bảng ánh xạ lệnh [@cho2026] (mục 6.3).
  B3 chạy code gốc của Dubey nhưng thiếu ba thành phần của telemetry đầy đủ: token-surprisal, log latency và kênh content-grounding g [@dubey2026, tr. 4].
  Theo tác giả, bỏ token-surprisal trong bốn corpus có kênh này không đổi AUROC (+0,000), latency bị loại khỏi cấu hình phát hành, còn kênh g nâng tỷ lệ phát hiện lỗi nội dung, gộp các corpus, từ 0,28 lên 0,59 [@dubey2026, tr. 1, 5, 12]; vì vậy B3 có thể yếu hơn cấu hình mạnh nhất của tác giả.
  Kênh g có trong code đã ghim nhưng không thuộc không gian tune đã đăng ký (phụ lục B.2).
  B3 được fit gộp trên run S của bốn scaffold; ở mini-SWE-agent, tỷ lệ phát hiện của B3 thấp hơn B0, và nguyên nhân chưa được tìm (mục 7.1).
- Feature được đo trên dữ liệu thiếu: không có exit code ở SWE-agent và Terminus2, không có toàn văn file sau khi sửa, và 12 feature để trống ở mini-SWE-agent (mục 5.2); quy tắc ảnh chụp màn hình của Terminus2 còn bỏ sót một phần lỗi mới (#15).

## 9.3 Tính hợp lệ ngoại tại (external validity)

Đe dọa ở đây là kết quả không khái quát ra ngoài dữ liệu và thiết lập của bài.

- Mọi kết quả lấy từ một dataset, CodeTraceBench, trên 4 scaffold (mục 6.1); dataset này không có harness Claude Code.
  Bài không báo kết quả theo backbone, dù dữ liệu có 5 backbone (mục 2.3).
- Đảm bảo PFA chỉ phát biểu cho quần thể run được giữ, tức run aligned có ít nhất 5 step (mục 4.2).
  Lọc aligned bỏ 197 run mini-SWE-agent trên TB, đa số là run thất bại (mục 6.1); chia fold theo tên task bỏ sót task mang hai tên (mục 6.2).
- SWE-agent chỉ có 15 run F⁺ (15 task) và 94 run S, nên tỷ lệ phát hiện ở scaffold này chỉ có ý nghĩa mô tả.
- Ở RQ3, Terminus2 và SWE-agent chỉ có n = 20, và mô hình của RQ3 train trên ít dữ liệu hơn M1 chính (mục 7.3).
- RQ3 đo việc chuyển mô hình và ngưỡng khi đã có adapter viết tay cho scaffold đích; chuyển sang một harness mới còn cần adapter tách step, cách trích mô tả task, và run S có nhãn `solved` để hiệu chỉnh lại (mục 6.5).
- Nhãn của Failure as a Process chỉ có ở phần TB (mục 6.6).
- Độ trễ tính toán chỉ đo cho M1, trên một laptop, bằng phát lại, chưa gồm adapter và hook; vì baseline không có số tài nguyên, đánh đổi giữa tỷ lệ phát hiện và chi phí tính chỉ có số của M1, và RQ4 để bản sau (mục 8.5).
  p95 theo scaffold nằm trong khoảng 3,17–39,58 ms, phần ruff chưa được tách, và phép đo không gồm khởi động tiến trình, nạp model hay lưu và khôi phục trạng thái theo run (mục 7.6).
- Bài chưa so trực tiếp với CURA, PrefixGuard hay EarlyEval [@kumar2026cura; @huang2026prefixguard; @shi2026earlyeval] (mục 3.5).
- Bài không so với monitor dùng LLM trên cùng τ, như dạng của Fail-Fast hay StopLoss (mục 3.2), nên chưa có đánh đổi giữa chi phí tính và tỷ lệ phát hiện giữa hai loại monitor.

## 9.4 Tính hợp lệ của kết luận (conclusion validity)

Đe dọa ở đây là suy luận thống kê không đứng được.

- Kiểm định và CI của Δ có điều kiện theo 5 outer fold cố định, các mô hình đã train và các tập hiệu chỉnh (mục 6.7); CI Clopper–Pearson coi các run là độc lập, nên chỉ có ý nghĩa danh nghĩa.
- Đảm bảo PFA là đảm bảo biên theo scaffold, còn CI của PFA có điều kiện theo 5 tập hiệu chỉnh cố định, nên việc không ô nào bị gắn cờ không kiểm định được đảm bảo; exchangeability cũng không kiểm định được (mục 5.4).
  Đảm bảo này là hệ quả của bổ đề phân vị mẫu, không phải kết quả lý thuyết mới của bài.
- Đảm bảo PFA là đảm bảo biên trên hỗn hợp task của từng scaffold, không theo nhóm task: trên task TB, PFA theo trọng số task của M1 là 0,169 [0,131; 0,209] ở α = 0,1 (mục 7.1).
  CURA cũng báo một miền ứng dụng có FPR vượt α dưới một ngưỡng chung [@kumar2026cura, tr. 18]; hiệu chỉnh riêng theo scaffold và nhóm task (mục 2.2) chưa được chạy.
- Tập hiệu chỉnh nhỏ làm coverage có điều kiện phân tán (mục 2.2); theo tác giả Doomed from the Start, recall thực đạt của cổng phân vị conformal khi đó dao động xuống dưới mục tiêu [@ruan2026doomed, tr. 11].
  SWE-agent chỉ có 15–23 task hiệu chỉnh mỗi fold; ở α = 0,05, scaffold này có h = +∞ ở outer 0–2, tức 15/200 ô của mỗi phương pháp, và ở các ô này không có báo động nào.
  Ở RQ3 cách (b), độ lệch chuẩn được báo là của trung bình 5 lần hiệu chỉnh, nên một lần hiệu chỉnh đơn lẻ phân tán hơn số ở Bảng 9 (mục 7.3).
- Ở P3, 10 ô baseline có PFA điểm > α trên nửa đo (#17); theo #17, nếu PFA thật của các ô này cao hơn α thì baseline được lợi, không phải M1.
  Trên fold test, 9/56 ô có PFA điểm > α nhưng cận dưới CI không vượt α (mục 7.1).

## 9.5 Sai lệch so với pre-registration và thay đổi sau khi mở fold test

Bảng 5 (mục 6.9) liệt kê mọi sai lệch, theo thứ tự thời gian; M1 không được sửa sau khi thấy kết quả trên fold test.
Bảy thay đổi xảy ra sau khi đã mở fold test ở E1 là bảy dòng cuối của bảng:

- bản sửa `render_report.py`, một lỗi code không làm đổi số nào;
- tiêu chí của danh sách ở mục 7.7, chọn sau khi thấy E1 và chỉ là phần trình bày (#19);
- việc để RQ4 cho bản sau (#21);
- run mô tả dữ liệu cho chương 06, không đọc kết quả của phương pháp nào (#22);
- amendment 3: bốn phân tích mô tả X1–X4 và một biến thể hậu nghiệm M1-out (X5), khám phá, đăng ký sau khi mở fold test (#24);
- việc mở rộng tiêu chí của mục 7.7 sang metric X, chọn sau khi thấy E3 và chỉ là phần trình bày;
- amendment 4: cách đọc G1 cho A_ngắn, đăng ký sau khi đã thấy số (#25).

Chương 10 phát biểu kết luận trong phạm vi các giới hạn trên.
