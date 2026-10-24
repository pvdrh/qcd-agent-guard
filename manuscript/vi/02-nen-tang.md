# 2. Nền tảng

Chương này trình bày ba nền tảng của phương pháp: phát hiện thay đổi nhanh nhất với thủ tục CUSUM (mục 2.1), split conformal (mục 2.2), và bộ dữ liệu CodeTraceBench cùng nhãn dùng để định nghĩa τ (mục 2.3).
Mỗi kết quả lý thuyết được nêu kèm điều kiện của nó trong nguồn gốc.

## 2.1 Phát hiện thay đổi nhanh nhất và CUSUM

Bài toán phát hiện thay đổi nhanh nhất (QCD) cổ điển xét một dãy quan sát độc lập X_1, X_2, …: các quan sát trước thời điểm thay đổi m có mật độ f₀, từ quan sát thứ m trở đi có mật độ f₁; f₀ và f₁ đã biết, còn m chưa biết [@lorden1971, tr. 1897; @moustakides1986, tr. 1379].
Với quy tắc phát hiện là một thời điểm dừng N (stopping time) [@moustakides1986, tr. 1379], Lorden đo độ trễ theo trường hợp xấu nhất, Ē₁N = sup_m ess sup E_m[(N − m + 1)⁺ | X_1, …, X_{m−1}], tức lấy cận trên cả theo m lẫn theo các quan sát trước m [@lorden1971, eq. (1), tr. 1897].
Báo động giả được kiểm soát bằng ràng buộc E₀N ≥ γ, với E₀ là kỳ vọng khi không có thay đổi; E₀N chính là độ dài chạy trung bình khi không có thay đổi, ARL₀ [@lorden1971, tr. 1897–1898].
Bài toán tối ưu là tìm N có Ē₁N nhỏ nhất trong các thời điểm dừng thỏa ràng buộc này [@moustakides1986, tr. 1379]; gọi infimum đó là n(γ).

Thủ tục CUSUM của Page [@page1954] dùng thống kê T_n = max(0, T_{n−1} + log[f₁(X_n)/f₀(X_n)]) và báo động lần đầu T_n vượt một ngưỡng [@lorden1971, eq. (2)–(3), tr. 1897–1898]; Moustakides viết thủ tục này ở dạng nhân, tương đương với dạng trên khi ngưỡng của dạng nhân lớn hơn 1 [@moustakides1986, eq. (4)–(5), tr. 1380].
Gia số của T_n là tỷ số log-likelihood (LLR) của một quan sát; ℓ_k ở mục 5.3 là một xấp xỉ của đại lượng này.
Lorden chứng minh n(γ) ~ log γ / I₁ khi γ → ∞, với I₁ = E₁ log[f₁(X)/f₀(X)] < ∞, và thủ tục Page đạt cận này một cách tiệm cận [@lorden1971, Theorem 3 và đoạn ngay trước, tr. 1901]; Moustakides chứng minh thủ tục Page tối ưu đúng theo cùng tiêu chí, không chỉ tiệm cận [@moustakides1986, Lemma 2–3 và Theorem 1, tr. 1381–1383].

Hai kết quả này cần ba điều kiện: các quan sát độc lập; f₀ và f₁ đã biết; và báo động giả được ràng buộc qua kỳ vọng của thời điểm dừng trên một dãy không giới hạn, không qua xác suất báo động trong một dãy hữu hạn [@lorden1971, tr. 1897; @moustakides1986, tr. 1379].
Bài toán của bài khác ở cả ba điểm: các step trong một run không độc lập (mục 5.3), mật độ của feature trước và sau τ chưa biết, và ràng buộc đặt trên xác suất có báo động trong một run S hữu hạn (mục 4.5).
Vì vậy bài không dựa vào các kết quả tối ưu trên và không khẳng định CUSUM tối ưu cho bài toán của bài; khoảng cách này được bàn ở mục 9.2.
Đóng góp của việc cộng dồn trên dữ liệu này được đo bằng biến thể A4, vốn bỏ cả phần cộng dồn lẫn phần chặn (mục 6.4, mục 7.2).
Khi mật độ không biết đầy đủ, score-based CUSUM thay LLR bằng hiệu Hyvärinen score, dùng được cho mật độ chưa chuẩn hóa nhưng vẫn cần mô hình của cả hai phân phối; cận ARL của nó giả định dữ liệu i.i.d. [@wu2023scusum, eq. (8), Theorem 3].
Neural CUSUM lấy gia số từ một bộ phân loại neural học online để phân biệt dữ liệu mới với dữ liệu tham chiếu trước thay đổi; theo tác giả, gia số này không gắn trực tiếp với LLR, phân tích ARL lý thuyết được để cho công việc sau, và ngưỡng được chọn bằng mô phỏng [@gong2024neuralcusum, tr. 3, 11, 15].
Bài ước LLR bằng một bộ phân loại học có giám sát trên nhãn step (mục 5.3) và đặt ngưỡng bằng split conformal, không qua cận ARL (mục 2.2).

## 2.2 Split conformal

Ý tưởng cơ bản của conformal prediction gắn với một tính chất của phân vị mẫu [@lei2018, §2].
Giả sử U_1, …, U_n, U_{n+1} exchangeable, tức phân phối đồng thời không đổi khi hoán vị các biến.
Với r = ⌈(n+1)(1−α)⌉ và U_(r) là giá trị nhỏ thứ r trong U_1, …, U_n, thì P(U_{n+1} ≤ U_(r)) ≥ 1 − α, trong đó U_(r) được thay bằng +∞ khi r > n [@lei2018, eq. (2)].
Lý do là hạng của U_{n+1} trong n + 1 giá trị phân phối đều trên {1, …, n + 1} [@lei2018, §2].
Split conformal áp dụng tính chất này cho điểm số: dữ liệu được chia thành một phần để fit mô hình và một phần hiệu chỉnh, điểm được tính trên phần hiệu chỉnh, và giá trị nhỏ thứ r làm ngưỡng [@angelopoulos2023, §1, Theorem 1].
Theo Lei et al., ý tưởng tương tự đã có trong tài liệu về dự đoán online dưới tên inductive conformal inference [@lei2018, §2.2; @papadopoulos2002; @vovk2005].

Đảm bảo là biên: xác suất lấy trên cả phép rút tập hiệu chỉnh lẫn điểm mới [@angelopoulos2023, eq. (1); @lei2018, Remark 3].
Coverage có điều kiện theo tập hiệu chỉnh, P(U_{n+1} ≤ U_(r) | U_1, …, U_n), là một biến ngẫu nhiên có phân phối Beta(n + 1 − l, l), với l = ⌊(n+1)α⌋ [@angelopoulos2023, §3.2]; tập hiệu chỉnh càng nhỏ thì biến này càng phân tán, điều được bàn cho các scaffold ít task ở mục 9.4.
Cận dưới 1 − α không cần thêm điều kiện; cận trên 1 − α + 1/(n+1) cần điểm có phân phối liên tục hoặc phá thế hòa ngẫu nhiên [@angelopoulos2023, eq. (1), chú thích 1; @lei2018, Remark 1].
Bài dùng phá thế hòa ngẫu nhiên (mục 5.4).

Cùng cơ chế dùng được cho phát hiện outlier: hiệu chỉnh trên dữ liệu sạch, báo outlier khi điểm của một quan sát mới vượt ngưỡng, và xác suất báo nhầm một quan sát sạch không vượt α [@angelopoulos2023, §4.4, eq. (14), Proposition 3].
Ở bài này, run S đóng vai dữ liệu sạch, điểm của một run là giá trị lớn nhất của thống kê trên cả run, và báo động trên một run S mới là báo động giả.
Hiệu chỉnh riêng trong từng nhóm cho đảm bảo trong từng nhóm [@angelopoulos2023, §4.1, Proposition 1]; ngưỡng theo scaffold ứng với cách làm này, với nhóm là scaffold.
Mọi đảm bảo trên giả định điểm mới cùng phân phối với tập hiệu chỉnh [@angelopoulos2023, §4.5]; khi chuyển scaffold, RQ3 so ngưỡng đặt từ scaffold nguồn với ngưỡng hiệu chỉnh lại trên run S của scaffold đích (mục 6.5).

Mục 5.4 áp dụng các kết quả này với mỗi task góp một run S vào tập hiệu chỉnh, nên đại lượng được đảm bảo là PFA theo trọng số task; PFA theo run chỉ được báo cáo (mục 4.3).
Đơn vị exchangeable là run, không phải step, nên đảm bảo không đòi hỏi các step trong một run độc lập.

Conformal cũng đã được dùng trực tiếp cho QCD: Volkhonskiy et al. đổi mỗi quan sát thành một p-value conformal, cộng dồn log của một betting function với cắt tại 0, C_n = max{0, C_{n−1} + log g_n(p_n)}, và báo động khi C_n vượt ngưỡng [@volkhonskiy2017, eq. (9), tr. 7].
Đảm bảo báo động giả của cách này chỉ đúng cho conformal martingale gốc và, theo tác giả, mất khi chuyển sang C_n [@volkhonskiy2017, tr. 4, 7]; ở bài này, conformal chỉ đặt ngưỡng cho giá trị lớn nhất của thống kê trên cả run, nên đảm bảo của mục 5.4 áp trực tiếp cho quy tắc báo động, đổi lại cần một tập hiệu chỉnh gồm các run S đã kết thúc.

## 2.3 CodeTraceBench và τ

CodeTraceBench là bộ trajectory của coding agent trên các benchmark họ SWE-bench [@jimenez2024swebench] và TerminalBench [@merrill2026terminalbench], do bài CodeTracer xây dựng [@li2026codetracer, tr. 2].
Các trajectory sinh từ 4 scaffold và 5 backbone; mỗi trajectory được chia thành các stage có thứ tự, và step được gán nhãn `incorrect` hoặc `unuseful` [@li2026codetracer, tr. 2, 6, 11].

Theo bài, người gán truy ngược từ test lỗi của run thất bại tới error-critical step, và đánh dấu step thừa hoặc thử-sai trong run thành công [@li2026codetracer, tr. 3, 14].
Step mơ hồ, như một patch đúng một phần, được mặc định gán `incorrect` [@li2026codetracer, tr. 14].
Hướng dẫn gán nhãn dùng từ "incorrect" nhưng không định nghĩa; định nghĩa chỉ có trong prompt của phương pháp CodeTracer: một hành động thay đổi trạng thái, sai so với bằng chứng có ở thời điểm đó [@li2026codetracer, tr. 17, 20].
Mọi nhãn do chính các tác giả gán; theo tác giả, 15% trajectory được gán đôi độc lập, với κ = 0,73 trên nhãn error-critical step [@li2026codetracer, tr. 3].
Card của bộ dữ liệu trên Hugging Face (mục 6.1) gọi nhãn là "human-verified step-level annotations", không nói nhãn do người gán từ đầu hay do người kiểm lại.

Bài lấy τ là step `incorrect` đầu tiên của run; đây là định nghĩa vận hành, không phải error-critical step (mục 4.2).
Nhãn có các giới hạn sau, bàn ở mục 9.2.
Tác giả CodeTracer nêu rằng các nhãn "incorrect", "unuseful" và "error critical" vẫn phụ thuộc cách hiểu của người gán, nhất là với trajectory dài [@li2026codetracer, tr. 11].
Hệ số κ nói trên đo trên nhãn error-critical step, không đo trên τ.
Số trajectory giữa bài CodeTracer và card lệch nhau, và 13/33 nhóm dòng manifest có cùng nội dung trajectory được gán τ hoặc quần thể khác nhau giữa các dòng (mục 6.1).
Bộ Traverse có nhãn lỗi đầu tiên do hai người gán độc lập, trên một tập trajectory lấy một phần từ CodeTracer [@rahman2026traverse, tr. 6–7] (mục 3.1); bài chưa đối chiếu τ với nhãn này.

Cả ba nền tảng đã xuất hiện trong giám sát agent (mục 3.2): CURA dùng CUSUM [@kumar2026cura, tr. 4], PrefixGuard v2 dùng split conformal trên giá trị lớn nhất của run thành công [@huang2026prefixguard, v2, tr. 18–19], và E-valuator ước tỷ số mật độ bằng bộ phân loại [@sadhuka2025evaluator, tr. 6].
