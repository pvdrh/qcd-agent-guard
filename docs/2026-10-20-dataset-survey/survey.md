# Khảo sát dataset để tái sử dụng — phát hiện sớm lỗi / suy giảm chất lượng của coding agent

- **Ngày:** 2026-10-20
- **Yêu cầu (user):** tìm một dataset có sẵn mà các bài báo liên quan đã dùng, rồi xây một mô hình khác train trên dataset đó để trả lời một câu hỏi khác.
- **Phương pháp:**
  - Skill `academic-research-skills:deep-research`, chế độ `three-way-scan` (WHY/HOW/WHAT), mở rộng thêm các trường mô tả dataset.
  - 3 sub agent chạy song song: (A) nhãn mức step/onset; (B) nhãn kết quả mức trajectory; (C) tầng eval (chuỗi PR/commit).
  - Claude tự kiểm chứng lại các ứng viên chính.
- **Mức độ tin cậy:**
  - **[KIỂM]** — Claude đã mở trang hoặc paper và đối chiếu trực tiếp (qua công cụ tóm tắt web).
  - **[SA]** — do sub agent báo cáo, Claude chưa kiểm lại.
  - Mọi citation đều **chưa được user xác minh** (CLAUDE.md §1).
  - Số liệu là của tác giả gốc, không phải số tự đo.
- **AI disclosure:** tài liệu được tổng hợp với sự hỗ trợ của công cụ AI (Claude Code và sub agent). Số liệu cần được kiểm tra lại trước khi đưa vào bản thảo.

---

## 1. Nhánh A — Dataset có nhãn lỗi mức step (onset)

| Dataset · bài gốc | Miền · agent | Nhãn mức step | Kích thước · license | Tin cậy |
|---|---|---|---|---|
| **CodeTraceBench** · CodeTracer, arXiv 2604.11641 (preprint, cs.SE, 04/2026) | **Coding**: SWE-bench + TerminalBench. Agent: OpenHands 1.242, mini-SWE-agent 1.024, Terminus2 923, SWE-agent 127. Model: Claude Sonnet 4, DeepSeek-V3.2, Kimi-K2, GPT-5, Qwen3-Coder-480B (viewer báo 6 giá trị). | `incorrect_stages`, `incorrect_step_ids`, `unuseful_step_ids`, `stages`. Có trường `solved` cho từng run. Do chính tác giả gán: 15% số run được gán đôi, κ = 0,73 cho bước lỗi then chốt (*error-critical step*). | Card ghi 4.316 trajectory (`full` 3.316 + `verified` 1.000); paper ghi 4.354 — không khớp nhau. 3,52 GB, MIT, công khai. | [KIỂM] |
| **Failure as a Process** · arXiv 2607.09510 (preprint) | Coding/CLI trên Terminal-Bench: miniswe, openhands, terminus2; 7 model | Run thất bại có t_err, t_lock, t_obs (theo README). Mọi run có `first_error_step`, `action_segments`, `num_error_events`. Claude Opus 4.6 soạn nháp, 2 người duyệt; κ 0,78–0,94. | 1.794 run đã gán nhãn. Repo chỉ có nhãn, không kèm license. **71,4% số run lấy từ CodeTracer** (tài liệu tham khảo [29] của họ). | [KIỂM] |
| RootSE · TrajAudit, arXiv 2605.26563 | Coding: SWE-bench/Pro/rebench | Bước quyết định sớm nhất; 2 người + 1 trọng tài, κ = 0,78 | 102 run thất bại, MIT | [SA] |
| TRAIL · arXiv 2505.08638 | 30 trace SWE-bench Lite + 118 trace GAIA | Span lỗi + loại lỗi, do 4 chuyên gia gán | 148 trace; gated; card **cấm dùng để train evaluator** | [SA] |
| AFTraj-2K · AgentForesight, arXiv 2605.08715 | Có mảng coding (HumanEval+/MBPP+, AutoGen/MetaGPT) | Bước quyết định: chèn lỗi hoặc LLM đồng thuận | Mảng coding: 361 an toàn / 247 lỗi. CC-BY-4.0 | [KIỂM] số lượng (lần trước); [SA] license |
| TracerTraj · AgenTracer, arXiv 2509.03312 (ICLR 2026) | Coding + math + agentic, đa agent | Bước quyết định: replay phản thực tế hoặc chèn lỗi | 3.208 / 790; chưa rõ license | [SA] |
| StepShield · arXiv 2601.22136 | Vi phạm bảo mật khi code, dữ liệu tổng hợp | Bước bắt đầu lệch; κ = 0,82 | CC-BY-4.0 | [SA] |
| Who&When · arXiv 2505.00212 (ICML 2025) | **Không phải coding** (GAIA, AssistantBench) | Agent chịu trách nhiệm + bước quyết định, do người gán | 184 log thất bại, MIT | [SA] |
| AgentErrorBench · arXiv 2509.25370 | **Không phải coding** | Bước then chốt; κ = 0,55 | 200 run | [SA] |
| agent-trajectory-sentinel · Dubey, arXiv 2608.02464 | **Không phải coding** | τ do chèn lỗi | ~3.500 episode; license hỗn hợp | [KIỂM] (lần trước) |
| MAST-Data · arXiv 2503.13657 (NeurIPS 2025) | Một phần coding (ChatDev, MetaGPT) | **Chỉ có nhãn mức trace**, không có onset | 1.642 trace, CC-BY-4.0 | [SA] |

---

## 2. Nhánh B — Trajectory SWE có nhãn kết quả, kèm các bài đã dùng để dự đoán hoặc dừng sớm

| Dataset | Kích thước · license | Bài đã dùng (kết quả theo tác giả) | Tin cậy |
|---|---|---|---|
| `nebius/SWE-agent-trajectories` | 80.036 trajectory; CC-BY-4.0, cộng thêm điều khoản Llama 3.1 | **FSM** (arXiv 2608.23670): AUROC 0,799. Monitor online đạt precision 85,9%, recall 95,5%, F1 0,904, so với 0,914 của baseline "báo mọi run"; tỷ lệ thất bại 84,3%; GBDT 200 cây, depth 3. *Mức lift 1,02× là sub agent tự suy ra, paper không ghi.* Nghiên cứu "Behavioral Consistency" (arXiv 2608.13598): AUC 0,690. | [KIỂM] FSM; [SA] Behavioral Consistency |
| `SWE-bench/SWE-smith-trajectories` | 76.002 dòng; MIT | FSM (con số trên SWE-smith **chưa kiểm được**); Behavioral Consistency | [KIỂM] card; [SA] số liệu |
| SWE-bench/experiments (GitHub) | Nhiều submission, **không có license** | **EarlyEval** (arXiv 2609.02783): 2 bộ phân loại LightGBM; bỏ được 13–26% số step, tiết kiệm tới 44,1% input token, độ chính xác 89–97%, resolve rate lệch khoảng 1–2 điểm %; ngưỡng là "calibrated confidence threshold", không có đảm bảo hình thức. Nguồn dữ liệu chính xác chưa rõ. | [KIỂM] abstract EarlyEval; [SA] nguồn |
| `tarsur385/swebench-verified-trajectories` | 10 model × 500 task; MIT | "Testing-Driven Reliability Audit" (arXiv 2609.25647): sai số hiệu chỉnh vẫn còn khi chuyển sang model chưa thấy | [SA] |
| `harborframework/terminal-bench-2-leaderboard` | 40,3 GB; Apache-2.0; **có trajectory của Claude Code** | EarlyEval (nhóm TerminalBench) | [SA] |
| `nebius/SWE-rebench-openhands-trajectories` | 67.074 trajectory; CC-BY-4.0 | Chưa thấy bài nào dùng để dự đoán | [KIỂM] card |
| SWE-Gym, R2E-Gym, CoderForge, OpenHands eval outputs | — | Các verifier xếp hạng run **sau khi kết thúc** (best@k) | [SA] |
| Không công bố dữ liệu | — | FailFast-RestartSmart (arXiv 2608.03222): tiết kiệm 14,6–20,4% token ở FPR mục tiêu 5%. StopLoss (arXiv 2610.25525): tác giả tự ghi ngưỡng "không phải đảm bảo khi lệch phân phối". | [SA] |

---

## 3. Nhánh C — Tầng eval (chuỗi PR/commit theo thời gian)

| Dataset | Đặc điểm | Bài đã dùng | Tin cậy |
|---|---|---|---|
| AIDev v3/v4/v5 | Mức PR. v4 có 2,74M PR. Có `state`, `merged_at`, trạng thái review. Không có trường CI, không có trường model. CC-BY-4.0. | 62 bài trong MSR'26 Mining Challenge đều là phân tích hồi cứu: tỷ lệ chấp nhận, revert, SonarQube, CI/CD, bảo mật | [KIỂM] card; [SA] danh sách bài |
| Agents in the Wild (Zenodo 15846865) | Mức PR, 28,8 GB, CC0, có PR của người làm nhóm đối chứng | Agarwal et al., arXiv 2607.07980 | [SA] |
| MOSAIC-agentic-3m | 111.969 PR, GPL-3.0, 06–08/2025 | Bài gốc (MSR'26) | [SA] |
| SWE-chat | Có trường `model` theo từng dòng → thời điểm đổi model đã có sẵn trong dữ liệu | Chỉ có bài gốc | [KIỂM] card |
| Mốc thay đổi đã biết | Postmortem của Anthropic (lỗi định tuyến từ 05/08/2025, sửa xong 04/09/2025); GPT-5-Codex (15/09/2025); Claude Sonnet 4.5 (29/09/2025) | — | [SA] |

---

## 4. WHY / HOW / WHAT của các bài gốc quan trọng

**CodeTracer** (arXiv 2604.11641) [KIỂM]
- **WHY:** debug coding agent rất khó; lỗi sớm có thể lan dây chuyền sang các bước sau.
- **HOW:**
  - Dựng cây trạng thái phân cấp từ log, rồi dùng LLM định vị *error-critical step* — "quyết định sớm nhất gây ra chuỗi lỗi".
  - Run được chia 5 giai đoạn: kiểm môi trường, cài phụ thuộc, khảo sát/debug, vá, kiểm tra.
- **WHAT:**
  - Macro F1 mức step: GPT-5 dùng CodeTracer đạt 48,02, so với 18,78 khi chỉ prompt trực tiếp. Claude Sonnet 4: 46,57. DeepSeek-V3.2: 46,14.
  - Chi phí 31,1K–56,8K token mỗi instance.
  - **Chỉ đánh giá offline, sau khi run kết thúc.** Không báo cáo báo động giả trên các run thành công.

**Failure as a Process** (arXiv 2607.09510) [KIỂM]
- **WHY:** nhìn thất bại như một quá trình: lúc khởi phát, lúc không còn cứu được, lúc lộ ra ngoài.
- **HOW:** 1.794 run được gán nhãn; monitor là LLM (Claude Sonnet 4.6) đọc phần đầu của run.
- **WHAT:**
  - Median: t_err ở bước 7, t_lock ở bước 12, t_obs ở bước 16.
  - Monitor có median lead time bằng 0; chỉ 3,7–8,7% lỗi bị phát hiện trước lock-in; recall 18,2–28,8%; FP 2–3%.

**FSM** (arXiv 2608.23670) và **EarlyEval** (arXiv 2609.02783) [KIỂM một phần]
- **WHY:** dừng sớm các run sẽ thất bại để tiết kiệm chi phí.
- **HOW:** feature hành vi kết hợp GBDT/LightGBM.
- **WHAT:** như bảng ở §2. Không có đảm bảo báo động giả.

---

## 5. Tổng hợp

- **WHY chung:** phát hiện và định vị lỗi của agent càng sớm càng tốt, để can thiệp kịp và đỡ tốn chi phí.
- **HOW khác nhau:**
  - LLM offline: CodeTracer, TrajAudit.
  - LLM online: monitor của Failure-as-a-Process, AgentForesight-7B.
  - Feature + cây quyết định: FSM, EarlyEval, Behavioral Consistency.
  - ESN + CUSUM: Dubey (dữ liệu không phải coding).
- **Khoảng trống chung** (đúng với mọi nguồn đã đọc ở cả 3 nhánh): chưa có công trình nào trên dữ liệu **coding** đáp ứng **cùng lúc** cả 4 yêu cầu:
  1. đảm bảo báo động giả có thể chứng minh được;
  2. đo độ trễ phát hiện tính bằng step so với onset do **người** gán;
  3. đo chi phí mỗi step khi chạy CPU, không dùng LLM;
  4. chuyển sang scaffold khác chỉ bằng hiệu chỉnh lại, không train lại.

  Đây là suy luận của Claude, rút ra từ các nguồn đã đọc. **Chưa phải** tìm kiếm có hệ thống theo chuẩn PRISMA.

---

## 6. Ba phương án

| | A — CodeTraceBench (+ mốc thời gian của Failure-as-a-Process) | B — Trajectory SWE có nhãn kết quả | C — Tầng eval: AIDev (+ Agents in the Wild) |
|---|---|---|---|
| **Câu hỏi khác** | Detector online chỉ dùng CPU có báo động gần onset do người gán không? Có giữ được tỷ lệ báo động giả (PFA) ≤ α trên các run thành công không, và tốn bao nhiêu chi phí? | Dừng sớm có đảm bảo về tỷ lệ dừng nhầm run thành công không? Có chuyển được sang scaffold khác không? | Phát hiện được thay đổi chất lượng PR của agent nhanh đến đâu, với ARL₀ cố định, quanh các mốc thay đổi đã biết? |
| **Mô hình khác** | GBDT nhẹ + CUSUM + hiệu chỉnh conformal (#8). Bài gốc dùng LLM offline. | Như #8. Bài gốc dùng GBDT hoặc LightGBM, không có đảm bảo. | CUSUM hoặc e-detector trên chuỗi PR. Bài gốc là phân tích hồi cứu. |
| **So với số đã công bố** | Có: macro F1 định vị step của CodeTracer; số liệu của monitor LLM trong Failure-as-a-Process trên phần run trùng nhau. | Có: FSM, EarlyEval trên cùng nguồn dữ liệu. | Chỉ so được định tính, vì các bài gốc không có metric phát hiện. |
| **Nhãn τ** | **Có, do người gán** (κ = 0,73) | Không — chỉ có kết quả cuối run | Không — chỉ có mốc ngoài và dữ liệu chèn |
| **Khớp các quyết định** | Khớp #0, #2, #3, #7, #8. Chỉ cần thay #9. Có sẵn 4 scaffold để làm RQ3. | Khớp phần lớn; #2 yếu đi vì không có τ | Mâu thuẫn #2 (giám sát trong session) và cách đóng gói plugin ở #0 |
| **Rủi ro** | Bài gốc là preprint. Nhãn do chính tác giả gán. Một phần TerminalBench không phải task viết code. Số run thành công chưa biết. | Hướng này rất đông: ≥ 4 preprint ra trong 08–10/2026 | Tín hiệu bị pha loãng, kết quả PR đến chậm, nhiều yếu tố gây nhiễu |

**Đề xuất của Claude:** A. Lý do: chỉ A có nhãn τ do người gán, nên giải quyết được đúng vấn đề nhãn của hướng SWE-chat cũ. A cũng so sánh được trực tiếp với số đã công bố và giữ nguyên các quyết định #0–#8. B có thể làm kiểm chứng ngoài nếu cần. C để ở Future Work.

---

## 7. Ẩn số cần kiểm ở P0 nếu chọn A

1. Số run thành công/thất bại; hai split `full` và `verified` có trùng nhau không; vì sao card ghi 4.316 còn paper ghi 4.354.
2. File `.tar.zst` có đủ tool call, tham số edit và output lệnh để tính feature 3 kênh không.
3. Có ghép được `case_id` (`task__scaffold__model`) của Failure-as-a-Process với (`task_name`, `agent`, `model`, `trial_name`) của CodeTraceBench không. TerminalBench có nhiều trial cho cùng một tổ hợp, nên có thể ghép nhầm.
4. File của run thất bại trong Failure-as-a-Process có t_err / t_commit / t_surface không (file mẫu đã xem là run thành công nên không có). File `results/oracle_results*.json` có kết quả theo từng trajectory không.
5. Repo Failure-as-a-Process không có license → chỉ dùng nhãn để đánh giá và trích dẫn, không phân phối lại.

---

## Nguồn (Claude đã mở trực tiếp)

- https://huggingface.co/datasets/NJU-LINK/CodeTraceBench
- https://arxiv.org/abs/2604.11641 · https://arxiv.org/html/2604.11641v3
- https://arxiv.org/html/2607.09510
- https://api.github.com/repos/xz-Sean/cli_trajectory_analysis/contents/data/v2_annotations
- https://raw.githubusercontent.com/xz-Sean/cli_trajectory_analysis/main/data/v2_annotations/acl-permissions-inheritance__miniswe__claude.json
- https://api.github.com/repos/xz-Sean/cli_trajectory_analysis/contents/results
- https://arxiv.org/html/2608.23670
- https://arxiv.org/abs/2609.02783

## Nguồn do sub agent báo cáo (chưa kiểm lại)

- Nhánh A: https://huggingface.co/datasets/dengdan1999/RootSE · https://huggingface.co/datasets/PatronusAI/TRAIL · https://huggingface.co/datasets/ZBox008003/AFTraj · https://github.com/bingreeky/AgenTracer · https://github.com/glo26/stepshield · https://huggingface.co/datasets/Kevin355/Who_and_When · https://github.com/ulab-uiuc/AgentDebug · https://huggingface.co/datasets/sunnydubey1111/agent-trajectory-sentinel · https://huggingface.co/datasets/mcemri/MAST-Data
- Nhánh B: https://github.com/SWE-bench/experiments · https://huggingface.co/datasets/tarsur385/swebench-verified-trajectories · https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard · https://arxiv.org/abs/2608.13598 · https://arxiv.org/abs/2609.25647 · https://arxiv.org/abs/2608.03222 · https://arxiv.org/abs/2610.25525 · https://arxiv.org/abs/2610.13356
- Nhánh C: https://zenodo.org/records/15846865 · https://huggingface.co/datasets/AISE-TUDelft/MOSAIC-agentic-3m · https://arxiv.org/abs/2607.07980 · https://2026.msrconf.org/track/msr-2026-mining-challenge · https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues
