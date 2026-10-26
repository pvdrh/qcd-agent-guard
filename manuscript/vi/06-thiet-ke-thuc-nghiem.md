# 6. Thiết kế thực nghiệm

Chương này mô tả thiết kế đã đăng ký trước, gồm Phần A, Phần B và các amendment, cùng mọi sai lệch so với thiết kế đó (mục 6.9).
Các giai đoạn của dự án được gọi tắt: P0 thăm dò dữ liệu; P1 dựng pipeline dữ liệu; P2 cài feature, detector và baseline; P3 tune và train trên các fold ngoài fold test; P4 đánh giá trên fold test.
Run đánh giá chính của P4 là run E1, run đo độ trễ tính toán là run E2; ký hiệu E1–E10 đứng sau tên một amendment là mục của amendment đó, không phải run.
Ký hiệu #n là quyết định số n trong sổ quyết định của dự án, lưu cùng các văn bản pre-registration.

## 6.1 Dữ liệu và bộ lọc

Dữ liệu là `NJU-LINK/CodeTraceBench` trên Hugging Face, ghim ở revision `aa213b8`; cả 3.302 file đều được đối chiếu checksum.
Split `full` có 3.316 dòng manifest; bài CodeTracer ghi 3.326 trajectory sau lọc (theo tác giả) [@li2026codetracer, tr. 2–3].
Bộ lọc theo Phần A §5 và amendment 1 của Phần A:

- giữ run có ít nhất 5 step, aligned, và τ ≤ T nếu có τ (mục 4.2);
- loại 106 run Terminus2 có `solved` không xác định;
- trajectory trùng nội dung chỉ giữ một run; nhóm trùng mang τ hoặc quần thể khác nhau bị loại cả nhóm.

Có 13/33 nhóm dòng manifest cùng nội dung trajectory được gán τ hoặc quần thể khác nhau giữa các dòng, một bằng chứng về nhiễu nhãn (mục 9.2).
Số dòng manifest vi phạm τ ≤ `step_count` là 0 (run mô tả `p1-describe-arxiv`, quyết định #22), nên bộ lọc này không loại run nào.
Theo data card của P1 (§4), 2.939/3.316 dòng manifest cho run aligned; số còn lại gồm 137 run lệch số step, 215 run không đọc được trajectory và 25 run không có artifact.
Bộ lọc tiếp theo loại 106 run có `solved` không xác định, 32 run trùng và 36 run thuộc nhóm trùng mâu thuẫn.
Còn lại 2.765 run được giữ (S 1.214, F⁺ 1.012, F⁰ 539); Bảng 3 cho số run và số task theo phạm vi.

Bảng 3. Số run (số task) theo phạm vi và quần thể, sau bộ lọc; sinh từ E1 bằng `make_tables.py` ([bang-du-lieu.md](../tables/bang-du-lieu.md)).

Run F⁺ dài hơn run S: trung vị số step của run F⁺ là 34, của run S là 25; phân vị 90 lần lượt là 113,9 và 52 (run `p1-describe-arxiv`).
Tập con `verified` theo tiêu chí của tác giả (ít nhất 20 step, tỷ lệ stage lỗi không quá 0,3) còn S 488, F⁺ 205, F⁰ 220 (Phần A §7).
Tỷ lệ thao tác ghi file `.py` tái dựng được nội dung của mini-SWE-agent là 0,825, dưới ngưỡng 0,90 đã đăng ký (Phần A §9); ba scaffold còn lại đạt ngưỡng và tạo thành phạm vi G3.
Lọc aligned có thể gây thiên lệch: 197 run mini-SWE-agent trên TB không có file trajectory, phần lớn là run thất bại (mục 9.3).

## 6.2 Chia fold

Mỗi task thuộc một fold, fold(task) = sha256(`task_name`) mod 5, nên mọi run của một task nằm cùng fold (Phần A §6).
Với fold test k, fold (k+1) mod 5 là fold hiệu chỉnh và chỉ dùng run S; ba fold còn lại để train, trong đó inner CV lần lượt để riêng từng fold làm validation (Phần B §2).
Mỗi run có đúng một dự đoán cho mỗi seed, lấy từ outer fold chứa run đó; metric tính trên dự đoán gộp của 5 fold.
Quy tắc theo tên task bỏ sót trường hợp một task mang hai tên; review dữ liệu thấy 1 trường hợp như vậy (mục 9.3).

## 6.3 Baseline và tune

Bảng 4. Các baseline (định nghĩa đủ ở phụ lục B.1).

| ID | Phương pháp | Thống kê theo step | Dữ liệu train | Tham số tune |
|---|---|---|---|---|
| B0 | Đếm step | s_k = k | — | — |
| B1 | StuckDetector của OpenHands, hiệu chỉnh | max(r1/4, r2/3, r4/6) theo ba luật lặp | — | — |
| B1′ | StuckDetector, nguyên bản | Báo động khi một luật kích hoạt; không kiểm soát α | — | — |
| B2 | CUSUM Bernoulli | CUSUM trên cờ lỗi `p_err` | Step của run S, F⁺, dùng τ | p1; gộp hay theo scaffold (12 cấu hình) |
| B3 | Dubey | Max qua kênh của CUSUM trên echo state network (ESN) | Chỉ run S | Kênh, ESN, tham số CUSUM |
| B4 | Heuristic tỷ lệ chu trình theo Cho et al. | max(cycle rate có cổng, 1 − 1/L_k) | Độ dài trace train | u_min theo scaffold |

Lý do chọn từng baseline (Bảng 4):

- B0 kiểm độ dài run: một phương pháp không hơn B0 có thể chỉ phản ánh việc run F⁺ dài hơn.
- B1 là luật phát hiện vòng lặp có sẵn trong harness OpenHands, port từ commit `18365e0` [@wang2025openhands], bỏ hai luật không áp dụng được cho chuỗi step.
- B2 là CUSUM cổ điển [@page1954] trên một tín hiệu lỗi, học từ τ như M1.
- B3 là monitor online có code công bố: code gốc của Dubey ở commit `d756e2d` [@dubey2026] chạy qua adapter, với kênh e+m hoặc e+m+x.
  B3 được fit one-class trên run S như thiết kế của tác giả, nhưng gộp cả bốn scaffold, trong khi tác giả yêu cầu thu run khỏe riêng cho từng deployment [@dubey2026, tr. 11–12].
  B3 không dùng kênh token-surprisal, vì trace không có log-prob, và không dùng kênh content-grounding g, có trong code nhưng không thuộc không gian tune đã đăng ký (phụ lục B.2; mục 9.2).
  Ngưỡng gốc, phân vị 1 − β của điểm max trên các episode khỏe [@dubey2026, tr. 4], được thay bằng ngưỡng conformal chung.
- B4 là heuristic tỷ lệ chu trình (cycle rate) trên chuỗi activity, cài lại theo mô tả monitor máy trạng thái hữu hạn (FSM) của Cho et al. [@cho2026], vì bài gốc không công bố code và không cho công thức cycle rate.
  Công thức dùng ở đây là của bài, nên B4 không phải bản sao của monitor gốc.

B4 được đối chiếu trên `nebius/SWE-agent-trajectories` [@nebius2024swetraj]: ở cùng ngưỡng, recall thấp hơn số công bố 5,9–22,8 điểm %, còn precision cao hơn ở 4/5 ngưỡng (#15).
Số công bố là theo tác giả; phép đối chiếu không có tiêu chí đạt hay không, vì bài gốc thiếu bảng ánh xạ lệnh và công thức (mục 9.2).

Mọi phương pháp, trừ B1′, dùng cùng thủ tục tune và cùng tập hiệu chỉnh (Phần B §4):

- random search chọn tối đa 30 cấu hình cho mỗi phương pháp, với seed 0; cấu hình mặc định (của LightGBM với M1, của tác giả với B3) luôn có mặt;
- mục tiêu tune là tỷ lệ phát hiện trên fold validation, với ngưỡng trong mẫu theo scaffold (cặp nhỏ thứ ⌈0,9·n⌉ của mọi run S trong fold đó), trung bình qua 3 inner fold; hòa thì chọn cấu hình đứng trước;
- tune chỉ làm ở α = 0,1 và trên mọi run S, còn đánh giá đặt ngưỡng trên một run mỗi task; cấu hình đã chọn được dùng cho cả hai mức α;
- B4 chọn u_min riêng cho từng scaffold.

Ở mỗi outer fold, mô hình cuối được train lại trên 3 fold train với cấu hình đã chọn, cho 5 seed (0–4).
Seed điều khiển yếu tố ngẫu nhiên của mô hình, việc rút một run mỗi task khi hiệu chỉnh, và số U.
B0, B1 không có tham số và B4 chỉ có u_min, nên ba baseline này dùng ít ngân sách tune hơn M1; đó là do định nghĩa của chúng, không do thủ tục.
Không gian tham số của từng phương pháp nêu ở Bảng A3, và cấu hình đã chọn ở từng outer fold nêu ở Bảng A21.

P3 có hai điểm dừng đăng ký trước (Phần B §9; amendment 1 E1): (i) cận dưới CI của PFA theo trọng số task trên nửa đo của fold hiệu chỉnh vượt α; (ii) mục tiêu tune của M1 không lớn hơn max(B0, B1).
Ở seed 0, seed dùng để quyết định theo amendment 1, không điểm dừng nào kích hoạt (#17; mục 9.1).

## 6.4 Biến thể cho RQ1

Bốn ablation được kiểm định so với M1 (Phần B §7):

- A1 bỏ kênh artifact code (A-edit và A-test), so trên phạm vi G3;
- A2 bỏ kênh process;
- A3 bỏ kênh bám yêu cầu;
- A4 bỏ phần cộng dồn: s_k = logit p_k − logit π, không chặn, với margin và π của chính M1.

A1–A3 được tune lại với cùng ngân sách và thủ tục như M1; A4 được hiệu chỉnh như mọi phương pháp và không có τ̂ (amendment 2 E2).
Ba biến thể khác cũng được tune lại nhưng chỉ để mô tả: bỏ riêng A-edit (A1e), bỏ riêng A-test (A1t), và thêm chỉ số step k làm feature (M1k).

## 6.5 RQ3: chuyển scaffold

RQ3 chỉ dùng M1, theo leave-one-scaffold-out (Phần B §7).
Với fold test k và scaffold đích t:

- fold (k+3) và (k+4) mod 5 dùng để train và tune, chỉ trên run của 3 scaffold nguồn, với inner CV 2 fold theo cả hai chiều;
- fold (k+1) và (k+2) mod 5 là tập hiệu chỉnh, chỉ gồm run S, mỗi task một run;
- fold k là fold test, chỉ gồm run của t.

Như vậy task của tập hiệu chỉnh không trùng task mà mô hình nguồn đã thấy.
RQ3 đo việc chuyển mô hình và ngưỡng sang scaffold đích khi đã có adapter viết tay cho scaffold đó; quy tắc tách step của cả bốn scaffold được viết khi đã thấy định dạng của chúng (mục 5.2).
Ngưỡng được đặt theo hai cách: (a) từ run S của 3 scaffold nguồn, gộp lại; (b) từ n task của t rút ngẫu nhiên trong tập hiệu chỉnh, với n ∈ {20, 50, 100, 200, 500}.
Cách (b) chỉ dùng n mà cả 5 fold đều đủ task; danh sách n của từng scaffold nêu ở Bảng A7 (amendment 2 E6).
Với mỗi n, mỗi seed rút 20 lần; kết quả báo trung bình ± độ lệch chuẩn qua 100 cặp (seed, lần rút).
Ở cách (b), PFA trên scaffold đích được đảm bảo theo cấu trúc, vì ngưỡng đặt trên run S của chính scaffold đó (mục 5.4).
Metric là PFA theo trọng số task và tỷ lệ phát hiện trên run của t ở fold test, gộp 5 fold.

## 6.6 Metric và phân tích phụ

Metric chính được định nghĩa ở chương 04; mục này nêu metric phụ và cách tính chung (Phần B §5; amendment 2 E1, E3).

- EDD ghép cặp: so M1 với từng baseline, ở mỗi seed lấy trung vị của hiệu độ trễ trên các run mà cả hai cùng phát hiện.
- Trên run phát hiện: tỷ lệ báo động rơi vào step cuối (a = T), và số step còn lại T − a.
- F1 theo README của CodeTraceBench, với tập dự đoán là {τ̂}, chỉ cho bốn detector có τ̂ (phụ lục C, Bảng A6).

Metric được báo ở phạm vi gộp, 4 scaffold, SWE/TB, tập con `verified` và phạm vi G3; kiểm định chỉ làm ở phạm vi gộp, riêng A1 ở phạm vi G3.
Mọi metric tính cho từng seed, rồi báo trung bình ± độ lệch chuẩn qua 5 seed.
CI 95% là CI của trung bình 5 seed, tính bằng bootstrap percentile theo cụm task, 10.000 lần: mỗi lần rút lại các task, tính metric ở từng seed trên run của các task được rút, rồi lấy trung bình.
Run mà phương pháp gặp lỗi, kể cả khi thống kê có giá trị NaN, được tính là có báo động nếu là run S và là bỏ lỡ nếu là run F⁺; run F⁰ lỗi được đếm riêng (Phần B §9; amendment 1 E2).
Quy tắc cho metric không xác định, CI Clopper–Pearson [@clopper1934] của PFA theo run, và cách đối chiếu PFA với α theo từng ô (amendment 2 E1, E8) nêu ở phụ lục C (Bảng A4, A5); mục 7.1 dùng chúng khi đọc PFA.

Phần B §8 đăng ký trước mười phân tích độ nhạy, liệt kê ở phụ lục E cùng kết quả; mục 7.1, mục 8.2 và mục 8.3 nêu các độ nhạy 3, 5, 6, 7, 8 và 9.
Một trong số đó dùng nhãn của Failure as a Process [@zhao2026faap]; nhãn này chỉ dùng để đánh giá và chỉ có ở phần TB ghép được (#11).

Amendment 2 đăng ký thêm một phân tích mô tả: so tỷ lệ phát hiện khi PFA được đặt khớp nhau, với ngưỡng oracle đặt trên run S của chính fold test (E10).
Ngưỡng này không có đảm bảo và không triển khai được; kết quả ở mục 7.4 chỉ để mô tả.

Amendment 3 thêm bốn phân tích mô tả X1–X4 và biến thể hậu nghiệm M1-out (X5), khám phá, đăng ký sau khi mở fold test, không kiểm định:

- X1: Δ_tầng = báo động trên F⁺ − PFA trên S, theo tầng độ dài;
- X2: AUROC trên cặp (F⁺, S) cùng nhóm (scaffold, task) (A_trong), khác task (A_ngoài), và cùng nhóm, run F⁺ ngắn hơn (A_ngắn);
- X3: D = hiệu ℓ (độ nhạy 6) trừ hiệu ở 10 step trước τ; hiệu tại τ giả trên S;
- X4: dịch τ đi d ∈ {−3, …, 3} step khi đánh giá;
- X5: train bằng nhãn kết cục run, tune theo mục tiêu không dùng τ.

## 6.7 Kiểm định

Có bốn họ kiểm định, mỗi họ hiệu chỉnh Holm riêng [@holm1979] (Phần B §6–§7; amendment 2 E4):

- RQ2: M1 so với B0, B1, B2, B3, B4, ở α = 0,1 (họ chính, chứa endpoint chính) và ở α = 0,05;
- RQ1: M1 so với A1, A2, A3, A4, ở hai mức α như trên.

Với mỗi run F⁺ r, f_r là tỷ lệ seed phát hiện được r, và d_r = f_r(M1) − f_r(B), với B là phương pháp được so.
Với mỗi task t, D_t là tổng d_r trên các run F⁺ của t; thống kê là Σ_t D_t.
Kiểm định hoán vị đổi dấu từng D_t, 100.000 lần, dùng chung một ma trận dấu cho mọi so sánh; p hai phía bằng (1 + số lần |thống kê hoán vị| ≥ |thống kê quan sát|) / 100.001.
Kích thước hiệu ứng là Δ = trung bình d_r, kèm CI 95% bootstrap theo cụm task.
"Khác biệt có ý nghĩa" khi p sau hiệu chỉnh Holm nhỏ hơn 0,05; CI chỉ dùng để báo độ lớn.

Phần B §6 đăng ký trước cách diễn giải.
M1 so với B0, B1, B3, B4 là so hai phương pháp hoàn chỉnh, khác cả mức giám sát lẫn feature, nên đóng góp của feature chỉ kết luận qua RQ1.
M1 so với B2 là so bộ chấm điểm nhiều feature với CUSUM trên một tín hiệu, cả hai cùng học từ τ.
M2, PFA, EDD và định vị chỉ được mô tả, không kiểm định.
Mọi kiểm định có điều kiện theo các fold và mô hình đã chọn (mục 9.4).

## 6.8 Đo độ trễ tính toán

Độ trễ tính toán chỉ đo cho M1, phương pháp sẽ được đóng gói: mỗi run được giữ được phát lại một lần bằng M1 seed 0 của outer fold chứa run đó (amendment 2 E7).
Thời gian một step gồm cập nhật feature (kể cả ruff), chấm điểm bằng `gbdt.py` và cập nhật ℓ_k, W_k, đo bằng `time.perf_counter`; kết quả báo p50, p95 và p99, gộp và theo scaffold.
Với mini-SWE-agent, các feature suy ra từ nội dung sửa được tính rồi mới để trống, như khi dựng bảng feature, nên thời gian đo gồm cả phần ruff của chúng.
Phép tự kiểm cho thấy W_k phát lại khớp thống kê của M1 trong lần train cuối trên mọi step, với sai số tuyệt đối lớn nhất bằng 0, và ruff không lần nào trả về giá trị rỗng (run E2).
Đây là độ trễ tính toán của phép phát lại trên một laptop (mục 6.10), không phải của plugin chạy trong hook; RQ4 thuộc bản sau của bài (mục 9.3).

## 6.9 Pre-registration và sai lệch

Các văn bản đăng ký là pre-registration nội bộ: mốc thời gian là commit git trong repo của dự án, không phải một sổ đăng ký bên ngoài.
Mốc thời gian của các văn bản đăng ký:

- Phần A commit `1241f2a` ngày 2026-10-20, trước khi đếm số liệu P0, giai đoạn chỉ đếm số run theo quần thể, kiểm các điều kiện dữ liệu đã đăng ký và ghép với nhãn Failure as a Process, không train mô hình nào; amendment 1 của Phần A commit `069d3e0` cùng ngày, trước khi có feature.
- Phần B chốt ở `36dbd4c` ngày 2026-10-21, trước mọi metric tính theo nhãn, với code ghim `a18de8c`; amendment 1 của Phần B chốt ở `7199213` cùng ngày, trước P3.
- Amendment 2 chốt ở `a53163a` ngày 2026-10-22, sau P3 và trước P4.
- Fold test được mở lần đầu ở run đánh giá E1, ngày 2026-10-22.
- Amendment 3 chốt ở `4c7adb3` ngày 2026-10-26, sau E1 và sau khi bản Việt được duyệt, trước mọi run của nó; run đánh giá của amendment này là E3.
- Amendment 4, viết sau E3 và chốt ở `a20619f` cùng ngày (2026-10-26), chỉ thêm một cách đọc cho X2, đăng ký sau khi đã thấy số.

Bảng 5 liệt kê mọi sai lệch so với các văn bản này, theo thứ tự thời gian.
M1 không bị sửa sau khi thấy kết quả trên fold test (amendment 2 E9); amendment 3 chỉ thêm phân tích khám phá, và amendment 4 chỉ thêm một cách đọc.

Bảng 5. Các sai lệch so với pre-registration.

| # | Sai lệch | Nguồn | Lúc xảy ra | Xếp loại |
|---|---|---|---|---|
| 1 | Loại run có `solved` không xác định; gộp trajectory trùng, loại nhóm trùng mâu thuẫn; cải tiến adapter | Amendment 1 của Phần A; #12 | P1, trước P2 | Amendment trước khi có feature, mô hình hay kết quả |
| 2 | Bổ sung chi tiết cài đặt và sửa sau code review; B1 theo bản gốc, khóa action của `think`, u_min của B4 theo scaffold (#14); quy tắc ảnh chụp màn hình Terminus2, giữ B4 trong họ chính (#15) | Phần B, "Thay đổi so với bản nháp" | Trước khi chốt Phần B; không nhìn nhãn | Thay đổi bản nháp mà Phần B §10 cho phép; #14, #15 do tác giả quyết định |
| 3 | Code B3 sửa sau mốc ghim: runner chạy theo lô, chỉ bắt lỗi chấm dự kiến | Commit `79e574d`, `4783aee`; amendment 1 E2 | Trước P3 | Chi tiết cài đặt; có test lô bằng lẻ |
| 4 | Làm rõ điểm dừng (i); quy tắc run lỗi và cấu hình lỗi; đính chính một câu lý do của B4 | Amendment 1 của Phần B; #16 | Trước P3 | Amendment trước khi có metric theo nhãn |
| 5 | Mười ô baseline có PFA điểm > α trên nửa đo được ghi nhận, không debug | #17 | Sau P3, trước P4 | Không đổi thủ tục (mục 9.4) |
| 6 | Làm rõ thủ tục của P4 (gộp seed, CI, biến thể, kiểm định, độ nhạy, RQ3, độ trễ, đọc PFA); thêm E10 và trần chặt của F1 | Amendment 2; #18 | Sau P3, trước mọi metric trên fold test; đã thấy mục tiêu inner CV, PFA trên nửa đo, số task theo fold | Amendment trước khi mở fold test, ghi rõ điều đã thấy |
| 7 | Sửa câu chữ E1.2 của amendment 2 (danh sách task cho độ nhạy 7), một giờ sau khi chốt | Commit `3815160` | Trước mọi run P4 | Làm rõ cho khớp code; không đổi thủ tục |
| 8 | Sửa theo code review của P4: đếm ô h = 0, cờ A20, đếm a = T, ghi phiên bản thư viện | Commit `69a5f11`; báo cáo P4 §1.3 | Trước các run P4 | Cài đặt theo thiết kế P4 |
| 9 | Thêm giá trị từng seed của hai section vào phụ lục báo cáo | Commit `3ae69f9`; #19 | Sau E1 | Lỗi code theo amendment 2 E9.1; không chạy lại E1, không số nào đổi |
| 10 | Mục "các ô có số thuận chiều hơn M1": tiêu chí chọn sau khi thấy E1 | #19; báo cáo P4 §7 | Sau E1 | Phần trình bày, không phải phân tích mới (mục 7.7) |
| 11 | RQ4, độ trễ mỗi tool call khi M1 chạy như plugin, để cho bản sau | #21 | Sau E1, khi chốt phạm vi bản arXiv v1 | Phạm vi báo cáo; không đổi thủ tục hay số nào |
| 12 | Run mô tả `p1-describe-arxiv`: số run vi phạm τ ≤ `step_count`, độ dài run | #22 | Sau E1, khi viết bản thảo | Số mô tả dữ liệu mà Phần A §5 yêu cầu; không đọc kết quả của phương pháp nào |
| 13 | Amendment 3: bốn phân tích mô tả X1–X4 và một biến thể hậu nghiệm M1-out (X5) | Amendment 3; #24 | Sau E1; đã thấy mọi kết quả E1, E2 và bản Việt | Phân tích khám phá, đăng ký sau khi mở fold test; không kiểm định, không đổi số nào đã có |
| 14 | Danh sách các ô X có số thuận chiều hơn M1: mở rộng tiêu chí của mục 7.7 sang metric X, chọn sau khi thấy E3 | Báo cáo amendment 3, mục 8; #25 | Sau E3 | Phần trình bày, không phải phân tích mới (mục 7.8) |
| 15 | Amendment 4: cách đọc G1 khi A_ngắn nhỏ hơn 0,5, với CI không chứa 0,5 | Amendment 4 (chốt ở `a20619f`); #25 | Sau E3; đã thấy X1–X5 | Cách đọc đăng ký sau khi đã thấy số; không thêm phân tích, không đổi số nào |

## 6.10 Môi trường

Mọi run chạy trên một laptop i5-8300H, 16 GB RAM, Windows 10, với Python 3.10.0, LightGBM 4.6.0 và ruff 0.15.12 (tên CPU và RAM theo báo cáo P4 §1.1; phiên bản theo `env.txt` của các run, Bảng A20).
Mọi run dùng cho số liệu có `code_dirty: false`; phiên bản đủ của các thư viện, môi trường riêng của B3, và danh sách run kèm commit nêu ở Bảng A20.
