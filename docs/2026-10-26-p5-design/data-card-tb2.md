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

## Dữ liệu train M1-6 và M1-DS (Task 7)

**Nguồn.** Features của CodeTraceBench trong `data/processed/codetracebench-aa213b8` (từ P1/P2). `inputs_sha256` (lấy từ `params.json`, hai run giống nhau): `runs.parquet` 05b8d175975465be25766b87cc8c1d99b91a12acfca9373977e9463cad52b7de; `steps.parquet` 03c5d3697bf58d4a9a016fd355590893acd9435445639e1bba6f8c67168bd5e5; `features.parquet` 0bb92e6cd57a671a9845f56ef4a36cf5a8f865db26fa4714af5121345152d3c9. Không dùng dữ liệu TB2 để train hay tính thống kê nào.

**Mục đích.** Model đóng gói trong plugin và đánh giá ở RQ4 (amendment 5 G3). M1-6 dùng run của cả 6 model nguồn; M1-DS chỉ dùng run `DeepSeek/`, vì là ứng viên phát hành khi giấy phép hạn chế các nguồn còn lại.

**Xử lý.** Giữ quần thể S và F⁺; loại các run có `task_name` thuộc 89 task TB2 liệt kê trong `table.csv` của run tải đợt 1 (`results/p5-download/20261027-102718_seed0`); tune bằng CV 5 fold với mục tiêu Phần B §4 không có ràng buộc D13 (`objective_any`); fit cuối trên cả 5 fold với seed 0–4; xuất sang định dạng marshal gọn, tự kiểm parity với LightGBM.

| | M1-6 | M1-DS |
|---|---|---|
| Run | `results/p5-train/20261027-105428_seed0` | `results/p5-train/20261027-110119_seed0` |
| OpenHands S / F⁺ | 441 / 221 | 55 / 29 |
| SWE-agent S / F⁺ | 94 / 15 | 0 / 0 |
| Terminus2 S / F⁺ | 215 / 163 | 58 / 21 |
| mini-SWE-agent S / F⁺ | 231 / 205 | 18 / 61 |
| Tổng S / F⁺ | 981 / 604 | 131 / 111 |
| `pi` | 0,33864383626919964 | 0,3228882833787466 |
| `selected` (config_id) | 8 (num_leaves 15, lr 0,1, n_estimators 600, min_child_samples 50, feature_fraction 1,0, bagging_fraction 0,7, lambda_l2 0, delta 0, c 3) | 20 (num_leaves 63, lr 0,03, n_estimators 600, min_child_samples 20, feature_fraction 1,0, bagging_fraction 0,7, lambda_l2 1, delta 0, c inf) |
| `parity_max_abs_diff` | 0,0 | 0,0 |
| `seconds` | 308,7 | 387,0 |
| `code_dirty` | false | false |

Tổng đếm khớp giá trị kỳ vọng của amendment 5 (M1-6: S 981, F⁺ 604; M1-DS: S 131, F⁺ 111). M1-DS không có run SWE-agent nào: `runs.parquet` của CodeTraceBench không có run DeepSeek nào với SWE-agent ngay cả trước khi bỏ task TB2 (run DeepSeek theo scaffold: OpenHands 214, Terminus2 217, mini-SWE-agent 312; kiểm 2026-10-27 bằng `groupby('agent')` trên `data/processed/runs.parquet`).

## Kết cục (đợt 2, Task 11)

### Nguồn, mục đích và xử lý sau khi tải

- **Nguồn:** cùng dataset `harborframework/terminal-bench-2-leaderboard`, revision `572b2614be2c0cb2527e14f5b1e4026f1072e6c1`, JOB `submissions/terminal-bench/2.0/ClaudeCode__GLM-4.7/2026-02-06__13-08-08` như đợt 1. File theo `PATTERNS["outcomes"]` của `qcd/tb2.py`: `*/verifier/reward.txt`, `*/result.json`, `*/exception.txt`, `*/agent/claude-code.txt`, `result.json` của job. Lệnh: `python -I -X utf8 qcd/tb2.py download --stage outcomes --freeze 36cf0f4`. Run: `results/p5-download/20261027-140019_seed0` (`started_at` 2026-10-27T13:56:32, sau commit a902d34 lúc 12:58:42+07:00; `code_commit` a902d34f2bb06265d3329f6e5a3a6fc5aa517359; `code_dirty` false; `freeze_diff_stat` rỗng; 445 trial). Checksum: `data/tb2-572b261.outcomes.sha256` (2301 dòng, sha256 của file là 4ac34ebd035afcacc33350f3e97f11ad04ab3aff67fd68965918c3980bd3432e).
- **Mục đích:** nhãn S/F cho RQ4 (amendment 5 G1.5). Kiểu exception chỉ dùng để phân loại. `claude-code.txt` và `result.json` của job không dùng để phân loại (G1.4); `claude-code.txt` không được mở.
- **Xử lý:** `tb2.outcomes` → `exception_type` → `classify` → cột `pop`/`excluded`/`exception` trong `table.csv` của run. Số đếm do script đã commit tính: `python -I -X utf8 docs/2026-10-26-p5-design/data-card-tb2-outcomes-stats.py results/p5-download/20261027-140019_seed0 results/p5-download/20261027-102718_seed0 data/raw/tb2/572b261/submissions/terminal-bench/2.0/ClaudeCode__GLM-4.7/2026-02-06__13-08-08`. Bước tiếp theo là Task 12 (chạy RQ4). Không tính thống kê M1/B0 nào ở bước này.
- **Ghi chú vận hành (không đổi quy tắc):** lần tải đợt 2 đầu tiên lỗi `FileNotFoundError` ở đường dẫn tạm dài 260 ký tự. Nguyên nhân: huggingface_hub 1.32.0 thêm tiền tố `\\?\` (cho đường dẫn > 255 ký tự) trước khi nối hậu tố uuid 8 hex vào file tạm, nên đường dẫn tạm 251–255 ký tự vượt MAX_PATH mà không có tiền tố. Không run nào được ghi và không file kết cục nào được đọc. Cách sửa chỉ ở môi trường: thư mục dữ liệu chuyển sang thư mục tên dài, để lại junction `D:\t\572b261`; code không đổi; 918 file đợt 1 kiểm lại bằng sha256, 0 sai lệch. Sau đó chạy lại cùng lệnh; trước khi chạy lại `freeze_diff_stat` rỗng.

### (a) Phân loại kết cục

| Nhóm | Số trial |
|---|---|
| S | 148 |
| F | 294 |
| Bị loại | 3 |

Lý do loại (G1.7): `infra_exception` 2, `no_reward` 1. Kiểu exception: S: không có 147, AgentTimeoutError 1; F: không có 250, AgentTimeoutError 44; bị loại: VerifierTimeoutError 2 (infra_exception), AgentTimeoutError 1 (no_reward).

### (b) Loại cấu trúc (G1.6/G1.7)

Không có session 6; `parse_error` khác rỗng 3; 0 bước 0 (trên tập phát lại 436 trial); file session chính lớn nhất 470169437 byte (U11).

### (c) Chồng lấn và tổng

Loại cả theo kết cục và cấu trúc: 0; chỉ kết cục 3; chỉ cấu trúc 9; tổng bị loại 12.

### (d) Quần thể đánh giá

| | Trial | Task |
|---|---|---|
| S | 147 | 45 |
| F | 286 | 69 |

Task có ≥ 1 trial S theo fold: fold 0: 9, fold 1: 13, fold 2: 7, fold 3: 6, fold 4: 10 (tổng 45). Task có ≥ 1 trial F: 69.

### (e) n hiệu chỉnh theo lượt (số task có trial S ở 4 fold còn lại)

| Lượt j | n_j | n ≥ 9 (α = 0,1) | n ≥ 19 (α = 0,05) |
|---|---|---|---|
| 0 | 36 | có | có |
| 1 | 32 | có | có |
| 2 | 38 | có | có |
| 3 | 39 | có | có |
| 4 | 35 | có | có |

Điểm dừng 3 không kích hoạt về mặt đếm. Đây là điều kiện cần: trial S lỗi (M = +∞) vẫn có thể làm h = +∞, chỉ thấy ở run RQ4.

### (f) Dự phòng exception.txt

Số trial phân loại qua dự phòng (`result.json` không có kiểu exception hợp lệ, `exception.txt` không rỗng): 0. Trong 48 trial có cả hai nguồn, kiểu dự phòng trùng kiểu của `result.json`: 48/48 (mô tả, không kiểm định).
