# 7. Kết quả

Chương này trình bày số liệu theo thứ tự RQ2, RQ1, RQ3, rồi đến phát hiện ở PFA khớp nhau, định vị và độ trễ.
Mọi số là trung bình 5 seed; khoảng trong ngoặc vuông là CI 95% bootstrap theo cụm task (mục 6.6), trừ khi ghi khác.
Cụm "khác biệt có ý nghĩa" chỉ dùng khi p sau hiệu chỉnh Holm nhỏ hơn 0,05 (mục 6.7).

## 7.1 RQ2: M1 so với baseline

Các phép tự kiểm của run đánh giá E1 cho kết quả sau (báo cáo P4 §1.4):

- không phương pháp nào gặp run lỗi, ở cả ba quần thể;
- mỗi phương pháp có 15/200 ô (outer fold × seed × scaffold × α) với h = +∞, đều ở SWE-agent, α = 0,05, outer 0–2, và ở các ô này không phương pháp nào báo động;
- không ô nào có h = 0.

Bảng 5. RQ2 ở phạm vi gộp, hai mức α; M2 và B1′ chỉ mô tả ([bang-rq2.md](../tables/bang-rq2.md)).

Phạm vi gộp có 1.214 run S (502 task) và 1.012 run F⁺ (271 task).
Ở α = 0,1, M1 có PFA theo trọng số task 0,072 [0,055; 0,089] và tỷ lệ phát hiện 0,276 [0,238; 0,312].
Ở α = 0,05, hai số này của M1 là 0,035 [0,025; 0,046] và 0,191 [0,158; 0,225].
B1′ không có ngưỡng, nên số của nó giống nhau ở hai mức α: PFA theo run 0,007, phát hiện 0,037.
Hình 3 đặt PFA theo trọng số task cạnh tỷ lệ phát hiện của từng phương pháp.

![Hình 3. PFA theo trọng số task (trái) và tỷ lệ phát hiện (phải) ở phạm vi gộp, α = 0,1 (trên) và α = 0,05 (dưới). Chấm là trung bình 5 seed, vạch là CI 95% bootstrap theo cụm task; đường nét đứt là mức α; chấm rỗng là B1′, không kiểm soát α.](../figures/hinh-phat-hien-pfa.svg)

Bảng 6. Kiểm định hoán vị đổi dấu ở mức task, Holm trong từng họ ([bang-kiem-dinh.md](../tables/bang-kiem-dinh.md)).

Δ là hiệu tỷ lệ phát hiện M1 − baseline trên run F⁺; Δ dương ở mọi so sánh của họ RQ2.
Ở α = 0,1 (họ chính), khác biệt có ý nghĩa với B1 (Δ = 0,163 [0,131; 0,196], p Holm = 0,00005), B2 (Δ = 0,089 [0,046; 0,130], p Holm = 0,00020) và B3 (Δ = 0,049 [0,017; 0,081], p Holm = 0,00984).
Với B0 và B4, p Holm đều là 0,08998: Δ = 0,030 [−0,003; 0,062] với B0 và Δ = 0,039 [0,001; 0,075] với B4.
Ở α = 0,05, khác biệt có ý nghĩa với B1 (p Holm = 0,00005), B2 (0,00066), B3 (0,00028) và B4 (0,00210); với B0, Δ = 0,020 [−0,009; 0,050] và p Holm = 0,18996.
CI của Δ và p Holm là hai thủ tục khác nhau: CI là bootstrap cho từng so sánh, không hiệu chỉnh bội, nên CI không chứa 0 không đồng nghĩa với p Holm < 0,05.
Ví dụ, B4 ở α = 0,1 có CI không chứa 0 nhưng p Holm = 0,08998.

Theo scaffold (bảng ở phụ lục), PFA chỉ được đối chiếu với α ở từng ô (phương pháp, scaffold, α) (amendment 2 E8).
Không ô nào bị gắn cờ, tức không ô nào có cận dưới CI của PFA theo trọng số task lớn hơn α; có 9/56 ô có PFA điểm lớn hơn α nhưng cận dưới CI không lớn hơn α.
Kỳ vọng tham chiếu 1 − r/(n+1) nằm trong khoảng 0,069–0,093 ở α = 0,1 và 0,017–0,044 ở α = 0,05; giá trị thấp nhất ở cả hai mức thuộc về SWE-agent.
Ở α = 0,1, lý do là ngưỡng conformal rời rạc khi tập hiệu chỉnh chỉ có 15–23 task; ở α = 0,05, lý do là 3/5 fold có h = +∞, và kỳ vọng ở các fold đó bằng 0.
SWE-agent chỉ có 15 run F⁺ (15 task), nên mỗi run F⁺ ứng với 0,067 tỷ lệ phát hiện.
CI Clopper–Pearson của PFA theo run, tính theo từng seed và chỉ có ý nghĩa danh nghĩa, nêu ở phụ lục [@clopper1934].

## 7.2 RQ1: ablation

Bảng 7. RQ1: tỷ lệ phát hiện và PFA theo trọng số task của M1 và bảy biến thể, ở phạm vi gộp và phạm vi G3 ([bang-rq1.md](../tables/bang-rq1.md)).

A1 được kiểm định trên phạm vi G3 (674 run F⁺, 231 task); A2, A3 và A4 trên mọi run F⁺ (Bảng 6).
Ở α = 0,1, không so sánh nào có p Holm < 0,05: p Holm của A1, A2, A3, A4 lần lượt là 1,00000; 1,00000; 1,00000; 0,35700.
Ở α = 0,05, khác biệt có ý nghĩa với A4 (Δ = 0,033 [0,012; 0,054], p Holm = 0,01128).
Cũng ở α = 0,05, A1 (p Holm = 0,05684), A2 (0,05049) và A3 (0,05684) có CI của Δ không chứa 0 nhưng p Holm không nhỏ hơn 0,05.
A1e, A1t và M1k chỉ được mô tả; các ô mà chúng có số thuận chiều hơn M1 nêu ở mục 7.7.

## 7.3 RQ3: chuyển scaffold

Bảng 8. RQ3: cách (a), ngưỡng từ scaffold nguồn; cách (b), ngưỡng từ n task của scaffold đích ([bang-rq3.md](../tables/bang-rq3.md)).

Cách (a) đặt ngưỡng từ run S của 3 scaffold nguồn, nên không có đảm bảo PFA trên scaffold đích.
Với cách này, khi Terminus2 là đích, PFA theo trọng số task là 0,319 [0,254; 0,387] ở α = 0,1 và 0,218 [0,161; 0,278] ở α = 0,05.
Khi mini-SWE-agent là đích, PFA ở α = 0,1 là 0,146 [0,106; 0,188].
Khi OpenHands là đích, PFA là 0,012 ở α = 0,1 và 0,000 ở α = 0,05, với tỷ lệ phát hiện 0,088 và 0,058.
Các ô của cách (a) có cận dưới CI của PFA lớn hơn α chỉ là số mô tả, và không thuộc danh sách cờ ở mục 7.1.
Cách (b) báo trung bình ± độ lệch chuẩn qua 100 cặp (seed, lần rút); PFA nằm trong khoảng 0,072–0,097 ở α = 0,1 và 0,031–0,051 ở α = 0,05.
Mô hình của RQ3 được train trên ít dữ liệu hơn M1 chính, nên phép so sạch là giữa cách (a) và cách (b) trên cùng scaffold đích, không phải giữa RQ3 và Bảng 5 (mục 9.3).

## 7.4 Phát hiện ở PFA khớp nhau

Bảng 9. Tỷ lệ phát hiện và PFA đạt được khi mỗi phương pháp dùng ngưỡng oracle; chỉ mô tả ([bang-pfa-khop-nhau.md](../tables/bang-pfa-khop-nhau.md)).

Ngưỡng oracle đặt trên run S của chính fold test (mục 6.6), nên không có đảm bảo nào và không triển khai được.
Bảng 9 chỉ dùng để tách phần chênh lệch tỷ lệ phát hiện do chênh lệch PFA; bảng không có CI và không có kiểm định.
PFA đạt được vẫn khác nhau giữa các phương pháp, vì ngưỡng oracle là ngưỡng nhỏ nhất có PFA ≤ β, mà PFA chỉ nhận giá trị rời rạc.
Ở β = 0,1, phạm vi gộp, PFA đạt được nằm trong khoảng 0,074–0,088.
Ở SWE-agent, PFA đi theo bậc khoảng 0,05, vì mỗi fold test chỉ có khoảng 15–23 task có run S.

## 7.5 Định vị

Định vị chỉ tính trên các run mà phương pháp đó phát hiện, nên mẫu số khác nhau giữa các phương pháp; bảng định vị nằm ở phụ lục.
F1 theo README của CodeTraceBench, tính trên 913 run `verified` (545 task), nằm trong khoảng 0,001–0,004 ở cả bốn phương pháp có τ̂ và ở hai mức α.
Hai trần của F1 không phụ thuộc phương pháp: 0,406, là tỷ lệ run có G khác rỗng, và 0,229, là trần chặt khi tập dự đoán có một phần tử.
Các số này không được đặt cạnh số đã công bố, vì thiết lập khác nhau (mục 8.4).

## 7.6 Độ trễ

Bảng 10. Độ trễ mỗi step của M1, gộp và theo scaffold; tách phần tính feature và phần chấm điểm ([bang-do-tre.md](../tables/bang-do-tre.md)).

Độ trễ đo bằng cách phát lại 2.765 run (119.225 step) với M1 (mục 6.8).
Ở phạm vi gộp, tổng ba thao tác có p50 1,06 ms, p95 21,88 ms và p99 40,95 ms mỗi step.
Phần tính feature có p95 20,90 ms và p99 39,85 ms; phần chấm điểm có p99 2,48 ms.
Tải CPU toàn hệ thống là 23,6% lúc bắt đầu và 5,4% lúc kết thúc phép đo; máy và điều kiện chạy nêu ở mục 6.10.

## 7.7 Các ô mà phương pháp khác có số thuận chiều hơn M1

Mục này liệt kê các ô mà một phương pháp khác có điểm ước lượng, làm tròn 3 chữ số, thuận chiều hơn M1, để không chỉ nêu các so sánh có lợi cho M1.
Tiêu chí:

- cao hơn với tỷ lệ phát hiện, phát hiện-trong-d và các metric định vị;
- thấp hơn với PFA theo run, PFA theo trọng số task, PFA trên S0, báo sớm, bỏ lỡ, trung vị và trung bình độ trễ;
- EDD ghép cặp M1 − baseline lớn hơn 0, tức M1 có độ trễ lớn hơn trên các run mà cả hai cùng phát hiện.

Danh sách xét mọi metric trên ở phạm vi gộp; tỷ lệ phát hiện và PFA theo trọng số task theo scaffold, cho các biến thể của RQ1 và ở PFA khớp nhau; và EDD ghép cặp ở mọi phạm vi.
Danh sách không xét các metric không có chiều thuận rõ ràng (IQR của độ trễ, T − a, a = T, tỷ lệ báo động trên F⁰), các phạm vi SWE, TB, `verified`, và các phân tích độ nhạy.
Tiêu chí được chọn sau khi đã thấy kết quả E1; đây là phần trình bày, không phải phân tích mới (Bảng 4, dòng 10).
Ngoài các so sánh ở Bảng 6, các chênh lệch trong danh sách chưa qua kiểm định.

Danh sách đầy đủ nằm ở phụ lục ([bang-thuan-chieu.md](../tables/bang-thuan-chieu.md)); các nhóm có trong danh sách là:

- phạm vi gộp, α = 0,1: phát hiện-trong-d ở cả năm giá trị của d; bốn metric định vị; PFA theo run; PFA theo trọng số task (chỉ B1′); PFA trên S0; báo sớm; trung vị và trung bình độ trễ;
- phạm vi gộp, α = 0,05: phát hiện-trong-d với d = 0, 3, 5; bốn metric định vị; PFA theo run, PFA theo trọng số task và PFA trên S0; báo sớm; trung vị và trung bình độ trễ;
- theo scaffold: tỷ lệ phát hiện ở cả bốn scaffold khi α = 0,1 và ở SWE-agent, mini-SWE-agent khi α = 0,05; PFA theo trọng số task ở cả bốn scaffold và hai mức α;
- RQ1: tỷ lệ phát hiện của M1k cao hơn M1 ở cả bốn ô (hai phạm vi × hai mức α), và của một số ablation cao hơn ở một số ô; PFA theo trọng số task thấp hơn M1 ở mọi biến thể khi α = 0,05, và ở mọi biến thể trừ A2 khi α = 0,1 (ở phạm vi G3, trừ cả M1k);
- PFA khớp nhau: β = 0,1 ở OpenHands và SWE-agent; β = 0,05 ở phạm vi gộp, SWE-agent, Terminus2 và mini-SWE-agent;
- EDD ghép cặp: M1 có độ trễ lớn hơn B2 ở phạm vi gộp khi α = 0,1, và lớn hơn B1 hoặc B2 ở Terminus2 và mini-SWE-agent.
