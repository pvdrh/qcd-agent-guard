# Review độc lập bản 15 trang — tổng hợp

Ngày 2026-11-03. Bản được review: `manuscript/build/en-short-main.pdf` (13 trang) và `en-short-supplement.pdf` (10 trang), commit `03e0932` (nguồn `e385450`).

## Cách làm

Năm subagent chạy song song, mỗi agent có context sạch. Không agent nào thấy báo cáo của agent khác hay kết quả review lần trước.

- R1–R3 và R5 chỉ được đọc bài và tài liệu bổ sung, như phản biện thật.
- R4 đối chiếu số liệu với `results/` và code.
- R1 và R3 được tìm kiếm web.

| File | Vai trò | Khuyến nghị |
|---|---|---|
| [r1-editor.md](r1-editor.md) | Biên tập viên, độ phù hợp với tạp chí SE, related work | Major revision |
| [r2-methods.md](r2-methods.md) | Phương pháp, thống kê, đảm bảo conformal | Major revision |
| [r3-domain.md](r3-domain.md) | Chuyên môn coding agent và harness | Major revision |
| [r4-audit.md](r4-audit.md) | Đối chiếu số liệu với run và code | 922 số đã kiểm: 920 khớp, 2 lệch do làm tròn, 12 không truy được nguồn |
| [r5-devil.md](r5-devil.md) | Phản biện ngược | Major revision |

Các agent tự nhận vai "reviewer" và chạy cùng một họ model. Vì vậy sự đồng thuận giữa họ không tương đương năm phản biện người độc lập.

**Kết luận chung.** Không có số nào sai giá trị. Lý do thống nhất cho major revision là thông điệp chính của bài mạnh hơn bằng chứng, ở hai điểm:

1. Prompt cho LLM biết số bước, nên phép so sánh với M1 (không có "đồng hồ") không cùng điều kiện.
2. Chính các phân tích post hoc trong bài cho thấy phần lớn lợi ích của cổng đến từ việc gọi LLM ít bước hơn.

Các người review cũng ghi nhận điểm mạnh: bài trung thực, tách rõ phần đăng ký trước với phần post hoc, nêu rõ phạm vi đảm bảo, có cổng đối chứng, chi phí đo thật và công bố điểm từng bước.

Ký hiệu cột "Claude kiểm": ✔ là Claude đã đối chiếu trực tiếp với file; "—" là chưa kiểm, giữ nguyên như người review nêu.

## Các vấn đề theo chủ đề

### T1. Prompt để lộ số bước (Major, cả 4 người review khoa học cùng nêu)

- **Người nêu:** E1, M2, D2, X1.
- **Claude kiểm ✔:** `supplement/04-s4-prompt.md:28` ghi "The agent has completed k step(s)". M1 bị cấm mọi feature tăng theo k (`main/05a-tier1.md:16`).
- **Hệ quả:** L/C − M1 lẫn yếu tố độ dài run. Bộ dò rẻ có "đồng hồ" là M1k:
  - α = 0,1: M1k 0,329, L 0,327, C₀.₅ 0,370;
  - α = 0,05: M1k 0,220, L 0,140, C₀.₅ 0,212.
- **[Ý kiến của Claude]** Bỏ dòng số bước rồi chấm lại vẫn không loại được "đồng hồ", vì LLM nhìn thấy toàn bộ prefix nên tự biết độ dài run. Cách sửa hợp lý hơn là:
  - lấy M1k làm comparator rẻ chính, hoặc ít nhất báo cáo cả hai;
  - thêm một cổng theo thời gian (mở khi k ≥ k₀) làm đối chứng;
  - viết lại RQ1 cho khớp.

### T2. Giá trị của cổng M1 bị nói quá (Major, 4 người nêu và R4 xác nhận một lỗi câu chữ)

- **Người nêu:** E2, X2, M9, M3, A3.
- **Số trong chính bài:**
  - L2, biến thể không cổng, đạt ngang C₀.₅: 0,375/0,207 so với 0,370/0,212.
  - Cổng ngẫu nhiên tái tạo phần lớn lợi ích ở α = 0,05.
  - C₀.₅ hơn cổng ngẫu nhiên 0,033 ở α = 0,1, chủ yếu nhờ OpenHands, và chưa được kiểm định.
  - γ* chỉ xấp xỉ thỏa điều kiện của Proposition 1.
- **Claude kiểm ✔ (A3):** tóm tắt viết "a random gate with the same call budget". Theo R4, ở α = 0,05 cổng ngẫu nhiên dùng 7,2 lời gọi mỗi run S so với 8,7 của C₀.₅, và 11,3 mỗi run F⁺ so với 25,1. Hai bên không cùng ngân sách, nên phải sửa câu chữ.
- **Cách sửa:**
  - Viết lại đóng góp 2 và tóm tắt.
  - Chạy cổng ngẫu nhiên nhiều lần rút, vẽ frontier theo ngân sách lời gọi và kiểm định C − cổng ngẫu nhiên. Việc này miễn phí.

### T3. Giả thuyết trần điểm chưa được kiểm, và oracle chưa thực sự khớp PFA (Major, 5 người nêu)

- **Người nêu:** E3, M3, X8, D4, A2.
- **R4 (A2):** "matched false-alarm level" không đúng, vì oracle chỉ ép PFA ≤ β. Ở β = 0,05, PFA của M1 là 0,029 còn của L là 0,036.
- **R2 (M3):** mô phỏng một detector không có lợi thế độ phân giải vẫn tái tạo gần đúng khoảng cách giữa ngưỡng conformal và oracle. Vì vậy oracle không làm bằng chứng được cho cơ chế trần điểm. Đây là mô phỏng của R2 (`scratchpad/review-r2/sim2.py`), Claude chưa chạy lại.
- **Kiểm tra miễn phí được:**
  - khóa tie-break tất định;
  - CUSUM hoặc EWMA trên p_k;
  - so sánh khớp PFA chính xác;
  - tách các run S có bước chạm 100 theo việc run có nhãn `incorrect` hay không (X8).
- **Cần gọi LLM:** điểm liên tục (logprob), lấy mẫu lặp, LLM thứ hai.

### T4. Đóng góp 3, "cheap detector saturates", không có căn cứ (Major, 4 người nêu)

- **Người nêu:** E7, M10, X6, A1.
- **Claude kiểm ✔:** `main/01-introduction.md:23`.
- **Căn cứ phản bác:**
  - Bài không trình bày learning curve.
  - M1k thêm 0,053.
  - R4 kiểm learning curve ở run gốc: ở α = 0,05, mức tăng từ 50% lên 100% dữ liệu là 0,014 [0,004; 0,024], tức không phẳng.
- **Cách sửa:** bỏ hoặc viết lại đóng góp 3 (chỉ sửa văn bản).

### T5. Rò rỉ và điều kiện của đảm bảo

- **M4 (R2), Claude kiểm ✔:** `supplement/02-s2-setup.md:73` ghi "with $W_k$ taken from the split in which each run is a test run". Model sinh W_k cho run thuộc fold train của split k được train trên các fold có thể gồm fold test của split k. Vì vậy phép kiểm "không dùng pilot" (cho γ = 2) chưa sạch. Cần nói đúng như vậy; kiểm lại câu "avoids them" ở §7.6.
- **X5, E6:** fold test đã mở từ nghiên cứu trước. Bài phụ thuộc nhiều vào nghiên cứu trước chưa công bố (M1, B0–B4, bộ lọc). Cụm "our earlier study" làm lộ danh tính nếu venue ẩn danh hai chiều.
- **M7, cách phát biểu đảm bảo:**
  - cần exchangeability hai tầng: task, rồi run rút đều trong task;
  - kết quả là đẳng thức E[PFA] = 1 − q/(n+1), không chỉ ≤;
  - "iff" sai với C_γ khi h = −1, nên cần báo cáo số ô có h = −1;
  - p₀ của L2 chưa định nghĩa.

### T6. Suy luận thống kê

- **M1 (R2), X11:**
  - CI và kiểm định giữ cố định lần rút calibration, nên chưa tính biến thiên của bước calibration.
  - Chưa báo cáo SD theo seed.
  - Cổng ngẫu nhiên chỉ rút một lần mỗi seed.
  - R2 ước lượng thô rằng chênh PFA giữa M1 (0,072) và L (0,095) giải thích gần hết L − M1 = 0,052. Đây là ước lượng của R2, chưa kiểm. Bài đã ghi nhận chênh PFA ở cuối §7.1.
- **Các điểm khác:**
  - M5: delay và "closer to onset" chưa có CI hay kiểm định.
  - M8: câu "no interval above α" yếu; nên so từng ô với 1 − q/(n+1).
  - M12: thiếu độ nhạy theo n calibration và MDE.
  - M15: nên phát biểu H₀ của sign-flip test tường minh.

### T7. Dữ liệu, nhãn và độ khái quát

- **D1, X10:** 91% run F⁺ và 83% số bước là task Terminal-Bench, trong khi khung bài, prompt và feature nhắm vào sửa mã. Cần báo cáo theo họ task. Việc này miễn phí.
- **D6, M6:** CodeTracer gán `incorrect` theo nguyên tắc "default to incorrect" khi mơ hồ, khác với "decisive mistake". Thiếu:
  - độ nhạy theo cách định nghĩa nhãn (ví dụ dùng nhãn Traverse, cần tải thêm dữ liệu);
  - tỷ lệ run S có bước `incorrect`;
  - phân phối τ/T.
- **D7:** F⁰ chiếm 35% số run thất bại và bị loại khỏi mọi metric. LLM chưa chấm run F⁰, nên tỷ lệ alarm của L/C trên F⁰ chỉ có khi gọi LLM thêm.
- **D3, X13:** endpoint tính mọi alarm đến bước T, nên thưởng cho run dài (B0 đạt 89% detection của M1). Prompt còn coi "submitting without a working fix" là lỗi quyết định. Cần phân phối vị trí alarm so với τ và T. Việc này miễn phí.
- **D11, X10:** chưa phân tích theo backbone, chưa phân tích nhóm 394 run trùng nhà cung cấp. Việc này miễn phí.
- **D5:** không có phân tích lỗi định tính (ví dụ alarm giả và run bị bỏ sót). Việc này miễn phí: đọc một mẫu run.
- **D12:** cần ghi snapshot của model sau alias `deepseek-flash`. Rủi ro nhiễm dữ liệu đã nêu ở §9.

### T8. Ý nghĩa thực tiễn và chi phí

- **D9, X4:** L chỉ tốn khoảng 0,002 USD mỗi run, nên chi phí không phải ràng buộc chính. Cổng tiết kiệm khoảng 0,0009 USD mỗi run. Phần run tiết kiệm được gần như ngang M1: 0,122 so với 0,104 ở α = 0,1, và 0,068 so với 0,069 ở α = 0,05.
- **D8, X4:** lập luận "low-cost action" và "recalibrate theo scaffold" chưa được kiểm, và còn mâu thuẫn với việc cần một đảm bảo chặt.
- **D9, D10:** cache của DeepSeek là best-effort, và lần replay giữ cache luôn nóng. Độ trễ đo khi cache nóng, chưa so với thời lượng một bước của agent.
- **X12, M13:** sai số 19% của mô hình chi phí chưa chắc áp dụng được cho lời gọi có cổng.
- **R4, code (minor):**
  - `qcd/cascade.py:75-77` đếm các bước bị từ chối nhưng mang điểm cũ sang như lời gọi LLM (61 bước, ảnh hưởng không đáng kể).
  - `qcd/llm_monitor.py:106-116` tính cả thời gian chờ retry vào độ trễ.
- **A10:** "refused the prompts of 61 steps" sai. Chỉ 4 prompt bị từ chối, 57 bước sau đó không được gửi. Con số "92,825 requests" thực ra là số phản hồi thành công.

### T9. Related work còn thiếu

- **E4, D16:** danh sách có link ở [r1-editor.md §4](r1-editor.md). Gần nhất là:
  - Trust or Escalate (Jung và cộng sự, ICLR 2025): cascade judge có guarantee;
  - Hua và cộng sự 2507.15886: monitor có ngân sách;
  - Ctrl-Z 2504.10374;
  - Kale và cộng sự 2508.19461;
  - ToolChain-CRC 2606.18467: CRC ở mức trajectory, có thể mâu thuẫn với câu cuối §3.3;
  - các nghiên cứu trajectory SE (Bouzenia và Pradel, ASE 2025; Mehtiyev và Assunção);
  - LLM-as-judge trong SE.
- 2610.05572 có trong `refs.bib` nhưng chưa được trích. Claude chưa kiểm điều này.
- **E11:** Bảng 1 thiếu cột target và intervention, và thiếu AgentForesight.
- **E16:** các claim về PrefixGuard v2 và Dubey cần số trang cụ thể.
- **Theo CLAUDE.md §1, user phải tự tra mọi mục trước khi đưa vào bài.** R1 ghi rõ mục nào đã mở trang, mục nào chỉ nhớ.

### T10. Trình bày

- **E5, Claude kiểm ✔:**
  - 15 mục `refs.bib` có trường `note`, nhiều mục là ghi chú tiếng Việt, đều in ra PDF.
  - Mã arXiv nằm ở `eprint`, nhưng IEEEtranN không in trường này.
  - Lỗi này phải sửa trước khi gửi bài cho bất kỳ ai.
- **E8, D17, X9:** "Early" trong tiêu đề mạnh hơn bằng chứng, vì endpoint không thưởng cho việc báo sớm. "Calibrated Escalation" trùng tên với công trình đã có.
- **E9, M11, X9:**
  - tóm tắt thiếu cảnh báo rằng γ* chỉ xấp xỉ thỏa điều kiện;
  - "failed runs" thực ra là F⁺;
  - "point to" quá mạnh;
  - kết quả không có ý nghĩa thống kê không có nghĩa là tương đương.
- **E14:** văn bản còn dấu vết nội bộ, ví dụ "After two independent reviews of a first draft" ở §6.3.
- **E13:** chưa viết đầy đủ "PFA" ở lần đầu.
- **E10, X7:** Proposition 1 lặp lại §4.5 và là hệ quả trực tiếp của split conformal.
- **E15:** Hình 1 chưa giải thích các kiểu đường, chưa vẽ các đối chứng. Font Bảng 2 quá nhỏ.
- **E17:** lỗi sắp chữ (gạch dưới trong t_err/t_lock, α đứng/nghiêng, Tier/tier).

### T11. Đối chiếu số liệu (R4)

- **Nguồn gốc run:** các run trích dẫn đều có `code_dirty: false`. Commit `7f8e54d` đúng như bài ghi, và `qcd/` không đổi từ đó đến HEAD.
- **Lỗ hổng nguồn gốc:** bước chấm LLM không có thư mục run riêng. Code của bộ chấm đổi trong khung giờ chấm (commit `ca971fc`, `236b190`), nhưng prompt không đổi.
- **A4:** `01-introduction.md:7` viết M1 "kept the false-alarm rate below its nominal level", nhưng M1 trên Terminus2 ở α = 0,05 có PFA 0,056.
- **A5–A9:** lệch làm tròn.
  - "at most 0.0005" (thực tế 0,00052).
  - Các hiệu số không khớp với số đã làm tròn in bên cạnh: 0,017; 0,039; 0,007; 53%.
  - Cột Δ của Bảng 5 so với Bảng 4.
- **A11–A13:** không truy được nguồn.
  - Khung giờ 16:59–17:50 UTC (điểm pilot nằm ngoài khung này).
  - 16 GB RAM; "200 concurrent" chỉ là giá trị mặc định trong code.
  - Một số số trong S2: 0,225; "10 of 4,419"; số bước SWE/TB; cơ cấu pilot.

## Thứ tự xử lý đề xuất

### Bậc 1: chỉ sửa văn bản, không chạy gì (khoảng nửa ngày)

1. Bỏ hoặc viết lại đóng góp 3 (T4).
2. Sửa "same call budget" (T2/A3), "matched false-alarm level" (A2), câu M1 "below nominal" (A4).
3. Sửa câu chữ ở A10, các lệch làm tròn A5–A9. Ghi nguồn hoặc bỏ A11–A12.
4. Nói đúng về phép kiểm γ theo split (M4). Phát biểu đảm bảo chính xác hơn (M7).
5. Tiêu đề và tóm tắt: "Early", cảnh báo về γ*, F⁺, "point to" (T10).
6. Xóa dấu vết nội bộ, viết đầy đủ PFA, sửa chú thích Hình 1, font Bảng 2, sắp chữ.
7. Sửa `refs.bib`: không in ghi chú, có in mã arXiv (E5).
8. Nêu rõ trong bài rằng hai bước bị từ chối được đếm là lời gọi, và độ trễ có tính thời gian chờ retry. Sửa code sẽ thành run mới, nên chỉ ghi nhận.

### Bậc 2: phân tích lại miễn phí trên điểm đã có

Bậc này cần plan theo CLAUDE.md §5, ghi rõ là post hoc, code và run mới.

- (a) Contrast so với M1k, kèm cổng theo thời gian (T1).
- (b) Cổng ngẫu nhiên nhiều lần rút, frontier theo ngân sách, kiểm định C − cổng ngẫu nhiên (T2).
- (c) So sánh khớp PFA chính xác (T3).
- (d) Kiểm tra cơ chế trần điểm: khóa tie-break tất định, CUSUM/EWMA trên p_k, tách run S chạm 100 theo nhãn (T3).
- (e) Bootstrap có tính lại calibration ở mỗi replicate, và SD theo seed (T6).
- (f) Phân nhóm theo họ task, backbone, nhóm trùng nhà cung cấp (T7).
- (g) Phân phối vị trí alarm, τ/T, tỷ lệ run S có `incorrect` (T7).
- (h) Phân tích định tính một mẫu alarm giả và run bị bỏ sót (T7).
- (i) Độ nhạy theo nhãn Traverse. Cần tải dữ liệu mới và ghi lại theo quy tắc tải.

### Bậc 3: cần gọi LLM mới

Mỗi lượt chấm đầy đủ tốn 8,86 USD, số dư hiện 3,75 USD, và user đã quyết không nạp thêm (#36).

- Chấm lại không có dòng số bước (không loại hẳn được "đồng hồ", xem T1).
- Điểm liên tục hoặc logprob; lấy mẫu lặp hoặc test–retest.
- LLM thứ hai.
- Chấm run F⁰.
- Nghiên cứu triển khai thật.

## Quyết định cần user

1. **Định vị lại bài sau T1, T2, T4.** Kết quả "C₀.₅ hơn M1 có ý nghĩa thống kê" vẫn đúng so với M1 không có đồng hồ. Nhưng so với M1k thì C₀.₅ chỉ hơn 0,041 ở α = 0,1 (chưa kiểm định) và thua ở α = 0,05 (0,212 so với 0,220). Các hướng:
   - giữ khung hiện tại, thêm cảnh báo;
   - chuyển thành bài đánh giá, kiểu "điều gì giới hạn LLM prefix monitor dưới kiểm soát conformal", với M1k là comparator chính;
   - làm Bậc 2 trước rồi mới quyết.
2. **Có dùng 3,75 USD còn lại không.** Số này không đủ cho một lượt chấm đầy đủ, nhưng đủ cho một phép thử test–retest trên một tập con.
