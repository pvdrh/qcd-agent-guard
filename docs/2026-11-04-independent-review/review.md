# Review độc lập — bản thảo `manuscript/en-short/` tại commit `bbef922`

Người review: subagent context sạch, ngày 2026-11-04. Chỉ đọc bản thảo, code và kết quả; không sửa file nào ngoài file này.
Phạm vi đã đọc: toàn bộ `manuscript/en-short/main/00–10`, `supplement/03-s3-results.md`, `04-s4-prompt.md`, các đoạn S2.4–S2.5 của `02-s2-setup.md`, PDF chính (15 trang, dựng cùng commit). Đối chiếu trực tiếp các `table.csv` của `cascade-post/20261103-162445`, `cascade-supp/20261103-185251`, `cascade-extra/20261103-195545`, `cascade-rev/20261104-094545`, `cascade-revx/20261104-095756`.

Ghi chú: mọi phép ước lượng "tay" của người review dưới đây đều đánh dấu **[ước lượng của reviewer]**. Đó là nội suy thô, không phải kết quả run, và không được đưa vào bài.

---

## 1. Kết quả `pin_numbers.py`

```
python -I -X utf8 docs/2026-11-03-manuscript-b/pin_numbers.py
kiểm 220 mục; sai hoặc không thấy: 0
```

Mọi số được ghim đều khớp run. Commit #42 ghi "pin 222/222", lần này là 220 mục; có lẽ do bản viết lại #43 bỏ bớt câu. Tác giả nên xác nhận hai mục bị rơi là cố ý.

Tôi tự kiểm thêm các số suy ra mà script có thể không ghim; tất cả đều khớp:
- §8.1 "a gap of 0.013 instead of 0.054": M1k − M1 = 0.0538 khi hiệu chỉnh theo scaffold, 0.0128 khi theo ô (`cascade-rev`).
- §8.1 "Between 30% and 75%": phần lợi thế L − M1k (0.0715, theo ô) mất đi khi bỏ báo động cuối run là 0.30 (bỏ bước cuối), 0.65 (3 bước), 0.75 (5 bước), 0.50 (10%) và 0.52 (20%) (`cascade-revx`).
- "TB contributes 91% of F⁺": 922/1012 (`cascade-supp`, composition).
- "most of their false-alarm budget on TB": nghiệm từ PFA 0.167/0.021/0.070 cho tỷ lệ tác vụ S thuộc TB khoảng 0.34, nên TB chiếm khoảng 80% báo động giả của M1k **[ước lượng của reviewer]**.

---

## 2. Đánh giá tổng thể

**Quyết định: major revision.** Ở hội nghị chỉ một vòng như ICSE/FSE, khả năng cao là reject kèm khuyến khích nộp lại.

Thiết kế cẩn thận và minh bạch hiếm thấy: ngưỡng conformal theo run, cổng đối chứng ngẫu nhiên/tuần hoàn/thời gian, đo lại điểm, nhãn mức bằng chứng, và §9 thừa nhận thẳng. Kết luận "so sánh phụ thuộc lựa chọn đánh giá" là đóng góp có giá trị cho cộng đồng.

Tuy vậy, tóm tắt, §1 và §10 hiện nói một câu khái quát hơn những gì §7 đỡ được. Câu "the advantage of the LLM monitors over cheap detectors was not robust" bỏ qua ba kết quả:
- kết quả tiền đăng ký bền nhất ($C_{0.5}$ > M1 ở α = 0.1);
- detector tiền đăng ký L2;
- việc phép "đảo chiều" dựa trên khoảng tin cậy giữ ngưỡng cố định, tức chính loại khoảng mà bài dùng bootstrap hiệu chỉnh lại để hạ cấp các kết quả tiền đăng ký.

Thêm vào đó, thước đo báo động cuối run không đối xứng giữa S và F⁺. Phân tích hiệu chỉnh theo ô còn lệch PFA, và comparator M1k ở đó không hơn bộ đếm bước B0.

Phần lớn các điểm này sửa được bằng tính toán lại trên điểm đã ghi, không cần gọi LLM.

---

## 3. Major

### M1. Kết luận chính khái quát quá mức và bỏ kết quả tiền đăng ký bền nhất khỏi tóm tắt, §1, §10

**Vị trí.**
- `00-abstract.md`: "The advantage of the LLM monitors over cheap detectors was not robust. In the pre-registered comparison, the LLM-only monitor detected more … None of these excluded 0 when the calibration was also resampled."
- `01-introduction.md` (đoạn "Our main finding…") và `10-conclusion.md` có câu tương tự.

**Vấn đề.** "LLM monitors" (số nhiều) gồm cả $C_{0.5}$. Trong năm contrast tiền đăng ký ở α = 0.1 (họ confirmatory), tóm tắt, §1 và §10 chỉ nhắc L − M1, và đó cũng là contrast duy nhất mất ý nghĩa khi hiệu chỉnh lại. Bốn contrast còn lại vẫn loại 0 dưới bootstrap hiệu chỉnh lại (Table S9):

| Contrast (α = 0.1) | Δ | Khoảng hiệu chỉnh lại |
|---|---|---|
| $C_{0.5}$ − M1 | 0.094 | [0.030, 0.151] |
| $C_{0.5}$ − B0 | 0.124 | [0.066, 0.192] |
| L − B0 | 0.082 | [0.016, 0.154] |
| $C_{0.5}$ − L | 0.042 | [0.005, 0.085] |

Riêng $C_{0.5}$ − M1 còn bền với cả ba lựa chọn mà bài gọi là làm lợi thế "not robust":
- bỏ báo động 3 bước cuối: 0.036 [0.004, 0.069] (S3.11);
- hiệu chỉnh theo scaffold × họ task: 0.115 [0.080, 0.149] (S18);
- hiệu chỉnh theo ô và bỏ 3 bước cuối: 0.058 [0.029, 0.088] (S19).

Như vậy câu kết luận chính sai với ít nhất một cặp (monitor có cổng vs detector rẻ không có đồng hồ, ở α = 0.1). Đây là bỏ sót có chọn lọc. Lần này hướng bỏ sót bất lợi cho đề xuất của chính tác giả, nhưng reviewer vẫn sẽ coi là chọn số.

**Đề xuất.** Thu hẹp câu chính về đúng phạm vi mà §7 đỡ, và đưa kết quả bền vào tóm tắt. Câu thay thế:
> "Whether the LLM monitors beat cheap detectors depended on the comparator and on evaluation choices. In the pre-registered comparison at α = 0.1, both the LLM-only and the gated monitor detected more failed runs than a cheap detector without the step index; only the gated monitor's lead (0.094) held when the calibration was also resampled, without end-of-run alarms and under calibration per task family. Against a cheap detector that knows the step index (M1k), no advantage was robust."

Cũng nên thêm một dòng tương ứng vào §10.

### M2. Detector tiền đăng ký L2 bị loại khỏi phân tích độ bền, dù số liệu có sẵn và đi ngược câu "at α = 0.05 neither…"

**Vị trí.**
- `00-abstract.md`: "at α = 0.05 neither exceeded M1k under either calibration".
- `10-conclusion.md`: "while at α = 0.05 neither led".
- §7.1 và S16/S18/S19 chỉ có L và $C_{0.5}$.

**Bằng chứng.** L2 nằm trong kế hoạch tiền đăng ký (§6.3, mục 1) nhưng không thuộc họ contrast. Table S17 (`cascade-rev`) cho:

| Hiệu chỉnh | α | L2 | M1k | L2 − M1k |
|---|---|---|---|---|
| Theo scaffold × họ task | 0.1 | 0.361 | 0.202 | +0.159 |
| Theo scaffold × họ task | 0.05 | 0.177 | 0.123 | +0.054 |

Bỏ báo động 3 bước cuối (hàng `detect_before_end` trong `cascade-revx`, không có trong bài):

| Hiệu chỉnh | α | L2 | M1k |
|---|---|---|---|
| Theo scaffold × họ task | 0.1 | 0.259 | 0.179 |
| Theo scaffold × họ task | 0.05 | 0.133 | 0.116 |
| Theo scaffold | 0.1 | 0.271 | 0.287 |
| Theo scaffold | 0.05 | 0.152 | 0.190 |

Vậy dưới chính cách đánh giá mà bài khuyến nghị, L2 là monitor LLM mạnh nhất về ước lượng điểm. Nó cũng là monitor duy nhất vượt M1k ở α = 0.05 về ước lượng điểm. Chưa có khoảng tin cậy nào cho L2 − M1k.

**Đề xuất.** Chọn một trong hai cách và nói rõ trong bài:
- (a) Đưa L2 vào S16/S18/S19 kèm khoảng tin cậy, rồi sửa câu α = 0.05 theo kết quả.
- (b) Giới hạn tường minh mọi câu ở tóm tắt, §1 và §10 về "L and $C_{0.5}$", và ghi trong §7.1 rằng L2 tiền đăng ký có kết quả khác, kèm số.

Cách (a) trung lập hơn: các phân tích này vốn đã là mô tả, nên hạn chế vào hai detector cũng là một lựa chọn sau khi thấy dữ liệu.

### M3. Chuẩn bất định không nhất quán: bootstrap hiệu chỉnh lại dùng để hạ cấp kết quả tiền đăng ký, còn "đảo chiều" hậu nghiệm chỉ có khoảng tin cậy ngưỡng cố định. Bootstrap hiệu chỉnh lại cũng là trọng tài yếu ở α = 0.05

**Vị trí.**
- `00-abstract.md`: "Two post hoc choices moved the α = 0.1 difference in opposite directions (fixed-threshold intervals): … −0.047 [−0.081, −0.014], and … 0.072 [0.039, 0.103]."
- `01-introduction.md`, đóng góp 1: "enough to reverse the order at α = 0.1".

**Vấn đề (a): chuẩn kép.**
- Kết quả tiền đăng ký L − M1 = 0.052 [0.013, 0.092] bị gọi là "sensitive to calibration variability" vì khoảng hiệu chỉnh lại là [−0.027, 0.114].
- Hai số hậu nghiệm làm nên "reversal" chỉ có khoảng ngưỡng cố định. Số theo ô lại đến từ các ô nhỏ hơn, mà §7.1 tự nhận là "omit the larger calibration variability of the smaller cells".
- Ở cùng contrast L − M1k (α = 0.1), khoảng hiệu chỉnh lại rộng 0.137 so với 0.076 của khoảng cố định (S9 so với Table 2). Nếu độ rộng tăng tương tự thì −0.047 [−0.081, −0.014] rất có thể chứa 0 **[ước lượng của reviewer]**.

Tôi đã kiểm `cascade-rev` và `cascade-revx`: không có hàng `recal` nào cho hiệu chỉnh theo ô hay cho các mốc cắt. Do đó "reverse the order" (đóng góp 1) chưa được chứng minh theo chính chuẩn mà bài dùng cho kết quả tiền đăng ký.

**Vấn đề (b): bootstrap hiệu chỉnh lại thiên lệch có hướng ở α = 0.05.**
- S3.9 ghi tâm khoảng nằm trên ước lượng điểm 0.036–0.049 với các detector LLM, nhưng chỉ 0.011–0.014 với M1, M1k và B0.
- Lấy mẫu có hoàn lại thứ tự thống kê cực trị (chỉ khoảng 1–8 cặp trên ngưỡng) là trường hợp bootstrap thường hỏng.
- S2.5 cho biết cùng các tác vụ lấy lại vừa vào hiệu chỉnh vừa vào kiểm tra.

Như vậy câu "None of these excluded 0" áp cho các thâm hụt ở α = 0.05 dựa trên khoảng lệch có hệ thống về phía L:
- L − M1: [−0.082, 0.037], tâm −0.023 trong khi ước lượng −0.051;
- L − M1k: [−0.113, 0.009].

Tóm tắt dùng phép này như bộ cân bằng hai chiều, nhưng chiều α = 0.05 bị nó làm nhẹ đi.

**Đề xuất.**
1. Tính khoảng hiệu chỉnh lại cho mọi số xuất hiện ở tóm tắt, §1 và §10, gồm hiệu chỉnh theo ô và các mốc cắt. Việc này không cần gọi LLM.
2. Tốt hơn nữa, thay bootstrap có hoàn lại bằng subsampling không hoàn lại (m-out-of-n). Kèm một mô phỏng nhỏ kiểm độ phủ ở n = 15–81 và α ∈ {0.05, 0.1}; tác giả cần tự tra tài liệu gốc về subsampling trước khi trích.
3. Cho đến khi làm xong, sửa đóng góp 1 thành:
   > "…moved the point estimate of L − M1k at α = 0.1 from −0.047 to 0.072; each fixed-threshold interval excluded 0, but neither was assessed under recalibration."
4. Thêm vào §9 hướng của thiên lệch ở α = 0.05.

### M4. Thước đo "báo động cuối run" không đối xứng giữa F⁺ và S

**Vị trí.** §7.1 "Late alarms"; S3.11; S19; con số −0.047 trong tóm tắt.

**Vấn đề.** Thước đo này bỏ phần tính công của báo động đúng rơi vào c bước cuối trên F⁺. Nhưng ngưỡng vẫn giữ nguyên, nghĩa là PFA vẫn tính cả báo động giả rơi vào c bước cuối của S.

Nếu báo động giả của monitor LLM cũng dồn về cuối run thì thước đo phạt L nặng hơn detector rẻ. Điều này hợp lý vì prompt liệt kê "submitting without a working fix" và §7.1 tự nêu khả năng đó. Một phiên bản đối xứng sẽ lấy max trên các bước ≤ T − c cho cả S và F⁺ rồi hiệu chỉnh lại. Ngưỡng khi đó chỉ có thể giữ nguyên hoặc thấp hơn, và thấp hơn nhiều nhất với detector có nhiều báo động giả muộn.

Tôi đã kiểm `cascade-post`: các hàng `timing` (`near_end_share`, `rel_pos_*`) chỉ tính trên F⁺ (n_runs = 1012). Không có số nào về vị trí báo động giả trên S.

Ngoài ra, cùng một lý lẽ "báo động sát cuối ít giá trị" áp dụng cho cả báo động giả sát cuối, vì run sắp kết thúc. Bỏ một bên mà giữ bên kia là không nhất quán về construct.

**Đề xuất.**
1. Báo cáo tỷ lệ báo động giả trên S rơi vào 3 bước cuối cho từng detector.
2. Thêm biến thể đối xứng (thống kê cắt ở T − c, hiệu chỉnh lại; vẫn là phân tích mô tả, không triển khai được trực tuyến).
3. Nếu giữ thước đo hiện tại thì gọi đúng tên: "credit-only: removes late correct alarms, keeps late false alarms in the PFA". Đồng thời ghi trong tóm tắt rằng −0.047 dựa trên thước đo này.

### M5. Hiệu chỉnh theo scaffold × họ task: là một estimand khác chứ không phải phép "sửa"; còn lệch PFA; comparator suy biến thành bộ đếm bước

**Vị trí.**
- `00-abstract.md`: "The gated monitor kept a lead over M1k without late alarms only when calibrated per task family".
- `01-introduction.md`: "Per-scaffold calibration, however, let the cheap detectors spend most of their false-alarm budget on one task family."
- §8.1; §10.

**Vấn đề và bằng chứng.**

(a) **Estimand khác.** Hiệu chỉnh theo scaffold nhắm PFA biên theo scaffold, đúng mục tiêu tiền đăng ký (§4.5). Dưới mục tiêu đó, việc dồn báo động giả vào nơi tỷ lệ thất bại cao là chiến lược hợp lệ. TB có tỷ lệ thất bại 922/1677 ≈ 55%, SWE chỉ 90/549 ≈ 16% (`cascade-supp`). Hiệu chỉnh theo ô trả lời một câu hỏi triển khai khác (PFA theo họ task). Gọi chênh lệch giữa hai câu trả lời là "not robust" dễ khiến người đọc hiểu nhầm. Nên trình bày thành hai mục tiêu triển khai, mỗi mục tiêu một câu trả lời.

(b) **Còn lệch PFA.** Dưới hiệu chỉnh theo ô, PFA trên TB của $C_{0.5}$ là 0.098, của M1k là 0.070, của L là 0.087 (S17). Ở α = 0.05, khi PFA gần bằng nhau trên TB (0.036 và 0.035), $C_{0.5}$ chỉ hơn M1k 0.005 (0.137 so với 0.132).

Nội suy tuyến tính giữa hai điểm hiệu chỉnh của M1k trên TB [(0.035; 0.132) và (0.070; 0.213), độ dốc khoảng 2.3] tới PFA 0.098 cho detection khoảng 0.278. Như vậy khoảng 0.06 trong lợi thế 0.112 của $C_{0.5}$ trên TB có thể chỉ do PFA cao hơn **[ước lượng của reviewer, thô]**. Oracle khớp PFA ở S3.7 chỉ khớp trong scaffold, nên không trả lời được câu này.

(c) **Monitor có cổng cũng lệch về TB.** Dưới hiệu chỉnh theo scaffold, PFA của $C_{0.5}$ là 0.156 trên TB và 0.066 trên SWE (S12), gần bằng mức lệch của M1k (0.167/0.021). Câu "let the cheap detectors spend…" ở §1 và §10, và phần so sánh ở §7.1 chỉ đặt M1k cạnh L, bỏ qua điều này.

(d) **Comparator suy biến.** Dưới hiệu chỉnh theo ô, M1k phát hiện 0.202 và B0 phát hiện 0.203 (S17). Khi bỏ 3 bước cuối là 0.179 so với 0.181 (`cascade-revx`). B0 có PFA cao hơn một chút (0.092 so với 0.080).

Theo tiêu chí của chính bài (§5.1: "a detector that does not exceed B0 may only reflect run length"), ở cấu hình này comparator "mạnh nhất" không hơn bộ đếm bước. Điều này củng cố luận điểm §8.1 rằng đồng hồ chủ yếu mang thông tin họ task. Nhưng nó cũng có nghĩa "vượt M1k" dưới hiệu chỉnh theo ô là một ngưỡng thấp, và bài cần nói ra.

(e) Ở α = 0.05 theo ô, 250/1012 run F⁺ (25%) không thể được phát hiện. Câu "neither exceeded M1k" ở mức này dựa trên 75% dữ liệu.

**Đề xuất.**
1. Thêm oracle khớp PFA trong từng ô (scaffold × họ task), tính được từ điểm đã ghi.
2. Tóm tắt và §10 nêu lợi thế của $C_{0.5}$ kèm PFA cao hơn trên TB.
3. Sửa câu ở §1 và §10 thành "let the cheap detectors, and the gate driven by one, concentrate…".
4. §8.1 nêu M1k ≈ B0 dưới hiệu chỉnh theo ô.

### M6. Nhãn "pre-registered" không kiểm chứng được từ bên ngoài

**Vị trí.** §6.3 mục 1; S2.4: "committed to the project's private repository before the evaluation run (commit `3830700`…)". Nhãn này xuất hiện khắp tóm tắt, §1, §7 và §10.

**Vấn đề.** Ở venue SE hàng đầu, "pre-registered" thường hiểu là đăng ký có dấu thời gian độc lập (OSF, registered report). Một commit trong repo riêng tư thì người ngoài không kiểm được, vì lịch sử git viết lại được. Tác giả lại quyết định không phát hành code, nên reviewer không có cách nào xác minh. Thêm vào đó, fold test đã mở từ nghiên cứu trước (§6.2, §9). Khả năng cao nhãn này sẽ bị hạ thành "pre-specified".

**Đề xuất.**
- Đổi thành "pre-specified (internal plan, commit `3830700`, dated …)".
- Đưa nguyên văn kế hoạch (họ contrast, quy tắc γ*, quy tắc đọc) vào phụ lục.
- Hoặc gửi kèm cho editor để reviewer kiểm.
- Giữ nguyên ba mức bằng chứng, chỉ đổi tên mức 1.

### M7. Khả năng đọc: tóm tắt và đoạn "Our main finding" quá dày điều kiện

**Vị trí.** Toàn bộ `00-abstract.md`; đoạn thứ năm của `01-introduction.md`.

**Vấn đề.** Tóm tắt có khoảng 12 con số, hai mức α, ba nhãn bằng chứng, hai loại khoảng tin cậy, và ba biến thể so sánh (M1, M1k, hiệu chỉnh theo ô). Người đọc lần đầu có thể nói lại "lợi thế không bền, điểm bão hòa, đa số thất bại bị bỏ sót". Nhưng họ không nói lại được *dưới điều kiện nào thì monitor nào hơn*.

Câu "Two post hoc choices moved the α = 0.1 difference…" không nói đó là hiệu nào (L − M1k). Cụm "fixed-threshold intervals" chưa được định nghĩa cho người đọc tóm tắt. Đoạn ở §1 có 7 câu với 5 điều kiện lồng nhau.

**Đề xuất.**
- Thêm một hình "lưới độ bền" (specification grid) vào §7.1, tham chiếu từ §1:
  - hàng: các cặp detector, gồm cả L2 (M2) và B0;
  - cột: {theo scaffold, theo ô} × {mọi báo động, bỏ 3 bước cuối} × α;
  - ô: Δ kèm hai loại khoảng.
- Viết lại tóm tắt quanh lưới đó. Gợi ý, số lấy từ bài; câu về M1k ở α = 0.05 cần sửa theo kết quả M2:
> "A harness monitor for coding agents must flag failing runs while keeping false alarms on successful runs below a stated level α. We evaluate one LLM prefix monitor (DeepSeek-V4.1-Flash, one prompt), alone and gated by a cheap detector, under per-scaffold split-conformal calibration on 2,226 CodeTraceBench runs from four scaffolds, with onsets derived from human step labels. Whether the LLM monitors beat cheap detectors depended on three evaluation choices: whether the cheap comparator sees the step index, how calibration runs are grouped, and whether alarms in the last steps of a run count. In the pre-registered comparison at α = 0.1, both the LLM-only and the gated monitor detected more failed runs than a cheap detector without the step index; only the gated monitor's lead (0.094) held when the calibration was also resampled. Against a cheap detector that knows the step index (M1k), neither showed a demonstrated advantage under per-scaffold calibration (exploratory); calibrated per scaffold and task family, both led at α = 0.1, the gated monitor also without end-of-run alarms, but at a higher false-alarm rate on one family (post hoc, descriptive). At α = 0.05 the LLM-only monitor fell below the cheap detectors. Two properties of the score limit the monitor: some step scored 100 on 12% of successful runs, pinning most thresholds of the LLM-only monitor at the ceiling, and a second scoring session raised the share of successful runs reaching 100 from 10.5% to 14.7%. Every monitor missed more than half of the failed runs. We suggest that evaluations include a clock-aware comparator, calibrate within large enough groups whose successful runs differ, and report end-of-run alarms separately."

---

## 4. Minor / câu chữ

1. **`00-abstract.md`, `01-introduction.md`: "with human-labelled onsets".** τ là định nghĩa vận hành (bước `incorrect` đầu tiên). κ = 0.73 thuộc về một nhãn khác (§6.1, §9). Sửa thành "with onsets derived from human step labels".
2. **"neither exceeded M1k under either calibration"** (tóm tắt, §1). Theo ô ở α = 0.05, $C_{0.5}$ − M1k = +0.007 [−0.021, 0.035], tức có vượt về ước lượng điểm. Sửa thành "neither was detectably above M1k".
3. **Tóm tắt: "In the pre-registered comparison … fewer at α = 0.05".** Ở α = 0.05 đó là họ phụ (secondary). Thêm "(secondary level)".
4. **Tóm tắt: "reproduced only 58% of the step scores above zero".** Khớp chính xác trên thang 0–100 là thước đo khắt khe. Nên kèm hệ quả ở mức run, vốn là điều quyết định cho ngưỡng trên max: κ của chỉ báo p = 100 là 0.827; số run S chạm 100 tăng từ 0.105 lên 0.147; tối đa 7.4% run F⁺ và 3.3% run S đổi kết quả (Table 6). Câu thay ở M7 làm việc này.
5. **`01-introduction.md`, đóng góp 3: "an advantage over a random gate that reversed on one scaffold".** §7.2 và S10 cho thấy đảo chiều trên Terminus2 ở cả hai mức α, và trên mini-SWE-agent ở α = 0.05 (−0.018 [−0.034, −0.002]). Sửa thành "on one scaffold at both levels and on a second at α = 0.05".
6. **`09-threats.md`: "…the rescoring and the late-alarm measure. They were fixed before being run, but … the late-alarm measure was defined after the timing of alarms had been seen."** Hai vế mâu thuẫn. Đưa thước đo báo động muộn ra khỏi danh sách "fixed before being run" cho khớp §6.3 mục 3 và §7.1.
7. **§7.1: "other cutoffs … gave the same picture: L − M1k at α = 0.1 stayed between −0.047 and −0.030".** Ở mốc bỏ bước cuối và mốc 20%, khoảng chứa 0 ([−0.067, 0.007] và [−0.062, 0.000], S19). Sửa "the same picture" thành "the same sign".
8. **§8.5: "at least 19 successful runs per group".** Mỗi tác vụ chỉ lấy một run hiệu chỉnh (§4.3, §6.2), nên đúng phải là "successful runs from at least 19 distinct tasks per group".
9. **§7.1: "brought the realised PFA of M1k, L and $C_{0.5}$ closer (0.080–0.083)".** Câu bỏ M1 (0.060) và B0 (0.092). PFA 0.060 của M1 liên quan trực tiếp tới L − M1 = 0.084 theo ô (S18). Nên nêu đủ.
10. **§7.1 "Different false-alarm levels".** Nên thêm: dưới tính hoán đổi được, PFA kỳ vọng $1 - q/(n+1)$ không phụ thuộc detector. Vì vậy khoảng cách 0.070 so với 0.095 phản ánh nhiễu của lần rút hiệu chỉnh, và đó chính là lý do bootstrap hiệu chỉnh lại có ý nghĩa.
11. **S3, câu "Sources:" ở đầu mục.** Danh sách thiếu `cascade-rev/20261104-094545` và `cascade-revx/20261104-095756` (S3.16–S3.17 dùng hai run này).
12. **`01-introduction.md`: "…not under a finite-sample false-alarm calibration."** §3.3 lại nói StopLoss "uses the same order-statistic construction but disclaims a guarantee". Nên viết thống nhất, ví dụ: "…or with the same order-statistic construction but no claimed guarantee \cite{liang2026stoploss}".
13. **§9 thiếu một điểm không cân xứng.** M1 và M1k được huấn luyện có giám sát trên nhãn onset của cùng benchmark, cùng scaffold. LLM thì zero-shot và chỉ dùng fold hiệu chỉnh. Điều này có lợi cho phía rẻ trong phân phối, và có lợi cho LLM khi chuyển sang scaffold mới (detector rẻ cần nhãn). Nên thêm một câu vào Internal hoặc External validity.
14. **Tiêu đề và kết luận chính lệch nhau.** Tiêu đề hỏi "What Limits LLM Monitors…?" (gần RQ3), nhưng kết luận chính nay là về độ bền của so sánh (RQ1). Hoặc thêm một mệnh đề phụ, hoặc ghi rõ trong §1 rằng "limits" bao gồm cả giới hạn của chính phép so sánh.
15. **Tóm tắt: "against cheap detectors, including one that knows the step index (M1k), and a variant gated by a cheap detector".** Câu đọc như thể biến thể có cổng là một comparator nữa. Sửa thành "We evaluate an LLM prefix monitor, alone and gated by a cheap detector, … against cheap detectors, including one that knows the step index (M1k)."
16. **Gọi tên chưa nhất quán.** Tóm tắt, §1 và §10 dùng "the LLM monitors" mà chưa định nghĩa tập này. Định nghĩa một lần, ví dụ "the LLM monitors (L, L2, $C_{0.5}$)", hoặc dùng đúng tên từng detector.

---

## 5. Ba việc nên làm trước khi nộp (không cần gọi LLM trả tiền)

1. **Dựng một lưới độ bền duy nhất từ điểm đã ghi và viết lại tóm tắt, §1, §10 từ lưới đó.**
   - Detector: L, L2, $C_{0.5}$ và B0, so với M1 và M1k.
   - Điều kiện: {theo scaffold, theo ô} × {mọi báo động, năm mốc cắt} × α ∈ {0.1, 0.05}.
   - Mỗi ô có khoảng ngưỡng cố định và khoảng hiệu chỉnh lại; ưu tiên subsampling không hoàn lại, kèm một mô phỏng độ phủ nhỏ.
   - Việc này giải quyết M1, M2, M3 và M7 cùng lúc, và thay cách báo "hai cực" bằng một specification curve đầy đủ, nên làm nhẹ lo ngại forking paths.
2. **Làm hai phân tích kiểm soát còn thiếu:**
   - (a) vị trí báo động giả trên S, cùng biến thể báo động muộn đối xứng có hiệu chỉnh lại (M4);
   - (b) oracle khớp PFA trong từng ô scaffold × họ task (M5b), và ghi M1k ≈ B0 dưới hiệu chỉnh theo ô (M5d).
3. **Sửa nhãn và câu chữ:**
   - đổi "pre-registered" thành "pre-specified" và đưa nguyên văn kế hoạch vào phụ lục (M6);
   - đưa kết quả bền $C_{0.5}$ > M1 vào tóm tắt (M1);
   - sửa các minor 1, 2, 5, 6 và 8 (onset, "neither exceeded", đóng góp 3, câu mâu thuẫn ở §9, "19 tasks");
   - chạy lại `pin_numbers.py` sau khi sửa và bổ sung ghim cho các số mới.

---

## 6. Những gì đã kiểm và thấy ổn

- `pin_numbers.py`: 220/220 khớp. Các số suy ra ở §8.1 và §6.1 tôi tự tính lại đều khớp (mục 1).
- Số trong tóm tắt, §1 và §10 khớp bảng:
  - L − M1 = 0.052 / −0.051; L − M1k = −0.002 / −0.080;
  - các khoảng hiệu chỉnh lại được nêu đều chứa 0;
  - −0.047 [−0.081, −0.014]; 0.072 [0.039, 0.103]; 0.054 [0.027, 0.081];
  - 12% và 84/100 ô; 58%;
  - "missed more than half" (nhỏ nhất là Lcs, 0.513).
- Toán của bảo đảm ở §4.5 đúng: $1 - q/(n+1) \le \alpha$, và ngưỡng hữu hạn khi và chỉ khi $n \ge 1/\alpha - 1$, cho 9 ở α = 0.1 và 19 ở α = 0.05. Các nhận định về phân phối Beta và về biên trên khi có tie ở §2.2 phù hợp nguồn được dẫn.
- Nhãn mức bằng chứng ở §7 nhất quán với §6.3, trừ minor 6. Việc đổi sang p hai phía trước khi chạy đã được công bố. Quy tắc đọc họ P1 được áp đúng: Holm p = 0.084, nên "not demonstrated".
- Bài đã thừa nhận thẳng các điểm sau: M1k chọn trên fold test đã mở; γ* và k₀ chọn trên pilot chồng lấn; replay chỉ gần đúng; chưa đo lặp lại trong cùng phiên; một LLM, một prompt, một benchmark; SWE chỉ có GPT-5; contamination.
- Hai phát hiện được đặt đúng mức bằng chứng: ceiling/resolution ở §7.3 và §8.3 được gọi là "consistent with", không phải "proves"; độ trôi giữa phiên ở §7.4 có nêu giới hạn (17 run bất đồng, kiểm định post hoc).
- PDF chính dựng cùng commit với nguồn và dài 15 trang. Nguồn tóm tắt khớp văn bản trong PDF.
