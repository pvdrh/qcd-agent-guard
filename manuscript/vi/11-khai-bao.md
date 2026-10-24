# 11. Khai báo

## Khai báo dùng AI

Bài dùng Claude Code của Anthropic, với các model Claude, chủ yếu là `Claude Opus 5.5`.
Các phần của bài có nội dung do AI sinh, và mức độ dùng, như sau:

- Code và thực nghiệm (chương 05–07): Claude viết code của detector; port hoặc cài lại các baseline, riêng B3 là adapter cho code gốc của tác giả; viết test, script chạy thực nghiệm và script sinh bảng, hình; rồi chạy các run.
  Claude soạn bản nháp pre-registration, thiết kế thực nghiệm và các phương án cần quyết định; tác giả chọn phương án và duyệt từng văn bản; mọi số liệu thực nghiệm trong bài lấy từ các run đã lưu và được đối chiếu với nguồn bằng script.
- Công trình liên quan (chương 02, 03): Claude đọc toàn văn các công trình được trích và lập ghi chú kèm câu gốc, số trang; tác giả tự tra mọi trích dẫn trước khi nộp.
- Toàn bộ bản thảo, gồm tóm tắt: Claude soạn bản tiếng Việt theo plan từng chương do tác giả duyệt; câu chữ của đóng góp, thảo luận và kết luận do tác giả chốt.
- Hình 1–3: Claude vẽ hai sơ đồ và viết script vẽ Hình 3 từ kết quả run; không dùng mô hình sinh ảnh.
- Review: Claude tự review từng chương và kiểm tính nhất quán giữa các chương; một lượt review độc lập toàn bài dùng skill `academic-paper-reviewer` của Claude Code, với năm vai reviewer chạy trong các context riêng, và tác giả quyết định cách xử lý từng phát hiện.
  Bài chưa qua lượt kiểm độc lập của người cho code ngưỡng conformal và code metric.

Tác giả chịu trách nhiệm toàn bộ nội dung của bài; công cụ AI không đứng tên tác giả.

## Khai báo dữ liệu

Bài dùng split `full` của CodeTraceBench [@li2026codetracer] trên Hugging Face (`NJU-LINK/CodeTraceBench`, revision `aa213b84ffb6690fc37ca15766d6ca174ec36d4d`).
Card của bộ dữ liệu ghi licence MIT, nhưng tệp LICENSE trả lỗi 404 khi kiểm ngày 2026-10-20.
Nhãn của Failure as a Process [@zhao2026faap] lấy từ repo `xz-Sean/cli_trajectory_analysis` (commit `ea0a3af`), nơi bài gốc ghi là chỗ lưu dữ liệu; ngày 2026-10-24, repo này trả lỗi 404.
Khi kiểm ngày 2026-10-20, repo không có licence, nên nhãn chỉ dùng để đánh giá, không được phân phối lại, và bài chỉ báo số tổng hợp (#11).

## Khai báo code

**[Chờ GVHD.]** Ba phương án đang xét: mở repo hiện tại của dự án; tách một repo công khai chỉ gồm code, script và kết quả run; hoặc cung cấp theo yêu cầu.

## Tài trợ

**[Chờ user.]**

## Xung đột lợi ích

**[Chờ user.]**

## Đóng góp của tác giả

**[Chờ GVHD.]**

## Phê duyệt đạo đức

Không áp dụng: bài chỉ dùng dữ liệu đã công bố, không có người tham gia nghiên cứu.
