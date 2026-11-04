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
