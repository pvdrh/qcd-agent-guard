# Khảo sát tính khả thi: dữ liệu, baseline, hook, môi trường máy

Ngày: 2026-10-20. Mục đích: giải quyết các ẩn số trước khi viết plan nghiên cứu (CLAUDE.md §5 mục 2).

Quy ước độ tin cậy giống `docs/2026-10-19-qcd-related-work/related-work.md`:
- **[CARD]**: đọc dataset card hoặc trang repo qua công cụ tóm tắt web.
- **[ROWS]**: xem vài dòng dữ liệu thật qua HF datasets-server (bị cắt ngắn).
- **[MÁY]**: đo trực tiếp trên máy.

Mọi mục ở trạng thái **chưa xác minh bằng tải dữ liệu thật**, trừ mục [MÁY].

## 1. Nguồn nhãn τ chuẩn vàng (human-annotated)

**Failure as a Process (arXiv 2607.09510)** — replication package `github.com/xz-Sean/cli_trajectory_analysis` [CARD]:
- Có nhãn mốc thời gian cho từng run thất bại: `t_err` (lỗi quyết định), `t_commit` (lock-in), `t_surface` (dấu hiệu quan sát đầu tiên).
- 1.794 trajectory, 89 task Terminal-Bench. File chính: `data/traj_data_v2_all89tasks.json` và `data/v2_annotations/`.
- Codebook ở `docs/CODEBOOK.md`.
- Quy trình gán nhãn (theo tác giả): Claude Opus 4.6 soạn nháp, 2 người gán nhãn độc lập duyệt. Weighted κ ≥ 0,94 cho 3 mốc thời gian.
- **Không có trajectory gốc** (README ghi "NO raw trajectories"). **Không ghi license.**
- Hệ quả: muốn dùng làm chuẩn vàng thì phải xin trajectory gốc từ tác giả, hoặc tìm trong log của Terminal-Bench. Cần hỏi cả quyền sử dụng.

**AFTraj-2K (AgentForesight, arXiv 2605.08715)** [CARD]:
- Mảng coding gồm 608 trajectory (HumanEval+/MBPP+, AutoGen/MetaGPT).
- Nhãn do LLM đồng thuận gán, không thấy nói có người kiểm.
- Không rõ đã phát hành dữ liệu chưa; không ghi license.
- Kết luận: không phù hợp làm chuẩn vàng cho bài toán coding agent dạng harness.

## 2. Dữ liệu train/dev (có nhãn kết quả thật)

| Dataset | Kích thước | License | Scaffold / model | Nhãn | Ghi chú |
|---|---|---|---|---|---|
| `nebius/SWE-rebench-openhands-trajectories` [CARD][ROWS] | 67.074 trajectory, 2,08 GB | CC-BY-4.0 | OpenHands v0.54.0 / Qwen3-Coder-480B | `resolved`, `exit_status` | Tool có tham số `command`, `path`, `old_str`, `new_str`, `file_text` → replay edit được. Join được với Docker image của SWE-rebench qua `instance_id`. Chưa thấy trực tiếp output test trong observation (dòng bị cắt). |
| `nebius/SWE-agent-trajectories` [CARD][ROWS] | 80.036 trajectory, 1,11 GB | CC-BY-4.0 + Llama 3.1 License cho output | SWE-agent / 3 model (thấy `swe-agent-llama-70b`) | `target` (13.389 resolved / 66.647 không) | Action dạng text (`edit 23:23 ... end_of_edit`). Observation có traceback và thông báo lint (`F821`, `IndentationError`). Có `eval_logs`. |
| `SWE-bench/SWE-smith-trajectories` [CARD] | 76.002 dòng, 4,22 GB | MIT | SWE-agent / Claude 3.7 Sonnet | `resolved` (có cả run thất bại) | Card ghi "5017 trajectories", không khớp số dòng → cần kiểm tra. |

Nhận xét: có ≥ 2 scaffold (OpenHands, SWE-agent) và ≥ 3 họ model. Đủ để làm thí nghiệm chuyển harness (RQ3).

## 3. Dữ liệu ngoài thực tế

**SWE-chat (`SALT-NLP/SWE-chat`)** [CARD]:
- Bản hiện tại: 17.968 session, 62.333 commit, 707 repo, 47 GB. Đây là living dataset, lớn hơn nhiều so với bản trong paper (~6.000 session).
- License `odc-by`. **Gated**: phải đăng nhập HF và chấp nhận điều khoản (datasets-server trả 401).
- Cột hữu ích: `tool_input_json` (tham số đầy đủ của tool), `content` của `tool_result` (cắt ở 10KB), `prompt_pushback`, `session_success` (LLM gán), `command`, `file_path`.
- Cần ghim snapshot (HF revision) để reproduce.

## 4. Baseline

| Baseline | Code | Ghi chú cho thực nghiệm |
|---|---|---|
| Dubey (2608.02464) | `github.com/sunnydubey1111/agent-trajectory-sentinel`, Apache-2.0, Python ≥ 3.13, CPU [CARD] | Đầu vào cần token log-prob; các dataset ở §2–3 không có → phải bỏ kênh này và ghi rõ trong paper (CLAUDE.md §3). Cần môi trường Python riêng (máy đang dùng 3.10). |
| FSM cycle-rate (2608.23670) | Không tìm thấy link code [CARD] | Phải tự cài lại và validate với số đã công bố trên SWE-agent (theo tác giả: F1 0,904, cycle-rate 0,778). |
| LLM prefix monitor (2607.09510) | Có các oracle variant trong `docs/` của repo [CARD] | Dùng làm baseline LLM-judge. Tốn chi phí API. |
| AgentForesight-7B (2605.08715) | Không rõ đã phát hành | Không chạy được trên GPU 4 GB → loại, ghi lý do. |

## 5. Claude Code hook (docs chính thức, `code.claude.com/docs/en/hooks`) [CARD]

- `PostToolUse` nhận `tool_name`, `tool_input`, `tool_response`, `tool_use_id`, `duration_ms`, cùng các trường chung (`session_id`, `transcript_path`, `cwd`...).
  - Bash: `tool_response` có `stdout`, `stderr`, `interrupted`.
  - Exit code khác 0 đi qua `PostToolUseFailure`, trường `error` bắt đầu bằng `Exit code N`.
- Edit: `tool_input` có `file_path`, `old_string`, `new_string`, `replace_all`.
- Phản hồi cho agent: `PostToolUse` trả `decision: "block"` + `reason`, hoặc `hookSpecificOutput.additionalContext`. `PreToolUse` trả `permissionDecision: "deny"` để chặn bước tiếp theo.
- Plugin: khai báo trong `hooks/hooks.json`; có `${CLAUDE_PLUGIN_ROOT}` và `${CLAUDE_PLUGIN_DATA}` (thư mục lưu trữ bền, dùng cho state và tập hiệu chỉnh).
- Hook **chạy đồng bộ, chặn vòng lặp** theo mặc định; timeout mặc định 600 s, cấu hình được.
- Hệ quả thiết kế: mỗi tool call khởi động một process. Thời gian import thư viện nặng (numpy, lightgbm, torch) sẽ ăn vào ngân sách độ trễ. Nên ưu tiên chạy suy luận chỉ bằng stdlib (model export dạng JSON).

## 6. Môi trường máy [MÁY]

- CPU Intel i5-8300H (4 nhân / 8 luồng); RAM 15,8 GB; GPU GTX 1050 Ti 4 GB.
- Ổ trống: C: 39,8 GB; D: 383,6 GB; **E: 16,1 GB** → dữ liệu thô đặt ở D:.
- Công cụ có sẵn: Python 3.10, uv, Docker, ruff, Node. **Chưa có semgrep.**
- Hệ quả:
  - Không chạy được LLM cục bộ ở quy mô lớn → gán nhãn bằng LLM và baseline LLM-judge phải dùng API.
  - Replay Docker image của SWE-rebench (mỗi image cỡ GB) chỉ làm được với một tập con nhỏ.

## 7. Dataset của 3 paper tham khảo gốc (user yêu cầu ưu tiên tái sử dụng)

Link lấy từ hyperlink nhúng trong PDF ở `paper/` (trích bằng PyMuPDF):

| Paper | Link dữ liệu/code | Đánh giá cho đề tài |
|---|---|---|
| AgentPack (2509.21891) | `huggingface.co/datasets/nuprl/AgentPack` | [CARD] 63 GB JSON, apache-2.0, gated; card ghi 1,3M commit (paper ghi 1,8M edit). Chỉ gồm thay đổi đã được chấp nhận: không có trajectory, không có nhãn âm → không làm nhãn τ được. Có thể dùng làm phân phối tham chiếu "khỏe" cho feature artifact; cần xem schema thật. |
| AIDev (2602.09185) | `huggingface.co/datasets/hao-li/AIDev`; `doi.org/10.5281/zenodo.16899501`; `github.com/SAILResearch/AI_Teammates_in_SE3` | [CARD] v4: 2,74M PR; tập AIDev-pop có 71,7K PR với `pr_reviews`, `pr_review_comments`, `pr_commits`, `pr_commit_details` (patch theo file, bỏ patch lớn). Có `state`, `merged_at`. cc-by-4.0 (repo nguồn giữ license riêng). Mức PR/commit, không phải mức harness → chỉ hợp cho phân tích phụ. |
| SWE-chat (2604.20779) | `huggingface.co/datasets/SALT-NLP/SWE-chat`; `swe-chat.com`; `github.com/SALT-NLP/SWE-chat` (MIT); `github.com/entireio/cli` | Dataset duy nhất có trajectory mức tool call trên harness thật (Claude Code ~85%) → hợp làm dataset chính. Repo code nhỏ (notebook + `swechat.py`), không thấy code replay survival hay 100 nhãn vàng. |

**Độ tin cậy nhãn `prompt_pushback` (theo Baumann et al., 2026, Appendix E.1, Table 6, Table 8)** [PDF]:
- Hai người gán nhãn (đều là tác giả) trên 90 điểm: κ = 0,832 (4 lớp), κ = 0,888 (nhị phân).
- 100 nhãn vàng.
- Model gán nhãn được chọn là model đứng thứ hai về hiệu năng. Accuracy nhị phân của các model nằm trong khoảng 0,69–0,83, trong đó qwen-3.5-9b đạt 0,79. Cần xác minh model nào được dùng thật.

**Trajectory gốc Terminal-Bench cho nhãn vàng của Failure-as-a-Process:**
- README của repo không nói nguồn gốc và không có hướng dẫn lấy.
- Tìm kiếm web không thấy bản công bố chính thức.
- → Không tái sử dụng được nếu không liên hệ tác giả. User chọn không liên hệ, ưu tiên dataset của paper tham khảo.

## Nguồn

- https://huggingface.co/datasets/nuprl/AgentPack
- https://huggingface.co/datasets/hao-li/AIDev
- https://github.com/SALT-NLP/SWE-chat
- https://github.com/xz-Sean/cli_trajectory_analysis
- https://arxiv.org/html/2607.09510
- https://arxiv.org/html/2605.08715v1
- https://huggingface.co/datasets/nebius/SWE-rebench-openhands-trajectories
- https://huggingface.co/datasets/nebius/SWE-agent-trajectories
- https://huggingface.co/datasets/SWE-bench/SWE-smith-trajectories
- https://huggingface.co/datasets/SALT-NLP/SWE-chat
- https://github.com/sunnydubey1111/agent-trajectory-sentinel
- https://arxiv.org/html/2608.23670v1
- https://code.claude.com/docs/en/hooks
