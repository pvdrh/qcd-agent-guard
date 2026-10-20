# Data card — CodeTraceBench đã xử lý (P1)

- **Ngày:** 2026-10-20.
- **Plan:** `plans/2026-10-20-research-plan-codetracebench.md`, mục P1.
- **Định nghĩa dữ liệu:**
  - pre-registration Phần A, `docs/2026-10-20-p0-probe/preregistration-part-a.md`;
  - amendment 1, `preregistration-part-a-amendment-1.md` (cùng thư mục, commit `069d3e0`);
  - quyết định #10, #11, #12.
- **Code:** package `qcd/`, commit `acb50dd`; test ở `tests/`.
- **Các run nguồn số liệu:**
  - `results/p1-pipeline/20261020-230601_seed0`: bảng đếm, so khớp P0, sha256 đầu ra.
  - `results/p1-describe/20261020-230622_seed0`: thống kê step, sinh bằng `scripts/describe_processed.py`.
  - Các run cũ được giữ làm lịch sử, **không dùng**:
    - trước code review: `results/p1-pipeline/20261020-211318_seed0`, `results/p1-describe/20261020-211435_seed0`;
    - bản trung gian trước khi đánh dấu lệnh OpenHands bị runtime từ chối: `results/p1-pipeline/20261020-225727_seed0`, `results/p1-describe/20261020-230011_seed0`.

## 1. Nguồn và tính toàn vẹn

- **Dataset:** Hugging Face `NJU-LINK/CodeTraceBench`, revision `aa213b84ffb6690fc37ca15766d6ca174ec36d4d`.
  - Card ghi license MIT, nhưng file LICENSE trả 404 (báo cáo P0, mục 7).
- **Kiểm toàn vẹn:** 3.302 file (11 file ở gốc repo + 3.291 artifact) đã đối chiếu với metadata của Hugging Face ở đúng revision: sha256 với file LFS, git blob sha1 với file thường. Checksum sha256 lưu ở `data/codetracebench.sha256`.
- **Tải lại / kiểm:** `python -I -X utf8 qcd/download.py data/raw/codetracebench`.
  - Script tải lại (force) các file thiếu hoặc sai checksum, rồi kiểm lại.
  - `qcd/build.py` từ chối chạy nếu có file sai checksum.
- **Nơi lưu:** dữ liệu nằm trên D: qua 2 junction, đều không commit:
  - `data/raw` → `D:\paper_ai_data`;
  - `data/processed` → `D:\paper_ai_data\processed`.

## 2. Cách dựng và lược đồ

```
python -I -X utf8 qcd/build.py data/raw/codetracebench data/processed/codetracebench-aa213b8 results/p0-probe/20261020-171655_seed0/runs.csv
```

Đầu ra nằm ở `data/processed/codetracebench-aa213b8/`; sha256 ghi trong `params.json` của run pipeline.

### `runs.parquet` — 3.316 dòng, 1 dòng/dòng manifest

| Cột | Ý nghĩa | Được làm feature? |
|---|---|---|
| `traj_id`, `agent`, `bench`, `model`, `task_name` | Định danh. `bench` theo Phần A §1. | Không |
| `fold` | sha256(`task_name`) mod 5 (Phần A §6) | Không (chỉ để chia dữ liệu) |
| `verified` | Có trong split `verified` | Không |
| `solved`, `step_count`, `tau`, `incorrect_steps`, `pop` | Nhãn và giá trị suy từ nhãn. `solved` null → `pop` null (amendment 1). | **Không** (Phần A §8) |
| `status`, `n_steps`, `digest`, `dup`, `include` | Trạng thái A1; số step tái dựng; sha256 nội dung trajectory; kết quả gộp trùng (`unique`/`kept`/`duplicate`/`conflict`); đạt mọi bộ lọc | Không |
| `task` | Mô tả task, trích từ prompt đầu tiên trong trajectory, đã bỏ template của scaffold | **Có** (kênh bám yêu cầu) |
| `artifact_path` | Đường dẫn artifact | Không |

### `steps.parquet` — 143.013 dòng, 1 dòng/step

- Có step của mọi run đọc được (`aligned` và `count_mismatch`). Riêng các run có `include` có 119.225 step.
- Có test kiểm rằng giao giữa cột bảng step với mọi cột của `runs.parquet` và manifest chỉ là `traj_id`.

| Cột | Ý nghĩa |
|---|---|
| `traj_id`, `k` | k = `step_id` 1-based trong nhãn (Phần A §2) |
| `kind` | `shell`, `input` (phím gửi vào tiến trình đang chạy), `edit`, `view`, `python`, `think`, `finish`, `rejected` (lượt bị scaffold hoặc runtime từ chối, không chạy gì), `other` |
| `tool` | Tên action/tool gốc của scaffold |
| `command` | Lệnh shell, code python hoặc phím gửi đi (Terminus2: nguyên văn, `\n` = Enter) |
| `args` | Tham số có cấu trúc của tool, dạng JSON (path, file_text, old_str, new_str, ...) |
| `message` | Lời của agent đi kèm step (xem §3) |
| `obs` | Observation có được sau step |
| `exit_code` | Exit code nếu nguồn có (Int64, có thể thiếu) |
| `turn` | Chỉ số lượt LLM |

**Cột cấm dùng trực tiếp làm feature ở P2**
- `tool`: tên tool khác nhau theo scaffold, nên làm lộ `agent` (Phần A §8).
- `k`, `turn`: là chỉ số step tuyệt đối, hoặc gần như vậy (quyết định #8 không dùng chỉ số bước tuyệt đối).

## 3. Quy tắc tách step

Theo Phần A §2 và amendment 1.

| Scaffold | 1 step = | `obs` | `message` | `exit_code` | Ghi chú |
|---|---|---|---|---|---|
| mini-SWE-agent | Message assistant có khối ```` ```bash ```` | Message kế tiếp | Phần chữ ngoài khối lệnh | `<returncode>` | Lệnh tách bằng `action_regex` của scaffold. Lượt có số action ≠ 1 → `rejected`. |
| SWE-agent | 1 phần tử `trajectory` | `observation` | `thought` | — | Xem phân loại lệnh ACI bên dưới |
| Terminus2 | 1 phần tử `commands` của `episode-N/response.txt` | `episode-(N+1)/prompt.txt`, chỉ gắn vào **lệnh cuối** của episode | `analysis` + `plan`, chỉ gắn vào **lệnh đầu** | — | Response không phải JSON có `commands` → không có step |
| OpenHands (TB) | 1 action của agent, trừ `system` và `message`, trong `events/N.json`, hoặc `agent-logs/<id>.json` nếu không có thư mục `events/` | Observation có `cause` trỏ tới action | `args.thought` của từng action | `extras.metadata.exit_code`; −1 coi là không có | `is_input` → `input`; runtime từ chối ("Cannot execute multiple commands at once") → `rejected` |
| OpenHands (SWE) | 1 tool call (trừ `finish`) trong lịch sử `messages` của log gọi LLM có **nhiều tool call nhất** | Message `tool` có cùng `tool_call_id` | Nội dung message assistant (gắn vào tool call đầu của message) | Dòng `[The command completed with exit code N.]` | Nhiều log dài bằng nhau nhưng khác nội dung → `parse_error` |

**SWE-agent: phân loại lệnh ACI**
- `str_replace_editor`: `view` → `view`; `create`, `str_replace`, `insert`, `undo_edit` → `edit`. Tham số tách bằng `shlex`; tách không được thì chỉ giữ command và path.
- `edit a:b … end_of_edit` → `edit`; path lấy từ `state.open_file` (state dạng chuỗi JSON hoặc dict). `edit` sai cú pháp giữ nguyên text trong `command`.
- `create <file>` → `edit`.
- `open`, `goto`, `scroll_*`, `search_*`, `find_file` → `view`.
- `submit`, `exit_*` → `finish`; action rỗng → `other`; còn lại → `shell`.

**Điểm làm rõ để bảo đảm tính online (Phần A §8)**
- Terminus2 gửi cả lô lệnh của một episode trong một lần. Màn hình sau episode chỉ có khi đã chạy hết lô, nên chỉ được gắn vào lệnh cuối.
- Gắn màn hình vào các lệnh trước sẽ để feature của step k thấy output của step k+1, k+2, …
- Quy tắc đếm step ở Phần A §2 không đổi.

**Episode Terminus2 không sinh step** (Phần A §2, khớp cách đếm của nhãn)
- 269/30.811 episode (0,87%) của các run được giữ có response không phải JSON thuần.
- Prompt kế tiếp cho biết harness xử lý thế nào:
  - 91 episode được chạy kèm cảnh báo. Các episode này chứa 104 lệnh (0,21% số step Terminus2) đã chạy nhưng không có trong chuỗi step.
  - 172 episode bị harness từ chối, không chạy gì.
  - 6 episode không xác định được.

**Mô tả task** (`qcd.adapters.task_text`): lấy phần nằm trong các mẫu sau, theo thứ tự ưu tiên:
1. `<pr_description>`;
2. `<issue_description>`;
3. `Task Description: … Current terminal state:`;
4. `Please solve this issue: … You can execute bash commands`;
5. `ISSUE: … INSTRUCTIONS:`.

Không khớp mẫu nào thì lấy nguyên văn. Ở mini-SWE-agent, chỉ xét message `user` đứng trước lượt trả lời đầu tiên.

## 4. Nhãn, quần thể, bộ lọc, fold

- **Theo Phần A:**
  - τ = min(`incorrect_step_ids`) trên mọi stage;
  - S = `solved`; F⁺ = thất bại có τ; F⁰ = thất bại không có τ;
  - giữ run có ≥ 5 step, aligned, τ ≤ `step_count`;
  - fold = sha256(`task_name`, UTF-8) mod 5.
- **Theo amendment 1:**
  - `solved` null → loại;
  - trajectory trùng chỉ giữ 1 run; nhóm có nhãn mâu thuẫn bị loại cả nhóm.
- **Nhóm trùng:** 33 nhóm trong các run đạt bộ lọc, đều thuộc mini-SWE-agent/TB. 13/33 nhóm (39%) có τ hoặc quần thể khác nhau giữa các bản, tức là cùng một trajectory nhưng được gán nhãn khác nhau.
- **So với P0:** 153/3.316 run (4,6%) lệch trạng thái hoặc số step, dưới mức 10% mà plan cho phép. Tất cả nằm ở các nhóm đổi quy tắc theo amendment 1 (có test kiểm), chi tiết ở `diffs_vs_p0.csv`:
  - OpenHands/TB đọc thêm `agent-logs/`: 101 run chuyển sang aligned; 1 run rỗng → `parse_error`.
  - OpenHands/SWE theo log dài nhất: 34 run chuyển sang aligned; 11 run có nhiều lần chạy dài bằng nhau → `parse_error`.
  - Terminus2: 6 artifact không có file trajectory → `parse_error`.

| Scaffold / benchmark | Run | aligned | lệch số step | parse_error | no_artifact | solved null | trùng | mâu thuẫn | Giữ | S | F⁺ | F⁰ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OpenHands / SWE | 328 | 317 | 0 | 11 | 0 | 0 | 0 | 0 | 317 | 226 | 33 | 58 |
| OpenHands / TB | 914 | 818 | 70 | 1 | 25 | 0 | 0 | 0 | 818 | 311 | 340 | 167 |
| SWE-agent / SWE | 127 | 122 | 5 | 0 | 0 | 0 | 0 | 0 | 122 | 94 | 15 | 13 |
| Terminus2 / TB | 923 | 914 | 3 | 6 | 0 | 106 | 0 | 0 | 808 | 306 | 286 | 216 |
| mini-SWE-agent / SWE | 191 | 185 | 6 | 0 | 0 | 0 | 0 | 0 | 185 | 139 | 42 | 4 |
| mini-SWE-agent / TB | 833 | 583 | 53 | 197 | 0 | 0 | 32 | 36 | 515 | 138 | 296 | 81 |
| **Tổng** | 3.316 | 2.939 | 137 | 215 | 25 | 106 | 32 | 36 | 2.765 | 1.214 | 1.012 | 539 |

- **G1** (≥ 300 run S và ≥ 300 run F⁺) vẫn đạt sau mọi bộ lọc.
- Phần SWE-bench có 90 run F⁺.
- Tập con `verified` được giữ: S 488, F⁺ 205, F⁰ 220.
- **Theo model** (dùng cho quyết định phát hành ở P5, #11):

| Model | S | F⁺ | F⁰ |
|---|---|---|---|
| Anthropic/Claude-Sonnet-4-20250514-Thinking | 174 | 187 | 107 |
| OpenAI/GPT-5 | 577 | 164 | 149 |
| DeepSeek/DeepSeek-V3.2 + DeepSeek/DeepSeekChat | 192 + 4 | 169 + 29 | 112 + 2 |
| Moonshot/Kimi-K2-250905 | 148 | 259 | 88 |
| Qwen/Qwen3-Coder-480B-A35B-Instruct | 119 | 204 | 81 |

## 5. Thống kê step (các run được giữ)

Tổng 119.225 step. Theo loại:
- `shell` 81,0%; `edit` 6,1%; `view` 5,4%; `other` 2,0%; `input` 1,6%;
- `python` 1,2%; `think` 1,1%; `finish` 0,9%; `rejected` 0,6%.

| Scaffold / benchmark | Step | Có exit code (shell/python) | Có `message` | Có `obs` | Ghi chú |
|---|---|---|---|---|---|
| OpenHands / SWE | 10.985 | 99,2% | 0,7% | 100% | `input` 46 |
| OpenHands / TB | 38.085 | 88,8% | 50,6% | 88,0% | `input` 1.840 (4,8%); `rejected` 571 (1,5%) |
| SWE-agent / SWE | 4.616 | 0% | 51,0% | 91,6% | — |
| Terminus2 / TB | 49.258 | 0% | 56,9% | 56,7% | `message`/`obs` thấp do cách gắn (§3) |
| mini-SWE-agent / SWE | 3.374 | 87,7% | 100% | 100% | `rejected` 120 (3,6%) |
| mini-SWE-agent / TB | 12.907 | 89,0% | 98,9% | 96,0% | `rejected` 55 (0,4%) |

- OpenHands/SWE: gần như mọi lượt của GPT-5 gọi tool mà không kèm lời.
- OpenHands/TB: khoảng một nửa action có `args.thought` rỗng trong dữ liệu.
- Mô tả task: có ở 100% run được giữ; trung vị khoảng 1.000 ký tự (SWE-agent khoảng 2.200).

## 6. Test (checkpoint P1)

`python -m pytest -q tests/`: 73 test.
- **Test đơn vị:** adapter của từng scaffold, nhãn, gộp trùng, script tải.
- **8 test trên dữ liệu đã xử lý:**
  - shape và khóa;
  - không thiếu giá trị ở cột bắt buộc; τ có ⇔ có bước `incorrect`; `pop` null ⇔ `solved` null;
  - bảng step không có cột nhãn hay metadata;
  - không task nào nằm ở hai fold;
  - run aligned có đúng `step_count` step, đánh số 1..n;
  - run được giữ thỏa Phần A và amendment 1, và mỗi trajectory chỉ xuất hiện một lần;
  - lệch so với P0 chỉ nằm ở nhóm đổi quy tắc;
  - màn hình Terminus2 chỉ nằm ở lệnh cuối của episode.

## 7. Giới hạn đã biết

- **Thiên lệch do lọc aligned:** mini-SWE-agent/TB còn 197 run không có file trajectory, đa số là run thất bại (báo cáo P0, mục 2). OpenHands/TB vẫn còn 70 run lệch số step.
- **Fold theo `task_name`:** cùng một task xuất hiện dưới hai tên khác nhau thì rơi vào hai fold khác nhau.
  - Ví dụ: `swe-bench-astropy-1` (TB) và `astropy__astropy-12907` (SWE) có cùng mô tả task.
  - Review chỉ thấy 1 trường hợp trùng nguyên văn trong các run được giữ. Giữ quy tắc của Phần A §6 và ghi limitation.
- **Thiếu exit code** ở SWE-agent và Terminus2.
- **Không nguồn nào có toàn văn file sau khi sửa.**
  - Kênh artifact chỉ có tham số của tool (thường là một đoạn code), lệnh shell, hoặc `file_text` khi tạo file mới.
  - `extras.new_content` của OpenHands/TB chỉ là đoạn `new_str`.
- **Observation có thể đã bị scaffold cắt bớt, hoặc chứa chữ do harness chèn vào:**
  - Terminus2: "Previous response had warnings";
  - OpenHands: "[Current working directory: …]".
- **Lệnh sửa file chạy qua script** (`python - <<EOF`, `cp`/`mv`, `patch`) chỉ có trong `command`, không tách thành thao tác sửa (báo cáo P0, mục 4.2).
- **Hướng dẫn cho P2:** hàm tính feature chỉ được nhận `task` và chuỗi `steps` của một run, không nhận bảng `runs`. Nhãn chỉ dùng ở bước gán nhãn và đánh giá.
