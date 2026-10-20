# Sổ quyết định

Nguồn sự thật cho mọi quyết định của đề tài. Đánh số tăng dần; quyết định bị thay thế thì ghi "bị thay bởi #N", không xóa.

---

## #0 — Hướng đề tài và trọng tâm đóng góp (2026-10-19)

- **Quyết định:** Đề xuất mô hình quickest change detection (QCD) kiểm tra chất lượng mã nguồn do AI coding agent sinh ra, chạy ở tầng harness/eval.
- **Trọng tâm đóng góp:** mô hình được train để phù hợp ràng buộc realtime/nhẹ của harness (phương án c).
- **Phương án đã cân nhắc:**
  - (a) Học phân phối tín hiệu riêng của code AI sinh ra (learned likelihood ratio).
  - (b) Thích nghi theo từng agent/repo.
  - (c) Ràng buộc realtime/nhẹ trong harness — **được chọn** (user, 2026-10-19).
- **Đóng gói:** Claude Code plugin (hook + skill), publish lên Claude plugin marketplace — **được chọn** thay cho VS Code extension (user, 2026-10-19).
- **Hệ quả cho plan:** detector không được gọi LLM lúc chạy; mọi plan thực nghiệm phải có ngân sách độ trễ mỗi tool call và đo chi phí thật.

## #1 — Ngôi viết (tạm thời)

- **Quyết định:** ngôi ẩn (giữ nguyên từ CLAUDE.md §10).
- **Trạng thái:** tạm thời — chờ chốt ngôn ngữ viết paper và venue (xem mục chờ quyết định Q3).

---

## Đang chờ quyết định (chưa đánh số)

- **Q1 — "Change" là gì:** đề xuất τ = thời điểm lỗi quyết định trong session; metric chính là tỷ lệ phát hiện trước lock-in ở mức xác suất báo động giả mỗi session ≤ α. Xem `docs/2026-10-19-qcd-related-work/related-work.md` §3.
- **Q2 — Tín hiệu đầu vào:** đề xuất 3 kênh (artifact code, process, bám yêu cầu), không gọi LLM. Xem cùng file §4.
- **Q3 — Ngôn ngữ viết paper và venue mục tiêu:** chưa thảo luận.
