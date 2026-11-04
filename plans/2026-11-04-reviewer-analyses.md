# Plan — Hai phân tích reviewer đề nghị: hiệu chỉnh theo scaffold × họ task, độ nhạy của báo động muộn

- **Trạng thái:** user duyệt 2026-11-04; thực thi native trên `main`.
- **Thực thi (2026-11-04):** bước 0–3 xong. Code `e040d60`; run `results/cascade-rev/20261104-094545_seed0` (`code_dirty: false`, bốn tự kiểm qua); báo cáo checkpoint `docs/2026-11-04-reviewer-analyses/report.md`. **Chạm điểm dừng §6:** hiệu chỉnh theo ô, α = 0,1, L − M1k = +0,072 [0,039; 0,103]. Dừng trước bước 4, chờ user quyết định vị.
- **Sau checkpoint (2026-11-04):** user chọn "đo thêm rồi sửa" (§9). Mục C: lệnh `revx` (commit `1d3b2df`), run `results/cascade-revx/20261104-095756_seed0`. Bản thảo sửa theo §9, review 3 vòng và review độc lập ở `docs/2026-11-03-manuscript-b/review.md` §7; quyết định #42. Lệch so với §9: bảng hai cách hiệu chỉnh nằm ở tài liệu bổ sung (Table S16) thay vì §7, vì giới hạn 15 trang.
- **Căn cứ:**
  - Quyết định #41 (2026-11-04): user đồng ý làm cả hai phân tích reviewer đề nghị (`docs/2026-11-03-manuscript-b/review.md` §4).
  - Bản thảo B `manuscript/en-short/` (#40) hiện chỉ nêu hai điểm này như giới hạn:
    - §8.1 và §8.5: hiệu chỉnh theo scaffold để detector rẻ dồn ngân sách báo động nhầm vào task TB;
    - §7.5: chỉ thử một ngưỡng báo động muộn (3 bước cuối), run `results/cascade-extra/20261103-195545_seed0`.
- **Tính chất:** hậu nghiệm và mô tả. Reviewer đề nghị sau khi đã thấy kết quả chính. Plan chốt trước mọi lựa chọn (ô hiệu chỉnh, detector, ngưỡng, phạm vi) và in hết, kể cả chiều bất lợi cho LLM. Không kiểm định, không thêm họ kiểm định; chỉ có CI.
- **Chi phí API:** 0 USD. Chỉ dùng điểm LLM đã có.

## 1. Mục tiêu và tiêu chí xong (DoD)

**Mục tiêu.** Trả lời hai câu reviewer sẽ hỏi trước tiên:
- (A) So sánh với M1k có còn như cũ không, khi ngưỡng được hiệu chỉnh riêng trong từng họ task?
- (B) Kết luận về báo động muộn có phụ thuộc vào con số 3 bước không?

**Xong khi có:**

1. Run `results/cascade-rev/<ts>_seed0` với `code_dirty: false`, gồm mục A và mục B ở §4. Lệnh tự kiểm trước khi ghi run (§4, "Tự kiểm"); lệch thì không ghi.
2. Báo cáo ngắn `docs/2026-11-04-reviewer-analyses/report.md`, số kiểm bằng script với run.
3. Bản thảo cập nhật:
   - tài liệu bổ sung có hai bảng mới: S3.16 cho A, S3.17 cho B;
   - bài chính thêm tối đa 4 câu có số, ở §7 và §8;
   - giới hạn ở §9 sửa cho khớp;
   - bài chính vẫn ≤ 15 trang (#37);
   - `pin_numbers.py` ghim các số mới và qua hết.
4. Test mới qua, và toàn bộ `python -m pytest -q tests/` qua.

## 2. Giả định và ẩn số

**Đã giải trước khi viết plan** (kiểm ngày 2026-11-04):
- **Ô hiệu chỉnh.** Đếm trên `p4_eval.load_runs()`: mỗi task chỉ thuộc một họ (SWE hoặc TB). OpenHands và mini-SWE-agent có cả hai họ. SWE-agent chỉ có SWE, Terminus2 chỉ có TB. Vậy có 6 ô. Số task S trong fold hiệu chỉnh:

  | Ô | fold 0 | fold 1 | fold 2 | fold 3 | fold 4 |
  |---|---|---|---|---|---|
  | OpenHands SWE | 49 | 46 | 41 | 42 | 48 |
  | OpenHands TB | 32 | 30 | 23 | 26 | 25 |
  | mini-SWE-agent SWE | 31 | 28 | 28 | 25 | 27 |
  | mini-SWE-agent TB | 17 | 23 | 15 | 13 | 12 |
  | SWE-agent SWE | 22 | 17 | 17 | 15 | 23 |
  | Terminus2 TB | 32 | 27 | 23 | 21 | 27 |

- **Ngưỡng vô hạn.** `conformal_threshold` (`qcd/detect.py:45-47`) trả ngưỡng ∞ khi ⌈(n+1)(1−α)⌉ > n:
  - ở α = 0,1 cần n ≥ 9: mọi ô đều đủ;
  - ở α = 0,05 cần n ≥ 19:
    - mini-SWE-agent TB thiếu ở 4/5 fold;
    - SWE-agent thiếu ở 3/5 fold, giống hệt run chính vì scaffold này chỉ có một họ.
- **Cùng tập run hiệu chỉnh.** `one_run_per_task` (`qcd/detect.py:31-36`) rút mỗi task bằng `Random(f"{seed}:{task}")`, độc lập với các task khác. Vậy chia theo ô chỉ chia ngưỡng; tập run hiệu chỉnh của mỗi seed giữ nguyên.
- **Đường code.** `fast_alarm` lặp theo scaffold qua `X.SUB` (`subsets`). Đổi khóa nhóm thành (scaffold, họ) là đủ cho mục A. Mục B dùng `detect_before_end`, hàm này đã nhận `last` dạng mảng.
- **Thời gian.** `slow` cho 6 detector (run `cascade-extra`) mất vài phút; `fast_alarm` nhanh hơn. Ước toàn bộ dưới 10 phút.

**Giả định:**
- Hiệu chỉnh theo ô giữ đảm bảo biên trong từng ô, với giả định trao đổi được trong ô (hẹp hơn, nên hợp lý hơn giả định trong scaffold).

**Ẩn số không ảnh hưởng thiết kế** (xử lý khi viết):
- Ở α = 0,05, ô mini-SWE-agent TB gần như không báo động với mọi detector. Phạm vi TB ở α = 0,05 vì vậy chủ yếu phản ánh OpenHands và Terminus2. Báo cáo in số ô có ngưỡng ∞ và nói rõ điều này; không đổi quy tắc.

## 3. Phương án đã cân nhắc

**Mục A:**
1. **Hiệu chỉnh lại theo scaffold × họ, in theo ba phạm vi: tất cả, TB, SWE (chọn).** Đây là phép thử trực tiếp: bỏ được lối tắt "dồn báo động nhầm vào TB" mà không đổi dữ liệu hay detector. Phạm vi TB chính là "so riêng trong TB" mà reviewer nêu, nên một phép tính trả lời cả hai cách hỏi.
2. **Chỉ so riêng trên TB, giữ ngưỡng theo scaffold.** Không bỏ được lối tắt, vì ngưỡng vẫn hiệu chỉnh trên cả SWE lẫn TB. Bài đã có số này (bảng phân nhóm S3). Loại.
3. **Trọng số lại theo họ.** Cũng không đổi ngưỡng. Loại vì cùng lý do.

**Mục B:**
1. **Ngưỡng tuyệt đối 1, 3, 5 bước và ngưỡng tương đối 10%, 20% độ dài run (chọn).** Đúng đề nghị của reviewer. Chốt hai mức tương đối ngay bây giờ, trước khi thấy số.
2. **Đường liên tục theo mọi ngưỡng.** Nhiều số hơn mà không đổi cách đọc. Loại.

**Code.** Thêm tham số `key` cho `subsets` và `sub` cho `fast_alarm`, mặc định giữ nguyên hành vi cũ. Thêm một lệnh `rev`. Không viết đường tính mới, vì đường hiện có đã được tự kiểm là tái tạo đúng run chính.

## 4. Thiết kế (chốt trước khi chạy)

**Detector:** M1, M1k, B0, L, L2, C0.5 (bộ `EXTRA` của `qcd/cascade_post.py`).

**Mức α:** 0,1 và 0,05. Seed 0–4. Fold, thống kê, tie-breaking như run chính `results/cascade-eval/20261103-013308_seed0`.

**Mục A — hiệu chỉnh theo ô.**
- **Ô:** (scaffold, họ task), 6 ô như §2. Ngưỡng của mỗi ô tính bằng `conformal_threshold` trên các run S hiệu chỉnh của ô, cùng fold hiệu chỉnh (k + 1) mod 5 và cùng run rút theo seed như run chính. Run test của fold k nhận ngưỡng của ô mình.
- **Mỗi detector, mỗi α, mỗi cách hiệu chỉnh** (theo scaffold, như run chính; theo ô), in theo ba phạm vi tất cả / TB / SWE:
  - phát hiện trên F⁺;
  - PFA theo task trên S.
  - Dùng `p4_eval.f_rows` và `p4_eval.s_rows`, với CI bootstrap theo task (`p4_eval.cell`, `metrics.REPS`).
- **Tương phản** Δ phát hiện L − M1, C0.5 − M1, L − M1k, C0.5 − M1k:
  - in cho mỗi cách hiệu chỉnh và mỗi phạm vi;
  - CI bootstrap theo task như `extra_cmd`.
- **Số ô–fold có ngưỡng ∞** theo α (không phụ thuộc seed).
- **Cách đọc** (chốt trước): mô tả. So dấu và CI của L − M1k, C0.5 − M1k dưới hai cách hiệu chỉnh, ở phạm vi tất cả và TB. Không gọi chênh nào là "có ý nghĩa".

**Mục B — ngưỡng báo động muộn.**
- **Ngưỡng:** báo động hợp lệ khi a ≥ τ và a ≤ T − c.
  - Tuyệt đối: c ∈ {1, 3, 5}.
  - Tương đối: c = ⌈f·T⌉, với f ∈ {0,1; 0,2}.
- **Hiệu chỉnh:** theo scaffold, như run chính.
- **Mỗi detector, mỗi α, mỗi ngưỡng:** phát hiện với CI.
- **Tương phản:** bốn tương phản như mục A, kèm CI.
- **Tỷ lệ run F⁺ có τ nằm trong vùng bị loại.** Với các run này, phát hiện là không thể dưới ngưỡng đó.

**Tự kiểm** (lệch thì dừng, không ghi run):
1. Đường tham chiếu `slow` tái tạo phát hiện của run chính cho mọi detector có trong run chính, mọi α (≤ 1e-12, như `extra_cmd`).
2. `fast_alarm` với khóa mặc định (scaffold) cho đúng mảng báo động của `slow`, mọi detector, seed, α (`fast_selfcheck`).
3. Mục A:
   - với mỗi (fold, seed), hợp các tập hiệu chỉnh theo ô bằng đúng tập hiệu chỉnh theo scaffold;
   - mỗi run test thuộc đúng một ô.
4. Mục B: các hàng c = 3 trùng hàng `late` của run `cascade-extra` (mean, lo, hi; ≤ 1e-12).

**Test (TDD):**
- `subsets` với `key=(scaffold, họ)` trên dữ liệu giả 2 scaffold × 2 họ:
  - nhóm test chia đúng các run của fold test;
  - tập hiệu chỉnh của mỗi ô là phần của tập theo scaffold ứng với các task trong ô.
  - Test đỏ trước, vì `subsets` chưa có tham số `key`.
- `detect_before_end` với `last` là mảng (ngưỡng tương đối). Đây là test đặc tả hành vi đã có, nên sẽ qua ngay; ghi rõ như vậy.

## 5. Các bước và checkpoint

0. **Test đỏ** cho `subsets(key=…)`. Đầu ra: pytest báo lỗi `TypeError` vì chưa có tham số `key`.
1. **Code:**
   - thêm `key` cho `subsets` và `sub` cho `fast_alarm`;
   - thêm lệnh `rev` cùng các tự kiểm ở §4;
   - test xanh, toàn bộ suite xanh;
   - commit `feat(cascade): …`.
2. **Chạy** `python -I -X utf8 qcd/cascade_post.py rev`, không sửa `qcd/` trong lúc chạy. Đầu ra: run có `code_dirty: false`, mọi tự kiểm qua. Commit `results(cascade): …`.
3. **Checkpoint số** (rẻ, trước khi viết vào bài):
   - đọc bảng, viết báo cáo ngắn, kiểm số bằng script;
   - nếu chạm điểm dừng ở §6 thì dừng và báo user.
4. **Bản thảo:**
   - thêm bảng S3.16, S3.17;
   - thêm tối đa 4 câu ở bài chính, sửa §9;
   - cập nhật `tables.py`, `pin_numbers.py`;
   - dựng lại PDF, kiểm ≤ 15 trang.
5. **Review 3 vòng** phần văn bản mới, ghi vào `docs/2026-11-03-manuscript-b/review.md` §7.
6. **Ghi sổ và commit:**
   - ghi #42 vào sổ quyết định;
   - cập nhật trạng thái trong CLAUDE.md và trong plan;
   - commit `docs(manuscript-en): …`.

Bước 1 phụ thuộc bước 0; bước 2 phụ thuộc bước 1; bước 4 phụ thuộc kết quả checkpoint ở bước 3.

## 6. Chi phí và điểm dừng

- **Chi phí:** 0 USD; CPU dưới 10 phút; khoảng 80 dòng code và test; viết thêm khoảng nửa trang bổ sung và 4 câu ở bài chính.
- **Điểm dừng** (dừng, báo user, chờ quyết):
  - tự kiểm lệch mà không tìm được lỗi code bằng `superpowers:systematic-debugging`;
  - kết quả trái với câu chủ chốt ở tóm tắt hoặc đóng góp. Ví dụ: dưới hiệu chỉnh theo ô, L − M1k ở α = 0,1 dương với CI loại 0 ở phạm vi tất cả hoặc TB; hoặc C0.5 − M1k đổi dấu so với run chính mà CI loại 0. Khi đó cần sửa định vị, việc này thuộc quyền user;
  - không giữ được 15 trang mà không bỏ nội dung user đã duyệt.

## 7. Pre-mortem

Nếu plan thất bại, khả năng cao nhất là phân tích bị đọc như chọn cách hiệu chỉnh cho có lợi. Có hai lý do: reviewer đề nghị sau khi đã thấy số, và ở α = 0,05 ô mini-SWE-agent TB gần như không báo động, khiến phạm vi TB khó diễn giải. Plan phòng như sau:
- chốt ô, detector, ngưỡng, phạm vi và cách đọc ở §4 trước khi chạy;
- in cả hai cách hiệu chỉnh cạnh nhau, cả hai α, mọi detector;
- in số ô–fold có ngưỡng ∞;
- gắn nhãn mô tả, không kiểm định;
- đặt điểm dừng khi kết quả chạm định vị.

Rủi ro thứ hai: đổi `subsets`/`fast_alarm` làm lệch các run cũ. Tự kiểm 1–2 bắt lỗi này trước khi ghi run, và các test cũ của `cascade_post` vẫn phải qua.

## 8. Review 3 vòng của plan

**Vòng 1 — đúng/sai, có bằng chứng.**
- **Cỡ ô:** đếm trên `p4_eval.load_runs()` ngày 2026-11-04 (script tạm trong scratchpad, chỉ đọc). Tổng S: TB 755, SWE 459; F⁺: TB 922, SWE 90. Khớp bảng dữ liệu ở tài liệu bổ sung S2.
- **Ngưỡng ∞:** suy từ `qcd/detect.py:45-47`. Với n = 18 và α = 0,05: ⌈19·0,95⌉ = 19 > 18, ra ∞. Với n = 19: ⌈20·0,95⌉ = 19 ≤ 19, ra hữu hạn. Ngưỡng n ≥ 19 đúng.
- **Rút run theo task độc lập:** `qcd/detect.py:36`.
- **Không có trích dẫn mới; không có số mới trong plan** ngoài số đếm dữ liệu.

**Vòng 2 — thẩm định thiết kế.**
- **Có cách đơn giản hơn không?** So riêng trên TB với ngưỡng cũ thì rẻ hơn, nhưng không bỏ được cơ chế đang bị nghi (ngưỡng hiệu chỉnh trên cả hai họ). Hiệu chỉnh theo ô là phép thử nhỏ nhất bỏ được cơ chế đó.
- **Đủ 6 phần theo §5.** DoD đo được bằng run, tự kiểm, pin script và số trang.
- **Phương pháp luận:**
  - không rò rỉ: fold hiệu chỉnh và fold test giữ nguyên;
  - metric không đổi: phát hiện và PFA theo task;
  - mọi detector chịu cùng ô, cùng n;
  - không đổi metric sau khi thấy số: mục B thêm ngưỡng, giữ nguyên ngưỡng 3 bước đã báo cáo.
- **Nhất quán với quyết định:** #39 (M1k là comparator rẻ chính; mục A kiểm chính so sánh này) và #40 (thang bằng chứng ba mức; mục A và B đều thuộc mức mô tả).

**Vòng 3 — phản biện.**
- **Câu khó nhất:** "chia nhỏ ô làm ngưỡng nhiễu hơn; có phải LLM thua M1k chỉ vì điều này?"
  - Hai cách hiệu chỉnh được in cạnh nhau, và mọi detector dùng cùng ô.
  - Nhưng một thang điểm rời rạc có trần (LLM) có thể chịu n nhỏ khác với thang điểm liên tục (M1, M1k). Nêu điều này như giới hạn nếu số cho thấy chênh lệch theo hướng đó.
- **Giả định chưa kiểm:** trao đổi được trong ô. Đây vẫn là giả định, nhưng hẹp hơn giả định trong scaffold.
- **Edge case:**
  - ô không có run test ở một fold: không xảy ra, vì mỗi ô có run trong mọi fold theo bảng §2;
  - ngưỡng ∞: được đếm và báo cáo;
  - τ trong vùng bị loại ở mục B: được đếm.
- **Mâu thuẫn với chương khác:**
  - §8.1 hiện viết "calibration per task family deserves study"; sau mục A, phải sửa thành mô tả kết quả;
  - §8.5 cũng phải sửa;
  - §7.5 báo động muộn thêm câu về độ nhạy.
- **"Nghe xuôi tai nhưng chưa có bằng chứng":** câu "per-scaffold calibration let false alarms concentrate on one family" dựa trên phân nhóm PFA của run `cascade-post`. Mục A in thêm PFA theo họ dưới cả hai cách hiệu chỉnh để kiểm lại câu này.

## 9. Bổ sung sau checkpoint (user chọn "đo thêm rồi sửa", 2026-11-04)

**Lý do.** Run `cascade-rev` chạm điểm dừng §6. Khi hiệu chỉnh theo ô, ở α = 0,1, L − M1k = +0,072 [0,039; 0,103]. Mục B lại cho thấy phần hơn của L so với M1 khi hiệu chỉnh theo scaffold nằm ở các bước cuối. Cần biết điều này có lặp lại khi hiệu chỉnh theo ô không, trước khi viết lại định vị.

**C — mục B dưới hiệu chỉnh theo ô** (chốt trước khi chạy):
- **Đầu vào chung với mục A:** hiệu chỉnh theo ô (scaffold, họ task); detector `EXTRA`; α 0,1 và 0,05; seed 0–4.
- **Mốc cắt như mục B:** c ∈ {1, 3, 5} và ⌈f·T⌉ với f ∈ {0,1; 0,2}.
- **Phạm vi:** tất cả, TB, SWE.
- **Đầu ra:**
  - phát hiện với CI;
  - bốn tương phản của mục A, với CI;
  - tỷ lệ τ rơi vào vùng bị loại, theo phạm vi.
- **Tính chất:** mô tả, không kiểm định.
- **Run:** `results/cascade-revx/<ts>_seed0`, lệnh `revx`.
- **Tự kiểm** (lệch thì không ghi run):
  1. phát hiện không cắt, theo ô, trùng hàng `cellcal`/`cell`/`detect` của run `cascade-rev` ở cả ba phạm vi (≤ 1e-12);
  2. cùng hàm tính mốc cắt, chạy trên báo động hiệu chỉnh theo scaffold, trùng mọi hàng `late_cut` của run `cascade-rev` (mean, lo, hi; ≤ 1e-12).

**Bước 4–6 viết lại** (thay §5 bước 4):
- **Bằng chứng chính** vẫn là kết quả đăng ký trước (hiệu chỉnh theo scaffold).
- **Tóm tắt, đóng góp, kết luận** nêu rõ: so sánh với M1k đổi chiều theo cách hiệu chỉnh; ở α = 0,05, hiệu chỉnh theo ô không kết luận được; thêm kết quả mục C.
- **§7:**
  - thêm đoạn về hiệu chỉnh theo họ task (bảng hai cách hiệu chỉnh: L, C0.5, M1, M1k ở α = 0,1, phạm vi tất cả và TB);
  - thêm một câu về độ nhạy của báo động muộn.
- **§8.1** viết lại: đồng hồ và họ task là cùng một lối tắt.
- **§9:**
  - thêm giới hạn: phân tích theo ô là hậu nghiệm;
  - thêm giới hạn: ô nhỏ ở α = 0,05.
- **Tài liệu bổ sung:** S3.16 (mục A), S3.17 (mục B và C).
- **Giới hạn trang:** bài chính ≤ 15 trang; cắt bớt ở chính các mục bị viết lại.
- **Review:** review 3 vòng, rồi một lượt review độc lập (subagent context sạch) cho phần định vị mới, vì tóm tắt và đóng góp đổi.
- **Điểm dừng:** không giữ được 15 trang mà không bỏ nội dung user đã duyệt.
