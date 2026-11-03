# Plan — Rút bản thảo tiếng Anh còn 15 trang hai cột, phần cắt sang tài liệu bổ sung

- **Trạng thái:** Claude tự duyệt theo ủy quyền #34, 2026-11-03. User chọn khổ hai cột và tài liệu bổ sung (#37).
- **Thực thi (2026-11-03):** bước 1–7 xong.
  - Bài chính 13 trang (tính cả tài liệu tham khảo), tài liệu bổ sung 10 trang. Không có ký tự thiếu hay citation chưa định nghĩa.
  - Kiểm số: mọi số trong `en-short/` đều có trong `en/`. Hàng bảng nguyên văn, trừ ba bảng chủ ý viết gọn (related work, feature, dữ liệu); số ở ba bảng này đã đối chiếu từng ô.
  - Review độc lập (subagent): 0 lỗi nặng, 7 trung bình, 10 nhẹ. Đã sửa cả 7 lỗi trung bình và 9 lỗi nhẹ:
    - PFA gộp chỉ mô tả, và nêu các ô của C0,5 vượt α;
    - khôi phục câu "endpoint không phạt độ trễ";
    - câu 12,2% mô tả sai đại lượng, sửa ở cả `en/08` và `en-short/08`;
    - thêm 44% lời gọi trên run F⁺ vào tóm tắt và mở đầu;
    - tham chiếu cấu hình M1;
    - trích dẫn AgentProcessBench gán nhầm;
    - bảng 1: chú giải "None", "marginal", "replay";
    - hai câu nói quá về đảm bảo khi γ\* chọn trên pilot.
  - Lỗi nhẹ không sửa: việc xem kiểm tra phát hiện trong mẫu trên pilot không nhắc ở §5.2 và §6.3, vì đã có ở §9 và S2.3.
  - Còn lại: tóm tắt khoảng 270 từ, vượt mức 250 thường gặp của IEEE; cắt khi chọn tạp chí.
- **Căn cứ:** bản đầy đủ `manuscript/en/` (commit `7d9dbdf`). Mọi số trong bản này đã đối chiếu với run `results/cascade-eval/20261103-013308_seed0`.

## 1. Mục tiêu và DoD

Xong khi có:
1. `manuscript/en-short/main/`: bài chính. PDF dựng bằng `python -X utf8 manuscript/scripts/build_pdf.py manuscript/en-short/main` (IEEEtran journal, hai cột, 10 pt) có **≤ 15 trang**, tính cả tài liệu tham khảo. Script báo 0 ký tự thiếu và 0 citation chưa định nghĩa.
2. `manuscript/en-short/supplement/`: tài liệu bổ sung, chứa mọi bảng và đoạn chi tiết bị cắt khỏi bài chính mà bản đầy đủ có. Dựng bằng cùng script.
3. Kiểm số bằng script: mọi số thập phân và số có dấu phẩy ngăn nghìn trong `en-short/` đều xuất hiện trong `en/`. Mọi hàng bảng copy từ `en/` giữ nguyên từng ô.
4. Các điểm làm yếu thông điệp vẫn nằm trong tóm tắt, mở đầu và kết luận của bài chính:
   - M1k;
   - cổng ngẫu nhiên;
   - γ theo split bằng 2;
   - đảo chiều ở α = 0,05;
   - mọi bộ dò bỏ sót quá nửa số run lỗi;
   - mô hình chi phí thấp hơn hóa đơn.
5. Bản đầy đủ `manuscript/en/` giữ nguyên làm hồ sơ.

## 2. Giả định và ẩn số

- **Đã giải bằng dựng thử:** bản đầy đủ ở khổ này chiếm 19 trang (`manuscript/build/en.pdf`), nên cần bớt khoảng 4 trang, tức khoảng 20%.
- **Giả định:** tạp chí đích dùng khổ hai cột giống IEEEtran và cho nộp tài liệu bổ sung không tính trang. Khi chọn tạp chí (Q5) phải dựng lại theo template thật.
- **Chưa biết:** tạp chí có tính tài liệu tham khảo vào 15 trang hay không. Plan tính vào để an toàn.

## 3. Phương án

- (a) **Chọn:** rút từng mục từ bản đầy đủ, giữ nguyên cấu trúc mục 1–10 để tham chiếu chéo ít đổi.
  - Chuyển sang tài liệu bổ sung: các bảng mô tả (độ trễ, theo scaffold, hồ sơ điểm, PFA khớp), danh sách ô PFA > α, chi tiết lịch sử run và pilot, bảng related work đầy đủ, prompt (phụ lục A).
- (b) Viết lại từ đầu theo outline mới: tốn hơn và dễ làm rơi các điều kiện mà review đã đòi.
- (c) Giao song song cho subagent theo mục: nhanh hơn, nhưng giọng văn và tham chiếu chéo khó đồng bộ. Không chọn, vì §7 CLAUDE.md đòi tổng hợp lại; với khoảng 12 nghìn từ, một người viết vẫn kịp.

## 4. Các bước và checkpoint

1. Script dựng PDF `manuscript/scripts/build_pdf.py` và build thử bản đầy đủ. Đầu ra: 19 trang. Đã xong.
2. Rút mục 0–4 và tạo S1 (related work đầy đủ). Checkpoint: build bài chính một phần.
3. Rút mục 5–7, chuyển bảng và chi tiết sang S2–S4. Checkpoint: build.
4. Rút mục 8–10. Build, và lặp cắt tới khi ≤ 15 trang.
5. Kiểm số (DoD 3) và kiểm các điểm làm yếu thông điệp (DoD 4) bằng script.
6. Review độc lập bằng subagent: so `en-short` với `en` để tìm điều kiện bị rơi và câu overclaim. Sửa theo kết quả.
7. Commit, cập nhật decisions và CLAUDE.md.

## 5. Chi phí và điểm dừng

- Không chạy thí nghiệm, không tốn tiền API. Viết khoảng 12 nghìn từ, ước 1–2 giờ.
- Điểm dừng: nếu sau bước 4 vẫn hơn 15 trang mà chỉ còn cách bỏ một kết quả hậu nghiệm làm yếu thông điệp, dừng lại hỏi user. Các điểm ở DoD 4 không được bỏ.

## 6. Pre-mortem

Khả năng hỏng cao nhất: rút gọn làm rơi điều kiện hoặc giới hạn (hậu nghiệm, độ lệch so với plan, tiền định γ\*), khiến bài đọc mạnh hơn dữ liệu. Phòng ở bước 5 (kiểm bằng script) và bước 6 (review độc lập có danh sách điều kiện cần giữ).

## 7. Review 3 vòng của plan

- **Vòng 1 (đúng/sai):**
  - Con số 19 trang lấy từ log build: `manuscript/build/en/paper.log`, dòng "Output written … 19 pages".
  - Plan không thêm số liệu mới.
- **Vòng 2 (thiết kế):**
  - Phương án (a) là cách đơn giản nhất đạt mục tiêu.
  - DoD 1–4 đều đo được bằng script hoặc grep.
  - Ẩn số còn lại là template thật của tạp chí, chỉ giải được khi có Q5.
- **Vòng 3 (phản biện):**
  - Reviewer có thể hỏi vì sao bảng PFA khớp nằm ở tài liệu bổ sung. Trả lời: các số chính của nó vẫn nằm trong văn bản §7.6, còn bảng đầy đủ ở S3.
  - Cỡ 10 pt của IEEEtran có thể khác template thật, nên số trang có thể đổi. Đây là giới hạn đã nêu ở mục 2.
