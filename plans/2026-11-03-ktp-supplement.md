# Plan — Run bổ sung cho các số kiểm tra phụ [KTP] của Bậc 2

- **Trạng thái:** user duyệt 2026-11-03; thực thi native trên `main`.
- **Thực thi (2026-11-03):** bước 0–4 xong. Run `results/cascade-supp/20261103-185251_seed0` và `results/cascade-retest/20261103-185306_seed0` (commit `6fbc11f`, `code_dirty: false`); báo cáo Bậc 2 bản 3 (§8 đối chiếu [KTP] → run).
- **Căn cứ:**
  - Quyết định #39 (2026-11-03): user chọn định vị B, bài đánh giá.
  - Báo cáo Bậc 2 bản 2 `docs/2026-11-03-post-review/report.md`. Các số đánh dấu [KTP] đến từ script nháp của người review độc lập (`scratchpad/review-bac2/`), chưa thành run.
  - CLAUDE.md §4 và §12: chỉ trích số từ run có `params.json` ghi `code_dirty: false`.
- **Tính chất:** hậu nghiệm và mô tả. Mọi số ở đây đều đã được thấy ở dạng [KTP]. Plan chỉ chốt định nghĩa để chạy lại thành run; không thêm detector, không thêm họ kiểm định.

## 1. Mục tiêu và tiêu chí xong (DoD)

**Mục tiêu.** Mọi số [KTP] có thể vào bài theo khung B đều có run tương ứng. Sửa luôn điểm lệch R4 của Bậc 2: tách run S và F⁺ như plan Bậc 2 §4H muốn.

**Xong khi có:**

1. Run `results/cascade-supp/<ts>_seed0` (`code_dirty: false`) gồm các mục S1–S6 ở mục 4. Lệnh tự kiểm trước khi ghi (mục 4, "Tự kiểm"); lệch thì không ghi run.
2. Run `results/cascade-retest/<ts>_seed0` mới (`code_dirty: false`) gồm mục S7.
   - Mọi hàng của run retest cũ `20261103-175059_seed0` phải có trong run mới với giá trị trùng (sai lệch ≤ 1e-12), kiểm bằng script.
   - Run cũ giữ nguyên, không xóa.
3. Báo cáo Bậc 2 bản 3:
   - mọi nhãn [KTP] được thay bằng số của hai run trên, hoặc ghi rõ là bỏ và vì sao;
   - có bảng "giá trị [KTP] cũ → giá trị của run", nêu lý do mọi chỗ khác;
   - số kiểm bằng script với các run.
4. Test mới qua; toàn bộ `python -m pytest -q tests/` qua.

## 2. Giả định và ẩn số

**Đã giải trước khi viết plan** (kiểm trong phiên này):
- Code của người review dùng đúng hàm của `qcd/cascade_post.py` (`load`, `stat_fns`, `slow`) và dữ liệu đã có. Không cần gọi API.
- Ngưỡng `Gt` lấy từ `TH` do `slow` trả, cùng đường tham chiếu đã tái tạo run chính.
- Pilot có 15 run S mỗi scaffold, đủ để tính k₀ theo scaffold ở mức mô tả.
- Thời gian: `slow` cho 3 detector cộng phần retest mất 15 giây (run retest cũ); toàn bộ `cascade-post` mất 14 phút. Run bổ sung chỉ dùng `slow` cho 6 detector, ước dưới 5 phút.

**Giả định:**
- Định nghĩa trong script của người review là định nghĩa hợp lý cho từng số. Plan giữ định nghĩa đó, trừ hai chỗ ghi ở mục 4 (McNemar trên run chấm đủ bước; thêm CI cho hiệu ứng nhãn phân tầng).

**Ẩn số còn lại** (không ảnh hưởng thiết kế, xử lý ở bước 3):
- Số của run có thể khác số [KTP] một chút, vì định nghĩa tập run khác (ví dụ McNemar). Báo cáo in cả hai và lý do; không chỉnh định nghĩa cho khớp.

## 3. Phương án đã cân nhắc

- **Trích thẳng script của người review:** không được, vì không có `params.json`, commit và `code_dirty` (§12).
- **Một lệnh mới duy nhất, gồm cả phần retest:** phải chép lại vòng lặp tính kết cục của `retest_cmd` (khoảng 15 dòng). Thay vào đó, plan thêm hàng vào `retest_cmd` rồi chạy lại. Lần chạy lại đồng thời là phép kiểm: mọi hàng cũ phải trùng.
- **Thêm `Gt` với k₀ theo scaffold như một detector mới:** cho câu trả lời sạch hơn về cổng thời gian, nhưng là phân tích hậu nghiệm mới ngoài phạm vi "đăng ký số [KTP]". Không làm. k₀ theo scaffold chỉ in để mô tả, như plan Bậc 2 đã hứa.
- **Ước lượng "mức mất độ phủ kỳ vọng" của bootstrap (0,006–0,027) [KTP]:** người review tính tay, không có script. Không tái tạo; báo cáo bỏ con số này và dựa vào bằng chứng đã có trong run (ước lượng điểm nằm ngoài CI).

## 4. Thiết kế (chốt trước khi chạy)

Chung cho S1–S4: ngưỡng của run chính (đường `slow`), 5 seed, α ∈ {0,1; 0,05}, CI 95% bootstrap theo task (`p4_eval.cell`, 10.000 lần rút = `metrics.REPS`, như các hàng `subgroup`/`p1_scaffold`). Bản duyệt ghi nhầm 2.000; sửa sau review code 2026-11-03.

### S1. Cổng thời gian theo scaffold (`gt_scaffold`)

Với từng scaffold:
- `open_share_S_Gt`: Σ max(0, T − k₀ + 1) / Σ T trên mọi run S, k₀ = 34.
- `open_share_S_C0.5`: tỷ lệ bước có W^{M1} ≥ 0,5 trên mọi run S (vai trò test), trung bình 5 seed. Để so với tỷ lệ mở của `Gt`.
- `T_median_S`, `T_ge_k0_share_S`.
- `k0_scaffold`: `pick_k0` trên 15 run S pilot của scaffold, cap 0,25; kèm tỷ lệ mở trên pilot. Chỉ mô tả, không đánh giá.
- Theo α: số ô (seed × split, trên 25) có h = −1, h = 100, h = +∞ của `Gt`.
- Theo α: `alarm_at_k0_share`, tỷ lệ báo động của `Gt` rơi đúng bước k₀, gộp 5 seed, kèm số báo động.

### S2. Δ(C₀.₅ − Gt) khi bỏ mini-SWE-agent (`gt_delta`)

Theo α, d_r = f_r(C₀.₅) − f_r(Gt) trên run F⁺, f_r như `det_frac`:
- `delta_detect_excl_mini`: Δ trên run F⁺ của ba scaffold còn lại, CI như `scaffold_split_rows`.
- `mini_share`: Σ d_r trên run F⁺ mini-SWE-agent / Σ d_r trên mọi run F⁺.

### S3. Hiệu ứng nhãn phân tầng theo độ dài (`labels_strat`)

Detector M1, M1k, B0, L, C₀.₅; theo α.
- Báo động theo run: trung bình 5 seed trên run S.
- `diff_raw`: tỷ lệ báo động ở run S có `incorrect` trừ run S không có.
- `diff_strat`:
  - Tầng = scaffold × tứ phân vị T trong scaffold. Mốc là `np.quantile` 0,25/0,5/0,75 của T trên run S của scaffold; gán tầng bằng `searchsorted(side="right")`.
  - Chỉ giữ tầng có cả hai nhóm.
  - Lấy trung bình có trọng số của hiệu trong từng tầng; trọng số là số run có `incorrect` của tầng.
  - CI: bootstrap theo task, tính lại tỷ lệ và trọng số với trọng số task của từng lần rút (thêm so với script của người review).
- `T_median` theo scaffold × nhóm nhãn (mô tả).

### S4. Backbone trong TB (`subgroup_tb`, `composition`)

- PFA theo task (run S) và phát hiện (run F⁺) của M1, M1k, B0, L, L2, C₀.₅ trên từng backbone, chỉ trong TB. Dùng `subgroup_rows` với tập mặt nạ truyền vào.
- Bỏ nhóm không có run.
- Bảng số run S và F⁺ theo backbone × họ task.

### S5. Oracle nội suy theo PFA gộp (`oracle_matched`, suy từ bảng `cascade-post`)

- Cặp (L, M1), (L, M1k), (C₀.₅, M1), (C₀.₅, M1k); β ∈ {0,05; 0,1}.
- Đích là PFA gộp của detector LLM ở β. Phát hiện của detector rẻ tại đích được nội suy tuyến tính theo các hàng `oracle_exact` (β = 0,01…0,20).
- Đường PFA của detector rẻ phải tăng chặt theo β, và đích phải nằm trong khoảng của đường; nếu không thì ghi NaN và cờ.
- Params ghi đường dẫn và sha256 của bảng nguồn.

### S6. Lệch tâm của bootstrap tính lại calibration (`recal_shift`, suy từ bảng `cascade-post`)

Với mọi hàng `recal`: (lo + hi)/2 − ước lượng điểm.

### S7. Retest bổ sung (thêm hàng vào `retest_cmd`, chạy lại)

Trên các bước được chấm ở cả hai lần, như R1–R3 hiện có:
- `R2_up_share` (điểm tăng), `R2_down_share` (điểm giảm).
- `R3_n_distinct_orig`, `R3_n_distinct_retest`; `R3_share0_orig`, `R3_share0_retest`.

Trên run S chấm đủ bước (cùng tập với `R3_max100_share_S_*` hiện có):
- `R3_max100_S_orig_only`, `R3_max100_S_retest_only`.
- `R3_max100_S_mcnemar_p`: McNemar chính xác hai phía (`scipy.stats.binomtest`). Hậu nghiệm.
- Người review tính trên mọi run S được chấm, kể cả run chưa đủ bước. Plan dùng run đủ bước cho khớp với R3.

R4 tách theo quần thể: `R4_outcome_flip_S`, `R4_outcome_flip_F+`. Hàng R4 gộp hiện có vẫn giữ.

### Tự kiểm trong lệnh `supp` (lệch → không ghi run)

- Δ(C₀.₅ − Gt) gộp tính lại trùng hàng `test_post` của `cascade-post` (≤ 1e-12).
- `diff_raw` của từng detector trùng hiệu `pfa_run` của hàng `labels` trong `cascade-post` (≤ 1e-12).
- `diff_strat` với ma trận đếm toàn 1 trùng ước lượng điểm (test).

## 5. Các bước và checkpoint

0. Ghi #39 (đã xong); user duyệt plan.
1. **TDD** (`tests/test_cascade_post.py`):
   - `strat_diff` trên dữ liệu tổng hợp: hai tầng biết trước đáp án; tầng thiếu một nhóm bị bỏ; với W toàn 1 trả đúng ước lượng điểm.
   - `interp_at`: nội suy đúng; đích ngoài khoảng hoặc đường không tăng → NaN.

   Viết test, thấy fail, cài đặt, thấy pass.
2. **Code:**
   - `supp_cmd` (S1–S6, tự kiểm);
   - thêm hàng S7 vào `retest_cmd`;
   - `subgroup_rows` nhận tập mặt nạ (mặc định giữ như cũ);
   - lệnh `supp` trong CLI.

   Chạy toàn bộ test, rồi commit. Từ đây tới hết bước 3 không sửa `qcd/`.
3. **Chạy** `cascade_post.py supp` và `cascade_post.py retest`. Kiểm:
   - cả hai run có `code_dirty: false`;
   - các hàng cũ của run retest trùng (DoD 2);
   - so số của run với số [KTP] trong báo cáo.

   Commit hai run.
4. **Báo cáo bản 3:**
   - thay [KTP] bằng số của run;
   - thêm bảng đối chiếu cũ/mới;
   - kiểm số bằng script;
   - review 3 vòng (§6);
   - cập nhật trạng thái plan và CLAUDE.md §0.

   Commit.

Phụ thuộc: 2 sau 1; 3 sau 2; 4 sau 3. Không có bước đắt.

## 6. Chi phí và điểm dừng

**Chi phí:**
- 0 USD, không gọi API.
- CPU dưới 10 phút.
- Thời gian thực khoảng 1,5–2 giờ.

**Điểm dừng:**
- Tự kiểm lệch, hoặc hàng cũ của retest khác → dừng, dùng `systematic-debugging`.
- Số của run khác số [KTP] quá mức làm tròn mà không giải thích được bằng định nghĩa ở mục 4 → dừng, báo user. Không chỉnh định nghĩa cho khớp.

## 7. Pre-mortem

- **Rủi ro lớn nhất: chỉnh định nghĩa cho số ra "đẹp" hoặc ra đúng số [KTP].**
  - Phòng: định nghĩa chốt ở mục 4, kể cả hai chỗ khác script của người review.
  - Báo cáo in mọi số, kể cả số bất lợi cho detector LLM (L dưới M1 ở PFA gộp khớp; hiệu ứng nhãn còn ở L và C₀.₅).
- **Rủi ro thứ hai: sửa `retest_cmd` làm đổi âm thầm số cũ.**
  - Phòng: so toàn bộ hàng cũ với run mới (DoD 2).
- **Rủi ro thứ ba: CI của hiệu phân tầng sai.**
  - Phòng: test với W toàn 1 và dữ liệu tổng hợp có đáp án.

## 8. Review 3 vòng của plan

**Vòng 1, đúng/sai:**
- Đã kiểm trong phiên này:
  - k₀ = 34 và 15 run S pilot mỗi scaffold;
  - thời gian của hai run Bậc 2 lấy từ `started_at`/`finished_at` trong `params.json`.
- Hàm dùng đều có trong code: `load`, `stat_fns`, `slow`, `det_frac`, `scaffold_split_rows`, `subgroup_rows`, `pick_k0`, `p4_eval.cell`, `metrics.ratio`, `p3.write_run`, `retest_cmd`.
- Định nghĩa S1–S7 đối chiếu với script `gt_chk.py`, `label_strat.py`, `len_chk.py`, `retest_chk.py`, `dump9.py` của người review.
- Danh sách [KTP] đối chiếu với mọi dòng có nhãn [KTP] trong báo cáo bản 2.

**Vòng 2, thiết kế:**
- Có đủ 6 phần theo §5.
- DoD đo được: run, tự kiểm, so hàng cũ, test.
- **Phương án đơn giản hơn:** trích script nháp không hợp lệ theo §12. Thêm hàng vào `retest_cmd` gọn hơn chép vòng lặp.
- **Nhất quán với quyết định:** #39 (khung B), #38 (Bậc 2), §12.
- **Lỗ hổng phương pháp:** tất cả là hậu nghiệm, mô tả, trên fold test đã mở. McNemar là kiểm định hậu nghiệm duy nhất, ghi rõ.

**Vòng 3, phản biện:**
- **Câu hỏi khó nhất:** "Các số này đã được thấy trước; chọn số nào để đăng ký có phải là chọn theo kết quả?"
  - Trả lời: đăng ký mọi số [KTP] của báo cáo bản 2, kể cả số bất lợi.
  - Chỉ bỏ một số (ước lượng mất độ phủ), vì không có script, và đã ghi lý do.
- **Ca biên:**
  - tầng chỉ có một nhóm nhãn;
  - backbone không có run S trong TB;
  - scaffold không có báo động `Gt` (tỷ lệ NaN, kèm số báo động 0);
  - đích nội suy nằm ngoài đường oracle.
- **Mâu thuẫn:** báo cáo bản 2 có thể đổi số ở bước 4; bản thảo chưa sửa, nên chưa có mâu thuẫn với bản thảo.
- **Chỗ "nghe xuôi tai":** hiệu phân tầng theo T chỉ kiểm soát độ dài, không kiểm soát mọi khác biệt giữa run có và không có `incorrect`. Báo cáo sẽ ghi là "còn sau khi kiểm soát độ dài", không viết là "do nhãn".
