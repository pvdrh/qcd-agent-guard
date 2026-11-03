# Plan — Bậc 2 sau review độc lập: phân tích lại trên điểm đã có và test–retest DeepSeek

- **Trạng thái:** user duyệt 2026-11-03; thực thi native trên `main`.
- **Thực thi (2026-11-03):** bước 0–7 xong.
  - Run `results/cascade-post/20261103-162445_seed0` và `results/cascade-retest/20261103-175059_seed0` (commit `91ac794`, `code_dirty: false`).
  - Chấm lại tốn 1,47 USD.
  - Báo cáo `docs/2026-11-03-post-review/report.md` (bản 2, sau review độc lập `review-independent.md`). User chọn định vị B (#39); số [KTP] chạy lại theo `plans/2026-11-03-ktp-supplement.md`.
- **Căn cứ:**
  - Review độc lập `docs/2026-11-03-paper-review/summary.md`, các chủ đề T1–T3 và T5–T7.
  - Quyết định của user (#38, 2026-11-03): làm Bậc 2 trước, rồi mới chọn cách định vị bài; dùng 3,75 USD DeepSeek còn lại cho test–retest trên một tập con.
- **Tính chất:** đây là phân tích **hậu nghiệm**, thiết kế sau khi đã thấy kết quả chính (`results/cascade-eval/20261103-013308_seed0`) và báo cáo review. Mọi biến thể, tham số, họ kiểm định và cách đọc dưới đây chốt **trước khi chạy**. Báo cáo sẽ in hết kết quả, kể cả kết quả bất lợi. Fold test đã mở từ P4, nên không có kết quả nào ở đây là đánh giá mù.

## 1. Mục tiêu và tiêu chí xong (DoD)

**Mục tiêu.** Trả lời bốn câu hỏi mà cách định vị bài phụ thuộc vào:

- **Q-clock (T1):** phần lợi của L/C₀.₅ so với M1 có còn không khi bộ dò rẻ cũng có "đồng hồ" (M1k), hoặc khi cổng chỉ là thời gian?
- **Q-gate (T2):** cổng M1 có chọn được bước giàu thông tin hơn một cổng ngẫu nhiên hay một cổng theo thời gian có cùng tỷ lệ mở không?
- **Q-ceiling (T3):** khi phá hòa bằng thông tin trong run, thay cho U ngẫu nhiên, hoặc khi tích lũy p_k, phát hiện của L ở α = 0,05 có tăng không?
- **Q-robust (T6):** kết luận chính có giữ được không khi CI tính cả biến thiên của bước calibration, và khi điểm LLM được chấm lại?

**Xong khi có:**

1. Run `results/cascade-post/<ts>_seed0` (`code_dirty: false`). Trước khi ghi bất kỳ số mới nào, evaluator nhanh phải tái tạo được detection, premature, missed, `pfa_task`, `pfa_run` của **mọi** detector trong run chính (phạm vi all, cả hai α, sai lệch ≤ 1e-9). Run gồm các phân tích A–G ở mục 4.
2. File điểm chấm lại `…/llm/deepseek-flash-v1-retest/scores.jsonl` và run `results/cascade-retest/<ts>_seed0` (`code_dirty: false`), gồm các chỉ số R1–R5 ở mục 4H. Params ghi số dư trước và sau, snapshot model mà API trả về, `conc` và khung giờ chấm.
3. Phân tích định tính 30 run (mục 4I): file `docs/2026-11-03-post-review/qualitative.md`, ghi run ID và nhãn.
4. Báo cáo `docs/2026-11-03-post-review/report.md`:
   - trả lời Q-clock, Q-gate, Q-ceiling, Q-robust theo cách đọc định trước ở mục 4J;
   - qua review 3 vòng (§6) và một lượt review độc lập bằng subagent;
   - số trong báo cáo kiểm bằng script với hai run trên.
5. User đọc báo cáo và chọn cách định vị bài. Plan này **không** sửa bản thảo.

## 2. Giả định và ẩn số

**Đã giải trước khi viết plan:**

- **Giá và giờ thấp điểm DeepSeek** (trang giá, đọc 2026-11-03 08:00 UTC):
  - cao điểm 01:00–04:00 và 06:00–10:00 UTC, thứ Hai–thứ Sáu; mọi giờ khác là thấp điểm, giá bằng một nửa;
  - `deepseek-flash` trỏ tới DeepSeek-V4.1-Flash-1017;
  - giá thấp điểm giống bảng đã dùng (0,003 / 0,15 / 0,6 USD mỗi 1M token).
- **Không có test–retest miễn phí:** `scores.jsonl` có 92.886 dòng, 92.886 khóa (traj_id, k) duy nhất, tức pilot không bị chấm hai lần.
- **Metadata có sẵn trong `runs.parquet`:**
  - `bench`: SWE 549 run, TB 1.677 run; F⁺ gồm SWE 90, TB 922.
  - `model`: 6 backbone; DeepSeek-V3.2 và DeepSeekChat cộng lại 394 run, khớp với bài.
  - `incorrect_steps`: 33,9% run S có ít nhất một bước `incorrect`.
- **Thống kê M1k từng bước** có ở `results/p4-ablate-final/20261022-135006_seed0`, đã nạp trong `qcd/cascade.py`.

**Còn mở, xử lý trong lúc thực thi:**

- **Snapshot model ngày 2026-11-02:** chưa biết có giống hôm nay không, vì lần chấm cũ không ghi trường `model` của phản hồi.
  - Giả định là giống: alias đã trỏ tới bản 1017 từ trước 2026-11-02.
  - Lần chấm lại sẽ ghi `model` và `system_fingerprint` (nếu API trả về). Báo cáo nêu rõ chênh lệch giữa hai lần có thể gồm cả việc đổi model.
- **Cache theo tiền tố còn ấm hay không:** chỉ ảnh hưởng chi phí.
  - Bộ chặn ngân sách đo chi phí thật từ `usage`.
  - Nếu chỉ đủ tiền cho một phần mẫu thì dừng ở đó. Mẫu đã được xáo trước, nên phần đã chấm vẫn là mẫu ngẫu nhiên.
- **Thời gian chạy** của bootstrap tính lại calibration và 100 lần rút cổng ngẫu nhiên: ước dưới 1 giờ CPU nhờ rút gọn mỗi run về vài cặp (max trước τ, max từ τ). Bước 2 đo thật trước khi chạy đầy đủ.

## 3. Phương án đã cân nhắc

- **Dùng 3,75 USD vào đâu:**
  - **(a) Test–retest cùng prompt, chọn.** User đã đồng ý. Phương án này kiểm trực tiếp giả định "replay chính xác" của C_γ (§6.5, §9) và đo nhiễu đo lường của điểm.
  - **(b) Chấm lại không có dòng "completed k step(s)".** Không loại được "đồng hồ", vì LLM vẫn thấy toàn bộ prefix nên tự biết độ dài run. Muốn so trên tập con thì phải đổi thủ tục calibration. Không làm.
  - **(c) Điểm liên tục (logprobs) trên tập con.** Ở α = 0,05, calibration cần n ≥ 19 task mỗi ô, mà tập con khoảng 35% thì nhiều ô sẽ không có ngưỡng. Không làm. Phần Q-ceiling được kiểm miễn phí ở mục 4D.
- **Đánh giá lại các detector:**
  - **(a) Chạy lại vòng lặp của `cascade.evaluate`:** đơn giản, nhưng chậm với 100 lần rút cổng ngẫu nhiên × bootstrap.
  - **(b) Rút gọn mỗi run, chọn.** Với một ngưỡng (h, u_h) cố định:
    - run S báo động ⇔ có bước mở với (s_k, U) > (h, u_h) ⇔ (M⁺, U) > (h, u_h), với M⁺ là max trên các bước mở;
    - run F⁺ phát hiện ⇔ (pre⁺, U) ≤ (h, u_h) hoặc không có bước mở trước τ, **và** (post⁺, U) > (h, u_h).
    - Cách này nhanh và vector hóa được. Tính đúng được kiểm bằng cách tái tạo chính xác run chính (DoD 1).
- **Bỏ khỏi phạm vi:**
  - Độ nhạy theo nhãn Traverse: cần tải bộ dữ liệu mới; ghi thành hạn chế.
  - Định nghĩa onset khác (ví dụ `unuseful`): `runs.parquet` chỉ lưu `incorrect_steps`.
  - Chấm F⁰: cần gọi LLM, không đủ tiền.
  - Detector stacking.

## 4. Thiết kế (chốt trước khi chạy)

Thủ tục chung giữ nguyên như run chính:
- fold, vai trò outer, 5 seed, một run S mỗi task khi calibration;
- α ∈ {0,05; 0,1}, ngưỡng theo scaffold, U = `tie_u(seed, traj_id)`;
- metric và bootstrap của `p4_eval`, sign-flip test của `metrics.perm_test` (100.000 vector dấu dùng chung, seed 0).

### A. Đồng hồ (Q-clock)

- **Cổng thời gian `Gt`:** mở ở bước k ≥ k₀. k₀ chọn bằng đúng quy tắc của γ\*: k₀ nhỏ nhất mà cổng mở ở ≤ 25% số bước của 60 run S pilot. Ghi k₀ vào params. Thống kê cổng: s_k = p_k khi mở, −1 khi đóng (như `gated`).
- **Cổng M1k `CK`:** s_k = p_k nếu W^{M1k}_k ≥ γ_K, ngược lại −1. γ_K chọn theo cùng quy tắc trên lưới GAMMAS, với W của split mà run là test. Chỉ mô tả, không vào họ kiểm định.
- **Đường cong mô tả:**
  - `Gt` theo k₀ ∈ {1, 2, 3, 5, 8, 12, 16, 20, 25, 30, 40};
  - `CK` theo γ ∈ GAMMAS.

### B. Cổng ngẫu nhiên (Q-gate)

- **`Grand`:** q ∈ {0,05; 0,1; 0,15; 0,2; 0,24; 0,3; 0,4; 0,5; 0,75}, R = 100 lần rút mỗi (q, seed).
  - Lần rút d dùng U = `tie_u(f"{seed}#{d}", f"{traj}:{k}")`.
  - Riêng d = 0 dùng `tie_u(seed, f"{traj}:{k}")`, để tái tạo `Grand` của run chính khi q = 0,24 (kiểm trong DoD 1).
- **`Grand̄`:** detector "kỳ vọng" lấy f_r = trung bình chỉ báo phát hiện của run r qua 5 seed × 100 lần rút, ở q = 0,24.
- **Frontier:** phát hiện, PFA, số lời gọi mỗi run S và F⁺ theo q (trung bình qua lần rút, kèm phân vị 2,5–97,5 qua lần rút). Vẽ cùng C_γ, `Gt` và `CK` trên trục số lời gọi mỗi run S.

### C. So sánh khớp PFA

- **Oracle khớp chính xác:** trong mỗi ô (seed, fold test, scaffold), nội suy ngẫu nhiên hóa giữa hai ngưỡng kề nhau để PFA theo task của ô bằng **đúng** β. Tính cho β ∈ {0,01; 0,02; …; 0,20} và in đường phát hiện–PFA.
- Ngưỡng oracle đặt trên chính run S của fold test, nên là phân tích trong mẫu và chỉ mô tả. Báo cáo cũng thay cụm "matched false-alarm level" cũ bằng mô tả đúng (A2).

### D. Trần điểm (Q-ceiling)

- **`Lm`:** s_k = p_k + m̄_k/101, với m̄_k là trung bình p_1..p_k. Thứ tự giữ nguyên theo p_k và phá hòa bằng m̄_k. Vẫn là hàm của prefix, nên đảm bảo vẫn đúng.
- **`Lcs`:** W_0 = 0, W_k = max(0, W_{k−1} + p_k/100 − 0,5). Tham số c = 0,5 cố định, không tune.
- **Theo nhãn (X8, D5):** trên run S, tách theo việc run có ít nhất một bước `incorrect` hay không, rồi báo cáo:
  - tỷ lệ có max p = 100;
  - PFA (trên run, theo task) của M1, M1k, L, L2, C₀.₅;
  - các ô α = 0,05 và 0,1, ngưỡng của run chính.

### E. Độ vững (Q-robust)

- **Bootstrap tính lại calibration:**
  - B = 2.000 lần rút; trong mỗi fold rút lại task có hoàn lại, cỡ fold giữ nguyên; seed 0.
  - Cùng một ma trận đếm dùng cho mọi detector, nên các so sánh là ghép cặp.
  - Ở mỗi lần rút, tính lại ngưỡng từ run S calibration đã rút, kể cả lần rút một run mỗi task theo seed, rồi tính phát hiện và PFA.
  - Cho CI 95% percentile của Δ trung bình qua 5 seed với: năm so sánh của họ chính, bốn so sánh của P1 và hai so sánh của P2.
  - Chỉ dùng để mô tả, không thay kiểm định.
- **SD theo seed:** cột `sd` của `metrics.summary`, in cho mọi detector.
- **PFA thực so với kỳ vọng theo từng ô** (M8): so với `metrics.expected_pfa(n, α)`.
- **Phần run tiết kiệm được** (`post_alarm_share`): thêm CI bootstrap theo task, ngưỡng cố định, như các metric khác.

### F. Phân nhóm (mô tả, ngưỡng của run chính, không có đảm bảo theo nhóm)

- Phát hiện và PFA theo task, có CI, của M1, M1k, B0, L, L2, C₀.₅, theo:
  - họ task (SWE / TB);
  - backbone;
  - nhóm cùng nhà cung cấp (DeepSeek-V3.2 và DeepSeekChat) so với các backbone còn lại.
- So sánh của P1 tách theo scaffold (X2: phần lợi tập trung ở OpenHands).

### G. Vị trí báo động (D3, X13, M6)

- Trên run F⁺ được phát hiện:
  - tỷ lệ báo động đúng ở bước cuối (a = T) và ở a ≥ T − 2;
  - trung vị và IQR của (a − τ)/(T − τ + 1).
- Trên F⁺:
  - phân phối τ/T;
  - tỷ lệ τ = T.
- Tính cho M1, M1k, B0, L, L2, C₀.₅, `Gt`.

### H. Test–retest DeepSeek (ngân sách ≤ 3,75 USD)

**Mẫu:**
- Xáo toàn bộ run S và F⁺ theo `random.Random(0)` trong từng tầng scaffold × quần thể, rồi xen kẽ các tầng.
- Mục tiêu 25% số run mỗi tầng, khoảng 556 run và 23 nghìn bước.
- Chấm theo thứ tự này, dừng khi chạm trần ngân sách. Phần đã chấm là một tiền tố của danh sách đã xáo, nên vẫn là mẫu ngẫu nhiên.

**Cấu hình chấm:**
- Giống hệt lần chính: prompt v1, `deepseek-flash`, temperature 0, `max_tokens` 8, thinking tắt, chấm tuần tự từng run từ bước 1.
- Ghi vào thư mục riêng `deepseek-flash-v1-retest`.
- Ghi `model` và `system_fingerprint` của phản hồi. `conc` = 200 như lần chính, ghi vào params.

**Ngân sách:**
- Chỉ chạy trong giờ thấp điểm.
- Chi phí cộng dồn tính từ `usage` × giá thấp điểm. Dừng xếp run mới khi đạt 3,20 USD, để 0,55 USD dự phòng.
- Kiểm `GET /user/balance` trước và sau; không in key.
- Nếu đã sang giờ cao điểm thì dừng.

**Chỉ số** (trên các bước được chấm ở cả hai lần, không tính bước bị từ chối):

| Mã | Chỉ số |
|---|---|
| R1 | Tỷ lệ bước có điểm trùng hoàn toàn; CI bootstrap theo run |
| R2 | Tỷ lệ \|Δp\| ≤ 5; tương quan Spearman |
| R3 | κ của chỉ báo p = 100, và tỷ lệ run có max p = 100 ở mỗi lần |
| R4 | Tỷ lệ đổi kết cục: áp ngưỡng của run chính (mỗi seed/split/scaffold/α) lên điểm chấm lại cho L, L2, C₀.₅; tỷ lệ run S đổi báo động/không báo, và run F⁺ đổi phát hiện/sớm/sót; trung bình qua seed |
| R5 | Phát hiện và PFA của L, C₀.₅ trên tập con theo điểm gốc và điểm chấm lại (mô tả) |

### I. Phân tích định tính (D5)

- Mẫu tất định `random.Random(0)` ở α = 0,1, seed 0, detector C₀.₅:
  - 10 báo động giả trên run S;
  - 10 run F⁺ được phát hiện;
  - 10 run F⁺ bị bỏ sót.
- Claude đọc đoạn trajectory quanh bước báo động hoặc τ và ghi nhận xét ngắn theo các câu hỏi đặt trước:
  - báo động giả có rơi vào run có bước `incorrect` đã được sửa không;
  - báo động đúng có rơi vào bước nộp bài cuối không;
  - lần bỏ sót có dấu hiệu gì trong văn bản không.
- Chỉ một người mã hóa, và là Claude, nên kết quả là nhận định, ghi là hạn chế. Không suy ra tỷ lệ cho toàn bộ dữ liệu.

### J. Họ kiểm định hậu nghiệm và cách đọc định trước

**Họ P1, đồng hồ và cổng** (sign-flip theo task, hai phía, Holm trong họ; α = 0,1 là họ chính của P1, α = 0,05 là họ riêng):
- C₀.₅ − M1k
- L − M1k
- C₀.₅ − `Gt`
- C₀.₅ − `Grand̄`

**Họ P2, trần điểm** (α = 0,05 là họ chính của P2, α = 0,1 là họ riêng):
- `Lm` − L
- `Lcs` − L

Mọi kết quả khác chỉ để mô tả. Ngưỡng ý nghĩa: p Holm < 0,05.

**Cách đọc** (để user chọn cách định vị; Claude trình bày, không tự quyết):

| Câu hỏi | Đọc là "có" khi | Đọc là "không chứng minh được" khi |
|---|---|---|
| Q-clock | C₀.₅ − M1k > 0 với p Holm < 0,05 ở α = 0,1 | Ngược lại |
| Q-gate | Cả C₀.₅ − `Gt` và C₀.₅ − `Grand̄` > 0 với p Holm < 0,05 ở α = 0,1 | Không cái nào đạt. Nếu chỉ một cái đạt, ghi đúng cái đó |
| Q-ceiling | Ít nhất một trong `Lm` − L, `Lcs` − L > 0 với p Holm < 0,05 ở α = 0,05 ("phù hợp với giới hạn độ phân giải") | Ngược lại. Giả thuyết được ghi là không được các kiểm tra miễn phí ủng hộ |
| Q-robust | — | CI bootstrap tính lại calibration của L − M1 hoặc C₀.₅ − M1 (α = 0,1) chứa 0: ghi là kết quả chính nhạy với biến thiên calibration |

**Retest:**
- R1 ≥ 0,99: giả định replay được ủng hộ.
- Ngược lại: báo cáo R1–R4 như nhiễu đo lường và ảnh hưởng của nó.

**Gợi ý định vị** (user quyết):
- Q-clock và Q-gate đều "có": khung hai tầng hiện tại đứng được, kèm cảnh báo.
- Ít nhất một trong hai "không": chuyển sang bài đánh giá ("điều gì giới hạn LLM prefix monitor dưới kiểm soát conformal"), lấy M1k làm comparator rẻ chính.

## 5. Các bước và checkpoint

0. Ghi #38 vào `decisions.md`; user duyệt plan.
1. **Evaluator nhanh + test, TDD** (`qcd/cascade_post.py`, `tests/test_cascade_post.py`). Test trên chuỗi tổng hợp:
   - rút gọn (M⁺, pre⁺, post⁺) cho cùng báo động như `cascade.alarm` (có cổng −1, hòa ở 100, ngưỡng h = −1, h = +∞, τ = 1, τ = T);
   - `Gt`, `Lm` (thứ tự), `Lcs`;
   - tỷ lệ mở của cổng ngẫu nhiên;
   - ngưỡng tính lại có trọng số, so với `conformal_threshold` trên multiset đã nhân bản;
   - nội suy oracle cho PFA đúng β.

   Commit.
2. **Tự kiểm trên dữ liệu thật, bước phủ quyết:** evaluator nhanh tái tạo mọi detector của run chính (DoD 1), tính cả `Grand` d = 0. Đo thời gian 1 lần rút cổng ngẫu nhiên và 50 lần rút bootstrap, rồi ngoại suy. Lệch → dừng, dùng `systematic-debugging`.
3. **Code chấm lại**, kèm test cho bộ chặn ngân sách và cách tính chi phí:
   - `llm_monitor.py` thêm `--tag` (thư mục ra), `--order` (file thứ tự run), `--budget` (USD thấp điểm), kiểm số dư, ghi `model`/`system_fingerprint`;
   - `cascade_post.py retest` để phân tích R1–R5.

   Commit cùng phần A–G. Từ đây tới hết bước 5 không commit, không sửa `qcd/`.
4. **Chấm lại** (≥ 10:00 UTC, thứ Ba, giờ thấp điểm), chạy nền.
   - Checkpoint sau 50 run: chi phí ngoại suy cho toàn mẫu. Vượt 3,20 USD thì bộ chặn tự cắt mẫu; không cần làm gì thêm.
   - Song song: chạy `cascade_post.py all` → `results/cascade-post/<ts>_seed0`.
5. Chấm lại xong → `cascade_post.py retest` → `results/cascade-retest/<ts>_seed0`. Kiểm số dư sau.
6. Phân tích định tính (mục 4I).
7. **Báo cáo:**
   - kiểm số bằng script;
   - review 3 vòng (§6);
   - review độc lập bằng subagent (context sạch, chỉ đọc báo cáo + run);
   - sửa theo review;
   - trình user cùng các lựa chọn định vị.

Phụ thuộc: 2 phụ thuộc 1; 4 phụ thuộc 3; 5 phụ thuộc 4; 7 phụ thuộc 2, 4, 5, 6. Bước đắt (4, chạy nền) chỉ bắt đầu sau khi bước rẻ 2 đã qua.

## 6. Chi phí và điểm dừng

**Chi phí:**
- DeepSeek ≤ 3,20 USD đo từ `usage`; tổng cả hướng #34 khoảng 12 USD, dưới trần 30 USD.
- CPU dưới 1 giờ cho phần A–G (ước, đo ở bước 2).
- Thời gian thực khoảng 5–7 giờ: code 2–3 giờ, chấm 0,5–1 giờ, định tính khoảng 1 giờ, báo cáo và review 1,5–2 giờ.

**Điểm dừng:**
- Bước 2 lệch so với run chính → dừng.
- Số dư trước khi chấm < 3,0 USD → chấm theo số dư thực, trần = số dư − 0,55.
- API trả lỗi khác 429/5xx hoặc từ chối hàng loạt → dừng, báo user.
- Phát hiện điều làm plan sai → dừng, cập nhật plan, xin duyệt lại (§5).

## 7. Pre-mortem

- **Rủi ro lớn nhất: "khu vườn lối rẽ".** Nhiều biến thể mới, sau đó chọn biến thể có lợi để quyết cách định vị.
  - Phòng: mọi tham số (k₀ theo quy tắc pilot, c = 0,5 của `Lcs`, khóa phá hòa của `Lm`, lưới q, R, B), hai họ kiểm định và cách đọc đều chốt ở mục 4.
  - Báo cáo in đủ, kể cả các so sánh bất lợi.
- **Rủi ro thứ hai: evaluator nhanh sai âm thầm.**
  - Phòng: bước 2 bắt buộc tái tạo chính xác mọi detector của run chính, và test của rút gọn phủ các ca biên (cổng −1, h = −1).
- **Rủi ro thứ ba: chấm lại vượt tiền hoặc khác model.**
  - Phòng: bộ chặn theo `usage`, kiểm số dư hai lần, chỉ chạy giờ thấp điểm, ghi snapshot model.

## 8. Review 3 vòng của plan

**Vòng 1, đúng/sai:**
- Các số dùng trong plan đều đã kiểm trong phiên này:
  - 2.226 run; SWE 549 / TB 1.677; F⁺ SWE 90 / TB 922; 394 run DeepSeek;
  - 33,9% run S có `incorrect`;
  - 92.886 dòng điểm, không trùng khóa;
  - giá và khung giờ từ trang giá DeepSeek.
- Đường dẫn và hàm đã kiểm trong code: `cascade.gated`, `rand_w`, `alarm`, `calls_tokens`, `p3.calibrate`, `detect.one_run_per_task`, `metrics.expected_pfa`, `metrics.oracle_threshold`, `P4_ABLATE`.
- **Logic rút gọn:** báo động của `cascade.alarm` là bước đầu tiên có s ≥ 0 và (s, U) > thr. Với U cố định, phát hiện chặt (a ≥ τ) ⇔ không có bước mở trước τ vượt ngưỡng và có bước mở từ τ vượt ngưỡng. Hai cách tương đương; test phủ trường hợp h = −1 (khi đó bước đóng có s = −1 không báo, vì điều kiện s ≥ 0).

**Vòng 2, thiết kế:**
- Plan có đủ 6 phần theo §5.
- **DoD đo được:** run có `code_dirty: false`, tự kiểm 1e-9, file và báo cáo.
- **Ẩn số còn mở:** snapshot model và cache đều có cách xử lý. Thời gian CPU được đo ở bước 2 trước khi chạy đầy đủ.
- **Phương án đơn giản hơn:** chạy lại vòng lặp cũ thì đúng nhưng quá chậm với R = 100 và B = 2.000. Rút gọn nhanh hơn, và được kiểm bằng chính run cũ.
- **Nhất quán với quyết định:** #36 (không nạp thêm; #38 cho dùng số dư), #34 (trần 30 USD), §12 (run có `code_dirty`).
- **Lỗ hổng phương pháp:**
  - Fold test đã mở: ghi rõ.
  - k₀ dùng pilot giống γ\*, nên kế thừa đúng hạn chế M4. Báo cáo ghi lại; không sửa vì cần đối xứng với C₀.₅.
  - Oracle là trong mẫu: chỉ mô tả.

**Vòng 3, phản biện:**
- **Câu hỏi khó nhất:** "Các so sánh với M1k và `Gt` đều thiết kế sau khi đã thấy M1k ≈ L, vậy có phải chọn câu hỏi theo kết quả?"
  - Trả lời: đúng, đây là hậu nghiệm và báo cáo ghi rõ. Các so sánh này do review độc lập yêu cầu, không do Claude chọn. Họ kiểm định và cách đọc chốt trước khi chạy.
- **Giả định chưa kiểm:**
  - Snapshot model giống ngày 2026-11-02.
  - Cổng theo thời gian với k₀ cố định có ý nghĩa giống nhau giữa các scaffold. Bước của mỗi scaffold khác nhau, nên báo cáo thêm k₀ theo scaffold, chỉ để mô tả.
- **Ca biên:**
  - SWE-agent ở α = 0,05 có 3 ô h = +∞: rút gọn phải trả "không báo".
  - Run có τ = 1: pre⁺ rỗng.
  - Run F⁺ chỉ có bước cổng đóng.
  - Đều có test.
- **Mâu thuẫn với bản thảo:** chưa có, vì plan này không sửa bản thảo. Nếu kết quả mâu thuẫn với câu chữ hiện tại (ví dụ §8.2 "natural candidate for the first tier"), báo cáo sẽ liệt kê để sửa ở bước sau.
- **Chỗ "nghe xuôi tai":** coi `Lm`/`Lcs` là kiểm tra "trần điểm" chỉ là gián tiếp. Hai biến thể này thêm thông tin xếp hạng, nên nếu chúng tăng phát hiện thì cũng có thể vì xếp hạng tốt hơn, không nhất thiết vì độ phân giải. Báo cáo sẽ ghi cách đọc là "phù hợp với", không phải "chứng minh".
