# Pre-registration — Phần B: thủ tục đánh giá (BẢN NHÁP)

- **Trạng thái:** BẢN NHÁP ngày 2026-10-21, user đã duyệt nội dung cùng `design.md` ngày 2026-10-21 (quyết định #13). Bản nháp đã sửa theo review 3 vòng trước khi trình user (`design.md` §9).
  - Sau khi user duyệt, §1–§10 coi như đã chốt.
  - Trước khi commit bản chốt ở cuối P2, chỉ được bổ sung chi tiết cài đặt theo §10, mỗi bổ sung ghi vào mục "Thay đổi so với bản nháp".
  - Bản chốt được commit **trước khi chạy bất kỳ detector nào có tính metric theo nhãn trên CodeTraceBench**, kể cả inner CV. Như vậy bản chốt có trước mọi kết quả trên tập test (DoD-1 của plan).
- **Bổ sung cho:**
  - Phần A `docs/2026-10-20-p0-probe/preregistration-part-a.md`;
  - amendment 1 `docs/2026-10-20-p1-data-pipeline/preregistration-part-a-amendment-1.md`.
  - Hai văn bản này đã định nghĩa dữ liệu, τ, quần thể và fold.
- **Dữ liệu:** 2.765 run được giữ (S 1.214, F⁺ 1.012, F⁰ 539), `results/p1-pipeline/20261020-230601_seed0`. Run bị loại theo Phần A hoặc amendment 1 không được đánh giá.
- **Thiết kế chi tiết** của feature, detector và baseline nằm ở `design.md` (cùng thư mục). Văn bản này viện dẫn tới đó.
- **Ba điểm user chọn sau review** (`design.md` §1, điểm 5–7): thêm baseline B0 vào họ kiểm định chính; hiệu chỉnh trên 1 run S mỗi task; với mini-SWE-agent chỉ để trống feature suy ra từ nội dung sửa.

## 1. Các phương pháp được so sánh (danh sách đóng)

| ID | Phương pháp | Vai trò |
|---|---|---|
| M1 | GBDT-CUSUM: LightGBM chấm điểm từng step → LLR → CUSUM → ngưỡng conformal | Đề xuất |
| M2 | LR-CUSUM: như M1, bộ chấm điểm là logistic regression | Biến thể, chỉ mô tả |
| B0 | Đếm bước: s_k = k | Đối chứng độ dài run |
| B1 | StuckDetector của OpenHands, chế độ hiệu chỉnh | Baseline luật cố định |
| B1′ | StuckDetector của OpenHands, chế độ nguyên bản | Tham chiếu, không kiểm soát α |
| B2 | CUSUM cổ điển, Bernoulli trên tín hiệu lỗi | Baseline |
| B3 | Dubey: code gốc, các kênh không cần log-prob | Baseline |
| B4 | FSM cycle-rate, cài lại | Baseline |
| A1–A4 | Ablation của M1 (§7) | RQ1 |

Số liệu LLM đã công bố (CodeTracer; monitor của Failure-as-a-Process) chỉ xuất hiện trong bảng tham chiếu "theo tác giả", không đưa vào kiểm định.

## 2. Vai trò dữ liệu

- **Outer:** 5 fold theo task (Phần A §6). Với fold test k:
  - fold hiệu chỉnh là (k+1) mod 5, chỉ dùng run S;
  - 3 fold còn lại để train.
- **Inner CV:** lần lượt để riêng từng fold trong 3 fold train làm validation.
- RQ3 có vai trò fold riêng (§7).
- **Dữ liệu train của từng phương pháp:**
  - M1, M2: step của run S và F⁺, nhãn step theo Phần A §4. F⁰ không dùng.
  - B2: ước lượng p0, p1 trên cùng các step đó.
  - B3: chỉ fit trên run S, đúng thiết kế one-class của tác giả.
  - B4: dùng độ dài các trace train để đặt warm-up.
  - B0, B1: không có bước train.
- Mỗi run có đúng một dự đoán cho mỗi seed, lấy từ outer fold chứa run đó. Metric tính trên dự đoán gộp của 5 fold.

## 3. Thống kê theo step, báo động, hiệu chỉnh

**M1, M2:**
- p_k = bộ chấm điểm(feature của step k), với feature theo `design.md` §2.
- π = tỷ lệ step sau thay đổi trong tập train.
- ℓ_k = clip(logit(p_k) − logit(π), −c, c).
- W_k = max(0, W_{k−1} + ℓ_k − δ), W_0 = 0; thống kê s_k = W_k.
- Ablation A4: s_k = logit(p_k) − logit(π), **không chặn**.

**Baseline:** thống kê theo `design.md` §4.

**Báo động** — có phá thế hòa ngẫu nhiên (`design.md` §3):
- Mỗi run có một số U ~ Uniform(0, 1), sinh từ (seed, `traj_id`).
- Báo động tại a = min{k : (s_k, U) > (h, u_h)}, so theo thứ tự từ điển.

**Hiệu chỉnh** (theo **từng scaffold**, α ∈ {0,05; 0,1}):
- Từ run S của scaffold trong fold hiệu chỉnh, mỗi task rút 1 run (theo seed). Gọi n là số task.
- Với các cặp (M_i, U_i), M_i = max_k s_k: lấy cặp nhỏ thứ r = ⌈(n+1)(1−α)⌉ nếu r ≤ n; ngược lại h = +∞.
- Số cặp scaffold-fold có h = +∞ được báo cáo.
- Mọi phương pháp dùng cùng thủ tục và cùng tập hiệu chỉnh, trừ B1′.
- Hiệu chỉnh trên mọi run S là phân tích độ nhạy (§8).

## 4. Tune

- **Ngân sách:** tối đa 30 cấu hình mỗi phương pháp.
  - Random search (seed 0) trên không gian ở phụ lục. Không gian ≤ 30 cấu hình thì chạy hết.
  - Cấu hình mặc định (của LightGBM với M1, của tác giả với B3) luôn nằm trong danh sách.
- **Mục tiêu:**
  - Trên mỗi fold validation, mỗi scaffold dùng ngưỡng là cặp nhỏ thứ ⌈0,9·n⌉ trong các cặp (M_i, U_i) của **mọi** run S của fold đó. Đây là ngưỡng trong mẫu, không cần đảm bảo.
  - Mục tiêu = tỷ lệ phát hiện (§5) trên F⁺ của fold đó, lấy trung bình qua 3 inner fold.
  - Hòa → chọn cấu hình đứng trước trong danh sách.
- **Seed:**
  - Mọi phương pháp chạy 5 seed (0–4). Seed s điều khiển:
    - yếu tố ngẫu nhiên của mô hình: bagging/feature fraction của M1, reservoir của B3;
    - việc rút 1 run mỗi task khi hiệu chỉnh;
    - số U.
  - Tune dùng seed 0. Ở mỗi outer fold, mô hình cuối được train lại trên 3 fold train với cấu hình đã chọn.
- **Ablation:**
  - A1–A3 được tune lại với cùng ngân sách và thủ tục.
  - A4 dùng bộ chấm điểm của M1, chỉ đổi thống kê.
- **RQ3:** tune lại M1 chỉ trên các scaffold nguồn, theo vai trò fold ở §7.

## 5. Metric

Mọi metric tính trên dự đoán gộp 5 fold, cho từng seed. Báo cáo trung bình ± độ lệch chuẩn qua 5 seed.

**Báo động giả (trên S)**
- **PFA theo run:** tỷ lệ run S có báo động, kèm CI 95% Clopper–Pearson. Đây là metric #8 đã chốt. CI này coi các run là độc lập, nên chỉ là danh nghĩa.
- **PFA theo trọng số task:** trung bình qua các task test của tỷ lệ run S có báo động trong task đó, kèm CI 95% bootstrap percentile theo cụm task (10.000 lần). Đây là đại lượng được đảm bảo ≤ α (`design.md` §3).
- **Phụ:** PFA trên S0 (run S không có bước `incorrect`).

**Phát hiện (trên F⁺)**, với a là báo động đầu tiên:
- Ba kết cục cộng lại bằng 1:
  - tỷ lệ phát hiện: a ≥ τ;
  - tỷ lệ báo sớm: a < τ;
  - tỷ lệ bỏ lỡ: không có báo động.
- **Phát hiện-trong-d:** tỷ lệ run F⁺ có τ ≤ a ≤ τ + d, với d ∈ {0, 1, 3, 5, 10}. Mẫu số là mọi run F⁺, nên không bị lệch do chọn tập run.
- **Tỷ lệ phát hiện rơi vào bước cuối của run** (a = T).
- **EDD:** d = a − τ trên các run phát hiện; báo trung vị, trung bình và IQR.
  - Ghép cặp: so với từng baseline, trung vị của hiệu EDD trên các run cả hai cùng phát hiện.
- **Số step còn lại khi báo động:** T − a.

**Khác**
- **F⁰:** tỷ lệ run có báo động (mô tả).
- **Định vị:** chỉ cho detector dạng CUSUM (M1, M2, B2, B3), trên các run phát hiện:
  - tỷ lệ τ̂ ∈ G, với G là tập mọi bước `incorrect`;
  - tỷ lệ |τ̂ − τ| ≤ 0, ≤ 1, ≤ 3.
- **Phụ lục — F1 theo README của CodeTraceBench:**
  - Tính đúng theo code trong README: P = {τ̂} nếu có báo động, ∅ nếu không; F1 = 0 khi P hoặc G rỗng.
  - Tính trên 913 run `verified` được giữ, kèm trần (tỷ lệ run có G khác rỗng).
  - Không đặt cạnh số đã công bố như một phép so sánh (`research-notes.md` §3).
- **Độ trễ tính toán:** ms mỗi step (tính thống kê, gồm cả feature, cộng chấm điểm) trên máy user; báo p50, p95, p99. Độ trễ của plugin thuộc RQ4.
- **Phạm vi báo cáo:** mọi metric báo gộp, theo scaffold, theo benchmark (SWE/TB) và trên tập con `verified`.

## 6. Endpoint chính và kiểm định

- **Endpoint chính:** tỷ lệ phát hiện gộp mọi scaffold tại α = 0,1, so M1 với từng baseline B0, B1, B2, B3, B4.
- **Họ kiểm định:**
  - Họ chính: 5 so sánh ở α = 0,1, hiệu chỉnh Holm.
  - Họ phụ: cùng 5 so sánh ở α = 0,05, hiệu chỉnh Holm riêng.
- **Kiểm định:** hoán vị đổi dấu, ghép cặp, ở mức task.
  - Với mỗi run F⁺ r, f_r = tỷ lệ seed (trong 5 seed) phát hiện được. Đặt d_r = f_r(M1) − f_r(B).
  - Với mỗi task t, D_t = Σ d_r trên các run F⁺ của task t. Thống kê là Σ_t D_t.
  - Đổi dấu ngẫu nhiên từng D_t, 100.000 lần (seed 0). Kiểm định hai phía, p = (1 + số lần |thống kê hoán vị| ≥ |thống kê quan sát|) / 100.001.
- **Kích thước hiệu ứng:** Δ = trung bình d_r, kèm CI 95% bootstrap percentile theo cụm task (10.000 lần, seed 0).
- **Quy tắc kết luận:** "khác biệt có ý nghĩa" khi p đã hiệu chỉnh Holm trong họ của nó < 0,05. CI dùng để báo độ lớn.
- **Chỉ mô tả, không kiểm định:** M2 so với các baseline; PFA, EDD và định vị (kèm CI bootstrap theo cụm task).
- **Cách diễn giải:**
  - M1 so với B0, B1, B3, B4 là so hai phương pháp hoàn chỉnh, khác nhau cả về mức giám sát lẫn feature.
  - Đóng góp của feature chỉ được kết luận qua RQ1.
  - M1 so với B2 là so bộ chấm điểm học từ nhiều feature với CUSUM trên một tín hiệu, trong khi cả hai cùng dùng τ để học.
  - Trường hợp M1 thua baseline được báo cáo như mọi kết quả khác.

## 7. Câu hỏi nghiên cứu

**RQ1 — đóng góp của từng kênh**
- Ablation:
  - A1: bỏ kênh artifact (A-edit + A-test). So sánh trên mọi run của các scaffold đạt G3: OpenHands, SWE-agent, Terminus2.
  - A2: bỏ kênh process.
  - A3: bỏ kênh bám yêu cầu.
  - A4: bỏ phần cộng dồn của CUSUM.
- Mỗi ablation so với M1 bằng kiểm định ở §6. Họ ở α = 0,1 gồm 4 kiểm định, Holm; họ ở α = 0,05 tương tự.
- Mô tả thêm, không kiểm định: bỏ riêng A-edit; bỏ riêng A-test. Số của Terminus2 báo riêng (G3' = 0,87–0,90).

**RQ2 — so với baseline**
- M1 so với B0–B4 như §6. M2 chỉ mô tả.
- B1′: báo PFA và tỷ lệ phát hiện, ghi rõ là không kiểm soát α.
- Bảng tham chiếu số LLM đã công bố, có cột "thiết lập": offline/online, tập dữ liệu, dự đoán một tập bước hay một bước.

**RQ3 — chuyển scaffold** (chỉ M1, leave-one-scaffold-out)
- **Vai trò fold**, với fold test k và scaffold đích t:
  - fold (k+3) và (k+4) mod 5: train và tune (inner CV 2 fold), chỉ trên run của 3 scaffold nguồn;
  - fold (k+1) và (k+2) mod 5: tập hiệu chỉnh, chỉ run S, mỗi task 1 run;
  - fold k: test, chỉ run của t.
  - Như vậy task của tập hiệu chỉnh không trùng với task mà mô hình nguồn đã thấy.
- **Hai cách đặt ngưỡng:**
  - (a) từ run S của 3 scaffold nguồn trong tập hiệu chỉnh, gộp lại;
  - (b) từ n task của t, rút ngẫu nhiên trong tập hiệu chỉnh, với n ∈ {20, 50, 100, 200, 500} và n ≤ số task có thật.
- Với (b): rút 20 lần cho mỗi n; báo trung bình ± độ lệch chuẩn của PFA theo trọng số task và của tỷ lệ phát hiện.

**RQ4 — độ trễ plugin** (P5)
- Báo p50, p95, p99 mỗi tool call. Ngân sách p95 ≤ 200 ms; đạt hay không đạt đều báo cáo.

## 8. Phân tích độ nhạy (danh sách đóng)

1. Hiệu chỉnh trên mọi run S, thay cho 1 run mỗi task.
2. Hiệu chỉnh gộp mọi scaffold, thay cho hiệu chỉnh theo scaffold.
3. Tập con `verified`; tách SWE/TB; tách theo scaffold.
4. PFA trên S0.
5. **Kiểm soát độ dài run:**
   - (a) tỷ lệ phát hiện trên các run F⁺ có T ≤ ngưỡng của B0 ở cùng scaffold, fold và seed, tức nhóm run mà B0 không thể báo động;
   - (b) tỷ lệ phát hiện theo 3 nhóm độ dài (tam phân vị) của F⁺.
6. **Độ tương phản quanh τ** (M1, M2):
   - Trên các run F⁺ có τ ≥ 6 và T ≥ τ + 4, so trung bình ℓ_k trên [τ, τ+4] với trên [τ−5, τ−1].
   - Báo hiệu số, kèm CI bootstrap theo cụm task.
7. **Phần ghép được với Failure-as-a-Process** (P0 đếm được 886 run trước amendment 1; số sau amendment tính lại khi chạy):
   - τ' = t_err: tỷ lệ phát hiện và EDD tính theo τ';
   - tỷ lệ báo động trước t_commit (t_lock), và lead time t_commit − a của các báo động đó;
   - "sàn quan sát được" t_surface − t_err (mô tả, để đặt EDD vào bối cảnh);
   - F⁰ tính theo τ' (mô tả).
8. Thêm chỉ số bước k làm feature cho M1 (#8).
9. **Vị trí báo động:**
   - phân bố của a/T;
   - run có τ = 1 báo riêng;
   - tỷ lệ báo sớm của M1 so với A3 (A20).
10. B1/B1′ trên OpenHands, kèm caveat ở `design.md` §7: các run OpenHands có thể đã bị chính StuckDetector dừng.

## 9. Quy tắc dừng và xử lý trường hợp đặc biệt

- **Điểm dừng (i) của P3**, kiểm từng scaffold:
  - Chia các task của fold hiệu chỉnh làm hai nửa (seed 0).
  - Hiệu chỉnh trên nửa thứ nhất (mỗi task 1 run), đo PFA theo trọng số task trên nửa thứ hai.
  - Nếu cận dưới của CI bootstrap theo cụm > α: dừng và debug bằng `superpowers:systematic-debugging`.
  - Bước kiểm này không dùng fold test.
- **Điểm dừng (ii) của P3:**
  - So mục tiêu tune của M1 (cấu hình đã chọn, trung bình qua 5 outer fold × 3 inner fold) với của B0 và B1 tính trên cùng các fold.
  - Nếu M1 ≤ max(B0, B1): dừng, báo user, không tự đổi metric.
- **h = +∞:** scaffold-fold đó không có báo động; ghi số lượng.
- **Phương pháp lỗi khi chạy một run:**
  - trên run S: tính là có báo động;
  - trên run F⁺: tính là bỏ lỡ.
  - Báo số lượng.

## 10. Sai lệch so với đăng ký

- **Trước khi commit bản chốt:**
  - Chỉ được bổ sung chi tiết cài đặt: regex chính xác, danh sách mã ruff an toàn với đoạn code từ probe không dùng nhãn, kết quả validate FSM trên nebius.
  - Mọi bổ sung phải làm **mà không nhìn** `pop`, `tau`, `solved` hay bất kỳ metric nào theo nhãn trên CodeTraceBench.
- **Sau khi commit bản chốt:**
  - Mọi thay đổi phải viết thành amendment, ghi ngày, lý do, và đã thấy kết quả trên tập test hay chưa. Amendment được báo cáo trong bài.
  - Nếu M1 bị sửa (ví dụ sau điểm dừng (ii)), bản M1 đã chốt luôn được báo cáo bên cạnh bản sửa.
- Mọi phân tích đã đăng ký đều được báo cáo, kể cả kết quả âm tính.

## Thay đổi so với bản nháp

Chưa có. Bản nháp hiện tại đã gồm các sửa đổi từ review 3 vòng, làm trước khi trình user.

## Phụ lục — không gian tham số

| Phương pháp | Không gian | Cách chọn |
|---|---|---|
| M1 (LightGBM, binary) | num_leaves {7, 15, 31, 63}; learning_rate {0,03; 0,1}; n_estimators {100, 300, 600}; min_child_samples {20, 50, 100}; feature_fraction {0,7; 1,0}; bagging_fraction {0,7; 1,0} (bagging_freq = 1 khi < 1); lambda_l2 {0; 1; 10}; CUSUM: δ {0; 0,5; 1}, c {3; ∞} | Random 30. Cấu hình đầu = mặc định LightGBM với δ = 0, c = ∞ |
| M2 (LogisticRegression L2; chuẩn hóa feature; giá trị thiếu → trung vị + cờ thiếu, fit trên tập train) | C {0,01; 0,1; 1; 10} × δ {0; 0,5; 1} × c {3; ∞} | Chạy hết 24 |
| B2 | p1 ∈ {MLE} ∪ {1,25; 1,5; 2; 3; 4} × p0; p0, p1 ước lượng gộp hoặc theo scaffold | Chạy hết 12 |
| B3 | kênh {e+m, e+m+x}; K {4, 8}; reservoir {64, 128, 256}; leak {0,1; 0,3; 0,5}; spectral radius {0,8; 0,9; 0,99}; cusum_k {0,25; 0,5; 1,0} | Random 30. Cấu hình đầu = mặc định của tác giả (e+m; 8; 128; 0,3; 0,9; 0,5) |
| B4 | u_min {2, 3, 4, 5, 6} | Chạy hết 5 |
| B0, B1, B1′ | Không có tham số | — |
