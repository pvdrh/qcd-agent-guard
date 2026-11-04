# Plan — Lưới độ bền cho so sánh monitor LLM với detector rẻ (sau review độc lập #43)

- **Trạng thái:** user duyệt 2026-11-04; thực thi native trên `main`. Cùng lúc user đồng ý đổi tiêu đề (đề xuất ở checkpoint, vì tiêu đề phụ thuộc kết quả R1–R3) và dịch kế hoạch đánh giá sang tiếng Anh làm phụ lục (M6).
- **Thực thi (2026-11-04):** bước 0–4 xong.
  - Code `2e84d95`; run `results/cascade-grid/20261104-154601_seed0` (`code_dirty: false`, ba tự kiểm qua).
  - Báo cáo checkpoint `docs/2026-11-04-robustness-grid/report.md` (`make_tables.py check` 40/40).
  - Không chạm điểm dừng: không cặp LLM − M1k nào đạt R1. Câu "$C_{0.5}$ > M1 bền" không đạt R1, phải sửa; phép đảo chiều chỉ đứng với khoảng ngưỡng cố định.
  - Dừng trước bước 5, chờ user chọn định vị và tiêu đề.
  - Phụ lục S5 (bản dịch kế hoạch đánh giá, M6) làm trong lúc chờ run.
- **Sau checkpoint (2026-11-04):** user chọn định vị A và tiêu đề "Calibration Choices Decide…". Bước 5 xong:
  - bản thảo `ad0c7c5`;
  - review độc lập lần 2 `docs/2026-11-04-robustness-grid/review.md`, các sửa ở commit kế tiếp;
  - quyết định #44.
  - Lệch so với plan: bỏ chữ "mainly" của định vị A theo review (M1); tiêu đề user chọn lại theo M2: "When Does an LLM Monitor Beat a Clock-Aware Detector?".
- **Căn cứ:**
  - Review độc lập `docs/2026-11-04-independent-review/review.md` (major revision). Các Major M2, M3, M4, M5 cần số chưa có.
  - User chọn (2026-11-04): sửa chữ trước (commit `5656678`), sau đó lập plan lưới; xem bảng xử lý ở `docs/2026-11-03-manuscript-b/review.md` §8.5.
- **Tính chất:** hậu nghiệm, mô tả. Mọi lựa chọn (cặp so sánh, điều kiện, loại khoảng, quy tắc đọc) chốt trong plan này trước khi chạy và in hết, kể cả chiều bất lợi cho LLM. Không thêm họ kiểm định.
- **Chi phí API:** 0 USD; chỉ dùng điểm LLM đã có.

## 1. Mục tiêu và tiêu chí xong (DoD)

**Mục tiêu.** Trả lời bằng số bốn câu reviewer đặt ra, theo cùng một chuẩn bất định cho mọi điều kiện:

1. L2 so với M1k có cùng kiểu phụ thuộc như L và $C_{0.5}$ không (M2)?
2. Phép đảo chiều của L − M1k có còn khi dùng bootstrap hiệu chỉnh lại, chuẩn đã dùng để hạ cấp kết quả pre-specified (M3)?
3. Thước đo báo động muộn đối xứng (cắt cả run S lẫn F⁺ ở T − c, hiệu chỉnh lại) có cho kết quả khác thước đo credit-only không, và báo động nhầm trên S rơi vào cuối run nhiều đến đâu (M4)?
4. Khi khớp PFA trong từng ô scaffold × họ task, phần hơn của $C_{0.5}$ so với M1k còn bao nhiêu (M5)?

**Xong khi có:**

1. **Code và test.** Thêm vào `qcd/cascade_post.py`:
   - hàm che c bước cuối;
   - tham số `sub` và `last` cho `boot_seed`;
   - tham số nhóm cho `oracle_seed`;
   - hàm vị trí báo động nhầm;
   - lệnh `grid`.

   Test mới viết trước (TDD), `python -m pytest -q tests/` xanh.
2. **Run** `results/cascade-grid/<ts>_seed0`, có `code_dirty: false`, qua mọi tự kiểm ở §4.
3. **Báo cáo checkpoint** `docs/2026-11-04-robustness-grid/report.md`:
   - bảng lưới đầy đủ;
   - kết quả áp quy tắc đọc R1–R3;
   - oracle theo ô;
   - vị trí báo động nhầm.

   Số trong báo cáo kiểm bằng script `make_tables.py check`.
4. **Dừng ở checkpoint**, trình user. Việc viết lại bản thảo (bước 5) chỉ làm sau khi user quyết.
5. **Sau khi user quyết:**
   - tóm tắt, §1, §7.1, §10 viết lại từ lưới, kèm một hình lưới độ bền ở §7.1;
   - bảng đầy đủ ở tài liệu bổ sung;
   - `pin_numbers.py` xanh; bài chính ≤ 15 trang; tóm tắt ≤ 250 từ;
   - review 3 vòng và một lượt review độc lập.

## 2. Giả định và ẩn số

**Đã giải trước khi viết plan** (kiểm ngày 2026-11-04):

- **Thời gian chạy.** Run `cascade-post` gọi `boot_seed` khoảng 1.090 lần (90 cho detector, 1.000 cho cổng ngẫu nhiên) và chạy 14 phút (`started_at` 16:10:26, `finished_at` 16:24:46). Lưới cần khoảng 720 lần gọi (§6).
- **Thống kê nhân quả.** Cả sáu thống kê (M1, M1k, B0, L, L2, $C_{0.5}$) ở bước k chỉ dùng các bước ≤ k (`stat_fns`, `cascade.l2`, `cascade.gated`). Vì vậy cắt run ở T − c không làm đổi giá trị các bước còn lại.
- **Giá trị nhỏ nhất** trên run test: M1, M1k, L, L2 là 0; B0 là 1; $C_{0.5}$ là −1 (bước cổng đóng). `flat_alarm` và `cascade.alarm` bỏ qua bước có s < 0. Do đó che bước bằng −1 tương đương "cổng đóng", và quy ước của §4.5 về ngưỡng h = −1 áp nguyên cho run bị che.
- **Run ngắn.** Mọi run có T ≥ 5. Không run nào có T ≤ 3. Chỉ một run S có T = 5, nên bị che hết khi c = 5 (không bao giờ báo động; cặp hiệu chỉnh là (−1, u)). Mốc tương đối c = ⌈f·T⌉ luôn còn ít nhất một bước.
- **Code dùng lại được:**
  - `subsets(X, key)` và `fast_alarm(…, sub)`: hiệu chỉnh theo ô (`cascade-rev`);
  - `cut_rows`: credit-only (`cascade-revx`);
  - `boot_seed`: bootstrap hiệu chỉnh lại, hiện chỉ theo scaffold và chỉ "mọi báo động";
  - `oracle_seed`: oracle khớp PFA theo ô (seed, fold, scaffold).

**Giả định:**

- Bootstrap hiệu chỉnh lại có hoàn lại (Supplementary Section S2.5) là chuẩn của bài. Độ lệch của nó ở α = 0,05 (S3.9) được nêu như giới hạn, không sửa trong plan này.
- Trọng số rút lại task `Wf` (seed 0, B = 2000) dùng chung cho mọi điều kiện, như `cascade-post`. Nhờ vậy các khoảng ghép cặp được với nhau.

**Ẩn số không ảnh hưởng thiết kế:**

- Hình cụ thể (dạng hàng điều kiện × cột cặp, điểm và hai khoảng) chọn khi viết, theo skill `dataviz`.
- Câu chữ viết lại phụ thuộc kết quả; quyết ở checkpoint.

## 3. Phương án đã cân nhắc

**Loại khoảng hiệu chỉnh lại:**

- **(a) Chọn:** dùng lại bootstrap có hoàn lại của S2.5 cho mọi điều kiện.
  - Đây là đúng chuẩn đã dùng để hạ cấp kết quả pre-specified, nên trả lời thẳng M3(a).
  - Code có sẵn, tự kiểm được với `cascade-post`.
- **(b) Subsampling không hoàn lại (m-out-of-n) kèm mô phỏng độ phủ:** chưa làm.
  - Phải chọn m tùy ý.
  - Mô phỏng cần một mô hình sinh điểm rời rạc có trần mà ta chưa có, và kết quả vẫn không có bảo đảm.
  - Phạm vi plan sẽ gấp đôi.
  - Nêu như giới hạn ở §9; làm sau nếu reviewer thật đòi.
- **(c) Không hiệu chỉnh lại:** loại, vì M3 còn nguyên.

**Thước đo báo động muộn:**

- **(a) Chọn:** giữ credit-only (đã có) và thêm bản đối xứng.
  - Bản đối xứng: thống kê của mọi run (S và F⁺, cả hiệu chỉnh lẫn kiểm tra) bị che từ bước T − c + 1. Hiệu chỉnh lại trên run S đã che. Phát hiện là a ∈ [τ, T − c]; PFA tính trên run S đã che.
  - Báo cả hai, vì reviewer hỏi chính sự khác nhau giữa hai thước đo.
- **(b) Chỉ bản đối xứng:** loại, vì mất so sánh với số đã in.

**Cặp so sánh:**

- **(a) Chọn:** {L, L2, $C_{0.5}$} × {M1, M1k}, thêm B0 − M1k để thấy độ mạnh của comparator (M5d). Tổng 7 cặp.
- **(b) Chỉ hai cặp đã kiểm định (L, $C_{0.5}$ − M1k):** loại, vì M2.

**Oracle theo ô:**

- **(a) Chọn:** tổng quát hóa `oracle_seed` (oracle khớp PFA đúng β, trộn ngẫu nhiên hai ngưỡng kề nhau) sang ô (seed, fold, scaffold, họ task).
- **(b) Nội suy đường phát hiện–PFA:** loại. Cần thêm nhiều ngưỡng, và oracle đã có, đã được tự kiểm.

## 4. Thiết kế (chốt trước khi chạy)

**Detector:** M1, M1k, B0, L, L2, $C_{0.5}$ (bộ `EXTRA`). **α:** 0,1 và 0,05. Seed 0–4. Fold, thống kê, tie-breaking như run chính.

**Cặp (7):** L − M1, L2 − M1, $C_{0.5}$ − M1, L − M1k, L2 − M1k, $C_{0.5}$ − M1k, B0 − M1k.

**Điều kiện:**

- **Hiệu chỉnh:** theo scaffold (như run chính) và theo ô scaffold × họ task (như `cascade-rev`).
- **Cách đếm báo động:**
  - mọi báo động;
  - credit-only ở mốc c (thước đo của `cascade-revx`);
  - đối xứng ở mốc c.

  Mốc c ∈ {1, 3, 5 bước; 10%, 20% của T}.
- **Điều kiện chính** (dùng cho quy tắc đọc): 2 cách hiệu chỉnh × {mọi báo động, credit-only c = 3, đối xứng c = 3} = 6 điều kiện. Các mốc còn lại là độ nhạy: in ở tài liệu bổ sung, không dùng trong quy tắc.

**Mỗi ô của lưới (cặp × điều kiện × α):**

- Δ phát hiện (trung bình 5 seed);
- khoảng bootstrap theo task với ngưỡng cố định (`metrics.ratio`, `metrics.REPS`, như bài);
- khoảng bootstrap hiệu chỉnh lại (`Wf`, B = 2000, percentile 2,5–97,5 của trung bình 5 seed, như `recal_rows`);
- PFA theo task của hai detector.

**Vị trí báo động nhầm:** với mỗi detector, α và cách hiệu chỉnh, tỷ lệ báo động trên run S rơi vào c bước cuối (a > T − c) trên tổng số run S có báo động. Mốc c như trên. Ngưỡng của "mọi báo động". Không có khoảng tin cậy.

**Oracle theo ô:**

- Ô = (seed, fold test, scaffold, họ task); β ∈ {0,01, …, 0,20} như S3.7.
- Báo phát hiện và PFA theo task gộp của sáu detector; Δ của 7 cặp ở β = 0,05 và 0,1.
- Không có khoảng tin cậy (oracle trong mẫu, mô tả).

**Quy tắc đọc** (chốt trước khi chạy; mức α xét riêng):

- **R1 — hơn bền:** X hơn Y một cách bền ở mức α khi Δ > 0 và cả hai loại khoảng loại 0 ở cả 6 điều kiện chính.
- **R2 — kém bền:** như R1 với Δ < 0.
- **R3 — phụ thuộc lựa chọn đánh giá:** không đạt R1, không đạt R2, và có hai điều kiện chính cho Δ trái dấu (ước lượng điểm).

**Hệ quả lên câu chữ** (chốt trước; áp ở bước 5 sau khi user quyết):

- **Kết luận chính** "the LLM monitors had no robust advantage over M1k" giữ nguyên nếu không cặp {L, L2, $C_{0.5}$} − M1k nào đạt R1 ở mức α nào. **Nếu có, chạm điểm dừng §6.**
- **Câu "$C_{0.5}$ > M1 bền ở α = 0,1"** của tóm tắt giữ nếu $C_{0.5}$ − M1 đạt R1 ở α = 0,1. Nếu không đạt, câu đổi theo đúng điều kiện nào làm nó hỏng.
- **Câu "đảo chiều"** giữ nếu L − M1k có một điều kiện chính với cả hai loại khoảng < 0 và một điều kiện chính với cả hai loại khoảng > 0. Nếu chỉ khoảng ngưỡng cố định đạt, bài nói đúng như vậy.
- **L2:** câu "L2 led M1k by 0.054 without an interval" thay bằng số có khoảng.

**Tự kiểm** (lệch thì dừng, không ghi run):

1. **Khoảng ngưỡng cố định**, cho các cặp đã có:
   - L − M1, $C_{0.5}$ − M1, L − M1k, $C_{0.5}$ − M1k ở "mọi báo động" (hai cách hiệu chỉnh) và credit-only (mọi mốc) trùng hàng của `cascade-rev`/`cascade-revx`, sai lệch ≤ 1e-12;
   - phát hiện của L2 và B0 trùng hàng `cellcal`.
2. **Bootstrap hiệu chỉnh lại**, khi `sub` = theo scaffold, `last` = None và không che: phát hiện, PFA và Δ trùng hàng `recal` của `cascade-post` cho mọi detector và cặp có ở đó, sai lệch ≤ 1e-12.
3. **Oracle** với nhóm = scaffold trùng hàng `oracle_exact` của `cascade-post`, sai lệch ≤ 1e-12.
4. **Thước đo đối xứng** với c = 0 trùng "mọi báo động". Kiểm trong test, không cần ghi run.

**Test (TDD; viết trước, xem đỏ rồi mới viết code):**

- **Hàm che `mask_last(x, starts, T, last)`:**
  - đặt −1 cho bước k > T − c;
  - c = 0 giữ nguyên;
  - run bị che hết cho M = −1 và không bao giờ báo động.
- **`boot_seed(…, sub, last)` trên `_fake_X`:**
  - mặc định trùng hành vi cũ;
  - `last` chỉ đổi phát hiện, không đổi PFA;
  - hiệu chỉnh theo ô dùng đúng tập hiệu chỉnh của ô.
- **`oracle_seed(…, sub)`:** với nhóm theo ô, PFA theo task của mỗi ô bằng β (trong sai số trộn).
- **`fa_end_share(a, T, pop, last)`:** đếm đúng báo động nhầm trong c bước cuối, ví dụ tay.

## 5. Các bước và checkpoint

0. **Duyệt plan.**
   - Review 3 vòng (§8).
   - User duyệt.
   - Commit plan.
1. **Test đỏ** (§4) trong `tests/test_cascade_post.py`.
   - Đầu ra: pytest báo đúng các test mới hỏng vì thiếu hàm hoặc tham số.
2. **Code:**
   - các hàm và tham số trên, lệnh `grid` có bốn tự kiểm;
   - pytest xanh; commit code.
   - **Phụ thuộc:** bước 1.
3. **Chạy** `python -X utf8 -m qcd.cascade_post grid`.
   - Đầu ra: `results/cascade-grid/<ts>_seed0`, có `code_dirty: false`.
   - Không commit hay sửa `qcd/` khi đang chạy (CLAUDE.md §12).
   - Commit run.
4. **Báo cáo checkpoint:**
   - `make_tables.py` có lệnh `check`; bảng lưới và kết quả R1–R3;
   - commit.
   - **Dừng, trình user.**
5. **Sau khi user quyết:**
   - viết lại tóm tắt, §1, §7.1, §10; hình lưới ở §7.1 (skill `dataviz`); bảng đầy đủ ở tài liệu bổ sung;
   - cập nhật `tables.py` và `pin_numbers.py`; dựng PDF;
   - review 3 vòng và review độc lập; commit;
   - quyết định #44.

Bước rẻ (1–4) đặt trước bước đắt (5). Bước 4 có thể phủ quyết cách viết ở bước 5.

## 6. Chi phí và điểm dừng

**Chi phí:**

- **CPU:**
  - bootstrap hiệu chỉnh lại: 6 detector × 2 α × 5 seed × 2 cách hiệu chỉnh × (1 lượt cho "mọi báo động" và credit-only, vì chung ngưỡng, + 5 lượt đối xứng) = 720 lần gọi `boot_seed`;
  - oracle theo ô: 6 × 5 seed;
  - ước khoảng 15–30 phút trên laptop.
- **Công:** code và test khoảng 2–3 giờ; báo cáo khoảng 1 giờ; viết lại bản thảo khoảng 2–3 giờ.
- **API:** 0 USD.

**Điểm dừng:**

- Tự kiểm 1–3 lệch → dừng, dùng skill `superpowers:systematic-debugging`, không ghi run.
- Run quá 2 giờ → dừng, xem lại cách vector hóa trước khi chạy tiếp.
- Một cặp {L, L2, $C_{0.5}$} − M1k đạt R1 ở mức α nào đó → kết luận chính của bài sai. Dừng ở checkpoint, trình user chọn hướng; không tự viết lại.
- Bước 5 làm bài vượt 15 trang mà không cắt được bằng cách chuyển chi tiết sang tài liệu bổ sung → dừng, hỏi user bỏ gì.

## 7. Pre-mortem

Nếu plan thất bại, khả năng cao nhất là lưới thành một "khu vườn rẽ nhánh" mới: quá nhiều ô, đọc ô nào cũng được, và bản viết lại dài và nhiều điều kiện hơn bản hiện tại. Plan phòng việc này bằng ba cách:

1. Quy tắc R1–R3 và hệ quả lên câu chữ chốt trước khi chạy (§4).
2. Chỉ 6 điều kiện chính đi vào quy tắc; các mốc khác chỉ in ở tài liệu bổ sung.
3. Hình lưới thay cho chữ ở §7.1, nên tóm tắt chỉ cần nêu kết quả của R1–R3.

**Nguyên nhân thứ hai:** lỗi khi tổng quát hóa `boot_seed` cho khoảng sai mà trông hợp lý. Tự kiểm 2 (trùng `cascade-post`) và test trên `_fake_X` chặn lỗi này trước khi ghi run.

**Nguyên nhân thứ ba:** độ lệch của bootstrap ở α = 0,05 khiến không cặp nào đạt R2, dù thâm hụt có thật. Báo cáo và §9 của bài sẽ nêu rõ: ở α = 0,05 khoảng hiệu chỉnh lại thiên về phía LLM, nên "không đạt R2" không có nghĩa là không có thâm hụt.

## 8. Review 3 vòng của plan

**Vòng 1 — đúng/sai, có bằng chứng:**

- **Số dùng để ước lượng** đều kiểm trong ngày 2026-11-04:
  - thời gian `cascade-post` lấy từ `params.json`;
  - phân bố T và giá trị nhỏ nhất của sáu thống kê chạy trên `cascade_post.load()`;
  - quy ước bỏ bước s < 0 đọc ở `flat_alarm` (dòng 76–81) và `cascade.alarm`.
- **Tự kiểm có đích cụ thể:**
  - hàng `recal` và `oracle_exact` của `cascade-post`;
  - hàng `cellcal` và `late_cut` của `cascade-rev` và `cascade-revx`.

  Đích đều là run có `code_dirty: false`.
- **Không có trích dẫn mới.**

**Vòng 2 — thẩm định thiết kế:**

1. **Có cách đơn giản hơn không?**
   - Chỉ tính khoảng hiệu chỉnh lại cho đúng hai con số của tóm tắt (−0,047 và 0,072) sẽ rẻ hơn. Nhưng làm vậy là chọn ô sau khi thấy số, đúng điều reviewer chê.
   - Lưới đủ 7 cặp × 6 điều kiện chính vẫn nhỏ, và rẻ vì dùng lại code.
2. **Đủ 6 phần theo §5?** Có (§1–§7).
   - DoD đo được: run, tự kiểm, test, báo cáo có script kiểm số.
   - Ẩn số ảnh hưởng thiết kế (tính nhân quả, giá trị che, run ngắn, thời gian) đã giải trước.
3. **Lỗ hổng phương pháp:**
   - Không rò rỉ: cùng fold, cùng run hiệu chỉnh.
   - Không đổi metric: phát hiện và PFA như bài.
   - Thước đo mới (đối xứng) và quy tắc R1–R3 được chốt trước, gắn nhãn mô tả.
   - Baseline không bị thiệt: B0 và M1 vào lưới; M1k vẫn là comparator chính theo #39.
4. **Nhất quán quyết định:**
   - #39: M1k là comparator rẻ chính;
   - #41: không phát hành code, không thêm chi phí API;
   - #43: kết luận chính và nhãn pre-specified.

   Plan không đổi metric chính hay họ kiểm định pre-specified.

**Vòng 3 — phản biện:**

1. **Câu khó nhất:** "lưới này vẫn là phân tích hậu nghiệm thêm vào sau khi thấy số; vì sao tin?"
   - Lưới in mọi ô, quy tắc đọc chốt trước (commit plan).
   - Mục đích của lưới là kiểm xem kết luận chính có sống sót không, không phải tìm kết quả dương.
   - Bài đã nói rõ chỉ năm contrast là pre-specified.
2. **Giả định chưa kiểm:**
   - Bootstrap hiệu chỉnh lại có độ phủ đúng: chưa kiểm, và đã biết lệch ở α = 0,05. Nêu ở báo cáo và §9.
   - Tính hoán đổi được trong ô nhỏ: như `cascade-rev`, đã nêu ở §9.
3. **Edge case:**
   - Ô hiệu chỉnh có ngưỡng vô hạn ở α = 0,05 (7/30 khi theo ô): bootstrap trong ô đó cho ngưỡng vô hạn ở mọi lần rút có n < 19. Báo cáo ghi số lần rút như vậy.
   - Run bị che hết (một run S khi c = 5).
4. **Mâu thuẫn với chương khác:** nếu R1–R3 đổi kết luận về $C_{0.5}$ > M1 hoặc về đảo chiều, tóm tắt, §1, §7.1, §8.1 và §10 phải sửa cùng lúc ở bước 5. `pin_numbers.py` có kiểm suy diễn cho các câu này, nên sửa thiếu chỗ nào thì script báo.
5. **Chỗ "nghe xuôi tai nhưng chưa có bằng chứng":** câu "M1k ≈ B0 nên vượt M1k là ngưỡng thấp" hiện chỉ dựa vào ước lượng điểm. Cặp B0 − M1k trong lưới sẽ cho nó khoảng tin cậy.
