# 10. Kết luận

Bài xét bài toán phát hiện online step `incorrect` đầu tiên τ trên run của coding agent, với PFA theo trọng số task trên run thành công được giữ ở mức α bằng ngưỡng split conformal theo scaffold.
Detector đề xuất M1 dùng 49 feature từ ba kênh, một bộ chấm điểm GBDT và CUSUM.
Ở α = 0,1, M1 phát hiện 0,276 số run F⁺ ở PFA theo trọng số task 0,072 mà không gọi LLM khi chạy, và báo động chủ yếu đến muộn so với τ.

Với RQ2, ở endpoint chính, tỷ lệ phát hiện của M1 cao hơn B1, B2 và B3 với khác biệt có ý nghĩa; số liệu không phân biệt được M1 với B0 và B4.
Ở α = 0,1, chênh lệch gộp với B3 đến chủ yếu từ mini-SWE-agent, và trên tập con `verified` cũng như trên task SWE, M1 phát hiện ít hơn B0 và B3.
B3 chạy thiếu kênh content-grounding của cấu hình gốc, nên có thể yếu hơn cấu hình mạnh nhất của tác giả (mục 9.2).

Với RQ1, bỏ riêng một kênh không làm tỷ lệ phát hiện thay đổi có ý nghĩa ở cả hai mức α, nên dữ liệu không xác định được đóng góp riêng của từng kênh.
M1 phát hiện nhiều hơn A4, biến thể bỏ phần cộng dồn, với khác biệt có ý nghĩa ở α = 0,05 (p Holm = 0,01128) nhưng không ở α = 0,1 (p Holm = 0,35700).
Vì A4 còn khác M1 ở phần chặn ±c ở hai outer fold, hiệu này không quy riêng được cho việc cộng dồn.

Với RQ3, trên bốn scaffold của CodeTraceBench, khi α = 0,1, ngưỡng mang từ các scaffold khác cho PFA vượt α ở hai scaffold đích và quá bảo thủ ở một scaffold, còn ngưỡng hiệu chỉnh lại trên run S của scaffold đích cho PFA trung bình 0,072–0,097, như đảm bảo theo cấu trúc.
Vì vậy, khi dùng M1 cho một scaffold mới đã có adapter, ngưỡng cần được hiệu chỉnh lại trên run S của scaffold đó; một lần hiệu chỉnh với ít task vẫn phân tán quanh các trung bình trên.

Endpoint chính không phạt độ trễ, và mọi phương pháp chủ yếu báo động muộn so với τ: ở α = 0,1, phát hiện-trong-3 chỉ là 0,014–0,020 với M1, M2 và B0–B4, với M1 ở đầu dưới của khoảng này, và trung vị độ trễ của M1 là 15,0 step.
Khi phát lại, độ trễ tính toán của M1 có p95 21,88 ms mỗi step, chưa gồm adapter và hook của plugin.

Các kết luận trên chỉ đứng trong phạm vi các giới hạn ở chương 09, trong đó có: một dataset với 4 scaffold; nhãn τ chưa được đo độ tin cậy; đánh giá bằng cách phát lại các run đã ghi.
Đảm bảo PFA chỉ đặt theo scaffold, trên hỗn hợp task của scaffold đó: trên task TB, PFA của M1 là 0,169 ở α = 0,1.
Phân tích khám phá, đăng ký sau khi mở fold test, không tách được thay đổi tại τ khỏi xu hướng của ℓ_k (mục 5.3) trong run thất bại.
Hiệu tỷ lệ phát hiện M1 − M1-out, biến thể train bằng nhãn kết cục run, là 0,013 [−0,008; 0,033] ở α = 0,1; so sánh nghiêng về M1 theo cấu tạo, nên không quy riêng được cho nhãn τ.

Hướng tiếp theo gồm năm việc:

- đóng gói M1 thành plugin cho hook của Claude Code, và trả lời RQ4 về độ trễ mỗi tool call;
- tách tác động của nhãn train khỏi tác động của mục tiêu tune khi so với detector train bằng nhãn kết cục run, vì hiệu so với M1-out không quy riêng được cho nhãn τ (so sánh nghiêng về M1 theo cấu tạo);
- làm các phân tích mà bản này chưa làm: hiệu chỉnh theo scaffold và nhóm task, fit B3 theo scaffold, và ablation riêng các feature ruff (chương 09);
- đánh giá trên dataset khác ngoài CodeTraceBench;
- so trực tiếp với CURA [@kumar2026cura], PrefixGuard [@huang2026prefixguard] và EarlyEval [@shi2026earlyeval].
