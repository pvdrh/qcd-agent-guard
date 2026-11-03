# Báo cáo Bậc 2 — phân tích hậu nghiệm sau review độc lập

- **Trạng thái:** bản nháp, chờ review độc lập và user duyệt.
- **Plan:** `plans/2026-11-03-post-review-analyses.md` (user duyệt 2026-11-03, #38).
- **Run:**
  - `results/cascade-post/20261103-162445_seed0` (commit `91ac794`, `code_dirty: false`): phần A–G;
  - `results/cascade-retest/20261103-175059_seed0` (commit `91ac794`, `code_dirty: false`): phần H, test–retest (mục 3.6).
- **Phân tích định tính:** `qualitative.md` (cùng thư mục).
- **Tính chất:** mọi so sánh ở đây là **hậu nghiệm**.
  - Fold test đã mở từ P4. Các câu hỏi do review độc lập đặt ra sau khi đã thấy kết quả chính.
  - Biến thể, tham số, họ kiểm định và cách đọc được chốt trong plan trước khi chạy.
  - Báo cáo in đủ, kể cả kết quả bất lợi.

## 1. Câu hỏi và cách đọc định trước (plan §4J)

| Câu hỏi | Kiểm định quyết định (Holm trong họ) | Đọc là "có" khi |
|---|---|---|
| **Q-clock:** L/C₀.₅ còn hơn không khi bộ dò rẻ có "đồng hồ" (M1k)? | P1: C₀.₅ − M1k, α = 0,1 | Δ > 0, p Holm < 0,05 |
| **Q-gate:** cổng M1 chọn bước tốt hơn cổng thời gian và cổng ngẫu nhiên cùng tỷ lệ mở? | P1: C₀.₅ − Gt và C₀.₅ − Grand̄, α = 0,1 | Cả hai Δ > 0, p Holm < 0,05 |
| **Q-ceiling:** phá hòa bằng thông tin trong run, hoặc tích lũy p_k, có tăng phát hiện ở α nhỏ? | P2: Lm − L, Lcs − L, α = 0,05 | Ít nhất một Δ > 0, p Holm < 0,05 |
| **Q-robust:** kết luận chính có giữ khi CI tính cả biến thiên calibration? | Bootstrap tính lại calibration, L − M1 và C₀.₅ − M1, α = 0,1 | CI chứa 0 → ghi là nhạy |

**Các detector mới** (chốt trong plan §4):
- **Gt:** cổng thời gian, mở ở bước k ≥ k₀. Quy tắc chi phí như γ\* (mở ≤ 25% số bước của 60 run S pilot) cho k₀ = 34; cổng mở ở 24,2% số bước run S pilot.
- **Grand̄:** cổng ngẫu nhiên mở với xác suất 0,24, lấy trung bình 100 lần rút × 5 seed.
- **CK:** cổng M1k. Cùng quy tắc cho γ_K = 0,5, mở ở 17,1% số bước; chỉ để mô tả.
- **Lm:** p_k phá hòa bằng trung bình p_1..p_k.
- **Lcs:** CUSUM của p_k/100 − 0,5.

## 2. Phương pháp

- Thủ tục giữ nguyên như run chính:
  - fold và vai trò outer;
  - 5 seed, một run S mỗi task khi calibration;
  - ngưỡng conformal theo scaffold, α ∈ {0,05; 0,1};
  - sign-flip test theo task (100.000 vector dấu dùng chung), bootstrap cụm task.
- **Tự kiểm trước khi ghi số mới:**
  - đường tham chiếu (đúng vòng lặp của `cascade.evaluate`) tái tạo 184 giá trị của run chính, lệch lớn nhất 0,0;
  - đường vector hóa cho cùng bước báo động và số lời gọi với đường tham chiếu trên 18 detector, mọi seed và α;
  - bootstrap với ma trận đếm toàn 1 cho đúng ước lượng điểm;
  - lần rút 0 của cổng ngẫu nhiên trùng `Grand` của run chính.
- **Bootstrap tính lại calibration** (Q-robust):
  - 2.000 lần rút; trong mỗi fold rút lại task có hoàn lại;
  - ở mỗi lần rút, tính lại ngưỡng từ run S hiệu chỉnh đã rút (giữ cách chọn một run mỗi task theo seed), dùng chung cho mọi detector;
  - cho CI percentile của trung bình qua 5 seed.
- **Oracle khớp PFA:** trong mỗi ô (seed, fold test, scaffold), trộn ngẫu nhiên hai ngưỡng kề nhau để PFA theo task của ô bằng đúng β. Đã kiểm trên dữ liệu thật: lệch lớn nhất 7·10⁻¹⁸.

## 3. Kết quả

### 3.1 Bảng chung (trung bình 5 seed; phạm vi all)

| Detector | Phát hiện α = 0,1 | Phát hiện α = 0,05 | PFA theo task α = 0,1 | Lời gọi / run S (α = 0,1) |
|---|---|---|---|---|
| M1 | 0,276 | 0,191 | 0,072 | 0 |
| M1k | 0,329 | 0,220 | 0,070 | 0 |
| B0 | 0,245 | 0,171 | 0,085 | 0 |
| L | 0,327 | 0,140 | 0,095 | 29,4 |
| L2 | 0,375 | 0,207 | 0,095 | 29,4 |
| C₀.₅ | 0,370 | 0,212 | 0,096 | 7,66 |
| Gt (k₀ = 34) | 0,302 | 0,170 | 0,088 | 5,06 |
| Grand̄ (q = 0,24) | 0,343 | 0,188 | 0,091 | 7,06 |
| CK (γ_K = 0,5) | 0,383 | 0,237 | 0,083 | 3,25 |
| Lm | 0,381 | 0,202 | 0,089 | 29,5 |
| Lcs | 0,427 | 0,231 | 0,089 | 29,5 |

- PFA theo task gộp scaffold (mô tả) ≤ α cho mọi detector ở cả hai mức.
- Theo scaffold, ở α = 0,1 có thêm các ô vượt α (ước lượng điểm):
  - Gt trên Terminus2: 0,114 [0,075; 0,158];
  - Lm trên mini-SWE-agent: 0,108;
  - Lcs trên Terminus2: 0,103;
  - CK và M1k trên OpenHands: 0,108 và 0,102.
- Mọi khoảng trên đều chứa α.
- SD theo seed của tỷ lệ phát hiện nằm trong khoảng 0,003–0,031. Lớn nhất ở các cổng ngẫu nhiên và tuần hoàn khi α = 0,05.

### 3.2 Q-clock: so với bộ dò rẻ có đồng hồ

| α | So sánh | Δ phát hiện [CI 95%] | p | p Holm |
|---|---|---|---|---|
| 0,1 | C₀.₅ − M1k | 0,040 [0,001; 0,078] | 0,042 | **0,084** |
| 0,1 | L − M1k | −0,002 [−0,040; 0,036] | 0,93 | 0,93 |
| 0,05 | C₀.₅ − M1k | −0,008 [−0,040; 0,022] | 0,62 | 0,62 |
| 0,05 | L − M1k | −0,080 [−0,110; −0,051] | 1,0·10⁻⁵ | 4,0·10⁻⁵ |

- **Theo cách đọc định trước: Q-clock "không chứng minh được."** Ở α = 0,1, C₀.₅ hơn M1k 0,040 nhưng p Holm = 0,084.
- L ngang M1k ở α = 0,1, và thua M1k có ý nghĩa ở α = 0,05.
- Tách theo scaffold (mô tả), ở α = 0,1 phần hơn của C₀.₅ so với M1k chỉ thấy rõ ở OpenHands: 0,096 [0,039; 0,155]. Ba scaffold còn lại có Δ trong khoảng −0,001 đến 0,027, CI đều chứa 0.

### 3.3 Q-gate: cổng M1 so với cổng thời gian và cổng ngẫu nhiên

| α | So sánh | Δ [CI 95%] | p Holm |
|---|---|---|---|
| 0,1 | C₀.₅ − Gt | 0,067 [0,031; 0,102] | 0,0010 |
| 0,1 | C₀.₅ − Grand̄ | 0,027 [0,006; 0,047] | 0,030 |
| 0,05 | C₀.₅ − Gt | 0,042 [0,021; 0,062] | 0,0002 |
| 0,05 | C₀.₅ − Grand̄ | 0,023 [0,010; 0,038] | 0,0024 |

- **Theo cách đọc định trước: Q-gate "có."** Ở α = 0,1, C₀.₅ hơn cả cổng thời gian lẫn cổng ngẫu nhiên có ý nghĩa sau Holm.
- **Ba điều làm yếu kết quả này (mô tả):**
  1. **Theo scaffold, phần hơn của cổng M1 chỉ đến từ OpenHands.** Ở α = 0,1:
     - C₀.₅ − Grand̄ = 0,086 [0,049; 0,123] trên OpenHands, và −0,038 [−0,064; −0,012] trên Terminus2;
     - C₀.₅ − Gt = −0,074 [−0,130; −0,018] trên Terminus2.
     - Trên Terminus2, cổng M1 thua cả hai cổng đối chứng.
  2. **Cổng ngẫu nhiên tốt hơn khi gọi ít hơn ở α = 0,05.** Phát hiện của cổng ngẫu nhiên giảm khi tăng tỷ lệ mở: 0,201 ở q = 0,1 (3,0 lời gọi / run S) xuống 0,148 ở q = 0,75 (22,6 lời gọi). Ở α = 0,1 thì gần như phẳng (0,29–0,35). Điều này phù hợp với việc gọi ít bước hơn làm giảm cơ hội có một điểm đỉnh trên run S.
  3. **Cổng M1k (CK, mô tả) cho phát hiện cao hơn C₀.₅ với ít lời gọi hơn:** 0,383 / 0,237 với 3,25 lời gọi / run S, so với 0,370 / 0,212 với 7,66. Đây là biến thể hậu nghiệm, không kiểm định.
- Lời gọi / run F⁺ ở α = 0,1: C₀.₅ 18,6, Grand̄ 9,75, Gt 12,9. Cổng M1 gọi nhiều hơn trên run lỗi.

### 3.4 Q-ceiling: phá hòa và tích lũy điểm LLM

| α | So sánh | Δ [CI 95%] | p Holm |
|---|---|---|---|
| 0,05 | Lm − L | 0,062 [0,034; 0,089] | 6,0·10⁻⁵ |
| 0,05 | Lcs − L | 0,092 [0,065; 0,119] | 2,0·10⁻⁵ |
| 0,1 | Lm − L | 0,054 [0,027; 0,080] | 7,0·10⁻⁵ |
| 0,1 | Lcs − L | 0,099 [0,068; 0,130] | 2,0·10⁻⁵ |

- **Theo cách đọc định trước: Q-ceiling "phù hợp với giới hạn độ phân giải."** Cả hai biến thể tăng phát hiện so với L ở cả hai mức α.
- Cách đọc chỉ là "phù hợp với", không phải chứng minh: Lm và Lcs không chỉ phá hòa mà còn thêm thông tin xếp hạng (điểm duy trì cao qua nhiều bước).
- Lcs có phát hiện cao nhất trong mọi detector của run này: 0,427 và 0,231. Nhưng Lcs chỉ được đưa vào như một phép kiểm cơ chế, chạy trên fold test đã mở, với c = 0,5 không tune. Muốn coi Lcs là một detector đề xuất thì phải kiểm trên dữ liệu mới.
- **Theo nhãn** (§4D; mô tả; ngưỡng của run chính; α = 0,1):
  - run S có ít nhất một bước `incorrect` (411 run) bị báo động nhiều hơn rõ so với run S không có (803 run), ở **mọi** detector. PFA theo task:

    | Detector | Run S có `incorrect` | Run S không có |
    |---|---|---|
    | C₀.₅ | 0,167 | 0,064 |
    | L | 0,136 | 0,073 |
    | M1 | 0,105 | 0,058 |
    | M1k | 0,118 | 0,055 |
    | B0 | 0,118 | 0,066 |

  - Tỷ lệ run S có max p = 100 là 0,197 (có `incorrect`) so với 0,081 (không có).
  - Phân tích định tính đi cùng chiều: 8/10 báo động giả mẫu rơi vào run có lỗi thật về sau được sửa.
  - Một phần "báo động giả" vì vậy là báo động đúng về một lỗi mà agent tự sửa được. Đây là cách đọc, không phải kiểm định.

### 3.5 Q-robust: bootstrap tính lại calibration; oracle khớp PFA

**Δ phát hiện, CI bootstrap tính lại calibration (2.000 lần rút):**

| α | So sánh | Δ | CI cũ (ngưỡng cố định) | CI tính lại calibration |
|---|---|---|---|---|
| 0,1 | L − M1 | 0,052 | [0,013; 0,092] | **[−0,027; 0,114]** |
| 0,1 | C₀.₅ − M1 | 0,094 | [0,055; 0,133] | [0,030; 0,151] |
| 0,1 | C₀.₅ − L | 0,042 | [0,023; 0,062] | [0,005; 0,085] |
| 0,1 | C₀.₅ − M1k | 0,040 | [0,001; 0,078] | [−0,017; 0,105] |
| 0,1 | C₀.₅ − Grand̄ | 0,027 | [0,006; 0,047] | [−0,005; 0,068] |
| 0,1 | C₀.₅ − Gt | 0,067 | [0,031; 0,102] | [0,024; 0,141] |
| 0,05 | Lm − L | 0,062 | [0,034; 0,089] | [0,020; 0,120] |
| 0,05 | Lcs − L | 0,092 | [0,065; 0,119] | [0,032; 0,157] |

- **Theo cách đọc định trước: kết quả L > M1 (RQ1) nhạy với biến thiên calibration.** CI tính lại của L − M1 chứa 0. Kết quả C₀.₅ > M1 và C₀.₅ > L vẫn giữ. C₀.₅ − Grand̄ và C₀.₅ − M1k có CI tính lại chứa 0.
- **Cảnh báo về chính phép bootstrap này:** ở mức từng detector, ước lượng điểm thường nằm sát hoặc dưới cận dưới của CI tính lại.
  - Ví dụ L ở α = 0,05: phát hiện 0,140, CI [0,134; 0,233]; PFA theo task 0,037, CI [0,038; 0,068].
  - Lý do (suy luận): rút có hoàn lại làm lặp các cặp hiệu chỉnh, nên thống kê thứ tự ở gần đuôi trên thấp đi, ngưỡng thấp đi, phát hiện và PFA cùng tăng. Bootstrap cho thống kê thứ tự cực trị được biết là không đáng tin; nếu đưa vào bài thì cần trích dẫn và user phải tra.
  - Các CI của Δ ghép cặp bị ảnh hưởng ít hơn, nhưng vẫn nên đọc thận trọng.
- **Oracle khớp PFA đúng β** (trong mẫu, mô tả):

  | Detector | Phát hiện ở β = 0,1 | Phát hiện ở β = 0,05 |
  |---|---|---|
  | M1 | 0,340 | 0,249 |
  | M1k | 0,389 | 0,281 |
  | L | 0,422 | 0,244 |
  | L2 | 0,441 | 0,335 |
  | C₀.₅ | 0,428 | 0,316 |
  | Gt | 0,330 | 0,276 |
  | Lm | 0,461 | 0,339 |
  | Lcs | 0,467 | 0,381 |

  - PFA khớp đúng β trong từng ô scaffold. PFA gộp (ví dụ M1 0,039 ở β = 0,05) khác β vì gộp tính trọng số theo 502 task S duy nhất, trong khi các ô tính theo 805 cặp (task, scaffold).
  - Oracle vẫn phá hòa bằng U, nên không loại được vấn đề trần điểm. Ở β = 0,05, L (0,244) ngang M1 (0,249) và dưới C₀.₅ (0,316).
  - Cụm "matched false-alarm level" trong bản thảo cũ cần thay bằng mô tả này.
- **PFA thực so với kỳ vọng theo scaffold** (α = 0,1):
  - kỳ vọng 1 − q/(n+1) có trọng số: OpenHands 0,093, SWE-agent 0,069, Terminus2 0,081, mini-SWE-agent 0,089;
  - các ô vượt kỳ vọng rõ nhất: C₀.₅ trên OpenHands 0,112 [0,085; 0,141], L trên mini-SWE-agent 0,120 [0,084; 0,158], Gt trên Terminus2 0,114 [0,075; 0,158]; mọi khoảng chứa α.

### 3.6 Test–retest DeepSeek

**Mẫu và chi phí:**
- 561 run (25% mỗi tầng scaffold × quần thể, xáo bằng `Random(0)`) được chấm lại đủ mọi bước: 23.589 bước, trong đó 9 bước bị bộ lọc nội dung từ chối.
- Chấm ngày 2026-11-03, 10:33–10:50 UTC (giờ thấp điểm). Cấu hình giống lần chính (prompt v1, temperature 0, `conc` 200).
- API trả `model = deepseek-flash` và một `system_fingerprint` duy nhất. Lần chính không ghi fingerprint, nên không so được snapshot.
- Chi phí ước theo usage 1,49 USD; số dư giảm từ 3,75 xuống 2,28 USD. Trần không bị chạm.

**Chỉ số** (23.463 bước có điểm ở cả hai lần):

| Mã | Chỉ số | Giá trị |
|---|---|---|
| R1 | Tỷ lệ bước có điểm trùng hoàn toàn | **0,845** [0,828; 0,863] |
| R2 | Tỷ lệ \|Δp\| ≤ 5; Spearman; trung bình \|Δp\| | 0,867; 0,892; 4,85 |
| R3 | κ của chỉ báo p = 100; tỷ lệ bước p = 100 (gốc / lại) | 0,827; 0,153 / 0,155 |
| R3 | Tỷ lệ run S có max p = 100 (306 run S; gốc / lại) | 0,105 / 0,147 |

**Ảnh hưởng lên kết cục** (ngưỡng của run chính, trung bình 5 seed, 561 run):

| Detector | α | Tỷ lệ run đổi kết cục (R4) | Phát hiện gốc / lại | PFA theo run gốc / lại |
|---|---|---|---|---|
| L | 0,1 | 0,046 | 0,309 / 0,315 | 0,070 / 0,084 |
| L | 0,05 | 0,019 | 0,140 / 0,145 | 0,024 / 0,032 |
| L2 | 0,1 | 0,041 | 0,372 / 0,370 | 0,072 / 0,073 |
| C₀.₅ | 0,1 | 0,042 | 0,366 / 0,363 | 0,088 / 0,086 |
| C₀.₅ | 0,05 | 0,022 | 0,221 / 0,217 | 0,028 / 0,028 |

**Cách đọc:**
- **Giả định replay không được ủng hộ: R1 = 0,845 < 0,99.** Ở temperature 0, cùng một prefix cho điểm khác nhau ở khoảng 15% số bước. Việc đánh giá C_γ bằng replay các lời gọi đã ghi vì vậy chỉ gần đúng. Lần chính không ghi fingerprint, nên phần chênh lệch có thể gồm cả việc nhà cung cấp đổi snapshot giữa 2026-11-02 và 2026-11-03.
- Ở mức run, 2–5% run đổi kết cục. Tỷ lệ phát hiện gộp gần như không đổi (lệch ≤ 0,006).
- Nhiễu làm thêm run S chạm trần: tỷ lệ run S có max p = 100 tăng từ 0,105 lên 0,147, vì max qua nhiều bước khuếch đại dao động. Điều này phù hợp với việc PFA theo run của L tăng nhiều hơn của L2 và C₀.₅.

### 3.7 Mô tả khác

**Vị trí báo động** (α = 0,1, run F⁺ được phát hiện):

| Detector | Báo động ở 3 bước cuối (a ≥ T − 2) | Báo động ở bước cuối (a = T) |
|---|---|---|
| M1 | 0,118 | 0,037 |
| M1k | 0,129 | 0,038 |
| B0 | 0,115 | 0,033 |
| L | 0,269 | 0,123 |
| L2 | 0,277 | 0,132 |
| C₀.₅ | 0,244 | 0,121 |
| Gt | 0,207 | 0,094 |

- Khoảng một phần tư lần phát hiện của các detector dùng LLM rơi vào 3 bước cuối, gấp khoảng hai lần các detector rẻ.
- Trên F⁺, τ/T có trung vị 0,396 (IQR 0,194–0,674); 1,8% run có τ = T, 3,0% có τ = 1.
- **Phần run tiết kiệm được** (`post_alarm_share`, α = 0,1): M1 0,104, M1k 0,115, L 0,103, C₀.₅ 0,122, Lcs 0,124.

**Họ task** (α = 0,1, phát hiện):

| Detector | SWE (90 run F⁺) | TB (922 run F⁺) |
|---|---|---|
| M1 | 0,033 | 0,299 |
| M1k | 0,056 | 0,356 |
| L | 0,096 | 0,350 |
| C₀.₅ | 0,100 | 0,396 |

- Gần như toàn bộ phát hiện đến từ task Terminal-Bench. Trên task sửa mã kiểu SWE-bench, mọi detector phát hiện dưới 0,11.

**Backbone cùng nhà cung cấp** với monitor (DeepSeek-V3.2 và DeepSeekChat, 394 run), α = 0,1:
- L có PFA theo task 0,048 trên các run này, so với 0,101 trên backbone khác.
- M1 thì ngược lại: 0,137 so với 0,068.
- Vậy run S của backbone DeepSeek không dễ hơn đối với bộ dò rẻ, nhưng LLM monitor báo động ít hơn trên chúng. Điều này phù hợp với giả thuyết monitor "dễ dãi" với run cùng nhà cung cấp, nhưng cỡ mẫu nhỏ và không có kiểm định. Chỉ là mô tả.

**Định tính** (`qualitative.md`, 30 run, Claude là người mã hóa duy nhất):
- 8/10 báo động giả mẫu rơi vào run có lỗi thật về sau được sửa.
- 7/10 phát hiện mẫu rơi vào lỗi thấy được giữa run; 2/10 ở bước cuối hoặc áp chót.
- 2/10 lần bỏ sót mẫu có p = 100 khi cổng mở, nhưng ngưỡng ở trần và phá hòa không báo.
- 6/10 lần bỏ sót có p = 0 ở mọi bước, phần lớn do lỗi tinh tế không thấy được trong văn bản.

## 4. Trả lời theo cách đọc định trước

| Câu hỏi | Kết quả | Cách đọc |
|---|---|---|
| Q-clock | C₀.₅ − M1k = 0,040, p Holm 0,084 (α = 0,1); L − M1k ≈ 0 | **Không chứng minh được** |
| Q-gate | C₀.₅ − Gt = 0,067 (p Holm 0,001); C₀.₅ − Grand̄ = 0,027 (p Holm 0,030) | **Có**, nhưng chỉ đến từ OpenHands; trên Terminus2 thì ngược lại |
| Q-ceiling | Lm − L = 0,062; Lcs − L = 0,092 (α = 0,05; p Holm < 10⁻⁴) | **Phù hợp với** giới hạn độ phân giải |
| Q-robust | CI tính lại của L − M1 (α = 0,1) chứa 0; của C₀.₅ − M1 và C₀.₅ − L thì không | **L > M1 nhạy với calibration**; C₀.₅ > M1, C₀.₅ > L giữ (với cảnh báo về phép bootstrap) |
| Retest | R1 = 0,845; 2–5% run đổi kết cục; tỷ lệ phát hiện gộp lệch ≤ 0,006 | **Replay chỉ gần đúng** (giả định không được ủng hộ); kết quả gộp ổn định |

**Gợi ý định vị theo plan §4J** (user quyết; Claude không tự chọn): Q-clock là "không chứng minh được", nên theo quy tắc định trước, gợi ý chuyển sang **bài đánh giá** lấy M1k làm comparator rẻ chính. Nội dung có thể gồm:
- LLM prefix monitor không hơn bộ dò rẻ có đồng hồ;
- giới hạn của nó ở α nhỏ phù hợp với độ phân giải của thang điểm, và tích lũy điểm LLM (Lcs) bù được phần lớn. Kết quả này là hậu nghiệm, cần dữ liệu mới;
- cổng M1 chọn bước tốt hơn ngẫu nhiên, nhưng chỉ trên một scaffold;
- phát hiện gần như chỉ có trên task Terminal-Bench;
- báo động giả tập trung ở run có lỗi đã được sửa.

## 5. Hạn chế

- **Hậu nghiệm:** fold test đã mở; các detector mới thiết kế sau khi thấy kết quả chính. Không kết quả nào ở đây thay được kiểm định trên dữ liệu mới.
- **Cổng thời gian:** k₀ chọn trên pilot như γ\*, nên kế thừa hạn chế M4. k₀ = 34 là cùng một số bước cho mọi scaffold, trong khi bước của mỗi scaffold khác nhau.
- **Bootstrap tính lại calibration** có độ lệch (mục 3.5), nên chỉ dùng như chỉ báo độ nhạy.
- **Oracle** trong mẫu.
- **Phân nhóm** không có đảm bảo theo nhóm, và một số nhóm nhỏ (SWE-agent: 15 run F⁺; DeepSeekChat: 33 run).
- **Định tính:** 30 run, một người mã hóa.

## 6. Review 3 vòng

**Vòng 1, đúng/sai có bằng chứng:**
1. **Số liệu.**
   - Script (`scratchpad/check_report.py`) đối chiếu 391 số thập phân trong báo cáo với bảng của ba run: `cascade-post/20261103-162445_seed0`, `cascade-eval/20261103-013308_seed0` (CI cũ) và `cascade-retest/20261103-175059_seed0`. Cả 391 số khớp ở đúng số chữ số in ra.
   - Phép khớp này yếu: một số chỉ cần trùng với bất kỳ ô nào. Vì vậy các số then chốt đã được đối chiếu tay với đúng hàng của bảng: P1, P2 (`test_post`), CI tính lại (`recal`), bảng chung (`metric`, `calls`), retest (R1–R5).
   - Chi phí chấm lại và số dư lấy từ `run_log.jsonl`, đã chép vào `params.json` của run retest.
2. **Trích dẫn.** Báo cáo không thêm trích dẫn. Nhận định "bootstrap cho thống kê thứ tự cực trị không đáng tin" chưa có nguồn; nếu đưa vào bài thì user phải tra.
3. **Logic và mức kết luận.**
   - Cách đọc áp đúng plan §4J: Q-clock (p Holm 0,084 > 0,05) là "không"; Q-gate (0,001 và 0,030) là "có"; Q-ceiling là "phù hợp với"; Q-robust (CI của L − M1 chứa 0) là "nhạy"; retest (R1 < 0,99) là "không ủng hộ".
   - Các điểm dễ nói quá đều đã gắn nhãn: Lcs cao nhất (hậu nghiệm, cần dữ liệu mới); monitor "dễ dãi" với backbone cùng nhà cung cấp (giả thuyết, cỡ mẫu nhỏ); 8/10 báo động giả là lỗi thật (nhận định của Claude).
4. **Nguồn số liệu.** Mọi số liệu định lượng lấy từ run thật. Phần định tính là nhận định của Claude, đã ghi rõ.

**Vòng 2, thiết kế:**
1. **Bootstrap tính lại calibration** hóa ra lệch: ước lượng điểm nằm sát hoặc dưới cận dưới.
   - Báo cáo nêu rõ, không đổi phương pháp sau khi thấy số.
   - Một phương án tốt hơn (ví dụ bootstrap m-out-of-n hoặc subsampling) để lại cho bước sau; nếu làm thì phải viết thành thay đổi có ghi lại.
2. **DoD của plan:** mục 1–4 xong (hai run có `code_dirty: false`, file định tính, báo cáo); review độc lập đang làm; mục 5 chờ user. Các quyết định khi thực thi đã ghi trong ledger (`Ruling:`).
3. **Lỗ hổng phương pháp:**
   - Fold test đã mở.
   - k₀ = 34 là cùng một số cho mọi scaffold.
   - Chỉ hai họ được hiệu chỉnh đa so sánh (P1, P2); mọi tách theo scaffold, phân nhóm và frontier chỉ để mô tả.
   - Grand̄ là kỳ vọng qua 100 lần rút, nên có ít phương sai hơn một cổng ngẫu nhiên đơn lẻ. So sánh C₀.₅ − Grand̄ vì vậy hỏi về thủ tục ngẫu nhiên hóa, không về một lần rút cụ thể.
4. **Nhất quán với quyết định:** #38 cho dùng số dư DeepSeek, đã chi 1,47 USD (tổng hướng #34 khoảng 10,3 USD, dưới trần 30 USD). Plan không sửa bản thảo, và báo cáo không sửa.

**Vòng 3, phản biện:**
1. **Câu hỏi khó nhất:** "Lcs là detector tốt nhất; có phải chọn sau khi thấy số?"
   - Trả lời: Lcs được chốt trong plan như một phép kiểm cơ chế, với c = 0,5 cố định, trước khi chạy.
   - Nhưng nó vẫn là hậu nghiệm so với run chính, và chạy trên fold test đã mở. Báo cáo không đề xuất Lcs; muốn đề xuất thì cần dữ liệu mới.
2. **Giả định chưa kiểm:**
   - Snapshot model giống nhau giữa hai lần chấm (không kiểm được).
   - Quan hệ "nhiễu làm thêm run S chạm trần" chỉ dựa trên 306 run S, chưa kiểm định.
3. **Mâu thuẫn với bản thảo hiện tại** (để sửa ở bước sau, tùy cách định vị user chọn):
   - đóng góp 3 ("cheap detector saturates");
   - "same call budget";
   - "matched false-alarm level";
   - giả định replay ở §6.5 và §9, nay đã đo được: R1 = 0,845;
   - câu ở §8.2 về cổng M1k ("natural candidate for the first tier"): CK cho kết quả mô tả tốt hơn C₀.₅;
   - "random gate reproduced most of the gain" ở α = 0,05: phần còn lại 0,023 nay có ý nghĩa sau Holm.
4. **Chỗ nghe xuôi nhưng chưa có bằng chứng:**
   - monitor "dễ dãi" với run cùng nhà cung cấp;
   - "báo động giả là báo động đúng về lỗi tự sửa được": chỉ dựa trên nhãn `incorrect` và 10 run đọc tay.
