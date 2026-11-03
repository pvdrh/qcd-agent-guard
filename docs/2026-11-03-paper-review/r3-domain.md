# Báo cáo phản biện R3 — chuyên gia lĩnh vực (LLM coding agent và agent harness)

Bản thảo: "Calibrated Escalation: Gating LLM Monitors with a Cheap Change Detector for Early Failure Detection in Coding-Agent Trajectories" (`manuscript/build/en-short-main.pdf`, 13 trang; tài liệu bổ sung `en-short-supplement.pdf`, 10 trang). Đã đọc toàn bộ nguồn Markdown `manuscript/en-short/main/*.md` và `manuscript/en-short/supplement/*.md`, đối chiếu với bản PDF (trang 1–4 và 8–9; nội dung khớp với nguồn). Số dòng ghi theo `file.md:dòng`. Mỗi đoạn văn trong file Markdown nằm trên một dòng, nên một số dòng ứng với cả một đoạn.

Quy ước: **[Đã kiểm chứng]** là fact tôi đã đối chiếu với bản thảo hoặc nguồn web (có link ở cuối). **[Suy ra]** là phép tính tôi tự làm từ số liệu trong bản thảo. **[Ý kiến]** là đánh giá chủ quan của người phản biện.

---

## 1. Tóm tắt bài báo

Bài báo đánh giá các bộ giám sát (monitor) online cho trajectory của coding agent. Ràng buộc là xác suất có ít nhất một false alarm trên một run thành công phải ≤ α. Ràng buộc này được bảo đảm bằng split-conformal calibration trên giá trị lớn nhất của thống kê trong run, tính riêng cho từng scaffold, và chỉ đúng theo nghĩa marginal. Các detector được so sánh:
- M1: GBDT trên 49 feature thủ công, cộng CUSUM; tái sử dụng từ nghiên cứu trước.
- B0: bộ đếm bước.
- L: DeepSeek-V4.1-Flash (`deepseek-flash`) chấm mỗi prefix một số nguyên 0–100.
- L2: min của hai điểm liên tiếp.
- C_γ: chỉ gọi LLM khi CUSUM của M1 vượt γ.

Dữ liệu là 2.226 run (S và F⁺) của CodeTraceBench thuộc bốn scaffold. Onset τ là bước đầu tiên được nhóm tác giả dataset gán nhãn `incorrect`. Kết quả ở α = 0,1:

| Detector | Detection | Ghi chú |
|---|---|---|
| L | 0,327 | |
| M1 | 0,276 | |
| C_0.5 | 0,370 | dùng 26% số lời gọi của L trên run S |

Ở α = 0,05, L thua M1. Các phân tích post hoc làm yếu thông điệp chính:
- M1k (M1 thêm feature chỉ số bước) đạt 0,329 và 0,220 mà không gọi LLM.
- Ở α = 0,05, một random gate cùng ngân sách lời gọi tái tạo phần lớn lợi ích của C_0.5 so với L.
- Thang điểm LLM bão hòa: 12% run S có bước đạt 100, nên phần lớn ngưỡng nằm ở trần.

## 2. Đánh giá tổng thể

**Điểm mạnh [Ý kiến].**
- Bài viết trung thực và cẩn thận hiếm thấy: nêu rõ các sai lệch so với study plan, γ* chọn trên pilot chồng lấn, các comparator post hoc và chỗ mô hình chi phí ước thấp 19%.
- Bảo đảm thống kê được phát biểu đúng mức (marginal, theo scaffold) và không bị thổi phồng.
- Việc công bố điểm LLM cho từng bước có giá trị tái sử dụng thật.
- Phát hiện "bão hòa thang điểm làm ngưỡng conformal nằm ở trần" là một bài học thực tiễn có ích cho người xây harness.

**Điểm yếu chính, nhìn từ lĩnh vực [Ý kiến].**
1. Tập F⁺ gần như toàn là task kiểu Terminal-Bench (91%), trong khi khung bài là "coding agent" với hidden tests và patch.
2. LLM được cho biết số bước trong prompt. Đây chính là "đồng hồ" mà bài loại khỏi M1, và M1k (có đồng hồ) đã ngang L.
3. Chỉ có một LLM và một prompt dạng xác suất nói ra (verbalized probability). Dạng prompt này được biết là cho thang thô và quá tự tin. Các biến thể hiển nhiên chưa được thử, kể cả những biến thể tính được miễn phí từ điểm đã có.
4. Không có phân tích lỗi định tính.
5. Chưa loại trừ khả năng nhiều detection xảy ra ở bước cuối (submit hoặc bỏ cuộc), khi đó không còn là phát hiện "sớm".
6. Các khuyến nghị triển khai chưa có bằng chứng, gồm "hành động chi phí thấp thay vì dừng" và "hiệu chỉnh lại theo scaffold".
7. Lập luận chi phí yếu, vì L chỉ tốn khoảng 0,002 USD mỗi run.

Phần lớn các bổ sung cần thiết rẻ hoặc miễn phí với dữ liệu đã công bố.

**Khuyến nghị: Major revision.**

---

## 3. Các phát hiện

### D1 — Major — Thành phần task: kết quả chủ yếu đo trên task Terminal-Bench, không phải sửa mã kiểu SWE-bench

**Vị trí.** §1, §6.1, Bảng S3: `01-introduction.md:3`, `06-setup.md:5`, `supplement/02-s2-setup.md:64-65`.

**Trích dẫn.**
- "the failure becomes visible only when hidden tests fail or a reviewer reads the patch"
- Bảng S3: "SWE | — | 459 (335) | 90 (71) | …" và "TB | — | 755 (167) | 922 (200) | …"

**Vấn đề.**
- [Suy ra] 922/1.012 = 91% run F⁺ và 76.884/92.886 = 83% số bước thuộc task kiểu Terminal-Bench (TB). Tập SWE chỉ có 90 run F⁺ trên 71 task.
- Detection gộp, endpoint chính, vì vậy gần như là detection trên task CLI. Phần mở đầu, prompt ("solve a software engineering task", các ví dụ "editing the wrong file or function", "ignoring a failing test") và feature của M1 (ruff trên `.py`, test framework) lại hướng về sửa mã.
- OpenHands và mini-SWE-agent trộn cả hai họ task. Ngưỡng hiệu chỉnh theo scaffold vì thế là marginal trên tỷ lệ trộn SWE/TB của dataset.
- Run TB dài hơn, nên giá trị lớn nhất trên run TB có khả năng cao hơn [Ý kiến]. Khi đó PFA trên một tập triển khai chỉ có task SWE có thể khác hẳn.

**Vì sao quan trọng.** Khả năng khái quát mà tiêu đề và mở đầu ngụ ý ("coding-agent trajectories") vượt quá dữ liệu. Người đọc làm harness cho tác vụ sửa repo không biết kết quả có áp dụng cho mình không.

**Cách sửa.**
- Báo cáo detection, premature, PFA và số lời gọi theo họ task (SWE, TB), cả gộp lẫn trong từng scaffold.
- Thêm một phân tích độ nhạy với hiệu chỉnh theo scaffold × họ task.
- Hoặc thu hẹp khung bài (tiêu đề, abstract, §1) về "terminal and repository tasks, predominantly CLI", và nói rõ tỷ lệ 91% ngay trong §6.1 của bài chính.

### D2 — Major — "Đồng hồ" trong tier LLM: prompt cho LLM biết số bước, còn M1 bị tước chỉ số bước

**Vị trí.** §5.1, §5.2, S4, §7.6: `05a-tier1.md:16`, `supplement/04-s4-prompt.md:28`, `07-results.md:81`.

**Trích dẫn.**
- "any quantity that grows with k acts as a clock that separates the two populations without recognising a change"
- Prompt: "The agent has completed 1 step(s). Probability (0-100) that a decisive mistake has already happened?"

**Vấn đề.**
- [Đã kiểm chứng] Câu hỏi cuối của prompt ghi rõ số bước k. Ngoài ra, LLM còn thấy toàn bộ prefix, nên độ dài là thông tin hiển nhiên với nó.
- Bài cố ý loại k khỏi M1 với lý do "đồng hồ". M1k, tức M1 có thêm k, đạt 0,329 ở α = 0,1, ngang L (0,327). Dưới ngưỡng oracle ở β = 0,05, M1k còn vượt L (0,255 so với 0,220; Bảng S8).
- Như vậy, so sánh RQ1 "L − M1" thực chất là so một detector biết đồng hồ với một detector bị bịt đồng hồ.
- Với gate, M1 gate mở nhiều hơn trên F⁺ (18,6 so với 9,8 lời gọi của random gate). Một phần chênh lệch này có thể do vị trí bước muộn chứ không do "bằng chứng tích lũy" [Ý kiến].

**Vì sao quan trọng.** Kết luận "LLM monitor phát hiện tốt hơn cheap detector" (RQ1, đóng góp 1) không tách được hiểu nội dung với độ dài. Đây là confound mà chính bài đã nêu.

**Cách sửa.**
- Đưa M1k làm comparator rẻ chính, hoặc ít nhất đặt M1k cạnh M1 trong Bảng 4.
- Phân tích theo độ dài: tỷ lệ run S có điểm 100 theo T; detection phân tầng theo T hoặc so khớp theo độ dài.
- Thêm một time gate cùng ngân sách (chỉ mở sau bước k₀, hoặc dùng B0 làm gate) làm control bên cạnh random gate và periodic gate. Tính được miễn phí từ điểm đã có.
- Ablation bỏ câu "has completed k step(s)" trên một mẫu con phân tầng.

### D3 — Major — Detection có thể dồn về bước cuối (submit hoặc bỏ cuộc): khó gọi là "early"

**Vị trí.** §4.5, §5.2, §7.6, S4: `04-problem.md:21`, `supplement/04-s4-prompt.md:8`, `07-results.md:91`.

**Trích dẫn.**
- "The endpoint does not penalise delay: any alarm between τ and T counts as a detection."
- Prompt: "…or giving up or submitting without a working fix."

**Vấn đề.**
- Prompt coi "submitting without a working fix" là decisive mistake. Bước cuối của nhiều run thất bại thường chứa lệnh submit, thông báo hết giới hạn bước hoặc thời gian, hoặc lời agent tự thừa nhận không làm được.
- Một alarm ở bước T vẫn được tính là detection. Khi đó monitor đọc gần như kết quả, chứ không phát hiện sớm.
- [Suy ra] Trong các run được phát hiện, phần bước còn lại trung bình chỉ khoảng 0,122/0,370 ≈ 0,33 với C_0.5 và 0,103/0,327 ≈ 0,31 với L. Phân phối của a so với T chưa được báo cáo.
- Bài cũng không cho biết có bao nhiêu alarm trên run S rơi vào bước submit.

**Vì sao quan trọng.** Tiêu đề hứa "Early Failure Detection". Nếu một phần đáng kể detection nằm ở 1–2 bước cuối, giá trị can thiệp (tiết kiệm token, sửa hướng) thấp hơn nhiều so với con số detection cho thấy. Riêng alarm "chặn submit để kiểm tra lại" vẫn có ích, và nên tách riêng thành một loại.

**Cách sửa.**
- Báo cáo phân phối T − a.
- Báo cáo detection khi chỉ tính alarm ở a ≤ T − 1 và a ≤ T − 3.
- Báo cáo tỷ lệ detection và alarm trên S xảy ra ở bước submit hoặc kết thúc.
- Cân nhắc đổi "Early" trong tiêu đề (xem D17).

### D4 — Major — Một LLM, một prompt "verbalized probability": thiếu các biến thể hiển nhiên mà một reviewer lĩnh vực sẽ đòi

**Vị trí.** §5.2, §8.1, §9: `05b-tier2-cascade.md:3-7`, `08-discussion.md:7`, `09-threats.md:7`.

**Trích dẫn.**
- "A continuous score, for example the expected value of the first output token's distribution, would separate the two explanations; we have not run it."
- "We test one LLM with one prompt written once"

**Vấn đề.**
- Cơ chế trung tâm của §8.1 (bão hòa thang điểm) vẫn chỉ là giả thuyết. Các thiết kế thay thế chuẩn trong lĩnh vực đều chưa được thử:
  - (a) Điểm liên tục từ logprob.
  - (b) Lấy mẫu lặp và lấy trung bình. Đây là cách chuẩn trong tài liệu về confidence elicitation (Xiong et al., ICLR 2024 [Đã kiểm chứng tồn tại], báo cáo verbalized confidence quá tự tin). Giới AI-control cũng dùng cách này để làm mịn điểm monitor [Ý kiến, theo hiểu biết của tôi].
  - (c) Tích lũy điểm LLM bằng CUSUM hoặc EWMA thay cho quy tắc Shewhart "max của điểm đơn bước". Đây là thiết kế nhất quán với chính khung QCD của bài. L2 thực chất là một run rule. CUSUM/EWMA trên p_k tính được miễn phí từ điểm đã công bố.
  - (d) Ngữ cảnh cửa sổ (StopLoss chỉ đọc 3 cặp action–observation gần nhất) so với toàn bộ prefix. Prefix trung bình khoảng 11,8 nghìn token [Suy ra: (1,055 tỷ + 37,6 triệu)/92.825], và rất dài ở run dài.
  - (e) Judge có reasoning.
  - (f) Một họ mô hình thứ hai, mạnh hơn hoặc khác nhà cung cấp.
- Toàn bộ lần chấm chỉ tốn 8,86 USD. Một LLM thứ hai trên mẫu con phân tầng (ví dụ 300 run) là khả thi.

**Vì sao quan trọng.** Với độc giả TOSEM/TSE, câu hỏi "kết luận là về LLM monitor nói chung hay về DeepSeek-Flash với prompt này" là câu hỏi đầu tiên. Hiện tại, kết luận về power ở α nhỏ có thể chỉ là hệ quả của định dạng đầu ra.

**Cách sửa.**
- Tối thiểu: (c) từ dữ liệu sẵn có, cộng với (a) hoặc (b) và (f) trên một mẫu con, cùng thủ tục hiệu chỉnh.
- Báo cáo histogram điểm trên S và F⁺ (bao nhiêu giá trị phân biệt, tần suất 0/50/90/100).

### D5 — Major — Thiếu phân tích lỗi định tính (false alarm, missed, premature)

**Vị trí.** §7.4, §8.1, §9: `07-results.md:57`, `08-discussion.md:7`, `09-threats.md:5`.

**Trích dẫn.**
- "the model may be confident that some successful runs have failed, which no change of scale would fix"
- "on successful runs with no step labelled `incorrect`, the run-level PFA was 0.063 for C_0.5"

**Vấn đề.**
- Bài không đưa ví dụ nào về run S đạt 100, run F⁺ bị bỏ sót hay alarm premature.
- Con số 0,063 trên run S không có nhãn `incorrect`, so với run-level PFA chung 0,100, gợi ý [Suy ra] alarm tập trung vào run S có lỗi được gán nhãn rồi được sửa. Khi đó các alarm này đúng theo định nghĩa của prompt ("unless the agent later notices and repairs it").
- Kiểm tra trực tiếp các run S đạt 100 sẽ phân biệt được hai giả thuyết của §8.1 tốt hơn ba quan sát gián tiếp hiện có:
  - lỗi thật đã sửa,
  - test lỏng nên run "thành công" với patch sai,
  - agent nói "không làm được" nhưng vẫn qua test,
  - LLM sai.

**Vì sao quan trọng.** Với người xây harness, biết monitor sai ở đâu quan trọng hơn một con số detection. Đây cũng là yêu cầu thường gặp ở tạp chí SE (ví dụ minh họa trajectory).

**Cách sửa.**
- Báo cáo tỷ lệ run S có ít nhất một bước `incorrect`, và PFA trên nhóm đó.
- Mã hóa thủ công một mẫu (khoảng 30–50 mỗi nhóm: S đạt 100, F⁺ missed, premature), có hai người mã hóa.
- Thêm 2–3 trajectory minh họa ngắn vào supplement.

### D6 — Major — Nhãn có phù hợp mục đích không: `incorrect` khác "decisive mistake", và quy trình gán nhãn bất đối xứng giữa S và F

**Vị trí.** §4.2, §6.1, S2.2: `04-problem.md:9`, `06-setup.md:5`, `supplement/02-s2-setup.md:51`.

**Trích dẫn.**
- "The onset τ is the first step labelled `incorrect`; `unuseful` labels are ignored."
- "The onset τ is the first step labelled `incorrect` in any stage of the trajectory."

**Vấn đề.**
- [Đã kiểm chứng trên arXiv 2604.11641] Theo bài CodeTracer:
  - toàn bộ nhãn do nhóm tác giả gán;
  - `incorrect` là "a wrong state-changing intervention given the evidence";
  - với bước mơ hồ (ví dụ patch đúng một phần), "annotators default to *incorrect*";
  - với run thành công, người gán nhãn đánh dấu các bước "redundant" và "trial-and-error";
  - error-critical step được tìm bằng truy ngược trên run thất bại.
- Hệ quả 1: τ (bước sai đầu tiên, có thể không quyết định) khác khái niệm mà prompt hỏi (decisive mistake). Một phần "premature" có thể là alarm đúng nhưng sớm hơn τ, và một phần "delay" có thể là khoảng cách giữa τ và lỗi thực sự quyết định.
- Hệ quả 2: mật độ nhãn `incorrect` có thể khác nhau giữa S và F do quy trình khác nhau.
- κ = 0,73 không áp dụng cho τ. Bài đã thừa nhận điều này nhưng không làm phân tích độ nhạy nào.

**Vì sao quan trọng.** Cả endpoint chính (detected khi a ≥ τ) lẫn phân loại premature/missed đều phụ thuộc trực tiếp vào τ.

**Cách sửa.**
- Phân tích độ nhạy nhãn bằng nhãn first-error độc lập của Traverse (rahman2026traverse đã gán lại một phần chính các trajectory này, có hai người gán và một người phân xử) trên phần chồng lấn.
- Báo cáo "any alarm on a failed run" (detected + premature) song song với endpoint gắn với onset, để so được với các outcome predictor trong related work.
- Thảo luận rõ sự lệch giữa `incorrect` và "decisive".

### D7 — Major — Loại F⁰ (35% số run thất bại) khỏi cả chấm điểm lẫn đánh giá

**Vị trí.** §4.2, §6.1, §9: `04-problem.md:9`, `06-setup.md:5`, `09-threats.md:5`.

**Trích dẫn.**
- "Runs in F⁰ have no onset and are excluded from all metrics."
- "The 539 failed runs without an onset (F⁰) were neither scored nor evaluated"

**Vấn đề.**
- [Suy ra] 539/1.551 = 35% số run thất bại được loại. Trong đó 464 run (86%) là TB.
- Một monitor triển khai không biết run nào thuộc F⁰. Nhóm này có thể là các thất bại không có hành động sai rõ ràng (timeout, môi trường, hết bước, vòng lặp), đúng loại mà cheap detector hoặc heuristic có thể làm tốt.
- Recall thực tế trên toàn bộ run thất bại vì vậy chưa biết.

**Vì sao quan trọng.** Đối với người dùng thực tế, câu hỏi là "monitor bắt được bao nhiêu run hỏng". Hiện bài chỉ trả lời trên 65% số run hỏng có nhãn.

**Cách sửa.**
- Chấm F⁰ (chi phí ước tính vài USD, vì không cần onset).
- Báo cáo tỷ lệ alarm trên F⁰ và tỷ lệ alarm trên toàn bộ run thất bại.

### D8 — Major — Khuyến nghị triển khai chưa được dữ liệu hỗ trợ (can thiệp, chuyển scaffold hoặc backbone, nguồn dữ liệu hiệu chỉnh)

**Vị trí.** §4.1, §8.4, §8.5: `04-problem.md:5`, `08-discussion.md:19-23`.

**Trích dẫn.**
- "At these rates, an alarm suits a low-cost action, such as a prompt to re-check the last step, … better than termination."
- "A monitor calibrated on one scaffold should be recalibrated before use on another."
- "Evaluation replays recorded runs; we do not simulate stopping a run after an alarm."

**Vấn đề.**
- (a) Bài không có phân tích utility: số token hoặc bước tiết kiệm trên F⁺ so với số run S bị gián đoạn hoặc mất. StopLoss báo cáo "cost per retained solve"; bài này có đủ dữ liệu để làm tương tự. Khuyến nghị "hành động chi phí thấp" là ý kiến hợp lý, nhưng không có bằng chứng rằng một nhắc nhở không làm hỏng run S (10% run S bị nhắc).
- (b) Khuyến nghị "recalibrate per scaffold" chưa được kiểm tra, dù kiểm tra được ngay: áp ngưỡng của scaffold A lên scaffold B và báo cáo PFA.
- (c) Người xây harness đổi backbone thường xuyên. Ngưỡng hiện trộn năm backbone, nhưng không có PFA theo backbone hay hiệu chỉnh leave-one-backbone-out, dù dữ liệu cho phép.
- (d) Hiệu chỉnh cần nhãn thành công của các run cùng phân phối. Trong triển khai thật (repo của người dùng) không có hidden test. Bài không thảo luận dữ liệu hiệu chỉnh đến từ đâu, cũng như độ lệch giữa task benchmark và task thực tế, vốn phá giả định exchangeability.

**Vì sao quan trọng.** Đây là phần mà độc giả harness quan tâm nhất. Hiện tại nó là suy luận chưa được kiểm chứng.

**Cách sửa.**
- (a) Phân tích utility với dữ liệu sẵn có.
- (b)+(c) Kiểm tra chuyển giao cross-scaffold và leave-one-backbone-out.
- (d) Thêm một mục thảo luận về nguồn dữ liệu hiệu chỉnh.
- Hoặc làm một nghiên cứu live nhỏ (ví dụ mini-SWE-agent trên N task, chèn nhắc "re-check" khi có alarm), hoặc ghi rõ các khuyến nghị là giả thuyết.

### D9 — Major — Lập luận chi phí: với judge này chi phí không phải ràng buộc, và mô hình cache phụ thuộc nhà cung cấp

**Vị trí.** §1, §5.4, §7.2, §8.3: `01-introduction.md:7`, `01-introduction.md:15`, `05b-tier2-cascade.md:21`, `08-discussion.md:15`.

**Trích dẫn.**
- "they are costly to call at every step"
- "7.7 calls, about 0.001 USD per run"
- "The saving requires stateless calls whose prompts extend one another and a provider that caches by prefix."

**Vấn đề.**
- [Suy ra] L chỉ tốn khoảng 0,0019 USD mỗi run S. Gate tiết kiệm khoảng 0,0009 USD mỗi run. Con số này nhiều khả năng không đáng kể so với chi phí token của chính agent mỗi run, vốn không được báo cáo. Động cơ "costly" ở §1 không đúng với judge đã chọn. Giá trị đo được của gate là detection (ít đỉnh hơn), chứ không phải chi phí.
- [Đã kiểm chứng trên tài liệu chính thức của DeepSeek] Cache của DeepSeek là tự động, theo prefix, "does not guarantee a 100% cache hit rate", và tồn tại "a few hours to a few days". Giá cache-hit rẻ hơn cache-miss 50 lần.
- Các nhà cung cấp khác có tỷ lệ chiết khấu và TTL khác [Ý kiến, theo hiểu biết của tôi: có nơi TTL mặc định chỉ vài phút].
- Lần replay gửi các bước của một run liên tiếp nhau, nên cache luôn nóng. Trong harness thật, khoảng cách giữa hai lời gọi có gate bằng thời gian thực của nhiều bước agent, nên tỷ lệ cache-hit 96,6% có thể lạc quan.

**Vì sao quan trọng.** RQ2 và đóng góp 2 dựa vào lợi ích chi phí. Khả năng khái quát của mô hình chi phí cho nhà cung cấp hoặc judge đắt hơn chưa được chứng minh.

**Cách sửa.**
- Báo cáo chi phí monitor dưới dạng tỷ lệ so với chi phí agent mỗi run (ước tính từ token của trajectory).
- Tính lại chi phí dưới các bảng giá và cơ chế cache khác, dùng số token đã đo.
- Nêu rõ giả định cache theo thời gian thực.
- Chỉnh động cơ ở §1: chi phí chỉ là ràng buộc với judge đắt.

### D10 — Minor — Độ trễ chưa phản ánh thực tế harness

**Vị trí.** §7.5, §8.3: `07-results.md:61`, `08-discussion.md:15`.

**Trích dẫn.** "The median latency per call was 0.793 s (90th percentile 1.166 s), with 200 concurrent requests."

**Vấn đề.**
- Độ trễ được đo khi chấm mọi bước (cache nóng), ngoài giờ cao điểm, và không phân theo độ dài prefix.
- Lời gọi có gate có prefix chưa cache dài hơn, nên có thể chậm hơn.
- Bài không so với thời lượng một bước của agent, nên câu "would not block the agent" chưa có căn cứ.
- Biến thể bất đồng bộ (alarm trễ ≥ 1 bước) được nêu nhưng không đánh giá, dù mô phỏng được bằng cách dịch alarm thêm một bước.

**Cách sửa.**
- Báo cáo độ trễ theo nhóm độ dài prefix và cho riêng lời gọi có gate.
- Đặt độ trễ cạnh thời lượng bước của agent, nếu dataset có timestamp.
- Mô phỏng monitor bất đồng bộ (a + 1) từ dữ liệu sẵn có.

### D11 — Minor — Trùng nhà cung cấp và tương quan sức mạnh monitor–agent chưa được phân tích

**Vị trí.** §6.1, §9: `06-setup.md:5`, `09-threats.md:7`.

**Trích dẫn.** "we did not examine whether the monitor judges these runs differently"

**Vấn đề.**
- Phân tích 394 run có backbone DeepSeek so với các run còn lại làm được ngay từ điểm đã công bố, nhưng chưa làm. Self-preference của LLM judge là hiện tượng đã được ghi nhận [Ý kiến, theo hiểu biết của tôi].
- Ngoài ra, monitor là bản snapshot tháng 10/2026, còn các backbone là mô hình năm 2025. Trong thực tế, chế độ phổ biến là monitor yếu và rẻ giám sát agent mạnh. Ở đây có thể ngược lại [Ý kiến].

**Cách sửa.** Thêm bảng detection và PFA theo backbone (và theo nhóm cùng hoặc khác nhà cung cấp), và thảo luận chế độ monitor yếu – agent mạnh.

### D12 — Minor — Định danh mô hình và nhiễm dữ liệu cụ thể hơn những gì bài nói

**Vị trí.** §5.2, §9: `05b-tier2-cascade.md:7`, `09-threats.md:7`.

**Trích dẫn.**
- "We use `deepseek-flash` (DeepSeek-V4.1-Flash)."
- "contamination of the monitor's training data cannot be ruled out"

**Vấn đề.**
- [Đã kiểm chứng trên trang giá chính thức của DeepSeek] Alias `deepseek-flash` hiện trỏ tới DeepSeek-V4.1-Flash-1017. Các tên cũ (`deepseek-v4-flash`) cũng được chuyển sang mô hình này. Alias đã đổi đích ít nhất một lần.
- Theo nguồn web thứ cấp (chưa xác minh với DeepSeek), V4.1-Flash phát hành 10/9/2026 và snapshot 1017 ngày 17/10/2026. CodeTraceBench kèm nhãn công khai từ tháng 4/2026 (arXiv 2604.11641). Rủi ro nhiễm dữ liệu vì vậy cụ thể chứ không còn là giả thuyết.

**Cách sửa.**
- Ghi snapshot chính xác (trường `model` trong response).
- Thêm một probe nhiễm dữ liệu đơn giản.
- Đánh giá theo nhóm task SWE/TB.
- Hoặc đánh giá trên trajectory sau ngày cutoff. Việc kiểm soát PFA và tỷ lệ alarm theo outcome chỉ cần cờ thành công, không cần onset, nên có thể dùng các dataset trajectory công khai khác.

### D13 — Minor — Độ lặp lại của điểm LLM chưa được đo

**Vị trí.** §6.5, §9: `06-setup.md:40`, `09-threats.md:3`.

**Trích dẫn.** "which temperature 0 does not guarantee, and we did not measure repeat agreement"

**Vấn đề.**
- Phép replay C_γ và các quyết định ở trần (điểm 100 cộng tie-breaking) đều nhạy với nhiễu giữa các lần gọi.
- Chấm lại 120 run pilot chỉ tốn chưa tới 1 USD [Suy ra, từ chi phí 8,86 USD cho 2.226 run].

**Cách sửa.** Báo cáo tỷ lệ trùng khớp chính xác, phân phối chênh lệch điểm, và tỷ lệ chuyển qua lại ở mức 100 giữa hai lần chấm.

### D14 — Minor — Chi tiết dựng prompt ảnh hưởng tới tín hiệu

**Vị trí.** §5.2, S4: `05b-tier2-cascade.md:5`, `supplement/04-s4-prompt.md:8`.

**Trích dẫn.** "the observation with its exit code … observation 1,500"

**Vấn đề.**
- (a) Bài không nói cắt giữ phần đầu hay phần cuối observation. Với test output và traceback, thông tin quyết định (dòng tổng kết, exception) thường nằm ở cuối.
- (b) Chưa rõ "exit code" được lấy thế nào cho Terminus2. Theo hiểu biết của tôi, agent này tương tác qua terminal (tmux) và observation là nội dung màn hình [Ý kiến, chưa xác minh với mã nguồn Terminus2].
- (c) Prompt nói "software engineering task", với ví dụ thiên về sửa mã, trong khi 83% số bước là task TB (D1).

**Cách sửa.**
- Mô tả quy tắc cắt và nguồn exit code theo từng scaffold.
- Cân nhắc cắt giữ cả đầu lẫn cuối.
- Ghi rõ đây là giới hạn của prompt đối với task TB.

### D15 — Minor — Baseline heuristic và baseline học rẻ dựa trên văn bản chưa được trình bày hoặc chưa có

**Vị trí.** §6.3: `06-setup.md:24`.

**Trích dẫn.** "Baselines B1–B4 of the earlier study are not repeated; none of them exceeded B0"

**Vấn đề.**
- Người đọc không biết B1–B4 là gì. Reviewer lĩnh vực sẽ chờ các heuristic hiển nhiên:
  - lặp cùng một lệnh n lần,
  - test chuyển từ pass sang fail sau khi sửa,
  - không có edit sau k bước,
  - chuỗi lỗi liên tiếp,
  - submit khi chưa chạy test.
- Bài cũng thiếu một bộ phân loại văn bản rẻ (TF-IDF hoặc embedding cộng logistic regression, tương tự GRU trên TF-IDF của PrefixGuard) và một outcome predictor kiểu EarlyEval/Fail-Fast dưới cùng thủ tục hiệu chỉnh.

**Cách sửa.**
- Mô tả B1–B4 kèm số liệu trong supplement.
- Thêm ít nhất một baseline học rẻ dựa trên văn bản. Baseline này cũng là ứng viên tự nhiên cho tier 1.

### D16 — Minor — Thiếu liên hệ với tài liệu AI-control và giám sát agent

**Vị trí.** §2.3, §3: `02-background.md:17`, `03-related-work.md:11-21`.

**Vấn đề.**
- Hướng AI-control rất gần về khung vận hành:
  - Greenblatt et al., 2024, "AI Control" [theo trí nhớ của tôi, chưa tra lại trong phiên này].
  - Bhatt et al., 2025, "Ctrl-Z: Controlling AI Agents via Resampling", arXiv 2504.10374 [Đã kiểm chứng tồn tại]: agent nhiều bước trong bash (BashBench), trusted monitor chấm từng hành động, ngân sách audit định nghĩa như FPR trên run trung thực, và các protocol có xét chi phí.
- Khác biệt về mục tiêu (hành vi đối kháng so với lỗi vô ý) cần được nêu.
- Hua et al. 2025 chỉ xuất hiện trong supplement.

**Cách sửa.** Thêm một đoạn ở §3.3 hoặc §3.4. User cần tự tra các trích dẫn trước khi đưa vào.

### D17 — Minor — "Early" trong tiêu đề mạnh hơn bằng chứng

**Vị trí.** Tiêu đề; §7.3, §8.5: `07-results.md:51`, `08-discussion.md:23`.

**Trích dẫn.** "the share of steps that remained after a correct alarm was 0.122 at α = 0.1, against 0.559 if every run had alarmed exactly at the onset"

**Vấn đề.** Theo số liệu của chính bài:
- delay trung vị là 10,2 bước;
- chỉ 8,5% run F⁺ được phát hiện trong vòng 3 bước sau τ;
- phần bước còn lại sau alarm đúng chỉ đạt khoảng 22% mức lý tưởng [Suy ra: 0,122/0,559].

**Cách sửa.** Dùng "Online" thay cho "Early", hoặc nêu rõ mức sớm thực tế trong abstract.

### D18 — Nit — Bộ lọc "aligned" loại 11% số dòng mà không phân tích

**Vị trí.** S2.2: `supplement/02-s2-setup.md:47`.

**Trích dẫn.** "Of the 3,316 rows, 2,939 are aligned"

**Vấn đề.** 377 run bị loại. Bài không cho phân bố theo scaffold hay outcome, nên không biết có thiên lệch chọn mẫu không (ví dụ run dài hoặc bị cắt cụt).

**Cách sửa.** Thêm một bảng nhỏ theo scaffold × outcome.

### D19 — Nit — Con số chi phí trong mở đầu thiếu ngữ cảnh

**Vị trí.** §1: `01-introduction.md:15`.

**Trích dẫn.** "(7.7 calls, about 0.001 USD per run)"

**Vấn đề.** Thiếu ba điều kiện: con số tính cho run thành công, theo giá ngoài giờ cao điểm, và theo mô hình chi phí (ước thấp khoảng 19% so với số đo).

**Cách sửa.** Thêm các điều kiện này vào câu.

---

## 4. Những gì tôi sẽ yêu cầu để chấp nhận [Ý kiến]

**Bắt buộc.**
1. Phân tách kết quả theo họ task (D1).
2. Kiểm soát đồng hồ: M1k, time gate, và độ dài (D2).
3. Phân tích bước cuối (D3).
4. Ít nhất một điểm liên tục hoặc lặp và một LLM thứ hai trên mẫu con (D4).
5. Phân tích lỗi có ví dụ (D5).
6. Chấm F⁰ (D7).
7. Kiểm tra chuyển giao scaffold/backbone, hoặc hạ khuyến nghị xuống thành giả thuyết (D8).

**Rất nên có.**
- Độ nhạy nhãn bằng Traverse (D6).
- Đặt chi phí trong tương quan với chi phí agent (D9).
- Độ lặp lại của điểm (D13).

Phần lớn các mục trên miễn phí với điểm đã công bố, hoặc tốn dưới vài USD.

## 5. Nguồn đã tra (WebSearch/WebFetch, 2026-11-03)

- DeepSeek API, Models & Pricing (alias `deepseek-flash` → DeepSeek-V4.1-Flash-1017; giá; giờ cao điểm 01:00–04:00 và 06:00–10:00 UTC, thứ Hai–thứ Sáu): https://api-docs.deepseek.com/quick_start/pricing/
- DeepSeek API, Context Caching (tự động, theo prefix, best-effort, tồn tại vài giờ đến vài ngày): https://api-docs.deepseek.com/guides/kv_cache
- CodeTracer: Towards Traceable Agent States, arXiv 2604.11641 (quy trình gán nhãn, định nghĩa `incorrect`/`unuseful`, quy tắc "default to incorrect"): https://arxiv.org/html/2604.11641v1
- Bhatt et al., Ctrl-Z: Controlling AI Agents via Resampling, arXiv 2504.10374: https://arxiv.org/abs/2504.10374
- Xiong et al., Can LLMs Express Their Uncertainty?, ICLR 2024, arXiv 2306.13063: https://arxiv.org/abs/2306.13063
- Ngày phát hành V4.1-Flash (nguồn thứ cấp, chưa xác minh với DeepSeek): https://thenextweb.com/news/deepseek-v4-1-flash-launch-v4-pro-retired-price-cut ; https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017/api
