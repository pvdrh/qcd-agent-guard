# Plan — Điểm LLM liên tục từ logprobs: kiểm trực tiếp giả thuyết "trần điểm"

- **Trạng thái:** không thực hiện. User quyết không nạp thêm tiền DeepSeek (#36, 2026-11-03). Giữ lại làm hướng tiếp theo. Claude đã tự duyệt nội dung theo #34; số dư lúc đó 3,75 USD.
- **Căn cứ:** báo cáo `docs/2026-11-03-llm-cascade/report.md` §2.6 và §3; bản thảo `manuscript/en/08-discussion.md` §8.1.
- **Tính chất:** thí nghiệm tiếp nối, thiết kế **sau** khi thấy kết quả chính. Phần chốt dưới đây được chốt trước khi chấm.

## 1. Mục tiêu và DoD

**Giả thuyết (từ §8.1).** Điểm nguyên 0–100 bão hòa: 12% run S có điểm 100. Hệ quả là ngưỡng conformal của L nằm ở trần trong 84–85/100 ô, và phát hiện của L ở α nhỏ bị chặn bởi độ phân giải của thang điểm. Nếu giả thuyết đúng, điểm liên tục sẽ làm phát hiện của L ở α = 0,05 tăng, và phần cổng M1 đóng góp thêm sẽ nhỏ đi.

**Điểm liên tục.**
- Cùng prompt v1 và cùng model. Đặt temperature 1, `logprobs: true`, `top_logprobs: 20`.
- E[p] = Σ P(t)·int(t) / Σ P(t), lấy trên các token số nguyên 0–100 trong top-20 của token đầu tiên.
- Thử 6 prompt ngày 2026-11-03 cho thấy hai điều:
  - ở temperature 1, API trả phân phối thật;
  - ở temperature 0, API trả 0/−9999, nên không dùng được.

**Xong khi có:**
1. File `…/llm/deepseek-flash-v1-t1lp/scores.jsonl` phủ mọi step S và F⁺. Ngoài step bị từ chối, thiếu ≤ 0,5%. Mỗi dòng ghi E[p], tổng xác suất của token số (`num_mass`), và top-20.
2. Run `results/cascade-eval/<ts>` (`code_dirty: false`) có Lc, L2c, Cc_0,5, so cùng M1, B0, L, C0,5. Thủ tục hiệu chỉnh, fold và seed như cũ.
3. Phụ lục cho báo cáo và mục 7.6 trong bản thảo. Số kiểm bằng script.

## 2. Giả định và ẩn số

- Top-20 phủ gần hết xác suất của token số. Đo bằng `num_mass`.
  - Dừng nếu trung bình < 0,9 sau 5.000 lời gọi.
  - Step có `num_mass` < 0,5 tính là thiếu.
- Cache theo tiền tố có thể còn ấm từ lượt trước (chưa biết), nên chi phí trong khoảng 3–9 USD.
- Bộ lọc nội dung có thể từ chối lại đúng 61 step cũ. Quy tắc như cũ.
- Ở temperature 1, văn bản trả lời được lấy mẫu ngẫu nhiên, nhưng không dùng tới. Chỉ dùng phân phối của token đầu.

## 3. Phương án đã cân nhắc

- **(a) E[p] từ logprobs (chọn):** một lượt gọi, chi phí như lượt chính.
- **(b) Lấy mẫu K lần rồi lấy trung bình:** tốn gấp K lần.
- **(c) Đổi thang điểm, ví dụ 0–1000:** phải đổi prompt, cần pilot mới, và vẫn rời rạc.

## 4. Thiết kế đánh giá (chốt trước khi chấm)

**Detector:**
- Lc: s = E[p].
- L2c: s = min(E[p]_{k−1}, E[p]_k).
- Cc_0,5: cổng như C0,5, γ\* = 0,5 giữ nguyên (không chọn lại).

**Họ kiểm định tiếp nối** (α = 0,05; hai phía; Holm trong họ):
1. Lc − L: thang liên tục có tăng phát hiện ở α nhỏ không.
2. Lc − M1.
3. Cc_0,5 − Lc: cổng còn thêm phát hiện không khi đã hết hòa điểm.

α = 0,1 và L2c: chỉ mô tả.

**Mô tả cơ chế:** số ô có ngưỡng ở ≥ 99,5 và hồ sơ E[p] trên run S/F⁺, dùng hàng `threshold` và `profile` có sẵn.

**Cách đọc định trước:**
- Giả thuyết được ủng hộ nếu Lc − L > 0 có ý nghĩa ở α = 0,05.
- Nếu Lc − L ≤ 0, hoặc không có ý nghĩa, ghi là không ủng hộ, và sửa §8.1 theo hướng đó.

## 5. Các bước

1. **Code + test (TDD).**
   - `llm_monitor`: tham số `--variant t1lp` (body thêm temperature 1, logprobs; ghi E[p], `num_mass`, top-20).
   - Hàm `expected_score(top)`, có test.
   - `cascade`: đọc biến thể; thêm detector Lc, L2c, Cc.
   - Họ kiểm định tiếp nối là hàng riêng, không đổi họ chính.
2. Thử 50 run (khoảng 2.000 lời gọi). Checkpoint: `num_mass` trung bình ≥ 0,9; chi phí ngoại suy ≤ 10 USD.
3. Chấm toàn bộ, rồi chạy đánh giá.
4. Viết phụ lục báo cáo và mục 7.6; sửa §8.1 và tóm tắt theo kết quả, cả khi kết quả âm.

## 6. Chi phí và điểm dừng

- DeepSeek ≤ 10 USD. Tổng cả hướng #34 ≤ 20 USD, dưới trần 30 USD.
- Cần user nạp thêm khoảng 10 USD.
- Thời gian khoảng 1,5 giờ.

## 7. Pre-mortem

- **Thất bại khả dĩ nhất:** mô hình rất chắc chắn ở cả run S có lỗi tạm thời, nên E[p] vẫn sát 100 trên những run S đó, và ngưỡng vẫn cao. Khi đó giả thuyết bị bác. Kết quả này vẫn có giá trị, vì cho thấy vấn đề nằm ở xếp hạng run chứ không ở độ phân giải. Phòng bằng cách báo cáo cả hai chiều như mục 4.
- **Rủi ro thứ hai:** chọn thêm biến thể sau khi thấy số. Phòng bằng cách chốt mục 4 trước khi chấm, không thêm detector nào khác.
