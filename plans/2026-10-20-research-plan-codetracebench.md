# Plan nghiên cứu tổng thể (v2) — Phát hiện online bước lỗi của coding agent bằng QCD nhẹ, trên CodeTraceBench

- **Ngày lập:** 2026-10-20
- **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-20.
  - P0 xong: GO, quyết định #11, `docs/2026-10-20-p0-probe/report.md`. P1 xong (#12).
  - Thiết kế P2 duyệt ngày 2026-10-21: quyết định #13, `docs/2026-10-21-p2-design/`.
  - Thiết kế P3 duyệt ngày 2026-10-21: quyết định #16, `docs/2026-10-21-p3-design/`, kèm amendment 1 của Phần B.
  - P3 chạy xong ngày 2026-10-22. Không điểm dừng nào kích hoạt theo thủ tục (điểm dừng (i) xét seed 0); seed 1 và 2 có kích hoạt ở một ô, xem mục P3.
  - Thiết kế P4 duyệt ngày 2026-10-22: quyết định #18, `docs/2026-10-22-p4-design/`, kèm amendment 2 của Phần B. Sửa dòng A20 theo #18.
  - Chuẩn bị arXiv v1: thiết kế ngày 2026-10-23, quyết định #21, `docs/2026-10-22-arxiv-prep/design.md`. Bản v1 gồm RQ1–RQ3, viết tiếng Việt trước, và đi trước P5 cũng như trước bản tiếng Anh đầy đủ của P7. Plan thực thi `plans/2026-10-23-arxiv-v1.md` (duyệt 2026-10-23, thực thi native) gồm cả P6 cho phạm vi RQ1–RQ3.
  - Sửa sau P0: dòng FaaP của RQ2 (P4).
  - Sửa sau thiết kế P2 (#13): A14; mục P2, P3; RQ2 (dòng CodeTracer, B0); RQ3; kiểm định.
  - P5: thiết kế duyệt 2026-10-26 (#26), `docs/2026-10-26-p5-design/design.md`; plan `plans/2026-10-26-p5-plugin-rq4.md`. P5 làm trước arXiv v1.
- **Thay thế:** `plans/2026-10-20-research-plan.md` (v1, dùng SWE-chat) — theo decisions #10.
- **Căn cứ:**
  - Sổ quyết định `docs/2026-10-19-advisor-decisions/decisions.md` (#0–#10).
  - Khảo sát dataset `docs/2026-10-20-dataset-survey/survey.md`.
  - Khảo cứu `docs/2026-10-19-qcd-related-work/related-work.md`.
  - Khảo sát khả thi `docs/2026-10-20-data-baseline-feasibility/notes.md`.
- **Quy ước:**
  - Số liệu lấy từ paper hay dataset card ghi "theo tác giả" hoặc "theo card".
  - Con số ghi "minh họa" là ví dụ chưa đo, không phải số liệu.
  - Mọi ước lượng chi phí là ước lượng thô, cập nhật sau P0.

---

## 1. Mục tiêu và tiêu chí nghiệm thu (Definition of Done)

**Mục tiêu.** Xây dựng và đánh giá một detector QCD nhẹ, không gọi LLM khi chạy (#0, #3, #8). Detector được train và đánh giá trên CodeTraceBench (#10) — dataset coding có nhãn bước lỗi do người gán.

Câu hỏi đặt ra là câu bài gốc CodeTracer **chưa trả lời**. CodeTracer định vị lỗi **offline** bằng LLM; paper này hỏi:
- Phát hiện **online**, chỉ nhìn phần run đã diễn ra, thì báo được sớm đến đâu so với bước lỗi?
- Có giữ được xác suất báo động giả trên run thành công ≤ α không?
- Chi phí CPU mỗi step là bao nhiêu?
- Chuyển giữa các scaffold chỉ bằng hiệu chỉnh lại có được không?

**Đầu ra:**
- Paper tạp chí SE: bản tiếng Việt trước, bản tiếng Anh sau (#4, #5).
- Preprint arXiv khi có kết quả chính (#6).
- Claude Code plugin phát hành qua marketplace (#0).

**Tiêu chí nghiệm thu toàn dự án:**

| ID | Tiêu chí | Kiểm chứng bằng |
|---|---|---|
| DoD-1 | Pre-registration gồm 2 phần. **Phần A** (định nghĩa τ, quần thể "khỏe", bộ lọc, cách chia fold, split test) commit trong P0, ngay sau khi xem cấu trúc dữ liệu và **trước khi đếm** G1–G4. **Phần B** (metric, α, n, seed, kiểm định, ngân sách độ trễ, cấu hình và thủ tục tune baseline, định nghĩa metric định vị so với CodeTracer) commit cuối P2, trước khi có bất kỳ kết quả nào trên tập test. | Thứ tự commit trong `git log`. |
| DoD-2 | RQ1–RQ4 đều có kết quả từ run thật, lưu đúng cấu trúc §12. | Mỗi số trong bản thảo trỏ tới `results/<thi-nghiem>/YYYYMMDD-HHMMSS_seedN/` có `params.json`, `table.csv`, `env.txt`. |
| DoD-3 | Mọi baseline tune bằng cùng thủ tục (inner CV) với cùng ngân sách, và đặt ngưỡng bằng cùng thủ tục conformal. Dubey chạy bằng code gốc + adapter (bỏ kênh token log-prob). FSM tự cài đã validate trên mẫu `nebius/SWE-agent-trajectories` so với số công bố. Số LLM đã công bố (CodeTracer, monitor của Failure-as-a-Process) được trích "theo tác giả" và nêu rõ khác biệt thiết lập. | Bảng cấu hình trong Phần B; ghi chú mức khớp của FSM; bảng so sánh có cột "thiết lập". |
| DoD-4 | Plugin cài được bằng `/plugin marketplace add` + `/plugin install`, chạy trên máy user (Windows) ở 3 chế độ observe/warn/strict. Có báo cáo độ trễ p50/p95/p99 (đạt hay không đạt ngân sách p95 ≤ 200 ms đều báo cáo). Đã nộp form marketplace chính thức. | Log cài đặt; `results/rq4-latency/...`; xác nhận đã nộp form. Việc được chấp nhận vào marketplace không thuộc DoD. |
| DoD-5 | Bản thảo tiếng Việt đủ các chương theo §2, qua review 3 vòng (§6) và một lượt `academic-paper-reviewer`. Có bản tiếng Anh. Đã đăng preprint arXiv sau khi kiểm chính sách preprint của tạp chí đích. | File bản thảo; báo cáo review; link arXiv. |
| DoD-6 | Reproduce được: script tải dữ liệu kèm revision HF và checksum; test pipeline pass; README hướng dẫn chạy lại. | Chạy lại trên môi trường mới. |

**Không thuộc DoD:** "mô hình đề xuất thắng baseline hoặc thắng LLM". Kết quả âm tính vẫn được báo cáo (CLAUDE.md §3, §4).

---

## 2. Giả định và ẩn số

| ID | Giả định / ẩn số | Ảnh hưởng nếu sai | Giải quyết ở đâu, bằng gì | Dự phòng |
|---|---|---|---|---|
| A1 | File artifact `.tar.zst` có đủ step (action và observation) cho cả 4 scaffold. | Không tính được feature. | P0: giải nén mẫu của từng scaffold. | Dùng `swe_raw/`; scaffold nào thiếu dữ liệu thì bỏ và ghi rõ. |
| A2 | Đủ run có nhãn (G1). | Thiếu power thống kê. | P0-G1, đếm trên manifest. | Gộp split hoặc hạ ngưỡng lọc → **hỏi user**. |
| A3 | Kênh artifact tính được. OpenHands và SWE-agent có tool edit có cấu trúc. mini-SWE-agent (chỉ dùng bash) và Terminus2 (gõ phím vào tmux) thì phải suy nội dung file từ lệnh. | RQ1 yếu ở 2 scaffold đó. | P0-G3, đo riêng từng scaffold. | Đánh giá kênh artifact chỉ trên scaffold đạt G3; scaffold còn lại để trống feature artifact (GBDT chịu được feature thiếu). Ghi limitation. |
| A4 | Tỷ lệ run có sửa file Python đủ lớn (G2). | Kênh artifact (ruff) thiếu dữ liệu. | P0-G2, đo riêng phần SWE-bench và phần TerminalBench. | RQ1 chỉ chạy trên tập run có sửa Python. |
| A5 | Output chạy test còn dòng tổng kết (G4). | Thiếu feature về test. | P0-G4. | Dựa vào exit code. |
| A6 | Các run trong cùng scaffold exchangeable — điều kiện để đảm bảo conformal đúng. | Mất đảm bảo PFA. | P3/P4: đo PFA trên run thành công held-out. | Báo cáo vi phạm. |
| A7 | Nhãn đủ tin. Theo tác giả: κ = 0,73 trên 15% run được gán đôi; split `verified` đã lọc chất lượng. | Nhiễu τ. | Chấp nhận; nếu P0 cho thấy `verified` không trùng tập train thì test chính trên `verified`. | Báo cáo cả `full` và `verified`. |
| A8 | Định nghĩa τ. Card có `incorrect_step_ids` và `incorrect_stages`; paper định nghĩa error-critical step. Chưa rõ error-critical step có trường riêng hay không. | τ lệch định nghĩa của bài gốc. | P0: đọc annotation mẫu → chốt ở Phần A. | τ = incorrect step đầu tiên, ghi rõ là định nghĩa suy ra. |
| A9 | Run thành công vẫn có thể chứa incorrect step (lỗi agent đã tự sửa). | Định nghĩa PFA không rõ. | Phần A: đo PFA trên **mọi** run `solved` (cách bảo thủ); báo thêm trên tập run solved không có incorrect step. | — |
| A10 | Cùng một task được chạy bởi nhiều scaffold/model → có thể rò dữ liệu giữa các fold. | Kết quả lạc quan giả. | Chia 5-fold **nhóm theo `task_name`**. | — |
| A11 | Ghép được với Failure-as-a-Process: `case_id` (`task__scaffold__model`) ↔ (`task_name`, `agent`, `model`, `trial_name`). File của run thất bại có t_err/t_commit/t_surface. `results/oracle_results*.json` có kết quả theo từng trajectory. | Mất so sánh trực tiếp với monitor LLM. | P0 — **không phải** điều kiện go/no-go. | Chỉ trích số tổng của họ "theo tác giả", nêu rõ là khác tập dữ liệu. |
| A12 | License. CodeTraceBench: MIT. Nhãn của Failure-as-a-Process: không có license → chỉ dùng để đánh giá và trích dẫn. Điều khoản output của các model nguồn (Qwen, Kimi, DeepSeek, …) khi dùng để train model nhỏ: **cần xác minh**. | Rủi ro khi phát hành plugin. | P0: đọc điều khoản. | Không phát hành model đã train, chỉ phát hành code + hướng dẫn tự train. |
| A13 | Code của Dubey chạy được khi bỏ kênh token log-prob. | Mất baseline gốc. | P2. | Cài lại theo mô tả và ghi rõ (CLAUDE.md §3). |
| A14 | FSM tự cài khớp số công bố trên `nebius/SWE-agent-trajectories`. Theo tác giả, monitor online (dạng luật) đạt F1 0,904. Sau khi đọc full text (#13): bài dùng mẫu 2.000 trace, không công bố code, công thức cycle rate hay bảng ánh xạ lệnh. AUROC 0,799 là của pipeline GBT offline, không phải của monitor. | Baseline bị nghi là cài sai. | P2: so với các điểm vận hành của monitor ở Table 40, 41, 25, trên 5 mẫu × 2.000 trace (`docs/2026-10-21-p2-design/design.md` §4.4). | Báo cáo mức lệch; không có tiêu chí đạt/không đạt. |
| A15 | Ngân sách độ trễ khả thi, gồm thời gian khởi động Python và chạy ruff. | Plugin vượt ngân sách. | P0 đo lần đầu; P5 đo lại. | Chọn feature theo ngân sách. |
| A16 | Hook chạy ổn trên Windows. | Plugin không chạy trên máy user. | P5: spike sớm. | Hướng dẫn cài riêng cho Windows. |
| A17 | Ghim được revision HF của CodeTraceBench. | Không reproduce được. | P0. | Lưu checksum và ngày tải. |
| A18 | Tool call của subagent và tool call song song (chỉ liên quan plugin). | Feature lệch giữa offline và plugin. | P5. | Bỏ step của subagent; sắp xếp step theo thời gian. |
| A19 | Harness Claude Code không có trong CodeTraceBench → cần ngưỡng mặc định riêng cho plugin. | Plugin dùng ngưỡng hiệu chỉnh trên harness khác. | P5: quyết nguồn tập hiệu chỉnh → **hỏi user**. Hai lựa chọn: (i) run Claude Code trong `harborframework/terminal-bench-2-leaderboard` — Apache-2.0, có run Claude Code, đây là theo sub agent và **chưa kiểm**; (ii) SWE-chat. | Dùng ngưỡng hiệu chỉnh trên CodeTraceBench kèm cảnh báo lệch harness. |
| A20 | Detector có thể học **độ khó của task** (từ mô tả task qua kênh bám-yêu-cầu) thay vì phát hiện thay đổi trong run → báo động sớm vì "task khó", không phải vì đã có lỗi. | Diễn giải QCD bị sai. | P4: ablation bỏ kênh bám-yêu-cầu; báo cáo tỷ lệ báo trước τ và phân bố vị trí báo động. | Nếu báo trước τ chiếm phần lớn: báo user, đặt A3 (bỏ kênh bám-yêu-cầu) cạnh M1. Không sửa M1 sau khi thấy kết quả trên fold test (#18, thay bản cũ "cân nhắc bỏ feature mô tả task"). |
| U1 | Tạp chí cụ thể (Q5). | Định dạng, độ dài bài. | Sau P4. | — |

---

## 3. Phương án đã cân nhắc

| Vấn đề | Phương án | Chọn | Lý do / quyết định |
|---|---|---|---|
| Dataset chính | A: CodeTraceBench; B: trajectory có nhãn kết quả; C: AIDev ở tầng eval; SWE-chat (#9 cũ) | A | Chỉ A có τ do người gán; so được với số đã công bố; giữ nguyên #0–#8. → #10 |
| Nguồn τ | Nhãn người có sẵn trong dataset; LLM gán; chèn lỗi; pushback | Nhãn người có sẵn | #7 ($0, không có người gán nhãn mới); #10 |
| Cách chia | Nhóm theo task; theo repo; ngẫu nhiên | Nhóm theo task | Cùng task chạy nhiều scaffold/model (A10) |
| Trọng tâm đóng góp | (a), (b), (c) | (c) | #0 |
| Scorer | GBDT xuất JSON; LR; GRU; one-class | GBDT, LR làm biến thể | #8 |
| Ngưỡng | Quantile thực nghiệm; conformal; e-detector | Conformal | #8 |
| Kênh artifact | ruff E/F/S, chỉ Python; semgrep + type check | ruff, chỉ Python | #3, đã điều chỉnh |
| So với LLM | Chạy lại LLM; trích số đã công bố | Trích số đã công bố | #7 ($0 API) |

---

## 4. Các bước có checkpoint

Thứ tự phụ thuộc: **P0 → P1 → P2 → P3 → P4 → P6 → P7**. P5 chạy song song: bắt đầu sau P2 (cần bộ tính feature), cần P3 (model JSON), và hội vào P6.

Bước rẻ đặt trước, có quyền phủ quyết bước đắt: P0 phủ quyết toàn bộ pipeline; P3 có 2 điểm dừng trước P4.

### P0 — Thăm dò CodeTraceBench (spike, code dùng xong bỏ)

- **Việc chính:**
  1. Tải `bench_manifest.*.parquet` và một mẫu artifact `.tar.zst` của từng scaffold vào D:. Ghi lại revision. Dữ liệu công khai, không cần đăng nhập.
  2. Xem cấu trúc để trả lời A1, A3, A5, A8, A9. Sau đó **viết và commit pre-registration Phần A trước khi đếm**.
  3. Đếm:
     - G1 trên toàn bộ manifest (có trường `solved` và nhãn).
     - G2–G4 trên mẫu artifact, ngoại suy và ghi rõ tỷ lệ mẫu đã lấy.
  4. Kiểm A11 trên toàn bộ danh sách file nhãn của Failure-as-a-Process.
  5. Đo thời gian khởi động Python và thời gian ruff chạy 1 file (A15).
  6. Đọc điều khoản dữ liệu (A12).
- **Ngưỡng** (đặt trước, trước khi xem dữ liệu):
  - G1: ≥ 300 run `solved` và ≥ 300 run thất bại có τ, sau khi lọc ≥ 5 step.
  - G2: ≥ 30% run có sửa file Python, báo riêng SWE-bench và TerminalBench.
  - G3: ≥ 90% thao tác sửa file tái dựng được nội dung, tính riêng từng scaffold. Đây là điều kiện để chạy RQ1 trên scaffold đó, không phải go/no-go của dự án.
  - G4: ≥ 80% output chạy test còn dòng tổng kết.
  - **Go/no-go toàn dự án:** đạt G1 **và** A1 đúng với ít nhất 2 scaffold. Các ngưỡng còn lại chỉ thu hẹp phạm vi.
- **Đầu ra:** `docs/<ngày>-p0-probe/report.md` và pre-registration Phần A.
- **Checkpoint:**
  - Ghi quyết định #11: go/no-go, phạm vi của RQ1, có ghép được Failure-as-a-Process không.
  - Không đạt → dừng, trình phương án dự phòng cho user.
- **Skill:** `xlsx` để thống kê mô tả (CLAUDE.md §8).

### P1 — Pipeline dữ liệu

- **Việc chính:**
  1. Script tải dữ liệu kèm revision và checksum. `data/raw/` là junction trỏ sang D:, không commit.
  2. Adapter cho OpenHands, mini-SWE-agent, Terminus2, SWE-agent → Step chuẩn.
  3. Gán τ và `solved` theo Phần A; lọc run; chia 5-fold nhóm theo `task_name`; data card thống kê.
  4. **Chống rò nhãn:** không feature nào được dùng thông tin tương lai hoặc thông tin lấy từ nhãn — `stages`, `incorrect_*`, `unuseful_*`, `reasoning`, `solved`, và cả `step_count` (tổng số step là thông tin tương lai). Adapter chỉ đọc file trajectory, **không đọc file annotation** nằm cùng trong artifact (`annotation_relpath`).
- **Đầu ra:** dữ liệu đã xử lý (parquet trên D:); data card; test pipeline.
- **Checkpoint:**
  - Test pass: shape, NaN, không task nào nằm ở hai fold, không feature nào lấy từ trường nhãn.
  - Số run khớp P0; lệch quá 10% thì phải giải thích.
- **Skill:** `superpowers:test-driven-development`; `code-review` trước khi dùng dữ liệu.

### P2 — Feature, baseline, pre-registration Phần B

- **Thiết kế:** `docs/2026-10-21-p2-design/design.md` cùng bản nháp Phần B, user duyệt ngày 2026-10-21 (#13).
- **Việc chính:**
  1. Bộ tính feature 3 kênh (49 feature), dùng chung cho offline và plugin. Chạy probe ruff không dùng nhãn để chọn luật áp dụng cho đoạn code.
  2. Lõi detector: CUSUM, hiệu chỉnh conformal theo scaffold trên 1 run S mỗi task, phá thế hòa ngẫu nhiên, metric.
  3. Baseline:
     - B0: đếm bước (#13);
     - B1/B1′: StuckDetector của OpenHands, chế độ hiệu chỉnh và nguyên bản;
     - B2: CUSUM cổ điển (Bernoulli);
     - B3: Dubey, code gốc + adapter, môi trường Python ≥ 3.13 riêng;
     - B4: FSM cycle-rate, tự cài lại, validate trên mẫu nebius (A14).
  4. Smoke test mọi baseline trên mẫu nhỏ, **không tính metric theo nhãn**.
  5. Code review; chốt và commit pre-registration Phần B.
- **Thứ tự bắt buộc (#13):** Phần B được commit trước khi chạy bất kỳ detector nào có tính metric theo nhãn trên CodeTraceBench, kể cả inner CV. Lý do: fold xoay vòng, nên dữ liệu inner CV cũng là tập test của outer fold khác. Inner CV đầy đủ chạy ngay sau khi commit.
- **Đầu ra:**
  - module feature kèm test; `results/p2-ruff-fragments`, `results/p2-features`, `results/p2-fsm-validation`;
  - baseline qua được smoke test;
  - Phần B đã commit.
- **Checkpoint:** user duyệt bản chốt Phần B; có ghi chú mức khớp của FSM.
- **Trạng thái (2026-10-21):** xong. Plan thực thi `plans/2026-10-21-p2-implementation.md`. User duyệt bản chốt Phần B, commit `36dbd4c`; code ghim `a18de8c`. Ghi chú FSM: `docs/2026-10-21-fsm-validation/notes.md`. Các thay đổi sau code review và review cuối ở quyết định #14, #15.
- **Skill:** `superpowers:brainstorming` (đã dùng cho thiết kế); `superpowers:test-driven-development`; `code-review`.

### P3 — Mô hình và hiệu chỉnh

- **Thiết kế:** `docs/2026-10-21-p3-design/design.md`, user duyệt ngày 2026-10-21 (#16). Amendment 1 của Phần B (`docs/2026-10-21-p3-design/preregistration-part-b-amendment-1.md`) làm rõ điểm dừng (i) và quy tắc cho run lỗi. Plan thực thi: `plans/2026-10-21-p3-implementation.md`.
- **Vai trò các fold:** với mỗi fold test k:
  - fold (k+1) mod 5 làm tập hiệu chỉnh (chỉ dùng run `solved`, mỗi task 1 run — #13);
  - 3 fold còn lại để train, tune bằng inner 3-fold CV nhóm theo task;
  - tập hiệu chỉnh không tham gia train hay tune.
- **Việc chính:**
  1. Train GBDT và LR, 5 fold × 5 seed.
  2. Xuất JSON, kèm test parity: suy luận bằng Python thuần phải khớp LightGBM với sai số ≤ 1e-6.
  3. Chạy CUSUM; hiệu chỉnh ngưỡng conformal theo từng scaffold, có phá thế hòa ngẫu nhiên (#13). Điều kiện để ngưỡng hữu hạn: n (số task) ≥ ⌈(1−α)/α⌉, tức n ≥ 19 khi α = 0,05 và n ≥ 9 khi α = 0,1.
  4. **Cùng thủ tục hiệu chỉnh, trên cùng tập hiệu chỉnh, áp dụng cho mọi baseline.**
  5. Kiểm PFA trên nửa còn lại (chia theo task) của run S trong fold hiệu chỉnh. Không dùng fold test (#13).
- **Đầu ra:** model JSON và ngưỡng theo từng fold; `results/p3-sanity/...`.
- **Điểm dừng:**
  - (i) Ở một scaffold, PFA theo trọng số task trên nửa giữ lại của fold hiệu chỉnh có cận dưới CI bootstrap theo cụm > α → dừng, debug bằng `superpowers:systematic-debugging`.
  - (ii) Trên inner CV, mục tiêu tune của M1 không cao hơn max(B0, B1) → dừng, báo user, xem lại feature. Không tự đổi metric. Nếu M1 bị sửa, bản M1 đã chốt luôn được báo cáo cạnh bản sửa (Phần B §9, §10).
- **Trạng thái (2026-10-22):** đã chạy theo plan thực thi `plans/2026-10-21-p3-implementation.md`. Đầu ra là `results/p3-tune` và `results/p3-final` thay cho `results/p3-sanity` (ánh xạ ở design §4.5). Mọi run có `code_dirty: false`.
  - Tune đợt 1 `results/p3-tune/20261021-223406_seed0`: điểm dừng (ii) **không kích hoạt**. Mục tiêu inner CV: M1 0,329; B0 0,278; B1 0,136.
  - Tune đợt 2 `results/p3-tune/20261022-000540_seed0`: M2, B2, B4, B3; 0 lỗi fit.
  - Final `results/p3-final/20261022-003359_seed0`:
    - điểm dừng (i) ở seed 0 **không kích hoạt**: 42 ô pass, 14 ô không kiểm được (SWE-agent và Terminus2 ở α = 0,05: nửa hiệu chỉnh chỉ có 7–17 task, dưới 19);
    - seed 1–4, chỉ báo kèm (amendment 1 E1.2): ô B1 / mini-SWE-agent / α = 0,1 **kích hoạt ở seed 1** (PFA 0,183, cận dưới CI 0,114) **và seed 2** (0,167; 0,101). PFA điểm của ô này > 0,1 ở cả 5 seed (0,118–0,183);
    - ở seed 0, 10 ô baseline có PFA điểm > α nhưng cận dưới CI ≤ α: B0 Terminus2 0,10; B1 SWE-agent 0,10, Terminus2 0,10, mini-SWE-agent 0,05 và 0,10; B2 SWE-agent 0,10, mini-SWE-agent 0,05 và 0,10; B3 mini-SWE-agent 0,05; B4 Terminus2 0,10. M1 và M2 không có ô nào như vậy ở seed 0. Chưa debug, vì điểm dừng không kích hoạt ở seed 0. Hai nửa của fold hiệu chỉnh cố định qua các seed, và CI không phản ánh độ biến thiên của nửa hiệu chỉnh (E1.8);
    - parity của 25 model M1: lệch xác suất lớn nhất 1,7e-16;
    - 105/1.400 ô ngưỡng có h = +∞, đều là SWE-agent ở α = 0,05, outer 0–2, do thiếu task (15–17 task hiệu chỉnh); 0 ô h = 0; 0 run lỗi;
    - M1 ở outer 1 và 2 cho cùng một model qua 5 seed (sha256 trùng), vì cấu hình chọn có `feature_fraction` = `bagging_fraction` = 1,0 nên LightGBM tất định. Ở hai outer này, độ lệch chuẩn theo seed của M1 chỉ đến từ hiệu chỉnh (rút run, U), không từ model; P4 phải nêu rõ.
  - Dự đoán và 25 model JSON nằm trên D: `data/processed/codetracebench-aa213b8/p3/final-20261022-001051/`, sha256 ghi trong `params.json` của run final.
  - Chưa tính metric nào trên fold test. P4 cần plan riêng.

### P4 — Thực nghiệm chính RQ1–RQ3 (mốc "kết quả chính")

- **Thiết kế:** `docs/2026-10-22-p4-design/design.md`, user duyệt ngày 2026-10-22 (#18). Amendment 2 của Phần B (`docs/2026-10-22-p4-design/preregistration-part-b-amendment-2.md`) làm rõ chỗ Phần B ghi chưa đủ và thêm một phân tích mô tả (phát hiện ở PFA khớp nhau). Plan thực thi: `plans/2026-10-22-p4-implementation.md`.
- **RQ1:** ablation từng kênh. Đóng góp của kênh artifact chỉ đo trên các scaffold đạt G3. Có thêm ablation **bỏ phần cộng dồn của CUSUM** (đặt ngưỡng trực tiếp trên điểm từng step), để tách riêng phần đóng góp của QCD so với một bộ phân loại prefix thông thường.
- **RQ2:** so với baseline không dùng LLM (B0–B4, #13), cùng dữ liệu và cùng điều kiện. Thêm bảng tham chiếu số LLM đã công bố, ghi "theo tác giả" và có cột "thiết lập" (offline/online, tập dữ liệu, dự đoán một tập bước hay một bước):
  - macro F1 định vị step của CodeTracer: chỉ trích số, kèm lý do không so trực tiếp (#13). Định vị của detector đo bằng τ̂; F1 theo công thức README đặt ở phụ lục;
  - monitor LLM của Failure-as-a-Process: chỉ trích số tổng "theo tác giả", nêu rõ khác tập dữ liệu. FaaP không công bố kết quả theo từng trajectory (P0, #11);
  - **"sàn quan sát được"** t_surface − t_err trên phần run ghép được, để đặt EDD vào bối cảnh: lỗi chưa lộ ra thì không detector online nào thấy được.
- **RQ3:** leave-one-scaffold-out — train trên 3 scaffold, test trên scaffold thứ 4. **Vẫn giữ cách chia nhóm theo task.** Vai trò fold theo Phần B §7 (#13):
  - train trên 2 fold;
  - hiệu chỉnh trên 2 fold khác, mỗi task 1 run;
  - test trên fold còn lại;
  - không task nào trùng giữa ba phần.

  So 2 cách đặt ngưỡng:
  - (a) ngưỡng hiệu chỉnh ở scaffold nguồn;
  - (b) ngưỡng hiệu chỉnh lại bằng n run thành công của scaffold đích. Quét n trong {20, 50, 100, 200, 500}, giới hạn bởi số run có thật (theo card, SWE-agent chỉ có 127 run).
- **Metric** (định nghĩa chính xác ở Phần B):
  - PFA trên run thành công, kèm CI 95% Clopper–Pearson; PFA theo trọng số task (đại lượng được đảm bảo, #13).
  - Tỷ lệ phát hiện trên run thất bại tại α ∈ {0,05; 0,1}; phát hiện-trong-d.
  - EDD: số step từ τ đến lúc báo.
  - Tỷ lệ báo trước τ, báo cáo riêng.
  - Tỷ lệ báo trước t_lock (trên phần run ghép được).
  - Định vị bằng τ̂ (detector dạng CUSUM); F1 theo README của CodeTraceBench ở phụ lục (#13).
  - Độ trễ ms mỗi step.
  - Thống kê: 5 seed; kiểm định hoán vị đổi dấu ở mức task, Holm riêng cho từng mức α; bootstrap theo cụm task (#13, thay McNemar).
- **Phân tích độ nhạy:** `full` so với `verified`; có/không TerminalBench; có/không chỉ số bước; phân bố vị trí báo động (τ = 1).
- **Checkpoint:** mọi số trong bảng truy được về run gốc (`superpowers:verification-before-completion`). Đạt mốc này thì bắt đầu chuẩn bị arXiv (#6).
- **Trạng thái (2026-10-22):** đã chạy theo plan thực thi `plans/2026-10-22-p4-implementation.md`. Mọi run có `code_dirty: false`, và không có commit nào trong lúc run chạy.
  - Dự đoán, đóng băng trước khi mở fold test:
    - T1 `results/p4-ablate-tune/20261022-134500_seed0`;
    - T2 `results/p4-ablate-final/20261022-135006_seed0`, điểm dừng (i) ở seed 0 không kích hoạt;
    - T3 `results/p4-rq3/20261022-140716_seed0`.
  - Mốc đóng băng đạt trước E1: amendment 2 commit trước T1; code train không đổi từ T1.
  - E1 `results/p4-eval/20261022-201757_seed0`:
    - tự kiểm 1.400 ô ngưỡng của P3 và 1.200 ô của T2: trùng tuyệt đối;
    - 0 run lỗi;
    - h = +∞ ở 15/200 ô mỗi phương pháp (SWE-agent, α = 0,05, outer 0–2);
    - không ô nào bị gắn cờ PFA (P4-D18);
    - cờ A20 không bật (tỷ lệ báo sớm của M1 là 0,193).
  - E2 `results/p4-latency/20261022-202514_seed0`: thống kê phát lại khớp P3 (sai số lớn nhất 0,0); ruff không trả None lần nào.
  - Báo cáo số liệu: `docs/2026-10-22-p4-results/report.md`, kèm `bang-chinh.md`, `phu-luc.md` và `llm-reference.md`.
    - User duyệt ngày 2026-10-22 (#20), tức là đã đạt mốc P4.
    - Bước tiếp theo là chuẩn bị arXiv (#6).
  - Amendment 3 (#24) xong 2026-10-26: X1–X5 ở `results/p4-amend3-*`, báo cáo `docs/2026-10-26-amendment-3/report.md`, đã vào bản Việt; amendment 4 theo #25; plan arXiv tiếp tục từ Task 17 bước 3.

### P5 — Plugin và RQ4

- **Việc chính:**
  1. Spike sớm: hook chạy trên Windows (A16).
  2. Các hook `UserPromptSubmit`, `PostToolUse`, `PostToolUseFailure`, `PreToolUse`; 3 chế độ; skill `/qcd-status`; state lưu trong `${CLAUDE_PLUGIN_DATA}`.
  3. Quyết nguồn ngưỡng mặc định cho Claude Code (A19, hỏi user).
  4. Đo độ trễ theo hai cách: replay trajectory qua đường hook, và phiên dùng thật của user.
  5. Repo marketplace riêng; nộp form marketplace chính thức.
- **Checkpoint:**
  - Cài và chạy được trên máy user; báo cáo p95 so với ngân sách.
  - Nếu vượt ngân sách: chọn feature theo ngân sách. Không nới ngân sách khi chưa hỏi user.
- **Skill:** `superpowers-developing-for-claude-code:developing-claude-code-plugins`.

### P6 — Bản thảo tiếng Việt

1. Lập outline bằng `academic-paper` (mode plan/outline).
2. Viết từng chương: plan trước mỗi chương, review 3 vòng.
3. Review toàn bài bằng `academic-paper-reviewer`.
4. Chạy citation-check; user tự tra lại citation.

### P7 — Bản tiếng Anh, arXiv, chọn tạp chí, nộp bài

1. Dịch sang tiếng Anh; bổ sung glossary 2 ngôn ngữ.
2. Kiểm chính sách preprint của tạp chí, rồi đăng arXiv.
3. Chọn tạp chí (Q5); nộp bài.

---

## 5. Chi phí ước lượng và điểm dừng

**Tiền:** $0 API (#7).

**Ổ đĩa (D:):**
- CodeTraceBench: 3,52 GB (theo card).
- `nebius/SWE-agent-trajectories`: 1,11 GB, chỉ dùng để validate FSM.
- Nhãn Failure-as-a-Process: không đáng kể.

**CPU (máy user, ước lượng thô):**
- Tính feature: tỷ lệ thuận với số step × chi phí mỗi step; số step trung bình đo ở P0.
- Train: vài phút mỗi fold.
- P4: 5 fold × 5 seed × các cấu hình, cộng thêm leave-one-scaffold-out → vài giờ đến vài chục giờ.

**Công sức user:** duyệt tại các checkpoint — P0 (#11), Phần B (P2), điểm dừng P3, mốc P4, A19 (P5), từng chương ở P6.

**Điểm dừng:**
- P0 không đạt G1 hoặc A1.
- P3: hai điểm dừng (i) và (ii).
- P5: vượt ngân sách độ trễ.
- Kết quả âm tính ở P4 **không** phải điểm dừng; vẫn báo cáo.

---

## 6. Pre-mortem

Nguyên nhân có khả năng cao nhất khiến plan thất bại: **kênh artifact không tính được cho phần lớn dữ liệu.**
- 2 trong 4 scaffold chỉ thao tác qua bash/tmux, và phần lớn TerminalBench không phải task viết Python.
- Khi đó RQ1 yếu, và paper mất điểm khác biệt chính so với Dubey.
- Plan phòng điều này ở 2 chỗ:
  - P0-G2/G3 đo theo từng scaffold **trước khi** đầu tư vào pipeline.
  - Nếu kênh artifact yếu, quyết định #11 sẽ hỏi user có chuyển trọng tâm đóng góp sang 2 điểm sau không: (i) phát hiện online + đảm bảo PFA + chi phí, so với LLM offline (CodeTracer); (ii) chuyển scaffold chỉ bằng hiệu chỉnh lại.

Nguyên nhân thứ hai: **nhãn τ nhiễu** (κ = 0,73, do chính tác giả gán). → Báo cáo trên `verified`; phân tích độ nhạy; nêu limitation.

Nguyên nhân thứ ba: **bị vượt trước**, kể cả bởi chính nhóm CodeTracer — paper của họ đã nêu "stage-aware guardrails" làm động cơ nhưng chưa đánh giá. → #6: đăng arXiv ngay khi đạt mốc P4.

Nguyên nhân thứ tư: **overclaim.**
- Đảm bảo PFA là hệ quả chuẩn của split conformal, không phải định lý mới.
- So với số LLM đã công bố không phải so sánh cùng điều kiện; đó chỉ là tham chiếu.
- Ngưỡng mặc định của plugin hiệu chỉnh trên harness khác (A19).
- Run ngắn hơn 5 step bị loại khỏi tập hiệu chỉnh. Với các run này, PFA thật thấp hơn α (sai lệch theo hướng an toàn), nhưng đảm bảo chỉ phát biểu chính thức cho quần thể đã hiệu chỉnh.
- → Các điểm này phải nêu rõ trong bản thảo.

---

## 7. Kết quả review 3 vòng (CLAUDE.md §6)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Kết quả | Bằng chứng / xử lý |
|---|---|---|
| Số liệu khớp nguồn | **Đã sửa 3 chỗ** | Đúng: κ = 0,73 trên 15% gán đôi và định nghĩa error-critical step (CodeTracer HTML v3); 3,52 GB và MIT (card); AUROC 0,799 và F1 0,904 (FSM HTML); 127 run SWE-agent (card); n ≥ 19 / 9 đã tính lại. Đã sửa: (1) bỏ con số "1–666 step" vì nguồn là sub agent, chưa kiểm; (2) cỡ mẫu 2.000 trace của FSM ghi là chưa xác minh; (3) "stage-aware guardrails" sửa thành "làm động cơ nhưng chưa đánh giá", đúng với nội dung paper. |
| Citation | Một phần | Số liệu nguồn từ sub agent (terminal-bench-2-leaderboard) đã gắn nhãn chưa kiểm. Mọi citation ngoài 3 PDF gốc vẫn chưa được user xác minh. |
| Logic / công thức | Đạt | Điều kiện conformal; PFA đo trên mọi run `solved` (bảo thủ); EDD chỉ tính cho báo động sau τ, báo trước τ báo cáo riêng. |
| Phân biệt số đo và số minh họa | Đạt | Plan không còn số minh họa nào. |

### Vòng 2 — Thẩm định thiết kế

| Mục kiểm | Phát hiện | Xử lý |
|---|---|---|
| Phương án đơn giản hơn | CUSUM cổ điển và luật cố định đã nằm trong baseline; điểm dừng P3 (ii). | Thêm ablation bỏ phần cộng dồn CUSUM để chứng minh QCD có đóng góp riêng. |
| Đủ 6 phần §5 | Đủ. | — |
| Ẩn số lọt xuống bước thực thi | A8 (định nghĩa τ) và A3 (khả thi kênh artifact) được giải quyết ở P0, trước Phần A. A19 không ảnh hưởng P0–P4. | — |
| Rò dữ liệu | (1) RQ3 leave-one-scaffold-out để lọt cùng task giữa train và test. (2) Artifact có thể chứa sẵn file annotation. | **Đã sửa:** RQ3 giữ cách chia nhóm theo task; adapter không đọc file annotation. |
| So sánh không cùng điều kiện | Macro F1 của CodeTracer tính trên một tập đánh giá cụ thể. | **Đã sửa:** dùng dự đoán gộp từ các fold để phủ cùng tập; có cột "thiết lập". |
| Nhất quán với quyết định | Khớp #0, #2 (error-critical step của CodeTracer = "quyết định sớm nhất gây chuỗi lỗi", trùng khái niệm lỗi quyết định), #3–#8, #10. RQ3 đổi từ "Claude Code ↔ OpenHands ↔ SWE-agent" sang 4 scaffold của CodeTraceBench, là hệ quả đã ghi trong #10. | — |

### Vòng 3 — Phản biện (devil's advocate)

1. **Câu hỏi khó nhất:** "Nhãn bước lỗi được gán khi đã nhìn thấy toàn bộ trajectory. Nếu lỗi chỉ lộ ra muộn thì detector online không thể báo ở τ; EDD khi đó đo khả năng quan sát chứ không đo năng lực của detector?"
   → **Đã thêm** "sàn quan sát được" t_surface − t_err ở RQ2 để đặt EDD vào bối cảnh.
2. **"Đây chỉ là bộ phân loại prefix + ngưỡng, giống EarlyEval/FSM?"**
   → **Đã thêm** ablation bỏ phần cộng dồn CUSUM. Điểm khác còn lại: đảm bảo PFA và EDD đo theo onset do người gán.
3. **Giả định chưa kiểm:**
   - Detector có thể học độ khó của task → **đã thêm A20**.
   - Run ngắn hơn 5 step → **đã nêu** trong pre-mortem (an toàn nhưng nằm ngoài phạm vi đảm bảo).
   - "mini-SWE-agent chỉ dùng bash, Terminus2 gõ phím tmux" là hiểu biết chung, chưa kiểm trên dữ liệu → đã để ở A3, kiểm ở P0.
4. **Mâu thuẫn với chương khác:** chưa có chương nào để đối chiếu.

### Giới hạn còn lại sau review

- Mọi điều kiện dữ liệu (A1, A3–A5, A8, A11) chỉ chốt được sau P0.
- So với LLM chỉ là tham chiếu, không cùng điều kiện.
- Nhãn τ do chính tác giả CodeTracer gán, κ = 0,73.
- Mọi citation ngoài 3 PDF gốc chưa được user xác minh.
