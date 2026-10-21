# Glossary thuật ngữ

Quy ước: giữ thuật ngữ tiếng Anh, lần đầu xuất hiện trong mỗi mục kèm giải thích tiếng Việt. Thêm thuật ngữ mới vào bảng trước khi dùng trong bản thảo.

| Thuật ngữ (EN) | Ký hiệu | Cách dùng tiếng Việt | Ghi chú |
|---|---|---|---|
| Quickest change detection | QCD | phát hiện thay đổi nhanh nhất | Bài toán tìm điểm thay đổi online với độ trễ nhỏ nhất dưới ràng buộc báo động giả |
| Change point / onset | τ | điểm thay đổi | Trong đề tài: bước `incorrect` đầu tiên của CodeTraceBench (pre-registration Phần A §3, #11). Đây là định nghĩa vận hành, không phải "error-critical step" của CodeTracer. t_err của Failure as a Process chỉ dùng cho phân tích độ nhạy. |
| Cumulative sum | CUSUM | giữ nguyên "CUSUM" | Thủ tục Page (1954) |
| Shiryaev–Roberts | SR | giữ nguyên | |
| Average run length | ARL | độ dài chạy trung bình | ARL₀: dưới H₀ (đo báo động giả) |
| Expected detection delay | EDD | độ trễ phát hiện kỳ vọng | |
| Probability of false alarm | PFA | xác suất báo động giả | Đề xuất dùng theo từng session |
| False alarm | — | báo động giả | |
| Harness | — | giữ nguyên "harness" | Lớp điều phối chạy agent (vòng lặp tool call, hook) |
| Coding agent | — | coding agent / agent lập trình | |
| Trajectory | — | trajectory (chuỗi hành động) | |
| Session | — | session (phiên làm việc) | |
| Tool call | — | tool call (lời gọi công cụ) | |
| Decisive error | t_err | lỗi quyết định | Theo Failure as a Process (2607.09510) — chưa xác minh |
| Lock-in | t_lock | điểm không cứu được | Theo Failure as a Process (2607.09510) — chưa xác minh |
| Lead time | — | thời gian báo trước | Khoảng cách từ lúc báo động đến t_lock |
| Conformal calibration | — | hiệu chỉnh conformal | |
| Calibration bank | — | tập hiệu chỉnh | Tập session "khỏe" dùng để đặt ngưỡng |
| Pushback | — | phản đối của user | Theo SWE-chat (2604.20779) |
| Code survival rate | — | tỷ lệ sống sót của code | Theo SWE-chat (2604.20779) |
| Self-overwrite | — | agent tự ghi đè | Theo SWE-chat (2604.20779) |
| LLM-as-a-judge | — | LLM làm giám khảo | |
| Distillation | — | chưng cất mô hình (distillation) | Teacher → student |
| Baseline | — | baseline (phương pháp đối chứng) | |
| Detection rate | — | tỷ lệ phát hiện | Theo nghĩa chặt: tỷ lệ run F⁺ có báo động đầu tiên ở bước ≥ τ (Phần B §5) |
| Premature alarm | — | báo sớm | Báo động đầu tiên trên run F⁺ xảy ra trước τ; báo cáo riêng, không tính là phát hiện |
| Change-point estimate | τ̂ | ước lượng điểm thay đổi | Detector dạng CUSUM: bước ngay sau lần cuối thống kê bằng 0 trước báo động. Detector khác: chính bước báo động |
| Step scorer | — | bộ chấm điểm step | Mô hình (GBDT/LR) cho xác suất một step thuộc giai đoạn sau thay đổi |
| Log-likelihood ratio | LLR, ℓ_k | tỷ số log-likelihood | ℓ_k = logit(p_k) − logit(π), π = tỷ lệ step sau thay đổi trong tập train |
| StuckDetector | — | giữ nguyên "StuckDetector" | Bộ luật phát hiện vòng lặp của OpenHands, dùng làm baseline luật cố định |
| Cycle rate | — | tỷ lệ chu trình | Theo Cho et al. (arXiv 2608.23670), chưa xác minh. Bài gốc không cho công thức; đề tài dùng 1 − u_k/k |
