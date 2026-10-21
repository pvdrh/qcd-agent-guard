# Pre-registration — Phần B, bổ sung 1 (amendment 1)

- **Trạng thái:** BẢN NHÁP, chờ user duyệt cùng thiết kế P3. Khi duyệt sẽ ghi quyết định #16.
- **Bổ sung cho:** `docs/2026-10-21-p2-design/preregistration-part-b.md` (bản chốt, commit `36dbd4c`). File gốc giữ nguyên.
- **Thời điểm:** trước mọi bước của P3.
  - Chưa có run nào tính metric theo nhãn trên bất kỳ fold nào, kể cả inner CV. `results/` chưa có run `p3-*`.
  - Theo yêu cầu của Phần B §10: **chưa thấy kết quả nào trên tập test.**
- **Nguồn:** thiết kế P3 `docs/2026-10-21-p3-design/design.md` và vòng review phản biện của thiết kế đó (§10).
- **Không đổi:** các phương pháp so sánh, dữ liệu train, thống kê, cách hiệu chỉnh, ngân sách và mục tiêu tune, metric, endpoint chính, kiểm định, phân tích độ nhạy.

## E1 — Điểm dừng (i) (Phần B §9)

**Bản chốt ghi:** kiểm từng scaffold. Chia các task của fold hiệu chỉnh làm hai nửa (seed 0). Hiệu chỉnh trên nửa thứ nhất (mỗi task 1 run), đo PFA theo trọng số task trên nửa thứ hai. Nếu cận dưới của CI bootstrap theo cụm > α: dừng và debug bằng `superpowers:systematic-debugging`.

**Chưa ghi:**
- kiểm những phương pháp nào;
- seed của model, của việc rút run và của U;
- kiểm riêng từng fold hay gộp 5 fold hiệu chỉnh;
- mức α nào;
- xử lý fold có h = +∞;
- làm gì sau khi debug.

**Làm rõ** (user chọn ngày 2026-10-21):
1. **Phương pháp:** mọi phương pháp có hiệu chỉnh conformal: M1, M2, B0, B1, B2, B3, B4.
2. **Seed:** dùng seed 0 cho model, cho việc rút 1 run mỗi task và cho U. Seed 1–4 được báo kèm, không dùng để quyết định dừng.
3. **Mức α:** 0,05 và 0,1.
4. **Chia đôi.** Với outer fold k, fold hiệu chỉnh c = (k+1) mod 5:
   - lấy các task có ≥ 1 run S trong fold c, sắp theo tên;
   - xáo bằng `random.Random(f"0:{c}")`;
   - ⌈n/2⌉ task đầu là nửa hiệu chỉnh, phần còn lại là nửa đo.
5. **Đơn vị:** một phép kiểm cho mỗi (phương pháp, scaffold, α), gộp các fold hiệu chỉnh của 5 outer fold.
   - Chỉ gộp fold có h hữu hạn. Không fold nào có h hữu hạn → ô ghi "không kiểm được", không phải "đạt".
   - **Lý do gộp:** nửa fold của SWE-agent chỉ có khoảng 7–12 task, của Terminus2 khoảng 10–16 task (`results/p2-design-stats/20261021-094740_seed0`).
   - **Lý do chỉ gộp fold có h hữu hạn:**
     - fold có h = +∞ cho PFA = 0 theo định nghĩa, nên gộp vào sẽ làm loãng phép kiểm;
     - h hữu hạn hay không chỉ phụ thuộc số task của nửa hiệu chỉnh, không phụ thuộc thống kê, nên việc loại không làm lệch PFA.
     - Ngoại lệ: h = +∞ do run lỗi (E2) được đếm riêng.
6. **PFA và CI:**
   - với mỗi task t của nửa đo, PFA_t = tỷ lệ run S của scaffold đó thuộc t có báo động;
   - PFA = trung bình PFA_t trên mọi task của các fold được gộp;
   - CI 95% tính bằng bootstrap percentile theo task, 10.000 lần, seed 0.
7. **Phản ứng khi điểm dừng kích hoạt:**
   - debug bằng `superpowers:systematic-debugging`;
   - tìm thấy lỗi code: sửa, chạy lại P3 từ bước bị ảnh hưởng, ghi vào bài;
   - không tìm thấy lỗi: báo user, giữ nguyên ngưỡng và thủ tục, chạy tiếp, ghi vào bài;
   - mọi thay đổi thủ tục sau đó phải viết thành amendment mới, vì fold hiệu chỉnh của outer fold này là fold test của một outer fold khác.
8. **Giới hạn (bài sẽ nêu):**
   - phép kiểm chỉ bắt lỗi cài đặt thô;
   - CI chỉ phản ánh độ biến thiên của nửa đo, không phản ánh độ biến thiên của nửa hiệu chỉnh;
   - hai nửa exchangeable theo cách chia, nên phép kiểm không phát hiện được vi phạm exchangeability (A6 của plan);
   - ở α = 0,05, SWE-agent và nhiều khả năng cả Terminus2 không kiểm được.

## E2 — Run lỗi và cấu hình lỗi (Phần B §9)

**Bản chốt ghi:** phương pháp lỗi khi chạy một run thì trên run S tính là có báo động, trên run F⁺ tính là bỏ lỡ, và báo số lượng.

**Bổ sung:**
1. **"Lỗi" chỉ gồm ngoại lệ dự kiến:**
   - NaN trong thống kê, mà lõi detector báo thành lỗi (Phần B, nhóm B, điểm 14);
   - lỗi khi chấm một episode trong code của Dubey.
   - Ngoại lệ khác là lỗi code, được sửa trước khi lấy kết quả.
2. **Run S lỗi:**
   - khi hiệu chỉnh và khi tính mục tiêu tune: M = +∞;
   - khi đo PFA: tính là có báo động, kể cả khi h = +∞.
3. **Run F⁰ lỗi:** không tính vào tỷ lệ báo động của F⁰; báo số lượng.
4. **Lỗi khi fit cả một cấu hình** (ví dụ ước p1 khi tập train không có step sau thay đổi nào có `p_err`):
   - khi tune: mục tiêu của cấu hình đó ở split đó = 0; báo số lượng;
   - khi train lại với cấu hình đã chọn: dừng và hỏi user.

## E3 — Đính chính câu lý do ở Phần B §4

- Phần B §4, mục "Riêng B4", viết: "Vì ngưỡng và u_min đều theo scaffold, cách chọn này cũng tối đa hóa mục tiêu gộp."
- Câu này không đúng khi tỷ lệ run F⁺ giữa các scaffold khác nhau giữa các inner fold. Khi đó, tối đa hóa trung bình tỷ lệ phát hiện của từng scaffold không đồng nghĩa với tối đa hóa trung bình của tỷ lệ phát hiện gộp.
- Quy tắc chọn u_min giữ nguyên. Chỉ câu lý do được đính chính.

## Ảnh hưởng

- Không đổi số liệu nào đã có, vì P3 chưa chạy.
- Thiết kế P3 cài đặt các điểm trên ở §5: E1 ở D11; E2 ở D8 và D14; E3 ở D5.
