# Plan — Sửa bản thảo 15 trang theo định vị B (bài đánh giá) và các sửa Bậc 1

- **Trạng thái:** user duyệt 2026-11-03 (tiêu đề (a); bảng chính in cả M1 và M1k); thực thi native trên `main`.
- **Thực thi (2026-11-03):** bước 1–9 xong. Run bổ sung `results/cascade-extra/20261103-195545_seed0` (§9). Bản thảo commit `c7e09f2`; review và kiểm số ở `docs/2026-11-03-manuscript-b/review.md` (#40).
- **Căn cứ:**
  - Quyết định #39 (2026-11-03): định vị B, bài đánh giá; M1k là comparator rẻ chính; `Lcs`/`CK` chỉ là giả thuyết hậu nghiệm.
  - #37: bản nộp 15 trang hai cột (`manuscript/en-short/main/`, hiện 13 trang) và tài liệu bổ sung (`manuscript/en-short/supplement/`).
  - Review độc lập `docs/2026-11-03-paper-review/summary.md` (T1–T11; danh sách Bậc 1).
  - Báo cáo Bậc 2 bản 3 `docs/2026-11-03-post-review/report.md`.
  - Bốn run làm nguồn số:
    - `results/cascade-eval/20261103-013308_seed0` (run chính, đăng ký trước);
    - `results/cascade-post/20261103-162445_seed0` (Bậc 2, A–G);
    - `results/cascade-retest/20261103-185306_seed0` (chấm lại; thay run retest cũ, mọi hàng cũ trùng);
    - `results/cascade-supp/20261103-185251_seed0` (số [KTP] đã thành run).
- **Phạm vi:**
  - Chỉ sửa `manuscript/en-short/` (main và supplement) và `manuscript/refs.bib`.
  - Bản đầy đủ `manuscript/en/` giữ nguyên làm hồ sơ của định vị cũ (#37), không cập nhật.
  - Không chạy thực nghiệm mới, không gọi API.

## 1. Mục tiêu và tiêu chí xong (DoD)

**Mục tiêu.** Bản thảo kể đúng câu chuyện mà dữ liệu ủng hộ. Dưới kiểm soát báo động sai bằng conformal theo scaffold, LLM chấm từng bước giúp được gì cho việc phát hiện run lỗi của coding agent, và điều gì giới hạn nó. Mọi điểm Bậc 1 của review độc lập đều được xử lý.

**Xong khi có:**

1. `manuscript/en-short/main/*.md` và `supplement/*.md` viết lại theo khung ở mục 4:
   - tiêu đề, tóm tắt, RQ, đóng góp mới;
   - kết quả Bậc 2 trong bài chính hoặc tài liệu bổ sung, đúng mức bằng chứng: đăng ký trước, chốt trước phân tích nhưng hậu nghiệm, hay mô tả.
2. PDF dựng lại bằng `build_pdf.py`:
   - `manuscript/build/en-short-main.pdf` **≤ 15 trang** gồm tài liệu tham khảo, như #37;
   - `en-short-supplement.pdf`.
3. Bảng xử lý Bậc 1 (mục 4E): mỗi điểm có trạng thái "đã sửa ở file:dòng" hoặc "bỏ vì không còn áp dụng, lý do".
4. Kiểm số:
   - mọi số trong main và supplement được một subagent kiểm toán (context sạch, như R4) đối chiếu với bốn run;
   - số ở tóm tắt, mở đầu, kết luận được ghim bằng script với đúng hàng của run;
   - không còn số lệch.
5. Review:
   - 3 vòng (§6), ghi trong `docs/2026-11-03-manuscript-b/review.md`;
   - một lượt review độc lập về định vị và overclaim (subagent context sạch, chỉ đọc PDF);
   - mọi phát hiện Major đã sửa hoặc ghi thành giới hạn.
6. Danh sách trích dẫn mới cần user tự tra (§1 CLAUDE.md) ở `docs/2026-11-03-manuscript-b/citations-to-verify.md`. Trích dẫn chưa tra để dạng `[CITE: … — UNVERIFIED]`, không vào `refs.bib`.

## 2. Giả định và ẩn số

**Đã giải khi lập plan:**
- Bản thảo hiện tại đã mở bằng "We evaluate LLM prefix monitors…", nên khung B là đổi trọng tâm, không phải viết lại từ đầu.
- Cách dựng PDF (`build_pdf.py`) và nguồn hình γ (`docs/2026-11-03-llm-cascade/fig_gamma.py`) đã có.
- `check_numbers.py` chỉ hỗ trợ bản Việt (dấu phẩy thập phân, run P4). Bản tiếng Anh trước đây được kiểm bằng subagent R4 (922 số, 920 khớp).

**Giả định:**
- Giới hạn 15 trang của #37 vẫn giữ. Tạp chí (Q5) chưa chốt, nên dùng mẫu IEEEtran hiện có.
- Trích dẫn nghiên cứu trước của chính nhóm vẫn để `[CITE: own earlier report — TBD]`. Cách xử lý ẩn danh hai chiều quyết khi chọn tạp chí.

**Ẩn số, user quyết khi duyệt plan** (có mặc định):
- **Tiêu đề** (mục 3). Mặc định (a).
- **Có dùng `M1k` thay `M1` trong bảng chính không.** Mặc định: bảng chính có cả hai. Họ kiểm định đăng ký trước so với M1, họ P1 so với M1k; cả hai đều in.

## 3. Phương án đã cân nhắc

**Tiêu đề** (không còn "Calibrated Escalation" vì trùng tên công trình khác, và không còn "Early" theo T10):
- (a) *What Limits LLM Monitors of Coding-Agent Runs under Calibrated False-Alarm Control? An Empirical Study* (mặc định).
- (b) *LLM Prefix Monitors for Coding Agents under Conformal False-Alarm Control: Clocks, Gates, Ceilings and Drift.*
- (c) *Do LLM Monitors Beat Cheap Detectors on Coding-Agent Runs When False Alarms Are Bounded?*

**Cách tổ chức kết quả:**
- **Theo nguồn run** (run chính, rồi hậu nghiệm): dễ viết. Nhưng người đọc phải tự ghép, và điểm mạnh nhất (M1k, cổng đối chứng) bị đẩy xuống mục "post hoc" như bản cũ.
- **Theo RQ mới, mỗi kết quả gắn nhãn mức bằng chứng** (chọn): mỗi RQ gom kiểm định đăng ký trước, họ P1/P2 và phần mô tả liên quan. Nhãn mức bằng chứng ở chú thích bảng và câu đầu mỗi đoạn.

**Kiểm số:**
- **Mở rộng `check_numbers.py` cho tiếng Anh:** công cụ dùng lại được, nhưng phép khớp "có trong nguồn" yếu với tỷ lệ 0–1 (chính docstring của script đã ghi). Viết lại tốn công mà vẫn cần kiểm tay.
- **Subagent kiểm toán như R4, cộng script ghim số chủ chốt** (chọn): R4 đã làm được trên bản trước. Script ghim theo mẫu `check_v3.py` của Bậc 2 cho tóm tắt, mở đầu, kết luận.

**Bootstrap tính lại calibration** (công cụ chưa kiểm chứng ở vùng α này):
- Không đưa vào bài chính. Tài liệu bổ sung in kèm cảnh báo; §9 nêu biến thiên calibration là giới hạn.
- Nhờ vậy không cần trích Bickel và cộng sự, vốn chưa xác minh.

## 4. Thiết kế (chốt trước khi viết)

### A. Câu hỏi nghiên cứu và đóng góp

- **RQ1 — LLM so với bộ dò rẻ.** Dưới cùng kiểm soát báo động sai, LLM chấm prefix so thế nào với bộ dò rẻ, kể cả bộ dò biết chỉ số bước (M1k)?
  - Bằng chứng: họ 5 so sánh đăng ký trước (so với M1, B0); họ P1 (so với M1k; chốt trước phân tích, hậu nghiệm); oracle khớp PFA theo ô và nội suy theo PFA gộp (mô tả).
- **RQ2 — Cổng.** Khi bộ dò rẻ quyết định lúc nào gọi LLM, phần lợi đến từ việc gọi ít bước hơn hay từ việc chọn đúng bước?
  - Bằng chứng: đường C_γ; cổng ngẫu nhiên (100 lần rút, lưới q); cổng thời gian (lưới k₀, suy biến trên mini-SWE-agent); hai so sánh cổng trong P1; tách theo scaffold; tỷ lệ mở theo scaffold.
- **RQ3 — Giới hạn.** Điều gì giới hạn LLM monitor dưới kiểm soát này?
  - (a) Độ phân giải thang điểm: tỷ lệ chạm 100, ngưỡng ở trần, họ P2 (`Lm`, `Lcs`) là phép kiểm cơ chế, "phù hợp với" chứ không "chứng minh".
  - (b) Độ ổn định của bộ chấm: chấm lại 25% số run (R1–R5, McNemar); hệ quả cho giả định khả hoán đổi.
- **RQ4 — Ở đâu.** Monitor làm được và thất bại ở đâu? (mô tả)
  - Họ task (SWE so với TB), scaffold, backbone.
  - Run S có lỗi tự sửa: phân tầng theo độ dài.
  - Vị trí báo động: tỷ lệ ở 3 bước cuối, τ/T; mẫu định tính 30 run.

**Đóng góp:**
1. Một đánh giá LLM prefix monitor cho coding agent dưới đảm bảo báo động sai hữu hạn mẫu theo scaffold, trên onset do người gán nhãn. Cùng một quy tắc hiệu chỉnh áp cho bộ dò rẻ, LLM chấm mọi bước và LLM có cổng. Có các đối chứng tách được yếu tố đồng hồ (M1k, cổng thời gian) và yếu tố số lần gọi (cổng ngẫu nhiên).
2. Kết quả:
   - LLM chấm mọi bước không hơn bộ dò rẻ có đồng hồ: ngang ở α = 0,1, thua có ý nghĩa ở α = 0,05.
   - Cổng M1 hơn LLM chấm mọi bước. Ở α = 0,05, phần lớn phần hơn đến từ việc gọi ít bước hơn; ở α = 0,1, phần lớn đến từ việc chọn bước (sửa sau checkpoint: bản duyệt viết "chủ yếu nhờ gọi ít bước hơn" cho cả hai mức là sai ở α = 0,1).
   - So với cổng ngẫu nhiên, CI loại 0 nghiêng về cổng M1 trên OpenHands (và SWE-agent ở α = 0,05, 15 run), nghiêng về cổng ngẫu nhiên trên Terminus2. Cổng thời gian thắng trên Terminus2.
3. Hai giới hạn có bằng chứng:
   - thang điểm bão hòa đẩy ngưỡng conformal lên trần;
   - bộ chấm không ổn định giữa hai phiên (85% số bước trùng điểm; lệch có hướng ở run S), đe dọa giả định mà đảm bảo dựa vào.
4. Code, prompt, điểm từng bước của cả hai phiên chấm.

Bỏ đóng góp cũ 2 (bộ hai tầng là phương pháp) và 3 (learning curve phẳng). Bộ hai tầng còn lại như một thiết kế được đánh giá.

### B. Cấu trúc bài chính và ngân sách chữ

Hiện có khoảng 11,1 nghìn chữ cho 13 trang. Mục tiêu khoảng 11 nghìn chữ, kể cả bảng, cho ≤ 15 trang.

| Mục | Nội dung chính | Chữ (nay → đích) |
|---|---|---|
| Tóm tắt | Khung B; số chủ chốt; các điều kiện của đảm bảo (γ* chọn trên pilot) | 290 → ≤ 250 |
| 1 Mở đầu | Vấn đề; khoảng trống; câu hỏi RQ1–RQ4; tóm tắt kết quả; 4 đóng góp | 830 → 900 |
| 2 Nền tảng | Giữ, rút gọn 2.1 | 750 → 550 |
| 3 Related work | Giữ; sửa 3.5 và Bảng 1 theo khung đánh giá; chỗ cho công trình còn thiếu (T9) dạng `[CITE … UNVERIFIED]` | 1.290 → 1.300 |
| 4 Bài toán | Giữ; sửa phát biểu đảm bảo theo M7: khả hoán đổi hai tầng; E[PFA] = 1 − q/(n+1) khi các cặp phân biệt; "iff" và trường hợp h = −1 | 840 → 800 |
| 5 Monitor được đánh giá | M1 (rút gọn, chi tiết sang S2); M1k; B0; L, L2; C_γ; đối chứng: cổng ngẫu nhiên, tuần hoàn, thời gian; biến thể hậu nghiệm `Lm`, `Lcs`, `CK`, C₀.₅+L2 (gắn nhãn); Mệnh đề 1 rút thành nhận xét | 1.430 → 1.100 |
| 6 Thiết lập | Dữ liệu; chia fold; ba mức bằng chứng (họ đăng ký trước; P1/P2 chốt trước phân tích; mô tả); test–retest; tái lập | 1.450 → 1.400 |
| 7 Kết quả | 7.1 RQ1; 7.2 RQ2; 7.3 RQ3a trần điểm; 7.4 RQ3b chấm lại; 7.5 RQ4 | 2.390 → 2.900 |
| 8 Thảo luận | Hệ quả: báo cáo tỷ lệ chạm trần và độ lặp lại; đối chứng có đồng hồ là bắt buộc; cổng là cách tiết kiệm chứ chưa phải bộ chọn bước; đảm bảo cần bộ chấm dừng; task SWE | 1.010 → 1.000 |
| 9 Đe dọa | Cập nhật: replay giờ có số đo; F⁰; nhãn; hậu nghiệm; biến thiên calibration; trích dẫn tự thân | 580 → 650 |
| 10 Kết luận | Theo khung B; hướng tiếp | 270 → 250 |

**Bảng và hình trong bài chính:**
- Bảng 1 related work (sửa hàng "This work").
- Bảng dữ liệu (giữ).
- Bảng chính: M1, M1k, B0, L, L2, C₀.₅ ở hai mức α.
- Bảng kiểm định: họ đăng ký trước, P1, P2; mỗi họ Holm riêng.
- Bảng chấm lại (R1–R5 rút gọn).
- **Hình 1 mới:** đường lời gọi–phát hiện ở hai mức α, thay hình γ. Gồm C_γ; cổng ngẫu nhiên theo q (dải lần rút); cổng thời gian theo k₀; M1, M1k và L làm điểm tham chiếu. Vẽ bằng script từ hàng `frontier` của `cascade-post`, theo skill `dataviz`.

**Tài liệu bổ sung:**
- S1: related work mở rộng, thêm chỗ cho T9.
- S2: chi tiết M1; định nghĩa đầy đủ các detector Bậc 2 và quy tắc k₀; thủ tục chấm lại; họ kiểm định.
- S3: các bảng hiện có, cộng thêm:
  - PFA theo ô so với kỳ vọng 1 − q/(n+1);
  - SD theo seed;
  - tách P1 theo scaffold và tỷ lệ mở;
  - oracle khớp PFA;
  - bootstrap tính lại calibration, kèm cảnh báo;
  - SWE/TB và backbone;
  - phân tầng nhãn;
  - vị trí báo động;
  - chấm lại đầy đủ;
  - định tính tóm tắt.
- S4: prompt (giữ).

### C. Quy tắc viết

- Mỗi số trong bài có nguồn là một hàng của một trong bốn run. Chú thích bảng ghi run.
- Nhãn mức bằng chứng nhất quán:
  - *pre-registered*: họ 5 so sánh của run chính;
  - *fixed before analysis, post hoc*: P1, P2 và các detector Bậc 2;
  - *descriptive*: còn lại.
- Không viết "A tốt hơn B" khi chưa có kiểm định. "Không chứng minh được" không viết thành "không khác biệt".
- Bỏ các cụm của định vị cũ: "calibrated escalation" như phương pháp, "we propose", đóng góp "two-tier monitor", "same call budget", "matched false-alarm level".
- Thuật ngữ theo `manuscript/en/outline.md` (phần Notation). Thêm M1k, Gt, Grand̄, Lm, Lcs, CK.

### D. Kiểm số

- Script ghim `docs/2026-11-03-manuscript-b/pin_numbers.py` (theo mẫu `check_v3.py`): mỗi số ở tóm tắt, mở đầu, kết luận và bảng chính đối chiếu với đúng hàng của run.
- Subagent kiểm toán (context sạch, model mạnh nhất) đối chiếu mọi số của main và supplement với bốn run, như R4. Báo cáo lưu ở `docs/2026-11-03-manuscript-b/audit.md`.

### E. Bảng xử lý Bậc 1 (từ `summary.md`)

| # | Điểm | Cách xử lý dự kiến |
|---|---|---|
| 1 | Đóng góp 3 (T4) | Bỏ |
| 2 | "same call budget" (A3), "matched false-alarm level" (A2), câu M1 "below nominal" (A4) | Viết lại theo số Bậc 2 (frontier, oracle theo ô và nội suy); câu M1 nói đúng: có ô vượt α |
| 3 | A10 (61 bước bị từ chối), lệch làm tròn A5–A9, số không truy được A11–A13 | Sửa câu chữ; tính lại hiệu số từ số chưa làm tròn; ghi nguồn hoặc bỏ |
| 4 | Phép kiểm γ theo split (M4); phát biểu đảm bảo (M7) | Nói đúng về rò rỉ qua W_k của run fold train; sửa §4.5 |
| 5 | Tiêu đề và tóm tắt (T10): "Early", cảnh báo γ*, F⁺, "point to" | Tiêu đề mới; tóm tắt có điều kiện γ*; dùng "failed runs with an onset" |
| 6 | Dấu vết nội bộ ("After two independent reviews…"), viết đầy đủ PFA, Hình 1, font Bảng 2, sắp chữ | Sửa hết; Hình 1 mới |
| 7 | `refs.bib` in ghi chú tiếng Việt, không in mã arXiv (E5) | Bỏ `note` khỏi bản in; in arXiv ID qua `howpublished` |
| 8 | Bước bị từ chối đếm là lời gọi; độ trễ gồm thời gian chờ retry | Ghi trong §6.5 và §9 |

Ngoài Bậc 1, các điểm Bậc 2 đã có số được đưa vào. Các điểm cần LLM mới (Bậc 3) ghi ở §9 và kết luận như việc chưa làm.

## 5. Các bước và checkpoint

1. **Khung và bản đồ bằng chứng** (`docs/2026-11-03-manuscript-b/outline.md`):
   - tiêu đề, RQ, đóng góp như mục 4A;
   - từng mục, mỗi claim có nguồn (run, hàng);
   - ngân sách chữ theo mục.

   *Checkpoint (rẻ, phủ quyết bước 3):* subagent context sạch đọc outline và báo cáo Bậc 2, soi overclaim và lỗ hổng định vị. Sửa trước khi viết.
2. **Hình 1 và các bảng mới:**
   - script `docs/2026-11-03-manuscript-b/fig_frontier.py` và `tables.py`, in hàng bảng từ run, không chép tay;
   - kiểm hình bằng mắt (skill `dataviz`).
3. **Viết bài chính** theo thứ tự: §7 → §5–§6 → §8–§9 → §4 → §3 → §1, tóm tắt, §10. Kết quả viết trước để phần mở đầu chỉ tóm tắt cái đã có.
4. **Viết tài liệu bổ sung:** S2, S3, S1.
5. **Bậc 1:** đi hết bảng 4E; sửa `refs.bib` (E5).
6. **Dựng PDF**, kiểm số trang.
   - Quá 15 trang thì chuyển thêm sang tài liệu bổ sung theo thứ tự: chi tiết M1 → Bảng 1 rút gọn → phần định tính.
   - Vẫn quá thì dừng, hỏi user.
7. **Kiểm số:** script ghim; subagent kiểm toán; sửa.
8. **Review:**
   - 3 vòng (§6);
   - review độc lập định vị và overclaim (subagent context sạch, chỉ đọc PDF và tài liệu bổ sung);
   - sửa một lượt;
   - ghi `review.md`.
9. **Giao:**
   - commit, cập nhật CLAUDE.md §0, ghi quyết định số mới vào `decisions.md`;
   - trình user: PDF, bảng Bậc 1, danh sách trích dẫn cần tra, các việc còn mở (Q5, `{{ARTIFACT_URL}}`, `{{APPX_M1_CONFIG}}`, trích dẫn tự thân).

Phụ thuộc:
- 2 và 3 sau 1;
- 4 song song với 3 sau khi §7 xong;
- 5 sau 3–4;
- 6–8 tuần tự;
- bước đắt (3) chỉ bắt đầu sau checkpoint của bước 1.

## 6. Chi phí và điểm dừng

**Chi phí:**
- 0 USD API.
- Khoảng 5–8 giờ làm việc của Claude: viết 3–4 giờ, kiểm số và review 2–3 giờ.
- 3 lượt subagent: checkpoint outline, kiểm toán số, review độc lập.

**Điểm dừng:**
- Checkpoint bước 1 cho thấy khung B không đứng được với số (ví dụ một RQ không có bằng chứng đủ) → dừng, báo user.
- Sau khi đã chuyển phần sang tài liệu bổ sung mà vẫn quá 15 trang → hỏi user nên cắt gì.
- Kiểm toán thấy số sai mà nguồn là run (không phải lỗi chép) → dừng, `systematic-debugging`.
- Phát hiện điều làm plan sai → dừng, cập nhật plan, xin duyệt lại (§5).

## 7. Pre-mortem

- **Rủi ro lớn nhất: bài nửa cũ nửa mới.** Câu chữ của định vị hai tầng còn sót, hoặc kết quả hậu nghiệm (`Lcs`, `CK`) bị viết như phương pháp đề xuất.
  - Phòng: viết lại theo thứ tự kết quả → mở đầu;
  - tìm theo danh sách cụm cấm ở 4C;
  - review độc lập ở bước 8 được giao riêng nhiệm vụ soi overclaim và mâu thuẫn.
- **Rủi ro thứ hai: số chép sai từ bốn run.**
  - Phòng: bảng in bằng script;
  - số chủ chốt ghim bằng script;
  - mọi số qua kiểm toán độc lập.
- **Rủi ro thứ ba: vượt 15 trang.**
  - Phòng: ngân sách chữ theo mục ở 4B;
  - thứ tự chuyển sang tài liệu bổ sung định sẵn.
- **Rủi ro thứ tư: trích dẫn chưa tra lọt vào bản nộp.**
  - Phòng: mọi trích dẫn mới để dạng `UNVERIFIED`, có danh sách cho user.

## 8. Review 3 vòng của plan

**Vòng 1, đúng/sai:**
- Đường dẫn bốn run, cấu trúc và số chữ của `en-short` (đếm bằng `wc -w` trong phiên này), tiêu đề hiện tại và cách dựng PDF (`build_pdf.py`) đều đã kiểm.
- Danh sách Bậc 1 lấy nguyên từ `summary.md` (8 mục).
- Các kết quả nêu ở 4A đều có trong báo cáo Bậc 2 bản 3:
  - L − M1k ở α = 0,05 là −0,080, p Holm 4·10⁻⁵;
  - cổng hơn cổng ngẫu nhiên chỉ trên OpenHands;
  - Gt thắng trên Terminus2;
  - P2 Holm < 10⁻⁴;
  - R1 = 0,845; McNemar p = 0,0023.

**Vòng 2, thiết kế:**
- Có đủ 6 phần theo §5.
- DoD đo được: số trang, kiểm toán, bảng Bậc 1, file review.
- **Phương án đơn giản hơn:** chỉ sửa Bậc 1 và thêm một mục hậu nghiệm thì không đúng #39. Viết lại từ đầu thì phí, vì phương pháp và dữ liệu không đổi.
- **Nhất quán với quyết định:** #39 (B), #37 (15 trang), #36 (không nạp tiền, nên không có Bậc 3), §1 (trích dẫn user tra).
- **Lỗ hổng phương pháp:** họ P1/P2 là hậu nghiệm so với run chính. Bài phải nói rõ: thiết kế sau khi thấy kết quả chính và sau review, chốt trước khi chạy. Không trình bày như đăng ký trước.

**Vòng 3, phản biện:**
- **Câu hỏi khó nhất:** "Bài đánh giá không có phương pháp thắng thì đóng góp là gì?"
  - Trả lời bằng đóng góp 1–3: giao thức có đối chứng tách đồng hồ và số lần gọi; hai giới hạn có bằng chứng, áp dụng cho mọi LLM monitor dưới kiểm soát conformal; dữ liệu điểm của hai phiên.
  - Phần còn yếu (một dataset, một LLM) ghi ở §9.
- **Giả định chưa kiểm:** độ lệch giữa hai phiên chấm có thể do snapshot model mà không so được. Bài viết "consistent with a between-session shift", không khẳng định nguyên nhân.
- **Mâu thuẫn:** bản đầy đủ `en/` sẽ mâu thuẫn với bản mới. Ghi rõ `en/` là hồ sơ của định vị cũ, không phải bản nộp.
- **Chỗ "nghe xuôi tai":** câu "cổng tiết kiệm lời gọi". Lợi về chi phí nhỏ, khoảng 0,0009 USD mỗi run (T8, D9). Bài phải nói rằng chi phí không phải ràng buộc chính ở mức giá này. Lợi thế thật của cổng là số lần gọi và độ trễ, và cả hai đều phụ thuộc giá và hạ tầng.

## 9. Bổ sung sau checkpoint bước 1 (user duyệt 2026-11-03)

- **Căn cứ:** review checkpoint của outline (subagent context sạch, ghi ở `docs/2026-11-03-manuscript-b/review.md`). User chọn thêm một run nhỏ thay vì chỉ nêu như giới hạn.
- **Run** `results/cascade-extra/<ts>_seed0`, lệnh `cascade_post.py extra`, không gọi API. Hai số mô tả, hậu nghiệm:
  - **(a) Phát hiện không tính báo động ở 3 bước cuối:**
    - định nghĩa: tỷ lệ run F⁺ có báo động đúng (a ≥ τ) và a ≤ T − 3, trung bình 5 seed, CI bootstrap theo task (`p4_eval.cell`);
    - tính cho M1, M1k, B0, L, L2, C₀.₅ ở hai mức α, kèm Δ (L − M1, C₀.₅ − M1, L − M1k, C₀.₅ − M1k) có CI, không kiểm định;
    - "3 bước cuối" (a ≥ T − 2) trùng định nghĩa `near_end_share` của `cascade-post`;
    - run có τ > T − 3 không thể được tính; tỷ lệ này in kèm.
  - **(b) Độ trùng điểm khi chấm lại, chỉ trên bước có điểm > 0 ở ít nhất một lần:**
    - tỷ lệ trùng hoàn toàn, CI bootstrap theo run (2.000 lần rút, seed 0, như R1), kèm số bước.
- **Tự kiểm** (lệch thì không ghi run):
  - phát hiện không giới hạn tính lại trùng hàng `detect` của run chính (≤ 1e-12);
  - R1 trên mọi bước tính lại trùng hàng R1 của run retest (≤ 1e-12).
- **TDD:** hàm thuần `detect_before_end` và `cluster_ci`, có test (ca biên a = T − 2, a = T − 3, a < τ, a = 0).
- **Chi phí:** 0 USD, CPU vài phút.
