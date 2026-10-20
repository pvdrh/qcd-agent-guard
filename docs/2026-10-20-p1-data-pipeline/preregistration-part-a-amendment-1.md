# Pre-registration — Phần A, bổ sung 1 (amendment 1)

- **Trạng thái:** ĐÃ CHỐT 2026-10-20. User chọn 3 điểm D1–D3 dưới đây, ghi ở quyết định #12.
- **Bổ sung cho:** `docs/2026-10-20-p0-probe/preregistration-part-a.md` (commit `1241f2a`). File gốc giữ nguyên.
- **Thời điểm:** trong P1, **trước** P2. Chưa có feature, model hay kết quả detector nào.
- **Nguồn phát hiện:** code review pipeline P1 (commit `532336e`), mọi phát hiện đều đã kiểm trên dữ liệu thật.
  - Phép so khớp với P0 không bắt được các lỗi này, vì `probe.py` có cùng cách xử lý.
- **Không đổi:**
  - định nghĩa τ (§3);
  - ngưỡng và bộ lọc ≥ 5 step, aligned, τ ≤ `step_count` (§5);
  - cách chia fold (§6);
  - split đánh giá (§7);
  - danh sách thông tin cấm (§8).

## D1 — §4: `solved` không rõ

- **Hiện trạng:** manifest có `solved` = null ở 106 run Terminus2/TB (`results.json` ghi `is_resolved` = None; lỗi `test_timeout` hoặc `parse_error`). Phần A chỉ định nghĩa S/F⁺/F⁰ khi `solved` là True/False, còn code cũ ép null thành False.
- **Bổ sung:**
  - Run có `solved` null không thuộc quần thể nào (không S, không F⁺, không F⁰) và bị loại khỏi mọi phép đo.
  - Số run này được báo cáo riêng.

## D2 — §1: trajectory trùng nhau

- **Hiện trạng:** một số dòng manifest khác `traj_id` (và khác nhãn `model`) nhưng chứa cùng một trajectory, chủ yếu mini-SWE-agent/TB với DeepSeek-V3.2 và DeepSeekChat. Một phần các nhóm trùng mang τ hoặc quần thể khác nhau.
- **Bổ sung:**
  - **Đơn vị** là một trajectory duy nhất. Hai run được coi là trùng khi các file trajectory (danh sách ở §2/§8) có nội dung giống hệt nhau. So bằng sha256 theo nội dung, không theo tên file.
  - **Phạm vi:** chỉ xét các run đã đạt bộ lọc §5 cộng với D1.
  - **Nhóm trùng có cùng τ và cùng quần thể:** giữ 1 run, ưu tiên run thuộc `verified`, sau đó `traj_id` nhỏ nhất theo thứ tự chữ.
  - **Nhóm có τ hoặc quần thể khác nhau:** loại cả nhóm. Tỷ lệ nhóm bất đồng được báo cáo như bằng chứng về nhiễu nhãn.

## D3 và các cải tiến adapter — §2

Phần A §2 cho phép cải tiến adapter để tăng tỷ lệ aligned, với điều kiện không dùng nhãn hay kết quả để chọn quy tắc, và mọi thay đổi phải ghi vào data card. Các thay đổi dưới đây đều dựa trên cấu trúc file.

| Scaffold | Quy tắc cũ (Phần A §2) | Quy tắc mới |
|---|---|---|
| OpenHands, SWE (D3, user chọn) | Log gọi LLM mới nhất: lịch sử + response cuối, trừ `finish` | Log có **nhiều tool call nhất** trong lịch sử `messages`; 1 step = 1 tool call trong lịch sử đó, trừ `finish`. Log mới nhất có thể đã bị tóm tắt (condensation). Nhiều log dài bằng nhau nhưng khác nội dung (artifact chứa nhiều lần chạy) thì không biết lần nào được gán nhãn → run không dùng được (`parse_error`). |
| OpenHands, TB | `sessions/sessions/<id>/events/N.json` | Thêm nguồn `agent-logs/<id>.json` (cả danh sách event trong 1 file, cùng schema), dùng khi không có thư mục `events/` |
| Mọi scaffold | Run không có file trajectory: mini-SWE-agent → `parse_error`; Terminus2 và OpenHands/TB → `count_mismatch` với 0 step | Mọi scaffold → `parse_error` |

**Nội dung step.** Các thay đổi sau không đổi cách đếm step, chỉ ghi đúng điều đã xảy ra:
- **mini-SWE-agent:** tách lệnh bằng `action_regex` của chính scaffold. Lượt có số action khác 1 bị scaffold từ chối, không chạy gì → kind `rejected`.
- **Terminus2:** giữ keystroke nguyên văn. Ký tự `\n` là phím Enter; bỏ đi sẽ không phân biệt được lệnh đã chạy hay chưa.
- **OpenHands:** phím gửi vào tiến trình đang chạy (`is_input`) → kind `input`.
- **SWE-agent:**
  - `create <file>` → `edit`;
  - `exit_*` (harness tự kết thúc) → `finish`;
  - lệnh `edit` sai cú pháp giữ nguyên text;
  - `state` dạng dict (SWE-agent 1.x) được đọc.
- **Bỏ trường `file_after`:** `extras.new_content` của OpenHands/TB chỉ là đoạn `new_str`, không phải toàn văn file, và không nguồn nào có toàn văn file sau khi sửa.

## Ảnh hưởng

Số liệu ở `results/p1-pipeline/` của lần build sau amendment này; xem data card `docs/2026-10-20-p1-data-pipeline/data-card.md`.

## Ghi thêm cùng ngày, sau commit `069d3e0`

- Lệnh `run` của OpenHands bị runtime từ chối (observation bắt đầu bằng "ERROR: Cannot execute multiple commands at once") không chạy gì → kind `rejected`.
- Chỉ đổi nội dung step: không đổi số step, quần thể hay bộ lọc. Code ở commit `acb50dd`.
