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
| Lead time | — | thời gian báo trước | Khoảng cách từ lúc báo động đến t_lock. Dữ liệu của Failure as a Process ghi mốc này ở trường `t_commit` (theo README của repo tác giả, chưa đối chiếu nguyên văn), nên các bảng của bài dùng tên t_commit |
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
| Log-likelihood ratio | LLR, ℓ_k | tỷ số log-likelihood | ℓ_k = clip(margin_k − logit π, −c, c), với margin_k = logit p_k và π = tỷ lệ step có y = 1 trong tập train của đúng lần fit đó (Phần B §3; design P3 D4). ℓ_k chỉ xấp xỉ LLR: bộ chấm điểm không được hiệu chỉnh xác suất và các step không độc lập |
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
| Channel | — | kênh | Nhóm feature theo nguồn tín hiệu: kênh artifact code (nhóm A-edit, A-test), kênh process, kênh bám yêu cầu (design P2 §2.3) |
| A-edit | — | nhóm A-edit | Nhóm feature của kênh artifact code, tính từ thao tác sửa file, gồm số lỗi ruff trên nội dung mới của file `.py`; 19 feature (design P2 §2.2–§2.3) |
| A-test | — | nhóm A-test | Nhóm feature của kênh artifact code, tính từ lần chạy test và dòng tổng kết của framework test; 8 feature (design P2 §2.3) |
| Action key | — | khóa action | `kind` cộng lệnh đã chuẩn hóa khoảng trắng cộng JSON của `args`; với `think` gồm cả `message`. Dùng để đếm action lặp (design P2 §2.1; #14) |
| Margin | margin_k | margin | Đầu ra của bộ chấm điểm trước hàm sigmoid; với GBDT binary là tổng giá trị lá, margin_k = logit p_k (design P3 D4) |
| Drift | δ | drift δ | Hằng số trừ ở mỗi step của CUSUM, W_k = max(0, W_{k−1} + ℓ_k − δ); δ ∈ {0; 0,5; 1} được tune (Phần B §3, phụ lục) |
| Clipping | c | chặn ±c | ℓ_k bị chặn trong [−c, c], giới hạn ảnh hưởng của một step lên CUSUM; c ∈ {3, ∞}, c = ∞ là không chặn (Phần B §3, phụ lục) |
| Step label | y | nhãn step | y = 1 khi run thuộc F⁺ và k ≥ τ, còn lại y = 0; run F⁰ không dùng khi train (Phần A §4; Phần B §2) |
| Parity | — | parity | Độ khớp giữa margin do `qcd/gbdt.py` (Python thuần) tính và margin của LightGBM trên cùng model; ngưỡng đặt trước 10⁻⁶ (design P3 D9) |
| Outer fold | k | outer fold | Một trong 5 fold chia theo task, fold(task) = sha256(`task_name`) mod 5. Với fold test k: fold hiệu chỉnh là (k+1) mod 5, 3 fold còn lại để train (Phần A §6; Phần B §2) |
| Inner CV | — | inner CV | Kiểm định chéo trong 3 fold train: lần lượt để riêng từng fold làm validation; dùng để tune (Phần B §2, §4) |
| Ablation | A1–A4 | ablation | Biến thể của M1 bỏ một kênh feature (A1–A3) hoặc bỏ phần cộng dồn của CUSUM (A4); dùng cho RQ1 (Phần B §7) |
| Sign-flip permutation test | — | kiểm định hoán vị đổi dấu | Đổi dấu ngẫu nhiên tổng chênh lệch D_t của từng task, 100.000 lần; p hai phía (Phần B §6) |
| Holm correction | — | hiệu chỉnh Holm | Hiệu chỉnh p cho nhiều so sánh trong một họ kiểm định (Phần B §6) |
| Task-cluster bootstrap | — | bootstrap theo cụm task | Rút lại có hoàn lại các task, không phải các run, để lấy CI 95% percentile (Phần B §5–§6; amendment 2 E1) |
| Amendment | — | amendment | Văn bản bổ sung pre-registration sau khi chốt, ghi ngày, lý do và đã thấy kết quả nào (Phần B §10) |
| Leave-one-scaffold-out | — | leave-one-scaffold-out | Thiết lập của RQ3: train trên 3 scaffold nguồn, test trên scaffold đích (Phần B §7) |
| G3 scope | — | phạm vi G3 | Các scaffold đạt ngưỡng G3 (≥ 0,90 thao tác ghi `.py` tái dựng được nội dung): OpenHands, SWE-agent, Terminus2 (Phần A §9; #11; amendment 2 E2.2) |
| Oracle threshold | — | ngưỡng oracle | Ngưỡng đặt trên run S của chính fold test để PFA khớp mức đích; chỉ mô tả, không triển khai được (amendment 2 E10) |
| Stopping rule | — | điểm dừng | Điều kiện đăng ký trước để dừng và debug ở P3: (i) PFA trên nửa đo của fold hiệu chỉnh; (ii) mục tiêu tune của M1 không hơn B0, B1 (Phần B §9; amendment 1 E1) |
| Matched-PFA comparison | — | phát hiện ở PFA khớp nhau | So tỷ lệ phát hiện khi ngưỡng của mỗi phương pháp là ngưỡng oracle cho PFA theo trọng số task ≤ β trên run S của fold test; chỉ mô tả (amendment 2 E10) |
| Reference expectation | e | kỳ vọng tham chiếu | Trung bình qua 5 outer fold của 1 − r/(n+1), trọng số là số task test có run S; bằng 0 khi h = +∞ (amendment 2 E8) |
| Significance rule | — | khác biệt có ý nghĩa | Chỉ dùng khi p sau hiệu chỉnh Holm trong họ kiểm định nhỏ hơn 0,05; CI chỉ dùng để báo độ lớn (Phần B §6) |
| F1 ceiling | — | trần F1 | F1 lớn nhất có thể đạt khi tập dự đoán là {τ̂}: tỷ lệ run có G khác rỗng (trần đăng ký) và trung bình của 2/(\|G\| + 1) (trần chặt) (amendment 2 E3.5) |
| Learn-then-Test | LTT | Learn-then-Test | Chọn ngưỡng bằng một chuỗi kiểm định giả thuyết trên tập hiệu chỉnh, cho đảm bảo dạng Pr(FPR ≤ α) ≥ 1 − δ; cách đặt ngưỡng của CURA (2608.27808), chương 03 — chưa xác minh |
| PAC guarantee | (α, δ) | đảm bảo dạng PAC | Với xác suất ít nhất 1 − δ theo phép rút tập hiệu chỉnh, đại lượng cần kiểm soát không vượt α; khác đảm bảo biên của split conformal (mục 5.4) |
| E-process | — | e-process | Quá trình không âm có kỳ vọng không vượt 1 dưới H₀ tại mọi thời điểm dừng; kèm bất đẳng thức Ville cho ngưỡng 1/α đúng ở mọi thời điểm |
| Anytime-valid | — | anytime-valid (đúng ở mọi thời điểm) | Đảm bảo vẫn đúng dù thời điểm dừng được chọn tùy ý |
| Prefix | — | prefix | Các bước 1..k của một run; detector online chỉ thấy prefix |
| Process reward model | PRM | process reward model (PRM) | Mô hình chấm điểm từng bước hoặc từng đoạn của trajectory |
| Point of no return | t_pnr | điểm không quay lại | Theo Executable Prefix Values (2610.17633): bước sớm nhất mà xác suất thành công khi chạy tiếp được chứng nhận thấp hơn một ngưỡng nhỏ — chưa xác minh |
| Monitor | — | monitor | Mô hình hoặc quy tắc chấm điểm prefix khi run đang chạy và có thể báo động |
| Verifier | — | verifier | Mô hình chấm chất lượng prefix của trajectory, như LLM làm giám khảo hoặc PRM (E-valuator, 2512.03109) |
| Executor | — | executor | Model sinh hành động của agent trong một scaffold (cách gọi của StopLoss, 2610.25525) |
| Hidden state | — | trạng thái ẩn (hidden state) | Vector kích hoạt bên trong LLM; cần quyền truy cập mô hình |
| Log-prob | — | log-prob | Logarit xác suất của token do LLM sinh ra |
| Readout | — | readout | Lớp đầu ra được fit trên một ánh xạ feature cố định (Dubey, 2608.02464) |
| AUROC | — | AUROC | Diện tích dưới đường ROC |
| Conformal risk control | CRC | conformal risk control | Chọn ngưỡng sao cho rủi ro (kỳ vọng của hàm mất mát) của điểm mới không vượt mức đích, tính trung bình theo phép rút tập hiệu chỉnh; dùng trong Schirmer et al. (2607.02510), chương 03 — chưa xác minh |
| Regime | — | regime | Cấu hình chạy của pipeline CURA, ví dụ đổi model planner (2608.27808), chương 03 |
| Probe | — | probe | Bộ phân loại nhỏ (thường tuyến tính) đọc trạng thái ẩn của LLM |
| Horizon | H | horizon | Số bước nhìn trước của nhãn cảnh báo "thất bại trong H bước tới" (PrefixGuard, 2605.06455) |
| Policy | — | policy | Model điều khiển hành động của agent (cách gọi của Fail-Fast, 2608.03222) |
| Coverage | — | coverage | Xác suất tập dự đoán của conformal prediction chứa giá trị đúng |
| Precision | — | precision | Tỷ lệ dự đoán dương là đúng |
| Split conformal | — | split conformal | Chia dữ liệu thành phần fit mô hình và phần hiệu chỉnh; ngưỡng là giá trị nhỏ thứ ⌈(n+1)(1−α)⌉ của điểm hiệu chỉnh, bằng +∞ khi bậc này vượt n (Angelopoulos và Bates, Theorem 1; Lei et al. 2018, eq. (2)) — chưa xác minh |
| Exchangeability | — | exchangeable (hoán đổi được) | Phân phối đồng thời không đổi khi hoán vị các biến; điều kiện của bổ đề phân vị mẫu (Lei et al. 2018). Trong bài, đơn vị exchangeable là run (qua max_k s_k), không phải step |
| Inductive conformal | — | inductive conformal | Tên trong tài liệu dự đoán online của ý tưởng split conformal (Papadopoulos et al. 2002; Vovk et al. 2005), theo Lei et al. 2018 — chưa xác minh |
| Stopping time | N | thời điểm dừng (stopping time) | Thời điểm báo động của một quy tắc phát hiện; quyết định dừng tại n chỉ dựa vào quan sát tới n. Khác "Stopping rule" (điểm dừng đăng ký trước của P3) |
| Outlier detection | — | phát hiện outlier | Hiệu chỉnh trên dữ liệu sạch, báo outlier khi điểm vượt ngưỡng; xác suất báo nhầm một điểm sạch ≤ α (Angelopoulos và Bates §4.4) — chưa xác minh |
| Density ratio | — | tỷ số mật độ | f₁/f₀; log của tỷ số này là LLR. Dùng khi mô tả E-valuator (chương 02, 03) |
| Hyvärinen score | S_H | Hyvärinen score | Điểm của một quan sát theo một mô hình, tính từ gradient và Laplacian của log mật độ; không cần hằng số chuẩn hóa. Score-based CUSUM thay LLR bằng hiệu hai điểm này (Wu et al., arXiv 2302.00250) — chưa xác minh |
| Conformal p-value | p_n | p-value conformal | Hạng chuẩn hóa, có phá thế hòa ngẫu nhiên, của điểm nonconformity của quan sát mới so với các điểm trước đó; dưới i.i.d., các p-value độc lập và phân phối đều trên [0, 1] (Volkhonskiy et al. 2017, Theorem 1) — chưa xác minh |
| Betting function | g_n | betting function | Hàm của p-value có tích phân trên [0, 1] bằng 1; conformal martingale là tích các giá trị của nó (Volkhonskiy et al. 2017, eq. (3)) — chưa xác minh |
| Conformal martingale | S_n | conformal martingale | Martingale dựng từ p-value conformal qua betting function; theo bất đẳng thức Ville, P(∃n: S_n ≥ C) ≤ 1/C dưới mọi phân phối exchangeable (Volkhonskiy et al. 2017) — chưa xác minh |
| Operating point | — | điểm vận hành | Cặp (PFA, tỷ lệ phát hiện) mà một ngưỡng tạo ra; trong bài, ngưỡng đặt theo α (mục 8.5) |
| Sensitivity analysis | — | phân tích độ nhạy | Mười phân tích đăng ký trước ở Phần B §8, gọi theo số thứ tự (ví dụ độ nhạy 5a); kết quả ở phụ lục, bàn ở mục 8.2, 8.3 |
| Latency | — | độ trễ tính toán | Thời gian tính mỗi step của detector, đo bằng phát lại (mục 6.8, 7.6). Luôn viết đủ "độ trễ tính toán"; "độ trễ" không kèm định ngữ là độ trễ phát hiện a − τ |
| Prefix monitor | — | prefix monitor | Monitor chỉ đọc t step đầu của trajectory và trả lời ở từng điểm cắt; ở Failure as a Process là một LLM (mục 3.1, 8.4) |
| Threats to validity | — | mối đe dọa tới tính hợp lệ | Các yếu tố có thể làm kết quả sai lệch hoặc không khái quát được; chương 09 xếp theo bốn loại ở bốn dòng dưới |
| Internal validity | — | tính hợp lệ nội tại (internal validity) | Chênh lệch đo được đến từ phương pháp hay từ cách tiến hành thực nghiệm (mục 9.1) |
| Construct validity | — | tính hợp lệ cấu trúc (construct validity) | Đại lượng đo có đúng khái niệm cần đo không: τ, phát hiện, báo động giả, tín hiệu đầu vào (mục 9.2) |
| External validity | — | tính hợp lệ ngoại tại (external validity) | Kết quả có khái quát ra ngoài dữ liệu và thiết lập của bài không (mục 9.3) |
| Conclusion validity | — | tính hợp lệ của kết luận (conclusion validity) | Suy luận thống kê có đứng được không (mục 9.4) |
| Declarations | — | khai báo | Phần cuối của bài: dùng AI, dữ liệu, code, tài trợ, xung đột lợi ích, đóng góp của tác giả, đạo đức (chương 11); Springer gọi chung là Declarations |
| Funding | — | tài trợ | Nguồn kinh phí của nghiên cứu (chương 11) |
| Competing interests | — | xung đột lợi ích | Lợi ích trực tiếp hay gián tiếp liên quan tới bài (chương 11) |
| Data availability | — | khai báo dữ liệu | Cách truy cập dữ liệu mà kết quả của bài dựa vào (chương 11) |
| Code availability | — | khai báo code | Cách truy cập code mà kết quả của bài dựa vào (chương 11) |
| Author contributions | — | đóng góp của tác giả | Phần việc của từng tác giả (chương 11) |
| Ethics approval | — | phê duyệt đạo đức | Phê duyệt của hội đồng đạo đức khi nghiên cứu có người hay động vật tham gia (chương 11) |
| Observable floor | — | sàn quan sát được | t_surface − t_err trên run thất bại ghép được với Failure as a Process và có cả hai trường; không phụ thuộc phương pháp, dùng để đặt độ trễ theo τ′ vào bối cảnh (độ nhạy 7; thiết kế P4, P4-D13) |
| Tertile | q1, q2 | tam phân vị | Hai ngưỡng độ dài tính một lần trên mọi run F⁺ được giữ; ba nhóm là T ≤ q1, q1 < T ≤ q2, T > q2 (độ nhạy 5b; amendment 2 E5.4) |
| Ruff fragment probe | — | phép thử ruff trên đoạn code | Phép thử không dùng nhãn, chọn các mã ruff không tin được trên đoạn code (thiết kế P2 §2.4; phụ lục A.3). Khác với probe đọc trạng thái ẩn của LLM ở dòng "Probe" |
| Error signature | — | chữ ký lỗi | Dòng cuối của observation khớp mẫu lỗi (với traceback là dòng exception), mỗi dãy chữ số thay bằng 0, cắt còn 200 ký tự; dùng để đếm lỗi lặp (thiết kế P2 §2.1) |
| Abstract state | — | trạng thái trừu tượng | `kind` cộng đầu lệnh: chương trình chạy đầu tiên với shell, python, input; basename của path với edit, view. Dùng cho tỷ lệ chu trình của kênh process (thiết kế P2 §2.1) |
| Activity symbol | — | ký hiệu activity | Một trong 6 nhóm mà B4 gán cho mỗi step: edit, search, navigate, submit, assistant, execute (thiết kế P2 §4.4) |
| Echo state network | ESN | giữ nguyên "ESN" | Mạng hồi quy có reservoir cố định, chỉ học lớp đọc; là lõi monitor của Dubey (B3) |
| Maximum likelihood estimate | MLE | ước lượng hợp lý cực đại (MLE) | Dùng cho p1 của B2: tỷ lệ lỗi trên các step sau thay đổi của tập train (thiết kế P2 §4.2) |
| Condensation (OpenHands) | — | giữ nguyên "condensation" | Loại sự kiện của OpenHands mà luật 5 của StuckDetector dựa vào; chuỗi step của đề tài không có loại sự kiện này (thiết kế P2 §4.1) |
| One-hot | — | one-hot | Mã hóa một biến phân loại thành các cờ 0/1, mỗi giá trị một cờ (`p_kind_*`; kênh m của Dubey) |
| Dedent | — | dedent | Bỏ phần thụt lề chung của mọi dòng trước khi chạy ruff trên đoạn code (`textwrap.dedent`; thiết kế P2 §2.4) |
| Hash embedding | — | embedding hash | Theo Dubey (arXiv 2608.02464), chưa xác minh: vector tất định từ các char-3-gram được băm, không dùng model; là kênh e của B3 |
| Detection delay | a − τ | độ trễ phát hiện; gọi tắt "độ trễ" | Số step từ τ tới báo động trên run phát hiện; khác độ trễ tính toán (mục 4.4) |
| Step-level annotation | — | nhãn theo step | Nhãn `incorrect`, `unuseful` mà CodeTraceBench gán cho từng step; khác "nhãn step" y dùng để train (mục 2.3) |
| Pooled scope | — | phạm vi gộp | Mọi run của 4 scaffold; endpoint chính đo ở phạm vi này (mục 4.5) |
| Recalibration | — | hiệu chỉnh lại | Đặt lại ngưỡng split conformal trên run S của scaffold đích, không train lại mô hình (RQ3, mục 6.5) |
| Adapter | — | adapter | Code đổi trajectory của một scaffold, hay đầu vào của một baseline, sang định dạng mà pipeline dùng (phụ lục A.1, B.1) |
| Episode (Terminus2) | — | episode | Một lượt của Terminus2: một response chứa một lô lệnh, cùng màn hình trả về sau lô đó (phụ lục A.1) |
| Content grounding (Dubey) | g | kênh content-grounding | Theo Dubey (arXiv 2608.02464), chưa xác minh: 9 chiều về mức bám nội dung, thêm ở bản v4 của monitor; B3 không dùng (mục 9.2) |
| Token surprisal (Dubey) | u | token-surprisal | Theo Dubey, chưa xác minh: các đại lượng tính từ log-prob token của LLM agent; B3 không dùng vì trace không có log-prob |
| Telemetry | — | telemetry | Các tín hiệu mà monitor đọc từ mỗi bước của agent; ở Dubey gồm embedding văn bản, token-surprisal, hành động, latency và cờ lỗi |
| Gate (Doomed from the Start) | — | cổng | Điểm quyết định dừng hay chạy tiếp ở một vòng đầu của episode (mục 3.2) |
| Lint | — | lint | Phân tích tĩnh mã nguồn để tìm lỗi cú pháp, lỗi logic đơn giản và mẫu không an toàn; ở bài là ruff với nhóm luật E9, F, S (mục 5.2) |
| Finite-state machine | FSM | máy trạng thái hữu hạn (FSM) | Ở Cho et al.: dựng từ trace, mỗi trạng thái ứng với một activity; B4 dùng tỷ lệ chu trình trên chuỗi activity (mục 6.3) |
| Warm-up | w | giai đoạn khởi động | Số step đầu mà B4 chưa báo động: w = ⌈0,1 × độ dài trung bình của trace train⌉ (phụ lục B.1) |
| In-sample threshold | — | ngưỡng trong mẫu | Ngưỡng dùng khi tune: cặp nhỏ thứ ⌈0,9·n⌉ của mọi run S trong fold validation, không có đảm bảo (mục 6.3) |
| Gradient-boosted decision trees | GBDT | GBDT (cây quyết định tăng cường gradient) | Bộ chấm điểm của M1, cài bằng LightGBM (mục 5.3) |
| Detector | — | detector | Thủ tục online gồm thống kê theo step và ngưỡng, cho báo động đầu tiên a (mục 4.3) |
| Error-critical step | — | error-critical step | Theo CodeTracer: "the earliest decision that triggers the downstream cascade"; khác τ của bài (mục 4.2) |
| Interquartile range | IQR | khoảng tứ phân vị (IQR) | Hiệu giữa phân vị 75 và phân vị 25 |
