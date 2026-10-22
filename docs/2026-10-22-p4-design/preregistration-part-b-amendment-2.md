# Pre-registration — Phần B, bổ sung 2 (amendment 2)

- **Trạng thái:** ĐÃ CHỐT ngày 2026-10-22. User duyệt cùng thiết kế P4 (`design.md`, cùng thư mục; quyết định #18).
- **Bổ sung cho:**
  - Phần B, bản chốt `docs/2026-10-21-p2-design/preregistration-part-b.md` (commit `36dbd4c`);
  - amendment 1 `docs/2026-10-21-p3-design/preregistration-part-b-amendment-1.md`.
  - Hai file này giữ nguyên.
- **Thời điểm:** sau P3, trước mọi bước của P4.
- **Đã thấy** (tất cả đều có trước amendment này):
  - **Mục tiêu tune trên inner CV:** tỷ lệ phát hiện trên run F⁺ của các fold validation (`results/p3-tune/…`).
  - **Ngưỡng trên fold hiệu chỉnh và kết quả điểm dừng (i):** PFA theo trọng số task của run S trên nửa đo, cho từng fold hiệu chỉnh (`results/p3-final/20261022-003359_seed0`; quyết định #17).
  - **Số task có run S theo fold × scaffold:** `results/p2-design-stats/20261021-094740_seed0`. Số này dùng để chốt E6.4.
  - Fold xoay vòng (#13): mỗi fold vừa là fold test của một outer, vừa là fold hiệu chỉnh hoặc fold validation của outer khác. Vì vậy hai điều trên đã chạm tới run S và run F⁺ của mọi fold, nhưng chỉ trong vai trò hiệu chỉnh hoặc validation.
- **Chưa thấy:** bất kỳ metric nào tính trên run trong vai trò fold test, tức trên dự đoán của run thuộc fold k bởi mô hình và ngưỡng của outer k.
- **Nguồn:** thiết kế P4, mục P4-D1 đến P4-D19, và review vòng 3 của thiết kế đó (`design.md` §10).
  - User chọn trực tiếp: E1, E2.1, E6.4 và E10.
  - Các điểm còn lại user duyệt cùng thiết kế.
- **Không đổi:**
  - phương pháp so sánh;
  - dữ liệu train, thống kê, cách hiệu chỉnh;
  - ngân sách và mục tiêu tune;
  - metric và endpoint chính, họ kiểm định;
  - danh sách phân tích độ nhạy.
- **Thêm:** một phân tích mô tả (E10) và một trần mô tả cho F1 (E3.5). Cả hai được đăng ký trước khi thấy kết quả trên fold test.

## E1 — Gộp seed, CI và trường hợp không xác định (Phần B §5)

**Bản chốt ghi:** mọi metric tính cho từng seed, báo trung bình ± độ lệch chuẩn qua 5 seed. PFA kèm CI Clopper–Pearson và CI bootstrap theo cụm task. Bản chốt không nói các CI này ứng với seed nào.

**Làm rõ** (user chọn):
1. **CI 95% của các metric ở §5 bản chốt** là CI của **trung bình 5 seed**, tính bằng bootstrap percentile theo cụm task, 10.000 lần. Mỗi lần rút lại task, metric được tính ở từng seed rồi lấy trung bình.
   - Ngoại lệ: RQ3 cách (b) báo trung bình ± độ lệch chuẩn qua các lần rút, theo §7 bản chốt (E6.3).
2. **Danh sách task được rút** là các task trong phạm vi có ≥ 1 run thuộc quần thể ở mẫu số của metric: S, F⁺, F⁰, mọi quần thể với F1, hoặc run thất bại ghép được có t_err (hay có t_commit) với độ nhạy 7. Danh sách không phụ thuộc phương pháp hay seed.
3. **Không xác định.** Metric tính trên run phát hiện không xác định ở một seed khi seed đó không có run phát hiện nào. EDD ghép cặp không xác định khi không có run chung.
   - Ước lượng điểm chỉ báo khi metric xác định ở cả 5 seed. Ngược lại, ghi "không xác định" kèm số seed xác định và giá trị từng seed.
   - Một lần rút bootstrap bị bỏ khi có ≥ 1 seed không xác định. Bỏ hơn 5% số lần rút thì không báo CI.
4. **Clopper–Pearson** của PFA theo run tính theo từng seed, ghi ở bảng chi tiết; x = 0 cho cận dưới 0, x = n cho cận trên 1. CI này chỉ có ý nghĩa danh nghĩa, như bản chốt đã ghi.
5. Độ lệch chuẩn qua seed dùng `ddof` = 1.

## E2 — Biến thể của M1 (Phần B §4, §7, §8)

1. **Tune lại** (user chọn): hai ablation mô tả (bỏ riêng A-edit, bỏ riêng A-test) và biến thể thêm chỉ số bước k (độ nhạy 8) được tune lại với cùng ngân sách và thủ tục như A1–A3.
2. **A1** được train trên mọi scaffold như M1, chỉ bỏ cột của A-edit và A-test. So sánh và kiểm định chỉ trên run của OpenHands, SWE-agent và Terminus2 (các scaffold đạt G3; gọi là phạm vi G3).
3. **A4** dùng margin của M1 đã fit ở P3 và π của đúng lần fit đó. A4 được hiệu chỉnh theo cùng thủ tục như mọi phương pháp. A4 không có τ̂, nên không tính định vị và F1.
4. **Điểm dừng (i) của các biến thể** được tính như P3. Ô kích hoạt ở seed 0 thì phản ứng như E1.7 của amendment 1: debug tìm lỗi code; không thấy lỗi thì báo user, giữ nguyên thủ tục, chạy tiếp. Phần B §9 chỉ đặt điểm dừng này cho P3; với biến thể, nó là phép kiểm lỗi cài đặt.

## E3 — Metric chưa ghi đủ (Phần B §5)

1. **"Tỷ lệ phát hiện rơi vào bước cuối của run (a = T)":** mẫu số là số run phát hiện; kèm số đếm.
2. **"Số step còn lại khi báo động (T − a)":** tính trên run phát hiện; báo trung vị, trung bình và IQR.
3. **EDD ghép cặp:** M1 so với từng phương pháp B0–B4, ở phạm vi gộp và 4 scaffold, cả hai mức α. Ở mỗi seed, lấy trung vị của hiệu EDD trên các run cả hai cùng phát hiện; báo trung bình ± độ lệch chuẩn qua seed.
4. **Định vị:** chỉ tính cho M1, M2, B2, B3, đúng danh sách của bản chốt.
   - Với B3, τ̂ tính trên CUSUM của kênh đạt max tại bước báo động; hòa → kênh có chỉ số nhỏ nhất.
5. **F1 theo README:**
   - tính cho cùng 4 phương pháp như định vị, vì F1 dùng τ̂ (bản chốt chỉ liệt kê phương pháp cho định vị); cả hai mức α; trung bình 5 seed;
   - P = {τ̂} cho mọi báo động, kể cả báo sớm; P = ∅ khi không có báo động hoặc khi run lỗi;
   - ngoài trần đã đăng ký (tỷ lệ run có G khác rỗng), báo thêm trần chặt khi P có một phần tử: trung bình của 2/(|G| + 1), với run có G rỗng tính là 0.
6. **B1′** không có ngưỡng và U, nên giống nhau ở mọi seed và mọi α.
7. **Phạm vi báo cáo:**
   - thêm phạm vi G3 cho M1 và các phương pháp của RQ1;
   - tập con `verified`, SWE/TB và từng scaffold chỉ mô tả;
   - kiểm định làm trên phạm vi gộp, riêng A1 làm trên G3 (bản chốt §7).

## E4 — Kiểm định (Phần B §6, §7)

1. **Bốn họ, Holm riêng từng họ:**
   - RQ2: α = 0,1 (họ chính) và α = 0,05, mỗi họ gồm M1 so với B0, B1, B2, B3, B4;
   - RQ1: α = 0,1 và α = 0,05, mỗi họ gồm M1 so với A1, A2, A3, A4.
2. Phép so của A1 chỉ dùng run F⁺ của phạm vi G3 (E2.2). Các phép so khác dùng mọi run F⁺.
3. **Ma trận dấu:**
   - 100.000 hàng; cột là mọi task có ≥ 1 run F⁺, sắp theo tên;
   - rút bằng `numpy.random.default_rng(0)`, dùng chung cho mọi so sánh;
   - task ngoài tập so sánh có D_t = 0;
   - phép so |thống kê hoán vị| ≥ |thống kê quan sát| làm tròn 9 chữ số.

## E5 — Phân tích độ nhạy (Phần B §8)

1. **Tập phương pháp:** mục 1, 2, 5, 7 và 9 chạy cho M1, M2, B0–B4. Mục 6 chỉ cho M1 và M2, như bản chốt.
2. **Phạm vi và α:**
   - mục 1, 2, 5, 6 và 9 báo ở phạm vi gộp và 4 scaffold, cả hai mức α;
   - mục 7 báo ở phạm vi gộp và các scaffold có trong phần ghép.
   - Mục 1 và 2 báo PFA theo run, PFA theo trọng số task và tỷ lệ phát hiện.
3. **Mục 5a:** "run F⁺ có T ≤ ngưỡng của B0" hiểu là các run F⁺ mà B0 không báo động ở cùng seed, α, outer fold và scaffold, tức (T, U) ≤ (h, u_h) theo thứ tự từ điển.
4. **Mục 5b:** ngưỡng tam phân vị tính một lần trên mọi run F⁺ được giữ. Ba nhóm: T ≤ q1, q1 < T ≤ q2, T > q2.
5. **Mục 6:** ℓ_k dùng c của cấu hình đã chọn ở outer fold đó và π của đúng lần fit (outer, seed).
6. **Mục 7:**
   - ghép theo đúng quy tắc của P0: phần TB; khớp duy nhất theo (`task_name`, `agent`, `model`) với `step_count` = m, tìm trên mọi dòng của bảng run; sau đó chỉ giữ run `include`;
   - τ′ = t_err, xét trên run thất bại có 1 ≤ t_err ≤ T;
   - "báo trước t_lock" là a < t_commit.
7. **Mục 9:**
   - phân bố a/T báo theo 10 khoảng đều, riêng cho run S và run F⁺ có báo động;
   - metric của F⁺ báo riêng cho nhóm τ = 1 và nhóm τ > 1.
8. **Giả định A20 của plan:**
   - "Báo trước τ chiếm phần lớn" hiểu là: với M1 ở α = 0,1, trung bình 5 seed của báo sớm / (báo sớm + phát hiện) trên run F⁺ lớn hơn 0,5.
   - Khi xảy ra: báo user, và báo cáo đặt A3 (bỏ kênh bám yêu cầu) cạnh M1. Đây không phải điểm dừng.
   - Bài này không sửa M1 vì cờ A20 (xem E9.3).

## E6 — RQ3 (Phần B §7)

1. **Tune:** inner CV 2 fold trên fold (k+3) và (k+4): train trên fold này, validate trên fold kia, theo cả hai chiều; chỉ dùng run của 3 scaffold nguồn. Mục tiêu và cách chọn cấu hình như bản chốt §4.
2. **Cách (a):** mỗi task 1 run, rút trên run S của mọi scaffold nguồn trong hai fold hiệu chỉnh. Một task có run ở nhiều scaffold nguồn vẫn chỉ góp 1 run.
3. **Cách (b):**
   - với mỗi seed và mỗi lần rút j ∈ {0, …, 19}: rút n task của scaffold đích, mỗi task 1 run;
   - báo trung bình ± độ lệch chuẩn qua 100 cặp (seed, lần rút).
4. **n khả thi** (user chọn): chỉ dùng n ≤ số task đích có run S trong hai fold hiệu chỉnh ở **cả 5** fold test, để metric của mỗi n luôn gộp đủ 5 fold. n bị bỏ được báo kèm lý do.
   - Theo `results/p2-design-stats/20261021-094740_seed0`: OpenHands dùng n ∈ {20, 50, 100}; mini-SWE-agent dùng {20, 50}; Terminus2 và SWE-agent chỉ dùng 20.
5. **Metric của (a) và (b):** PFA theo trọng số task và tỷ lệ phát hiện, như bản chốt §7. Tính trên run của scaffold đích ở fold test, gộp 5 fold. Ở cách (a), CI tính theo E1.

## E7 — Độ trễ (Phần B §5)

- Chỉ đo cho M1, phương pháp được đóng gói vào plugin. Bản chốt không nêu phương pháp.
- Mỗi run được phát lại một lần với M1 seed 0 của outer fold chứa run đó.
- Thời gian một step gồm:
  - tính feature, kể cả ruff. Với mini-SWE-agent, feature suy từ nội dung sửa được để trống sau khi tính, như bảng feature;
  - chấm điểm bằng `qcd/gbdt.py` (đường suy luận của plugin);
  - cập nhật CUSUM.
- Báo p50, p95 và p99, gộp và theo scaffold.

## E8 — Cách đọc PFA trên fold test (Phần B §5; quyết định #17)

1. Đảm bảo PFA là đảm bảo biên theo **từng scaffold**. PFA chỉ được đối chiếu với α ở ô (phương pháp, scaffold, α). Ở phạm vi gộp, SWE/TB và `verified`, PFA chỉ mô tả.
2. Mỗi ô báo kèm kỳ vọng tham chiếu e: trung bình qua 5 outer fold của 1 − r/(n+1) (bằng 0 khi h = +∞), trọng số là số task test có run S của scaffold ở fold đó.
3. Ô được gắn cờ "vượt α ngoài nhiễu lấy mẫu test" chỉ khi cận dưới CI (E1) của PFA theo trọng số task lớn hơn α.
   - CI có điều kiện theo 5 tập hiệu chỉnh cố định, nên cờ này không phải kiểm định đảm bảo biên, cũng không phải kiểm định exchangeability (A6 của plan).

## E9 — Sau khi mở fold test (Phần B §10)

1. **"Lỗi code"** chỉ gồm chỗ code lệch câu chữ đã đăng ký: bản chốt, amendment 1, amendment 2 hoặc thiết kế P4, trích đúng mục.
   - Sửa lỗi code thì chạy lại run đánh giá thành run mới.
   - Bài ghi cả hai run và chỗ sửa.
2. Mọi thay đổi khác sau khi run đánh giá đã chạy (định nghĩa, phạm vi, phân tích mới) phải viết thành amendment 3, ghi rõ "đã thấy kết quả trên fold test", và báo cáo cạnh kết quả theo bản đăng ký.
3. Bài này không sửa M1 sau khi thấy kết quả trên fold test. Nếu sau này có biến thể mới, nó được gắn nhãn hậu nghiệm và báo cạnh M1 đã chốt (bản chốt §10).
4. Danh sách bảng chính của báo cáo được chốt ở thiết kế P4 §4.7, trước run đánh giá.

## E10 — Phân tích mô tả thêm: phát hiện ở PFA khớp nhau (user chọn)

- **Lý do:** endpoint chính so tỷ lệ phát hiện ở cùng α danh nghĩa. Nếu PFA thực trên fold test khác nhau giữa các phương pháp, chênh lệch tỷ lệ phát hiện lẫn với chênh lệch PFA.
- **Phương pháp:** M1, M2, B0–B4.
- **Ngưỡng oracle.** Với mỗi (phương pháp, seed, outer k, scaffold) và mức đích β ∈ {0,05; 0,1}:
  - chọn ngưỡng nhỏ nhất, trong các cặp (M_i, U_i) của run S của scaffold ở fold test k cộng (+∞, 1), sao cho PFA theo trọng số task trên chính các run S đó ≤ β;
  - run S lỗi tính là có báo động.
- **Báo cáo:**
  - tỷ lệ phát hiện trên run F⁺ của scaffold đó ở fold k, gộp 5 fold, theo scaffold và gộp;
  - kèm PFA thực đạt;
  - trung bình ± độ lệch chuẩn qua 5 seed.
- **Giới hạn:** chỉ mô tả; không CI, không kiểm định. Ngưỡng dùng run S của chính fold test, nên không có đảm bảo nào và không triển khai được.

## Ảnh hưởng

- Không đổi số liệu nào đã có ở P0–P3.
- Thiết kế P4 cài đặt các điểm trên:
  - E1 ở P4-D10;
  - E2 ở P4-D1 đến P4-D3;
  - E3 ở P4-D4 và P4-D9;
  - E4 ở P4-D11;
  - E5 ở P4-D12 đến P4-D14;
  - E6 ở P4-D5 đến P4-D7;
  - E7 ở P4-D16;
  - E8 ở P4-D18;
  - E9 ở §4.1 và §4.7;
  - E10 ở P4-D19.
