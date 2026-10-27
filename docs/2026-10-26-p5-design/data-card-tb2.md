# Data card TB2 (RQ4, amendment 5) — phần cấu trúc, đợt 1

## Nguồn, mục đích và xử lý sau khi tải

**Nguồn.** Hugging Face dataset `harborframework/terminal-bench-2-leaderboard` (license Apache-2.0 theo amendment 5 G1.1), revision `572b2614be2c0cb2527e14f5b1e4026f1072e6c1`, thư mục JOB `submissions/terminal-bench/2.0/ClaudeCode__GLM-4.7/2026-02-06__13-08-08/`: bài nộp Terminal-Bench 2.0 duy nhất có harness Claude Code trong 75 bài nộp; model bên dưới là GLM-4.7; chạy bằng Harbor.
Link: https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard/tree/572b2614be2c0cb2527e14f5b1e4026f1072e6c1/submissions/terminal-bench/2.0/ClaudeCode__GLM-4.7/2026-02-06__13-08-08

- Lệnh tải: `python -I -X utf8 qcd/tb2.py download --stage sessions`.
- Mẫu đường dẫn đợt 1: `qcd/tb2.py` `PATTERNS["sessions"]` (session chính `agent/sessions/projects/*/*.jsonl`, session subagent `…/*/subagents/*.jsonl`, `config.json` của trial và của job).
- Nơi lưu: `data/raw/tb2/572b261/`, là junction sang D: (`data/raw/tb2` → `D:\t`, xem Ghi chú vận hành), không commit.
- Checksum: `data/tb2-572b261.sessions.sha256` (918 file).
- Run: `results/p5-download/20261027-102718_seed0`; `started_at` 2026-10-27T09:28:23 (giờ máy, +07:00; sau commit chốt amendment 5 `e7ea608`, 2026-10-27T08:24:51+07:00); `code_commit` `048062f9cb9282dd17c9d0666a23e4ccdba38c6f`, `code_dirty: false`; `trials: 445`.

**Tải để làm gì.** RQ4 (amendment 5): phát lại các phiên Claude Code thật của trial TB2 qua bộ chuyển đổi và plugin, để đo (a) độ trễ tính toán của hook (G6); (b) PFA và độ trễ phát hiện của M1 so với B0 trên dữ liệu ngoài CodeTraceBench (G5). Tải hai đợt. Đợt 1 chỉ có transcript session và config, không có file kết cục (reward.txt, result.json, exception.txt, agent/claude-code.txt), để mọi quy tắc đọc dữ liệu và code RQ4 được chốt (commit đóng băng) trước khi thấy kết cục. Đợt 2 tải kết cục, chỉ sau commit đóng băng (G8).

**Xử lý sau khi tải.**
- Task 5 (đợt 1): `tb2.structure` đếm loại bản ghi mỗi trial → `table.csv` của run; data card phần cấu trúc; ước tính thời gian đo độ trễ (điểm dừng 4); không tính thống kê M1/B0 nào.
- Task 6: chuyển tool call thành step (`to_step`/`batch_steps`), test parity hook với JSONL trên cả chuỗi.
- Task 7: train lại M1-6 và M1-DS, bỏ 89 task TB2 khỏi dữ liệu train.
- Task 8: plugin `qcd-monitor`.
- Task 9–10: code đánh giá RQ4 và độ trễ, code review, commit đóng băng.
- Task 11: tải đợt 2 (kết cục), phân loại S/F theo G1.5, điểm dừng 3.
- Task 12: chạy RQ4, số liệu ghi vào `results/`.
- Task 13: báo cáo số liệu, chờ user duyệt.

**Ghi chú vận hành (không đổi quy tắc).** Lần tải đầu (cùng code) lỗi `FileNotFoundError` vì đường dẫn file tạm của `huggingface_hub` (`.cache/huggingface/download/…incomplete`) dài đúng 260 ký tự, vượt MAX_PATH của Windows (LongPathsEnabled = 0). Không có run nào được ghi. Khắc phục chỉ ở môi trường: `data/raw/tb2` là junction sang `D:\t` (đường dẫn thật ngắn hơn); code không đổi. Thư mục dở dang của lần lỗi đã xóa.

## Cấu trúc (đợt 1)

Mọi số lấy từ `results/p5-download/20261027-102718_seed0/table.csv`, tính bằng `python -I -X utf8 docs/2026-10-26-p5-design/data-card-tb2-stats.py results/p5-download/20261027-102718_seed0/table.csv <config.json của job>` (pandas: `sum` các cột `n_*`, đếm `has_session`/`parse_error`, cộng dồn `Counter` các cột JSON `validation_tools`, `errors_kept`, `shell_noexit_heads`, `tools`; tham số thứ hai in các khóa phiên bản trong `config.json` của job, cho dòng M8).

| Mục | Giá trị |
|---|---|
| Trial | 445 |
| Trial có session (`has_session`) | 439 (6 không có: `llm-inference-batching-scheduler__dXLFR3U` và 5 trial `pytorch-model-recovery__*`) |
| `parse_error` | `JSONDecodeError`: 3 (cả 3 là `password-recovery__*`) |
| `sub_parse_error` | 0 |
| Trial vào tập phát lại (`has_session`, `parse_error` rỗng) | 436 |
| `n_main_files` (tổng) / trial có `n_main_files > 1` | 439 / 0 |
| Trial có `n_runs > 1` | 0 |
| Trial có `n_compact > 0` (tổng `n_compact`) | 4 (4) |
| `n_calls` | 21077 |
| `n_rejected` | 186 (`n_validation` 186; `n_permission` 0; `n_interrupted` 0) |
| `n_no_result` | 30 |
| `n_sub_files` / `n_sub_calls` / `n_sub_batches` | 33 / 1049 / 444 |
| `n_dup_tool_use` | 0 |
| `n_shell_err_noexit` | 0 (`shell_noexit_heads` rỗng; không có nhóm dạng `P…[Ee]xit (code\|status) N` nên phản ứng G2.6 không kích hoạt, `EXIT` giữ nguyên) |
| `versions` | `2.1.34`: 436 trial; trống: 9 trial |
| Phiên bản Harbor (M8) | không đọc được: khóa phiên bản duy nhất trong `config.json` của job là `datasets[0].version` = "2.0" (phiên bản Terminal-Bench), không có phiên bản Harbor |
| `n_batches` (lô có call hook thấy) | 19541 |

`validation_tools` gộp (call bị chặn `<tool_use_error>` theo `tool_name`, I1): Edit 83, Read 42, Write 29, webReader 8, TodoWrite 6, analyze_image 6, TaskStop 5, mcp__web-search-prime__webSearchPrime 4, mcp__web-reader__webReader 1, và hai tên rác do model sinh sai định dạng (1 mỗi tên): một tên là đoạn văn bản kết thúc bằng `<tool_call>Write`, một tên là `<tool_call>Bash`.

`errors_kept` gộp (I6): Bash 2384, Read 7, AskUserQuestion 1.

`tools` (mọi `tool_name` có mặt, tính trên call của run chính): Bash 12875, Write 2427, Read 1737, Edit 1692, TodoWrite 1530, Grep 294, WebSearch 182, TaskOutput 174, Glob 68, TaskStop 43, Task 33, webReader 8, analyze_image 6, mcp__web-search-prime__webSearchPrime 4, AskUserQuestion 1, mcp__web-reader__webReader 1, cộng hai tên rác nói trên. Bảng kind theo G2 áp ở Task 6; mọi tên ngoài bảng G2 thành `other`: ở đây cần Task 6 đối chiếu danh sách này với bảng (chưa làm ở Task 5).

## Ước tính độ trễ (điểm dừng 4)

N = Σ(`n_runs` + `n_batches` + `n_sub_batches`) trên 436 trial của tập phát lại = **20421** lần gọi hook. E = N × 0,191 s × 3 chế độ = 11701 s = **3,25 giờ**. 3,25 h ≤ 6 h: **điểm dừng 4 không kích hoạt.**
