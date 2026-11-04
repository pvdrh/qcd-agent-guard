# Review độc lập — bản thảo `en-short` sau lưới độ bền (commit `ad0c7c5`)

- **Ngày:** 2026-11-04. Reviewer context sạch, chỉ đọc; không sửa bản thảo, code hay kết quả.
- **Đã đọc:**
  - bài chính `manuscript/en-short/main/00–10`, PDF `manuscript/build/en-short-main.pdf` (15 trang; trang 1, 9, 15 xem trực tiếp);
  - tài liệu bổ sung S2.4–S2.5, S3.7, S3.9, S3.11, S3.16–S3.18, S5;
  - plan `plans/2026-11-04-robustness-grid.md` (§4 quy tắc R1–R3 và "hệ quả lên câu chữ");
  - báo cáo checkpoint `docs/2026-11-04-robustness-grid/report.md`.
- **Đối chiếu trực tiếp:**
  - `results/cascade-grid/20261104-154601_seed0/table.csv` (section `grid`, `oracle_cell`, `fa_end`, `inf_draws`);
  - `results/cascade-post/20261103-162445_seed0/table.csv` (section `oracle_exact`, `recal`).

---

## 1. Kết quả `pin_numbers.py`

`python -I -X utf8 docs/2026-11-03-manuscript-b/pin_numbers.py` → **`kiểm 355 mục; sai hoặc không thấy: 0`**.

Script có giới hạn: nó xác nhận *mỗi câu khớp với điều kiện script đặt ra*, nhưng không kiểm *điều kiện đó có phải chuẩn đúng không*. Ví dụ:
- "all three LLM monitors led M1k at α = 0.1" chỉ được kiểm bằng `lo > 0` của **khoảng ngưỡng cố định**;
- trong khi "no LLM monitor's lead over M1k survived recalibration" được kiểm bằng `rlo ≤ 0` của **khoảng hiệu chỉnh lại**.

Hai câu cùng nằm trong tóm tắt nhưng được kiểm bằng hai chuẩn khác nhau (xem M3).

---

## 2. Quyết định tổng thể (venue SE hàng đầu): **Major revision**

- **Phần số đúng và minh bạch.**
  - pin 355/0; Bảng S20 khớp `table.csv` ở mọi hàng đã đối chiếu.
  - Quy tắc R1–R2 áp đúng: không cặp nào hơn hay kém bền.
  - Câu "$C_{0.5}$ > M1" được sửa đúng theo hệ quả đã chốt.
- **Thông điệp chính và tiêu đề đi xa hơn quy tắc đã chốt.**
  - R1–R3 chỉ nói được "phụ thuộc lựa chọn đánh giá".
  - Tóm tắt, §1, §8.1, §10 và tiêu đề quy sự phụ thuộc đó "chủ yếu" (tiêu đề: "decide") cho cách nhóm hiệu chỉnh. Lưới không đỡ được mức này: dưới hiệu chỉnh theo scaffold, cách đếm báo động cuối run cũng đổi dấu L2 − M1k và $C_{0.5}$ − M1k, với độ lớn cùng cỡ.
- **Chuẩn bằng chứng không đối xứng.**
  - Theo scaffold: phần hơn của LLM bị bác vì khoảng hiệu chỉnh lại chứa 0.
  - Theo họ task: "all three led" chỉ dựa vào khoảng ngưỡng cố định.
  - Chữ "robustly" được dùng cho L2 theo nghĩa khác R1.
- **Khuyến nghị "calibrate within groups" mâu thuẫn với chính §8.1.** §8.1 nói hiệu chỉnh theo họ "answers a different deployment question".
- **Ranh giới reject.** Toàn bộ phần mới là hậu nghiệm/mô tả trên fold test đã mở, một model, một prompt, một benchmark. Ở ICSE/FSE, bài đứng được nhờ sự trung thực về giới hạn, nên bài phải tuyệt đối nhất quán về mức bằng chứng. Hiện chưa đạt điều đó.

---

## 3. Major

### M1. Kết luận chính "depended mainly on how the calibration runs were grouped" vượt quá quy tắc đọc đã chốt và chưa được lượng hóa

**Vị trí:**
- `00-abstract.md`: "Whether the LLM monitors beat M1k depended mainly on how the calibration runs were grouped."
- `01-introduction.md`: "Our main finding is that whether the LLM monitors … beat a cheap detector that knows the step index depended mainly on how the calibration runs were grouped"; đóng góp 1 "depends mainly on the calibration grouping".
- `08-discussion.md` §8.1: "The calibration grouping thus changed the ranking more than the treatment of these alarms did."
- `10-conclusion.md`: câu đầu.

**Vấn đề:**
- Plan §4 chỉ chốt R1/R2/R3; R3 = "phụ thuộc lựa chọn đánh giá", không phân rã yếu tố nào chính.
- Hệ quả đã chốt cho kết luận chính là *giữ* "no robust advantage over M1k". Phần "mainly calibration grouping" là cách đọc thêm ở checkpoint (report.md §3(a)–(b)), không thuộc quy tắc. Bài không nói rõ điều này.
- Về số: "whether … beat" là câu hỏi về **dấu**. Dưới hiệu chỉnh theo scaffold, dấu của L2 − M1k và $C_{0.5}$ − M1k đổi theo **cách đếm**. Độ lớn hai hiệu ứng cùng cỡ, và ở α = 0,05 với $C_{0.5}$ cách đếm còn lớn hơn.

**Bằng chứng** (`cascade-grid/20261104-154601_seed0`, section `grid`, c = 3):

| Cặp, α | Hiệu ứng cách nhóm (theo ô − theo scaffold; all/credit/sym) | Hiệu ứng cách đếm (all − credit/sym; scaffold, ô) |
|---|---|---|
| L − M1k, 0,1 | 0.074 / 0.072 / 0.082 | 0.045, 0.042 / 0.047, 0.033 |
| L2 − M1k, 0,1 | 0.114 / 0.096 / 0.094 | 0.061, 0.046 / 0.079, 0.066 |
| $C_{0.5}$ − M1k, 0,1 | 0.062 / 0.062 / 0.070 | 0.048, 0.047 / 0.047, 0.039 |
| $C_{0.5}$ − M1k, 0,05 | 0.015 / 0.017 / 0.030 | 0.023, 0.020 / 0.022, 0.006 |

Ví dụ dấu đổi theo cách đếm, cùng hiệu chỉnh theo scaffold, α = 0,1:
- L2 − M1k: 0.045 (all) → −0.016 (credit), −0.001 (sym);
- $C_{0.5}$ − M1k: 0.040 → −0.008, −0.007.

Đây là hiệu của ước lượng điểm, không có khoảng. Lưới chỉ có hai mức cách nhóm và ba cách đếm, chọn sau khi thấy số (M6). "Mainly" là so sánh giữa đúng hai trục đó.

**Đề xuất:**
- **Tóm tắt (thay câu thứ 3):** "Whether the LLM monitors beat M1k depended on how the calibration runs were grouped and, under per-scaffold calibration, also on whether end-of-run alarms were credited; no LLM monitor led M1k in every condition."
- **§8.1 (thay câu "thus changed the ranking more"):** "At $\alpha = 0.1$ the calibration grouping shifted the LLM − M1k differences by 0.06–0.11 and the treatment of end-of-run alarms by 0.03–0.08 (differences of point estimates, Table S20); the grouping alone reversed the sign for L, while for L2 and $C_{0.5}$ both choices did."
- **§1, §10, đóng góp 1:** bỏ "mainly", hoặc nói rõ đây là cách đọc của tác giả, không phải quy tắc đã chốt.

### M2. Tiêu đề nói quá và khái quát sai đối tượng

**Vị trí:** `manuscript/scripts/build_pdf.py` dòng 20: "Calibration Choices Decide Whether an LLM Monitor Beats Cheap Detectors on Coding-Agent Runs: An Empirical Study with One LLM Monitor on CodeTraceBench".

**Vấn đề:**
1. **"Decide"** là động từ quyết định luận. Lưới là mô tả, không cặp nào đạt R1, và dấu còn phụ thuộc cách đếm (M1).
2. **"Cheap Detectors"** (số nhiều) sai đối tượng: sự phụ thuộc chỉ đúng với **M1k** (và L − M1).
   - So với M1, L2 và $C_{0.5}$ dương ở cả 6 điều kiện chính ở α = 0,1 (S3.18: "every pair except $C_{0.5}$ − M1 and L2 − M1 had point estimates of both signs").
   - So với B0, $C_{0.5}$ dương trong họ pre-specified (0.124 [0.084, 0.164]).
   - Với hai detector rẻ này, cách hiệu chỉnh không "quyết định" dấu.
3. **"Calibration Choices":** trục cách đếm báo động không phải lựa chọn hiệu chỉnh, còn hiệu chỉnh theo họ là một estimand khác (M5).
4. **Lệch định vị đã chọn.** Báo cáo checkpoint (report.md §4) mô tả phương án B là "cách nhóm hiệu chỉnh quyết định … đưa một phân tích hậu nghiệm lên làm thông điệp chính", và user chọn A. Tiêu đề hiện tại lại mang đúng khung của B.
5. Lặp "an LLM Monitor … with One LLM Monitor".

**Đề xuất** (chọn một):
- "Does an LLM Monitor Beat a Clock-Aware Cheap Detector on Coding-Agent Runs? An Empirical Study under Conformal Calibration on CodeTraceBench"
- "No Robust Advantage over a Clock-Aware Cheap Detector: Evaluating One LLM Monitor for Coding-Agent Runs under Conformal Calibration"

Giữ "one LLM monitor"/"one prompt" trong tóm tắt (đã có).

### M3. Chuẩn bằng chứng (khoảng hiệu chỉnh lại) áp không đối xứng giữa hai cách hiệu chỉnh

**Vị trí:**
- `00-abstract.md`: "Under per-scaffold calibration, no LLM monitor's lead over M1k survived recalibration (exploratory) … Calibrated per scaffold and task family (post hoc), all three LLM monitors led M1k at α = 0.1".
- `01-introduction.md`: "Under per-family calibration, all three LLM monitors led M1k at α = 0.1, L2 under every counting rule with both kinds of interval".
- `07-results.md` §7.1: "Under per-family calibration, L, L2 and $C_{0.5}$ led M1k by 0.072 [0.039, 0.103], 0.159 [0.122, 0.196] and 0.102 [0.069, 0.134]".
- `10-conclusion.md`: "Calibrated per scaffold and family, all three led M1k at α = 0.1".

**Vấn đề:** cùng một mẫu "khoảng ngưỡng cố định loại 0, khoảng hiệu chỉnh lại chứa 0" bị đọc theo hai cách:
- theo scaffold là "did not survive recalibration";
- theo họ là "led".

**Bằng chứng** (S20 / `grid`, α = 0,1, all alarms):

| Cặp | Calibration | Fixed interval | Recal interval | Bài viết |
|---|---|---|---|---|
| $C_{0.5}$ − M1k | per scaffold | [0.001, 0.078] | [−0.017, 0.105] | "did not survive recalibration" |
| L2 − M1k | per scaffold | [0.006, 0.086] | [−0.025, 0.104] | "did not survive recalibration" |
| L − M1k | per family | [0.039, 0.103] | [−0.001, 0.148] | "led" |

Theo họ, khoảng hiệu chỉnh lại:
- của L chứa 0 ở **cả ba** cách đếm;
- của $C_{0.5}$ chứa 0 ở credit-only [−0.012, 0.097] và đối xứng [−0.006, 0.107].

Plan §4 đã chốt: "Câu 'đảo chiều' giữ nếu … cả hai loại khoảng …; nếu chỉ khoảng ngưỡng cố định đạt, bài nói đúng như vậy." Report §2.3 xác nhận phép đảo chiều của L − M1k chỉ đứng với khoảng ngưỡng cố định **ở cả hai phía**. Bài nói điều này cho phía âm (§1: "with a fixed-threshold interval excluding 0 but a recalibrated one that did not") nhưng **không nói cho phía dương**.

Ngược lại, "the LLM-only monitor fell below M1k at α = 0.05" (tóm tắt) dựa vào P1. Khoảng hiệu chỉnh lại của nó cũng chứa 0 ([−0.113, 0.009]). Bài bào chữa được bằng độ lệch đã biết ở α = 0,05 (S3.9), nhưng nên nói ra ngay chỗ đó.

**Đề xuất:**
- Chốt một quy ước dùng thống nhất ở tóm tắt, §1, §7.1, §10, ví dụ: "led" = ước lượng điểm, kèm loại khoảng; "held/survived" = cả hai loại khoảng loại 0.
- **§7.1 (thay câu trên):** "Under per-family calibration, L, L2 and $C_{0.5}$ led M1k by 0.072 [0.039, 0.103], 0.159 [0.122, 0.196] and 0.102 [0.069, 0.134] with fixed-threshold intervals; with recalibrated intervals, the lead of L2 held under all three counting rules, that of $C_{0.5}$ only with all alarms ([0.024, 0.158]), and that of L under none ([−0.001, 0.148] with all alarms)."
- **Tóm tắt:** "Calibrated per scaffold and task family (descriptive), all three LLM monitors led M1k at α = 0.1 in point estimate, but only the two-step variant kept both kinds of interval above 0 under every counting rule (0.159 [0.122, 0.196] with all alarms)…"

### M4. "Robust(ly)" dùng cho L2 theo nghĩa khác R1; tóm tắt trích ô có lợi nhất

**Vị trí:**
- `00-abstract.md`: "a two-step variant by 0.159 [0.122, 0.196], robustly to recalibration and to end-of-run alarms".
- `10-conclusion.md`: "all three led M1k at α = 0.1, the two-step variant robustly".
- Đối lại `03-s3-results.md` S3.18: "No pair was robustly ahead or behind at either level".

**Vấn đề:**
1. **Hai nghĩa của "robust" trong cùng bài.**
   - R1 (chốt trước) định nghĩa "robustly ahead" = cả **6** điều kiện chính.
   - L2 − M1k không đạt R1 (theo scaffold: credit −0.016 [−0.050, 0.018], sym −0.001). Chữ "robustly" ở tóm tắt và §10 chỉ đúng trong nửa lưới theo họ (3/6 điều kiện), một tập con chọn sau khi thấy số.
   - Người đọc S3.18 rồi đọc §10 gặp hai nghĩa trái nhau. Câu ở §10 lại không có định ngữ.
2. **Chọn ô có lợi nhất.**
   - Con số duy nhất từ lưới trong tóm tắt (0.159) là hiệu LLM − M1k lớn nhất của cả lưới chính.
   - Plan §7 (pre-mortem) đã định "tóm tắt chỉ cần nêu kết quả của R1–R3" để tránh khu vườn rẽ nhánh.
3. **L2 không thuộc họ pre-specified.**
   - Plan chính ghi L2 là "sensitivity" (S5).
   - Theo họ, phần hơn của L2 là phần hơn trên TB: phát hiện SWE của L2 là 0.031 ở PFA 0.075, **thấp hơn PFA của chính nó**, trong khi M1k là 0.091 / 0.086 (Bảng S17).

**Đề xuất:**
- Dành "robust" cho nghĩa R1.
- **§10:** "… the two-step variant with both kinds of interval above 0 under every counting rule of that calibration".
- **Tóm tắt:** nêu kết quả R1–R3 trước ("no pair robustly ahead or behind; for M1k the sign depended on the evaluation choices"). Nếu giữ số 0.159, thêm "(the largest difference in the grid; L2 was a sensitivity variant in the plan)".
- **§7.1:** thêm một câu rằng phần hơn của L2 theo họ đến từ TB.

### M5. Hiệu chỉnh theo họ là một estimand khác, nhưng được dùng như một trục "độ bền" và thành khuyến nghị chuẩn tắc

**Vị trí:**
- `08-discussion.md` §8.1: "calibration per family answers a different deployment question rather than correcting it", rồi cuối đoạn: "calibrate within known groups whose successful runs differ … if each has enough of them".
- `00-abstract.md` và `10-conclusion.md`: "calibrate within large enough groups whose successful runs differ".
- §8.5: "and per task family where §8.1 applies".
- Tên "robustness grid" (§1, §7.1, Hình 1).

**Vấn đề:**
- **Hai estimand khác nhau.** §4.5 bảo đảm PFA biên *theo scaffold*. Hiệu chỉnh theo ô bảo đảm PFA *theo ô scaffold × họ*. Đó là hai bài toán tối ưu với hai ràng buộc khác nhau. Việc thứ hạng đổi giữa chúng là kết quả về *câu hỏi triển khai nào được đặt ra*, không phải về *độ bền* của một so sánh. Gọi chung là "robustness grid" làm mờ điều đó.
- **Khuyến nghị không theo dữ liệu.** Dữ liệu chỉ cho thấy thứ hạng phụ thuộc cách nhóm, không cho thấy cách nhóm nào đúng hơn. Bản thân §8.1 nói hiệu chỉnh theo họ không "sửa" hiệu chỉnh theo scaffold.
- **Chi phí của hiệu chỉnh theo họ chưa được nêu cạnh khuyến nghị:**
  - cần biết họ task lúc triển khai;
  - ở α = 0,05 có 7/30 ô–fold ngưỡng vô hạn, chứa 250/1.012 run $F^{+}$ (24,7%) mà không detector nào phát hiện được (S3.16);
  - 23,1% lần rút hiệu chỉnh lại có ngưỡng vô hạn (S3.18).

**Đề xuất:**
- **Tóm tắt và §10 (câu cuối):** "We suggest that evaluations include a clock-aware comparator, state the group within which the false-alarm level is meant to hold and report the comparison under each grouping a deployment could use, and report end-of-run alarms separately."
- **§8.1 (câu cuối):** thay "calibrate within known groups …" bằng "report comparisons under the grouping that matches the intended false-alarm target, and also per group when groups whose successful runs differ are known at deployment and each has enough calibration tasks".
- Nêu ngay đó cái giá ở α = 0,05 (250 run không phát hiện được).
- Cân nhắc gọi lưới là "sensitivity grid", hoặc nói một câu ở §7.1 rằng một trục của lưới đổi estimand.

### M6. Forking paths của chính lưới chưa được thừa nhận đủ ở §9

**Vị trí:**
- `09-threats.md`: "the robustness grid came after all of these, with its reading rules fixed before it was run".
- `07-results.md` §7.1: "(post hoc, descriptive; reading rules fixed before it was run…)".

**Vấn đề:**
- **Trục của lưới được chọn sau khi đã biết chúng đổi dấu.** Hai trục (hiệu chỉnh theo họ, cách đếm cuối run) được chọn *vì* các run mô tả trước đó trên cùng fold đã cho thấy mỗi trục đổi dấu L − M1k:
  - `cascade-rev`: −0.002 → 0.072;
  - `cascade-revx`: −0.047.
- **Quy tắc chốt trước chỉ bảo vệ phần phân loại.** Việc chốt quy tắc đọc trước khi chạy bảo vệ phân loại R1–R3. Nó không bảo vệ việc chọn trục, cũng không bảo vệ cách quy kết "mainly" (M1). Kết luận chính của bài vì thế là điều đã thấy trước khi lưới được thiết kế. Lưới chỉ xác nhận nó còn đứng khi thêm khoảng hiệu chỉnh lại và thước đo đối xứng.
- **Chỉ xét một cách nhóm thay thế** (họ task), không xét theo backbone, theo độ dài, hay gộp scaffold. "Mainly calibration grouping" là so với đúng một phương án.
- **Câu "reading rules fixed before" ở §7.1 có thể bị đọc như dấu hiệu xác nhận.** Theo §6.3, mức "post hoc, fixed before analysis" là exploratory, trong khi lưới được xếp descriptive. Cần nói vì sao.

**Đề xuất câu thêm vào §9 (Internal validity):** "The grid's two axes were chosen because earlier descriptive analyses on the same test folds had already shown that each could change the sign of L − M1k; fixing its reading rules in advance protects the classification of pairs, not this choice of axes, and attributing the dependence mainly to the calibration grouping is our reading, not one of the rules. Only one alternative grouping, by task family, was examined."

### M7. Câu về oracle theo scaffold sai so với Bảng S8

**Vị trí:** `07-results.md` §7.1: "an in-sample oracle matching the PFA exactly within each cell put L, L2 and $C_{0.5}$ above M1k by 0.095, 0.153 and 0.098 at β = 0.1; per scaffold it gave mixed signs (Supplementary Section S3.7)".

**Vấn đề:** ở β = 0,1, oracle theo scaffold cho **cả ba dương**; dấu lẫn lộn chỉ xuất hiện ở β = 0,05 (L). Câu hiện tại làm phía theo scaffold trông bất lợi cho LLM hơn thực tế, và vì thế làm thông điệp "cách nhóm quyết định" mạnh hơn dữ liệu.

**Bằng chứng** (`cascade-post/20261103-162445_seed0`, section `oracle_exact`; Bảng S8):
- β = 0,1: L 0.422, L2 0.441, $C_{0.5}$ 0.428 so với M1k 0.389, tức +0.033, +0.052, +0.039. Sau nội suy về PFA gộp: L − M1k +0.015, $C_{0.5}$ − M1k +0.030.
- β = 0,05: L 0.244 so với M1k 0.280 (−0.036); L2 và $C_{0.5}$ vẫn dương.

**Đề xuất:** "…at β = 0.1; per scaffold the same oracle put all three above M1k by smaller margins (0.033, 0.052 and 0.039 at β = 0.1) and L below it at β = 0.05 (Supplementary Section S3.7)." Thêm kiểm suy diễn cho câu này vào `pin_numbers.py`.

---

## 4. Minor / câu chữ

1. **Danh sách run thiếu run của lưới.**
   - §6.5 ("All numbers come from runs with a clean working tree: …") và S2.4 (danh sách commit) không có `cascade-grid/20261104-154601_seed0` (commit `2e84d95`); chỉ phần mở đầu S3 có.
   - Plan của lưới (commit `3a4d9da`) cũng không được nêu, trong khi plan hậu nghiệm trước đó có commit `e1f15ba`. Nên thêm để câu "reading rules fixed before it was run" kiểm được.
2. **Nhãn mức bằng chứng trong tóm tắt.**
   - "(post hoc)" cho hiệu chỉnh theo họ nên là "(descriptive)" theo §6.3, như §1 và §10 đã ghi "post hoc, descriptive".
   - "(exploratory)" cho câu "no LLM monitor's lead … survived recalibration" gộp cả L2 − M1k, mà khoảng hiệu chỉnh lại của nó chỉ có từ lưới (descriptive). Bảng S9 không có L2 − M1k.
   - Kết quả duy nhất thuộc họ xác nhận ($C_{0.5}$ > M1 ở α = 0,1) không mang nhãn "(pre-specified)" trong tóm tắt.
3. **§6.3** nên có một câu giải thích vì sao lưới thuộc mức 3 dù quy tắc đọc chốt trước: không có kiểm định, trục chọn sau khi thấy số. Nếu không, người đọc sẽ thấy nó khớp định nghĩa mức 2.
4. **Tóm tắt** có 254 từ (đếm theo khoảng trắng), vượt DoD ≤ 250 của plan §1.5. Cắt được khi sửa M1/M3.
5. **§1 và §7.1, α = 0,05.** "At α = 0.05, only L2 led M1k with both intervals excluding 0, under per-family calibration with all alarms" cần đặt ngay cạnh hai lưu ý:
   - khoảng hiệu chỉnh lại thiên lên cho LLM ở mức này (S3.9);
   - 24,7% run $F^{+}$ không thể phát hiện dưới hiệu chỉnh theo họ.

   Với độ lệch đó, "both intervals" là chuẩn dễ cho một phần hơn của LLM. §7.1 nói độ lệch nhưng ở câu sau; §1 không nói.
6. **"M1k detected no more than a step counter"** (tóm tắt, §10; "no more than the step counter B0" ở §8.1) → "about as much as a step counter".
   - B0 − M1k = 0.001 [−0.023, 0.025]; khoảng hiệu chỉnh lại [−0.062, 0.015] lệch hẳn về một phía. Khoảng này cho thấy bootstrap hiệu chỉnh lại cũng lệch tâm ở α = 0,1 dưới hiệu chỉnh theo họ (L2 − M1k: tâm 0.142 so với 0.159). §9 hiện chỉ nói độ lệch ở α = 0,05.
7. **"suggesting that the step index mostly carried the task family"** (tóm tắt).
   - Theo họ, M1 (0.189) < B0 (0.203): độ dài run vẫn mang thông tin trong từng họ.
   - Khoảng cách M1k − M1 (0.013) không có khoảng.
   - Còn cách giải thích khác: ngưỡng theo ô làm thiệt detector được train trên hai họ gộp.

   Đề xuất chuyển câu này khỏi tóm tắt hoặc thêm "(no ablation)".
8. **§7.1** "brought the realised PFA of M1k, L and $C_{0.5}$ closer (0.080–0.083 …; M1 0.060, B0 0.092)" bỏ sót L2 (0.078), detector được trích nhiều nhất. PFA thấp của L2 còn củng cố rằng phần hơn của nó không do PFA cao hơn.
9. **§8.1** "Between 30% and 75% of the lead of L, depending on the cutoff, came from alarms at the end of a run" cần ghi rõ:
   - con số là credit-only, theo họ, so với M1k (29,8–75,4%);
   - với thước đo đối xứng là 8–76% (`grid`: 0.066 … 0.017 so với 0.072).
10. **Hình 1:**
    - chú thích cần nói credit-only/đối xứng dùng c = 3;
    - nhãn hàng "Per family" nên khớp chú thích "per scaffold and task family", hoặc định nghĩa viết tắt;
    - chỉ 5/7 cặp được vẽ (thiếu L − M1, L2 − M1) và chỉ α = 0,1. Nên nói rõ trong chú thích, và chỉ đến Bảng S20 cho α = 0,05, nơi L thấp hơn M1k ở cả 6 điều kiện;
    - có thể ghi phân loại R1–R3 trên đầu mỗi panel;
    - ở cỡ in hai cột, vạch dày và vạch mảnh khó phân biệt. Nên dùng hai màu độ đậm khác nhau hoặc đầu mút.
11. **S3.18** chỉ báo phân loại R3 ở α = 0,1. Thêm α = 0,05: L − M1, L − M1k, B0 − M1k cùng dấu ở cả 6 điều kiện nhưng có khoảng chứa 0; các cặp còn lại là R3 (khớp report.md §1).
12. **Khả năng đọc §1.** Đoạn "Our main finding …" dài khoảng 250 từ với các điều kiện lồng nhau. Sau tóm tắt và §1, người đọc lần đầu nói lại được "không monitor LLM nào hơn M1k ở mọi điều kiện", nhưng khó nói lại *khi nào* hơn. Đề xuất ba gạch đầu dòng (theo scaffold / theo họ / so với M1), hoặc một bảng 2 × 3 nhỏ dấu và mức bằng chứng thay cho câu dài.
13. **§9 Construct validity:** "its credit-only version keeps late false alarms in the PFA, unlike the symmetric version" — đúng, nhưng nên thêm rằng cả hai loại 7,5% run $F^{+}$ có onset trong 3 bước cuối khỏi mọi phát hiện. So sánh dưới hai thước đo này vì vậy làm trên một quần thể khác.
14. **Quy trình (không thuộc bài):** commit `ad0c7c5` ghi "#44", nhưng `docs/2026-10-19-advisor-decisions/decisions.md` dừng ở #43. Plan bước 5 yêu cầu ghi quyết định #44, gồm định vị A và tiêu đề.

---

## 5. Đã kiểm và thấy ổn

- **`pin_numbers.py`:** 355/0.
- **Bảng S20 khớp `grid`:**
  - đối chiếu cả 24 hàng LLM/B0 − M1k ở 6 điều kiện chính × 2 mức α (mean, lo, hi, rlo, rhi);
  - các hàng − M1 trích ở §7.1 cũng khớp.
- **Áp quy tắc R1/R2:** không cặp nào đạt, ở cả hai mức α; đúng như §7.1 và S3.18.
- **R3 ở α = 0,1:** "every pair except $C_{0.5}$ − M1 and L2 − M1 had point estimates of both signs" đúng.
- **Hệ quả đã chốt ở plan §4 được thực hiện đúng:**
  - câu "$C_{0.5}$ > M1" sửa đúng theo điều kiện làm hỏng: credit-only theo scaffold có khoảng hiệu chỉnh lại [−0.017, 0.078]; đối xứng có cả hai khoảng chứa 0;
  - câu "L2 led M1k by 0.054 without an interval" đã có khoảng: 0.054 [0.025, 0.083] / [0.023, 0.127].
- **Câu α = 0,05:** "L was below M1k in all six conditions" đúng (−0.017 đến −0.086).
- **Số mô tả:**
  - vị trí báo động nhầm: 0.156–0.228 so với 0.142–0.201 (`fa_end`, theo scaffold, last3);
  - tỷ lệ ngưỡng vô hạn: 15,0% / 23,1% / 0,3% / 1,0% (`inf_draws`);
  - oracle theo ô: 0.095 / 0.153 / 0.098; PFA gộp của oracle theo ô gần nhau (0.093–0.095), nên phần hơn theo ô không do PFA lệch;
  - 30–75% (credit-only).
- **Định nghĩa credit-only và đối xứng nhất quán** giữa §7.1, §9, S2.5 và S3.18. Cả hai đều được nói rõ là cần T và không mô tả hiệu năng trực tuyến.
- **Tên detector và loại khoảng** (fixed-threshold / recalibrating) nhất quán giữa §6.3, §7.1, Hình 1, S3.18.
- **§9 đã thừa nhận:**
  - một model/một prompt/một benchmark;
  - fold test đã mở;
  - M1k chọn trên fold đã mở;
  - độ phủ bootstrap hiệu chỉnh lại chưa xác lập, lệch lên ở α = 0,05;
  - không kiểm soát bội số cho lưới;
  - số bước trong prompt chưa ablate.

  Còn thiếu hai điểm ở M5 và M6.
- **S5** dịch đúng phạm vi đã nêu. Đoạn cuối liệt kê đủ các điểm lệch kế hoạch, kể cả lưới.
- **PDF bài chính** 15 trang. Hình 1 ở trang 9 đọc được, có đường 0 và chú giải màu.
