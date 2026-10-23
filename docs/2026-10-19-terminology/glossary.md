# Glossary thuật ngữ

Quy ước: giữ thuật ngữ tiếng Anh, lần đầu xuất hiện trong mỗi mục kèm giải thích tiếng Việt. Thêm thuật ngữ mới vào bảng trước khi dùng trong bản thảo.

| Thuật ngữ (EN) | Ký hiệu | Cách dùng tiếng Việt | Ghi chú |
|---|---|---|---|
| Quickest change detection | QCD | phát hiện thay đổi nhanh nhất | Bài toán tìm điểm thay đổi online với độ trễ nhỏ nhất dưới ràng buộc báo động giả |
| Change point / onset | τ | điểm thay đổi | Trong đề tài: bước `incorrect` đầu tiên của CodeTraceBench (pre-registration Phần A §3, #11). Đây là định nghĩa vận hành, không phải "error-critical step" của CodeTracer. t_err của Failure as a Process chỉ dùng cho phân tích độ nhạy. |
| Cumulative sum | CUSUM | giữ nguyên "CUSUM" | Thủ tục Page (1954) |
| Shiryaev–Roberts | SR | giữ nguyên | |
| Average run length | ARL | độ dài chạy trung bình | ARL₀: dưới H₀ (đo báo động giả) |
| Expected detection delay | EDD | độ trễ phát hiện kỳ vọng | Trong bài: phân bố thực nghiệm của a − τ trên run phát hiện, báo trung vị, trung bình và IQR (Phần B §5); không phải độ trễ kỳ vọng theo các tiêu chí cổ điển |
| Probability of false alarm | PFA | xác suất báo động giả | Trong bài: PFA theo run và PFA theo trọng số task, đo trên run S (Phần B §5) |
| False alarm | — | báo động giả | |
| Harness | — | giữ nguyên "harness" | Lớp điều phối chạy agent (vòng lặp tool call, hook) |
| Coding agent | — | coding agent / agent lập trình | |
| Trajectory | — | trajectory (chuỗi hành động) | |
| Session | — | session (phiên làm việc) | Với dữ liệu CodeTraceBench, bài dùng "run" |
| Tool call | — | tool call (lời gọi công cụ) | |
| Decisive error | t_err | lỗi quyết định | Theo Failure as a Process (2607.09510) — chưa xác minh |
| Lock-in | t_lock | điểm không cứu được | Theo Failure as a Process (2607.09510) — chưa xác minh |
| Lead time | — | thời gian báo trước | Khoảng cách từ lúc báo động đến t_lock |
| Conformal calibration | — | hiệu chỉnh conformal | |
| Calibration bank | — | tập hiệu chỉnh | Run S của một scaffold trong fold hiệu chỉnh, mỗi task rút 1 run; dùng để đặt ngưỡng (Phần B §3) |
| Pushback | — | phản đối của user | Theo SWE-chat (2604.20779) |
| Code survival rate | — | tỷ lệ sống sót của code | Theo SWE-chat (2604.20779) |
| Self-overwrite | — | agent tự ghi đè | Theo SWE-chat (2604.20779) |
| LLM-as-a-judge | — | LLM làm giám khảo | |
| Distillation | — | chưng cất mô hình (distillation) | Teacher → student |
| Baseline | — | baseline (phương pháp đối chứng) | |
| Detection rate | — | tỷ lệ phát hiện | Theo nghĩa chặt: tỷ lệ run F⁺ có báo động đầu tiên ở bước ≥ τ (Phần B §5) |
| Premature alarm | — | báo sớm | Báo động đầu tiên trên run F⁺ xảy ra trước τ; báo cáo riêng, không tính là phát hiện |
| Change-point estimate | τ̂ | ước lượng điểm thay đổi | Chỉ có ở detector dạng CUSUM (M1, M2, B2, B3): bước ngay sau lần cuối thống kê bằng 0 trước báo động. Detector khác không có τ̂ (Phần B §5; design P2 §3) |
| Step scorer | — | bộ chấm điểm step | Mô hình (GBDT/LR) cho xác suất một step thuộc giai đoạn sau thay đổi |
| Log-likelihood ratio | LLR, ℓ_k | tỷ số log-likelihood | ℓ_k = logit(p_k) − logit(π), π = tỷ lệ step sau thay đổi trong tập train |
| StuckDetector | — | giữ nguyên "StuckDetector" | Bộ luật phát hiện vòng lặp của OpenHands, dùng làm baseline luật cố định |
| Cycle rate | — | tỷ lệ chu trình | Theo Cho et al. (arXiv 2608.23670), chưa xác minh. Bài gốc không cho công thức; đề tài dùng 1 − u_k/k |
| Run | — | run | Một trajectory duy nhất: một lần một agent (scaffold cộng model) giải một task, ứng với một dòng manifest split `full` của CodeTraceBench; các dòng có file trajectory giống hệt nhau tính là một run (Phần A §1; amendment 1 của Phần A, D2) |
| Task | — | task | Bài toán agent phải giải, xác định bằng `task_name`; một task có thể có nhiều run. Fold chia theo task (Phần A §6) |
| Scaffold | — | scaffold | Chương trình điều phối agent quanh model. CodeTraceBench có 4 scaffold: mini-SWE-agent, SWE-agent, Terminus2, OpenHands (Phần A §2) |
| Step | k, T | step (bước) | Một hành động của agent cùng observation môi trường trả về; đánh số 1..T theo thứ tự trong trajectory (Phần A §2) |
| Aligned | — | aligned | Run có số step tái dựng từ artifact bằng `step_count` của manifest; chỉ run aligned được dùng (Phần A §2) |
| Populations | S, S0, F⁺, F⁰ | quần thể run | S: `solved` = True; S0: run S không có bước `incorrect`; F⁺: `solved` = False, có ít nhất một bước `incorrect`; F⁰: `solved` = False, không có bước `incorrect` (Phần A §4) |
| Missed detection | — | bỏ lỡ | Run F⁺ không có báo động (Phần B §5) |
| Detection within d | — | phát hiện-trong-d | Tỷ lệ run F⁺ có τ ≤ a ≤ τ + d, d ∈ {0, 1, 3, 5, 10}; mẫu số là mọi run F⁺ (Phần B §5) |
| Per-run PFA | — | PFA theo run | Tỷ lệ run S có báo động (metric #8; Phần B §5). Không có đảm bảo |
| Task-weighted PFA | — | PFA theo trọng số task | Trung bình, qua các task có run S, của tỷ lệ run S có báo động trong task. Đại lượng được đảm bảo ≤ α theo từng scaffold (Phần B §5; design P2 §3) |
| Marginal guarantee | — | đảm bảo biên | Đảm bảo tính trung bình cả trên phép rút tập hiệu chỉnh, không phải cho một tập hiệu chỉnh cố định (design P2 §3; amendment 2 của Phần B, E8) |
| Randomized tie-breaking | U | phá thế hòa ngẫu nhiên | Mỗi run nhận U ~ Uniform(0, 1) theo (seed, run); so cặp (s_k, U) với (h, u_h) theo thứ tự từ điển (Phần B §3; design P2 §3) |
| Localization | — | định vị | Độ gần của τ̂ với τ hoặc với tập bước `incorrect` G, trên run phát hiện; chỉ cho detector dạng CUSUM (Phần B §5) |
| Primary endpoint | — | endpoint chính | Tỷ lệ phát hiện gộp mọi scaffold ở α = 0,1, so M1 với từng baseline B0–B4 (Phần B §6) |
