# Plan nghiên cứu tổng thể — QCD giám sát chất lượng code của coding agent ở tầng harness

- **Ngày lập:** 2026-10-20
- **Trạng thái:** **BỊ THAY BỞI** `plans/2026-10-20-research-plan-codetracebench.md` (decisions #10: dataset chính chuyển từ SWE-chat sang CodeTraceBench). Giữ lại để truy vết, không dùng để thực thi.
- **Căn cứ:**
  - Sổ quyết định `docs/2026-10-19-advisor-decisions/decisions.md` (#0–#9).
  - Khảo cứu `docs/2026-10-19-qcd-related-work/related-work.md`.
  - Khảo sát khả thi `docs/2026-10-20-data-baseline-feasibility/notes.md`.
- **Quy ước:**
  - Số liệu lấy từ paper hay dataset card ghi "theo tác giả" hoặc "theo card".
  - Con số ghi "minh họa" là ví dụ chưa đo, không phải số liệu.
  - Mọi ước lượng chi phí là ước lượng thô, cập nhật sau P0.

---

## 1. Mục tiêu và tiêu chí nghiệm thu (Definition of Done)

**Mục tiêu.** Xây dựng và đánh giá một detector QCD nhẹ, không gọi LLM khi chạy, giám sát chất lượng code do coding agent sinh ra ở tầng harness (#0, #2, #3, #8). Đầu ra cuối cùng:
- Một paper tạp chí SE: bản tiếng Việt trước, bản tiếng Anh sau (#4, #5).
- Preprint arXiv khi có kết quả chính (#6).
- Một Claude Code plugin phát hành qua marketplace (#0).

**Tiêu chí nghiệm thu toàn dự án:**

| ID | Tiêu chí | Kiểm chứng bằng |
|---|---|---|
| DoD-1 | Pre-registration gồm 2 phần. **Phần A** (định nghĩa dữ liệu: cách tách run, danh sách đuôi file code, ánh xạ nhãn, bộ lọc, cách chia fold) commit trong P0, ngay sau khi xem cấu trúc dữ liệu và trước khi đếm G1. **Phần B** (metric, α, n, seed, kiểm định, ngân sách độ trễ, cấu hình baseline, thủ tục tune) commit cuối P2, trước khi có bất kỳ kết quả nào trên tập test. | Thứ tự commit trong `git log`: Phần A trước commit đầu tiên của P1; Phần B trước commit kết quả test đầu tiên. |
| DoD-2 | RQ1–RQ4 đều có kết quả từ run thật, lưu đúng cấu trúc §12. | Mỗi số trong bản thảo trỏ tới `results/<thi-nghiem>/YYYYMMDD-HHMMSS_seedN/` có `params.json`, `table.csv`, `env.txt`. |
| DoD-3 | Mọi baseline được tune bằng cùng thủ tục (inner CV) với cùng ngân sách, và đặt ngưỡng bằng cùng thủ tục conformal. Dubey chạy bằng code gốc + adapter. FSM tự cài đã đối chiếu số công bố. | Bảng cấu hình tune trong pre-registration. Ghi chú mức khớp của FSM. Ghi rõ phần bỏ của Dubey (kênh token log-prob). |
| DoD-4 | Plugin cài được bằng `/plugin marketplace add` + `/plugin install`, chạy được trên máy user (Windows) ở 3 chế độ observe/warn/strict. Có báo cáo độ trễ p50/p95/p99 (đạt hay không đạt ngân sách p95 ≤ 200 ms đều báo cáo). Đã nộp form marketplace chính thức. | Log cài đặt; `results/rq4-latency/...`; ảnh chụp xác nhận đã nộp form. Việc được chấp nhận vào marketplace không thuộc DoD vì do Anthropic quyết định. |
| DoD-5 | Bản thảo tiếng Việt đủ các chương theo §2, đã qua review 3 vòng (§6) và một lượt `academic-paper-reviewer`. Có bản tiếng Anh. Đã đăng preprint arXiv sau khi kiểm tra chính sách preprint của tạp chí đích. | File bản thảo; báo cáo review; link arXiv. |
| DoD-6 | Reproduce được: script tải dữ liệu có checksum và revision snapshot; test pipeline dữ liệu pass; README hướng dẫn chạy lại. | Chạy lại script và test trên máy sạch hoặc môi trường mới. |

**Không thuộc DoD:** "mô hình đề xuất thắng baseline". Kết quả âm tính vẫn được báo cáo (CLAUDE.md §3, §4).

---

## 2. Giả định và ẩn số

| ID | Giả định / ẩn số | Ảnh hưởng nếu sai | Giải quyết ở đâu, bằng gì | Dự phòng |
|---|---|---|---|---|
| A1 | Tách được ranh giới run và nhận diện được interrupt (`[Request interrupted by user]`, theo Appendix B.3 của SWE-chat) trong bảng `conversations`. | Mất đơn vị giám sát và nhãn interrupt. | P0: kiểm cột `turn_type`/`role` và chuỗi interrupt. | Đọc `transcripts/{session_id}.jsonl` thô. |
| A2 | Đủ run có nhãn sau khi lọc (G1). | RQ1/RQ2 thiếu power thống kê. | P0-G1. | Hạ ngưỡng xuống ≥ 3 tool call, hoặc dùng nhãn rộng làm chính → **hỏi user**. |
| A3 | Tỷ lệ run sinh code có sửa file Python đủ lớn (G2). | Kênh artifact thiếu dữ liệu. | P0-G2. | RQ1 chuyển sang nebius (100% Python); SWE-chat dùng cho RQ2/RQ4 → **hỏi user**. |
| A4 | Replay được Edit/Write từ `tool_input_json` (G3). | Không tính được Δ vi phạm ruff. | P0-G3. | Chỉ tính vi phạm trên nội dung sau edit, không có delta. |
| A5 | Output chạy test vẫn giữ dòng tổng kết sau khi bị cắt ở 10KB (G4). | Thiếu feature về test. | P0-G4. | Đánh dấu feature test là "một phần"; dựa vào exit code. |
| A6 | Các run trong cùng harness exchangeable — điều kiện để đảm bảo conformal đúng. | Mất đảm bảo PFA. | P3/P4: đo PFA trên run tốt held-out; thêm cách chia theo thời gian (SWE-chat là living dataset). | Báo cáo vi phạm; hiệu chỉnh trên cửa sổ thời gian gần nhất. |
| A7 | Nhãn pushback đủ tin. Độ chính xác nhị phân khoảng 0,69–0,83 tùy model, theo Baumann et al., Table 8; model thật sự được dùng cần xác minh. | Nhiễu nhãn. | Chấp nhận; phân tích độ nhạy nhãn chặt/rộng và theo loại pushback (P4). | Nhãn khách quan code survival nếu P0 cho thấy khả thi. |
| A8 | Code của Dubey chạy được khi bỏ kênh token log-prob. | Mất baseline gốc. | P2. | Cài lại theo mô tả và ghi rõ (CLAUDE.md §3). |
| A9 | FSM tự cài khớp số công bố trên SWE-agent (theo tác giả: F1 0,904; ngưỡng cycle-rate 0,778 — số đọc qua tóm tắt web, **chưa xác minh trên full text**). | Baseline bị nghi là cài sai. | P2: đối chiếu trên cùng dataset nếu xác định được dataset họ dùng. | Báo cáo mức lệch; ghi limitation. |
| A10 | Ngân sách độ trễ khả thi, gồm thời gian khởi động Python và chạy ruff. | Plugin vượt ngân sách. | P0 đo lần đầu; P5 đo lại. | Chọn feature theo ngân sách: bỏ dần feature đắt nhất, đo lại. |
| A11 | Oracle hồi quy B khả thi (dung lượng Docker image SWE-rebench, thời gian chạy test). | Không có τ khách quan → EDD theo τ thật không đo được. | P0: đo 1 image, time-box 2 buổi. | Không làm B; ghi EDD là giới hạn của paper. |
| A12 | Điều khoản dữ liệu cho phép dùng và phát hành model. | Rủi ro pháp lý khi phát hành plugin. | P0 đọc điều khoản: SWE-chat ODC-BY + điều kiện gated; nebius CC-BY-4.0; SWE-smith MIT. Riêng Llama 3.1 License của `nebius/SWE-agent-trajectories` có thể ràng buộc model huấn luyện trên output Llama — **cần xác minh**. | Model phát hành trong plugin chỉ train trên SWE-chat; dữ liệu Llama chỉ dùng để đánh giá RQ3. |
| A13 | Hook chạy ổn trên Windows. | Plugin không chạy trên máy user. | P5: spike sớm, có thể làm song song ngay sau P2. | Hướng dẫn cài riêng cho Windows. |
| A14 | Ghim được snapshot SWE-chat (HF revision). | Không reproduce được. | P0. | Lưu checksum và ngày tải. |
| A15 | Xử lý được tool call của subagent (bảng `conversations_subagents`) và tool call song song trong cùng một message. Chưa rõ hook có bắt tool call của subagent không. | Thứ tự step sai; feature lệch giữa offline và plugin. | P0: xem dữ liệu; P5: kiểm hành vi hook. | Bỏ step của subagent ở cả offline và plugin; sắp xếp step theo timestamp. |
| U1 | Tạp chí cụ thể (Q5). | Định dạng, độ dài bài. | Sau P4. | — |

---

## 3. Phương án đã cân nhắc

| Vấn đề | Phương án | Chọn | Lý do / quyết định |
|---|---|---|---|
| Trọng tâm đóng góp | (a) học phân phối tín hiệu; (b) thích nghi theo agent/repo; (c) ràng buộc realtime của harness | (c) | #0 |
| Nguồn nhãn τ | LLM gán + người kiểm; nhãn có sẵn + "báo trước người"; nhãn vàng Failure-as-a-Process; oracle hồi quy B | Nhãn có sẵn + "báo trước người"; B quyết sau P0 | LLM và người bị loại do #7. Nhãn vàng không có trajectory gốc. → #9 |
| Dataset chính | SWE-chat; nebius (100% Python, có `resolved`) | SWE-chat | Ưu tiên tái sử dụng dataset của paper tham khảo; trùng harness đích của plugin. → #9 |
| Đơn vị giám sát | Run (lượt tự chủ); cả session | Run | Nhãn rõ; khớp với hook `UserPromptSubmit`. → #9 |
| Đo EDD | Run ghép; oracle B; không đo | Đo qua B nếu khả thi | Run ghép làm lộ điểm ghép qua kênh bám-yêu-cầu. → #9 |
| Scorer | GBDT xuất JSON; logistic regression; GRU nhỏ; one-class | GBDT, LR làm biến thể | Phi tuyến, chịu được feature thiếu, suy luận Python thuần. GRU cần numpy/torch khi suy luận và lợi ích chưa rõ (YAGNI). One-class trùng hướng Dubey nên chỉ làm baseline. → #8 |
| Ngưỡng | Quantile thực nghiệm; hiệu chỉnh conformal; e-detector | Conformal | Có đảm bảo với mẫu hữu hạn. E-detector có lý thuyết mạnh hơn nhưng phức tạp, chưa cần. → #8 |
| Kênh artifact | ruff E/F/S, chỉ Python; semgrep + type check; thêm JS/TS | ruff, chỉ Python | Nhanh và đã cài sẵn. Type check cần môi trường từng repo. → #3, đã điều chỉnh |

---

## 4. Các bước có checkpoint

Thứ tự phụ thuộc: **P0 → P1 → P2 → P3 → P4 → P6 → P7**. P5 chạy song song: bắt đầu sau P2 (cần bộ tính feature), cần P3 (model JSON), và hội vào P6.

Bước rẻ đặt trước, có quyền phủ quyết bước đắt: P0 (thăm dò) phủ quyết toàn bộ pipeline; P3 có 2 điểm dừng trước khi vào P4.

### P0 — Thăm dò dữ liệu và môi trường (spike, code dùng xong bỏ)

- **Việc user làm trước:** đăng nhập Hugging Face; chấp nhận điều khoản SWE-chat; tự chạy `hf auth login` trong terminal (không dán token vào chat).
- **Việc chính:**
  1. Tải bảng `sessions` và vài shard của `conversations` vào D: (~2–3 GB). Ghi lại revision.
  2. Xem cấu trúc dữ liệu để trả lời A1, A4, A5, A14, A15. Sau đó **viết và commit pre-registration Phần A** (cách tách run, danh sách đuôi file code, ánh xạ nhãn, bộ lọc, cách chia fold) **trước khi đếm G1**. Quần thể chính chỉ gồm session của Claude Code (cột `agent`; theo tác giả Claude Code chiếm 85%). Đồng thời đếm số run của các agent khác để quyết có dùng chúng cho RQ3 hay không.
  3. Tính G1–G4. G1 ngoại suy từ tỷ lệ shard đã tải; nếu kết quả nằm trong ±20% quanh ngưỡng thì tải đủ bảng để đếm chính xác.
  4. Xem mẫu dữ liệu nebius (đã công khai).
  5. Đo thời gian khởi động Python và thời gian ruff chạy 1 file (A10).
  6. Tải 1 Docker image SWE-rebench, đo dung lượng và thời gian chạy test (A11, time-box 2 buổi).
  7. Đọc điều khoản dữ liệu (A12).
  8. Nếu user đã chấp nhận điều khoản AgentPack: xem schema để quyết vai trò AgentPack.
- **Ngưỡng go/no-go** (đặt trước, theo #9):
  - G1: ≥ 1.000 run sinh code mang nhãn xấu chặt và ≥ 3.000 run tốt, sau khi lọc ≥ 5 tool call.
  - G2: ≥ 30% run sinh code có sửa file Python.
  - G3: ≥ 90% lời gọi Edit/Write replay được.
  - G4: ≥ 80% output chạy test còn giữ dòng tổng kết.
- **Đầu ra:** `docs/<ngày>-p0-probe/report.md` gồm số liệu từng ngưỡng, độ trễ, kết quả đo B, điều khoản dữ liệu.
- **Checkpoint:**
  - Ghi quyết định #10: go/no-go; làm B hay không; vai trò AIDev và AgentPack.
  - Nếu không đạt ngưỡng nào: dừng, trình phương án dự phòng ở §2 cho user.
- **Skill:** `xlsx` để thống kê mô tả bảng (CLAUDE.md §8).

### P1 — Pipeline dữ liệu

- **Việc chính:**
  1. Script tải dữ liệu kèm checksum. `data/raw/` là junction trỏ sang D:, không commit.
  2. Adapter cho SWE-chat, OpenHands, SWE-agent → Step chuẩn.
  3. Tách run; gán nhãn chặt và nhãn rộng; lọc quần thể — đúng theo pre-registration Phần A.
  4. **Chống rò nhãn:** cắt run ngay trước sự kiện interrupt. Không feature nào được thấy sự kiện interrupt (kể cả trường `interrupted` trong kết quả tool), prompt kế tiếp, hay nhãn pushback.
  5. Chia 5-fold theo repo, cộng thêm một cách chia theo thời gian (cho A6).
  6. Data card thống kê.
- **Đầu ra:** dữ liệu đã xử lý (parquet trên D:); data card; test pipeline.
- **Checkpoint:**
  - Test pass: shape, NaN, leakage (không repo nào nằm ở hai fold; không step nào chứa sự kiện interrupt).
  - Số run khớp với P0; lệch quá 10% thì phải giải thích.
- **Skill:** `superpowers:test-driven-development`; `code-review` trước khi dùng dữ liệu.

### P2 — Feature, baseline, pre-registration

- **Việc chính:**
  1. Bộ tính feature 3 kênh, dùng chung cho offline và plugin; Δ vi phạm ruff tính bằng replay.
  2. Baseline:
     - luật cố định;
     - CUSUM cổ điển;
     - Dubey: code gốc + adapter, môi trường Python ≥ 3.13 riêng;
     - FSM: tự cài lại, đối chiếu số công bố.
  3. Viết và commit pre-registration Phần B.
- **Đầu ra:** module feature kèm test; baseline chạy được trên dữ liệu validation (inner CV); pre-registration Phần B đã commit.
- **Checkpoint:**
  - Pre-registration Phần B được commit trước P3 (DoD-1); user duyệt.
  - Có ghi chú mức khớp của FSM.
- **Skill:** `superpowers:brainstorming` trước khi chốt cấu hình baseline; `code-review`.

### P3 — Mô hình và hiệu chỉnh

- **Vai trò các fold** (chống rò dữ liệu giữa tune, hiệu chỉnh và test): với mỗi fold test k, fold (k+1) mod 5 làm tập hiệu chỉnh; 3 fold còn lại để train, tune hyperparameter bằng inner 3-fold CV theo repo. Tập hiệu chỉnh không tham gia train hay tune.
- **Việc chính:**
  1. Train GBDT và LR theo 5 fold × 5 seed.
  2. Xuất JSON, kèm test parity: suy luận bằng Python thuần phải khớp LightGBM với sai số ≤ 1e-6.
  3. Chạy CUSUM; hiệu chỉnh ngưỡng conformal. Điều kiện để ngưỡng hữu hạn: n ≥ ⌈(1−α)/α⌉, tức n ≥ 19 khi α = 0,05 và n ≥ 9 khi α = 0,1.
  4. **Cùng một thủ tục hiệu chỉnh conformal, trên cùng tập hiệu chỉnh, áp dụng cho mọi baseline**, để so sánh ở cùng mức α.
  5. Kiểm PFA trên run tốt held-out, cùng harness.
- **Đầu ra:** model JSON và ngưỡng theo từng fold; `results/p3-sanity/...`.
- **Điểm dừng:**
  - (i) PFA thực nghiệm vượt α ra ngoài CI 95% trên held-out cùng harness → dừng, debug bằng `superpowers:systematic-debugging` trước khi đi tiếp.
  - (ii) Trên dữ liệu validation của inner CV, tỷ lệ phát hiện tại α = 0,1 không cao hơn baseline luật cố định → dừng, báo user, xem lại feature. Không tự đổi metric.

### P4 — Thực nghiệm chính RQ1–RQ3 (mốc "kết quả chính")

- **Việc chính** (chạy đúng theo pre-registration):
  - RQ1: ablation từng kênh.
  - RQ2: so với baseline.
  - RQ3: chuyển harness và quét n. Đích chuyển: nebius (OpenHands, SWE-agent). Nếu P0 cho thấy đủ run, thêm các agent khác ngoài Claude Code trong chính SWE-chat — **tùy chọn, user quyết ở #10**.
  - Phân tích độ nhạy: nhãn rộng; bỏ repo `entireio/cli`; cách chia theo thời gian; có/không chỉ số bước tuyệt đối; phân bố vị trí báo động (τ = 1).
  - Thống kê: bootstrap ghép cặp, McNemar, Holm. Vẽ hình bằng `dataviz`.
- **Đầu ra:** `results/rq1..rq3/...`; bảng và hình; ghi chú phân tích trong `docs/`.
- **Checkpoint:**
  - Mọi số trong bảng truy được về run gốc (`superpowers:verification-before-completion`).
  - Đạt mốc này thì bắt đầu chuẩn bị arXiv (#6).
- **Tùy chọn** (theo #10): oracle B; phân tích phụ AIDev.

### P5 — Plugin và RQ4

- **Việc chính:**
  1. Spike sớm: hook chạy trên Windows.
  2. Các hook `UserPromptSubmit`, `PostToolUse`, `PostToolUseFailure`, `PreToolUse`; 3 chế độ; skill `/qcd-status`; state lưu trong `${CLAUDE_PLUGIN_DATA}`.
  3. Đo độ trễ theo hai cách: replay run SWE-chat qua đường hook, và phiên dùng thật của user.
  4. Repo marketplace riêng; nộp form marketplace chính thức.
- **Đầu ra:** repo plugin với README có ghi nguồn dữ liệu; `results/rq4-latency/...`.
- **Checkpoint:**
  - Cài và chạy được trên máy user; báo cáo p95 so với ngân sách.
  - Nếu vượt ngân sách: chọn feature theo ngân sách. Không nới ngân sách khi chưa hỏi user.
- **Skill:** `superpowers-developing-for-claude-code:developing-claude-code-plugins`.

### P6 — Bản thảo tiếng Việt

- **Việc chính:**
  1. Lập outline bằng `academic-research-skills:academic-paper` (mode plan/outline).
  2. Viết từng chương: plan trước mỗi chương (§5), review 3 vòng (§6).
  3. Review toàn bài bằng `academic-paper-reviewer`.
  4. Chạy citation-check; user tự tra lại citation.
- **Đầu ra:** bản thảo tiếng Việt; báo cáo review.

### P7 — Bản tiếng Anh, arXiv, chọn tạp chí, nộp bài

- **Việc chính:**
  1. Dịch sang tiếng Anh; bổ sung glossary 2 ngôn ngữ.
  2. Kiểm chính sách preprint của tạp chí (Q5), rồi đăng arXiv.
  3. Chọn tạp chí; nộp bài.

---

## 5. Chi phí ước lượng và điểm dừng

**Tiền:** $0 API (#7). Không dùng dịch vụ trả phí.

**Ổ đĩa (D:, còn ~383 GB):**
- SWE-chat: P0 tải 2–3 GB; nếu cần đủ bảng thì tối đa 47 GB (tổng dataset theo card).
- nebius: 2,08 GB + 1,11 GB; SWE-smith: 4,22 GB (theo card).
- Docker image cho B: chưa biết, đo ở P0.

**CPU (máy user, ước lượng thô):**
- P1–P2 (tính feature): tỷ lệ thuận với số edit Python × thời gian ruff mỗi lần. Minh họa (chưa đo): 100.000 edit × 50 ms ≈ 1,4 giờ.
- P3: vài phút mỗi fold.
- P4: 5 fold × 5 seed × các cấu hình → vài giờ đến vài chục giờ.
- B: có thể tới hàng chục giờ → bắt buộc time-box.

**Công sức user:**
- Thủ tục Hugging Face.
- Duyệt tại các checkpoint: P0 (#10), pre-registration (P2), điểm dừng P3, mốc P4, từng chương ở P6.
- Viết và duyệt bản thảo.

**Điểm dừng và time-box:**
- P0 không đạt G1–G4 → dừng, trình phương án dự phòng.
- B: time-box 2 buổi ở P0; quá thì bỏ B.
- P3: hai điểm dừng (i) và (ii).
- P5: vượt ngân sách độ trễ → chọn feature theo ngân sách, không tự nới ngân sách.
- Kết quả âm tính ở P4 **không** phải điểm dừng; vẫn báo cáo.

---

## 6. Pre-mortem

Nguyên nhân có khả năng cao nhất khiến plan thất bại: **nhãn của SWE-chat không phản ánh chất lượng code.** Pushback và interrupt có thể chủ yếu đo việc agent hiểu sai ý user, hoặc sở thích phong cách của user. Khi đó detector học "phong cách user" chứ không học "code đang xấu đi", và reviewer tạp chí SE sẽ bác construct validity. Plan phòng điều này ở 5 chỗ:
- (i) #9 chỉ giữ run sinh code và dùng nhãn chặt.
- (ii) P0-G1 kiểm tra số lượng nhãn chặt trước khi đầu tư vào pipeline.
- (iii) P4 phân tích độ nhạy theo nhãn chặt/rộng và theo từng loại pushback.
- (iv) RQ3 dùng nhãn `resolved` khách quan trên nebius để kiểm chéo.
- (v) Dùng nhãn code survival hoặc oracle B nếu P0 cho thấy khả thi.

Nguyên nhân thứ hai: **bị preprint khác vượt trước**, vì lĩnh vực đang nóng. → #6: đăng arXiv ngay khi đạt mốc P4.

Nguyên nhân thứ ba: **chìm vào khâu kỹ thuật Docker/Windows.** → B có time-box; hook trên Windows có spike sớm ở P5.

Nguyên nhân thứ tư: **overclaim phần lý thuyết.** Đảm bảo PFA là hệ quả chuẩn của split conformal áp dụng lên thống kê max-CUSUM, không phải định lý mới. Bản thảo (P6) phải định vị đây là đóng góp kỹ thuật: hiệu chỉnh bằng cách đổi tập hiệu chỉnh, không cần train lại. Đồng thời nêu giới hạn: ngưỡng mặc định của plugin được hiệu chỉnh trên quần thể SWE-chat (người dùng sớm, repo công khai), nên áp dụng cho người dùng khác có thể bị lệch phân phối. Hiệu chỉnh cục bộ cho từng người dùng để ở future work.

---

## 7. Kết quả review 3 vòng (CLAUDE.md §6)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Kết quả | Bằng chứng |
|---|---|---|
| Số liệu khớp nguồn | Đạt | Dung lượng 47 / 2,08 / 1,11 / 4,22 GB khớp dataset card (notes §2–3). Ổ D: 383,6 GB do đo trên máy (notes §6). Accuracy nhị phân pushback 0,69–0,83 khớp Table 8 trong file PDF SWE-chat. Chuỗi `[Request interrupted by user]` khớp Appendix B.3. Tỷ lệ Claude Code 85% khớp footnote 2. Phép tính minh họa 100.000 × 50 ms = 1,39 giờ đã tính lại. |
| Citation | Một phần | Số liệu FSM (A9) chỉ đọc qua tóm tắt web → **đã sửa**: đánh dấu "chưa xác minh trên full text". Mọi arXiv ID ngoài 3 PDF trong `paper/` vẫn ở trạng thái chưa xác minh (CLAUDE.md §1). |
| Công thức / logic | **Đã sửa** | Thiếu điều kiện để ngưỡng conformal hữu hạn → đã bổ sung n ≥ ⌈(1−α)/α⌉ (19 khi α = 0,05; 9 khi α = 0,1). Đã kiểm lại: dải n {20, …, 500} của #8 thỏa điều kiện. |
| Phân biệt số đo và số minh họa | Đạt | Plan chưa có số liệu thực nghiệm. Con số duy nhất không phải số đo được gắn nhãn "minh họa". |

### Vòng 2 — Thẩm định ý tưởng và thiết kế

| Mục kiểm | Phát hiện | Xử lý |
|---|---|---|
| Có phương án đơn giản hơn không | Luật cố định có thể đã đủ tốt. | Đã có sẵn trong plan: điểm dừng P3 (ii) so trực tiếp với baseline luật cố định. |
| Đủ 6 phần theo §5 | Đủ (§1–§6). | — |
| Ẩn số còn lọt xuống bước thực thi | Định nghĩa dữ liệu (đuôi file code, ánh xạ nhãn, bộ lọc) được dùng ở P0/P1 nhưng lại chỉ chốt ở pre-registration P2. | **Đã sửa:** tách pre-registration thành Phần A (trong P0, trước khi đếm G1) và Phần B (cuối P2). |
| Rò dữ liệu giữa tune, hiệu chỉnh và test | Chưa nói rõ vai trò từng fold. | **Đã sửa:** fold test k; fold (k+1) mod 5 để hiệu chỉnh; 3 fold còn lại train với inner CV. |
| Rò nhãn | Trường `interrupted` và sự kiện interrupt có thể lọt vào feature. | **Đã sửa:** P1 cắt run trước interrupt; có test leakage. |
| So sánh không cùng điều kiện | Baseline có thể được đặt ngưỡng theo cách khác. | **Đã sửa:** cùng thủ tục conformal, cùng tập hiệu chỉnh cho mọi phương pháp (P3, DoD-3). |
| Nhất quán với các quyết định | Khớp #0, #3, #5, #6, #7, #8, #9. | Thêm "chỉ session Claude Code" — là làm rõ #9 (harness Claude Code), không phải quyết định mới. Dùng agent khác cho RQ3 là phần mới → để tùy chọn, user quyết ở #10. |

### Vòng 3 — Phản biện (devil's advocate)

1. **Câu hỏi khó nhất của hội đồng/reviewer:** "Nhãn pushback đo sự hài lòng của user chứ không đo chất lượng code; bài toán thật ra là phân loại tuần tự chứ đâu phải QCD?"
   - Plan trả lời được một phần: nhãn chặt; chỉ giữ run sinh code; ablation kênh artifact; nhãn `resolved` khách quan ở RQ3; báo cáo phân bố vị trí báo động.
   - Giới hạn còn lại: EDD theo τ thật không đo được nếu không làm B. Phải ghi rõ trong paper.
2. **Giả định chưa kiểm chứng / edge case:**
   - Tool call của subagent và tool call song song → **đã thêm A15**.
   - Run ngắn hơn 5 tool call bị loại khỏi hiệu chỉnh, nhưng plugin vẫn chạy trên các run này. Với run ngắn, max-CUSUM lấy trên ít bước hơn nên tỷ lệ báo động giả thấp hơn — sai lệch theo hướng an toàn. Cần nêu trong bản thảo.
   - SWE-chat là living dataset, model của Claude thay đổi theo thời gian → đã có A6 và cách chia theo thời gian.
3. **Mâu thuẫn với chương khác:** chưa có chương nào để đối chiếu.
4. **Chỗ "nghe xuôi tai nhưng chưa có bằng chứng":**
   - "Khởi động process khiến phải suy luận bằng Python thuần" → kiểm ở P0 (A10).
   - "Ruff đủ nhanh" → kiểm ở P0 (A10).
   - "SWE-chat trùng harness đích" → chỉ đúng với phần dữ liệu Claude Code → đã thêm bộ lọc theo cột `agent`.
   - Đảm bảo conformal là kết quả chuẩn → **đã thêm** nguyên nhân thứ tư vào pre-mortem để tránh overclaim.

### Giới hạn còn lại sau review

- Mọi điều kiện về dữ liệu (A1–A5, A15) chỉ chốt được sau P0.
- EDD theo τ thật phụ thuộc B.
- Nhãn pushback do LLM gán vẫn là nhãn yếu.
- Mọi citation ngoài 3 PDF gốc vẫn chưa được user xác minh.
