# Khung "Đọc bảng" của trang báo cáo dữ liệu

Mỗi mục `## khóa | tiêu đề` là một khung, `make_report.py` chèn vào sau bảng có cùng khóa: tên file trong `manuscript/tables/` (mục 4), `p5 Bảng N` theo `docs/2026-10-27-p5-results/bang.md` (mục 5), hoặc chỗ `<!--doc:khóa-->` trong template.
Câu chữ bám chương 07 của bản thảo và báo cáo P5 đã duyệt (#30); không thêm kết luận mới.
`make_report.py` kiểm rằng mọi số thập phân ở đây có mặt trong `manuscript/vi/`, `manuscript/tables/`, `docs/2026-10-27-p5-results/` hoặc data card TB2, và dừng nếu thiếu; phép kiểm không xét số có đúng hàng, cột hay ngữ cảnh không.

## tom-tat-4 | Tóm tắt bằng lời

- **Báo động giả.** Ở α = 0,1, phạm vi gộp, PFA theo trọng số task của M1 là 0,072 [0,055; 0,089] và PFA theo run là 0,089. Đảm bảo PFA đặt cho từng scaffold, nên số gộp chỉ để mô tả. Theo scaffold, xét mọi phương pháp ở hai mức α, không ô nào bị gắn cờ; 9/56 ô có ước lượng điểm lớn hơn α, trong đó một ô của M1 (Terminus2, α = 0,05).
- **Phát hiện.** Ở α = 0,1, M1 phát hiện 0,276 [0,238; 0,312] số run F⁺, tức khoảng 28 trên 100 run thất bại có τ có báo động đầu tiên ở τ hoặc sau τ. 0,658 số run F⁺ không có báo động nào.
- **So với baseline (RQ2).** Ở α = 0,1 (họ kiểm định chính), M1 phát hiện nhiều hơn B1, B2 và B3 với khác biệt có ý nghĩa. Dữ liệu không phân biệt được M1 với B0, baseline chỉ đếm step, và với B4 (p Holm = 0,08998 với cả hai). Ở α = 0,05, khác biệt với B4 có ý nghĩa (p Holm = 0,00210), với B0 thì không. B3 chạy thiếu một số kênh của cấu hình đầy đủ, còn B4 là bản cài lại (thẻ "Phương pháp").
- **Không đều giữa các nhóm.** Ở α = 0,1, chênh lệch gộp của M1 với B3 và với B0 đến chủ yếu từ một scaffold, mini-SWE-agent, nơi B3 phát hiện ít hơn cả B0; nguyên nhân chưa được tìm. Trên tập con `verified` và trên task SWE, M1 phát hiện ít hơn B0 và B3 (so ước lượng điểm).
- **Ablation (RQ1).** Bỏ riêng một kênh feature không làm tỷ lệ phát hiện thay đổi có ý nghĩa ở cả hai mức α; dữ liệu không xác định được đóng góp riêng của từng kênh.
- **Scaffold mới (RQ3).** Ở α = 0,1, ngưỡng đặt từ scaffold khác cho PFA vượt α ở hai trong bốn scaffold đích, ví dụ 0,319 khi Terminus2 là đích. Hiệu chỉnh lại ngưỡng trên run thành công của chính scaffold đó đưa PFA trung bình về 0,072–0,097; tỷ lệ phát hiện có thể giảm theo, ví dụ ở Terminus2 từ 0,401 xuống 0,203 với n = 20.
- **Báo động thường muộn.** Ở α = 0,1, trung vị độ trễ của M1 là 15 step sau τ, và chỉ 0,014 số run F⁺ được báo trong vòng 3 step sau τ.
- **Đảm bảo PFA chỉ theo scaffold.** Riêng task TB, ở α = 0,1, PFA theo trọng số task của M1 là 0,169.
- **Chưa tách được tín hiệu tại τ.** Phân tích khám phá của amendment 3, đăng ký sau khi mở tập test, không tách được thay đổi tại τ khỏi xu hướng của điểm trong run thất bại (X3: D = 0,075 [−0,064; 0,215]). Hiệu tỷ lệ phát hiện M1 − M1-out, bản train bằng nhãn kết cục run, là 0,013 [−0,008; 0,033] ở α = 0,1; hiệu này không quy riêng được cho nhãn τ, vì so sánh nghiêng về M1 theo cấu tạo (X5). Trên run F⁰, M1 báo động ở 0,210 số run, B0 ở 0,260.
- **Tốc độ.** Khi phát lại, M1 xử lý mỗi step với độ trễ tính toán p95 21,88 ms.

## bang-rq2 | Đọc Bảng 6

- **Bảng hỏi gì.** Với cùng mức báo động giả cho phép α, mỗi phương pháp bắt được bao nhiêu run thất bại.
- **Các cột.** Hai cột PFA đo trên run thành công (S); số nhỏ là ít báo động giả. Ba cột phát hiện, báo sớm, bỏ lỡ chia các run F⁺ thành ba phần, cộng lại bằng 1. Trung vị độ trễ là số step từ τ tới báo động, chỉ tính trên các run mà chính phương pháp đó phát hiện.
- **Đọc dòng M1 ở α = 0,1.** PFA theo trọng số task là 0,072. Trong các run F⁺, 0,276 được phát hiện, 0,066 bị báo trước τ và 0,658 không có báo động. Với run được phát hiện, báo động đến sau τ trung vị 15 step.
- **So các dòng.** Ở α = 0,1, PFA theo trọng số task của các phương pháp có ngưỡng nằm trong khoảng 0,072–0,091; PFA thực đạt khác nhau đôi chút, nên Bảng 10 so lại ở cùng mức PFA. Tỷ lệ phát hiện là: M1 0,276; M2 0,272; B0 0,245; B4 0,237; B3 0,227; B2 0,187; B1 0,112. Chênh lệch nào có ý nghĩa thì xem Bảng 7.
- **B0** chỉ đếm step nhưng phát hiện 0,245. Trung vị độ trễ của B0 là 29,5 step, nhưng tính trên tập run khác tập của M1, nên không so thẳng với 15 step của M1. Trên các run cả hai cùng phát hiện, trung vị hiệu độ trễ M1 − B0 là −7,900 [−12,100; −5,000] step, tức M1 báo động sớm hơn; số này chỉ mô tả (bản thảo mục 8.5).
- **B1′** là StuckDetector nguyên bản, không có ngưỡng hiệu chỉnh, nên gần như không báo động: PFA theo run 0,007, phát hiện 0,037.
- **α = 0,05** chặt hơn, nên mọi phương pháp có ngưỡng hiệu chỉnh phát hiện ít hơn; M1 còn 0,191. B1′ không đổi.

## bang-kiem-dinh | Đọc Bảng 7

- **Bảng hỏi gì.** Chênh lệch tỷ lệ phát hiện giữa M1 và từng phương pháp khác có lớn hơn mức có thể do ngẫu nhiên không.
- **Các cột.** Δ là tỷ lệ phát hiện của M1 trừ của phương pháp được so; Δ > 0 là M1 phát hiện nhiều hơn. [CI] là khoảng tin cậy 95% của Δ. p nhỏ nghĩa là nếu hai phương pháp thật ra như nhau thì hiếm khi thấy chênh lệch lớn cỡ này. p Holm là p đã hiệu chỉnh vì làm nhiều phép so cùng lúc; chỉ gọi là "khác biệt có ý nghĩa" khi p Holm < 0,05. Cột "Thống kê" là tổng chênh lệch theo task, không cần đọc.
- **Họ RQ2: M1 so với 5 baseline.** Ở α = 0,1 (họ chính), khác biệt có ý nghĩa với B1 (p Holm = 0,00005), B2 (0,00020) và B3 (0,00984). Với B0 và B4 thì không (p Holm = 0,08998 với cả hai). Ở α = 0,05 (họ phụ), khác biệt có ý nghĩa với B1, B2, B3 và B4, nhưng không với B0 (0,18996).
- **Họ RQ1: M1 so với các bản bỏ bớt một phần.** Ở α = 0,1, không phép so nào có ý nghĩa. Ở α = 0,05, chỉ A4, bản bỏ phần cộng dồn, có ý nghĩa (p Holm = 0,01128).
- **Lưu ý.** CI không chứa 0 chưa đủ để gọi là có ý nghĩa: B4 ở α = 0,1 có CI [0,001; 0,075] nhưng p Holm = 0,08998. "Không có ý nghĩa" không có nghĩa là hai phương pháp như nhau, chỉ là dữ liệu không phân biệt được.

## bang-rq1 | Đọc Bảng 8

- **Bảng hỏi gì.** Mỗi phần của M1 góp gì vào tỷ lệ phát hiện. Mỗi biến thể bỏ một phần: A1 bỏ kênh artifact code (nhóm A-edit và A-test), A2 bỏ kênh process, A3 bỏ kênh bám yêu cầu, A4 bỏ phần cộng dồn của CUSUM. Nếu bỏ một phần mà tỷ lệ phát hiện giảm rõ, phần đó có đóng góp.
- **G3** là ba scaffold đọc lại được nội dung code. A1 được so trên G3, vì ở mini-SWE-agent các feature cần nội dung code luôn trống (mục 2).
- **Ở α = 0,1,** tỷ lệ phát hiện ở phạm vi gộp là: M1 0,276; A1 0,277; A2 0,270; A3 0,270; A4 0,257. Các số gần nhau, và Bảng 7 cho thấy không chênh lệch nào có ý nghĩa.
- **Ở α = 0,05,** M1 phát hiện 0,191, A4 phát hiện 0,158; khác biệt có ý nghĩa (p Holm = 0,01128). A4 còn khác M1 ở phần chặn ±c ở hai trong năm outer fold (M1 chọn c = ∞ ở ba fold còn lại), và có PFA thực đạt thấp hơn, nên hiệu này không quy riêng được cho việc cộng dồn.
- **Đọc phát hiện cùng PFA.** Các biến thể có PFA thực đạt khác nhau. Ví dụ ở α = 0,05, PFA theo trọng số task là 0,030 với A4 và 0,035 với M1.
- **A1e, A1t, M1k** chỉ để mô tả, không kiểm định. M1k thêm số thứ tự step k làm feature. Tỷ lệ phát hiện của M1k cao hơn M1 ở cả bốn ô, ví dụ 0,329 so với 0,276 ở α = 0,1, phạm vi gộp.

## bang-rq3 | Đọc Bảng 9

- **Bảng hỏi gì.** Khi đưa M1 sang một scaffold chưa có trong dữ liệu train, ngưỡng có còn giữ PFA quanh α không.
- **Cách (a):** ngưỡng đặt trên run thành công của 3 scaffold còn lại, như khi chưa có dữ liệu nào của scaffold mới. Cách này không có đảm bảo PFA.
- **Cách (b):** ngưỡng đặt trên n task thành công của chính scaffold mới, như khi đã chạy thử một ít. n là số task dùng để đặt ngưỡng.
- **Cách (a), α = 0,1.** Khi Terminus2 là đích, PFA theo trọng số task là 0,319, hơn ba lần α. Với mini-SWE-agent, PFA là 0,146. Với OpenHands thì ngược lại: PFA chỉ 0,012, nhưng tỷ lệ phát hiện cũng chỉ 0,088. Với SWE-agent, PFA là 0,089, và CI chứa α.
- **Cách (b).** PFA nằm trong khoảng 0,072–0,097 ở α = 0,1 và 0,031–0,051 ở α = 0,05, quanh α như đảm bảo theo cấu trúc. Độ lệch chuẩn, ví dụ ± 0,033 với OpenHands ở n = 20, cho biết các lần hiệu chỉnh khác nhau cho PFA trung bình lệch nhau bao nhiêu; một lần hiệu chỉnh đơn lẻ còn phân tán hơn. Tỷ lệ phát hiện cũng đổi theo ngưỡng: ở Terminus2, α = 0,1, là 0,401 với cách (a) và 0,203 với cách (b), n = 20.
- **Lưu ý.** SWE-agent chỉ có 15 run F⁺, nên tỷ lệ phát hiện nhảy theo bậc 0,067, tức một run. Cách (b) chỉ có các n mà cả 5 fold đều đủ task. Model của RQ3 train trên ít dữ liệu hơn M1 chính, nên chỉ so cách (a) với cách (b) trên cùng scaffold đích, không so với Bảng 6.

## bang-pfa-khop-nhau | Đọc Bảng 10

- **Vì sao có bảng này.** Phương pháp báo động nhiều hơn thường phát hiện nhiều hơn, nhưng cũng báo động giả nhiều hơn. Ở Bảng 6, PFA thực đạt khác nhau đôi chút giữa các phương pháp. Bảng này đặt mọi phương pháp về cùng mức PFA β, rồi so tỷ lệ phát hiện.
- **Ngưỡng oracle** được chọn trên run thành công của chính tập test, tức dùng thông tin không có khi triển khai thật. Vì vậy bảng chỉ để mô tả, không có CI và không có kiểm định.
- **Ở β = 0,1, phạm vi gộp,** PFA đạt được nằm trong khoảng 0,074–0,088. Tỷ lệ phát hiện là 0,323 với M1 và 0,275 với B0. Ở β = 0,05, tỷ lệ phát hiện là 0,212 với M1, 0,202 với B0 và 0,214 với M2.
- **Theo scaffold, thứ tự có thể khác.** Ở SWE-agent, β = 0,1, M1 phát hiện 0,080, thấp hơn B0 (0,200), B1 (0,280) và B3 (0,307). Ở OpenHands, B3 phát hiện 0,373, so với 0,341 của M1.
- **PFA vẫn không bằng nhau hẳn,** vì ngưỡng oracle là ngưỡng nhỏ nhất có PFA ≤ β, mà PFA chỉ nhận giá trị rời rạc. Ở SWE-agent, PFA đi theo bậc khoảng 0,05, vì mỗi fold test chỉ có khoảng 15–23 task có run S.

## bang-do-tre | Đọc Bảng 11

- **Bảng hỏi gì.** M1 cần bao lâu để xử lý một step, đo khi phát lại các run đã ghi.
- **p50, p95, p99** là các mốc mà 50%, 95% và 99% số step xử lý xong. Ở phạm vi gộp, một nửa số step xong dưới 1,06 ms, 95% dưới 21,88 ms và 99% dưới 40,95 ms.
- **Ở đuôi phân bố, phần lớn thời gian là tính feature** (p95 20,90 ms), trong đó có chạy ruff trên code agent vừa ghi; phần chấm điểm có p99 chỉ 2,48 ms. Ở p50 thì ngược lại: tính feature mất 0,26 ms, chấm điểm 0,59 ms.
- **Theo scaffold,** p95 của tổng đi từ 3,17 ms (Terminus2) tới 39,58 ms (SWE-agent).
- **Chưa gồm** khởi động tiến trình, nạp model, lưu và khôi phục trạng thái. Plugin ở mục 5 phải làm các việc này ở mỗi lần gọi hook, nên số ở mục 5 lớn hơn nhiều.

## bang-thuan-chieu | Đọc danh sách này

- **Danh sách để làm gì.** Để không chỉ nêu các so sánh có lợi cho M1, trang liệt kê các ô mà một phương pháp khác có số "thuận chiều" hơn M1: tỷ lệ phát hiện, phát hiện-trong-d hay định vị cao hơn; PFA, báo sớm, bỏ lỡ hay độ trễ thấp hơn; hoặc EDD ghép cặp M1 − baseline lớn hơn 0.
- **Phạm vi của danh sách.** Danh sách xét phạm vi gộp, theo scaffold, các biến thể RQ1 và PFA khớp nhau. Nó không xét các phạm vi SWE, TB, `verified` và các phân tích độ nhạy, dù ở đó M1 cũng có ô thấp hơn baseline (bản thảo mục 7.1, 7.7).
- **Đọc một dòng.** "α = 0,1, gộp, trung vị độ trễ: M1 15,0; B1 13,9; B2 13,1" nghĩa là trung vị độ trễ của B1 và B2 thấp hơn của M1. Mỗi trung vị tính trên các run mà chính phương pháp đó phát hiện, và B1 chỉ phát hiện 0,112 số run F⁺, nên đây không phải so trên cùng run. Trên các run cả hai cùng phát hiện, EDD ghép cặp M1 − B1 là −0,300 [−6,000; 4,900] và M1 − B2 là 0,900 [−1,400; 2,500].
- **Phát hiện-trong-d** là tỷ lệ run F⁺ có báo động trong vòng d step sau τ. Số này rất thấp ở mọi phương pháp. Ở α = 0,1, phát hiện-trong-3 của M1 là 0,014, so với 0,015–0,020 ở các phương pháp khác trong cùng dòng.
- **Các dòng có τ̂.** τ̂ là step mà phương pháp ước lượng là nơi bắt đầu sai, tính trên các run mà phương pháp đó phát hiện. "τ̂ ∈ G" là tỷ lệ τ̂ rơi vào một step bị gán `incorrect`; "|τ̂ − τ| ≤ 1" là tỷ lệ τ̂ lệch τ không quá 1 step. "PFA trên S0" là PFA trên các run S không có step `incorrect` nào.
- **Theo scaffold,** ví dụ ở SWE-agent, α = 0,1, B3 phát hiện 0,267, so với 0,067 của M1.
- **Chưa qua kiểm định,** trừ các so sánh ở Bảng 7. Tiêu chí chọn ô được đặt sau khi đã thấy kết quả, chỉ để trình bày.

## bang-x | Đọc Bảng 12

- **Vì sao có bảng này.** Độ dài run có thể giúp phân biệt run thất bại, và B0 chỉ dùng độ dài. X1 và X2 xét xem M1 có tách được run F⁺ khỏi run S khi độ dài không giúp được không. Đây là phân tích khám phá, đăng ký sau khi đã mở tập test, không kiểm định.
- **X1** chia run thành ba tầng độ dài, với hai mốc 24 và 49 step. Trong mỗi tầng, Δ_tầng là tỷ lệ báo động trên run F⁺ trừ PFA trên run S. Δ lớn nghĩa là trong cùng mức độ dài, phương pháp vẫn báo động trên run F⁺ nhiều hơn trên run S.
- **Kết quả X1, α = 0,1.** Δ_tầng của M1 là 0,062 ở tầng thấp và 0,267 ở tầng giữa, so với 0,000 và 0,121 của B0. Theo cách đọc khai báo trước, B0 là mức nền, và Δ_tầng của M1 cao hơn mức này. Phép so chỉ dùng điểm ước lượng gộp; theo scaffold, ở α = 0,1, 3 trong 8 ô có Δ_tầng của M1 không lớn hơn của B0. Ở tầng cao, run F⁺ vẫn dài hơn run S, nên vẫn lẫn độ dài.
- **X2** dùng AUROC: lấy một run F⁺ và một run S, AUROC là xác suất phương pháp cho run F⁺ điểm cao hơn. 0,5 là ngang đoán ngẫu nhiên, 1 là luôn đúng. A_trong xét các cặp cùng scaffold và cùng task. A_ngắn chỉ xét các cặp cùng nhóm mà run F⁺ ngắn hơn run S, tức độ dài không giúp được.
- **Kết quả X2.** M1 có A_trong 0,630 và A_ngắn 0,330. B0 có A_ngắn 0,000, vì điểm của B0 chính là độ dài. Ở phạm vi gộp, không phương pháp nào có A_ngắn lớn hơn 0,5. Theo cách đọc của amendment 4 (đăng ký sau khi đã thấy số), trên tập cặp này số liệu không cho thấy tín hiệu ngoài độ dài theo nghĩa của amendment 3; cách đọc này không nói về báo động online theo ngưỡng, phần đó thuộc X1. Điểm của một run là giá trị lớn nhất qua các step, thuận lợi cho run dài, nên A_ngắn không tách được phần do cách tính điểm khỏi phần do tín hiệu.
- **M1-out,** bản train bằng nhãn kết cục run thay vì τ, có A_trong 0,650 và A_ngắn 0,374. Điểm ước lượng của M1 không cao hơn của M1-out; E3 không có CI cho hiệu này.
- **X3 và X5** không có bảng ở trang này; kết quả nằm ở khung "Tóm tắt bằng lời" đầu mục 4 và bản thảo mục 7.8.

## tom-tat-5 | Tóm tắt bằng lời

- **Hook chạy được khi phát lại transcript.** Phép phát lại 436 trial TB2 gọi hook 20.421 lần ở mỗi chế độ, không lần nào lỗi. Ở chế độ observe, chuỗi W mà hook ghi khớp chuỗi tính offline. Đây là phát lại bằng script, chưa phải phiên dùng thật.
- **Báo động giả.** Ở α = 0,1, PFA theo trọng số task của M1-6 là 0,094 [0,033; 0,167], trung bình 5 seed; không ô nào bị gắn cờ, nhưng CI rộng. Seed 0, model đóng gói vào plugin, có 0,120 khi dùng ngưỡng theo lượt. PFA của đúng ngưỡng mà plugin dùng thì không ước lượng được.
- **So với B0.** Ở α = 0,1, tỷ lệ báo động trên trial thất bại là 0,273 với M1-6 và 0,269 với B0, ở PFA theo trọng số task 0,094 và 0,123. Phép kiểm định cho p = 0,90238: dữ liệu không phân biệt được hai phương pháp. TB2 không có τ, nên đây không phải tỷ lệ phát hiện như ở mục 4. Số này đọc kèm Bảng 5 và Bảng 7.
- **Tốc độ.** Độ trễ tính toán p95 mỗi tool call là 176,3 ms, dưới ngân sách 200 ms đặt trước. B0 có 137,9 ms.
- **Lý do đóng gói.** Việc đóng gói M1 thay vì B0 dựa trên lý do của đề tài (#0), không dựa trên số RQ4.
- **Phạm vi.** Các số này chỉ đúng cho Claude Code + GLM-4.7 + task TB2, trên một máy Windows. Chưa có số của phiên dùng thật.

## p5 Bảng 1 | Đọc Bảng 1 (P5)

- **Bảng đầu** là quần thể đánh giá: 147 trial thành công (S) thuộc 45 task, và 286 trial thất bại (F) thuộc 69 task.
- **Bảng giữa** theo lượt. Cột thứ hai là số task dùng để đặt ngưỡng ở lượt đó, từ 32 tới 39. Ba cột sau là phần test. Ví dụ lượt 0: ngưỡng đặt trên 36 task; test trên 19 trial S thuộc 9 task và 61 trial F.
- **Vì sao cần đếm.** Ngưỡng chỉ hữu hạn khi tập hiệu chỉnh có ít nhất 9 task ở α = 0,1 và 19 task ở α = 0,05. Mọi lượt đều đủ.
- **Bảng cuối** đếm trial lỗi khi tính thống kê: 0 ở mọi ô.

## p5 Bảng 3 | Đọc Bảng 3 (P5)

- **Bảng chính của RQ4.** Mỗi dòng là một phương pháp, một mức α và một metric. Hai metric PFA đo trên 147 trial S; tỷ lệ báo động trên F đo trên 286 trial F.
- **Các cột.** "Trung bình ± sd [CI]" đọc như ở mục 4. Cột s0–s4 là giá trị của từng seed; s0 là model đóng gói vào plugin. Cột "Cờ" ghi "có" khi cận dưới CI của PFA theo trọng số task lớn hơn α.
- **Đọc dòng M1-6, α = 0,1, PFA theo trọng số task:** 0,094 [0,033; 0,167]. Khoảng tin cậy rộng vì chỉ có 45 task có trial S. PFA theo run của M1-6 ở cùng α là 0,061. Riêng seed 0, model trong plugin, có 0,120, lớn hơn α; số này dùng ngưỡng theo lượt, không phải ngưỡng đóng gói.
- **Hai ô có ước lượng điểm lớn hơn α:** B0 ở α = 0,1 (0,123) và M1-6 ở α = 0,05 (0,055). Không ô nào bị gắn cờ, vì cận dưới CI của cả hai ô đều không lớn hơn α. Báo cáo không đọc "PFA ≤ α" từ ước lượng điểm.
- **Tỷ lệ báo động trên F** ở α = 0,1 là 0,273 với M1-6, 0,269 với B0 và 0,211 với M1-DS. TB2 không có τ, nên không biết báo động đến đúng lúc hay không; số này chỉ cho biết bao nhiêu trial thất bại có báo động. Theo G5.7, số này đọc kèm PFA thực đạt và Bảng 5, 7.
- **M1-DS** có PFA theo trọng số task 0,073 và tỷ lệ báo động trên F 0,211 ở α = 0,1, đều thấp hơn M1-6. Chỉ mô tả, không kiểm định.

## p5 Bảng 5 | Đọc Bảng 5 (P5)

- **Vì sao có bảng này.** Như Bảng 10 của mục 4: đặt ba phương pháp về cùng mức PFA β bằng ngưỡng oracle, rồi so tỷ lệ báo động trên F. Ngưỡng oracle đặt trên trial S của chính fold test, nên không triển khai được; bảng chỉ mô tả, không có CI.
- **Đọc ô.** Mỗi ô là tỷ lệ báo động trên F, trong ngoặc là PFA thực đạt gộp theo task. Trung bình 5 seed ở β = 0,1: M1-6 0,358 (0,059), M1-DS 0,265 (0,036), B0 0,348 (0,070). Ở β = 0,05: M1-6 0,312 (0,007), M1-DS 0,236 (0,016), B0 0,269 (0,004).
- **PFA thực đạt vẫn khác nhau,** vì ngưỡng oracle là ngưỡng nhỏ nhất có PFA ≤ β, mà PFA trên vài task chỉ nhận giá trị rời rạc. Bảng thứ hai cho PFA oracle theo từng lượt và từng seed.
- **Cột trung bình 5 seed** được tính khi dựng bảng của báo cáo, từ 5 giá trị từng seed mà run ghi ra (#30).

## p5 Bảng 6 | Đọc Bảng 6 (P5)

- **Bảng hỏi gì.** Trên các trial F có báo động, báo động đầu tiên nằm ở đâu trong trial. a/T là vị trí báo động chia cho độ dài trial: gần 0 là đầu trial, 1 là step cuối. Mỗi ô là trung vị gộp 5 seed; n là số cặp (trial F, seed) có báo động.
- **Ở α = 0,1,** trung vị a/T là 0,496 với M1-6, 0,412 với M1-DS và 0,606 với B0.
- **Lưu ý.** TB2 không có τ, nên không biết báo động đến sớm hay muộn so với lúc agent bắt đầu sai. a/T không có chiều "tốt hơn" rõ ràng; bảng chỉ mô tả.

## p5 Bảng 7 | Đọc Bảng 7 (P5)

- **Bảng hỏi gì.** Tỷ lệ báo động trên F đổi theo độ dài trial thế nào. Trial F chia thành ba nhóm theo độ dài T, với hai mốc 25 và 57 step. Mỗi ô là trung bình 5 seed.
- **Ở α = 0,1,** với trial ngắn (T ≤ 25), cả ba phương pháp gần như không báo động. Ở nhóm giữa, M1-6 báo động 0,179, M1-DS 0,134, B0 0,015. Ở nhóm dài (T > 57), B0 báo động 0,804, M1-6 0,649, M1-DS 0,498.
- **Đọc cùng Bảng 3.** Tỷ lệ gộp của M1-6 và B0 gần nhau (0,273 và 0,269), nhưng phân bố theo độ dài khác nhau. B0 chỉ đếm step nên chỉ báo động khi trial đủ dài.
- **Lưu ý.** 44 trial F kết thúc vì agent hết giờ, nên T của chúng bị cắt theo thời gian; bảng không tách nhóm này.

## p5 Bảng 8 | Đọc Bảng 8 (P5)

- **Phép kiểm định duy nhất đã đăng ký trước cho RQ4:** tỷ lệ báo động trên F của M1-6 có khác B0 không, ở α = 0,1, trên 69 task có trial F.
- **Kết quả.** Δ = 0,004 [−0,053; 0,056] và p = 0,90238. Khoảng tin cậy chứa 0 và trải về cả hai phía. Vì p ≥ 0,05, báo cáo dùng câu đọc đã ghi sẵn: dữ liệu không phân biệt được hai phương pháp.
- **Phép thử hỏi gì.** Phép thử chỉ hỏi tỷ lệ báo động trên F của hai phương pháp có khác nhau không. Theo báo cáo P5, số này tương đương tỷ lệ báo động trên F⁰ của Phần B, không phải tỷ lệ phát hiện; vì vậy dù p nhỏ, báo cáo cũng không được viết "M1 phát hiện tốt hơn" (G5.7).
- **MDE = 0,078** là độ nhạy của phép thử: với cỡ mẫu này, phép thử có khoảng 80% khả năng phát hiện một chênh lệch cỡ 0,078 trở lên. "Không phân biệt được" vì vậy không có nghĩa là hai phương pháp như nhau.
- **Đã dự kiến trước.** Trước khi chạy, amendment 5 ước tính MDE khoảng 0,09 và ghi rằng kết quả không có ý nghĩa là kết cục dễ xảy ra nhất.

## p5 Bảng 10 | Đọc Bảng 10 (P5)

- **Bảng hỏi gì.** Mỗi lần Claude Code gọi hook, plugin chạy mất bao lâu. Thời gian đo từ lúc khởi động tiến trình Python tới lúc thoát, gồm đọc state, chạy ruff, tính feature và chấm điểm. Vì vậy số ở đây lớn hơn nhiều so với Bảng 11 của mục 4, vốn chỉ đo phần tính mỗi step.
- **Hai đơn vị.** "invocation" là một lần gọi hook, gồm cả 436 lần gọi `UserPromptSubmit`. "tool_call" gán cho mỗi tool call thời gian của lô chứa nó, nên lô có nhiều tool call được đếm nhiều lần.
- **Đọc dòng observe, tool_call:** p50 137,3 ms, p95 176,3 ms, p99 201,0 ms. Một nửa số tool call có hook chạy dưới 137,3 ms; 95% dưới 176,3 ms.
- **B0** cũng khởi động Python và đọc state ở mỗi lần gọi, nhưng không chạy ruff, không nạp model, không tính feature; p95 của B0 là 137,9 ms. B0 được đo sau cùng, nên chênh lệch với M1-6 lẫn với thứ tự đo.
- **Ba chế độ** làm cùng việc, trừ phần xuất khi báo động. observe được đo đầu tiên và có p95 cao nhất.

## p5 Bảng 11 | Đọc Bảng 11 (P5)

- **Ngân sách đặt trước** là p95 mỗi tool call ≤ 200 ms. Cả ba chế độ đều dưới mức này; số lớn nhất là 176,3 ms (observe), nên theo tiêu chí đã đăng ký, kết luận là đạt.
- **Lưu ý.** Kết luận phụ thuộc tỷ lệ loại tool của TB2, nơi Bash chiếm 12.972/22.096 tool call. Riêng Write có p95 188,4–192,4 ms, sát ngân sách; nhóm `Bash;Glob` ở chế độ strict có p95 203,8 ms (52 tool call). Phiên có nhiều thao tác sửa file hơn sẽ có p95 gộp gần các số này hơn.

## p5 Bảng 14 | Đọc Bảng 14 (P5)

- **Danh sách để làm gì.** Như danh sách ở mục 4: nêu các ô mà B0 hoặc M1-DS có số thuận chiều hơn M1-6. Chỉ xét PFA theo trọng số task và PFA theo run, thấp hơn là thuận chiều. Tỷ lệ báo động trên F và a/T không được xét, vì không có chiều thuận rõ ràng khi không có τ.
- **Kết quả.** M1-DS có PFA thấp hơn M1-6 ở cả hai mức α; B0 thấp hơn M1-6 ở α = 0,05. Quy ước chọn ô đặt sau khi thấy kết quả, chỉ để trình bày, không kiểm định.
