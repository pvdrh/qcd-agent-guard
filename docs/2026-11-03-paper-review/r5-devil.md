# R5 — Phản biện devil's advocate

Bản được review: `manuscript/build/en-short-main.pdf` (13 trang) và `manuscript/build/en-short-supplement.pdf` (10 trang), đối chiếu nguồn `manuscript/en-short/main/*.md`, `manuscript/en-short/supplement/*.md`. Số dòng ghi theo file nguồn. Không đọc `results/`, `docs/`, `plans/`, `qcd/`. Mọi số liệu dưới đây lấy từ chính bản thảo; chỗ nào là suy đoán thì ghi rõ "(suy đoán)".

## Claim trung tâm (một câu)

Dưới ngưỡng split-conformal bảo đảm PFA ≤ α theo từng scaffold, một LLM prefix monitor được một CUSUM detector rẻ mở cổng (C₀.₅) phát hiện được nhiều run thất bại hơn cả monitor gọi LLM ở mọi bước (L) lẫn detector rẻ (M1), trong khi chỉ dùng khoảng một phần tư số lời gọi LLM trên run thành công (title; `00-abstract.md:3`; `01-introduction.md:9,15`; `10-conclusion.md:3`).

## Lập luận mạnh nhất để reject

Kết quả chính không đứng vững trước chính các đối chứng mà bài đã chạy. So với L, phần lợi của cổng được một biến thể không có cổng, đã đăng ký trước, tái tạo gần như nguyên vẹn: L2 đạt 0,375/0,207, C₀.₅ đạt 0,370/0,212. Ở α = 0,05, một cổng ngẫu nhiên cũng tái tạo phần lớn phần lợi này. Khi đặt oracle threshold để PFA thực tế gần bằng nhau, ở mức chính β = 0,1, chênh lệch C₀.₅ − L chỉ còn 0,015 và C₀.₅ − cổng ngẫu nhiên còn 0,006 (Bảng S8). So với M1, phần lợi được tái tạo bằng cách thêm chỉ số bước k vào detector rẻ (M1k: 0,329 so với L 0,327), trong khi prompt của LLM ghi thẳng số bước "The agent has completed k step(s)". Sau khi trừ đi các phần đó, những gì còn lại là:
- một mệnh đề hợp lệ suy ra ngay từ split conformal (một thống kê có cổng chỉ là một hàm g cố định khác);
- một artefact đo lường (điểm nguyên bão hòa ở 100, alarm phụ thuộc tie-breaking ngẫu nhiên), do chính cách chọn thống kê max-of-integer của tác giả gây ra;
- giá trị thực tiễn rất nhỏ: bỏ sót hơn 54% run thất bại; tỷ lệ bước còn lại sau alarm đúng là 0,122 so với 0,104 của M1 và 0,068 so với 0,069 ở α = 0,05; tiền tiết kiệm nhờ cổng khoảng 0,0009 USD mỗi run.

Dữ liệu là các test fold đã mở từ nghiên cứu trước, và γ* được chọn trên pilot trùng tập đánh giá, nên phần "confirmatory" thực chất chỉ là exploratory. Bài cũng chưa rút ra được bài học thiết kế nào đủ tổng quát cho một tạp chí SE hạng đầu.

## Khuyến nghị

**Major revision.** Ở dạng hiện tại, khả năng bị reject tại TOSEM/TSE là cao. Phần lớn các phân tích cần bổ sung (X1–X4, X6, X8, X10, X11, X13) dùng điểm LLM theo từng bước đã có, nên không tốn thêm tiền gọi LLM. Các phân tích này có thể làm kết luận mạnh lên hoặc đổi hẳn kết luận. Bài chỉ nên nộp sau khi đã có kết quả của chúng.

Claim dễ sai nhất: "C₀.₅ − L = 0,042, Holm p = 2,7×10⁻⁴" được dùng làm bằng chứng cho giá trị của cổng M1, kèm diễn giải ở §8.2 rằng cổng "chooses which steps to query". Chênh lệch này có thể giải thích gần hết bằng việc giảm số lần nhìn khi thống kê bão hòa. Cơ chế đó không cần cổng M1, và theo Bảng S8 nó gần như biến mất khi PFA được khớp.

---

## Các phát hiện

### X1 — Major — Nhiễu "đồng hồ": LLM được biết số bước, còn M1 bị cấm dùng

- **Vị trí:** prompt §S4 `supplement/04-s4-prompt.md:28`; §5.1 `main/05a-tier1.md:16`; §7.6 `main/07-results.md:81`; RQ1 `main/01-introduction.md:11,15`.
- **Trích:** prompt ghi "The agent has completed 1 step(s). Probability (0-100) that a decisive mistake has already happened?"; còn §5.1 viết "any quantity that grows with k acts as a clock that separates the two populations without recognising a change".
- **Phản biện:**
  - Tác giả loại k khỏi M1 vì đó là "clock", nhưng tier 2 nhận cả k lẫn một prefix dài dần theo k. Run F⁺ dài hơn (trung vị 34 so với 25 bước, §6.1) và onset nằm ở khoảng 44% chiều dài run (giá trị lý tưởng 0,559 ở §7.6). Vì vậy điểm tăng sau τ (11,90 → 51,30) có thể phản ánh một phần tiến trình của run chứ không phải việc nhận ra lỗi.
  - Bằng chứng gián tiếp: thêm đúng một feature k vào M1 thì M1k − M1 = 0,053, gần bằng L − M1 = 0,052 ở α = 0,1. Kết quả là M1k = 0,329 ≈ L = 0,327.
  - Thống kê lấy max qua run còn được lợi thêm vì run F⁺ dài hơn nên có nhiều lần nhìn hơn: 60,2% run F⁺ chạm 100 so với 12,0% run S.
  - Như vậy câu trả lời cho RQ1 ("LLM detects … better than M1 at α = 0,1") chưa tách được khỏi lời giải thích rằng LLM là một đồng hồ có thêm thông tin văn bản.
- **Cần làm (miễn phí, chỉ phân tích lại điểm có sẵn):**
  1. Event-study của p_k quanh τ, so với các bước của run S có cùng k. Cần một bước nhảy tại τ vượt lên trên xu hướng theo k.
  2. Phân tầng theo T, hoặc cắt run F⁺ cho khớp phân phối độ dài của run S rồi tính lại detection.
  3. Kiểm định cặp L − M1k và C₀.₅ − M1k bằng cùng permutation test.
  4. Nêu rõ thông tin về k có trong prompt là một khác biệt so với M1 ở §5.2/§9.

  Bỏ câu về số bước khỏi prompt thì cần gọi LLM mới.

### X2 — Major — Phần lợi của cổng là "giảm số lần nhìn", không phải "chọn bước"

- **Vị trí:** §7.2 `main/07-results.md:43`; §7.3 `main/07-results.md:47`; §7.6 `main/07-results.md:81,83`; §8.2 `main/08-discussion.md:11`; Bảng S8 `supplement/03-s3-results.md:95-104`; Bảng S6 `supplement/03-s3-results.md:50`; đóng góp 2 `main/01-introduction.md:22`.
- **Trích:** "Second, it chooses which steps to query … C₀.₅ exceeded the random gate by 0.033 at α = 0.1" và "control gates that separate the effect of querying fewer steps from that of choosing which steps to query".
- **Phản biện, dùng chính số của bài:**
  - **L2 đã đăng ký trước** và không có cổng: 0,375/0,207 ≈ C₀.₅ 0,370/0,212. Ở oracle threshold, L2 còn cao hơn C₀.₅ ở cả hai mức (0,430 > 0,412; 0,306 > 0,300). Nghĩa là xử lý hậu kỳ đơn giản trên điểm của L đạt bằng cổng.
  - **Cổng ngẫu nhiên:** ở α = 0,05 nó lấy được 0,054 trong tổng 0,072 của C₀.₅ − L. Cổng tuần hoàn lấy 0,041.
  - **Khi khớp PFA (oracle, β = 0,1):** C₀.₅ − L = 0,412 − 0,397 = 0,015, và C₀.₅ − cổng ngẫu nhiên = 0,412 − 0,406 = 0,006. Vậy 0,033 "chọn bước" dưới conformal phần lớn là tương tác với hiệu chỉnh ngưỡng, không phải xếp hạng tốt hơn. Các §7.6, §8.2 và phần kết luận không nêu điều này.
  - **Đường γ phẳng:** ở α = 0,05 detection nằm trong 0,208–0,222 với mọi γ ≥ 0,5 (Bảng S4). Hiệu ứng chủ yếu đến từ việc đi từ γ = 0 sang bất kỳ γ > 0 nào, đúng như cơ chế giảm số lần nhìn dự đoán.
  - **Hiệu ứng "chọn bước" ở α = 0,1** tập trung ở OpenHands (0,508 so với 0,411). Đây cũng là scaffold có PFA của C₀.₅ cao nhất, 0,112, so với 0,093 của L và M1. (Suy đoán) một phần lợi ở OpenHands có thể đến từ việc tiêu nhiều ngân sách false alarm hơn.
  - **Lời gọi trên F⁺:** C₀.₅ có 18,6, cổng ngẫu nhiên có 9,8. Cổng M1 mở nhiều hơn trên F⁺ có thể chỉ vì run dài hơn và các feature khoảng cách mang thông tin thời gian (bài tự nhận ở §5.1).
- **Cần làm (miễn phí):**
  1. Chạy cổng ngẫu nhiên với ≥ 200 lần rút độc lập, khớp tỷ lệ mở trên S, để có phân phối null cho "chọn bước", rồi báo cáo C₀.₅ nằm ở đâu trong phân phối đó, kèm CI.
  2. Thêm một "cổng theo chỉ số bước" (mở khi k ≥ k₀, k₀ chọn sao cho tỷ lệ mở trên S là 24%) làm đối chứng đồng hồ.
  3. Kiểm định C₀.₅ − cổng ngẫu nhiên và C₀.₅ − L2.
  4. So sánh theo từng scaffold khi khớp PFA.
  5. Sửa đóng góp 2 và §8.2 cho khớp kết quả Bảng S8.

### X3 — Major — L là một "strawman statistic", trong khi M1 được tune kỹ

- **Vị trí:** §4.1 `main/04-problem.md:5`; §4.3 `main/04-problem.md:13`; §2.2 `main/02-background.md:11`; §7.4 `main/07-results.md:57`; §8.1 `main/08-discussion.md:5`; tuning của M1 `supplement/02-s2-setup.md:25`.
- **Trích:** "a deployed monitor calibrated this way would ignore a random subset of its own '100%' verdicts".
- **Phản biện:**
  - M1 được chọn qua 30 cấu hình bằng inner-CV, còn L chỉ là max của một số nguyên đọc từ 8 output token, với tie-break bằng U ngẫu nhiên.
  - Cách gộp thống kê này là lựa chọn thiết kế của tác giả, không phải giới hạn tự nhiên của LLM monitor. Bài tự đưa ra kết luận "84/100 cells at h = 100", nghĩa là thủ tục đánh giá L đã được dựng sao cho L thua ở α nhỏ.
  - §2.2 đã nói rằng s_k chỉ cần là một hàm cố định. Do đó tie-break bằng một khóa phụ tất định có thông tin vẫn giữ nguyên Proposition 1. Ví dụ: (max p, số bước đạt max), (max p, mean p), (max p, W_k), hoặc chỉ dùng U cho phần còn hòa.
  - Các thống kê như CUSUM/EWMA trên p_k hay quy tắc k-of-n cũng hợp lệ và có thể tính miễn phí. Rất có thể chúng nâng L ở α = 0,05 và làm biến mất cả "reversal" ở RQ1 lẫn phần lợi của cổng ở RQ2.
  - Kết quả chỉ được báo cáo ở α ∈ {0,05; 0,1}, tức là đều nhỏ hơn tỷ lệ chạm trần 0,12. (Suy đoán) ở α ≥ 0,15 thì ngưỡng không còn nằm ở trần và lợi thế của cổng có thể biến mất. Nếu đúng vậy, kết luận chính chỉ đúng trong vùng α < tỷ lệ chạm trần.
- **Cần làm (miễn phí):** đánh giá 2–3 cách gộp thống kê thay thế cho L, chọn theo một quy tắc cố định trên fold train/calibration; vẽ đường detection–α cho α ∈ {0,05; 0,1; 0,15; 0,2; 0,3}. Score liên tục dựng từ logprob thì cần gọi LLM mới (bài đã nêu ở §8.1).

### X4 — Major — Ý nghĩa thực tiễn rất nhỏ và lệch với động cơ nêu ở mở đầu

- **Vị trí:** mở đầu `main/01-introduction.md:3,5`; §7.6 "Steps after a correct alarm" `main/07-results.md:91`; §8.3 `main/08-discussion.md:15`; §8.5 `main/08-discussion.md:23`.
- **Trích:** "Every step after the decisive mistake costs tokens and time"; "each false alarm interrupts a productive run or a person … should be a stated bound"; "an alarm suits a low-cost action … better than termination".
- **Phản biện:**
  - **Đại lượng khớp nhất với động cơ là phần run tiết kiệm được.** Ở α = 0,1: C₀.₅ 0,122, M1 0,104, M1k 0,115, L 0,103. Ở α = 0,05: 0,068, 0,069, 0,070, 0,045. Như vậy L detect nhiều hơn M1 (0,327 so với 0,276) mà không tiết kiệm thêm bước nào. Ở α = 0,05 thì cascade không hơn detector rẻ. Đại lượng này không có CI, không có kiểm định và không có trong abstract.
  - **Bỏ sót:** 54,8% run thất bại ở α = 0,1 và 75,4% ở α = 0,05.
  - **Tiền tiết kiệm nhờ cổng:** 0,00189 − 0,00099 ≈ 0,0009 USD mỗi run S. Con số này không đáng kể so với chi phí của chính agent run (bài không ước lượng, dù có thể tính từ số token của trajectory). Với `deepseek-flash`, lập luận chi phí của RQ2 gần như không còn ý nghĩa. Latency có lẽ quan trọng hơn (khoảng 0,79 s × 29 lời gọi), nhưng bài không phân tích.
  - **Mâu thuẫn trong lập luận "low-cost action":** nếu hành động sau alarm rẻ thì false alarm cũng rẻ. Khi đó không cần một bảo đảm cứng ở α = 0,1, và người dùng nên chạy ở α lớn hơn. Bài không đưa ra kết quả nào ở α lớn hơn.
  - **Thiếu PPV của alarm và phân tích chi phí–lợi ích.** 539 run F⁰ (35% run thất bại) bị loại hoàn toàn, nên tỷ lệ alarm thực tế khi triển khai chưa được biết.
- **Cần làm:**
  - Miễn phí: CI và kiểm định cho phần run tiết kiệm được; PPV theo các tỷ lệ thành công giả định; so sánh chi phí monitor với chi phí agent run (từ số token có sẵn); đường theo α.
  - Cần gọi LLM: tỷ lệ alarm trên F⁰.

### X5 — Major — Tình trạng "confirmatory" bị xói mòn: test fold dùng lại và γ* bị rò rỉ

- **Vị trí:** §6.2 `main/06-setup.md:19`; §6.3 `main/06-setup.md:28,30`; §9 `main/09-threats.md:3`; §S2.3 `supplement/02-s2-setup.md:70-75,111`; abstract `main/00-abstract.md:3`.
- **Trích:** "the idea of escalating to an LLM arose after M1's weaknesses on these data were known"; "Applied to each split … without the pilot, the same rule gives γ = 2 in all five splits".
- **Phản biện:**
  - Toàn bộ test fold đã được mở từ trước, và M1 được chọn làm cổng sau khi đã thấy hành vi của nó trên chính các fold đó.
  - γ* = 0,5 được chọn trên pilot trùng tập calibration/test, nên tiền đề của Proposition 1 không thỏa cho chính cấu hình được báo cáo trong abstract. Quy tắc sạch cho ra γ = 2, và C₂ đạt 0,354, nhưng không được kiểm định.
  - Tỷ lệ mở của pilot (0,240) nằm sát ngưỡng 25%, trong khi trên fold train cả γ = 0,5 lẫn γ = 1 đều vượt 25%. Pilot không đại diện.
  - Có hai lần evaluation trước đó. Bảng đối chứng §7.6 được thêm vào sau khi đã thấy kết quả. "Mechanism" ở abstract đến từ phân tích hậu nghiệm.
  - Ở mức "confirmatory", người đọc chỉ có năm p-value thu được trên dữ liệu đã dùng nhiều lần, với các quyết định thiết kế phụ thuộc dữ liệu.
- **Cần làm:**
  - Miễn phí: viết lại khung bài thành nghiên cứu exploratory/hypothesis-generating; đặt C₂ (cấu hình sạch) ngang hàng với C₀.₅ trong abstract và bảng chính; báo cáo cùng họ kiểm định cho C₂.
  - Cần gọi LLM: xác nhận trên dữ liệu mới (ví dụ các run của Failure as a Process). Khó làm vì ràng buộc chi phí.

### X6 — Major — Đóng góp 3 bị chính M1k bác bỏ, và lập trường về "clock" không nhất quán

- **Vị trí:** đóng góp 3 `main/01-introduction.md:23`; mở đầu `main/01-introduction.md:7`; §5.1 `main/05a-tier1.md:16`; §6.3 `main/06-setup.md:28`; kết luận `main/10-conclusion.md:5`.
- **Trích:** "Evidence that a cheap feature-based detector saturates on this task (a flat learning curve)"; "M1k … the strongest cheap detector we have".
- **Phản biện:**
  - Learning curve không được trình bày trong bài này, chỉ có một câu trích từ một báo cáo chưa công bố.
  - Thêm một feature thì detection tăng 0,053 ở α = 0,1 và 0,029 ở α = 0,05, lớn hơn hẳn mức tăng khi gấp đôi dữ liệu (0,008). Như vậy detector rẻ chưa bão hòa; nó bị giới hạn bởi cách chọn feature của chính tác giả.
  - Bài vừa loại k vì đó là confound (§5.1), vừa dùng M1k làm "strongest cheap detector" để hạn chế claim của LLM (§7.6, kết luận). Hai lập trường này không thể cùng đúng. Nếu k hợp lệ thì đóng góp 3 sai và M1 là một baseline yếu do tác giả tự đặt. Nếu k không hợp lệ thì L cũng đang dùng nó (X1).
- **Cần làm (miễn phí):** bỏ hoặc viết lại đóng góp 3; nêu một lập trường duy nhất về thông tin thời gian và áp dụng như nhau cho M1, L và cổng.

### X7 — Major (với tạp chí hạng TOSEM/TSE) — Novelty mỏng

- **Vị trí:** §1 đóng góp 1–2 `main/01-introduction.md:21-22`; §2.2 `main/02-background.md:13`; §3.3 `main/03-related-work.md:17`; §3.5 `main/03-related-work.md:25`; Proposition 1 `main/05b-tier2-cascade.md:13-15`.
- **Trích:** "a two-tier calibrated escalation monitor … with a validity argument"; "Our threshold rule therefore has direct precedents and is not a contribution in itself".
- **Phản biện:**
  - Proposition 1 là hệ quả tức thì của §2.2: một thống kê có cổng chỉ là một g cố định khác. Phần chứng minh chỉ hai câu và không có ý tưởng mới.
  - Ngưỡng trên max của run (PrefixGuard v2, E-valuator), CUSUM, LLM prefix monitor (Failure as a Process) và escalation (Dubey, CURA) đều đã có. Riêng E-valuator đã dùng LLM judge gọi sau mỗi tool call kèm bảo đảm PAC. Novelty còn lại chỉ là "áp dụng cho coding agent".
  - Insight đáng giá nhất (điểm rời rạc có khối xác suất ở trần lớn hơn α làm power suy giảm) lại là phát hiện hậu nghiệm, chỉ ở mức mô tả. Nó có thể đã được biết dưới dạng khác: việc LLM judge cho điểm rời rạc, dồn cụm là lý do G-Eval dùng điểm có trọng số xác suất. Citation này chưa xác minh, user cần tự tra.
- **Cách làm insight sắc hơn (miễn phí):**
  1. Phát biểu và chứng minh một cận: nếu P_S(M = trần) = π₀ > α thì detection ≤ (α/π₀)·P_F(lần chạm trần đầu tiên ≥ τ) + phần đóng góp dưới trần. Sau đó kiểm tra cận trên 100 ô ngưỡng. Với π₀ = 0,12, α = 0,05 và P_F ≈ 0,602 − 0,105 thì cận vào khoảng 0,21, so với giá trị quan sát 0,140.
  2. Viết lại cổng như một cơ chế giảm số lần nhìn (multiplicity) và so với các phương án nguyên tắc hơn (X3).
  3. Rút ra quy tắc thiết kế cho người làm harness: báo cáo tỷ lệ chạm trần trên S trước khi chọn α.

### X8 — Minor — Bằng chứng cho cơ chế ở §8.1 yếu, nhưng có cách kiểm tra miễn phí

- **Vị trí:** §8.1 `main/08-discussion.md:7`; abstract `main/00-abstract.md:3` ("The analyses point to the saturating score scale"); §7.4 `main/07-results.md:57`.
- **Phản biện:**
  - Quan sát thứ ba (trung bình 9,13 so với 51,30) không liên quan, vì ngưỡng đặt trên đuôi trên của max, không phải trên trung bình. Đây là chỗ "nghe xuôi tai".
  - Quan sát thứ nhất bị trộn: mọi biến thể làm giảm tỷ lệ chạm trần đồng thời cũng giảm số lần nhìn.
  - Lời giải thích cạnh tranh ("the model may be confident that some successful runs have failed") kiểm tra được miễn phí:
    - tách 12% run S chạm 100 theo việc run đó có bước gán nhãn `incorrect` hay không, và theo việc điểm 100 xuất hiện tại hay sau bước đó;
    - xem 10,5% run F⁺ chạm 100 trước τ có trùng với bước `unuseful` hay không.

    Nếu phần lớn các điểm 100 trên S rơi vào những lỗi đã được sửa thì vấn đề nằm ở construct (định nghĩa false alarm), không phải ở thang điểm.
- **Cần làm:** chạy phân tích trên; đổi "point to" trong abstract thành "are consistent with".

### X9 — Minor — Title, abstract và kết luận claim quá mức hoặc bỏ sót kết quả bất lợi

- **Vị trí:** title (PDF trang 1); `main/00-abstract.md:3`; `main/01-introduction.md:9,15`; `main/10-conclusion.md:3,5`; §7.3 `main/07-results.md:51`.
- **Phản biện:**
  - **"Early Failure Detection":** endpoint không phạt độ trễ. Chỉ 8,5% run F⁺ được phát hiện trong vòng 3 bước, và trung vị độ trễ là 10,2 bước.
  - **"Calibrated":** cấu hình được báo cáo không thỏa tiền đề của Proposition 1 (X5). Abstract viết "bounds … by α" mà không ghi chú điều này. Câu ở kết luận "the bound holds for the whole cascade for any gate level fixed in advance" đúng về lý thuyết, nhưng không đúng cho cascade đã được đánh giá.
  - **Abstract bỏ sót:**
    - L2 (đã đăng ký trước, không cổng, bằng C₀.₅);
    - γ sạch = 2 (0,354);
    - phần run tiết kiệm được (0,122 so với 0,104);
    - 6/20 ô PFA theo scaffold vượt α, trong đó có C₀.₅/OpenHands 0,112;
    - kết quả oracle làm phần lợi của cổng gần như biến mất ở β = 0,1;
    - 91% run F⁺ thuộc họ Terminal-Bench.
  - **§7.3 "The LLM-based detectors raised their alarms closer to the onset":** dựa trên độ trễ không ghép cặp. Đại lượng chuẩn hóa theo run lại cho L = M1 (0,103 so với 0,104), và nếu chỉ tính trên các run được phát hiện thì M1 để lại phần run lớn hơn: 0,377 so với 0,315 (tính từ §7.6).
- **Cần làm (miễn phí):** sửa title/abstract cho khớp các điểm trên.

### X10 — Minor — External validity và các phân tích nhóm con miễn phí bị bỏ qua

- **Vị trí:** Bảng S3 `supplement/02-s2-setup.md:64-65`; §6.1 `main/06-setup.md:5`; §9 `main/09-threats.md:7`.
- **Phản biện:**
  - 922/1.012 run F⁺ và 76.884/92.886 bước thuộc họ TB (dòng lệnh). Họ SWE (sửa repository) chỉ có 90 run F⁺. Title và mở đầu nói về "coding agents … edit files, run tests", nhưng bằng chứng chủ yếu đến từ Terminal-Bench, và bài không báo cáo detection/PFA theo họ task.
  - Bảo đảm được lấy trung bình trên tổ hợp 5 backbone của CodeTraceBench. Một harness thực tế chỉ chạy một backbone, nhưng bài không báo cáo PFA theo backbone.
  - "394 runs … we did not examine whether the monitor judges these runs differently": phân tích này miễn phí với điểm đã có.
- **Cần làm (miễn phí):** bảng detection/PFA theo họ task và theo backbone, kể cả nhóm backbone cùng nhà cung cấp với monitor.

### X11 — Minor — Suy luận thống kê đánh giá thấp độ bất định

- **Vị trí:** §6.4 `main/06-setup.md:34,36`; §9 `main/09-threats.md:9`; §S3.7 `supplement/03-s3-results.md:86`.
- **Phản biện:**
  - Bootstrap giữ cố định ngưỡng. Khi có khối xác suất ở 100 và n = 15–81 task calibration thì u_h biến động mạnh, nên CI có thể quá hẹp, nhất là với L và C₀.₅.
  - Mỗi seed chỉ có một lần rút cổng ngẫu nhiên.
  - Bài không báo cáo SD theo seed, dù S2.4 nói có tính.
  - Oracle được gọi là "matched" nhưng PFA không thực sự khớp (M1 0,075 so với L 0,084 ở β = 0,1) và không có CI.
  - Sign-flip test bỏ qua phụ thuộc chéo giữa các split: fold calibration của split k là fold test của split k+1.
- **Cần làm (miễn phí):** bootstrap có hiệu chỉnh lại ngưỡng trong mỗi lần lặp (resample cả task calibration); báo cáo SD theo seed; nhiều lần rút cổng ngẫu nhiên; nêu rõ hạn chế của oracle.

### X12 — Minor — Mô hình chi phí chưa được kiểm chứng cho các lời gọi có cổng

- **Vị trí:** §5.4 `main/05b-tier2-cascade.md:21`; §7.2 `main/07-results.md:43`; §7.6 `main/07-results.md:89`.
- **Phản biện:**
  - Sai số −19% chỉ được đo trên L, nơi cache liền mạch. Với C₀.₅, khoảng cách giữa các lời gọi làm mẫu cache khác đi, nên con số "53%" chưa được kiểm chứng và có thể lệch theo cả hai hướng.
  - Latency đồng bộ, khoảng 0,79 s mỗi lời gọi, là chi phí thực hơn đối với harness, nhưng bài chỉ nhắc qua.
- **Cần làm:** ghi rõ chi phí của C₀.₅ là ước lượng chưa kiểm chứng; báo cáo thời gian chờ cộng dồn mỗi run (miễn phí).

### X13 — Minor — Construct của endpoint thưởng cho tính chất độ dài run

- **Vị trí:** §4.3 `main/04-problem.md:13`; §4.5 `main/04-problem.md:21`; §9 `main/09-threats.md:5`; Bảng 4 `main/07-results.md:9-20`.
- **Phản biện:**
  - B0 (bộ đếm bước) đạt 0,245, tức 89% detection của M1. Endpoint "alarm bất kỳ lúc nào trong [τ, T]" đo một phần độ dài run.
  - Alarm premature trên run F⁺ vẫn có ích nếu mục tiêu là dừng run sẽ thất bại, nhưng bị tính là không phát hiện. C₀.₅ có tỷ lệ premature cao nhất (0,083).
  - Run S có lỗi đã sửa bị tính là false alarm, nhưng bài không báo cáo tỷ lệ run S có bước `incorrect`.
- **Cần làm (miễn phí):** báo cáo "alarm bất kỳ trên F⁺"; báo cáo tỷ lệ run S có `incorrect`; báo cáo detection phạt theo độ trễ (ví dụ trong vòng d bước, d ∈ {3, 10}, có kiểm định).

### X14 — Minor — Chỉ một lượt gọi LLM; replay và độ ổn định của điểm 100 chưa được kiểm

- **Vị trí:** §6.5 `main/06-setup.md:40`; §S2.3 `supplement/02-s2-setup.md:75`; §9 `main/09-threats.md:3`.
- **Phản biện:**
  - Cơ chế chính dựa trên các điểm 100 rời rạc trên run S. Nếu các điểm này có tính ngẫu nhiên (temperature 0 vẫn không tất định), cả việc ngưỡng nằm ở trần lẫn phần lợi của cổng có thể thay đổi giữa các lượt.
  - Bài viết "scored once … including the pilot", nhưng cũng nói pilot có 4.419 response. Không rõ pilot có phải là một lượt gọi riêng hay không. Nếu đúng là lượt riêng thì đã có sẵn dữ liệu test–retest miễn phí trên khoảng 4.400 bước.
- **Cần làm:** làm rõ điểm trên; nếu có dữ liệu pilot riêng thì báo cáo mức đồng thuận và tỷ lệ lặp lại của điểm 100. Nếu không có thì cần gọi LLM mới.

---

## Xếp hạng các yêu cầu theo khả năng làm đổi verdict

| Hạng | Yêu cầu | Finding | Cần gọi LLM? |
|---|---|---|---|
| 1 | Tách nhiễu clock: event-study quanh τ, phân tầng theo độ dài, kiểm định L/C₀.₅ − M1k | X1, X6 | Không |
| 2 | Thống kê thay thế cho L (khóa tie-break tất định, CUSUM/EWMA trên p_k) và đường theo α ≥ 0,15 | X3 | Không |
| 3 | Null của cổng ngẫu nhiên với nhiều lần rút, cổng theo chỉ số bước, kiểm định C₀.₅ − cổng ngẫu nhiên và C₀.₅ − L2, so sánh theo scaffold khi khớp PFA | X2 | Không |
| 4 | Endpoint thực tiễn: phần run tiết kiệm có CI, PPV, so chi phí monitor với chi phí agent | X4, X13 | Không |
| 5 | Tách run S chạm 100 theo nhãn `incorrect` | X8 | Không |
| 6 | Phân tích theo họ task và theo backbone | X10 | Không |
| 7 | Bootstrap có hiệu chỉnh lại ngưỡng; SD theo seed | X11 | Không |
| 8 | Cận lý thuyết cho detection khi có khối xác suất ở trần | X7 | Không |
| 9 | Dữ liệu mới held-out; điểm liên tục từ logprob; test–retest | X5, X3, X14 | Có (trừ khi pilot là lượt riêng) |
