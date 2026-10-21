# Pre-registration — Phần B: thủ tục đánh giá (BẢN CHỐT)

- **Trạng thái:** **ĐÃ CHỐT** ngày 2026-10-21. User duyệt bản chốt ngày 2026-10-21, sau review cuối toàn nhánh và review 3 vòng (`design.md` §11). Từ đây mọi thay đổi phải viết thành amendment (§10).
  - Lịch sử: bản nháp được user duyệt cùng `design.md` ngày 2026-10-21 (quyết định #13), sau review 3 vòng (`design.md` §9). Trước khi chốt, chỉ bổ sung chi tiết cài đặt theo §10 và các điểm user quyết (#14, #15); tất cả ghi ở mục "Thay đổi so với bản nháp".
  - Bản chốt được commit **trước khi chạy bất kỳ detector nào có tính metric theo nhãn trên CodeTraceBench**, kể cả inner CV. Như vậy bản chốt có trước mọi kết quả trên tập test; thứ tự kiểm được bằng `git log` (DoD-1 của plan).
- **Bổ sung cho:**
  - Phần A `docs/2026-10-20-p0-probe/preregistration-part-a.md`;
  - amendment 1 `docs/2026-10-20-p1-data-pipeline/preregistration-part-a-amendment-1.md`.
  - Hai văn bản này đã định nghĩa dữ liệu, τ, quần thể và fold.
- **Dữ liệu:** 2.765 run được giữ (S 1.214, F⁺ 1.012, F⁰ 539), `results/p1-pipeline/20261020-230601_seed0`. Run bị loại theo Phần A hoặc amendment 1 không được đánh giá.
- **Thiết kế chi tiết** của feature, detector và baseline nằm ở `design.md` (cùng thư mục). Văn bản này viện dẫn tới đó.
- **Ba điểm user chọn sau review** (`design.md` §1, điểm 5–7): thêm baseline B0 vào họ kiểm định chính; hiệu chỉnh trên 1 run S mỗi task; với mini-SWE-agent chỉ để trống feature suy ra từ nội dung sửa.
- **Bốn điểm user chọn sau code review** (quyết định #14; chi tiết ở mục "Thay đổi so với bản nháp", nhóm C, điểm 15–18):
  - B1 luật 2 theo bản gốc;
  - B1 so output khi thiếu exit code;
  - khóa action của `think` gồm `message`;
  - B4 tune u_min theo từng scaffold.
- **Hai điểm user chọn sau review cuối toàn nhánh** (quyết định #15):
  - ảnh chụp màn hình Terminus2: phần đem trừ và bước neo theo echo lệnh (nhóm C, điểm 19);
  - giữ B4 trong họ kiểm định chính (nhóm D, điểm 21).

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
  - **Riêng B4:**
    - u_min được chọn riêng cho từng scaffold (#14). Mục tiêu là tỷ lệ phát hiện trên F⁺ của scaffold đó, trung bình qua 3 inner fold.
    - Vì ngưỡng và u_min đều theo scaffold, cách chọn này cũng tối đa hóa mục tiêu gộp.
    - Hòa → chọn u_min nhỏ hơn.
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

- Mọi thay đổi dưới đây làm **trước khi chốt** và **không nhìn nhãn** (§10). Chỉ đọc nội dung step, cột `include`, dữ liệu tổng hợp và dữ liệu ngoài (nebius).
- Định nghĩa đầy đủ nằm ở `design.md`; số mục ghi trong ngoặc.
- **Code được ghim:** commit `a18de8c` (`qcd/`), tức code sau review cuối toàn nhánh và sau quyết định #15. Commit này chứa regex chính xác, danh sách mã ruff và mọi định nghĩa dưới đây. Các run ở nhóm D ghi `a407d5b`, có `qcd/` trùng `a18de8c`.

**A. Chi tiết cài đặt mà §10 cho phép**

1. **Chữ ký lỗi** (§2.1):
   - Là dòng cuối cùng khớp mẫu lỗi, thay chữ số bằng `0`, cắt còn 200 ký tự.
   - Với traceback, đó là dòng exception: dòng không thụt lề đầu tiên sau tiêu đề traceback cuối.
   - Bản nháp ghi "dòng đầu tiên", khiến mọi traceback có chung một chữ ký.
2. **Lỗi cú pháp của ruff** (§2.3): ruff 0.15.12 dùng mã `invalid-syntax`, không dùng `E999`. `a_syn` đếm `invalid-syntax` và các mã E9xx.
3. **Mã ruff trên đoạn code** (§2.4):
   - Probe không dùng nhãn: `results/p2-ruff-fragments/20261021-103733_seed0`, code `791bcb9`, cây sạch.
   - Chạy lại sau code review: `results/p2-ruff-fragments/20261021-142032_seed0`, code `f6b57bf`. Tập mã không an toàn giữ nguyên.
   - Sau review cuối không chạy lại: các sửa sau `f6b57bf` không đổi thao tác sửa trích được trên dữ liệu thật, bằng chứng là không feature `a_*` nào đổi (điểm 20).
   - Theo quy tắc đã đăng ký (an toàn ⇔ precision ≥ 0,9 hoặc < 10 lỗi trên cửa sổ), có 8 mã **không** an toàn: F401, F701, F702, F704, F706, F821, F841, `invalid-syntax`.
   - Code dùng danh sách loại trừ này (`FRAGMENT_UNSAFE`). Mọi mã khác được đếm trên đoạn code, kể cả mã chưa gặp trong probe.
   - S604 có precision 0, nhưng chỉ có 3–4 lỗi trên cửa sổ, nên vẫn được đếm theo đúng quy tắc. Quy tắc không được chỉnh sau khi thấy kết quả.
   - **Hệ quả:** trên đoạn code, `a_syn` chỉ còn đếm mã E9xx. Vì vậy lỗi cú pháp do `str_replace` gây ra không vào `a_syn` và `a_lint_delta`; chỉ thao tác toàn văn (create, heredoc ghi đè) đo được lỗi cú pháp.
4. **"Path mà step chạm tới"** của `r_path_task` (§2.3): path của các thao tác sửa cộng `args["path"]`. Không đoán path từ đối số của `cat`/`grep`.

**B. Sửa sau code review và review cuối** (`design.md` §10)

- Code review (Task 12 của plan thực thi) kiểm 50 ứng viên lỗi; 4 bị bác.
- Review cuối toàn nhánh (Task 13) tìm thêm lỗi sau commit `f6b57bf`. Phần sửa ghi thành ý "(review cuối)" ở điểm 5, 9, 10 và 14; code ở commit `ff46496`. Phần sửa ảnh chụp màn hình do user quyết, ghi ở nhóm C, điểm 19.
- Các sửa dưới đây đưa cài đặt về đúng ý định của bản nháp. Không sửa nào đổi danh sách feature, thống kê hay thủ tục.
- Các số đếm trong nhóm này lấy từ lần kiểm khi review, hoặc từ phép so hai bảng feature (`scripts/diff_features.py`, trên bảng của các run ở điểm 20), chỉ trên nội dung step. Chúng không được lưu thành run trong `results/`.

5. **Trích thao tác shell** (§2.2), viết lại:
   - tách theo nháy POSIX, ghép dòng logic, phân tích đệ quy `bash -c`;
   - đích của `sed -i`/`perl -i`; heredoc nhận theo token; `patch`/`git apply` theo dòng `+++`.
   - So với bộ tách cũ, 2.311/143.013 step đổi thao tác: Terminus2 1.286, mini-SWE-agent 629, OpenHands 384, SWE-agent 12.
   - Một mẫu ngẫu nhiên nhỏ được kiểm bằng mắt: mọi step trong mẫu đều là sửa đúng. Cỡ mẫu không được ghi lại.
   - (Review cuối) Dòng logic dài hơn 20.000 ký tự tách theo khoảng trắng, vì `shlex` chạy bậc hai theo độ dài token (1 MB mất 22–28 s). Dòng logic thật dài nhất là 12.472 ký tự (nebius: 2.283), nên dữ liệu thật không đổi.
6. **Mẫu lỗi** (§2.1): bỏ dòng nội dung file có đánh số trước khi tìm lỗi editor (72 step thật); regex chạy tuyến tính theo độ dài.
7. **Ảnh chụp toàn màn hình** (§2.1): trừ màn hình trước theo số lần xuất hiện.
   - Bản nháp ghi "các dòng không có trong observation của step trước". Đọc theo tập hợp thì lỗi được in lại khi agent chạy lại cùng lệnh bị bỏ mất.
   - Trước khi sửa, 11 lỗi in lại như vậy có `p_err` = 0.
8. **Basename** tách theo POSIX (§2.1).
9. **`r_path_task`** so trùng token thay vì chuỗi con (§2.3).
   - (Review cuối) Basename cũng bỏ `.` và `-` ở hai đầu như token của task, nên `.gitignore` khớp. So hai bảng feature: 100 step đổi `r_path_task` từ 0 sang 1 (OpenHands 45, Terminus2 38, mini-SWE-agent 17).
10. **Dòng tổng kết test** (§2.3):
    - tổng kết 0 passed, 0 failed là "không biết" (`t_fail` = None);
    - unittest trừ skipped và expected failures; số passed không âm;
    - thêm go test.
    - (Review cuối) cargo in một dòng `test result:` cho mỗi binary test; số passed và failed là tổng mọi dòng. Bản trước chỉ đọc dòng cuối, thường là doc-test "0 passed; 0 failed", nên `t_fail` = None dù test đã chạy. So hai bảng feature, ở OpenHands và mini-SWE-agent: 19 step có `t_fail` từ None thành có giá trị (18 thành 0, 1 thành 1). Thay đổi ở Terminus2 lẫn với điểm 19 nên không tách riêng.
11. **B2** (§4.2): p0, p1 chỉ ước lượng trên các step có `p_err`. Giá trị thiếu (None, hoặc NaN khi đọc từ parquet) cho gia số 0, như bản nháp.
12. **B3** (§4.3):
    - runner kiểm commit `d756e2d` và cây sạch trước khi chạy;
    - run fit được sắp theo `traj_id` trước split 85/15 của tác giả, để kết quả không phụ thuộc thứ tự gọi.
13. **B4** (§4.4): lệnh submit của mini-SWE-agent (`echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT`) là ký hiệu `submit`.
14. **Kiểm tra đầu vào:** trạng thái `Tracker` được sao chép sâu khi tuần tự hóa. Lõi detector báo lỗi khi gặp NaN thay vì tính tiếp:
    - CUSUM: gia số NaN, và NaN sinh từ inf − inf;
    - thống kê s_k là NaN, khi tìm báo động và khi lấy max của run hiệu chỉnh.
    - (Review cuối) Lần sửa trước chưa bắt NaN sinh từ inf − inf và NaN trong s_k, nên câu "báo lỗi khi gặp NaN" của bản trước chưa đúng hết. Không đổi kết quả trên đầu vào hợp lệ.

- **Giới hạn còn lại sau review cuối** (lỗi Minor không sửa, số theo đếm khi review):
  - lệnh dị dạng mà bash không chạy được vẫn có thể sinh thao tác sửa với path giả, khoảng 139 path, chủ yếu `sed`;
  - vài mẫu lệnh hiếm không được nhận là thao tác sửa (`| sudo tee`, `#` giữa từ, lệnh sau `then`/`do`/`xargs`/`-exec`...), mỗi mẫu ≤ 14 step thật.

**C. Quyết định của user sau code review và review cuối** (quyết định #14, #15)

Các điểm này vượt phạm vi "chi tiết cài đặt" của §10, nên do user quyết.

15. **B1 luật 2 theo bản gốc** (§4.1): "observation lỗi" chỉ gồm step `rejected` và 3 thông báo SyntaxError của IPython, không gồm lỗi editor.
16. **B1** (§4.1): shell/input không có exit code so (`command`, `obs`).
17. **Khóa action của `think` gồm `message`** (§2.1). Thay đổi ảnh hưởng `p_rep_cmd20`, `p_rep_consec` và B1.
18. **B4 tune u_min riêng cho từng scaffold** (§4.4; §4 "Riêng B4"; phụ lục).
19. **Ảnh chụp màn hình Terminus2** (§2.1; quyết định #15). Terminus2 không có exit code, nên quy tắc này quyết định `p_err`, các feature chuỗi lỗi, B2 và B3 trên Terminus2.
    - Phần đem trừ là màn hình đầy đủ gần nhất cộng mọi output mới từ sau nó, thay cho observation ngay trước. Bản nháp chỉ trừ observation ngay trước, nên khi observation đó chỉ là output mới, lỗi cũ còn hiện trên màn hình bị đếm lại.
    - Màn hình còn echo lệnh của step thì chỉ lấy các dòng sau echo cuối. Không có bước này, phép trừ rộng hơn coi lỗi mới là dòng cũ khi agent chạy lại cùng lệnh hỏng và ra cùng dòng lỗi.
    - Đo bằng `results/p2-screen-rule/20261021-155804_seed0` (script `scripts/screen_rule.py`, chỉ đọc nội dung step), trên mọi run Terminus2: 31.831 step có observation, 5.758 là ảnh chụp toàn màn hình.
      - Số step có `p_err` = 1: 3.502 theo quy tắc bản nháp, 3.359 nếu chỉ mở rộng phần đem trừ, 3.339 theo quy tắc chốt.
      - Phép trừ rộng hơn đổi 143 step từ 1 sang 0. Phân tích vị trí dòng lỗi trên màn hình xếp 107 step là lỗi cũ hiện lại và 36 step là lỗi mới.
      - Quy tắc chốt giữ `p_err` = 0 cho cả 107 lỗi cũ và lấy lại 20 lỗi mới. Còn bỏ sót 16: 15 lệnh có output dài đẩy echo khỏi màn hình, 1 step chờ.
      - Ngoài 143 step đó, bước neo đổi thêm 82 step: 21 từ 0 sang 1, 61 từ 1 sang 0. Kiểm tay 6 mẫu, 3 mỗi chiều, đều đúng: lỗi mới ngay sau echo mà phép trừ bỏ mất, hoặc lỗi cũ nằm trên echo mà phép trừ không loại được.
      - Kiểm tay 8 màn hình trong 143 step: nhãn của script khớp cả 8. Trước khi regex prompt nhận tiền tố `(venv)`, 1 màn hình trong số đó bị xếp nhầm.
    - **Giới hạn:**
      - Khi không thấy echo, lỗi mới trùng từng ký tự với một dòng trong phần đem trừ vẫn bị bỏ sót.
      - Phân tích vị trí là heuristic. Với step còn echo, nó dùng chính tiêu chí của bước neo, nên chỉ phần kiểm tay là bằng chứng độc lập.

**D. Kết quả không dùng nhãn, có trước khi chốt**

20. **Bảng feature:** `results/p2-features/20261021-155710_seed0`, 143.013 step × 49 feature. Run ghi code `a407d5b`. `qcd/` ở commit này trùng `a18de8c`, vì commit sau chỉ thêm script trong `docs/`.
    - Chuỗi run: `20261021-104448_seed0` (code `487d5df`) → `20261021-142721_seed0` (`f6b57bf`, sau code review) → run này. Run trung gian `20261021-152825_seed0` (`ff46496`) chỉ dùng để đo quy tắc màn hình trước bước neo (điểm 19).
    - Giá trị feature đổi do các sửa ở nhóm B và C. Ví dụ (so `table.csv` của run `104448` và run này): trung bình gộp của `a_assert_drop` 0,0000 → 0,0100; `p_err_streak` của Terminus2 0,267 → 0,370.
    - So bảng feature của run `142721` với run này: `p_err` đổi ở 205 step Terminus2 (184 từ 1 sang 0, 21 từ 0 sang 1; điểm 19); `r_path_task` đổi ở 100 step (điểm 9); `t_fail` đổi ở 29 step (điểm 10 và 19). Không feature `a_*` nào đổi.
    - Không feature nào thiếu 100% ở mọi scaffold. Thiếu 100% chỉ có ở 12 feature † của mini-SWE-agent (theo thiết kế) và 3 feature của Terminus2 (`a_del_lines`, `a_lint_delta`, `a_self_over`), vì Terminus2 chỉ ghi file qua shell nên không có nội dung cũ.
    - Thời gian tính mỗi step, gồm cả ruff: p50 / p95 / p99 = 0,25 / 20,9 / 40,8 ms (gộp). p95 lớn nhất theo scaffold là 39,9 ms (SWE-agent).
    - Mức báo user của plan thực thi (p95 > khoảng 45 ms) không bị chạm.
21. **Validate B4 trên nebius:** `docs/2026-10-21-fsm-validation/notes.md`; run `results/p2-fsm-validation/20261021-155849_seed0`, code `a407d5b`. `table.csv` của run này trùng từng byte với run `20261021-141514_seed0` (code `f6b57bf`) mà `notes.md` dùng.
    - **V1** (chỉ cycle rate), phần test:
      - ở cùng ngưỡng, recall thấp hơn số theo Cho et al. (Table 41) ở cả 5 ngưỡng, từ −5,9 đến −22,8 điểm %;
      - precision cao hơn ở 4/5 ngưỡng.
      - Ở 2 cặp điểm có recall gần nhau, precision hai bên gần nhau, còn ngưỡng của mình thấp hơn một nấc. Giả thuyết "công thức cycle rate của bài gốc cho giá trị cao hơn" chưa kiểm chứng được, vì bài gốc không công bố công thức.
    - **V2** (monitor ở θ = 0,778): recall 0,372–0,615, so với 0,955 theo tác giả; precision 0,909–0,926, so với 0,859.
    - **Điều kiện báo user** (recall lệch > 20 điểm % ở cả 4 ngưỡng) không thỏa theo đúng chữ: 3/4 ngưỡng.
      - Điều kiện có khiếm khuyết: ở ngưỡng > 0,957, recall theo tác giả chỉ là 0,113, nên không thể lệch xuống quá 11,3 điểm %.
      - Vì vậy kết quả được trình user sau review cuối. User giữ B4 trong họ kiểm định chính (quyết định #15). Bài ghi vào phần giới hạn rằng B4 là bản cài lại lệch số công bố, kèm kết quả validate.
    - Citation Cho et al. (arXiv 2608.23670) chưa được user xác minh (CLAUDE.md §1).
22. **Rủi ro chi phí P3:** tune B3 ước khoảng 25–46 giờ thay vì 1,5 giờ (`design.md` §8). Thủ tục tune không đổi; plan P3 gom nhiều cấu hình vào một lần gọi runner.

## Phụ lục — không gian tham số

| Phương pháp | Không gian | Cách chọn |
|---|---|---|
| M1 (LightGBM, binary) | num_leaves {7, 15, 31, 63}; learning_rate {0,03; 0,1}; n_estimators {100, 300, 600}; min_child_samples {20, 50, 100}; feature_fraction {0,7; 1,0}; bagging_fraction {0,7; 1,0} (bagging_freq = 1 khi < 1); lambda_l2 {0; 1; 10}; CUSUM: δ {0; 0,5; 1}, c {3; ∞} | Random 30. Cấu hình đầu = mặc định LightGBM với δ = 0, c = ∞ |
| M2 (LogisticRegression L2; chuẩn hóa feature; giá trị thiếu → trung vị + cờ thiếu, fit trên tập train) | C {0,01; 0,1; 1; 10} × δ {0; 0,5; 1} × c {3; ∞} | Chạy hết 24 |
| B2 | p1 ∈ {MLE} ∪ {1,25; 1,5; 2; 3; 4} × p0; p0, p1 ước lượng gộp hoặc theo scaffold | Chạy hết 12 |
| B3 | kênh {e+m, e+m+x}; K {4, 8}; reservoir {64, 128, 256}; leak {0,1; 0,3; 0,5}; spectral radius {0,8; 0,9; 0,99}; cusum_k {0,25; 0,5; 1,0} | Random 30. Cấu hình đầu = mặc định của tác giả (e+m; 8; 128; 0,3; 0,9; 0,5) |
| B4 | u_min {2, 3, 4, 5, 6}, chọn riêng cho từng scaffold (#14) | Chạy hết 5 giá trị cho mỗi scaffold (20 lần đánh giá) |
| B0, B1, B1′ | Không có tham số | — |
