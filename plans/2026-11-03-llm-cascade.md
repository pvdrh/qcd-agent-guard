# Plan — Bộ giám sát hai tầng (M1 → DeepSeek) có hiệu chỉnh conformal

- **Trạng thái:** Claude tự duyệt theo ủy quyền của user (#34), 2026-11-03. Thay plan P5 và plan arXiv (dừng hẳn).
- **Hạn:** 2026-11-03 (user).
- **Thực thi (2026-11-03):** bước 0–6 xong (#35).
  - Run chính `results/cascade-eval/20261103-013308_seed0`.
  - Báo cáo `docs/2026-11-03-llm-cascade/report.md`, user duyệt 2026-11-03 (#36).
  - Bản thảo `manuscript/en/` mục 0–10. Số đã đối chiếu bằng script ở scratchpad; bảng kết quả sinh từ `render.py`.

## 1. Mục tiêu và tiêu chí xong (DoD)

Câu hỏi nghiên cứu:
- **RQ1.** LLM đọc prefix trajectory (DeepSeek, không train) phát hiện thời điểm lỗi tốt đến đâu, khi đặt dưới cùng thủ tục hiệu chỉnh có đảm bảo PFA như M1 và B0–B4?
- **RQ2.** Bộ hai tầng (M1 mở cổng → LLM xác nhận) đạt tỷ lệ phát hiện bao nhiêu so với LLM-only và M1, với bao nhiêu lời gọi LLM?
- **RQ3.** Đường chi phí–phát hiện theo mức cổng γ; độ trễ phát hiện; theo scaffold.

Xong khi có:
1. `scores.jsonl` của `deepseek-flash` cho mọi run S và F⁺ `include` (thiếu ≤ 0,5% lời gọi, ghi rõ).
2. Run `results/cascade-eval/<ts>_seed0` với `code_dirty: false`: bảng phát hiện, PFA (theo run và theo trọng số task), báo sớm, EDD, số lời gọi và chi phí USD mỗi run, cho M1, B0, L, L2, C_γ; kiểm định hoán vị theo task (Holm) cho họ chính.
3. Báo cáo `docs/2026-11-03-llm-cascade/report.md` qua review 3 vòng.
4. Bản thảo tiếng Anh `manuscript/en/` đủ các mục, số khớp run (kiểm bằng script).

## 2. Giả định và ẩn số

- Nhãn τ của CodeTraceBench do người gán (theo bài gốc 2604.11641, κ = 0,73; chưa xác minh lại).
- DeepSeek trả điểm số nguyên ổn định ở temperature 0; điểm có thể bị hòa nhiều → phá hòa bằng U theo run (như cũ).
- Ẩn số đã giải: API chạy, chế độ không thinking hoạt động, cache theo tiền tố có báo cáo token (thử 2026-11-02).
- Ẩn số còn lại, giải bằng pilot: tỷ lệ trả lời đúng định dạng, chi phí mỗi run, có tín hiệu hay không.

## 3. Phương án đã cân nhắc

- (a) LLM-only chấm mọi step: đơn giản, đắt nhất, là tham chiếu.
- (b) **Hai tầng AND (chọn):** chỉ gọi LLM khi M1 CUSUM ≥ γ; thống kê c_k = p_k khi cổng mở, ngược lại −1. Ngưỡng cuối conformal trên run S của fold hiệu chỉnh → đảm bảo PFA biên ≤ α cho cả chuỗi vì γ cố định trước.
- (c) Trộn điểm học được (stacking M1 + LLM): có thể mạnh hơn nhưng cần train thêm trên fold train và thêm một lớp lựa chọn; để làm hướng tiếp nếu còn thời gian, không thuộc họ kiểm định.
- (d) Đổi dataset: không làm; CodeTraceBench có nhãn người và toàn bộ pipeline/baseline đã có.

## 4. Thiết kế đánh giá (chốt trước khi chạy đầy đủ)

- Fold, vai trò outer (test k, hiệu chỉnh (k+1) mod 5), 5 seed, 1 run S mỗi task khi hiệu chỉnh, α ∈ {0,05; 0,1}, ngưỡng theo scaffold: như P3/P4 (`qcd/detect.py`, `p3.calibrate`).
- M1 và B0: thống kê đã lưu ở `data/processed/.../p3/final-20261022-001051/predictions.parquet` (vai trò cal/test).
- **L:** s_k = p_k (điểm LLM 0–100). **L2** (độ nhạy): s_k = min(p_{k−1}, p_k).
- **C_γ:** s_k = p_k nếu W_k^{M1} ≥ γ, ngược lại −1; γ ∈ {0, 0,5, 1, 2, 4, 8} (lưới cố định). Số lời gọi = số step có cổng mở cho tới báo động hoặc hết run.
- **γ chính (γ\*)**: chọn trên 120 run pilot theo tiêu chí chi phí, không nhìn kết quả phát hiện: γ nhỏ nhất làm cổng mở ở ≤ 25% số step của run S trong pilot (trung bình qua outer, seed). Ghi γ\* vào params trước khi chạy đánh giá.
- **Họ kiểm định chính (α = 0,1; Holm):** Δ phát hiện L − M1, C_γ\* − M1, L − B0, C_γ\* − B0 và C_γ\* − L, cả năm đều p hai phía. (Sửa 2026-11-03, trước khi chạy đánh giá đầy đủ: bản đầu ghi một phía cho bốn so sánh đầu, nhưng code `qcd/cascade.py` từ commit `3830700` dùng `metrics.perm_test` hai phía như P4; giữ hai phía vì chặt hơn.) Kiểm định hoán vị dấu theo task, như P4 (`qcd/metrics.perm_test`). α = 0,05 và các γ khác: mô tả.
- Chi phí: USD theo bảng giá DeepSeek ngày 2026-11-02 (giờ thấp điểm và cao điểm), token đo thật; với C_γ, token cache-miss ước bằng phần prompt mới kể từ lời gọi trước của chính run đó (cận trên hợp lý).

## 5. Các bước và checkpoint

0. **Kết quả pilot (2026-11-03):** 4.419 lời gọi, 10 không parse được (0,23%), 0,40 USD (giờ thấp điểm), 3 phút. γ\* = 0,5 (cổng mở ở 24,0% số step run S pilot; run `results/cascade-gamma/20261103-000441_seed0`). Kiểm tín hiệu trong mẫu (mô tả, không đổi thiết kế): phát hiện M1 0,26; L 0,35; L2 0,42; C0,5 0,45.
1. Pilot 120 run. Checkpoint: ≥ 99% trả lời parse được; chi phí ngoại suy ≤ 30 USD. Không đạt → dừng, sửa prompt/định dạng, loại task pilot khỏi đánh giá.
2. Chọn γ\* theo mục 4 trên pilot; ghi vào plan.
3. Chấm toàn bộ (2.226 run, ~95 nghìn lời gọi). Checkpoint: thiếu ≤ 0,5%.
   - Sửa 2026-11-03 (trước khi chạy đánh giá, khi chưa thấy kết quả): DeepSeek trả `400 Content Exists Risk` cho một số prompt (bộ lọc nội dung). Quy tắc: step bị từ chối và mọi step sau của run đó (prefix chứa đoạn bị chặn) ghi "refused", không gọi tiếp; khi đánh giá mang điểm gần nhất (như step không parse được) — đúng hành vi khi triển khai. Đếm và báo cáo riêng số step/run bị từ chối; trần 0,5% chỉ áp cho lỗi khác. Thêm phân tích độ nhạy mô tả: bỏ các run bị từ chối.
   - Nạp thêm 10 USD (user, 2026-11-03) sau khi tài khoản hết số dư ở 31.157 step.
4. Viết `qcd/cascade.py` + test (TDD: lọc vai trò fold, cổng, đếm lời gọi, chi phí), commit, chạy `results/cascade-eval`.
5. Báo cáo + review 3 vòng; review độc lập bằng subagent.
6. Bản thảo tiếng Anh; kiểm số tự động.

## 6. Chi phí và điểm dừng

- DeepSeek ≤ 30 USD (ước 10–20 USD). Thời gian chấm ~1 giờ, đánh giá vài phút CPU.
- Dừng sớm: nếu pilot cho thấy L phát hiện (ngưỡng trong mẫu 10% FPR trên run S pilot) không cao hơn rõ M1 trên cùng run, vẫn chạy đầy đủ (kết quả âm cũng là kết quả) nhưng đổi trọng tâm bài sang phân tích vì sao LLM monitor không đủ.

## 7. Pre-mortem

Khả năng thất bại cao nhất: điểm LLM nhiễu, run S cũng có điểm cao (agent nào cũng thử sai), nên ngưỡng conformal cao và phát hiện thấp như Failure-as-a-Process. Phòng: L2 (cần hai step liên tiếp) và cổng M1 (AND) giảm báo động giả; báo cáo trung thực cả khi âm. Rủi ro thứ hai: sửa thiết kế sau khi thấy số → mọi lựa chọn ở mục 4 chốt trước bước 3.
