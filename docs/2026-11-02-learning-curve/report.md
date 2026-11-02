# Báo cáo X6 — learning curve của M1 (amendment 7)

- **Ngày:** 2026-11-02.
- **Trạng thái:** user duyệt 2026-11-02 (#33).
- **Căn cứ:**
  - định nghĩa L1–L5 trong `preregistration-part-b-amendment-7.md` (cùng thư mục), chốt ở commit `b236b15` lúc 14:49:48 (#32);
  - plan `plans/2026-11-02-learning-curve.md`.
- **Tính chất:** khám phá, đăng ký sau khi mở fold test. Không có kiểm định nào; CI chỉ để mô tả.
- **Nguồn số:** mọi số do Claude chạy trên máy của user, lấy từ `table.csv` của các run dưới đây. Không có số minh họa.

## 1. Run

| Bước | Run | Bắt đầu – kết thúc | Kiểm |
|---|---|---|---|
| Tune | `results/amend7-tune/20261102-162318_seed0` | 15:25:08 – 16:23:18 | 15 khóa (3 tỷ lệ × 5 lượt rút), mỗi khóa đủ 5 outer |
| Final | `results/amend7-final/20261102-162607_seed0` | 16:24:09 – 16:26:07 | LC100 lệch M1 của P3: **0,0** (L3.1); 0 run lỗi; điểm dừng (i) không kích hoạt |
| Eval | `results/amend7-eval/20261102-162639_seed0` | 16:26:35 – 16:26:39 | ngưỡng tái lập: 0 ô lệch; hồi quy LC100 với M1 của E1: 0 giá trị lệch (L4.3) |

- Cả ba run ghi `code_commit` `cfe0125`, `code_dirty: false`.
- **Môi trường:** Windows 10 (10.0.19045), i5-8300H (8 luồng), Python 3.10.0, LightGBM 4.6.0, numpy 1.26.4, pandas 2.3.1, pyarrow 21.0.0 (`env.txt` của run eval).
- **Ngưỡng:**
  - Ô h = +∞ (lý do `few`): 15 ô mỗi phương pháp, đều là SWE-agent ở α = 0,05, giống M1 của P3.
  - Ô h = 0: 1 ô (LC50, seed 3, outer 4, SWE-agent, α = 0,1).

**Cỡ dữ liệu train mỗi lần fit** (min–max qua 5 seed × 5 outer, trường `chosen` của run final):

| Tỷ lệ | Run S | Run F⁺ |
|---|---|---|
| 25% | 129–240 | 84–191 |
| 50% | 298–434 | 260–364 |
| 75% | 478–622 | 397–496 |
| 100% | 654–787 | 579–636 |

## 2. Kết quả

Phạm vi gộp: 1.012 run F⁺ (271 task) cho tỷ lệ phát hiện, 1.214 run S (502 task) cho PFA. Mỗi ô là trung bình 5 seed ± độ lệch chuẩn [CI 95% bootstrap theo task]. Seed s fit trên lượt rút s.

**Bảng 1. Tỷ lệ phát hiện và PFA theo trọng số task, theo lượng dữ liệu train**

| α | Tỷ lệ | Tỷ lệ phát hiện | PFA theo trọng số task |
|---|---|---|---|
| 0,1 | 25% | 0,250 ± 0,007 [0,217; 0,283] | 0,074 ± 0,005 [0,062; 0,087] |
| 0,1 | 50% | 0,268 ± 0,015 [0,233; 0,303] | 0,068 ± 0,005 [0,055; 0,082] |
| 0,1 | 75% | 0,274 ± 0,030 [0,238; 0,310] | 0,071 ± 0,010 [0,057; 0,085] |
| 0,1 | 100% (= M1) | 0,276 ± 0,005 [0,238; 0,312] | 0,072 ± 0,002 [0,055; 0,089] |
| 0,05 | 25% | 0,158 ± 0,016 [0,132; 0,186] | 0,032 ± 0,006 [0,025; 0,040] |
| 0,05 | 50% | 0,177 ± 0,014 [0,147; 0,208] | 0,032 ± 0,005 [0,024; 0,041] |
| 0,05 | 75% | 0,178 ± 0,014 [0,147; 0,209] | 0,029 ± 0,003 [0,021; 0,038] |
| 0,05 | 100% (= M1) | 0,191 ± 0,009 [0,158; 0,225] | 0,035 ± 0,003 [0,025; 0,046] |

Dòng 100% trùng M1 ở E1 (`results/p4-eval/20261022-201757_seed0`, section `metric`). Run eval đã tự kiểm điều này.

**Bảng 2. Mức tăng khi gấp đôi dữ liệu (ghép cặp theo run, L4.2)**

| α | g = 100% − 50% | g₂ = 50% − 25% |
|---|---|---|
| 0,1 | 0,008 [−0,005; 0,021] | 0,018 [0,006; 0,030] |
| 0,05 | 0,014 [0,004; 0,024] | 0,019 [0,007; 0,033] |

CI ở Bảng 2 (L4.2) là bootstrap theo task test, trên p_r đã lấy trung bình qua 5 lượt rút. Vì vậy nó coi 5 tập con đã rút là cố định và **không gồm biến thiên giữa các lượt rút**. Biến thiên này không nhỏ. Hiệu theo từng seed (seed s dùng lượt rút s, cột s0–s4 của `table.csv`):

| α | 100% − 50%, seed 0–4 | 50% − 25%, seed 0–4 |
|---|---|---|
| 0,1 | 0,006; −0,015; 0,035; −0,003; 0,016 | 0,004; 0,044; −0,003; 0,028; 0,019 |
| 0,05 | 0,029; 0,002; 0,026; −0,012; 0,026 | 0,009; 0,028; 0,031; 0,036; −0,008 |

**Mốc tham chiếu.** B0 không train, nên không đổi theo tỷ lệ. Tỷ lệ phát hiện của B0 ở E1:
- α = 0,1: 0,245 [0,214; 0,277];
- α = 0,05: 0,171 [0,144; 0,198].

![Learning curve của M1](hinh-learning-curve.svg)

**Hình 1.** Tỷ lệ phát hiện của M1 theo lượng dữ liệu train. Chấm là trung bình 5 seed, vạch đứng là CI 95% của từng điểm, nét đứt là B0 ở E1. Sinh bằng `hinh_learning_curve.py` (cùng thư mục) từ `table.csv` của run eval.

CI của từng điểm là CI biên. Hai CI chồng nhau không có nghĩa là không có khác biệt; so sánh giữa hai tỷ lệ phải đọc ở Bảng 2.

## 3. Cách đọc (L5)

Câu đọc chính dùng g ở α = 0,1, phạm vi gộp. CI của g chứa 0, nên dùng câu thứ hai của L5:

> Trong khoảng 50–100% dữ liệu train, chưa thấy tỷ lệ phát hiện của M1 tăng theo lượng dữ liệu (g = 0,008 [−0,005; 0,021]). Số liệu không ủng hộ việc thêm dữ liệu cùng loại sẽ tăng tỷ lệ phát hiện, nhưng không loại trừ được một mức tăng nằm trong CI.

Hai giới hạn đi kèm (L5):
- Learning curve chỉ nói về dữ liệu cùng loại: cùng 4 scaffold, cùng 6 model, cùng nhãn τ. Nó không cho biết dữ liệu khác loại (scaffold khác, model khác, nhãn kết cục) có giúp không.
- Hiệu giữa hai tỷ lệ gộp tác động của lượng dữ liệu với tác động của việc tune lại ở mỗi tỷ lệ.

**Báo kèm, không đổi câu đọc** (L5 quy định α = 0,05 và g₂ chỉ báo kèm):
- **Hai mức α:** ước lượng điểm của g dương ở cả hai mức (0,008 và 0,014), cùng chiều, và hai CI gần như trùng nhau. Khác biệt duy nhất: CI ở α = 0,05 ([0,004; 0,024]) không chứa 0, còn CI ở α = 0,1 thì chứa.
  - Vì CI không gồm biến thiên giữa lượt rút (mục 2), cận dưới > 0 ở α = 0,05 là bằng chứng yếu hơn vẻ ngoài.
  - Theo seed, ở α = 0,05, một trong năm lượt rút có hiệu âm (−0,012).
- **g₂:** ước lượng điểm 0,018 (α = 0,1) và 0,019 (α = 0,05). CI theo task có cận dưới > 0, với cùng lưu ý; ở mỗi mức α có một lượt rút có hiệu âm.
- Ở cả hai mức α, ước lượng điểm của g nhỏ hơn của g₂. Ở α = 0,1, ba điểm 50%, 75%, 100% gần nhau (0,268; 0,274; 0,276).
- PFA theo trọng số task ở mọi tỷ lệ nằm trong khoảng 0,068–0,074 (α = 0,1) và 0,029–0,035 (α = 0,05), đều dưới α. Ngưỡng hiệu chỉnh trên fold hiệu chỉnh đầy đủ nên điều này đúng như dự kiến.
- Ở 25% dữ liệu, tỷ lệ phát hiện của M1 (0,250 ở α = 0,1; 0,158 ở α = 0,05) ở gần mức của B0 (0,245; 0,171). Đây là số mô tả, không có kiểm định.

## 4. Hệ quả cho bước tiếp theo

Phần này nêu hệ quả của kết quả trên. Quyết định thuộc về user và GVHD (CLAUDE.md §4).

- **Theo câu đọc chính (α = 0,1):** trong khoảng 50–100% dữ liệu train, số liệu không ủng hộ việc thêm dữ liệu cùng loại sẽ tăng tỷ lệ phát hiện, nhưng không loại trừ được một mức tăng nằm trong CI [−0,005; 0,021].
  - CI này chỉ tính biến thiên theo task test (mục 2).
  - CI chỉ nói về bước từ 50% lên 100%, không nói về mức trên 100%.
- **Theo α = 0,05:** ước lượng điểm của g cũng dương (0,014). CI theo task không chứa 0, với cùng lưu ý về biến thiên giữa lượt rút.
- **Nếu không thêm dữ liệu:** hướng còn lại để tăng tỷ lệ phát hiện là tín hiệu và feature. Đây là suy luận. Nó khớp với X3 (điểm bám theo độ dài run) và RQ1 (bỏ một kênh không làm đổi có ý nghĩa), nhưng X6 không kiểm trực tiếp điều này.
- **Nếu vẫn muốn thêm dữ liệu:** nguồn khả thi là trajectory chỉ có nhãn kết cục (X5). X6 không cho biết loại dữ liệu này có giúp không.

## 5. Giới hạn

1. **Khám phá:** đăng ký sau khi mở fold test và sau khi thấy mọi kết quả khác. Không có kiểm định.
2. **Gộp hai tác động:** g gộp tác động của lượng dữ liệu với tác động của việc tune lại (L5).
3. **Biến thiên giữa lượt rút lớn và không nằm trong CI của g, g₂:**
   - Độ lệch chuẩn qua 5 seed của LC75 ở α = 0,1 là 0,030, gấp khoảng 5,5 lần của LC100 (0,005). Biến thiên này đến từ cả tập con lẫn cấu hình được chọn.
   - CI của g và g₂ theo L4.2 chỉ là bootstrap theo task test, với 5 lượt rút cố định (mục 2). Biến thiên giữa lượt rút không vào CI. CI vì vậy hẹp hơn mức bất định thật, nhất là khi đọc "cận dưới > 0".
   - Plan đã giả định 5 lượt rút sẽ đưa biến thiên do lấy mẫu vào CI (plan, A3 và U7). Thực tế cách tính L4.2 không làm vậy.
   - Đổi cách tính CI là đổi định nghĩa, cần amendment 8 và do user quyết. Câu đọc chính không đổi, vì CI của nó đã chứa 0; CI rộng hơn thì vẫn chứa 0.
   - Năm lượt rút có thể chưa đủ để ước lượng ổn định.
4. **Chỉ phạm vi gộp:**
   - SWE-agent chỉ có 15 run F⁺ trên cả 5 fold, nên ở mọi tỷ lệ, train chỉ có vài run F⁺ SWE-agent, và càng ít ở 25%. X6 không tách được ảnh hưởng theo scaffold.
   - Có một ô h = 0 (mục 1).
5. **Không ngoại suy:** X6 không nói gì về mức trên 100% dữ liệu, hay về dữ liệu khác loại.

## 6. Review 3 vòng (CLAUDE.md §6)

**Vòng 1 — đúng/sai, có bằng chứng:**
1. **Số liệu:**
   - Mọi số ở Bảng 1–2 đối chiếu với `results/amend7-eval/20261102-162639_seed0/table.csv` (cột mean, sd, lo, hi), làm tròn 3 chữ số.
   - Số của B0 lấy từ `results/p4-eval/20261022-201757_seed0/table.csv` (section `metric`, scope `all`).
   - Cỡ train lấy từ `chosen` của run final.
   - Thời gian lấy từ `params.json` của từng run.
2. **Trích dẫn:** không có trích dẫn ngoài.
3. **Logic:**
   - Câu đọc chọn đúng nhánh: −0,005 < 0 < 0,021.
   - Mục 3 ghi rõ phần báo kèm không đổi câu đọc. Kết quả ở α = 0,05, với CI theo task không chứa 0, được nêu thẳng.
4. **Nguồn số:** toàn bộ là số tự chạy, không có số minh họa.

**Vòng 2 — thiết kế:**
1. **Đúng amendment:**
   - Thủ tục chạy đúng L1–L4.
   - Không đổi metric hay câu đọc sau khi thấy số.
   - Câu đọc L5 được dùng nguyên văn, chỉ thay ⟨g⟩ và ⟨CI⟩.
2. **Tái lập:**
   - LC100 trùng M1 của P3 đến 0,0.
   - Hồi quy với E1 khớp đủ 4 hàng × 8 cột.
   - Nên điểm 100% so được trực tiếp với RQ2.
3. **Rò rỉ:** test spy (`tests/test_amend7.py`) kiểm rằng fold hiệu chỉnh và fold test không vào train, và luôn được chấm điểm đầy đủ ở mọi tỷ lệ.
4. **Nhất quán:** khớp #32. X6 theo khuôn X1–X5 (#24). Không đổi số nào đã có.

**Vòng 3 — phản biện:**
1. **Câu hỏi khó nhất:** "Ở α = 0,05, CI của g không chứa 0, còn ở α = 0,1 thì chứa. Vậy thêm dữ liệu có giúp hay không?"
   - Ước lượng điểm của g dương và nhỏ ở cả hai mức α (0,008 và 0,014), cùng chiều.
   - Câu đọc chính theo α = 0,1 đã đăng ký trước, nên câu đọc giữ nguyên. Báo cáo nêu thẳng kết quả ở α = 0,05 và không chọn mức α có lợi.
   - CI của g không gồm biến thiên giữa lượt rút (giới hạn 3), nên cận dưới > 0 ở α = 0,05 không đủ để nói "còn tăng".
   - Trong khoảng 50–100%, CI theo task của cả hai mức α đều có cận trên ≤ 0,024. X6 không nói gì về mức trên 100%.
2. **Giả định chưa kiểm:**
   - 5 lượt rút có đủ không, và CI có hẹp giả không (giới hạn 3).
   - Đường cong có giữ dạng này khi trên 100% không (giới hạn 5).
3. **Mâu thuẫn với chương khác:**
   - Không có. Điểm 100% trùng số của RQ2.
   - Nếu đưa vào bản thảo, mục 7.8 và mục 9.2 cần thêm đoạn, theo plan sửa chương riêng (U8 của plan).
4. **Chỗ "nghe xuôi tai nhưng chưa có bằng chứng":** câu "hướng còn lại là tín hiệu và feature" ở mục 4 là suy luận và đã được ghi như vậy.

**Review độc lập (subagent context sạch, model mạnh nhất, toàn bộ commit `fcbd005..0515839`):**
- **Code:** không có lỗi Critical. `qcd/amend7.py` đúng theo L1–L4. Reviewer đối chiếu lại mọi số của báo cáo với CSV và không thấy lệch.
- **Báo cáo:** ba lỗi Important, đã sửa ở bản này:
  1. Phần báo kèm đọc "cận dưới > 0" thành "còn tăng", trong khi CI không gồm biến thiên giữa lượt rút. Đã thêm bảng hiệu theo seed ở mục 2, viết lại mục 3, giới hạn 3 và vòng 3.
  2. Câu "hai mức α khác chiều" sai: hai ước lượng điểm cùng dương. Đã sửa.
  3. Mục 4 ý 1 bỏ mất phần rào của L5 và gợi ý một mức trần cho phần trên 100%. Đã viết lại theo câu L5.
- **Lỗi Minor đã sửa vì là sai sự thật trong văn bản:**
  - "gấp khoảng 6 lần" sửa thành 5,5;
  - câu về SWE-agent ở giới hạn 4.
- **Lỗi Minor để lại** (ghi trong ledger của plan):
  - test chỉ kiểm `train ⊆ keep`;
  - test tổng hợp nhiều khả năng không đi qua nhánh không có F⁺;
  - tên trường `n_runs` của run tune dễ hiểu nhầm;
  - params của eval thiếu `input_commits`.
