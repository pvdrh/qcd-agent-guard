# Spike P5 — kết quả

Ngày: 2026-10-26. Trạng thái: XONG (Task 2): bench, phiên Claude Code (headless, mục "Phiên Claude Code"), kết luận §4.7.

Số đo spike chỉ dùng cho quyết định kiến trúc, không trích vào bài (CLAUDE.md §4).

## Bench độ trễ (Task 2, bước 3–4)

Máy: i5-8300H, Windows 10, Python 3.10.0, ruff 0.15.12. Lệnh:

```
python -I -X utf8 docs/2026-10-26-p5-design/spike/bench.py data/processed/codetracebench-aa213b8/p3/final-20261022-001051/m1_outer0_seed0.json C:/Users/duydz/AppData/Local/Temp/qcd-bench
```

Dạng bash dùng Git Bash (`C:/Program Files/Git/bin/bash.exe`), vì `bash` trên PATH của Python là WSL `bash.exe` (lỗi `execvpe(/bin/bash)`). Thời gian chạy bench khoảng 321 s.

```
json.load model: 48.6 ms
form | kind | model | p50 ms | p95 ms
exec | edit | json | 236.1 | 252.9
exec | edit | marshal | 299.8 | 321.4
exec | edit | compact | 197.9 | 204.9
exec | shell | json | 196.3 | 213.1
exec | shell | marshal | 259.1 | 269.8
exec | shell | compact | 158.4 | 167.3
exec | view | json | 195.5 | 209.2
exec | view | marshal | 258.3 | 282.9
exec | view | compact | 157.2 | 163.1
bash | edit | json | 287.9 | 310.0
bash | edit | marshal | 348.3 | 362.7
bash | edit | compact | 248.4 | 265.5
bash | shell | json | 245.6 | 264.4
bash | shell | marshal | 311.3 | 335.1
bash | shell | compact | 209.2 | 224.5
bash | view | json | 245.9 | 253.4
bash | view | marshal | 310.3 | 331.4
bash | view | compact | 207.0 | 227.9
```

Ghi chú: các dòng `marshal` là marshal của dict JSON thô (không phải định dạng sẽ phát hành); `compact` là định dạng của design §4.4 (tuple gọn theo cây, nạp bằng marshal, tính bằng `margin_c`). Lần chạy lại này mất khoảng 443 s; CPU không bận (khoảng 3% trước khi chạy).

Số thực tế (không phải kết luận), cho §4.7:
- Điểm 2 (exec so với shell), p95 exec / bash (ms), định dạng compact: edit 204.9 / 265.5, shell 167.3 / 224.5, view 163.1 / 227.9. p50 exec thấp hơn bash ở cả 9 cặp.
- Điểm 4 (định dạng model), p95 dạng exec (ms) json / marshal-dict / compact: edit 252.9 / 321.4 / 204.9; shell 213.1 / 269.8 / 167.3; view 209.2 / 282.9 / 163.1. `compact` thấp nhất ở mọi loại step; `marshal` của dict thô chậm hơn `json`.
- Điểm dừng 1 (p95 dạng exec, định dạng phát hành): edit 204.9 ms (> 200), shell 167.3, view 163.1; quyết định thuộc controller.

Các điểm 1, 3, 5, 6, 7 của §4.7: xem mục "Phiên Claude Code" và "Kết luận" bên dưới.

## Phương án tối ưu (user chọn 2026-10-26: giữ đồng bộ, giữ 49 feature)

Lệnh: như trên, thêm đối số `new` ở cuối (chỉ đo các dòng này). `exec-S` = `python -I -S` (bỏ import site). `compact1` = model compact cộng bước `prelint` (gộp lint của các chuỗi mà `textops.lint_counts` sẽ chạy vào một tiến trình ruff duy nhất, rồi vá `textops.ruff_findings` đọc từ cache). Dòng `compact` đo lại cùng phiên để so sánh. Thời gian chạy khoảng 200 s.

```
json.load model: 49.9 ms
parity f1 == f2: True (49 feature)
form | kind | model | p50 ms | p95 ms
exec | edit | compact | 196.1 | 219.2
exec | edit | compact1 | 191.9 | 199.5
exec | shell | compact | 162.8 | 170.2
exec | shell | compact1 | 162.1 | 189.0
exec | view | compact | 154.8 | 166.1
exec | view | compact1 | 154.3 | 162.2
exec-S | edit | compact | 180.9 | 195.6
exec-S | edit | compact1 | 175.3 | 191.0
exec-S | shell | compact | 146.8 | 151.3
exec-S | shell | compact1 | 142.7 | 158.6
exec-S | view | compact | 139.5 | 146.5
exec-S | view | compact1 | 138.6 | 142.2
```

Kiểm tra tính đúng (không tính giờ): bước edit của bench, 49 feature tính bằng `ruff_findings` gốc và bằng `prelint` có trùng nhau: `f1 == f2` là True.

## Phiên Claude Code (Task 2, bước 5–7)

### Cách chạy

User không chạy tay kịch bản `spike/kich-ban.md`. Claude chạy headless bằng `claude -p` (ledger, Ruling R6), trên Claude Code 2.1.283:
- một session `dd933aae-cda0-48f2-9083-c8f4fc798c20`;
- mỗi prompt một lần gọi: `--session-id` cho lần đầu, `--resume` cho các lần sau;
- thư mục `D:\qcd-spike-run2`, ban đầu chỉ có `toy.py`.

Cờ dùng chung:

```
claude -p "<prompt>" --output-format stream-json --verbose --include-hook-events \
  --plugin-dir E:\paper_ai\docs\2026-10-26-p5-design\spike\qcd-spike \
  --permission-mode acceptEdits --permission-prompts none --model sonnet \
  --setting-sources project,local --debug-file <scratchpad>\spike-out\debug-NN.log \
  --allowedTools Read Grep Glob Task Agent "Bash(python *)" "Bash(echo *)" "Bash(sleep *)" ...
```

Khác kịch bản:
- **Nạp plugin:** dùng `--plugin-dir`, nên `CLAUDE_PLUGIN_DATA` là `~/.claude/plugins/data/qcd-spike-inline/`.
- **Setting:** `--setting-sources project,local`, không nạp plugin và hook khác của user.
- **Prompt 10:**
  - Lệnh là `python -c "import time; time.sleep(30)"` thay cho `sleep 30`. Lý do: Claude Code chặn `sleep` đứng một mình trước khi chạy (`<tool_use_error>Blocked: standalone sleep 30 …`).
  - Esc được thay bằng `control_request` subtype `interrupt` qua `--input-format stream-json`, gửi 5 s sau khi thấy tool_use.
- **Thêm prompt 12 `git init`:** lệnh này ngoài allowlist và không phải lệnh chỉ đọc, nên bị từ chối tự động. Đây là mẫu call bị từ chối quyền.
- **Bước 3.9 và 3.11:** kịch bản cho user nhìn màn hình; ở đây dùng stdout stream-json của chính phiên.

Lượt chạy đầu (session `2090c3e7…`) bị bỏ, không dùng làm fixture, vì ba lỗi:
- `dump.py` đọc stdin bằng bảng mã mặc định của Windows (cp1252). Payload tiếng Việt bị hỏng, và 4 sự kiện `UserPromptSubmit` của prompt 2–5 mất do `UnicodeDecodeError`.
- `--debug-file` cho đường dẫn tương đối nên log rơi vào thư mục của phiên. Grep ở prompt 6 vì thế kéo log debug vào transcript.
- `whoami` được tự cho phép vì là lệnh chỉ đọc, nên không có mẫu bị từ chối.

`dump.py` đã sửa: đọc `sys.stdin.buffer` rồi giải mã UTF-8. Bài học cho hook thật: xem mục "Hệ quả cho các task sau".

### Output của `analyze.py`

```
python -I -X utf8 docs/2026-10-26-p5-design/spike/analyze.py C:/Users/duydz/.claude/plugins/data/qcd-spike-inline/spike/events.jsonl
số event: {'UserPromptSubmit': 12, 'PostToolUseFailure': 1, 'PostToolBatch': 14, 'PostToolUse': 12}
trường trong tool_calls: {'tool_name': 15, 'tool_input': 15, 'tool_use_id': 15, 'tool_response': 15}
kiểu tool_response: {'str': 14, 'list': 1}
PostToolBatch có agent_id: 1 / 14
phiên bản: ['2.1.283']
tool_use | sidechain | trong Batch | trong PostToolUse* | is_error | đầu kết quả
Bash False True True True Exit code 2
toy.py
---
2

---
C:\Users\duydz\AppData\Local\Programs\Python\Pytho
Read False True True False 1	def f(x):
2	    return x + 1
3	print(f(1))
4	
Edit False True True False The file D:\qcd-spike-run2\toy.py has been updated successfully. (file state is 
Edit False True False True <tool_use_error>String to replace not found in file.
String: KHONG_CO_CHUOI_NAY<
Write False True True False File created successfully at: D:\qcd-spike-run2\new.py (file state is current in
Edit False True True False The file D:\qcd-spike-run2\new.py has been updated successfully. (file state is 
Read False True True False 1	def f(x):
2	    return x + 2
3	print(f(1))
4	
Read False True True False 1	def g():
2	    return 4
3	
Grep False True True False toy.py:2:    return x + 2
new.py:2:    return 4
Bash False True True False 200002
Agent False True True False [{'type': 'text', 'text': "[Subagent hand-back] The text below is the final repo
Bash False True True False QCD_SPIKE_WARN
Bash False False False True The user doesn't want to proceed with this tool use. The tool use was rejected (
Bash False True True False QCD_SPIKE_STOP
Bash False True False True Permission for this tool use was denied. It requires approval, and this session 
```

Các cột lần lượt là:
1. tên tool;
2. sidechain;
3. có trong `PostToolBatch` không;
4. có trong `PostToolUse` hoặc `PostToolUseFailure` không;
5. `is_error` trong transcript;
6. đầu kết quả.

Call `Glob` của subagent không có trong bảng, vì nó nằm ở file `subagents/agent-*.jsonl`.

### Mỗi loại call được hook thấy thế nào

| Loại call (prompt) | `PostToolBatch` | `PostToolUse*` | Transcript |
|---|---|---|---|
| Thành công | có | `PostToolUse` | `is_error` vắng hoặc false |
| Lỗi khi chạy: Bash exit ≠ 0 (1) | có; `tool_response` bắt đầu bằng `Exit code 2` | `PostToolUseFailure`; trường `error` có cùng văn bản; `is_interrupt: false` | `is_error: true` |
| Lỗi kiểm đầu vào: Edit với `old_string` sai (3) | có; `<tool_use_error>String to replace not found…` | không | `is_error: true` |
| Bị từ chối quyền: `git init` (12) | có; `Permission for this tool use was denied. It requires approval…` | không | `is_error: true`; `toolDenialKind: "permission-rule"` |
| Bị ngắt khi đang chạy (10) | **không** | không | `is_error: true`; `toolDenialKind: "user-rejected"`; nội dung `The user doesn't want to proceed with this tool use…`; thêm một bản ghi user dạng list text `[Request interrupted by user for tool use]` |
| Song song: 2 Read (5) | một lô gồm 2 call, đúng thứ tự tool_use | 2 sự kiện | 2 tool_use có cùng `message.id` |
| Trong subagent: Glob (8) | có; payload có `agent_id` và cùng `session_id` với luồng chính | có; có `agent_id` và `agent_type` | không có ở transcript chính; nằm ở `subagents/agent-*.jsonl` |
| Tool Agent ở luồng chính (8) | có; `tool_response` là list block | `PostToolUse` | `content` là list |

Đã đối chiếu từng ký tự 14 call của luồng chính:
- `tool_input` của lô trùng `input` của tool_use;
- `tool_response` của lô trùng `content` của tool_result trong transcript. Điều này đúng cả với `\r\n` trong output Bash trên Windows và với dạng list của Agent.

Cấu trúc payload:
- Payload lô có các khóa `cwd, effort, hook_event_name, permission_mode, prompt_id, session_id, tool_calls, transcript_path`.
- Mỗi call chỉ có `tool_name, tool_input, tool_use_id, tool_response`, không có cờ lỗi.
- `UserPromptSubmit` có `prompt` đúng nguyên văn (12/12).

Bằng chứng cho U3, trích từ stdout stream-json:
- **prompt 9:** có dòng `{"type":"system","subtype":"informational","content":"PostToolBatch says: qcd-spike: thử systemMessage","level":"notice"}`. Model nhắc lại `additionalContext` trong câu trả lời, tức là model đọc được.
- **prompt 11:** hook trả `{"continue": false, "stopReason": …}`. Lượt kết thúc với `result` có `stop_reason: "tool_use"`. Không có `echo sau_stop`: lô cuối chỉ có `echo QCD_SPIKE_STOP`.
- **prompt 10:** có `control_response` success, tiếp theo là bản ghi `[Request interrupted by user for tool use]`, rồi `result` `error_during_execution`.

Log `--debug` (U12) có dòng cho từng hook, ví dụ `Hook PostToolBatch (python -I ${CLAUDE_PLUGIN_ROOT}/dump.py) …` và `Successfully parsed and validated hook JSON output`. Tuy nhiên log **không ghi thời lượng hook**. Chỉ ước được thời lượng một cách thô, từ hiệu timestamp giữa các dòng kề nhau. Ở prompt 9 (log `debug-09.log`, dòng 257–263), `dump.py` chạy với `python -I` không `-S`:
- PostToolUse mất khoảng 112 ms;
- PostToolBatch mất khoảng 115 ms. `hook_started` và `hook_response` của stream-json cũng không có thời lượng.

## Kết luận cho design §4.7

1. **Sự kiện hook: dùng `PostToolBatch`.**
   - Lô gồm call lỗi khi chạy, call lỗi kiểm đầu vào và call bị từ chối quyền. Lô không gồm call bị ngắt.
   - Lô không có cờ lỗi. Văn bản `tool_response` trùng tool_result của transcript, nên cờ lỗi suy từ văn bản ở cả hai đường để hai đường khớp nhau.
   - Lô chạy cả trong subagent và có `agent_id`. Hook bỏ các lô này (design mục 5.2).
   - Lô chạy được ở chế độ `-p`.
   - Phương án dự phòng `PostToolUse` + `PostToolUseFailure` kém hơn, vì hai lý do. Thứ nhất, nó không thấy lỗi kiểm đầu vào và từ chối quyền. Thứ hai, đây là suy luận chưa đo: nó cần khóa file khi có call song song, vì mỗi call là một tiến trình hook riêng cùng ghi vào state.
2. **Dạng lệnh: exec** (`command` + `args`). Với model compact, exec nhanh hơn Git Bash ở cả 3 loại step (bảng bench): p95 thấp hơn 57–65 ms, p50 thấp hơn khoảng 50 ms. Cả hai mức chênh đều lớn hơn ngưỡng 5 ms.
3. **Python:**
   - `where python` trả `…\Python310\python.exe` trước alias `…\WindowsApps\python.exe`.
   - Hook dạng exec với `command: "python"` chạy được trong phiên: events.jsonl có đủ dòng.
   - Ruff nằm ở `…\Python310\Scripts\ruff.exe`, phiên bản 0.15.12.
   - README plugin phải ghi: cần `python` thật trên PATH, đứng trước alias của Microsoft Store.
4. **Định dạng model: compact** (tuple theo cây, nạp bằng `marshal`). Ở dạng exec, p95 của compact thấp hơn `json` từ 46 đến 48 ms ở cả 3 loại step (bảng bench), vượt ngưỡng 20 ms. Riêng bước nạp model: compact mất khoảng 1,4 ms, `json.load` mất khoảng 49 ms. Số 1,4 ms lấy từ một phép phân rã nhanh trong scratchpad, không phải run chính thức. `marshal` của dict JSON thô chậm hơn `json` nên không dùng.
5. **`continue: false` dừng được agent, và `systemMessage` được hiển thị** dưới dạng thông báo `PostToolBatch says: …`. `additionalContext` tới được model. Vì vậy chế độ strict không cần phương án `PreToolUse`.
6. **Phiên bản Claude Code: 2.1.283.** Mọi điều trên đều kiểm ở bản này; bản cũ hơn chưa kiểm. `onFailure` của hook cần 2.1.295 trở lên (design) mà máy user chưa có, nhưng không cần dùng vì điểm 5 đạt.
7. **Log `--debug` không có thời lượng hook (U12).** Với độ trễ của phiên thật:
   - thời gian xử lý trong hook do hook tự ghi vào log của mình;
   - chi phí khởi động tiến trình lấy từ phép đo phát lại (RQ4), không lấy từ log debug.

**Điểm dừng 1 (bước 8).** Với dạng exec và model compact, p95 của edit là 204,9 ms, vượt 200 ms, nên điểm dừng kích hoạt. Ngày 2026-10-26 user chọn:
- giữ hook đồng bộ và đủ 49 feature;
- tối ưu bằng `python -I -S` và gộp các lần gọi ruff thành một (`prelint`);
- nếu vẫn vượt thì RQ4 báo "không đạt", không nới ngân sách.

Cấu hình chọn: **exec, `python -I -S`, model compact, prelint**. p95: edit 191,0 / shell 158,6 / view 142,2 ms, đều dưới 200 ms. Vậy điểm dừng không kích hoạt với cấu hình chọn. Các số này có ba giới hạn:
- nhiễu p95 khoảng ±15 ms với n = 100, nên không đọc thứ hạng giữa các cấu hình từ một giá trị p95;
- `-S` chỉ dùng được vì hook không cần site-packages (ghi cả vào README plugin);
- phép kiểm `prelint` trong bench còn yếu (chỉ một step); Task 8 thêm test đầy đủ.

## Hệ quả cho các task sau (Task 4 đối chiếu)

1. **`REJECTED` (Task 5)** chưa khớp văn bản từ chối quyền của 2.1.283 (`Permission for this tool use was denied.`). Cần thêm mẫu này và giữ mẫu cũ `Permission to use \S+ has been denied`.
2. **`is_prompt` (Task 5)** đang tính bản ghi user dạng list chỉ có text `[Request interrupted by user for tool use]` là một prompt. Hook không có `UserPromptSubmit` tương ứng, nên số đoạn của hai đường lệch nhau. Sửa: với content dạng list, áp `REJECTED` lên `text_of(content)`.
3. **Lô không có cờ lỗi** (bảng Task 4, dòng 2). `to_step` suy lỗi từ văn bản ở cả hai đường; đường JSONL bỏ qua `is_error`.
4. **Lô gồm call bị từ chối** (bảng Task 4, dòng 3). Giữ quy tắc lọc theo văn bản `REJECTED` ở **cả hai** đường:
   - call bị ngắt chỉ có ở transcript, và bị lọc ở đó;
   - call lỗi kiểm đầu vào và call bị từ chối quyền có ở cả hai đường, và bị lọc ở cả hai.

   Nhờ vậy hai đường cho cùng một chuỗi step.
5. **Hook (Task 8)** phải đọc stdin bằng `sys.stdin.buffer.read().decode("utf-8")` và ghi stdout bằng `json.dumps` mặc định (ASCII). Test phải có payload tiếng Việt.
6. **`hooks.json` (Task 8)** dùng exec với `args: ["-I", "-S", …]`. `prelint` nằm trong `qcd_hook`, kèm test đối chiếu feature đầy đủ (ledger, Task 2a).

## Giới hạn của spike

- **Phiên headless, không phải phiên tương tác.** Dữ liệu hiệu chỉnh TB2 cũng là phiên headless. Có thể chạy tay `kich-ban.md` sau để đối chiếu giao diện. Những điều chưa kiểm:
  - thông báo `systemMessage` có hiển thị trên giao diện người dùng không;
  - văn bản sinh ra khi user bấm từ chối ở hộp thoại quyền, và lô có gồm call đó không;
  - Esc thật.
- **Phạm vi hẹp:** một session, một máy Windows, model sonnet, prompt ngắn, file đồ chơi.
- **Mẫu lỗi Bash chỉ có một call.** Model tự gộp prompt 1 thành một lệnh Bash: `ls toy.py …; python toy.py; python khong_ton_tai.py`.
- **Thư mục của lượt đầu `D:\qcd-spike-run` vẫn còn.** Lệnh xóa bị check an toàn chặn; user tự xóa nếu muốn.

## Fixture (cho Task 6, 8)

- **`tests/fixtures/claude_code/spike_batches.jsonl`:** các payload `UserPromptSubmit` và `PostToolBatch` của session chính, gồm 1 lô subagent có `agent_id`.
- **`tests/fixtures/claude_code/spike_transcript.jsonl`:** transcript chính của session. Mọi bản ghi được giữ, trừ bản ghi `attachment`: chỉ còn `{"type": …}` và bỏ trường `rendered`. Lý do là bản gốc có:
  - email của user (`session_context`);
  - thông tin tổ chức (`credential_org`);
  - ảnh chụp system prompt (`prompt_snapshot`).

  Đã rà lại: không còn email, token hay thông tin đăng nhập. Chỉ còn đường dẫn `D:\qcd-spike-run2` và tên user Windows trong đường dẫn.
