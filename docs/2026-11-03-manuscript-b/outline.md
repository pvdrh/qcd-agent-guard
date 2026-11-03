# Outline và bản đồ bằng chứng — bản thảo định vị B

Plan: `plans/2026-11-03-manuscript-b.md` (user duyệt 2026-11-03). Viết tiếng Anh, sửa trên `manuscript/en-short/`.

**Nguồn số** (viết tắt dùng trong file này):
- **E** = `results/cascade-eval/20261103-013308_seed0` (run chính, đăng ký trước);
- **P** = `results/cascade-post/20261103-162445_seed0`;
- **R** = `results/cascade-retest/20261103-185306_seed0`;
- **S** = `results/cascade-supp/20261103-185251_seed0`.

Bảng in bằng `docs/2026-11-03-manuscript-b/tables.py`.

**Mức bằng chứng** (ghi nhãn trong bài):
- **[pre]**: họ 5 so sánh của E, ở α = 0,1 là xác nhận.
- **[post-fixed]**: P1, P2 và các detector Bậc 2, chốt trước khi chạy nhưng sau khi thấy E và review.
- **[desc]**: mô tả.

## Tiêu đề

*What Limits LLM Monitors of Coding-Agent Runs under Calibrated False-Alarm Control? An Empirical Study*

## Tóm tắt (≤ 250 chữ), các ý theo thứ tự

1. **Bối cảnh:** monitor ở harness phải giữ báo động sai trên run thành công dưới một mức nêu trước.
2. **Làm gì:** đánh giá LLM prefix monitor (DeepSeek-V4.1-Flash) dưới hiệu chỉnh split conformal theo scaffold. So với:
   - bộ dò rẻ: M1, M1k có chỉ số bước, B0;
   - bản có cổng: C₀.₅, và các cổng đối chứng ngẫu nhiên và thời gian.
3. **Dữ liệu:** CodeTraceBench, 2.226 run, 4 scaffold, onset do người gán.
4. **RQ1:** LLM chấm mọi bước hơn M1 (0,327 so với 0,276, [pre]) nhưng không hơn M1k: −0,002 ở α = 0,1; −0,080 ở α = 0,05, Holm 4·10⁻⁵ [post-fixed].
5. **RQ2:** cổng M1 hơn LLM chấm mọi bước (0,370, [pre]). Phần lớn lợi nằm ở việc gọi ít bước hơn: cổng ngẫu nhiên đạt 0,343/0,188 với số lời gọi tương tự. Chọn bước chỉ hơn ở một scaffold.
6. **RQ3:**
   - 12% run thành công có bước 100, nên ngưỡng nằm ở trần trong 84/100 ô; tích lũy điểm tăng phát hiện 0,09 (post hoc).
   - Chấm lại 25% số run: 85% số bước trùng điểm; run thành công chạm 100 nhiều hơn (McNemar p = 0,002), nên khó giữ giả định khả hoán đổi.
7. **RQ4:** trên task kiểu SWE-bench, không detector nào tách được run lỗi; một phần tư số phát hiện của LLM ở 3 bước cuối.
8. **Phát hành** điểm từng bước của hai phiên chấm.

## 1 Mở đầu (~900 chữ)

- Đoạn 1–2: vấn đề và yêu cầu ở harness (giữ ý cũ, sửa A4: M1 "kept PFA ≤ α pooled; single cells exceeded").
- Đoạn 3, khoảng trống:
  - LLM monitor trong các công trình đã khảo chưa chạy dưới đảm bảo hữu hạn mẫu;
  - chưa so với đối chứng tách được đồng hồ và số lần gọi.
- Đoạn 4, cách làm: một quy tắc hiệu chỉnh cho mọi detector; đối chứng M1k, cổng thời gian, cổng ngẫu nhiên; chấm lại.
- RQ1–RQ4 (plan 4A).
- Đoạn kết quả: các số như tóm tắt, kèm nhãn mức bằng chứng.
- Bốn đóng góp (plan 4A).

## 2 Nền tảng (~550 chữ)

- 2.1 QCD và CUSUM: rút gọn còn một đoạn.
- 2.2 split conformal: giữ.
- 2.3 LLM-as-judge: giữ.

## 3 Related work (~1.300 chữ)

- Giữ 3.1–3.4.
- Thêm các công trình T9 dạng `[CITE: … UNVERIFIED]`:
  - Trust or Escalate;
  - Hua et al. 2507.15886;
  - Ctrl-Z 2504.10374;
  - Kale et al. 2508.19461;
  - ToolChain-CRC 2606.18467;
  - Bouzenia & Pradel;
  - LLM-as-judge trong SE.
- Sửa câu cuối 3.3 theo ToolChain-CRC (chưa xác minh, viết thận trọng).
- 3.5 Positioning: đóng góp là đánh giá có đối chứng, không phải bộ hai tầng.
- Bảng 1, hàng "This work": "LLM monitor and cheap detectors under one calibration; clock and call-count controls".

## 4 Bài toán (~800 chữ)

- Giữ 4.1–4.4.
- Sửa 4.5 theo M7:
  - khả hoán đổi hai tầng (task, rồi run rút đều trong task);
  - kết quả là P(a > 0) = 1 − q/(n+1) khi các cặp phân biệt hầu chắc chắn, và ≤ α;
  - "iff" đúng với thống kê có cổng, vì cổng đóng cho s = −1 và báo động cần s ≥ 0. Báo cáo số ô h = −1 (S: Gt trên mini-SWE-agent 9/25 ở α = 0,1);
  - định nghĩa p₀ của L2.

## 5 Monitor được đánh giá (~1.100 chữ)

- 5.1 Bộ dò rẻ:
  - M1 (rút gọn; chi tiết sang S2);
  - M1k = M1 thêm chỉ số bước k, biến thể độ nhạy của nghiên cứu trước. Lý do: LLM thấy toàn bộ prefix và prompt nêu số bước, nên đối chứng công bằng phải có đồng hồ;
  - B0 = k.
- 5.2 LLM monitor: giữ prompt, cách gọi, cache. Bỏ câu "two design choices keep the monitor cheap" thành một câu.
- 5.3 Thống kê có cổng và đối chứng:
  - C_γ (γ* = 0,5 chọn trên pilot; điều kiện γ cố định chỉ xấp xỉ);
  - cổng ngẫu nhiên Grand̄ (q = 0,24, 100 lần rút);
  - cổng tuần hoàn (mỗi 4 bước);
  - cổng thời gian Gt (k ≥ k₀ = 34, cùng quy tắc chi phí trên pilot);
  - đều dùng cùng điểm LLM đã ghi.
- 5.4 Biến thể hậu nghiệm [post-fixed]:
  - `Lm` (phá hòa bằng trung bình chạy);
  - `Lcs` (CUSUM của p_k/100 − 0,5);
  - `CK` (cổng M1k), C₀.₅+L2.

  Mục đích: kiểm cơ chế, không phải đề xuất.
- Mệnh đề 1 rút thành nhận xét: đảm bảo ở 4.5 áp cho mọi thống kê có cổng cố định trước (E10/X7).
- 5.5 Mô hình chi phí: giữ, rút gọn.

## 6 Thiết lập (~1.400 chữ)

- 6.1 Dữ liệu: giữ Bảng dữ liệu.
  - Thêm: 91% run F⁺ và 83% số bước thuộc TB.
  - Thêm: 33,9% run S có bước `incorrect`.
  - Thêm: τ/T trung vị 0,40 (P); τ = T ở 1,8%.
- 6.2 Chia fold, hiệu chỉnh: giữ.
- 6.3 Ba mức bằng chứng:
  - [pre]: họ 5 so sánh, Holm, α = 0,1 xác nhận;
  - [post-fixed]: P1 = (C₀.₅ − M1k, L − M1k, C₀.₅ − Gt, C₀.₅ − Grand̄), P2 = (Lm − L, Lcs − L), Holm trong họ, cách đọc chốt trước (nêu quy tắc đọc);
  - [desc]: còn lại.
  - Phát biểu H₀ của sign-flip test (M15).
  - SD theo seed 0,003–0,031 (P).
- 6.4 Chấm lại:
  - 25% số run mỗi tầng scaffold × quần thể, xáo bằng `Random(0)`;
  - cùng cấu hình; 561 run, 23.463 bước so được; 1,47 USD;
  - một `system_fingerprint`; lần đầu không ghi nên không so được.
- 6.5 Tái lập:
  - sửa A10 (4 prompt bị từ chối; 57 bước sau không gửi);
  - 92.825 là số phản hồi thành công;
  - bước bị từ chối đếm là lời gọi (61);
  - độ trễ gồm thời gian chờ retry;
  - A11–A13: bỏ khung giờ không truy được, bỏ "16 GB" nếu không có nguồn, "200 concurrent" ghi là `conc` trong params.

## 7 Kết quả (~2.900 chữ)

### 7.1 RQ1: LLM so với bộ dò rẻ

- **Bảng chính** (tables.py `main`, E): M1, M1k, B0, L, L2, C₀.₅ ở hai mức α.
- **Bảng kiểm định** (tables.py `tests`, E + P): [pre] và P1, P2.
- **Claim:**
  - L hơn M1 (0,052, Holm 0,013) [pre];
  - L ngang M1k ở α = 0,1 (−0,002 [−0,040; 0,036]) và thua ở α = 0,05 (−0,080 [−0,110; −0,051], Holm 4·10⁻⁵) [post-fixed];
  - C₀.₅ − M1k = 0,040 [0,001; 0,078], Holm 0,084: chưa chứng minh được, không phải "không khác biệt".
- **PFA khác nhau:** M1 0,072, M1k 0,070, L 0,095 (E).
  - Oracle khớp PFA theo ô [desc] (P `oracle_exact`).
  - Nội suy ở PFA gộp (S `oracle_matched`): ở β = 0,05, L dưới M1 (−0,025) và M1k (−0,065); C₀.₅ trên M1k 0,018.

### 7.2 RQ2: Cổng

- **Bảng đối chứng** (tables.py `controls`) và **Hình 1** (P `frontier`).
- **Claim:**
  - C₀.₅ − L = 0,042 [pre];
  - cổng ngẫu nhiên 0,343/0,188 với 7,1 lời gọi;
  - C₀.₅ − Grand̄ = 0,027 (Holm 0,030), 0,023 ở α = 0,05 (Holm 0,0024) [post-fixed]; chỉ dương trên OpenHands, âm trên Terminus2 (P `p1_scaffold`).
- **Cổng thời gian:**
  - C₀.₅ − Gt = 0,067 (Holm 9,6·10⁻⁴) [post-fixed];
  - nhưng Gt suy biến trên mini-SWE-agent: mở 4,5% bước run S; 86% báo động ở bước 34 (S);
  - trên Terminus2, Gt thắng (−0,074; −0,043) dù mở ít bước hơn (34,9% so với 41,0%, S).
- Ở α = 0,05, phát hiện của cổng ngẫu nhiên giảm khi q tăng, từ 0,201 ở q = 0,1 xuống 0,148 ở q = 0,75 (P `frontier`).
- **Biến thể [desc]:** CK 0,383/0,237 với 3,2 lời gọi; C₀.₅+L2 0,376/0,243.
- **Chi phí** (E): C₀.₅ 7,7 lời gọi, 0,0010 USD / run S so với L 29,4 lời gọi, 0,0019 USD. Chênh khoảng 0,0009 USD, nên chi phí không phải ràng buộc chính ở giá này.

### 7.3 RQ3a: Độ phân giải thang điểm

- **Claim** (E `profile`, `threshold`, `ceiling`):
  - 0,120 run S có bước 100;
  - ngưỡng của L ở 100 trong 84/100 ô (α = 0,1) và 85/100 (α = 0,05, còn 15 ô +∞);
  - mọi thống kê giảm tỷ lệ này đều giảm số ô ở trần.
- **P2** [post-fixed]: Lm − L = 0,054/0,062; Lcs − L = 0,099/0,092; Holm < 10⁻⁴. Cách đọc "phù hợp với": Lm và Lcs còn thêm thông tin xếp hạng.
- **Phân bố điểm:** khi chấm lại, 66,0% số bước là 0 và 15,5% là 100 (R); 46 giá trị khác nhau.
- Lcs ở α = 0,05 là 0,231, dưới C₀.₅+L2 0,243. Lcs không phải detector đề xuất.

### 7.4 RQ3b: Độ ổn định của bộ chấm

- **Bảng chấm lại** (tables.py `retest`, R):
  - R1 0,845 [0,827; 0,863]; Spearman 0,892; κ(100) 0,827;
  - điểm tăng 7,72%, giảm 7,78%;
  - run S chạm 100: 0,105 → 0,147; 15 so với 2; McNemar p = 0,0023 [post hoc];
  - đổi kết cục: run S 0,005–0,033, run F⁺ 0,028–0,074;
  - PFA theo run của L 0,070 → 0,084 (α = 0,1).
- **Cách đọc:** "consistent with a between-session shift". Replay chỉ gần đúng.

### 7.5 RQ4: Ở đâu monitor làm được và thất bại [desc]

- **Họ task** (tables.py `family`, P `subgroup`):
  - trên SWE, phát hiện ≤ 0,10 và gần PFA trên run S (L 0,096 so với 0,095);
  - trên TB, PFA của M1 0,169, của L 0,097: ngưỡng theo scaffold dồn PFA về TB.
- **Scaffold:** OpenHands mạnh nhất (P `p1_scaffold`, E per-scaffold); S3.
- **Lỗi tự sửa** (P `labels`, S `labels_strat`):
  - PFA theo run trên run S có `incorrect` so với không có: C₀.₅ 0,175/0,063, L 0,136/0,060 (α = 0,1);
  - sau phân tầng theo độ dài: L 0,073 [0,038; 0,109], C₀.₅ 0,108; M1 0,028 [−0,017; 0,071];
  - B0 còn 0,040.
- **Vị trí báo động** (P `timing`):
  - tỷ lệ phát hiện rơi vào 3 bước cuối: L 0,269, C₀.₅ 0,244, so với M1 0,118, M1k 0,129, B0 0,115 (α = 0,1);
  - phần bước còn lại sau báo động đúng: 0,122 (C₀.₅) so với 0,559 nếu báo đúng tại onset.
- **Định tính** (`docs/2026-11-03-post-review/qualitative.md`): 8/10 báo động giả rơi vào run có lỗi được sửa; 6/10 lần bỏ sót có p = 0 ở mọi bước. Một người mã hóa (Claude), chỉ mô tả.

## 8 Thảo luận (~1.000 chữ)

- 8.1 **Đối chứng có đồng hồ là bắt buộc.** LLM thấy prefix nên biết độ dài; so với bộ dò không đồng hồ thì phóng đại lợi ích.
- 8.2 **Cổng: tiết kiệm lời gọi, chưa phải bộ chọn bước.**
  - Lợi ích chủ yếu từ việc giảm số bước được hỏi.
  - Chọn bước có giá trị trên OpenHands, nhưng thua bước muộn trên Terminus2.
  - Chi phí không phải ràng buộc chính ở giá DeepSeek; độ trễ và số lời gọi mới là.
- 8.3 **Thang điểm và trần.** Ngưỡng ở trần khiến detector bỏ qua một phần ngẫu nhiên của các phán quyết "100%". Đề xuất báo cáo tỷ lệ run S chạm đỉnh thang. Điểm liên tục chưa làm.
- 8.4 **Bộ chấm phải dừng.**
  - Đảm bảo cần khả hoán đổi giữa hiệu chỉnh và triển khai.
  - Chấm lại cho thấy lệch giữa hai phiên, PFA dịch.
  - Đề xuất: ghi snapshot và fingerprint; hiệu chỉnh lại theo phiên; đo độ lặp lại trước khi triển khai.
- 8.5 **Ý nghĩa thực tế:**
  - bỏ sót hơn nửa số run lỗi;
  - phát hiện muộn;
  - task SWE khó;
  - hành động rẻ (hỏi lại, đánh dấu) thay vì dừng run.

## 9 Đe dọa (~650 chữ)

- **Nội tại:**
  - fold test đã mở;
  - P1/P2 hậu nghiệm;
  - γ*, k₀ chọn trên pilot nằm trong dữ liệu đánh giá;
  - replay dựa trên một lần chấm, giờ đã đo được R1 = 0,845;
  - rò rỉ W_k của run fold train ở phép kiểm γ theo split (M4).
- **Cấu trúc:**
  - τ khác t_err;
  - "default to incorrect" của CodeTracer;
  - F⁰ không chấm;
  - endpoint không phạt trễ.
- **Ngoại tại:**
  - một dataset, một LLM, một prompt;
  - SWE-agent 15 run F⁺;
  - 394 run cùng nhà cung cấp (mô tả, S `subgroup`: PFA của L thấp hơn trên DeepSeek-V3.2, CI chồng nhau);
  - nhiễm dữ liệu.
- **Kết luận thống kê:**
  - CI giữ ngưỡng cố định; bootstrap tính lại calibration cho CI rộng hơn nhưng công cụ chưa kiểm chứng (S3);
  - không độc lập giữa các split;
  - một lần chấm cho điểm của run chính.

## 10 Kết luận (~250 chữ)

Ba câu tóm tắt RQ1–RQ3, một câu RQ4, hướng tiếp:
- điểm liên tục;
- LLM thứ hai;
- xác nhận M1k làm tầng một, `Lcs`, C₀.₅+L2 trên dữ liệu mới;
- hiệu chỉnh theo phiên.

## Tài liệu bổ sung

- **S1:** giữ; thêm T9 dạng UNVERIFIED.
- **S2:**
  - chi tiết M1 chuyển từ §5.1;
  - định nghĩa Gt, Grand̄, Lm, Lcs, CK;
  - quy tắc k₀ và k₀ theo scaffold (S `gt_scaffold`: 25/29/72/13);
  - thủ tục chấm lại;
  - họ P1/P2 và cách đọc;
  - pilot.
- **S3:**
  - giữ S3.1–S3.8;
  - thêm PFA kỳ vọng theo ô (P `pfa_expected`);
  - P1 theo scaffold và tỷ lệ mở (P, S);
  - đường cổng ngẫu nhiên theo q;
  - oracle khớp PFA theo ô và nội suy (P, S);
  - bootstrap tính lại calibration, kèm cảnh báo (P `recal`, S `recal_shift`);
  - SWE/TB và backbone (P, S);
  - nhãn phân tầng (S);
  - vị trí báo động (P);
  - chấm lại đầy đủ (R);
  - định tính tóm tắt.
- **S4:** prompt (giữ).

## Sửa sau checkpoint (2026-11-03; review ở `review.md` §1). Phần này thắng các mục trên nếu mâu thuẫn

1. **RQ2 theo từng mức α.**
   - Cách đọc định trước của Q-gate là "có" (C₀.₅ − Grand̄ và C₀.₅ − Gt đều dương, Holm < 0,05 ở α = 0,1); nêu điều này trước.
   - Ở α = 0,1, phần lớn lợi của C₀.₅ so với L (0,042) đến từ việc chọn bước: Grand̄ − L = 0,015 (tính trước khi làm tròn; checkpoint ghi 0,016), C₀.₅ − Grand̄ = 0,027.
   - Ở α = 0,05, phần lớn đến từ việc gọi ít bước: Grand̄ − L = 0,048 trên tổng 0,072.
2. **Theo scaffold, C₀.₅ − Grand̄** [desc]: CI loại 0 nghiêng về cổng M1 trên OpenHands (cả hai α) và SWE-agent ở α = 0,05 (+0,169 [0,014; 0,347], 15 run); nghiêng về cổng ngẫu nhiên trên Terminus2 (cả hai α) và mini-SWE-agent ở α = 0,05.
3. **Q-robust vào §7.1 bài chính**, dùng nhất quán:
   - bootstrap tính lại calibration (định trước trong plan Bậc 2, độ phủ chưa kiểm chứng) cho CI chứa 0 với L − M1 ở α = 0,1 ([−0,027; 0,114]) và L − M1k ở α = 0,05 ([−0,113; 0,009]); không chứa 0 với C₀.₅ − M1 ở α = 0,1 ([0,030; 0,151]);
   - tóm tắt in cả L − M1 = −0,051 (Holm 0,0047) ở α = 0,05.
4. **Định vị:**
   - tóm tắt và §1 nói rõ các kết luận trung tâm là thăm dò (chốt trước phân tích, không đăng ký trước);
   - M1k là biến thể rẻ mạnh nhất của nghiên cứu trước, chọn vì vậy;
   - "giới hạn trần" thuộc về thống kê lấy max của một thang điểm nguyên bão hòa, không phải mọi LLM monitor; `Lcs` cho thấy nó không cố hữu;
   - phạm vi một LLM, một prompt, một dataset nêu ngay trong tóm tắt.
5. **SWE trùng với GPT-5:** mọi run SWE là GPT-5 (459 S, 90 F⁺), nên kết luận về SWE chỉ cho run GPT-5.
6. **§7.1 nói về PFA dồn theo họ task:**
   - trên TB, L phát hiện 0,350 ở PFA 0,097, còn M1k 0,356 ở PFA 0,167;
   - trên SWE, PFA của L 0,095 so với M1k 0,021;
   - dùng "no detectable difference", không dùng "ngang"/"equivalent".
7. **RQ3b chừng mực:**
   - lệch giữa phiên đe dọa việc chuyển sang triển khai. Hiệu chỉnh và kiểm tra trong run chính dùng cùng một lượt chấm, nhưng thời điểm lượt chấm chính không truy được (điểm pilot nối từ lần chạy trước), nên cũng không khẳng định được một phiên duy nhất;
   - McNemar ghi là hậu nghiệm;
   - PFA của L 0,070 → 0,084 (vẫn dưới α), của C₀.₅ không đổi (0,088 → 0,086);
   - biến thiên của bộ chấm không có trong CI nào: 6,5% kết cục F⁺ của L đổi khi chấm lại, lớn hơn một số |Δ|;
   - R1 chỉ trên bước có điểm > 0: 0,583 [0,544; 0,623], 8.717 bước, 407 run (run `cascade-extra`).
8. **Báo động muộn (run `cascade-extra`, hậu nghiệm, mô tả):**
   - không tính báo động ở 3 bước cuối, ở α = 0,1: L 0,240 so với M1 0,243 (Δ −0,004 [−0,036; 0,030]) và M1k 0,287 (Δ −0,047 [−0,081; −0,014]); C₀.₅ 0,279, hơn M1 0,036 [0,004; 0,069], so với M1k −0,008 [−0,041; 0,026];
   - ở α = 0,05 mọi detector LLM thấp hơn M1 và M1k;
   - 7,5% run F⁺ có τ trong 3 bước cuối.
   - Vào RQ1 (đoạn cuối) và RQ4.
9. **Minor:**
   - chi phí chấm lại: ước theo usage 1,49 USD (số dư giảm 1,47);
   - tính đơn điệu của số ô ở trần chỉ so với L;
   - Gt trên Terminus2 ở α = 0,1 có PFA 0,114 so với 0,096 của C₀.₅;
   - 0,559 lấy từ E `saved`;
   - bảng nhãn ghi "run-level";
   - bỏ câu "latency và số lời gọi mới là ràng buộc";
   - "LLM thấy prefix nên biết độ dài" là lý do thiết kế, không phải phát hiện;
   - §4.5 dùng ký hiệu của bài, nêu rằng đẳng thức nhờ phá hòa bằng U;
   - đóng góp 1 viết "split-conformal calibration targeting a marginal guarantee";
   - điều khoản phát hành điểm (CodeTraceBench, DeepSeek) ghi vào việc còn mở cho user.
