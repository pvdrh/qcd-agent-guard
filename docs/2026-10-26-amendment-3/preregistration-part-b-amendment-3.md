# Pre-registration — Phần B, bổ sung 3 (amendment 3)

- **Trạng thái:** ĐÃ CHỐT ngày 2026-10-26. User duyệt cùng thiết kế (`design.md` cùng thư mục, quyết định #24), sau khi bản nháp đã sửa theo review vòng 3 (`design.md` §10). X5 chỉ mô tả (user chọn). Từ đây mọi thay đổi trước run đánh giá ghi thành mục "Làm rõ trước E3" ở cuối file, trong commit riêng; sau run đánh giá thì theo mục "Sau run đánh giá".
- **Bổ sung cho:**
  - Phần B, bản chốt `docs/2026-10-21-p2-design/preregistration-part-b.md` (commit `36dbd4c`);
  - amendment 1 `docs/2026-10-21-p3-design/preregistration-part-b-amendment-1.md`;
  - amendment 2 `docs/2026-10-22-p4-design/preregistration-part-b-amendment-2.md`.
  - Ba file này giữ nguyên.
- **Thời điểm:** amendment này viết sau ba mốc:
  - mở fold test ở E1 (`results/p4-eval/20261022-201757_seed0`);
  - báo cáo P4 (#20);
  - user duyệt bản thảo tiếng Việt (plan `plans/2026-10-23-arxiv-v1.md`, Task 16).
- **Đã thấy:**
  - Mọi kết quả của E1 và E2 trên fold test, gồm:
    - độ nhạy 5a, 5b, 6, 9;
    - tỷ lệ báo động trên F⁰;
    - RQ1–RQ3;
    - báo cáo P4 và bản thảo tiếng Việt.
  - Gần nhất với amendment này:
    - tỷ lệ phát hiện theo tầng độ dài trên F⁺ (5b);
    - hiệu ℓ quanh τ (6): 1,024 [0,909; 1,144] với M1;
    - vị trí báo động trên run S theo a/T (9).
  - Mô tả dữ liệu ngày 2026-10-26. Phần này chỉ đọc `runs.parquet`, không đọc dự đoán của phương pháp nào.
    - **Số run theo tầng của 5b:** S 581 / 499 / 134; F⁺ 349 / 333 / 330; F⁰ 147 / 227 / 165.
    - **Trung vị T (F⁺ / F⁰ / S) theo tầng:** 18 / 17 / 17; 35 / 35 / 34; 82 / 72 / 65.
    - **Nhóm (scaffold, task) có cả run S và run F⁺:** 176 nhóm, 493 cặp (F⁺, S).
      - Theo scaffold: OpenHands 81 nhóm / 228 cặp; Terminus2 62 / 190; mini-SWE-agent 33 / 75; SWE-agent 0.
      - Có 194 cặp mà run F⁺ ngắn hơn run S. Số này tương đương thứ hạng của B0 theo T.
    - **Ô (scaffold, fold):** 20 ô, 76.947 cặp.
    - **Các nhóm khác** (không dùng, xem `design.md` §4):
      - (model, task): 176 nhóm, 256 cặp;
      - task: 161 nhóm;
      - (scaffold, model, task): 0 nhóm.
    - **Số liệu cho F4 và F5:**
      - ρ = 0,4576…;
      - tập run của độ nhạy 6: 677 run;
      - run đủ điều kiện: 1.198 run S cho F4 (i), 352 run F⁺ cho F4 (ii);
      - tập cố định của F5: 839 run F⁺.
- **Chưa thấy:**
  - mọi giá trị của X1–X5 trên dự đoán của bất kỳ phương pháp nào;
  - mọi kết quả của M1-out, vì biến thể này chưa được train.
- **Tính chất:**
  - Mọi phân tích ở đây là **khám phá, đăng ký sau khi mở fold test** (Phần B §10; amendment 2 E9.2).
  - Bài báo cáo các phân tích này ở mục riêng, tách khỏi kết quả theo đăng ký, kèm nhãn trên, kể cả khi kết quả bất lợi cho M1.
  - Không có kiểm định nào. Mọi CI chỉ để mô tả.
- **Không đổi:**
  - phương pháp so sánh, M1 đã chốt (amendment 2 E9.3);
  - dữ liệu, thống kê, cách hiệu chỉnh, ngân sách và mục tiêu tune của các phương pháp đã đăng ký;
  - metric, endpoint chính, các họ kiểm định và mọi kết quả đã có.
- **Thêm:** bốn phân tích mô tả X1–X4 và một biến thể hậu nghiệm M1-out (X5), báo cạnh M1 đã chốt (Phần B §10).

## F1 — Quy ước chung

1. **Phương pháp:**
   - M1, M2, B0–B4 dùng dự đoán của `results/p3-final/20261022-003359_seed0`. sha256 của `predictions.parquet` được kiểm như E1 (P4-D15).
   - M1-out dùng dự đoán của run T2 (F6).
   - B1′, A1–A4, A1e, A1t và M1k không tham gia.
2. **Ngưỡng:** tính như E1 (Phần B §3; amendment 1; amendment 2). Ngưỡng tính lại phải khớp ngưỡng đã ghi ở run nguồn, 0 ô lệch.
3. **Seed và CI:**
   - Mọi metric tính theo từng seed, rồi lấy trung bình 5 seed.
   - CI 95% là CI của trung bình đó, tính bằng bootstrap percentile theo cụm task, 10.000 lần (amendment 2 E1.1).
   - Trường hợp không xác định xử lý như amendment 2 E1.3.
4. **Phạm vi:** gộp và 4 scaffold, trừ chỗ ghi khác. Metric phụ thuộc ngưỡng báo ở cả α = 0,05 và α = 0,1.
   - PFA trong X1 chỉ mô tả, không đối chiếu với α (E8).
5. **Run lỗi:** theo D8 của P3 và amendment 1 E2.
   - Run S lỗi tính là có báo động, và có M = +∞.
   - Run F⁺ lỗi tính là bỏ lỡ, và có M = −∞.
   - Run F⁰ lỗi không tính vào tỷ lệ báo động; chỉ báo số lượng.

## F2 — X1: báo động theo tầng độ dài

1. **Tầng:** dùng đúng ngưỡng của độ nhạy 5b ở E1, q1 = 24 và q2 = 49 (amendment 2 E5.4). Ba tầng là T ≤ q1, q1 < T ≤ q2 và T > q2.
2. **Mỗi tầng báo:**
   - (a) PFA theo run trên run S;
   - (b) tỷ lệ run F⁺ có báo động bất kỳ (a > 0), không phân biệt báo sớm hay phát hiện;
   - (c) Δ_tầng = (b) − (a);
   - (d) tỷ lệ phát hiện của 5b, để tham chiếu;
   - (e) số run và số task của từng quần thể.
3. **CI của Δ_tầng:**
   - Mỗi lần bootstrap rút lại từ **một** danh sách task chung, gồm các task có ≥ 1 run S hoặc F⁺ trong tầng.
   - (a) và (b) tính trên cùng lần rút, với mỗi run có trọng số bằng số lần task của nó được rút.
4. **Phương pháp:** M1, M2, B0–B4 và M1-out.
5. **Cách đọc** (khai báo trước):
   - B0 chỉ dùng độ dài. Trong tầng thấp và tầng giữa, trung vị T của S và F⁺ gần nhau. Vì vậy Δ_tầng của B0 ở hai tầng này là mức nền khi chỉ dùng độ dài.
   - Δ_tầng của M1 cao hơn của B0 ở hai tầng này nghĩa là M1 tách run F⁺ khỏi run S trong cùng mức độ dài.
   - Ở tầng cao, trung vị T của F⁺ lớn hơn của S (82 so với 65), nên vẫn lẫn độ dài.
   - Tầng cao chỉ có 134 run S (5 run ở mini-SWE-agent), nên CI ở tầng này rộng.

## F3 — X2: AUROC trong nhóm (scaffold, task)

1. **Điểm của run:** M_r là max của thống kê theo step trên toàn run; với B0, M_r = T.
   - Với cùng phương pháp và seed, mọi run cùng scaffold và cùng fold đều được chấm bằng cùng một mô hình outer, nên M_r so trực tiếp được.
2. **Cặp:** một cặp (i thuộc F⁺, j thuộc S) cùng scaffold và cùng fold đóng góp 1 nếu M_i > M_j, ½ nếu M_i = M_j, và 0 nếu ngược lại.
3. **Ba đại lượng, gộp qua mọi ô (scaffold, fold) theo trọng số cặp:**
   - **A_trong:** cặp cùng task, chính là cặp cùng nhóm (scaffold, task).
   - **A_ngoài:** cặp khác task.
   - **A_gộp:** mọi cặp, kèm w là tỷ lệ cặp cùng task. Ta có A_gộp = w·A_trong + (1 − w)·A_ngoài.
4. **A_ngắn:** A_trong, chỉ tính trên các cặp mà T của run F⁺ nhỏ hơn T của run S (194 cặp). Trên tập này B0 bằng 0 theo cấu tạo.
5. **Phạm vi:** gộp, và từng scaffold có nhóm hợp lệ (OpenHands, Terminus2, mini-SWE-agent). Báo kèm số cặp. Các đại lượng này không phụ thuộc α.
6. **Phương pháp:** M1, M2, B0–B4 và M1-out.
7. **CI:** bootstrap theo cụm task, với task có ≥ 1 run S hoặc F⁺.
   - Một cặp cùng task nhận trọng số w_t, là số lần task t được rút.
   - Một cặp khác task (i, j) nhận trọng số w_t(i)·w_t(j).
8. **Cách đọc** (khai báo trước):
   - A_trong của M1 so với A_ngoài cho biết M1 phân biệt được run trong cùng một task đến đâu, so với phân biệt giữa các task. Đây là câu hỏi "M1 có học độ khó task không".
   - A_ngắn của M1 lớn hơn 0,5, với CI không chứa 0,5, nghĩa là M1 xếp run F⁺ trên run S cùng task ngay cả khi run F⁺ ngắn hơn. Đây là tín hiệu ngoài độ dài.
   - A_trong của M1 lớn hơn của B0 **không** đủ để kết luận M1 dùng thông tin ngoài độ dài.
   - **Giới hạn:**
     - Trong một nhóm, model thay đổi. Đơn vị cố định ở đây là (scaffold, task), không phải (model, task) như Disentangling.
     - Số cặp ít (493), nên CI rộng.
     - SWE-agent không có nhóm nào.

## F4 — X3: đối chứng cho độ nhạy 6

1. **ℓ_k:** như độ nhạy 6 (amendment 2 E5.5). Với M1-out, dùng c của cấu hình đã chọn và π của đúng lần fit.
2. **(ii) τ lùi, phân tích chính:**
   - Tập run: F⁺ có τ ≥ 16 và T ≥ τ + 4 (352 run).
   - H_thật = trung bình ℓ trên [τ, τ + 4] trừ trung bình ℓ trên [τ − 5, τ − 1], tức định nghĩa của độ nhạy 6.
   - H_giả = trung bình ℓ trên [τ − 10, τ − 6] trừ trung bình ℓ trên [τ − 15, τ − 11]. Cả hai cửa sổ của H_giả nằm hoàn toàn trước τ.
   - Báo H_thật, H_giả và hiệu ghép cặp D = H_thật − H_giả trên cùng tập run, kèm CI.
   - Với τ = 16, cửa sổ giả bắt đầu từ step 1, nên H_giả có thể lẫn hiệu ứng đầu run. Độ nhạy 6 cũng cho phép điều này khi τ = 6.
3. **(i) τ giả trên run S, phân tích phụ:**
   - τ̃ = max(6, ⌊ρ·T + ½⌋), với ρ là trung vị **chính xác**, không làm tròn, của τ/T trên tập run của độ nhạy 6 (677 run).
   - Giữ run S có T ≥ τ̃ + 4.
   - Hiệu tính như H_thật, thay τ bằng τ̃.
4. **(iii) Hồ sơ, chỉ mô tả:** trung bình ℓ theo k − τ ∈ {−15, …, +4} trên tập của (ii), kèm CI từng điểm.
5. **Phương pháp:** M1, M2 và M1-out. **Phạm vi:** gộp và 4 scaffold.
6. **Cách đọc** (khai báo trước):
   - (ii) Nếu CI của D nằm trên 0, hiệu tại τ lớn hơn hiệu ở 10 step trước τ. Nếu không, dữ liệu không tách được thay đổi tại τ khỏi xu hướng của ℓ trong run thất bại.
   - (i) Hiệu dương trên run S cho thấy ℓ có xu hướng tăng theo k ngay cả khi run không thất bại.
   - Hiệu gần 0 trên run S không loại được giả thuyết "ℓ tăng dần trong run thất bại", vì run S không đi xuống.

## F5 — X4: dịch τ khi đánh giá

1. **Tập run cố định:** F⁺ có 4 ≤ τ ≤ T − 3 (839 run), để mọi d dùng cùng một tập và không có run nào bị kẹp ở biên.
2. **τ_d = τ + d,** với d ∈ {−3, −2, −1, 0, 1, 2, 3}. Ngưỡng và báo động giữ nguyên. M1 vẫn là mô hình train trên τ gốc.
3. **Metric:**
   - tỷ lệ phát hiện (a ≥ τ_d);
   - tỷ lệ báo sớm;
   - phát hiện-trong-3;
   - trung vị EDD, tức a − τ_d trên các run phát hiện.
4. **Phương pháp:** M1, M2, B0–B4 và M1-out. **Phạm vi:** gộp; cả hai mức α.
5. **Thêm:** ở mỗi d, Δ tỷ lệ phát hiện M1 − B0 theo định nghĩa Δ của Phần B §6, trên tập run này, kèm CI. Chỉ mô tả.
6. **Cách đọc:** X4 cho biết các metric phụ thuộc vị trí của τ thế nào khi τ lệch đều d step. X4 không mô hình hóa nhiễu nhãn ngẫu nhiên, và không train lại trên τ đã dịch.

## F6 — X5: biến thể M1-out

1. **Nhãn:** y_k = 1 ở mọi step của run F⁺ và run F⁰; y_k = 0 ở mọi step của run S. π là tỷ lệ step có y = 1 trên tập train.
2. **Train:**
   - trên run S, F⁺ và F⁰ của các fold train;
   - 49 feature, không gian cấu hình, ngân sách 30 cấu hình và seed như M1 (Phần B §4 và phụ lục).
   - Toàn bộ quá trình tune và train chỉ dùng nhãn kết cục run, tức `solved` hay không. τ và việc phân biệt F⁺ với F⁰ không được dùng.
3. **Tune** (user chọn mục tiêu không dùng τ):
   - các split của inner CV như M1 (P3);
   - trên mỗi fold validation, ngưỡng trong mẫu theo scaffold như Phần B §4: cặp nhỏ thứ ⌈0,9·n⌉ trong các cặp (M_i, U_i) của mọi run S;
   - mục tiêu = tỷ lệ run thất bại (F⁺ ∪ F⁰) của fold đó có báo động, lấy trung bình qua 3 inner fold;
   - run lỗi xử lý theo F1.5;
   - hòa thì chọn cấu hình đứng trước (D1 của P3).
   - Điểm dừng (ii) không áp dụng.
4. **Final:**
   - train lại trên 3 fold train với cấu hình đã chọn, 5 seed;
   - hiệu chỉnh theo scaffold như M1 (split conformal trên run S, mỗi task 1 run);
   - điểm dừng (i) chỉ là phép kiểm lỗi cài đặt, như amendment 2 E2.4.
5. **Metric:**
   - các metric RQ2 của Phần B §5 và amendment 2 E1, E3, ở phạm vi gộp và 4 scaffold, trừ định vị và F1;
   - EDD ghép cặp chỉ so với M1;
   - thêm tỷ lệ báo động trên run thất bại (F⁺ ∪ F⁰) cho M1 và M1-out;
   - M1-out cũng được đưa vào X1–X4.
6. **Không kiểm định.** Hiệu M1 − M1-out được báo kèm CI, chỉ để mô tả.
7. **Cách đọc** (khai báo trước):
   - **So sánh tỷ lệ phát hiện nghiêng về M1 theo cấu tạo:**
     - nhãn của M1-out coi các step trước τ của run F⁺ là dương;
     - mục tiêu tune của M1-out thưởng mọi báo động trên run thất bại;
     - tỷ lệ phát hiện lại phạt báo sớm.
     
     Vì vậy hiệu tỷ lệ phát hiện không quy riêng được cho nhãn τ.
   - **Các phép đọc chính của X5:**
     - tỷ lệ báo sớm và tỷ lệ báo động trên F⁰ của hai biến thể;
     - X3 của M1-out: biến thể không biết τ có cho D > 0 tại τ không;
     - X2 của M1-out so với M1: nhãn τ có làm tăng A_trong và A_ngắn không.

## Sau run đánh giá của amendment này

- **Lỗi code** là chỗ code lệch câu chữ của amendment này, trích đúng mục. Sửa lỗi code thì chạy lại thành run mới; bài ghi cả hai run và chỗ sửa (như amendment 2 E9.1).
- Mọi thay đổi khác về định nghĩa, phạm vi hay phân tích sau run đánh giá phải viết thành amendment 4, ghi rõ "đã thấy X1–X5".

## Ảnh hưởng

- Không đổi số liệu nào đã có ở P0–P4.
- Thiết kế (`design.md`, cùng thư mục) cài đặt F1–F6 bằng `qcd/amend3.py`, với ba run: `p4-amend3-tune`, `p4-amend3-final` và `p4-amend3-eval`.
- Bài báo cáo X1–X5 ở một mục riêng của chương kết quả, kèm nhãn khám phá. Bảng sai lệch so với pre-registration thêm một dòng cho amendment này.
