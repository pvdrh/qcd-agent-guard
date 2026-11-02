# Pre-registration — Phần B, bổ sung 6 (amendment 6): không thực hiện G7 (phiên thật)

- **Trạng thái:** ĐÃ CHỐT 2026-11-02 (user duyệt câu chữ). Việc bỏ G7 là lựa chọn của user ngày 2026-10-29 (#31).
- **Bổ sung cho:** amendment 5, `docs/2026-10-26-p5-design/preregistration-part-b-amendment-5.md`, mục G7. File amendment 5 giữ nguyên.
- **Căn cứ thủ tục:** amendment 5 G9. Sau run RQ4, mọi thay đổi phạm vi phải viết thành amendment 6, ghi rõ "đã thấy kết quả RQ4" và hỏi user.
- **Phạm vi:** chỉ G7. Không đổi G1–G6, G8, G9.

## 1. Thay đổi

G7 ("Phiên thật, chỉ mô tả") **không được thực hiện**:
- không tổng hợp log của plugin trên phiên dùng thật của user;
- không tạo run `p5-real-sessions` nào từ log phiên thật;
- bài không báo p50, p95, p99 của phiên thật.

## 2. Lý do

User không có đủ thời gian cho đợt dùng thật tối thiểu 3 ngày làm việc (plan P5, Task 14 Step 4). Lý do không đến từ một con số nào.

User được đưa ba phương án:
- (A) rút ngắn đợt đo đến hết 2026-10-30;
- (B) rút ngắn đến hết 2026-10-29;
- (C) bỏ G7.

User chọn C.

## 3. Đã thấy trước khi đổi

- Toàn bộ kết quả RQ4 (báo cáo `docs/2026-10-27-p5-results/report.md`, #30).
- Thời gian từng phần của phép phát lại, run `results/p5-real-sessions/20261027-180820_seed0` (#30, quyết định 3).
- 12 dòng log của phép thử cài đặt có báo động bắt buộc (`docs/2026-10-29-p5-results/cai-dat.md`): `t_total_ms` từ 107 đến 663.
- 2 dòng log đầu tiên của phiên dùng thật (2026-10-29, 20:30:55 và 20:31:08): `t_total_ms` 187 và 179, chế độ observe, không lỗi.
  - Hai dòng này không được báo như kết quả.

## 4. Ảnh hưởng

- **Không đổi:** mọi số của RQ4 (G1–G6), gồm PFA, tỷ lệ báo động và độ trễ tính toán khi phát lại. G7 chỉ là phần mô tả: không có ngưỡng hay quy tắc nào dựa trên nó (G7, ý 5).
- **Mất:** phép kiểm "phép phát lại có đại diện cho chạy thật không" (G7, ý 4). Bài ghi giới hạn:
  - độ trễ tính toán chỉ đo khi phát lại transcript TB2;
  - chưa đo trên phiên dùng thật.
- **Run `results/p5-real-sessions/20261027-180820_seed0`:** giữ như #30 đã duyệt. Run được đặt tên theo hàm của G7, nhưng nguồn là log observe của phép phát lại (`params.json` ghi `log_dir`). Khi trích, ghi rõ là số phát lại, không phải phiên thật.
- **Phép thử cài đặt** (Task 14 Step 3, `cai-dat.md`) không thuộc G7. Đó là phép kiểm chức năng (cài qua marketplace, 3 chế độ), không phải kết quả độ trễ. Nếu đưa vào bài, chỉ đưa như vậy.

## 5. Review 3 vòng

- **Vòng 1 (đúng/sai):**
  - các số ở mục 3 khớp `cai-dat.md` mục 2 và log `~/.claude/plugins/data/qcd-monitor-qcd-monitor/log/2026-10-29.jsonl` (2 dòng);
  - trích G7 (ý 4, 5) và G9 khớp amendment 5 dòng 466–473 và 489–492.
- **Vòng 2 (thiết kế):**
  - **Phương án đơn giản hơn:** chỉ ghi quyết định mà không viết amendment. Phương án này trái G9, vì bỏ một mục đã đăng ký là thay đổi phạm vi.
  - **Phương án rút ngắn (A, B):** vẫn giữ được G7 với cỡ mẫu nhỏ, nhưng user đã chọn C.
  - **Đối chiếu quyết định:**
    - #26 (design §1 "đo trên phiên dùng thật") được thay một phần bởi #31;
    - #30 (run phát lại) giữ nguyên.
- **Vòng 3 (phản biện):**
  - **Câu khó nhất:** "độ trễ phát lại có đúng với lúc dùng thật không?". Bài không trả lời được và ghi là giới hạn.
  - **Có bỏ G7 vì thấy số xấu không?** Không. Hai dòng phiên thật (187 và 179 ms) nằm dưới ngân sách 200 ms, nên không có số xấu nào để né. Lý do bỏ là thời gian, như ghi ở mục 2.
