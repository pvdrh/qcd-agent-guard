# arXiv v1 — Plan chương 06: Thiết kế thực nghiệm

- **Ngày lập:** 2026-10-23. **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-23. User trả lời "duyệt" ở lượt trình C3 của Task 7; theo lời trình, câu này nghĩa là duyệt plan và chọn phương án A ở mục 2, điểm 1 (run mô tả nhỏ, quyết định #22).
- **Plan tổng:** `plans/2026-10-23-arxiv-v1.md`, Task 7. **Outline:** `manuscript/outline.md`, mục 06 (duyệt 2026-10-23).
- **Tệp sẽ tạo:**
  - `manuscript/vi/06-thiet-ke-thuc-nghiem.md`;
  - `manuscript/scripts/make_tables.py` và `manuscript/tables/bang-du-lieu.md` (bảng sinh từ E1);
  - test mới trong `tests/test_manuscript.py`.
- **Tệp sẽ sửa:** glossary, `manuscript/claims.md`, `manuscript/citations.md`, `manuscript/refs.bib`, `manuscript/review-log.md`.
- **Chương trước:** 05 — Phương pháp (commit `f91b4b6`). Tóm tắt trình cùng plan này.

## 1. Mục tiêu và tiêu chí xong

**Mục tiêu:**
- Mô tả đủ thiết kế đã đăng ký trước để người khác kiểm và lặp lại được (CLAUDE.md §3): dữ liệu, fold, baseline và tune, biến thể, RQ3, metric, kiểm định, đo độ trễ, môi trường.
- Kể đủ mọi sai lệch so với pre-registration, mỗi sai lệch kèm nguồn, thời điểm và cách xếp loại (Review Focus 5 của plan tổng).
- Chương không có kết quả của fold test. Số trong chương là số đếm của dữ liệu, hằng số của thủ tục, và số tự kiểm của các run.

**Ý chính theo mục** (mỗi ý kèm nguồn):

*Mở chương (1 câu).* Chương mô tả thiết kế đã đăng ký trước (Phần A, Phần B và các amendment) và mọi sai lệch (mục 6.9).

*6.1 Dữ liệu và bộ lọc*
- CodeTraceBench trên Hugging Face, revision ghim `aa213b8`; 3.302 file đã đối chiếu checksum. Nguồn: data card §1.
- Split `full` có 3.316 dòng manifest; bài CodeTracer ghi 3.326 trajectory sau lọc (theo tác giả). Nguồn: data card §4; ghi chú `2604.11641-codetracer.md`, mục "Đối chiếu số trajectory".
- **Bộ lọc** (Phần A §5; amendment 1 của Phần A, D1–D2):
  - ≥ 5 step, aligned, τ ≤ `step_count`; run có `solved` không xác định (106 run Terminus2) bị loại;
  - trajectory trùng chỉ giữ 1 run; nhóm trùng có nhãn mâu thuẫn bị loại cả nhóm. 13/33 nhóm trùng có τ hoặc quần thể khác nhau, là bằng chứng về nhiễu nhãn.
  - Còn 2.765 run: S 1.214, F⁺ 1.012, F⁰ 539. Nguồn: data card §4; Phần B (đầu văn bản).
  - Số run vi phạm τ ≤ `step_count`: chờ user chọn cách báo (mục 2, điểm 1).
- **Bảng 2** (sinh bằng script): số run và số task theo phạm vi × quần thể. Nguồn: E1, section `metric`.
- **Độ dài run:** run F⁺ dài hơn run S (trung vị và phân vị 90 của T theo quần thể). Câu này cung cấp điều mục 5.2 đã trỏ tới. Nguồn: theo lựa chọn của user ở mục 2, điểm 1.
- **Tập con `verified`:** tiêu chí của tác giả (≥ 20 step, tỷ lệ stage lỗi ≤ 0,3); còn S 488, F⁺ 205, F⁰ 220. Nguồn: Phần A §7; data card §4.
- **Ngưỡng G3** (cung cấp điều mục 5.2 đã trỏ tới): G3 ≥ 0,90 theo scaffold; mini-SWE-agent đạt 0,825 nên để trống 12 feature suy ra từ nội dung sửa; "phạm vi G3" gồm OpenHands, SWE-agent, Terminus2. Nguồn: Phần A §9; báo cáo P0; #11.
- **Thiên lệch do lọc aligned:** 197 run mini-SWE-agent/TB không có file trajectory, đa số thất bại; trỏ 9.3. Nguồn: data card §7.

*6.2 Chia fold*
- fold(task) = sha256(`task_name`) mod 5; mọi run của một task cùng fold (Phần A §6).
  - Cung cấp điều mục 5.4 đã trỏ tới.
- **Vai trò** với fold test k (Phần B §2): fold hiệu chỉnh (k+1) mod 5, chỉ run S; 3 fold còn lại để train; inner CV để riêng lần lượt từng fold train làm validation.
- Mỗi run có đúng một dự đoán cho mỗi seed, từ outer fold chứa run đó; metric tính trên dự đoán gộp 5 fold (Phần B §2).
- **Giới hạn:** cùng một task mang hai tên rơi vào hai fold; review thấy 1 trường hợp (data card §7). Trỏ 9.3.

*6.3 Baseline và tune*
- **Bảng 3** (viết tay, 6 hàng: B0, B1, B1′, B2, B3, B4): thống kê theo step, dữ liệu train, có dùng nhãn không, tham số tune. Nguồn: design P2 §4.5.
- **Một câu cho mỗi baseline**, kèm lý do chọn (CLAUDE.md §3):
  - B0 (s_k = k): đối chứng cho độ dài run;
  - B1, B1′: port StuckDetector của OpenHands @`18365e0` [@wang2025openhands], luật 1, 2, 4; hai chế độ; ba điểm sửa theo bản gốc ở #14;
  - B2: CUSUM Bernoulli trên `p_err` [@page1954], 12 cấu hình;
  - B3: code gốc của Dubey @`d756e2d` [@dubey2026] qua adapter, one-class trên run S, chỉ các kênh không cần log-prob; ngưỡng 95% của tác giả thay bằng ngưỡng conformal chung;
  - B4: cài lại FSM cycle-rate của Cho et al. [@cho2026]; công thức cycle rate là của đề tài.
- **Validate B4** trên `nebius/SWE-agent-trajectories`: ở cùng ngưỡng, recall thấp hơn số công bố 5,9–22,8 điểm %, precision cao hơn ở 4/5 ngưỡng; không có tiêu chí đạt/không đạt. Số của bài gốc ghi "theo tác giả". Nguồn: #15; `docs/2026-10-21-fsm-validation/notes.md`. Trỏ 9.2.
- **Tune chung cho mọi phương pháp** (Phần B §4; amendment 1 E3):
  - random search tối đa 30 cấu hình, seed 0, cấu hình mặc định luôn có mặt;
  - mục tiêu: tỷ lệ phát hiện trên fold validation với ngưỡng trong mẫu (cặp nhỏ thứ ⌈0,9·n⌉ của mọi run S theo scaffold), trung bình 3 inner fold; hòa thì lấy cấu hình đứng trước;
  - B4 chọn u_min riêng từng scaffold.
- **Lần train cuối** (cung cấp điều mục 5.6 đã trỏ tới): ở mỗi outer fold, mô hình được train lại trên 3 fold train với cấu hình đã chọn, cho 5 seed (0–4). Seed điều khiển yếu tố ngẫu nhiên của mô hình, việc rút 1 run mỗi task khi hiệu chỉnh, và U. Nguồn: Phần B §4; design P3 §4.4.
- **Hai điểm dừng của P3** (Phần B §9; amendment 1 E1): định nghĩa một câu; không điểm dừng nào kích hoạt ở seed 0 (#17). Trỏ 9.1.
- Không gian tham số đủ của từng phương pháp: phụ lục (Phần B, phụ lục).

*6.4 Biến thể cho RQ1*
- A1 (bỏ kênh artifact, so trên phạm vi G3), A2 (bỏ process), A3 (bỏ bám yêu cầu), A4 (bỏ phần cộng dồn: s_k = logit p_k − logit π, không chặn). Nguồn: Phần B §3, §7; amendment 2 E2.2–E2.3.
- A4 dùng margin và π của M1, hiệu chỉnh như mọi phương pháp, không có τ̂.
- Mô tả, không kiểm định: A1e (bỏ A-edit), A1t (bỏ A-test), M1k (thêm k). Cả ba được tune lại với cùng ngân sách (amendment 2 E2.1; P4-D1).
- Số cột của từng biến thể (22, 31, 45, 30, 41, 50): phụ lục. Nguồn: P4-D1.

*6.5 RQ3: chuyển scaffold* (chỉ M1, leave-one-scaffold-out)
- **Vai trò fold** với fold test k và scaffold đích t (Phần B §7):
  - (k+3), (k+4): train và tune, chỉ run của 3 scaffold nguồn (inner CV 2 fold theo cả hai chiều; amendment 2 E6.1);
  - (k+1), (k+2): tập hiệu chỉnh, chỉ run S, mỗi task 1 run;
  - k: test, chỉ run của t.
- **Hai cách đặt ngưỡng:** (a) từ run S của 3 scaffold nguồn, gộp; (b) từ n task của t, n ∈ {20, 50, 100, 200, 500}, chỉ dùng n đủ task ở cả 5 fold (OpenHands 20, 50, 100; mini-SWE-agent 20, 50; Terminus2 và SWE-agent 20). Mỗi n rút 20 lần × 5 seed. Nguồn: Phần B §7; amendment 2 E6.2–E6.4.
- **Metric:** PFA theo trọng số task và tỷ lệ phát hiện, trên run của t ở fold test, gộp 5 fold (amendment 2 E6.5).

*6.6 Metric và phân tích phụ*
- Trỏ định nghĩa ở chương 04. Thêm ở đây các metric chương 04 đã chuyển sang (Ruling của Task 5):
  - EDD ghép cặp; tỷ lệ a = T trên run phát hiện; T − a; F1 theo README (phụ lục). Nguồn: Phần B §5; amendment 2 E3.1–E3.5.
- **Phạm vi báo cáo:** gộp, 4 scaffold, SWE/TB, `verified`, phạm vi G3. Kiểm định chỉ ở phạm vi gộp, riêng A1 ở phạm vi G3 (amendment 2 E3.7).
- **Gộp seed và CI** (amendment 2 E1): trung bình ± độ lệch chuẩn qua 5 seed; CI 95% của trung bình 5 seed bằng bootstrap percentile theo cụm task, 10.000 lần; quy tắc "không xác định"; Clopper–Pearson theo từng seed cho PFA theo run, chỉ danh nghĩa [@clopper1934].
- **Run lỗi** (Phần B §9; amendment 1 E2): run S lỗi tính là có báo động; run F⁺ lỗi tính là bỏ lỡ; run F⁰ lỗi đếm riêng. Thống kê NaN là run lỗi, như mục 5.3 đã trỏ.
- **Cách đọc PFA** (amendment 2 E8): chỉ đối chiếu với α ở ô (phương pháp, scaffold, α); kỳ vọng tham chiếu e; cờ "vượt α ngoài nhiễu lấy mẫu test" khi cận dưới CI > α.
- **Phân tích độ nhạy đã đăng ký** (Phần B §8; amendment 2 E5): liệt kê 10 mục trong một đoạn. Mục 7 dùng nhãn của Failure as a Process [@zhao2026faap] chỉ để đánh giá (#11). Kết quả: phụ lục, mục 8.2, 8.3.
- **Phân tích mô tả thêm:** phát hiện ở PFA khớp nhau, ngưỡng oracle trên run S của fold test; không có đảm bảo, không triển khai được (amendment 2 E10). Định nghĩa ở đây, kết quả ở mục 7.4.

*6.7 Kiểm định*
- **Bốn họ, Holm riêng từng họ** [@holm1979]: RQ2 ở α = 0,1 (họ chính, endpoint chính) và α = 0,05; RQ1 ở hai mức α. Nguồn: Phần B §6–§7; amendment 2 E4.
- **Thống kê:** f_r, d_r, D_t, Σ_t D_t; hoán vị đổi dấu 100.000 lần, ma trận dấu dùng chung, `default_rng(0)`; p hai phía (1 + #)/100.001. Nguồn: Phần B §6; P4-D11.
- **Kích thước hiệu ứng:** Δ = trung bình d_r, CI bootstrap theo cụm task 10.000 lần.
- **Quy tắc:** "khác biệt có ý nghĩa" khi p Holm < 0,05; CI chỉ để báo độ lớn.
- **Cách diễn giải đã đăng ký** (Phần B §6): M1 so với B0, B1, B3, B4 là so hai phương pháp hoàn chỉnh; đóng góp của feature chỉ kết luận qua RQ1; M2, PFA, EDD, định vị chỉ mô tả.

*6.8 Đo độ trễ (E2)*
- Chỉ M1; mỗi run được phát lại một lần bằng M1 seed 0 của outer fold chứa run; một step gồm cập nhật feature (kể cả ruff), `gbdt.py`, cập nhật CUSUM; báo p50, p95, p99. Nguồn: amendment 2 E7; P4-D16.
- **Tự kiểm phát lại** (mục 5.6 đã trỏ tới): W_k phát lại khớp thống kê M1 của P3 trên mọi step, sai số tuyệt đối lớn nhất 0,0; ruff không trả None lần nào. Nguồn: E2 `params.json` (`max_abs_diff`, `ruff_none`).
- Không đo độ trễ của plugin hay hook; RQ4 thuộc bản sau (Phần B §7). Trỏ 9.3.

*6.9 Pre-registration và sai lệch*
- **Mốc:** Phần A commit `1241f2a` (trước khi đếm G1–G4); amendment 1 của Phần A `069d3e0`; Phần B chốt ở `36dbd4c`, code ghim `a18de8c`; amendment 1 của Phần B `7199213`; amendment 2 `b54617c`, chốt ở `a53163a`; fold test mở lần đầu ở E1 (2026-10-22, 20:13). Nguồn: `git log`; báo cáo P4 §1.1–§1.2.
- **Bảng 4** (viết tay): đủ các dòng ở bảng đối chiếu dưới đây.
- Không có amendment 3; M1 không bị sửa sau khi thấy kết quả trên fold test (amendment 2 E9.3; #19).

**Bảng đối chiếu sai lệch** (Review Focus 5; vòng 2 kiểm bảng này):

| # | Sai lệch | Nguồn | Lúc xảy ra | Xếp loại |
|---|---|---|---|---|
| 1 | D1: `solved` null → loại (106 run); D2: đơn vị là trajectory duy nhất, nhóm trùng mâu thuẫn bị loại; D3 và cải tiến adapter (log OpenHands/SWE nhiều tool call nhất, `agent-logs/` của OpenHands/TB, `parse_error` cho run không có trajectory, nội dung step) | Amendment 1 của Phần A; #12 | P1, trước P2: chưa có feature, mô hình hay kết quả | Amendment trước khi có kết quả |
| 2 | Lệnh OpenHands bị runtime từ chối → kind `rejected` | Amendment 1 của Phần A, mục "Ghi thêm cùng ngày" | Như dòng 1 | Như dòng 1; không đổi số step, quần thể, bộ lọc |
| 3 | Bổ sung chi tiết cài đặt và sửa sau code review trước khi chốt (nhóm A–B: chữ ký lỗi, mã ruff, tách lệnh shell, mẫu lỗi, `r_path_task`, dòng tổng kết test, B2, B3, B4, guard NaN) | Phần B, "Thay đổi so với bản nháp", điểm 1–14 | Trước khi chốt Phần B; không nhìn nhãn hay metric theo nhãn | Thay đổi bản nháp được §10 cho phép |
| 4 | B1 luật 2 theo bản gốc; B1 so output khi thiếu exit code; khóa action của `think` gồm `message`; B4 tune u_min theo scaffold | #14; Phần B, điểm 15–18 | Như dòng 3 | Quyết định của user trên bản nháp, không dùng nhãn |
| 5 | Quy tắc ảnh chụp màn hình Terminus2 (hai lần sửa, có bước neo); giữ B4 trong họ chính | #15; Phần B, điểm 19, 21 | Như dòng 3 | Như dòng 4 |
| 6 | Code B3 sửa sau mốc ghim `a18de8c`: runner chạy theo lô; chỉ coi lỗi dự kiến là lỗi chấm | `git log` (`79e574d`, `4783aee`); design P3 D7; amendment 1 E2 | Trước P3 | Chi tiết cài đặt; test lô = lẻ; không đổi thủ tục |
| 7 | E1 làm rõ điểm dừng (i); E2 run lỗi và cấu hình lỗi; E3 đính chính một câu lý do của B4 | Amendment 1 của Phần B; #16 | Trước P3: chưa có metric theo nhãn trên fold nào | Amendment trước khi có kết quả |
| 8 | Ghi nhận PFA điểm > α của 10 ô baseline trên nửa đo, không debug | #17 | Sau P3, trước P4 | Không đổi thủ tục; nêu ở 9.4 |
| 9 | E1–E10, gồm phân tích mô tả E10 và trần chặt của F1 (E3.5) | Amendment 2; #18 | Sau P3, trước mọi metric trên fold test. Đã thấy: mục tiêu inner CV, PFA trên nửa đo, số task theo fold × scaffold | Amendment trước khi mở fold test, ghi rõ điều đã thấy |
| 10 | Sửa câu chữ E1.2 của amendment 2 sau khi chốt (thêm danh sách task cho độ nhạy 7) | `git show 3815160` | 11:47, sau mốc chốt 10:47, trước mọi run P4 | Làm rõ cho khớp code; không đổi thủ tục |
| 11 | Sửa theo code review P4: đếm ô h = 0, cảnh báo A20, đếm a = T, ghi phiên bản thư viện, giá trị từng seed của phụ lục | Báo cáo P4 §1.3; commit `69a5f11` | Trước T1 và E1 | Cài đặt theo thiết kế P4; không đổi thủ tục |
| 12 | Thêm giá trị từng seed của `rq3a`, `oracle` vào phụ lục báo cáo | #19, điểm 1; commit `3ae69f9` | Sau E1 | Lỗi code theo amendment 2 E9.1; không chạy lại E1, không số nào đổi |
| 13 | Mục "các ô có số thuận chiều hơn M1": tiêu chí chọn sau khi thấy E1 | #19, điểm 2; báo cáo P4 §7 | Sau E1 | Phần trình bày, không phải phân tích mới (E9.2); nêu ở mục 7.7 |
| 14 | Số run vi phạm τ ≤ `step_count` chưa được báo cáo | Phần A §5 | — | Chờ user chọn (mục 2, điểm 1) |

*6.10 Môi trường*
- Laptop i5-8300H, 16 GB RAM, Windows 10 (10.0.19045), 8 CPU logic. Nguồn: báo cáo P4 §1.1; `env.txt`.
- Python 3.10.0; lightgbm 4.6.0; scikit-learn 1.7.1; numpy 1.26.4; pandas 2.3.1; pyarrow 21.0.0; scipy 1.15.3; psutil 7.2.2; ruff 0.15.12. Môi trường riêng của B3: Python 3.13.10, numpy 2.4.6, scipy 1.17.1, BLAS một luồng. Nguồn: `env.txt`, `params.json` của E1, E2.
- Mọi run có `code_dirty: false`; danh sách run và commit: phụ lục. Nguồn: báo cáo P4 §1.1.

**Ranh giới với chương khác:**
- Kết quả trên fold test (h = +∞, run lỗi, cờ PFA, số liệu RQ): chương 07.
- Hai điểm dừng của P3 và giới hạn của chúng: 9.1. Validate B4, B3 bỏ kênh log-prob: 9.2. Thiên lệch do lọc, tên task trùng, độ trễ trên một laptop: 9.3. Kiểm định có điều kiện theo fold: 9.4.
- **Phụ lục (Task 15) nhận thêm:** không gian tham số; định nghĩa đủ của B1–B4; số cột của biến thể; danh sách run và commit. Đây là mở rộng phạm vi phụ lục so với outline (mục 2, điểm 7).

**Độ dài:**
- Đích 2.200 từ (outline). Chương có 10 mục và 4 bảng.
- Ước lượng bản đầu: 2.600–3.100 từ. Căn cứ: chương 05 dài 1,12 lần ước lượng đích; chương 06 dày thủ tục hơn, và Bảng 4 có 14 dòng.
- **Thứ tự cắt:**
  1. chi tiết môi trường (6.10) và danh sách phân tích độ nhạy sang phụ lục, thân bài giữ một câu;
  2. chi tiết RQ3 (n khả thi) sang phụ lục;
  3. gộp các dòng 1–2 và 3–5 của Bảng 4.
- Sau khi cắt mà vẫn hơn 3.080 từ (+40%): báo user trước khi review.

**Bảng, hình:**
- **Bảng 2:** sinh bằng `make_tables.py` vào `manuscript/tables/bang-du-lieu.md`; chương có dòng chú thích và link tới tệp này.
  - Hàng: OpenHands, SWE-agent, Terminus2, mini-SWE-agent, Gộp, SWE, TB, `verified`. Cột: S, F⁺, F⁰; ô ghi "run (task)".
  - Không có cột tổng: tổng theo hàng không có trong nguồn. Tổng gộp 2.765 nêu trong câu.
- **Bảng 3, Bảng 4:** viết tay.
- Không có hình.
- Số thứ tự bảng là tạm thời; chốt ở Task 16.

**Claim** (`claims.md`), ghim nguyên văn:
- `2.765 run được giữ (S 1.214, F⁺ 1.012, F⁰ 539)`: Phần B.
- `S 488, F⁺ 205, F⁰ 220`, `13/33 nhóm`: data card.
- `106 run`: amendment 1 của Phần A.
- `3.326`: ghi chú CodeTracer.
- `0,825`: báo cáo P0.
- `n ∈ {20, 50, 100, 200, 500}`, `100.000 lần`, `5 seed (0–4)`, `tối đa 30 cấu hình`: Phần B.
- `10.000 lần`: amendment 2.
- `5,9–22,8 điểm %`: `decisions.md` (#15).
- `i5-8300H, 16 GB RAM`: báo cáo P4.
- Số đọc từ E1 (`n_runs`, `n_tasks` ở phạm vi gộp): claim theo hàng, như `brief.md`.
- `check_numbers.py`: không sửa. Số không có trong nguồn thì xử lý ở C6 như plan tổng: thêm tài liệu vào `TEXT` hoặc vào `ALLOW`, kèm lý do.

**Trích dẫn mới:**

| Khóa | Nguồn thông tin thư mục | Bài viết dùng gì |
|---|---|---|
| `wang2025openhands` | `nen-tang.md` | StuckDetector là của OpenHands; commit `18365e0` |
| `dubey2026` | ghi chú `2608.02464-dubey.md` | B3 dùng code gốc; kênh và ngưỡng của tác giả |
| `cho2026` | ghi chú `2608.23670-cho-automata.md` | B4 cài lại monitor của bài; số validate ghi "theo tác giả" |
| `zhao2026faap` | ghi chú `2607.09510-failure-as-a-process.md` | Nhãn t_err, t_commit dùng cho độ nhạy 7 |
| `holm1979` | Crossref, tra ở C5 | Thủ tục Holm |
| `clopper1934` | Crossref, tra ở C5 | CI Clopper–Pearson |
| `nebius2024swetraj` | card Hugging Face (README và metadata qua API), tra ở C5 | Dataset dùng để validate B4, revision `68195a1` |

- Ba khóa cuối chưa có ghi chú đọc; tra ở C5 bằng trang thông tin (Crossref, API của Hugging Face), không tải dữ liệu. Mọi khóa ở trạng thái "chưa xác minh".

**Glossary** (sửa ở C5, trước khi viết): outer fold; inner CV; ablation; hoán vị đổi dấu; Holm; bootstrap theo cụm task; amendment; leave-one-scaffold-out; phạm vi G3; ngưỡng oracle; điểm dừng (của P3).

**Xong khi** chu trình C4–C9 đạt:
- test mới của `make_tables.py` đã thấy fail rồi pass; `bang-du-lieu.md` khớp bảng sinh lại từ E1;
- `check_numbers.py` báo lỗi: 0;
- Bảng 4 đủ 14 dòng (hoặc theo lựa chọn ở mục 2, điểm 1), mỗi dòng có nguồn, thời điểm, xếp loại;
- `python -m pytest -q tests/` pass, test tích hợp có chạy;
- đã commit.

## 2. Giả định và ẩn số

1. **Hai số chưa có ở nguồn được phép (design arXiv §5.2) — cần user chọn.**
   - **Số run vi phạm τ ≤ `step_count`:** Phần A §5 yêu cầu báo số này. Không run nào trong `results/` ghi nó; bảng đếm của P1 không tách được bộ lọc này. Kiểm chỉ đọc trên `runs.parquet` khi lập plan cho 0 dòng manifest vi phạm, nhưng đây chưa phải số được phép trích (CLAUDE.md §4), vì không có run lưu lại.
   - **Độ dài run S so với F⁺:** mục 5.2 đã viết "run F⁺ thường dài hơn run S (mục 6.1)". Số duy nhất hiện có (trung vị 34 so với 25 step) nằm ở `results/p2-design-stats/20261021-094740_seed0`. Run này có từ trước P3, không có trường `code_dirty`, và không thuộc danh sách nguồn của design §5.2.
   - **Phương án:**
     - **(A, khuyến nghị)** chạy một run mô tả nhỏ, trả lời cả hai số. Script trong `docs/2026-10-23-arxiv-ch06/scripts/`, commit trước khi chạy; chỉ đọc `runs.parquet` (τ, `step_count`, quần thể, số step, cột `include`); ghi `results/p1-describe-arxiv/…` gồm `params.json` (có `code_dirty`), `table.csv`, `env.txt`. Chạy vài giây; không đọc dự đoán hay kết quả của phương pháp nào. Đây là ngoại lệ của "không run mới" (#21), nên nếu user chọn thì ghi vào `decisions.md`.
     - **(B)** không chạy gì: Bảng 4 ghi "số run vi phạm không được báo cáo" thành sai lệch về báo cáo; độ dài run trích `p2-design-stats`, tức mở rộng danh sách nguồn của design §5.2 cho một run trước P3.
     - **(C)** không chạy, không mở rộng nguồn: τ như (B); bỏ câu về độ dài run ở 6.1, và sửa lý do ở mục 5.2 thành câu không cần số liệu (bộ đếm cộng dồn tăng theo k, nên tách được run dài với run ngắn mà không nhận ra thay đổi nào); chạy lại C6–C8 cho chương 05.
2. **Độ dài run theo quần thể** đi cùng điểm 1. Nếu chọn (A), hai số này có claim theo hàng của run mới.
3. **Cách đưa bảng sinh tự động vào chương:** bảng nằm trong `manuscript/tables/` (đúng cấu trúc của plan tổng §4); chương có dòng chú thích và link. Ghép bảng vào văn bản liền mạch thuộc Task 16 (bản Việt) và Task 19 (LaTeX).
4. **Ba trích dẫn chưa có ghi chú đọc** (Holm, Clopper–Pearson, dataset nebius): tra trang thông tin ở C5. Nếu user không muốn trích, chương chỉ nêu tên thủ tục.
5. **Bảng đối chiếu sai lệch đủ chưa:** đã quét `git log` của 5 tài liệu pre-registration, các thiết kế P2–P4 và `qcd/` sau từng mốc chốt.
   - Tìm thêm 2 dòng mà outline chưa ghi: dòng 6 (code B3 sửa sau mốc ghim) và dòng 10 (sửa câu chữ amendment 2 sau khi chốt).
   - Thiết kế P2, P3 không đổi sau mốc chốt; thiết kế P4 có `3815160` và `69a5f11` (dòng 10, 11).
6. **Số của bài CodeTracer khác card:** bài dùng số của data card P1, ghi "theo tác giả" cho 3.326 (design arXiv §6).
7. **Phụ lục nhận thêm nội dung** (mục 1, ranh giới): không gian tham số, định nghĩa đủ của B1–B4, số cột biến thể, danh sách run. User duyệt plan này nghĩa là đồng ý.
8. **Chương không nêu kết quả của fold test.** Các số tự kiểm (0 run lỗi, 15/200 ô h = +∞, `max_abs_diff`) là số của run. Riêng `max_abs_diff` của E2 thuộc thủ tục đo (6.8), nên nêu ở đây; các số còn lại để chương 07.

## 3. Phương án trình bày đã cân nhắc

| Phương án | Ưu | Nhược | Chọn |
|---|---|---|---|
| A. Thân bài đủ 10 mục, Bảng 2–4; chi tiết baseline, không gian tham số, môi trường đầy đủ ở phụ lục | Đủ để kiểm và lặp lại; độ dài gần đích | Người đọc phải lật phụ lục để xem định nghĩa đủ của baseline | **Chọn** |
| B. Mọi chi tiết ở thân bài | Không cần phụ lục | Khoảng 4.000 từ, gần gấp đôi đích | Không |
| C. Bảng sai lệch ở phụ lục, thân bài tóm tắt | Ngắn hơn khoảng 400 từ | Trái Review Focus 5 của plan tổng: sai lệch là thứ người phản biện tìm đầu tiên | Không |

- **Bảng 2 sinh bằng script** (plan tổng §5.2: bảng sinh từ `table.csv`, không chép tay). Bảng 3, 4 không có số đo nên viết tay.

## 4. Các bước

**C4 — Code (TDD).** Dùng test và code dưới đây.

- [ ] **Bước 1: viết test fail** — thêm vào `tests/test_manuscript.py`:

```python
_spec_mt = importlib.util.spec_from_file_location("make_tables", ROOT / "manuscript" / "scripts" / "make_tables.py")
mt = importlib.util.module_from_spec(_spec_mt)
_spec_mt.loader.exec_module(mt)


def _e1(tmp_path, counts):
    """table.csv tối giản: mỗi (metric, scope) lặp ở 2 phương pháp × 2 mức α với cùng số đếm."""
    rows = [{"section": "metric", "method": me, "alpha": a, "metric": metric, "scope": scope, "n_runs": n, "n_tasks": k}
            for me in ("M1", "B0") for a in (0.05, 0.1) for scope, _ in mt.SCOPES for metric, n, k in counts]
    p = tmp_path / "e1.csv"
    pd.DataFrame(rows).to_csv(p, index=False)
    return p


COUNTS = (("pfa_run", 1214, 502), ("detect", 1012, 271), ("f0_alarm", 539, 236))


def test_data_table_writes_runs_and_tasks_per_scope_in_vietnamese_format(tmp_path):
    out = mt.data_table(_e1(tmp_path, COUNTS))
    assert "| Gộp | 1.214 (502) | 1.012 (271) | 539 (236) |" in out
    assert len(out.splitlines()) == 2 + len(mt.SCOPES)


def test_data_table_rejects_counts_that_differ_between_methods(tmp_path):
    p = _e1(tmp_path, COUNTS)
    t = pd.read_csv(p)
    t.loc[0, "n_runs"] = 1213
    t.to_csv(p, index=False)
    with pytest.raises(ValueError, match="pfa_run"):
        mt.data_table(p)


def test_committed_data_table_matches_e1(monkeypatch):
    """Bảng trong manuscript/tables/ phải trùng bảng sinh lại từ table.csv của E1."""
    monkeypatch.chdir(ROOT)
    assert (ROOT / "manuscript" / "tables" / "bang-du-lieu.md").read_text(encoding="utf-8") == mt.data_table(mt.E1)
```

  - Thêm `import pandas as pd` vào đầu tệp test.
- [ ] **Bước 2: chạy** `python -m pytest -q tests/test_manuscript.py`. Kỳ vọng: lỗi khi nạp module vì `make_tables.py` chưa có.
- [ ] **Bước 3: viết** `manuscript/scripts/make_tables.py`:

```python
"""Sinh bảng của bản thảo từ table.csv của run (design arXiv v1 §5.2; plan chương 06, C4).

Chạy từ gốc repo:
  python -I -X utf8 manuscript/scripts/make_tables.py
Ghi manuscript/tables/bang-du-lieu.md (số run và task theo phạm vi × quần thể, section metric của E1).
"""
import pathlib
import sys

import pandas as pd

E1 = "results/p4-eval/20261022-201757_seed0/table.csv"
OUT = pathlib.Path("manuscript/tables")
POPS = (("pfa_run", "S"), ("detect", "F⁺"), ("f0_alarm", "F⁰"))  # metric có mẫu số là đúng quần thể đó
SCOPES = (("OpenHands", "OpenHands"), ("SWE-agent", "SWE-agent"), ("Terminus2", "Terminus2"),
          ("mini-SWE-agent", "mini-SWE-agent"), ("all", "Gộp"), ("SWE", "SWE"), ("TB", "TB"), ("verified", "`verified`"))


def vi_int(x):
    return f"{int(x):,}".replace(",", ".")


def data_table(csv):
    """Ô = "run (task)"; số đếm phải như nhau ở mọi phương pháp và mức α của cùng (metric, phạm vi)."""
    t = pd.read_csv(csv, low_memory=False)
    m = t[t.section == "metric"]
    rows = ["| Phạm vi | " + " | ".join(p for _, p in POPS) + " |", "|---" * (len(POPS) + 1) + "|"]
    for scope, name in SCOPES:
        cells = []
        for metric, _ in POPS:
            c = m[(m.metric == metric) & (m.scope == scope)][["n_runs", "n_tasks"]].drop_duplicates()
            if len(c) != 1:
                raise ValueError(f"{metric}/{scope}: {len(c)} bộ số đếm khác nhau")
            cells.append(f"{vi_int(c.n_runs.iloc[0])} ({vi_int(c.n_tasks.iloc[0])})")
        rows.append(f"| {name} | " + " | ".join(cells) + " |")
    return "\n".join(rows) + "\n"


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "bang-du-lieu.md").write_text(data_table(E1), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Bước 4: chạy** `python -I -X utf8 manuscript/scripts/make_tables.py`, rồi `python -m pytest -q tests/test_manuscript.py`. Kỳ vọng: 15 test pass; `bang-du-lieu.md` có dòng `| Gộp | 1.214 (502) | 1.012 (271) | 539 (236) |`.
- [ ] **Bước 5:** chạy `python -I -X utf8 manuscript/scripts/check_numbers.py`. Kỳ vọng: lỗi 0 (số của bảng đều có trong E1).
- [ ] **Bước 6:** `python -m pytest -q tests/` pass; commit `feat(manuscript): bảng dữ liệu cho chương 06`.

**C4, phần 2 — run mô tả (phương án A, #22; thêm sau khi duyệt):**
- [ ] **Bước 7: viết test fail** trong `tests/test_manuscript.py` cho hàm `describe(runs)` của `docs/2026-10-23-arxiv-ch06/scripts/describe_arxiv.py`, trên bảng run tổng hợp:
  - đếm đúng số dòng có τ > `step_count`, kể cả dòng không được giữ;
  - trung vị và phân vị 90 của số step theo quần thể chỉ tính trên run `include`; một run bị loại có số step khác hẳn để bắt lỗi lọc.
- [ ] **Bước 8: chạy test.** Kỳ vọng: lỗi vì script chưa có.
- [ ] **Bước 9: viết script.**
  - `describe(runs)` trả các dòng (`section`, `scope`, `metric`, `value`), cùng dạng với `p2-design-stats`: section `tau_check` (scope `manifest`) và `length` (gộp và 4 scaffold; S, F⁺, F⁰; `_median`, `_q90` làm tròn 1 chữ số, `_n`).
  - `main(path)` đọc `runs.parquet`, rồi ghi run bằng `qcd.p3.write_run` (CLAUDE.md §12; `extra` = chính script), kèm sha256 của đầu vào.
- [ ] **Bước 10:** test pass; `python -m pytest -q tests/` pass; commit script và test.
- [ ] **Bước 11: chạy** `python -I -X utf8 docs/2026-10-23-arxiv-ch06/scripts/describe_arxiv.py data/processed/codetracebench-aa213b8`. Kỳ vọng: `code_dirty: false`; `tau_gt_step_count` = 0; trung vị S 25, F⁺ 34 (trùng `p2-design-stats`).
- [ ] **Bước 12: thêm run vào nguồn của `check_numbers.py`:** đọc thêm `results/p1-describe-arxiv/*/` như các run P3, P4, và thêm khóa `d6` vào `TABLES` cho claim theo hàng. Chạy lại test và script kiểm; commit run cùng thay đổi này.

**C5:**
1. Sửa glossary như mục 1.
2. Tra 3 trích dẫn mới (Crossref, API Hugging Face); thêm 7 khóa vào `refs.bib` và `citations.md`.
3. Thêm claim vào `claims.md`.
4. Viết `manuscript/vi/06-thiet-ke-thuc-nghiem.md`, mỗi câu một dòng; Bảng 3, 4 viết tay.

**C6–C9:** theo plan tổng.
- Lệnh kiểm: `python -I -X utf8 manuscript/scripts/check_numbers.py`.
- Lệnh test: `python -m pytest -q tests/`.
- Review vòng 2 kiểm từng dòng của Bảng 4 với nguồn.

**Sau C9:**
- chạy task-done cho Task 7;
- sang Task 8, làm C1–C2 cho chương 07;
- dừng ở C3 của chương 07, trình kèm tóm tắt chương 06.

## 5. Điểm dừng

- **Sai lệch mới:** tìm thấy sai lệch chưa có trong Bảng 4, mà xếp loại không rõ (không thuộc amendment nào, không phải quyết định của user) → dừng, báo user.
- **Bảng sinh lệch nguồn:** bảng sinh ra không khớp data card hay Phần B (2.765; S 1.214, F⁺ 1.012, F⁰ 539) → dừng, debug bằng `superpowers:systematic-debugging`.
- **Quá dài:** sau khi cắt vẫn hơn 3.080 từ → báo user trước khi review.

## 6. Pre-mortem

- **Nguy cơ chính: kể thiếu hoặc xếp loại sai một sai lệch.**
  - Ví dụ: bỏ sót dòng 10 (sửa câu chữ amendment 2 sau khi chốt); xếp dòng 12 vào "phân tích mới".
  - Đã phòng: quét `git log` theo mốc chốt (mục 2, điểm 5); mỗi dòng ghi nguồn và giờ; vòng 2 kiểm từng dòng.
- **Nguy cơ thứ hai: mô tả thủ tục lệch văn bản đăng ký** (ví dụ ghi bootstrap theo run thay vì theo cụm task, hoặc ghi 10.000 hoán vị).
  - Đã phòng: claim ghim nguyên văn các hằng số; vòng 1 đối chiếu từng câu với Phần B và amendment.
- **Nguy cơ thứ ba: chương phình ra.** Đã phòng bằng ranh giới với phụ lục và thứ tự cắt.

## 7. Review 3 vòng (dạng gọn)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| Các mục nguồn được trỏ tới | Phần A §5–§7, §9; amendment 1 của Phần A (D1–D3, ghi thêm); Phần B §1–§10, mục "Thay đổi so với bản nháp", phụ lục; amendment 1 của Phần B (E1–E3); amendment 2 (E1–E10); design P2 §4; design P3 D7; P4-D1, P4-D10, P4-D11, P4-D16; báo cáo P4 §1.1–§1.4; data card §1, §4, §5, §7; #11, #12, #14–#19; ghi chú CodeTracer, Dubey, Cho, Failure as a Process; `nen-tang.md` (wang2025openhands); `fsm-validation/notes.md` | Đều có, đã đọc ở C1 |
| Số đếm của Bảng 2 | E1 section `metric`: số đếm như nhau ở mọi phương pháp và α (kiểm khi lập plan); gộp S 1.214 (502), F⁺ 1.012 (271), F⁰ 539 (236); theo scaffold khớp data card §4 (ví dụ OpenHands S 226 + 311 = 537) | Khớp |
| Mốc commit | `git log` của 5 tài liệu pre-registration; báo cáo P4 §1.1–§1.2 | Khớp mục 1 |
| Môi trường | `env.txt` của P3 final, E1, E2 (trùng nhau); `versions_extra` của E1, E2; báo cáo P4 §1.1 | Khớp |
| Tự kiểm E2 | E2 `params.json`: `max_abs_diff` 0,0; `ruff_none` 0; `runs` 2.765; `steps` 119.225 | Khớp |
| τ ≤ `step_count` | Kiểm chỉ đọc trên `runs.parquet`: 0 dòng vi phạm (chưa phải số được trích) | Chờ user (mục 2, điểm 1) |
| Độ dài run S, F⁺ | `results/p2-design-stats/20261021-094740_seed0`, section `length`: trung vị 25 (S), 34 (F⁺); phân vị 90 là 52 và 113,9. Không thuộc nguồn của design §5.2 | Chờ user (mục 2, điểm 1) |

### Vòng 2 — Thẩm định

- **Đủ mười mục của outline 06 (6.1–6.10).** Thêm vào 6.6 hai phần outline chưa ghi: danh sách phân tích độ nhạy và phân tích mô tả E10. Cả hai đã đăng ký, nên phải nêu (Phần B §10: mọi phân tích đã đăng ký đều được báo cáo).
- **Nhận đủ các việc chương 04 và 05 chuyển sang:**
  - từ chương 04: quy tắc run trùng (6.1); run lỗi, EDD ghép cặp, a = T, T − a, F1 (6.6); mục tiêu tune (6.3); số run vi phạm τ ≤ `step_count` (6.1);
  - từ chương 05: độ dài run S, F⁺ và ngưỡng G3 (6.1); fold chia bằng sha256 (6.2); lần train cuối (6.3); thống kê NaN là run lỗi (6.6); phép kiểm phát lại (6.8).
- **Bảng đối chiếu sai lệch:** 14 dòng, mỗi dòng có nguồn, thời điểm, xếp loại. Thứ tự theo thời gian. Hai dòng ngoài outline tìm bằng `git log` (mục 2, điểm 5).
- **Nhất quán với các quyết định:** #11 (phạm vi G3), #12, #13 (mỗi task 1 run), #14, #15, #16–#19, #21 (không kết luận phương pháp nào thắng).
- **Phương án đơn giản hơn:** phương án C (bảng sai lệch ở phụ lục). Không chọn, lý do ở mục 3.

### Vòng 3 — Phản biện

1. **Câu hỏi khó nhất:** baseline có được tune công bằng với M1 không?
   - Cùng ngân sách 30 cấu hình, cùng mục tiêu, cùng tập hiệu chỉnh; cấu hình mặc định của tác giả luôn có mặt (Phần B §4).
   - B0, B1 không có tham số; B4 có ít tham số hơn. Chương nêu điều này, không coi là bất lợi bị giấu.
2. **Đã thấy gì trước khi chốt amendment 2?** Chương liệt kê đúng ba thứ đã thấy, và nêu rằng fold xoay vòng làm các thứ đó chạm tới mọi fold, nhưng chỉ trong vai trò hiệu chỉnh hoặc validation (amendment 2, đầu văn bản).
3. **B4 lệch số công bố thì so sánh còn công bằng không?** Ngưỡng conformal giữ PFA của B4 như mọi phương pháp; độ lệch được nêu ở 6.3 và 9.2 (#15).
4. **Chỗ nghe xuôi nhưng chưa có bằng chứng:**
   - "bộ lọc τ ≤ `step_count` không loại run nào" hiện chỉ có phép kiểm chỉ đọc;
   - "run F⁺ dài hơn run S" (mục 5.2 đã viết) chỉ có nguồn ngoài danh sách được phép.
   - Chưa viết hai câu này cho tới khi user chọn (mục 2, điểm 1).
