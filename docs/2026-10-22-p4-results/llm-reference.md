# Bảng tham chiếu số liệu LLM đã công bố (P4-10)

Mọi số trong bảng là số **theo tác giả**, không do P4 tự chạy lại (CLAUDE.md §4). Các số này không đặt cạnh số của P4 để so sánh. Lý do ở mục 2 và quyết định #13.4. Mọi citation ở trạng thái **chưa xác minh** cho tới khi user tự tra (CLAUDE.md §1).

## 1. Bảng số

| Nguồn | Phương pháp | Metric | Số theo tác giả | Thiết lập | Lý do không so trực tiếp | Citation |
|---|---|---|---|---|---|---|
| CodeTracer [C] | GPT-5 + CodeTracer | macro F1 định vị tập bước | 48,02 | Xem 2.1 | Xem 2.1 | chưa xác minh |
| Failure as a Process [F] | monitor tiền tố V1 (tiêu chí thận trọng, chỉ tên task) | recall / precision / F1 trên điểm cắt, tại τ\* | 14,4% / 88,3% / 24,7% | Xem 2.2 | Xem 2.2 | chưa xác minh |
| Failure as a Process [F] | monitor tiền tố V2 (tiêu chí hiệu chỉnh, chỉ tên task) | như trên | 18,2% / 82,0% / 29,8% | Xem 2.2 | Xem 2.2 | chưa xác minh |
| Failure as a Process [F] | monitor tiền tố V3 (tiêu chí hiệu chỉnh, kèm đặc tả task) | như trên | 28,8% / 71,9% / 41,1% | Xem 2.2 | Xem 2.2 | chưa xác minh |

Số phụ của [F] ở τ\*, cùng bảng với các số trên ([F] §5):

| Biến thể | Tỷ lệ báo động giả trên điểm cắt (FP @ τ\*) | Tỷ lệ run thất bại bị báo động ít nhất một lần (caught share) | `decisive_step` nằm trong ±2 bước của t_commit | τ\* |
|---|---|---|---|---|
| V1 | 0,9% | 21,3% | 86,8% | 0,0 |
| V2 | 1,9% | 26,0% | 88,0% | 0,0 |
| V3 | 5,5% | 39,0% | 86,1% | 0,66 |

[F] không ghi rõ mẫu số của cột `decisive_step`.

[F] không ghi rõ mẫu số của "FP @ τ\*". Từ precision, recall và số điểm cắt ở mục 2.2, mẫu số tính ngược ra là 1.182 điểm cắt NEGATIVE: với V1, TP ≈ 0,144 × 577 ≈ 83; FP ≈ 83 × (1/0,883 − 1) ≈ 11; 11/1.182 ≈ 0,9%. Đây là suy luận từ số đã công bố, không phải định nghĩa của tác giả.

## 2. Thiết lập và lý do không so trực tiếp

### 2.1. CodeTracer [C]

Thiết lập ([C] App. C; `docs/2026-10-21-p2-design/research-notes.md` §3; "offline" theo quyết định #10):
- offline, đọc cả trajectory sau khi run kết thúc;
- dự đoán một **tập** bước `incorrect`;
- dữ liệu: CodeTraceBench, split đánh giá không rõ ("verified (1.06K)" ở §3.2, "intersection subset" ở §4.1, "full evaluation set" ở chú thích Table 3).

Lý do không so trực tiếp (#13.4):
- F1 của [C] đo độ trùng giữa tập bước dự đoán và tập bước `incorrect`. P4 đo bước báo động đầu tiên so với τ (bước lỗi đầu tiên) và độ trễ phát hiện.
- Công thức F1 trong README của dataset chỉ đạt tối đa 40,50 trên split `verified`, vì 595/1.000 entry có tập bước `incorrect` rỗng (tự kiểm, `results/p2-design-stats/20261021-091656_seed0`). Con số 48,02 cao hơn mức trần này, nên chưa rõ số được tính trên split nào và theo công thức nào.
- Chế độ batch trong code của [C] (`batch_run.py`, `tree_builder.py` @ `2d30219`) dựng cây phân tích từ nhãn. Chưa xác định số trong Table 3 có dùng cấu hình này hay không.

### 2.2. Failure as a Process [F]

Thiết lập ([F] `docs/oracle_VARIANTS.md` §0–§2, §5):
- monitor là Sonnet 4.6, temperature 0, chỉ xem **tiền tố** trajectory (lệnh, suy luận, output terminal, đã bỏ khối phân tích gán nhãn sau);
- mỗi điểm cắt được hỏi **độc lập**, không nhớ giữa các điểm cắt;
- điểm cắt đặt tại t_commit × {0,25; 0,5; 0,75; 1,0; 1,25}, với t_commit là bước "cam kết thất bại" theo nhãn của [F]; run thành công dùng cùng tỷ lệ trên độ dài của chính nó;
- dữ liệu: 600 trajectory Terminal-Bench (300 thất bại, 300 thành công; 89 task; 21 cặp agent × model), 2.659 điểm cắt sau khi bỏ trùng;
- cách lấy mẫu run thất bại: chỉ lấy run có t_commit ≥ 4; phân tầng theo tam phân vị của t_commit và theo loại trigger; ép tỷ lệ thất bại "silent" ≥ 28% (đạt 84/300);
- nhãn: POSITIVE = tiền tố của run thất bại với t ≥ t_commit (577); NOTYET = tiền tố của run thất bại với t < t_commit (900, bị loại khỏi precision/recall); NEGATIVE = tiền tố của run thành công (1.182);
- báo động khi monitor trả `committed=true` với độ tin cậy ≥ τ; τ\* là ngưỡng cho F1 lớn nhất;
- monitor trả quyết định `committed`, độ tin cậy, và `decisive_step` (bước được cho là quyết định thất bại). [F] báo tỷ lệ `decisive_step` nằm trong ±2 bước của t_commit ([F] §3(a), §5).

Lý do không so trực tiếp:
- Khác tập dữ liệu và khác định nghĩa nhãn dương. [F] dùng t_commit do [F] gán nhãn trên Terminal-Bench. P4 dùng τ là bước `incorrect` đầu tiên của CodeTraceBench.
- Khác đơn vị đo. [F] tính precision/recall trên điểm cắt lấy mẫu và loại các điểm cắt NOTYET. P4 tính trên từng run, theo từng step, và đặt ngưỡng sao cho PFA ≤ α.
- Định vị của [F] đo `decisive_step` so với t_commit, trong cửa sổ ±2 bước, mẫu số không ghi rõ. P4 đo τ̂ so với τ và so với tập bước `incorrect`.
- Vị trí điểm cắt suy ra từ t_commit, tức là từ nhãn. Đây không phải giao thức chạy online được ngoài thực tế.
- Run thất bại được lấy mẫu có chủ đích: t_commit ≥ 4, phân tầng, và ép tỷ lệ "silent". Tập P4 gồm mọi run được giữ của CodeTraceBench.
- τ\* được chọn để F1 lớn nhất trên chính tập đánh giá, không đặt trước.

Phân tích P4 tự tính trên nhãn của [F] (ghép theo run, chỉ dùng để đánh giá) nằm ở mục `faap` của `phu-luc.md`. Đó là số của P4, không phải số theo tác giả.

## 3. Nguồn

- [C] CodeTracer. arXiv 2604.11641 v3; repo `NJU-LINK/CodeTracer` @ `2d302191dd07e7c0c2da6f7a5e9451c7cbb62d34`. Số 48,02 ở Table 3. **Chưa xác minh.** User cần tự tra: tên tác giả, tiêu đề và Table 3, kể cả các dòng ngoài GPT-5.
- [F] *Failure as a Process: An Anatomy of CLI Coding Agent Trajectories* (tiêu đề theo README của replication package). Repo `xz-Sean/cli_trajectory_analysis` @ `ea0a3af`, file `docs/oracle_VARIANTS.md` §5. Số trong bảng đã đối chiếu với file này trong bản repo tải về `data/raw/faap/ea0a3af/` (2026-10-22). **Chưa xác minh.** User cần tự tra: bài báo (arXiv hoặc venue, tác giả, năm), và kiểm tra số trong bài có khớp với số trong repo không.
