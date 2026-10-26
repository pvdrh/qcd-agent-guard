# 7. Kết quả

Chương này trình bày số liệu theo thứ tự RQ2, RQ1, RQ3, rồi đến phát hiện ở PFA khớp nhau, định vị và độ trễ tính toán.
Mục 7.8 báo riêng các phân tích khám phá, đăng ký sau khi mở fold test.
Mọi số là trung bình 5 seed; khoảng trong ngoặc vuông là CI 95% bootstrap theo cụm task (mục 6.6), trừ khi ghi khác.
Cụm "khác biệt có ý nghĩa" chỉ dùng khi p sau hiệu chỉnh Holm nhỏ hơn 0,05 (mục 6.7).

## 7.1 RQ2: M1 so với baseline

Các phép tự kiểm của run đánh giá E1 cho kết quả sau (báo cáo P4 §1.4):

- không phương pháp nào gặp run lỗi, ở cả ba quần thể;
- mỗi phương pháp có 15/200 ô (outer fold × seed × scaffold × α) với h = +∞, đều ở SWE-agent, α = 0,05, outer 0–2, và ở các ô này không phương pháp nào báo động;
- không ô nào có h = 0.

Bảng 6. RQ2 ở phạm vi gộp, hai mức α; M2 và B1′ chỉ mô tả ([bang-rq2.md](../tables/bang-rq2.md)).

Phạm vi gộp có 1.214 run S (502 task) và 1.012 run F⁺ (271 task).
Ở α = 0,1, M1 có PFA theo trọng số task 0,072 [0,055; 0,089] và tỷ lệ phát hiện 0,276 [0,238; 0,312].
Ở α = 0,05, hai số này của M1 là 0,035 [0,025; 0,046] và 0,191 [0,158; 0,225].
B1′ không có ngưỡng, nên số của nó giống nhau ở hai mức α: PFA theo run 0,007, phát hiện 0,037.
Hình 3 đặt PFA theo trọng số task cạnh tỷ lệ phát hiện của từng phương pháp.

![Hình 3. PFA theo trọng số task (trái) và tỷ lệ phát hiện (phải) ở phạm vi gộp, α = 0,1 (trên) và α = 0,05 (dưới). Chấm là trung bình 5 seed, vạch là CI 95% bootstrap theo cụm task; đường nét đứt là mức α; chấm rỗng là B1′, không kiểm soát α.](../figures/hinh-phat-hien-pfa.svg)

Bảng 7. Kiểm định hoán vị đổi dấu ở mức task, Holm trong từng họ ([bang-kiem-dinh.md](../tables/bang-kiem-dinh.md)).

Δ là hiệu tỷ lệ phát hiện M1 − baseline trên run F⁺; Δ dương ở mọi so sánh của họ RQ2.
Ở α = 0,1 (họ chính), khác biệt có ý nghĩa với B1 (Δ = 0,163 [0,131; 0,196], p Holm = 0,00005), B2 (Δ = 0,089 [0,046; 0,130], p Holm = 0,00020) và B3 (Δ = 0,049 [0,017; 0,081], p Holm = 0,00984).
Với B0 và B4, p Holm đều là 0,08998: Δ = 0,030 [−0,003; 0,062] với B0 và Δ = 0,039 [0,001; 0,075] với B4.
Ở α = 0,05, khác biệt có ý nghĩa với B1 (p Holm = 0,00005), B2 (0,00066), B3 (0,00028) và B4 (0,00210); với B0, Δ = 0,020 [−0,009; 0,050] và p Holm = 0,18996.
CI của Δ và p Holm là hai thủ tục khác nhau: CI là bootstrap cho từng so sánh, không hiệu chỉnh bội, nên CI không chứa 0 không đồng nghĩa với p Holm < 0,05.
Ví dụ, B4 ở α = 0,1 có CI không chứa 0 nhưng p Holm = 0,08998.

Theo scaffold (Bảng A8), ở α = 0,1, tỷ lệ phát hiện của B3 không thấp hơn M1 ở OpenHands (0,345 so với 0,334), SWE-agent (0,267 so với 0,067) và Terminus2 (0,226 so với 0,215), nhưng chỉ là 0,095 ở mini-SWE-agent, so với 0,272 của M1 và 0,169 của B0.
Tỷ lệ gộp là trung bình theo run F⁺, và mini-SWE-agent có 338/1.012 run F⁺, nên chênh lệch gộp của M1 với B3 và với B0 ở α = 0,1 đến chủ yếu từ scaffold này.
Ở α = 0,05, M1 phát hiện nhiều hơn B3 ở OpenHands, Terminus2 và mini-SWE-agent; so với B1 và B2, M1 phát hiện nhiều hơn ở ba scaffold này ở cả hai mức α.

Theo nhóm task (độ nhạy 3; Bảng A14), ở α = 0,1, PFA theo trọng số task của M1 là 0,169 [0,131; 0,209] trên task TB, cao nhất trong các phương pháp có ngưỡng, và 0,023 [0,011; 0,038] trên task SWE.
Tỷ lệ phát hiện của M1 là 0,299 trên run F⁺ của TB và 0,033 trên run F⁺ của SWE.
Phạm vi gộp có 335 task SWE và 167 task TB có run S, nhưng chỉ 90 run F⁺ của SWE so với 922 run F⁺ của TB, nên PFA gộp phản ánh chủ yếu task SWE, còn tỷ lệ phát hiện gộp phản ánh chủ yếu run TB.
Trên tập con `verified`, M1 phát hiện 0,150 [0,107; 0,196], thấp hơn B0 (0,221), B3 (0,221 [0,170; 0,274]) và B4 (0,180); trên task SWE, M1 phát hiện 0,033, thấp hơn B0 (0,064) và B3 (0,073).

Theo scaffold (Bảng A8), PFA chỉ được đối chiếu với α ở từng ô (phương pháp, scaffold, α) (amendment 2 E8).
Không ô nào bị gắn cờ, tức không ô nào có cận dưới CI của PFA theo trọng số task lớn hơn α; có 9/56 ô có PFA điểm lớn hơn α nhưng cận dưới CI không lớn hơn α; chín ô này liệt kê ở Bảng A5, trong đó có một ô của M1 (Terminus2, α = 0,05).
Kỳ vọng tham chiếu 1 − r/(n+1) nằm trong khoảng 0,069–0,093 ở α = 0,1 và 0,017–0,044 ở α = 0,05; giá trị thấp nhất ở cả hai mức thuộc về SWE-agent.
Ở α = 0,1, lý do là ngưỡng conformal rời rạc khi tập hiệu chỉnh chỉ có 15–23 task; ở α = 0,05, lý do là 3/5 fold có h = +∞, và kỳ vọng ở các fold đó bằng 0.
SWE-agent chỉ có 15 run F⁺ (15 task), nên mỗi run F⁺ ứng với 0,067 tỷ lệ phát hiện.
CI Clopper–Pearson của PFA theo run, tính theo từng seed và chỉ có ý nghĩa danh nghĩa, nêu ở Bảng A4 [@clopper1934].

## 7.2 RQ1: ablation

Bảng 8. RQ1: tỷ lệ phát hiện và PFA theo trọng số task của M1 và bảy biến thể, ở phạm vi gộp và phạm vi G3 ([bang-rq1.md](../tables/bang-rq1.md)).

A1 được kiểm định trên phạm vi G3 (674 run F⁺, 231 task); A2, A3 và A4 trên mọi run F⁺ (Bảng 7).
Ở α = 0,1, không so sánh nào có p Holm < 0,05: p Holm của A1, A2, A3, A4 lần lượt là 1,00000; 1,00000; 1,00000; 0,35700.
Ở α = 0,05, khác biệt có ý nghĩa với A4 (Δ = 0,033 [0,012; 0,054], p Holm = 0,01128).
Cũng ở α = 0,05, A1 (p Holm = 0,05684), A2 (0,05049) và A3 (0,05684) có CI của Δ không chứa 0 nhưng p Holm không nhỏ hơn 0,05.
A1e, A1t và M1k chỉ được mô tả; các ô mà chúng có số thuận chiều hơn M1 nêu ở mục 7.7.
M1 chọn c = 3 ở outer fold 0 và 3, c = ∞ ở ba outer fold còn lại, và δ = 0 ở mọi fold (Bảng A21), nên A4 khác M1 ở phần chặn ở hai outer fold.
Các biến thể cũng có PFA thực đạt khác M1: ví dụ ở α = 0,05, phạm vi gộp, PFA theo trọng số task là 0,030 với A4 và 0,035 với M1 (Bảng 8); RQ1 không có phân tích ở PFA khớp nhau.

## 7.3 RQ3: chuyển scaffold

Bảng 9. RQ3: cách (a), ngưỡng từ scaffold nguồn; cách (b), ngưỡng từ n task của scaffold đích ([bang-rq3.md](../tables/bang-rq3.md)).

Cách (a) đặt ngưỡng từ run S của 3 scaffold nguồn, nên không có đảm bảo PFA trên scaffold đích.
Với cách này, khi Terminus2 là đích, PFA theo trọng số task là 0,319 [0,254; 0,387] ở α = 0,1 và 0,218 [0,161; 0,278] ở α = 0,05.
Khi mini-SWE-agent là đích, PFA là 0,146 [0,106; 0,188] ở α = 0,1 và 0,053 [0,028; 0,081] ở α = 0,05.
Khi OpenHands là đích, PFA là 0,012 ở α = 0,1 và 0,000 ở α = 0,05, với tỷ lệ phát hiện 0,088 và 0,058, thấp hơn khoảng 0,197–0,203 ở α = 0,1 của cách (b).
Khi SWE-agent là đích, PFA là 0,089 [0,038; 0,149] ở α = 0,1 và 0,040 [0,011; 0,079] ở α = 0,05.
Như vậy, ở α = 0,1, ngưỡng nguồn cho PFA có cận dưới CI lớn hơn α ở hai scaffold đích (Terminus2, mini-SWE-agent), cho PFA gần 0 kèm tỷ lệ phát hiện thấp ở OpenHands, và cho CI chứa α ở SWE-agent.
Các ô của cách (a) có cận dưới CI của PFA lớn hơn α chỉ là số mô tả, và không thuộc danh sách cờ ở mục 7.1.
Cách (b) báo trung bình ± độ lệch chuẩn qua 100 cặp (seed, lần rút); PFA nằm trong khoảng 0,072–0,097 ở α = 0,1 và 0,031–0,051 ở α = 0,05.
Độ lệch chuẩn này là của trung bình qua 5 fold, mỗi fold một lần hiệu chỉnh; theo phân phối Beta ở mục 2.2, PFA của một lần hiệu chỉnh đơn lẻ với n = 20 phân tán hơn.
Ở cách (b), PFA được đảm bảo theo cấu trúc (mục 6.5), nên phần có thông tin của RQ3 là cách (a) và mức tỷ lệ phát hiện.
Mô hình của RQ3 được train trên ít dữ liệu hơn M1 chính, nên phép so sạch là giữa cách (a) và cách (b) trên cùng scaffold đích, không phải giữa RQ3 và Bảng 6 (mục 9.3).

## 7.4 Phát hiện ở PFA khớp nhau

Bảng 10. Tỷ lệ phát hiện và PFA đạt được khi mỗi phương pháp dùng ngưỡng oracle; chỉ mô tả ([bang-pfa-khop-nhau.md](../tables/bang-pfa-khop-nhau.md)).

Ngưỡng oracle đặt trên run S của chính fold test (mục 6.6), nên không có đảm bảo nào và không triển khai được.
Bảng 10 chỉ dùng để tách phần chênh lệch tỷ lệ phát hiện do chênh lệch PFA; bảng không có CI và không có kiểm định.
PFA đạt được vẫn khác nhau giữa các phương pháp, vì ngưỡng oracle là ngưỡng nhỏ nhất có PFA ≤ β, mà PFA chỉ nhận giá trị rời rạc.
Ở β = 0,1, phạm vi gộp, PFA đạt được nằm trong khoảng 0,074–0,088.
Ở mức này, tỷ lệ phát hiện là 0,323 với M1 và 0,275 với B0; ở β = 0,05, là 0,212 với M1, 0,202 với B0 và 0,214 với M2.
Ở SWE-agent, PFA đi theo bậc khoảng 0,05, vì mỗi fold test chỉ có khoảng 15–23 task có run S.

## 7.5 Định vị

Định vị chỉ tính trên các run mà phương pháp đó phát hiện, nên mẫu số khác nhau giữa các phương pháp; bảng định vị là Bảng A12.
F1 theo README của CodeTraceBench, tính trên 913 run `verified` (545 task), nằm trong khoảng 0,001–0,004 ở cả bốn phương pháp có τ̂ và ở hai mức α.
Hai trần của F1 không phụ thuộc phương pháp: 0,406, là tỷ lệ run có G khác rỗng, và 0,229, là trần chặt khi tập dự đoán có một phần tử.
Các số này không được đặt cạnh số đã công bố, vì thiết lập khác nhau (mục 8.4).

## 7.6 Độ trễ tính toán

Bảng 11. Độ trễ tính toán mỗi step của M1, gộp và theo scaffold; tách phần tính feature và phần chấm điểm ([bang-do-tre.md](../tables/bang-do-tre.md)).

Độ trễ tính toán đo bằng cách phát lại 2.765 run (119.225 step) với M1 (mục 6.8).
Ở phạm vi gộp, tổng ba thao tác có p50 1,06 ms, p95 21,88 ms và p99 40,95 ms mỗi step.
Phần tính feature có p95 20,90 ms và p99 39,85 ms; phần chấm điểm có p99 2,48 ms.
Theo scaffold, p95 của tổng nằm trong khoảng 3,17 ms (Terminus2) tới 39,58 ms (SWE-agent); phần ruff không được tách khỏi phần tính feature, và phép đo không gồm khởi động tiến trình, nạp model hay lưu và khôi phục trạng thái theo run (mục 9.3).
Tải CPU toàn hệ thống là 23,6% lúc bắt đầu và 5,4% lúc kết thúc phép đo; máy và điều kiện chạy nêu ở mục 6.10.

## 7.7 Các ô mà phương pháp khác có số thuận chiều hơn M1

Mục này liệt kê các ô mà một phương pháp khác có điểm ước lượng, làm tròn 3 chữ số, thuận chiều hơn M1, để không chỉ nêu các so sánh có lợi cho M1.
Tiêu chí:

- cao hơn với tỷ lệ phát hiện, phát hiện-trong-d và các metric định vị;
- thấp hơn với PFA theo run, PFA theo trọng số task, PFA trên S0, báo sớm, bỏ lỡ, trung vị và trung bình độ trễ;
- EDD ghép cặp M1 − baseline lớn hơn 0, tức M1 có độ trễ lớn hơn trên các run mà cả hai cùng phát hiện.

Danh sách xét mọi metric trên ở phạm vi gộp; tỷ lệ phát hiện và PFA theo trọng số task theo scaffold, cho các biến thể của RQ1 và ở PFA khớp nhau; và EDD ghép cặp ở mọi phạm vi.
Danh sách không xét các metric không có chiều thuận rõ ràng (IQR của độ trễ, T − a, a = T, tỷ lệ báo động trên F⁰), các phạm vi SWE, TB, `verified`, và các phân tích độ nhạy.
Ở các phạm vi và phân tích này cũng có ô mà M1 thấp hơn baseline; mục 7.1 nêu các ô theo nhóm task và trên `verified`, mục 8.2 nêu các ô theo độ dài run.
Tiêu chí được chọn sau khi đã thấy kết quả E1; đây là phần trình bày, không phải phân tích mới (Bảng 5, dòng 10).
Ngoài các so sánh ở Bảng 7, các chênh lệch trong danh sách chưa qua kiểm định.

Danh sách đầy đủ nằm ở phụ lục ([bang-thuan-chieu.md](../tables/bang-thuan-chieu.md)); các nhóm có trong danh sách là:

- phạm vi gộp, α = 0,1: phát hiện-trong-d ở cả năm giá trị của d; bốn metric định vị; PFA theo run; PFA theo trọng số task (chỉ B1′); PFA trên S0; báo sớm; trung vị và trung bình độ trễ;
- phạm vi gộp, α = 0,05: phát hiện-trong-d với d = 0, 3, 5; bốn metric định vị; PFA theo run, PFA theo trọng số task và PFA trên S0; báo sớm; trung vị và trung bình độ trễ;
- theo scaffold: tỷ lệ phát hiện ở cả bốn scaffold khi α = 0,1 và ở SWE-agent, mini-SWE-agent khi α = 0,05; PFA theo trọng số task ở cả bốn scaffold và hai mức α;
- RQ1: tỷ lệ phát hiện của M1k cao hơn M1 ở cả bốn ô (hai phạm vi × hai mức α), và của một số ablation cao hơn ở một số ô; PFA theo trọng số task thấp hơn M1 ở mọi biến thể khi α = 0,05, và ở mọi biến thể trừ A2 khi α = 0,1 (ở phạm vi G3, trừ cả M1k);
- PFA khớp nhau: β = 0,1 ở OpenHands và SWE-agent; β = 0,05 ở phạm vi gộp, SWE-agent, Terminus2 và mini-SWE-agent;
- EDD ghép cặp: M1 có độ trễ lớn hơn B2 ở phạm vi gộp khi α = 0,1, và lớn hơn B1 hoặc B2 ở Terminus2 và mini-SWE-agent.

## 7.8 Phân tích khám phá sau khi mở fold test

Mục này báo X1–X5 của amendment 3 (mục 6.6), tính ở run E3: khám phá, đăng ký sau khi mở fold test, không kiểm định (Bảng A22–A26, phụ lục G).
Phần đọc dùng các câu cách đọc khai báo trước, trừ cách đọc G1 của amendment 4.

Bảng 12. Phân tích khám phá X1–X2, phạm vi gộp ([bang-x.md](../tables/bang-x.md)).

**X1.** Ở α = 0,1, Δ_tầng của M1 là 0,062 ở tầng thấp và 0,267 ở tầng giữa, so với 0,000 và 0,121 của B0 (Bảng 12).
Theo cách đọc, B0 chỉ dùng độ dài và trung vị T của S và F⁺ gần nhau ở hai tầng này, nên Δ_tầng của B0 là mức nền.
Δ_tầng của M1 cao hơn mức này ở cả hai mức α, nghĩa là M1 tách run F⁺ khỏi run S trong cùng mức độ dài.
Phép so chỉ dùng điểm ước lượng gộp; ở tầng thấp khi α = 0,05, Δ_tầng của M1 là 0,019 [0,000; 0,039], với CI chứa 0.
Theo scaffold, 6 trong 16 ô của hai tầng này có Δ_tầng của M1 không lớn hơn của B0: một ô hòa, một ô ở OpenHands và bốn ô ở SWE-agent, nơi mỗi tầng chỉ có 5 run F⁺.
Ở tầng cao, trung vị T của F⁺ lớn hơn của S (82 so với 65), nên vẫn lẫn độ dài.

**X2.** Trên 493 cặp cùng nhóm (scaffold, task), A_trong của M1 là 0,630, thấp hơn A_ngoài 0,738 [0,708; 0,769].
Theo cách đọc, A_trong của M1 lớn hơn của B0 (0,598) không đủ để kết luận M1 dùng thông tin ngoài độ dài.
Trên 194 cặp có run F⁺ ngắn hơn, A_ngắn của M1 là 0,330, và ở phạm vi gộp không phương pháp nào có A_ngắn lớn hơn 0,5 (Bảng 12).
Theo cách đọc G1 (amendment 4, đăng ký sau khi đã thấy số), trên tập cặp này số liệu không cho thấy tín hiệu ngoài độ dài theo nghĩa của amendment 3; cách đọc này không nói về báo động online theo ngưỡng, phần đó thuộc X1.
A_ngắn không tách được phần do cách tính điểm của run (max của thống kê theo step, thuận lợi cho run dài) khỏi phần do tín hiệu.

**X3.** Trên 352 run F⁺, D của M1 là 0,075 [−0,064; 0,215]; CI của D chứa 0 với M1, M2 và M1-out ở mọi phạm vi.
Theo cách đọc, dữ liệu không tách được thay đổi tại τ khỏi xu hướng của ℓ trong run thất bại.
Trên 1.198 run S, hiệu tại τ giả của M1 là 0,849 [0,771; 0,925], và dương ở mọi ô; theo cách đọc, ℓ có xu hướng tăng theo k ngay cả khi run không thất bại.

**X4.** Trên 839 run F⁺, ở α = 0,1, tỷ lệ phát hiện của M1 là 0,303 [0,261; 0,343] khi d = −3 và 0,280 [0,241; 0,319] khi d = +3.
Hiệu M1 − B0 nằm trong khoảng 0,018–0,022 ở α = 0,1 và 0,014–0,018 ở α = 0,05, với CI chứa 0 ở mọi d.
Theo cách đọc, X4 không mô hình hóa nhiễu nhãn ngẫu nhiên, và M1 không được train lại trên τ đã dịch.

**X5.** Hiệu tỷ lệ phát hiện M1 − M1-out là 0,013 [−0,008; 0,033] ở α = 0,1 và 0,027 [0,011; 0,043] ở α = 0,05.
Theo cách đọc, so sánh này nghiêng về M1 theo cấu tạo: nhãn của M1-out coi các step trước τ của run F⁺ là dương, mục tiêu tune thưởng mọi báo động trên run thất bại, còn tỷ lệ phát hiện phạt báo sớm; vì vậy hiệu không quy riêng được cho nhãn τ.
Ở α = 0,1, báo sớm là 0,066 với M1 và 0,079 với M1-out, còn báo động trên F⁰ là 0,210 và 0,235; D của M1-out là −0,026 [−0,109; 0,058], nên số liệu không cho thấy D > 0 với M1-out.
Ở Bảng 12, điểm ước lượng A_trong và A_ngắn của M1 không cao hơn của M1-out; E3 không có CI cho hiệu này.

**Ô có số thuận chiều hơn M1.** Tiêu chí của mục 7.7, mở rộng sang metric X sau khi đã thấy E3 (Bảng 5, dòng 14), cho các nhóm ô: Δ_tầng và PFA trên S theo tầng (X1); bốn AUROC (X2); phát hiện-trong-3, báo sớm và trung vị độ trễ (X4); PFA, phát hiện-trong-d, tỷ lệ phát hiện ở SWE-agent và Terminus2, và EDD ghép cặp (X5).
Các chênh lệch này chưa qua kiểm định; danh sách đầy đủ ở phụ lục G.
