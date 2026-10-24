# Tóm tắt

Lỗi của coding agent có thể xảy ra từ giữa run.
Bài xét việc phát hiện online step `incorrect` đầu tiên τ do người gán của CodeTraceBench, với xác suất báo động giả (PFA) theo trọng số task trên run thành công không vượt α ở từng scaffold.
Detector M1 không gọi LLM: 49 feature từ ba kênh, gồm một kênh lint trên code agent ghi, chấm điểm bằng GBDT, cộng dồn bằng CUSUM, với ngưỡng split conformal.
Đánh giá có pre-registration trên 4 scaffold gồm so sánh với 5 baseline, ablation và chuyển scaffold.
Ở α = 0,1, phạm vi gộp, M1 có PFA 0,072 [0,055; 0,089] và tỷ lệ phát hiện 0,276 [0,238; 0,312] trên run thất bại có τ (CI 95%, có điều kiện theo fold).
M1 phát hiện nhiều hơn ba baseline với khác biệt có ý nghĩa, nhưng không phân biệt được với baseline đếm step và heuristic tỷ lệ chu trình (p Holm = 0,08998 với cả hai).
Ưu thế gộp so với monitor của Dubey đến chủ yếu từ một scaffold, và không có trên tập con `verified`.
Đảm bảo PFA chỉ đặt theo scaffold: trên task TerminalBench, PFA của M1 là 0,169.
Bỏ riêng từng kênh không làm tỷ lệ phát hiện thay đổi có ý nghĩa.
Ngưỡng mang từ scaffold khác cho PFA vượt α ở hai trong bốn scaffold đích khi α = 0,1; hiệu chỉnh lại trên scaffold đích đưa PFA trung bình về 0,072–0,097.
Báo động chủ yếu đến muộn so với τ; khi phát lại, độ trễ tính toán có p95 21,88 ms mỗi step.
Bài chưa tách việc phát hiện τ khỏi việc dự đoán run thất bại, và chưa so trực tiếp với monitor dùng đích kết cục run.

**Từ khóa:** coding agent; giám sát online; CUSUM; split conformal.
