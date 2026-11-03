# Review R1: handling editor / journal-fit

Bản thảo được đánh giá: `manuscript/build/en-short-main.pdf` (13 trang), `manuscript/build/en-short-supplement.pdf` (10 trang), cùng nguồn Markdown `manuscript/en-short/{main,supplement}/*.md` và `manuscript/refs.bib`. Ngày review: 2026-11-03.

Quy ước: **[Đã kiểm]** là điều tôi đã đối chiếu trực tiếp trong PDF, Markdown, bib, hoặc trang arXiv mở trong phiên này. **[Ý kiến]** là đánh giá của tôi. Tôi không đọc `plans/`, `docs/`, `results/`, `qcd/`, `manuscript/en/`, và không có số liệu nào được tôi chạy lại.

---

## 1. Tóm tắt bài báo theo cách tôi hiểu

Bài báo đánh giá các LLM prefix monitor (DeepSeek-V4.1-Flash, chấm 0–100 tại mỗi bước) để phát hiện các run thất bại của coding agent trên CodeTraceBench: 2.226 run, 4 scaffold, onset τ là bước đầu tiên được gán nhãn `incorrect`. Ngưỡng được đặt bằng split-conformal calibration trên giá trị lớn nhất của thống kê trong mỗi run thành công. Cách này cho một cận cận biên (marginal) cho PFA theo từng scaffold. Bài báo cũng đề xuất một cascade hai tầng: CUSUM của detector rẻ M1 mở cổng, và LLM chỉ được gọi khi cổng mở. Tại α = 0,1, cascade C₀.₅ phát hiện 0,370 so với 0,327 của L và 0,276 của M1, với 26% số lời gọi LLM trên run thành công. Tại α = 0,05, L thua M1, còn C₀.₅ không khác M1. Các phân tích hậu nghiệm làm yếu thông điệp chính: M1k, tức M1 thêm step index, đạt 0,329 và 0,220 mà không gọi LLM; random gate tái tạo phần lớn lợi ích của cổng tại α = 0,05; điểm LLM bão hòa ở 100 trên 12% run thành công, nên phần lớn ngưỡng nằm ở trần.

## 2. Đánh giá tổng thể và khuyến nghị

**Khuyến nghị: Major revision.** [Ý kiến]

Điểm mạnh:
- Bài báo trung thực về phương pháp ở mức hiếm thấy: tách rõ phân tích tiền định với hậu nghiệm, khai báo độ lệch so với study plan, và ghi đủ threats.
- Phạm vi của guarantee được nói rõ (marginal, per scaffold, một run mỗi task).
- Có control gate để tách hiệu ứng "gọi ít hơn" khỏi hiệu ứng "chọn bước để gọi".
- Chi phí được đo bằng token thật, và per-step score được công bố.
- Bài báo nằm ở giao điểm đang nóng: LLM monitor cho coding agent kèm kiểm soát báo động giả hữu hạn mẫu.

Lý do chưa thể nhận ở dạng hiện tại:
1. Đóng góp được tuyên bố hẹp. Các thành phần đã có tiền lệ, như chính bài báo thừa nhận ở §3.3 và §3.5. Proposition 1 là hệ quả trực tiếp của split conformal.
2. Lợi ích của cổng M1, vốn là cơ chế được nêu trong tiêu đề, bị chính các control hậu nghiệm giải thích một phần lớn (E2).
3. So sánh chính L/C với M1 bị gây nhiễu bởi thông tin "đồng hồ": prompt cho LLM biết số bước, còn M1 bị cố ý tước thông tin này (E1).
4. Giả thuyết giải thích trung tâm (score ceiling) chưa được kiểm, dù có thể kiểm với chi phí thấp (E3).
5. Phần related work thiếu các mảng mà reviewer SE và reviewer monitoring sẽ hỏi ngay (E4).
6. Danh mục tham khảo chưa ở trạng thái nộp được (E5).

Nếu sửa E1–E5, tôi thấy bài có khả năng thực tế ở EMSE hoặc TOSEM dưới dạng một nghiên cứu thực nghiệm có kết quả "qualified". Ở TSE, mức novelty kỹ thuật hiện tại có lẽ không đủ. [Ý kiến]

---

## 3. Các phát hiện

### E1: Major. So sánh L/C với M1 không cùng thông tin: LLM thấy "đồng hồ", M1 bị cố ý tước đồng hồ
- **Vị trí:** §5.1 `main/05a-tier1.md:16`; §5.2 `main/05b-tier2-cascade.md:5`; prompt S4 `supplement/04-s4-prompt.md:28`; §6.3 `main/06-setup.md:28`; Table 6 `main/07-results.md:69-79`.
- **Trích dẫn:** "the step index $k$ is not a feature … any quantity that grows with $k$ acts as a clock that separates the two populations without recognising a change" (05a:16). Prompt S4 lại kết thúc bằng: "The agent has completed 1 step(s). Probability (0-100) …" (S4:28).
- **Vấn đề [Đã kiểm]:**
  - M1 được thiết kế để không dùng k vì k là "clock" (F⁺ dài hơn S, median 34 so với 25 bước).
  - LLM monitor thì nhận cả số bước tường minh lẫn toàn bộ prefix, mà độ dài prefix cũng là một đồng hồ.
  - Các contrast tiền định L − M1 và C₀.₅ − M1 vì vậy trộn hai thứ: hiệu ứng "LLM đọc nội dung" và hiệu ứng "được biết thời gian".
  - Detector rẻ có cùng thông tin là M1k, nhưng M1k chỉ là comparator hậu nghiệm. So với M1k: L đạt 0,327 so với 0,329 tại α = 0,1 và 0,140 so với 0,220 tại α = 0,05; C₀.₅ đạt 0,370 so với 0,329 (chênh +0,041, chưa kiểm định) và 0,212 so với 0,220.
  - §5.2 không nói rằng prompt chứa số bước. Người đọc chỉ thấy điều này nếu mở S4.
- **Vì sao quan trọng:** Abstract, phần mở đầu và đóng góp 1–2 đều mở bằng chênh lệch so với M1. Nếu đối chứng công bằng là M1k, phần giá trị tăng thêm của LLM tại α = 0,1 còn khoảng 0,04 (chưa kiểm định), và tại α = 0,05 là âm. Đây là câu hỏi đầu tiên một reviewer sẽ đặt ra.
- **Cách sửa:**
  - (a) Nói rõ trong §5.2 rằng LLM thấy k và độ dài prefix.
  - (b) Đưa M1k và B0 vào abstract và phần mở đầu như đối chứng rẻ mạnh nhất, ngang hàng với M1.
  - (c) Thêm một biến thể prompt bỏ dòng "completed k step(s)". Chi phí ước tính từ số đo của chính bài báo: 8,86 USD cho một lượt chấm đầy đủ. Biến thể này vẫn không loại được đồng hồ ngầm qua độ dài prefix, nên cần thêm (d).
  - (d) Thêm một phân tích đồng hồ: phân tầng theo độ dài run, hoặc so sánh tại cùng vị trí bước.
  - (e) Dùng bằng chứng về độ trễ đang có (detected within 3 steps: 0,080 cho L so với 0,014 cho M1, ở `main/07-results.md:51`) làm lập luận rằng LLM phản ứng với onset chứ không chỉ với thời gian. Bằng chứng này hiện chưa được khai thác cho mục đích đó.

### E2: Major. Đóng góp được tuyên bố (cổng M1) mạnh hơn bằng chứng; kết quả đã xác nhận còn hẹp
- **Vị trí:** Tiêu đề; đóng góp 2 `main/01-introduction.md:22`; §6.3 `main/06-setup.md:30`; §7.6 `main/07-results.md:81,87`; §8.2 `main/08-discussion.md:11`.
- **Trích dẫn:** "At $\alpha = 0.05$, most of the difference between L (0.140) and $C_{0.5}$ (0.212) is therefore also obtained by querying a random quarter of the steps" (07-results:81).
- **Vấn đề [Đã kiểm]:**
  - Tại α = 0,05, C₀.₅ không khác M1 (p_Holm = 0,23), và random gate đạt 0,194 so với 0,212.
  - Tại α = 0,1, C₀.₅ − random gate = 0,033 (chưa kiểm định). Phần chênh này đến chủ yếu từ OpenHands; trên Terminus2 và mini-SWE-agent, M1 gate xấp xỉ random gate.
  - γ* = 0,5 không thỏa precondition của Proposition 1. Quy tắc chọn γ áp dụng không dùng pilot cho ra γ = 2.
  - Ứng viên tốt nhất (C₀.₅+L2) và tầng một tốt nhất (M1k) đều là hậu nghiệm.
  - Kết quả đã xác nhận còn lại là: tại α = 0,1, L và C₀.₅ vượt M1 và B0. Như E1 đã chỉ ra, kết quả này cũng không chắc chắn.
- **Vì sao quan trọng [Ý kiến]:** Với một tạp chí SE hàng đầu, người đọc cần một take-away bền vững. Hiện cả tiêu đề lẫn đóng góp 2 đặt cơ chế cổng làm trung tâm, trong khi chính bài báo cho thấy cơ chế này chưa được xác nhận.
- **Cách sửa:**
  - (a) Định vị lại bài báo quanh phát hiện bền nhất và mới nhất. Đó là: dưới calibration trên run-max, verbalized integer score của LLM bão hòa và làm ngưỡng conformal gần như suy biến ở α nhỏ (cần E3 để thành kết quả thay vì giả thuyết).
  - (b) Hoặc làm một replication xác nhận với thiết kế tiền định: tầng một là M1k, có random gate làm đối chứng, γ cố định trên training folds. Có thể dùng một tập độc lập. Ví dụ, theo abstract arXiv 2607.09510 mà tôi đã mở, Failure as a Process có 1.794 trajectory gán nhãn thủ công trên OpenHands, MiniSWE và Terminus2, trùng ba trong bốn scaffold. Nếu dữ liệu này được công bố, đó là ứng viên tự nhiên cho external validation với nhãn onset khác định nghĩa.
  - (c) Hạ đóng góp 2 thành "evaluation of" thay vì đề xuất một monitor.

### E3: Major. Giả thuyết score ceiling, trục giải thích của bài báo, chưa được kiểm dù chi phí kiểm thấp
- **Vị trí:** §8.1 `main/08-discussion.md:7`; đóng góp 1 `main/01-introduction.md:21`; Kết luận `main/10-conclusion.md:7`.
- **Trích dẫn:** "A continuous score, for example the expected value of the first output token's distribution, would separate the two explanations; we have not run it."
- **Vấn đề:**
  - Đóng góp 1 gắn power ở α nhỏ với thang điểm bão hòa, nhưng bằng chứng chỉ là tương quan mô tả giữa các biến thể hậu nghiệm.
  - Một lượt chấm đầy đủ tốn 8,86 USD [Đã kiểm: `main/06-setup.md:40`]. Phép kiểm có thể làm bằng điểm liên tục (G-Eval-style expected value, nếu API trả logprobs), bằng trung bình nhiều mẫu, hoặc bằng một LLM thứ hai.
  - Ràng buộc ngân sách hoặc chính sách của tác giả nằm ngoài những gì reviewer nhận được. Vì vậy, đây là nhận định thuần biên tập.
- **Vì sao quan trọng [Ý kiến]:** Đây là phép thử có giá trị nhất mà bài báo có thể thêm vào. Nó biến một giả thuyết thành một kết quả có thể tổng quát hóa cho mọi LLM monitor dùng verbalized score, đúng loại phát hiện mà người đọc TOSEM/EMSE sẽ trích dẫn.
- **Cách sửa:** Chạy một biến thể điểm liên tục, hoặc ít nhất một LLM thứ hai, trên toàn bộ hoặc một tập con được chọn trước. Báo cáo tỷ lệ run S chạm trần, số ô ngưỡng nằm ở trần, và detection tại α = 0,05. Nếu không chạy được, ghi rõ trong đóng góp 1 rằng mối liên hệ chỉ là giả thuyết.

### E4: Major. Related work thiếu các mảng gần nhất; định vị SE yếu
- **Vị trí:** §2.3 `main/02-background.md:17`; §3 `main/03-related-work.md:3-39`; S1.
- **Trích dẫn:** "no prior work evaluates an LLM prefix monitor on coding-agent trajectories under a finite-sample false-alarm guarantee, and none evaluates a cheap-detector → LLM escalation with a cost–detection trade-off" (03:25).
- **Vấn đề [Đã kiểm qua trang arXiv/ICLR mở trong phiên này, xem mục 4]:**
  - (i) Đã có cascade LLM-judge có guarantee hữu hạn mẫu là Trust or Escalate (ICLR 2025). Tên "Calibrated Escalation" gần như trùng khái niệm, nhưng bài báo không trích.
  - (ii) Văn liệu AI-control về monitor từng bước cho agent nhiều bước với audit budget, thực chất là ngân sách FPR, không xuất hiện ở main. Gồm Ctrl-Z, Retrying vs Resampling, Kale et al. Riêng Hua et al. (cheap → expensive monitor dưới ngân sách, setting code review) chỉ có ở S1 dưới dạng placeholder.
  - (iii) Văn liệu SE thực nghiệm về trajectory của SE agent gần như vắng mặt: Bouzenia & Pradel (ASE 2025), Chen et al. 2025, Majgaonkar et al. 2025, Mehtiyev & Assunção 2026. EsfandyariDoulabi et al. 2026 có trong `refs.bib` (khóa `esfandyaridoulabi2026disentangling`) nhưng không được trích. Bài này trực tiếp liên quan đến lập luận về "clock" và độ khó của task.
  - (iv) LLM-as-a-judge trong SE (Wang et al. 2025; Crupi et al. 2025) và phương pháp luận về điểm của judge (G-Eval; Xiong et al.) chưa được trích. G-Eval chính là "continuous score" mà §8.1 đề xuất như hướng tương lai.
  - (v) Advani 2026 báo cáo detector TF-IDF vượt LLM judge khi làm monitor, củng cố phát hiện về M1k.
  - (vi) ToolChain-CRC (2026) là conformal risk control ở mức trajectory kèm anytime alarm cho tool-using agent.
- **Vì sao quan trọng:**
  - Tuyên bố "first/none" được giới hạn bằng "in the works we surveyed". Dù vậy, (i), (ii) và (vi) nằm trong đúng không gian "calibrated/budgeted monitor + escalation". Reviewer sẽ coi việc thiếu chúng là lỗ hổng định vị.
  - Gần như toàn bộ công trình gần nhất là preprint arXiv năm 2026 chưa qua bình duyệt [Đã kiểm: bib]. Reviewer SE sẽ muốn thấy bài báo neo vào văn liệu SE đã qua bình duyệt.
- **Cách sửa:** Bổ sung các công trình trên (mục 4) và nêu rõ khác biệt. Ví dụ, Trust or Escalate quyết định theo từng instance với guarantee về agreement, còn bài báo này kiểm soát false alarm tuần tự ở mức run. Giữ cách diễn đạt "first" có ngày và phạm vi như §3.5 đang làm. Dùng phần dư 2 trang so với giới hạn 15 trang.

### E5: Major (trình bày). Danh mục tham khảo trong PDF chưa nộp được
- **Vị trí:** PDF tr. 11–13; `manuscript/refs.bib`, các dòng 56, 158, 225, 252, 275, 287, 299, 326, 360, 397, 432.
- **Trích dẫn (PDF):** [7] "… 2024, bài viết dựa trên v6 (2024-03-09)."; [9] "… bản arXiv 2107.07511v6 mang tiêu đề … số mục, công thức, định lý và chú thích trong bài trích theo bản arXiv này"; [24] "… 2026, tiêu đề và tác giả của v2 (2026-09-27); v1 … không có Qisong He. Bài viết trích cả v1 và v2."
- **Vấn đề [Đã kiểm]:**
  - Ghi chú tiếng Việt trong trường `note` được in ra ở khoảng 11 mục.
  - Trường `eprint` không được style IEEEtran hiển thị, nên khoảng 20 preprint chỉ còn "…, 2026." mà không có arXiv ID hay venue. Ví dụ: [1] Failure as a Process, [2] StopLoss, [13] CodeTracer, [16] Fail-Fast, [27] Dubey, [30] CURA.
  - [33] Terminal-Bench liệt kê khoảng 90 tác giả.
- **Vì sao quan trọng:** Reviewer không tra được các công trình gần nhất, trong khi toàn bộ phần định vị dựa vào chúng. Text không phải tiếng Anh trong references đủ để editor trả bài về trước khi gửi đi bình duyệt.
- **Cách sửa:**
  - Chuyển ghi chú nội bộ sang trường không in (ví dụ `annote`).
  - In arXiv ID bằng `howpublished = {arXiv:2607.09510v1}`, hoặc dùng biblatex/style có hỗ trợ `eprint`.
  - Ghi phiên bản đã đọc bằng tiếng Anh (ví dụ "arXiv:2605.06455v2").
  - Rút gọn danh sách tác giả bằng "et al." theo style của venue.

### E6: Major (biên tập). Phụ thuộc vào một "earlier study" chưa công bố; cần tự đủ và khai báo chồng lấn
- **Vị trí:** `main/01-introduction.md:7`; `main/05a-tier1.md:3,20`; `main/06-setup.md:5,19,24`; S2.
- **Trích dẫn:** "Tier 1 is the detector M1 from our earlier study of the same data […], reused unchanged: the features, the hyperparameter search, the 25 trained models … and their per-step statistics all come from that study."
- **Vấn đề:**
  - Bản thân placeholder citation là open item đã biết. Vấn đề thực chất nằm ở chỗ khác: mọi contrast đều so với M1 và B0, mà M1, B0, bộ lọc dữ liệu, folds, B1–B4 ("none of them exceeded B0"), learning curve và số đo latency đều đến từ một nghiên cứu mà reviewer không đọc được.
  - Test folds đã được mở trong nghiên cứu đó [Đã kiểm: `main/09-threats.md:3`].
  - Nếu venue dùng double-anonymous review, cách viết "our earlier study" làm lộ danh tính.
- **Vì sao quan trọng:** Tạp chí sẽ hỏi về chồng lấn với công trình trước (duplicate publication). Nếu nghiên cứu trước không được công bố, bài này phải tự đủ để reviewer đánh giá được baseline.
- **Cách sửa:**
  - Quyết định trạng thái của nghiên cứu trước. Nếu không công bố riêng: đưa cấu hình M1, bảng B1–B4 và learning curve vào supplement. Nếu công bố: khai báo chồng lấn trong cover letter.
  - Viết self-citation ở ngôi thứ ba nếu venue ẩn danh.

### E7: Minor. Đóng góp 3 không có bằng chứng trong bài này và bị M1k làm yếu
- **Vị trí:** `main/01-introduction.md:23`; bằng chứng duy nhất ở `main/01-introduction.md:7`.
- **Trích dẫn:** "3. Evidence that a cheap feature-based detector saturates on this task (a flat learning curve)."
- **Vấn đề [Đã kiểm]:**
  - Trong cả main lẫn supplement không có learning curve. Bằng chứng chỉ là một câu, "Doubling its training data … added only 0.008", trích từ earlier study.
  - Thêm một feature (k) lại nâng detection từ 0,276 lên 0,329. Như vậy detector bão hòa theo lượng dữ liệu chứ không bão hòa theo thông tin.
- **Cách sửa:** Bỏ khỏi danh sách đóng góp, hoặc đưa curve vào supplement và viết lại thành "more training data did not help; adding the step index did".

### E8: Minor. Tiêu đề chưa chính xác so với kết quả
- **Vị trí:** Tiêu đề (PDF tr. 1); §4.5 `main/04-problem.md:21`; §7.6 `main/07-results.md:91`.
- **Trích dẫn:** "Calibrated Escalation: Gating LLM Monitors with a Cheap Change Detector for Early Failure Detection in Coding-Agent Trajectories"; "The endpoint does not penalise delay".
- **Vấn đề:**
  - (a) Chữ "Early" không phải là endpoint. Premature alarm bị tính là không phát hiện. Tỷ lệ bước còn lại sau một correct alarm là 0,122, so với 0,559 nếu alarm đúng lúc onset [Đã kiểm].
  - (b) "Gating … with a cheap change detector" là thành phần ít được xác nhận nhất (E2).
  - (c) "Calibrated Escalation" trùng khái niệm với Trust or Escalate và Calibrate-Then-Delegate.
- **Cách sửa [Ý kiến]:** Một tiêu đề trung tính hơn, ví dụ "LLM Prefix Monitors for Coding Agents under Conformal False-Alarm Control: Gating, Cost, and the Score Ceiling".

### E9: Minor. Abstract và kết luận bỏ qua hai điều kiện quan trọng
- **Vị trí:** `main/00-abstract.md:3`; `main/10-conclusion.md:3`.
- **Trích dẫn:** Kết luận viết "the bound holds for the whole cascade for any gate level fixed in advance"; abstract viết "with human-labelled onsets".
- **Vấn đề [Đã kiểm]:**
  - Cấu hình C₀.₅ được báo cáo không thỏa điều kiện "fixed in advance", vì γ* được chọn trên pilot trùng với tập đánh giá. Phần mở đầu (dòng 9) có nói điều này, nhưng abstract thì không, và kết luận viết như thể guarantee áp dụng cho cấu hình được báo cáo.
  - τ là định nghĩa vận hành do tác giả đặt, suy ra từ nhãn của dataset. Hệ số κ = 0,73 thuộc về một nhãn khác (`main/06-setup.md:5`).
- **Cách sửa:** Thêm một mệnh đề ở mỗi chỗ, ví dụ "(approximately, since γ was selected on runs overlapping the evaluation)" và "onsets derived from human step labels".

### E10: Minor. Proposition 1 lặp lại Guarantee ở §4.5 và được trình bày như một đóng góp
- **Vị trí:** `main/04-problem.md:23`; `main/05b-tier2-cascade.md:13-15`; đóng góp 2 `main/01-introduction.md:22`.
- **Vấn đề [Đã kiểm]:** Thống kê có cổng $s_k$ chỉ là một $g$ cố định khác. Do đó Proposition 1 là một trường hợp riêng của Guarantee ở §4.5, và chứng minh gần như lặp lại nguyên văn. Gọi đây là "validity argument" trong danh sách đóng góp là nói quá, trong khi §3.3 đã thừa nhận "not a contribution in itself".
- **Cách sửa:** Giữ một phát biểu duy nhất ở §4.5 và đổi §5.3 thành một "Remark" một câu. Phần chỗ trống tiết kiệm được (khoảng 0,3 trang) có thể dành cho E4.

### E11: Minor. Table 1 chọn tiêu chí có lợi; bỏ công trình gần nhất về target
- **Vị trí:** Table 1 `main/03-related-work.md:27-39`.
- **Vấn đề [Đã kiểm]:**
  - Các cột không gồm "target (run outcome vs onset)" và "intervention/live evaluation". Đây là hai trục mà bài báo tự nhấn mạnh ở §3.2.
  - Fail-Fast (restart, theo abstract arXiv 2608.03222), StopLoss, CURA, SWE-PRM và Dubey đều đánh giá hành động sau alarm. Bài này chỉ replay và không mô phỏng việc dừng run (`main/04-problem.md:5`).
  - AgentForesight là công trình online duy nhất cũng alarm theo "earliest decisive error", nhưng chỉ xuất hiện ở Table S1.
- **Cách sửa:** Thêm hai cột trên và đưa AgentForesight vào Table 1. Như vậy so sánh sẽ cân bằng hơn mà không làm mất điểm khác biệt về guarantee.

### E12: Minor. Khả năng hành động cho người đọc SE còn mỏng
- **Vị trí:** §8.3–8.5 `main/08-discussion.md:15-23`; `main/09-threats.md:5`.
- **Vấn đề [Đã kiểm]:**
  - Bài báo không báo cáo alarm precision (PPV) dưới một phân bố run thực tế. 539 run F⁰ bị loại hẳn, nên "alarm rates on them are unknown".
  - Bài báo không ước tính token hay thời gian tiết kiệm được nếu dừng run khi có alarm.
  - Gánh nặng calibration khi triển khai mới chỉ được nhắc lướt: cần ≥ 1/α − 1 task có run thành công cho mỗi scaffold, phải có nhãn success, và phải rescore sau mỗi lần provider cập nhật model.
- **Cách sửa [Ý kiến]:**
  - Chấm thêm các run F⁰. Chi phí ước tính vài USD, dựa trên 8,86 USD cho 92.886 bước.
  - Báo cáo alarms per 100 runs và PPV trên S ∪ F⁺ ∪ F⁰.
  - Thêm một tiểu mục "Implications for harness builders" và các box "Finding n" cho mỗi RQ, theo thông lệ của TOSEM/EMSE.

### E13: Minor. Mật độ ký hiệu và số liệu cao; PFA không được triển khai thành chữ đầy đủ
- **Vị trí:** Toàn bài; `main/04-problem.md:15-17`.
- **Vấn đề [Đã kiểm]:**
  - Có hơn 10 nhãn detector (M1, M1k, B0, L, L2, C_γ, C₀.₅+L2, random gate, periodic gate, C₂, C₈), ba quần thể S/F⁺/F⁰, và hai loại PFA.
  - Nhiều câu chứa 4–6 con số.
  - Tiêu đề mục là "False-alarm probability", nhưng text chuyển thẳng sang "PFA" mà không định nghĩa từ viết tắt.
- **Cách sửa:** Thêm một bảng ký hiệu nhỏ (detector, quần thể, metric) và để bảng mang số liệu, prose chỉ nêu phát hiện. Viết "probability of false alarm (PFA)" ở lần đầu xuất hiện.

### E14: Minor. Dấu vết quy trình nội bộ trong bài; study plan không truy cập được
- **Vị trí:** `main/06-setup.md:28`, `main/07-results.md:65` ("After two independent reviews of a first draft"); `main/06-setup.md:40`, `main/07-results.md:3`, `supplement/02-s2-setup.md:110-111`, `supplement/03-s3-results.md:3` (run ID, commit hash); nhiều chỗ nhắc "study plan" (`main/06-setup.md:19,36`; `main/09-threats.md:3,9`).
- **Vấn đề:**
  - Việc nhắc đến review nội bộ là bất thường trong một bài báo. Run ID và commit hash không có nghĩa với người đọc.
  - Quan trọng hơn: tính tiền định của mọi kết luận xác nhận dựa vào một "study plan" mà reviewer không xem được.
- **Cách sửa:**
  - Viết "post hoc (added after the pre-specified analysis was complete)".
  - Chuyển run ID sang README của artifact.
  - Công bố study plan có dấu thời gian (OSF, hoặc tag/commit trong replication package) và trích dẫn nó.

### E15: Minor. Figure 1 và Table 2
- **Vị trí:** Figure 1 (PDF tr. 8; `main/07-results.md:49`); Table 2 (PDF tr. 5; `main/05a-tier1.md:7-14`).
- **Vấn đề [Đã kiểm trong PDF]:**
  - Các kiểu đường trong Figure 1 (nét đứt giữa các điểm γ ≥ 1, nét liền từ γ* đến L) không được giải thích. Đoạn nét liền từ γ = 0,5 đến γ = 0 gợi ý nội suy qua vùng không có dữ liệu.
  - Caption không nói rằng số lời gọi được tính tại cùng α với mỗi panel.
  - Hai control quan trọng nhất (random gate, periodic gate) và M1k không có trên hình.
  - Chữ trong Table 2 quá nhỏ, khó đọc khi in.
- **Cách sửa:** Chỉ vẽ marker, không nối điểm, hoặc giải thích kiểu đường. Thêm marker cho random gate, periodic gate và M1k. Đặt Table 2 ở cỡ chữ \footnotesize, hoặc cho nó trải rộng một cột đầy đủ.

### E16: Minor. Một số mô tả công trình liên quan cần trích dẫn chính xác đến trang hoặc phiên bản
- **Vị trí:** `main/03-related-work.md:13,17,21`.
- **Vấn đề [Đã kiểm ở mức abstract]:**
  - Abstract của PrefixGuard v2 (arXiv 2605.06455, revised 2026-09-27) chỉ nói về một "nominal 10% FAR budget" và không nhắc đến conformal. Trong khi đó, bản thảo khẳng định v2 "applies split conformal calibration to per-run maxima".
  - Abstract của Dubey (2608.02464) nêu kết quả chính là detector rẻ (ESN + CUSUM, phát hiện 0,71 ở false-alarm budget 5%). Bản thảo chỉ trích phần mô phỏng escalation.
  - Abstract của Failure as a Process không mô tả thí nghiệm prefix monitor. Bản thảo có trích đến tr. 4, và cách đó là đúng.
  - Tôi không đọc toàn văn, nên không khẳng định các mô tả này sai.
- **Cách sửa:** Thêm số trang hoặc mục (pinpoint) cho các tuyên bố về PrefixGuard v2 và Dubey, như đã làm cho Failure as a Process. Cân nhắc nêu kết quả chính của Dubey kèm cảnh báo rằng các con số không so sánh trực tiếp được.

### E17: Nit. Sắp chữ và nhất quán
- `t_err`/`t_lock` hiện ra với dấu gạch dưới literal trong PDF tr. 3 (`main/03-related-work.md:7,13`). Nên viết $t_{\mathrm{err}}$.
- α lúc đứng (Unicode), lúc nghiêng (math), ví dụ `main/01-introduction.md:7` so với dòng 15.
- "Tier 2" và "tier 2" không thống nhất (`main/06-setup.md:5` so với `main/02-background.md:17`).
- `main/07-results.md:39` ghi 0,1005 [0,082, 0,120], còn Table 4 ghi 0,100.
- "0.0023 USD" cho mỗi run F⁺ (`main/08-discussion.md:15`) không có trong bảng nào. Table 4 chỉ có cột USD / S run.
- S3.6 viết cứng "Table 4 of the main text" (`supplement/03-s3-results.md:81`).

---

## 4. Công trình liên quan còn thiếu

Trạng thái kiểm chứng: "đã mở" nghĩa là tôi đã mở trang arXiv/ICLR/blog trong phiên này và đọc metadata cùng abstract. "Theo trí nhớ" nghĩa là tôi không mở trong phiên này, nên ID cần được tra lại. Theo CLAUDE.md §1, tác giả cần tự tra mọi mục trước khi đưa vào bản thảo.

**A. Cascade hoặc escalation có hiệu chỉnh hoặc ngân sách (gần nhất với đóng góp 2)**
1. Jung, Brahman, Choi. "Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement." ICLR 2025 (oral). https://arxiv.org/abs/2407.18370 (đã mở trang ICLR/arXiv qua kết quả tìm kiếm). Đây là cascade judge rẻ → judge mạnh với ngưỡng được hiệu chỉnh bằng fixed-sequence testing, cho guarantee hữu hạn mẫu. Rất gần về tên gọi và tinh thần; cần phân biệt (quyết định theo từng instance, guarantee về agreement, so với false alarm tuần tự ở mức run).
2. Hua et al. "Combining Cost-Constrained Runtime Monitors for AI Safety." arXiv 2507.15886 (đã mở). Kết hợp nhiều runtime monitor dưới ngân sách trung bình, quyết định khi nào gọi monitor nào bằng Neyman–Pearson, đánh giá trên setting code review. Hiện chỉ có ở S1 dưới dạng placeholder; nên đưa vào §3.4 của main.
3. Lucassen, Kaufman. "Retrying vs Resampling in AI Control." arXiv 2605.26047 (đã mở). Monitor từng bước cho agent bash. Two-stage resampling (lấy 1 mẫu, chỉ lấy thêm khi bước đáng ngờ) phục hồi phần lớn lợi ích với khoảng 10% số mẫu thêm. Đây vừa là một escalation nội-monitor, vừa là tiền lệ cho hướng "repeated scores" mà kết luận đề xuất.
4. Bhatt et al. "Ctrl-Z: Controlling AI Agents via Resampling." arXiv 2504.10374. ID khớp với kết quả tìm kiếm; tôi chỉ đọc tóm tắt bên thứ ba. Monitor LLM yếu chấm từng hành động của agent nhiều bước (BashBench), audit dưới ngân sách. Đây là tiền lệ về monitor online kèm ngân sách FPR.
5. Kale et al. "Reliable Weak-to-Strong Monitoring of LLM Agents." arXiv 2508.19461 (đã mở). Đề xuất scaffolding "hybrid hierarchical-sequential" cho monitor trajectory, và báo cáo TPR ở FPR 0,01.

**B. Kiểm soát rủi ro hoặc báo động giả có guarantee cho agent**
6. Opoku, Banahene. "ToolChain-CRC: Conformal Risk Control for Agentic AI Under Retrieval and Tool-Use Drift." arXiv 2606.18467 (đã mở). Kiểm soát rủi ro ở mức trajectory dưới giả định exchangeability, kèm anytime alarm có thể dừng run. Cần đối chiếu với tuyên bố ở §3.3 rằng guarantee chỉ gắn với detector không dùng LLM hoặc với verifier ngoài coding.

**C. Văn liệu SE về trajectory của SE agent (định vị cho venue SE)**
7. Bouzenia, Pradel. "Understanding Software Engineering Agents: A Study of Thought-Action-Result Trajectories." ASE 2025. https://arxiv.org/abs/2506.18824 (đã mở). Nhận diện anti-pattern phân biệt run thành công với run thất bại, và gợi ý "automated anti-pattern detection". Đây là động cơ SE trực tiếp cho các feature của M1.
8. Chen, Ma, Jiang. "Unveiling Pitfalls: Understanding Why AI-driven Code Agents Fail at GitHub Issue Resolution." arXiv 2503.12374 (qua kết quả tìm kiếm). Phân tích 3.977 trajectory của 8 agent trên SWE-bench.
9. Majgaonkar et al. "Understanding Code Agent Behaviour: An Empirical Study of Success and Failure Trajectories." arXiv 2511.00197 (qua kết quả tìm kiếm). Ghi nhận trajectory thất bại dài hơn và có phương sai cao hơn, liên quan trực tiếp đến lập luận "clock".
10. Mehtiyev, Assunção. "Beyond Resolution Rates: Behavioral Drivers of Coding Agent Success and Failure." arXiv 2604.02547 (đã mở). Quan hệ "trajectory dài hơn → thất bại" đảo chiều khi kiểm soát độ khó của task. Điều này quan trọng cho cách diễn giải B0 và M1k.
11. EsfandyariDoulabi et al. "Disentangling Task Difficulty from Run-Level Failure in Agent Failure Prediction." arXiv 2610.05572 (đã mở; **đã có trong refs.bib nhưng không được trích**). Chỉ ra rằng predictor có AUROC cao có thể chỉ đang nhận ra task khó. Điều này liên quan đến việc mọi metric ở đây được gộp qua task.

**D. LLM-as-a-judge trong SE và phương pháp luận về điểm của judge**
12. Wang et al. "Can LLMs Replace Human Evaluators? An Empirical Study of LLM-as-a-Judge in Software Engineering." arXiv 2502.06193 (qua kết quả tìm kiếm; venue chưa xác nhận).
13. Crupi et al. "On the Effectiveness of LLM-as-a-judge for Code Generation and Summarization." arXiv 2507.16587 (qua kết quả tìm kiếm; venue chưa xác nhận). Báo cáo judge thường đánh giá sai tính đúng của code.
14. Liu et al. "G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment." EMNLP 2023, arXiv 2303.16634 (theo trí nhớ). Điểm kỳ vọng có trọng số theo xác suất token, đúng phép thử mà §8.1 đề xuất.
15. Xiong et al. "Can LLMs Express Their Uncertainty? An Empirical Evaluation of Confidence Elicitation in LLMs." ICLR 2024, arXiv 2306.13063 (theo trí nhớ). Verbalized confidence quá tự tin và dồn về các giá trị cao, hỗ trợ trực tiếp cho phát hiện score ceiling.
16. Apollo Research. "Evaluating LLM Calibration for Coding-Agent Monitoring." Blog, 2026-07-07 (đã mở). https://www.apolloresearch.ai/monitoring/evaluating-llm-calibration-for-coding-agent-monitoring. Đây là grey literature, nhưng ghi nhận rằng điểm nguyên (integer) giới hạn ranh giới quyết định và lấy trung bình nhiều judge cho điểm phân số.

**E. Detector nhẹ so với LLM judge**
17. Advani. "From Confident Closing to Silent Failure: Characterizing False Success in LLM Agents." arXiv 2606.09863, FAGEN@ICML 2026 (đã mở). LLM judge không vượt AUROC 0,65 trên tau2-bench, trong khi detector TF-IDF đạt 0,83–0,95 với latency thấp hơn khoảng 3.300 lần. Điều này củng cố phát hiện rằng M1k ngang L.

**F. Tham khảo thêm cho bối cảnh (tùy chỗ trống)**
18. Baker et al. "Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation." arXiv 2503.11926 (theo trí nhớ). Một LLM monitor đọc trajectory của agentic coding để phát hiện reward hacking.
19. Greenblatt et al. "AI Control: Improving Safety Despite Intentional Subversion." ICML 2024, arXiv 2312.06942 (theo trí nhớ). Nguồn gốc của khung trusted monitoring kèm audit budget.

---

## 5. Điều gì nâng cơ hội ở tạp chí SE hàng đầu nhất [Ý kiến]

Theo thứ tự lợi ích trên chi phí:
1. Chạy phép kiểm điểm liên tục hoặc LLM thứ hai (E3) và định vị lại bài báo quanh phát hiện score ceiling dưới calibration run-max (E2a). Đổi tiêu đề theo hướng đó (E8).
2. Xử lý confound đồng hồ (E1). Đưa M1k và B0 lên ngang M1 trong abstract.
3. Bổ sung văn liệu (E4) và sửa danh mục tham khảo (E5). Đây là điều kiện tối thiểu để vượt qua vòng desk review.
4. Làm bài báo tự đủ so với earlier study, và công bố study plan có dấu thời gian (E6, E14).
5. Thêm góc nhìn cho practitioner: PPV có F⁰, gánh nặng calibration, các box "Finding" (E12).

Về venue: dạng "empirical evaluation with qualified/negative results" phù hợp với EMSE, hoặc TOSEM nếu thêm E3. Ở TSE, mức novelty kỹ thuật hiện tại (Proposition hiển nhiên, các thành phần đã có tiền lệ) có lẽ sẽ là trở ngại.
