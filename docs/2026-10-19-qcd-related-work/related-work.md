# Khảo cứu related work — QCD cho chất lượng code do AI coding agent sinh ra

Ngày: 2026-10-19. Trạng thái: bản khảo cứu sơ bộ, **chưa đưa vào bản thảo**.

## Quy ước độ tin cậy

- **[PDF]**: Claude đã đọc full text từ file trong `paper/`.
- **[TÓM TẮT]**: Claude chỉ đọc abstract/HTML qua công cụ tóm tắt web; chưa đọc full PDF. Số liệu có thể sai lệch do bước tóm tắt.
- Mọi citation dưới đây ở trạng thái **chưa xác minh** theo CLAUDE.md §1 cho đến khi user tự tra.
- Mọi số liệu là **theo tác giả gốc**, không phải số liệu tự đo.

## 1. Ba paper tham khảo gốc (nguồn dữ liệu)

| Paper | Nội dung chính | Vai trò với đề tài | Độ tin cậy |
|---|---|---|---|
| AgentPack — Zi et al., arXiv 2509.21891 | 1,8 triệu code edit do Claude Code, Codex, Cursor Agent đồng tác giả với người, trên GitHub đến 10/2025 | Dữ liệu edit ở mức commit/PR; chỉ gồm thay đổi đã merge (thiếu mẫu âm) | [PDF] |
| AIDev — Li, Zhang, Hassan, arXiv 2602.09185 (MSR '26) | 932.791 PR do 5 agent tạo, 116.211 repo; tập con 33.596 PR có review, commit, timeline | Nhãn ở mức PR (merge/reject, review); chuỗi theo thời gian cho tầng eval | [PDF] |
| SWE-chat — Baumann et al., arXiv 2604.20779 | ~6.000 session thật, 63K prompt, 355K tool call; 85% từ Claude Code; có attribution người/agent mức dòng | Nguồn trajectory thực tế duy nhất ở tầng harness | [PDF] |

Chi tiết SWE-chat liên quan trực tiếp đến thiết kế (theo Baumann et al., 2026):
- Có thể replay từng tool call sửa file theo thứ tự thời gian để tính provenance từng dòng (Appendix C.2).
- Code survival rate 44,3%; agent self-overwrite 9,3% (Table 3).
- User pushback sau 39% số turn, interrupt 3,3–6,0% (Figure 8). Nhãn pushback do LLM gán; tác giả khuyến cáo không dùng trực tiếp mà chưa kiểm chứng thêm (Appendix A).
- Phần lớn session thất bại không được ghi lại, vì user bỏ thì log không được commit (Appendix A). Đây là thiên lệch sống sót.
- Một phần lớn dữ liệu đến từ chính repo của Entire.io (Appendix A).
- Dataset trên Hugging Face: `SALT-NLP/SWE-chat`.

## 2. Công trình cạnh tranh trực tiếp

| Công trình | Phương pháp | Kết quả (theo tác giả) | Giới hạn liên quan đến đề tài | Độ tin cậy |
|---|---|---|---|---|
| Dubey, "Real-Time Detection and Repair of LLM Agent Failures", arXiv 2608.02464 | Ensemble echo-state network one-class kết hợp CUSUM theo từng kênh; train chỉ trên run khỏe; kênh gồm embedding hash, token surprisal, metadata hành động | ~200µs/bước; bắt 0,71 lỗi ở budget báo động giả 5%; AUROC 0,872 | Không có tác vụ coding/SWE; ngưỡng là quantile thực nghiệm, không có đảm bảo ARL; chuyển deployment không hiệu chỉnh lại thì AUROC 0,527; tác giả nêu lỗi "plausible-but-wrong" không phát hiện được từ telemetry | [TÓM TẮT] |
| Zhao et al., "Failure as a Process", arXiv 2607.09510 | Phân tích 3.843 trajectory CLI coding agent (Terminal-Bench, 7 model, 3 scaffold); monitor dựa trên LLM (Claude Sonnet 4.6) đọc prefix | Median lỗi quyết định ở bước 7, lock-in ~bước 12; median lead time = 0; chỉ 3,7–8,7% lỗi được báo trước lock-in; recall 18,2–28,8% | Monitor là LLM nên đắt và chậm; không phải QCD | [TÓM TẮT] |
| Cho et al., "Automata from Agent Traces", arXiv 2608.23670 | Gộp trace thành FSM 7–43 trạng thái; monitor online trên prefix | AUROC tối đa 0,94; dựng FSM trong mili giây | Không có khung QCD/đảm bảo báo động giả; tác giả cho rằng harness quyết định topology hành vi nhiều hơn LLM | [TÓM TẮT] |
| AgentForesight, arXiv 2605.08715 | Auditor 7B train bằng RL, online auditing | Cải thiện đến +19,9%; sai số định vị bước thấp hơn ~3 lần so với model proprietary | Quá nặng cho harness | [TÓM TẮT] |

## 3. Nền tảng lý thuyết QCD

| Công trình | Ý chính | Độ tin cậy |
|---|---|---|
| Neural network-based CUSUM (OpenReview `_LBb7fPtns`) | Đưa output mạng neural ước lượng log-likelihood ratio vào CUSUM; phân tích ARL/EDD | [TÓM TẮT] |
| Score-based CUSUM — Wu et al., arXiv 2302.00250; robust variant arXiv 2407.11094 | Thay likelihood ratio bằng hiệu Hyvärinen score cho mô hình không chuẩn hóa | [TÓM TẮT] |
| E-detectors — Shin, Ramdas, Rinaldo, arXiv 2203.03532 (NEJSDS) | Khung phi tham số cho sequential change detection, cận ARL không tiệm cận | [TÓM TẮT] |
| Veeravalli & Banerjee, arXiv 1210.5552; Xie et al., arXiv 2104.04186 | Tổng quan QCD cổ điển | [TÓM TẮT] |

## 4. Khoảng trống (suy luận của Claude, chưa kiểm chứng đầy đủ)

Dựa trên các tóm tắt ở §2, chưa thấy công trình nào **đồng thời**:
1. Dùng tín hiệu từ artifact code (lint/type/test/bảo mật/sửa test) làm kênh phát hiện.
2. Có đảm bảo báo động giả chứng minh được.
3. Chuyển giữa các harness mà không train lại.
4. Đủ nhẹ để chạy trong hook của harness.

Kết luận này chỉ có giá trị sau khi đọc full text 4 công trình ở §2. Đây là ẩn số cần giải quyết trước khi chốt định vị đóng góp.

## 5. Đề xuất đang chờ duyệt (Q1, Q2 trong decisions.md)

- **Q1 — change:** τ = thời điểm lỗi quyết định trong session. Metric: tỷ lệ phát hiện trước lock-in ở mức PFA mỗi session ≤ α, kèm EDD và chi phí (ms/bước, $/session). Nhãn τ lấy từ 3 nguồn kiểm chéo: chèn lỗi bán tổng hợp; LLM gán nhãn trên trajectory có nhãn resolved, kèm human check một mẫu; pushback/interrupt trên SWE-chat.
- **Q2 — tín hiệu:**
  - Kênh artifact code: delta lint/type; pass/fail test parse từ output; sửa/xóa assert, thêm skip; delta semgrep; self-overwrite; kích thước diff.
  - Kênh process: exit code; lệnh lặp; lỗi lặp; cycle rate kiểu FSM.
  - Kênh bám yêu cầu: trùng lặp từ vựng với mô tả task.
  - Không gọi LLM lúc chạy.
- **Hướng mô hình sơ bộ:** scorer nhỏ distill từ LLM-judge, kết hợp CUSUM và hiệu chỉnh ngưỡng conformal trên tập session khỏe theo harness. Kỳ vọng PFA ≤ α với mẫu hữu hạn dưới giả định các session exchangeable. Giả định này cần kiểm tra.

## 6. Dataset ứng viên (chưa kiểm tra license/schema trực tiếp)

| Dataset | Mô tả (theo nguồn thứ cấp) | Mục đích |
|---|---|---|
| `nebius/SWE-rebench-openhands-trajectories` | 67.074 trajectory OpenHands + Qwen3-Coder-480B, có trường `resolved`; license CC-BY-4.0 (theo GitHub issue, chưa xác minh) | Train/dev |
| `nebius/SWE-agent-trajectories` | 80.036 trajectory SWE-agent | Kiểm tra chuyển harness |
| `SWE-bench/SWE-smith-trajectories` | Trajectory SWE-smith | Train/dev |
| `SALT-NLP/SWE-chat` | 5.851 session (theo dataset card) | Validate ngoài thực tế |

## 7. Đóng gói

- Nộp vào marketplace chính thức qua form `claude.ai/settings/plugins/submit` hoặc `platform.claude.com/plugins/submit`. Việc đưa vào do Anthropic quyết định. Có thể tự phân phối qua marketplace riêng (theo docs Claude Code, chưa đọc trực tiếp).
- Hành vi chặn/feedback của hook `PostToolUse`/`PreToolUse` cần kiểm tra trong docs chính thức trước khi thiết kế plugin.

## Nguồn

- https://arxiv.org/abs/2608.02464
- https://arxiv.org/abs/2607.09510
- https://arxiv.org/abs/2608.23670
- https://arxiv.org/html/2605.08715v1
- https://openreview.net/pdf?id=_LBb7fPtns
- https://arxiv.org/pdf/2302.00250
- https://arxiv.org/html/2407.11094v4
- https://arxiv.org/abs/2203.03532v3
- https://arxiv.org/pdf/1210.5552
- https://arxiv.org/pdf/2104.04186
- https://huggingface.co/datasets/SALT-NLP/SWE-chat
- https://nebius.com/blog/posts/openhands-trajectories-with-qwen3-coder-480b
- https://code.claude.com/docs/en/discover-plugins
- https://www.claude.com/docs/plugins/submit
