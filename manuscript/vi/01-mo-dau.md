# 1. Mở đầu

## 1.1 Bối cảnh và động cơ

Coding agent giải một task bằng cách chạy nhiều step trong một harness; mỗi step là một hành động, như chạy lệnh hay sửa file, kèm observation mà môi trường trả về.
Kết cục của run chỉ biết khi run kết thúc, trong khi lỗi có thể xảy ra từ giữa run.
Theo tác giả Failure as a Process, trên trajectory thất bại của coding agent dòng lệnh, lỗi quyết định xảy ra sớm, với trung vị ở step thực thi thứ 7 [@zhao2026faap, tr. 5].
Các tác giả kết luận rằng muốn tăng tỷ lệ thành công thì cần ngăn hoặc phát hiện lỗi quyết định sớm trong trajectory, thay vì dựa vào việc sửa ở cuối run [@zhao2026faap, tr. 5].

CodeTracer và Traverse, hai công trình định vị lỗi trên trajectory coding, làm việc sau khi run kết thúc.
CodeTracer định vị lỗi bằng LLM trên các run đã thu sẵn [@li2026codetracer, tr. 7, 11].
Traverse định vị lỗi bằng một verifier là LLM, và chỉ nêu phát hiện online như một hướng mở [@rahman2026traverse, tr. 11, 19].
Cách làm này không báo được lỗi trong lúc run còn chạy.
Các monitor online trên coding agent, như EarlyEval, Fail-Fast và StopLoss, dự đoán kết cục của run, không báo một step lỗi do người gán [@shi2026earlyeval, tr. 1–2; @wang2026failfast, tr. 1–4; @liang2026stoploss, tr. 1, 3–4] (mục 3.2).

Giám sát trong lúc run còn chạy đặt ra ba yêu cầu.
Thứ nhất, thống kê tại step k chỉ được dùng step 1, …, k.
Thứ hai, mỗi step phải được xử lý đủ rẻ để detector chạy ngay trong harness; bài chọn một detector không gọi LLM khi chạy.
Thứ ba, xác suất báo động giả trên run thành công phải được kiểm soát ở một mức α cho trước.
Bài toán vì vậy gần với phát hiện thay đổi nhanh nhất (quickest change detection, QCD): detector theo dõi một chuỗi quan sát và cần báo động sớm sau điểm thay đổi mà ít báo động giả (mục 2.1); các điểm khác với QCD cổ điển nêu ở mục 4.5.

## 1.2 Bài toán và câu hỏi nghiên cứu

Bài xét mỗi run như một chuỗi step 1, …, T; detector tính online một thống kê theo step và báo động khi thống kê lần đầu vượt ngưỡng (chương 04).
Điểm thay đổi τ là step `incorrect` đầu tiên trong nhãn của CodeTraceBench [@li2026codetracer], bộ trajectory của coding agent trên 4 scaffold, có nhãn step do người gán.
Trên run thất bại có τ (quần thể F⁺), báo động tại hoặc sau τ là phát hiện, còn báo động trước τ là báo sớm.
Trên run thành công (quần thể S), mọi báo động là báo động giả.
Ràng buộc của bài toán là PFA theo trọng số task, tức tỷ lệ run S có báo động lấy trung bình trên các task (mục 4.3), không vượt α ở từng scaffold, với α ∈ {0,05; 0,1}.
Dưới ràng buộc này, endpoint chính là tỷ lệ phát hiện trên run F⁺ ở α = 0,1, gộp mọi scaffold.
Ngưỡng được đặt bằng split conformal trên run S của từng scaffold (mục 5.4); đảm bảo PFA là đảm bảo biên theo scaffold, trên hỗn hợp task của scaffold đó (mục 4.3), và là hệ quả của bổ đề phân vị mẫu, không phải kết quả lý thuyết mới của bài.
Mọi đánh giá phát lại các run đã ghi; bài không mô phỏng việc dừng run sau báo động (mục 4.1).

Bài trả lời ba câu hỏi nghiên cứu đã đăng ký trước (Phần B §7):

- RQ1: mỗi kênh feature, và phần cộng dồn của CUSUM, đóng góp gì vào tỷ lệ phát hiện của detector đề xuất M1?
- RQ2: dưới cùng ràng buộc PFA, tỷ lệ phát hiện của M1 so với 5 baseline (mục 6.3) ra sao?
- RQ3: khi chuyển sang một scaffold không có trong dữ liệu train, ngưỡng đặt từ các scaffold nguồn có giữ được PFA không, và hiệu chỉnh lại ngưỡng trên run S của scaffold đích có đưa PFA về quanh α không?

Ngoài ba câu hỏi này, bài đo độ trễ tính toán mỗi step của M1 bằng cách phát lại các run đã ghi (mục 6.8).
Pre-registration còn có RQ4, độ trễ mỗi tool call khi M1 chạy như plugin trong hook của Claude Code; bản này không có plugin, nên RQ4 để cho bản sau.

## 1.3 Đóng góp

Ba đóng góp dưới đây được phát biểu trong phạm vi khảo sát của chương 03; mục 3.5 so từng điểm với công trình gần nhất.

1. **Bài toán.** Bài xét bài toán phát hiện online step `incorrect` đầu tiên τ do người gán của CodeTraceBench trên run của coding agent, với PFA theo trọng số task trên run thành công được kiểm soát ở mức α bằng split conformal theo scaffold.
   Nhãn lỗi đầu tiên do người gán trên trajectory coding đã có ở Traverse [@rahman2026traverse, tr. 7, 11], nhưng chỉ dùng cho định vị offline; các công trình phát hiện online so với nhãn theo step dùng nhãn do LLM gán hoặc từ lỗi tiêm vào, hoặc dùng mốc t_lock (mục 3.5).
2. **Detector.** Một detector không gọi LLM khi chạy: 49 feature rẻ từ ba kênh, gồm kênh artifact code tính bằng lint trên nội dung file `.py` mà agent ghi; bộ chấm điểm GBDT cho một xấp xỉ của tỷ số log-likelihood (LLR), cộng dồn bằng CUSUM; suy luận bằng Python thuần.
   Trong phạm vi khảo sát (mục 3.5), không công trình nào dùng feature tường minh từ lint trên code agent ghi làm tín hiệu online không gọi LLM.
   Trên dữ liệu này, M1 không phân biệt được với baseline đếm step ở endpoint chính, bỏ riêng kênh artifact code không làm tỷ lệ phát hiện thay đổi có ý nghĩa, và báo động chủ yếu đến muộn (mục 1.4).
3. **Đánh giá.** Một đánh giá có pre-registration nội bộ, với mốc thời gian là commit git, trên 4 scaffold: so với 5 baseline, ablation từng kênh và phần cộng dồn, và chuyển sang scaffold mới chỉ bằng hiệu chỉnh lại ngưỡng split conformal.
   Các sai lệch so với pre-registration được liệt kê (mục 6.9); các ô mà phương pháp khác có số thuận chiều hơn M1 được nêu (mục 7.7), cùng các phạm vi đã đăng ký mà M1 phát hiện ít hơn baseline (mục 7.1, mục 8.2).
   Bốn phân tích mô tả X1–X4 và một biến thể hậu nghiệm M1-out (X5), train bằng nhãn kết cục run, là khám phá, đăng ký sau khi mở fold test, và được báo riêng ở mục 7.8.

## 1.4 Tóm tắt kết quả

Số dưới đây lấy từ chương 07 và mục 8.1: trung bình 5 seed, kèm CI 95% bootstrap theo cụm task, có điều kiện theo các fold và mô hình đã train (mục 9.4); "khác biệt có ý nghĩa" nghĩa là p Holm < 0,05 (mục 6.7).
Phạm vi gộp có 1.214 run S (502 task) và 1.012 run F⁺ (271 task).

Với RQ2, ở α = 0,1, M1 có PFA theo trọng số task 0,072 [0,055; 0,089] và tỷ lệ phát hiện 0,276 [0,238; 0,312].
Tỷ lệ phát hiện của M1 cao hơn B1, B2 và B3 với khác biệt có ý nghĩa; với B0 và B4, chênh lệch không có ý nghĩa sau hiệu chỉnh Holm (p Holm = 0,08998 với cả hai), nên số liệu không phân biệt được M1 với hai baseline này.
Ở α = 0,1, chênh lệch gộp với B3 và với B0 đến chủ yếu từ mini-SWE-agent; trên tập con `verified` và trên task SWE, M1 phát hiện ít hơn B0 và B3 (mục 7.1).
Đảm bảo PFA chỉ đặt theo scaffold: trên task TB, PFA theo trọng số task của M1 là 0,169 [0,131; 0,209] (mục 7.1).
B3 chạy thiếu kênh content-grounding của cấu hình gốc, nên có thể yếu hơn cấu hình mạnh nhất của tác giả (mục 9.2).

Với RQ1, bỏ riêng một kênh (A1, A2 hoặc A3) không làm tỷ lệ phát hiện thay đổi có ý nghĩa ở cả hai mức α.
Ở α = 0,05, M1 phát hiện nhiều hơn A4, biến thể bỏ phần cộng dồn, với khác biệt có ý nghĩa (hiệu tỷ lệ phát hiện Δ = 0,033 [0,012; 0,054], p Holm = 0,01128); ở α = 0,1 thì không (p Holm = 0,35700).
Vì A4 khác M1 cả ở phần chặn ±c, ở hai trong năm outer fold, hiệu này không quy riêng được cho việc cộng dồn.

Với RQ3, khi α = 0,1, ngưỡng đặt từ run S của các scaffold nguồn cho PFA vượt α ở hai trong bốn scaffold đích và quá bảo thủ ở một scaffold.
Hiệu chỉnh lại ngưỡng trên run S của scaffold đích đưa PFA theo trọng số task, tính trung bình qua các lần rút, về khoảng 0,072–0,097 ở α = 0,1, như đảm bảo theo cấu trúc; một lần hiệu chỉnh đơn lẻ với ít task phân tán hơn các trung bình này (mục 7.3).

Endpoint chính không phạt độ trễ, và mọi phương pháp chủ yếu báo động muộn so với τ: ở α = 0,1, phát hiện-trong-3 chỉ là 0,014–0,020 với M1, M2 và B0–B4, với M1 ở đầu dưới của khoảng này, và trung vị độ trễ của M1 là 15,0 step.
Khi phát lại, độ trễ tính toán của M1 có p95 21,88 ms mỗi step; phép đo chưa gồm adapter và hook của plugin (mục 8.5).
Chương 09 nêu các giới hạn của các kết quả này, gồm cả việc bài chưa so trực tiếp với một số công trình gần đây (mục 9.3).
Phân tích khám phá, đăng ký sau khi mở fold test, không tách được thay đổi tại τ khỏi xu hướng của ℓ_k (mục 5.3) trong run thất bại.
Hiệu tỷ lệ phát hiện M1 − M1-out, biến thể train bằng nhãn kết cục run, là 0,013 [−0,008; 0,033] ở α = 0,1; so sánh nghiêng về M1 theo cấu tạo, nên không quy riêng được cho nhãn τ (mục 9.2).

## 1.5 Cấu trúc bài

Chương 02 nêu nền tảng và chương 03 so bài với các công trình liên quan.
Chương 04 định nghĩa bài toán, chương 05 mô tả detector M1, và chương 06 nêu thiết kế thực nghiệm đã đăng ký trước cùng các sai lệch.
Chương 07 trình bày kết quả, chương 08 thảo luận, chương 09 nêu các mối đe dọa tới tính hợp lệ, và chương 10 kết luận.
Phụ lục có các bảng đã đăng ký mà thân bài không chứa, kết quả của các phân tích độ nhạy và bảng của các phân tích khám phá.

Bài toán dựa vào hai công cụ, CUSUM và split conformal, cùng nhãn τ của CodeTraceBench; chương 02 trình bày cả ba.
