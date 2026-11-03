# R4 — Kiểm toán bằng chứng (evidence audit) cho bản en-short

Người kiểm: reviewer R4 (context sạch). Ngày: 2026-11-03.
Phạm vi: `manuscript/en-short/main/*.md` (00–10), `manuscript/en-short/supplement/*.md` (S2–S4), PDF dựng lúc 14:24 (sau lần sửa nguồn cuối 12:23, nên khớp nguồn).
Cách làm: đọc trực tiếp `table.csv` / `params.json` của các run; mọi phép tính lại nằm trong hai script dùng một lần ở scratchpad (`review-r4/audit.py`, `review-r4/supp.py`), so từng số trong bài với giá trị tính từ run, làm tròn tới đúng số chữ số bài in. Không đọc `data/`, không chạy lại thí nghiệm, không gọi API. `report.md` chỉ dùng để tìm nguồn của vài số không có trong run (các số đó được ghi là "Untraceable").

## 1. Provenance

| Run | `code_commit` | `code_dirty` (end/start) | Ghi chú |
|---|---|---|---|
| `cascade-eval/20261103-013308_seed0` (run chính) | `7f8e54d` | false / false | Commit lúc bắt đầu và kết thúc giống nhau. `git diff 7f8e54d HEAD -- qcd/` rỗng. |
| `cascade-gamma/20261103-000441_seed0` | `3830700` | false / false | γ* = 0,5; open share 0,24039 ở γ = 0,5; 60 run S, 1.852 step. |
| `cascade-eval/20261103-005244_seed0` | `c8f7694` | false | 1.371 hàng trùng hoàn toàn với run chính (so từng ô). |
| `cascade-eval/20261103-010859_seed0` | `5dcb08f` | false | 1.471 hàng trùng hoàn toàn. Câu ở S2.4:111 đúng. |
| `p3-final/20261022-003359_seed0` | `0940957` | false | SHA-256 của predictions khớp `p3_predictions_sha256` trong params của run chính. Parity: chênh margin lớn nhất bằng 0 ở cả 25 mô hình. |
| `p4-ablate-final/20261022-135006_seed0` (M1k) | `c359d68` | false | SHA-256 khớp `p4_ablate_predictions_sha256`. |
| `p4-eval/20261022-201757_seed0` | `640e55b` | false | Nguồn của Δ(M1−B0), B1–B4. |
| `p4-latency/20261022-202514_seed0` | `017f62b` | false | 119.225 step, p50 = 1,0603 ms, p95 = 21,881 ms, ruff 0.15.12. |
| `amend7-eval/20261102-162639_seed0` | `cfe0125` | false | Learning curve (g = LC100 − LC50). |
| `data-splits/20261026-174043_seed0`, `p1-describe-arxiv/20261023-134848_seed0`, `p1-pipeline/20261020-230601_seed0`, `p2-features/20261021-155710_seed0` | sạch | false | Đếm run/task/step, median độ dài, bộ lọc, 49 feature. |
| `p0-probe/20261020-171655_seed0` | — | không có trường | Run trước P3, được miễn theo CLAUDE.md §12. Nguồn của tỷ lệ 0,825 (1.426/1.728). |

Tính toàn vẹn của bảng chính: 2.384 hàng, không có khóa trùng. Section `metric` đủ 6 scope × 14 phương pháp × 2 α × 11 metric = 1.848 hàng. Mọi hàng được bài trích đều có `n_seeds_defined = 5` và `boot_dropped = 0`. Các hàng có seed không xác định hoặc lần rút bị bỏ chỉ là các hàng delay của SWE-agent, và bài không trích hàng nào trong số đó. "seed0" là quy ước tên thư mục; năm seed nằm trong các cột s0–s4, nên không thiếu seed.

Điểm bất thường cần biết (không làm sai số liệu):
- Bước chấm điểm LLM không có thư mục run riêng (`params.json`, commit). Run chính chỉ ghi SHA-256 của `scores.jsonl`.
- Mã chấm điểm thay đổi ngay trong khung giờ chấm mà bài nêu: `ca971fc` (thêm lượt thử lại, 17:23 UTC) và `236b190` (xử lý từ chối, 17:26 UTC). Prompt không đổi. Như vậy việc chấm điểm đã chạy qua nhiều lần gọi script, nối tiếp file và bỏ qua `(traj_id, k)` đã có (`llm_monitor.py:148-155`, `:104-105`).
- `cascade-gamma` bắt đầu lúc 17:04 UTC, tức là trong khi đang chấm điểm. Việc này vô hại vì run đó chỉ đọc thống kê M1.

## 2. Số đếm

| Phần | Đã kiểm | Khớp | Lệch | Không truy được |
|---|---|---|---|---|
| Bài chính (00–10, gồm Bảng 3–6 và chú thích Hình 1) | 608 | 607 | 1 (làm tròn) | 6 mục |
| Tài liệu bổ sung (Bảng S3–S8, S3.1, S3.6–S3.8, mẫu số trong S2) | 314 | 313 | 1 (làm tròn, cùng câu với lệch ở bài chính) | 6 mục |
| **Tổng** | **922** | **920** | **2** | **12 mục** |

Ngoài ra có 4 cặp số nhất quán với run nhưng lệch với chính các số làm tròn in cạnh nó (A6–A9), cùng 4 vấn đề claim/nhất quán (A1–A4). Không tìm thấy số nào sai giá trị thật: mọi tỷ lệ, CI, p, Δ, chi phí, token, độ trễ và số đếm đều khớp run sau khi làm tròn.

Các số liên quan đến công trình khác (§3, Bảng 1, S1) và số trong công thức lý thuyết (§2) không thuộc phạm vi kiểm và không được tính vào bảng trên.

## 3. Danh sách vấn đề

| ID | Mức | Vị trí | Trích | Giá trị trong run | Bằng chứng / cách tính |
|---|---|---|---|---|---|
| A1 | Error (claim vượt dữ liệu) | `01-introduction.md:23` (đóng góp 3); `:7` | "Evidence that a cheap feature-based detector saturates on this task (a flat learning curve)" | α = 0,1: g = 0,008 [−0,005; 0,021] (khớp :7). α = 0,05: g = LC100 − LC50 = 0,014 [0,004; 0,024] và LC50 − LC25 = 0,019 [0,007; 0,033]; cả hai CI đều không chứa 0. Cùng dữ liệu, thêm một feature (M1k) cho 0,329 so với 0,276. | `amend7-eval/.../table.csv`, hàng `x6` có metric `g`/`g2`; `cascade-eval`, M1k `detect`. "Flat" chỉ đúng ở α = 0,1 và với bộ feature của M1. |
| A2 | Inconsistency | `07-results.md:83` (tiêu đề "Matched false-alarm level"); `08-discussion.md:7` ("the gap … almost vanished (0.220 against 0.212)"); `03-s3-results.md:86` | "To compare detectors at the same realised PFA" | PFA thực đạt ở ngưỡng oracle không bằng nhau. β = 0,05: M1 0,029, M1k 0,028, L 0,036, L2 0,036, C0.5 0,034. β = 0,1: M1 0,075, L 0,084. | Section `oracle`, metric `pfa_task`. `metrics.py:129-143` chọn ngưỡng nhỏ nhất có PFA ≤ β, không phải PFA = β. M1 vẫn dùng ít ngân sách báo động nhầm hơn L, nên khoảng cách 0,007 không phải so ở PFA bằng nhau. Bảng S8 tự cho thấy điều này. |
| A3 | Inconsistency | `00-abstract.md:3`; `01-introduction.md:17`; `10-conclusion.md:5` | "a random gate with the same call budget" | Ở α = 0,05, mức mà câu này nói tới: số lời gọi/run S của cổng ngẫu nhiên là 7,20 so với 8,72 của C0.5 (ít hơn 17%); số lời gọi/run F⁺ là 11,27 so với 25,12. Ở α = 0,1: 7,02 so với 7,66 (S), 9,85 so với 18,60 (F⁺). | Section `cost`, Grand/C0.5. Chính §7.6:81 viết "about the same budget (7.0 against 7.7)". Nên đổi thành "a similar budget on successful runs". |
| A4 | Inconsistency | `01-introduction.md:7` | "It kept the false-alarm rate below its nominal level" | Gộp các scaffold thì đúng (0,072 và 0,035). Theo từng scaffold (đơn vị được bảo đảm): M1 trên Terminus2 ở α = 0,05 là 0,056 [0,024; 0,093] > 0,05. | Hàng `metric` M1/Terminus2/0.05/`pfa_task`. S3.1:13 có nêu ô này. |
| A5 | Rounding | `07-results.md:61`; `03-s3-results.md:81` | "changed the detection rate of every detector … by at most 0.0005" | Lớn nhất là 0,00052 (L2, α = 0,1: 0,37542 so với 0,37490). | Scope `no_refused` so với `all`, `detect`, 5 detector × 2 α. Nên viết "at most 0.0006" hoặc "by about 0.0005". |
| A6 | Rounding | `08-discussion.md:11` | "by 0.017 at α = 0.05 (0.212 against 0.194)" | Hiệu chính xác 0,0174, đúng. Nhưng hai số in cạnh nhau cho hiệu 0,018. | Grand 0,19427; C0.5 0,21166. |
| A7 | Rounding | `07-results.md:53`; `03-s3-results.md:42` | "by 0.039 on Terminus2" | Chính xác 0,0391. Nhưng Bảng S6 in 0,255 − 0,215 = 0,040. | C0.5 0,25455; M1 0,21538 (Terminus2, α = 0,1). |
| A8 | Rounding | `07-results.md:83`; `03-s3-results.md:91` | "shrinks to a difference of 0.007" | Chính xác 0,0071. Hai số in cạnh nhau (0,220 và 0,212) cho 0,008. | Oracle L 0,21957; M1 0,21245. |
| A9 | Rounding (nhỏ) | `07-results.md:43`; Bảng 4 so với Bảng 5; `01-introduction.md:7`; `07-results.md:47` | "(53%)"; Δ trong Bảng 5; "Δ = 0.030"; "at or above 0.334" | 53% = 0,000994/0,001890 = 52,6%, nhưng các số in (0,00099/0,00189) cho 52,4%. Δ tính từ số chưa làm tròn: L−M1 0,052 nhưng 0,327 − 0,276 = 0,051; C0.5−B0 0,124 so với 0,125; C0.5−L 0,042 so với 0,043; M1−B0 0,030 so với 0,031. C8 = 0,33399, không đạt "≥ 0,334" theo nghĩa chặt. | Mọi số đều đúng theo run. Có thể thêm chú thích "differences computed before rounding". |
| A10 | Error (diễn đạt, nhẹ) | `06-setup.md:40`; `02-s2-setup.md:99, 103-104`; `03-s3-results.md:79` | "refused the prompts of 61 steps", "92,825 requests", "the refused step and all later steps are not queried" | Theo `llm_monitor.py:104-113`, mỗi run chỉ gửi prompt đầu tiên bị từ chối (4 request, HTTP 400). 57 step sau đó không được gửi. 92.825 là số phản hồi thành công; các lần thử lại và 4 request bị từ chối không được đếm. | Số 61, 4 và 92.825 đều khớp `params.json`/`profile.n_calls`; chỉ cách diễn đạt sai. |
| A11 | Untraceable | `06-setup.md:40`; `02-s2-setup.md:98` | "Every step … scored once, on 2 November 2026 between 16:59 and 17:50 UTC" | Không run nào ghi thời điểm; chỉ `report.md:32` có. | Điểm pilot (4.419 phản hồi) được nối vào file từ một lần chạy trước (`llm_monitor.py:148-155`), nên nhiều khả năng nằm ngoài khung giờ này (và có thể rơi vào giờ cao điểm). Mã chấm điểm đổi trong khung giờ (xem §1). |
| A12 | Untraceable | `06-setup.md:40` ("16 GB RAM"); `07-results.md:61`, `08-discussion.md:15`, `03-s3-results.md:79` ("200 concurrent requests") | | `env.txt` không ghi dung lượng RAM. 200 chỉ là giá trị mặc định trong code (`llm_monitor.py:142`); tham số dòng lệnh thực tế không được lưu. | CPU khớp (Family 6 Model 158 Stepping 10 là i5-8300H). |
| A13 | Untraceable | `02-s2-setup.md:72` ("0.225"); `:75` ("10 of 4,419"); `03-s3-results.md:82` ("refused at step 19 with τ = 24"); `02-s2-setup.md:43`, `09-threats.md:7` ("all SWE-agent runs use GPT-5" / "one backbone"); Bảng S3, hàng SWE/TB: số step 16.002 / 76.884 và số task F⁰ 67 / 169; `05b:7`, `06-setup.md:30` ("120 runs, 15 per stratum") | | Không có trong run nào. Tổng thì khớp (16.002 + 76.884 = 92.886; 67 + 169 = 236). Với pilot, chỉ truy được 60 run S và 1.852 step (`cascade-gamma`). | `report.md:239` là nguồn của 0,225. Các số còn lại cần một hàng mô tả trong run. |
| A14 | Untraceable với người đọc (thông tin) | `01:7`, `05a:5, 20`, `06:5, 24`; `02-s2-setup.md:29, 35, 46` | "[CITE: own earlier report — TBD]", "Appendix {{APPX_M1_CONFIG}}", "{{ARTIFACT_URL}}" (vẫn còn trong PDF) | Các số của "earlier study" đều khớp run (`p4-eval`, `amend7-eval`, `p4-latency`, `p3-final`). | Khác §6.5, bài không nêu tên run cho các số này. Nên nêu run trong S2 hoặc trong phụ lục. |

## 4. Kiểm code (§4–§6 so với code tại commit `7f8e54d`)

Khớp mô tả:
- Ngưỡng là cặp nhỏ thứ q, với q = ⌈(n+1)(1−α)⌉ (làm tròn 9 chữ số trước khi lấy ceil), và h = +∞ (cặp (∞, 1)) khi q > n: `detect.py:39-47`, gọi qua `p3.py:470-480`. Ngưỡng tính riêng cho từng (phương pháp, seed, split, scaffold, α): `cascade.py:168-176`.
- Quy tắc báo động so cặp theo thứ tự từ điển, cộng điều kiện cổng mở s ≥ 0: `cascade.py:63-66`. Với M1, B0, M1k thì s ≥ 0 luôn đúng, nên trùng `detect.first_alarm` (`detect.py:55-58`).
- Rút một run S cho mỗi task bằng `random.Random(f"{seed}:{task}")`: `detect.py:31-36`. Chỉ lấy run S của fold hiệu chỉnh: `cascade.py:173`. U = SHA-256(seed:run) cho số trong [0, 1) với 53 bit: `detect.py:26-28`.
- Fold = int(SHA-256(task)) mod 5: `labels.py:12-14`. Fold hiệu chỉnh (k+1) mod 5: `cascade.py:173`, `detect.py:70-73`.
- Phát hiện khi a ≥ τ, báo sớm khi 0 < a < τ, bỏ lỡ khi a = 0: `p4_eval.py:213`.
- PFA theo run = Σ báo động / Σ run S; PFA theo task = trung bình theo task của tỷ lệ trong task, trên 502 task: `p4_eval.py:192-199`, `metrics.py:24-38`.
- Số lời gọi/run tính tới và gồm cả bước báo động, chỉ đếm bước có s ≥ 0: `cascade.py:69-78`. Lấy trung bình theo run trong từng seed rồi trung bình qua seed: `cascade.py:223-233`. Mô hình cache (bước trước trúng cache, phần còn lại trượt): `cascade.py:76-77`.
- Kiểm định đổi dấu: f_r là tỷ lệ seed phát hiện được, D_t cộng theo task, thống kê Σ_t D_t, p hai phía (1 + #)/(N + 1), so sau khi làm tròn 9 chữ số: `metrics.py:105-111`. Vector dấu tạo một lần (seed 0, 100.000 vector) và dùng chung cho cả 5 phép so sánh và cả hai α: `cascade.py:320`, `metrics.py:99-102`. Δ là trung bình d_r: `cascade.py:327-331`. Tính lại Holm từ cột `p` cho đúng `p_holm` ở cả hai họ.
- Holm step-down có giữ tính đơn điệu: `metrics.py:114-120`.
- Bootstrap theo task: 10.000 lần rút, `default_rng(0)`, cùng ma trận W cho mọi detector trên cùng danh sách task, nên các CI là ghép cặp. Lấy CI percentile của trung bình 5 seed: `metrics.py:13-17, 72-89`, `p4_eval.py:178-184`.
- Mang điểm trước đó sang (bước 1 dùng 0) cho bước thiếu điểm và bước bị từ chối: `cascade.py:99-117`. Lấy số nguyên đầu tiên trong phản hồi, chặn trên ở 100: `llm_monitor.py:61-63`. Trần 0,5% chỉ áp cho bước thiếu điểm: `cascade.py:153-154`.
- Quy tắc γ*: γ nhỏ nhất có tỷ lệ step với W ≥ γ không quá 0,25, gộp step qua các seed, W lấy từ split mà run là test: `cascade.py:81-87, 129-141`. Kiểm theo split (các fold không phải k và k+1): `cascade.py:292-301`.
- Prompt ở S4 trùng từng chữ với `SYSTEM` và `prompts()` (`llm_monitor.py:26-58`). Các ngưỡng cắt 4.000/600/800/1.500, temperature 0, `max_tokens` 8, thinking tắt: `llm_monitor.py:54, 44-47, 80`.
- Giá: `cascade.py:29` khớp §5.4. Cổng ngẫu nhiên p = 0,24 và cổng định kỳ mỗi 4 step: `cascade.py:32, 164-165`. C0.5+L2 lấy min của hai bước mở liên tiếp: `cascade.py:40-49`.

Lệch so với mô tả trong bài (đều nhẹ, không đổi số in):
- C1, `cascade.py:75-77` cùng `:101-111`: bước mở mang điểm từ trước sang vẫn được đếm là một lời gọi. Điều này gồm 61 bước bị từ chối mà thực tế không được gửi đi, trong khi §6.4 viết "count the queried steps". Ngoài ra, token của 352 phản hồi không parse được (vẫn bị tính tiền) bị đặt bằng 0 trong mô hình chi phí. Ảnh hưởng không đáng kể ở độ chính xác in trong bài.
- C2, `llm_monitor.py:106-116`: `sec` đo quanh `call()`, nên gồm cả thời gian chờ thử lại khi gặp 429/5xx (tới 2^i giây). "Median latency per call" (`07:61`, `08:15`, S3.6) nên nói rõ điều này; `report.md:36` có ghi.
- C3, `llm_monitor.py:107-113`: xem A10. Bước bị từ chối có được gửi một lần; các bước sau đó không được gửi.
- C4, `metrics.py:129-143`: ngưỡng oracle cho PFA ≤ β chứ không bằng β, xem A2.
- C5, `cascade.py:339-349`: selfcheck so cả M1k, không chỉ M1 và B0 như §6.3:23 viết. Vô hại vì kiểm chặt hơn mô tả.

## 5. Các claim định tính đã kiểm và khớp

- PFA theo task gộp scaffold ≤ α ở mọi detector (14) và cả hai α.
- Có đúng 6/20 ô vượt ở α = 0,1 và 2/20 ô ở α = 0,05, đúng các ô được liệt kê; không CI nào nằm hẳn trên α.
- C0.5 > M1 trên cả 4 scaffold.
- C0.5+L2 có phát hiện cao nhất ở α = 0,05.
- Mọi detector LLM đều hơn M1 ở ngưỡng oracle; hơn M1k ở mọi trường hợp trừ L tại β = 0,05.
- Mọi biến thể có tỷ lệ chạm trần thấp hơn L đều phát hiện nhiều hơn L ở α = 0,05.
- C2 nằm giữa L và C0.5.
- Thứ tự γ trên Hình 1 (8, 4, 2, 1) ở cả hai α; script hình đọc đúng các hàng `metric` và `cost`.
- Mọi detector đều bỏ lỡ hơn một nửa số run (missed nhỏ nhất là 0,536).
- n hiệu chỉnh từ 15 đến 81. SWE-agent có n < 19 ở đúng 3 fold, khớp 15 ô h = +∞ cho mọi detector.
- B1–B4 không vượt B0 ở cả hai α.
- Lời gọi giảm còn 26%/44%; tỷ lệ 18,5 lần; 96,6% token prompt trúng cache; mô hình chi phí thấp hơn thực đo khoảng 19%.

## 6. Những gì chưa kiểm

- Mọi thứ dưới `data/`: `scores.jsonl`, `runs.parquet`, danh sách pilot. Do đó không tính lại metric từ điểm từng step; mọi kết luận dựa trên bảng tổng hợp đã ghi trong run, cùng việc đọc code.
- Số và trích dẫn của công trình khác (§3, Bảng 1, S1), các kết quả lý thuyết ở §2, Mệnh đề 1 (chỉ kiểm code thực hiện đúng quy tắc).
- Các claim về thủ tục ("fixed in the study plan before full scoring", đổi sang p hai phía trước khi chạy đánh giá, quy tắc từ chối được thêm vào plan): cần `plans/`, mà tôi không được đọc.
- Tọa độ điểm trong SVG của Hình 1; chỉ kiểm script và thời điểm sinh file (01:34, sau run chính).
- Định nghĩa từng feature của M1 (cửa sổ ≤ 20 step, trần 50) so với `features.py`. Chỉ kiểm số lượng (49; 19/8/18/4) và 12 feature bị để trống cho mini-SWE-agent.
- Tính đúng của việc huấn luyện M1 ở P3, ngoài provenance, SHA-256 và parity.
