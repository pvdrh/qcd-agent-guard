# 3. Công trình liên quan

Chương này đặt bài cạnh các công trình gần nhất theo bốn trục: định vị lỗi offline (mục 3.1), phát hiện online và dừng sớm (mục 3.2), chuyển giữa scaffold, model hay executor (mục 3.3), và tính hợp lệ của đánh giá (mục 3.4).
Mục 3.5 gom các trục vào một bảng và nêu giới hạn của phép so sánh.
Phạm vi khảo sát gồm một lượt quét web ngày 2026-10-22, tìm các công trình về phát hiện online và dừng sớm cho agent và chỉ giữ công trình đã mở được trang, cùng lượt đọc toàn văn 23 công trình liên quan ngày 2026-10-23; tài liệu nền tảng của chương 02 được đọc riêng.
17 công trình khác của lượt quét mới được đọc abstract nên không được trích; nhật ký quét được lưu cùng tài liệu khảo cứu của bài.
Số liệu của các công trình khác là số do chính tác giả của chúng báo, không phải số bài này đo.

## 3.1 Định vị lỗi offline trong trajectory của agent

CodeTracer, bài giới thiệu CodeTraceBench, định vị lỗi bằng LLM trên các run đã thu sẵn, với ngân sách offline ngang nhau giữa các phương pháp [@li2026codetracer, tr. 7, 11].
Mọi nhãn theo step do chính các tác giả gán [@li2026codetracer, tr. 3].
Theo tác giả, 15% trajectory được gán đôi độc lập, với κ = 0,73 trên nhãn error-critical step [@li2026codetracer, tr. 3].
Như chương 04 đã nêu, τ của bài này là step `incorrect` đầu tiên, không phải error-critical step.

Bộ Traverse của Rahman et al. đánh dấu lỗi đầu tiên của mỗi run thất bại trên SWE-bench, TerminalBench và BixBench, và gán nhãn đúng hoặc sai cho từng step ở hai phần đầu [@rahman2026traverse, tr. 5, 7, 9].
Hai người gán độc lập tìm lỗi đầu tiên và người thứ ba phân xử; theo tác giả, hai người đạt κ = 0,73 về step [@rahman2026traverse, tr. 7].
Phần SWE-bench và TerminalBench lấy một phần từ CodeTracer, với nhãn từng step được tác giả "verify and standardize" lại, và chạy dưới bốn scaffold SWE-agent, OpenHands, mini-SWE-agent và Terminus2, mà bài gốc gọi là harness [@rahman2026traverse, tr. 6–7, 14].
Traverse chỉ định vị offline bằng một verifier là LLM, và nêu phát hiện online như một hướng mở [@rahman2026traverse, tr. 11, 19].

Failure as a Process gán ba mốc trên trajectory thất bại của coding agent dòng lệnh [@zhao2026faap, tr. 4]:

- t_err là lỗi quyết định;
- t_lock, điểm không cứu được, là step mà sau đó không quan sát thấy agent hồi phục;
- t_obs là dấu hiệu lỗi quan sát được đầu tiên.

LLM soạn nháp nhãn, rồi hai người gán độc lập kiểm và chốt mọi nhãn [@zhao2026faap, tr. 4].
Tác giả nói rõ t_err "not necessarily the first error to appear" [@zhao2026faap, tr. 4], nên t_err khác τ về định nghĩa.
Failure as a Process có thêm một prefix monitor là LLM, chỉ đọc t step đầu và đoán run đã qua t_lock hay chưa [@zhao2026faap, tr. 4].

LongRCA Bench tìm step root-cause quyết định sớm nhất trên run thất bại, dùng toàn bộ lịch sử run [@zhang2026longrca, tr. 3].
Theo tác giả, trên 310 cặp nhãn của các trajectory được gán nhiều lần, hai người gán có tỷ lệ khớp chính xác 40,3% về step [@zhang2026longrca, tr. 4].
AgentProcessBench gán nhãn +1, 0 hoặc −1 cho từng step của agent dùng tool, trên bốn benchmark hỏi đáp và gọi tool, không có coding [@fan2026agentprocessbench, tr. 2, 4].
Theo tác giả, hai chuyên gia gán độc lập đạt κ = 0,767, và một metric của bộ này là độ chính xác khi tìm step −1 đầu tiên [@fan2026agentprocessbench, tr. 5–6].
Feng et al. dùng split conformal để dựng một đoạn step liên tiếp chứa lỗi quyết định, với coverage biên, chỉ trên trajectory đã thất bại của hệ đa agent [@feng2026conformal, tr. 2–5, 15]; đảm bảo này là về việc chứa lỗi trên run thất bại, khác đại lượng báo động giả trên run thành công của bài này.

Các công trình trên đều đọc cả trajectory sau khi run kết thúc, trừ prefix monitor của Failure as a Process, vốn không có ngưỡng đặt theo một mức báo động giả cho trước.

## 3.2 Phát hiện online và dừng sớm

Các công trình ở mục này chấm điểm prefix khi run đang chạy; năm công trình có đảm bảo cho báo động giả, các công trình còn lại chọn ngưỡng theo thực nghiệm.

**Có đảm bảo báo động giả.**
CURA chuẩn hóa sáu tín hiệu hành vi mà harness quan sát được, cộng chúng theo dấu cố định trước, rồi cộng dồn bằng CUSUM, không gọi LLM [@kumar2026cura, tr. 4].
Một ngưỡng chung cho cả pipeline computer-use được chọn bằng Learn-then-Test trên run thành công, cho đảm bảo Pr(FPR ≤ α) ≥ 1 − δ với FPR tính theo run; đích là kết cục run [@kumar2026cura, tr. 3–4].
CURA có thêm một biến thể anytime-valid [@kumar2026cura, tr. 4]; theo tác giả, dưới ngưỡng chung ở α = 0,1, một miền ứng dụng có FPR 0,108 khi phát lại trên chính 65 run thành công của tập hiệu chỉnh [@kumar2026cura, tr. 16, 18].

PrefixGuard dự đoán thất bại trong H step tới, với nhãn suy từ kết cục run và một mô hình cho mỗi cặp benchmark–horizon [@huang2026prefixguard, v2, tr. 3–4, 18].
Chỉ bản v2 có ngưỡng split conformal, là một thống kê thứ tự của điểm max trên run thành công, cùng dạng với quy tắc ở mục 5.4, với cận báo động giả là biên; bản v1 không nêu quy tắc chọn ngưỡng hay đảm bảo [@huang2026prefixguard, v1, tr. 21; @huang2026prefixguard, v2, tr. 18–19].
Ngưỡng đặt theo benchmark, không theo agent hay scaffold, và tác giả viết "Performance on unseen tasks and agents remains unmeasured." [@huang2026prefixguard, v2, tr. 10, 17].

E-valuator ước tỷ số mật độ bằng bộ phân loại kèm hiệu chỉnh theo tỷ lệ tiên nghiệm, cùng dạng với ℓ_k ở mục 5.3, trên điểm của một verifier sau mỗi step (LLM làm giám khảo hoặc một process reward model, PRM); đích là kết cục run, trên toán học và hỏi đáp [@sadhuka2025evaluator, tr. 3, 6–7].
Ngưỡng là một thống kê thứ tự của max theo cả run thành công, cho đảm bảo dạng PAC: với xác suất ít nhất 1 − δ theo tập hiệu chỉnh, tỷ lệ báo động giả theo run không vượt α [@sadhuka2025evaluator, tr. 4–5].
Đảm bảo này phủ mọi step của run, vì ngưỡng đặt trên max của cả run [@sadhuka2025evaluator, tr. 1, 4–5]. Ngưỡng Ville, vốn không cần tập hiệu chỉnh, chỉ đúng khi điểm là e-process chính xác; vì tỷ số mật độ ở đây là ước lượng, ngưỡng này chỉ được dùng ở baseline [@sadhuka2025evaluator, tr. 5, 7].

Doomed from the Start đặt một cổng dừng ở mỗi vòng trong các vòng đầu của episode, với ngưỡng mỗi cổng giữ được một tỷ lệ run thành công cho trước ở độ tin cậy cao theo tập hiệu chỉnh [@ruan2026doomed, tr. 3].
Theo tác giả, đảm bảo hình thức cho cả chuỗi cổng chỉ có khi dùng thêm một mẫu chứng nhận độc lập [@ruan2026doomed, tr. 7].
Probe đọc trạng thái ẩn (hidden state) của LLM agent; đánh giá là offline bằng replay, với đích là kết cục episode trên TextCraft và WebShop [@ruan2026doomed, tr. 3–4, 7, 13].

Schirmer et al. đặt một ngưỡng không đổi thẳng lên tín hiệu verifier ở mỗi step, hiệu chỉnh bằng conformal risk control (đảm bảo trung bình theo phép rút tập hiệu chỉnh) hoặc bằng một cận trên xác suất cao, với báo động giả tính theo chuỗi đầu ra LLM [@schirmer2026safety, tr. 1–3].
Trên MATH, tác giả đánh giá cách này "on par" với hai biến thể của E-valuator và báo động sớm hơn, còn trên Red Teaming, biến thể PAC của E-valuator có tỷ lệ phát hiện cao nhất; tác giả cũng nêu rằng ngưỡng không đổi bỏ qua cấu trúc thời gian của tín hiệu [@schirmer2026safety, tr. 3–5].

**Không có đảm bảo.**

- EarlyEval dừng run khi một trong hai bộ phân loại LightGBM (thành công, thất bại) trên feature hành vi, văn bản và lời giải tham chiếu vượt ngưỡng định trước; đích là kết cục run khi đánh giá benchmark [@shi2026earlyeval, tr. 1–2, 6, 11].
- AgentStop dùng GBDT trên log-prob token của LLM agent và vài tín hiệu rẻ để quyết định dừng tại một step cố định; đích là kết cục run, có thí nghiệm coding [@pham2026agentstop, tr. 3–5, 7].
- Fail-Fast fine-tune một LM nhỏ chấm prefix ở mỗi step, chọn ngưỡng bằng grid search dưới FPR mục tiêu, với đích là kết cục run cộng tiến độ test trên SWE-bench Verified [@wang2026failfast, tr. 1–4].
- StopLoss fine-tune LM 7–8B chấm các tool step gần nhất; ngưỡng là thống kê thứ tự của điểm max trên run thành công, và tác giả ghi đây là "an empirical calibration constraint, not a guarantee under distribution shift" [@liang2026stoploss, tr. 1, 3–4, 15].
  Theo tác giả, ở ngưỡng danh định 5%, tỷ lệ run thành công bị dừng nhầm thực đạt lên tới 27,8% ở một cấu hình [@liang2026stoploss, tr. 9, 18].
- Monitoring Web Agents chấm rủi ro của prefix trên web agent bằng feature quan sát được, và chỉ tính là phát hiện khi điểm cắt nằm tại hoặc sau step lỗi then chốt k* do LLM làm giám khảo gán [@pan2026webagents, tr. 1, 3–4, 6].
  Nhãn k* của LLM được đối chiếu với nhãn người trên 150 trajectory [@pan2026webagents, tr. 4].
- AgentForesight hỏi một LLM 7B ở mọi prefix và báo động tại lỗi quyết định sớm nhất; nhãn đến từ lỗi tiêm vào hoặc đồng thuận của nhiều LLM, trên hệ đa agent [@zhang2026agentforesight, tr. 1, 6–7, 19].
- SWE-PRM prompt một LLM có sẵn làm PRM, gọi mỗi 5 step để sửa hướng SWE-agent, và chỉ đánh giá theo kết cục run và chi phí (tỷ lệ giải, tỷ lệ sinh patch, số step, chi phí), không theo nhãn step [@gandhi2025sweprm, tr. 5–7].
- Dubey fit monitor trên episode khỏe, với điểm thay đổi do bộ tiêm lỗi tạo ra; ngưỡng là phân vị của điểm max trên episode khỏe, trên agent dùng tool [@dubey2026, tr. 2–4, 12].
- Cho et al. dựng máy trạng thái hữu hạn từ trace và dừng run bằng luật cycle rate (tỷ lệ chu trình); đích là kết cục run [@cho2026, tr. 4–5, 8].
- Kim et al. cộng dồn tín hiệu thiên kiến của từng bước suy luận bằng CUSUM để chọn lúc chèn bước tự sửa trên BBQ, với (k, h) chọn theo mục tiêu downstream thay vì tỷ lệ kích hoạt giả [@kim2026adaptive, tr. 1, 3–4].

Dubey và Cho et al. là nguồn của baseline B3 và B4 (mục 6.3).

**Dạng ngưỡng và CUSUM đều có tiền lệ.**
E-valuator, PrefixGuard v2, StopLoss và Dubey đặt ngưỡng trên giá trị lớn nhất của điểm qua cả run thành công, còn Schirmer et al. đặt ngưỡng thẳng lên tín hiệu từng step, với các loại đảm bảo khác nhau.
CURA cộng dồn điểm từng step bằng CUSUM trước khi đặt ngưỡng, và Kim et al. dùng CUSUM để quyết định lúc can thiệp.
Ngoài giám sát agent, Neural CUSUM và Volkhonskiy et al. đã ghép phép cộng dồn kiểu CUSUM với một bộ phân loại hay với p-value conformal [@gong2024neuralcusum; @volkhonskiy2017] (mục 2.1, mục 2.2).
Bài này dùng cùng dạng ngưỡng cho M1 (trên thống kê CUSUM) và cho ablation A4 (trên điểm từng step, không cộng dồn); vì vậy cả dạng ngưỡng lẫn việc dùng CUSUM đều không phải điểm phân biệt của bài.

## 3.3 Chuyển giữa scaffold, model hay executor

StopLoss train trên run của executor GPT rồi hiệu chỉnh lại ngưỡng cho executor Claude bằng run thành công của executor này, không cập nhật tham số monitor, cả hai trong scaffold Terminus2 [@liang2026stoploss, tr. 4].
Fail-Fast chuyển monitor sang ba policy khác mà không cập nhật trọng số, chỉ hiệu chỉnh lại ngưỡng, trên dữ liệu validation theo tr. 1 của bài nhưng trên dự đoán của evaluation fold theo tr. 3; mọi đánh giá đều trên mini-SWE-agent [@wang2026failfast, tr. 1–3, 7].
Với CURA, khi đổi sang regime có planner khác, tín hiệu chuyển được với suy giảm nhưng ngưỡng thì không, nên ngưỡng phải hiệu chỉnh lại trên run thành công và bộ điểm tổng hợp phải fit lại theo từng regime [@kumar2026cura, tr. 7, 15].

EarlyEval có thiết lập giấu scaffold của agent test khỏi tập train nhưng không hiệu chỉnh lại ngưỡng; theo tác giả, so với khi giấu model, precision cao nhất của bộ dự đoán thành công giảm từ 82,7% xuống 69,0% [@shi2026earlyeval, tr. 2, 6–7].
Dubey báo rằng monitor chuyển sang model khác mà không hiệu chỉnh lại thì ở mức ngẫu nhiên, với AUROC 0,527 [@dubey2026, tr. 5, 12]. Trên corpus của nhóm khác, với monitor giữ nguyên, tác giả viết: "Ranking transfers to another project’s agents and frameworks; the operating point does not." [@dubey2026, tr. 5].
Bài không mô tả từng bước của việc hiệu chỉnh lại; nhiều khả năng việc này gồm cả fit lại readout, vì tác giả viết rằng readout fit được ở dạng đóng là điều làm việc hiệu chỉnh lại theo từng cấu hình triển khai có chi phí chấp nhận được [@dubey2026, tr. 2].

Trong phạm vi khảo sát, các công trình chỉ hiệu chỉnh lại ngưỡng khi đổi executor, policy hay regime đều làm trên một scaffold; ở thiết lập chéo scaffold hay chéo framework, EarlyEval và Dubey đều không hiệu chỉnh lại.
RQ3 của bài đo việc chuyển sang scaffold mới chỉ bằng hiệu chỉnh lại ngưỡng, với run thành công của scaffold đích (mục 6.5).

## 3.4 Tính hợp lệ của đánh giá

Disentangling cho thấy AUROC gộp có thể phản ánh khác biệt về tỷ lệ thất bại giữa các task hơn là khác biệt giữa các run của cùng một task: theo tác giả, hơn 99,93% cặp dương–âm thuộc hai cặp (model, task) khác nhau [@esfandyaridoulabi2026disentangling, tr. 1–2].
Executable Prefix Values ước xác suất thành công từ mỗi step bằng cách chạy lại agent; theo tác giả, ở 66% nhãn "lỗi đầu tiên" của các LLM làm giám khảo, xác suất này không giảm tại step được gán, và trên 40 trajectory do một người gán, một phần nhãn nằm sau điểm không quay lại (point of no return), tức step sớm nhất mà xác suất thành công được chứng nhận thấp hơn một ngưỡng nhỏ [@shen2026prefixvalues, tr. 1–2, 4–5, 25].
Cùng với t_err của Failure as a Process (mục 3.1), các kết quả này được dùng ở mục 8.2, mục 8.3 và mục 9.2.

## 3.5 Bảng định vị và giới hạn của so sánh

Bảng 1 đặt 16 công trình gần nhất và bài này theo sáu tiêu chí; ô "không" nghĩa là không thấy trong bài khi đọc toàn văn. Cột "Online hay offline" nói về thiết kế của phương pháp: phần lớn công trình online, kể cả bài này, được đánh giá bằng cách phát lại run đã thu.
Tiêu chí thứ bảy là có đo thời gian tính hay không: trong các công trình của bảng, Dubey và Cho et al. báo số đo thời gian chấm điểm mỗi step, AgentForesight báo 1,03 s mỗi lần gọi auditor 7B trên một GPU H200, còn StopLoss báo một proxy trên GPU [@dubey2026, tr. 1; @cho2026, tr. 8; @zhang2026agentforesight, tr. 23–24; @liang2026stoploss, tr. 16].

Bảng 1. Định vị theo sáu tiêu chí (viết tay từ các ghi chú đọc toàn văn).

| Công trình | Online hay offline | LLM lúc chạy | Nhãn đích (ai gán) | Đảm bảo báo động giả | Miền | Số scaffold |
|---|---|---|---|---|---|---|
| CodeTracer [@li2026codetracer] | Offline | Có | Tập step `incorrect` (tác giả) | Không có báo động | Coding | 4 |
| Traverse [@rahman2026traverse] | Offline | Có | Lỗi đầu tiên (hai người gán, người thứ ba phân xử) | Không có báo động | Coding, CLI, khoa học | 4 (phần coding, CLI) |
| Failure as a Process [@zhao2026faap] | Offline; có prefix monitor | Có | t_err, t_lock, t_obs (người chốt) | Không | Coding | 3 |
| CURA [@kumar2026cura] | Online | Không | Kết cục run | Learn-then-Test, theo run | Computer-use | 1 pipeline |
| PrefixGuard [@huang2026prefixguard] | Online | Không | Thất bại trong H step tới | v2: split conformal, biên; v1: không | Web, tool, coding, CLI | 17 agent (v2) |
| E-valuator [@sadhuka2025evaluator] | Online | Có (verifier) | Kết cục run | PAC (α, δ), theo run | Toán, hỏi đáp | Không áp dụng |
| Schirmer et al. [@schirmer2026safety] | Online | Có (PRM hoặc LLM bảo vệ) | Chuỗi đầu ra không an toàn | Conformal risk control hoặc cận xác suất cao, theo chuỗi | Đầu ra LLM, không phải agent: toán, an toàn | Không áp dụng |
| Doomed from the Start [@ruan2026doomed] | Online | Không; cần hidden state | Kết cục episode | Recall của run thành công, theo cổng | Ngoài coding | Không nêu |
| EarlyEval [@shi2026earlyeval] | Online | Không | Kết cục run | Không | Coding, dùng tool | 6 (TerminalBench) |
| AgentStop [@pham2026agentstop] | Online, một step cố định | Không; cần log-prob | Kết cục run | Không | Hỏi đáp, coding | 1 |
| Fail-Fast [@wang2026failfast] | Online | Có (LM nhỏ) | Kết cục run, tiến độ test | Không | Coding | 1 |
| StopLoss [@liang2026stoploss] | Online | Có (LM 7–8B) | Kết cục run | Không | Coding | 1 |
| Monitoring Web Agents [@pan2026webagents] | Online | Macro: không; Micro: có | k* (LLM làm giám khảo; đối chiếu người trên 150 trajectory) | Không | Web | 1 |
| AgentForesight [@zhang2026agentforesight] | Online | Có (7B) | Lỗi quyết định sớm nhất (lỗi tiêm vào, LLM) | Không | Đa agent | 3 framework |
| Dubey [@dubey2026] | Online | Không | Điểm thay đổi do tiêm lỗi | Không; phân vị | Agent dùng tool | 3 framework |
| Cho et al. [@cho2026] | Offline và online | Không | Kết cục run | Không | 12 dataset, có coding | Không nêu |
| Bài này | Online | Không | τ (người gán, CodeTraceBench) | Split conformal theo scaffold, biên, PFA theo trọng số task | Coding | 4 |

**Ba điểm phân biệt, trong phạm vi khảo sát** (quét ngày 2026-10-22, đọc toàn văn ngày 2026-10-23):

- Đích là τ của CodeTraceBench (step `incorrect` đầu tiên do người gán), kèm phát hiện online trên coding agent.
  - Traverse có nhãn lỗi đầu tiên do hai người gán độc lập trên trajectory coding, một phần lấy từ CodeTracer, nhưng chỉ định vị offline.
  - Các công trình có phát hiện online so với nhãn theo step dùng nhãn do LLM gán hoặc từ lỗi tiêm vào (Monitoring Web Agents, AgentForesight, Dubey), hoặc dùng mốc t_lock (Failure as a Process).
- Kênh artifact code: feature tường minh từ lint (ruff) trên nội dung file `.py` mà agent ghi, dùng làm tín hiệu online không gọi LLM; Fail-Fast và StopLoss cũng đưa nội dung các step, gồm cả code agent ghi, vào một LM chấm điểm [@wang2026failfast, tr. 3; @liang2026stoploss, tr. 3, 13].
- Ngưỡng split conformal đặt riêng cho từng scaffold, và việc chuyển sang scaffold mới chỉ bằng hiệu chỉnh lại ngưỡng, trên 4 scaffold.
  Khi hiệu chỉnh lại, PFA trên scaffold đích được đảm bảo theo cấu trúc (mục 5.4), nên phần có thông tin của RQ3 là việc ngưỡng mang từ scaffold nguồn không giữ được PFA (mục 7.3).

**Giới hạn của so sánh.**

- So sánh dựa trên văn bản của các bài, không phải thực nghiệm chạy lại.
- Bài chưa so trực tiếp với CURA, PrefixGuard hay EarlyEval.
  EarlyEval gần bài nhất về miền, scaffold và mô hình: cùng họ SWE-bench (EarlyEval dùng SWE-bench Verified) và TerminalBench, ba trong bốn scaffold trùng nhau, và cũng dùng LightGBM [@shi2026earlyeval, tr. 4–6]; khác biệt nằm ở đích là kết cục run và ở việc không có đảm bảo báo động giả.
  CURA và PrefixGuard có đảm bảo báo động giả nhưng khác miền hoặc nhãn đích (Bảng 1).
- Monitoring Web Agents gần bài nhất về thiết kế đánh giá: chỉ tính phát hiện khi điểm cắt nằm tại hoặc sau k*, và tính tỷ lệ cắt nhầm theo run trên run thành công [@pan2026webagents, tr. 6]; khác biệt là k* do LLM gán, miền web và không có đảm bảo.
- Mọi phương pháp trong bài đều được đánh giá theo τ.
  Giá trị của nhãn τ so với nhãn kết cục run chỉ được xét qua M1-out, biến thể train bằng nhãn kết cục run, trong phân tích khám phá đăng ký sau khi mở fold test (mục 7.8).
  Hiệu tỷ lệ phát hiện so với M1-out không quy riêng được cho nhãn τ, vì so sánh nghiêng về M1 theo cấu tạo.
