# Tóm tắt

Bài xét phát hiện online step `incorrect` đầu tiên τ của coding agent, do người gán trong CodeTraceBench, với xác suất báo động giả (PFA) theo trọng số task trên run thành công không vượt α ở từng scaffold.
Detector M1 không gọi LLM: 49 feature từ ba kênh, gồm lint trên code agent ghi; chấm điểm GBDT, cộng dồn CUSUM, ngưỡng split conformal.
Đánh giá có pre-registration, trên 4 scaffold.
Ở α = 0,1, phạm vi gộp, M1 có PFA 0,072 [0,055; 0,089] và tỷ lệ phát hiện 0,276 [0,238; 0,312] trên run thất bại có τ (CI 95%).
M1 phát hiện nhiều hơn ba baseline với khác biệt có ý nghĩa, nhưng không phân biệt được với baseline đếm step và heuristic tỷ lệ chu trình (p Holm = 0,08998 với cả hai).
Chênh lệch gộp với monitor của Dubey chủ yếu từ một scaffold, và không có trên tập con `verified`.
Đảm bảo PFA chỉ theo scaffold: trên task TerminalBench, PFA của M1 là 0,169.
Bỏ riêng từng kênh không làm tỷ lệ phát hiện thay đổi có ý nghĩa.
Ngưỡng từ scaffold khác cho PFA vượt α ở hai trong bốn scaffold đích khi α = 0,1; hiệu chỉnh lại đưa PFA trung bình về 0,072–0,097.
Báo động chủ yếu đến muộn so với τ; khi phát lại, độ trễ tính toán có p95 21,88 ms mỗi step.
Phân tích khám phá, đăng ký sau khi mở fold test, không tách được thay đổi tại τ khỏi xu hướng của điểm trong run thất bại; hiệu tỷ lệ phát hiện M1 − biến thể train bằng nhãn kết cục run, 0,013 [−0,008; 0,033] ở α = 0,1, không quy riêng được cho nhãn τ vì so sánh nghiêng về M1 theo cấu tạo.

**Từ khóa:** coding agent; giám sát online; CUSUM; split conformal.
