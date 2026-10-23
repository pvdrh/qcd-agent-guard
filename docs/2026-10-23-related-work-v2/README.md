# Đọc toàn văn công trình liên quan cho bản arXiv v1 (2026-10-23)

- **Căn cứ:** plan `plans/2026-10-23-arxiv-v1.md`, Task 2; thiết kế arXiv §6.
- **Cách làm:**
  - 6 subagent chạy song song (nhóm A–F).
  - Nhóm E đánh dấu 3 đầu mối cần đọc toàn văn, nên có thêm nhóm G.
  - Mỗi subagent tự đối chiếu câu gốc với text của đúng trang PDF.
- **PDF:** để ở `paper/related-v2/<id>/`, đã gitignore, không commit.
- **Quy ước:**
  - Câu gốc viết dạng `> "..." (tr. N)`; N là số thứ tự trang trong file PDF. Riêng PrefixGuard ghi thêm phiên bản: `(v1, tr. N)`.
  - Số "theo tác giả" là số các bài tự báo, không phải số đề tài đo.
- **Trạng thái:** mọi citation ở đây đều **chưa xác minh** cho tới khi user tự tra (Task 17; CLAUDE.md §1).

## 1. Mục lục

| Nhóm | Ghi chú | Công trình | Phiên bản đã đọc |
|---|---|---|---|
| A | [2604.11641-codetracer.md](2604.11641-codetracer.md) | CodeTracer (bài giới thiệu CodeTraceBench) | v3 |
| A | [2607.09510-failure-as-a-process.md](2607.09510-failure-as-a-process.md) | Failure as a Process | v1 |
| A | [2608.02464-dubey.md](2608.02464-dubey.md) | Dubey | v1 |
| A | [2608.23670-cho-automata.md](2608.23670-cho-automata.md) | Cho et al. | v1 |
| A | [2605.08715-agentforesight.md](2605.08715-agentforesight.md) | AgentForesight | v2 |
| B | [2608.27808-cura.md](2608.27808-cura.md) | CURA | v1 |
| B | [2605.06455-prefixguard.md](2605.06455-prefixguard.md) | PrefixGuard | v1 và v2 |
| B | [2609.02783-earlyeval.md](2609.02783-earlyeval.md) | EarlyEval | v1 |
| C | [2608.03222-failfast-restartsmart.md](2608.03222-failfast-restartsmart.md) | Fail-Fast, Restart-Smart | v1 |
| C | [2610.25525-stoploss.md](2610.25525-stoploss.md) | StopLoss | v1 |
| C | [2610.05572-disentangling-task-difficulty.md](2610.05572-disentangling-task-difficulty.md) | Disentangling Task Difficulty | v1 |
| C | [2610.17633-executable-prefix-values.md](2610.17633-executable-prefix-values.md) | Executable Prefix Values | v1 |
| D | [2512.03109-e-valuator.md](2512.03109-e-valuator.md) | E-valuator | v2 |
| D | [2605.15206-agentstop.md](2605.15206-agentstop.md) | AgentStop | v1 |
| D | [2607.06503-doomed-from-the-start.md](2607.06503-doomed-from-the-start.md) | Doomed from the Start | v2 |
| D | [2609.02057-monitoring-web-agents.md](2609.02057-monitoring-web-agents.md) | Monitoring Web Agents Without Internal Signals | v1 |
| E | [triage.md](triage.md) | Phân loại 10 đầu mối, chỉ đọc abstract | — |
| F | [nen-tang.md](nen-tang.md) | 14 tài liệu nền (CUSUM, conformal, LightGBM, scaffold, ruff, card CodeTraceBench) | — |
| G | [2509.02360-swe-prm.md](2509.02360-swe-prm.md) | SWE-PRM | v2 |
| G | [2608.15242-longrca-bench.md](2608.15242-longrca-bench.md) | LongRCA Bench | v4 |
| G | [2603.14465-agentprocessbench.md](2603.14465-agentprocessbench.md) | AgentProcessBench | v2 |
| H | [2605.06788-conformal-error-attribution.md](2605.06788-conformal-error-attribution.md) | Conformal Agent Error Attribution | v1 |
| H | [2609.17930-traverse.md](2609.17930-traverse.md) | Locating Hidden Failures Makes Long-Horizon Agents More Reliable (bộ Traverse) | v1 |
| H | [2607.02510-online-safety-monitoring.md](2607.02510-online-safety-monitoring.md) | Online Safety Monitoring for LLMs | v1 |
| H | [2608.25379-adaptive-triggering.md](2608.25379-adaptive-triggering.md) | Adaptive Triggering for Bias Correction in LLM Reasoning | v1 |
| I | [2210.17312-neural-cusum.md](2210.17312-neural-cusum.md) | Neural network-based CUSUM for online change-point detection | v6 |
| I | [2302.00250-score-based-cusum.md](2302.00250-score-based-cusum.md) | Quickest Change Detection for Unnormalized Statistical Models (score-based CUSUM) | v1 |
| I | [1706.03415-conformal-martingales-cpd.md](1706.03415-conformal-martingales-cpd.md) | Inductive Conformal Martingales for Change-Point Detection | v1 |

Nhóm H đọc ngày 2026-10-23 cho chương 03 (plan `plans/2026-10-23-arxiv-ch03-cong-trinh-lien-quan.md`, phương án B): 4 trong 14 công trình mức thấp của `novelty-scan.md` §3, 2 subagent, cùng prompt khuôn của Task 2.

Nhóm I đọc ngày 2026-10-23 cho chương 02 (plan `plans/2026-10-23-arxiv-ch02-nen-tang.md`, phương án B): 3 công trình về CUSUM với gia số học từ dữ liệu hoặc thay cho LLR, và conformal cho phát hiện điểm thay đổi; 2 subagent, cùng prompt khuôn của Task 2.

## 2. Bảng tổng hợp

Mỗi hàng tóm tắt ghi chú cùng tên; căn cứ và trang nằm trong ghi chú. "Thời gian tính" là chi phí tính toán mỗi bước, không phải độ trễ phát hiện.

| Công trình | Online / offline | LLM lúc chạy | Nhãn đích (ai gán) | Bảo đảm báo động giả | Miền | Scaffold | Thời gian tính |
|---|---|---|---|---|---|---|---|
| [CodeTracer](2604.11641-codetracer.md) | Offline, chẩn đoán cả trajectory | Có | Tập bước incorrect; tác giả tự gán, κ = 0,73 trên phần gán đôi | Không có báo động | Coding | 4: SWE-Agent, MiniSWE-Agent, OpenHands, Terminus 2 | Không đo; báo chi phí token |
| [Failure as a Process](2607.09510-failure-as-a-process.md) | Chủ yếu offline; có thí nghiệm prefix monitor | Có (monitor là LLM) | t_err, t_lock, t_obs; LLM soạn nháp, hai người chốt | Không | Coding CLI, Terminal-Bench | 3: MiniSWE, OpenHands, Terminus2 | Không đo |
| [Dubey](2608.02464-dubey.md) | Online | Không (LLM judge chỉ là lớp leo thang) | Onset do bộ tiêm lỗi | Không; ngưỡng là phân vị 1 − β của điểm max trên episode khỏe | Agent dùng tool, không phải coding | 3 framework | Khoảng 200 µs mỗi bước để chấm điểm |
| [Cho et al.](2608.23670-cho-automata.md) | Offline và online | Không (monitor) | Kết cục run | Không; chỉ có cận regret | 12 dataset, 8 miền, có coding | Không mô tả | Replay 0,003–0,015 ms mỗi trace |
| [AgentForesight](2605.08715-agentforesight.md) | Online | Có (LLM 7B ở mọi prefix) | k*: lỗi quyết định sớm nhất; nhãn từ tiêm lỗi hoặc đồng thuận LLM | Không; có đo FAR theo run | Đa agent; coding chỉ ở mức hàm (HumanEval+, MBPP+) | AutoGen, MetaGPT, Smolagents | Khoảng 1 s mỗi lần gọi |
| [CURA](2608.27808-cura.md) | Online | Không | Kết cục run | Learn-then-Test: Pr(FPR ≤ α) ≥ 1 − δ, FPR theo run; có biến thể anytime-valid | Computer-use (OSWorld) | 1 pipeline, 1 ngưỡng chung | Không đo |
| [PrefixGuard](2605.06455-prefixguard.md) | Online | Không khi chấm điểm | Thất bại trong H bước tới, suy từ kết cục run | v2: split conformal trên điểm max của run thành công; v1: không nêu quy tắc hay bảo đảm | Web, tool-use, TerminalBench | Hiệu chỉnh theo benchmark và horizon, không theo scaffold | Không báo |
| [EarlyEval](2609.02783-earlyeval.md) | Online, dự đoán sớm kết cục | Không | Kết cục run, cả hai chiều | Không | SWE-bench Verified, TerminalBench, Toolathlon | TerminalBench: 6 scaffold, có OpenHands, mini-SWE-agent, Terminus-2 | Chỉ có phát biểu "well under a millisecond", không có số đo |
| [Fail-Fast](2608.03222-failfast-restartsmart.md) | Online | Có (LM 0,6B mỗi bước) | Kết cục run, cộng tiến độ F2P | Không; ngưỡng grid search dưới FPR mục tiêu | Coding (SWE-bench Verified) | 1: mini-swe-agent | Không đo |
| [StopLoss](2610.25525-stoploss.md) | Online | Có (LM 7–8B trên GPU) | Kết cục run | Không ("not a guarantee"); ngưỡng là thống kê thứ tự của điểm max trên run thành công | Coding (SWE-bench Verified, SWE-bench Pro) | 1: Terminus-2, 2 executor | 0,21 giây mỗi window mỗi adapter trên GPU; tác giả gọi là proxy |
| [Disentangling](2610.05572-disentangling-task-difficulty.md) | Offline, nghiên cứu đo lường | Không áp dụng | Kết cục run | Không | Chủ yếu coding | SWE-agent, OpenHands, OpenClaw | Không đo |
| [Executable Prefix Values](2610.17633-executable-prefix-values.md) | Offline, định vị bằng chạy lại agent | Có | "Lỗi đầu tiên" của 4 judge LLM; thêm 40 trajectory do một người gán | Không | Coding (SWE-bench Verified) | 1: mini-swe-agent | Không đo |
| [E-valuator](2512.03109-e-valuator.md) | Online, kiểm định tuần tự | Có (verifier mỗi bước là LLM hoặc PRM) | Kết cục run | PAC: với xác suất ≥ 1 − δ, FAR theo run ≤ α; ngưỡng là thống kê thứ tự của max trên run thành công | Toán, QA | Không có khái niệm scaffold | Không đo |
| [AgentStop](2605.15206-agentstop.md) | Online, một quyết định ở một bước cố định | Không gọi, nhưng cần log-prob của LLM agent | Kết cục run | Không | QA, coding (SWE-Bench Verified) | smolagents | Không đo |
| [Doomed from the Start](2607.06503-doomed-from-the-start.md) | Offline | Không gọi LLM phụ; cần hidden state | Kết cục episode | Kiểm soát recall của run thành công bằng Clopper–Pearson theo cổng; bảo đảm hình thức cần thêm chứng nhận | Không phải coding | Không mô tả | Không đo |
| [Monitoring Web Agents](2609.02057-monitoring-web-agents.md) | Online, cắt ở prefix | Feature Macro: không; Micro: gọi lại agent nhiều lần mỗi bước | k*: lỗi nghiêm trọng đầu tiên; LLM judge gán, đối chiếu người trên 150 trajectory | Không | Web | 1 framework ReAct | Không đo |
| [SWE-PRM](2509.02360-swe-prm.md) | Online, PRM theo lịch cố định | Có | Không đánh giá theo nhãn bước; chỉ báo tỷ lệ giải | Không | Coding | 1: SWE-agent | Không đo; báo chi phí USD |
| [LongRCA Bench](2608.15242-longrca-bench.md) | Offline, chỉ run thất bại | Có | Bước root-cause quyết định sớm nhất; 22 người gán, khớp chính xác 40,3% | Không | 5 nguồn, có coding | Đội agent tự dựng | Không đo |
| [AgentProcessBench](2603.14465-agentprocessbench.md) | Offline | Có (LLM đánh giá) | Nhãn bước +1/0/−1; chuyên gia, κ = 0,767 | Không | QA, tool-use; không có coding | Không áp dụng | Không đo |
| [Conformal Error Attribution](2605.06788-conformal-error-attribution.md) | Offline, chỉ run thất bại | Có (điểm từ LLM) | Bước lỗi quyết định; Who&When do người gán, MATH và GSM8k do tiêm lỗi | Không có báo động; coverage biên của tập bước chứa lỗi quyết định | Toán, hệ đa agent | 2 kiến trúc đa agent (DyLAN, MACNET) | Không đo; báo số lần gọi hàm chấm |
| [Traverse](2609.17930-traverse.md) | Offline (verifier Scout); online chỉ nêu là hướng mở | Có (LLM 4B) | Lỗi đầu tiên m; hai người gán độc lập, người thứ ba phân xử, κ = 0,73 về bước; phần SWE và TB lấy một phần từ CodeTracer | Không | SWE-bench, TerminalBench, BixBench | 4 harness: mini-SWE-agent, SWE-agent, OpenHands, Terminus 2 | Không đo |
| [Online Safety Monitoring](2607.02510-online-safety-monitoring.md) | Online | Có (verifier mỗi bước: PRM 7B, Llama Guard) | Nhãn an toàn của cả chuỗi; MATH do o3-mini gán | CRC (trung bình theo tập hiệu chỉnh) hoặc UCB (xác suất cao), theo chuỗi | Đầu ra LLM: toán, red teaming | Không áp dụng | Không đo |
| [Adaptive Triggering](2608.25379-adaptive-triggering.md) | Online, kích hoạt can thiệp | White-box: log-prob; black-box: gọi LLM giám khảo mỗi bước | Accuracy và bias của đáp án cuối (BBQ); không có nhãn bước | Không; (k, h) chọn theo mục tiêu downstream | Suy luận LLM | Không áp dụng | Không đo; báo số lần gọi |
| [Neural CUSUM](2210.17312-neural-cusum.md) | Online | Không; mạng vẫn cập nhật bằng SGD lúc chạy | Không có nhãn; điểm thay đổi đặt theo thiết kế (mô phỏng, chuỗi ghép từ dữ liệu UCI) | Không; ngưỡng hiệu chỉnh bằng mô phỏng ARL hoặc Type-I error thực nghiệm; không có định lý ARL | Luồng vector số (mô phỏng, vật lý hạt) | Không áp dụng | Không đo |
| [Score-based CUSUM](2302.00250-score-based-cusum.md) | Online | Không | Không có nhãn; điểm thay đổi do mô phỏng | Cận ARL ≥ e^τ (Theorem 3); cần dữ liệu i.i.d. và score function của cả hai phân phối | Dữ liệu mô phỏng | Không áp dụng | Thời gian mỗi lần thử, tính bằng giây (Bảng I) |
| [Conformal martingales](1706.03415-conformal-martingales-cpd.md) | Online | Không | Không có nhãn; điểm thay đổi do mô phỏng | Ville cho martingale gốc S_n; theo tác giả, mất khi chuyển sang thống kê dừng C_n; xác suất báo động giả chỉ đo bằng Monte-Carlo | Gaussian một chiều mô phỏng | Không áp dụng | Không đo |

## 3. Phân loại 10 đầu mối (từ `triage.md`)

- Mức cao: không có bài nào.
- Mức trung bình, đã đọc toàn văn ở nhóm G: 2609.02360 SWE-PRM, 2608.15242 LongRCA Bench, 2603.14465 AgentProcessBench.
- Mức trung bình, không cần đọc toàn văn: 2508.00500 ProbGuard. Abstract đã nêu đủ khác biệt về miền, cách đặt ngưỡng và loại bảo đảm.
- Mức thấp: 2609.32514 CEG-Agent, 2610.01256 DeFA, 2610.06001 AgentSpy, 2610.11334 ReCast, 2609.38812, 2607.28815 ECLoop.

## 4. Kiểm ngẫu nhiên 5 câu gốc (Task 2, Bước 4)

Lệnh lấy mẫu (`random.seed(0)`) lọc theo `'tr. ' in l` thay cho `'(tr. ' in l`, để không bỏ sót các câu dạng `(v1, tr. N)` của PrefixGuard. Tổng số câu gốc: 612. Claude mở đúng trang PDF bằng Read và so từng chữ.

| Ghi chú | Trang | Kết quả |
|---|---|---|
| CURA | tr. 4 | Khớp từng chữ |
| Monitoring Web Agents | tr. 9 | Khớp từng chữ |
| E-valuator | tr. 5 | Khớp từng chữ; ký hiệu toán chép lại dạng chữ |
| Failure as a Process | tr. 6 | Khớp từng chữ |
| Executable Prefix Values | tr. 24 | Khớp từng chữ |

**Nhóm H (plan chương 03, C4):** cùng lệnh lấy mẫu, lọc theo 4 tệp mới; 170 câu gốc. Hai câu rút được đều ở 2608.25379; Claude kiểm thêm câu κ của Traverse vì câu này quyết định điểm dừng.

| Ghi chú | Trang | Kết quả |
|---|---|---|
| Adaptive Triggering | tr. 3 | Khớp từng chữ |
| Adaptive Triggering | tr. 5 | Khớp từng chữ |
| Traverse (kiểm thêm) | tr. 7 | Khớp từng chữ |

**Nhóm I (plan chương 02, C4):** cùng lệnh lấy mẫu, lọc theo 3 tệp mới; 130 câu gốc. Hai câu rút được đều ở 1706.03415. Claude kiểm thêm các chỗ chương 02 trích: phương trình (9) và bất đẳng thức Ville của 1706.03415, câu "not directly related to likelihood ratio" của 2210.17312, đầu vào Algorithm 1 của 2302.00250.

| Ghi chú | Trang | Kết quả |
|---|---|---|
| Conformal martingales | tr. 7 | Khớp từng chữ |
| Conformal martingales | tr. 11 | Khớp từng chữ |
| Conformal martingales (kiểm thêm) | tr. 4, 7 | Khớp; ký hiệu toán chép lại dạng chữ |
| Neural CUSUM (kiểm thêm) | tr. 11 | Khớp từng chữ |
| Score-based CUSUM (kiểm thêm) | tr. 7 | Khớp |

## 5. So với `novelty-scan.md`: điều đổi sau khi đọc toàn văn

- **E-valuator:**
  - Phương pháp chính không phải anytime-valid. Ngưỡng là ngưỡng PAC đặt trên max của cả run; ngưỡng kiểu Ville chỉ đúng cho e-process chính xác và chỉ dùng cho baseline.
  - Tỷ số mật độ được ước bằng bộ phân loại kèm hiệu chỉnh tỷ lệ tiên nghiệm, cùng dạng với LLR = logit(p) − logit(π) của đề tài.
- **AgentStop:** feature thứ ba là tỷ lệ trùng token giữa hai bước liền kề, không phải số bước lặp. Có thí nghiệm coding trên SWE-Bench Verified. Không có bảo đảm; chuyển giữa hai LLM thất bại.
- **Doomed from the Start:**
  - Đã có v2.
  - Biến thể quantile conformal không đạt mục tiêu khi tập hiệu chỉnh nhỏ. Reviewer có thể dùng kết quả này để hỏi về ngưỡng conformal theo scaffold khi scaffold có ít run (SWE-agent).
- **Monitoring Web Agents:**
  - Đã đọc đủ toàn văn.
  - Thiết kế đánh giá gần P1 nhất: chỉ tính phát hiện khi cắt ở bước ≥ k*, tỷ lệ báo nhầm tính theo run trên run thành công.
  - k* do LLM judge gán, miền web, không có bảo đảm.
- **Executable Prefix Values:** không chỉ kiểm nhãn của LLM judge. Có thêm 40 trajectory do một người có nền software engineering gán, và một phần nhãn người nằm sau điểm không quay lại. Bài không dùng CodeTraceBench.
- **StopLoss:** FK thực đạt vượt xa mức danh định trong một cấu hình. Khi đổi executor, bài chỉ hiệu chỉnh lại ngưỡng, nhưng vẫn trên một scaffold.
- **CURA:**
  - Bảo đảm là Learn-then-Test, không phải conformal.
  - Dùng một ngưỡng chung; FPR theo từng miền con có chỗ vượt α.
- **PrefixGuard:**
  - Ngưỡng split conformal chỉ có ở v2; v1 không có từ "conformal". TerminalBench có ở cả hai bản.
  - Hiệu chỉnh theo benchmark và horizon, không theo scaffold; chưa đánh giá chuyển sang agent mới.
  - Recall nêu trong `novelty-scan.md` là số của v2.
- **EarlyEval:**
  - Danh sách scaffold TerminalBench có thêm Codex và Gemini CLI.
  - Có thiết lập chéo scaffold nhưng không hiệu chỉnh lại ngưỡng.
  - Chi phí CPU dưới 1 ms là phát biểu, không phải số đo.
- **Dubey:**
  - Ngưỡng là phân vị của điểm max trên episode khỏe, không có bảo đảm hữu hạn mẫu.
  - Chuyển sang model khác mà không hiệu chỉnh lại thì monitor ở mức ngẫu nhiên. "Hiệu chỉnh lại" theo nghĩa của tác giả gồm cả fit lại readout, không chỉ đặt lại ngưỡng.
  - Trên một corpus ngoài, tác giả viết "Ranking transfers to another project's agents and frameworks; the operating point does not."
- **CodeTracer và card CodeTraceBench:**
  - Bài ghi nhãn do chính tác giả gán; card dùng cụm "human-verified", bài không dùng cụm này.
  - "Incorrect" không được định nghĩa trong hướng dẫn gán nhãn.
  - Số trajectory giữa bài và card không khớp nhau.
- **Failure as a Process:** t_err "not necessarily the first error", nên khác τ về định nghĩa. Repo không có tệp LICENSE.
- **Tài liệu nền** (`nen-tang.md`):
  - Kết quả tối ưu của CUSUM (Lorden; Moustakides) giả định dữ liệu i.i.d., mật độ đã biết, và ràng buộc báo động giả dạng ARL, không phải PFA theo run.
  - Quy tắc ngưỡng conformal đã đăng ký trùng phương trình (2) của Lei et al.

## 6. Ba điểm phân biệt sau khi đọc toàn văn (Task 2, Bước 6)

Ba điểm còn đứng được ở thiết kế arXiv §3, đối chiếu với 19 ghi chú và 10 đầu mối:

- **(a) τ do người gán, kèm phát hiện online trên coding agent:** không công trình nào có đủ cả ba yếu tố. Gần nhất:
  - Failure as a Process: prefix monitor là LLM, nhãn t_lock do người chốt, trên coding agent; nhưng t_lock khác τ và không có ngưỡng. Bài này đã có trong bảng tham chiếu LLM của báo cáo P4.
  - Monitoring Web Agents: cùng kiểu thiết kế đánh giá, nhưng nhãn do LLM gán và miền web.
  - AgentForesight: online, đích là bước lỗi quyết định sớm nhất, nhưng nhãn từ tiêm lỗi hoặc LLM, và coding chỉ ở mức hàm.
- **(b) Kênh artifact code:** không công trình nào dùng feature lấy từ chính mã nguồn agent sinh ra (lint, phân tích tĩnh).
- **(c) Ngưỡng conformal theo scaffold, chuyển scaffold chỉ bằng hiệu chỉnh lại ngưỡng:** không công trình nào. Gần nhất:
  - StopLoss: đổi executor, cùng scaffold, không bảo đảm;
  - Fail-Fast: đổi policy, cùng scaffold;
  - EarlyEval: chéo scaffold nhưng không hiệu chỉnh lại;
  - PrefixGuard: hiệu chỉnh theo benchmark, không đánh giá chuyển agent.

**Kết luận:** điểm dừng của Bước 6 không kích hoạt. Tuy vậy, điểm (a) phải viết chính xác: đích là τ của CodeTraceBench (bước incorrect đầu tiên), không phải "nhãn bước" nói chung, vì Failure as a Process và Monitoring Web Agents đã có phát hiện online so với nhãn bước.

**Điểm cần mang vào các chương:**
- Ngưỡng đặt trên điểm max của run thành công có nhiều tiền lệ: E-valuator (PAC), PrefixGuard v2 (conformal), StopLoss (thống kê thứ tự), Dubey (phân vị). A4 dùng cùng dạng này; chương 03 và 07 phải nói rõ.
- Tính hợp lệ của τ: Executable Prefix Values (nhãn người có thể nằm sau điểm không quay lại); Failure as a Process (t_err khác lỗi đầu tiên); LongRCA Bench (độ khớp giữa người gán thấp). Đưa vào chương 08 và 09.
- Nhiễu do độ khó task: Disentangling (AUROC gộp chủ yếu đến từ khác biệt giữa các task). Đưa vào chương 08.
- Tập hiệu chỉnh nhỏ: Doomed from the Start. Đưa vào chương 09, cùng giới hạn SWE-agent của báo cáo P4.
- CUSUM: không viết rằng CUSUM tối ưu trong bài toán này; chỉ nêu điều kiện của các kết quả gốc (chương 02, 05).

**Bổ sung sau nhóm H (2026-10-23, plan chương 03):**

- **Traverse chạm một phần điểm (a).**
  - Có nhãn lỗi đầu tiên do hai người gán độc lập, người thứ ba phân xử, κ = 0,73 về bước (tr. 7).
  - Phần SWE-bench và TerminalBench lấy một phần từ CodeTracer, nhãn từng bước được "verify and standardize" lại (tr. 6–7); 4 harness trùng 4 scaffold của CodeTraceBench.
  - Chỉ định vị offline bằng verifier Scout; phát hiện online chỉ được nêu là hướng mở (tr. 11, 19).
  - Vì vậy tổ hợp của (a) vẫn đứng, nhưng nhãn lỗi đầu tiên do người gán trên trajectory coding không còn chỉ có ở CodeTraceBench. Theo plan chương 03 §5: dừng, báo user trước khi chốt câu chữ của chương.
- **2605.06788, 2607.02510, 2608.25379 không chạm điểm nào.**
- **(c), bổ sung danh sách gần nhất ở trên:** CURA. Khi đổi regime planner, CURA phải hiệu chỉnh lại ngưỡng trên run thành công (tr. 7) và coi bộ điểm tổng hợp là công cụ phải fit lại (tr. 15); CURA có một pipeline và dùng Learn-then-Test. (c) vẫn đứng.
- **Đầu mối mới, chưa mở:** arXiv 2607.20129, do 2608.25379 trích ("CUSUM-style statistics trigger re-decoding under quantization-induced drift [17]", tr. 2). Theo câu trích, đây không phải giám sát agent; không trích.
- **Bảng §2:** ô thời gian tính của AgentForesight ("Khoảng 1 s mỗi lần gọi") không có câu gốc kèm trang trong ghi chú; chương 03 không dùng số này.

**Bổ sung sau nhóm I (2026-10-23, plan chương 02):**

- **Không bài nào chạm (a), (b) hay (c).** Cả ba dùng dữ liệu mô phỏng hoặc vật lý hạt; không có nhãn người, không có kênh code, không có ngưỡng split conformal theo nhóm.
- **Neural CUSUM là tiền lệ trực tiếp của chuỗi "bộ phân loại → xấp xỉ LLR → CUSUM có drift"** (tr. 4, 23). Khác bài: học online, không nhãn, giữa dữ liệu tham chiếu và dữ liệu online; gia số là hiệu trung bình đầu ra trên batch; tác giả ghi gia số "not directly related to likelihood ratio" (tr. 11); không có định lý ARL. Chương 02, mục 2.1 nêu.
- **Conformal cho phát hiện điểm thay đổi đã có từ 2017** (bài dẫn thêm Ho 2005 là lần thử đầu, tr. 2; chưa mở). Cơ chế khác bài: p-value conformal cộng betting function, không có phân vị trên tập hiệu chỉnh; đảm bảo Ville chỉ cho martingale gốc. Chương 02, mục 2.2 nêu.
- **Score-based CUSUM** thay LLR bằng hiệu Hyvärinen score, không học từ dữ liệu, cần mô hình của cả hai phân phối. Chương 02, mục 2.1 nêu.
- **Dùng cho chương khác:** hai câu của Neural CUSUM về CUSUM so với kiểu Shewhart (tr. 2, 20; dữ liệu i.i.d.) có thể dùng ở chương 08 khi bàn A4, ghi rõ "theo tác giả".
- **Đầu mối chưa mở:** Ho (2005); bài ICASSP 2023 của Neural CUSUM; bản AISTATS của score-based CUSUM.
