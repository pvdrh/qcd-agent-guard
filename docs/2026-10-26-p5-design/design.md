# Thiết kế P5: plugin Claude Code và RQ4

- **Ngày:** 2026-10-26.
- **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-26 (bản 2; user trả lời "duyệt" sau khi đọc bản sửa theo review độc lập). Plan thực thi: `plans/2026-10-26-p5-plugin-rq4.md` (#26).
- **Căn cứ:**
  - Quyết định:
    - #0: plugin gồm hook và skill, publish marketplace;
    - #7: $0 API;
    - #8: thiết kế plugin ban đầu;
    - #9: đơn vị giám sát là run, CUSUM reset khi có prompt mới;
    - #10: ngưỡng cho Claude Code quyết ở P5;
    - #11 và #12: A12, quyết định phát hành model hoãn tới P5;
    - #21 và #24: P5 để cho v2.
  - Plan tổng thể `plans/2026-10-20-research-plan-codetracebench.md`: mục P5; DoD-4; A12, A15, A16, A18, A19.
  - Phần B §7, RQ4: báo p50, p95, p99 mỗi tool call; ngân sách p95 ≤ 200 ms; đạt hay không đạt đều báo cáo.
  - Số đo:
    - P0 (`results/p0-latency/20261020-164652_seed0`): `python -I -c pass` có p95 115,9 ms; ruff có p95 31,9–38,6 ms;
    - E2 (`results/p4-latency/20261022-202514_seed0`): phần tính toán có p95 21,88 ms mỗi step.
  - Điều khoản dùng output của model nguồn: báo cáo P0 §7 (`docs/2026-10-20-p0-probe/report.md`).
  - Tài liệu Claude Code (bản ngày 2026-10-26; reviewer đã đối chiếu từng khẳng định mà thiết kế dựa vào):
    - https://code.claude.com/docs/en/hooks.md
    - https://code.claude.com/docs/en/plugins/manifest-reference.md
    - https://code.claude.com/docs/en/plugins/host-marketplace.md
    - https://code.claude.com/docs/en/plugins/publish.md
- **User đã chọn** (AskUserQuestion, 2026-10-26):
  1. Dừng bản arXiv v1 để làm P5 trước. Claude khuyến nghị làm song song và đăng v1 trước.
  2. Ngưỡng cho Claude Code (A19) hiệu chỉnh trên run Claude Code của bảng xếp hạng Terminal-Bench 2.0 (TB2).
  3. RQ4 đo độ trễ và PFA trên Claude Code, nên cần amendment 5 của Phần B.
  4. Repo plugin riêng, private trong lúc phát triển. Mở public và nộp form là một bước ⏸ riêng.
  5. Model của plugin train lại trên CodeTraceBench, bỏ task có trong TB2.
  6. Hook chạy đồng bộ. Spike đo trước; nếu vượt ngân sách thì hỏi lại.
  7. Có đo trên phiên dùng thật của user, chỉ dạng mô tả.
  8. Dữ liệu train (A12):
     - model chính là M1-6, train trên trajectory của cả 6 model nguồn;
     - thêm biến thể M1-DS, chỉ train trên trajectory của DeepSeek, đánh giá y hệt M1-6;
     - ở B10, user tra điều khoản rồi chọn phát hành bản nào.

     Đây chỉ là lọc dữ liệu train; M1 không gọi API của model nào.

## 1. Phạm vi và tiêu chí xong

**Gồm:**
- plugin (hook, skill, 3 chế độ);
- amendment 5;
- dữ liệu TB2 và bộ chuyển đổi Claude Code;
- M1-6 và M1-DS;
- các run RQ4;
- báo cáo số liệu;
- cài qua marketplace và đo trên phiên dùng thật;
- mở public và nộp form.

**Không gồm:**
- sửa bản thảo (plan riêng sau B8);
- monitor dùng LLM (#7);
- thử trên macOS hoặc Linux;
- server chạy nền hoặc hook http;
- đóng gói B0 thành một chế độ của plugin;
- chạy lại run nào của P3, P4 hoặc amendment 3.

**Tiêu chí xong (DoD), mỗi điểm kiểm được:**
1. `decisions.md` có #26. Nội dung:
   - dừng v1;
   - các lựa chọn 1–8 ở trên;
   - strict đổi từ `PreToolUse` sang `continue: false`, tức thay đổi một phần của #8;
   - A12 xử lý theo lựa chọn 8;
   - đo trên phiên thật theo plan P5, việc 4.
2. Có `docs/2026-10-26-p5-design/spike.md`, gồm số đo độ trễ theo loại step, payload mẫu, transcript JSONL của chính phiên spike và kết luận cho từng điểm ở mục 4.7.
3. Amendment 5 ở trạng thái ĐÃ CHỐT trong một commit riêng. Commit này có trước `started_at` của run tải B3a; `started_at` lấy từ `params.json` mà script tải mới ghi.
4. Có commit đóng băng code (B6f), ghi vào `decisions.md`. Commit này có trước `started_at` của run tải kết cục B3b.
5. Dữ liệu TB2 nằm ở D:, có checksum. Data card ghi số đếm theo từng lý do loại, danh sách `tool_name`, phân bố phiên bản Claude Code, số tool call bị từ chối, số tool call trong subagent và số trial có nhiều prompt.
6. `python -m pytest -q tests/` pass, các test cũ không bị sửa. Có test mới cho:
   - bộ chuyển đổi, dùng payload mẫu của spike;
   - **cả chuỗi** feature của phiên spike: chuỗi tính từ log hook khớp chuỗi tính từ JSONL của chính phiên đó, và test báo lỗi khi số step khác nhau;
   - điểm của `qcd/gbdt.py` khớp `lightgbm` (sai lệch tuyệt đối lớn nhất ≤ 1e-6 trên toàn bộ `features.parquet`) với M1-6 và M1-DS;
   - hook fail-open, state tách theo `session_id`, `/qcd-status` không xóa run.
7. Có các run sau, mọi run ghi `code_dirty: false`, và phép kiểm phủ cả `qcd/` lẫn `plugin/`:
   - `results/p5-download/…` (B3a, B3b);
   - `results/p5-train/…`;
   - `results/p5-rq4/…`;
   - `results/rq4-latency/…`.
8. Có báo cáo `docs/<ngày>-p5-results/report.md`, đã qua review 3 vòng và được user duyệt (ghi quyết định mới).
9. Plugin cài được bằng `/plugin marketplace add` và `/plugin install` trên máy user, chạy được ở cả 3 chế độ. Có log, có lần báo động thật nhờ chế độ thử (mục 4.5). README ghi phiên bản Claude Code tối thiểu.
10. Sau ⏸ riêng của user (DoD-4): repo plugin public, đã nộp form. Việc được nhận vào thư mục không thuộc DoD.

## 2. Giả định và ẩn số

| ID | Giả định / ẩn số | Ảnh hưởng nếu sai | Giải quyết ở đâu, bằng gì | Dự phòng |
|---|---|---|---|---|
| U1 | Điều khoản của Anthropic và OpenAI có cho phát hành model train trên output của họ không (A12). P0 §7: Anthropic cấm "Use outputs to train an AI model … without prior authorization"; OpenAI chỉ cho phép classifier "if these models are not distributed". | Không phát hành được M1-6 | B10: user tự tra | Phát hành M1-DS, vốn đã được đánh giá (lựa chọn 8) |
| U2 | Dùng `PostToolBatch` được không: lô có gồm call lỗi và cờ lỗi không; có chạy trong subagent và chế độ `-p` không; phiên bản tối thiểu | Chọn sai hook | Spike B1 | `PostToolUse` + `PostToolUseFailure` (mục 3) |
| U3 | `continue: false` có dừng agent không; `systemMessage` có hiện cho user không | strict hoặc warn không chạy | Spike B1 | strict dùng `PreToolUse` dạng exec với `onFailure: continue` |
| U4 | Lệnh hook dạng shell hay exec; tìm `python` thế nào trên Windows; ruff có trên PATH không | Hook không chạy, hoặc độ trễ cao | Spike B1 | README hướng dẫn; fail-open |
| U5 | Độ trễ theo loại step, gồm Edit `.py` (2 lần ruff) và state của run dài | Vượt ngân sách | Spike B1, điểm dừng 1 | Hỏi user: bất đồng bộ hay bớt feature |
| U6 | Định dạng JSONL của TB2 (bản Claude Code tháng 2/2026, không ghim) khác bản trên máy user | Bộ chuyển đổi đọc sai một trong hai | B3a: đếm phiên bản và `tool_name`, kiểm cấu trúc; spike ghi phiên bản trên máy | Quy tắc chuẩn hóa trong bộ chuyển đổi, test trên mẫu cấu trúc của cả hai |
| U7 | Tỷ lệ tool call bị từ chối trước khi chạy (hook không thấy) | Lệch hook và phát lại | B3a đếm; quy tắc bỏ ở mục 5.2 | — |
| U8 | Số task có trial S theo lượt | h = +∞ ở α = 0,05; PFA không ước lượng được | B3b, điểm dừng 3 | Báo đúng như vậy; không đổi cách chia |
| U9 | Loại exception ở trial F | Trial F do lỗi hạ tầng bị tính là lỗi của agent | Quy tắc ghi trước ở mục 5.1; áp ở B3b | — |
| U10 | Cách tune chi tiết cho dữ liệu 5 fold | Thủ tục khác P3 | B2: đọc `p3.tune_block` rồi ghi vào amendment 5, trước mọi run | — |
| U11 | Session rất lớn (một file tới 470 MB theo API) | Hết bộ nhớ, chạy quá lâu | B3a: đọc dạng luồng, có giới hạn ghi trước | Loại và đếm |
| U12 | Log `--debug` của Claude Code có thời lượng hook không | Phiên thật chỉ có số đo bên trong hook | Spike B1 | Báo số đo bên trong, ghi phần không đo được |
| U13 | Marketplace private cần git credential không tương tác | Cài không được | B9: `gh auth setup-git` (host-marketplace) | Cài từ thư mục local |

## 3. Phương án đã cân nhắc

| Vấn đề | Các phương án | Chọn | Lý do |
|---|---|---|---|
| Cách chạy hook | Đồng bộ; bất đồng bộ (`async`); server chạy nền + hook http | Đồng bộ (user) | Đơn giản nhất. Thời gian chờ bằng đúng thời gian tính, như RQ4 đã đăng ký. Spike phủ quyết. |
| Sự kiện hook | `PostToolBatch` (một lần mỗi lô, có thứ tự, `tool_response` là đúng `tool_result` mà model thấy, cùng dạng JSONL); `PostToolUse` + `PostToolUseFailure` (mỗi call một lần, chạy đồng thời khi gọi song song, `tool_response` có cấu trúc) | Ưu tiên `PostToolBatch` nếu spike xác nhận U2 | Ít tiến trình hơn, có thứ tự, cùng dạng với JSONL nên khớp khi phát lại. Không cần khóa cho call song song. |
| Nguồn ngưỡng | Run Claude Code của TB2; SWE-chat (model Claude, phiên thật, nhưng không có nhãn đạt/không đạt); ngưỡng của CodeTraceBench | TB2 (user) | Đúng harness, có kết cục. RQ3 cho thấy ngưỡng lấy từ scaffold khác làm PFA vượt α. |
| Chia TB2 | Hai nửa; 5 lượt xoay vòng | 5 lượt | Mỗi lượt có nhiều task hiệu chỉnh hơn; mọi task được test đúng một lần. |
| Nguồn trajectory TB2 | Session `.jsonl` của Claude Code; `agent/trajectory.json` (bản chuyển đổi của Harbor, có ở 440 trial) | `.jsonl` | Cùng định dạng với `transcript_path` khi chạy thật, nên test đối chiếu dùng được. |
| Dữ liệu train | 6 model; open-weight; chỉ DeepSeek; không phát hành model | M1-6 + M1-DS (user) | Bản nào phát hành cũng đã được đánh giá. |
| Đóng gói B0 | Có; không | Không (#0), nhưng B0 có mặt ở mọi bảng RQ4 | Đề tài chọn mô hình được train; B0 là đối chứng trung thực. |
| So sánh M1 với B0 | Một kiểm định; chỉ mô tả | Một kiểm định, có câu đọc ghi sẵn cho trường hợp không có ý nghĩa | CLAUDE.md §3. Độ mạnh thấp được nói trước (mục 5.4). |

## 4. Plugin

### 4.1. Đơn vị giám sát

- Một run là chuỗi tool call giữa hai prompt của user (#9). `UserPromptSubmit` mở run mới.
  - Ngoại lệ: prompt bắt đầu bằng `/qcd-status` không mở run mới.
- Một step là một tool call ở luồng chính.
- Tool call trong subagent (payload có `agent_id`) bị bỏ qua. Hook vẫn khởi động, nên chi phí khởi động được tính vào phép đo độ trễ.
- **State tách theo `session_id`:** mỗi phiên một file. Phiên resume dùng tiếp state của chính nó.

### 4.2. Hook

| Hook | Việc |
|---|---|
| `UserPromptSubmit` | Mở run mới; lưu token của prompt làm "task" cho các feature `r_*` |
| `PostToolBatch` (hoặc `PostToolUse` + `PostToolUseFailure`, theo spike) | Mỗi tool call, theo thứ tự trong lô → step → 49 feature → điểm → W_k → so với h → ghi state → trả output theo chế độ |

Nếu phải dùng `PostToolUse`: dùng khóa file, xử lý theo thứ tự giành được khóa. Phép đo độ trễ khi đó có phần phát lại song song các lô song song lấy từ JSONL, để đo thời gian chờ khóa.

### 4.3. Chế độ

`userConfig` gồm hai lựa chọn; hook đọc qua biến `CLAUDE_PLUGIN_OPTION_<KEY>`:
- `mode`: `observe` | `warn` | `strict`, mặc định `observe`;
- `alpha`: `"0.05"` | `"0.1"`, mặc định `"0.1"`. Đây là chuỗi, vì `options` cần Claude Code v2.1.271 trở lên.

Hành vi:
- **observe:** chỉ ghi log.
- **warn:** khi W_k > h lần đầu trong run, gửi `systemMessage` cho user và `additionalContext` cho Claude.
- **strict:** khi W_k > h, trả `continue: false` để dừng agent trước lần gọi model kế tiếp. Nếu spike cho thấy cách này không chạy, dùng dự phòng của U3.

Skill `/qcd-status` hiện run hiện tại của phiên: số step, W_k so với h, đã báo động chưa, chế độ, α và sha256 của model.

### 4.4. Bên trong

- Python ≥ 3.10, chỉ dùng thư viện chuẩn.
- Dùng lại `qcd/features.py`, `qcd/textops.py`, và `qcd/gbdt.py` (bộ chấm GBDT bằng Python thuần đã có, docstring ghi "Plugin (P5) dùng module này").
- Thêm một dạng model gọn nạp nhanh. `json.load` model 3,4 MB hiện có mất 57 ms (reviewer đo nhanh, không phải run chính thức).
- **ruff:** kiểm phiên bản. Thiếu ruff, hoặc phiên bản khác `0.15.12`, đều xử lý như thiếu ruff: 5 feature lint để trống (`a_syn`, `a_flake`, `a_sec`, `a_lint_delta`, `a_lint_w10`), như code hiện tại.
  - Ngưỡng hiệu chỉnh khi có ruff, nên khi thiếu ruff không có đảm bảo PFA. README ghi rõ.
- Bộ chuyển đổi `qcd/claude_code.py` dùng chung cho payload hook và JSONL. Quy tắc ở mục 5.2.
- **S1.** `Step.message` để trống ở cả hai đường, nên `think` luôn bằng 0.
- **S2. Fail-open:**
  - mọi lỗi đều thoát 0 và không chặn tool call;
  - `timeout` trong `hooks.json` đặt nhỏ (chốt sau spike), kèm một hạn chót bên trong hook;
  - `PreToolUse` (nếu phải dùng) chạy dạng exec, có `onFailure: continue`.
- **Log và state** nằm ở `${CLAUDE_PLUGIN_DATA}`, không gửi gì ra ngoài máy.
  - **Log:** chỉ gồm feature, điểm, W_k, thời gian, token của prompt và sha256 của model. Không ghi nội dung code hay lệnh.
  - **State** (sửa theo #28, 2026-10-27): mỗi phiên một file, chứa toàn bộ Tracker. Tracker cần những thứ sau giữa các lô:
    - prompt của run;
    - output tool gần nhất (≤ 20.000 ký tự);
    - dòng lỗi;
    - đường dẫn;
    - tập token.
  - Hook xóa state không cập nhật quá 7 ngày. README ghi rõ.
  - Bản 2 ghi sai "log và state chỉ gồm feature…".
- **Chế độ thử:** biến môi trường `QCD_TEST_FORCE_ALARM=1` đặt h = 0 và được ghi vào log. Dùng ở B9 để kiểm warn và strict thật.

### 4.5. Nơi đặt code và truy vết

- Code plugin nằm trong repo paper, thư mục `plugin/`.
- Repo plugin riêng là bản xuất, sinh bằng một script chép `plugin/`, các module `qcd` cần dùng, model gọn và ngưỡng.
- Repo xuất và run RQ4 cùng ghi sha256 của model và ngưỡng.

### 4.6. Việc của spike B1

Spike là code bỏ đi.

**Phần user làm (⏸).** User chạy một phiên Claude Code khoảng 15 phút theo kịch bản Claude soạn. Kịch bản gồm:
- Bash đạt và Bash lỗi; một lệnh Bash có output rất lớn;
- Edit đúng; Edit với `old_string` sai; Edit trên file chưa Read;
- tham số sai schema; Write; Read; Grep;
- một lô tool call song song;
- một subagent;
- một lần nhấn Esc giữa chừng.

**Phần Claude đo, mỗi phép đo 100 lần:**
- độ trễ trọn đường gọi theo từng loại step: Edit `.py` có ruff, Bash, Read;
- đo cả với state tổng hợp của một run dài (300 step, 20 file);
- đo ở cả dạng shell lẫn dạng exec.

### 4.7. Kết luận spike phải có

1. Chọn `PostToolBatch` hay `PostToolUse` (U2); `continue: false` và `systemMessage` (U3); dạng lệnh và cách tìm Python, ruff (U4).
2. Bảng p50/p95 theo loại step (U5); quyết định ở điểm dừng 1.
3. Payload thật và transcript JSONL của chính phiên spike, lưu làm test mẫu cho B4; phiên bản Claude Code (U6).
4. Log `--debug` có thời lượng hook không (U12).

## 5. RQ4 — nội dung của amendment 5

### 5.0. Định vị và những gì đã thấy trước khi chốt

**Định vị.** RQ4 là câu hỏi về khả thi, gồm hai phần:
- độ trễ của plugin so với ngân sách đã đăng ký;
- hiệu chỉnh lại trên một harness mới (Claude Code) có giữ được PFA không.

Tỷ lệ báo động trên trial F được báo cạnh B0, kèm một kiểm định có câu đọc ghi sẵn.

**Những gì đã thấy trước khi chốt amendment 5.** Amendment ghi lại đủ:
- Claude đã đọc qua API danh sách bài nộp, danh sách thư mục trial, và cây file (có kích thước) của một trial.
- Reviewer đọc cây file có kích thước của cả bài nộp. Từ đó biết 48 trial có `exception.txt`, 1 trial thiếu `reward.txt`, và kích thước của từng session `.jsonl`, `ctrf.json`, `test-stdout.txt`. Các thông tin này có thể tương quan với kết cục.
- Reviewer mở 4 file không chứa kết cục: `config.json` của job; `agent/install.sh`, `command-0` và `command-1` của trial `adaptive-rejection-sampler__QNJBynP`.
- Chưa ai mở `reward.txt`, `result.json`, `ctrf.json`, `test-stdout.txt`, `exception.txt` hay session `.jsonl` nào.

### 5.1. Dữ liệu và phân loại trial

- **Nguồn:** `harborframework/terminal-bench-2-leaderboard` (Apache-2.0), revision `572b2614be2c0cb2527e14f5b1e4026f1072e6c1`, thư mục `submissions/terminal-bench/2.0/ClaudeCode__GLM-4.7/2026-02-06__13-08-08/`.
  - Gồm 445 thư mục trial (89 task × 5), cùng `config.json` và `result.json` của job.
  - Đây là bài nộp duy nhất có tên harness Claude Code trong 75 bài nộp. Model bên dưới là GLM-4.7.
- **Tải theo hai đợt:**
  - **B3a (không có kết cục):** session `.jsonl` của luồng chính và của subagent (`…/subagents/agent-*.jsonl`), `config.json`, `agent/claude-code.txt`. Theo kích thước trên API, khoảng 0,94 GB.
  - **B3b (kết cục, sau commit đóng băng B6f):** `verifier/reward.txt`, `result.json` và `exception.txt` của từng trial; `result.json` của job.
- **Phân loại** (ghi trước, áp ở B3b):
  - **S:** `reward = 1`.
  - **F:** `reward = 0`, và hoặc không có exception, hoặc exception là `AgentTimeoutError` (agent hết giờ là thất bại của agent).
  - **Bị loại:**
    - thiếu `reward`, hoặc `reward ∉ {0, 1}`;
    - `reward = 0` kèm exception khác `AgentTimeoutError` (lỗi hạ tầng hoặc API);
    - thiếu session chính;
    - không parse được trong giới hạn của U11;
    - 0 tool call ở luồng chính.

  Data card đếm từng lý do loại.

### 5.2. Quy tắc của bộ chuyển đổi (một bộ cho cả hai đường)

- **Tool → kind:**
  - Bash, PowerShell → shell;
  - Read, Glob, Grep, LS, NotebookRead → view;
  - Edit, MultiEdit, Write, NotebookEdit → edit;
  - mọi tool khác → other (TodoWrite, TodoRead, Task, Agent, Skill, SlashCommand, WebFetch, WebSearch, …).

  Quy tắc đủ theo cấu tạo; B3a báo danh sách `tool_name` thực có.
- **obs:** nội dung `tool_result` mà model thấy, dạng chuỗi. Nếu dùng `PostToolUse`, bộ chuyển đổi đổi `tool_response` sang cùng dạng; test cả chuỗi của spike kiểm điều này.
- **Lỗi:**
  - Bash và PowerShell: exit code lấy từ dòng `Exit code N`; thành công thì là 0.
  - edit và view lỗi: thêm tiền tố `ERROR: ` vào obs, cho khớp `EDITOR_ERR` (`\A\s*ERROR:`).
  - Đây là ánh xạ mới, không có trong dữ liệu train; mục 9 ghi là giới hạn.
- **Read:** chuẩn hóa dòng đánh số (`N→` hoặc `N\t`) về dạng `N\t`, để `NUMBERED` bỏ được các dòng này.
- **Bỏ ở đường JSONL:** call bị từ chối trước khi chạy (`<tool_use_error>`, bị từ chối quyền) và call bị hủy, vì hook không bao giờ thấy chúng. Data card đếm số này.
- **Edit:** đổi thành đoạn sửa old/new.
- **MultiEdit:** một thao tác, với `old` và `new` là các đoạn tương ứng nối bằng `\n`.
- **Write:** toàn văn, bỏ mọi nội dung cũ nằm trong response.
- **NotebookEdit:** `new_source` là đoạn sửa, đường dẫn là file notebook. File `.ipynb` không chạy lint.
- **Đường dẫn:** đổi `\` thành `/`.
- **Trial có nhiều prompt thật:** reset tại mỗi prompt, như plugin.
- **`Step.message` = ""** (S1).

### 5.3. Model

- **M1-6:** train trên CodeTraceBench, cùng quần thể train như bài chính (S ∪ F⁺) nhưng bỏ mọi run thuộc 89 task của TB2.
  - Còn S 981, F⁺ 604, so với 1.214 và 1.012 của bài chính. Tức mất khoảng 19% run S và 40% run F⁺.
  - Amendment ghi số theo scaffold.
- **M1-DS:** như M1-6 nhưng chỉ dùng run của DeepSeek-V3.2 và DeepSeekChat: còn S 131, F⁺ 111.
- **Tune:** cùng lưới, cùng ngân sách (mặc định + 29) và cùng mục tiêu như P3, CV trên 5 fold (fold = sha256(task_name) mod 5). Cơ chế chi tiết chốt trong amendment 5 sau khi đọc `p3.tune_block` (U10). Mục tiêu inner CV được báo cạnh của P3, chỉ mô tả.
- **Seed:** mỗi model train 5 seed (0–4). Plugin đóng gói seed 0 của bản user chọn ở B10.

### 5.4. Hiệu chỉnh, metric, kiểm định và cách đọc

- **Chia:** fold_TB2 = sha256(task_name) mod 5 (hàm `qcd/labels.py:fold`).
  - Theo API, 89 task chia theo fold là 17/26/17/14/15.
  - Nếu bỏ `pytorch-model-recovery` (cả 5 trial thiếu session chính, theo cây file) thì còn 16/26/17/14/15.
  - Lượt j: test là fold j; hiệu chỉnh dùng 4 fold còn lại, mỗi task có trial S lấy đúng 1 trial, rút theo seed.
  - Split conformal trên max W_k của run, cùng code với bài chính, ở α ∈ {0,05; 0,1}.
  - Tập hiệu chỉnh quá nhỏ thì h = +∞, báo đúng như vậy. Không đổi cách chia.
- **Ngưỡng đóng gói:** hiệu chỉnh trên mọi task TB2 có trial S (rút ở seed 0), cho cả hai mức α. Số của seed 0 được báo cạnh trung bình 5 seed.
- **Metric chính**, với M1-6, M1-DS và B0:
  - PFA theo trọng số task trên trial S, kèm PFA theo run;
  - tỷ lệ báo động trên trial F.

  TB2 không có τ, nên số thứ hai đọc là tỷ lệ báo động trên run có kết cục thất bại. Đại lượng này tương đương "tỷ lệ báo động trên F⁰" của Phần B §5, không phải "phát hiện" theo nghĩa của RQ2.
- **Cách đọc PFA** (như amendment 2 E8):
  - chỉ gắn cờ khi cận dưới CI của PFA lớn hơn α;
  - báo kỳ vọng tham chiếu 1 − r/(n+1) theo lượt.

  CI dự kiến rộng (mỗi fold test chỉ có vài task có trial S), nên không đọc được "PFA ≤ α" từ điểm ước lượng.
- **Mô tả thêm:**
  - vị trí báo động đầu tiên a/T trên F;
  - tỷ lệ báo động trên F ở PFA khớp nhau, dùng ngưỡng oracle trên fold test như mục 7.4 của bài;
  - tỷ lệ báo động trên F theo tam phân vị độ dài run.
- **Cách báo:** trung bình 5 seed, CI 95% bootstrap theo cụm task (`qcd/metrics.py`).
- **Kiểm định duy nhất:**
  - hoán vị đổi dấu ở mức task cho hiệu tỷ lệ báo động trên F giữa M1-6 và B0;
  - ngưỡng hiệu chỉnh ở α = 0,1;
  - mức ý nghĩa 0,05, hai phía, không hiệu chỉnh bội vì chỉ có một phép.
- **Độ mạnh, nói trước:**
  - Ước lượng thô từ RQ2: SE ≈ 0,0166 trên 271 task. Với khoảng 70 task có trial F, hiệu nhỏ nhất phát hiện được với độ mạnh 80% vào khoảng 0,09. Amendment tính lại theo số task F thực có ở B3b, bằng cùng công thức.
  - Trong khi đó Δ của RQ2 là 0,030, nên kết quả không có ý nghĩa là kết cục dễ xảy ra nhất.
  - **Câu đọc ghi sẵn:** "Trên TB2, dữ liệu không phân biệt được tỷ lệ báo động trên run thất bại giữa M1 và B0; với cỡ mẫu này, chỉ hiệu khoảng ⟨MDE⟩ trở lên mới có khả năng được phát hiện."
  - Tỷ lệ báo động bị nhiễu bởi chênh lệch PFA thực đạt và bởi độ dài run (X1, X3). Hai phân tích mô tả ở trên dùng để đọc kèm.

### 5.5. Độ trễ (phần đã pre-register của RQ4)

- Phát lại mọi lần gọi hook, gồm cả tool call trong subagent (hook khởi động rồi thoát sớm), qua **đúng lệnh hook** mà spike chọn.
  - Một tiến trình mỗi lần gọi, chạy tuần tự; state đặt trong thư mục tạm.
  - Bấm giờ từ bên ngoài, tính từ lúc khởi chạy tới lúc thoát.
  - Hook tự ghi thời gian từng phần: khởi động, nạp model, feature (gồm ruff), chấm điểm, state.
- **Đơn vị:**
  - "mỗi tool call": nếu dùng `PostToolBatch`, mỗi tool call nhận thời gian của lô chứa nó. Cách tính này bảo thủ.
  - Báo thêm thời gian mỗi lần gọi hook.
- **Ngân sách:** p95 ≤ 200 ms. Báo đạt hoặc không đạt, gộp và theo loại tool.
- **Chế độ:**
  - Nếu ước tính (số lần gọi hook đếm ở B3a × thời gian đo ở spike × 3 chế độ) ≤ 6 giờ, đo cả 3 chế độ trên mọi lần gọi.
  - Nếu không, đo observe (chế độ mặc định) trên mọi lần gọi, còn warn và strict trên 1 trial mỗi task.
  - Số chính là p95 lớn nhất qua các chế độ đã đo trên mọi lần gọi.
- **B0:** đo cùng cách. Độ trễ của B0 gần như chỉ là chi phí khởi động.
- **Điều kiện máy:** ghi như E2.
- **Phiên thật (B9, mô tả):** hook tự ghi thời gian bên trong và giờ bắt đầu tiến trình. Thêm thời lượng hook trong log `--debug` nếu có (U12). Đặt cạnh số phát lại, để kiểm phép phát lại có đại diện cho chạy thật không. Phần Claude Code tự làm khi gọi hook, nếu không đo được, ghi là giới hạn.

### 5.6. Điểm dừng

1. **B1:** p95 của Bash, Read hoặc Edit `.py` trên trọn đường gọi > 200 ms → dừng, hỏi user: bất đồng bộ hay bớt feature. Không nới ngân sách khi chưa hỏi.
2. **B4:** test cả chuỗi của phiên spike lệch (khác số step hoặc khác feature) → lỗi code. Sửa trước B6f.
3. **B3b:** không lượt nào có ngưỡng hữu hạn ở α = 0,1 → phần PFA không làm được. Chỉ báo độ trễ và hỏi user.
4. **B3a:** ước tính thời gian phát lại cho số chính > 6 giờ → hỏi user trước B7.

## 6. Các bước

| Bước | Việc | Đầu ra kiểm chứng | Phụ thuộc |
|---|---|---|---|
| B0 | Ghi #26; cập nhật CLAUDE.md §0 và plan tổng thể | commit | — |
| B1 | Spike (mục 4.6); ⏸ user chạy phiên khoảng 15 phút | `spike.md`, payload, transcript. Điểm dừng 1 | B0 |
| B2 | Amendment 5 (mục 5, gồm U10), review 3 vòng, ⏸ user duyệt, commit chốt | commit, ghi quyết định mới | B1 |
| B3a | Script tải (ghi `params.json` có `started_at` và checksum); tải đợt không có kết cục; data card phần cấu trúc | `results/p5-download/…`. Điểm dừng 4 | B2 |
| B4 | `qcd/claude_code.py` (TDD); test mẫu; test cả chuỗi của phiên spike; test trên mẫu cấu trúc JSONL của TB2 | test pass. Điểm dừng 2 | B1, B3a |
| B5 | Tune và train M1-6, M1-DS (5 seed mỗi bản); model gọn; test khớp `gbdt.py` với `lightgbm` | `results/p5-train/…` | B2 |
| B6 | `plugin/`: hook, state theo phiên, chế độ, fail-open, chế độ thử, `userConfig`, `/qcd-status`, README, script xuất (TDD); code review | test pass, báo cáo review | B4, B5 |
| B6f | Commit đóng băng code, ghi vào `decisions.md` | commit | B6 |
| B3b | Tải đợt kết cục; phân loại theo mục 5.1; đếm | `results/p5-download/…`. Điểm dừng 3 | B6f |
| B7 | Run RQ4: PFA và báo động (M1-6, M1-DS, B0); độ trễ | `results/p5-rq4/…`, `results/rq4-latency/…` | B3b |
| B8 | Báo cáo số liệu, review 3 vòng, ⏸ user duyệt số | `report.md`, ghi quyết định mới | B7 |
| B9 | ⏸ Cài qua marketplace private trên máy user; thử 3 chế độ bằng chế độ thử; đo trên phiên thật (observe, mô tả) | log | B6 |
| B10 | ⏸ User tra điều khoản (U1) và chọn M1-6 hay M1-DS; mở public; nộp form tại https://claude.ai/directory/manage (cần gói claude.ai trả phí; đối chiếu #7) | xác nhận đã nộp | B8, B9 |

Sau B8: lập plan riêng cho bản thảo v2 (thêm RQ4) và việc quay lại v1 từ Task 17 bước 3.

## 7. Chi phí ước lượng (thô)

- **Ổ D:** khoảng 0,94 GB (theo kích thước file trên API).
- **CPU:**
  - tune và train hai bản: khoảng 1–2 giờ. T1 của P4 tune 6 biến thể trong 31 phút;
  - đánh giá PFA: vài phút;
  - phát lại đo độ trễ: tính ở B3a, có điểm dừng 4.
- **Công sức của user:**
  - phiên spike khoảng 15 phút;
  - duyệt ở B1, B2, B8, B9, B10;
  - tra điều khoản ở B10;
  - để plugin chạy observe trong công việc hằng ngày ở B9.

## 8. Pre-mortem

1. **Độ trễ.** Riêng Python cộng import `qcd` đã khoảng 92 ms (p50, reviewer đo nhanh), Git Bash thêm khoảng 36 ms, Edit `.py` gọi ruff hai lần. B1 đo theo loại step với state của run dài, đặt ngay đầu để phủ quyết trước B3–B7.
2. **Hook và phát lại lệch nhau:** call bị từ chối, dạng `tool_response`, thứ tự call song song, đường dẫn Windows. Phòng bằng các quy tắc ở mục 5.2, ưu tiên `PostToolBatch`, và test cả chuỗi của phiên spike ở B4.
3. **Pháp lý (A12).** M1-DS được đánh giá song song, nên luôn có một bản phát hành được.
4. **Lệch phiên bản Claude Code giữa TB2 và máy user.** B3a đếm phiên bản và `tool_name`; bộ chuyển đổi có quy tắc chuẩn hóa và test trên cấu trúc của cả hai.
5. **Quá ít task có trial S:** 5 lượt xoay vòng và điểm dừng 3.

## 9. Giới hạn ghi sẵn

- PFA của RQ4 chỉ đúng cho quần thể "Claude Code + GLM-4.7 + task TB2".
  - Không có đảm bảo cho phiên dùng thật: khác model (Claude), khác loại task, và khác phân bố độ dài run. Trial TB2 là một run dài một prompt; khi dùng thật là nhiều run ngắn giữa các prompt (X1, X3 cho thấy ℓ tăng theo k).
  - Log phiên thật không có nhãn, nên không kiểm được PFA.
  - README và bài ghi rõ.
- Với α = 0,1 theo run, một ngày có nhiều run sẽ có báo động giả. Bài báo PFA theo run để người dùng tự hình dung.
- Tỷ lệ báo động trên F đo theo kết cục cả run, không đo theo τ.
- M1-6 mất khoảng 40% run F⁺ so với bài chính; M1-DS còn rất ít dữ liệu. Model đóng gói khác các model của RQ1–RQ3.
- Có vài cặp tên task gần nhau giữa phần train và TB2, ví dụ `install-windows-xp`/`install-windows-3.11`. Nội dung có trùng không thì chưa kiểm.
- Ánh xạ lỗi của edit/view (`ERROR:`) và chuẩn hóa Read là quy tắc mới, không có trong dữ liệu train.
- Không có ruff (hoặc khác phiên bản) thì không có đảm bảo PFA.
- Bỏ tool call trong subagent; không có lời agent (S1); chỉ thử trên Windows.
- Hook không có hạn chót bên trong (khác S2, #28): khi ruff chậm, hook có thể vượt timeout 30 s; lô đó không vào state.
- Script hook bị mất giữa phiên (cache plugin bị xóa) làm Python thoát mã 2, Claude Code chặn prompt cho tới khi tắt plugin (#28).

## 10. Tự review 3 vòng (bản 1, tóm tắt)

- **Vòng 1:**
  - lint đọc đoạn code trong tham số của edit, không đọc đĩa;
  - `Step.message` không có trong payload, nên sửa thành S1;
  - các số P0, P3, E2 và metadata API khớp nguồn.
- **Vòng 2:**
  - đổi sang 5 lượt xoay vòng (S3);
  - thêm B0 (S4);
  - dồn ẩn số vào spike;
  - khớp #0, #7, #9; ghi #26.
- **Vòng 3:**
  - câu khó nhất là PFA không chuyển sang phiên thật, nên ghi là giới hạn chính;
  - fail-open (S2);
  - đếm tool call trong subagent (S7).

## 11. Review độc lập (bản 1) và chỗ sửa trong bản 2

Báo cáo: `review-doc-lap.md`. Mọi khẳng định về tài liệu Claude Code, số liệu và lập luận conformal được reviewer xác nhận đúng.

| Phát hiện | Sửa ở |
|---|---|
| C1. A12 bị bỏ sót | Lựa chọn 8 (user); U1; M1-DS (5.3); B10; pre-mortem 3 |
| C2. Kết cục tải trước khi code chốt | Tải hai đợt B3a/B3b; commit đóng băng B6f; quy tắc bộ chuyển đổi và phân loại ghi trong amendment (5.1, 5.2); DoD 3, 4 |
| C3. Call hook không thấy; `tool_response` khác JSONL | Quy tắc bỏ (5.2); kịch bản spike (4.6); test cả chuỗi (DoD 6); ưu tiên `PostToolBatch` |
| I1. Call song song; `PostToolBatch` | Mục 3, 4.2; đo chờ khóa nếu dùng `PostToolUse` |
| I2. Phép đo chưa đúng đại lượng; phiên thật bị bỏ | Lựa chọn 7 (user); 5.5 (gồm call của subagent, chế độ mặc định, p95 lớn nhất qua các chế độ) |
| I3. Spike không đo trường hợp xấu nhất | 4.6, 4.7; điểm dừng 1 theo loại step |
| I4. Lỗi edit/view không vào feature | 5.2 (tiền tố `ERROR:`, chuẩn hóa Read); giới hạn |
| I5. Lệch phiên bản Claude Code | U6; B3a; spike ghi phiên bản; README ghi phiên bản tối thiểu |
| I6. Cỡ mẫu, độ mạnh, cách đọc | 5.4 (cách đọc E8, độ mạnh, câu đọc ghi sẵn, PFA khớp nhau, tầng độ dài, mức ý nghĩa) |
| I7. State theo phiên; `/qcd-status` | 4.1, 4.3; DoD 6 |
| I8. Thiếu hai phần của §5 | Mục 2, 3; pre-mortem 3, 4 |
| I9. Độ lớn phần dữ liệu mất | 5.3; giới hạn |
| m1 timeout, `onFailure`, phiên bản tối thiểu | 4.3, 4.4; DoD 9 |
| m2 ruff | 4.4 |
| m3 loại exception | 5.1 |
| m4 nhiều prompt | 5.2 |
| m5 0,94 GB, session lớn, file của subagent | 5.1; U11; mục 7 |
| m6 ghi những gì đã thấy | 5.0 |
| m7 `started_at` của run tải | DoD 3; B3a |
| m8 chế độ thử | 4.4; DoD 9 |
| m9 đường dẫn Windows | 5.2 |
| m10 MultiEdit, Write, NotebookEdit | 5.2 |
| m11 dùng lại `gbdt.py` | 4.4 |
| m12 so sánh với X5 chưa đúng | 5.4 (đổi sang tỷ lệ báo động trên F⁰) |
| m13 ngưỡng đóng gói, sha256 | 4.5; 5.4 |
| m14 `alpha` là chuỗi; `gh auth setup-git`; #8; giới hạn | 4.3; U13; DoD 1; mục 9 |

**Câu khó nhất của reviewer** là: vì sao đóng gói M1 thay vì B0, khi RQ2 không phân biệt được hai phương pháp? Bản 2 trả lời theo ba hướng:
- định vị RQ4 là câu hỏi khả thi (5.0);
- đặt B0 ở mọi bảng, kể cả bảng độ trễ;
- ghi sẵn câu đọc cho trường hợp M1 không hơn B0 (5.4).

Lý do giữ M1 trong plugin là #0, tức lý do của đề tài, không phải kết quả thực nghiệm. Bài phải nói đúng như vậy.
