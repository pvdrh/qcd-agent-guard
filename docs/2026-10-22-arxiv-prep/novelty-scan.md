# Quét tài liệu mới trước khi chuẩn bị arXiv (2026-10-22)

- **Mục đích:** trước khi viết phần đóng góp của bản arXiv v1 (#6, #20), kiểm xem có công trình mới làm trùng hướng không.
  - Khảo cứu cũ `docs/2026-10-19-qcd-related-work/related-work.md` chủ yếu đọc qua abstract.
  - Chính file đó ghi rằng kết luận về khoảng trống chỉ có giá trị sau khi đọc full text.
- **Cách làm:**
  - Một subagent dùng skill `academic-research-skills:deep-research`, chế độ three-way-scan.
  - 59 lượt gọi web (WebSearch, WebFetch), ngày 2026-10-22.
  - Chỉ ghi những công trình đã mở trang trong phiên.
- **Độ tin cậy:**
  - Mọi citation dưới đây **chưa xác minh** (CLAUDE.md §1) cho tới khi user tự tra.
  - Số liệu lấy qua WebFetch, tức một mô hình nhỏ tóm tắt trang, nên có thể chép sai. Phải đối chiếu PDF trước khi đưa vào bài.
  - "Toàn văn" nghĩa là đã truy vấn bản HTML đầy đủ, không phải đọc từng dòng.
  - Claude đã mở lại trang abstract của 3 bài mức cao (2605.06455, 2608.27808, 2609.02783): tiêu đề, tác giả, ngày và ý chính khớp với bảng.
  - Riêng PrefixGuard: abstract không nhắc conformal hay TerminalBench. Hai chi tiết này lấy từ toàn văn v2 và chưa được kiểm lại.

## 1. Đóng góp dùng để đối chiếu

- (P1) Phát hiện online, chỉ nhìn phần run đã diễn ra, bước lỗi đầu tiên τ của run coding agent, trên CodeTraceBench (nhãn bước do người gán), 4 scaffold.
- (P2) Không gọi LLM lúc chạy: 49 feature rẻ từ 3 kênh (artifact code qua ruff, process, bám yêu cầu) → bộ chấm điểm GBDT → LLR → CUSUM.
- (P3) Ngưỡng split-conformal theo từng scaffold, kiểm soát PFA theo run trên run thành công ở mức α.
- (P4) Chuyển scaffold chỉ bằng hiệu chỉnh lại ngưỡng (leave-one-scaffold-out).
- (P5) Chi phí CPU cỡ ms mỗi step, dự định chạy trong hook của Claude Code.

## 2. Công trình mới, mức đe dọa cao và trung bình

| # | ID | Tiêu đề (tác giả đầu, ngày v1) | Cách làm → kết quả (theo tác giả) | Trùng | Mức | Đã đọc |
|---|---|---|---|---|---|---|
| 1 | 2608.27808 | CURA: Certified Runtime Alarms for Computer-Use Agents (Divake Kumar, 2026-08-28) | Tín hiệu từ telemetry của harness được cộng thành tổng chuẩn hóa → CUSUM. Ngưỡng đặt bằng Learn-then-Test trên run thành công, chứng nhận false alarm. Monitor không gọi LLM. OSWorld, α = 0,10: bắt 42,3% thất bại, trung vị 31 bước trước khi kết thúc. Khi đổi regime phải hiệu chỉnh lại. Không có τ, không đo latency. | P1 (phương pháp), P2, P3, P4 (chỉ nêu nhu cầu) | **Cao**: gần nhất với tổ hợp P1+P2+P3, nhưng ở miền computer-use, không có τ, chưa đánh giá chuyển giao | Toàn văn |
| 2 | 2605.06455 | PrefixGuard: Online Failure Warning and Trace-Grounded Diagnosis for LLM Agents (Xinmiao Huang, 2026-05-07; v2 2026-09-27) | TF-IDF → sự kiện học được → GRU ước rủi ro thất bại trong H bước; DFA để replay. Ngưỡng split-conformal trên điểm max của run thành công, FAR tính theo run. Không gọi LLM khi chấm điểm. Có WebArena, τ²-Bench, SkillsBench, TerminalBench. Recall 56,1–93,0% ở FAR danh định 10%. Không báo latency. | P3 (cùng cơ chế), P2 (một phần), P1 (một phần: đích là kết cục run, không có τ, không CUSUM) | **Cao**: cùng quy tắc conformal trên điểm max của run thành công. Chưa rõ v1 đã có phần này chưa | Toàn văn v2 |
| 3 | 2609.02783 | EarlyEval: Cheaper Agent Evaluation via Early Outcome Prediction (Yuling Shi, 2026-09-02; có David Lo) | Hai bộ LightGBM (success/failure), khoảng 517 feature rẻ (cờ lỗi, test pass/fail, lặp hành động, TF-IDF). Không gọi LLM. SWE-bench Verified, TerminalBench (nhiều scaffold, gồm OpenHands, mini-SWE-agent, Terminus-2, Claude Code), Toolathlon. Bỏ 13–26% số bước, accuracy 89–97%, CPU dưới 1 ms. Không có bảo đảm về dừng nhầm. | P2, P5, P4 (một phần), P1 (một phần: đích kết cục run) | **Cao**: "GBDT trên feature rẻ, không LLM, cỡ ms, đa scaffold" không còn mới. Khác: không có τ, CUSUM, conformal, kênh lint | Toàn văn |
| 4 | 2608.03222 | Fail-Fast, Restart-Smart (Chenyu Wang, 2026-08-04) | Monitor Qwen3-0.6B + LoRA đọc issue và 8 bước gần nhất; ngưỡng grid search theo FPR, không bảo đảm. Chỉ mini-SWE-agent. | P1 (một phần), P3 (yếu), P4 (chéo policy) | Trung bình: chạy LM lúc chạy; baseline dừng sớm reviewer sẽ hỏi | Toàn văn |
| 5 | 2610.25525 | StopLoss (Jiarong Liang, 2026-10-18) | Monitor LM 7–8B; ngưỡng là thống kê thứ tự trên run thành công, tác giả ghi "không phải bảo đảm"; khi đổi executor chỉ hiệu chỉnh lại ngưỡng. Chỉ Terminus-2. | P3, P4, P1 (một phần) | Trung bình: tiền lệ cho ý "chỉ hiệu chỉnh lại ngưỡng" | Toàn văn |
| 6 | 2610.05572 | Disentangling Task Difficulty from Run-Level Failure in Agent Failure Prediction (Mohsen EsfandyariDoulabi, 2026-10-04) | Hơn 99,93% số cặp so sánh là khác task; oracle độ khó đạt AUROC tới 0,945 nhưng ngang ngẫu nhiên trong cùng task. | P1 (tính hợp lệ của đánh giá) | Trung bình: phản biện "detector chỉ học độ khó task" | Abstract |
| 7 | 2610.17633 | Executable Prefix Values for Locating Agent Failures (Bingyu Shen, 2026-10-13) | Ước giá trị của prefix bằng cách chạy lại agent; nhãn "lỗi đầu tiên" của judge thường không trùng điểm mất khả năng thành công. | P1 (tính hợp lệ của τ) | Trung bình: thách thức construct validity của τ (kiểm nhãn của LLM judge, không phải nhãn người) | Abstract |
| 8 | 2607.06503 | Doomed from the Start (Kai Ruan, 2026-07-07) | Probe tuyến tính trên hidden state; cascade cổng dừng hiệu chỉnh distribution-free, bảo đảm recall của episode thành công. | P3, P1 (một phần) | Trung bình: có bảo đảm hữu hạn mẫu nhưng cần white-box, không phải coding | Abstract |
| 9 | 2609.02057 | Monitoring Web Agents Without Internal Signals (Sitong Pan, 2026-09-02) | Logistic regression trên đặc trưng quan sát được; nhãn key-step (lỗi nghiêm trọng đầu tiên) do LLM judge gán. | P1, P2, P3 (không bảo đảm), P4 | Trung bình: nhãn bước gần τ, miền web | Toàn văn (khoảng 89%) |
| 10 | 2605.15206 | AgentStop (Dzung Pham, 2026-05-01; ACM CAIS '26) | Supervisor nhẹ trên tín hiệu rẻ (log-prob, số token, số bước lặp) để dừng sớm. | P2, P5, P1 (một phần) | Trung bình: tiền lệ GBDT dừng sớm, cần log-prob | Abstract + nguồn thứ cấp |
| 11 | 2512.03109 | E-valuator (Shuvom Sadhuka, 2025-12-02; v2 2026-05-28) | Kiểm định tuần tự bằng e-process, anytime-valid, kiểm soát false alarm cho verifier của agent. | P3, P1 (một phần) | Trung bình: tiền lệ giám sát agent tuần tự có bảo đảm | Abstract |

## 3. Công trình mới, mức thấp (chỉ đọc abstract)

- 2609.25647 (YanZe Cao): audit leave-one-agent-out cho predictor kết cục; ủng hộ việc phải hiệu chỉnh lại khi đổi agent (P4).
- 2605.06788 Conformal Agent Error Attribution (Naihe Feng): conformal cho tập bước lỗi, coverage hữu hạn mẫu (P1, P3).
- 2609.17930 (Salman Rahman): bộ Traverse có nhãn lỗi đầu do người xác minh; reviewer có thể đòi đánh giá thêm trên bộ này.
- 2608.22808 CatchBench (Yue Zhao): đánh giá PRE/LIVE/POST; cảnh báo shortcut trong nhãn.
- 2607.02510 Online Safety Monitoring for LLMs (Mona Schirmer): ngưỡng đơn giản cạnh tranh được với kiểm định tuần tự. Đặt ra câu hỏi "vì sao CUSUM thay vì một ngưỡng".
- 2608.25379 (Nayoung Kim): CUSUM trên tín hiệu từng bước của chuỗi suy luận.
- 2606.21399 Calibration Is Not Control (Chubin Zhang, NeurIPS'26): phê phán chính sách ngưỡng; nên trích ở thảo luận.
- 2608.29685 Last Step Matters (Zongyue Li, EMNLP'26): tín hiệu bất định không báo sớm được (bằng chứng ngược chiều).
- 2605.26563 TrajAudit (Minxing Wang): chẩn đoán post-hoc bằng LLM; benchmark RootSE.
- 2607.06184 What Resolve Rate Hides (Rui Shu): anti-pattern của trajectory chủ yếu là tín hiệu độ khó task.
- 2609.31995 (Jihan Yao): dự đoán reward cuối từ prefix, phục vụ RL.
- 2609.16287 AgentGuard (Wuyang Dai): guardrail dạng skill cho Claude Code, phòng ngừa chứ không phát hiện.
- 2606.02060 (Jiaming Wang): định vị đoạn lỗi post-hoc cho deep-research agent.
- 2610.16071 Dream2Discern (Boxuan Zhang): cùng nhóm tác giả với AgentForesight.

Đã mở nhưng loại: 2610.02994 (abstract không mô tả cơ chế phát hiện), 2610.21514 (chẩn đoán post-hoc trên 2 task tổng hợp).

Đầu mối chưa mở: 2609.32514, 2610.01256, 2608.15242, 2610.06001, 2610.11334, 2609.38812, 2603.14465 (AgentProcessBench), 2607.28815, 2508.00500 (ProbGuard), 2509.02360 (SWE-PRM).

## 4. Năm công trình đã biết

Không công trình nào có phiên bản mới sau 2026-05-13. Subagent chỉ đọc trang abstract hiện tại, nên không so được nội dung giữa các phiên bản.

- CodeTracer 2604.11641: v1–v3 trong 2026-04-13 → 04-15. Số trajectory trên HF card và trong paper có thể khác nhau; đối chiếu với data card P1 trước khi ghi vào bài.
- Failure as a Process 2607.09510: chỉ v1.
- Dubey 2608.02464: chỉ v1.
- Cho et al. 2608.23670: chỉ v1.
- AgentForesight 2605.08715: v2 ngày 2026-05-13.

## 5. Tổng hợp

Trong phạm vi quét này, chưa thấy công trình nào gộp đủ P1+P2+P3 trên coding agent với đích τ. Từng cặp đã có tiền lệ (CURA, PrefixGuard, EarlyEval, Dubey).

Các claim **không còn an toàn**:
- "đầu tiên" giám sát coding agent online không dùng LLM;
- "đầu tiên" đưa CUSUM/QCD vào LLM agent;
- "đầu tiên" kiểm soát false alarm theo run bằng conformal;
- GBDT trên feature rẻ, chi phí cỡ ms là mới;
- chưa ai xét chuyển giao chéo scaffold.

Còn đứng được (trong phạm vi quét):
- đích là τ có nhãn người, độ trễ đo so với τ;
- kênh artifact code;
- ngưỡng split-conformal theo từng scaffold, và chuyển scaffold chỉ bằng hiệu chỉnh lại, trên 4 scaffold;
- hook Claude Code (thuộc P5, chưa có trong v1).

Phản biện dễ gặp:
- detector chỉ học độ khó task (2610.05572);
- tính hợp lệ của τ (2610.17633);
- vì sao dùng CUSUM thay vì đặt ngưỡng thẳng lên điểm (PrefixGuard, 2607.02510).

Đối chiếu với pre-registration Phần B: ablation **A4** (Phần B §7) chính là "ngưỡng conformal trên điểm max của run".
- A4 dùng s_k = logit(p_k) − logit(π), không chặn, cùng bộ chấm điểm của M1, bỏ phần cộng dồn của CUSUM, và hiệu chỉnh theo cùng thủ tục.
- Vì vậy câu hỏi thứ ba đã có số pre-registered (báo cáo P4, mục 3):
  - α = 0,05: khác biệt có ý nghĩa (Δ = 0,033 [0,012; 0,054], p Holm = 0,01128).
  - α = 0,1: không (p Holm = 0,35700).
- Giới hạn đã ghi ở mục 9 của báo cáo: A4 khác M1 cả ở phần chặn ±c, nên hiệu M1 − A4 không tách riêng được phần cộng dồn.
- Các biến thể A1–A3, A1e, A1t, M1k chỉ đổi tập feature và vẫn dùng CUSUM. (Bản đầu của file này ghi nhầm rằng mọi biến thể đều dùng CUSUM; đã sửa.)
