# Sổ quyết định

Nguồn sự thật cho mọi quyết định của đề tài. Đánh số tăng dần; quyết định bị thay thế thì ghi "bị thay bởi #N", không xóa.

---

## #0 — Hướng đề tài và trọng tâm đóng góp (2026-10-19)

- **Quyết định:** Đề xuất mô hình quickest change detection (QCD) kiểm tra chất lượng mã nguồn do AI coding agent sinh ra, chạy ở tầng harness/eval.
- **Trọng tâm đóng góp:** mô hình được train để phù hợp ràng buộc realtime/nhẹ của harness (phương án c).
- **Phương án đã cân nhắc:**
  - (a) Học phân phối tín hiệu riêng của code AI sinh ra (learned likelihood ratio).
  - (b) Thích nghi theo từng agent/repo.
  - (c) Ràng buộc realtime/nhẹ trong harness — **được chọn** (user, 2026-10-19).
- **Đóng gói:** Claude Code plugin (hook + skill), publish lên Claude plugin marketplace — **được chọn** thay cho VS Code extension (user, 2026-10-19).
- **Hệ quả cho plan:** detector không được gọi LLM lúc chạy; mọi plan thực nghiệm phải có ngân sách độ trễ mỗi tool call và đo chi phí thật.

## #1 — Ngôi viết (tạm thời)

- **Quyết định:** ngôi ẩn (giữ nguyên từ CLAUDE.md §10).
- **Trạng thái:** tạm thời — chờ chốt ngôn ngữ viết paper và venue (xem mục chờ quyết định Q3).

## #2 — Định nghĩa "change" (2026-10-20)

- **Quyết định:** τ = thời điểm agent mắc lỗi quyết định (decisive error) trong một session.
- **Metric chính:** tỷ lệ phát hiện trước lock-in ở mức PFA mỗi session ≤ α; kèm EDD và chi phí (ms/bước, $/session).
- **Nguồn nhãn τ (kiểm chéo):** chèn lỗi bán tổng hợp; LLM gán nhãn trên trajectory có nhãn resolved, kèm human check một mẫu; pushback/interrupt trên SWE-chat (chỉ dùng để validate ngoài). — **Phần nguồn nhãn này bị thay bởi #9** (do #7).
- **Phương án đã cân nhắc:** (a) chỉ trong session — **được chọn**; (b) trong session + RQ phụ tầng eval trên AIDev; (c) lượt pushback đầu tiên trên SWE-chat; (d) chỉ tầng eval.
- **Lý do:** khớp với #0 (giám sát ở harness); phạm vi gọn; nhãn kiểm chứng được.
- **Hệ quả:** tầng eval (AIDev) ra khỏi phạm vi chính, có thể để ở Future Work.

## #3 — Tín hiệu đầu vào (2026-10-20)

- **Quyết định:** 3 kênh, không gọi LLM lúc chạy.
  - Artifact code: delta lint/type; pass/fail test; sửa/xóa assert, thêm skip; delta semgrep; self-overwrite; kích thước diff.
  - Process: exit code; lệnh lặp; lỗi lặp; cycle rate kiểu FSM.
  - Bám yêu cầu: trùng lặp từ vựng với mô tả task.
- **Phương án đã cân nhắc:** (a) 3 kênh không LLM — **được chọn**; (b) chỉ artifact code; (c) 3 kênh + embedding nhỏ chạy CPU.
- **Lý do:** kênh artifact là điểm khác biệt so với Dubey (2608.02464, chưa xác minh); giữ đúng ràng buộc (c) của #0.
- **Hệ quả:** plan thực nghiệm phải có ablation từng kênh và đo độ trễ từng kênh.

## #4 — Ngôn ngữ viết paper (2026-10-20)

- **Quyết định:** song ngữ — viết bản tiếng Việt trước, sau đó dịch sang tiếng Anh.
- **Phương án đã cân nhắc:** tiếng Anh; tiếng Việt; song ngữ — **được chọn**.
- **Hệ quả:** glossary phải có cột thuật ngữ cho cả hai ngôn ngữ; ngôi viết (#1) áp dụng cho bản tiếng Việt, bản tiếng Anh theo quy định venue (chờ Q4).

## #5 — Loại venue (2026-10-20)

- **Quyết định:** nộp tạp chí hướng Software Engineering (không phải hội nghị).
- **Phương án đã cân nhắc:** hội nghị SE (+/- arXiv sớm); hội nghị ML; venue trong nước; tạp chí SE — **được chọn** (user).
- **Hệ quả:** bản nộp là tiếng Anh (#4); cần thực nghiệm đầy đủ hơn hội nghị (nhiều dataset, ablation, mục threats to validity); chu kỳ review dài nên rủi ro bị preprint khác vượt trước cao hơn.

## #6 — Preprint arXiv (2026-10-20)

- **Quyết định:** đưa preprint lên arXiv ngay khi có kết quả chính.
- **Phương án đã cân nhắc:** đưa ngay khi có kết quả chính — **được chọn**; không đưa; quyết sau.
- **Lý do:** lĩnh vực có nhiều preprint mới (2026-08 → 2026-10) nên cần giữ tính mới.
- **Hệ quả:** trước khi đăng phải kiểm tra chính sách preprint của tạp chí đích (Q5); plan cần một mốc "kết quả chính" rõ ràng để kích hoạt việc đăng.

## #7 — Ràng buộc tài nguyên (2026-10-20)

- **Quyết định (user):**
  - Ngân sách API LLM = $0.
  - Không có người kiểm tra nhãn.
  - Thời gian linh hoạt: plan đặt mốc theo thứ tự công việc, không theo ngày.
- **Môi trường máy (đo 2026-10-20):** i5-8300H 4C/8T, RAM 16 GB, GTX 1050 Ti 4 GB; ổ trống E: 16 GB, D: 383 GB. Chi tiết ở `docs/2026-10-20-data-baseline-feasibility/notes.md` §6.
- **Hệ quả:**
  - Hai nguồn nhãn trong #2 không làm được: LLM gán nhãn τ và human check.
  - Baseline LLM-judge không chạy được bằng API.
  - Dữ liệu thô đặt ở ổ D:.
  - → Cách lấy nhãn τ trong #2 cần sửa lại (Q7).

## #8 — Thiết kế mô hình và đánh giá (2026-10-20)

- **Quyết định (user duyệt "Phần 2"):**
  - **Kiến trúc:** adapter chuẩn hóa tool call thành Step chung → feature 3 kênh (#3; artifact dùng ruff E/F/S, chỉ Python; không dùng chỉ số bước tuyệt đối) → scorer GBDT (train LightGBM, xuất JSON, suy luận Python thuần; logistic regression làm biến thể) → CUSUM → ngưỡng hiệu chỉnh conformal trên run tốt của harness đích (P(báo động giả mỗi run tốt) ≤ α, mẫu hữu hạn, giả định run exchangeable).
  - **RQ1:** đóng góp của kênh artifact. **RQ2:** so với monitor không dùng LLM (luật cố định, CUSUM cổ điển, Dubey one-class bỏ kênh log-prob, FSM cycle-rate tự cài + validate); LLM-judge chỉ dẫn số liệu công bố. **RQ3:** chuyển harness chỉ bằng đổi tập hiệu chỉnh, n ∈ {20, 50, 100, 200, 500}. **RQ4:** độ trễ plugin thật.
  - **Metric cố định trước:** PFA thực nghiệm (CI 95% Clopper–Pearson); tỷ lệ phát hiện tại α ∈ {0,05; 0,1}; lead time; độ trễ p50/p95/p99 với ngân sách p95 ≤ 200 ms trên máy user; 5 seed; bootstrap ghép cặp, McNemar, Holm.
  - **Plugin:** `UserPromptSubmit` (reset), `PostToolUse`/`PostToolUseFailure` (cập nhật), `PreToolUse` (strict); 3 chế độ observe/warn/strict; skill `/qcd-status`; chỉ phát hành model + ngưỡng.
- **Phương án đã cân nhắc:** như trên — **được chọn**; bỏ RQ3 (chỉ Claude Code); ngân sách p95 ≤ 100 ms.
- **Hệ quả:** EDD theo τ thật phụ thuộc nguồn τ ở Phần 1 (Q7).

## #9 — Dữ liệu, đơn vị giám sát, nhãn và cách đánh giá (2026-10-20, có điều kiện) — **BỊ THAY BỞI #10**, chỉ giữ 2 điểm: đơn vị giám sát = run; báo cáo phân bố vị trí báo động

- **Quyết định (user duyệt phương án A + 4 sửa đổi "Phần 1"):**
  - **Dataset chính:** SWE-chat (paper tham khảo gốc, harness Claude Code). Phụ: nebius/SWE-rebench-openhands, nebius/SWE-agent-trajectories, SWE-smith-trajectories — chỉ dùng cho RQ3.
  - **Đơn vị giám sát = run (lượt tự chủ):** chuỗi tool call giữa hai prompt của user; CUSUM reset khi có prompt mới. Với dataset benchmark, cả trajectory là một run. Làm rõ chữ "session" trong #2.
  - **Quần thể:** chỉ run sinh code (≥ 1 Edit/Write vào file code) và có ≥ 5 tool call.
  - **Nhãn chính (chặt):** run xấu = prompt kế tiếp là interrupt hoặc pushback `failure_report`/`rejection`. **Nhãn độ nhạy (rộng):** thêm `correction`. Run tốt = `non_pushback`. Loại run cuối session.
  - **Đánh giá chính "báo trước người":** báo động trước interrupt hoặc trước khi run kết thúc; run tốt bị báo = báo động giả. Run ghép không dùng trong đánh giá chính. EDD theo τ thật chỉ đo được nếu làm oracle hồi quy (B).
  - Báo cáo phân bố vị trí báo động và trường hợp τ = 1.
  - Chia 5-fold theo repo; ghim snapshot HF; phân tích độ nhạy có/không repo `entireio/cli`.
  - **Không dùng:** nhãn vàng Failure-as-a-Process (không có trajectory gốc; user ưu tiên dataset của paper tham khảo, không liên hệ tác giả).
- **Quyết sau P0:** oracle hồi quy B; vai trò AIDev và AgentPack.
- **Điều kiện:** chỉ chốt hẳn sau khi thăm dò P0 đạt ngưỡng G1–G4 (xem plan). Không đạt ngưỡng nào thì quay lại hỏi user.
- **Phương án đã cân nhắc:** nhãn rộng làm chính; giám sát cả session không reset; giữ run ghép để đo EDD; liên hệ tác giả Failure-as-a-Process; chạy thăm dò trước khi viết plan (user chọn để thăm dò thành P0).
- **Thay thế:** phần nguồn nhãn của #2.

## #10 — Dataset chính: CodeTraceBench (2026-10-20)

- **Quyết định (user chọn phương án A, `docs/2026-10-20-dataset-survey/survey.md` §6):**
  - **Dataset chính:** CodeTraceBench (`NJU-LINK/CodeTraceBench`, MIT). Bài gốc: CodeTracer, arXiv 2604.11641.
  - **τ:** bước lỗi do người gán trong dataset. Định nghĩa chính xác chốt trong pre-registration Phần A sau P0.
  - **Quần thể "khỏe":** run thành công (`solved`), dùng để hiệu chỉnh ngưỡng và đo PFA.
  - **Đánh giá bổ sung:** trên phần run ghép được với nhãn t_err/t_commit/t_surface của Failure-as-a-Process. Chỉ dùng để đánh giá, không phân phối lại.
- **Câu hỏi khác bài gốc:** CodeTracer định vị lỗi offline bằng LLM. Đề tài hỏi về phát hiện online chạy trên CPU, không gọi LLM: độ trễ so với τ do người gán; PFA ≤ α trên run thành công; chi phí mỗi step; chuyển giữa 4 scaffold chỉ bằng hiệu chỉnh lại.
- **So sánh với số đã công bố** (ghi "theo tác giả", nêu rõ khác thiết lập offline/online):
  - CodeTracer: macro F1 định vị step.
  - Monitor LLM của Failure-as-a-Process, trên phần run ghép được.
- **Phương án đã cân nhắc:** (B) trajectory có nhãn kết quả; (C) AIDev ở tầng eval; A + B; giữ SWE-chat theo #9.
- **Thay thế:** #9.
- **Hệ quả:**
  - Ra khỏi pipeline chính: SWE-chat, nebius, oracle B, AIDev, AgentPack. Ngoại lệ: một mẫu `nebius/SWE-agent-trajectories` vẫn dùng để validate FSM tự cài.
  - Chia 5-fold **nhóm theo task**, vì cùng một task được chạy bởi nhiều scaffold/model.
  - Thêm metric: EDD (số step từ τ đến lúc báo) và một metric định vị so được với CodeTracer (chốt ở Phần B).
  - RQ3 làm ngay trong dataset (4 scaffold).
  - P0 không cần đăng nhập Hugging Face.
  - Ngưỡng mặc định của plugin cho harness Claude Code quyết ở P5.
  - Q7 đóng.

## #11 — Kết quả P0: GO, phạm vi RQ1, ghép Failure-as-a-Process (2026-10-20)

- **Căn cứ:**
  - Báo cáo `docs/2026-10-20-p0-probe/report.md`.
  - Pre-registration Phần A `docs/2026-10-20-p0-probe/preregistration-part-a.md`, commit `1241f2a`, trước khi đếm.
  - Kết quả `results/p0-probe/20261020-171655_seed0` và các run mô tả, chẩn đoán kèm theo.
- **Quyết định (user chọn các phương án khuyến nghị):**
  - **GO, chuyển sang P1.** G1 đạt (S 1.306, F⁺ 1.307 trên manifest, ≥ 5 step). A1 đạt ở cả 4 scaffold.
  - **Phạm vi RQ1, kênh artifact:** theo luật đã đăng ký (G3 ≥ 0,90).
    - Đánh giá trên OpenHands, SWE-agent, Terminus2.
    - mini-SWE-agent (G3 = 0,825) để trống feature artifact, ghi limitation.
    - Báo cáo kèm phân tích độ nhạy G3': Terminus2 còn 0,87–0,90 khi tính các lần sửa file qua script. Số của Terminus2 tách riêng.
  - **Kênh test (G4 = 0,226, không đạt):**
    - Dùng dòng tổng kết và exit code khi có; để trống khi không có.
    - SWE-agent và Terminus2 gần như không có exit code, nên feature test ở hai scaffold này thiếu một phần.
    - Chi tiết feature chốt ở P2/Phần B.
  - **Failure-as-a-Process (FaaP):**
    - Ghép được 1.027 run; 886 run dùng được sau lọc Phần A.
    - Chỉ dùng nhãn t_err/t_commit/t_surface cho phân tích độ nhạy (τ' và F⁰).
    - FaaP không công bố kết quả monitor theo từng trajectory. Vì vậy RQ2 chỉ trích số tổng "theo tác giả" (dự phòng A11).
    - Không phân phối lại dữ liệu FaaP (repo không có license).
  - **A12 (điều khoản output của model nguồn):**
    - P1–P4 train và đánh giá trên toàn bộ run.
    - Quyết định phát hành model đã train trong plugin hoãn tới P5. Khi đó chọn giữa: không phát hành model; hoặc chỉ phát hành model train trên run của model có điều khoản cho phép (ví dụ chỉ DeepSeek: S 202, F⁺ 259).
- **Phương án đã cân nhắc:**
  - RQ1: thu hẹp còn OpenHands + SWE-agent. Thận trọng hơn nhưng lệch khỏi pre-registration.
  - A12: chỉ train trên DeepSeek/Kimi/Qwen ngay từ đầu (S 469, F⁺ 734); hoặc không bao giờ phát hành model.
  - Hoãn chốt để user đọc báo cáo trước.
- **Thay thế:** không. Xác nhận #10 khả thi về dữ liệu.
- **Hệ quả:**
  - P1 bắt đầu. Adapter 4 scaffold theo Phần A §2. Được cải tiến adapter để tăng tỷ lệ aligned nếu không dùng nhãn; số run phải khớp P0 trong 10%.
  - Phần B (cuối P2) phải xử lý:
    - Hiệu chỉnh conformal khi SWE-agent chỉ có 15–23 run S mỗi fold (α = 0,05 cần ≥ 19). Các cách: gộp scaffold, dùng α = 0,1, hoặc báo cáo SWE-agent riêng.
    - Phần SWE-bench chỉ có 85 run F⁺, nên khoảng tin cậy rộng khi tách SWE/TB.
    - 35% run S có bước `incorrect` (ở SWE-bench: mini-SWE-agent 81%, SWE-agent 59%). Cần nêu cách diễn giải PFA chính đo trên mọi S.
    - Ở các scaffold SWE-bench, feature artifact chủ yếu chỉ có đoạn code. Cần kiểm luật ruff nào dùng được trên đoạn code (P2).
  - Plan: dòng FaaP của RQ2 đổi sang trích số "theo tác giả".
  - Glossary: ghi τ = bước `incorrect` đầu tiên (Phần A §3).
  - Ước lượng chi phí dùng số step trung bình đo ở P0: 45,7 step/run.

## #12 — Amendment 1 cho pre-registration Phần A sau code review P1 (2026-10-20)

- **Căn cứ:**
  - Code review pipeline P1 (commit `532336e`) có 15 phát hiện, đều đã kiểm trên dữ liệu thật. Phép so khớp với P0 không bắt được các lỗi này vì `probe.py` có cùng cách xử lý.
  - Amendment ở `docs/2026-10-20-p1-data-pipeline/preregistration-part-a-amendment-1.md`, commit `069d3e0`, trước P2.
- **Quyết định (user chọn các phương án khuyến nghị):**
  - **D1 — `solved` null** (106 run Terminus2/TB, kết quả test không có): không thuộc S/F⁺/F⁰, loại khỏi mọi phép đo, báo cáo số lượng.
  - **D2 — trajectory trùng** (cùng nội dung, khác `traj_id`):
    - trong các run đạt bộ lọc, giữ 1 run, ưu tiên `verified` rồi `traj_id` nhỏ nhất;
    - nhóm có τ hoặc quần thể khác nhau thì loại cả nhóm;
    - báo cáo tỷ lệ bất đồng nhãn. Kết quả: 33 nhóm, 13 nhóm bất đồng.
  - **D3 — OpenHands/SWE:**
    - lấy log gọi LLM có nhiều tool call nhất trong lịch sử `messages`, thay vì log mới nhất;
    - artifact có nhiều lần chạy dài bằng nhau nhưng khác nội dung thì loại (11 run).
- **Tự sửa, không cần quyết định:** lỗi code, hoặc cải tiến adapter mà Phần A §2 đã cho phép.
  - OpenHands/TB đọc thêm `agent-logs/<id>.json` (+101 run aligned).
  - Run không có file trajectory → `parse_error`.
  - Nội dung step (không đổi số step):
    - mini-SWE: `action_regex` của scaffold, kind `rejected`;
    - Terminus2: keystroke nguyên văn;
    - OpenHands: `input`; lệnh bị runtime từ chối → `rejected`;
    - SWE-agent: `create`, `exit_*`, `edit` sai cú pháp, `state` dạng dict.
  - Bỏ `file_after` (`new_content` chỉ là đoạn `new_str`).
  - Script tải: đủ 11 file gốc, tải lại bằng `force_download`; build kiểm checksum đầu vào trước khi chạy.
- **Phương án đã cân nhắc:**
  - D1: tính `solved` null là thất bại (theo quy ước TerminalBench).
  - D2: giữ nhãn của run đại diện kể cả khi mâu thuẫn; hoặc giữ nguyên, chỉ ghi limitation.
  - D3: giữ quy tắc log mới nhất (285/328 aligned).
  - Fold của task trùng tên khác (1 trường hợp: `swe-bench-astropy-1` và `astropy__astropy-12907`): giữ Phần A §6, ghi limitation.
- **Thay thế:** không. Phần A giữ nguyên; amendment 1 bổ sung §1, §2, §4.
- **Hệ quả:**
  - Dữ liệu P1: `results/p1-pipeline/20261020-230601_seed0` (code `acb50dd`). Giữ 2.765 run (S 1.214, F⁺ 1.012, F⁰ 539); G1 vẫn đạt. 153/3.316 run lệch so với P0 (4,6% < 10%), đều nằm ở nhóm đổi quy tắc.
  - Quyết định phát hành ở P5 (#11) dùng số theo model trong data card: chỉ DeepSeek S 196, F⁺ 198; bỏ Anthropic và OpenAI S 463, F⁺ 661.
  - Báo cáo P0 có thêm mục đính chính.
  - P2 không dùng `tool`, `k`, `turn` trực tiếp làm feature (data card §2).

## #13 — Thiết kế P2: feature, baseline, bản nháp pre-registration Phần B (2026-10-21)

- **Căn cứ:**
  - Các tài liệu trong `docs/2026-10-21-p2-design/`:
    - thiết kế `design.md`;
    - bản nháp Phần B `preregistration-part-b.md`;
    - ghi chú khảo cứu `research-notes.md`, ghi nguồn của mọi thông tin về baseline kèm commit SHA.
  - Số liệu mô tả: `results/p2-design-stats/20261021-094740_seed0`.
  - Review 3 vòng. Vòng 3 do một sub agent độc lập làm, tìm ra 1 lỗi chặn, 8 lỗi lớn và 10 lỗi nhỏ; tất cả đã được xử lý (`design.md` §9).
- **Quyết định** (user chọn các phương án khuyến nghị, 2026-10-21):
  1. **Phát hiện theo nghĩa chặt.** Báo động đầu tiên ở bước ≥ τ mới tính là phát hiện. Báo động trước τ là "báo sớm", báo cáo riêng. Mục tiêu tune của mọi phương pháp dùng định nghĩa này.
  2. **Ngưỡng conformal đặt theo từng scaffold.** Hiệu chỉnh gộp mọi scaffold là phân tích độ nhạy. Với SWE-agent ở α = 0,05, 3/5 lượt test có ngưỡng = ∞.
  3. **Baseline luật cố định = StuckDetector của OpenHands.** Port luật 1, 2 và 4, license MIT. Báo cáo 2 chế độ: nguyên bản và hiệu chỉnh conformal.
  4. **CodeTracer:** chỉ trích số "theo tác giả", kèm lý do không so trực tiếp được:
     - F1 của họ đo độ trùng tập bước, không phải bước lỗi đầu tiên;
     - công thức trong README chỉ đạt tối đa 40,50 trên `verified`;
     - split đánh giá không rõ;
     - chế độ batch trong code dựng cây phân tích từ nhãn.
     - Định vị đo bằng τ̂. F1 theo README đặt ở phụ lục.
  5. **Thêm baseline B0 "đếm bước"** vào họ kiểm định chính. Lý do: run F⁺ dài hơn run S (trung vị 34 so với 25 step).
  6. **Hiệu chỉnh trên 1 run S mỗi task**, để đảm bảo PFA vẫn hợp lệ khi các run cùng task gom cụm. Hiệu chỉnh trên mọi run S là phân tích độ nhạy.
  7. **#11 với mini-SWE-agent:** chỉ để trống 12 feature suy ra từ nội dung sửa. Giữ các feature "có sửa file" và kênh test.
  - User duyệt toàn bộ thiết kế và bản nháp Phần B.
- **Phương án đã cân nhắc:** bảng §5 của `design.md`, và các phương án khác của 7 điểm trên:
  - phát hiện theo nghĩa rộng;
  - hiệu chỉnh gộp mọi scaffold, hoặc theo scaffold × benchmark;
  - luật cố định tự thiết kế, hoặc thêm luật của Gemini CLI/Cline;
  - chỉ trích số CodeTracer, hoặc đặt cạnh số của mình;
  - B0 chỉ dùng trong phân tích độ nhạy, hoặc không thêm;
  - hiệu chỉnh trên mọi run S, hoặc trên max theo task;
  - để trống cả nhóm A-edit, hoặc cả kênh artifact.
- **Thay thế một phần:**
  - **#8:**
    - kiểm định McNemar → kiểm định hoán vị đổi dấu ở mức task, vì 1.012 run F⁺ chỉ đến từ 271 task;
    - danh sách baseline thêm B0;
    - "FSM cycle-rate" là monitor dạng luật của bài gốc, được validate theo các điểm vận hành ở Table 40/41/25.
  - **Plan v2:**
    - dòng CodeTracer của RQ2 và A14;
    - thứ tự trong P2: Phần B chốt trước mọi metric tính theo nhãn, kể cả inner CV;
    - điểm dừng của P3;
    - vai trò fold của RQ3.
- **Hệ quả:**
  - Plan tổng thể được cập nhật theo `design.md` §6.
  - Thứ tự còn lại của P2:
    1. viết plan thực thi P2, user duyệt;
    2. code theo TDD;
    3. probe ruff không dùng nhãn;
    4. validate FSM trên nebius;
    5. smoke test các baseline, không tính metric;
    6. code review;
    7. chốt Phần B và commit;
    8. sau đó mới chạy inner CV.
  - Bước 1–7 xong ngày 2026-10-21: Phần B chốt ở commit `36dbd4c`, code ghim `a18de8c`. Lúc commit, `results/` chưa có run nào tính metric theo nhãn trên CodeTraceBench.

---

## #14 — Sửa định nghĩa baseline và feature sau code review P2 (2026-10-21)

- **Căn cứ:**
  - Code review Task 12 của `plans/2026-10-21-p2-implementation.md`: 50 ứng viên, mỗi ứng viên được một agent kiểm chứng tái hiện bằng code; 4 bị bác.
  - Bằng chứng nằm trong `design.md` §4.1, §4.4 và §10. Số trên dữ liệu thật chỉ đếm trên nội dung step và cột `include`, **không dùng nhãn**.
- **Quyết định** (user chọn cả 4 phương án khuyến nghị qua AskUserQuestion, 2026-10-21):
  1. **B1 luật 2 theo bản gốc.**
     - "Observation lỗi" chỉ gồm step `rejected` và 3 thông báo SyntaxError của IPython.
     - Ở OpenHands @18365e0, lỗi editor là `FileEditObservation`, không phải `ErrorObservation`. Câu "gần với ErrorObservation" của bản nháp là sai.
     - Trên OpenHands, B1′ báo động ở 35 thay vì 44 run.
  2. **B1 so output khi thiếu exit code.**
     - Áp dụng cho 100% step shell của SWE-agent và Terminus2.
     - Nếu không, luật 1 thành "4 lệnh giống nhau": trên Terminus2, B1′ báo động ở 158/917 run, 140 trong đó là 4 lần chờ trong khi màn hình vẫn đổi.
  3. **Khóa action của `think` gồm `message`.** Nếu không, 1.318 step think có chung một khóa. Thay đổi ảnh hưởng `p_rep_cmd20`, `p_rep_consec` và B1.
  4. **B4 tune u_min theo từng scaffold** (5 giá trị × 4 scaffold).
     - Lý do: Terminus2 có tối đa 4 ký hiệu phân biệt mỗi run, nên một u_min chung ≥ 5 tắt thành phần cycle trên mọi run Terminus2.
- **Phương án đã cân nhắc:**
  - Giữ đúng chữ của design và ghi thành hạn chế.
  - Với (2): so cả `message`, nhưng vị trí `message` phụ thuộc adapter.
- **Thay thế một phần:**
  - #13 / `design.md` §4.1: định nghĩa "observation lỗi" và "giống nhau" của B1.
  - §2.1: khóa action.
  - §4.4: u_min của B4.
- **Hệ quả:**
  - Phần B ghi 4 điểm này vào mục "Thay đổi so với bản nháp" và sửa phụ lục (u_min của B4).
  - Bảng feature dựng lại: `results/p2-features/20261021-142721_seed0` (code `f6b57bf`).
  - Ước lượng chi phí tune Dubey được sửa: khoảng 25–46 giờ thay vì 1,5 giờ. Plan P3 phải gom nhiều cấu hình vào một lần gọi runner.

---

## #15 — Ảnh chụp màn hình Terminus2 và giữ B4 sau review cuối P2 (2026-10-21)

- **Căn cứ:**
  - Review cuối toàn nhánh của `plans/2026-10-21-p2-implementation.md` (Task 13): một subagent context sạch xem `cbd67e9..cc8a7b1`. Kết quả: 0 lỗi Critical, 3 Important, 6 Minor.
  - Các lỗi được tái hiện độc lập trước khi quyết. Số trên dữ liệu thật chỉ đếm trên nội dung step, **không dùng nhãn**.
  - Kết quả validate B4 trên nebius: `docs/2026-10-21-fsm-validation/notes.md`.
- **Quyết định** (user chọn phương án khuyến nghị qua AskUserQuestion, 2026-10-21; điểm 1 hỏi hai lần):
  1. **Ảnh chụp màn hình Terminus2** (`design.md` §2.1). Terminus2 không có exit code, nên quy tắc này quyết định `p_err`, các feature chuỗi lỗi, B2 và B3 trên Terminus2.
     - **Lần 1, sau review cuối:** phần đem trừ = màn hình đầy đủ gần nhất cộng mọi output mới từ sau nó, giữ tối đa 20.000 ký tự cuối.
       - Bản trước chỉ trừ observation ngay trước. Khi observation đó chỉ là output mới, lỗi cũ còn hiện trên màn hình bị đếm lại là lỗi mới. Ví dụ: một lần chờ `apt-get update` chạy tốt bị tính lỗi vì dòng `wget: command not found` từ 4 step trước.
       - Câu hỏi lúc đó ghi "khoảng 144 step có `p_err` = 1 sai" (đếm khi review) và "lỗi lặp lại mà bản cũ đã trôi khỏi màn hình vẫn bị bỏ sót, như hiện nay".
     - **Lần 2, sau khi đo trên bảng feature dựng lại ở `ff46496`:** 143 step đổi `p_err` từ 1 sang 0. Phân tích vị trí dòng lỗi trên màn hình xếp 107 step là lỗi cũ hiện lại (sửa đúng) và 36 step là lỗi mới bị trừ nhầm: agent chạy lại cùng lệnh hỏng và ra cùng dòng lỗi, mà dòng cũ giống hệt nằm trong phần đem trừ.
       - Câu "như hiện nay" ở lần 1 là sai: phép trừ rộng hơn làm giới hạn này nặng hơn, đúng vào kiểu lặp lỗi mà detector cần bắt.
       - User chọn thêm bước neo: màn hình còn echo lệnh của step thì chỉ lấy các dòng sau echo cuối; không thấy echo thì trừ như lần 1.
     - **Số đo** (`results/p2-screen-rule/20261021-155804_seed0`, mọi run Terminus2, chỉ nội dung step): số step có `p_err` = 1 là 3.502 theo quy tắc bản nháp, 3.359 sau lần 1, 3.339 sau lần 2. Quy tắc chốt giữ `p_err` = 0 cho cả 107 lỗi cũ và lấy lại 20/36 lỗi mới. Còn bỏ sót 16, khi echo đã trôi khỏi màn hình hoặc step đang chờ. Bước neo đổi thêm 82 step khác; kiểm tay 6 mẫu đều đúng.
  2. **Giữ B4 trong họ kiểm định chính** như thiết kế (5 so sánh).
     - Ở cùng ngưỡng, recall của B4 trên nebius thấp hơn số công bố 5,9–22,8 điểm %; precision cao hơn ở 4/5 ngưỡng. Bài gốc không công bố công thức cycle rate, nên chưa rõ lệch do đâu.
     - Lệch này được báo cáo thành giới hạn. Ngưỡng conformal vẫn giữ PFA của B4 không vượt α, nên so sánh vẫn cùng điều kiện.
     - Citation Cho et al. (arXiv 2608.23670) chưa được user xác minh.
- **Phương án đã cân nhắc:**
  - Với (1), lần 1: giữ quy tắc như chữ và ghi thành giới hạn. Lần 2: giữ phép trừ của lần 1, chỉ sửa mô tả và ghi 36 lỗi mới bị trừ nhầm thành giới hạn.
  - Với (2): B4 chỉ báo cáo mô tả, họ chính còn 4 so sánh; hoặc bỏ B4.
- **Thay thế một phần:** `design.md` §2.1, quy tắc ảnh chụp toàn màn hình.
- **Hệ quả:**
  - Code: lần 1 ở commit `ff46496`, cùng các sửa khác của review cuối (cargo, `r_path_task` với dotfile, `shlex` với dòng quá dài, guard NaN); bước neo ở commit `a18de8c`. Phần B ghim `a18de8c`.
  - Bảng feature dựng lại: `results/p2-features/20261021-155710_seed0`. Validate FSM chạy lại: `results/p2-fsm-validation/20261021-155849_seed0`, bảng trùng run trước. Hai run ghi code `a407d5b`, có `qcd/` trùng `a18de8c`.
  - Phần B ghi (1) vào nhóm C, điểm 19, và ghi (2) vào điểm 21. User duyệt bản chốt; Phần B commit ở `36dbd4c`.

## #16 — Thiết kế P3 và amendment 1 của Phần B (2026-10-21)

- **Căn cứ:**
  - Thiết kế `docs/2026-10-21-p3-design/design.md`, sau review 3 vòng (§10). Vòng 3 do một subagent context sạch làm: 0 lỗi Critical, 4 Important, 9 Minor, đều đã xử lý trong thiết kế.
  - Amendment `docs/2026-10-21-p3-design/preregistration-part-b-amendment-1.md`, làm trước mọi bước của P3. Lúc đó chưa có run nào tính metric theo nhãn trên bất kỳ fold nào.
- **Quyết định** (user chọn phương án khuyến nghị qua AskUserQuestion, 2026-10-21):
  1. **Điểm dừng (i)** (Phần B §9 ghi chưa đủ):
     - kiểm mọi phương pháp có hiệu chỉnh conformal (M1, M2, B0–B4), ở seed 0;
     - gộp 5 fold hiệu chỉnh theo từng scaffold, ở α = 0,05 và 0,1;
     - chỉ gộp fold có ngưỡng hữu hạn; không fold nào có thì ghi "không kiểm được";
     - phản ứng định trước: debug; không tìm ra lỗi code thì báo user, giữ nguyên ngưỡng, chạy tiếp.
  2. **Kiến trúc:**
     - một bộ điều phối chung cho 8 phương pháp (`qcd/p3.py`, `qcd/models.py`, `qcd/gbdt.py`); runner của Dubey chạy theo lô;
     - luồng: tune M1, B0, B1 → điểm dừng (ii) → tune M2, B2, B4, B3 → train lại, hiệu chỉnh, điểm dừng (i);
     - P3 ghi thống kê của fold test nhưng không tính metric nào trên đó; P4 mới tính.
  3. **Chi tiết cài đặt mà Phần B không ghi:** D1–D16 của thiết kế. Ví dụ: cách rút 30 cấu hình, tham số cố định của LightGBM, pipeline của M2, warm-up của B4 trên S ∪ F⁺, so hòa sau khi làm tròn 9 chữ số.
  4. **Amendment 1 của Phần B:**
     - E1: điểm dừng (i) như điểm 1;
     - E2: quy tắc cho run lỗi và cấu hình lỗi;
     - E3: đính chính câu lý do ở Phần B §4 về việc chọn u_min theo scaffold. Quy tắc chọn giữ nguyên.
- **Phương án đã cân nhắc:**
  - Điểm dừng (i): chỉ kiểm M1; kiểm mọi phương pháp × 5 seed.
  - Kiến trúc: mỗi phương pháp một script; `GridSearchCV`.
  - Chỉ ghi cách hiểu điểm dừng (i) trong thiết kế, không viết amendment. Không chọn, vì câu chữ của Phần B §9 có thể đọc là kiểm riêng từng fold, nên gộp fold phải công khai như một amendment.
- **Hệ quả:**
  - Amendment 1 commit cùng quyết định này, trước mọi run `p3-*`.
  - Plan thực thi P3: `plans/2026-10-21-p3-implementation.md`, viết sau quyết định này, user duyệt trước khi chạy.
  - Chi phí ước 4–6 giờ thực, chạy qua đêm. Bước đầu của plan đo lại; vượt 24 giờ CPU thì hỏi user.

## #17 — Kết quả P3: ghi nhận PFA điểm > α của baseline, sang P4 (2026-10-22)

- **Bối cảnh:** P3 chạy xong (`results/p3-final/20261022-003359_seed0`). Điểm dừng (i) ở seed 0 không kích hoạt. Theo amendment 1 E1.2, seed 1–4 chỉ báo kèm. Ở các seed này, ô B1 / mini-SWE-agent / α = 0,1 kích hoạt ở seed 1 và 2. Ở seed 0, 10 ô baseline có PFA điểm > α nhưng cận dưới CI ≤ α; M1 và M2 không có ô nào như vậy. Số chi tiết ở mục P3 của plan tổng thể.
- **Quyết định** (user chọn phương án khuyến nghị qua AskUserQuestion, 2026-10-22): ghi nhận, không debug, lập plan P4.
- **Phương án đã cân nhắc:** debug chỉ đọc trên fold hiệu chỉnh trước P4 (chấm điểm và hiệu chỉnh của B1/B2 ở mini-SWE-agent). Không chọn, vì:
  - thủ tục đã đăng ký cho seed 0 quyết định (E1.2), và E1.7 chỉ yêu cầu debug khi điểm dừng kích hoạt;
  - nếu PFA thật cao hơn α thì baseline được lợi, không phải M1.
- **Hệ quả:**
  - Bài nêu các ô này ở phần giới hạn, cùng giới hạn E1.8: CI không phản ánh độ biến thiên của nửa hiệu chỉnh, và hai nửa cố định qua các seed.
  - Plan P4 báo PFA trên fold test cho mọi phương pháp.

## #18 — Thiết kế P4 và amendment 2 của Phần B (2026-10-22)

- **Căn cứ:**
  - Thiết kế `docs/2026-10-22-p4-design/design.md`, sau review 3 vòng (§10). Vòng 3 do một subagent context sạch làm: 0 lỗi Critical, 6 Important, 17 Minor, đều đã xử lý trong thiết kế.
  - Amendment `docs/2026-10-22-p4-design/preregistration-part-b-amendment-2.md`, làm trước mọi bước của P4.
    - Lúc đó chưa có metric nào tính trên run trong vai trò fold test.
    - Những gì đã thấy (mục tiêu inner CV, PFA trên nửa đo của fold hiệu chỉnh, số task theo fold) được ghi trong amendment.
- **Quyết định** (user chọn phương án khuyến nghị qua AskUserQuestion, 2026-10-22):
  1. **Mốc đóng băng:**
     - train xong mọi thứ cần train (ablation A1–A3, hai ablation mô tả, biến thể thêm chỉ số bước k, RQ3);
     - commit amendment 2 và code đánh giá;
     - rồi mới mở fold test, trong một run đánh giá.
  2. **CI** tính cho trung bình 5 seed: bootstrap theo cụm task, mỗi lần rút lại thì tính metric từng seed rồi lấy trung bình. Clopper–Pearson tính theo từng seed.
  3. **Kiến trúc:**
     - `qcd/p4.py` (train) dùng lại các khối của `qcd/p3.py`;
     - `qcd/metrics.py` (hàm thuần) và `qcd/p4_eval.py` (đánh giá, độ trễ) tách riêng;
     - `qcd/models.py` sửa 1 dòng để biến thể có số cột khác 49 fit được.
  4. **Tune lại** hai ablation mô tả (bỏ A-edit, bỏ A-test) và biến thể thêm k, như A1–A3.
  5. **RQ3 (b)** chỉ dùng n đủ task ở cả 5 fold: OpenHands 20, 50, 100; mini-SWE-agent 20, 50; Terminus2 và SWE-agent 20.
  6. **Thêm phân tích mô tả** "phát hiện ở PFA khớp nhau": ngưỡng oracle đặt trên run S của fold test, không kiểm định (amendment 2 E10). Lý do: trả lời câu hỏi khó nhất của phản biện vòng 3 (chênh lệch PFA lẫn vào chênh lệch tỷ lệ phát hiện).
  7. **Các chi tiết còn lại:** P4-D1 đến P4-D19 của thiết kế; amendment 2 E1–E9.
- **Phương án đã cân nhắc:**
  - Đánh giá RQ2 trước, train ablation và RQ3 sau.
  - CI theo từng seed, bảng chính dùng seed 0.
  - Dùng cấu hình của M1 cho biến thể mô tả.
  - Với n chỉ đủ ở một số fold: vẫn gộp các fold đủ task.
  - Không thêm phân tích ở PFA khớp nhau, chỉ ghi giới hạn.
  - Viết P4 độc lập; train và đánh giá chung một run.
- **Thay thế một phần:** dòng A20 của plan tổng thể. Bản cũ ghi "cân nhắc bỏ feature mô tả task"; nay không sửa M1 vì cờ A20, mà báo A3 cạnh M1 (amendment 2 E5.8, E9.3).
- **Hệ quả:**
  - Amendment 2 commit cùng quyết định này, trước mọi run `p4-*`.
  - Plan thực thi P4 `plans/2026-10-22-p4-implementation.md` viết sau quyết định này; user duyệt trước khi code.
  - Chi phí ước khoảng 3–4 giờ máy.

## #19 — Xếp loại hai thay đổi sau E1 của P4 (2026-10-22)

- **Căn cứ:**
  - Báo cáo số liệu P4 `docs/2026-10-22-p4-results/report.md`, mục 1.3, 7 và 10.
  - Review vòng 3 của báo cáo và review toàn nhánh (cả hai do subagent context sạch làm) đều chỉ ra hai thay đổi xảy ra sau khi đã mở fold test.
- **Quyết định** (user chọn phương án khuyến nghị qua AskUserQuestion, 2026-10-22):
  1. Bản sửa `render_report.py` (commit `3ae69f9`) là **lỗi code theo amendment 2 E9.1**.
     - Bản sửa thêm giá trị từng seed của section `rq3a` và `oracle` vào phụ lục. Thiếu các giá trị này là lệch P4-D10.
     - Không chạy lại E1, vì `table.csv` của E1 đã có các giá trị đó. Không số nào đổi.
  2. Mục 7 của báo cáo (các ô mà phương pháp khác có số thuận chiều hơn M1) là **phần trình bày**, không phải phân tích mới theo E9.2.
     - Mục này chỉ đọc lại số đã có, không thêm metric.
     - Tiêu chí được chọn sau khi thấy E1, và báo cáo ghi rõ điều đó.
- **Phương án đã cân nhắc:** viết amendment 3 cho một hoặc cả hai thay đổi, ghi rõ "đã thấy kết quả trên fold test".
- **Hệ quả:**
  - Không có amendment 3.
  - Báo cáo P4 vẫn chờ user duyệt (P4-10).

## #20 — Duyệt báo cáo số liệu P4 (2026-10-22)

- **Căn cứ:**
  - Báo cáo `docs/2026-10-22-p4-results/report.md`, kèm `bang-chinh.md`, `phu-luc.md` và `llm-reference.md`.
  - Báo cáo đã qua review 3 vòng và review toàn nhánh (mục 10 của báo cáo), và theo #19.
- **Quyết định:** user duyệt báo cáo số liệu P4 (P4-10).
- **Hệ quả:**
  - Đạt mốc P4 ("kết quả chính") của plan tổng thể. Theo #6, bắt đầu chuẩn bị bản arXiv; trước khi đăng phải kiểm chính sách preprint của tạp chí đích (Q5).
  - Citation trong `llm-reference.md` vẫn ghi "chưa xác minh" cho tới khi user tự tra (CLAUDE.md §1).
  - Các điểm hoãn của review toàn nhánh chưa làm. Trong đó, guard kiểm toàn vẹn đầu vào của E1 phải thêm trước mọi lần chạy lại E1.

## #21 — Phạm vi và cách làm bản arXiv v1 (2026-10-23)

- **Căn cứ:**
  - #6, #20.
  - Khảo sát ngày 2026-10-22:
    - `docs/2026-10-22-arxiv-prep/novelty-scan.md`: công trình mới trùng hướng.
    - `docs/2026-10-22-arxiv-prep/venue-check.md`: chính sách tạp chí và arXiv.
  - Thiết kế `docs/2026-10-22-arxiv-prep/design.md`.
- **Quyết định** (user chọn qua AskUserQuestion, ngày 2026-10-22 và 2026-10-23):
  1. Bản v1 viết tiếng Việt trước (giữ #4), gồm RQ1–RQ3 và độ trễ đo offline (E2). Plugin và RQ4 (P5) để dành cho bản tạp chí và arXiv v2.
  2. Tạp chí đích (Q5) chốt sau khi hỏi GVHD. Trong lúc chờ, bản Anh dùng template Springer `sn-jnl`, dùng chung cho EMSE, ASE và SQJ.
  3. Định vị lại đóng góp, bỏ mọi claim "đầu tiên". Câu hỏi "vì sao cần CUSUM" trả lời bằng A4 (Phần B §7, đã pre-register). Không có amendment 3, không chạy thêm thực nghiệm.
  4. Bản Việt viết bằng Markdown trước. Cách làm bản Anh (mặc định viết thẳng LaTeX) được xác nhận lại khi tới bước đó.
  5. Mỗi chương có plan riêng, user duyệt trước khi viết.
- **Phương án đã cân nhắc:**
  - (1) Viết thẳng tiếng Anh; hoặc chờ xong P5 rồi mới viết.
  - (2) EMSE (Claude khuyến nghị); ASE; TSE (phần vượt 12 trang sau dàn trang tính 220 USD/trang).
  - (3) Thêm một so sánh khám phá qua amendment 3.
    - Lúc đầu user chọn phương án này, khi Claude báo sai rằng mọi biến thể của M1 đều dùng CUSUM.
    - Claude đính chính rằng A4 chính là so sánh đó (commit `13140d6`). Sau đó user chọn lại: dùng A4.
    - So sánh huấn luyện bằng nhãn kết cục run thay cho τ để dành cho bản tạp chí nếu cần.
  - (4) Cả hai bản bằng LaTeX; hoặc cả hai bằng Markdown rồi chuyển sang LaTeX bằng pandoc.
  - (5) Duyệt outline một lần thay cho plan từng chương.
- **Hệ quả:**
  - Thêm thư mục `manuscript/` (design §5.1).
  - Plan thực thi `plans/2026-10-23-arxiv-v1.md` được viết sau khi user đọc design doc. User duyệt plan trước khi viết bản thảo.
  - Plan tổng thể thay đổi:
    - bản arXiv v1 đi trước P5 và trước bản tiếng Anh đầy đủ của P7;
    - P6 (bản thảo tiếng Việt) bắt đầu với phạm vi RQ1–RQ3.
  - Repo `pvdrh/paper_ai` đang private. Cách công bố code phải quyết trước khi đăng (design §8).

## #22 — Một run mô tả dữ liệu cho chương 06, ngoại lệ của "không chạy thêm" ở #21 (2026-10-23)

- **Căn cứ:**
  - Plan chương 06 `plans/2026-10-23-arxiv-ch06-thiet-ke-thuc-nghiem.md`, mục 2, điểm 1.
  - Phần A §5 yêu cầu báo số run vi phạm τ ≤ `step_count`. Chưa run nào trong `results/` ghi số này; bảng đếm của P1 không tách được bộ lọc này.
  - Chương 05, mục 5.2, viết "run F⁺ thường dài hơn run S (mục 6.1)". Số duy nhất hiện có nằm ở `results/p2-design-stats/20261021-094740_seed0`, run trước P3, ngoài danh sách nguồn của design arXiv §5.2.
- **Quyết định** (user trả lời "duyệt" ở checkpoint C3 của chương 06, ngày 2026-10-23; lời trình nêu rằng "duyệt" nghĩa là chọn phương án A):
  - Chạy một run mô tả `results/p1-describe-arxiv/…`, bằng script `docs/2026-10-23-arxiv-ch06/scripts/describe_arxiv.py` có test, commit trước khi chạy.
  - Run chỉ đọc `runs.parquet` của P1. Nó ghi số dòng manifest có τ > `step_count`, và trung vị, phân vị 90 của số step theo quần thể trên các run được giữ, gộp và theo scaffold.
  - Run không đọc dự đoán, ngưỡng hay kết quả của phương pháp nào, và không tính metric nào trên fold test.
  - Run được thêm vào danh sách nguồn số liệu của design arXiv §5.2; `check_numbers.py` đọc nó như các run P3, P4.
- **Phương án đã cân nhắc:**
  - (B) Không chạy: ghi việc thiếu số run vi phạm thành sai lệch về báo cáo; trích độ dài run từ `p2-design-stats` (không có trường `code_dirty`).
  - (C) Không chạy, không mở rộng nguồn: bỏ câu về độ dài run ở 6.1 và sửa câu ở 5.2.
- **Thay thế một phần:** #21, điểm 3 ("không chạy thêm thực nghiệm"): thêm đúng một ngoại lệ này. Run này mô tả dữ liệu, không phải thực nghiệm.
- **Hệ quả:**
  - Bảng sai lệch của chương 06 có một dòng cho run này: số mô tả của dữ liệu, bổ sung sau E1 theo yêu cầu của Phần A §5; không phải phân tích mới.
  - Mục 6.1 dùng run này cho số run vi phạm và độ dài run.

---

## #23 — Viết điểm phân biệt (a) sau khi đọc Traverse (2026-10-23)

- **Căn cứ:**
  - Plan chương 03 `plans/2026-10-23-arxiv-ch03-cong-trinh-lien-quan.md`, phương án B (đọc toàn văn 4 công trình mức thấp) và điểm dừng §5.
  - Ghi chú `docs/2026-10-23-related-work-v2/2609.17930-traverse.md` (Rahman et al., v1):
    - Traverse có nhãn lỗi đầu tiên do hai người gán độc lập, người thứ ba phân xử, κ = 0,73 về bước (tr. 7).
    - Phần SWE-bench và TerminalBench lấy một phần từ CodeTracer, nhãn từng bước được "verify and standardize" lại (tr. 6–7). Bộ dùng cùng 4 harness với CodeTraceBench.
    - Traverse chỉ định vị offline; phát hiện online chỉ được nêu là hướng mở (tr. 11, 19).
    - Chưa có link hay giấy phép của bộ dữ liệu.
  - Điểm (a) ở thiết kế arXiv §3 và README ghi chú §6: τ do người gán, kèm phát hiện online trên coding agent.
- **Quyết định** (user chọn "Giữ (a), viết lại chính xác" khi được hỏi ở điểm dừng của chương 03, ngày 2026-10-23):
  - Giữ (a) dưới dạng tổ hợp: đích là τ của CodeTraceBench (bước `incorrect` đầu tiên do người gán), kèm phát hiện online trên coding agent.
  - Câu (a) nói rõ rằng Traverse đã có nhãn cùng loại trên trajectory coding, một phần lấy từ CodeTracer, nhưng chỉ định vị offline.
  - Câu (a) cũng nói rõ rằng công trình có phát hiện online so với nhãn bước thì dùng nhãn do LLM gán (Monitoring Web Agents, AgentForesight) hoặc mốc t_lock (Failure as a Process).
  - Chương 03, mục 3.1 thêm Traverse.
- **Phương án đã cân nhắc:** bỏ (a), chỉ giữ (b) kênh artifact code và (c) ngưỡng conformal theo scaffold; phát hiện online so với τ chỉ được mô tả là thiết lập đánh giá.
- **Hệ quả:**
  - Chương 01 và tóm tắt viết đóng góp theo câu (a) mới, không ngụ ý rằng nhãn lỗi đầu tiên do người gán trên coding agent chỉ có ở CodeTraceBench.
  - Chương 09 thêm giới hạn: bài chưa đối chiếu τ với nhãn của Traverse. Bộ dữ liệu chưa có link công bố, và #21 không cho chạy thêm.
  - Chương 09 nêu thêm khác biệt về định nghĩa: lỗi của Traverse có vế "sends the task away from any path that could still solve it" (tr. 7); card CodeTraceBench không có vế này.

---

## #24 — Dừng bản arXiv v1 để thêm amendment 3 (phân tích khám phá X1–X5) (2026-10-26)

- **Căn cứ:**
  - Đánh giá của Claude ngày 2026-10-26 cho câu hỏi "kết quả này đã đủ để viết báo chưa". Kết luận: đủ cho arXiv v1. Với tạp chí, câu phản biện dễ bị tấn công nhất là tín hiệu của M1 có thể đến từ độ dài run hoặc độ khó task, và bài chưa có số để trả lời câu này.
  - Các câu "chưa" ở bản Việt đã duyệt: mục 8.2 và 9.2.
  - Thiết kế `docs/2026-10-26-amendment-3/design.md` và amendment 3 (bản nháp) cùng thư mục.
- **Quyết định** (user chọn qua AskUserQuestion, ngày 2026-10-26):
  1. Dừng bản v1 sau Task 17, bước 2 của plan arXiv. Phần bổ sung được gộp vào v1.
  2. Phạm vi: user để Claude đề xuất, rồi duyệt X1–X5:
     - X1: báo động trên run S theo tầng độ dài;
     - X2: AUROC trong nhóm (model, task);
     - X3: đối chứng τ giả cho độ nhạy 6;
     - X4: dịch τ ±1–3 step;
     - X5: biến thể M1-out, train bằng nhãn kết cục run.
     
     Không làm X6 (hiệu chỉnh theo scaffold × nhóm task).
  3. M1-out được tune theo mục tiêu không dùng τ.
  4. P5 (plugin và RQ4) không vào v1; để cho v2 và bản tạp chí.
  5. Thiết kế amendment 3 trước, P5 sau.
  6. User duyệt thiết kế ngày 2026-10-26, sau khi thiết kế đã được sửa theo review vòng 3:
     - X2 dùng nhóm (scaffold, task);
     - X1 đọc theo Δ_tầng;
     - X3 lấy τ lùi làm phân tích chính;
     - X4 dùng tập run cố định.
     
     X5 chỉ mô tả, không kiểm định. User chọn phương án này thay cho việc thêm biến thể M1-out-τtune hoặc giữ kiểm định.
- **Phương án đã cân nhắc:**
  - (1) Đăng v1 trước, đưa phần bổ sung vào v2. Đây là phương án Claude khuyến nghị.
  - (1b) Chạy song song nhưng v1 không gồm phần bổ sung. Phương án này bị loại vì khi đăng, v1 sẽ ghi "chưa tính" cho những số đã có.
  - (3) Tune M1-out theo cùng mục tiêu τ như M1.
  - (4) v1 chờ xong P5.
- **Thay thế một phần:** #21, điểm 1 (phạm vi v1) và điểm 3 ("không có amendment 3, không chạy thêm thực nghiệm"). Ngoại lệ chỉ gồm amendment 3 và ba run của thiết kế này.
- **Hệ quả:**
  - Plan arXiv `plans/2026-10-23-arxiv-v1.md` tạm dừng sau Task 17, bước 2. Bước 3 (user tự tra citation) vẫn làm được song song.
  - Task 18–21 chờ plan `plans/2026-10-26-amendment-3.md`. Plan này viết sau khi user duyệt thiết kế.
  - User phải duyệt lại các chương có sửa.
  - Mọi phân tích X1–X5 là khám phá sau khi mở fold test. Bài báo cáo chúng tách khỏi kết quả theo đăng ký, kể cả khi bất lợi cho M1.

---

## #25 — Định vị sau amendment 3, amendment 4 cho X2, tóm tắt (2026-10-26)

- **Căn cứ:**
  - Báo cáo số liệu amendment 3 `docs/2026-10-26-amendment-3/report.md` (commit `4ef4604`), mục 9.1.
  - X3: CI của D chứa 0 ở mọi ô; hiệu tại τ giả trên run S dương.
  - X5: hiệu tỷ lệ phát hiện M1 − M1-out là 0,013 [−0,008; 0,033] ở α = 0,1 và 0,027 [0,011; 0,043] ở α = 0,05; hiệu này nghiêng về M1 theo cấu tạo (amendment 3 F6.7).
  - X2: A_ngắn của M1 là 0,330 [0,259; 0,406]; amendment 3 chỉ khai báo cách đọc khi A_ngắn lớn hơn 0,5.
- **Quyết định** (user chọn qua AskUserQuestion ở ⏸ D3 của plan amendment 3, ngày 2026-10-26; nguyên văn ở `manuscript/review-log.md`, mục "Amendment 3"):
  1. Định vị A: giữ bài toán phát hiện online τ, giữ đóng góp 1–2 ở mục 1.3. X3 và X5 vào mục 9.2 như giới hạn, bằng đúng câu cách đọc của amendment 3.
  2. Viết amendment 4 để thêm cách đọc cho trường hợp A_ngắn nhỏ hơn 0,5, ghi rõ "đã thấy X1–X5". Câu chữ của amendment 4 được user duyệt cùng bản thảo ở ⏸ D4.
  3. Tóm tắt: thêm câu về X3, X5 và cắt khoảng 29 từ ở chỗ khác để giữ ≤ 300 từ; user duyệt câu chữ ở ⏸ D4.
  4. Duyệt báo cáo số liệu và các điểm mặc định: đánh số bảng theo thứ tự xuất hiện, thêm cấu hình M1-out vào Bảng A21, danh sách ô bất lợi vào mục 7.8 (đoạn ngắn) và phụ lục G (đầy đủ), bảng X1 theo scaffold ở phụ lục.
- **Phương án đã cân nhắc:**
  - (1) Định vị B: phát biểu M1 là monitor online cho run hỏng, đánh giá theo mốc τ.
  - (2) Chỉ nêu số của A_ngắn, không thêm cách đọc (Claude khuyến nghị).
  - (3) Câu ngắn hơn chỉ nêu X5; hoặc không thêm vào tóm tắt.
- **Hệ quả:**
  - Plan amendment 3, Task 9: thêm việc áp amendment 4; mọi phần còn lại theo danh sách sửa ở báo cáo mục 9, với phương án A.
  - Amendment 4 là cách đọc sau khi đã thấy số; bài nêu điều này ở mục 6.9 và 9.5.
  - Amendment 4 chốt ở commit `a20619f` ngày 2026-10-26, sau khi user duyệt ở ⏸ D4.

---

## #26 — Làm P5 (plugin, RQ4) trước bản arXiv v1 (2026-10-26)

- **Căn cứ:**
  - Thiết kế `docs/2026-10-26-p5-design/design.md` (bản 2, commit `0324189`), review độc lập `review-doc-lap.md` cùng thư mục.
  - #0, #8, #9, #10, #11, #12, #21, #24.
- **Quyết định** (user chọn qua AskUserQuestion, ngày 2026-10-26):
  1. Tạm dừng plan arXiv v1 (đang ở Task 17 bước 3) để làm P5 trước. Claude khuyến nghị làm song song và đăng v1 trước.
  2. Ngưỡng cho Claude Code (A19) hiệu chỉnh trên run Claude Code của bảng xếp hạng Terminal-Bench 2.0 (`ClaudeCode__GLM-4.7`).
  3. RQ4 đo độ trễ và PFA trên Claude Code, qua amendment 5 của Phần B.
  4. Repo plugin riêng, private khi phát triển; mở public và nộp form là bước ⏸ riêng.
  5. Model train lại trên CodeTraceBench, bỏ 89 task có trong TB2.
  6. Hook đồng bộ; spike đo trước, vượt ngân sách thì hỏi lại.
  7. Có đo trên phiên dùng thật, chỉ mô tả (theo plan P5, việc 4).
  8. A12: model chính M1-6 train trên trajectory của cả 6 model nguồn; thêm M1-DS chỉ train trên trajectory của DeepSeek, đánh giá y hệt. User tra điều khoản ở bước mở public rồi chọn bản phát hành. Đây chỉ là lọc dữ liệu train; M1 không gọi API nào.
- **Thay đổi một phần:**
  - #8: chế độ strict đổi từ `PreToolUse` sang `continue: false` (dự phòng: `PreToolUse` dạng exec, `onFailure: continue`).
  - #11/#12 (A12): xử lý theo điểm 8.
  - #21, #24: thứ tự v1 trước P5 đảo lại.
- **Phương án đã cân nhắc:** design §3.
- **Hệ quả:**
  - Plan thực thi `plans/2026-10-26-p5-plugin-rq4.md`.
  - Plan arXiv tạm dừng; tiếp tục sau báo cáo P5 bằng một plan riêng cho bản thảo v2.
  - Trước khi phát hành, user tự tra điều khoản Anthropic và OpenAI (P0 §7).

---

## #27 — Chốt amendment 5 của Phần B (RQ4) (2026-10-27)

- **Căn cứ:**
  - Amendment 5 `docs/2026-10-26-p5-design/preregistration-part-b-amendment-5.md`: bản nháp 3, đã qua tự review 3 vòng và review độc lập 3 vòng, lần cuối kết luận "Ready for user approval".
  - Kết quả spike `docs/2026-10-26-p5-design/spike.md` (commit `d4d36fe`, `b4fefd9`).
  - Thiết kế P5 §5, #26.
- **Quyết định** (user duyệt ngày 2026-10-27):
  1. Chốt amendment 5. Đây là mốc trước run tải đợt 1 (B3a).
  2. **Điểm dừng 1** (user chọn ngày 2026-10-26, "Tối ưu, giữ feature"):
     - giữ hook đồng bộ và đủ 49 feature;
     - tối ưu bằng `python -I -S` và gộp các lần gọi ruff thành một (`prelint`);
     - nếu vẫn vượt ngân sách p95 ≤ 200 ms thì RQ4 báo "không đạt", không nới ngân sách.
     - Cấu hình chọn: exec, `-I -S`, model compact, prelint. p95 trên spike: edit 191,0 / shell 158,6 / view 142,2 ms. Đây là số đo kiến trúc, không phải kết quả RQ4.
  3. **Call bị chặn trước khi chạy** (`<tool_use_error>`) và call bị từ chối quyền (user chọn "Giữ làm step lỗi"): giữ làm step lỗi ở cả hai đường.
     - edit/view thêm tiền tố `ERROR:`;
     - shell và tool khác thành kind `rejected`, dạng có trong dữ liệu train cho lệnh không chạy. Đây là ruling của Claude để đúng ý "step lỗi", vì nếu chỉ ghi mã thoát "không biết" thì feature sẽ coi call là thành công;
     - call bị ngắt giữa chừng bị bỏ ở cả hai đường.
  4. **Nhiều file session chính** (user chọn "Nối theo thời gian, reset W"): sắp theo timestamp, mỗi file bắt đầu đoạn mới, bỏ tool call bị chép trùng.
  5. **Phân loại F:** đọc `exception_type` trong `result.json`; khi thiếu thì lấy dòng kiểu cuối của traceback trong `exception.txt`. Lý do: theo mã nguồn Harbor, file này là traceback đầy đủ.
- **Thay đổi một phần:**
  - design §5.2 (bộ chuyển đổi), §5.1 (cách đọc exception) và công thức MDE §5.4, theo bảng "Chỗ khác design" của amendment;
  - #8: bỏ `onFailure` khỏi `hooks.json`, vì trường này cần Claude Code ≥ 2.1.295 trong khi máy user là 2.1.283.
- **Hệ quả:**
  - Plan `plans/2026-10-26-p5-plugin-rq4.md` đã đối chiếu với spike và amendment (mục "Đã áp dụng" dưới Task 4). Task 5 (tải đợt 1) được chạy.
  - Từ khi tải đợt 2, chỉ được sửa lỗi code; đổi quy tắc phải thành amendment 6 (G8).

---

## #28 — State cục bộ của plugin qcd-monitor: ghi đúng nội dung, tự xóa sau 7 ngày (2026-10-27)

- **Căn cứ:** review Task 8 của plan P5 (`.superpowers/sdd/2026-10-26-p5-plugin-rq4/task-8-review-1.md`, I2).
  - File state mỗi phiên (`${CLAUDE_PLUGIN_DATA}`) lưu toàn bộ `Tracker` của `qcd/features.py`. Tracker cần những thứ này giữa các lô để tính 49 feature:
    - prompt của run hiện tại;
    - output tool gần nhất, tối đa 20.000 ký tự, có thể chứa secret;
    - dòng lỗi;
    - đường dẫn file;
    - tập token.
  - Design §4.4 và README của plugin lại ghi log và state "chỉ gồm feature, điểm, W_k, thời gian, token của prompt và sha256 của model; không ghi nội dung code hay lệnh". Câu này sai với state. Log thì đúng.
  - Bỏ văn bản thô khỏi state đồng nghĩa với sửa Tracker, khi đó feature sẽ lệch với model đã train. Vì vậy không chọn hướng này.
- **Phương án:**
  - (A) ghi đúng nội dung state và tự xóa state cũ hơn 7 ngày;
  - (B) chỉ ghi đúng, người dùng tự xóa;
  - (C) xóa state khi hết phiên bằng hook SessionEnd. Spike chưa kiểm hook này, và phiên resume sẽ mất state.
- **Quyết định** (user chọn A, 2026-10-27):
  - README và design §4.4 ghi đúng: state chứa gì, nằm ở đâu, chỉ ở máy người dùng, không gửi đi đâu, cách xóa.
  - Mỗi lần có prompt mới (`UserPromptSubmit`), hook xóa các file state không cập nhật quá 7 ngày. Phiên resume sau 7 ngày bắt đầu lại từ run mới.
  - Log chỉ ghi loại exception (`type(e).__name__`), không ghi thông điệp của nó, vì thông điệp có thể chứa đường dẫn.
- **Thay đổi một phần:** design §4.4, câu "Log và state". Cùng đợt sửa này, ghi thêm hai giới hạn trong README và design §9, do Claude quyết theo review:
  - **Hook không có hạn chót bên trong** (design §4.4 S2). Thêm hạn chót sẽ làm feature đổi khi máy tải nặng, trái với G6.1 của amendment 5 ("ruff lỗi thì quay về đường gốc"). Vì vậy giữ timeout 30 s của `hooks.json`. Khi bị Claude Code ngắt, lô đó không vào state.
  - **Script hook bị mất** (ví dụ thư mục cache plugin bị xóa giữa phiên): Python thoát mã 2, và Claude Code chặn prompt cho tới khi tắt plugin.
- **Hệ quả:**
  - Sửa code plugin ở vòng sửa của Task 8, trước commit đóng băng (Task 10).
  - Quyết định đóng băng mà plan và amendment 5 gọi là "#28" sẽ mang số **#29**.

---

## #29 — Đóng băng code P5 trước khi tải kết cục TB2 (2026-10-27)

- **Commit đóng băng:** `36cf0f4` ("fix(plugin): sửa theo code review trước đóng băng …"), là commit code cuối cùng trước commit ghi quyết định này. Mốc này dùng cho `--freeze` của run tải đợt 2 (Task 11).
  - Amendment 5 và plan gọi quyết định này là "#28". Số đổi thành #29 vì #28 đã dùng cho state của plugin.
- **File được ghim:**
  - `qcd/claude_code.py`, `qcd/tb2.py`, `qcd/p5.py`, `qcd/gbdt.py`, cùng các module `qcd` mà chúng dùng;
  - `plugin/`: `.claude-plugin/plugin.json`, `hooks/hooks.json`, `scripts/qcd_hook.py`, `skills/qcd-status/SKILL.md`, `README.md`, `export.py`;
  - test: `tests/test_claude_code.py`, `tests/test_tb2.py`, `tests/test_p5.py`, `tests/test_gbdt.py`, `tests/test_plugin.py`.
  - Toàn bộ test: 350 passed, chạy lúc HEAD = `36cf0f4`.
- **Review đã chạy:**
  - Task 5–9: mỗi task có một review spec và chất lượng riêng, cùng các vòng sửa và kiểm lại. Biên bản ở `.superpowers/sdd/2026-10-26-p5-plugin-rq4/task-*-review-*.md`, là thư mục làm việc, không commit.
  - Sửa đáng kể trước đóng băng:
    - Task 8: README ghi đúng giới hạn và dữ liệu cục bộ (#28); `/qcd-monitor:qcd-status`; lô subagent không ghi state.
    - Task 9: đưa code về đúng câu chữ amendment 5 ở bốn chỗ: G4.1 đếm trial lỗi; G5.3 e_j = 0 khi h = +∞, ghi theo seed; G6.4 tự kiểm trên đúng trial phát lại; G6.8 ghi phiên bản ruff và Python. Thêm smoke test đầu-cuối cho `rq4` và `latency` trên cây trial tổng hợp.
  - **Code review cuối** (skill `code-review`, mức high, `094e401..36cf0f4`, phạm vi theo plan) có 10 phát hiện:
    - Sửa 4:
      - lô subagent thoát sớm, khớp G6;
      - lỗi tạm thời của `ruff --version` không ghi nhớ cho cả phiên;
      - xóa cả file `.tmp` cũ, theo #28;
      - `export.py` bỏ `model/` và `vendor/` có sẵn trong repo.
    - Để nguyên 6, kèm lý do:
      - cách đọc dự phòng `exception.txt` có thể bắt nhầm dòng tiếp theo của thông điệp nhiều dòng. Quy tắc này chép nguyên văn G1.5 nên không đổi; data card đợt 2 sẽ đếm số trial phân loại bằng đường dự phòng;
      - NaN trong hook không xảy ra, vì lá cây hữu hạn và c ∈ {3, ∞};
      - ba chỗ chỉ là hiệu năng;
      - `_alarm` trùng ngữ nghĩa với `p3.alarmed`.
- **Run train của Task 7** (`results/p5-train/20261027-105428_seed0`, `…110119_seed0`, code `c597a34`) vẫn hợp lệ: `train()` và `qcd/gbdt.py` không đổi giữa `c597a34` và `36cf0f4`, đã kiểm bằng diff.
- **Từ đây** (amendment 5 G8):
  - Tới khi bắt đầu tải đợt 2, quy tắc chỉ đổi qua G2.10 hoặc G2.11. Mọi sửa khác chỉ được là sửa lỗi code, và đều ghi thành mục "Làm rõ trước RQ4".
  - Từ khi bắt đầu tải đợt 2, chỉ còn sửa "lỗi code" theo G9.

---

## #30 — Duyệt báo cáo số liệu RQ4 của P5; trung bình 5 seed của Bảng 5; số phát lại theo từng phần (2026-10-27)

- **Căn cứ:** báo cáo `docs/2026-10-27-p5-results/report.md` và `bang.md` (Task 13 của plan P5), đã qua review 3 vòng; vòng 3 bằng subagent context sạch (mục 8 của báo cáo). Hai run: `results/p5-rq4/20261027-141314_seed0` và `results/rq4-latency/20261027-172338_seed0`, cùng code `1e8ef5e`, `code_dirty: false`, diff `qcd/` và `plugin/` từ mốc đóng băng `36cf0f4` (#29) rỗng.
- **Quyết định 1 — user duyệt số liệu của báo cáo** (2026-10-27). Báo cáo không kết luận phương pháp nào tốt hơn (CLAUDE.md §4); lý do đóng gói M1 vẫn là #0, không phải số RQ4 (design §11).
- **Quyết định 2 — trung bình 5 seed của Bảng 5 (amendment 5 G5.4 b).**
  - Code `p5.rq4_rows` ghi tỷ lệ báo động trên F và PFA thực đạt của oracle theo từng seed, nhưng không làm bước "rồi lấy trung bình 5 seed". Theo nguyên văn G9, đây là lỗi code.
  - **Phương án:** (A) sửa `rq4_rows` kèm test, chạy lại RQ4 thành run mới, báo cả hai run; (B) sửa ở bước render, vì mọi giá trị từng seed đã có trong `table.csv`.
  - **User chọn B.** `docs/2026-10-27-p5-results/scripts/render.py` lấy trung bình cộng 5 giá trị từng seed; không số nào khác đổi. `render.py` commit cùng `bang.md`. Theo tiền lệ #19.1.
- **Quyết định 3 — tổng hợp thời gian từng phần của phép phát lại** (G6.4, G7), quyết trước khi có phiên thật.
  - Log của hook ở phép đo độ trễ tính toán chỉ nằm ở thư mục tạm; controller đã chép sang `D:\paper_ai_data\processed\p5-latency-hook-logs\20261027-172338_seed0\` (4 lượt, kèm `SHA256SUMS` khớp bản gốc; không commit).
  - **Phương án:** (A) tổng hợp ngay bằng hàm `p5.py real` đã đóng băng trên log observe; (B) không tổng hợp; (C) viết amendment 6.
  - **User chọn A.** Run `results/p5-real-sessions/20261027-180820_seed0` (code `38c9c42`, `code_dirty: false`), `log_dir` là log observe của phép phát lại. Tên run là `p5-real-sessions` vì dùng đúng hàm của G7; `params.json` ghi nguồn. Ở Task 14, thời gian từng phần của phiên thật được đặt cạnh run này, cùng hàm, cùng trường.
- **Ruling của Claude trong lúc review, ghi lại:** danh sách "các ô mà B0 hoặc M1-DS có số thuận chiều hơn M1-6" (mục 7 của báo cáo) không xét tỷ lệ báo động trên F, như báo cáo P4 §7 và amendment 5 G5.1, G5.7.
- **Hệ quả:**
  - Commit báo cáo, `decisions.md` và run tổng hợp phát lại; sang Task 14 (cài qua marketplace private).
  - Glossary cần bổ sung "trial", "lô", "hook", "MDE" và sửa mục "độ trễ tính toán" (RQ4 đo trọn tiến trình hook) trước khi đưa RQ4 vào bản thảo.

---

## #31 — Bỏ phép đo phiên thật (amendment 5 G7; plan P5 Task 14 Step 4) (2026-10-29)

- **Căn cứ:**
  - Task 14 Step 3 đã xong: cài qua marketplace private, 3 chế độ đúng (`docs/2026-10-29-p5-results/cai-dat.md`).
  - Plugin đã bật ở scope `user`, chế độ observe, từ 2026-10-29. Có 2 dòng log phiên thật.
- **Vấn đề:** user không có đủ thời gian cho tối thiểu 3 ngày làm việc (plan, Task 14 Step 4).
- **Phương án:**
  - (A) rút ngắn đến hết 2026-10-30;
  - (B) rút ngắn đến hết 2026-10-29;
  - (C) bỏ phiên thật.
- **User chọn C** (2026-10-29).
- **Thủ tục:**
  - Bỏ G7 là thay đổi phạm vi sau run RQ4, nên theo amendment 5 G9 phải viết thành amendment 6.
  - Amendment 6 ở `docs/2026-10-29-p5-results/preregistration-part-b-amendment-6.md`: user duyệt câu chữ, chốt 2026-11-02. Bản này ghi những gì đã thấy, gồm 2 dòng log phiên thật.
- **Thay đổi một phần:** #26, ở design P5 §1 "đo trên phiên dùng thật" và B9 phần "đo trên phiên thật".
- **Hệ quả:**
  - Plan P5: Task 14 Step 4 ghi "bỏ theo #31". Task 14 xong khi amendment 6 chốt (xong 2026-11-02).
  - Bài:
    - ghi giới hạn "độ trễ tính toán chỉ đo khi phát lại, chưa đo trên phiên dùng thật";
    - khi trích run `results/p5-real-sessions/20261027-180820_seed0`, ghi rõ đó là số phát lại.
  - Không số RQ4 nào đổi.
  - Plugin vẫn cài ở scope `user`. Gỡ hay tắt plugin là việc của user. Lệnh `disable` giữ log; `uninstall` xóa log.

## #32 — Learning curve của M1 (X6), amendment 7 (2026-11-02)

- **Căn cứ:** sau khi thấy mọi kết quả (RQ1–RQ4, X1–X5), user hỏi liệu ít dữ liệu train có phải lý do M1 không phân biệt được với B0 (2026-11-02).
- **Quyết định (user duyệt plan, chọn thực thi Native):** làm phân tích khám phá X6, theo amendment 7.
  - Train M1 trên 25/50/75/100% số task của mỗi fold train.
  - Tune lại ở mỗi tỷ lệ; 5 lượt rút ghép với 5 seed.
  - Fold hiệu chỉnh và fold test luôn đầy đủ.
  - Câu đọc theo g = detect(LC100) − detect(LC50), α = 0,1, viết trước khi chạy (L5).
- **Phương án đã cân nhắc** (plan `plans/2026-11-02-learning-curve.md` A3):
  - giữ cấu hình P3 cho mọi tỷ lệ: không chọn, vì làm đường cong dốc giả;
  - một lượt rút: không chọn, vì bỏ qua biến thiên do lấy mẫu;
  - thêm tỷ lệ 10%: không chọn, vì tune dễ bất định;
  - đánh giá trên fold validation: không chọn.
- **Thủ tục:** thay đổi thủ tục đánh giá nên viết thành amendment 7 (Phần B §10): `docs/2026-11-02-learning-curve/preregistration-part-b-amendment-7.md`, chốt 2026-11-02.
- **Hệ quả:**
  - Thêm `qcd/amend7.py` và `tests/test_amend7.py`; không sửa file nào có sẵn trong `qcd/`, không đụng code P5 (#27, #29).
  - Không số nào đã có đổi.
  - X6 có vào bản thảo hay không: quyết sau khi user duyệt báo cáo.
  - Plan P5 (chờ Task 15) và plan arXiv (dừng ở Task 17 bước 3) không đổi.

## #33 — Duyệt báo cáo X6 (learning curve của M1) (2026-11-02)

- **Căn cứ:** báo cáo `docs/2026-11-02-learning-curve/report.md`, đã qua review 3 vòng và một lượt review độc lập bằng subagent context sạch (mục 6 của báo cáo). Ba run: `results/amend7-tune/20261102-162318_seed0`, `results/amend7-final/20261102-162607_seed0`, `results/amend7-eval/20261102-162639_seed0`, cùng `code_dirty: false`. Tự kiểm L3.1 (sai lệch LC100 so với P3 là 0,0) và L4.3 (0 hàng lệch so với E1) đều qua.
- **Quyết định — user duyệt báo cáo** (2026-11-02).
  - Câu đọc theo L5 là câu 2: g = 0,008 [−0,005; 0,021] ở α = 0,1.
  - CI của g không gồm biến thiên giữa 5 lượt rút (báo cáo §5 mục 3).
  - Báo cáo không kết luận phương pháp nào tốt hơn (CLAUDE.md §4).
- **Chưa quyết:**
  - X6 có vào bản thảo hay không. Nếu có, cần plan sửa chương riêng (mục 7.8 và 9.2 của bản Việt).
  - Có làm amendment 8 (CI gộp biến thiên giữa lượt rút) hay không.
- **Hệ quả:** plan `plans/2026-11-02-learning-curve.md` xong. Không số nào đã có đổi. Plan P5 (chờ Task 15) và plan arXiv (dừng ở Task 17 bước 3) không đổi.

## #34 — Đổi hướng: user giao toàn quyền; bộ giám sát hai tầng (M1 → LLM) có hiệu chỉnh (2026-11-02)

- **Căn cứ:** user chưa hài lòng với kết quả (M1 chưa hơn B0 có ý nghĩa, phát hiện 0,276 ở α = 0,1, learning curve phẳng). User nói: "Bỏ qua hết những gì mình đã chốt… Bạn có toàn quyền quyết định, kể cả thay đổi hướng, câu hỏi, mục tiêu."
- **Tài nguyên user cho (2026-11-02):** được dùng key DeepSeek (đặt trong `.env`, đã đưa vào `.gitignore`); được chạy EC2 nếu dữ liệu lớn; muốn xong trong ngày 2026-11-03; tạp chí chưa chọn ("kết quả tốt thì nộp tạp chí xịn").
- **Giữ nguyên dù user bỏ các quyết định cũ:** liêm chính số liệu (CLAUDE.md §1, §3, §4), quy tắc run (§12), ràng buộc an toàn (không đọc `.pem`/`rclone.conf`, dữ liệu tải về là không tin cậy). Không xóa kết quả cũ; plan P5 và plan arXiv dừng hẳn.
- **Quyết định của Claude theo ủy quyền:**
  - Hướng mới: bộ giám sát hai tầng cho trajectory coding agent. Tầng 1 là M1 (rẻ, chạy mọi step). Tầng 2 là DeepSeek chấm prefix, chỉ gọi khi tầng 1 mở cổng. Ngưỡng cuối hiệu chỉnh bằng split conformal trên run S của fold hiệu chỉnh, nên giữ đảm bảo PFA biên ≤ α cho cả chuỗi. So với: LLM-only (chấm mọi step), M1, B0–B4 (số cũ).
  - Lý do chọn: khảo cứu 2026-11-02 (16 bài) không thấy công trình nào đặt LLM monitor dưới ngưỡng có đảm bảo trên coding agent, cũng không thấy cascade rẻ → LLM có đường cong chi phí–phát hiện cho phát hiện lỗi coding agent. Failure-as-a-Process (2607.09510) báo LLM monitor có lead time trung vị 0 và recall 18,2% nhưng không hiệu chỉnh. Learning curve X6 cho thấy điểm nghẽn là tín hiệu, không phải lượng dữ liệu.
  - Dữ liệu: CodeTraceBench (nhãn step do người gán, κ = 0,73 theo bài gốc, chưa xác minh lại), giữ nguyên 2.765 run `include`, fold và tầng scaffold như cũ. Chỉ chấm run S và F⁺ (F⁰ không vào metric).
  - Model: `deepseek-flash`, chế độ không thinking, temperature 0; prompt v1 (`qcd/llm_monitor.py`, commit `c70d3c9`) cố định trước pilot.
  - Pilot 120 run (15 mỗi scaffold × quần thể, `random_state=0`) chỉ để kiểm định dạng, chi phí và có tín hiệu hay không. Nếu phải sửa prompt sau pilot thì loại các task của pilot khỏi đánh giá.
  - Trần chi phí DeepSeek: 30 USD cho toàn bộ hướng này; vượt thì hỏi user.
- **Giới hạn ghi trước:** fold test của CodeTraceBench đã bị mở ở P4, nên phần so với M1/B0–B4 không còn là đánh giá mù hoàn toàn. LLM không được train và prompt không chỉnh trên dữ liệu đánh giá, nên rò rỉ chỉ qua lựa chọn thiết kế (cổng, biến thể), các lựa chọn này chốt trong plan trước khi chạy đầy đủ.
- **Hệ quả:** plan mới `plans/2026-11-03-llm-cascade.md`. CLAUDE.md §0 sẽ cập nhật khi có kết quả.

## #35 — Kết quả bộ giám sát hai tầng; các lựa chọn Claude làm khi thực thi (2026-11-03)

- **Run:**
  - Chọn γ\*: `results/cascade-gamma/20261103-000441_seed0`.
  - Đánh giá chính: `results/cascade-eval/20261103-013308_seed0` (commit `7f8e54d`, `code_dirty: false`). Run trước `…/20261103-010859_seed0` trùng ở mọi hàng chung.
  - Run đầu `…/20261103-005244_seed0` có metric trùng hoàn toàn với run chính.
- **Báo cáo:** `docs/2026-11-03-llm-cascade/report.md` (user duyệt 2026-11-03, #36).
- **Lựa chọn theo ủy quyền #34**, đều ghi trong plan trước khi chạy đánh giá, trừ mục cuối:
  - Họ kiểm định dùng p hai phía cho cả 5 so sánh (bản đầu của plan ghi một phía cho 4 so sánh).
  - Step bị bộ lọc nội dung DeepSeek từ chối: step đó và mọi step sau của run mang điểm gần nhất, đếm riêng, không tính vào trần 0,5%.
  - Họ kiểm định chỉ so với B0. Lý do: B1–B4 đều thấp hơn B0 ở P4. Điều này khác với cụm "B0–B4" ghi ở #34.
  - Sau run đầu: thêm hàng mô tả ngưỡng (ô h = +∞, ô h = 100) rồi chạy lại để có run sạch. Metric không đổi. Phần cơ chế "trần điểm" trong báo cáo là suy luận hậu nghiệm.
- **Kết quả chính** (α = 0,1, họ chính, p Holm):
  - Phát hiện: L 0,327; C0,5 0,370; M1 0,276; B0 0,245.
  - Cả 5 so sánh có p Holm ≤ 0,013.
  - Ở α = 0,05 (mô tả): L thấp hơn M1; C0,5 − M1 = 0,021 [−0,013; 0,053].
- **Sau 2 review độc lập (Claude quyết theo #34):** thêm phân tích mô tả hậu nghiệm vào run chính (báo cáo §2.8). Kết quả làm yếu thông điệp, và đã đưa vào tóm tắt, mở đầu, kết luận của bản thảo:
  - M1k (không LLM) đạt 0,329 / 0,220.
  - Cổng ngẫu nhiên cùng ngân sách lời gọi đạt 0,337 / 0,194.
  - Quy tắc γ\* áp theo split, không dùng pilot, cho γ = 2.
  - Mô hình chi phí thấp hơn hóa đơn khoảng 19%.
- **Chi phí DeepSeek:** 8,86 USD (token đo × giá thấp điểm), dưới trần 30 USD. Số dư còn 3,75 USD.
- **Chờ user:**
  - duyệt báo cáo;
  - có nạp thêm khoảng 10 USD cho thí nghiệm điểm liên tục hay không (plan `plans/2026-11-03-llm-continuous-score.md`; chạy được trong ngày);
  - chọn tạp chí (Q5);
  - tra các citation đánh dấu `[CITE: …]`/NOT-IN-BIB;
  - quyết có công bố code và điểm theo step (`{{ARTIFACT_URL}}`) hay không — việc công bố ra ngoài cần user cho phép.
- **Hệ quả:**
  - Bản thảo tiếng Anh `manuscript/en/` có đủ mục 0–10 và phụ lục A.
  - Bản Việt cũ (`manuscript/vi/`, hướng M1) không sửa.

## #36 — Duyệt báo cáo bộ giám sát hai tầng; không nạp thêm tiền DeepSeek (2026-11-03)

- **User quyết:**
  - duyệt báo cáo `docs/2026-11-03-llm-cascade/report.md`;
  - không nạp thêm tiền DeepSeek.
- **Hệ quả:**
  - Plan điểm liên tục `plans/2026-11-03-llm-continuous-score.md` không chạy. Giả thuyết "trần điểm" (báo cáo §3, bản thảo §8.1) vẫn là giả thuyết và được nêu là hướng tiếp theo (bản thảo §10).
  - Tổng chi DeepSeek dừng ở 8,86 USD; số dư 3,75 USD không dùng thêm.
  - Kết quả cuối của hướng #34 là run `results/cascade-eval/20261103-013308_seed0`.
- **Còn chờ user:** chọn tạp chí (Q5); tra các citation `[CITE: …]`/NOT-IN-BIB; quyết có công bố code và điểm theo step (`{{ARTIFACT_URL}}`) hay không.

## #37 — Rút bản thảo còn 15 trang hai cột; phần cắt sang tài liệu bổ sung (2026-11-03)

- **User quyết:**
  - bài báo tối đa 15 trang;
  - tính theo khổ hai cột (IEEE/ACM);
  - phần cắt ra chuyển sang tài liệu bổ sung, không bỏ hẳn.
- **Phương án đã trình:** một cột (khoảng 6,5 nghìn từ, cắt khoảng 60%), hai cột (cắt khoảng 40%), hoặc một tạp chí cụ thể; phần cắt bỏ hẳn hay chuyển sang tài liệu bổ sung.
- **Thực hiện** (plan `plans/2026-11-03-manuscript-15p.md`, Claude tự duyệt theo #34):
  - Dựng thử bản đầy đủ bằng IEEEtran journal 10 pt được 19 trang. Bản rút gọn `manuscript/en-short/main/` còn 13 trang, tính cả tài liệu tham khảo; 2 trang dư để dành cho các mục bắt buộc chưa viết.
  - Tài liệu bổ sung `manuscript/en-short/supplement/` (S1–S4) chép nguyên văn các phần đã cắt.
  - Bản đầy đủ `manuscript/en/` giữ nguyên làm hồ sơ.
  - Script dựng PDF: `manuscript/scripts/build_pdf.py`.
- **Hệ quả:** khi chọn tạp chí (Q5) phải dựng lại theo template thật; số trang có thể đổi.

## #38 — Sau review độc lập: làm phân tích Bậc 2 trước khi định vị lại bài; dùng số dư DeepSeek cho test–retest (2026-11-03)

- **Căn cứ:** review độc lập 5 người (`docs/2026-11-03-paper-review/summary.md`). Bốn người review khoa học đều khuyến nghị major revision.
  - Lý do chính: prompt cho LLM biết số bước, trong khi M1 không có đồng hồ; phần lợi của cổng M1 bị nói quá.
  - Đối chiếu số liệu: 920/922 số khớp.
- **Phương án đã trình:**
  - giữ khung hiện tại, thêm cảnh báo;
  - chuyển thành bài đánh giá, lấy M1k làm comparator rẻ chính;
  - làm Bậc 2 (phân tích lại miễn phí trên điểm đã có) trước rồi mới quyết.
- **User quyết:**
  - làm Bậc 2 trước rồi mới quyết cách định vị;
  - đồng ý dùng 3,75 USD DeepSeek còn lại cho test–retest trên một tập con. Việc này điều chỉnh hệ quả "số dư không dùng thêm" của #36; vẫn không nạp thêm.
- **Hệ quả:**
  - Plan `plans/2026-11-03-post-review-analyses.md` (chờ user duyệt).
  - Bậc 1 (sửa văn bản) và việc sửa bản thảo làm sau khi user chọn cách định vị.

---

## #39 — Định vị lại bài sau Bậc 2: bài đánh giá, M1k là comparator rẻ chính (2026-11-03)

- **Căn cứ:** báo cáo Bậc 2 bản 2 (`docs/2026-11-03-post-review/report.md`), run `results/cascade-post/20261103-162445_seed0` và `results/cascade-retest/20261103-175059_seed0`.
  - Q-clock "không chứng minh được": C₀.₅ − M1k = 0,040, p Holm 0,084 ở α = 0,1; L thua M1k có ý nghĩa ở α = 0,05.
  - Theo cách đọc định trước (plan §4J), kết quả này dẫn tới gợi ý chuyển sang bài đánh giá.
- **Phương án đã trình:**
  - A. Giữ khung bộ giám sát hai tầng, thêm cảnh báo. Luận điểm trung tâm không đứng được trước M1k; chọn A là bỏ quy tắc §4J sau khi thấy số.
  - B. Bài đánh giá: dưới kiểm soát báo động sai bằng conformal, LLM chấm từng bước giúp được gì và điều gì giới hạn nó. Claude khuyến nghị B.
  - Không khuyến nghị lấy `Lcs` làm phương pháp chính: tìm ra sau khi xem dữ liệu, chưa có dữ liệu mới để kiểm.
- **User quyết (2026-11-03):** chọn B.
- **Hệ quả:**
  - Bộ hai tầng là một thiết kế được đánh giá, không còn là phương pháp đề xuất. M1k là comparator rẻ chính.
  - `Lcs` và `CK` chỉ nêu như giả thuyết hậu nghiệm, cần kiểm trên dữ liệu mới.
  - Các số [KTP] của báo cáo Bậc 2 phải thành run trước khi vào bài: plan `plans/2026-11-03-ktp-supplement.md` (chờ user duyệt).
  - Sau run bổ sung: plan sửa bản thảo theo B, gộp các sửa văn bản Bậc 1 của review độc lập.
  - Q5 (tạp chí) hỏi GVHD theo khung B.

---

## #40 — Sửa bản thảo 15 trang theo định vị B: tiêu đề, bảng chính, run nhỏ sau checkpoint (2026-11-03)

- **Căn cứ:** plan `plans/2026-11-03-manuscript-b.md`.
- **User quyết:**
  - duyệt plan với tiêu đề (a) *What Limits LLM Monitors of Coding-Agent Runs under Calibrated False-Alarm Control? An Empirical Study*, và bảng chính in cả M1 lẫn M1k;
  - sau checkpoint outline, chọn thêm một run nhỏ thay vì chỉ nêu như giới hạn: run `results/cascade-extra/20261103-195545_seed0`, gồm phát hiện khi không tính báo động ở 3 bước cuối, và độ trùng điểm chấm lại trên bước có điểm > 0.
- **Kết quả:**
  - bản thảo `manuscript/en-short/` theo khung B: bài chính 15 trang, tài liệu bổ sung 16 trang (commit `c7e09f2`);
  - kiểm toán số độc lập: không ô bảng nào sai giá trị;
  - review độc lập định vị: major revision, các điểm sửa được bằng văn bản đã sửa (`docs/2026-11-03-manuscript-b/review.md`).
- **Hệ quả, chờ user:**
  - có chạy thêm hai phân tích reviewer gợi ý không (miễn phí, ngoài plan): hiệu chỉnh lại theo scaffold × họ task (hoặc so riêng TB); thử ngưỡng 1/3/5 bước và vị trí tương đối cho báo động muộn;
  - có thu hẹp tiêu đề (một LLM, một prompt) không;
  - tra trích dẫn (`docs/2026-11-03-manuscript-b/citations-to-verify.md`);
  - Q5 (tạp chí, ẩn danh hai chiều); `{{ARTIFACT_URL}}` (phát hành code và điểm; cần kiểm điều khoản CodeTraceBench và DeepSeek).

## #41 — Sau bản thảo B: hai phân tích reviewer đề nghị, thu hẹp tiêu đề, không phát hành code, bài không ghi phần AI làm (2026-11-04)

- **User quyết** ("Đồng ý theo đề xuất. Không phát hành code. không ghi do AI làm trong bài"):
  - **Hai phân tích.** Làm cả hai phân tích reviewer đề nghị, theo đề xuất của Claude. Plan `plans/2026-11-04-reviewer-analyses.md`, chờ duyệt.
  - **Tiêu đề.** Claude hiểu "theo đề xuất" gồm cả đề nghị thu hẹp tiêu đề. Tiêu đề mới: *What Limits LLM Monitors of Coding-Agent Runs under Calibrated False-Alarm Control? An Empirical Study with One LLM Monitor on CodeTraceBench*. Chỉ cần sửa ở `manuscript/scripts/build_pdf.py`, nên đổi lại dễ.
  - **Không phát hành code và điểm.**
    - Bỏ `{{ARTIFACT_URL}}` ở §6.5 và S2.
    - Bài ghi: prompt ở S4; code và điểm từng bước "available from the corresponding author on reasonable request". Cách viết này do Claude chọn. Nếu user không muốn cam kết cung cấp theo yêu cầu, đổi thành "not publicly available".
  - **Bài không ghi rằng AI làm phần mã hóa định tính.** Ghi chú nháp ở §7 và S3.15 đổi thành "the authors must check the codes of the 30 runs before submission", không nhắc AI.
- **Hệ quả:**
  - **Trước khi nộp, tác giả phải tự kiểm mã hóa 30 run** (`docs/2026-11-03-post-review/qualitative.md`).
    - Câu "A single coder read 30 runs" chỉ đúng khi tác giả đã kiểm và nhận các mã đó.
    - Nếu không kiểm được, bỏ đoạn mẫu định tính khỏi bài.
  - **Chính sách khai báo dùng AI tạo sinh** của tạp chí vẫn áp dụng cho cả bài (nhiều nhà xuất bản như IEEE, Elsevier, Springer Nature có quy định này; cần kiểm đúng chính sách khi chọn tạp chí, Q5).
  - **Còn chờ user:** tra trích dẫn (`docs/2026-11-03-manuscript-b/citations-to-verify.md`); Q5 và ẩn danh hai chiều.
  - **Kiểm sau khi sửa văn bản:** PDF dựng lại, bài chính 15 trang, bổ sung 16 trang; `pin_numbers.py` 135/135.

## #42 — Hai phân tích reviewer đề nghị: chạm điểm dừng, user chọn đo thêm rồi sửa định vị (2026-11-04)

- **Căn cứ:**
  - plan `plans/2026-11-04-reviewer-analyses.md` (user duyệt 2026-11-04; §9 bổ sung sau checkpoint);
  - báo cáo `docs/2026-11-04-reviewer-analyses/report.md`.
- **Kết quả:**
  - Run `results/cascade-rev/20261104-094545_seed0` và `results/cascade-revx/20261104-095756_seed0`, cả hai `code_dirty: false`, tự kiểm qua.
  - **Chạm điểm dừng.** Khi hiệu chỉnh theo scaffold × họ task, ở α = 0,1: L − M1k = +0,072 [0,039; 0,103], C0.5 − M1k = +0,102 [0,069; 0,134]. Run chính (theo scaffold) cho −0,002 và +0,040.
  - **Nguyên nhân.** Hiệu chỉnh theo scaffold để detector rẻ dồn báo động nhầm vào TB: PFA của M1k trên TB là 0,167, của M1 là 0,169.
  - **Bỏ báo động cuối run** (hiệu chỉnh theo họ, mục C): phần hơn của L co lại 30–75% tùy mốc cắt (3 bước: 0,025 [−0,002; 0,051]); C0.5 vẫn hơn M1k ở mọi mốc (3 bước: 0,054 [0,027; 0,081]).
  - **Ở α = 0,05** không detector nào hơn M1k. Bỏ báo động muộn thì L thấp hơn M1k ở 4/5 mốc cắt.
  - **Mốc cắt khi hiệu chỉnh theo scaffold:** kết luận báo động muộn không đổi.
- **User quyết** (sau checkpoint): "Đo thêm rồi sửa". Đo mục C trước, rồi sửa định vị. Bằng chứng chính vẫn là kết quả đăng ký trước; kết quả theo họ gắn nhãn hậu nghiệm, mô tả.
- **Hệ quả trên bản thảo:**
  - Tóm tắt, mở đầu, đóng góp 2, §6.3, §7.1, §8.1 (đổi tên "The clock and the task family are confounded"), §8.5, §9, §10.
  - Tài liệu bổ sung S2.4, S2.5, S3.16 (bảng S16–S18), S3.17 (bảng S19).
  - Bài chính 15 trang, tóm tắt 249 từ, bổ sung 19 trang. Để giữ 15 trang:
    - bảng tóm tắt hai cách hiệu chỉnh chuyển sang Table S16;
    - câu oracle khớp PFA ở §7.1 rút còn một câu kèm con trỏ tới S3.7.
  - Sửa sót của #41: đóng góp 4, §9, §10 còn nói phát hành code và điểm; đã bỏ.
  - Review độc lập: 6 Major (cách kết luận theo mốc cắt, kết quả bất lợi ở α = 0,05, thứ tự phân tích…); đã sửa. `pin_numbers.py` 222/222.
- **Còn chờ user:**
  - tra trích dẫn;
  - Q5 (tạp chí, ẩn danh hai chiều);
  - kiểm mã hóa 30 run;
  - trang trích của hướng dẫn CodeTracer;
  - ghi chú `[CITE: own earlier report — TBD]`;
  - push.

## #43 — Kết luận chính của bài: lợi thế của monitor LLM so với detector rẻ không bền (2026-11-04)

- **Căn cứ:**
  - User hỏi Claude có tự tin với bài không. Claude nêu rủi ro lớn nhất là thông điệp không gọn: tóm tắt có hơn chục con số kèm điều kiện.
  - User giao hai việc: viết lại tóm tắt và mở đầu quanh một kết luận chính, chuyển bớt số sang §7; chạy thêm một lượt review độc lập trên bản hiện tại.
- **Phương án** (Claude đề xuất, user chọn):
  1. **Lợi thế không bền** (chọn): lợi thế của monitor LLM so với detector rẻ mất đi khi detector rẻ biết số bước, và đổi chiều tùy cách nhóm hiệu chỉnh và tùy có tính báo động cuối run hay không.
  2. **Kết quả âm**: monitor LLM một prompt không hơn ổn định detector rẻ có đồng hồ.
  3. **Nút thắt là điểm số**: trần điểm và điểm trôi giữa hai lần chấm.
- **Lý do chọn 1:**
  - Bao được mọi kết quả, kể cả kết quả bất lợi.
  - Khớp §8.1 và §10.
  - Phương án 2 bỏ qua phần hơn của monitor có cổng khi hiệu chỉnh theo họ task. Phương án 3 dựa vào cách khắc phục hậu nghiệm (CUSUM).
- **Hệ quả trên bản thảo** (commit `bbef922`):
  - Tóm tắt (249 từ), mở đầu, §10 viết lại; số chi tiết để ở §7.
  - Thêm câu: mọi hiệu L − M1, L − M1k, C0.5 − M1k chứa 0 khi hiệu chỉnh lại (Bảng S9).
  - Gợi ý cho người đánh giá monitor: comparator biết số bước; hiệu chỉnh trong nhóm đủ lớn; tách báo động cuối run.
  - Không thêm run, không đổi metric.
  - Kiểm số: `pin_numbers.py` 220/220. Bài chính 15 trang.
- **Tiêu đề giữ nguyên** ("What Limits LLM Monitors…?"). Đổi tiêu đề cho khớp kết luận chính là việc của user.
- **Review:** tự review 3 vòng và review độc lập ghi ở `docs/2026-11-03-manuscript-b/review.md` §8.
- **Sau review độc lập** (cùng ngày; `docs/2026-11-04-independent-review/review.md`, major revision): user chọn sửa chữ ngay rồi lập plan lưới độ bền, và đổi nhãn "pre-registered" thành "pre-specified".
  - **Kết luận chính thu hẹp:** "the LLM monitors (L, L2, $C_{0.5}$) had no robust advantage over a cheap detector that knows the step index". Kết quả bền $C_{0.5}$ > M1 ở α = 0,1 đưa vào tóm tắt.
  - **Thêm:** số của L2, M1k ≈ B0 khi hiệu chỉnh theo ô, nhãn khoảng ngưỡng cố định, thước đo "credit-only".
  - Bảng xử lý ở `review.md` §8.5. Pin 233/233, 15 trang.

## #44 — Lưới độ bền và viết lại bản thảo theo định vị A; sửa sau review độc lập lần 2 (2026-11-04)

- **Căn cứ:**
  - plan `plans/2026-11-04-robustness-grid.md` (user duyệt 2026-11-04; quy tắc đọc R1–R3 commit `3a4d9da` trước khi chạy);
  - run `results/cascade-grid/20261104-154601_seed0` (code `2e84d95`, `code_dirty: false`);
  - báo cáo checkpoint `docs/2026-11-04-robustness-grid/report.md`.
- **Kết quả lưới:**
  - Không cặp {L, L2, $C_{0.5}$} − M1k nào hơn bền (R1), nên kết luận chính giữ.
  - $C_{0.5}$ > M1 dương ở cả 6 điều kiện nhưng không bền khi bỏ báo động cuối run theo scaffold.
  - Phép đảo chiều của L − M1k chỉ có khoảng ngưỡng cố định.
  - Theo họ task: L2 hơn M1k với hai loại khoảng ở mọi cách đếm, chỉ trên TB; M1k ≈ B0.
- **User quyết ở checkpoint:**
  - định vị A (giữ kết luận chính, giải thích lại);
  - tiêu đề "Calibration Choices Decide Whether an LLM Monitor Beats Cheap Detectors on Coding-Agent Runs: An Empirical Study with One LLM Monitor on CodeTraceBench";
  - dịch kế hoạch đánh giá thành phụ lục S5. Các phần hành chính bỏ theo #41, phụ lục ghi rõ là đã bỏ.
- **Review độc lập lần 2** (`docs/2026-11-04-robustness-grid/review.md`): major revision.
  - Chữ "mainly" (so sánh phụ thuộc *chủ yếu* vào cách nhóm) không được lưới đỡ, vì cách đếm báo động cuối run có hiệu ứng cùng cỡ. Đã bỏ; kết luận nay là so sánh phụ thuộc cả hai.
  - Các Major còn lại (chuẩn khoảng đối xứng, "chỉ trên TB", chi phí 24.7% run không phát hiện được, trục chọn sau khi thấy số, câu oracle) đã sửa. Bảng xử lý ở `docs/2026-11-03-manuscript-b/review.md` §9.5.
- **Hệ quả:**
  - Bài chính 15 trang, tóm tắt 247 từ, tài liệu bổ sung 25 trang, `pin_numbers.py` 363/363.
  - `refs.bib`: mục Terminal-Bench rút xuống 6 tác giả kèm "et al.".
- **Tiêu đề** (user chọn lại sau review lần 2, M2): "When Does an LLM Monitor Beat a Clock-Aware Detector? An Empirical Study with One LLM Monitor on CodeTraceBench".
- **Còn chờ user:** tra trích dẫn; Q5; kiểm 30 run.

---

## Đang chờ quyết định (chưa đánh số)

- **Q5 — Tạp chí cụ thể:** quyết sau, khi có kết quả sơ bộ (user, 2026-10-20). Tạm thời viết plan theo chuẩn tạp chí SE chung.
  - Cập nhật 2026-10-23 (#21): chờ ý kiến GVHD.
  - Ứng viên và chính sách của từng tạp chí: `docs/2026-10-22-arxiv-prep/venue-check.md`.
  - Trong lúc chờ, dùng template Springer.
