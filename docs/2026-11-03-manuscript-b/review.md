# Review của bản thảo định vị B

Plan `plans/2026-11-03-manuscript-b.md`.

## 1. Checkpoint outline (bước 1, 2026-11-03)

- **Người review:** subagent context sạch (opus), đọc outline, báo cáo Bậc 2 bản 3, plan, bảng run.
- **Kết quả:** 7 Major, 11 Minor, một phân tích thiếu. Khoảng 30 số được kiểm lại; chỉ 3 lệch nhỏ (Minor 1, 4, 5).
- **Claude kiểm lại trên run** (p1_scaffold, recal, composition, saved): mọi Major đều đúng.
- **Hai lỗi thật**, có cả trong plan và báo cáo Bậc 2 bản 3:
  - "cổng lợi chủ yếu nhờ gọi ít bước": sai ở α = 0,1;
  - "chọn bước chỉ hơn cổng ngẫu nhiên trên OpenHands": SWE-agent ở α = 0,05 cũng hơn, CI loại 0.
- **Xử lý:**
  - outline có mục "Sửa sau checkpoint";
  - plan sửa đóng góp 2;
  - báo cáo Bậc 2 thêm đính chính.
- **Phân tích thiếu** (báo động muộn; R1 trên bước có điểm > 0): user chọn thêm run nhỏ (plan §9).

## 2. Kiểm số (bước 7)

- **Script** `pin_numbers.py`:
  - (A) mọi hàng bảng do `tables.py` in ra từ run đều có nguyên văn trong bài;
  - (B) số ở tóm tắt, mở đầu, kết luận và các câu chủ chốt được ghim với đúng hàng của run.
  - Kết quả: 133/133.
  - Lần chạy đầu bắt được một số sai: "random gate − L = 0.016" phải là 0.015 (0,3429 − 0,3275 tính trước khi làm tròn; checkpoint trừ hai số đã làm tròn). Đã sửa ở bài, outline và đính chính báo cáo Bậc 2.
- **Câu "every monitor missed more than half"** kiểm trên mọi detector của run `cascade-post`: tỷ lệ bỏ sót nhỏ nhất là 0,513 (Lcs, α = 0,1).
- **Số đếm dữ liệu** SWE/TB (16.002 / 76.884 bước; task F⁰ 67 / 169) kiểm lại từ `runs.parquet`. "10 of 4,419" kiểm từ file điểm.
- **Subagent kiểm toán:** xem §3.

## 3. Kiểm toán số độc lập (subagent context sạch, opus)

- **Phạm vi:** khoảng 1.450 số, gồm khoảng 1.100 ô bảng và 350 số trong văn bản, chú thích, thiết lập.
- **Kết quả:** không ô bảng nào sai giá trị. Mọi hàng khớp run sau khi làm tròn, và đúng detector, α, metric, quần thể, phạm vi.
- **Phát hiện và cách xử lý:**
  - S3.9: ví dụ "ước lượng điểm nằm ngoài CI" sai (0,140 nằm trong [0,134; 0,233]). Đã thay bằng PFA của L (0,0365 so với [0,0376; 0,0682]) và của cổng ngẫu nhiên.
  - Thiếu cảnh báo calibration ở tóm tắt, mở đầu, kết luận: đã thêm. §7.1 thêm các tương phản ở α = 0,05 có CI tính lại chứa 0 (L − M1, L − B0).
  - §8.4: "PFA tăng khi chấm lại" chỉ đúng với L. Đã ghi rõ: của L tăng, của C₀.₅ thì không.
  - 0,016 → 0,015: đã sửa từ bước 2.
  - Tính đơn điệu của số ô ở trần: viết lại kèm ví dụ cổng ngẫu nhiên và cổng tuần hoàn (kiểm từ E `threshold`).
  - Tỷ lệ điểm 0/100: ghi rõ phiên chấm thứ hai, kèm số của phiên đầu.
  - "every LLM detector", "every monitor" trên SWE: thu hẹp về đúng các detector đã đo.
  - "run có nhãn lỗi dài hơn": đúng ở 3/4 scaffold (SWE-agent ngược lại). Đã sửa.
  - Nhãn của cổng M1k ("descriptive" so với "post hoc"): đã sửa.
  - §6.5 thiếu run `cascade-gamma`: đã thêm.
  - Mô tả định tính: 2 trong 4 run "theo nhận định" có nhãn `incorrect` ở bước khác. Đã sửa ở bài và S3.15.
- **Không truy được:**
  - ruff 0.15.12 (chỉ có trong mô tả của nghiên cứu trước);
  - "off-peak window" của lượt chính (không ghi). Lượt chấm lại 10:33–10:50 UTC nằm ngoài khung cao điểm định nghĩa trong code;
  - concurrency 200 của lượt chính (chỉ là mặc định).
  - Bài đã ghi rõ cả ba.

## 4. Review độc lập định vị và overclaim (subagent context sạch, opus; chỉ đọc PDF)

- **Khuyến nghị:** major revision. Phần thân được đánh giá là trung thực về mức bằng chứng.
- **Major và cách xử lý:**
  - **M1, cảnh báo thiếu ở tóm tắt/mở đầu/kết luận:**
    - thêm "sensitive to calibration variability";
    - thêm "advantage of the gated monitor over M1k was not demonstrated";
    - ghi 26% số lời gọi trên run S và 44% trên run F⁺.
  - **M2, họ task gây nhiễu so sánh với M1k:**
    - §7.1 nói rõ so sánh gộp một phần là so sánh giữa họ task, và không hiệu chỉnh theo họ task;
    - §8.1 khuyến nghị so trong cùng họ task;
    - §8.5 nêu hiệu chỉnh theo họ task là hướng cần nghiên cứu;
    - §5.1 và §9 nêu rủi ro winner's curse của M1k.
    - **Phân tích hiệu chỉnh lại theo scaffold × họ task chưa làm**, vì ngoài plan; hỏi user.
  - **M3, thước đo báo động muộn:**
    - nhãn "descriptive" ở mọi chỗ, ghi rằng nó được định nghĩa sau khi thấy vị trí báo động;
    - thêm số đối trọng (báo trong 3 bước sau onset: L 0,080, C₀.₅ 0,085 so với M1 0,014, M1k 0,028);
    - nêu khả năng prompt kéo báo động về cuối run;
    - thêm M1k vào Bảng S5 và S6.
    - **Thử ngưỡng 1/3/5 bước và vị trí tương đối chưa làm**; hỏi user.
  - **M4, RQ2 nói quá:** đóng góp 2, tóm tắt và §7.2 ghi là thăm dò, phụ thuộc scaffold; phép tách không có khoảng tin cậy.
  - **M5, độ ổn định của bộ chấm:**
    - "two limits" thành "one limit and one threat";
    - in 84,5% cạnh 58%;
    - ghi rằng chưa đo độ lặp lại trong cùng phiên, và suy luận lệch giữa phiên dựa trên 17 run bất đồng cùng một kiểm định hậu nghiệm;
    - đóng góp 3 viết "for this monitor".
    - **Thu hẹp tiêu đề là quyết định của user**, vì tiêu đề (a) đã được duyệt.
- **Minor đã sửa:**
  - M1 không hoàn toàn không có đồng hồ (§5.1);
  - "Our tier 1" ở S1;
  - câu "every monitor missed more than half" giờ có căn cứ trong S3.4 (tỷ lệ bỏ sót nhỏ nhất 0,513);
  - GPT-5 nhất quán giữa các mục;
  - định nghĩa β và "threshold cell";
  - M1k trong S5/S6;
  - Hình 1: thêm cổng M1k (vòng rỗng), ghi trục không bắt đầu từ 0 và ghi rằng không có điểm lưới giữa γ = 0,5 và 0;
  - commit của hai plan (S2.4);
  - tiêu đề mục: pandoc hạ một bậc heading;
  - câu về lỗi tự sửa ở §8.5 dựa vào bảng nhãn, không dựa vào mẫu định tính;
  - §9 nêu chưa bỏ dòng số bước khỏi prompt.
- **Minor để lại cho user:**
  - `{{ARTIFACT_URL}}`;
  - ẩn danh hai chiều ("our cheap detector", trích dẫn tự thân), phụ thuộc Q5.

## 5. Bảng xử lý Bậc 1 (DoD 3)

| # | Điểm (summary.md) | Trạng thái |
|---|---|---|
| 1 | Đóng góp 3 (learning curve) | Đã bỏ (§1) |
| 2 | "same call budget"; "matched false-alarm level"; câu M1 "below nominal" | Đã bỏ cả ba. Cổng ngẫu nhiên mô tả bằng số lời gọi thật (§7.2). Oracle khớp PFA theo ô kèm nội suy theo PFA gộp (§7.1, S3.7). Câu về M1 không còn |
| 3 | A10; A5–A9; A11–A13 | A10 sửa (§6.5, S2.4, S3.6). A5 sửa thành 0,0006. A6–A9: câu cũ đã bỏ, bảng ghi "differences computed before rounding". A11: bỏ khung giờ. A12: bỏ 16 GB, ghi concurrency là mặc định. A13: bỏ 0,225, "10 of 4,419" và số SWE/TB kiểm từ dữ liệu |
| 4 | M4 (kiểm γ theo split); M7 (phát biểu đảm bảo) | §5.3 và S2.3 nói rõ rò rỉ qua W_k. §4.5 viết lại: khả hoán đổi hai tầng, dấu bằng nhờ U, trường hợp h = −1 |
| 5 | Tiêu đề, tóm tắt | Tiêu đề (a). Tóm tắt có cảnh báo γ*, nhạy với calibration, phạm vi một LLM/prompt |
| 6 | Dấu vết nội bộ, PFA, Hình 1, font Bảng 2, sắp chữ | Bỏ "two independent reviews". Định nghĩa PFA ở §4.4. Hình 1 mới. t_err/t_lock dạng công thức. Tiêu đề mục đúng cấp |
| 7 | `refs.bib` (E5) | Ghi chú tiếng Việt chuyển sang `annote`; in mã arXiv qua `howpublished`; ghi chú tiếng Anh giữ chữ hoa |
| 8 | Bước bị từ chối đếm là lời gọi; độ trễ gồm thời gian chờ retry | Ghi ở §6.5 và S2.4 |

## 6. Review 3 vòng của Claude (§6 CLAUDE.md)

**Vòng 1, đúng/sai:**
- Số đối chiếu bằng `pin_numbers.py` (135/135) và kiểm toán độc lập (khoảng 1.450 số, không ô bảng nào sai giá trị). Sáu run nguồn ghi ở §6.5 và S2.4.
- Trích dẫn mới đều để dạng UNVERIFIED; danh sách cho user ở `citations-to-verify.md`.
- Mọi số đến từ run thật. Phần định tính do Claude mã hóa, có ghi chú nháp yêu cầu tác giả kiểm.

**Vòng 2, thiết kế:**
- Khung B nhất quán từ tóm tắt đến kết luận: RQ1–RQ4 khớp các mục §7.1–§7.5.
- Mức bằng chứng ghi ở từng kết quả.
- Lỗ hổng còn lại, đã ghi:
  - không hiệu chỉnh theo họ task;
  - ngưỡng 3 bước không thay đổi;
  - M1k chọn trên fold đã mở;
  - chưa đo độ lặp lại trong cùng phiên;
  - chưa bỏ dòng số bước khỏi prompt.
- Nhất quán với #37 (≤ 15 trang: bài chính đúng 15) và #39 (khung B).

**Vòng 3, phản biện:**
- **Câu hỏi khó nhất:** "So sánh với M1k có công bằng không, khi M1k dồn báo động giả vào TB?" Bài nêu rõ ở §7.1 và §8.1. Phép kiểm trực tiếp (hiệu chỉnh theo họ task) chưa làm.
- **"Nghe xuôi tai":** câu "LLM biết độ dài nhờ đọc prefix" là lập luận thiết kế, không phải phát hiện. Bài ghi rõ là chưa kiểm.
- **Mâu thuẫn với chương khác:** bản đầy đủ `manuscript/en/` vẫn theo định vị cũ và chỉ là hồ sơ (#37). Báo cáo Bậc 2 có đính chính.

## 7. Sau hai phân tích reviewer đề nghị (2026-11-04, plan `plans/2026-11-04-reviewer-analyses.md`)

### 7.1 Thay đổi

- **Run:** `cascade-rev/20261104-094545_seed0` (mục A, B) và `cascade-revx/20261104-095756_seed0` (mục C). Báo cáo: `docs/2026-11-04-reviewer-analyses/report.md`.
- **Tóm tắt, mở đầu, đóng góp 2, kết luận:** thêm kết quả hiệu chỉnh theo scaffold × họ task (hậu nghiệm, mô tả). Ở α = 0,1, L và C0.5 hơn M1k. Bỏ báo động cuối run thì phần hơn của L co lại 30–75% tùy mốc cắt; C0.5 vẫn hơn ở mọi mốc. Ở α = 0,05 không detector nào hơn M1k.
- **§7.1:**
  - đoạn mới về hiệu chỉnh theo họ;
  - câu về độ nhạy của mốc cắt, gồm kết quả bất lợi cho L ở α = 0,05;
  - con trỏ từ câu "advantage over M1k was not demonstrated";
  - câu oracle khớp PFA rút gọn còn một câu kèm con trỏ tới S3.7, để giữ 15 trang.
- **§8.1** đổi tên thành "The clock and the task family are confounded". **§8.5, §9, §10** sửa cho khớp.
- **Tài liệu bổ sung:** S2.4 (run, commit, kho riêng tư), S2.5 (định nghĩa), S3.16 (bảng S16–S18), S3.17 (bảng S19).
- **Sửa lỗi của #41:** ba chỗ còn nói phát hành code và điểm (đóng góp 4, §9, §10) đã bỏ. Lần sửa #41 chỉ tìm `{{ARTIFACT_URL}}` nên bỏ sót ba chỗ này.
- **Giới hạn trang:** bảng tóm tắt hai cách hiệu chỉnh chuyển từ §7 sang Table S16 vì bài chính lên 16 trang; §7.1 giữ các số chính trong văn bản.

### 7.2 Vòng 1 — đúng/sai

- **Script ghim số `pin_numbers.py`: 222/222.**
  - Phần (A) gồm bốn bảng mới.
  - Phần (B) thêm 26 mục, có kiểm suy diễn: khoảng giá trị theo mốc cắt, số mốc có CI loại 0, ô ngưỡng vô hạn, ngưỡng n ≥ 19, khoảng M1k − M1.
  - **Lần chạy đầu bắt được hai số sai do trừ số đã làm tròn:**
    - khoảng M1k − M1 khi hiệu chỉnh theo scaffold là 0,054, không phải 0,053;
    - phần co lại là 30–75%, không phải 31–75%.
    - Đã sửa trong bài.
- **Báo cáo checkpoint:** `make_tables.py check` 22/22.
- **Run:** cả hai có `code_dirty: false`; tự kiểm trong lệnh đều qua.
- **Trích dẫn:** không có trích dẫn mới.

### 7.3 Vòng 2 — thiết kế

- **Bằng chứng chính vẫn là hiệu chỉnh theo scaffold, đã đăng ký trước.** Kết quả theo họ được gắn nhãn "post hoc, descriptive" ở mọi chỗ.
- **Không rò rỉ:** cùng run hiệu chỉnh, cùng fold.
- **PFA thực tế khớp nhau hơn** khi hiệu chỉnh theo họ (0,080–0,083), nên so sánh công bằng hơn. Bài có nêu điều này.
- **Nhất quán với quyết định:** #39 (M1k là comparator rẻ chính), #40 (ba mức bằng chứng), #41 (không phát hành code).

### 7.4 Vòng 3 — phản biện

- **Câu khó nhất:** "phân tích hậu nghiệm đảo chiều kết luận; vì sao tin?"
  - Bài in cả hai cách hiệu chỉnh, gắn nhãn mô tả.
  - Bài nêu: thứ tự phân tích (mục C sau khi thấy mục A); CI giữ ngưỡng cố định nên bỏ qua dao động hiệu chỉnh lớn hơn ở ô nhỏ; không kiểm soát đa so sánh.
- **Giả định chưa kiểm:**
  - trao đổi được trong ô;
  - thang điểm rời rạc có trần có thể chịu n nhỏ khác thang liên tục. Đã thêm ở §9.
- **Rủi ro diễn giải:** thước đo mốc cắt cần biết độ dài run, nên chỉ mô tả vị trí báo động. Đã thêm ở §9.

### 7.5 Review độc lập (subagent context sạch, opus)

- **Số:** mọi số trong văn bản sửa đều khớp run. Không câu nào nói phát hành code.
- **6 Major, đều về cách kết luận:**
  1. Câu "các mốc cắt khác cho cùng bức tranh" sai khi hiệu chỉnh theo họ: CI của L − M1k loại 0 ở 3/5 mốc.
  2. Thiếu kết quả bất lợi cho L ở α = 0,05 sau khi bỏ báo động muộn.
  3. Thiếu cảnh báo α = 0,05 ở tóm tắt và kết luận.
  4. CI giữ ngưỡng cố định.
  5. Tiêu đề §8.1 và câu "M1k dồn báo động nhầm" nói quá, vì M1 cũng dồn báo động nhầm như vậy.
  6. Chưa nêu thứ tự phân tích.
- **Minor và câu chữ:** 13 mục, gồm:
  - nhãn mức bằng chứng thống nhất;
  - "exceeded" với CI chứa 0;
  - thang rời rạc;
  - đa so sánh;
  - thước đo mốc cắt cần T;
  - PFA khớp hơn;
  - con trỏ;
  - lý do hiệu chỉnh theo nhóm;
  - "at a reviewer's suggestion" lộ quy trình nội bộ;
  - kho git riêng tư.
- **Xử lý:**
  - 6 Major và 12 Minor/câu chữ đã sửa.
  - Mục 18 (các ghi chú nháp cho tác giả) giữ lại, chờ tác giả: kiểm 30 run mã hóa; trang của hướng dẫn CodeTracer; ghi chú `[CITE: own earlier report — TBD]`.

## 8. Viết lại quanh kết luận chính (2026-11-04, #43)

### 8.1 Thay đổi

- **Kết luận chính** (user chọn): lợi thế của monitor LLM so với detector rẻ không bền.
- **Tóm tắt** viết lại, 249 từ:
  - còn các số: 2,226; −0,047 [−0,081; −0,014]; 0,072 [0,039; 0,103]; 12%; 58%; "more than half";
  - bỏ: 0,327/0,276; 0,140/0,191; 0,370; 26%; 84,5%; 0,102; 0,025; 0,054. Các số này vẫn ở §7.
- **Mở đầu:**
  - đoạn kết quả tách làm hai: kết luận chính, rồi các kết quả phụ;
  - đóng góp 1 là kết luận chính, đóng góp 3 rút gọn;
  - bỏ "although each was fixed before it was run".
- **§10:**
  - thêm câu kết luận chính, câu về Bảng S9, câu gợi ý cho người đánh giá;
  - rút câu đầu;
  - "That calibration" đổi thành "Per-scaffold calibration".
- **Kiểm số:** `pin_numbers.py` 220/220 (bỏ 14 pin của câu đã xóa, thêm 12). Bài chính 15 trang.

### 8.2 Vòng 1 — đúng/sai

- **Kiểm suy diễn mới trong `pin_numbers.py`:**
  - đảo chiều ở α = 0,1: khi hiệu chỉnh theo scaffold và bỏ báo động 3 bước cuối, L − M1k có cận trên < 0; khi hiệu chỉnh theo họ, cận dưới > 0;
  - C0.5 giữ phần hơn khi bỏ báo động cuối run chỉ khi hiệu chỉnh theo họ (cận dưới > 0 theo họ, ≤ 0 theo scaffold);
  - α = 0,05: không bộ LLM nào có cận dưới > 0 so với M1k, dưới cả hai cách hiệu chỉnh, ở mọi mốc cắt;
  - Bảng S9: L − M1, L − M1k, C0.5 − M1k chứa 0 ở cả hai mức α.
- **Bốn lỗi bắt được khi tự review, đã sửa:**
  1. Cảnh báo "sensitive to calibration variability" chỉ gắn với L − M1 ở α = 0,1. Theo Bảng S9, L − M1k ở α = 0,05 ([−0,113; 0,009]) và L − M1 ở α = 0,05 cũng chứa 0. Thay bằng câu chung "None of these differences excluded 0 when the calibration was also resampled".
  2. "although each was fixed before it was run" không đúng với phân tích mốc cắt (định nghĩa sau khi thấy thời điểm báo động).
  3. Gợi ý "calibrate within groups" thiếu điều kiện cỡ nhóm: ở α = 0,05 có 7/30 ô ngưỡng vô hạn. Thêm "large enough".
  4. "That calibration" ở §10 mơ hồ sau câu về bootstrap.
- **Trích dẫn:** không có trích dẫn mới. Không có số mới: mọi số đã có ở §7 hoặc trong tài liệu bổ sung.

### 8.3 Vòng 2 — thiết kế

- **Kết luận chính đứng được ở cả ba mức bằng chứng:**
  - đăng ký trước: L − M1 trái dấu giữa hai mức α;
  - P1: L − M1k ≈ 0 ở α = 0,1 và âm ở α = 0,05;
  - mô tả: đảo chiều theo mốc cắt và theo cách nhóm hiệu chỉnh.
- **Không đổi metric, không thêm phân tích:** chỉ đổi cách trình bày.
- **Nhất quán với quyết định:** #39 (M1k là comparator rẻ chính), #41 (không phát hành code, không ghi phần AI làm), #42.
- **Tiêu đề** "What Limits LLM Monitors…?" vẫn hợp nhưng không nói kết luận chính. Để user quyết.

### 8.4 Vòng 3 — phản biện

- **Câu khó nhất:** "kết luận 'không bền' dựa vào phân tích hậu nghiệm; tác giả đi tìm sự mong manh?"
  - Ngay ở mức đăng ký trước và P1 đã không có phần hơn bền.
  - Mọi hiệu so với M1/M1k chứa 0 khi hiệu chỉnh lại.
  - Phân tích hậu nghiệm chỉ cho thấy hiệu lệch được về cả hai phía.
- **Phản biện ngược:** "C0.5 hơn M1k ở mọi mốc cắt khi hiệu chỉnh theo họ, sao gọi là không bền?"
  - Phần hơn đó chỉ có dưới một cách hiệu chỉnh hậu nghiệm, chỉ ở α = 0,1, với CI giữ ngưỡng cố định.
  - Tóm tắt và mở đầu nói rõ cả ba điều kiện.
- **Mâu thuẫn với chương khác:** §7.1 vẫn dùng quy tắc định trước ("sensitive to calibration variability" cho L − M1). Câu chung ở tóm tắt bao luôn trường hợp đó, nên không mâu thuẫn.

### 8.5 Review độc lập (subagent context sạch, opus) và xử lý

- **Báo cáo:** `docs/2026-11-04-independent-review/review.md`, đọc bản ở commit `bbef922`.
- **Kết quả:** `pin_numbers.py` 220/220. Quyết định: major revision.
- **Kiểm lại số:** Claude đối chiếu các số reviewer dẫn với `cascade-rev` và `cascade-revx`; tất cả đều đúng, gồm L2 theo ô, M1k ≈ B0, PFA của C0.5 trên TB.
- **User chọn** (AskUserQuestion): sửa chữ ngay, sau đó lập plan cho lưới độ bền; đổi nhãn "pre-registered" thành "pre-specified".

| Mục | Xử lý ở bản này | Còn lại |
|---|---|---|
| M1: kết luận chính nói rộng quá | Đã sửa. Kết luận thu hẹp về M1k. Kết quả bền C0.5 > M1 (0,094; giữ khi hiệu chỉnh lại, khi bỏ báo động cuối run, khi hiệu chỉnh theo ô) đưa vào tóm tắt, §1, §10 | — |
| M2: bỏ sót L2 | Đã định nghĩa "LLM monitors (L, L2, C0.5)". Số của L2 theo ô và theo mốc cắt đưa vào §7.1; §1 nói L2 hơn M1k 0,054 ở α = 0,05, chưa có khoảng tin cậy. Bỏ câu "neither exceeded M1k under either calibration" | CI cho L2 − M1k (plan lưới) |
| M3: hai chuẩn bất định | Ghi "fixed-threshold intervals; neither was recalibrated" ở tóm tắt, §1, §8.1. §9 thêm: bootstrap hiệu chỉnh lại đẩy khoảng của bộ LLM lên ở α = 0,05; phân tích theo ô và theo mốc cắt chưa hiệu chỉnh lại | Khoảng hiệu chỉnh lại hoặc subsampling cho theo ô và mốc cắt (plan lưới) |
| M4: thước đo báo động muộn lệch một phía | Gọi là "credit-only" ở §7.1, §9; ghi vị trí báo động giả trên S chưa đo | Biến thể đối xứng, vị trí báo động giả trên S (plan lưới) |
| M5: hiệu chỉnh theo ô là estimand khác | §8.1: là câu hỏi triển khai khác, không phải phép sửa. M1k ≈ B0 ở §1, §7.1, §8.1, §10, tóm tắt. C0.5 cũng dồn báo động nhầm về TB (0,156 so với 0,066) ở §1, §7.1, §8.1, §10 | Oracle khớp PFA theo ô (plan lưới) |
| M6: nhãn "pre-registered" | Đổi thành "pre-specified" toàn bài (cả `tables.py`). §6.3, §9, S2.4 ghi rõ kế hoạch nội bộ, không đăng ký công khai | Đưa nguyên văn kế hoạch vào phụ lục: kế hoạch viết tiếng Việt, cần user quyết |
| M7: quá dày điều kiện | Tóm tắt viết lại theo bố cục reviewer gợi ý (monitor đơn lẻ và có cổng; so với M1 rồi M1k), 245 từ | Hình lưới độ bền (plan lưới) |
| Minor 1, 5–9, 11–13, 15, 16 | Đã sửa | — |
| Minor 2, 3 | Không còn áp dụng sau khi viết lại tóm tắt | — |
| Minor 4 (58%) | Giữ 58% | Có thể thay bằng số ở mức run khi viết lại từ lưới |
| Minor 10 (PFA kỳ vọng không phụ thuộc detector) | Chưa thêm, vì giới hạn trang | — |
| Minor 14 (tiêu đề) | Chưa đổi | User quyết |

- **Giữ 15 trang:** chuyển sang tài liệu bổ sung các chi tiết sau:
  - cổng thời gian trên mini-SWE-agent (S3.10);
  - đường cổng ngẫu nhiên (S3.10, vốn đã có);
  - thứ tự số ô trần (S3.5);
  - điểm dồn ở hai đầu thang (S3.14, vốn đã có);
  - backbone cùng nhà cung cấp (S3.12);
  - độ dài run có lỗi được sửa (S3.13).
- **Bỏ các câu trùng:**
  - chi phí ở §7.2 (§8.2 đã có);
  - SWE/GPT-5 ở §8.5 (§7.5, §10 đã có);
  - thời điểm báo động ở §10;
  - γ = 2 ở §7.2 (bảng đã có).
- **Kiểm số:** `pin_numbers.py` 233/233. Thêm 23 pin cho câu mới, gồm kiểm suy diễn:
  - C0.5 − M1 bền (khoảng hiệu chỉnh lại, mốc cắt, theo ô);
  - không phần hơn nào so với M1k được chứng minh khi hiệu chỉnh theo scaffold;
  - M1k ≤ B0 theo ô;
  - đảo chiều với khoảng ngưỡng cố định, và run `cascade-rev` không có hàng `recal`;
  - L2 − M1k = 0,054.
- **Kích thước:** bài chính 15 trang; tài liệu bổ sung 19 trang.

### 8.6 Review 3 vòng cho lần sửa sau review

- **Vòng 1 (đúng/sai):**
  - Mọi số mới đều có pin.
  - Câu "M1k detected no more than B0" chỉ đúng ở α = 0,1 (ở α = 0,05 M1k 0,123 > B0 0,112). §1 đã ghi "at α = 0.1"; tóm tắt và §10 đặt câu này trong ngữ cảnh α = 0,1.
  - Câu "Against M1k, no advantage was demonstrated" đúng vì L2 không được kiểm định. §7.1 nêu số của L2 để người đọc tự thấy.
- **Vòng 2 (thiết kế):**
  - Không thêm phân tích; chỉ trình bày lại số đã có.
  - Kết luận chính hẹp hơn nhưng vẫn là phương án user chọn ở #43, vì phương án đó vốn nói về detector biết số bước.
- **Vòng 3 (phản biện):**
  - Câu khó nhất còn lại: "đảo chiều chỉ có khoảng ngưỡng cố định, và thước đo báo động muộn lệch một phía". Bài đã nói rõ cả hai điều. Lời đáp đầy đủ cần lưới độ bền, nên lập plan riêng.

## 9. Viết lại theo lưới độ bền (2026-11-04, #44; plan `plans/2026-11-04-robustness-grid.md` bước 5)

### 9.1 Thay đổi

- **Run:** `cascade-grid/20261104-154601_seed0` (code `2e84d95`). Báo cáo checkpoint `docs/2026-11-04-robustness-grid/report.md`.
- **User chọn ở checkpoint:** định vị A (giữ kết luận chính, giải thích lại); tiêu đề "Calibration Choices Decide…".
- **Bản thảo:**
  - viết lại tóm tắt, §1, §6.3, §7.1 (đoạn "Robustness grid" và Hình 1), §8.1, §9, §10;
  - thêm S3.18 (Bảng S20–S23) và S5 (bản dịch kế hoạch đánh giá);
  - rút gọn chi tiết phụ ở §7.2–§7.5 và §8; các số bị bỏ khỏi văn bản vẫn có trong bảng.
- **Commit:** `ad0c7c5` là bản đưa review độc lập lần 2; các sửa sau review nằm ở commit kế tiếp.
- **`refs.bib`:** mục Terminal-Bench (`merrill2026terminalbench`) rút từ 85 tác giả xuống 6 tác giả đầu kèm "and others" (in ra "et al."). Mục này chiếm 17 dòng và là nguyên nhân chính khiến bài lên 16 trang.

### 9.2 Vòng 1 — đúng/sai

- **Kiểm số:** `pin_numbers.py` 363/363.
  - Phần (A) thêm bốn bảng S20–S23.
  - Phần (B) có kiểm suy diễn trên bảng `grid` cho mọi câu kiểu "không cặp nào…", "chỉ L2…", "chỉ trên TB", "khoảng như bộ đếm bước", "biến lợi thế thành thâm hụt nhỏ", "8–76%", "24.7%".
- **Bắt được khi tự review:**
  1. Bản nháp §8.1 định viết "phần hơn của L2 không đến từ báo động cuối run". Câu này sai: theo ô, phần hơn giảm từ 0.159 xuống 0.081, dù vẫn bền. Đã sửa trước khi đưa vào bài.
  2. Báo cáo checkpoint ghi "không cặp nào đổi dấu giữa hai thước đo". Ở α = 0,05 có hai cặp đổi dấu; đã sửa.
  3. Chữ "where" trong câu oracle ở §7.1 gây mơ hồ; đã sửa.

### 9.3 Vòng 2 — thiết kế

- Đọc lưới theo quy tắc R1–R3 và theo các hệ quả đã chốt trong plan §4. Không đổi metric, không thêm kiểm định.
- Nhất quán với #39 (M1k là comparator chính), #41 (không phát hành code, không ghi phần AI làm) và #43.

### 9.4 Vòng 3 — phản biện

- **Câu khó nhất:** "lưới thêm sau review; phần dương dựa vào hiệu chỉnh theo họ, là phân tích hậu nghiệm".
  - Kết luận chính là âm và có điều kiện (không cặp nào đạt R1).
  - Mọi kết quả theo họ đều gắn nhãn mô tả.
  - Quy tắc đọc được commit trước khi chạy (`3a4d9da`).
- **Giới hạn còn lại:**
  - Độ phủ của bootstrap hiệu chỉnh lại chưa xác lập, và khoảng bị lệch tâm (ở α = 0,05, và theo họ cả ở α = 0,1).
  - Oracle là trong mẫu.
  - Lưới chỉ xét một cách nhóm thay thế.

### 9.5 Review độc lập lần 2 (subagent opus, context sạch; `docs/2026-11-04-robustness-grid/review.md`)

- **Kết quả:** quyết định major revision. `pin_numbers.py` 355/355. Quy tắc R1/R2 được áp đúng.
- **Kiểm lại:** Claude đối chiếu các số mới reviewer dẫn, đều đúng:
  - theo họ, L2 trên SWE phát hiện 0.031 ở PFA 0.075;
  - oracle theo scaffold ở β = 0,1 cho +0.033 / +0.052 / +0.039.

| Mục | Xử lý |
|---|---|
| M1: "depended mainly on grouping" vượt R1–R3 | Bỏ "mainly". Kết luận: so sánh phụ thuộc cả cách nhóm hiệu chỉnh lẫn cách đếm báo động cuối run. §7.1 thêm: theo scaffold, bỏ báo động cuối run biến phần hơn của L2 và $C_{0.5}$ thành thâm hụt nhỏ |
| M2: tiêu đề nói quá và sai đối tượng | Chưa đổi. Trình user, vì tiêu đề do user chọn |
| M3: khoảng hiệu chỉnh lại dùng không đối xứng | Phía theo họ nay viết "in point estimate"; với khoảng hiệu chỉnh lại chỉ L2 và $C_{0.5}$ (mọi báo động), và chỉ L2 ở mọi cách đếm |
| M4: "robustly" cho L2 lệch nghĩa R1; chỉ trên TB | Bỏ "robustly"; ghi rõ "both kinds of interval under every counting rule … on Terminal-Bench tasks only"; §7.1 nêu số trên SWE |
| M5: chi phí của hiệu chỉnh theo họ | §7.1 và §8.1 nêu 24.7% run $F^{+}$ không thể phát hiện ở α = 0,05 |
| M6: trục của lưới chọn sau khi thấy số | §9 thêm câu: cả hai trục đã từng đổi dấu một so sánh; chỉ xét một cách nhóm thay thế |
| M7: câu oracle theo scaffold sai | Sửa: theo scaffold, phần hơn nhỏ hơn ở β = 0,1 (0.033–0.052) và dấu lẫn lộn ở β = 0,05 |
| Minor 1: thiếu run lưới ở §6.5, S2.4 | Đã thêm, kèm commit code và commit plan |
| Minor 2: nhãn mức bằng chứng ở tóm tắt | Đã sửa: "(descriptive)" cho hiệu chỉnh theo họ; "(pre-specified)" cho $C_{0.5}$ > M1, kèm lưu ý không bền |
| Minor 3: §6.3 | Thêm lý do lưới thuộc mức mô tả |
| Minor 4: độ dài tóm tắt | 247 từ khi đếm mỗi công thức $…$ là một từ, theo quy ước dự án |
| Minor 5: lưu ý ở α = 0,05 | Đặt cạnh câu về L2 ở §7.1; §1 bỏ câu α = 0,05 về L2 |
| Minor 6: "no more than a step counter" | Đổi thành "about as much as"; §9 nêu khoảng lệch tâm theo họ ở α = 0,1 |
| Minor 7: "step index mostly carried the task family" | Bỏ khỏi tóm tắt |
| Minor 8: thiếu L2 trong khoảng PFA | Thêm (0.078–0.083) |
| Minor 9: 30–75% | Ghi rõ credit-only; thêm 8–76% với thước đo đối xứng |
| Minor 10: Hình 1 | Chú thích ghi 5/7 cặp, c = 3, định nghĩa "per family", trỏ tới S20–S21. Thêm đầu mút cho khoảng hiệu chỉnh lại |
| Minor 11: S3.18 thiếu phân loại ở α = 0,05 | Đã thêm |
| Minor 12: đoạn §1 dài | Rút gọn; không đổi sang gạch đầu dòng vì giới hạn trang |
| Minor 13: §9 và 7,5% run | §7.1 nêu cả hai thước đo đều loại 7,5% run $F^{+}$ |
| Minor 14: thiếu #44 | Đã ghi |

