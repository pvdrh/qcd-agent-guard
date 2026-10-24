# 5. Phương pháp

Chương này mô tả detector đề xuất M1 đủ để cài lại; commit của code dùng cho từng run nêu ở phụ lục F (Bảng A20).

## 5.1 Tổng quan

Tại mỗi step k, M1 làm năm việc (Hình 2; Phần B §1, §3):

1. tính 49 feature từ step 1, …, k;
2. bộ chấm điểm GBDT (gradient-boosted decision trees) cho margin_k;
3. đổi margin_k thành ℓ_k, một xấp xỉ của LLR;
4. cập nhật thống kê CUSUM W_k;
5. so cặp (W_k, U) với ngưỡng (h, u_h) của scaffold.

Mô hình GBDT và π được xác định khi huấn luyện, còn ngưỡng (h, u_h) được đặt khi hiệu chỉnh; lúc chạy, cả ba là hằng số.
Detector không gọi LLM: feature chỉ dùng quy tắc phân tích văn bản, phép đếm và ruff.
Khi đánh giá, feature được tính bằng chính hàm cập nhật online, lặp qua các step của run.

![Hình 2. Pipeline của detector M1. Hàng trên chạy tại mỗi step k; hàng dưới xác định mô hình, π và ngưỡng trước khi chạy. Hình không chứa số liệu đo.](../figures/hinh-pipeline.svg)

## 5.2 Feature ba kênh

Mỗi step có 49 feature, chia thành ba kênh (Bảng 2); định nghĩa đủ từng feature nêu ở phụ lục A.2 (Bảng A2).

Bảng 2. Các nhóm feature theo kênh.

| Kênh | Nhóm | Số feature | Tín hiệu chính |
|---|---|---|---|
| Artifact code | A-edit | 19 feature | Thao tác sửa file; lỗi ruff trên nội dung mới của file `.py`; sửa lại cùng file, hoàn tác, sửa file test |
| Artifact code | A-test | 8 feature | Lần chạy test; kết quả theo dòng tổng kết hoặc exit code; test từng pass nay fail |
| Process | — | 18 feature | Loại step; lỗi; action lặp; tỷ lệ chu trình; độ dài action và observation |
| Bám yêu cầu | — | 4 feature | Token chung giữa action hoặc lời giải thích của agent và mô tả task; path trùng token của mô tả task |

Không có bộ đếm cộng dồn từ đầu run.
Các bộ đếm chỉ tính trong cửa sổ tối đa 20 step, hoặc trên chuỗi step liên tiếp kết thúc ở k và đặt lại khi chuỗi bị ngắt; khoảng cách tới một sự kiện trước đó bị chặn ở 50; feature tính từ đầu run chỉ là cờ 0/1.
Lý do: bộ đếm cộng dồn tăng theo k nên đóng vai trò đồng hồ, mà run F⁺ thường dài hơn run S (mục 6.1); một đồng hồ vì vậy cũng tách được hai nhóm mà không nhận ra thay đổi nào.
Vì cùng lý do, chỉ số step k không phải là feature; biến thể M1k thêm k chỉ để mô tả (mục 6.4).
Tuy vậy, ngưỡng chặn 50 lớn hơn trung vị độ dài run (mục 6.1), nên trên phần lớn run các feature khoảng cách vẫn tăng theo k, tức vẫn mang một phần thông tin thời gian (mục 9.2).

Nhóm A-edit lấy thao tác sửa file từ tham số của tool sửa file và từ lệnh shell, như heredoc hay `sed -i`.
Với nội dung mới của file `.py`, ruff 0.15.12 [@ruff] đếm lỗi cú pháp và lỗi thuộc hai nhóm luật F và S.
Nhiều thao tác sửa chỉ chứa một đoạn của file; với đoạn code, chỉ đếm các mã lỗi ít báo sai khi tách khỏi file, chọn trước bằng một phép thử trên nội dung step, không dùng nhãn (phụ lục A.3).
Ở mini-SWE-agent, tỷ lệ thao tác ghi file `.py` tái dựng được nội dung không đạt ngưỡng đã đăng ký (Phần A §9), nên 12 feature suy ra từ nội dung sửa được để trống; các feature dựa trên việc có sửa file vẫn được giữ.

Nhóm A-test nhận ra lần chạy test và đọc kết quả từ dòng tổng kết của 7 framework test, hoặc từ exit code khi không có dòng tổng kết.
Kênh process mô tả hành vi của agent: loại step; lỗi theo exit code hoặc theo mẫu lỗi trong observation; action lặp, nhận ra bằng khóa action (loại step, lệnh và tham số đã chuẩn hóa); tỷ lệ chu trình trong 10 step cuối.
Kênh bám yêu cầu đo mức trùng token giữa action, hoặc lời giải thích của agent, và mô tả task.
Feature không xác định được ở một step để trống (NaN), và LightGBM xử lý trực tiếp giá trị thiếu.

Mỗi scaffold ghi trajectory theo định dạng riêng; quy tắc tách step của từng scaffold nêu ở phụ lục A.1 (Bảng A1).
Hai quy tắc khác xuất phát từ cách Terminus2 ghi trajectory.
Thứ nhất, Terminus2 gửi cả lô lệnh của một episode trong một lần, nên màn hình sau episode chỉ được gắn vào lệnh cuối của lô; gắn vào các lệnh trước sẽ cho feature của step k thấy output của các step sau.
Thứ hai, khi observation là ảnh chụp toàn màn hình, mọi phép tìm mẫu chỉ chạy trên phần output mới, để lỗi cũ còn trên màn hình không bị đếm lại.

## 5.3 Bộ chấm điểm, LLR và CUSUM

Bộ chấm điểm học trên các step của run S và run F⁺ thuộc các fold train (Phần B §2).
Nhãn step là y = 1 khi run thuộc F⁺ và k ≥ τ, còn lại y = 0 (Phần A §4); run F⁰ không có τ nên không được dùng.
M1 dùng LightGBM 4.6.0 [@ke2017] với objective binary, không đặt trọng số lớp và không dừng sớm; tham số được chọn bằng tune (mục 6.3).
Với feature x_k của step k, mô hình cho margin_k = logit p_k, trong đó p_k là xác suất mô hình gán cho y = 1.

Gọi π là tỷ lệ step có y = 1 trong tập train của đúng lần fit đó.
Mức tăng của thống kê tại step k là ℓ_k = clip(margin_k − logit π, −c, c), với clip(x, −c, c) = max(−c, min(x, c)) (Phần B §3).
Cách gọi ℓ_k là LLR dựa trên định lý Bayes.
Nếu p_k đúng là xác suất hậu nghiệm của y = 1 khi biết x_k, và π là xác suất tiên nghiệm, thì logit p_k − logit π = log [f₁(x_k) / f₀(x_k)], với f₁ và f₀ là mật độ của feature ở step sau và trước thay đổi.
Vế phải là LLR của một step, cũng là gia số của CUSUM cổ điển (mục 2.1).
Ở đây ℓ_k chỉ xấp xỉ đại lượng này: xác suất của bộ chấm điểm không được hiệu chỉnh riêng, và các step trong một run không độc lập (mục 9.2).

Thống kê là CUSUM của ℓ_k [@page1954]: W_0 = 0, W_k = max(0, W_{k−1} + ℓ_k − δ), và s_k = W_k (Phần B §3).
Chặn ±c giới hạn ảnh hưởng của một step lên thống kê; c = ∞ nghĩa là không chặn.
Drift δ được trừ ở mỗi step, nên W_k chỉ tăng khi ℓ_k > δ.
Hai tham số c ∈ {3, ∞} và δ ∈ {0; 0,5; 1} được tune cùng tham số của GBDT (mục 6.3); cấu hình đã chọn ở từng outer fold nêu ở Bảng A21.
Run có thống kê bằng NaN được tính là run mà phương pháp gặp lỗi (mục 6.6).

## 5.4 Ngưỡng split conformal theo scaffold

Ở mỗi outer fold và mỗi seed, ngưỡng được đặt riêng cho từng scaffold và từng α ∈ {0,05; 0,1} (Phần B §3).
Tập hiệu chỉnh gồm các run S của scaffold đó trong fold hiệu chỉnh, mỗi task rút một run theo seed; n là số task.
Run i của tập hiệu chỉnh có điểm M_i = max_k s_k, tức giá trị lớn nhất của thống kê trên cả run, và số phá thế hòa U_i.
Với r = ⌈(n+1)(1−α)⌉, ngưỡng (h, u_h) là cặp (M_i, U_i) nhỏ thứ r theo thứ tự từ điển nếu r ≤ n; ngược lại h = +∞, và các run của scaffold đó trong fold test không có báo động.
Điều kiện r > n tương đương n < 1/α − 1, tức n < 19 ở α = 0,05 và n < 9 ở α = 0,1.

Ngưỡng này chặn PFA nhờ hai tính chất.
Thứ nhất, một run có báo động khi và chỉ khi cặp (M, U) của nó lớn hơn (h, u_h), vì thống kê vượt ngưỡng tại một step nào đó khi và chỉ khi giá trị lớn nhất của nó vượt ngưỡng.
Thứ hai, theo bổ đề phân vị mẫu [@lei2018, eq. (2)], nếu cặp của một run mới exchangeable với n cặp hiệu chỉnh thì xác suất cặp này lớn hơn cặp nhỏ thứ r không vượt 1 − r/(n+1) ≤ α.

Đảm bảo này dựa trên ba điều kiện.

- Mô hình chỉ học trên các fold train, tách khỏi fold hiệu chỉnh và fold test; fold được chia bằng hash của tên task, nên việc một task rơi vào fold hiệu chỉnh hay fold test được coi như một phép chia ngẫu nhiên (mục 6.2).
- Tập hiệu chỉnh có mỗi task một run, còn run mới là một run S lấy ngẫu nhiên từ một task lấy ngẫu nhiên; vì vậy đại lượng được đảm bảo là PFA theo trọng số task (mục 4.3).
- Đảm bảo là biên: xác suất lấy trên cả phép rút tập hiệu chỉnh lẫn run mới, không phải cho một tập hiệu chỉnh cố định [@lei2018, Remark 3; @angelopoulos2023, §3.2].

Nếu dùng mọi run S, các run cùng task gom cụm và không exchangeable với một run của task mới; cách này chỉ dùng cho phân tích độ nhạy (Phần B §8).
Exchangeability không kiểm định được trên dữ liệu; giới hạn này bàn ở mục 9.4.

Phá thế hòa cần thiết vì một số baseline có thống kê rời rạc, như B0 (s_k = k) hay StuckDetector (mục 6.3).
Khi đó nhiều run có cùng M; cận 1 − r/(n+1) vẫn đúng, nhưng nếu không phá thế hòa thì các phương pháp này dùng ít hơn α, nên so sánh giữa các phương pháp không cùng mức.
Để xác suất báo động không thấp hơn α quá nhiều, phép xếp hạng cần thống kê có phân phối liên tục, và phá thế hòa ngẫu nhiên thay được giả định này [@lei2018, Remark 1].
Mọi phương pháp, trừ tham chiếu B1′, dùng cùng thủ tục và cùng tập hiệu chỉnh.

## 5.5 Ước lượng điểm thay đổi τ̂

Khi có báo động tại a, M1 ước lượng điểm thay đổi bằng τ̂ = 1 + max{j < a : s_j = 0}, với quy ước s_0 = 0.
Như vậy τ̂ là step ngay sau lần cuối thống kê bằng 0 trước báo động, tức step mở đầu đoạn thống kê dương cuối cùng trước báo động.
Ước lượng này chỉ có ở các detector dạng CUSUM: M1, M2, B2 và B3 (Phần B §5).
Với B3, τ̂ tính trên CUSUM của kênh đạt giá trị lớn nhất tại a; hòa thì lấy kênh có chỉ số nhỏ nhất (amendment 2 của Phần B, E3).

## 5.6 Suy luận GBDT bằng Python thuần

Mô hình LightGBM được xuất ra JSON; module `qcd/gbdt.py` tính margin bằng tổng giá trị lá của các cây và xử lý giá trị thiếu theo quy tắc của LightGBM 4.6.0.
Module chỉ dùng thư viện chuẩn của Python, để detector có thể chạy trong hook của harness mà không cần cài LightGBM; việc đóng gói thành plugin thuộc bản sau của bài.
Khi train các model cuối của M1 (mục 6.3), mỗi model được kiểm parity ngay sau khi fit: trên mọi step của 50 run rút từ fold test, chênh lệch tuyệt đối của margin và của xác suất giữa `gbdt.py` và LightGBM không được vượt ngưỡng đặt trước 10⁻⁶.
Phép kiểm chỉ đọc feature của fold test, không đọc nhãn.
Cả 25 model (5 seed × 5 outer fold) đều đạt: chênh lệch margin lớn nhất bằng 0, chênh lệch xác suất lớn nhất dưới 10⁻¹⁵.
Độ trễ mỗi step được đo với `gbdt.py` làm bộ chấm điểm (mục 6.8, mục 7.6).

## 5.7 Biến thể M2

M2 giống M1, chỉ khác bộ chấm điểm: logistic regression có phạt L2, với margin_k là giá trị hàm quyết định tuyến tính; M2 chỉ được mô tả, không đưa vào kiểm định (Phần B §1).
Giá trị thiếu được thay bằng trung vị kèm cờ thiếu và feature được chuẩn hóa, mọi bước biến đổi đều fit trên tập train (Phần B, phụ lục; phụ lục B.2).
