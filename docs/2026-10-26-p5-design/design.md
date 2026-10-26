# Thiết kế P5: plugin Claude Code và RQ4

- **Ngày:** 2026-10-26.
- **Trạng thái:** CHỜ USER ĐỌC BẢN VIẾT.
  - User đã duyệt từng phần trong phiên brainstorming ngày 2026-10-26: phần 1 (plugin), các sửa S1–S8 sau tự review, phần 2 (RQ4), phần 3 (các bước).
  - Duyệt bản viết này xong mới lập plan thực thi `plans/2026-10-26-p5-plugin-rq4.md` (CLAUDE.md §5).
- **Căn cứ:**
  - Quyết định #0 (plugin gồm hook và skill, publish marketplace), #7 ($0 API), #9 (đơn vị giám sát là run, CUSUM reset khi có prompt mới), #21 và #24 (P5 để cho v2).
  - Plan tổng thể `plans/2026-10-20-research-plan-codetracebench.md`: mục P5; DoD-4; các giả định A15, A16, A18, A19.
  - Phần B §7, RQ4: báo p50, p95, p99 mỗi tool call; ngân sách p95 ≤ 200 ms; đạt hay không đạt đều báo cáo.
  - Số đo P0 `results/p0-latency/20261020-164652_seed0`: `python -I -c pass` có p95 115,9 ms; ruff có p95 31,9–38,6 ms.
  - Độ trễ tính toán đo offline ở E2 (`results/p4-latency/20261022-202514_seed0`): tổng có p95 21,88 ms mỗi step.
  - Tài liệu Claude Code về hook và plugin, do subagent tra ngày 2026-10-26:
    - https://code.claude.com/docs/en/hooks.md
    - https://code.claude.com/docs/en/plugins/manifest-reference.md
    - https://code.claude.com/docs/en/plugins/host-marketplace.md
    - https://code.claude.com/docs/en/plugins/publish.md

    Các điểm mà thiết kế dựa vào đều được kiểm lại ở spike B1.
- **User đã chọn** (AskUserQuestion, 2026-10-26):
  1. Dừng bản arXiv v1 để làm P5 trước. Claude khuyến nghị làm song song và đăng v1 trước.
  2. Ngưỡng mặc định cho Claude Code (A19) hiệu chỉnh trên run Claude Code của bảng xếp hạng Terminal-Bench 2.0 (TB2).
  3. RQ4 đo độ trễ và PFA trên Claude Code, nên cần amendment 5 của Phần B.
  4. Repo plugin riêng, giữ private trong lúc phát triển. Mở public và nộp form là một bước ⏸ riêng.
  5. Model của plugin train lại trên CodeTraceBench, bỏ các task có trong TB2.
  6. Hook chạy đồng bộ. Spike đo trước; nếu vượt ngân sách thì hỏi lại.
  7. Đo trên phiên dùng thật của user: user không chọn, Claude mặc định **không**. Bật lại được ở B9.

## 1. Phạm vi và tiêu chí xong

**Gồm:**
- plugin (hook, skill, 3 chế độ);
- amendment 5 cho RQ4;
- dữ liệu TB2 và bộ chuyển đổi Claude Code;
- model M1 train lại;
- các run RQ4;
- báo cáo số liệu;
- cài qua marketplace;
- mở public và nộp form.

**Không gồm:**
- sửa bản thảo (plan riêng sau B8);
- monitor dùng LLM (#7);
- thử plugin trên macOS hoặc Linux;
- server chạy nền hoặc hook http;
- đo trên phiên dùng thật (lựa chọn 7);
- sửa M1 hay chạy lại bất kỳ run nào của P3, P4 hoặc amendment 3.

**Tiêu chí xong (DoD), mỗi điểm kiểm được:**
1. `decisions.md` có #26 (dừng v1; các lựa chọn 1–7 ở trên).
2. Có `docs/2026-10-26-p5-design/spike.md`, gồm:
   - số đo độ trễ của đường gọi hook trên máy user;
   - payload mẫu;
   - kết luận cho từng điểm cần kiểm ở mục 2.6.
3. Amendment 5 ở trạng thái ĐÃ CHỐT trong một commit riêng. Commit này phải có trước `started_at` của run tải dữ liệu TB2.
4. Dữ liệu TB2 nằm ở D:, có checksum và có data card ghi số đếm theo từng lý do loại.
5. `python -m pytest -q tests/` pass, các test cũ không bị sửa. Có test mới cho:
   - bộ chuyển đổi, dùng payload mẫu của spike;
   - điểm của model gọn khớp `lightgbm` (sai lệch tuyệt đối lớn nhất ≤ 1e-6 trên toàn bộ `features.parquet`);
   - feature tính từ payload hook khớp feature tính khi phát lại JSONL, trên cùng một tool call;
   - hook fail-open.
6. Có các run `results/p5-train/…`, `results/p5-rq4/…` và `results/rq4-latency/…`. Mọi run ghi `code_dirty: false`, và phép kiểm phủ cả `qcd/` lẫn `plugin/`.
7. Có báo cáo số liệu `docs/<ngày>-p5-results/report.md`, đã qua review 3 vòng và được user duyệt (ghi quyết định mới).
8. Plugin cài được bằng `/plugin marketplace add` và `/plugin install` trên máy user, chạy được ở cả 3 chế độ (có log).
9. Repo plugin public và đã nộp form, sau ⏸ riêng của user (DoD-4). Việc được nhận vào thư mục không thuộc DoD.

## 2. Plugin

### 2.1. Đơn vị giám sát

- Một run là chuỗi tool call giữa hai prompt của user (#9). `UserPromptSubmit` mở run mới và xóa state của run trước.
- Một step là một tool call ở luồng chính.
- Tool call trong subagent (payload có `agent_id`) bị bỏ qua, theo phương án dự phòng của A18.
- Tool call song song được xếp hàng bằng khóa file và xử lý lần lượt theo thứ tự hook được gọi.

### 2.2. Hook

| Hook | Việc |
|---|---|
| `UserPromptSubmit` | Mở run mới, lưu token của prompt làm "task" cho các feature `r_*` |
| `PostToolUse`, `PostToolUseFailure` | Tool call → step → 49 feature → điểm → W_k → so với h → ghi state, trả output theo chế độ |

### 2.3. Chế độ

Chế độ chọn qua `userConfig` trong `plugin.json` (`mode`: observe | warn | strict, mặc định observe; `alpha`: 0,05 | 0,1, mặc định 0,1). Hook đọc giá trị qua biến `CLAUDE_PLUGIN_OPTION_<KEY>`.
- **observe:** chỉ ghi log.
- **warn:** khi W_k > h lần đầu trong run, gửi `systemMessage` cho user và `additionalContext` cho Claude.
- **strict:** khi W_k > h, trả `continue: false` để dừng agent. Nếu spike cho thấy cách này không chạy, đổi sang `PreToolUse` chặn mọi tool call cho tới prompt kế. Khi đó độ trễ của strict là tổng của hai hook (mục 3.6).

Skill `/qcd-status` hiện run hiện tại: số step, W_k so với h, đã báo động chưa, chế độ, α.

### 2.4. Bên trong

- Python ≥ 3.10, chỉ dùng thư viện chuẩn. Dùng lại `qcd/features.py` và `qcd/textops.py`. Cần có ruff; nếu thiếu, 12 feature † để trống, như mini-SWE-agent.
- `qcd/scorer.py`: đổi model LightGBM sang dạng mảng gọn, nạp nhanh; chấm điểm bằng Python thuần.
  - Đây là việc bắt buộc, không phải tối ưu thêm: một model M1 hiện có là 600 cây, 3,4 MB JSON (`m1_outer0_seed0.json` của P3).
- `qcd/claude_code.py`: một bộ chuyển đổi duy nhất từ tool call của Claude Code sang `Step`, dùng cho cả payload hook lẫn bản ghi JSONL.
  - Bash, PowerShell → shell; Read, Glob, Grep → view; Edit, MultiEdit, Write, NotebookEdit → edit; tool khác → other.
  - Edit đổi thành đoạn sửa (old/new string). Write đổi thành toàn văn. Lint chạy trên đoạn code này như ở bài chính (`edit_ops`, `lint_counts`), không đọc file trên đĩa.
  - Lỗi lấy từ `error` của `PostToolUseFailure`, hoặc `is_error` của tool result trong JSONL. Dạng chuỗi lỗi của hai nguồn được kiểm ở spike.
- **S1.** `Step.message` để trống ở cả hai đường. Payload hook không có lời agent, và hook không đọc transcript.
  - Hệ quả: feature `r_overlap_msg` luôn bằng giá trị của lời rỗng, và loại step `think` luôn bằng 0.
  - Ngưỡng hiệu chỉnh trên TB2 theo cùng định nghĩa, nên phép đo PFA vẫn hợp lệ.
- **S2. Fail-open.** Mọi lỗi (thiếu Python hay ruff, state hỏng, ngoại lệ, hết giờ) đều thoát 0, không chặn tool call, chỉ ghi lỗi vào log.
- **Log và state** nằm ở `${CLAUDE_PLUGIN_DATA}`, chỉ gồm feature, điểm, W_k, thời gian và token của prompt. Không ghi nội dung code hay lệnh, không gửi gì ra ngoài máy.

### 2.5. Nơi đặt code

- Code plugin nằm trong repo paper, ở thư mục `plugin/`.
- Repo plugin riêng là bản xuất, sinh bằng một script chép file của `plugin/`, các module `qcd` cần dùng và model gọn sang.
- Như vậy chỉ có một nguồn code, và `code_dirty` (§12) phủ được code plugin.

### 2.6. Điểm phải kiểm ở spike B1

Đây là code bỏ đi. User chạy một phiên Claude Code khoảng 10 phút theo kịch bản Claude soạn. Spike kiểm:
1. Lệnh hook viết dạng chuỗi (qua Git Bash) hay dạng exec (`args`), và tìm `python` thế nào trên Windows (có thể gặp lệnh giả của Microsoft Store).
2. Độ trễ của một tool call trên trọn đường gọi: shell, khởi động Python, nạp model gọn, tính một step, ghi state.
3. `continue: false` trong `PostToolUse` có dừng agent không; `systemMessage` có hiện cho user không.
4. Payload thật của Bash (đạt và lỗi), Edit, Write, Read, Grep, tool call song song và subagent. Payload được lưu làm test mẫu cho B4.

## 3. RQ4 — nội dung của amendment 5

Amendment 5 được commit **trước** khi tải dữ liệu TB2. Tới lúc viết thiết kế này, Claude mới đọc qua API Hugging Face danh sách file và tên task, chưa mở file `reward.txt` nào. Amendment ghi rõ điều đó.

### 3.1. Dữ liệu

- Nguồn: `harborframework/terminal-bench-2-leaderboard` (Apache-2.0), revision `572b2614be2c0cb2527e14f5b1e4026f1072e6c1`, thư mục `submissions/terminal-bench/2.0/ClaudeCode__GLM-4.7/2026-02-06__13-08-08/` (445 thư mục trial, 89 task, kèm `config.json` và `result.json` của cả job).
  - Đây là bài nộp duy nhất chạy bằng harness Claude Code trong 75 bài nộp. Model bên dưới là GLM-4.7.
- Chỉ tải `config.json` và `result.json` của job, cùng với các file sau của từng trial: session `.jsonl`, `result.json`, `config.json`, `exception.txt`, `verifier/reward.txt`.
- **Phân loại trial:**
  - S: `reward = 1`.
  - F: `reward = 0`, kể cả trial hết giờ.
  - Bị loại: thiếu `.jsonl` hoặc `reward`, không parse được, hoặc 0 tool call ở luồng chính. Data card đếm từng lý do loại.
- **Run và step:**
  - Mỗi trial là một run.
  - Step là tool call ở luồng chính theo thứ tự trong JSONL.
  - Đếm và báo cáo số tool call trong subagent bị bỏ (S7) và số trial có hơn một prompt thật của người dùng.

### 3.2. Model

- M1 train lại trên CodeTraceBench, cùng quần thể train như bài chính (S ∪ F⁺), bỏ mọi run thuộc 89 task của TB2.
  - Theo API Hugging Face, 88 trong 89 task này có trong phần TB của CodeTraceBench.
- Tune bằng cùng lưới, cùng ngân sách (mặc định + 29) và cùng mục tiêu như P3, CV trên 5 fold (fold = sha256(task_name) mod 5) của phần dữ liệu còn lại.
  - Khác P3 ở chỗ: P3 tune trong 3 fold train của từng outer fold. Plan chốt chi tiết sau khi đọc `p3.tune_block`.
- Train 5 seed (0–4). Plugin đóng gói model seed 0.

### 3.3. Hiệu chỉnh và test trên TB2 (S3)

- fold_TB2 = sha256(task_name) mod 5. Lượt j: test là fold j; hiệu chỉnh dùng 4 fold còn lại, mỗi task có trial S lấy đúng 1 trial, rút theo seed. Xoay đủ 5 lượt.
- Ngưỡng là split conformal trên max W_k của run, cùng code với bài chính, ở α ∈ {0,05; 0,1}.
  - Nếu tập hiệu chỉnh quá nhỏ cho một mức α thì h = +∞, và báo đúng như vậy. Không đổi cách chia sau khi đã thấy số.
- Ngưỡng đóng gói vào plugin hiệu chỉnh trên **mọi** task TB2 có trial S (seed 0), cho cả hai mức α.

### 3.4. Metric và kiểm định

- **Chính:**
  - PFA theo trọng số task trên trial S, kèm PFA theo run;
  - tỷ lệ báo động trên trial F. Số này đọc là tỷ lệ báo động trên run có kết cục thất bại; TB2 không có τ, nên không gọi là "phát hiện" theo nghĩa của RQ2.
- **Mô tả:**
  - vị trí báo động đầu tiên a/T trên trial F;
  - kỳ vọng tham chiếu 1 − r/(n+1) theo lượt.
- **B0 (S4):** hiệu chỉnh và đo cùng cách, chỉ mô tả.
- **Cách báo:** trung bình 5 seed, CI 95% bootstrap theo cụm task, dùng lại `qcd/metrics.py`.
- **Kiểm định duy nhất:** hoán vị đổi dấu ở mức task cho hiệu tỷ lệ báo động trên F giữa M1 và B0, ở α = 0,1. Mọi số khác chỉ mô tả.

### 3.5. Độ trễ (phần đã pre-register của RQ4; S5)

- Phát lại từng tool call qua đúng lệnh hook mà Claude Code dùng (dạng do spike chọn): một tiến trình mỗi call, chạy tuần tự, state đặt trong thư mục tạm. Bấm giờ từ bên ngoài, tính từ lúc khởi chạy tới lúc thoát.
- Báo p50/p95/p99 mỗi tool call, gộp và theo loại tool, đối chiếu ngân sách p95 ≤ 200 ms. Hook tự ghi thời gian từng phần: khởi động, nạp model, feature, chấm điểm, state.
- **Chế độ warn** chạy trên mọi tool call; đây là số chính. **observe và strict** chạy trên 1 trial mỗi task (trial rút ở seed 0), chỉ mô tả.
- Ghi điều kiện máy như E2.

### 3.6. Điểm dừng

1. **B1:** p95 của trọn đường gọi cho một step > 200 ms → dừng, hỏi user: chuyển sang hook bất đồng bộ hay bớt feature. Không nới ngân sách khi chưa hỏi.
2. **B4:** feature tính từ payload hook lệch feature tính khi phát lại → lỗi code. Sửa trước mọi run RQ4.
3. **B3:** không lượt nào có ngưỡng hữu hạn ở α = 0,1 → phần PFA không làm được. Chỉ báo độ trễ và hỏi user.
4. **B3:** ước tính thời gian phát lại (số tool call × khoảng 0,2 s) > 6 giờ → hỏi user trước khi chạy.

## 4. Các bước

| Bước | Việc | Đầu ra kiểm chứng | Phụ thuộc |
|---|---|---|---|
| B0 | Ghi #26; cập nhật trạng thái ở CLAUDE.md §0 và plan tổng thể (v1 tạm dừng, P5 đi trước) | commit | — |
| B1 | Spike (mục 2.6); ⏸ user chạy phiên khoảng 10 phút | `spike.md`, payload mẫu. Điểm dừng 1 | B0 |
| B2 | Amendment 5: viết, review 3 vòng, ⏸ user duyệt, commit chốt | commit, ghi quyết định mới | B1 |
| B3 | Tải tập con TB2, checksum, data card, đếm (không chạy detector) | data card. Điểm dừng 3, 4 | B2 |
| B4 | `qcd/claude_code.py` (TDD), test mẫu, test đối chiếu hook với phát lại | test pass. Điểm dừng 2 | B1, B3 |
| B5 | Tune và train M1 bỏ task TB2 (5 seed); `qcd/scorer.py` và test khớp điểm | `results/p5-train/…` | B2 |
| B6 | `plugin/`: hook, khóa, 3 chế độ, fail-open, `userConfig`, `/qcd-status`, README, script xuất (TDD); code review trước khi chạy | test pass, báo cáo review | B4, B5 |
| B7 | Run RQ4: PFA, báo động, độ trễ | `results/p5-rq4/…`, `results/rq4-latency/…` | B6 |
| B8 | Báo cáo số liệu, review 3 vòng, ⏸ user duyệt số | `report.md`, ghi quyết định mới | B7 |
| B9 | ⏸ Cài qua marketplace (repo private) trên máy user, thử 3 chế độ | log cài đặt | B6 |
| B10 | ⏸ Bước riêng: mở repo public, nộp form tại https://claude.ai/directory/manage (cần gói claude.ai trả phí) | xác nhận đã nộp | B8, B9 |

Sau B8: lập plan riêng cho bản thảo v2 (thêm RQ4) và việc quay lại v1 từ Task 17 bước 3.

## 5. Chi phí ước lượng (thô)

- **Ổ D:** khoảng 0,5 GB. Một trial khoảng 1 MB theo kích thước file trên API; con số này chưa đo trên toàn tập.
- **CPU:**
  - tune và train: khoảng 30–60 phút. T1 của P4 tune 6 biến thể trong 31 phút;
  - đánh giá PFA: vài phút;
  - phát lại đo độ trễ: số tool call × khoảng 0,2 s, biết sau B3.
- **Công sức của user:** phiên spike khoảng 10 phút; duyệt ở B1, B2, B8, B9, B10.

## 6. Pre-mortem

- **Rủi ro cao nhất: độ trễ.** Trên Windows, khởi động Git Bash cộng Python đã gần ngân sách trước khi tính bất cứ gì; riêng Python đã có p95 115,9 ms ở P0. B1 nằm ngay đầu để phủ quyết sớm, trước khi đầu tư vào B3–B7.
- **Rủi ro thứ hai: payload thật khác JSONL**, làm feature khi phát lại lệch feature khi chạy thật. B4 chặn rủi ro này bằng test đối chiếu trước khi có run nào.
- **Rủi ro thứ ba: quá ít task có trial S** để hiệu chỉnh. Cách chia 5 lượt dùng 4/5 số task cho hiệu chỉnh; điểm dừng 3 xử lý trường hợp xấu nhất.

## 7. Giới hạn ghi sẵn

- PFA của RQ4 chỉ đúng cho quần thể "Claude Code + GLM-4.7 + task TB2".
  - Không có đảm bảo cho phiên dùng thật: model khác (Claude) và loại task khác (repo của user). RQ3 của bài đã cho thấy ngưỡng chuyển sang scaffold khác làm PFA vượt α.
  - Log phiên dùng thật không có nhãn đạt/không đạt nên không kiểm được PFA.
  - README và bài phải ghi rõ điều này.
- Tỷ lệ báo động trên F đo theo kết cục cả run, không đo theo τ.
- Model đóng gói khác các model đã đánh giá ở RQ1–RQ3. Số của RQ1–RQ3 thuộc các model theo outer fold.
- Bỏ tool call trong subagent; không có lời agent (S1); chỉ thử trên Windows.

## 8. Kết quả tự review 3 vòng (CLAUDE.md §6)

User yêu cầu tự review và phản biện sau phần 1. Các sửa S1–S8 được user duyệt ngày 2026-10-26.

### Vòng 1 — Đúng/sai, có bằng chứng

1. **Lint:** đọc đoạn code trong tham số của edit (`qcd/features.py`, `Tracker._aedit` gọi `lint_counts(o.new, fragment)`), không đọc đĩa. Vậy hook và phát lại dùng chung dữ liệu.
2. **Lời agent:** `Step.message` được `r_overlap_msg` dùng. Payload hook không có trường này (tài liệu hooks), nên phải sửa: S1.
3. **Exit code:** feature lỗi ưu tiên exit code (`_exit`), còn payload Claude Code chỉ có chuỗi `error`. Chưa kiểm, nên đưa vào spike (mục 2.6, điểm 4).
4. **Số đo P0 và M1:** khớp `results/p0-latency/20261020-164652_seed0`; kích thước và số cây của `m1_outer0_seed0.json` khớp file và `params.json` của P3.
5. **Trùng task 88/89:** đối chiếu `runs.parquet` (cột `task_name`, bench TB, 236 task) với danh sách thư mục trial trên API.
6. **Nguồn số liệu:** thiết kế chưa có số của P5. Mọi số là số đo thật của P0/P3/E2 hoặc metadata API.

### Vòng 2 — Thẩm định thiết kế

1. Chia TB2 làm hai nửa sẽ phí dữ liệu hiệu chỉnh → đổi sang 5 lượt xoay vòng (S3).
2. RQ4 ban đầu chỉ có M1, trong khi M1 không phân biệt được với B0 ở RQ2 → thêm B0 dạng mô tả (S4), theo CLAUDE.md §3.
3. Các ẩn số (thời gian khởi động shell, `continue: false`, dạng payload, cách tìm Python) được dồn vào spike B1, đặt trước mọi bước đắt.
4. Khớp #0, #7, #9. Lựa chọn "dừng v1" đảo thứ tự ở #21 và #24, nên ghi #26 (B0). Bước nộp form cần gói trả phí, cần đối chiếu với #7 ở B10.
5. Có phương án đơn giản hơn (đóng gói B0 thay M1), nhưng #0 chọn mô hình được train, nên không đổi.

### Vòng 3 — Phản biện

1. **Câu khó nhất:** ngưỡng hiệu chỉnh trên GLM-4.7 giải task TB2 thì PFA còn đúng với người dùng Claude trên repo của họ không? Không. Đây là giới hạn chính (mục 7, S7).
2. **Tỷ lệ báo động trên F có phải phát hiện thay đổi không?** Không, vì không có τ. Số này cùng tính chất với X5, nên đặt tên và cách đọc riêng (mục 3.4).
3. **Model đóng gói khác model của RQ1–RQ3:** RQ4 đánh giá đúng model đóng gói (mục 7).
4. **Trường hợp biên:**
   - subagent bị bỏ: đếm và báo (S7);
   - tool call song song: khóa file, độ trễ chờ khóa được tính vào số đo;
   - hook lỗi: fail-open (S2);
   - token của prompt lưu trong state trên máy (mục 2.4).
5. **Nghe xuôi nhưng chưa có bằng chứng:**
   - "hook đồng bộ kịp 200 ms": chỉ spike trả lời được (điểm dừng 1);
   - "strict không tốn thêm": chỉ đúng nếu `continue: false` chạy được (mục 2.3).

### Giới hạn còn lại

Các mục ở phần 7, cùng các điểm phụ thuộc kết quả spike (mục 2.6).
