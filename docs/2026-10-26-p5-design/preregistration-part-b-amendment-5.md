# Pre-registration — Phần B, bổ sung 5 (amendment 5): RQ4 trên Claude Code

- **Trạng thái:** ĐÃ CHỐT ngày 2026-10-27. User duyệt (#27).
  - Từ đây tới trước khi tải đợt 2, quy tắc G1–G7 chỉ được đổi qua G2.10 hoặc G2.11. Mỗi lần đổi ghi thành một mục "Làm rõ trước RQ4" ở cuối file, trong commit riêng.
  - Từ khi tải đợt 2, chỉ được sửa lỗi code theo G9. Đổi quy tắc phải thành amendment 6 (G8).
  - Lịch sử: bản này là bản nháp thứ 3. Bản nháp đã qua review độc lập 3 vòng (bản ghi review lưu cục bộ, không commit; tóm tắt ở mục "Review 3 vòng" cuối file) và có hai quyết định của user (mục "Quyết định của user").
- **Bổ sung cho:**
  - Phần B, bản chốt `docs/2026-10-21-p2-design/preregistration-part-b.md` (commit `36dbd4c`);
  - amendment 1 `docs/2026-10-21-p3-design/preregistration-part-b-amendment-1.md`;
  - amendment 2 `docs/2026-10-22-p4-design/preregistration-part-b-amendment-2.md`;
  - amendment 3 và 4 `docs/2026-10-26-amendment-3/preregistration-part-b-amendment-{3,4}.md`.
  - Năm file này giữ nguyên. Amendment 4 cũng đánh số mục bằng G; khi trích, ghi "amendment 5 G…".
- **Phạm vi:** chỉ RQ4 (Phần B §7, mục "RQ4 — độ trễ plugin"). Bản chốt chỉ đăng ký độ trễ tính toán p50, p95, p99 mỗi tool call với ngân sách p95 ≤ 200 ms. Amendment này giữ nguyên ngân sách và thêm phần hiệu chỉnh trên Claude Code (G1–G5).
- **Thời điểm:** sau spike (commit `d4d36fe`; sửa câu chữ ở `b4fefd9`), trước run tải đợt 1 (B3a). Commit chốt amendment phải có trước `started_at` của run tải đợt 1 (DoD 3 của thiết kế).
- **Nguồn:**
  - thiết kế P5 `design.md` (cùng thư mục) §5, bản 2, duyệt ngày 2026-10-26 (#26);
  - kết quả spike `spike.md` (cùng thư mục);
  - plan `plans/2026-10-26-p5-plugin-rq4.md`: `PATTERNS` (Task 5, bước 3), các regex của bộ chuyển đổi (Task 5, bước 2) và khối phân loại (Task 9, bước 2), chép nguyên văn ở G1 và G2.
  - Chỗ khác thiết kế §5 ghi ngay trong mục tương ứng, kèm lý do; bảng tổng hợp ở mục "Ảnh hưởng".
- **Định vị** (design §5.0). RQ4 là câu hỏi về khả thi, gồm hai phần:
  - độ trễ tính toán của plugin so với ngân sách đã đăng ký;
  - hiệu chỉnh lại trên một harness mới (Claude Code) có giữ được PFA không.

  Tỷ lệ báo động trên trial F được báo cạnh B0, kèm một kiểm định có câu đọc ghi sẵn. Lý do đóng gói M1 thay vì B0 là #0, tức lý do của đề tài, không phải kết quả thực nghiệm; bài nói đúng như vậy (design §11).
- **Không đổi:** mọi phương pháp, dữ liệu, thủ tục và kết quả của RQ1–RQ3, amendment 3 và 4; mọi số liệu đã có ở P0–P4.

## Quyết định của user (AskUserQuestion, 2026-10-27)

Cả hai quyết định được đưa ra trước khi thấy bất kỳ nội dung nào của TB2.

- **I1 — "Giữ làm step lỗi".** Call bị chặn trước khi chạy (`<tool_use_error>`) và call bị từ chối quyền được giữ làm step lỗi ở cả hai đường (G2.5, G2.6). Call bị ngắt vẫn bị bỏ ở cả hai đường, vì hook không thấy chúng.
- **Q2 — "Nối theo thời gian, reset W".** Trial có nhiều file session chính: các file sắp theo thời gian, mỗi file bắt đầu đoạn mới, M_i là max trên chuỗi nối (G1.3, G2.9). Cách này giống plugin, vốn giữ state theo session.

## G0 — Những gì đã thấy trước khi chốt

**Danh sách của design §5.0, nguyên văn:**
- Claude đã đọc qua API danh sách bài nộp, danh sách thư mục trial, và cây file (có kích thước) của một trial.
- Reviewer đọc cây file có kích thước của cả bài nộp. Từ đó biết 48 trial có `exception.txt`, 1 trial thiếu `reward.txt`, và kích thước của từng session `.jsonl`, `ctrf.json`, `test-stdout.txt`. Các thông tin này có thể tương quan với kết cục.
- Reviewer mở 4 file không chứa kết cục: `config.json` của job; `agent/install.sh`, `command-0` và `command-1` của trial `adaptive-rejection-sampler__QNJBynP`.
- Chưa ai mở `reward.txt`, `result.json`, `ctrf.json`, `test-stdout.txt`, `exception.txt` hay session `.jsonl` nào.

**Thêm:**
1. **Số đếm suy từ cây file và tên task** (design §5.3, §5.4):
   - 89 task chia theo fold là 17/26/17/14/15; `pytorch-model-recovery` có cả 5 trial thiếu session chính;
   - trên CodeTraceBench, bỏ 89 task của TB2 còn S 981, F⁺ 604 (M1-6) và S 131, F⁺ 111 (M1-DS). Nhãn S/F⁺ của CodeTraceBench đã thấy từ P1.
2. **Mọi kết quả P0–P4 và amendment 3–4 trên CodeTraceBench.** Số dùng cho ước lượng độ mạnh ở G5: Δ của RQ2 (M1 − B0, α = 0,1) = 0,030 [−0,003; 0,062] trên 271 task có run F⁺ (`docs/2026-10-22-p4-results/report.md` §2).
3. **Số đo spike đã dùng** (`spike.md`, bản ở commit `b4fefd9`). Số đo spike chỉ là bằng chứng cho kiến trúc, không phải kết quả RQ4:
   - mục "Bench độ trễ", bảng đầu, p95 dạng exec với model compact: edit 204,9 ms, shell 167,3 ms, view 163,1 ms. Dạng Git Bash: 265,5 / 224,5 / 227,9 ms. `json.load` model mất 48,6 ms.
   - mục "Phương án tối ưu", dòng `exec-S | … | compact1`, p95: edit 191,0 ms, shell 158,6 ms, view 142,2 ms. `parity f1 == f2: True` (49 feature).
   - mục "Kết luận", điểm 4: ở dạng exec, p95 của compact thấp hơn `json` từ 46 đến 48 ms. Bước nạp model mất khoảng 1,4 ms với compact, so với khoảng 49 ms với `json.load`. Số 1,4 ms lấy từ một phép phân rã nhanh, không phải run chính thức.
   - mục "Kết luận", điểm 7: log `--debug` không ghi thời lượng hook (U12).
   - mục "Mỗi loại call được hook thấy thế nào": lô `PostToolBatch` gồm call lỗi khi chạy, lỗi kiểm đầu vào và bị từ chối quyền; không gồm call bị ngắt. `tool_response` trùng tool_result của transcript từng ký tự ở 14 call của luồng chính.
4. **Phiên spike** chạy headless trên Claude Code **2.1.283**, model sonnet, máy Windows, một session. Thư mục làm việc là thư mục đồ chơi `D:\qcd-spike-run2` (ban đầu chỉ có `toy.py`). Phiên không dùng dữ liệu nào của TB2.
5. **Khi viết amendment này** (Claude, 2026-10-26 và 2026-10-27), ngoài các tài liệu đã nêu, Claude đọc thêm:
   - code trong plan P5, Task 5–9;
   - `qcd/p3.py`, `qcd/detect.py`, `qcd/metrics.py`;
   - cột `model` và `agent` của `runs.parquet` (không đọc nhãn), để kiểm tên model của M1-DS (G3);
   - mã nguồn công khai của Harbor (github.com/harbor-framework/harbor). Đây là mã nguồn công cụ, không chứa dữ liệu TB2.
     - **Nhánh main, đọc ngày 2026-10-26**, HEAD `e77a18bfeed53f907f335b9132d87006e01b3dfd`. Commit cuối của từng file đều có trước lúc đọc: `src/harbor/trial/trial.py` ở `2779aa3` (2026-10-22), `src/harbor/models/trial/result.py` ở `d0fe0b2` (2026-10-16), `src/harbor/models/trial/paths.py` ở `bfe9639` (2026-10-22).
       - `trial.py`: `_record_exception` ghi `exception.txt` bằng `traceback.format_exc()`; `_run_agent_phase` raise `AgentTimeoutError(f"Agent execution timed out after {timeout_sec} seconds")` `from` `asyncio.TimeoutError`;
       - `result.py`: `ExceptionInfo` có `exception_type`, `exception_message`, `exception_traceback`, `occurred_at`; `TrialResult.exception_info`;
       - `paths.py`: `exception.txt` và `result.json` nằm ở gốc thư mục trial.
     - **Bản quanh lúc nộp bài** (controller, cũng là Claude, kiểm ngày 2026-10-27 qua GitHub REST API (`commits?path=…`) và raw.githubusercontent.com, đọc `trial.py` và `result.py` ở `abf85d3`): `trial.py` ở commit `abf85d368682d0db6b520e2c6085eb2e051f0337` (2026-02-06T03:13Z, trước job 13:08 cùng ngày) cũng ghi `exception.txt` bằng `traceback.format_exc()`, có `raise AgentTimeoutError(…) from e` và `ExceptionInfo.from_exception(e)`. `result.py` cùng commit có `ExceptionInfo.exception_type: str` và `TrialResult.exception_info`.
   - Reviewer của vòng 1 chạy lại hai đường của bộ chuyển đổi trên fixture của spike (không phải dữ liệu TB2).

   Claude và reviewer không mở file nào của TB2.

**Chưa thấy:** mọi nội dung của TB2 ngoài các mục trên, gồm session `.jsonl` và mọi file kết cục; mọi kết quả của M1-6 và M1-DS (chưa train).

## G1 — Dữ liệu và phân loại trial

1. **Nguồn:** `harborframework/terminal-bench-2-leaderboard` (Apache-2.0), revision `572b2614be2c0cb2527e14f5b1e4026f1072e6c1`, thư mục `submissions/terminal-bench/2.0/ClaudeCode__GLM-4.7/2026-02-06__13-08-08/` (gọi là JOB).
   - Gồm 445 thư mục trial (89 task × 5), cùng `config.json` và `result.json` của job.
   - Đây là bài nộp duy nhất có tên harness Claude Code trong 75 bài nộp. Model bên dưới là GLM-4.7.
2. **Trial:** một thư mục con của JOB, tương đương một run của CodeTraceBench.
   - `task_name` là tên thư mục bỏ phần từ `__` cuối cùng trở đi (`tb2.task_of`).
   - fold_TB2 = `labels.fold(task_name)` = sha256(`task_name`) mod 5, như Phần A §6.
3. **Session** (Q2, user chọn):
   - **Session chính** gồm mọi file `.jsonl` nằm trực tiếp trong `agent/sessions/projects/<thư mục>/` (`tb2.main_sessions`).
     - Các file sắp theo `timestamp` của bản ghi đầu tiên có trường này. File không có `timestamp` xếp sau, theo tên. Hòa thì theo tên.
     - Mỗi file bắt đầu (các) đoạn mới (G2.9).
     - Data card đếm số trial có nhiều hơn một file (cột `n_main_files`). Quy tắc đã ghi trước, nên số này chỉ để báo.
   - **Session subagent** là các file `agent/sessions/projects/*/*/subagents/*.jsonl`. Chỉ dùng để đếm và để phát lại ở G6, không tạo step.
4. **Tải hai đợt**, mẫu đường dẫn chép nguyên văn từ plan (Task 5, bước 3):

   ```python
   JOB = "submissions/terminal-bench/2.0/ClaudeCode__GLM-4.7/2026-02-06__13-08-08"
   PATTERNS = {"sessions": [f"{JOB}/*/agent/sessions/projects/*/*.jsonl", f"{JOB}/*/agent/sessions/projects/*/*/subagents/*.jsonl",
                            f"{JOB}/*/config.json", f"{JOB}/config.json"],
               "outcomes": [f"{JOB}/*/verifier/reward.txt", f"{JOB}/*/result.json", f"{JOB}/*/exception.txt", f"{JOB}/*/agent/claude-code.txt",
                            f"{JOB}/result.json"]}
   OUTCOME_NAMES = ("reward.txt", "result.json", "exception.txt", "ctrf.json", "test-stdout.txt", "claude-code.txt")
   ```

   - **Đợt 1 (`sessions`, không có kết cục):** khoảng 0,94 GB theo kích thước trên API (con số này của design còn gồm `agent/claude-code.txt`). Mẫu được hiểu theo `fnmatch`, như `allow_patterns` của `huggingface_hub`: `*` khớp cả `/`.
     - Test của Task 5 chặn mẫu đợt 1 khớp bất kỳ file kết cục nào, kể cả `agent/claude-code.txt`.
     - Sau khi tải, script dừng với lỗi nếu thấy file mang tên trong `OUTCOME_NAMES`, trừ thư mục `.cache`.
   - **`agent/claude-code.txt` thuộc đợt 2** (khác design §5.1). File này có sự kiện result cuối của phiên Claude Code, nên tương quan với kết cục.
   - **Đợt 2 (`outcomes`):** chỉ chạy sau commit đóng băng (G8).
     - Script từ chối chạy khi thiếu `--freeze <commit>`, hoặc khi commit đó không nằm trong lịch sử của HEAD.
     - `params.json` ghi `freeze_diff_stat` = `git diff --stat <freeze> HEAD -- qcd plugin`. Kiểm này chỉ là gờ giảm tốc; G8 mới là quy tắc.
   - Mỗi đợt ghi một run `results/p5-download/<ts>_seed0`, có `started_at` và sha256 của mọi file đã tải.
   - `result.json` của trial chỉ dùng để đọc loại exception (mục 5). `result.json` của job và `claude-code.txt` không dùng để phân loại.
5. **Phân loại** (ghi trước, áp ở đợt 2), chép nguyên văn từ plan (Task 9, bước 2):

   ```python
   AGENT_FAIL = {"AgentTimeoutError"}  # exception tính là thất bại của agent (G1)
   EXC_LINE = re.compile(r"^([A-Za-z_][\w.]*)(?::|\(|$)", re.M)  # dòng "kiểu: thông điệp" (hoặc "Kiểu(…)") ở cột 0 của traceback


   def exception_type(result_text, exception_text):
       """Tên lớp exception của trial (G1): exception_info.exception_type của result.json; thiếu thì lấy dòng kiểu cuối của exception.txt
       (Harbor ghi traceback.format_exc(), nên dòng kiểu cuối là exception được raise sau cùng). Không có exception → None."""
       try:
           e = (json.loads(result_text) if result_text else {}).get("exception_info") or {}
           if isinstance(e.get("exception_type"), str) and e["exception_type"]:
               return e["exception_type"].rsplit(".", 1)[-1]
       except (ValueError, AttributeError):
           pass
       if exception_text and exception_text.strip():
           m = EXC_LINE.findall(exception_text)
           return m[-1].rsplit(".", 1)[-1] if m else "unknown"
       return None


   def classify(reward_text, exc_type):
       """G1 → (pop, lý do loại): S nếu reward = 1; F nếu reward = 0 và không exception hoặc exception là AgentTimeoutError; còn lại loại."""
       if reward_text is None:
           return None, "no_reward"
       try:
           r = float(reward_text.strip())
       except ValueError:
           return None, "reward_not_01"
       if r == 1:
           return "S", ""
       if r != 0:
           return None, "reward_not_01"
       if exc_type is not None and exc_type not in AGENT_FAIL:
           return None, "infra_exception"
       return "F", ""


   def outcomes(trial):
       """Đọc file kết cục của một trial (chỉ gọi ở đợt 2, sau đóng băng)."""
       t = pathlib.Path(trial)
       rd = lambda p: (t / p).read_text(encoding="utf-8", errors="replace") if (t / p).exists() else None
       exc = exception_type(rd("result.json"), rd("exception.txt"))
       pop, why = classify(rd("verifier/reward.txt"), exc)
       return {"pop": pop or "", "excluded": why, "exception": (exc or "")[:80]}
   ```

   - **Nguồn đọc:** `verifier/reward.txt`, `result.json` và `exception.txt` ở gốc trial. Thiếu file thì giá trị là `None`. Đọc bằng UTF-8, ký tự hỏng được thay thế (`errors="replace"`).
   - **Loại exception** (`exception_type`):
     - lấy `exception_info.exception_type` trong `result.json`, bỏ tiền tố module (phần trước dấu `.` cuối);
     - thiếu trường này, hoặc `result.json` không đọc được, thì lấy dòng kiểu cuối cùng của `exception.txt`: dòng ở cột 0 có dạng `<tên>: …`, `<tên>(…` hoặc chỉ `<tên>`, cũng bỏ tiền tố module;
     - `exception.txt` có nội dung mà không có dòng kiểu nào thì loại là `unknown`;
     - không có exception ở cả hai nguồn thì loại là `None`.
   - **Phân loại** (`classify`):
     - **S:** reward = 1, có exception hay không.
     - **F:** reward = 0, và hoặc không có exception, hoặc loại exception là `AgentTimeoutError`. Agent hết giờ là thất bại của agent.
     - **Bị loại theo kết cục:** thiếu reward (`no_reward`); reward không đọc được thành số, hoặc ∉ {0, 1} (`reward_not_01`); reward = 0 kèm loại exception khác, gồm `unknown` (`infra_exception`).
   - **Quan hệ với design §5.1:** quy tắc này cài đúng ý định của design §5.1 ("F: reward = 0, và hoặc không có exception, hoặc exception là `AgentTimeoutError`"). Nó chỉ quy định cách đọc loại exception.
     - Bản nháp đầu dùng "nội dung `exception.txt` bắt đầu bằng `AgentTimeoutError`".
     - Theo mã nguồn Harbor ở cả hai mốc đã đọc (G0.5), `exception.txt` là traceback đầy đủ, và `AgentTimeoutError` được raise `from` `asyncio.TimeoutError`. Nếu bài nộp ghi file theo cách đó, quy tắc cũ sẽ loại mọi trial hết giờ.
   - **Giới hạn:** phiên bản Harbor chính xác của bài nộp chưa được xác minh. Hai mốc đã đọc (2026-02-06 và nhánh main tháng 10/2026) cho cùng hành vi. Data card ghi phiên bản Harbor đọc được từ `config.json` của job, nếu có. Đường dự phòng qua `exception.txt` đúng cho cả traceback đầy đủ lẫn một dòng `Kiểu: thông điệp`.
6. **Bị loại theo cấu trúc** (không cần kết cục, đếm được từ đợt 1):
   - thiếu session chính;
   - đọc hoặc parse session chính lỗi: `ValueError` và lớp con của nó (gồm `JSONDecodeError`), `UnicodeDecodeError` hoặc `MemoryError`.
     - Khi đó cột `parse_error` của `tb2.structure` ghi tên lỗi, và mọi trial có `parse_error` khác rỗng bị bỏ ở đánh giá (`p5.rq4`) và ở phép đo độ trễ tính toán (`p5.latency`).
     - Lỗi đọc file **subagent** không làm hỏng session chính: cột `sub_parse_error` ghi tên lỗi, file đó bị bỏ khi phát lại (G6), và trial vẫn được đánh giá.
     - Giải U11: không có giới hạn kích thước. Trial chỉ bị loại khi đọc lỗi. Data card ghi kích thước session chính lớn nhất.
   - 0 step sau quy tắc bỏ của G2.
     - Khác design §5.1 ("0 tool call ở luồng chính"): trial mà mọi call đều bị bỏ cũng không có thống kê nào. Data card đếm riêng hai trường hợp.
7. **Data card** đếm lý do loại:
   - **Theo kết cục:** mỗi trial một lý do, là lý do đầu tiên theo thứ tự kiểm của `classify` (`no_reward`, rồi `reward_not_01`, rồi `infra_exception`).
   - **Theo cấu trúc:** thiếu session, `parse_error`, 0 step, đếm riêng.
   - Trial có cả lý do theo kết cục lẫn theo cấu trúc được đếm ở cả hai bảng. Data card ghi thêm tổng số trial bị loại.

   Quần thể đánh giá của G4–G5 là các trial S và F còn lại.

## G2 — Bộ chuyển đổi (một bộ cho hai đường: payload hook và session JSONL)

**Khác design §5.2.** Căn cứ là `spike.md` (bảng "Mỗi loại call được hook thấy thế nào"; "Kết luận", điểm 1; "Hệ quả cho các task sau", điểm 1–4) và lựa chọn I1 của user. Thiết kế giả định hook không bao giờ thấy call bị từ chối. Spike cho thấy:
- hook **có** thấy call lỗi kiểm đầu vào và call bị từ chối quyền;
- hook **không** thấy call bị ngắt;
- lô `PostToolBatch` không có cờ lỗi.

Vì vậy:
- (a) call bị ngắt bị bỏ ở **cả hai** đường, theo văn bản kết quả;
- (b) call bị chặn (lỗi kiểm đầu vào, từ chối quyền) được **giữ** làm step lỗi ở cả hai đường, thay vì bị bỏ ở đường JSONL như design;
- (c) cờ lỗi suy từ văn bản ở cả hai đường; `is_error` của JSONL không dùng;
- (d) tiền tố `ERROR: ` của design cho edit/view lỗi chỉ áp cho call bị chặn, vì chỉ văn bản của loại này nhận ra được mà không cần cờ lỗi;
- (e) call shell và other bị chặn thành kind `rejected` (mục 6).

Các quy tắc khác của design §5.2 giữ nguyên.

1. **Sự kiện hook:**
   - **`PostToolBatch`:** hook chạy một lần mỗi lô tool call, với `tool_calls` theo đúng thứ tự tool_use.
   - Payload có `agent_id` (lô trong subagent) bị bỏ qua: hook khởi động rồi thoát, không tạo step.
   - **`UserPromptSubmit`** đánh dấu ranh giới prompt.
   - Riêng plugin: prompt bắt đầu bằng `/qcd-status` không mở run mới (design §4.1). TB2 không có prompt này.
2. **Đường JSONL:**
   - đọc các file session chính (G1.3), bỏ mọi bản ghi có `isSidechain`, không đọc file subagent;
   - một lô là các block tool_use cùng `message.id` trong bản ghi assistant (thiếu `message.id` thì dùng `uuid`);
   - thứ tự step là thứ tự tool_use trong file;
   - kết quả của một call là block tool_result có cùng `tool_use_id`.

   Cách chia lô chỉ ảnh hưởng số lần gọi hook ở G6, không ảnh hưởng chuỗi step.
3. **Prompt (đường JSONL).** Một bản ghi là prompt khi thỏa đủ:
   - `type` = `user`, không có `isSidechain`, không có `isMeta`, không có `isCompactSummary`;
   - content là chuỗi, hoặc là list khác rỗng không chứa block tool_result;
   - `text_of(content)` không khớp `REJECTED` (mục 5). Điều kiện này áp cho cả content dạng chuỗi lẫn dạng list.

   Như vậy:
   - bản ghi list `[Request interrupted by user for tool use]` không phải prompt (spike: không có `UserPromptSubmit` tương ứng);
   - bản tóm tắt khi nén ngữ cảnh (compaction, bản ghi user có `isCompactSummary`) không phải prompt. Đây là **giả định** theo mô hình hook của Claude Code: compaction không đi qua `UserPromptSubmit`. Spike chưa thấy trường hợp này. Quy tắc ghi trước khi thấy session nào của TB2; data card đếm số bản ghi như vậy (cột `n_compact`), chỉ để báo.
   - Tool call đứng trước prompt đầu tiên của một file thuộc một đoạn có prompt rỗng.
   - Văn bản prompt dùng làm "task" cho các feature `r_*`: ở JSONL là `text_of(content)`, ở hook là trường `prompt`. Spike: trường `prompt` đúng nguyên văn ở 12/12 prompt; test cả chuỗi (mục 11) kiểm sự trùng với JSONL.
4. **obs:** nội dung tool_result mà model thấy, dạng chuỗi (`text_of`):
   - content là chuỗi thì giữ nguyên;
   - content là list: block `text` lấy trường `text`, block khác thành `[<type>]`, nối bằng `\n`;
   - `None` thành chuỗi rỗng.

   Ở hook, content này là `tool_response`. Spike cho thấy nó trùng tool_result của transcript từng ký tự ở 14 call, kể cả `\r\n` và dạng list. Sau bước trên, `\r\n` được đổi thành `\n` ở cả hai đường. Quy tắc này lấy từ test của plan (Task 6), design không ghi.
5. **Ba nhóm văn bản và quy tắc bỏ (cả hai đường)**, chép nguyên văn từ plan (Task 5, bước 2):

   ```python
   # Văn bản kết quả của call không chạy (G2). REJECTED gồm mọi loại; dùng cho is_prompt và data card.
   REJECTED = re.compile(r"\A\s*(?:<tool_use_error>|\[Request interrupted by user|The user doesn't want to proceed|Permission to use \S+ has been denied"
                         r"|Permission for this tool use was denied)")
   # Bị ngắt: lô của hook không có (spike) → bỏ ở cả hai đường
   INTERRUPTED = re.compile(r"\A\s*(?:\[Request interrupted by user|The user doesn't want to proceed)")
   # Bị chặn trước khi chạy (lỗi kiểm đầu vào, từ chối quyền): lô của hook có (spike) → giữ làm step lỗi (G2; user chọn 2026-10-27)
   BLOCKED = re.compile(r"\A\s*(?:<tool_use_error>|Permission to use \S+ has been denied|Permission for this tool use was denied)")
   ```

   - **Bỏ** (không thành step, không tính vào T): call có văn bản kết quả khớp `INTERRUPTED`. Ở đường JSONL, tool_use không có tool_result nào cũng bị bỏ.
   - **Giữ làm step lỗi:** call có văn bản khớp `BLOCKED` (mục 6).
   - Mẫu `Permission for this tool use was denied` là văn bản của Claude Code 2.1.283 (spike). Mẫu cũ `Permission to use \S+ has been denied` vẫn giữ.
   - Data card đếm các call khớp `REJECTED` theo loại, bằng các cột của `tb2.structure`:
     - lỗi kiểm đầu vào (`<tool_use_error>`): `n_validation`, kèm phân bố theo `tool_name` (`validation_tools`);
     - bị từ chối quyền (hai mẫu `Permission …`): `n_permission`;
     - bị ngắt: `n_interrupted`;
     - không có kết quả: `n_no_result`.
   - **Phương án đã cân nhắc** (user chọn (B), I1):
     - **(A) Bỏ call bị chặn ở cả hai đường** (bản nháp đầu). Không cần ánh xạ nào mới. Đổi lại, mất một tín hiệu mà M1 đã học: dữ liệu train có lỗi editor ở dạng mà `EDITOR_ERR` nhận ra (`\A\s*ERROR:` và các mẫu khác).
     - **(B) Giữ làm step lỗi.** Giữ lại tín hiệu đó, theo hai dạng có sẵn trong dữ liệu train (mục 6): edit/view thêm `ERROR: ` (`EDITOR_ERR`); shell và other thành kind `rejected`, là kind mà `qcd/adapters.py` gán cho lệnh không chạy (lượt mini-SWE-agent không có đúng một action; OpenHands từ chối với `ERROR: Cannot execute multiple commands at once`). Đổi lại, văn bản `<tool_use_error>` và văn bản từ chối quyền không có trong CodeTraceBench, nên phân bố của các step này có thể khác dữ liệu train.
6. **Lỗi và exit code** (suy từ obs, cả hai đường; `is_error` của JSONL không dùng):
   - **Bash, PowerShell không bị chặn:** exit code = N nếu obs bắt đầu bằng `Exit code N` (regex `\AExit code (-?\d+)`), không thì 0.
   - **edit, view bị chặn:** obs = `ERROR: ` + văn bản, để khớp `EDITOR_ERR`. edit, view không bị chặn giữ nguyên obs.
   - **shell và other bị chặn:** kind = `rejected`, exit code `None`, obs giữ nguyên. Các trường khác như khi không bị chặn: shell giữ `command`; other giữ `args`.
     - Với kind này, feature cho p_err = 1 (`features._err`) và không trích thao tác sửa (`textops.edit_ops`), đúng như các step `rejected` của dữ liệu train (`qcd/adapters.py`: lượt mini-SWE-agent không có đúng một action; OpenHands từ chối với `ERROR: Cannot execute multiple commands at once`). Ở các step đó, lệnh cũng không chạy, `command` được giữ, `args` rỗng với shell.
     - **Quyết định của controller (2026-10-27, N1 của review vòng 2),** cài đặt lựa chọn I1 "giữ làm step lỗi" của user, không phải lựa chọn mới. Lý do: bản trước giữ kind `shell` với exit code `None`. Khi đó `features._err` quay về `exec_error(obs)`, trả 0 với `<tool_use_error>…` và với văn bản từ chối quyền. Kết quả là p_err = 0, chuỗi lỗi bị reset, và thao tác sửa vẫn được trích từ một lệnh không chạy. Test của plan (Task 6) kiểm p_err = 1 cho call bị chặn của Bash, Edit và một tool khác.
   - **other không bị chặn:** obs giữ nguyên, không có exit code.
   - **Kiểm giả định** (I6). Lỗi mà văn bản không đánh dấu thì không vào feature. Data card ghi:
     - `errors_kept`: số call có `is_error` = true ở JSONL, không khớp `REJECTED`, theo `tool_name`;
     - `n_shell_err_noexit`: số call shell có `is_error` = true, không khớp `\AExit code`, không bị chặn và không bị ngắt;
     - `shell_noexit_heads`: dòng đầu của output các call này, chữ số thay bằng `0`, cắt 80 ký tự, chỉ ghi số đếm theo dòng.
   - **Phản ứng ghi trước với `n_shell_err_noexit` > 0** (N3; gần như chắc xảy ra, vì Bash hết giờ có `is_error` mà không có dòng `Exit code`):
     - `EXIT` được mở rộng thêm tiền tố P nếu một nhóm dòng trong `shell_noexit_heads` có dạng `P…[Ee]xit (code|status) N`. Chỉ các dòng khớp đổi; dòng khác giữ exit code 0 (New-2);
     - việc mở rộng ghi thành mục "Làm rõ trước RQ4" theo G2.10, trước commit đóng băng;
     - không nhóm dòng nào có dạng đó thì exit code của các call này giữ là 0, và data card chỉ báo số đếm.
     - Lý do kiểm: định dạng output Bash của bản Claude Code tháng 2/2026 có thể khác 2.1.283, khiến lỗi Bash thành exit code 0.
7. **Tool → kind** (design §5.2):
   - Bash, PowerShell → shell;
   - Read, Glob, Grep, LS, NotebookRead → view;
   - Edit, MultiEdit, Write, NotebookEdit → edit;
   - mọi tool khác → other (TodoWrite, TodoRead, Task, Agent, Skill, SlashCommand, WebFetch, WebSearch, …).

   Bảng đủ theo cấu tạo. Data card liệt kê mọi `tool_name` có trong TB2 cùng kind tương ứng.
8. **Trường của step** (`qcd.adapters.Step`), theo design §5.2:
   - **Bash, PowerShell:** `command` = `tool_input.command`.
   - **Read:** chuẩn hóa dòng đánh số `N→` thành `N\t` (regex `^(\s*\d+)→` → `\1\t`, theo dòng), để `NUMBERED` bỏ được các dòng này. Dạng `N\t` giữ nguyên.
   - **view:** `args.path` = `file_path`, `path` hoặc `notebook_path`; `command` = tên tool cộng `pattern` (nếu có).
   - **Edit:** thao tác `str_replace`, `old_str` = `old_string`, `new_str` = `new_string`. `replace_all` không dùng.
   - **MultiEdit:** một thao tác `str_replace`; `old_str` và `new_str` là các đoạn tương ứng của mọi edit, theo thứ tự, nối bằng `\n`.
   - **Write:** thao tác `create`, `file_text` = toàn văn `content`. Nội dung cũ, nếu có trong response, không dùng.
   - **NotebookEdit:** đoạn sửa là `new_source`, đường dẫn là `notebook_path`. File `.ipynb` không chạy lint.
   - **other:** `args` gồm các trường kiểu vô hướng của `tool_input`.
   - **Đường dẫn:** đổi `\` thành `/`.
   - **`Step.message` = ""** ở cả hai đường (S1), nên `think` luôn bằng 0.
9. **Nhiều prompt, nhiều file:**
   - Mỗi prompt mở một đoạn; mỗi file session chính cũng bắt đầu đoạn mới (Q2). Mỗi đoạn có `Tracker` riêng, nhận prompt của đoạn làm task, và CUSUM riêng bắt đầu từ W_0 = 0, như plugin.
   - Chuỗi thống kê của trial là các chuỗi W của từng đoạn nối theo thứ tự (file theo G1.3, trong file theo thứ tự bản ghi). T là tổng số step. a là chỉ số trong chuỗi nối. M_i = max của chuỗi nối.
   - **`tool_use_id` trùng giữa các file** (N4, New-1): một file resume có thể chép lại lịch sử của file trước. Khi nối các file (`tb2.join_runs`):
     - chỉ giữ lần xuất hiện đầu tiên của mỗi `tool_use_id`; một run mất hết lô vì quy tắc này cũng bị bỏ;
     - ở file thứ hai trở đi, run không có lô đứng trước run đầu tiên có `tool_use_id` mới của file đó cũng bị bỏ, vì đó là prompt chép lại. Ví dụ: file 1 = [hi, p1 + a], file 2 = bản chép file 1 + [p2 + b] cho [hi, p1(a), p2(b)].
     - Quy tắc áp như nhau cho chuỗi step (`p5._segments`) và cho phép phát lại (`p5._invocations`). Data card đếm số tool_use bị bỏ (`n_dup_tool_use`).
     - `n_compact` và `versions` đếm trên các dòng thô của mọi file, gồm cả lịch sử chép lại. Hai số này chỉ để báo.
   - B0 theo cùng quy tắc: s_k = k, đánh số lại từ 1 ở mỗi đoạn.
   - Data card đếm số trial có nhiều hơn một đoạn (`n_runs` > 1).
10. **Khi đợt 1 lộ ra trường hợp chưa lường** (đường làm rõ):
    - **Chỉ áp cho** loại bản ghi làm vỡ parity giữa hook và JSONL, hoặc làm sai cách chia đoạn; và cho việc mở rộng `EXIT` theo phản ứng đã ghi trước ở mục 6.
    - **Căn cứ** là số đếm theo loại bản ghi trong data card, không đọc từng trial.
    - Quy tắc mới ghi thành mục "Làm rõ trước RQ4" (G8), trước commit đóng băng.
    - Trước run RQ4 không tính thống kê M1 hay B0 nào trên trial TB2, ngoài test của plan.
    - Ba trường hợp đã có quy tắc ghi trước nên không đi đường này: nhiều file session chính (G1.3), `tool_use_id` trùng giữa các file (mục 9) và bản ghi compaction (mục 3).
11. **Điểm dừng 2** (design §5.6): test cả chuỗi trên phiên spike cho kết quả lệch giữa đường hook và đường JSONL (khác số step, hoặc khác 1 trong 49 feature ở bất kỳ step nào) → lỗi code. Sửa trước commit đóng băng. Quy tắc mới (nếu có) ghi vào "Làm rõ trước RQ4".

## G3 — Model (giải U10)

1. **Dữ liệu train:**
   - Lấy run `include` của CodeTraceBench thuộc S ∪ F⁺ (`p3.load`; Phần B).
   - Bỏ mọi run có `task_name` trùng nguyên văn một giá trị trong cột `task_name` của `table.csv` của run tải đợt 1. Cột này gồm mọi thư mục trial, kể cả trial bị loại ở G1 (89 task theo API).
   - **M1-6:** run của cả 6 model nguồn. Theo design: S 981, F⁺ 604, so với 1.214 và 1.012 của bài chính.
   - **M1-DS:** chỉ run có `model` bắt đầu bằng `DeepSeek/`. Trong `runs.parquet` đó là:
     - `DeepSeek/DeepSeek-V3.2` (OpenHands, Terminus2, mini-SWE-agent);
     - `DeepSeek/DeepSeekChat` (mini-SWE-agent).

     Không có run SWE-agent. Theo design: S 131, F⁺ 111.
   - **Khác design §5.3** ("Amendment ghi số theo scaffold"): danh sách task bị bỏ chỉ có sau đợt 1. Vì vậy amendment ghi quy tắc, còn số theo scaffold và quần thể lấy từ `counts` trong `params.json` của run train và chép vào data card. Tổng của M1-6 lệch 981/604 thì dừng tìm nguyên nhân (plan Task 7).
2. **Fold** của CodeTraceBench theo Phần A §6 (`labels.fold`).
3. **Tune: CV 5 fold.** Với mỗi v ∈ {0, …, 4}:
   - fit trên run của 4 fold còn lại;
   - chấm fold v bằng mục tiêu của Phần B §4:
     - mỗi scaffold dùng ngưỡng trong mẫu, là cặp nhỏ thứ ⌈0,9·n⌉ trong các cặp (M_i, U_i) của mọi run S của scaffold đó ở fold v;
     - mục tiêu là tỷ lệ phát hiện (a ≥ τ) trên run F⁺ của fold v;
     - U = `tie_u(0, traj_id)`; run lỗi xử lý theo D8 của P3 (`p3.encode`).
   - Không có ràng buộc D13 của `p3.objective`, vì CodeTraceBench ở đây không có fold test hay fold hiệu chỉnh: TB2 là tập test.
   - Fold v không có run F⁺ thì mục tiêu không xác định.
   - **Cài đặt:** `p3.tune_block("M1", runs, <4 fold còn lại>, [(v, v)], obj=p5.objective_any)`, với `p5.objective_any` = `detect.tune_objective` trên `p3.encode(r, stats, 0)` của run ở fold v.
   - **Cấu hình:** 30 cấu hình của `p3.configs("M1")`: mặc định LightGBM với δ = 0, c = ∞, cộng 29 cấu hình rút bằng `Random(0)` (Phần B, phụ lục). Tune dùng seed 0.
   - **Chọn:** `p3.select` trên 5 giá trị của mỗi cấu hình. Lấy trung bình trên các split xác định, làm tròn 9 chữ số; hòa thì chọn `config_id` nhỏ hơn (D1 của P3).
   - **Khác P3:** mỗi lần fit dùng 4 fold thay vì 2, và có 5 split thay vì 15.
   - Tune này không có điểm dừng (i), (ii) của P3. Mục tiêu CV được báo cạnh mục tiêu inner CV của P3, chỉ mô tả.
4. **Fit lần cuối:**
   - fit trên cả 5 fold (toàn bộ dữ liệu train ở mục 1) với cấu hình đã chọn, seed 0–4 (`models.m1_fit`);
   - π = tỷ lệ step có y = 1 trong tập train này; ℓ_k và W_k theo Phần B §3, với δ, c của cấu hình đã chọn.
   - **Model gọn:** `gbdt.compact` (tuple theo cây, ghi bằng `marshal`), chấm bằng `gbdt.margin_c`.
   - **Parity với LightGBM** (DoD 6), sai lệch tuyệt đối lớn nhất ≤ 1e-6: seed 0 trên toàn bộ `features.parquet`; seed 1–4 trên mẫu đều khoảng 5.000 dòng.
   - Plugin đóng gói seed 0 của bản user chọn ở B10.

## G4 — Hiệu chỉnh và test

1. **Thống kê:**
   - Với mỗi bản (M1-6, M1-DS) và seed s, mỗi trial có chuỗi W theo G2.9, tính bằng model seed s.
   - B0 tính theo G2.9.
   - Trial lỗi khi tính thống kê (`ValueError`, gồm NaN) xử lý như D8 của P3 và amendment 1 E2:
     - trial S lỗi tính là có báo động, M = +∞;
     - trial F lỗi tính là không báo động.

     Báo số lượng.
2. **Năm lượt.** Với lượt j ∈ {0, …, 4}:
   - **test:** mọi trial S và F có fold_TB2 = j;
   - **tập hiệu chỉnh:** trial S của 4 fold còn lại. Mỗi task có trial S lấy đúng 1 trial, rút theo seed s (`detect.one_run_per_task`).
   - Ngưỡng (h, u_h) là cặp nhỏ thứ r = ⌈(n+1)(1−α)⌉ trong các cặp (M_i, U_i), với U_i = `tie_u(s, <tên trial>)`. Nếu r > n thì h = +∞ (`p3.calibrate`). α ∈ {0,05; 0,1}.
   - Báo động tại a = min{k : (s_k, U) > (h, u_h)}, theo thứ tự từ điển (Phần B §3).
   - Hệ quả của công thức: h hữu hạn cần n ≥ 9 task ở α = 0,1 và n ≥ 19 task ở α = 0,05. Trial S lỗi có M = +∞, nên cũng có thể làm h = +∞ khi n đủ.
   - Lượt có h = +∞ được báo đúng như vậy, kèm lý do (`inf_reason`: thiếu task hay trial lỗi); không đổi cách chia.
3. **Phạm vi hiệu chỉnh:** M1-6, M1-DS và B0 dùng cùng thủ tục và cùng tập hiệu chỉnh.
   - Chỉ có một harness, nên không hiệu chỉnh theo scaffold như Phần B §3.
   - Model train trên CodeTraceBench, nên TB2 không tham gia train; tập hiệu chỉnh không bao giờ chứa trial của fold test (`p3.calibrate` báo lỗi nếu có).
4. **Seed s điều khiển:** seed của model (M1-6, M1-DS), việc rút 1 trial mỗi task, và số U. Thống kê của B0 không phụ thuộc seed, nhưng ngưỡng và U của B0 thì có.
5. **Ngưỡng đóng gói:**
   - `p3.calibrate` trên trial S của **mọi** fold, mỗi task 1 trial rút ở seed 0, cho cả hai mức α và cho từng bản (B0 chỉ để tham chiếu).
   - Plugin đóng gói ngưỡng của bản user chọn ở B10, cùng model seed 0.
   - Repo xuất và run RQ4 cùng ghi sha256 của model và ngưỡng (design §4.5).
   - Ngưỡng này không dùng cho metric nào ở G5.
6. **Điểm dừng 3** (design §5.6): sau đợt 2, nếu không lượt nào có h hữu hạn ở α = 0,1 thì phần PFA không làm được. Khi đó chỉ báo độ trễ tính toán và hỏi user.
   - Ở Task 11, điểm dừng này kiểm điều kiện cần n ≥ 9 từ số task có trial S theo fold, không cần metric nào.
   - Trial S lỗi (M = +∞) cũng có thể làm h = +∞; trường hợp đó chỉ thấy ở run RQ4, và được báo đúng như vậy (mục 2).

## G5 — Metric, kiểm định và cách đọc

1. **Metric chính,** cho M1-6, M1-DS và B0, ở cả hai mức α, trên dự đoán gộp 5 lượt (mỗi trial được chấm ở lượt có nó trong fold test):
   - **PFA theo trọng số task:** trung bình, qua các task có ≥ 1 trial S, của tỷ lệ trial S có báo động trong task đó;
   - **PFA theo run:** tỷ lệ trial S có báo động;
   - **tỷ lệ báo động trên F:** tỷ lệ trial F có báo động.
     - TB2 không có τ, nên số này đọc là tỷ lệ báo động trên run có kết cục thất bại.
     - Nó tương đương "tỷ lệ báo động trên F⁰" của Phần B §5, không phải "phát hiện" theo nghĩa của RQ2.
2. **Cách báo:**
   - Metric tính theo từng seed. Báo trung bình 5 seed, độ lệch chuẩn (`ddof` = 1), và giá trị seed 0 (model đóng gói) đặt cạnh.
   - CI 95% của trung bình 5 seed theo amendment 2 E1.1–E1.3: bootstrap percentile theo cụm task, 10.000 lần (`metrics.boot_counts`, `numpy.random.default_rng(0)`).
     - Danh sách task được rút: task có ≥ 1 trial S cho PFA; task có ≥ 1 trial F cho tỷ lệ báo động trên F.
   - Không dùng CI Clopper–Pearson.
3. **Cách đọc PFA** (như amendment 2 E8):
   - PFA chỉ được đối chiếu với α qua cờ "vượt α ngoài nhiễu lấy mẫu test". Cờ bật khi cận dưới CI của PFA theo trọng số task lớn hơn α.
   - CI có điều kiện theo 5 tập hiệu chỉnh cố định, nên cờ này không phải kiểm định đảm bảo biên.
   - Báo kỳ vọng tham chiếu e_j = 1 − r/(n+1) của từng lượt (bằng 0 khi h = +∞). Báo thêm trung bình của e_j qua 5 lượt, trọng số là số task test có trial S (E8.2). Output ghi trọng số này ở cột `n_test_tasks` của dòng `expected`.
   - CI dự kiến rộng, vì mỗi fold test chỉ có vài task có trial S. Vì vậy không đọc "PFA ≤ α" từ ước lượng điểm.
4. **Phân tích mô tả** (không kiểm định):
   - **(a) Vị trí báo động đầu tiên a/T** trên trial F có báo động: trung vị, gộp 5 seed, không CI.
   - **(b) Tỷ lệ báo động trên F ở PFA khớp nhau.** Ngưỡng oracle đặt như amendment 2 E10, cho mỗi (phương pháp, seed, lượt j) và mức đích β ∈ {0,05; 0,1}:
     - chọn ngưỡng nhỏ nhất trong các cặp (M_i, U_i) của trial S ở fold j, cộng (+∞, 1), sao cho PFA theo trọng số task trên chính các trial đó ≤ β; trial S lỗi tính là có báo động;
     - đo tỷ lệ báo động trên trial F của fold j, gộp 5 fold, rồi lấy trung bình 5 seed;
     - kèm PFA thực đạt, gộp qua các fold theo trọng số số task có trial S: Σ_j PFA_j·n_j / Σ_j n_j;
     - fold không có trial S bị bỏ, cùng các trial F của fold đó;
     - không CI. Ngưỡng này không triển khai được.
   - **(c) Tỷ lệ báo động trên F theo tam phân vị độ dài:**
     - q1, q2 là phân vị 33⅓ và 66⅔ của T trên mọi trial F (nội suy tuyến tính, như `numpy.percentile` mặc định);
     - ba nhóm: T ≤ q1, q1 < T ≤ q2, T > q2;
     - báo trung bình 5 seed kèm số trial, không CI.
5. **Kiểm định duy nhất:**
   - Kiểm định hoán vị đổi dấu ở mức task cho hiệu tỷ lệ báo động trên F giữa M1-6 và B0, với ngưỡng hiệu chỉnh ở α = 0,1.
   - Với mỗi trial F r, f_r là tỷ lệ seed (trong 5 seed) có báo động. d_r = f_r(M1-6) − f_r(B0).
   - D_t = Σ d_r trên các trial F của task t. Thống kê là Σ_t D_t.
   - Đổi dấu 100.000 lần (`metrics.sign_matrix`, `numpy.random.default_rng(0)`; cột là mọi task có ≥ 1 trial F, sắp theo tên).
   - p hai phía = (1 + số lần |thống kê hoán vị| ≥ |thống kê quan sát|) / 100.001, so sau khi làm tròn 9 chữ số.
   - "Khác biệt có ý nghĩa" khi p < 0,05. Không hiệu chỉnh bội, vì chỉ có một phép.
   - Kích thước hiệu ứng Δ = trung bình d_r, kèm CI 95% bootstrap theo cụm task (10.000 lần, seed 0).
   - M1-DS và mức α = 0,05 chỉ mô tả.
6. **Độ mạnh, nói trước:**
   - **Ước lượng trước** (design §5.4): từ Δ của RQ2 = 0,030 [−0,003; 0,062] trên 271 task, SE ≈ 0,0166. Với khoảng 70 task có trial F, SE ≈ 0,0166 × √(271/70) ≈ 0,033, nên hiệu nhỏ nhất phát hiện được (độ mạnh 80%, hai phía, mức 0,05) vào khoảng 0,09.
   - Trong khi đó Δ của RQ2 là 0,030, nên kết quả không có ý nghĩa là kết cục dễ xảy ra nhất.
   - **Tính lại sau đợt 2 — khác design §5.4.** Design ghi tính lại "bằng cùng công thức", tức MDE_design = 0,0166 × √(271/n_F) × 2,802, với n_F là số task có trial F thực có. Amendment dùng **MDE = 2,802 × độ lệch chuẩn (`ddof` = 1) của phân phối bootstrap của Δ**, trên cùng 10.000 lần rút với CI. Lý do: công thức của design mượn SE của CodeTraceBench, còn độ lệch chuẩn bootstrap đo trực tiếp độ biến thiên trên TB2.
   - **⟨MDE⟩ trong câu đọc ghi sẵn** là MDE theo độ lệch chuẩn bootstrap. MDE_design (với n_F thực có) và ước lượng trước 0,09 được báo cạnh.
   - Hằng số 2,802 ≈ z₀,₉₇₅ + z₀,₈₀ = 1,960 + 0,842. MDE dùng độ lệch chuẩn quan sát được và giả định phân phối mẫu của Δ xấp xỉ chuẩn. MDE chỉ mô tả độ nhạy của phép kiểm; nó không phải độ mạnh tính cho hiệu quan sát được.
7. **Câu đọc ghi sẵn:**
   - **p ≥ 0,05** (nguyên văn design §5.4): "Trên TB2, dữ liệu không phân biệt được tỷ lệ báo động trên run thất bại giữa M1 và B0; với cỡ mẫu này, chỉ hiệu khoảng ⟨MDE⟩ trở lên mới có khả năng được phát hiện."
   - **p < 0,05** (thêm so với design): "Trên TB2, tỷ lệ báo động trên run thất bại của M1-6 và B0 khác nhau có ý nghĩa thống kê (Δ = ⟨Δ⟩ [⟨CI⟩]; p = ⟨p⟩)."
     - Câu này luôn đi kèm PFA thực đạt của hai phương pháp và hai phân tích (b), (c).
     - Không viết "M1 phát hiện tốt hơn", vì TB2 không có τ.
   - **Cả hai trường hợp:** tỷ lệ báo động bị nhiễu bởi chênh lệch PFA thực đạt và bởi độ dài run (X1, X3), nên (b) và (c) được đọc kèm.

## G6 — Độ trễ tính toán của hook (phần đã đăng ký của RQ4)

1. **Lệnh hook** (theo spike, `spike.md` "Kết luận" điểm 2–4 và "Điểm dừng 1"):
   - dạng exec (`command` + `args`), lệnh `python -I -S <script hook>`;
   - model compact (tuple theo cây, nạp bằng `marshal`, chấm bằng `gbdt.margin_c`);
   - **`prelint`:** ở mỗi lần gọi `PostToolBatch`, mọi chuỗi mà `textops.lint_counts` sẽ lint cho các step của lô được gộp vào **một** tiến trình ruff (lô một call: một tiến trình cho step đó). 49 feature phải trùng đường gốc; test đối chiếu thuộc Task 8. ruff lỗi thì quay về đường gốc;
   - ruff khác `0.15.12` hoặc không có thì xử lý như thiếu ruff: 5 feature lint để trống (design §4.4);
   - stdin đọc dạng byte rồi giải mã UTF-8.
2. **Ngân sách không đổi:** p95 ≤ 200 ms mỗi tool call (Phần B §7). Đạt hay không đạt đều báo cáo.
3. **Điểm dừng 1, đã xảy ra:**
   - Spike: p95 của edit với dạng exec và model compact là 204,9 ms, vượt 200 ms (G0.3).
   - Ngày 2026-10-26, user chọn "Tối ưu, giữ feature" (ghi vào #27 khi chốt):
     - giữ hook đồng bộ và đủ 49 feature;
     - tối ưu bằng `-S` và gộp ruff thành một lần gọi;
     - nếu vẫn vượt thì RQ4 báo "không đạt"; ngân sách không được nới.
   - p95 của cấu hình chọn trong spike là edit 191,0 ms, shell 158,6 ms, view 142,2 ms. Đây là bằng chứng kiến trúc, không phải kết quả RQ4. Với n = 100, nhiễu của p95 khoảng ±15 ms.
4. **Phát lại:**
   - Phát lại mọi lần gọi hook dựng từ session của mọi trial có session chính đọc được, theo bảng của run tải đợt 1 (`has_session` và `parse_error` rỗng; G1.6). Tập này không phụ thuộc kết cục. Thứ tự trong một trial:
     - các file session chính theo G1.3, nối theo G2.9 (bỏ `tool_use_id` trùng); mỗi đoạn có một `UserPromptSubmit`, rồi mỗi lô của luồng chính một `PostToolBatch`;
     - lô chỉ giữ call mà hook thấy: có kết quả và không khớp `INTERRUPTED` (`tb2.seen`); lô không còn call nào thì bỏ. Call bị chặn vẫn nằm trong lô, như ở hook thật (spike);
     - sau cùng, mỗi lô trong file subagent một `PostToolBatch` có `agent_id` (hook thoát sớm), theo cùng quy tắc giữ call. File subagent không đọc được bị bỏ.
   - Mỗi lần gọi chạy một tiến trình, tuần tự; state nằm trong thư mục tạm riêng của từng chế độ.
   - Lệnh là đúng lệnh trong `hooks.json` của plugin đã xuất, thay `${CLAUDE_PLUGIN_ROOT}`. α = 0,1.
   - Model là M1-6 seed 0, với ngưỡng đóng gói của M1-6 (G4.5). Nếu ở B10 user chọn M1-DS, đo lại bằng cùng thủ tục với M1-DS seed 0 thành run mới, và báo cả hai run.
   - Bấm giờ từ bên ngoài, từ lúc khởi chạy tới lúc tiến trình thoát. Phép phát lại không đặt timeout.
   - **Hook tự ghi thời gian từng phần** vào log:
     - `t_import_ms`: khởi động và import;
     - `t_load_ms`: đọc meta và state;
     - `t_lint_ms`: đổi payload thành step (`batch_steps`), kiểm ruff và `prelint`;
     - `t_model_ms`: chỉ `marshal.loads` của model;
     - `t_feat_ms`, `t_score_ms`: feature và chấm điểm, cộng dồn qua các step của lô;
     - `t_state_ms`: ghi state;
     - `t_total_ms`: từ đầu script tới lúc ghi log.
   - **Tự kiểm:** chuỗi W trong log của hook (luồng chính) phải trùng `trial_stats` offline của M1-6 seed 0: cùng độ dài, sai lệch ≤ 1e-6. Lệch là lỗi code. Báo số lần thoát mã khác 0 và số lỗi hook.
5. **Đơn vị:**
   - **Mỗi tool call:** mỗi tool call trong một lần gọi `PostToolBatch` nhận thời gian của lô chứa nó, gồm cả call của subagent. Cách tính này bảo thủ.
   - **Mỗi lần gọi hook:** mọi lần gọi, gồm `UserPromptSubmit`.
   - Báo p50, p95, p99, gộp và theo loại tool. Loại tool của một lô là tập tên tool trong lô.
   - **Phân vị** tính bằng nội suy tuyến tính, tức mặc định của pandas `Series.quantile`.
   - **Kết luận đạt/không đạt:** đạt khi p95 gộp theo tool call ≤ 200 ms ở mọi chế độ đã đo trên mọi lần gọi. Số chính là p95 lớn nhất qua các chế độ đó.
   - p95 theo loại tool cũng so với 200 ms, nhưng chỉ mô tả.
6. **Chế độ.** Ước tính E = N × 0,191 s × 3, trong đó:
   - N = Σ_trial (`n_runs` + `n_batches` + `n_sub_batches`), đếm ở đợt 1, lấy tổng **chỉ trên các trial có `has_session` và `parse_error` rỗng**, đúng tập phát lại ở mục 4 (N5). `n_batches` và `n_sub_batches` chỉ đếm lô có ít nhất một call mà hook thấy, nên N bằng đúng số lần gọi được phát lại;
   - 0,191 s là p95 lớn nhất của cấu hình chọn trong spike.

   Chọn chế độ đo:
   - E ≤ 6 giờ: đo observe, warn và strict trên mọi lần gọi.
   - E > 6 giờ: đo observe (mặc định) trên mọi lần gọi; warn và strict trên trial đầu tiên theo tên của mỗi task. Báo user trước B7 (điểm dừng 4).
7. **B0:** đo cùng cách (biến `QCD_BASELINE_B0=1`, chế độ observe), trên cùng tập lần gọi với observe. B0 không tính vào E. Số của B0 chỉ để tham chiếu, không dùng cho kết luận đạt/không đạt.
8. **Điều kiện máy:** ghi như E2: CPU, hệ điều hành, phiên bản Python và ruff, % CPU lúc đầu và lúc cuối, ghi chú. Không chạy việc nặng khác trong lúc đo.

## G7 — Phiên thật (chỉ mô tả)

- Ở B9, plugin chạy chế độ observe trong công việc hằng ngày của user.
- Hook tự ghi thời gian bên trong theo từng phần (các trường ở G6.4) và thời điểm của mỗi lần gọi.
- Log `--debug` không có thời lượng hook (spike, U12). Vì vậy chi phí khởi động tiến trình và phần Claude Code tự làm khi gọi hook không đo được ở phiên thật; ghi là giới hạn. Chi phí khởi động lấy từ phép phát lại (G6).
- Báo p50, p95, p99 của từng trường thời gian theo sự kiện, đặt cạnh số phát lại, để xem phép phát lại có đại diện cho chạy thật không.
- Không có nhãn, nên không đo PFA. Không có ngưỡng hay quy tắc nào được chỉnh theo phiên thật.
- Log chỉ gồm feature, điểm, W_k, thời gian, token của prompt và sha256 của model (design §4.4).

## G8 — Code được ghim

- **Commit đóng băng** là commit của Task 10 (B6f), sau code review, ghi vào `decisions.md`. Commit này phải có trước `started_at` của run tải đợt 2 (DoD 4).
  - **Đã ghi (2026-10-27):** commit đóng băng là `36cf0f4`, ghi ở `decisions.md` #29. Plan và amendment này gọi quyết định đó là "#28"; số đổi vì #28 đã dùng cho state của plugin.
- Mọi run của RQ4 (`results/p5-rq4/…`, `results/rq4-latency/…`) ghi `code_dirty: false`. Phép kiểm phủ cả `qcd/` lẫn `plugin/`.
- **Trước khi bắt đầu tải đợt 2** (cả trước lẫn sau commit đóng băng; N2):
  - quy tắc G1–G7 chỉ được đổi qua hai đường: G2.10, trong phạm vi của nó, hoặc G2.11 (điểm dừng 2). Mỗi lần đổi là một mục "Làm rõ trước RQ4" ở cuối file này, trong commit riêng, ghi ngày, lý do, căn cứ (số đếm nào) và những gì đã thấy;
  - mọi sửa code khác chỉ được là sửa lỗi code, tức đưa code về đúng câu chữ của amendment này, trích mục;
  - trước commit đóng băng, code chỉ cài đặt amendment này nên không cần mục riêng. Sau commit đóng băng, mỗi sửa lỗi code cũng ghi thành một mục "Làm rõ trước RQ4", để `freeze_diff_stat` có mục tương ứng.
- **Từ khi bắt đầu tải đợt 2** (C1 của review vòng 1):
  - Sau đợt 2, nhãn S/F cùng độ dài T của đợt 1 đủ để tính tay PFA và tỷ lệ báo động của B0. Vì vậy từ mốc này chỉ còn sửa "lỗi code" theo định nghĩa của G9, trích đúng mục.
  - Mọi thay đổi quy tắc G1–G7 sau mốc này phải viết thành amendment 6, ghi rõ "đã thấy kết cục đợt 2", và bài báo cả kết quả theo quy tắc cũ lẫn quy tắc mới.
- `freeze_diff_stat` trong `params.json` của run tải đợt 2 phải rỗng, hoặc mỗi dòng của nó ứng với một mục "Làm rõ trước RQ4" (G1.4).

## G9 — Sau run RQ4

- **"Lỗi code"** chỉ gồm chỗ code lệch câu chữ của amendment này, trích đúng mục. Sửa lỗi code thì chạy lại thành run mới; bài ghi cả hai run và chỗ sửa (như amendment 2 E9.1).
- Mọi thay đổi khác phải viết thành amendment 6, ghi rõ "đã thấy kết quả RQ4", hỏi user, và báo cạnh kết quả theo đăng ký. Thay đổi khác gồm: định nghĩa, phạm vi, phân tích mới, ngưỡng, model.
- M1-6 và M1-DS không được sửa sau khi thấy kết quả RQ4.
- Ở B10, user chọn bản phát hành theo điều khoản (U1). Kết quả của cả hai bản đều được báo, bất kể bản nào được chọn.

## Ảnh hưởng

- Không đổi số liệu nào đã có ở P0–P4, amendment 3 và 4.
- Phần B §7 (RQ4) được mở rộng như mục "Phạm vi" ở đầu file.
- Plan P5 cài đặt G1–G9:
  - G1: `qcd/tb2.py`;
  - G2: `qcd/claude_code.py`;
  - G3: `qcd/p5.py train`;
  - G4–G5: `qcd/p5.py rq4`;
  - G6: `qcd/p5.py latency`;
  - G7: `qcd/p5.py real`;
  - G8: Task 10.

  Ghi chú "Đã áp dụng" ở Task 4 của plan liệt kê các chỗ sửa theo amendment này.
- **Chỗ khác design §5:**

| Mục | Design §5 | Amendment 5 | Lý do |
|---|---|---|---|
| G1.3 | "session chính" (một file) | mọi file chính, sắp theo timestamp; mỗi file bắt đầu đoạn mới | User chọn (Q2); giống state theo session của plugin |
| G1.4 | `agent/claude-code.txt` ở đợt 1 | ở đợt 2, và trong `OUTCOME_NAMES` | File có sự kiện result cuối, tương quan với kết cục (I2) |
| G1.5 | F nếu exception là `AgentTimeoutError` (không ghi cách đọc loại exception) | loại exception lấy từ `exception_info.exception_type` của `result.json`; thiếu thì lấy dòng kiểu cuối của `exception.txt` | Mã nguồn Harbor: `exception.txt` là traceback đầy đủ. Ý định của design giữ nguyên |
| G1.6 | loại trial có "0 tool call ở luồng chính" | loại trial có 0 step sau quy tắc bỏ | Trial mà mọi call bị bỏ cũng không có thống kê |
| G1.6 | "giới hạn của U11" chưa chốt | không giới hạn kích thước; loại khi đọc lỗi; file subagent hỏng không loại trial | Giải U11; I3 |
| G2.3 | (không ghi) | bản ghi khớp `REJECTED` không phải prompt, áp cho cả content dạng list | Spike: bản ghi `[Request interrupted…]` dạng list không có `UserPromptSubmit` |
| G2.3 | (không ghi) | bản ghi có `isCompactSummary` không phải prompt | Giả định: compaction không đi qua `UserPromptSubmit`; ghi trước khi thấy session TB2 |
| G2.4 | (không ghi) | `\r\n` → `\n` | Theo test của plan (Task 6); output Bash trên Windows |
| G2.5 | bỏ call bị từ chối và bị hủy, chỉ ở đường JSONL | bỏ call bị ngắt ở cả hai đường; giữ call bị chặn làm step lỗi ở cả hai đường; thêm mẫu `Permission for this tool use was denied` | Spike: hook thấy call bị chặn, không thấy call bị ngắt; user chọn giữ (I1) |
| G2.6 | edit/view lỗi thêm `ERROR: ` | chỉ edit/view bị chặn thêm `ERROR: `; shell và other bị chặn thành kind `rejected`; cờ lỗi chỉ từ văn bản; phản ứng ghi trước với `n_shell_err_noexit` > 0 | Lô không có cờ lỗi; chỉ văn bản của call bị chặn nhận ra được; `rejected` là dạng của dữ liệu train cho lệnh không chạy (N1, N3) |
| G2.9 | (không nêu) | nối nhiều file chính, giữ lần xuất hiện đầu tiên của mỗi `tool_use_id` | File resume có thể chép lại lịch sử (N4) |
| G3.1 | ghi số theo scaffold | ghi quy tắc; số theo scaffold ở data card | Danh sách task chỉ có sau đợt 1 |
| G3.3 | "chốt trong amendment 5" (U10) | CV 5 fold, `tune_block` với `objective_any` | Giải U10 |
| G5.2 | (không nêu) | không dùng Clopper–Pearson | Mọi CI theo cụm task, như design "Cách báo" |
| G5.3 | kỳ vọng tham chiếu theo lượt | thêm trung bình có trọng số qua 5 lượt | Như amendment 2 E8.2, mà design viện dẫn |
| G5.6 | MDE tính lại "bằng cùng công thức" (SE_RQ2 · √(271/n_F) · 2,802) | MDE = 2,802 × độ lệch chuẩn bootstrap quan sát; bản theo công thức design báo cạnh | Đo trực tiếp độ biến thiên trên TB2 (I5) |
| G5.7 | chỉ có câu đọc khi không có ý nghĩa | thêm câu đọc khi p < 0,05 | Tránh diễn giải là "phát hiện tốt hơn" khi không có τ |
| G6.4 | (không nêu) | phát lại chỉ gồm call mà hook thấy; đo lại với M1-DS nếu user chọn bản này ở B10 | Đúng tập lần gọi thật (M5); số độ trễ tính toán phải ứng với model được phát hành |
| G8 | (không nêu) | trước đợt 2, quy tắc chỉ đổi qua G2.10 hoặc G2.11; từ khi tải đợt 2 chỉ còn sửa lỗi code; đổi quy tắc cần amendment 6 | Sau đợt 2 đã tính tay được metric của B0 (C1, N2) |

## Làm rõ trước RQ4

(Chưa có.)

## Câu hỏi mở cho user

Không còn câu hỏi mở. Các câu hỏi của bản nháp đầu đã được giải:
- **Q1** (định dạng `exception.txt`): G1.5, theo mã nguồn Harbor (G0.5).
- **Q2** (nhiều file session chính): user chọn "nối theo thời gian, reset W" (G1.3, G2.9).
- **Q3** (bản ghi compaction): quy tắc ghi trước ở G2.3 (`isCompactSummary`), cùng số đếm `n_compact`.

## Review 3 vòng (Task 3, bước 2)

Claude tự review ngày 2026-10-26, rồi review lại ngày 2026-10-27 sau review độc lập vòng 1. Các phép đối chiếu chạy trên bản plan trong cây làm việc (chưa commit), sau khi sửa plan theo review vòng 1.

### Vòng 1 — đúng/sai, có bằng chứng

1. **Số liệu khớp nguồn:**
   - 445 trial (89 × 5), revision, JOB, 75 bài nộp, GLM-4.7, 0,94 GB: design §5.1. 48 `exception.txt`, 1 thiếu `reward.txt`: design §5.0. 17/26/17/14/15 và `pytorch-model-recovery`: design §5.4.
   - S 981, F⁺ 604; 1.214, 1.012; M1-DS S 131, F⁺ 111: design §5.3. 1.214 và 1.012 cũng khớp Phần B (dòng "Dữ liệu"). Tỷ lệ mất: 1 − 981/1.214 = 0,192; 1 − 604/1.012 = 0,403, khớp "19%" và "40%".
   - Δ của RQ2 = 0,030 [−0,003; 0,062], 271 task có run F⁺: `docs/2026-10-22-p4-results/report.md` §2 (Bảng 1, Bảng 2).
   - SE ≈ 0,065/3,92 = 0,0166; 0,0166 × √(271/70) = 0,0327 ≈ 0,033; × 2,802 = 0,092 ≈ 0,09: khớp design §5.4 và `review-doc-lap.md`.
   - 2,802: z₀,₉₇₅ = 1,9600, z₀,₈₀ = 0,8416, tổng 2,8016.
   - Số spike: 204,9 / 167,3 / 163,1; 265,5 / 224,5 / 227,9; 48,6 ms (`spike.md` "Bench độ trễ"); 191,0 / 158,6 / 142,2 và `parity f1 == f2: True` ("Phương án tối ưu"); 1,4 ms, 46–48 ms và nguồn của số 1,4 ms ("Kết luận" điểm 4, bản `b4fefd9`); ±15 ms, 2.1.283, 14 call, 12/12 (các mục tương ứng). 0,191 s = max(191,0; 158,6; 142,2).
   - h hữu hạn khi n ≥ 9 (α = 0,1) và n ≥ 19 (α = 0,05): kiểm tay r = ⌈(n+1)(1−α)⌉ ở n = 8, 9, 18, 19 (r = 9, 9, 19, 19).
   - SHA và ngày commit của Harbor (G0.5) do controller đọc qua GitHub REST API và raw.githubusercontent.com, ghi ở `task-3-review-1.md` (M8); phiên viết amendment không tự kiểm lại.
   - Danh sách "đã thấy" của design §5.0 chép đủ 4 dòng, nguyên văn. Câu đọc ghi sẵn khi p ≥ 0,05 khớp nguyên văn design §5.4.
2. **Chép nguyên văn từ plan** (script so từng dòng, sau khi bỏ 3 khoảng trắng thụt lề của danh sách markdown; chạy lại sau review vòng 1):
   - dòng `JOB` (1 dòng) và `PATTERNS`…`OUTCOME_NAMES` (5 dòng liền nhau), tổng 6 dòng: trùng. Trong plan có dòng `ROOT` nằm giữa `JOB` và `PATTERNS`; amendment không chép dòng này;
   - khối regex `REJECTED`, `INTERRUPTED`, `BLOCKED` cùng chú thích (7 dòng): trùng;
   - khối `AGENT_FAIL`, `EXC_LINE`, `exception_type`, `classify` và `outcomes` (Task 9, bước 2, 43 dòng liền nhau): trùng.
3. **Code của plan chạy được** (code và test của Task 5–9 dựng ra thư mục tạm từ các khối của plan, không đụng repo):
   - mọi khối `python` của plan parse được (21 khối);
   - test của plan (chạy lại sau review vòng 2): `test_claude_code` 14, `test_tb2` 7, `test_p5` 3, test `gbdt` của Task 7 1, `test_plugin` 12; tất cả pass;
   - test phân loại của Task 9 chạy trên code `classify` của plan: pass;
   - **parity trên fixture của spike** (chạy lại sau review vòng 2): hai đường cho 12 đoạn, cùng số step ở mọi đoạn (tổng 14), và cùng 49 feature ở mọi đoạn. Cả hai đường đều giữ hai call bị chặn làm step lỗi: Edit có kind `edit` và obs `ERROR: <tool_use_error>String to replace…`; Bash `git init` bị từ chối quyền có kind `rejected` và exit code `None`;
   - log của hook có các trường thời gian mới (`t_load_ms`, `t_lint_ms`, `t_model_ms`).
4. **Tên trong `qcd/p3.py` (giải U10):**
   - có `configs`, `select`, `calibrate`, `tune_block` (tham số `obj`), `encode`, `load`;
   - **không có `p3.tune_objective`.** Hàm này nằm ở `qcd/detect.py` (p3 chỉ import). Hàm mục tiêu của p3 là `p3.objective`, có kiểm D13. Vì vậy G3 ghi `detect.tune_objective`, gọi qua `p5.objective_any` của plan (Task 7);
   - `one_run_per_task` và `tie_u` ở `qcd/detect.py`; `fold` ở `qcd/labels.py`; `boot_counts`, `sign_matrix`, `perm_test`, `expected_pfa`, `oracle_threshold` ở `qcd/metrics.py`; `lint_counts`, `ruff_findings` ở `qcd/textops.py`.
   - Tiền tố `DeepSeek/` của M1-DS: đã kiểm trên cột `model` của `runs.parquet` (6 giá trị; chỉ `DeepSeek/DeepSeek-V3.2` và `DeepSeek/DeepSeekChat` có tiền tố này).
5. **Logic và overclaim, đã sửa:**
   - "sau quy tắc bỏ, không còn lỗi edit/view": quá lời so với bằng chứng (một phiên, một lỗi). Nay không cần nữa vì call bị chặn được giữ (I1); giả định còn lại kiểm bằng `errors_kept` và `n_shell_err_noexit` (I6).
   - "prompt trùng nguyên văn 12/12" trong spike là so với prompt đã gửi, chưa so với JSONL; câu đã đổi.
   - `prelint` gộp theo lô, không theo step, theo code của plan (Task 8).
   - Q2 bản đầu suy "hai lần gọi trong một trial" từ tên `command-0`, `command-1`; đã bỏ (theo `review-doc-lap.md`, `command-1` là lệnh chạy Claude Code).
   - G1.5: câu "quy tắc cũ sẽ loại mọi trial hết giờ" nay có điều kiện về định dạng (M8).
   - G1.7: "đếm ở mọi lý do" sai với `classify` (một lý do mỗi trial); đã sửa (M10).
   - G2.3: compaction không có `UserPromptSubmit` là giả định, đã ghi rõ (M11).
   - G4.6: "chỉ phụ thuộc số task" sai, vì trial S lỗi cũng làm h = +∞; đã sửa (M9).
   - G6.4: bản trước gọi việc phát lại call bị ngắt là "bảo thủ"; sai, vì hook thật không bao giờ được gọi cho chúng. Nay phát lại lọc bỏ chúng (M5).
   - G2.5 (B) bản 2 ghi "từ chối quyền không có dạng tương ứng trong dữ liệu train". Câu này sai: kind `rejected` có trong dữ liệu train (`qcd/adapters.py`). Đã sửa cùng N1.
   - G2.6 bản 2 cho shell bị chặn exit code `None` mà giữ kind `shell`, nên p_err = 0 (N1). Đã đổi sang kind `rejected`.
6. **Nguồn số:** amendment không có số RQ4 nào. Mọi số là số của thiết kế, của P4 hoặc của spike, và số spike được ghi là bằng chứng kiến trúc.

### Vòng 2 — thẩm định thiết kế

1. **Không quy tắc nào cần đọc kết cục để quyết:**
   - G1–G3 và G6 chỉ dùng cấu trúc của đợt 1 hoặc dữ liệu CodeTraceBench. Tập trial của phép đo độ trễ tính toán không phụ thuộc kết cục.
   - G4–G5: thủ tục cố định; ngưỡng dùng trial S theo cách đã ghi.
   - Điểm dừng 3 có phản ứng ghi sẵn.
   - Cách đọc loại exception (G1.5) chốt trước khi tải kết cục, dựa trên mã nguồn công cụ chứ không dựa trên dữ liệu TB2.
   - Hai quyết định I1 và Q2 của user đưa ra trước khi thấy nội dung TB2.
2. **Mục "chốt sau":**
   - U10 giải ở G3; U11 giải ở G1.6; Q1 ở G1.5; Q2 ở G1.3; Q3 ở G2.3.
   - Còn lại đường làm rõ G2.10. Phạm vi đã thu hẹp (I2): chỉ loại bản ghi làm vỡ parity hay cách chia đoạn, cộng trường hợp ghi trước `n_shell_err_noexit` > 0; căn cứ là số đếm loại bản ghi; đóng ở commit đóng băng. Nó vẫn là một bậc tự do; mỗi lần dùng phải ghi thành "Làm rõ trước RQ4".
   - `timeout` của `hooks.json` là tham số của plugin, không vào phép đo (phát lại không đặt timeout).
3. **Đối chiếu #26:**
   - điểm 2 (ngưỡng hiệu chỉnh trên TB2): G4;
   - điểm 3 (RQ4 gồm độ trễ tính toán và PFA, qua amendment 5): G4–G6;
   - điểm 5 (train lại, bỏ 89 task của TB2): G3.1;
   - điểm 6 (hook đồng bộ; vượt ngân sách thì hỏi): G6.3 ghi lựa chọn của user ở điểm dừng 1;
   - điểm 7 (phiên thật chỉ mô tả): G7;
   - điểm 8 (M1-6 và M1-DS đánh giá y hệt; user chọn bản phát hành): G3, G4.5, G9.

   Cũng khớp #9 (run giữa hai prompt, CUSUM reset; G2.9) và #7 (không gọi API nào).
4. **Phương pháp luận:**
   - Không có leakage theo tên task giữa train và TB2 (G3.1). Tên gần nhau (ví dụ `install-windows-xp` và `install-windows-3.11`) là giới hạn đã ghi ở design §9.
   - Tập hiệu chỉnh không chứa fold test; `p3.calibrate` báo lỗi nếu có.
   - Sau đợt 2 không còn đổi được quy tắc mà không có amendment 6 (G8, C1), vì từ đó đã tính tay được metric của B0.
   - `agent/claude-code.txt` có sự kiện result cuối nên được dời sang đợt 2 (I2).
   - B0 không có tham số để tune; dùng cùng tập hiệu chỉnh.
   - 5 seed; một kiểm định; độ mạnh nói trước.
5. **Phương án đơn giản hơn:** chỉ đo độ trễ tính toán, như RQ4 bản chốt. User đã chọn thêm PFA (#26 điểm 3); amendment giữ lựa chọn đó.

### Vòng 3 — phản biện

1. **Câu hỏi khó nhất:** "Với khoảng 70 task có trial F và MDE khoảng 0,09, kiểm định gần như chắc chắn không có ý nghĩa, còn CI của PFA rộng tới mức không đọc được PFA ≤ α. Vậy phần PFA của RQ4 chứng minh được gì?"
   - Trả lời: RQ4 là câu hỏi khả thi. Phần PFA chỉ trả lời được hai điều:
     - thủ tục hiệu chỉnh chạy được trên một harness mới;
     - PFA có vượt α ngoài nhiễu lấy mẫu hay không (cờ E8).
   - Kết cục "không phân biệt được với B0" đã có câu đọc ghi sẵn. Bài không được viết nhiều hơn thế.
   - PFA không chuyển sang phiên thật (design §9).
2. **Câu khó thứ hai:** "Văn bản `<tool_use_error>` và văn bản từ chối quyền không có trong dữ liệu train. Điểm của M1 trên các step này có đáng tin không?"
   - Ánh xạ đưa các step này về hai dạng mà M1 đã học: edit/view khớp `EDITOR_ERR`; shell và other thành kind `rejected`, dạng mà dữ liệu train dùng cho lệnh không chạy (G2.6). Feature của chúng vì vậy có p_err = 1, như step lỗi trong dữ liệu train.
   - Phân bố của các step này trên Claude Code vẫn có thể khác dữ liệu train: lý do bị chặn khác, tần suất khác. Đây là giới hạn (G2.5).
   - Phương án bỏ các call này (A) có giới hạn ngược lại: mất một tín hiệu đã train. User chọn (B).
   - B0 thấy cùng chuỗi step, nên so sánh M1 với B0 vẫn trên cùng chuỗi.
   - Trên TB2 (phiên headless) số call bị từ chối quyền dự kiến nhỏ; data card đếm `n_permission`.
3. **Giả định chưa kiểm, edge case:**
   - **phiên bản Harbor** chính xác của bài nộp chưa xác minh; hai mốc đã đọc cho cùng hành vi (G1.5);
   - **đường dự phòng `EXC_LINE`** lấy dòng cuối ở cột 0 có dạng `<tên>:`, `<tên>(` hoặc chỉ `<tên>`. Nếu thông điệp exception nhiều dòng và có một dòng như vậy ở cột 0 (ví dụ một từ đứng riêng), loại đọc được sẽ sai. Khi đó trial thường rơi vào `infra_exception` (bị loại), không bị tính nhầm là F;
   - tên trường `isCompactSummary` theo định dạng transcript của Claude Code, chưa kiểm trên TB2. Nếu bản Claude Code trong TB2 dùng tên khác, `n_compact` bằng 0, nhưng số trial có `n_runs` > 1 vẫn lộ ra ở data card, và G2.10 áp dụng (làm vỡ cách chia đoạn);
   - thứ tự file chính theo `timestamp` giả định timestamp là chuỗi ISO cùng định dạng; file không có timestamp xếp sau;
   - văn bản lỗi và từ chối của bản Claude Code trong TB2 (tháng 2/2026) có thể khác 2.1.283 (U6). Data card đếm phiên bản, `errors_kept` và `n_shell_err_noexit`;
   - Bash hết giờ hoặc chạy nền không có dòng `Exit code`, nên nhận exit code 0; `n_shell_err_noexit` và `shell_noexit_heads` đếm các trường hợp này, và phản ứng đã ghi trước (G2.6);
   - quy tắc bỏ `tool_use_id` trùng (G2.9) giả định id là duy nhất trong một phiên thật; `n_dup_tool_use` cho thấy quy tắc có được dùng tới không;
   - M1-DS có ít dữ liệu (S 131, F⁺ 111, không có SWE-agent), nên một số fold validation có thể thiếu run S của một scaffold. Khi đó ngưỡng trong mẫu của scaffold đó là +∞ (`detect.tune_objective`), và mục tiêu tune nhiễu;
   - mẫu `fnmatch` có `*` khớp cả `/`, nên mẫu đợt 1 có thể kéo thêm file trùng tên ở cấp sâu hơn. Phép kiểm sau tải (`OUTCOME_NAMES`, giờ có cả `claude-code.txt`) và test của Task 5 là hàng rào.
4. **Mâu thuẫn với phần khác:**
   - Phần B §3 hiệu chỉnh theo scaffold; ở đây chỉ có một harness (G4.3).
   - Phần B §5 báo PFA theo run kèm Clopper–Pearson; ở đây không dùng (G5.2).
   - Design §9 ghi giới hạn "ánh xạ lỗi `ERROR:`" cho mọi lỗi edit/view. Giới hạn nay hẹp hơn: ánh xạ chỉ áp cho call bị chặn (G2.5, G2.6); báo cáo P5 cần sửa theo.
   - Design §5.1 đặt `agent/claude-code.txt` ở đợt 1; nay ở đợt 2 (G1.4).
   - Amendment 4 cũng đánh số mục bằng G (đã ghi ở đầu file).
   - Glossary chưa có "trial", "lô", "hook", "MDE". Cần thêm trước khi đưa RQ4 vào bản thảo.
5. **Nghe xuôi tai nhưng chưa có bằng chứng:**
   - "phát lại đại diện cho chạy thật": G7 chỉ kiểm được phần thời gian bên trong hook;
   - ước tính 6 giờ dùng p95 của bench trên state tổng hợp, không phải trên session TB2;
   - "từ chối quyền hiếm trên TB2": chưa đếm; data card đếm.
6. **Garden-of-forking-paths còn lại:**
   1. Cách đọc loại exception (G1.5) đã cố định trước khi tải kết cục. Rủi ro còn lại là phiên bản Harbor của bài nộp khác hai mốc đã đọc. Data card ghi loại exception của mọi trial (cột `exception`), nên sai lệch nhìn thấy được; nhưng sửa sau đợt 2 là amendment 6, ghi rõ "đã thấy kết cục đợt 2", và báo cả hai phiên bản (G8).
   2. Đường làm rõ G2.10: chỉ trước đóng băng, chỉ cho loại bản ghi làm vỡ parity hay cách chia đoạn và cho việc mở rộng `EXIT` theo phản ứng đã ghi trước (G2.6), căn cứ là số đếm, và phải ghi lại.
   3. Trước đợt 2, quy tắc chỉ đổi qua G2.10 hoặc G2.11; mọi sửa khác chỉ là sửa lỗi code (G8, N2). Từ khi bắt đầu tải đợt 2 chỉ còn sửa lỗi code (G8, C1); `freeze_diff_stat` cho thấy mọi sửa code sau đóng băng.
   4. Chọn bản phát hành ở B10 sau khi đã thấy kết quả RQ4: chọn theo điều khoản; kết quả của cả hai bản đều được báo; độ trễ tính toán đo lại nếu chọn M1-DS.
   5. MDE tính từ độ lệch chuẩn quan sát được (khác công thức design): chỉ mô tả; bản theo công thức design và ước lượng trước báo cạnh (G5.6).
   6. Các phân tích mô tả (a)–(c) cố định, không có bước chọn phân tích nào sau khi thấy số.

### Review độc lập vòng 1 (2026-10-27) và chỗ sửa

Reviewer (context sạch) kết luận "Needs fixes first": 1 Critical, 6 Important, 12 Minor. Chỗ sửa:

| Phát hiện | Sửa trong amendment | Sửa trong plan |
|---|---|---|
| C1. Sau đợt 2 vẫn cho đổi quy tắc qua "Làm rõ trước RQ4" | G8; vòng 3 mục 6.3 | Task 3 (G8, dòng trạng thái), Task 10 (#28), Task 11 |
| I1. Bỏ call bị chặn làm mất tín hiệu đã train | Quyết định của user; G2 (mở đầu), G2.5, G2.6; bảng "Chỗ khác design" | Task 5 (ba regex), Task 6 (`to_step`, test), ghi chú Task 4 |
| I2. `n_compact`, Q2 và G2.10 quá rộng; `claude-code.txt` ở đợt 1 | G1.3, G1.4, G2.3, G2.10 | Task 5 (`PATTERNS`, `OUTCOME_NAMES`, test, data card) |
| I3. File subagent hỏng loại cả trial; phát lại không lọc trial lỗi | G1.6, G6.4 | Task 5 (`structure`), Task 9 (`_invocations`, `latency`) |
| I4. Thời gian ruff bị tính vào `t_model_ms` | G6.4, G7 | Task 8 (log, `main`), Task 9 (`real`) |
| I5. MDE khác công thức design mà không ghi | G5.6; bảng "Chỗ khác design" | — |
| I6. `n_error_kept` không kiểm được giả định | G2.6 | Task 5 (`errors_kept`, `n_shell_err_noexit`, data card) |
| M1. Số test trong plan cũ | — | Task 5 (10), Task 6 (13), Task 8 (12) |
| M2. Test các cột đếm chỉ có trường hợp 0 | — | Task 5 (`test_structure_counts_without_outcomes`, thêm test thứ tự file) |
| M3. Thiếu số lô cho N | G6.6 | Task 5 (`n_batches`, `n_sub_batches`) |
| M4. Không tính được trung bình có trọng số e_j và PFA oracle gộp | G5.3, G5.4 | Task 9 (`rq4_rows`, test) |
| M5. Phát lại call bị ngắt; "luôn thoát 0" | G6.4 | Task 8 (ghi chú `hooks.json`), Task 9 (`_invocations`) |
| M6. Chưa định nghĩa phân vị | G6.5 | Task 9 (`latency`, chú thích) |
| M7. `--freeze` chỉ là gờ giảm tốc | G1.4, G8 | Task 5 (`download`), Task 11 |
| M8. Nguồn Harbor; `EXC_LINE` dạng `Tên(`; câu tuyệt đối | G0.5, G1.5 | Task 9 (`EXC_LINE`, test) |
| M9. Điểm dừng 3 "chỉ phụ thuộc số task" | G4.2, G4.6 | Task 11 |
| M10. G1.7 "đếm ở mọi lý do" | G1.7 | — |
| M11. Compaction không có `UserPromptSubmit` là giả định | G2.3 | — |
| M12. Lựa chọn ở điểm dừng 1 cần vào #27 | G6.3 (dẫn #27) | Task 3 (#27) |

### Review vòng 2 (2026-10-27, phạm vi hẹp) và chỗ sửa

Reviewer xác nhận mọi phát hiện của vòng 1 đã sửa, trừ các mục dưới đây ("Needs fixes first").

| Phát hiện | Sửa trong amendment | Sửa trong plan |
|---|---|---|
| N1 (Important). Call shell bị chặn có exit code `None` nên p_err = 0 và vẫn trích thao tác sửa | G2 (mở đầu, mục e), G2.5 (B), G2.6 (quyết định của controller, kèm lý do); vòng 3 câu khó thứ hai; bảng "Chỗ khác design" | Task 6 (`to_step`: shell và other bị chặn thành `rejected`; test p_err cho Bash, Edit, tool khác) |
| N2. G8 trước đợt 2 còn cho đổi quy tắc tùy ý | G8; vòng 3 mục 6.3 | Task 3 (G8, dòng trạng thái), Task 10 (#28) |
| N3. Chưa ghi trước phản ứng với `n_shell_err_noexit` > 0 | G2.6, G2.10 | Task 5 (`shell_noexit_heads`, data card) |
| N4. Nối nhiều file chính có thể đếm trùng step | G2.9, G2.10, G6.4 | Task 5 (`join_runs`, `main_runs`, `n_dup_tool_use`, test), Task 6 (`runs_steps`), Task 9 (`_segments`, `_invocations`) |
| N5. N của G6.6 cộng cả trial không phát lại | G6.6 | Task 5 (data card) |
| N6. Số dòng của phép so nguyên văn | Vòng 1, mục 2 | — |
| N7. `batch_steps` nằm ngoài mọi cửa sổ thời gian | G6.4 (`t_lint_ms`) | Task 8 (`main`, mô tả trường log) |
| M8. Ghi sai người kiểm bản Harbor tháng 2/2026 | G0.5; vòng 1, mục 1 | — |

### Review vòng 3 (2026-10-27) và chỗ sửa

Reviewer kết luận "Ready for user approval", kèm hai sửa Minor:

| Phát hiện | Sửa trong amendment | Sửa trong plan |
|---|---|---|
| New-1. `join_runs` giữ run chỉ có prompt bị chép lại, nên thêm một đoạn rỗng, một `UserPromptSubmit` mà hook không thấy, và làm `n_runs` tăng; New-2. Phản ứng ghi trước với `n_shell_err_noexit` > 0 còn mơ hồ | G2.9 (quy tắc, ví dụ, ghi chú về `n_compact` và `versions`); G2.6 (tiền tố P, dạng `P…[Ee]xit (code\|status) N`, chỉ dòng khớp đổi) | Task 5 (`join_runs`; test N4 thêm đúng ví dụ, kỳ vọng [hi, p1(a), p2(b)] và `n_runs` = 3; data card); ghi chú Task 4 |

Sau sửa: `check_blocks.py` 21 khối, 0 lỗi; test dựng từ plan 25/25 và test plugin 12/12 pass; parity trên fixture của spike giữ nguyên (12 đoạn, 14 step, cùng 49 feature).

**Còn lại cho user:** duyệt bản 3 này (Task 3 bước 3).
