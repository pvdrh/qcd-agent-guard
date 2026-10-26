# Pre-registration — Phần B, bổ sung 4 (amendment 4)

- **Trạng thái:** ĐÃ CHỐT ngày 2026-10-26. User duyệt câu chữ ở ⏸ D4 của plan `plans/2026-10-26-amendment-3.md` (quyết định #25; nguyên văn ở `manuscript/review-log.md`, mục "Amendment 3"). Đây là cách đọc đăng ký sau khi đã thấy số.
- **Bổ sung cho:** amendment 3 `preregistration-part-b-amendment-3.md` (cùng thư mục), mục F3.8. Amendment 3 giữ nguyên.
- **Thời điểm:** sau run đánh giá E3 (`results/p4-amend3-eval/20261026-113849_seed0`) và báo cáo số liệu `report.md` (cùng thư mục).
- **Đã thấy:** mọi kết quả X1–X5, gồm A_ngắn của mọi phương pháp ở X2. Ở phạm vi gộp, không phương pháp nào có A_ngắn lớn hơn 0,5; với M1, A_ngắn = 0,330 [0,259; 0,406].
- **Tính chất:** cách đọc **đăng ký sau khi đã thấy số**. Bài nêu điều này ở mọi chỗ dùng cách đọc dưới đây. Không thêm phân tích, metric hay run nào; không đổi số nào đã có.

## G1 — Cách đọc bổ sung cho A_ngắn (amendment 3 F3.4, F3.8)

1. **Mô tả.** A_ngắn nhỏ hơn 0,5, với CI không chứa 0,5, nghĩa là: trên các cặp cùng nhóm (scaffold, task) mà run F⁺ ngắn hơn run S, điểm cả run M_r của phương pháp xếp run S trên run F⁺ ở nhiều cặp hơn chiều ngược lại.
2. **Giới hạn của điểm cả run.** M_r là max của thống kê theo step trên toàn run (F3.1), nên một run dài hơn có nhiều step hơn để thống kê đạt giá trị lớn. A_ngắn không tách được phần do cách tính điểm này khỏi phần do tín hiệu.
3. **Hệ quả cho câu đọc của F3.8.** Trên tập cặp của A_ngắn, số liệu không cho thấy tín hiệu ngoài độ dài theo nghĩa của F3.8. Câu này không nói gì về báo động online theo ngưỡng; phần đó thuộc X1.
4. **Phạm vi.** Cách đọc áp cho mọi phương pháp ở X2. Với B0, A_ngắn bằng 0 theo cấu tạo (F3.4). Các giới hạn của F3.8 vẫn giữ: model thay đổi trong nhóm, tập A_ngắn có 194 cặp, SWE-agent không có nhóm nào.

## Ảnh hưởng

- Không đổi số liệu nào.
- Bảng sai lệch so với pre-registration (mục 6.9) thêm một dòng cho amendment 4. Mục 9.5 nêu đây là cách đọc chọn sau khi thấy kết quả.
