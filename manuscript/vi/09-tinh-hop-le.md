# 9. Tính hợp lệ

Chương này nêu các mối đe dọa tới tính hợp lệ (threats to validity) theo bốn loại: internal, construct, external và conclusion validity.
Mỗi mục nêu đe dọa, cách bài đã giảm nếu có, và phần còn lại; chiều lệch chỉ được nêu khi đã có nguồn ghi.

## 9.1 Tính hợp lệ nội tại (internal validity)

Đe dọa ở đây là chênh lệch giữa các phương pháp đến từ cách tiến hành thực nghiệm.

- Mọi phương pháp, trừ B1′, dùng cùng thủ tục tune với tối đa 30 cấu hình và cùng tập hiệu chỉnh; B0, B1 và B4 dùng ít ngân sách hơn vì có ít hoặc không có tham số (mục 6.3).
- Điểm dừng (i) của P3 không kích hoạt ở seed 0, seed dùng để quyết định, nhưng kích hoạt ở ô B1 / mini-SWE-agent / α = 0,1 ở seed 1 và 2 (#17).
  Điểm dừng này chỉ bắt lỗi cài đặt thô: CI chỉ phản ánh biến thiên của nửa đo, cách chia hai nửa không lộ được vi phạm exchangeability, và ở α = 0,05 không kiểm được SWE-agent và Terminus2.
  Điểm dừng (ii) dùng mục tiêu tune của cấu hình được chọn cho M1, một ước lượng lạc quan, so với B0 và B1 không cần tune, nên chỉ là phép phủ quyết yếu.
- M1 ở outer 1 và 2, cùng M2, B0, B1, B2 và B4 ở mọi outer, cho cùng một mô hình qua 5 seed; ở các ô này, độ lệch chuẩn theo seed chỉ đến từ bước hiệu chỉnh.
- Các lần sửa code sau code review của P2 và P4, và runner của B3, đều xảy ra trước khi mở fold test (Bảng 4); lần sửa duy nhất sau đó nêu ở mục 9.5.
  Warm-up của B4 dùng nhãn quần thể để chọn trace của fold train.

## 9.2 Tính hợp lệ cấu trúc (construct validity)

Đe dọa ở đây là các đại lượng không đo đúng khái niệm cần đo.

- τ là định nghĩa vận hành (mục 4.2), và độ tin cậy của nó chưa được đo: theo tác giả CodeTracer, 15% trajectory được gán đôi, với κ = 0,73 trên nhãn error-critical step [@li2026codetracer, tr. 3]; 13/33 nhóm trajectory trùng được gán khác nhau (mục 6.1).
  Theo tác giả LongRCA Bench, trên một bộ nhãn bước khác, hai người gán chỉ khớp chính xác 40,3% về bước [@zhang2026longrca, tr. 4]; bài không đo độ khớp này cho τ.
  Các công trình khác đặt mốc lỗi khác: t_err của Failure as a Process không nhất thiết là lỗi đầu tiên [@zhao2026faap, tr. 4], và Traverse chỉ coi một bước là lỗi khi bước đó "sends the task away from any path that could still solve it" [@rahman2026traverse, tr. 7], vế mà định nghĩa `incorrect` trong prompt của CodeTracer không có (mục 2.3).
  Bài chưa đối chiếu τ với nhãn của Traverse, vì bộ dữ liệu này chưa có link công bố khi viết bài.
  Theo Executable Prefix Values, nhãn lỗi đầu tiên, do LLM hay do một người gán, nhiều khi không trùng bước mà xác suất thành công giảm [@shen2026prefixvalues, tr. 1, 5]; bài không đo độ lệch này cho τ.
  Phép ghép với nhãn của Failure as a Process chỉ kiểm khớp chỉ số step ở OpenHands (mục 8.3).
- Bài chưa đo giá trị của nhãn τ so với nhãn kết cục run (mục 3.5).
- Endpoint chính không phạt độ trễ: ở α = 0,1, phát hiện-trong-3 chỉ là 0,014–0,020 với M1, M2 và B0–B4 (mục 4.5, mục 8.1).
- Ràng buộc α chỉ đặt trên run S; báo sớm trên run F⁺ được báo riêng mà không bị ràng buộc (mục 4.4), và pre-registration không ghi lý do.
- PFA theo run được báo cáo nhưng không có đảm bảo; đại lượng được đảm bảo là PFA theo trọng số task (mục 4.3).
- F1 theo README có trần thấp (mục 7.5); A4 khác M1 cả ở phần chặn ±c, nên không tách riêng được phần cộng dồn (mục 6.4).
- Bài toán không thỏa các điều kiện của kết quả tối ưu cho CUSUM [@lorden1971; @moustakides1986] (mục 2.1), và ℓ_k chỉ xấp xỉ log tỷ số hợp lý (mục 5.3).
- Một phần tín hiệu của M1 gắn với độ dài run, và bài không đo khả năng phân biệt giữa các run của cùng một task, chỉ số mà Disentangling khuyến nghị [@esfandyaridoulabi2026disentangling, tr. 17] (mục 8.2).
  Tỷ lệ phát hiện tăng theo độ dài run có thể một phần vì run dài có nhiều step sau τ hơn để thống kê vượt ngưỡng; phân bố vị trí báo động cũng chịu ảnh hưởng của việc cộng dồn.
  Bài chưa tách được phần do tín hiệu và phần do các cơ chế này.
- B4 là bản cài lại và lệch số công bố; phép đối chiếu không có tiêu chí đạt, vì bài gốc thiếu công thức và bảng ánh xạ lệnh [@cho2026] (mục 6.3).
  B3 chạy code gốc của Dubey nhưng thiếu ba thành phần của telemetry đầy đủ: token-surprisal, log latency và kênh content-grounding g [@dubey2026, tr. 4].
  Theo tác giả, bỏ token-surprisal không đổi AUROC (+0,000), latency bị loại khỏi cấu hình phát hành, còn kênh g nâng tỷ lệ phát hiện lỗi nội dung, gộp các corpus, từ 0,28 lên 0,59 [@dubey2026, tr. 1, 5, 12]; vì vậy B3 có thể yếu hơn cấu hình mạnh nhất của tác giả.
- Feature được đo trên dữ liệu thiếu: không có exit code ở SWE-agent và Terminus2, không có toàn văn file sau khi sửa, và 12 feature để trống ở mini-SWE-agent (mục 5.2); quy tắc ảnh chụp màn hình của Terminus2 còn bỏ sót một phần lỗi mới (#15).

## 9.3 Tính hợp lệ ngoại tại (external validity)

Đe dọa ở đây là kết quả không khái quát ra ngoài dữ liệu và thiết lập của bài.

- Mọi kết quả lấy từ một dataset, CodeTraceBench, trên 4 scaffold (mục 6.1); dataset này không có harness Claude Code.
- Đảm bảo PFA chỉ phát biểu cho quần thể run được giữ, tức run aligned có ít nhất 5 step (mục 4.2).
  Lọc aligned bỏ 197 run mini-SWE-agent trên TB, đa số là run thất bại (mục 6.1); chia fold theo tên task bỏ sót task mang hai tên (mục 6.2).
- SWE-agent chỉ có 15 run F⁺ (15 task) và 94 run S, nên tỷ lệ phát hiện ở scaffold này chỉ có ý nghĩa mô tả.
- Ở RQ3, Terminus2 và SWE-agent chỉ có n = 20, và mô hình của RQ3 train trên ít dữ liệu hơn M1 chính (mục 7.3).
- Nhãn của Failure as a Process chỉ có ở phần TB (mục 6.6).
- Độ trễ tính toán chỉ đo cho M1, trên một laptop, bằng phát lại, chưa gồm adapter và hook; vì baseline không có số tài nguyên, đánh đổi giữa tỷ lệ phát hiện và chi phí tính chỉ có số của M1, và RQ4 để bản sau (mục 8.5).
- Bài chưa so trực tiếp với CURA, PrefixGuard hay EarlyEval [@kumar2026cura; @huang2026prefixguard; @shi2026earlyeval] (mục 3.5).

## 9.4 Tính hợp lệ của kết luận (conclusion validity)

Đe dọa ở đây là suy luận thống kê không đứng được.

- Kiểm định và CI của Δ có điều kiện theo 5 outer fold cố định, các mô hình đã train và các tập hiệu chỉnh (mục 6.7); CI Clopper–Pearson coi các run là độc lập, nên chỉ có ý nghĩa danh nghĩa.
- Đảm bảo PFA là đảm bảo biên theo scaffold, còn CI của PFA có điều kiện theo 5 tập hiệu chỉnh cố định, nên việc không ô nào bị gắn cờ không kiểm định được đảm bảo; exchangeability cũng không kiểm định được (mục 5.4).
  Đảm bảo này là hệ quả của bổ đề phân vị mẫu, không phải kết quả lý thuyết mới của bài.
- Tập hiệu chỉnh nhỏ làm coverage có điều kiện phân tán (mục 2.2); theo tác giả Doomed from the Start, recall thực đạt của cổng phân vị conformal khi đó dao động xuống dưới mục tiêu [@ruan2026doomed, tr. 11].
  SWE-agent chỉ có 15–23 task hiệu chỉnh mỗi fold; ở α = 0,05, scaffold này có h = +∞ ở outer 0–2, tức 15/200 ô của mỗi phương pháp, và ở các ô này không có báo động nào.
- Ở P3, 10 ô baseline có PFA điểm > α trên nửa đo (#17); theo #17, nếu PFA thật của các ô này cao hơn α thì baseline được lợi, không phải M1.
  Trên fold test, 9/56 ô có PFA điểm > α nhưng cận dưới CI không vượt α (mục 7.1).

## 9.5 Sai lệch so với pre-registration và thay đổi sau khi mở fold test

Bảng 4 (mục 6.9) liệt kê mọi sai lệch, theo thứ tự thời gian; không có amendment 3, và M1 không được sửa sau khi thấy kết quả trên fold test.
Ba thay đổi xảy ra sau khi đã mở fold test ở E1 là ba dòng cuối của bảng: bản sửa `render_report.py`, một lỗi code không làm đổi số nào; tiêu chí của danh sách ở mục 7.7, chọn sau khi thấy E1 và chỉ là phần trình bày (#19); và run mô tả dữ liệu cho chương 06, không đọc kết quả của phương pháp nào (#22).

Chương 10 phát biểu kết luận trong phạm vi các giới hạn trên.
