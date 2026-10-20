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

## #2 — Định nghĩa "change" (2026-10-20)

- **Quyết định:** τ = thời điểm agent mắc lỗi quyết định (decisive error) trong một session.
- **Metric chính:** tỷ lệ phát hiện trước lock-in ở mức PFA mỗi session ≤ α; kèm EDD và chi phí (ms/bước, $/session).
- **Nguồn nhãn τ (kiểm chéo):** chèn lỗi bán tổng hợp; LLM gán nhãn trên trajectory có nhãn resolved, kèm human check một mẫu; pushback/interrupt trên SWE-chat (chỉ dùng để validate ngoài).
- **Phương án đã cân nhắc:** (a) chỉ trong session — **được chọn**; (b) trong session + RQ phụ tầng eval trên AIDev; (c) lượt pushback đầu tiên trên SWE-chat; (d) chỉ tầng eval.
- **Lý do:** khớp với #0 (giám sát ở harness); phạm vi gọn; nhãn kiểm chứng được.
- **Hệ quả:** tầng eval (AIDev) ra khỏi phạm vi chính, có thể để ở Future Work.

## #3 — Tín hiệu đầu vào (2026-10-20)

- **Quyết định:** 3 kênh, không gọi LLM lúc chạy.
  - Artifact code: delta lint/type; pass/fail test; sửa/xóa assert, thêm skip; delta semgrep; self-overwrite; kích thước diff.
  - Process: exit code; lệnh lặp; lỗi lặp; cycle rate kiểu FSM.
  - Bám yêu cầu: trùng lặp từ vựng với mô tả task.
- **Phương án đã cân nhắc:** (a) 3 kênh không LLM — **được chọn**; (b) chỉ artifact code; (c) 3 kênh + embedding nhỏ chạy CPU.
- **Lý do:** kênh artifact là điểm khác biệt so với Dubey (2608.02464, chưa xác minh); giữ đúng ràng buộc (c) của #0.
- **Hệ quả:** plan thực nghiệm phải có ablation từng kênh và đo độ trễ từng kênh.

## #4 — Ngôn ngữ viết paper (2026-10-20)

- **Quyết định:** song ngữ — viết bản tiếng Việt trước, sau đó dịch sang tiếng Anh.
- **Phương án đã cân nhắc:** tiếng Anh; tiếng Việt; song ngữ — **được chọn**.
- **Hệ quả:** glossary phải có cột thuật ngữ cho cả hai ngôn ngữ; ngôi viết (#1) áp dụng cho bản tiếng Việt, bản tiếng Anh theo quy định venue (chờ Q4).

## #5 — Loại venue (2026-10-20)

- **Quyết định:** nộp tạp chí hướng Software Engineering (không phải hội nghị).
- **Phương án đã cân nhắc:** hội nghị SE (+/- arXiv sớm); hội nghị ML; venue trong nước; tạp chí SE — **được chọn** (user).
- **Hệ quả:** bản nộp là tiếng Anh (#4); cần thực nghiệm đầy đủ hơn hội nghị (nhiều dataset, ablation, mục threats to validity); chu kỳ review dài nên rủi ro bị preprint khác vượt trước cao hơn.

## #6 — Preprint arXiv (2026-10-20)

- **Quyết định:** đưa preprint lên arXiv ngay khi có kết quả chính.
- **Phương án đã cân nhắc:** đưa ngay khi có kết quả chính — **được chọn**; không đưa; quyết sau.
- **Lý do:** lĩnh vực có nhiều preprint mới (2026-08 → 2026-10) nên cần giữ tính mới.
- **Hệ quả:** trước khi đăng phải kiểm tra chính sách preprint của tạp chí đích (Q5); plan cần một mốc "kết quả chính" rõ ràng để kích hoạt việc đăng.

---

## Đang chờ quyết định (chưa đánh số)

- **Q5 — Tạp chí cụ thể:** quyết sau, khi có kết quả sơ bộ (user, 2026-10-20). Tạm thời viết plan theo chuẩn tạp chí SE chung.
