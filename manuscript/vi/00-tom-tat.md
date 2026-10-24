# Tóm tắt

Coding agent chạy nhiều step trong harness; lỗi có thể xảy ra từ giữa run.
Bài xét việc phát hiện online step `incorrect` đầu tiên τ do người gán của CodeTraceBench, với xác suất báo động giả (PFA) theo trọng số task trên run thành công không vượt α ở từng scaffold.
Detector M1 không gọi LLM: 49 feature từ ba kênh, gồm một kênh lấy từ mã nguồn agent sinh ra, được chấm điểm bằng GBDT và cộng dồn bằng CUSUM, với ngưỡng split conformal theo scaffold.
Đánh giá có pre-registration trên 4 scaffold so M1 với 5 baseline, với các ablation, và khi chuyển scaffold.
Ở α = 0,1, M1 có PFA 0,072 [0,055; 0,089] và tỷ lệ phát hiện 0,276 [0,238; 0,312] trên run thất bại có τ (CI 95%).
M1 phát hiện nhiều hơn ba baseline với khác biệt có ý nghĩa, nhưng không phân biệt được với baseline đếm step và baseline tỷ lệ chu trình (p Holm = 0,08998 với cả hai).
Bỏ riêng từng kênh không làm tỷ lệ phát hiện thay đổi có ý nghĩa; so với biến thể bỏ phần cộng dồn, M1 phát hiện nhiều hơn với khác biệt có ý nghĩa ở α = 0,05 nhưng không ở α = 0,1.
Ngưỡng mang từ scaffold khác không giữ được PFA quanh α ở ba trong bốn scaffold đích khi α = 0,1; hiệu chỉnh lại trên scaffold đích đưa PFA trung bình về 0,072–0,097.
Báo động chủ yếu đến muộn so với τ; độ trễ tính toán có p95 21,88 ms mỗi step.
Bài chưa so trực tiếp với các detector online gần đây có đích suy từ kết cục run, và chưa đo giá trị của τ so với nhãn kết cục run.

**Từ khóa:** coding agent; phát hiện thay đổi nhanh nhất; CUSUM; split conformal.
