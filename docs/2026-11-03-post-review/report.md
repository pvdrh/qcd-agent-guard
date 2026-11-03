# Báo cáo Bậc 2 — phân tích hậu nghiệm sau review độc lập

- **Trạng thái:** bản 3. Bản 2 đã sửa theo review độc lập (`review-independent.md`, xem §7). Sau khi đọc bản 2, user chọn định vị B, bài đánh giá (#39). Bản 3 thay các số [KTP] bằng hai run bổ sung (§8).
- **Plan:** `plans/2026-11-03-post-review-analyses.md` (user duyệt 2026-11-03, #38); run bổ sung theo `plans/2026-11-03-ktp-supplement.md` (user duyệt 2026-11-03, #39).
- **Run** (đều `code_dirty: false`):
  - `results/cascade-post/20261103-162445_seed0` (commit `91ac794`): phần A–G;
  - `results/cascade-retest/20261103-175059_seed0` (commit `91ac794`): phần H, test–retest (§3.6);
  - `results/cascade-supp/20261103-185251_seed0` (commit `6fbc11f`): run bổ sung S1–S6;
  - `results/cascade-retest/20261103-185306_seed0` (commit `6fbc11f`): chạy lại phần H, thêm các chỉ số S7. Mọi hàng của run retest cũ trùng trong run này.
- **Phân tích định tính:** `qualitative.md` (cùng thư mục).
- **Tính chất:** mọi so sánh ở đây là **hậu nghiệm**.
  - Fold test đã mở từ P4. Các câu hỏi do review độc lập đặt ra sau khi đã thấy kết quả chính.
  - Biến thể, tham số, họ kiểm định và cách đọc được chốt trong plan trước khi chạy.
  - Báo cáo in đủ, kể cả kết quả bất lợi.
- **Nguồn số:** mọi số lấy từ bảng của bốn run trên. Ở bản 2, một số con số là kiểm tra phụ [KTP] của người review độc lập, chưa thành run. Ở bản 3 chúng đều đã thành run; §8 đối chiếu giá trị cũ với giá trị của run.

## 1. Câu hỏi và cách đọc định trước (plan §4J)

| Câu hỏi | Kiểm định quyết định (Holm trong họ) | Đọc là "có" khi |
|---|---|---|
| **Q-clock:** L/C₀.₅ còn hơn không khi bộ dò rẻ có "đồng hồ" (M1k)? | P1: C₀.₅ − M1k, α = 0,1 | Δ > 0, p Holm < 0,05 |
| **Q-gate:** cổng M1 chọn bước tốt hơn cổng thời gian và cổng ngẫu nhiên cùng tỷ lệ mở? | P1: C₀.₅ − Gt và C₀.₅ − Grand̄, α = 0,1 | Cả hai Δ > 0, p Holm < 0,05 |
| **Q-ceiling:** phá hòa bằng thông tin trong run, hoặc tích lũy p_k, có tăng phát hiện? | P2: Lm − L, Lcs − L, α = 0,05 | Ít nhất một Δ > 0, p Holm < 0,05 |
| **Q-robust:** kết luận chính có giữ khi CI tính cả biến thiên calibration? | Bootstrap tính lại calibration, L − M1 và C₀.₅ − M1, α = 0,1 | CI chứa 0 → ghi là nhạy (quy tắc chỉ có nhánh này) |

**Các detector mới** (chốt trong plan §4):
- **Gt:** cổng thời gian, mở ở bước k ≥ k₀. Quy tắc chi phí như γ\* (mở ≤ 25% số bước của 60 run S pilot) cho k₀ = 34; cổng mở ở 24,2% số bước run S pilot. Một k₀ chung cho mọi scaffold.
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
  - đường tham chiếu tái tạo 184 giá trị của run chính, lệch lớn nhất 0,0. Đã ghi vào `params.json` (`selfcheck_keys`, `selfcheck_max_abs_diff`);
  - đường vector hóa cho cùng bước báo động và số lời gọi với đường tham chiếu trên 18 detector;
  - bootstrap với ma trận đếm toàn 1 cho đúng ước lượng điểm;
  - lần rút 0 của cổng ngẫu nhiên trùng `Grand` của run chính.
  - Ba kiểm tra sau không ghi giá trị vào run; `run_all` dừng nếu bất kỳ cái nào lệch, nên run có mặt nghĩa là cả ba đã qua.
- **Bootstrap tính lại calibration:**
  - 2.000 lần rút; trong mỗi fold rút lại task có hoàn lại;
  - ở mỗi lần rút, tính lại ngưỡng từ run S hiệu chỉnh đã rút (giữ cách chọn một run mỗi task theo seed), dùng chung cho mọi detector.
  - Khác CI cũ (ngưỡng cố định, 10.000 lần rút, rút task gộp mọi fold), nên chênh lệch độ rộng giữa hai loại CI không thuần do calibration.
- **Oracle khớp PFA:** trong mỗi ô (seed, fold test, scaffold), trộn ngẫu nhiên hai ngưỡng kề nhau để PFA theo task **của ô** bằng đúng β. Kiểm bằng script phiên (không lưu run): lệch lớn nhất 7·10⁻¹⁸.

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
| C₀.₅L2 | 0,376 | 0,243 | 0,100 | 7,68 |
| Gt (k₀ = 34) | 0,302 | 0,170 | 0,088 | 5,06 |
| Grand̄ (q = 0,24) | 0,343 | 0,188 | 0,091 | 7,06 |
| CK (γ_K = 0,5) | 0,383 | 0,237 | 0,083 | 3,25 |
| Lm | 0,381 | 0,202 | 0,089 | 29,5 |
| Lcs | 0,427 | 0,231 | 0,089 | 29,5 |

- PFA theo task gộp scaffold (mô tả) ≤ α cho mọi detector ở cả hai mức.
- **Ô theo scaffold vượt α** (ước lượng điểm; mọi khoảng đều chứa α):
  - α = 0,1, detector mới: Gt trên Terminus2 0,114 [0,075; 0,158]; Lm trên mini-SWE-agent 0,108; Lcs trên Terminus2 0,103; CK trên OpenHands 0,108. Detector của run chính: M1k trên OpenHands 0,102, và các ô đã nêu trong bản thảo.
  - α = 0,05: M1 trên Terminus2 0,056; M1k trên Terminus2 0,054; B0 trên mini-SWE-agent 0,067; C₁ trên SWE-agent 0,053 và mini-SWE-agent 0,054; C₀.₅L2 trên SWE-agent 0,070 [0,028; 0,121].
  - Ô lệch khỏi kỳ vọng rõ nhất là C₀.₅L2 trên SWE-agent ở α = 0,05: kỳ vọng 1 − q/(n+1) có trọng số là 0,017, nằm ngoài CI.
- SD theo seed của tỷ lệ phát hiện nằm trong khoảng 0,003–0,031. Lớn nhất ở các cổng ngẫu nhiên và tuần hoàn khi α = 0,05.

### 3.2 Q-clock: so với bộ dò rẻ có đồng hồ

| α | So sánh | Δ phát hiện [CI 95%] | p | p Holm |
|---|---|---|---|---|
| 0,1 | C₀.₅ − M1k | 0,040 [0,001; 0,078] | 0,042 | **0,084** |
| 0,1 | L − M1k | −0,002 [−0,040; 0,036] | 0,93 | 0,93 |
| 0,05 | C₀.₅ − M1k | −0,008 [−0,040; 0,022] | 0,62 | 0,62 |
| 0,05 | L − M1k | −0,080 [−0,110; −0,051] | 1,0·10⁻⁵ | 4,0·10⁻⁵ |

- **Theo cách đọc định trước: Q-clock "không chứng minh được."**
- Đây là kết quả **suýt đạt**, không phải "không có khác biệt":
  - C₀.₅ hơn M1k 0,040 ở α = 0,1, p thô 0,042. Nó không qua ngưỡng vì Holm nhân p với số so sánh còn lại trong họ.
  - CI tính lại calibration của Δ này là [−0,017; 0,105].
  - Ở α = 0,05 thì C₀.₅ không hơn M1k.
- L thì khác: ngang M1k ở α = 0,1, và **thua M1k có ý nghĩa** ở α = 0,05.
- **Tách theo scaffold** (mô tả, CI ngưỡng cố định), C₀.₅ − M1k:

  | Scaffold | α = 0,1 | α = 0,05 |
  |---|---|---|
  | OpenHands | 0,096 [0,039; 0,155] | 0,071 [0,020; 0,122] |
  | SWE-agent (15 run F⁺) | 0,027 | 0,213 [0,053; 0,400] |
  | Terminus2 | 0,016 | **−0,074 [−0,130; −0,019]** |
  | mini-SWE-agent | −0,001 | **−0,050 [−0,096; −0,005]** |

  - Ở α = 0,05, M1k hơn C₀.₅ trên Terminus2 và mini-SWE-agent.

### 3.3 Q-gate: cổng M1 so với cổng thời gian và cổng ngẫu nhiên

| α | So sánh | Δ [CI 95%] | p Holm | CI tính lại calibration |
|---|---|---|---|---|
| 0,1 | C₀.₅ − Gt | 0,067 [0,031; 0,102] | 0,0010 | [0,024; 0,141] |
| 0,1 | C₀.₅ − Grand̄ | 0,027 [0,006; 0,047] | 0,030 | [−0,005; 0,068] |
| 0,05 | C₀.₅ − Gt | 0,042 [0,021; 0,062] | 0,0002 | [−0,006; 0,113] |
| 0,05 | C₀.₅ − Grand̄ | 0,023 [0,010; 0,038] | 0,0024 | [−0,011; 0,071] |

- **Theo cách đọc định trước: Q-gate "có."** Nhưng cả hai vế đều yếu hơn bề ngoài.
- **Vế cổng thời gian (C₀.₅ − Gt) không đồng đều theo scaffold.**
  - Theo scaffold, α = 0,1: OpenHands 0,114, mini-SWE-agent **0,142** [0,080; 0,202], Terminus2 −0,074 [−0,130; −0,018], SWE-agent −0,093 [−0,347; 0,160].
  - Theo scaffold, α = 0,05: OpenHands 0,124 [0,086; 0,161], mini-SWE-agent 0,021 [−0,010; 0,052], Terminus2 −0,043 [−0,068; −0,018], SWE-agent 0,067 [−0,133; 0,280].
  - **Trên mini-SWE-agent, một k₀ chung làm Gt suy biến:**
    - với k₀ = 34, Gt mở ở 4,5% số bước run S của mini-SWE-agent, so với 16,2% ở OpenHands, 18,6% ở SWE-agent và 34,9% ở Terminus2;
    - trung vị T của run S mini-SWE-agent là 16, và chỉ 8,7% có T ≥ 34;
    - 9/25 ô ngưỡng của Gt trên mini-SWE-agent có h = −1 ở α = 0,1 (3/25 ở α = 0,05), tức mọi run chạm bước 34 đều báo;
    - 86% báo động của Gt trên mini-SWE-agent rơi đúng vào bước 34 ở α = 0,1 (76% ở α = 0,05).
    - Trên scaffold này, Gt thực chất là luật độ dài "báo khi run dài tới bước 34".
  - **Phần của mini-SWE-agent trong Δ gộp phụ thuộc α:**
    - ở α = 0,1, mini-SWE-agent chiếm 71% tổng Δ ròng trên run F⁺; bỏ scaffold này thì Δ = 0,030 [−0,011; 0,070];
    - "tổng Δ ròng" cộng cả run có Δ âm, nên đây không phải tỷ lệ của phần lợi và không bị chặn trong [0, 1];
    - ở α = 0,05, chỉ chiếm 17%; bỏ scaffold này thì Δ = 0,052 [0,027; 0,077], vẫn dương, chủ yếu từ OpenHands.
  - **Trên Terminus2, cổng M1 mở nhiều bước hơn Gt mà vẫn thua.** Cổng M1 (γ = 0,5) mở ở 41,0% số bước run S của Terminus2, Gt ở 34,9%; Gt thắng ở cả hai mức α.
    - Bản 2 viết "trên Terminus2, Gt mở nhiều hơn cổng M1"; câu đó sai và không có run làm căn cứ.
    - Vậy trên Terminus2, các bước muộn mang nhiều thông tin hơn các bước M1 chọn, dù số bước mở ít hơn.
  - Tỷ lệ mở của cổng M1 trên run S theo scaffold: OpenHands 22,9%, SWE-agent 17,7%, Terminus2 41,0%, mini-SWE-agent 37,0%. SWE-agent chỉ có 15 run F⁺, CI rất rộng.
  - k₀ theo scaffold theo cùng quy tắc pilot (mô tả, chưa đánh giá): OpenHands 25, SWE-agent 29, Terminus2 72, mini-SWE-agent 13.
  - Tiền đề "cùng tỷ lệ mở" chỉ đúng trên pilot. Trên dữ liệu đánh giá ở α = 0,1, số lời gọi / run S là 5,06 (Gt) so với 7,66 (C₀.₅).
- **Vế cổng ngẫu nhiên (C₀.₅ − Grand̄) chủ yếu đến từ OpenHands** (đính chính sau bản 3: ở α = 0,05 SWE-agent cũng dương, +0,169 [0,014; 0,347], 15 run).
  - Theo scaffold, α = 0,1: OpenHands 0,086 [0,049; 0,123]; Terminus2 −0,038 [−0,064; −0,012].
  - Theo scaffold, α = 0,05: OpenHands 0,100; Terminus2 −0,035 [−0,047; −0,024]; mini-SWE-agent −0,018 [−0,034; −0,002].
  - CI tính lại calibration chứa 0 ở cả hai mức α.
- **Cổng ngẫu nhiên tốt hơn khi gọi ít hơn ở α = 0,05.**
  - Phát hiện giảm khi tăng tỷ lệ mở: 0,201 ở q = 0,1 (3,0 lời gọi / run S) xuống 0,148 ở q = 0,75 (22,6 lời gọi).
  - Ở α = 0,1 gần như phẳng (0,29–0,35).
  - Ở q = 0,24, phân vị 2,5–97,5% của phát hiện qua 100 lần rút là [0,328; 0,360] (α = 0,1) và [0,169; 0,207] (α = 0,05).
- **Cổng M1k (CK, mô tả) cho phát hiện cao hơn C₀.₅ với ít lời gọi hơn:** 0,383 / 0,237 với 3,25 lời gọi / run S, so với 0,370 / 0,212 với 7,66. Không kiểm định.
- Lời gọi / run F⁺ ở α = 0,1: C₀.₅ 18,6, Grand̄ 9,75, Gt 12,9.

### 3.4 Q-ceiling: phá hòa và tích lũy điểm LLM

| α | So sánh | Δ [CI 95%] | p Holm | CI tính lại calibration |
|---|---|---|---|---|
| 0,05 | Lm − L | 0,062 [0,034; 0,089] | 6,0·10⁻⁵ | [0,020; 0,120] |
| 0,05 | Lcs − L | 0,092 [0,065; 0,119] | 2,0·10⁻⁵ | [0,032; 0,156] |
| 0,1 | Lm − L | 0,054 [0,027; 0,080] | 7,0·10⁻⁵ | [0,005; 0,097] |
| 0,1 | Lcs − L | 0,099 [0,068; 0,130] | 2,0·10⁻⁵ | [0,017; 0,134] |

- **Theo cách đọc định trước: Q-ceiling "phù hợp với giới hạn độ phân giải."**
- Chỉ là "phù hợp với", không phải chứng minh: Lm và Lcs không chỉ phá hòa mà còn thêm thông tin xếp hạng (điểm duy trì cao qua nhiều bước).
- Trần điểm ràng buộc L ở **cả hai** mức α:
  - ngưỡng của L nằm ở 100 trong 84/100 ô ở α = 0,1 và 85/100 ô ở α = 0,05 (run chính);
  - phần lợi của Lm và Lcs gần như bằng nhau ở hai mức.
  - Điểm LLM tập trung ở hai đầu thang: trên 23.463 bước chấm lại so được, 66,0% là 0 và 15,5% là 100; có 46 giá trị khác nhau (lần gốc 44). Bản 2 ghi "khoảng 12 giá trị" là đọc nhầm script của người review (script in 12 giá trị phổ biến nhất).
- Lcs có phát hiện cao nhất ở α = 0,1 (0,427). Ở α = 0,05 (0,231) nó thấp hơn C₀.₅L2 (0,243) và CK (0,237), và trên mức M1k (0,220) không kiểm định. PFA của các detector này khác nhau.
  - Lcs chỉ được đưa vào như một phép kiểm cơ chế, chạy trên fold test đã mở, với c = 0,5 không tune. Muốn coi là detector đề xuất thì phải kiểm trên dữ liệu mới.
- **Theo nhãn** (mô tả; ngưỡng của run chính; α = 0,1; PFA theo task):

  | Detector | Run S có `incorrect` (411) | Run S không có (803) |
  |---|---|---|
  | C₀.₅ | 0,167 | 0,063 |
  | L | 0,136 | 0,072 |
  | M1 | 0,105 | 0,058 |
  | M1k | 0,118 | 0,055 |
  | B0 (thuần độ dài) | 0,118 | 0,066 |

  - **Mức tăng thô bị nhiễu bởi độ dài.** B0, chỉ đếm số bước, cũng tăng ngang các detector khác, vì run S có `incorrect` dài hơn (trên Terminus2, trung vị T là 38 so với 26).
  - Sau khi phân tầng theo scaffold × tứ phân vị T, chênh lệch PFA theo run giữa hai nhóm (CI bootstrap theo task):

    | Detector | α = 0,1: thô | α = 0,1: phân tầng | α = 0,05: thô | α = 0,05: phân tầng |
    |---|---|---|---|---|
    | L | 0,076 | 0,073 [0,038; 0,109] | 0,027 | 0,024 [0,008; 0,041] |
    | C₀.₅ | 0,112 | 0,108 [0,069; 0,149] | 0,046 | 0,042 [0,021; 0,065] |
    | M1 | 0,062 | 0,028 [−0,017; 0,071] | 0,028 | −0,005 [−0,043; 0,031] |
    | M1k | 0,066 | 0,032 [−0,011; 0,076] | 0,025 | −0,001 [−0,034; 0,032] |
    | B0 | 0,063 | 0,040 [0,003; 0,076] | 0,052 | 0,034 [0,000; 0,067] |

    - Với L và C₀.₅, chênh lệch gần như giữ nguyên và CI không chứa 0 ở cả hai mức α. Với M1 và M1k, chênh lệch giảm một nửa trở lên và CI chứa 0.
    - B0 chỉ đếm số bước mà vẫn còn 0,040 sau phân tầng ở α = 0,1, nên tứ phân vị chưa khử hết độ dài. Phần còn lại của L và C₀.₅ lớn hơn của B0, nhưng một phần có thể vẫn do độ dài.
    - Cách viết đúng là "còn sau khi kiểm soát độ dài theo tứ phân vị", không phải "do nhãn".
  - Tỷ lệ run S có max p = 100 là 0,197 (có `incorrect`) so với 0,081 (không có).
  - Định tính: 8/10 báo động giả mẫu rơi vào run có lỗi được sửa về sau. Trong đó 4 run theo nhãn `incorrect`, và 4 run theo nhận định của Claude (một run, get-bitcoin-nodes, là "vật lộn với cổng", khó gọi là lỗi).
  - Cách đọc "một phần báo động giả của detector LLM là báo động về lỗi agent tự sửa được" hợp lý hơn với detector LLM, nhưng vẫn là mô tả, chưa kiểm định.

### 3.5 Q-robust: bootstrap tính lại calibration; oracle

**Δ phát hiện: CI cũ (ngưỡng cố định) và CI tính lại calibration (2.000 lần rút), đủ 22 hàng:**

| So sánh | α = 0,1: Δ | CI cũ | CI tính lại | α = 0,05: Δ | CI cũ | CI tính lại |
|---|---|---|---|---|---|---|
| L − M1 | 0,052 | [0,013; 0,092] | **[−0,027; 0,114]** | −0,051 | [−0,082; −0,021] | [−0,082; 0,037] |
| C₀.₅ − M1 | 0,094 | [0,055; 0,133] | [0,030; 0,151] | 0,021 | [−0,013; 0,053] | [−0,016; 0,109] |
| L − B0 | 0,082 | [0,042; 0,120] | [0,016; 0,154] | −0,031 | [−0,057; −0,006] | [−0,057; 0,053] |
| C₀.₅ − B0 | 0,124 | [0,084; 0,164] | [0,066; 0,192] | 0,041 | [0,012; 0,070] | [0,007; 0,127] |
| C₀.₅ − L | 0,042 | [0,023; 0,062] | [0,005; 0,085] | 0,072 | [0,057; 0,087] | [0,034; 0,110] |
| C₀.₅ − M1k | 0,040 | [0,001; 0,078] | [−0,017; 0,105] | −0,008 | [−0,040; 0,022] | [−0,045; 0,080] |
| L − M1k | −0,002 | [−0,040; 0,036] | [−0,069; 0,068] | −0,080 | [−0,110; −0,051] | [−0,113; 0,009] |
| C₀.₅ − Gt | 0,067 | [0,031; 0,102] | [0,024; 0,141] | 0,042 | [0,021; 0,062] | [−0,006; 0,113] |
| C₀.₅ − Grand̄ | 0,027 | [0,006; 0,047] | [−0,005; 0,068] | 0,023 | [0,010; 0,038] | [−0,011; 0,071] |
| Lm − L | 0,054 | [0,027; 0,080] | [0,005; 0,097] | 0,062 | [0,034; 0,089] | [0,020; 0,120] |
| Lcs − L | 0,099 | [0,068; 0,130] | [0,017; 0,134] | 0,092 | [0,065; 0,119] | [0,032; 0,156] |

- **Theo cách đọc định trước: kết quả L > M1 (RQ1) nhạy với biến thiên calibration theo công cụ định trước.** CI tính lại của L − M1 ở α = 0,1 chứa 0.
- Quy tắc chỉ có nhánh "nhạy". Việc CI tính lại của C₀.₅ − M1 và C₀.₅ − L không chứa 0 là **cách đọc thêm, không định trước**, và dựa trên chính công cụ dưới đây.
- **Công cụ chưa được kiểm chứng ở vùng α này:**
  1. **Lệch có hệ thống.** Rút có hoàn lại làm lặp các cặp hiệu chỉnh, nên thống kê thứ tự gần đuôi trên thấp đi.
     - Ước lượng điểm của từng detector thường nằm sát hoặc dưới cận dưới CI. Ví dụ L ở α = 0,05: phát hiện 0,140, CI [0,134; 0,233]; PFA theo task 0,037, CI [0,038; 0,068].
     - Người review còn ước tay mức mất độ phủ kỳ vọng; con số đó không có script nên bản 3 bỏ (§8).
  2. **Lệch khác nhau theo detector.** Ở α = 0,05, tâm CI phát hiện dịch +0,036 đến +0,049 với L, L2, C₀.₅, Lm, Lcs (+0,026 với Gt, +0,033 với Grand̄), nhưng chỉ +0,011 đến +0,014 với M1, M1k, B0.
     - Vì vậy CI của các Δ (LLM − rẻ) ở α = 0,05 cũng dịch khoảng +0,026 đến +0,030.
     - Với Lcs và Gt ở α = 0,1, tâm CI phát hiện lại nằm dưới ước lượng điểm, vì ngưỡng thấp hơn cũng làm tăng báo động sớm.
  3. **Độ rộng.** Với số cặp vượt ngưỡng k = α(n+1) chỉ khoảng 2–7, đây là vùng thống kê thứ tự cực trị, nơi bootstrap n-out-of-n được biết là không nhất quán. Người review dẫn Bickel & Freedman (1981) và Bickel, Götze & van Zwet (1997); **chưa xác minh, user phải tra**.
     - Nên chưa biết CI rộng gần gấp đôi (L − M1: độ rộng 0,080 → 0,141) là biến thiên calibration thật hay do công cụ.
- Muốn có kết luận vững thì cần một phép khác: bootstrap m-out-of-n, hoặc một mô phỏng nhỏ với phân phối biết trước để đo độ phủ của chính thủ tục. Việc này phải ghi lại như một thay đổi so với plan.

**Oracle khớp PFA theo ô** (trong mẫu, mô tả):

| Detector | Phát hiện β = 0,1 | PFA gộp β = 0,1 | Phát hiện β = 0,05 | PFA gộp β = 0,05 |
|---|---|---|---|---|
| M1 | 0,340 | 0,082 | 0,249 | 0,039 |
| M1k | 0,389 | 0,082 | 0,280 | 0,039 |
| B0 | 0,279 | 0,090 | 0,210 | 0,048 |
| L | 0,422 | 0,095 | 0,244 | 0,047 |
| L2 | 0,441 | 0,096 | 0,335 | 0,047 |
| C₀.₅ | 0,428 | 0,089 | 0,316 | 0,044 |
| Gt | 0,330 | 0,094 | 0,276 | 0,050 |
| Lm | 0,461 | 0,093 | 0,339 | 0,044 |
| Lcs | 0,467 | 0,099 | 0,381 | 0,049 |

- PFA bằng đúng β **trong từng ô** (seed, fold, scaffold). **PFA gộp không bằng β, và cao hơn ở các detector LLM.** Lý do: ô tính trọng số theo 805 cặp (task, scaffold), còn số gộp tính theo 502 task S duy nhất.
- Ở cùng PFA gộp thì thứ tự có thể khác. Nội suy tuyến tính phát hiện của detector rẻ theo đường oracle (β = 0,01…0,20) tại PFA gộp của detector LLM (mô tả, trong mẫu, không có CI):

  | Cặp | β | PFA gộp đích | Detector LLM | Detector rẻ (nội suy) | Δ |
  |---|---|---|---|---|---|
  | L − M1 | 0,05 | 0,047 | 0,244 | 0,269 | **−0,025** |
  | L − M1k | 0,05 | 0,047 | 0,244 | 0,309 | **−0,065** |
  | C₀.₅ − M1 | 0,05 | 0,044 | 0,316 | 0,261 | 0,055 |
  | C₀.₅ − M1k | 0,05 | 0,044 | 0,316 | 0,298 | 0,018 |
  | L − M1 | 0,1 | 0,095 | 0,422 | 0,358 | 0,064 |
  | L − M1k | 0,1 | 0,095 | 0,422 | 0,407 | 0,015 |
  | C₀.₅ − M1 | 0,1 | 0,089 | 0,428 | 0,350 | 0,078 |
  | C₀.₅ − M1k | 0,1 | 0,089 | 0,428 | 0,398 | 0,030 |

  - Ở β = 0,05, L dưới cả M1 và M1k khi khớp PFA gộp.
- Oracle vẫn phá hòa bằng U, nên không loại được vấn đề trần điểm.
- Trong bài, mọi câu "ở PFA khớp" phải nói rõ là khớp theo ô.

### 3.6 Test–retest DeepSeek

**Mẫu và chi phí:**
- 561 run (25% mỗi tầng scaffold × quần thể, xáo bằng `Random(0)`) được chấm lại từ bước 1 tới hết: 23.589 bước.
  - 23.511 bước có điểm; 69 bước không có điểm (lỗi hoặc không parse được, mang điểm trước); 9 bước bị bộ lọc nội dung từ chối.
  - Trên cùng tập, lần chính có 82 bước không có điểm và 9 bước bị từ chối.
- Chấm ngày 2026-11-03, 10:33–10:50 UTC (giờ thấp điểm). Cấu hình giống lần chính (prompt v1, temperature 0, `conc` 200).
- API trả `model = deepseek-flash` và một `system_fingerprint` duy nhất. Lần chính không ghi fingerprint, nên không so được snapshot.
- Chi phí ước theo usage 1,49 USD; số dư giảm từ 3,75 xuống 2,28 USD. Trần không bị chạm.

**Chỉ số** (23.463 bước có điểm ở cả hai lần):

| Mã | Chỉ số | Giá trị |
|---|---|---|
| R1 | Tỷ lệ bước có điểm trùng hoàn toàn | **0,845** [0,827; 0,863] |
| R2 | Tỷ lệ \|Δp\| ≤ 5; Spearman; trung bình \|Δp\| | 0,867; 0,892; 4,85 |
| R3 | κ của chỉ báo p = 100; tỷ lệ bước p = 100 (gốc / lại) | 0,827; 0,153 / 0,155 |
| R3 | Tỷ lệ run S có max p = 100 (306 run S; gốc / lại) | 0,105 / 0,147 |

**Ảnh hưởng lên kết cục** (ngưỡng của run chính, trung bình 5 seed, 561 run):
- R4 tách theo quần thể (run retest mới, bản 3): run S đổi báo động/không báo; run F⁺ đổi phát hiện/sớm/sót.

| Detector | α | R4 gộp | R4 run S | R4 run F⁺ | Phát hiện gốc / lại | PFA theo run gốc / lại |
|---|---|---|---|---|---|---|
| L | 0,1 | 0,046 | 0,030 | 0,065 | 0,309 / 0,315 | 0,070 / 0,084 |
| L | 0,05 | 0,019 | 0,012 | 0,028 | 0,140 / 0,145 | 0,024 / 0,032 |
| L2 | 0,1 | 0,041 | 0,033 | 0,050 | 0,372 / 0,370 | 0,072 / 0,073 |
| L2 | 0,05 | 0,019 | 0,007 | 0,035 | 0,209 / 0,205 | 0,027 / 0,027 |
| C₀.₅ | 0,1 | 0,042 | 0,016 | 0,074 | 0,366 / 0,363 | 0,088 / 0,086 |
| C₀.₅ | 0,05 | 0,022 | 0,005 | 0,042 | 0,221 / 0,217 | 0,027 / 0,027 |

**Cách đọc:**
- **Giả định replay không được ủng hộ: R1 = 0,845 < 0,99.** Cùng một prefix cho điểm khác nhau ở khoảng 15% số bước giữa hai phiên. Đánh giá C_γ bằng replay các lời gọi đã ghi vì vậy chỉ gần đúng.
- **Có dấu hiệu lệch giữa hai phiên, không chỉ nhiễu:**
  - ở mức bước, thay đổi gần đối xứng: điểm tăng ở 7,72% số bước, giảm ở 7,78%;
  - ở mức run S thì không: trên 306 run S chấm đủ bước, 15 run mới chạm max p = 100, chỉ 2 run mất. McNemar chính xác p = 0,0023, kiểm định hậu nghiệm;
  - nếu chỉ có nhiễu trong phiên thì max khuếch đại dao động như nhau ở cả hai phiên, nên tỷ lệ chạm trần phải ngang nhau. Chiều tăng 0,105 → 0,147 vì vậy chỉ ra khác biệt giữa hai phiên: snapshot, cách phục vụ, hoặc thời điểm.
- **Hệ quả:** tỷ lệ phát hiện gộp gần như không đổi (lệch ≤ 0,006), nhưng PFA thì không ổn định. Áp ngưỡng hiệu chỉnh trên điểm ngày 1 cho điểm ngày 2, PFA theo run của L tăng từ 0,070 lên 0,084 (α = 0,1) và từ 0,024 lên 0,032 (α = 0,05).
- **Đảm bảo conformal cần bộ chấm LLM dừng** (không đổi giữa lúc hiệu chỉnh và lúc chạy). Đây vừa là hạn chế cho mọi cách định vị, vừa có thể là một phát hiện nội dung cho bài đánh giá.

### 3.7 Mô tả khác

**Vị trí báo động** (α = 0,1, run F⁺ được phát hiện):

| Detector | Báo động ở 3 bước cuối | Ở bước cuối (a = T) | Trung vị (a − τ)/(T − τ + 1) [IQR] |
|---|---|---|---|
| M1 | 0,118 | 0,037 | 0,482 [0,453] |
| M1k | 0,129 | 0,038 | 0,499 [0,450] |
| B0 | 0,115 | 0,033 | — |
| L | 0,269 | 0,123 | 0,490 [0,597] |
| L2 | 0,277 | 0,131 | — |
| C₀.₅ | 0,244 | 0,121 | 0,462 [0,569] |
| Gt | 0,207 | 0,094 | — |
| Lcs | 0,251 | 0,110 | 0,537 [0,512] |

- Khoảng một phần tư lần phát hiện của các detector dùng LLM rơi vào 3 bước cuối, gấp khoảng hai lần các detector rẻ.
- Trên F⁺, τ/T có trung vị 0,396 (IQR 0,194–0,674); 1,8% run có τ = T, 3,0% có τ = 1.
- **Phần run tiết kiệm được** (`post_alarm_share`, α = 0,1, CI ngưỡng cố định):
  - M1 0,104 [0,085; 0,124]; M1k 0,115 [0,097; 0,133];
  - L 0,103 [0,088; 0,119]; C₀.₅ 0,122 [0,105; 0,138]; Lcs 0,124 [0,105; 0,143].

**Họ task** (α = 0,1):

| Detector | Phát hiện SWE (90 run F⁺) | PFA SWE | Phát hiện TB (922 run F⁺) | PFA TB |
|---|---|---|---|---|
| M1 | 0,033 | 0,023 | 0,299 | 0,169 |
| M1k | 0,056 | 0,021 | 0,356 | 0,167 |
| L | 0,096 | 0,095 | 0,350 | 0,097 |
| C₀.₅ | 0,100 | 0,066 | 0,396 | 0,156 |

- **Trên task SWE, không detector nào phân biệt rõ run F⁺ với run S.** Ví dụ L báo trên 0,096 run F⁺ và 0,095 run S.
- Trên TB, các detector báo động giả ở những mức rất khác nhau: M1 0,169 so với L 0,097. Ngưỡng theo scaffold cho phép PFA dồn về task TB.
- So sánh LLM với detector rẻ vì vậy chủ yếu là so sánh trên Terminal-Bench, ở các mức PFA khác nhau.

**Backbone cùng nhà cung cấp** với monitor (DeepSeek-V3.2 và DeepSeekChat):
- Là quan sát yếu, mô tả. Run S của DeepSeek đều là task TB (192 run DeepSeek-V3.2, 4 run DeepSeekChat), nên chỉ so trong TB.
- Trong TB, PFA theo task của L trên DeepSeek-V3.2 là 0,048 [0,023; 0,076], thấp hơn Kimi 0,080 [0,042; 0,125], Claude 0,094 và Qwen 0,102. CI chồng nhau.
- Phát hiện trên run F⁺ DeepSeek không thấp hơn: L 0,351 so với 0,322 ở nhóm còn lại.
- Giả thuyết monitor "dễ dãi" với run cùng nhà cung cấp vì vậy không được ủng hộ rõ.

**Định tính** (`qualitative.md`, 30 run, Claude là người mã hóa duy nhất):
- 8/10 báo động giả mẫu rơi vào run có lỗi được sửa về sau (4 theo nhãn, 4 theo nhận định).
- 7/10 phát hiện mẫu rơi vào lỗi thấy được giữa run; 2/10 ở bước cuối hoặc áp chót.
- 2/10 lần bỏ sót mẫu có p = 100 khi cổng mở, nhưng ngưỡng ở trần và phá hòa không báo.
- 6/10 lần bỏ sót có p = 0 ở mọi bước, phần lớn do lỗi tinh tế không thấy được trong văn bản.

## 4. Trả lời theo cách đọc định trước

| Câu hỏi | Kết quả | Cách đọc |
|---|---|---|
| Q-clock | C₀.₅ − M1k = 0,040, p 0,042, p Holm 0,084 (α = 0,1); L − M1k ≈ 0 (α = 0,1), −0,080 (α = 0,05) | **Không chứng minh được** (suýt đạt với C₀.₅; L không hơn M1k) |
| Q-gate | C₀.₅ − Gt = 0,067 (p Holm 0,001); C₀.₅ − Grand̄ = 0,027 (p Holm 0,030) | **Có**, nhưng không đồng đều theo scaffold: vế Gt dương nhờ OpenHands và mini-SWE-agent (nơi Gt suy biến thành luật độ dài ở α = 0,1), còn trên Terminus2 Gt thắng dù mở ít bước hơn; vế Grand̄ chủ yếu từ OpenHands (và SWE-agent ở α = 0,05, 15 run), CI tính lại chứa 0, và đảo chiều trên 2 scaffold ở α = 0,05 |
| Q-ceiling | Lm − L = 0,062; Lcs − L = 0,092 (α = 0,05; p Holm < 10⁻⁴) | **Phù hợp với** giới hạn độ phân giải; trần ràng buộc L ở cả hai mức α |
| Q-robust | CI tính lại của L − M1 (α = 0,1) chứa 0 | **L > M1 nhạy với calibration theo công cụ định trước**; công cụ chưa được kiểm chứng ở vùng α này |
| Retest | R1 = 0,845; 2–5% run đổi kết cục (run S 0,5–3,3%, run F⁺ 2,8–7,4%); PFA của L tăng khi chấm lại | **Replay chỉ gần đúng**; có dấu hiệu lệch giữa hai phiên, nên bộ chấm có thể không dừng |

**Gợi ý định vị theo plan §4J** (user quyết; Claude không tự chọn; user đã chọn bài đánh giá, #39): Q-clock là "không chứng minh được", nên theo quy tắc định trước, gợi ý chuyển sang **bài đánh giá** lấy M1k làm comparator rẻ chính. Các điểm có thể viết, mỗi điểm đúng với mức bằng chứng của nó:
- **L (LLM chấm mọi bước) không hơn M1k:** ngang ở α = 0,1, thua có ý nghĩa ở α = 0,05.
- **C₀.₅ hơn M1k 0,040 ở α = 0,1 nhưng không qua ngưỡng Holm định trước,** và không hơn ở α = 0,05. Chưa có bằng chứng vững cho phần hơn này. Không được viết thành "không có khác biệt".
- **Giới hạn của L phù hợp với độ phân giải của thang điểm, ở cả hai mức α.** Phá hòa hoặc tích lũy điểm (Lm, Lcs) tăng phát hiện 0,05–0,10 so với L. Kết quả hậu nghiệm, cần dữ liệu mới.
- **Cổng M1 hơn cổng ngẫu nhiên rõ trên OpenHands** (và SWE-agent ở α = 0,05, 15 run); thua trên Terminus2. So với cổng thời gian: hơn trên OpenHands, thua trên Terminus2 dù mở nhiều bước hơn; trên mini-SWE-agent so sánh bị nhiễu vì Gt suy biến.
- **Trên task SWE, không detector nào phân biệt được;** kết luận chủ yếu là về Terminal-Bench.
- **Bộ chấm LLM chấm lại cho điểm khác ở 15% số bước,** và có dấu hiệu lệch giữa hai phiên. Đảm bảo conformal cần bộ chấm dừng.
- **Báo động giả của detector LLM liên quan tới các run có lỗi tự sửa,** và còn sau khi phân tầng theo độ dài (CI không chứa 0 với L và C₀.₅; chứa 0 với M1 và M1k). Phân tầng chưa khử hết độ dài (B0 còn 0,040). Mô tả, không kiểm định.

**Các số [KTP] của bản 2 đã thành run** theo plan bổ sung (#39); đối chiếu ở §8.

## 5. Hạn chế

- **Hậu nghiệm:** fold test đã mở; các detector mới thiết kế sau khi thấy kết quả chính. Không kết quả nào ở đây thay được kiểm định trên dữ liệu mới.
- **Cổng thời gian:** một k₀ chung cho mọi scaffold làm Gt suy biến thành luật độ dài trên mini-SWE-agent (§3.3). k₀ chọn trên pilot như γ\*, nên kế thừa hạn chế M4. k₀ theo scaffold theo quy tắc pilot là 25, 29, 72, 13 (§3.3); Gt với k₀ riêng từng scaffold chưa được đánh giá.
- **Bootstrap tính lại calibration** lệch và chưa được kiểm chứng ở vùng α này (§3.5).
- **Oracle** trong mẫu, khớp PFA theo ô chứ không theo PFA gộp.
- **Retest:** không so được snapshot; chỉ 25% số run được chấm lại.
- **Phân nhóm:** không có đảm bảo theo nhóm; một số nhóm nhỏ (SWE-agent: 15 run F⁺; DeepSeekChat: 33 run); thành phần TB/SWE khác nhau giữa các nhóm.
- **Định tính:** 30 run, một người mã hóa.

## 6. Review 3 vòng

**Vòng 1, đúng/sai có bằng chứng:**
1. **Số liệu.**
   - Script `scratchpad/check_report.py` khớp mỗi số thập phân với **bất kỳ** ô nào của ba run. Phép khớp này yếu, và bản 1 vẫn lọt 6 số làm tròn hai lần (đọc từ bản tóm tắt 4 chữ số). Review độc lập phát hiện; cả 6 số đã sửa ở bản 2 theo giá trị đầy đủ.
   - Các số then chốt được review độc lập đối chiếu với đúng hàng (P1, P2, `recal`, `metric`, `calls`, `frontier`, `p1_scaffold`, `oracle_exact`, `labels`, `timing`, `saved`, `subgroup`, R1–R5).
   - Bản 3: số mới kiểm bằng script với từng hàng của `cascade-supp` và run retest mới (§8).
2. **Trích dẫn.** Bickel & Freedman (1981) và Bickel, Götze & van Zwet (1997) do review gợi ý, **chưa xác minh**.
3. **Logic.** Cách đọc áp đúng plan §4J. Hai chỗ bản 1 làm sai đã sửa: câu "L/LLM không hơn M1k" và cách đọc "giữ" ở Q-robust.
4. **Nguồn số liệu.** Số định lượng lấy từ run thật; bản 3 không còn số [KTP]. Phần định tính là nhận định của Claude.

**Vòng 2, thiết kế:**
1. Hai điểm thiết kế yếu lộ ra sau khi chạy, đều đã nêu và không sửa ngầm:
   - một k₀ chung cho cổng thời gian;
   - bootstrap n-out-of-n cho thống kê thứ tự cực trị.
2. **DoD của plan:** mục 1–4 xong; review độc lập xong (§7); mục 5: user chọn B (#39).
3. **Lỗ hổng phương pháp:**
   - Fold test đã mở.
   - Chỉ P1, P2 có hiệu chỉnh đa so sánh.
   - Các phân nhóm bị nhiễu bởi độ dài và thành phần (đã nêu).
4. **Nhất quán với quyết định:** #38 (chi 1,47 USD, tổng hướng #34 khoảng 10,3 USD, dưới trần 30 USD). Báo cáo không sửa bản thảo.

**Vòng 3, phản biện:**
1. **"Lcs là detector tốt nhất, có phải chọn sau khi thấy số?"** Lcs được chốt trước khi chạy như phép kiểm cơ chế. Nó chỉ cao nhất ở α = 0,1, và là hậu nghiệm so với run chính. Báo cáo không đề xuất Lcs.
2. **"Q-gate có, vậy cổng M1 có giá trị?"** Chỉ rõ trên OpenHands. Trên Terminus2, cổng thời gian thắng dù mở ít bước hơn; trên mini-SWE-agent so sánh bị nhiễu bởi k₀ chung.
3. **"Kết quả có tái lập khi chấm lại không?"** Tỷ lệ phát hiện gộp có, PFA thì kém hơn. Có dấu hiệu bộ chấm không dừng.
4. **Mâu thuẫn với bản thảo hiện tại** (sửa ở bước sau, tùy cách định vị):
   - đóng góp 3;
   - "same call budget";
   - "matched false-alarm level";
   - giả định replay (§6.5, §9);
   - câu "natural candidate" về M1k ở §8.2;
   - "random gate reproduced most of the gain" ở α = 0,05: phần còn lại có ý nghĩa sau Holm, nhưng CI tính lại chứa 0 và đảo chiều trên 2 scaffold;
   - câu L "almost level with M1" ở PFA khớp.

## 7. Review độc lập: đã sửa gì

Review của subagent context sạch: `review-independent.md`, gồm 2 High, 8 Medium, 6 Low. Cả 16 điểm đã xử lý ở bản 2:
- **High 1** (Q-gate, cổng thời gian suy biến): viết lại §3.3 và hàng Q-gate; thêm tỷ lệ mở theo scaffold [KTP]; thêm vào §5.
- **High 2** ("không chứng minh được" bị viết thành "không hơn"): tách gợi ý định vị theo detector (§4).
- **Oracle:** in PFA gộp, bỏ chữ "ngang", thêm nội suy [KTP].
- **Q-robust:** ghi "nhạy theo công cụ định trước"; nêu cách đọc "giữ" là không định trước; ghi lệch theo detector và vấn đề độ rộng; in đủ 22 hàng.
- **Retest:** viết lại cách đọc (lệch giữa hai phiên, PFA không ổn định); thêm 69 bước không có điểm; ghi R4 gộp S và F⁺ là lệch plan.
- **Theo nhãn:** thêm B0 và bảng phân tầng theo độ dài [KTP]; đổi cách viết phần định tính.
- **Nhà cung cấp:** chỉ so trong TB; bỏ câu về M1; hạ thành quan sát yếu.
- **α = 0,05:** in tách scaffold và CI tính lại.
- **Lcs:** chỉ cao nhất ở α = 0,1.
- **SWE/TB:** thêm cột PFA; viết lại kết luận.
- **Trần điểm:** ràng buộc ở cả hai mức α; thêm điểm quy chiếu.
- **Làm tròn:** sửa 6 số.
- **§3.1:** ghi rõ và liệt kê đủ các ô vượt α ở cả hai mức.
- **Tự kiểm:** ghi rõ cái nào lưu trong run, cái nào không.
- **Mục plan chưa báo cáo:** thêm trung vị vị trí, CI `post_alarm_share`, phân vị lần rút; k₀ theo scaffold mới ở dạng [KTP].

Ở bản 3, các số đánh dấu [KTP] nói ở trên đã thành run (§8).

## 8. Bản 3: run bổ sung cho các số [KTP]

- Plan `plans/2026-11-03-ktp-supplement.md` (user duyệt 2026-11-03, #39). Run `results/cascade-supp/20261103-185251_seed0` và `results/cascade-retest/20261103-185306_seed0`, commit `6fbc11f`, `code_dirty: false`.
- **Tự kiểm của run bổ sung** (lệch thì lệnh dừng, không ghi run): Δ(C₀.₅ − Gt) gộp trùng hàng `test_post` của `cascade-post`; hiệu nhãn thô trùng hàng `labels` (≤ 1e-12).
- **Run retest mới:** 39/39 hàng của run cũ trùng (≤ 1e-12), kiểm bằng script; thêm 21 hàng.
- **CI bootstrap theo task** của run bổ sung dùng 10.000 lần rút (`p4_eval.cell`, `metrics.REPS`, cố định trong code ở commit `6fbc11f`), như CI cũ ở §2. `params.json` không ghi số này; plan bản duyệt ghi nhầm 2.000.
- **Review code độc lập** (subagent, context sạch): không thấy lỗi định nghĩa hay ước lượng; tự tính lại `strat_diff` bằng cách nhân bản run theo W khớp bảng. Các điểm nhỏ về nhãn hàng (`n_runs`, `method`) ghi ở sổ thực thi, không đổi số.

**Đối chiếu [KTP] → run:**

| Số (mục) | Bản 2 [KTP] | Run | Ghi chú |
|---|---|---|---|
| Tỷ lệ mở của Gt trên run S (§3.3) | 4,5 / 16,2 / 18,6 / 34,9% | 4,5 / 16,2 / 18,6 / 34,9% | mini-SWE-agent / OpenHands / SWE-agent / Terminus2 |
| Trung vị T; tỷ lệ T ≥ 34 (run S mini-SWE-agent) | 16; 8,7% | 16; 8,7% | |
| Ô h = −1 của Gt trên mini-SWE-agent, α = 0,1 | 9/25 | 9/25 | thêm α = 0,05: 3/25 |
| Báo động của Gt rơi đúng bước 34 (mini-SWE-agent) | 86% | 86% (α = 0,1) | thêm α = 0,05: 76% |
| Phần của mini-SWE-agent trong tổng Δ(C₀.₅ − Gt) ròng; Δ khi bỏ | khoảng 70%; ≈ 0,030 | 71%; 0,030 [−0,011; 0,070] (α = 0,1) | **mới:** ở α = 0,05 chỉ 17%, Δ khi bỏ 0,052 [0,027; 0,077] |
| Số giá trị điểm khác nhau khi chấm lại (§3.4) | khoảng 12 | 46 (lần gốc 44) | **sửa:** bản 2 đọc nhầm (script in 12 giá trị phổ biến nhất) |
| Tỷ lệ bước điểm 0 / 100 khi chấm lại | 66% / 15,5% | 66,0% / 15,5% | trên 23.463 bước so được |
| Trung vị T có / không `incorrect`, Terminus2 | 38 / 26 | 38 / 26 | |
| Hiệu nhãn phân tầng, α = 0,1 (L / C₀.₅ / M1 / M1k / B0) | 0,073 / 0,108 / 0,028 / 0,032 / 0,040 | trùng | thêm CI và α = 0,05 |
| Mức mất độ phủ kỳ vọng của bootstrap (§3.5) | 0,006–0,027 | không có | **bỏ:** người review tính tay, không có script |
| Lệch tâm CI phát hiện, α = 0,05 | LLM +0,036…+0,049; rẻ +0,011…+0,015 | LLM +0,036…+0,049; rẻ +0,011…+0,014 | **sửa nhỏ:** cận trên nhóm rẻ là 0,014; Gt và Grand̄ tách riêng |
| Lệch tâm CI của Δ (LLM − rẻ), α = 0,05 | +0,026…+0,030 | +0,026…+0,030 | |
| Oracle nội suy (§3.5) | L 0,244 / M1 0,269; C₀.₅ 0,316 / M1k 0,298 | trùng | thêm 6 cặp |
| Điểm tăng / giảm khi chấm lại (§3.6) | 7,72% / 7,78% | 7,72% / 7,78% | |
| McNemar, run S chạm max p = 100 | 15 so với 2; p = 0,0023 | 15 so với 2; p = 0,0023 | trên 306 run S chấm đủ bước |
| Run S DeepSeek đều thuộc TB (§3.7) | 196 | 192 + 4 | DeepSeek-V3.2 + DeepSeekChat |
| PFA theo task của L trong TB | 0,048 / 0,080 / 0,094 / 0,102 | trùng | DeepSeek-V3.2 / Kimi / Claude / Qwen |
| k₀ theo scaffold (§3.3, §5) | chưa có | 25 / 29 / 72 / 13 | OpenHands / SWE-agent / Terminus2 / mini-SWE-agent; mô tả |
| R4 tách run S / F⁺ (§3.6) | gộp | có | sửa lệch plan Bậc 2 |

**Sửa ngoài các số [KTP]:** câu "trên Terminus2, Gt mở nhiều hơn cổng M1" ở bản 2 là sai và không có run làm căn cứ. Run bổ sung cho thấy cổng M1 mở 41,0% số bước run S của Terminus2, Gt 34,9%. §3.3, bảng §4, gợi ý định vị và §6 đã sửa theo.

**Review 3 vòng (bản 3):**
1. **Đúng/sai:** mọi số mới ở §3.3–§3.7 và §8 kiểm bằng script với đúng hàng của run (không phải phép khớp "bất kỳ ô nào" của bản 1–2).
2. **Thiết kế:** định nghĩa theo plan bổ sung. Hai chỗ khác script của người review (McNemar trên run chấm đủ bước; CI cho hiệu phân tầng) đều đã chốt trong plan trước khi chạy. Không chỉnh định nghĩa cho khớp số cũ.
3. **Phản biện:**
   - "Bản 3 đổi cách đọc Q-gate sau khi thấy run bổ sung?" Phần mô tả theo scaffold đổi vì bản 2 có một câu sai; cách đọc định trước (Q-gate "có") không đổi.
   - "Hiệu nhãn còn sau phân tầng có phải do độ dài còn sót?" Có thể một phần: B0 còn 0,040. Đã ghi ở §3.4.
   - "Gt thắng trên Terminus2 có phải vì PFA cao hơn?" Ở α = 0,1 thì có thể một phần: PFA theo task của Gt trên Terminus2 là 0,114, của C₀.₅ là 0,096. Ở α = 0,05 hai PFA gần bằng nhau (0,038 và 0,037) mà Gt vẫn thắng, Δ = −0,043 [−0,068; −0,018].

**Đính chính sau bản 3** (checkpoint của plan sửa bản thảo, `docs/2026-11-03-manuscript-b/review.md` §1):
- "Cổng M1 hơn cổng ngẫu nhiên chỉ trên OpenHands" sai: ở α = 0,05, CI của SWE-agent cũng loại 0 (+0,169 [0,014; 0,347], 15 run). Đã sửa ở §3.3, bảng §4 và gợi ý định vị.
- Câu "cổng lợi chủ yếu nhờ gọi ít bước hơn" (trong plan sửa bản thảo, không ở báo cáo này) chỉ đúng ở α = 0,05. Ở α = 0,1, phần chọn bước (C₀.₅ − Grand̄ = 0,027) lớn hơn phần gọi ít bước (Grand̄ − L = 0,015, tính trước khi làm tròn).
