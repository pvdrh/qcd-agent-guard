# Pre-registration — Phần B, bổ sung 7 (amendment 7): learning curve của M1 (X6)

- **Trạng thái:** NHÁP 2026-11-02, chờ user duyệt cùng plan `plans/2026-11-02-learning-curve.md`. Chốt bằng một commit riêng trước khi chạy bất kỳ lệnh nào của `qcd/amend7.py` trên dữ liệu thật.
- **Bổ sung cho:** Phần B bản chốt `docs/2026-10-21-p2-design/preregistration-part-b.md` (commit `36dbd4c`) và amendment 1–6. Các file đó giữ nguyên.
- **Thời điểm:** viết sau mọi kết quả đã có:
  - E1 và E2 trên fold test (`results/p4-eval/20261022-201757_seed0`);
  - X1–X5 (`results/p4-amend3-eval/20261026-113849_seed0`);
  - RQ4 (`results/p5-rq4/20261027-141314_seed0`, #30).
- **Đã thấy:**
  - Mọi kết quả trên. Gần nhất với amendment này:
    - M1 so với B0 ở RQ2, α = 0,1: hiệu 0,030, p Holm = 0,08998;
    - M1k phát hiện 0,329 so với 0,276 của M1 (số mô tả);
    - trên TB2, ở α = 0,1, M1-DS (train trên 242 run) báo động trên run thất bại 0,211, M1-6 (1.585 run) đạt 0,273.
  - Đếm từ `runs.parquet` ngày 2026-11-02, chỉ đọc nhãn, không đọc dự đoán nào. Đếm run S ∪ F⁺ có `include`:

    | Fold | Task | S | F⁺ |
    |---|---|---|---|
    | 0 | 144 | 286 | 201 |
    | 1 | 127 | 274 | 228 |
    | 2 | 115 | 227 | 205 |
    | 3 | 102 | 228 | 171 |
    | 4 | 124 | 199 | 207 |

    Mỗi `task_name` thuộc đúng một fold.
- **Động cơ:** sau khi thấy kết quả, user hỏi liệu ít dữ liệu train có phải lý do M1 không phân biệt được với B0. X6 hỏi đúng một câu: trên dữ liệu này, tỷ lệ phát hiện của M1 có còn tăng khi lượng dữ liệu train tăng không.
- **Chưa thấy:** mọi dự đoán và metric của M1 khi train trên tập con.
- **Tính chất:**
  - **Khám phá, đăng ký sau khi mở fold test** (Phần B §10; amendment 2 E9.2), như X1–X5.
  - Không có kiểm định nào; CI chỉ để mô tả.
  - Kết quả được báo cáo dù theo chiều nào.
- **Không đổi:** M1 đã chốt, mọi phương pháp, metric, endpoint, họ kiểm định và mọi số đã có.

## L1 — Tập con dữ liệu train

1. **Đơn vị lấy mẫu:** task (`task_name`). Giữ một task nghĩa là giữ mọi run S và F⁺ của task đó.
2. **Thứ tự:** với lượt rút d ∈ {0, 1, 2, 3, 4} và fold j, các task của fold j được xếp tăng dần theo `sha256("x6:{d}:{task_name}")` dạng hex. Task của fold j là task có ít nhất một run S hoặc F⁺ có `include`.
3. **Tỷ lệ:** f ∈ {0,25; 0,5; 0,75}. Tập con L(f, d) giữ ⌈f · n_j⌉ task đầu của mỗi fold j, với n_j là số task của fold j. f = 1 giữ mọi task.
4. **Lồng nhau:** cùng thứ tự cho mọi f, nên L(0,25; d) ⊂ L(0,5; d) ⊂ L(0,75; d).
5. **Phạm vi:** L(f, d) chỉ áp vào dữ liệu tune và fit, tức các fold train của mỗi outer k. Fold hiệu chỉnh (run S) và fold test luôn đầy đủ, như P3.
6. **Ghép lượt rút với seed:** model seed s được fit trên L(f, s). Vì vậy trung bình 5 seed gộp cả biến thiên do lấy mẫu dữ liệu lẫn biến thiên do seed.

## L2 — Tune

Với mỗi (f, d), M1 được tune đúng như P3 trên L(f, d):
- 15 split inner (`p3.splits`), lưới `p3.configs("M1")`;
- mục tiêu tune của Phần B §4, cách chọn D1 (làm tròn 9 chữ số, hòa thì chọn id nhỏ hơn);
- model seed 0 khi tune, như P3.

Kết quả là một cấu hình cho mỗi (f, d, outer k). Ở f = 1, cấu hình là cấu hình P3 đã chọn (`results/p3-final/20261022-003359_seed0`, `selected.M1`).

## L3 — Train cuối và ngưỡng

1. **LC100:** M1 với cấu hình P3, fit trên toàn bộ fold train, seed s. Đây chính là M1 của P3.
   - **Tự kiểm:** dự đoán của LC100 phải trùng dự đoán M1 trong `results/p3-final/20261022-003359_seed0/…/predictions.parquet` trên mọi run của fold hiệu chỉnh và fold test, 5 seed × 5 outer. Sai lệch tuyệt đối lớn nhất phải ≤ 1e-9.
   - Không trùng nghĩa là có lỗi code: dừng, debug, không chạy tiếp.
2. **LC25, LC50, LC75:** với mỗi outer k và seed s, M1 dùng cấu hình đã chọn cho (f, s, k), fit trên run S ∪ F⁺ thuộc fold train của L(f, s), seed s.
3. **Chấm điểm** fold hiệu chỉnh (run S) và fold test (S, F⁺, F⁰) đầy đủ.
4. **Ngưỡng, điểm dừng (i), run lỗi:** như P3 (Phần B §3; amendment 1). Điểm dừng (i) kích hoạt thì xử lý như amendment 2 E2.4: debug lỗi code. Không có lỗi code thì ghi lại và chạy tiếp.

## L4 — Metric

Mọi metric tính trên phạm vi gộp (`all`), ở α ∈ {0,05; 0,1}. Mỗi metric tính theo từng seed, rồi lấy trung bình 5 seed, kèm CI 95% bootstrap theo cụm task như E1.

1. **Theo tỷ lệ f ∈ {0,25; 0,5; 0,75; 1}:**
   - tỷ lệ phát hiện trên F⁺ (`detect`, như RQ2);
   - PFA theo trọng số task trên S (`pfa_task`).
2. **Mức tăng khi gấp đôi dữ liệu:**
   - g = detect(LC100) − detect(LC50);
   - g₂ = detect(LC50) − detect(LC25).
   - Ghép cặp theo run như X5 (amendment 3 F6.6): d_r = p_r(cao) − p_r(thấp), với p_r là tỷ lệ seed có phát hiện trên run F⁺ r. CI tính bằng bootstrap theo task.
3. **Hồi quy:** hàng `detect` và `pfa_task` của LC100 phải trùng hàng `metric` của M1 trong E1 (mean, lo, hi, s0–s4, làm tròn 9 chữ số). Không trùng thì có lỗi code.
4. **Mốc tham chiếu:** B0 không train, nên không đổi theo f. Báo cáo dẫn số của B0 từ E1, không tính lại.

## L5 — Cách đọc (viết trước khi chạy)

Câu đọc chính dùng g ở α = 0,1, phạm vi gộp. Kết quả ở α = 0,05 và g₂ chỉ báo kèm, không đổi câu đọc.

- **Nếu cận dưới CI của g > 0:**
  > Trong khoảng 50–100% dữ liệu train, tỷ lệ phát hiện của M1 còn tăng theo lượng dữ liệu: gấp đôi dữ liệu train làm tỷ lệ phát hiện tăng ⟨g⟩ [⟨CI⟩]. Số liệu phù hợp với khả năng thêm dữ liệu cùng loại sẽ tăng tỷ lệ phát hiện; mức tăng ngoài 100% là ngoại suy và chưa được kiểm.
- **Nếu CI của g chứa 0:**
  > Trong khoảng 50–100% dữ liệu train, chưa thấy tỷ lệ phát hiện của M1 tăng theo lượng dữ liệu (g = ⟨g⟩ [⟨CI⟩]). Số liệu không ủng hộ việc thêm dữ liệu cùng loại sẽ tăng tỷ lệ phát hiện, nhưng không loại trừ được một mức tăng nằm trong CI.
- **Nếu cận trên CI của g < 0:**
  > Trong khoảng 50–100% dữ liệu train, tỷ lệ phát hiện của M1 ở 100% thấp hơn ở 50% (g = ⟨g⟩ [⟨CI⟩]). Khác biệt gộp cả tác động của lượng dữ liệu lẫn của việc tune lại ở mỗi tỷ lệ, nên không quy riêng được cho lượng dữ liệu.

Câu đọc nào cũng kèm hai giới hạn:
- Learning curve chỉ nói về dữ liệu cùng loại: cùng 4 scaffold, cùng 6 model, cùng nhãn τ. Nó không cho biết dữ liệu khác loại (scaffold khác, model khác, nhãn kết cục) có giúp không.
- Hiệu giữa hai tỷ lệ gộp tác động của lượng dữ liệu với tác động của việc tune lại ở mỗi tỷ lệ.
