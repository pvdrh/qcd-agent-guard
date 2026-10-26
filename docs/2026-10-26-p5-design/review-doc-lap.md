# Review độc lập thiết kế P5 (plugin Claude Code và RQ4)

- **Ngày:** 2026-10-26.
- **Người review:** subagent context sạch, vai devil's advocate. Không sửa `design.md` hay file nào khác; không commit.
- **Đối tượng:** `docs/2026-10-26-p5-design/design.md` (commit `c3c9a5b`).
- **Đã đọc:** `CLAUDE.md`; `decisions.md` (#0–#25); Phần B và amendment 2 (E8); plan tổng thể (mục P5, DoD-4, A12, A15–A19); báo cáo P0 §7; `qcd/features.py`, `qcd/textops.py`, `qcd/adapters.py`, `qcd/gbdt.py`, `qcd/models.py`, `qcd/p3.py`, `qcd/metrics.py`, `qcd/p4_eval.py`, `qcd/labels.py`, `qcd/detect.py`; `results/p0-latency/…`, `results/p4-latency/…`; `manuscript/vi/07-ket-qua.md`.
- **Tài liệu Claude Code:** tải bản `.md` của 4 trang ngày 2026-10-26 (hooks, manifest-reference, host-marketplace, publish). Trích dẫn ghi theo mục của trang, kèm câu trích ngắn.
- **Truy cập dữ liệu TB2 khi review** (để amendment 5 ghi lại nếu cần):
  - API cây file (có kích thước) của thư mục bài nộp `ClaudeCode__GLM-4.7/2026-02-06__13-08-08` ở revision `572b261…`, và danh sách 75 thư mục bài nộp.
  - Mở 4 file không chứa kết cục: `config.json` của job; `agent/install.sh`, `agent/command-0/command.txt`, `agent/command-1/command.txt` của trial `adaptive-rejection-sampler__QNJBynP`.
  - **Không** mở `reward.txt`, `result.json`, `ctrf.json`, `test-stdout.txt`, `exception.txt` hay file session `.jsonl` nào.
- **Số đo nhanh khi review:** đo trên máy user, ngoài `results/`, không phải run chính thức, không được trích vào bài. Chỉ dùng làm bằng chứng cho phát hiện I3.

## Tóm tắt

Thiết kế có khung tốt: spike phủ quyết đặt đầu, amendment 5 trước khi tải dữ liệu, ngưỡng conformal dùng lại code đã kiểm. Các khẳng định về tài liệu Claude Code đều đúng. Các số đo P0, E2 và metadata Hugging Face được nêu trong thiết kế cũng khớp.

Ba vấn đề cần sửa trước khi lập plan thực thi:

1. Quyết định phát hành model (A12, #11, #12) được hoãn tới P5, nhưng thiết kế không nhắc tới.
2. Thứ tự bước cho phép tải kết cục (reward) trước khi code adapter và plugin được viết và chốt.
3. Phép đối chiếu hook với JSONL không bắt được các tool call có trong JSONL mà hook không bao giờ thấy.

**Số phát hiện:** Critical 3, Important 9, Minor 14.

---

## Critical

### C1. Quyết định phát hành model (A12) chưa được xử lý

- **Vị trí:** mục "User đã chọn", điểm 5; mục 3.2; mục 1, DoD 9; mục 6.
- **Vấn đề:**
  - #11 hoãn quyết định phát hành model đã train tới P5, với hai phương án: không phát hành model; hoặc chỉ phát hành model train trên run của model nguồn có điều khoản cho phép, ví dụ chỉ DeepSeek.
  - #12 cập nhật số cho các phương án này: chỉ DeepSeek S 196, F⁺ 198; bỏ Anthropic và OpenAI S 463, F⁺ 661.
  - Thiết kế train M1 trên toàn bộ S ∪ F⁺ (trừ task TB2), tức gồm cả trajectory do model của Anthropic và OpenAI sinh. Sau đó thiết kế công bố model qua repo public và nộp vào directory của chính Anthropic. Thiết kế không nhắc tới A12, #11 hay #12 ở chỗ nào.
- **Bằng chứng:**
  - `decisions.md` #11, mục A12: "Quyết định phát hành model đã train trong plugin hoãn tới P5"; #12, mục Hệ quả.
  - `docs/2026-10-20-p0-probe/report.md` §7: Anthropic Usage Policy cấm "Use outputs to train an AI model … without prior authorization"; OpenAI chỉ cho phép classifier "if these models are not distributed".
  - Plan tổng thể, dòng A12: phương án dự phòng là "Không phát hành model đã train, chỉ phát hành code + hướng dẫn tự train".
- **Hệ quả:**
  - Nếu user chọn "chỉ DeepSeek" hoặc "không phát hành", model đóng gói khác hẳn model mà RQ4 đánh giá, hoặc plugin không có model.
  - Amendment 5 (B2) chốt quần thể train, nên quyết định này phải có **trước** B2.
- **Đề xuất:**
  - Thêm một câu hỏi cho user ở B0 và ghi vào #26 (theo CLAUDE.md §9), gồm ba phương án và trade-off:
    1. train trên mọi run;
    2. chỉ run của model có điều khoản cho phép (nêu số run còn lại sau khi bỏ task TB2);
    3. không phát hành model, chỉ phát hành code và script tự train.
  - Amendment 5 ghi rõ quần thể train theo lựa chọn này.
  - Pre-mortem thêm rủi ro pháp lý.

### C2. Kết cục TB2 được tải trước khi code adapter và plugin được chốt (garden of forking paths)

- **Vị trí:** mục 3 (đoạn đầu), mục 3.1, mục 3.2 ("Plan chốt chi tiết sau khi đọc `p3.tune_block`"), mục 3.6 điểm dừng 3, bảng bước ở mục 4 (B3 → B4 → B5 → B6 → B7), DoD 3.
- **Vấn đề:**
  - Amendment 5 có trước lúc tải dữ liệu (DoD 3), nhưng phần định nghĩa đầu vào của detector chưa được chốt ở thời điểm đó:
    - B3 tải cả `verifier/reward.txt`, `result.json` và `exception.txt`, rồi đếm theo lý do loại; điểm dừng 3 cần biết số task có trial S theo fold.
    - Sau đó B4 mới viết `qcd/claude_code.py`, B5 mới chốt chi tiết tune, B6 mới viết plugin.
  - Các quy tắc sau quyết định giá trị feature, nhưng chưa nằm trong amendment 5:
    - ánh xạ tool sang kind: TodoWrite, Task/Agent, LS, WebFetch, Skill… đều thành "other";
    - lấy `obs` từ chuỗi `tool_result` hay từ `toolUseResult` có cấu trúc;
    - đổi lỗi thành exit code;
    - Write (bản "update"), MultiEdit, tool call bị từ chối (C3);
    - trial có nhiều prompt.
  - Như vậy, các lựa chọn này có thể được đưa ra khi đã có kết cục trên đĩa.
  - Bài chính đã chặn đúng rủi ro này: Phần B ghim code `a18de8c` trước mọi metric theo nhãn.
- **Bằng chứng:**
  - `preregistration-part-b.md`, mục "Thay đổi so với bản nháp": "Code được ghim: commit `a18de8c`".
  - `design.md` mục 3.2: "Plan chốt chi tiết sau khi đọc `p3.tune_block`".
  - Bảng mục 4: B4 phụ thuộc B3.
- **Ghi chú để đánh giá đúng mức:**
  - Đảm bảo PFA của split conformal không bị phá bởi một lựa chọn đối xứng trên toàn bộ dữ liệu TB2 (không phân biệt fold hiệu chỉnh với fold test): exchangeability giữa các trial S vẫn còn.
  - Phần dễ bị ảnh hưởng là tỷ lệ báo động trên F và kiểm định duy nhất M1 so với B0 (mục 3.4). Đây chính là phần kết luận của RQ4.
- **Đề xuất (rẻ):**
  1. Tách B3 thành hai bước:
     - **B3a:** tải session `.jsonl` (kể cả `subagents/`), `config.json`, `agent/claude-code.txt`. Đếm số tool call và các lý do loại không cần kết cục.
     - **B3b:** tải `reward.txt`, `result.json`, `exception.txt` sau khi commit "đóng băng" code (sau code review của B6). Commit này được ghi vào quyết định mới hoặc vào amendment 5.
  2. Amendment 5 ghi rõ các quy tắc adapter ở trên và cách tune, như Phần B đã ghi chi tiết cài đặt.
  3. Nếu cần điểm dừng 3 sớm: một script in ra **chỉ** số lượt có h hữu hạn ở mỗi α, không in số S theo task. Hoặc dời điểm dừng 3 về sau B3b; chi phí không đổi, vì B4–B6 vẫn cần cho DoD 8.

### C3. JSONL có những tool call mà hook không bao giờ thấy, và test đối chiếu ở B4 không bắt được

- **Vị trí:** mục 2.1, 2.4 ("một bộ chuyển đổi duy nhất…"), 2.6 điểm 4, DoD 5 (test đối chiếu "trên cùng một tool call"), mục 6 rủi ro thứ hai.
- **Vấn đề:**
  - Theo tài liệu, tool call bị từ chối trước khi chạy không kích hoạt `PostToolUse` hay `PostToolUseFailure`. Gồm: tên tool lạ, đầu vào sai schema, sai kiểm tra riêng của tool, hoặc bị từ chối quyền. Tool call bị hủy giữa chừng cũng vậy.
  - Các tool call này vẫn nằm trong JSONL dưới dạng `tool_result` có lỗi.
  - Hệ quả: chuỗi step khi phát lại TB2 (dùng để hiệu chỉnh và đo PFA) dài hơn chuỗi step mà plugin thấy, và có thêm step lỗi. Các feature lỗi (`p_err_streak`, `p_rep_err20`, `p_err_rate5`), các feature lặp và W_k đều lệch.
  - Test ở DoD 5 so feature "trên cùng một tool call", nên các call không có payload hook bị bỏ qua mà test không báo gì.
  - Với GLM-4.7 qua Claude Code, lỗi validation có thể không hiếm. Ví dụ "String to replace not found" của Edit có thể là lỗi kiểm tra riêng của tool. Điểm này **chưa kiểm được**: tài liệu chỉ nói chung "tool-specific validation", và review không mở JSONL để đếm.
  - Khác biệt thứ hai, cùng loại:
    - `tool_response` của `PostToolUse` là object có cấu trúc. Ví dụ `Write` → `{filePath, type}`, `Read` → nội dung thô.
    - `tool_result` trong JSONL là chuỗi mà model thấy, với Read là văn bản có đánh số dòng.
    - Thiết kế chưa nói đường JSONL đọc trường nào.
- **Bằng chứng:**
  - hooks.md, mục PostToolUseFailure: "This event doesn't fire for tool calls rejected before execution: an unknown tool name, input that fails schema or tool-specific validation, or a permission denial. Validation rejections are returned as `tool_use_error` results and happen before hooks run"; "Cancelling a running tool does not fire this hook".
  - hooks.md, mục PostToolBatch: "`PostToolUse` passes the tool's structured `Output` object … `PostToolBatch` passes the serialized `tool_result` content the model sees. For `Read`, that means line-number-prefixed text".
  - Cây file TB2: có `tool-results/call_*.txt` (output lớn được lưu ra file, JSONL chỉ còn bản xem trước), ví dụ 2 file 67,1 MB.
- **Đề xuất:**
  1. Amendment 5 ghi quy tắc cho đường JSONL:
     - bỏ `tool_result` dạng `<tool_use_error>…`, bị từ chối quyền và bị hủy; đếm số này trong data card;
     - `obs` lấy từ trường có cấu trúc `toolUseResult` nếu có trong JSONL của TB2, kiểm ở B3a chỉ trên cấu trúc, không cần kết cục; nếu không có, nêu phương án thay.
  2. Kịch bản spike thêm: Edit với `old_string` sai, Edit chưa Read file, tham số sai schema, lệnh Bash có output rất lớn, và một lần nhấn Esc.
  3. Test đối chiếu ở DoD 5 so **cả chuỗi** feature của phiên spike: chuỗi từ log hook với chuỗi từ JSONL của chính phiên đó (lưu `transcript_path`). Test phải báo lỗi khi số step khác nhau.

---

## Important

### I1. Tool call song song: thứ tự không xác định, và chưa xét `PostToolBatch`

- **Vị trí:** mục 2.1 điểm 4; mục 3.5; mục 8, vòng 3, điểm 4.
- **Vấn đề:**
  - `PostToolUse` chạy đồng thời cho các tool call song song, nên "thứ tự hook được gọi" là thứ tự giành được khóa, không xác định. Khi phát lại, thứ tự theo JSONL. Các feature phụ thuộc thứ tự (`p_rep_consec`, cửa sổ `keys`, `prev_obs`, `last_edit`, `a_reedit20`) sẽ lệch.
  - Mục 8, vòng 3, điểm 4 viết "độ trễ chờ khóa được tính vào số đo", nhưng mục 3.5 phát lại tuần tự, mỗi call một tiến trình, nên không có lúc nào phải chờ khóa. Hai mục mâu thuẫn nhau.
  - Tài liệu có sẵn `PostToolBatch`:
    - chạy một lần cho cả lô, trước lần gọi model kế tiếp;
    - `tool_calls` có thứ tự;
    - `tool_response` là đúng nội dung `tool_result` mà model thấy, cùng dạng với JSONL;
    - `continue: false` được ghi rõ là "stops the agentic loop before the next model call".
  - Dùng `PostToolBatch` có thể bỏ khóa file, đưa đường hook về cùng dạng với JSONL, và giảm số tiến trình phải khởi động mỗi tool call. Thiết kế không ghi phương án này.
- **Bằng chứng:** hooks.md, mục PostToolBatch: "`PostToolUse` fires once per tool, which means it fires concurrently when Claude makes parallel tool calls. `PostToolBatch` fires exactly once with the full batch".
- **Đề xuất:**
  - Thêm `PostToolBatch` vào mục phương án đã cân nhắc và vào spike.
  - Spike kiểm thêm các điểm **chưa kiểm được** qua tài liệu: lô có gồm call lỗi không và có cờ lỗi không; có kích hoạt trong subagent và chế độ `-p` không; phiên bản tối thiểu.
  - Nếu giữ `PostToolUse`: ghi rõ quy tắc thứ tự (ví dụ sắp theo `tool_use_id` trong lô), và đo độ trễ có tranh chấp khóa bằng cách phát lại song song các lô song song lấy từ JSONL.
  - Sửa câu ở mục 8, vòng 3, điểm 4.

### I2. Phép đo ở mục 3.5 chưa đo đúng đại lượng RQ4 đã đăng ký; phép đo trên phiên thật bị bỏ theo mặc định của Claude

- **Vị trí:** "User đã chọn" điểm 7; mục 1 "Không gồm"; mục 3.5.
- **Vấn đề:**
  - #8 ghi RQ4 là "độ trễ plugin thật". Plan P5, việc chính 4 ghi "Đo độ trễ theo hai cách: replay trajectory qua đường hook, **và phiên dùng thật của user**". Thiết kế bỏ cách thứ hai vì "user không chọn, Claude mặc định **không**". Đây là thay đổi phạm vi do Claude tự quyết, trái CLAUDE.md §9.
  - Phép phát lại không gồm:
    - phần Claude Code tự làm khi gọi hook: khớp matcher, tuần tự hóa JSON, spawn từ Node, đọc stdout;
    - thời gian chờ khóa (I1);
    - lần chạy nguội sau lúc nghỉ, và quét antivirus khi spawn trên Windows;
    - các call trong subagent, mà hook vẫn khởi động Python dù bỏ qua.
  - Số chính đo ở chế độ warn, trong khi chế độ mặc định là observe.
- **Bằng chứng:**
  - `plans/2026-10-20-research-plan-codetracebench.md`, dòng 246.
  - `decisions.md` #8.
  - `design.md` dòng 27 và 170.
- **Đề xuất:**
  - Hỏi user rõ ràng và ghi vào #26, như một thay đổi của plan P5.
  - Phương án rẻ: ở B9, phiên thử 3 chế độ ghi thời gian hook tự đo, kèm thời điểm bắt đầu tiến trình. Có thể dùng `duration_ms` hoặc log `--debug` nếu log này có thời lượng hook; điểm này **chưa kiểm được**. Báo số này dạng mô tả, đặt cạnh số phát lại, để kiểm độ hợp lệ của phép phát lại.
  - Phát lại cả call của subagent khi đo độ trễ.
  - Lấy chế độ mặc định làm số chính, hoặc báo số lớn nhất qua các chế độ.

### I3. Spike B1 có thể cho qua trong khi B7 vượt ngân sách: trường hợp xấu nhất không được đo

- **Vị trí:** mục 2.6 điểm 2; mục 3.6 điểm dừng 1; mục 6.
- **Vấn đề:**
  - Điểm dừng 1 xét "p95 của trọn đường gọi cho một step". Nhưng chi phí phụ thuộc mạnh vào loại step:
    - Step sửa file `.py` gọi ruff hai lần, một lần cho `new` và một lần cho `old`. Mỗi lần là một tiến trình con.
    - State tăng theo độ dài run: `added` và `olds` giữ tới 5.000 hash mỗi path. Mỗi lần gọi hook phải đọc rồi ghi lại toàn bộ state.
  - Phiên spike khoảng 10 phút với kịch bản ngắn khó chạm tới hai trường hợp này. p95 thật trên mọi tool call chỉ lộ ra ở B7, sau khi đã làm B3–B6.
- **Bằng chứng:**
  - `qcd/features.py:115-123` (`lint_counts` cho `new` và `old`), `:37` (`HASH_CAP`), `:151-155`.
  - `qcd/textops.py:395-402` (ruff là tiến trình con, timeout 10 s).
  - P0: ruff p95 31,9–38,6 ms mỗi lần.
  - Số đo nhanh khi review (25 lần mỗi lệnh, bỏ 3 lần đầu, ngoài `results/`):

    | Lệnh | p50 |
    |---|---|
    | `python -I -c pass` | 66 ms |
    | `python -I` + `import qcd.features, qcd.gbdt` | 92 ms |
    | `bash -c true` | 28 ms |
    | `bash -c "python -I -c pass"` | 103 ms |
    | `json.load` model 3,4 MB hiện có (1 lần) | 57 ms |

  - Cộng thô cho một step Edit `.py` ở dạng shell: khoảng 92 + 36 + nạp model + 2 × 30 (ruff) + đọc/ghi state, tức sát hoặc vượt 200 ms.
- **Đề xuất:**
  - Spike đo riêng từng loại step: Edit `.py` có ruff, Bash, Read. Thêm một state tổng hợp của run dài, ví dụ 300 step và 20 file.
  - Điểm dừng 1 xét p95 theo loại step, kèm tỷ lệ ước tính của từng loại (tỷ lệ Edit `.py` đếm được ở B3a mà không cần kết cục).
  - Ghi số mẫu dùng để tính p95 ở spike, ví dụ phát lại payload đã thu 100 lần.

### I4. Tín hiệu lỗi của Edit, Read, Grep không đi vào feature

- **Vị trí:** mục 2.4 ("Lỗi lấy từ `error` … hoặc `is_error`"); mục 8, vòng 1, điểm 3.
- **Vấn đề:**
  - Với kind `edit` và `view`, `Tracker._err` không dùng exit code. Feature chỉ dò regex `EDITOR_ERR`, mà các mẫu của regex này lấy từ OpenHands và SWE-agent.
  - Thông báo lỗi của Claude Code, ví dụ "String to replace not found…" hay "File has not been read yet…", không khớp mẫu nào. Riêng "File does not exist" khớp.
  - Vì vậy, đặt cờ lỗi hay exit code cho các step này không đổi `p_err`. Câu "feature lỗi ưu tiên exit code" ở mục 8, vòng 1, điểm 3 chỉ đúng với `shell`, `python` và `input`.
  - Regex bỏ dòng có đánh số (`NUMBERED`) chỉ nhận `N\t` hoặc `N:`. Định dạng của Read đổi theo phiên bản Claude Code (I5): mũi tên "→" ở các bản cũ (**chưa kiểm được** cho bản của TB2), `1\t` theo ví dụ trong tài liệu hiện tại. Nếu không bỏ được các dòng này, nội dung file chứa chữ "does not exist" sẽ bị tính là lỗi.
- **Bằng chứng:** `qcd/features.py:159-166`; `qcd/textops.py:22-24`, `:256-258`; hooks.md, ví dụ ở mục PostToolBatch (`"1\tfrom __future__ …"`).
- **Đề xuất:** amendment 5 ghi quy tắc cố định, áp dụng cho cả hai đường:
  - Bash/PowerShell: exit code lấy từ dòng `Exit code N`, mặc định 0 khi thành công.
  - edit/view lỗi: thêm tiền tố `ERROR:` vào `obs`, cho khớp `\A\s*ERROR:`.
  - Read: chuẩn hóa định dạng đánh số dòng.
  - Ghi rõ đây là ánh xạ mới, không có trong dữ liệu train.

### I5. Phiên bản Claude Code của TB2 khác phiên bản trên máy user

- **Vị trí:** mục 2.4, 2.6, 3.1; DoD 5.
- **Vấn đề:**
  - TB2 cài Claude Code bằng `curl -fsSL https://claude.ai/install.sh | bash`, không ghim phiên bản, lúc chạy trial (job ngày 2026-02-06).
  - Lệnh chạy cho phép các tool `LS`, `NotebookRead`, `TodoRead`, `TodoWrite`, `Agent`, `Skill`, `SlashCommand`, `Task`… Trong đó có tool mà thiết kế chưa ánh xạ, hoặc có thể đã đổi ở bản tháng 10/2026. Tài liệu hiện tại nhắc tới v2.1.309.
  - Test đối chiếu ở DoD 5 chỉ dùng payload và JSONL của phiên bản trên máy user, nên không kiểm được bộ đọc JSONL trên định dạng của TB2.
  - Mà ngưỡng đóng gói được hiệu chỉnh đúng trên định dạng đó, rồi áp lên payload của phiên bản mới.
- **Bằng chứng:** `agent/install.sh` và `agent/command-1/command.txt` của trial `adaptive-rejection-sampler__QNJBynP`; hooks.md, mục "Failed hooks on Windows without Git Bash" ("Before v2.1.309…").
- **Đề xuất:**
  - B3a ghi phân bố trường `version` trong JSONL TB2 và danh sách `tool_name` có mặt (không cần kết cục).
  - Amendment 5 ghi bảng ánh xạ đủ mọi tool đó.
  - Spike ghi phiên bản trên máy user. Nếu khác major/minor, chạy thêm một phiên ngắn với bản cũ đã ghim, hoặc ghi giới hạn và test bộ đọc trên một mẫu cấu trúc JSONL TB2.
  - README ghi phiên bản Claude Code tối thiểu.

### I6. Cỡ mẫu, độ mạnh và cách đọc của RQ4 chưa được khai báo trước

- **Vị trí:** mục 3.3, 3.4, 3.6 điểm dừng 3.
- **Vấn đề:**
  1. **Cỡ mẫu hiệu chỉnh.** Sau khi bỏ `pytorch-model-recovery` (cả 5 trial thiếu JSONL), còn 88 task. Số task theo fold là 16/26/17/14/15. Mỗi lượt hiệu chỉnh dùng 62–74 task, chỉ tính task có trial S. α = 0,05 cần n ≥ 19, α = 0,1 cần n ≥ 9.
     - Nếu tỷ lệ task có ít nhất một trial S là 0,3, n theo lượt là 22/19/21/22/22, sát ngưỡng của α = 0,05.
     - Điểm dừng 3 chỉ xét α = 0,1.
  2. **Độ chính xác của PFA.** Mỗi fold test có khoảng 3–8 task có trial S; gộp 5 lượt khoảng 18–44 task. CI của PFA sẽ rộng cỡ ±0,1, nên không đọc được "PFA ≤ α". Thiết kế chưa có quy tắc đọc. Bài chính có quy tắc ở amendment 2 E8: chỉ gắn cờ khi cận dưới CI > α.
  3. **Độ mạnh của kiểm định duy nhất.** Ước lượng thô từ RQ2 (M1 − B0, α = 0,1):
     - Δ = 0,030 [−0,003; 0,062] trên 271 task, nên SE ≈ 0,0166.
     - Với khoảng 70 task có trial F, SE ≈ 0,0166 × √(271/70) ≈ 0,033. Hiệu nhỏ nhất phát hiện được (80% độ mạnh, hai phía, 0,05) khoảng 0,09.
     - Ước lượng này giả định phương sai theo task tương tự, và metric khác (báo động trên F thay cho phát hiện theo τ).
     - Kết quả không có ý nghĩa là kết cục dễ xảy ra nhất. Thiết kế chưa ghi cách đọc trường hợp này.
  4. **Hai yếu tố gây nhiễu.**
     - Tỷ lệ báo động trên F của hai phương pháp bị nhiễu bởi chênh lệch PFA thực đạt. Bài chính xử lý bằng phân tích ở PFA khớp nhau, mục 7.4.
     - Nó cũng bị nhiễu bởi độ dài: X1 và X3 cho thấy ℓ tăng theo k, kể cả trên run S. TB2 có trial hết giờ, tức trial dài, được tính là F.
  5. Mục 3.4 vừa ghi B0 "chỉ mô tả", vừa dùng B0 trong kiểm định duy nhất. "Ở α = 0,1" là mức hiệu chỉnh; mức ý nghĩa của kiểm định chưa ghi.
- **Bằng chứng:**
  - Fold tính bằng `sha256(task_name) mod 5` như `qcd/labels.py:12-13` trên 88 tên task lấy từ API.
  - `manuscript/vi/07-ket-qua.md:29-30` (RQ2), `:44-45` (E8), `:79-88` (7.4), `:138-153` (X1, X3).
- **Đề xuất:**
  - Amendment 5 ghi trước:
    - cách đọc PFA theo E8;
    - ước lượng độ mạnh;
    - câu đọc cho trường hợp không có ý nghĩa.
  - Thêm hai phân tích mô tả:
    - báo động trên F ở PFA khớp nhau, dùng ngưỡng oracle như 7.4;
    - báo động trên F theo tầng độ dài.
  - Cân nhắc hạ kiểm định xuống mô tả, nếu độ mạnh ước tính quá thấp.

### I7. State của plugin chưa tách theo phiên, và `/qcd-status` tự xóa run mà nó cần hiển thị

- **Vị trí:** mục 2.1, 2.2, 2.3 (`/qcd-status`), 2.4 ("Log và state").
- **Vấn đề:**
  - State đặt ở `${CLAUDE_PLUGIN_DATA}`, một thư mục dùng chung cho mọi phiên của user. Thiết kế không ghi khóa state theo `session_id`. Hai phiên Claude Code chạy cùng lúc sẽ trộn step vào cùng một CUSUM.
  - Khi user gõ `/qcd-status`, `UserPromptSubmit` vẫn chạy và nhận đúng dòng đã gõ. Theo mục 2.2, hook này "mở run mới và xóa state của run trước", nên skill hiển thị một run rỗng.
  - Phiên resume hay `--continue` không có prompt mới thì dùng tiếp state cũ.
- **Bằng chứng:**
  - hooks.md, mục UserPromptSubmit input: "When the prompt is a skill or custom command you typed, such as `/deploy staging`, the hook receives that line as you typed it".
  - manifest-reference, mục Environment variables: `${CLAUDE_PLUGIN_DATA}` là `~/.claude/plugins/data/<id>/`.
- **Đề xuất:**
  - Khóa state theo `session_id`.
  - `UserPromptSubmit` bỏ qua prompt bắt đầu bằng `/qcd-status`, hoặc giữ ảnh chụp của run trước cho skill đọc.
  - Thêm test cho hai điểm này vào DoD 5.

### I8. Thiết kế thiếu hai phần bắt buộc của CLAUDE.md §5

- **Vị trí:** toàn văn; mục 5, 6, 8.
- **Vấn đề:**
  - **Không có mục "Giả định & ẩn số".** Các ẩn số nằm rải rác hoặc chưa được nêu:
    - A12 (C1);
    - phiên bản Claude Code (I5);
    - tool call bị từ chối (C3);
    - loại exception ở trial F (m3);
    - phiên bản ruff (m2);
    - chi tiết tune ("plan chốt sau").
    - Một số ẩn số ảnh hưởng tới thiết kế mà vẫn để lọt xuống bước thực thi, trái §5 điểm 2.
  - **"Phương án đã cân nhắc"** chỉ có ở dạng lựa chọn của user và một ý ở vòng 2. Không có trade-off cho:
    - `PostToolBatch` so với `PostToolUse`, đồng bộ so với bất đồng bộ;
    - TB2 so với SWE-chat (A19 phương án ii, gần quần thể dùng thật hơn: model Claude, phiên nhiều prompt);
    - đọc session `.jsonl` so với `agent/trajectory.json` (có ở 440 trial);
    - đóng gói B0.
  - Pre-mortem chưa có rủi ro pháp lý và rủi ro lệch phiên bản.
- **Đề xuất:** thêm hai mục này trước khi trình user; mỗi ẩn số ghi cách giải quyết và bước giải quyết.

### I9. Bỏ task TB2 làm mất phần lớn dữ liệu train, nhưng thiết kế không nêu độ lớn

- **Vị trí:** mục 3.2 ("cùng quần thể train như bài chính"); mục 7.
- **Vấn đề:**
  - 88 task trùng chiếm 861 trên 2.765 run được giữ (31%), gồm 233 S, 408 F⁺ và 220 F⁰. Tức khoảng 40% run F⁺ của dữ liệu train bị bỏ (408/1.012).
  - Model đóng gói vì vậy khác đáng kể các model của RQ1–RQ3, không chỉ khác ở fold. Câu "cùng quần thể" dễ bị đọc là cùng cỡ dữ liệu.
  - Có vài cặp tên gần nhau giữa task còn lại và task TB2: `install-windows-xp`/`install-windows-3.11`, `port-compressor`/`write-compressor`, `extract-safely`/`extract-elf`. Nội dung có trùng không thì **chưa kiểm được**.
- **Bằng chứng:**
  - Đếm trên `runs.parquet` (cột `task_name`, `include`, `pop`) với 89 tên task từ API. Chỉ `headless-terminal` không có trong CodeTraceBench, khớp con số 88/89 của thiết kế.
  - Các số trên là số mô tả của dữ liệu CodeTraceBench đã mở ở P1–P4, không liên quan kết cục TB2.
- **Đề xuất:**
  - Amendment 5 và mục 7 nêu số run còn lại theo quần thể và scaffold.
  - Báo mục tiêu inner CV của model mới cạnh mục tiêu của P3, dạng mô tả.
  - Ghi giới hạn về các task có tên gần nhau.

---

## Minor

- **m1. Timeout và fail-open theo tài liệu** (mục 2.4 S2; 2.3 strict):
  - Timeout mặc định của command hook là 600 s, 30 s với `UserPromptSubmit`. Ruff có timeout 10 s mỗi lần, hai lần cho mỗi Edit. Cần đặt `timeout` nhỏ trong `hooks.json` và một hạn chót bên trong hook.
  - Trên Windows không có Git Bash, một hook `PreToolUse` dạng shell bị lỗi có thể **chặn** tool call (phương án dự phòng của strict). Nên dùng dạng exec hoặc đặt `"onFailure": "continue"` (cần v2.1.295 trở lên).
  - `options` của `userConfig` cần v2.1.271 trở lên; bản cũ hơn không nạp được plugin.
  - Ghi phiên bản tối thiểu vào README và DoD 8.
  - Nguồn: hooks.md, mục "Common fields" (`timeout`), "Block the action when a hook fails", "Failed hooks on Windows without Git Bash"; manifest-reference, mục "Limit a field to fixed options".
- **m2. Ruff** (mục 2.4):
  - `RUFF_VERSION = "0.15.12"` chỉ được ghi lại, không được kiểm (`qcd/textops.py:389`). Danh sách `FRAGMENT_UNSAFE` lấy từ probe trên bản này. Plugin nên kiểm phiên bản, và coi bản khác như thiếu ruff.
  - Khi thiếu ruff, code hiện tại chỉ để trống 5 feature lint (`a_syn`, `a_flake`, `a_sec`, `a_lint_delta`, `a_lint_w10`). Thiết kế ghi để trống 12 feature †, nên cần code riêng cho việc này.
  - Ngưỡng được hiệu chỉnh khi có ruff. Chế độ "không có ruff" vì vậy không có đảm bảo PFA; README cần ghi điều này.
- **m3. Phân loại trial F** (mục 3.1):
  - Job đặt `max_retries: 0`. Có 48 trial có `exception.txt`; danh sách exception không retry gồm `AgentTimeoutError`, `RewardFileNotFoundError`, `VerifierTimeoutError`…
  - Trial F do lỗi hạ tầng hoặc lỗi API giữa chừng không phải là thất bại của agent. Cần ghi trước cách xử lý theo loại exception (đọc sau khi đóng băng code, C2), và cách xử lý reward ∉ {0, 1}.
- **m4. Trial có nhiều prompt:** thiết kế đếm số trial này nhưng không nói khi phát lại có reset CUSUM như plugin hay không. Hai đường cần dùng cùng một quy tắc.
- **m5. Chi phí và dữ liệu** (mục 5, 3.1):
  - Tập con cần tải khoảng **0,94 GB**, không phải 0,5 GB. Session `.jsonl` có trung vị 0,21 MB, nhưng một file tới 470 MB; cần giới hạn bộ nhớ và thời gian khi đọc, kèm quy tắc loại có ghi trước.
  - 6 trial không có session chính: cả 5 trial của `pytorch-model-recovery` và 1 trial của `llm-inference-batching-scheduler`.
  - Session của subagent nằm ở file riêng `…/subagents/agent-*.jsonl` (33 file, 31 trial). Danh sách tải cần ghi rõ để đếm được S7.
- **m6. Ghi lại những gì đã thấy** (mục 3, đoạn đầu): cây file qua API có kích thước của mọi file. Từ đó biết được trial nào có `exception.txt` (48), trial nào thiếu `reward.txt` (1), kích thước JSONL (gần với độ dài run), và kích thước `ctrf.json`/`test-stdout.txt`. Mấy thông tin này có thể tương quan với kết cục. Amendment 5 nên ghi rõ, kể cả các file review này đã mở (đầu tài liệu).
- **m7. DoD 3:** `qcd/download.py` hiện không ghi run có `started_at`. Cần ghi rõ script tải mới sẽ ghi `results/<tên>/…/params.json` có `started_at` và checksum, và bằng chứng thứ tự là commit amendment 5 có trước `started_at`.
- **m8. DoD 8:** phiên thử ngắn có thể không có báo động nào, nên warn và strict không được kiểm thật. Cần một chế độ thử, ví dụ biến môi trường đặt h = 0, ghi vào log.
- **m9. Đường dẫn Windows:**
  - Payload hook trên Windows dùng `\`. `state_head` lấy basename theo POSIX (`qcd/textops.py:279-282`), nên `p_cycle10` khác giữa máy user (Windows) và TB2 (Linux).
  - Nên chuẩn hóa path trong adapter. Đây là thay đổi trong adapter, không sửa `qcd/textops.py`.
- **m10. MultiEdit, Write, NotebookEdit:**
  - `edit_ops` trả một thao tác cho mỗi step (`qcd/textops.py:229-243`), nên MultiEdit cần quy tắc riêng.
  - Write dạng "update" có thể kèm nội dung cũ trong `tool_response`. Cần ghi rõ là bỏ qua ở cả hai đường.
  - Đầu vào của NotebookEdit là JSON hay code: cần định nghĩa.
- **m11. Scorer:**
  - `qcd/gbdt.py` đã là bộ chấm Python thuần, và docstring ghi "Plugin (P5) dùng module này". `qcd/scorer.py` nên mở rộng hoặc dùng lại module này, tránh có hai bản cài đặt.
  - Câu "bắt buộc" ở mục 2.4 nên kèm số đo: `json.load` model 3,4 MB mất 57 ms (đo nhanh khi review).
- **m12. Mục 8, vòng 3, điểm 2:** đặt tỷ lệ báo động trên F "cùng tính chất với X5" chưa chính xác. X5 so tỷ lệ phát hiện theo τ. Đại lượng tương đương với tỷ lệ báo động trên F là "tỷ lệ báo động trên F⁰" (Phần B §5, chỉ mô tả).
- **m13. Ngưỡng đóng gói và truy vết:**
  - Ngưỡng đóng gói (mọi task, seed 0) không được đánh giá trực tiếp. Nên báo số của seed 0 cạnh trung bình 5 seed.
  - Repo xuất nên ghi sha256 của model và ngưỡng, và run RQ4 ghi cùng các sha256 đó.
- **m14. Linh tinh:**
  - `alpha` trong `userConfig` phải là chuỗi có `options` `"0.05"`/`"0.1"`; không dùng được dấu phẩy thập phân.
  - Marketplace private cần git credential không tương tác, ví dụ `gh auth setup-git` (host-marketplace, mục "Grant access to a private marketplace").
  - #8 ghi strict dùng `PreToolUse`; thiết kế đổi sang `continue: false`, nên #26 cần ghi đây là thay đổi một phần của #8.
  - Mục 7 nên thêm giới hạn có bằng chứng:
    - PFA phụ thuộc phân bố độ dài run (X1, X3), mà trial TB2 là run dài một prompt, khác các run ngắn giữa hai prompt khi dùng thật;
    - với α = 0,1 theo run, một ngày nhiều run sẽ có báo động giả. Nên báo thêm số báo động giả kỳ vọng trên mỗi phiên, dạng mô tả.

---

## Câu hỏi khó nhất của reviewer tạp chí SE về RQ4 và plugin

**Câu hỏi:** "RQ2 không phân biệt được M1 với B0 (đếm bước); X1–X3 cho thấy tín hiệu của M1 phần lớn đi theo độ dài run. Vậy vì sao plugin đóng gói một model LightGBM 49 feature, thay vì một bộ đếm bước có hiệu chỉnh? RQ4 có bằng chứng nào rằng plugin giúp ích cho người dùng Claude Code thật, trong khi PFA đo trên GLM-4.7, task TB2, và không có τ?"

**Thiết kế trả lời được đến đâu:**
- Thiết kế trả lời đúng phần giới hạn (mục 7): không có đảm bảo cho phiên dùng thật, không gọi tỷ lệ báo động trên F là phát hiện.
- Câu "vì sao không đóng gói B0" mới chỉ được trả lời bằng #0 (mục 8, vòng 2, điểm 5). Đây là lý do của đề tài, không phải lý do khoa học.
- Kiểm định M1 so với B0 trên TB2 nhiều khả năng thiếu độ mạnh (I6).

**Đề xuất:**
- Định vị RQ4 là câu hỏi khả thi: độ trễ, và hiệu chỉnh được trên một harness mới.
- Báo B0 cạnh M1 ở mọi bảng RQ4, kể cả độ trễ của B0, gần như chỉ là chi phí khởi động.
- Viết sẵn câu kết luận cho trường hợp M1 không hơn B0.
- Cân nhắc cho B0 thành một lựa chọn trong `userConfig`.

**Các câu hỏi tiếp theo cần có sẵn trả lời:**
- Vì sao chọn TB2 (GLM-4.7) thay cho SWE-chat (Claude, phiên thật)? Xem I8.
- Phép phát lại có đại diện cho độ trễ thật không? Xem I2.
- Tool call bị từ chối có làm hook và phát lại lệch nhau không? Xem C3.

---

## Các điểm đã kiểm và thấy ổn

1. **Số liệu dẫn trong thiết kế:**
   - P0: `python -I -c pass` có p95 115,9 ms; ruff có p95 31,9 và 38,6 ms (`results/p0-latency/20261020-164652_seed0/table.csv`).
   - E2: tổng p95 21,88 ms trên 119.225 step (`results/p4-latency/20261022-202514_seed0/table.csv`).
   - `m1_outer0_seed0.json` nặng 3.448.366 byte, gồm 600 cây, khớp cấu hình outer 0 trong `params.json` của P3 (n_estimators 600).
2. **Metadata TB2** (API, revision `572b261…`, cập nhật lần cuối 2026-05-15):
   - nhãn license `apache-2.0`; 75 bài nộp; chỉ `ClaudeCode__GLM-4.7` có tên harness Claude Code (các bài khác có thể bọc Claude Code bên trong: **chưa kiểm được**);
   - 445 thư mục trial, 89 task × 5 trial; có `config.json` và `result.json` của job;
   - 88/89 task có trong phần TB của CodeTraceBench, task thiếu là `headless-terminal`.
3. **Khẳng định về tài liệu Claude Code** (đúng với bản ngày 2026-10-26):
   - lệnh hook dạng exec (`args`) và dạng shell (Git Bash trên Windows, PowerShell khi không có Git Bash);
   - `CLAUDE_PLUGIN_OPTION_<KEY>` được đưa vào môi trường của tiến trình hook;
   - `userConfig` (với `options`) và `${CLAUDE_PLUGIN_DATA}`;
   - `continue: false` là trường dùng chung cho mọi event;
   - `systemMessage` và `additionalContext` dùng được ở `PostToolUse`; `additionalContext` dùng được ở `PostToolUseFailure`;
   - `agent_id` có trong payload khi hook chạy trong subagent;
   - `error` của `PostToolUseFailure` bắt đầu bằng `Exit code N` với Bash;
   - payload không có lời của agent (S1);
   - nộp directory tại claude.ai/directory/manage cần gói claude.ai trả phí.
4. **Split conformal** (mục 3.3):
   - Chia task theo hash, độc lập với kết cục. Hiệu chỉnh 1 trial S mỗi task, đo PFA theo trọng số task trên fold test: cặp này exchangeable theo đúng lập luận của #13.6.
   - Gộp 5 lượt vẫn giữ đảm bảo biên cho từng điểm test, vì ngưỡng của mỗi điểm lấy từ các fold không chứa nó.
   - Quy tắc h = +∞ và kỳ vọng tham chiếu 1 − r/(n+1) khớp `qcd/metrics.py:123-126` và `qcd/detect.py:45-47`.
   - Model train không dùng task TB2, nên hàm điểm độc lập với dữ liệu hiệu chỉnh và dữ liệu test. Riêng các lựa chọn adapter: xem C2.
   - `p3.calibrate` dùng lại được vì bản ghi có trường `fold`.
5. **Fold:** `fold_TB2` dùng đúng hàm của Phần A §6 (`qcd/labels.py:12-13`).
6. **Lint chỉ đọc đoạn code trong tham số** (`qcd/features.py:115-123`), không đọc đĩa, đúng như mục 8, vòng 1, điểm 1. `qcd/features.py` và `qcd/textops.py` chỉ import thư viện chuẩn ở cấp module, đúng mục 2.4.
7. **Thứ tự phụ thuộc:** B1 (rẻ) trước B2; B2 trước B3 và B5. DoD 6 làm được bằng `p3._git_state(extra)`, hàm đã hỗ trợ kiểm thêm `plugin/`.
8. **Nhất quán với quyết định đã chốt:**
   - #0 (hook + skill, model được train), #7 ($0 API), #9 (đơn vị giám sát là run, reset khi có prompt mới), #10 (ngưỡng cho Claude Code quyết ở P5);
   - #21 và #24: P5 cho v2; thiết kế đảo thứ tự và đã dự kiến ghi #26.
   - Ngoại lệ: #11 và #12 (C1); một phần #8 (m14).
9. **Giới hạn chính đã nêu đúng:** mục 7 khớp kết quả RQ3 cách (a), nơi ngưỡng nguồn cho PFA có cận dưới CI > α ở Terminus2 và mini-SWE-agent (`manuscript/vi/07-ket-qua.md:67-72`).
