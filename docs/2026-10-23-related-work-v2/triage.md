# Phân loại đầu mối nhóm E theo abstract (2026-10-23)

## Phạm vi và cách làm

- **Mục đích:** phân loại 10 đầu mối chưa mở của `docs/2026-10-22-arxiv-prep/novelty-scan.md` (cuối mục 3) để quyết định bài nào cần đọc toàn văn.
  - Đối chiếu với P1–P5 ở mục 1 của file đó.
  - Tệp này không đánh giá đề tài và không phải bản thảo.
- **Skill:** đã gọi được `academic-research-skills:deep-research`, chế độ three-way-scan.
  - Khung WHY/HOW/WHAT của skill được áp lên abstract.
  - Bỏ bước tìm kiếm của skill vì danh sách 10 bài đã cho sẵn.
- **Nguồn:** chỉ trang `https://arxiv.org/abs/<id>`, truy cập 2026-10-23. Không mở PDF, không mở bản HTML toàn văn.
  - WebFetch mở được cả 10 trang nhưng không chịu chép nguyên văn abstract (giới hạn 125 ký tự mỗi trích dẫn).
  - Vì vậy 10 trang abstract đó được tải lại bằng curl (HTTP 200), rồi tách khối abstract bằng script.
  - Câu trích ở mục "Căn cứ" chép nguyên văn từ HTML của trang, giữ cả ký hiệu LaTeX như `\%`.
  - Một script đã kiểm rằng mỗi câu trích là chuỗi con của abstract của đúng bài đó.
- **Độ tin cậy:**
  - Mọi citation **chưa xác minh** (CLAUDE.md §1) cho tới khi user tự tra.
  - Số liệu trong bảng là số tác giả tự báo trong abstract, không phải số đề tài đo.
  - "Abstract không nói" nghĩa là abstract không đề cập. Điều đó không có nghĩa là bài không có.
  - Không abstract nào trong 10 bài chứa các từ: conformal, CUSUM, lint, ruff, static, calibrat, latency, guarantee, Claude, hook (tìm không phân biệt hoa thường).
- **Thang mức đe dọa:**
  - **Cao:** bài chạm một trong ba điểm sau.
    - (a) τ do người gán, kèm phát hiện online trên coding agent.
    - (b) Kênh artifact code, tức đặc trưng lấy từ chính mã nguồn agent sinh ra.
    - (c) Ngưỡng conformal theo scaffold, kèm chuyển scaffold chỉ bằng hiệu chỉnh lại ngưỡng.
  - **Trung bình** (quy ước của tệp này): không chạm (a)–(c), nhưng thuộc một trong hai loại.
    - Là tiền lệ trực tiếp cho một thành phần P1–P5 mà reviewer dễ nêu.
    - Có nhãn bước do người gán mà reviewer có thể đòi đánh giá thêm.
  - **Thấp:** cùng chủ đề rộng (failure attribution, giám sát agent) nhưng khác đích, khác chi phí lúc chạy hoặc khác miền.

## Bảng phân loại

| ID | Tiêu đề | Tác giả đầu | Ngày (v1; phiên bản mới nhất) | WHY | HOW | WHAT | Điểm trùng với P1–P5 | Mức đe dọa | Cần đọc toàn văn |
|---|---|---|---|---|---|---|---|---|---|
| 2609.32514 | From Anomalies to Failures: Constructing Causal Error Graphs for Agentic Trace Diagnosis | Shu-Xun Yang | v1 2026-09-26 (chỉ có v1) | Trace dài làm thất bại khó chẩn đoán. Phương pháp cũ lẫn anomaly, error và failure, và không mô hình hóa cách lỗi lan truyền thành thất bại. | CEG-Agent, một framework agentic có công cụ, dựng Causal Error Graph nối sự kiện thực thi, nút chẩn đoán và kết cục thất bại. Benchmark CEG-Bench gán nhãn hoàn toàn bằng agent qua giao thức phân xử AAAP, rồi đối chiếu với tập vàng do chuyên gia tuyển. | Tác giả báo kết quả SOTA trên CEG-Bench theo cả tiêu chí nới lỏng về ngữ nghĩa lẫn tiêu chí cấu trúc chính xác; code công khai. Abstract không nói miền task, không nói chạy online. | P1 một phần, ở mức khái niệm: định vị lỗi trong trace, tách error khỏi failure. Không trùng P2–P5. | Thấp | Không: đích là chẩn đoán trace, nhãn do agent gán; không chạm (a)–(c). |
| 2610.01256 | DeFA: Dependency-Guided Failure Attribution for LLM Agents | Bo Deng | v1 2026-10-01 (chỉ có v1) | Lỗi và hậu quả nhìn thấy có thể cách nhau nhiều bước, nên định vị lỗi quyết định cần hiểu cả nội dung lẫn phụ thuộc giữa các bước. | Dựng đồ thị phụ thuộc sự kiện (quan hệ giao thức và phụ thuộc ngữ nghĩa), rồi đồ thị lan truyền thất bại, rồi chọn lỗi quyết định, agent chịu trách nhiệm và loại lỗi. Trajectory dài được chia đoạn; mỗi đoạn kèm tóm tắt các đoạn khác. | Cao nhất về độ chính xác agent chịu trách nhiệm và bước khớp đúng trên Who and When và tập con văn bản của Who and When Pro, với mọi backbone đã thử. Dùng được cho trajectory ảnh và video. Dùng chẩn đoán cho Trace2Skill tăng độ chính xác 6–15 điểm phần trăm so với pipeline gốc. Abstract không nói chạy online, không nói backbone là mô hình gì. | P1 một phần: định vị bước lỗi quyết định. Bước tìm "sự kiện có thể vi phạm yêu cầu task" gần ý kênh bám yêu cầu (P2), nhưng abstract không nói cách tính. | Thấp | Không: failure attribution, abstract không nói online; không chạm (a)–(c). |
| 2608.15242 | LongRCA Bench: Root-Cause Localization in Long-Horizon Agent Trajectories | Yunfei Zhang (đồng tác giả chính với Boyu Feng, theo trường Comments) | v1 2026-08-15; v4 2026-09-21 | Trong run dài, lỗi sớm tồn tại qua nhiều hành động sau và bằng chứng bị phân tán. Các bộ có lịch sử ngắn kiểm tra kém việc truy nguồn lỗi. | Benchmark 1.140 trajectory thất bại hoàn chỉnh từ 5 nguồn; người gán vai trò chịu trách nhiệm và bước root-cause quyết định sớm nhất. Phương pháp RCTA không cần train: tóm tắt đoạn, dàn ý trajectory, bản ghi handoff. | Bước gốc đứng trước lúc kết thúc trung vị 48 bước; 28,4% trajectory có hơn 100 bước sau đó. Với DeepSeek-V4-Flash, baseline mạnh nhất trong 5 baseline đạt 13,2% bước gốc khớp đúng; RCTA đạt 24,1% (vai trò: 51,1%). Có bản LongRCA-Mini 200 trajectory. Còn bỏ ngỏ: dưới một phần tư bước gốc được tìm đúng. | P1 một phần: nhãn người cho bước lỗi quyết định sớm nhất, gần τ. Nhưng bài định vị trên trajectory đã hoàn chỉnh và chỉ có run thất bại. Abstract không nói 5 nguồn có coding agent không. Không trùng P2–P5. | Trung bình | Có: abstract không nói 5 nguồn gồm loại agent nào; cần so định nghĩa "earliest decisive root-cause step" với τ. |
| 2610.06001 | AgentSpy: Making AI Agent Behavior Observable | Christoph Bühler | v1 2026-10-05 (chỉ có v1) | Agent chạy lệnh shell, đọc ghi tệp, truy cập mạng với quyền của user. Test chỉ kiểm kết quả; trajectory chỉ ghi điều agent tự khai và có thể bỏ sót hành vi của tiến trình con. | Chạy agent trong môi trường cô lập theo đặc tả khai báo; ghi system call và lưu lượng mạng của agent và mọi tiến trình nó chạy. Có hai họ phân tích: tuân thủ (điều run phải làm) và an toàn (điều run không được làm). Hai phân tích được cài đặt (độ tin cậy, an toàn) đều dùng luật. | 77 task, harness codex, 3 LLM, mỗi task chạy 3 lần: các run cùng task giống nhau hơn trong 92,2% phép so. Ở các task cả 3 run qua test, agent làm việc không liên quan task 18%, đọc tệp chấm điểm 7%, không dùng hướng dẫn của developer 17%. Luật an toàn phát hiện 4/5 loại tấn công, không có false positive trên 50 run. Abstract không nói phân tích chạy online hay sau run. | P2 một phần: phân tích bằng luật, abstract không nhắc LLM trong phần phân tích. P5 một phần: quan sát ở tầng môi trường quanh agent. Không có τ, không có đặc trưng từ nội dung code, không có conformal. | Thấp | Không: quan sát hành vi mức hệ thống, không phát hiện bước lỗi; không chạm (a)–(c). |
| 2610.11334 | ReCast: Attribution-Oriented Step Representation Learning for LLM-Based Agent Systems | Weilin Jin | v1 2026-10-08 (chỉ có v1) | Thất bại có thể bắt nguồn từ bước sớm rồi lan truyền. Failure attribution là tìm bước sớm nhất gây thất bại; nghiên cứu thực nghiệm của tác giả cho thấy hidden state của LLM tách bước gốc kém. | Biến hidden state của một LLM đóng băng thành biểu diễn bước phục vụ attribution: chọn tầng liên quan, dựng feature pattern và deviation, học encoder bằng mục tiêu contrastive và ranking. Kèm bộ train ReCast-2K. | Hit@1 tốt nhất trên 4 benchmark; hơn baseline mạnh nhất 5,65 và 9,19 điểm phần trăm trên Who&When Algorithm và Handcrafted. Abstract không nói chạy online, không nói ai gán nhãn ReCast-2K. | P1 một phần: bước sớm nhất gây thất bại, gần τ. Ngược P2: cần hidden state của LLM. | Thấp | Không: failure attribution cần truy cập hidden state của LLM; không chạm (a)–(c). |
| 2609.38812 | Can Terminal Agents Trust Their Own Verification? Diagnosing and Improving Self-Verification | Yingfeng Luo | v1 2026-09-30 (chỉ có v1) | Terminal agent dựa vào self-verification để đánh giá và sửa lời giải, nhưng chưa rõ self-verification đáng tin đến đâu. | Khung chẩn đoán: tìm lời giải hoàn chỉnh đầu tiên trong mỗi trajectory, xác định nó đúng hay sai một cách khách quan, rồi đo hành vi kiểm tra và khôi phục sau đó; 10 terminal agent trên TerminalBench2.1. Đề xuất SCVD: chưng cất mô hình (distillation) hành vi kiểm tra và khôi phục của teacher trên chính ngữ cảnh lời giải của student. | Gần như luôn có bước kiểm tra sau khi có lời giải ứng viên, nhưng chỉ 61,43% ứng viên sai được phát hiện và 49,36% lỗi đã phát hiện được sửa. SCVD tăng Pass@1 9,74–16,85 điểm so với mô hình gốc và 4,49–8,61 điểm so với chưng cất toàn trajectory, tránh suy giảm ngoài phân phối trên SWE-bench Verified. | Xa P1: đo khả năng agent tự phát hiện lỗi. Mốc là lời giải hoàn chỉnh đầu tiên, không phải bước lỗi đầu tiên; đúng/sai xác định khách quan, abstract không nói nhãn người. Không trùng P2–P5. | Thấp | Không: chủ đề là self-verification và distillation; không chạm (a)–(c). |
| 2603.14465 | AgentProcessBench: Diagnosing Step-Level Process Quality in Tool-Using Agents | Shengda Fan | v1 2026-03-15; v2 2026-06-01 | Agent dùng công cụ dễ hỏng trong tương tác dài. Lỗi tool-use thường gây tác dụng phụ không đảo ngược được, nên cần kiểm tra theo bước; benchmark mức process hiện có chủ yếu ở miền toán. | Benchmark 1.000 trajectory và 8.509 nhãn bước do người gán (đồng thuận giữa người gán 89,1%). Thang nhãn 3 mức để ghi nhận bước thăm dò; quy tắc lan truyền lỗi để giảm mơ hồ khi gán. | Policy yếu có tỷ lệ bước đúng bị thổi phồng do kết thúc sớm. Phân biệt bước trung tính với bước sai còn khó với các mô hình hiện tại. Tín hiệu mức process bổ sung cho giám sát theo kết cục và giúp test-time scaling. Code và dữ liệu công khai. Abstract không nói miền task có coding không, không nói phát hiện online. | P1 một phần: nhãn bước do người gán kèm quy tắc lan truyền lỗi, liên quan cách định nghĩa τ. Đích là đánh giá reward model, không phải phát hiện online. Không trùng P2–P5. | Trung bình | Có: cần xem thang 3 mức và quy tắc lan truyền lỗi có cho "bước sai đầu tiên" tương đương τ không, và miền task có coding agent không. |
| 2607.28815 | Preventing Premature Commitment in Coding Agents with an Evidence-Conditioned Execution Layer | Yisen Xu | v1 2026-07-30 (chỉ có v1) | Coding agent sửa code hoặc nộp patch trước khi xem đủ bằng chứng trong repo; tác giả gọi đây là premature commitment. | ECLoop là lớp thực thi chen giữa agent và repo. Từ mô tả issue và cấu trúc repo, ECLoop biên dịch các điều kiện về những gì agent phải quan sát trước mỗi loại sửa code hoặc nộp patch. Trong lúc chạy, nó theo dõi điều kiện nào đã thỏa và hoãn hành động chưa đủ điều kiện. | 500 instance SWE-bench Verified, 2 mô hình, 2 scaffold: Pass@1 tăng 4,8–11,8 điểm phần trăm, không train lại mô hình, không đổi scaffold. Điều kiện có cấu trúc tốt hơn bản tóm tắt bằng ngôn ngữ tự nhiên; token giảm tới 12,1%. Abstract không nói bước biên dịch điều kiện có dùng LLM không. | P5 một phần: can thiệp online ở tầng giữa agent và repo, chạy trên 2 scaffold. P2 một phần: điều kiện suy từ issue, gần ý bám yêu cầu. Không phát hiện τ, không có ngưỡng hay báo động giả. | Thấp | Không: cơ chế phòng ngừa, không phải detector; không chạm (a)–(c). |
| 2508.00500 | ProbGuard: Proactive Runtime Monitoring for LLM Agent Safety via Probabilistic Prediction | Haoyu Wang | v1 2025-08-01; v4 2026-08-03 (Comments: nhận đăng ASE 2026) | Quyết định ngẫu nhiên của LLM agent gây rủi ro an toàn khó lường. Monitor runtime hiện có (như AgentSpec) phản ứng muộn: chỉ phát hiện khi vi phạm sắp xảy ra hoặc đã xảy ra. | Trừu tượng hóa run thành trạng thái ký hiệu, học Discrete-Time Markov Chain (DTMC) từ trace. Lúc chạy, ước xác suất run còn an toàn từ trạng thái hiện tại và can thiệp khi xác suất xuống dưới ngưỡng do user đặt. Có phân tích kiểu PAC về số mẫu cần để chứng nhận mô hình học được. | Đánh giá trên 2 miền: lái xe tự động và agent gia dụng (embodied). Vi phạm luật giao thông và va chạm được báo trước tới 15,84 giây ở ngưỡng không có báo động giả, tới 38,66 giây ở ngưỡng chặt hơn. Với agent embodied, re-prompting giảm hành vi không an toàn 65,37% và giữ 80,4% mức hoàn thành task; dừng hẳn giảm 93,60% nhưng mất nhiều hoàn thành hơn. | P1: cùng họ monitor runtime báo trước. P2 một phần: mô hình xác suất nhẹ học từ trace; abstract không nói có gọi LLM khi trừu tượng hóa trạng thái. P3 yếu: ngưỡng do user đặt; PAC chứng nhận mô hình, không kiểm soát báo động giả theo run. | Trung bình | Không: abstract đã nêu đủ khác biệt (miền, ngưỡng do user đặt, loại bảo đảm); không chạm (a)–(c). |
| 2509.02360 | When Agents go Astray: Course-Correcting SWE Agents with PRMs | Shubham Gandhi | v1 2025-09-02; v2 2025-10-21 | Trajectory của agent SWE có nhiều lãng phí tốn kém: thăm dò thừa, lặp vòng, không dừng khi đã có lời giải. Nghiên cứu trước chủ yếu chẩn đoán sau khi chạy xong. | SWE-PRM là process reward model (PRM) gọi lúc suy luận, can thiệp trong lúc chạy để phát hiện và sửa hướng lỗi mức trajectory. Dựa trên taxonomy các kiểu lãng phí phổ biến; phản hồi nhẹ, diễn giải được, không sửa policy. | Trên SWE-bench Verified, PRM closed-source nâng tỷ lệ giải từ 40,0% lên 50,6% (+10,6 điểm), tăng nhiều nhất ở task trung bình và khó. PRM theo taxonomy tốt hơn biến thể không hướng dẫn và biến thể chỉ định hành động. Chi phí suy luận thêm thấp nhất 0,2 USD (abstract không nói tính trên đơn vị nào). Abstract không nói có nhãn bước, ngưỡng, báo động giả hay scaffold. | P1 một phần: phát hiện online trên agent SWE, nhưng đích là các kiểu lãng phí theo taxonomy, không phải τ do người gán. Ngược P2: gọi PRM lúc chạy. Không có conformal, không chuyển scaffold. | Trung bình | Có: chạm một nửa điểm (a) (online trên coding agent); abstract chỉ báo tỷ lệ giải, cần xem có đánh giá phát hiện theo nhãn bước không để chốt mức. |

## Căn cứ cho mức đe dọa

### 2609.32514 (CEG-Agent, CEG-Bench): thấp

> "To address these problems, we propose CEG-Agent, a tool-augmented agentic framework for causal diagnosis of agentic traces." (abstract)

> "To evaluate causal trace diagnosis, we further construct CEG-Bench, a fully agent-annotated benchmark with high-confidence, consensus-derived CEG annotations obtained through an Adversarial Agentic Adjudication Protocol (AAAP)." (abstract)

> "We validate the resulting annotations against an expert-curated human gold set, which shows close agreement with the automatic annotations." (abstract)

- Đích là chẩn đoán trace. Nhãn do agent gán; người chỉ dựng tập vàng để kiểm.
- Abstract không nói online, không nói miền coding, không nói ngưỡng hay báo động giả.

### 2610.01256 (DeFA): thấp

> "We introduce DeFA, a dependency-guided framework for agent failure attribution." (abstract)

> "Finally, DeFA uses step evidence and the steps' roles in failure propagation to identify the decisive error, responsible agent, and error category." (abstract)

> "Across Who and When and the Who and When Pro text subset, DeFA achieves the highest responsible-agent and exact step accuracy with all evaluated backbones, and the highest failure-mode accuracy among taxonomy-aligned methods on Pro." (abstract)

- Đây là failure attribution: tìm lỗi quyết định và agent chịu trách nhiệm.
- Abstract không nói online, không nói miền coding, không nói ngưỡng.

### 2608.15242 (LongRCA Bench): trung bình

> "We introduce LongRCA Bench: 1,140 complete failed trajectories from five sources, all human-annotated for responsible roles and earliest decisive root-cause steps." (abstract)

> "Reference roots precede completion by a median of 48 recorded steps; 28.4% of trajectories contain over 100 subsequent steps." (abstract)

> "Even with RCTA, fewer than one quarter of reference roots are recovered exactly." (abstract)

- Nhãn người cho "bước root-cause quyết định sớm nhất" là khái niệm gần τ nhất trong nhóm này. Reviewer có thể đòi đánh giá thêm trên bộ này.
- Chưa tới mức cao: bài định vị trên trajectory thất bại đã hoàn chỉnh. Abstract không nói phát hiện online, không nói 5 nguồn có coding agent không.

### 2610.06001 (AgentSpy): thấp

> "AgentSpy runs the agent in an isolated environment, configured by a declarative specification, and records the system calls and network traffic of the agent and of every process it executes." (abstract)

> "The security analysis applies deterministic rules to the system calls of an execution." (abstract)

> "Among tasks for which all three runs pass outcome-based tests, the agent performs task-unrelated activities in 18% of the cases, reads the grading files in 7%, and does not use the developers' guidance in 17%." (abstract)

- Tín hiệu ở mức hệ điều hành (system call, mạng), phân tích bằng luật.
- Không có τ, không có đặc trưng từ nội dung code agent sinh ra, không có ngưỡng conformal.
- Ghi chú (suy luận của người đọc, không phải nội dung abstract): câu thứ ba cho thấy run qua test vẫn có thể có hành vi lệch task. Điều này liên quan giả định về tập run thành công dùng để hiệu chỉnh (P3), nhưng không đe dọa tính mới.

### 2610.11334 (ReCast): thấp

> "To trace such failures back to their origin, failure attribution has been formulated as the task of identifying the earliest step responsible for the failure." (abstract)

> "Motivated by this observation, we propose ReCast, a step representation learning method that transforms hidden states from a frozen LLM into attribution-oriented step representations." (abstract)

- Đích "bước sớm nhất gây thất bại" gần τ. Nhưng phương pháp cần hidden state của LLM, ngược hướng P2.
- Abstract không nói online, không nói miền coding, không nói ai gán nhãn.

### 2609.38812 (self-verification của terminal agent): thấp

> "To investigate this question systematically, we introduce a diagnostic framework that identifies the first complete solution in each trajectory, determines whether it is objectively correct, and uses this ground truth to quantify the agent's subsequent verification and recovery behavior." (abstract)

> "Applying it to ten terminal agents on TerminalBench2.1, we find that verification is nearly universal after a complete candidate is formed, yet only 61.43\% of incorrect candidates are detected and only 49.36\% of detected errors are successfully repaired." (abstract)

> "Motivated by these findings, we propose Student-Conditioned Verification Distillation (SCVD), which lets the student first produce a candidate solution and distills a stronger teacher's subsequent verification and recovery from the same interaction context." (abstract)

- Đối tượng đo là khả năng agent tự kiểm tra, không phải một detector bên ngoài. Mốc là lời giải hoàn chỉnh đầu tiên, không phải bước lỗi đầu tiên.
- Đóng góp chính là distillation. Không chạm (a)–(c).

### 2603.14465 (AgentProcessBench): trung bình

> "To bridge this gap, we introduce AgentProcessBench, the first benchmark dedicated to evaluating step-level effectiveness in realistic, tool-augmented trajectories." (abstract)

> "The benchmark comprises 1,000 diverse trajectories and 8,509 human-labeled step annotations with 89.1% inter-annotator agreement." (abstract)

> "It features a ternary labeling scheme to capture exploration and an error propagation rule to reduce labeling ambiguity." (abstract)

> "We hope AgentProcessBench can foster future research in reward models and pave the way toward general agents." (abstract)

- Có nhãn bước do người gán và quy tắc lan truyền lỗi. Hai điểm này liên quan trực tiếp cách định nghĩa τ, và reviewer có thể đòi đánh giá thêm trên bộ này.
- Chưa tới mức cao: đích là đánh giá reward model. Abstract không nói phát hiện online, không nói miền coding.

### 2607.28815 (ECLoop): thấp

> "During execution, ECLoop tracks which conditions the agent's runtime trajectory has satisfied and postpones any proposed action whose required conditions remain unmet." (abstract)

> "Evaluated on all 500 instances of SWE-bench Verified with two language models and two agent scaffolds, ECLoop raises Pass@1 by 4.8-11.8 percentage points without model retraining or scaffold changes." (abstract)

- Can thiệp online trên coding agent và chạy trên 2 scaffold, nhưng là phòng ngừa (hoãn hành động), không phát hiện τ.
- Không có ngưỡng, báo động giả hay đặc trưng từ nội dung code.

### 2508.00500 (ProbGuard): trung bình

> "At runtime, the monitor estimates the probability that execution will remain safe from the current state, and triggers an intervention when this probability falls below a user-defined threshold." (abstract)

> "To improve robustness, ProbGuard incorporates semantic validity constraints in the abstraction and admits a PAC-style analysis that characterizes the sample complexity required to certify the learned model under standard assumptions." (abstract)

> "We evaluate ProbGuard in two safety-critical domains: autonomous driving and embodied household agents." (abstract)

- Đây là tiền lệ cho monitor runtime báo trước, dùng mô hình xác suất nhẹ và có ngưỡng. Bài được nhận đăng ASE 2026 (theo trường Comments), nên reviewer SE dễ biết.
- Chưa tới mức cao: ngưỡng do user đặt; PAC dùng để chứng nhận mô hình học được, không phải kiểm soát báo động giả theo run. Miền đánh giá không phải coding.

### 2509.02360 (SWE-PRM): trung bình

> "Prior work has largely treated these errors in a post-hoc manner, diagnosing failures only after execution." (abstract)

> "In this paper, we introduce SWE-PRM, an inference-time Process Reward Model (PRM) that intervenes during execution to detect and course-correct trajectory-level errors." (abstract)

> "On SWE-bench Verified, closed-source PRMs improve resolution from 40.0% to 50.6% (+10.6 p.p.), with the largest gains on medium and hard tasks." (abstract)

- Phát hiện online trên agent SWE, tức chạm một nửa điểm (a).
- Abstract không nói có nhãn bước do người gán, ngưỡng hay báo động giả; kết quả chỉ báo bằng tỷ lệ giải. Detector gọi PRM lúc chạy, ngược P2.
- Cần đọc toàn văn để biết có đánh giá phát hiện theo nhãn bước hay không. Nếu có, mức có thể phải nâng.

## Tổng hợp

- **Mức cao:** không bài nào, trong phạm vi abstract.
- **Mức trung bình:** 2608.15242 (LongRCA Bench), 2603.14465 (AgentProcessBench), 2508.00500 (ProbGuard), 2509.02360 (SWE-PRM).
- **Cần đọc toàn văn:** 2608.15242, 2603.14465, 2509.02360.
- **Khung three-way-scan, theo abstract:**
  - WHY chung:
    - Cần định vị lỗi ở mức bước trong trajectory dài. Lý do: lỗi sớm lan truyền và khó truy nguồn (2609.32514, 2610.01256, 2608.15242, 2610.11334), hoặc lỗi tool-use gây tác dụng phụ không đảo ngược được (2603.14465).
    - Cần can thiệp sớm hơn trong lúc chạy: 2509.02360 phê phán việc chỉ chẩn đoán sau khi chạy xong; 2508.00500 phê phán monitor phản ứng muộn; 2607.28815 hoãn hành động khi chưa đủ bằng chứng.
    - Hai bài còn lại hỏi agent thực sự làm gì (2610.06001) và self-verification của agent đáng tin đến đâu (2609.38812).
  - HOW khác nhau:
    - Failure attribution: framework agentic dựng đồ thị nhân quả (2609.32514), đồ thị phụ thuộc (2610.01256), truy xuất dựa trên tóm tắt đoạn và bản ghi handoff (2608.15242), biểu diễn học từ hidden state (2610.11334).
    - Bộ nhãn bước do người gán (2608.15242, 2603.14465).
    - Can thiệp runtime bằng PRM (2509.02360), DTMC kèm ngưỡng (2508.00500), điều kiện bằng chứng (2607.28815), luật trên system call (2610.06001).
    - Self-verification kèm distillation (2609.38812).
  - WHAT đáng chú ý khi đối chiếu (số theo tác giả):
    - Định vị bước gốc trên trajectory dài còn khó: RCTA đạt 24,1% (2608.15242).
    - Self-verification của terminal agent bắt được 61,43% ứng viên sai (2609.38812).
    - Can thiệp runtime cải thiện kết quả trên SWE-bench Verified: tỷ lệ giải từ 40,0% lên 50,6% (2509.02360); Pass@1 tăng 4,8–11,8 điểm (2607.28815).
  - Khoảng trống chung:
    - Không bài nào kết hợp nhãn bước do người gán với phát hiện online có kiểm soát báo động giả trên coding agent.
    - Không abstract nào nhắc conformal, ngưỡng theo scaffold hay đặc trưng từ nội dung code agent sinh ra.
