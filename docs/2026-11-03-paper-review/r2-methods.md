# Review R2: phương pháp luận và thống kê

Bản thảo: "LLM prefix monitors under split-conformal calibration, with a cheap CUSUM gate" (`manuscript/build/en-short-main.pdf`, 13 trang, kèm supplement 10 trang). Người review: reviewer phương pháp luận và thống kê. Chỉ đọc bài chính, supplement và nguồn markdown `manuscript/en-short/`. Không đọc `results/`, `qcd/`, `plans/`, `docs/`.

Quy ước trong báo cáo:
- **[Đã kiểm]**: tôi tự kiểm (đại số, tính lại, hoặc mô phỏng).
- **[Ý kiến]**: đánh giá của reviewer.
- Script mô phỏng (throwaway) nằm ở `C:\Users\duydz\AppData\Local\Temp\claude\e--paper-ai\62a6c335-8b30-4dc9-94c5-dbeb0fbec27f\scratchpad\review-r2\sim.py` và `C:\Users\duydz\AppData\Local\Temp\claude\e--paper-ai\62a6c335-8b30-4dc9-94c5-dbeb0fbec27f\scratchpad\review-r2\sim2.py`.

---

## 1. Tóm tắt phương pháp và đánh giá

**Phương pháp, theo cách tôi hiểu.**
- Mỗi run sinh ra một statistic theo bước $s_k$. Có bốn loại:
  - M1: CUSUM $W_k$ trên increment LLR xấp xỉ từ GBDT, 49 feature, không có step index;
  - B0: $s_k = k$;
  - L: điểm LLM nguyên $p_k \in [0,100]$;
  - $C_\gamma$: $p_k$ khi $W_k \ge \gamma$, ngược lại $-1$.
- Ngưỡng là cặp $(h, u_h)$, đặt bằng split conformal trên run maximum $M=\max_k s_k$ của các run thành công $S$. Mỗi task trong calibration fold góp một run. Tie-breaking dùng $U\sim$Unif theo run, so sánh lexicographic. Ngưỡng tính riêng cho từng scaffold.
- Mệnh đề 1: với $g$ cố định độc lập với calibration/test, $P(\text{alarm trên run } S \text{ mới}) \le 1 - q/(n+1) \le \alpha$, marginal theo lần rút calibration.
- Đánh giá: 2,226 run CodeTraceBench, 5 outer split (test fold $k$, calibration fold $k+1$, ba fold còn lại để train M1), 5 seed.
  - Endpoint chính: detection rate gộp trên $F^+$ tại $\alpha=0.1$. Detection nghĩa là alarm đầu tiên rơi vào $a \ge \tau$, với $\tau$ là bước đầu tiên bị gán nhãn `incorrect`. Endpoint không tính delay.
  - Kiểm định: sign-flip permutation theo task, hai phía, Holm trong họ 5 contrast.
  - CI: percentile bootstrap theo task, ngưỡng giữ cố định.
  - Mục §7.6 có thêm comparator post hoc (M1k, random/periodic gate, $C_2$, $C_{0.5}$+L2) và một phép so sánh "matched PFA" bằng oracle.

**Đánh giá chung [Ý kiến].**
- Bài viết minh bạch hiếm thấy: tách pre-specified với post hoc, nêu deviation, nêu threats rõ ràng.
- Phần lý thuyết đúng. Mệnh đề 1 và điều kiện $q > n \Leftrightarrow n < 1/\alpha - 1$ đều đúng [Đã kiểm]. Mô phỏng có tie ở 100 và atom $-1$ của gate cho PFA ≈ $1-q/(n+1)$ với $n \in \{15,19,40,81\}$ [Đã kiểm, `sim.py`].
- Các giá trị Holm-adjusted trong Bảng 5 khớp khi tính lại từ p thô [Đã kiểm].
- Ba vấn đề phương pháp làm yếu các kết luận chính:
  1. Toàn bộ suy luận điều kiện trên một bộ ngưỡng calibration cố định. Trong khi đó, mức chênh PFA thực hiện giữa các detector (0.072 so với 0.095) đủ lớn để giải thích gần hết contrast L − M1 tại $\alpha = 0.1$.
  2. LLM được cho biết step index ("The agent has completed k step(s)"), còn M1 cố ý bỏ clock. Vì vậy contrast L/C − M1 lẫn nội dung với clock. M1k, comparator có clock, ngang L.
  3. Phép so sánh "matched false-alarm level" bằng oracle là in-sample. Mô phỏng của tôi tái tạo được gần đúng khoảng cách oracle-vs-conformal của L mà không cần cơ chế "score scale". Do đó nó không thể làm bằng chứng cho giả thuyết ở §8.1.
- Ngoài ra còn các điểm nhỏ hơn: endpoint bỏ qua delay, onset không có sensitivity, các khác biệt quan trọng cho diễn giải (C − random gate, M1k) chưa kiểm định, contribution 3 overclaim, và vài chỗ chưa chính xác trong phát biểu điều kiện.

**Khuyến nghị: Major revision.** Phần lớn các phân tích cần bổ sung rẻ, vì per-step score đã ghi lại; không cần gọi LLM thêm.

---

## 2. Các phát hiện

### M1 — Major — Suy luận điều kiện trên ngưỡng calibration; chênh PFA giữa các detector cỡ bằng effect của L − M1

- **Vị trí:** §6.4 (`06-setup.md:34-36`), §7.1 (`07-results.md:39`), §9 Conclusion validity (`09-threats.md:9`), S2.4 (`02-s2-setup.md:88-90`).
- **Trích dẫn:**
  - "The bootstrap resamples tasks but keeps the calibrated thresholds fixed, so the intervals omit the variability of the calibration draw" (`09-threats.md:9`);
  - "at α = 0.1 it was 0.072 for M1 and 0.095–0.096 for L, L2 and C0.5, so part of a difference in detection may come from M1 spending less of its false-alarm budget" (`07-results.md:39`).
- **Vấn đề:**
  - Với tie-breaking ngẫu nhiên, bất đẳng thức trong Mệnh đề 1 thực ra là **đẳng thức**: $E[\text{PFA}] = 1 - q/(n+1)$ cho **mọi** detector hợp lệ có cùng $n$ [Đã kiểm, `sim.py`]. Theo thiết kế, kỳ vọng marginal của PFA giống nhau cho M1, B0, L và $C_\gamma$. Ước lượng thô của tôi, dùng $n$ ≈ số task $S$/5 theo scaffold, cho giá trị gộp task-weighted khoảng 0.09.
  - Mức 0.072 của M1 so với 0.095 của L vì vậy là dao động có điều kiện theo calibration set (luật Beta; với $n=40$, $\alpha=0.1$, SD của PFA có điều kiện ≈ 0.046 mỗi ô), hoặc là dấu hiệu calibration/test không exchangeable đối với M1 (xem M4). Nó không phải đặc tính "M1 tiêu ít budget".
  - Ước lượng thô [Đã kiểm, ngoại suy tuyến tính, nên là cận trên vì ROC thường lõm]: độ dốc detection–PFA của M1 giữa hai điểm vận hành là (0.276 − 0.191)/(0.072 − 0.035) ≈ 2.3. Đưa M1 lên PFA 0.095 cho detection ≈ 0.276 + 2.3 × 0.023 ≈ 0.329, tức gần bằng L (0.327).
  - Như vậy contrast pre-specified L − M1 = 0.052 (adjusted p = 0.013) có cùng cỡ với phần mà riêng chênh PFA thực hiện có thể tạo ra. Contrast $C_{0.5}$ − M1 (0.094) còn lại khoảng 0.04 sau điều chỉnh thô này.
  - Sign-flip test và bootstrap đều giữ ngưỡng cố định. Chúng trả lời câu hỏi "với đúng các ngưỡng này, detector có khác nhau trên task mới không". Câu hỏi khoa học lại là "*thủ tục* calibrate-rồi-phát-hiện có khác nhau không".
- **Vì sao quan trọng:** RQ1 và câu đầu của abstract/intro ("L detected 0.327 … against 0.276 for M1", "All five pre-specified contrasts were significant") dựa trên contrast này. Ở $\alpha = 0.05$ thì PFA của L và M1 gần nhau (0.037 và 0.035), nên đảo chiều L < M1 không bị ảnh hưởng.
- **Sửa:**
  1. Bổ sung bootstrap lan truyền biến thiên calibration. Mỗi replicate resample task của calibration fold (một run $S$ mỗi task), tính lại $(h,u_h)$, rồi resample task test. Việc này rẻ vì score có sẵn.
  2. Với L, L2, $C_\gamma$ (ngưỡng gate cố định theo M1 của split), B0 và random gate: re-randomize phép gán task–fold, ví dụ 200 hoán vị. Như vậy có phân phối của detection và PFA marginal theo calibration. M1 cần train lại, nhưng có thể dùng ít hoán vị hơn.
  3. Báo cáo contrast có điều chỉnh PFA (xem M5) và giảm nhẹ kết luận RQ1 tại $\alpha = 0.1$ nếu L − M1 không còn vững.
  4. Ghi rõ trong §4.5 và §7.1 rằng kỳ vọng PFA bằng $1-q/(n+1)$ cho mọi detector, để người đọc hiểu chênh PFA thực hiện là nhiễu calibration.

### M2 — Major — LLM được cho biết step index (clock); comparator rẻ trong họ kiểm định không phải comparator mạnh nhất đã biết

- **Vị trí:** S4 prompt (`04-s4-prompt.md:28`), §5.1 (`05a-tier1.md:14`), §5.2 (`05b-tier2-cascade.md:7`), §6.3 (`06-setup.md:28`), §7.6 (`07-results.md:81`).
- **Trích dẫn:**
  - Prompt: "The agent has completed 1 step(s). Probability (0-100) that a decisive mistake has already happened?";
  - §5.1: "any quantity that grows with k acts as a clock that separates the two populations without recognising a change";
  - M1k là "a sensitivity variant of the earlier study and the strongest cheap detector we have".
- **Vấn đề:**
  - Theo chính lập luận của bài, step index là "clock" phân biệt $S$ với $F^+$ (median 25 so với 34 bước) mà không nhận ra change. Vì lý do đó M1 bị cấm dùng $k$.
  - Prompt của L lại nêu $k$ tường minh, và prefix dài dần cũng mã hóa $k$ ngầm.
  - Contrast L − M1 và $C$ − M1 vì vậy so một detector có clock với một detector bị cấm clock. Khi thêm $k$ vào M1 (M1k), detection đạt 0.329 so với 0.327 của L tại $\alpha = 0.1$, và 0.220 so với 0.140 tại $\alpha = 0.05$.
  - M1k thuộc nghiên cứu trước. Nếu hiệu năng của nó đã biết trước khi chốt study plan, thì việc chọn M1 chứ không phải M1k làm comparator rẻ trong họ kiểm định khiến các contrast "LLM > cheap" bị phóng đại.
  - Phần mô tả user message ở §5.2 (`05b-tier2-cascade.md:7`) không nhắc câu đếm bước này.
  - Thêm vào đó, endpoint chấp nhận mọi alarm trong $[\tau, T]$ và statistic là run maximum. Run $F^+$ dài hơn nên có nhiều lần "rút" điểm hơn. Cả hai cơ chế này đều thưởng cho thông tin về độ dài, không phải cho việc nhận ra onset.
- **Vì sao quan trọng:** RQ1 hỏi khả năng "detect the onset of a decisive mistake". Nếu một phần lợi thế đến từ clock, diễn giải đó overclaim. Bằng chứng "detected within 3 steps" (0.080 so với 0.014) cho thấy LLM có phản ứng với nội dung. Tuy vậy, chỉ số này chưa được kiểm định (M6).
- **Sửa:**
  1. Nêu trong §5.2 và §9 rằng prompt chứa step count.
  2. Báo cáo L − M1k và $C_{0.5}$ − M1k bằng cùng sign-flip test, gắn nhãn post hoc.
  3. Mô tả sự phụ thuộc của $p_k$ vào $k$ trên run $S$, và của run maximum vào $T$. Có thể thêm một control "time-shuffled" (hoán vị điểm trong run hoặc so với $\tau$) để tách phần detection do độ dài và vị trí onset khỏi phần do thứ tự nội dung.
  4. Trong nghiên cứu xác nhận, ablate prompt bỏ câu đếm bước trên một mẫu con.
  5. Viết lại contribution 1 và RQ1 cho phù hợp.

### M3 — Major — Phép so sánh "matched false-alarm level" là in-sample, không thực sự matched, và không làm bằng chứng được cho giả thuyết score scale

- **Vị trí:** §7.6 (`07-results.md:83`), §8.1 quan sát thứ hai (`08-discussion.md:7`), S3.7 (`03-s3-results.md:198-216`), abstract (`00-abstract.md:3`, "The analyses point to the saturating score scale").
- **Trích dẫn:**
  - "With an oracle threshold set on the S runs of the test fold itself … L detected 0.397 and 0.220, against 0.323 and 0.212 for M1, so the reversal at the smaller level shrinks to a difference of 0.007";
  - "Second, under oracle thresholds the gap between L and M1 at the smaller level almost vanished".
- **Vấn đề:**
  - (a) Ngưỡng oracle chọn trên chính các run $S$ dùng để đo PFA, kể cả biến $U$ thực hiện của chúng. Vì vậy PFA thực hiện in-sample đánh giá thấp xác suất alarm thật trên run $S$ mới, khoảng $1/(m+1)$ mỗi ô, và lệch nặng hơn khi $m$ nhỏ, lúc $\lfloor\beta m\rfloor \in \{0,1\}$.
  - Tôi mô phỏng một detector kiểu trần: 12% run $S$ chạm 100, cả hai quy tắc đều chỉ chọn $1-u_h$, và không có khác biệt "độ phân giải" nào, với $n, m \sim U\{15..81\}$. Kết quả [Đã kiểm, `sim.py`]:

    | $\alpha$ | Quy tắc | PFA | Detection |
    |---|---|---|---|
    | 0.05 | Conformal | 0.038 | 0.155 |
    | 0.05 | Oracle | 0.037 (in-sample) | 0.243 |
    | 0.1 | Conformal | 0.088 | 0.338 |
    | 0.1 | Oracle | 0.088 (in-sample) | 0.397 |

    Bài báo báo cáo cho L: 0.037/0.140 so với 0.036/0.220 tại 0.05, và 0.095/0.327 so với 0.084/0.397 tại 0.1. Như vậy toàn bộ cỡ "lợi" oracle của L tái tạo được chỉ từ tính lạc quan in-sample.
  - Với statistic liên tục, oracle cũng thổi phồng tương tự: 0.210 → 0.294 [Đã kiểm, `sim2.py`]. Việc M1 chỉ tăng 0.021 trong dữ liệu thật là điểm cần giải thích, không phải bằng chứng.
  - (b) PFA thực hiện ở oracle không khớp giữa các detector: 0.075 (M1), 0.084 (L), 0.086 (random gate) tại β = 0.1; 0.029 (M1), 0.036 (L) tại β = 0.05. Với độ dốc khoảng 2–3, chênh PFA 0.007 tương đương 0.015–0.02 detection. Con số này lớn hơn khoảng cách L − M1 = 0.008 tại β = 0.05.
  - (c) Ngưỡng oracle của L tại β = 0.05 vẫn nằm ở trần (vẫn tie ở 100). Oracle loại bỏ nhiễu calibration chứ không loại bỏ tie, nên quan sát này không phân biệt được giả thuyết "scale" với giả thuyết "nhiễu ước lượng ngưỡng".
- **Vì sao quan trọng:** Đây là một trong ba chứng cứ của §8.1. Kết luận "every LLM-based detector had higher detection than M1 at both levels" ở §7.6 cũng dựa vào nó, và abstract dùng cụm "point to".
- **Sửa:**
  1. Thay oracle bằng cross-fitted oracle: chia run $S$ của test fold thành hai nửa theo task, đặt ngưỡng trên một nửa, đo PFA và detection trên nửa kia.
  2. Hoặc vẽ đường detection theo PFA thực hiện, lấy từ ngưỡng conformal tại nhiều $\alpha$ (ví dụ 0.02–0.2), rồi so detector bằng nội suy ở cùng PFA *out-of-sample*.
  3. Bỏ quan sát thứ hai khỏi §8.1, hoặc viết lại kèm cảnh báo trên.
  4. Đổi "point to" trong abstract thành "are consistent with".
  5. Một kiểm tra rẻ và trực tiếp hơn cho giả thuyết scale, dùng score có sẵn: thêm khóa phụ tất định trước $U$, ví dụ số bước đạt điểm max tính đến bước $k$, hoặc trung bình điểm của prefix. Statistic theo bước là $(p_k, c_k, U)$, với $c_k$ không giảm. Guarantee vẫn giữ vì run maximum lexicographic vẫn là một hàm cố định của run. Nếu detection tại $\alpha = 0.05$ hồi phục, đó là chứng cứ cho cách giải thích "độ phân giải".

### M4 — Major (có thể hạ xuống Minor nếu làm rõ) — Tính độc lập của $g$: kiểm tra γ "không dùng pilot" vẫn dùng model đã train trên test/calibration fold của split; cần nêu model nào sinh $W_k$ cho run calibration

- **Vị trí:** §5.3 (`05b-tier2-cascade.md:17`), §6.3 (`06-setup.md:30`), §7.6 (`07-results.md:87`), §8.4 (`08-discussion.md:19`), S2.3 (`02-s2-setup.md:73`).
- **Trích dẫn:**
  - "a rule that avoids them selects a different level" (`05b-tier2-cascade.md:17`);
  - S2.3: "the rule applied to each split k on the S runs of its three training folds, without the pilot, with $W_k$ taken from the split in which each run is a test run".
- **Vấn đề:**
  - (a) Với split $k$, một run thuộc training fold $j$ có $W_k$ lấy từ model của split $j$. Model đó train trên các fold khác $j$ và $j+1$, tức là có cả fold $k$ (test) và fold $k+1$ (calibration) của split $k$. Ví dụ với $k = 0$, fold 2 được chấm bằng model train trên {4, 0, 1}.
  - Như vậy quy tắc γ = 2 *không* độc lập với calibration/test run của split. Câu "avoids them" sai về mặt kỹ thuật. Mức rò rỉ nhỏ, vì chỉ đi qua open share trên bước $S$, nhưng $C_2$ đang được trình bày như cấu hình "sạch".
  - (b) Cũng câu đó gợi ý rằng mã lưu một $W_k$ cho mỗi run, lấy từ split mà run là test run. Nếu calibration của M1 và của gate trong $C_\gamma$ ở split $k$ cũng lấy $W_k$ của run calibration theo cách này, tức từ model của split $k+1$, thì có hai hệ quả:
    - statistic calibration và statistic test đến từ hai model khác nhau, nên các cặp không còn exchangeable;
    - model của split $k+1$ train trên {k+3, k+4, k}, nên đã thấy test fold $k$.
    
    Bài báo không nói rõ điều này. Kiểm tra khớp $10^{-9}$ với nghiên cứu trước (`06-setup.md:23`) không giải quyết được, vì nó chỉ xác nhận cùng thủ tục. Điều này có thể liên quan đến PFA thấp bất thường của M1 (M1).
  - (c) Ở chiều ngược lại [Ý kiến], điều kiện "g fixed independently of the calibration and test runs" là đủ nhưng không cần. Chỉ cần $g$ phụ thuộc vào calibration và test run qua một hàm đối xứng, như lập luận full conformal. Pilot được rút theo stratum, độc lập với fold, nên γ* vẫn giữ exchangeability *trong benchmark* theo nghĩa phân phối. Cái mất đi là guarantee cho run triển khai thật, vốn không nằm trong pilot.
- **Vì sao quan trọng:** Đây là tiền điều kiện của chính guarantee mà bài báo lấy làm đóng góp.
- **Sửa:**
  1. Nêu rõ trong §6.2 rằng $W_k$ của run calibration (cho M1 và gate của $C_\gamma$) do model của split $k$ sinh ra.
  2. Cho quy tắc γ trên training fold, dùng $W_k$ in-sample của model split $k$ (và nêu thiên lệch), hoặc dùng statistic inner-CV của chính split. Sửa "avoids them" thành mô tả chính xác.
  3. Thêm một câu về điều kiện đối xứng, nói rõ cái gì còn và cái gì mất với γ* lấy từ pilot.

### M5 — Minor — Endpoint không tính delay; các tuyên bố về delay và giá trị thực tế chưa được kiểm định

- **Vị trí:** §4.5 (`04-problem.md:23`), §7.3 Delay (`07-results.md:51`), §7.6 (`07-results.md:91`), Bảng S5 (`03-s3-results.md:142-150`).
- **Trích dẫn:**
  - "The endpoint does not penalise delay: any alarm between τ and T counts as a detection";
  - "The LLM-based detectors raised their alarms closer to the onset".
- **Vấn đề:**
  - Một alarm ở bước cuối được tính như alarm ngay tại onset. Chỉ số thực dụng $(T-a)/T$ chỉ là 0.122 ($C_{0.5}$) so với 0.104 (M1) và 0.103 (L), trên mức tối đa 0.559. Chênh lệch này không có CI.
  - "Within 3/10 steps" được định nghĩa trên mọi run $F^+$, nên ghép cặp được, nhưng không có CI hay kiểm định. Câu "closer to the onset" vì vậy là mô tả mà đọc như một kết quả.
- **Vì sao quan trọng:** Với một monitor trong harness, giá trị nằm ở số bước tiết kiệm được. Endpoint hiện tại cũng thưởng cho clock (M2).
- **Sửa:**
  1. Thêm CI bootstrap ghép cặp và sign-flip test (gắn nhãn secondary/exploratory) cho detection-within-$d$, với $d \in \{3, 10\}$ đã pre-specified, và cho $(T-a)/T$.
  2. Vẽ đường detection-within-$d$ theo $d$.
  3. Đề xuất endpoint có tính delay làm co-primary cho nghiên cứu xác nhận.
  4. Viết lại câu ở §7.3 thành mô tả có CI.

### M6 — Minor — Định nghĩa onset ($\tau$ = `incorrect` đầu tiên) chưa có phân tích độ nhạy, thiếu thống kê mô tả cần thiết

- **Vị trí:** §4.2 (`04-problem.md:11`), §9 Construct validity (`09-threats.md:5`).
- **Trích dẫn:** "The onset τ is the first step labelled `incorrect`; `unuseful` labels are ignored."
- **Vấn đề:**
  - Run $S$ có thể chứa bước `incorrect`, tức lỗi đã được sửa. Khi đó `incorrect` đầu tiên trong $F^+$ có thể là lỗi sửa được, không phải lỗi quyết định. Hệ quả là detection bị nới (alarm sau một lỗi vặt vẫn tính) và delay $a-\tau$ bị thổi phồng.
  - Bài báo không báo cáo:
    - tỷ lệ run $S$ có ít nhất một bước `incorrect`;
    - phân phối $\tau/T$ (chỉ suy ra được trung bình 0.441 từ con số 0.559);
    - số bước `incorrect` trong mỗi run $F^+$.
  - Kết quả PFA trên các run $S$ không có `incorrect` (0.063 so với 0.067) là dấu hiệu tốt, nhưng chưa đủ.
- **Sửa:**
  1. Báo cáo các mô tả trên.
  2. Chạy lại endpoint (rẻ) với ít nhất một định nghĩa thay thế, ví dụ `incorrect` cuối cùng, hoặc `incorrect` đầu tiên trong một chuỗi ≥ 2 bước `incorrect` liên tiếp, hoặc `incorrect` đầu tiên sau đó không còn bước "correct". Cho thấy thứ tự các detector có giữ nguyên không.

### M7 — Minor — Phát biểu guarantee cần chính xác hơn

- **Vị trí:** §2.2 (`02-background.md:13`), §4.1 (`04-problem.md:7`), §4.4–4.5 (`04-problem.md:19, 25-27`), §5.3 (`05b-tier2-cascade.md:11-15`), intro (`01-introduction.md:12`).
- **Các điểm:**
  1. **Đơn vị exchangeability.** "Suppose the calibration runs and a new successful run … are exchangeable" (Mệnh đề 1) nên phát biểu theo hai tầng:
     - task exchangeable, chẳng hạn i.i.d. từ phân phối task của scaffold có điều kiện là có ít nhất một run $S$;
     - mỗi task góp một run $S$ rút **đều** và độc lập (bài chỉ viết "drawn using the seed", chưa nói "uniformly").
     
     Khi đó $E[A_t/n_t]$ của một test task ≤ α, đúng là đại lượng mà PFA task-weighted ước lượng. Cũng nên nói rằng guarantee là marginal theo hỗn hợp backbone trong scaffold. Một deployment chỉ dùng một backbone (ví dụ chỉ GPT-5) không được bảo đảm. Hiện bài chỉ nói "subgroups of tasks".
  2. **Đẳng thức.** Với tie-breaking liên tục, $P = 1 - q/(n+1)$ đúng bằng, không chỉ ≤. Nên nêu, vì hệ quả của nó cho việc diễn giải PFA (M1).
  3. **"if and only if".** Ở `02-background.md:13` ("A run alarms at some step if and only if (M, U) exceeds the threshold pair") chỉ đúng cho luật không có gate. Với $C_\gamma$ có thêm điều kiện "open gate ($s_k \ge 0$)" (`05b-tier2-cascade.md:11`), khi $h = -1$ (đa số run calibration không mở gate) thì chỉ còn chiều "chỉ nếu". Guarantee vẫn đúng, nhưng trở nên bảo thủ, và trong các ô đó $C_\gamma$ thành "M1 với ngưỡng γ", LLM không đóng vai trò gì. PFA giảm từ 0.096 xuống 0.059 khi γ tăng lên 8 (Bảng S4) khớp với giả thuyết có các ô $h=-1$. Nên báo cáo số ô $h=-1$ (và ô ngưỡng trung gian) cho từng $C_\gamma$, cạnh Bảng S7.
  4. **Intro.** Cụm "fixed before calibration" (`01-introduction.md:12`) dễ hiểu theo nghĩa thời gian. Nên đổi thành "fixed independently of the calibration and test runs".
  5. **Nit.** L2 tại $k = 1$ cần $p_0$; định nghĩa nó (ví dụ $p_0 = 0$).

### M8 — Minor — Kiểm tra PFA theo scaffold không phải kiểm tra validity

- **Vị trí:** §7.1 (`07-results.md:39`), §8.4 (`08-discussion.md:19`), S3.1 (`03-s3-results.md:119-125`).
- **Trích dẫn:** "6 of the 20 cells … exceeded α = 0.1 in point estimate … no interval lay entirely above α".
- **Vấn đề:**
  - CI resample task test với ngưỡng cố định, nên nó là CI cho PFA *có điều kiện* trên calibration set. Theo luật Beta, PFA có điều kiện vượt α là chuyện hợp lệ, với SD khoảng 0.03–0.06 mỗi ô ở $n$ = 15–81. Do đó "no interval above α" không kiểm tra được guarantee marginal.
  - Có 20 ô nên còn vấn đề multiplicity.
  - Giá trị kỳ vọng chính xác mỗi ô, $1-q/(n+1)$, dao động từ 0.0625 ($n = 15$) đến ≈ 0.098, nhưng không được báo cáo.
- **Sửa:**
  1. Báo cáo $1-q/(n+1)$ theo ô, cùng khoảng dự đoán cho PFA quan sát dưới luật Beta-binomial (hoặc dưới re-randomization fold, M1).
  2. Diễn đạt kết quả là "phù hợp với guarantee", không phải "guarantee held".
  3. Thêm PFA theo họ task (SWE/TB) trong OpenHands và mini-SWE-agent, và theo backbone. Đây là các subgroup mà guarantee không phủ nhưng người dùng sẽ hỏi.

### M9 — Minor — Các khác biệt mang trọng lượng diễn giải nhưng chưa kiểm định; control gate chưa khớp ngân sách

- **Vị trí:** contribution 2 (`01-introduction.md:25`), §7.6 (`07-results.md:81`), §8.2 (`08-discussion.md:11`), §7.3 (`07-results.md:47, 53`).
- **Trích dẫn:** contribution 2: "control gates that separate the effect of querying fewer steps from that of choosing which steps to query".
- **Vấn đề:**
  - Phép "tách" này dựa trên các chênh lệch chưa kiểm định: $C_{0.5}$ − random = 0.033 tại $\alpha = 0.1$, chủ yếu ở OpenHands, và 0.017 tại 0.05.
  - Ngân sách random gate không khớp: 7.0 so với 7.7 call trên run $S$, và 9.8 so với 18.6 trên run $F^+$.
  - Chưa rõ realization của random gate cố định theo seed hay được trung bình qua nhiều lần rút. Với 5 seed, nhiễu Monte Carlo của random gate cộng thêm vào so sánh.
  - Các khác biệt khác cũng chỉ mô tả mà được dùng để diễn giải: γ-sweep ("every γ ≥ 0.5 … at or above 0.334"), M1k so với L/C, và mọi khác biệt theo scaffold ("No per-scaffold tests were run").
- **Sửa:**
  1. Báo cáo $C_{0.5}$ − random gate, $C_{0.5}$ − M1k và L − M1k bằng cùng sign-flip test, kèm CI, gắn nhãn exploratory/post hoc.
  2. Trung bình random gate qua nhiều realization (ví dụ 100 cho mỗi seed).
  3. Vẽ "random-gate frontier", tức detection theo số call với xác suất mở $p \in \{0.05, 0.1, …, 1\}$, đặt cạnh đường $C_\gamma$. Đây là control đúng cho câu hỏi "chọn bước nào". So hai đường ở cùng ngân sách, tốt nhất theo cả call trên $S$ lẫn trên $F^+$.
  4. Thêm CI cho chênh lệch theo scaffold, và một thống kê heterogeneity (ví dụ stratified permutation test cho tương tác scaffold × detector).
  5. Viết lại contribution 2 thành "descriptive controls suggesting …".

### M10 — Minor — Contribution 3 overclaim và thiếu bằng chứng trong bài

- **Vị trí:** `01-introduction.md:26`, `01-introduction.md:10`.
- **Trích dẫn:**
  - "Evidence that a cheap feature-based detector saturates on this task (a flat learning curve)";
  - "Doubling its training data from 50% to 100% added only 0.008 [−0.005, 0.021] detection".
- **Vấn đề:**
  - Learning curve phẳng theo lượng dữ liệu, *với một tập feature cố định*, không chứng minh được rằng "a cheap feature-based detector saturates". Chính M1k (thêm một feature) tăng 0.053 tại $\alpha = 0.1$ và 0.029 tại 0.05.
  - Bằng chứng (đường cong, thiết kế, số seed) không được trình bày trong bài hay supplement. Nó chỉ được trích từ nghiên cứu trước mà citation còn "TBD".
- **Sửa:** Viết lại thành "M1's detection did not increase when its training data doubled (50%→100%); adding a step-index feature did", thêm bảng hoặc hình learning curve vào supplement, hoặc bỏ contribution này.

### M11 — Minor — Abstract và kết luận thiếu cảnh báo then chốt

- **Vị trí:** `00-abstract.md:3`, `10-conclusion.md:3-5`, `08-discussion.md:23`.
- **Vấn đề:**
  1. Abstract nói "split-conformal calibration, which bounds the expected probability of any false alarm … by α" rồi trình bày $C_{0.5}$ làm kết quả nổi bật. Abstract không nhắc rằng tiền điều kiện chỉ thỏa xấp xỉ cho $C_{0.5}$ (γ* chọn trên pilot chồng lấn), cũng không nhắc rằng PFA run-level của $C_{0.5}$ là 0.1005.
  2. "detected 0.327 of failed runs" và "Every detector missed more than half of the failed runs" nên đổi thành "failed runs with a labelled onset ($F^+$)". 539 run $F^0$ (35% số run thất bại) bị loại, và alarm rate trên chúng chưa được báo cáo.
  3. Cụm "point to the saturating score scale" quá mạnh so với "hypothesis" ở §8.1 (xem M3).
  4. Câu "the gated monitor did not differ significantly from it" ($\alpha$ = 0.05: 0.021 [−0.013, 0.053]) không nên đọc là tương đương. CI không loại trừ chênh lệch tới khoảng 0.05; nên nêu MDE.
- **Sửa:** Thêm một mệnh đề cảnh báo cho mỗi điểm.

### M12 — Minor — Thiếu báo cáo biến thiên theo seed, độ lặp của LLM và độ nhạy theo cỡ calibration

- **Vị trí:** §6.4 (`06-setup.md:34`), S2.4 (`02-s2-setup.md:85`), §9 (`09-threats.md:3, 9`).
- **Vấn đề:**
  - S2.4 nói metric được "summarised as mean ± SD over the five seeds", nhưng không bảng nào có SD.
  - Với L ở trần, biến thiên giữa các seed (do lần rút calibration và $U$) có thể lớn và là thông tin trực tiếp về độ ổn định của thủ tục.
  - LLM chỉ được gọi một lần, không đo test-retest. Điều này không ảnh hưởng validity (nhiễu i.i.d. của provider vẫn giữ exchangeability), nhưng ảnh hưởng reproducibility và độ biến thiên của detection.
  - Không có phân tích theo cỡ calibration $n$. Đây là điểm then chốt cho deployment, vì scaffold như SWE-agent chỉ có $n$ = 15–19.
  - Không có phân tích power hay MDE.
- **Sửa:**
  1. Thêm SD theo seed vào Bảng 4 và Bảng 6.
  2. Chấm lại một mẫu con nhỏ (vài trăm bước) để báo cáo mức lặp lại của $p_k$. Khoản này rẻ, nhưng phải tuân ràng buộc ngân sách của tác giả; nếu không làm được thì giữ là limitation.
  3. Subsample task calibration xuống $n \in \{10, 20, 40\}$ và báo cáo detection/PFA.
  4. Nêu MDE với cỡ mẫu hiện có (khoảng 0.04–0.05 theo độ rộng CI).
  5. Cân nhắc phương pháp conformal phân cấp, dùng mọi run $S$ của task calibration (ví dụ Dunn, Wasserman & Ramdas, "Distribution-free prediction sets for two-layer hierarchical models", JASA — **chưa xác minh**, tác giả cần tự tra). Lấy một run mỗi task làm bỏ phí dữ liệu, và ở trần thì $u_h$ phụ thuộc vào $U$ của rất ít run.

### M13 — Minor — Cost model: sai số đo được cho L có thể không đại diện cho call có gate

- **Vị trí:** §5.4 (`05b-tier2-cascade.md:21`), §7.2 (`07-results.md:43`), §7.6 (`07-results.md:89`).
- **Trích dẫn:** "an underestimate of about 19%"; "0.00099 USD against 0.00189 USD (53%)".
- **Vấn đề:**
  - Sai số 19% được đo trên luồng gọi ở mọi bước. Với call có gate, các khoảng hở giữa các call dài hơn (cache có thể hết hạn hoặc bị evict), nên sai số có thể khác và có thể lớn hơn. Tỷ lệ 53% hoàn toàn dựa trên mô hình.
  - Open share thực hiện trên run $S$ (7.7/29.4 ≈ 0.26) vượt mục tiêu 25% của luật γ*. Đây không phải lỗi validity, nhưng nên nêu.
- **Sửa:** Báo cáo cận trên chi phí của $C_{0.5}$ với giả định toàn bộ prefix là cache miss sau mỗi khoảng hở, cạnh ước lượng hiện tại, và kèm CI cho tỷ lệ call và chi phí.

### M14 — Minor — Không kiểm chứng được study plan và timeline

- **Vị trí:** §6.2 (`06-setup.md:19`), §6.4 (`06-setup.md:36`), §9 (`09-threats.md:3`), S2.3 (`02-s2-setup.md:75`).
- **Vấn đề:**
  - Bài nói nhiều lần "fixed in the study plan before full scoring", "deviation from the study plan", "rule … written into the study plan before the pilot finished", và rằng đã có một in-sample detection check trên pilot cho mọi γ trước khi áp luật.
  - Reviewer không có plan (ngày, hash, nơi lưu) để đối chiếu. Thứ tự giữa freeze plan, chấm pilot, xem detection pilot, chọn γ*, chấm toàn bộ, đánh giá và các phân tích post hoc chỉ suy ra được từ văn bản rải rác.
  - Việc đổi một phía thành hai phía là bảo thủ, nên không đáng lo. Điểm cần làm rõ là các lựa chọn khác (variant L2, họ kiểm định, γ grid) có được chốt *sau* khi xem kết quả LLM trên pilot hay không. Câu "before full scoring" chưa loại trừ khả năng đó.
- **Sửa:**
  1. Công bố plan có timestamp (OSF, hoặc commit hash trong artifact).
  2. Thêm một timeline ngắn có ngày giờ vào S2.
  3. Nói rõ những gì đã xem trên pilot (điểm LLM? detection theo detector nào?) trước khi chốt từng thành phần.

### M15 — Nit — Trọng số của endpoint chính

- **Vị trí:** §4.5 (`04-problem.md:23`), §6.4.
- **Vấn đề:**
  - Detection gộp có trọng số theo run, trong khi ràng buộc PFA có trọng số theo task. Task có nhiều run $F^+$ (Terminus2 trung bình 2.1 run/task) chiếm tỷ trọng lớn hơn.
  - Sign-flip test trên $\sum_t D_t$ (không studentize) hợp lệ dưới giả thiết $D_t$ độc lập, đối xứng, hoặc tiệm cận cho trung bình 0, có điều kiện trên ngưỡng. Nên phát biểu H0 tường minh và nói rằng test điều kiện trên mọi run $S$ (tức trên ngưỡng).
- **Sửa:** Thêm detection task-weighted làm sensitivity, và một câu phát biểu H0 ở §6.4.

---

## 3. Những điểm đã kiểm và thấy đúng

- Điều kiện $q > n \Leftrightarrow n < 1/\alpha - 1$, với ngưỡng $n \ge 9$ (α = 0.1) và $n \ge 19$ (α = 0.05) [Đã kiểm, đại số].
- Mệnh đề 1 và proof sketch đủ cho chiều "alarm ⇒ $(M,U) > (h,u_h)$" và cho rank đều. Mô phỏng có điểm nguyên, trần 100, gate đóng ($-1$) và luật open-gate cho PFA ≈ $1-q/(n+1)$ [Đã kiểm, `sim.py`: ví dụ $n = 40$, α = 0.1: 0.0965 so với 0.0976; $n = 19$, α = 0.05: 0.0479 so với 0.0500].
- Holm-adjusted p ở Bảng 5 khớp khi tính lại từ p thô, cả hai họ [Đã kiểm].
- Việc dùng PFA task-weighted làm estimand của guarantee (một run $S$ rút đều từ một task mới) đúng về logic. PFA run-level đúng là không bị guarantee chặn.
- Replay $C_\gamma$ từ một lượt chấm điểm không làm hỏng validity: monitor stateless, các detector ghép cặp trên cùng một realization. Carry-forward cho score thiếu hoặc bị từ chối là một phần của $g$, áp dụng như nhau cho calibration và test, nên giữ được exchangeability.
- Cấu trúc ghép cặp của sign-flip test (cùng $U$ và cùng lần rút calibration theo seed cho mọi detector; cluster theo task, kể cả qua các scaffold) đúng.
