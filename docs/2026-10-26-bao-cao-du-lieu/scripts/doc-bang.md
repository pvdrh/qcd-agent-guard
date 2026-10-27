# Khung "Đọc bảng" của trang báo cáo dữ liệu

Mỗi mục `## khóa | tiêu đề` là một khung, `make_report.py` chèn vào sau bảng có cùng khóa: tên file trong `manuscript/tables/` (mục 4), `p5 Bảng N` theo `docs/2026-10-27-p5-results/bang.md` (mục 5), hoặc chỗ `<!--doc:khóa-->` trong template.
Câu chữ bám chương 07 của bản thảo và báo cáo P5 đã duyệt (#30); không thêm kết luận mới.
Mọi số thập phân phải có trong các nguồn đó; `make_report.py` kiểm và dừng nếu thiếu.

## tom-tat-4 | Tóm tắt bằng lời

- **Báo nhầm.** Ở α = 0,1, PFA theo trọng số task của M1 là 0,072 [0,055; 0,089]. Tính trung bình theo task, khoảng 7 trên 100 run thành công bị báo động nhầm; cả khoảng tin cậy nằm dưới α.
- **Phát hiện.** M1 phát hiện 0,276 [0,238; 0,312] số run F⁺, tức khoảng 28 trên 100 run thất bại có τ có báo động ở τ hoặc sau τ. 0,658 số run F⁺ không có báo động nào.
- **So với baseline (RQ2).** M1 phát hiện nhiều hơn B1, B2 và B3 với khác biệt có ý nghĩa. Dữ liệu không phân biệt được M1 với B0, baseline chỉ đếm step, và với B4 (p Holm = 0,08998 với cả hai).
- **Không đều giữa các nhóm.** Chênh lệch gộp với B3 đến chủ yếu từ một scaffold, mini-SWE-agent. Trên tập con `verified` và trên task SWE, M1 phát hiện ít hơn B0 và B3.
- **Ablation (RQ1).** Bỏ riêng từng kênh feature không làm tỷ lệ phát hiện thay đổi có ý nghĩa.
- **Scaffold mới (RQ3).** Ngưỡng đặt từ scaffold khác có thể cho PFA vượt xa α, ví dụ 0,319 khi Terminus2 là đích. Hiệu chỉnh lại ngưỡng trên run thành công của chính scaffold đó đưa PFA trung bình về 0,072–0,097.
- **Báo động thường muộn.** Trung vị độ trễ của M1 là 15 step sau τ, và chỉ 0,014 số run F⁺ được báo trong vòng 3 step sau τ.
- **Đảm bảo PFA chỉ theo scaffold.** Riêng task TB, PFA theo trọng số task của M1 là 0,169.
- **Tốc độ.** Khi phát lại, M1 xử lý mỗi step với p95 21,88 ms.

## bang-rq2 | Đọc Bảng 6

- **Bảng hỏi gì.** Với cùng mức báo nhầm cho phép α, mỗi phương pháp bắt được bao nhiêu run thất bại.
- **Các cột.** Hai cột PFA đo trên run thành công (S); số nhỏ là ít báo nhầm. Ba cột phát hiện, báo sớm, bỏ lỡ chia các run F⁺ thành ba phần, cộng lại bằng 1. Trung vị độ trễ là số step từ τ tới báo động, chỉ tính trên run được phát hiện.
- **Đọc dòng M1 ở α = 0,1.** PFA theo trọng số task là 0,072. Trong các run F⁺, 0,276 được phát hiện, 0,066 bị báo trước τ và 0,658 không có báo động. Với run được phát hiện, báo động đến sau τ trung vị 15 step.
- **So các dòng.** Ở α = 0,1, PFA theo trọng số task của các phương pháp có ngưỡng nằm trong khoảng 0,072–0,091, nên đặt cạnh nhau được. Tỷ lệ phát hiện là: M1 0,276; M2 0,272; B0 0,245; B4 0,237; B3 0,227; B2 0,187; B1 0,112. Chênh lệch nào có ý nghĩa thì xem Bảng 7.
- **B0** chỉ đếm step nhưng phát hiện 0,245. Trung vị độ trễ của B0 là 29,5 step, gần gấp đôi M1.
- **B1′** là StuckDetector nguyên bản, không có ngưỡng hiệu chỉnh, nên gần như không báo động: PFA theo run 0,007, phát hiện 0,037.
- **α = 0,05** chặt hơn, nên mọi phương pháp phát hiện ít hơn; M1 còn 0,191.

## bang-kiem-dinh | Đọc Bảng 7

- **Bảng hỏi gì.** Chênh lệch tỷ lệ phát hiện giữa M1 và từng phương pháp khác có lớn hơn mức có thể do ngẫu nhiên không.
- **Các cột.** Δ là tỷ lệ phát hiện của M1 trừ của phương pháp được so; Δ > 0 là M1 phát hiện nhiều hơn. [CI] là khoảng tin cậy 95% của Δ. p nhỏ nghĩa là nếu hai phương pháp thật ra như nhau thì hiếm khi thấy chênh lệch lớn cỡ này. p Holm là p đã hiệu chỉnh vì làm nhiều phép so cùng lúc; chỉ gọi là "khác biệt có ý nghĩa" khi p Holm < 0,05. Cột "Thống kê" là tổng chênh lệch theo task, không cần đọc.
- **Họ RQ2: M1 so với 5 baseline.** Ở α = 0,1, khác biệt có ý nghĩa với B1 (p Holm = 0,00005), B2 (0,00020) và B3 (0,00984). Với B0 và B4 thì không (p Holm = 0,08998 với cả hai). Ở α = 0,05, khác biệt có ý nghĩa với B1, B2, B3 và B4, nhưng không với B0 (0,18996).
- **Họ RQ1: M1 so với các bản bỏ bớt một phần.** Ở α = 0,1, không phép so nào có ý nghĩa. Ở α = 0,05, chỉ A4, bản bỏ phần cộng dồn, có ý nghĩa (p Holm = 0,01128).
- **Lưu ý.** CI không chứa 0 chưa đủ để gọi là có ý nghĩa: B4 ở α = 0,1 có CI [0,001; 0,075] nhưng p Holm = 0,08998. "Không có ý nghĩa" không có nghĩa là hai phương pháp như nhau, chỉ là dữ liệu không phân biệt được.

## bang-rq1 | Đọc Bảng 8

- **Bảng hỏi gì.** Mỗi phần của M1 góp gì vào tỷ lệ phát hiện. Mỗi biến thể bỏ một phần: A1 bỏ hai kênh code (A-edit, A-test), A2 bỏ kênh process, A3 bỏ kênh bám yêu cầu, A4 bỏ phần cộng dồn của CUSUM. Nếu bỏ một phần mà tỷ lệ phát hiện giảm rõ, phần đó có đóng góp.
- **G3** là ba scaffold đọc lại được nội dung code. A1 được so trên G3, vì ở mini-SWE-agent các feature cần nội dung code luôn trống (mục 2).
- **Ở α = 0,1,** tỷ lệ phát hiện ở phạm vi gộp là: M1 0,276; A1 0,277; A2 0,270; A3 0,270; A4 0,257. Các số gần nhau, và Bảng 7 cho thấy không chênh lệch nào có ý nghĩa.
- **Ở α = 0,05,** M1 phát hiện 0,191, A4 phát hiện 0,158; khác biệt có ý nghĩa (p Holm = 0,01128). A4 còn khác M1 ở phần chặn ±c, nên hiệu này không quy riêng được cho việc cộng dồn.
- **Đọc phát hiện cùng PFA.** Các biến thể có PFA thực đạt khác nhau. Ví dụ ở α = 0,05, PFA theo trọng số task là 0,030 với A4 và 0,035 với M1.
- **A1e, A1t, M1k** chỉ để mô tả, không kiểm định. M1k thêm số thứ tự step k làm feature. Tỷ lệ phát hiện của M1k cao hơn M1 ở cả bốn ô, ví dụ 0,329 so với 0,276 ở α = 0,1, phạm vi gộp.

## bang-rq3 | Đọc Bảng 9

- **Bảng hỏi gì.** Khi đưa M1 sang một scaffold chưa có trong dữ liệu train, ngưỡng có còn giữ báo nhầm quanh α không.
- **Cách (a):** ngưỡng đặt trên run thành công của 3 scaffold còn lại, như khi chưa có dữ liệu nào của scaffold mới. Cách này không có đảm bảo PFA.
- **Cách (b):** ngưỡng đặt trên n task thành công của chính scaffold mới, như khi đã chạy thử một ít. n là số task dùng để đặt ngưỡng.
- **Cách (a), α = 0,1.** Khi Terminus2 là đích, PFA là 0,319: khoảng 32 trên 100 run thành công bị báo nhầm, hơn ba lần α. Với mini-SWE-agent, PFA là 0,146. Với OpenHands thì ngược lại: PFA chỉ 0,012, nhưng tỷ lệ phát hiện cũng chỉ 0,088. Với SWE-agent, PFA là 0,089, và CI chứa α.
- **Cách (b).** PFA nằm trong khoảng 0,072–0,097 ở α = 0,1 và 0,031–0,051 ở α = 0,05, quanh α như đảm bảo theo cấu trúc. Độ lệch chuẩn, ví dụ ± 0,033 với OpenHands ở n = 20, cho biết các lần hiệu chỉnh khác nhau cho PFA trung bình lệch nhau bao nhiêu; một lần hiệu chỉnh đơn lẻ còn phân tán hơn.
- **Lưu ý.** SWE-agent chỉ có 15 run F⁺, nên tỷ lệ phát hiện nhảy theo bậc 0,067, tức một run. Cách (b) chỉ có các n mà cả 5 fold đều đủ task. Model của RQ3 train trên ít dữ liệu hơn M1 chính, nên chỉ so cách (a) với cách (b) trên cùng scaffold đích, không so với Bảng 6.

## bang-pfa-khop-nhau | Đọc Bảng 10

- **Vì sao có bảng này.** Phương pháp báo động nhiều hơn thường phát hiện nhiều hơn, nhưng cũng báo nhầm nhiều hơn. Ở Bảng 6, PFA thực đạt khác nhau đôi chút giữa các phương pháp. Bảng này đặt mọi phương pháp về cùng mức PFA β, rồi so tỷ lệ phát hiện.
- **Ngưỡng oracle** được chọn trên run thành công của chính tập test, tức dùng thông tin không có khi triển khai thật. Vì vậy bảng chỉ để mô tả, không có CI và không có kiểm định.
- **Ở β = 0,1, phạm vi gộp,** PFA đạt được nằm trong khoảng 0,074–0,088. Tỷ lệ phát hiện là 0,323 với M1 và 0,275 với B0. Ở β = 0,05, tỷ lệ phát hiện là 0,212 với M1, 0,202 với B0 và 0,214 với M2.
- **Theo scaffold, thứ tự có thể khác.** Ở SWE-agent, β = 0,1, M1 phát hiện 0,080, thấp hơn B0 (0,200), B1 (0,280) và B3 (0,307). Ở OpenHands, B3 phát hiện 0,373, so với 0,341 của M1.
- **PFA vẫn không bằng nhau hẳn,** vì ngưỡng oracle là ngưỡng nhỏ nhất có PFA ≤ β, mà PFA chỉ nhận giá trị rời rạc. Ở SWE-agent, PFA đi theo bậc khoảng 0,05, vì mỗi fold test chỉ có khoảng 15–23 task có run S.

## bang-do-tre | Đọc Bảng 11

- **Bảng hỏi gì.** M1 cần bao lâu để xử lý một step, đo khi phát lại các run đã ghi.
- **p50, p95, p99** là các mốc mà 50%, 95% và 99% số step xử lý xong. Ở phạm vi gộp, một nửa số step xong dưới 1,06 ms, 95% dưới 21,88 ms và 99% dưới 40,95 ms.
- **Phần lớn thời gian là tính feature** (p95 20,90 ms), trong đó có chạy ruff trên code agent vừa ghi. Phần chấm điểm có p99 chỉ 2,48 ms.
- **Theo scaffold,** p95 của tổng đi từ 3,17 ms (Terminus2) tới 39,58 ms (SWE-agent).
- **Chưa gồm** khởi động tiến trình, nạp model, lưu và khôi phục trạng thái. Plugin ở mục 5 phải làm các việc này ở mỗi lần gọi hook, nên số ở mục 5 lớn hơn nhiều.

## bang-thuan-chieu | Đọc danh sách này

- **Danh sách để làm gì.** Để không chỉ nêu các so sánh có lợi cho M1, trang liệt kê mọi ô mà một phương pháp khác có số "thuận chiều" hơn M1: tỷ lệ phát hiện cao hơn, hoặc PFA, báo sớm, độ trễ thấp hơn.
- **Đọc một dòng.** "α = 0,1, gộp, trung vị độ trễ: M1 15,0; B1 13,9; B2 13,1" nghĩa là trên các run được phát hiện, B1 và B2 báo động sớm hơn M1 theo trung vị.
- **Phát hiện-trong-d** là tỷ lệ run F⁺ có báo động trong vòng d step sau τ. Số này rất thấp ở mọi phương pháp. Ở α = 0,1, phát hiện-trong-3 của M1 là 0,014, so với 0,015–0,020 ở các phương pháp khác trong cùng dòng.
- **Các dòng có τ̂.** τ̂ là step mà phương pháp ước lượng là nơi bắt đầu sai, tính khi có báo động. "τ̂ ∈ G" là tỷ lệ τ̂ rơi vào một step bị gán `incorrect`; "|τ̂ − τ| ≤ 1" là tỷ lệ τ̂ lệch τ không quá 1 step. "PFA trên S0" là PFA trên các run S không có step `incorrect` nào.
- **Theo scaffold,** ví dụ ở SWE-agent, α = 0,1, B3 phát hiện 0,267, so với 0,067 của M1.
- **Chưa qua kiểm định,** trừ các so sánh ở Bảng 7. Tiêu chí chọn ô được đặt sau khi đã thấy kết quả, chỉ để trình bày.

## bang-x | Đọc Bảng 12

- **Vì sao có bảng này.** Độ dài run có thể giúp phân biệt run thất bại, và B0 chỉ dùng độ dài. X1 và X2 xét xem M1 có tách được run F⁺ khỏi run S khi độ dài không giúp được không. Đây là phân tích khám phá, đăng ký sau khi đã mở tập test, không kiểm định.
- **X1** chia run thành ba tầng độ dài, với hai mốc 24 và 49 step. Trong mỗi tầng, Δ_tầng là tỷ lệ báo động trên run F⁺ trừ PFA trên run S. Δ lớn nghĩa là trong cùng mức độ dài, phương pháp vẫn báo động trên run F⁺ nhiều hơn trên run S.
- **Kết quả X1, α = 0,1.** Δ_tầng của M1 là 0,062 ở tầng thấp và 0,267 ở tầng giữa, so với 0,000 và 0,121 của B0. Theo cách đọc khai báo trước, B0 là mức nền, và Δ_tầng của M1 cao hơn mức này. Phép so chỉ dùng điểm ước lượng gộp; theo scaffold, 6 trong 16 ô có Δ_tầng của M1 không lớn hơn của B0.
- **X2** dùng AUROC: lấy một run F⁺ và một run S, AUROC là xác suất phương pháp cho run F⁺ điểm cao hơn. 0,5 là ngang đoán ngẫu nhiên, 1 là luôn đúng. A_trong xét các cặp cùng scaffold và cùng task. A_ngắn chỉ xét các cặp cùng nhóm mà run F⁺ ngắn hơn run S, tức độ dài không giúp được.
- **Kết quả X2.** M1 có A_trong 0,630 và A_ngắn 0,330. B0 có A_ngắn 0,000, vì điểm của B0 chính là độ dài. Ở phạm vi gộp, không phương pháp nào có A_ngắn lớn hơn 0,5. Theo cách đọc của amendment 4 (đăng ký sau khi đã thấy số), trên tập cặp này số liệu không cho thấy tín hiệu ngoài độ dài. Điểm của một run là giá trị lớn nhất qua các step, thuận lợi cho run dài, nên A_ngắn không tách được phần do cách tính điểm khỏi phần do tín hiệu.
- **M1-out,** bản train bằng nhãn kết cục run thay vì τ, có A_trong 0,650 và A_ngắn 0,374, không thấp hơn M1.

## tom-tat-5 | Tóm tắt bằng lời

- **Plugin chạy được trên phiên Claude Code.** Phép phát lại 436 trial TB2 gọi hook 20.421 lần ở mỗi chế độ, không lần nào lỗi. Ở chế độ observe, chuỗi W mà hook ghi khớp chuỗi tính offline.
- **Báo nhầm.** Ở α = 0,1, PFA theo trọng số task của M1-6 là 0,094 [0,033; 0,167], trung bình 5 seed; không ô nào bị gắn cờ. Model đóng gói vào plugin (seed 0) có 0,120. PFA của đúng ngưỡng mà plugin dùng thì không ước lượng được.
- **So với B0.** Tỷ lệ báo động trên run thất bại là 0,273 với M1-6 và 0,269 với B0. Phép kiểm định cho p = 0,90238: dữ liệu không phân biệt được hai phương pháp. TB2 không có τ, nên đây không phải tỷ lệ phát hiện như ở mục 4.
- **Tốc độ.** p95 mỗi tool call là 176,3 ms, dưới ngân sách 200 ms đặt trước. B0 có 137,9 ms.
- **Phạm vi.** Các số này chỉ đúng cho Claude Code + GLM-4.7 + task TB2, trên một máy Windows. Chưa có số của phiên dùng thật.

## p5 Bảng 1 | Đọc Bảng 1 (P5)

- **Bảng đầu** là quần thể đánh giá: 147 trial thành công (S) thuộc 45 task, và 286 trial thất bại (F) thuộc 69 task.
- **Bảng giữa** theo lượt. Cột thứ hai là số task dùng để đặt ngưỡng ở lượt đó, từ 32 tới 39. Ba cột sau là phần test. Ví dụ lượt 0: ngưỡng đặt trên 36 task; test trên 19 trial S thuộc 9 task và 61 trial F.
- **Vì sao cần đếm.** Ngưỡng chỉ hữu hạn khi tập hiệu chỉnh có ít nhất 9 task ở α = 0,1 và 19 task ở α = 0,05. Mọi lượt đều đủ.
- **Bảng cuối** đếm trial lỗi khi tính thống kê: 0 ở mọi ô.

## p5 Bảng 3 | Đọc Bảng 3 (P5)

- **Bảng chính của RQ4.** Mỗi dòng là một phương pháp, một mức α và một metric. Hai metric PFA đo trên 147 trial S; tỷ lệ báo động trên F đo trên 286 trial F.
- **Các cột.** "Trung bình ± sd [CI]" đọc như ở mục 4. Cột s0–s4 là giá trị của từng seed; s0 là model đóng gói vào plugin. Cột "Cờ" ghi "có" khi cận dưới CI của PFA theo trọng số task lớn hơn α.
- **Đọc dòng M1-6, α = 0,1, PFA theo trọng số task:** 0,094 [0,033; 0,167]. Tính trung bình theo task, khoảng 9 trên 100 trial thành công bị báo nhầm. Khoảng tin cậy rộng vì chỉ có 45 task có trial S. Riêng seed 0, model trong plugin, có 0,120.
- **Hai ô có ước lượng điểm lớn hơn α:** B0 ở α = 0,1 (0,123) và M1-6 ở α = 0,05 (0,055). Không ô nào bị gắn cờ, vì cận dưới CI của cả hai ô đều không lớn hơn α. Báo cáo không đọc "PFA ≤ α" từ ước lượng điểm.
- **Tỷ lệ báo động trên F** ở α = 0,1 là 0,273 với M1-6, 0,269 với B0 và 0,211 với M1-DS. TB2 không có τ, nên không biết báo động đến đúng lúc hay không; số này chỉ cho biết bao nhiêu run thất bại có báo động.
- **M1-DS** có PFA theo trọng số task 0,073 và tỷ lệ báo động trên F 0,211 ở α = 0,1, đều thấp hơn M1-6. Chỉ mô tả, không kiểm định.

## p5 Bảng 8 | Đọc Bảng 8 (P5)

- **Phép kiểm định duy nhất đã đăng ký trước cho RQ4:** tỷ lệ báo động trên F của M1-6 có khác B0 không, ở α = 0,1, trên 69 task có trial F.
- **Kết quả.** Δ = 0,004 [−0,053; 0,056] và p = 0,90238. Khoảng tin cậy chứa 0 và trải về cả hai phía. Vì p ≥ 0,05, báo cáo dùng câu đọc đã ghi sẵn: dữ liệu không phân biệt được hai phương pháp.
- **MDE = 0,078** là độ nhạy của phép thử: với cỡ mẫu này, chỉ chênh lệch khoảng 0,078 trở lên mới có khả năng được phát hiện. "Không phân biệt được" vì vậy không có nghĩa là hai phương pháp như nhau.
- **Đã dự kiến trước.** Trước khi chạy, amendment 5 ước tính MDE khoảng 0,09 và ghi rằng kết quả không có ý nghĩa là kết cục dễ xảy ra nhất.

## p5 Bảng 10 | Đọc Bảng 10 (P5)

- **Bảng hỏi gì.** Mỗi lần Claude Code gọi hook, plugin chạy mất bao lâu. Thời gian đo từ lúc khởi động tiến trình Python tới lúc thoát, gồm đọc state, chạy ruff, tính feature và chấm điểm. Vì vậy số ở đây lớn hơn nhiều so với Bảng 11 của mục 4, vốn chỉ đo phần tính mỗi step.
- **Hai đơn vị.** "invocation" là một lần gọi hook, ứng với một lô. "tool_call" gán cho mỗi tool call thời gian của lô chứa nó, nên lô có nhiều tool call được đếm nhiều lần.
- **Đọc dòng observe, tool_call:** p50 137,3 ms, p95 176,3 ms, p99 201,0 ms. Một nửa số tool call có hook chạy dưới 137,3 ms; 95% dưới 176,3 ms.
- **B0** cũng khởi động Python và đọc state ở mỗi lần gọi, nhưng không chạy ruff, không nạp model, không tính feature; p95 của B0 là 137,9 ms. B0 được đo sau cùng, nên chênh lệch với M1-6 lẫn với thứ tự đo.
- **Ba chế độ** làm cùng việc, trừ phần xuất khi báo động. observe được đo đầu tiên và có p95 cao nhất.

## p5 Bảng 11 | Đọc Bảng 11 (P5)

- **Ngân sách đặt trước** là p95 mỗi tool call ≤ 200 ms. Cả ba chế độ đều dưới mức này; số lớn nhất là 176,3 ms (observe), nên theo tiêu chí đã đăng ký, kết luận là đạt.
- **Lưu ý.** Kết luận phụ thuộc tỷ lệ loại tool của TB2, nơi Bash chiếm 12.972/22.096 tool call. Riêng Write có p95 188,4–192,4 ms, sát ngân sách; nhóm `Bash;Glob` ở chế độ strict có p95 203,8 ms (52 tool call). Phiên có nhiều thao tác sửa file hơn sẽ có p95 gộp gần các số này hơn.
