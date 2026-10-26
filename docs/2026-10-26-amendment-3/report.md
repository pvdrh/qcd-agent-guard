# Báo cáo số liệu amendment 3 — X1–X5

- **Ngày:** 2026-10-26.
- **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-26 ở ⏸ D3 (quyết định #25). Bản thảo đã được sửa theo phương án A ở Task 9 và user duyệt ở ⏸ D4. Báo cáo giữ nguyên nội dung lúc D3; cách đọc G1 cho A_ngắn dưới 0,5 được thêm sau đó ở amendment 4 (`preregistration-part-b-amendment-4.md`, chốt ở commit `a20619f`).
- **Căn cứ:**
  - amendment 3 của Phần B, `preregistration-part-b-amendment-3.md` (cùng thư mục), chốt ở commit `4c7adb3`;
  - thiết kế `design.md` (cùng thư mục, quyết định #24);
  - plan thực thi `plans/2026-10-26-amendment-3.md`.
- **Tệp đi kèm:** `manuscript/tables/pl-x1.md` … `pl-x5.md` và `bang-x.md`, sinh bằng hàm `amend3_tables` của `manuscript/scripts/make_tables.py` từ `table.csv` của E3. Số ở mục 3–7 chép từ các bảng này, trừ chỗ ghi nguồn khác.
- **Quy ước trình bày:**
  - Mọi kết quả X1–X5 là **khám phá, đăng ký sau khi mở fold test** (amendment 3, "Tính chất"). Không có kiểm định nào; CI chỉ để mô tả.
  - Mọi số là trung bình 5 seed ± độ lệch chuẩn qua seed. Khoảng trong ngoặc vuông là CI 95% bootstrap percentile theo cụm task, 10.000 lần, có điều kiện theo fold và mô hình đã train (amendment 3 F1.3). Hiệu ghép cặp Δ chỉ có ước lượng điểm và CI.
  - Báo cáo không kết luận phương pháp nào tốt hơn (CLAUDE.md §4). Phần đọc của mỗi X chỉ gồm các câu "Cách đọc" khai báo trước ở amendment 3, chép nguyên văn rồi áp vào số.
  - M1-out là biến thể của X5; mã trong `table.csv` là `M1out`.

## 1. Nguồn

| Bước | Run | Commit code | Thời gian |
|---|---|---|---|
| T1 — tune M1-out | `results/p4-amend3-tune/20261026-113502_seed0` | `65962c6` | `11:29:01–11:35:03` |
| T2 — train lại M1-out, 5 seed | `results/p4-amend3-final/20261026-113626_seed0` | `65962c6` | `11:35:42–11:36:27` |
| E3 — đánh giá X1–X5 | `results/p4-amend3-eval/20261026-113849_seed0` | `8d9f7ed` | `11:36:49–11:38:49` |

- Cả ba run chạy ngày 2026-10-26 và có `code_dirty: false` lúc bắt đầu lẫn lúc kết thúc.
- Amendment 3 chốt ở commit `4c7adb3` lúc `10:37:51`, trước khi T1 bắt đầu.
- Diff của `qcd/` giữa `65962c6` và `8d9f7ed` rỗng; commit `8d9f7ed` chỉ thêm kết quả của T1 và T2.
- E3 dùng dự đoán của M1, M2, B0–B4 trong `results/p3-final/20261022-003359_seed0` (commit `0940957`) và dự đoán của M1-out trong T2. sha256 của hai tệp `predictions.parquet` khớp `outputs_sha256` của run nguồn (P4-D15).

## 2. Tự kiểm

- **Ngưỡng:** E3 tính lại 1.400 ô ngưỡng của P3 final và 200 ô của M1-out; 0 ô lệch (amendment 3 F1.2).
- **Hồi quy với E1:** E3 tính lại 276 hàng của E1 bằng code mới, gồm tỷ lệ phát hiện của độ nhạy 5b, metric F⁺ trên toàn bộ run F⁺ ở d = 0 và hiệu ℓ của độ nhạy 6; 0 hàng lệch (thiết kế, DoD 4).
- **Tập run** (`n_sets` của E3, khớp số mô tả ghi ở amendment 3):
  - 677 run cho độ nhạy 6;
  - 352 run F⁺ cho X3 (ii) và 1.198 run S cho X3 (i);
  - 839 run F⁺ cho X4;
  - ρ = 0,4576…; q1 = 24, q2 = 49.
- **Run lỗi:** E3 có 0 run lỗi ở mọi phương pháp và mọi quần thể S, F⁺, F⁰ (`failed_runs`). Với M1-out, T1 có 0 run lỗi; T2 có 0 run lỗi ở tập hiệu chỉnh S và ở run S, F⁺, F⁰ của tập test.
- **Cấu hình hòa (U3):** ở cả năm outer fold, đúng 1 cấu hình đạt mục tiêu tune lớn nhất (T1, `ties`), nên không có hòa. Cấu hình được chọn ở outer 0–4 là các cấu hình số 12, 4, 3, 8 và 5.
- **h = +∞:** M1-out có 15/200 ô ngưỡng với h = +∞, đều do quá ít task hiệu chỉnh (T2, `h_inf`: `few` 15, `failed` 0). Các ô này nằm ở SWE-agent, α = 0,05, outer 0–2, × 5 seed, tức cùng các ô như mọi phương pháp ở E1 (mục 7.1 của bản thảo). Không ô nào có h = 0.
- **Điểm dừng (i) của M1-out:** không kích hoạt (T2, `stop_i_trigger` rỗng).
- **CI Clopper–Pearson theo seed** của PFA theo run của M1-out (section `cp`, 50 hàng): không hàng nào có cận dưới lớn hơn α.
- **Thời gian (U2):** T1 mất 361,4 giây; T2 và E3 mỗi run dưới 3 phút. Tổng T1 + T2 dưới 30 phút như U2 ước.

## 3. X1 — báo động theo tầng độ dài

**Nhãn:** khám phá, đăng ký sau khi mở fold test. Bảng: `pl-x1.md`. Mục này dùng phạm vi gộp, trừ đoạn "Theo scaffold" ngay sau câu đọc thứ hai; Δ_tầng theo scaffold nằm ở bảng "X1: Δ_tầng theo scaffold" của `pl-x1.md`.

Tầng dùng q1 = 24, q2 = 49 của độ nhạy 5b. Số run, số task và trung vị T lấy từ `table.csv` của E3 (cột `n_S`, `n_F`, `n_tasks_S`, `n_tasks_F`, `n_tasks`; hàng `median_T`):

| Tầng | Run S (task) | Run F⁺ (task) | Task chung của bootstrap | Trung vị T: S / F⁺ / F⁰ |
|---|---|---|---|---|
| thấp | 581 (301) | 349 (178) | 402 | 17 / 18 / 17 |
| giữa | 499 (328) | 333 (176) | 429 | 34 / 35 / 35 |
| cao | 134 (90) | 330 (136) | 184 | 65 / 82 / 72 |

Δ_tầng là tỷ lệ run F⁺ có báo động trừ PFA theo run trên S (amendment 3 F2.2). Ba phương pháp dưới đây là M1, B0 (mức nền của F2.5) và M1-out; các phương pháp khác ở `pl-x1.md`.

| Phương pháp, α | Δ tầng thấp | Δ tầng giữa | Δ tầng cao |
|---|---|---|---|
| M1, α = 0,1 | 0,062 ± 0,012 [0,028; 0,098] | 0,267 ± 0,010 [0,204; 0,331] | 0,281 ± 0,021 [0,184; 0,380] |
| B0, α = 0,1 | 0,000 ± 0,000 [0,000; 0,000] | 0,121 ± 0,005 [0,079; 0,165] | 0,194 ± 0,006 [0,105; 0,285] |
| M1-out, α = 0,1 | 0,060 ± 0,014 [0,027; 0,095] | 0,235 ± 0,014 [0,172; 0,298] | 0,325 ± 0,016 [0,231; 0,420] |
| M1, α = 0,05 | 0,019 ± 0,006 [0,000; 0,039] | 0,141 ± 0,011 [0,098; 0,189] | 0,275 ± 0,004 [0,184; 0,366] |
| B0, α = 0,05 | 0,000 ± 0,000 [0,000; 0,000] | 0,057 ± 0,006 [0,026; 0,090] | 0,238 ± 0,022 [0,134; 0,337] |
| M1-out, α = 0,05 | 0,004 ± 0,003 [−0,003; 0,012] | 0,108 ± 0,011 [0,071; 0,150] | 0,282 ± 0,018 [0,196; 0,366] |

Hai thành phần của Δ_tầng ở α = 0,1, theo thứ tự tầng thấp, giữa, cao:

- M1: PFA trên S là 0,034 ± 0,002 [0,019; 0,053], 0,095 ± 0,008 [0,069; 0,123] và 0,299 ± 0,012 [0,219; 0,376]; báo động trên F⁺ là 0,096 ± 0,011 [0,068; 0,129], 0,363 ± 0,007 [0,301; 0,424] và 0,580 ± 0,011 [0,516; 0,643].
- B0: PFA trên S là 0,000 ± 0,000 [0,000; 0,000], 0,054 ± 0,004 [0,036; 0,075] và 0,587 ± 0,014 [0,502; 0,670]; báo động trên F⁺ là 0,000 ± 0,000 [0,000; 0,000], 0,175 ± 0,008 [0,138; 0,218] và 0,781 ± 0,011 [0,740; 0,820].

Tỷ lệ phát hiện của độ nhạy 5b, để tham chiếu (F2.2 (d)), khớp E1: với M1 ở α = 0,1 là 0,096 [0,067; 0,128], 0,317 [0,262; 0,372] và 0,424 [0,361; 0,485].

**Cách đọc** (amendment 3 F2.5), áp vào số:

> B0 chỉ dùng độ dài. Trong tầng thấp và tầng giữa, trung vị T của S và F⁺ gần nhau. Vì vậy Δ_tầng của B0 ở hai tầng này là mức nền khi chỉ dùng độ dài.

Trung vị T của S và F⁺ là 17 và 18 ở tầng thấp, 34 và 35 ở tầng giữa. Mức nền của B0 ở tầng thấp là 0,000 ở cả hai mức α; ở tầng giữa là 0,121 khi α = 0,1 và 0,057 khi α = 0,05.

> Δ_tầng của M1 cao hơn của B0 ở hai tầng này nghĩa là M1 tách run F⁺ khỏi run S trong cùng mức độ dài.

Ở cả hai tầng và cả hai mức α, điểm ước lượng Δ_tầng của M1 cao hơn của B0: 0,062 so với 0,000 và 0,267 so với 0,121 khi α = 0,1, còn 0,019 so với 0,000 và 0,141 so với 0,057 khi α = 0,05.
Theo câu trên, M1 tách run F⁺ khỏi run S trong cùng mức độ dài ở hai tầng này.
Amendment không định nghĩa CI cho hiệu Δ_tầng của M1 trừ Δ_tầng của B0, nên phép so ở đây chỉ dùng điểm ước lượng. Ở tầng thấp khi α = 0,05, CI của M1 chứa 0: cận dưới hiện là 0,000 sau khi làm tròn, còn giá trị chưa làm tròn là −0,00018.

Tiền đề của câu đọc này (trung vị T của S và F⁺ gần nhau) và các số ở trên đều là số của phạm vi gộp.
Theo scaffold, có 6 ô ở tầng thấp hoặc tầng giữa mà điểm ước lượng Δ_tầng của M1 không lớn hơn của B0, làm tròn 3 chữ số. Danh sách sinh bằng script từ các hàng `x1` của E3, kèm số run của từng tầng (cột `n_S`, `n_F`):

- OpenHands, tầng thấp, α = 0,1: M1 −0,003 [−0,048; 0,047], B0 0,000 [0,000; 0,000]; 199 run S, 72 run F⁺
- SWE-agent, tầng thấp, α = 0,1: M1 −0,036 [−0,113; 0,000], B0 0,000 [0,000; 0,000]; 28 run S, 5 run F⁺
- SWE-agent, tầng giữa, α = 0,1: M1 −0,064 [−0,138; −0,004], B0 0,000 [0,000; 0,000]; 50 run S, 5 run F⁺
- SWE-agent, tầng thấp, α = 0,05: M1 −0,036 [−0,113; 0,000], B0 0,000 [0,000; 0,000]; 28 run S, 5 run F⁺
- SWE-agent, tầng giữa, α = 0,05: M1 −0,040 [−0,102; 0,000], B0 0,000 [0,000; 0,000]; 50 run S, 5 run F⁺
- Terminus2, tầng thấp, α = 0,05: M1 0,000 [0,000; 0,000], B0 0,000 [0,000; 0,000]; 131 run S, 64 run F⁺

Ở 10 ô còn lại, trong 16 ô (4 scaffold × 2 tầng × 2 mức α), điểm ước lượng Δ_tầng của M1 lớn hơn của B0. Amendment không khai báo cách đọc riêng cho từng scaffold, nên báo cáo chỉ liệt kê các ô này.

> Ở tầng cao, trung vị T của F⁺ lớn hơn của S (82 so với 65), nên vẫn lẫn độ dài.

Trung vị T ở tầng cao là 82 với F⁺ và 65 với S. Vì vậy Δ_tầng ở tầng cao, 0,281 với M1 và 0,194 với B0 khi α = 0,1, vẫn lẫn độ dài.

> Tầng cao chỉ có 134 run S (5 run ở mini-SWE-agent), nên CI ở tầng này rộng.

Tầng cao có 134 run S, trong đó 5 run ở mini-SWE-agent. CI của Δ_tầng ở tầng cao với M1 khi α = 0,1 là [0,184; 0,380].

## 4. X2 — AUROC trong nhóm (scaffold, task)

**Nhãn:** khám phá, đăng ký sau khi mở fold test. Bảng: `pl-x2.md`. Các đại lượng không phụ thuộc α.

Số cặp (F⁺, S) cùng scaffold và cùng fold, theo cột `n_pairs_within`, `n_pairs_short`, `n_pairs_cross`:

| Phạm vi | Cặp cùng task | Cặp của A_ngắn | Cặp khác task |
|---|---|---|---|
| gộp | 493 | 194 | 76.454 |
| OpenHands | 228 | 71 | 39.996 |
| Terminus2 | 190 | 81 | 17.448 |
| mini-SWE-agent | 75 | 42 | 18.703 |

SWE-agent không có nhóm (scaffold, task) nào có cả run S và run F⁺.

Phạm vi gộp, ba phương pháp mà cách đọc nhắc tới; các phương pháp khác ở `pl-x2.md`:

| Phương pháp | A_trong | A_ngoài | A_ngắn |
|---|---|---|---|
| M1 | 0,630 ± 0,005 [0,577; 0,684] | 0,738 ± 0,001 [0,708; 0,769] | 0,330 ± 0,013 [0,259; 0,406] |
| B0 | 0,598 ± 0,000 [0,543; 0,656] | 0,694 ± 0,000 [0,662; 0,727] | 0,000 ± 0,000 [0,000; 0,000] |
| M1-out | 0,650 ± 0,007 [0,596; 0,703] | 0,742 ± 0,001 [0,713; 0,771] | 0,374 ± 0,001 [0,301; 0,449] |

- Tỷ lệ cặp cùng task là w = 0,006 ± 0,000 [0,005; 0,007] ở mọi phương pháp. Theo đẳng thức A_gộp = w·A_trong + (1 − w)·A_ngoài, A_gộp gần bằng A_ngoài; với M1, A_gộp là 0,738 ± 0,001 [0,707; 0,768].
- Ở A_ngắn, không phương pháp nào có điểm ước lượng lớn hơn 0,5. Hai giá trị cao nhất là của B1, 0,466 ± 0,000 [0,411; 0,521], và B2, 0,443 ± 0,000 [0,372; 0,516].

M1 theo scaffold:

| Scaffold | A_trong | A_ngoài | A_ngắn |
|---|---|---|---|
| OpenHands | 0,660 ± 0,003 [0,579; 0,738] | 0,754 ± 0,001 [0,714; 0,791] | 0,303 ± 0,000 [0,184; 0,428] |
| Terminus2 | 0,665 ± 0,010 [0,566; 0,758] | 0,734 ± 0,003 [0,679; 0,786] | 0,373 ± 0,020 [0,257; 0,504] |
| mini-SWE-agent | 0,451 ± 0,016 [0,324; 0,593] | 0,714 ± 0,001 [0,665; 0,762] | 0,295 ± 0,027 [0,156; 0,451] |

**Cách đọc** (amendment 3 F3.8), áp vào số:

> A_trong của M1 so với A_ngoài cho biết M1 phân biệt được run trong cùng một task đến đâu, so với phân biệt giữa các task. Đây là câu hỏi "M1 có học độ khó task không".

Ở phạm vi gộp, A_trong của M1 là 0,630 [0,577; 0,684] và A_ngoài là 0,738 [0,708; 0,769]. A_trong thấp hơn A_ngoài ở phạm vi gộp và ở cả ba scaffold có nhóm.

> A_ngắn của M1 lớn hơn 0,5, với CI không chứa 0,5, nghĩa là M1 xếp run F⁺ trên run S cùng task ngay cả khi run F⁺ ngắn hơn. Đây là tín hiệu ngoài độ dài.

A_ngắn của M1 ở phạm vi gộp là 0,330 [0,259; 0,406]: nhỏ hơn 0,5, và CI không chứa 0,5. Điều kiện của câu này không thỏa.
Amendment không khai báo cách đọc cho trường hợp A_ngắn nhỏ hơn 0,5, nên báo cáo không đọc thêm.
Theo scaffold, A_ngắn của M1 cũng nhỏ hơn 0,5 ở cả ba scaffold; riêng ở Terminus2, CI chứa 0,5.

> A_trong của M1 lớn hơn của B0 **không** đủ để kết luận M1 dùng thông tin ngoài độ dài.

A_trong của M1 (0,630) lớn hơn của B0 (0,598). Theo câu trên, điều này không đủ để kết luận M1 dùng thông tin ngoài độ dài.

> Giới hạn: trong một nhóm, model thay đổi; đơn vị cố định ở đây là (scaffold, task), không phải (model, task) như Disentangling. Số cặp ít (493), nên CI rộng. SWE-agent không có nhóm nào.

Phạm vi gộp có 493 cặp cùng task; mini-SWE-agent có 75 cặp; SWE-agent không có cặp nào.

## 5. X3 — đối chứng cho độ nhạy 6

**Nhãn:** khám phá, đăng ký sau khi mở fold test. Bảng: `pl-x3.md`. Các đại lượng không phụ thuộc α. Ở phạm vi gộp, (ii) dùng 352 run F⁺ và (i) dùng 1.198 run S.

Phạm vi gộp:

| Phương pháp | H_thật | H_giả | D = H_thật − H_giả | Hiệu tại τ giả trên S |
|---|---|---|---|---|
| M1 | 0,458 ± 0,007 [0,357; 0,563] | 0,383 ± 0,003 [0,299; 0,471] | 0,075 ± 0,006 [−0,064; 0,215] | 0,849 ± 0,003 [0,771; 0,925] |
| M2 | 0,301 ± 0,000 [0,215; 0,387] | 0,367 ± 0,000 [0,284; 0,460] | −0,066 ± 0,000 [−0,216; 0,067] | 0,624 ± 0,000 [0,565; 0,682] |
| M1-out | 0,062 ± 0,003 [−0,001; 0,125] | 0,087 ± 0,002 [0,041; 0,135] | −0,026 ± 0,004 [−0,109; 0,058] | 0,125 ± 0,001 [0,095; 0,155] |

- Hiệu ℓ của độ nhạy 6 trên 677 run: M1 1,024 ± 0,005 [0,909; 1,144], khớp E1; M2 0,723 ± 0,000 [0,640; 0,806]; M1-out 0,185 ± 0,001 [0,140; 0,229].
- Theo scaffold (`pl-x3.md`): CI của D chứa 0 ở cả 12 ô (4 scaffold × 3 phương pháp). Hiệu tại τ giả trên S dương, với cận dưới CI lớn hơn 0, ở cả 12 ô; giá trị nhỏ nhất là 0,044 ± 0,002 [0,005; 0,081] (OpenHands, M1-out).
- SWE-agent chỉ có 10 run F⁺ cho (ii) (cột `n_kept`).

Hồ sơ (iii), trung bình ℓ theo k − τ ở phạm vi gộp, trích năm điểm; đủ 20 điểm ở `pl-x3.md`:

| k − τ | M1 | M2 | M1-out |
|---|---|---|---|
| −15 | −1,132 ± 0,004 [−1,312; −0,963] | −0,790 ± 0,000 [−0,939; −0,647] | −0,034 ± 0,005 [−0,117; 0,045] |
| −6 | −0,386 ± 0,005 [−0,555; −0,227] | −0,140 ± 0,000 [−0,283; 0,001] | 0,176 ± 0,007 [0,083; 0,266] |
| −1 | −0,209 ± 0,006 [−0,374; −0,052] | −0,112 ± 0,000 [−0,246; 0,018] | 0,189 ± 0,004 [0,087; 0,289] |
| 0 | 0,106 ± 0,011 [−0,026; 0,237] | 0,117 ± 0,000 [−0,010; 0,245] | 0,237 ± 0,007 [0,124; 0,348] |
| +4 | 0,351 ± 0,006 [0,215; 0,488] | 0,311 ± 0,000 [0,181; 0,440] | 0,306 ± 0,003 [0,190; 0,423] |

**Cách đọc** (amendment 3 F4.6), áp vào số:

> (ii) Nếu CI của D nằm trên 0, hiệu tại τ lớn hơn hiệu ở 10 step trước τ. Nếu không, dữ liệu không tách được thay đổi tại τ khỏi xu hướng của ℓ trong run thất bại.

CI của D chứa 0 với M1 (0,075 [−0,064; 0,215]), M2 và M1-out ở phạm vi gộp, và ở mọi ô theo scaffold. Không ô nào có CI của D nằm trên 0.
Theo câu trên, dữ liệu không tách được thay đổi tại τ khỏi xu hướng của ℓ trong run thất bại.

> (i) Hiệu dương trên run S cho thấy ℓ có xu hướng tăng theo k ngay cả khi run không thất bại.

Ở phạm vi gộp, hiệu tại τ giả trên run S là 0,849 [0,771; 0,925] với M1, 0,624 [0,565; 0,682] với M2 và 0,125 [0,095; 0,155] với M1-out; hiệu này cũng dương ở mọi ô theo scaffold.
Theo câu trên, ℓ có xu hướng tăng theo k ngay cả khi run không thất bại, ở cả ba phương pháp.

> Hiệu gần 0 trên run S không loại được giả thuyết "ℓ tăng dần trong run thất bại", vì run S không đi xuống.

Câu này dành cho trường hợp hiệu gần 0. Mọi hiệu trên run S ở trên đều dương, với cận dưới CI lớn hơn 0, nên báo cáo không dùng câu này.

Hồ sơ (iii) chỉ để mô tả (F4.4). Amendment không khai báo cách đọc cho hồ sơ, nên báo cáo chỉ dẫn số.

## 6. X4 — dịch τ khi đánh giá

**Nhãn:** khám phá, đăng ký sau khi mở fold test. Bảng: `pl-x4.md`. Phạm vi gộp, trên tập cố định 839 run F⁺ có 4 ≤ τ ≤ T − 3. Ngưỡng, báo động và mô hình giữ nguyên; chỉ mốc đánh giá đổi thành τ + d.

M1, ba giá trị của d; các giá trị khác và các phương pháp khác ở `pl-x4.md`:

| d | Phát hiện, α = 0,1 | Báo sớm, α = 0,1 | Phát hiện-trong-3, α = 0,1 | Trung vị độ trễ, α = 0,1 | Phát hiện, α = 0,05 |
|---|---|---|---|---|---|
| −3 | 0,303 ± 0,007 [0,261; 0,343] | 0,054 ± 0,002 [0,037; 0,072] | 0,015 ± 0,002 [0,009; 0,022] | 16,800 ± 0,447 [15,400; 18,700] | 0,210 ± 0,012 [0,173; 0,248] |
| 0 | 0,290 ± 0,006 [0,250; 0,329] | 0,067 ± 0,002 [0,049; 0,086] | 0,016 ± 0,003 [0,010; 0,023] | 14,700 ± 0,447 [12,800; 16,400] | 0,206 ± 0,011 [0,169; 0,244] |
| +3 | 0,280 ± 0,007 [0,241; 0,319] | 0,077 ± 0,002 [0,058; 0,097] | 0,034 ± 0,005 [0,024; 0,045] | 12,000 ± 0,707 [10,200; 14,000] | 0,199 ± 0,011 [0,162; 0,237] |

Ở d = 0, tập cố định khác tập của E1 (mọi run F⁺), nên tỷ lệ phát hiện của M1 khác số của E1, 0,276 [0,238; 0,312] khi α = 0,1. Phép tự kiểm hồi quy (mục 2) tính lại số của E1 trên mọi run F⁺.

Hiệu tỷ lệ phát hiện M1 − B0 theo định nghĩa Δ của Phần B §6, trên tập cố định:

| α | d = −3 | d = −2 | d = −1 | d = 0 | d = +1 | d = +2 | d = +3 |
|---|---|---|---|---|---|---|---|
| α = 0,1 | 0,021 [−0,018; 0,059] | 0,022 [−0,017; 0,060] | 0,019 [−0,019; 0,057] | 0,018 [−0,021; 0,055] | 0,019 [−0,019; 0,055] | 0,021 [−0,016; 0,057] | 0,020 [−0,017; 0,057] |
| α = 0,05 | 0,015 [−0,020; 0,051] | 0,016 [−0,019; 0,051] | 0,018 [−0,017; 0,052] | 0,016 [−0,017; 0,051] | 0,015 [−0,018; 0,049] | 0,014 [−0,020; 0,047] | 0,015 [−0,019; 0,049] |

**Cách đọc** (amendment 3 F5.6), áp vào số:

> X4 cho biết các metric phụ thuộc vị trí của τ thế nào khi τ lệch đều d step. X4 không mô hình hóa nhiễu nhãn ngẫu nhiên, và không train lại trên τ đã dịch.

Khi τ lệch đều từ d = −3 tới d = +3, ở α = 0,1, tỷ lệ phát hiện của M1 đi từ 0,303 tới 0,280, báo sớm từ 0,054 tới 0,077, phát hiện-trong-3 từ 0,015 tới 0,034, và trung vị độ trễ từ 16,8 tới 12,0 step.
Hiệu M1 − B0 nằm trong khoảng 0,018–0,022 khi α = 0,1 và 0,014–0,018 khi α = 0,05; CI chứa 0 ở mọi d và cả hai mức α.
Các số này không mô hình hóa nhiễu nhãn ngẫu nhiên, và M1 không được train lại trên τ đã dịch.

## 7. X5 — biến thể M1-out

**Nhãn:** khám phá, đăng ký sau khi mở fold test. Bảng: `pl-x5.md`. M1-out train bằng nhãn kết cục run và được tune theo mục tiêu không dùng τ (amendment 3 F6).

Số của M1 lấy từ E1 (`results/p4-eval/20261022-201757_seed0`, section `metric`), trên cùng quần thể. Riêng báo động trên run thất bại, Δ phát hiện và hiệu độ trễ ghép cặp của M1 lấy từ E3.

Phạm vi gộp:

| Metric | M1, α = 0,1 | M1-out, α = 0,1 | M1, α = 0,05 | M1-out, α = 0,05 |
|---|---|---|---|---|
| PFA theo trọng số task | 0,072 ± 0,002 [0,055; 0,089] | 0,064 ± 0,004 [0,049; 0,080] | 0,035 ± 0,003 [0,025; 0,046] | 0,025 ± 0,002 [0,016; 0,035] |
| Phát hiện | 0,276 ± 0,005 [0,238; 0,312] | 0,263 ± 0,011 [0,228; 0,298] | 0,191 ± 0,009 [0,158; 0,225] | 0,164 ± 0,008 [0,134; 0,195] |
| Báo sớm | 0,066 ± 0,001 [0,049; 0,084] | 0,079 ± 0,004 [0,060; 0,100] | 0,030 ± 0,002 [0,019; 0,043] | 0,038 ± 0,004 [0,025; 0,052] |
| Bỏ lỡ | 0,658 ± 0,006 [0,617; 0,700] | 0,658 ± 0,013 [0,617; 0,700] | 0,778 ± 0,010 [0,743; 0,813] | 0,798 ± 0,012 [0,763; 0,833] |
| Trung vị độ trễ | 15,000 ± 0,707 [13,300; 17,000] | 15,700 ± 0,975 [13,800; 18,000] | 21,500 ± 1,118 [18,800; 24,800] | 24,900 ± 1,342 [21,800; 29,400] |
| Báo động trên F⁰ | 0,210 ± 0,006 [0,167; 0,257] | 0,235 ± 0,005 [0,188; 0,284] | 0,127 ± 0,007 [0,088; 0,172] | 0,128 ± 0,010 [0,090; 0,171] |
| Báo động trên run thất bại (F⁺ ∪ F⁰) | 0,296 ± 0,006 [0,261; 0,330] | 0,305 ± 0,010 [0,269; 0,340] | 0,189 ± 0,009 [0,160; 0,218] | 0,176 ± 0,011 [0,148; 0,206] |

- Báo động trên run thất bại tính trên 1.551 run (329 task).
- Hiệu M1 − M1-out ở phạm vi gộp:
  - Δ phát hiện: 0,013 [−0,008; 0,033] khi α = 0,1 và 0,027 [0,011; 0,043] khi α = 0,05;
  - trung vị hiệu độ trễ ghép cặp: 0,400 ± 0,548 [−0,200; 1,100] khi α = 0,1 và 0,200 ± 0,837 [−0,500; 1,600] khi α = 0,05.
- Theo scaffold (`pl-x5.md`):
  - PFA theo trọng số task của M1-out nằm trong khoảng 0,045–0,086 khi α = 0,1 và 0,000–0,057 khi α = 0,05.
  - Ở Terminus2 khi α = 0,05, PFA theo trọng số task là 0,057 ± 0,011 [0,026; 0,092]: điểm ước lượng lớn hơn α, và CI chứa α.
  - Ở SWE-agent, trung vị độ trễ của M1-out không có CI, và trung vị hiệu độ trễ ghép cặp không xác định ở cả hai mức α.

**Cách đọc** (amendment 3 F6.7), áp vào số:

> So sánh tỷ lệ phát hiện nghiêng về M1 theo cấu tạo: nhãn của M1-out coi các step trước τ của run F⁺ là dương; mục tiêu tune của M1-out thưởng mọi báo động trên run thất bại; tỷ lệ phát hiện lại phạt báo sớm. Vì vậy hiệu tỷ lệ phát hiện không quy riêng được cho nhãn τ.

Hiệu tỷ lệ phát hiện M1 − M1-out là 0,013 [−0,008; 0,033] khi α = 0,1 và 0,027 [0,011; 0,043] khi α = 0,05. Theo câu trên, cả hai hiệu không quy riêng được cho nhãn τ.

> Các phép đọc chính của X5: tỷ lệ báo sớm và tỷ lệ báo động trên F⁰ của hai biến thể;

Báo sớm là 0,066 với M1 và 0,079 với M1-out khi α = 0,1, còn 0,030 và 0,038 khi α = 0,05. Báo động trên F⁰ là 0,210 với M1 và 0,235 với M1-out khi α = 0,1, còn 0,127 và 0,128 khi α = 0,05. CI ở bảng trên.

> X3 của M1-out: biến thể không biết τ có cho D > 0 tại τ không;

D của M1-out là −0,026 [−0,109; 0,058] ở phạm vi gộp. CI chứa 0 ở phạm vi gộp và ở cả bốn scaffold (mục 5), nên số liệu không cho thấy D > 0 với M1-out.

> X2 của M1-out so với M1: nhãn τ có làm tăng A_trong và A_ngắn không.

A_trong là 0,630 [0,577; 0,684] với M1 và 0,650 [0,596; 0,703] với M1-out. A_ngắn là 0,330 [0,259; 0,406] với M1 và 0,374 [0,301; 0,449] với M1-out.
Điểm ước lượng của M1, biến thể dùng nhãn τ, không cao hơn của M1-out ở cả hai đại lượng. E3 không tính CI cho hiệu A của M1 trừ M1-out.

## 8. Ô bất lợi cho M1

**Tiêu chí.** Áp đúng tiêu chí của mục 7.7 bản thảo: điểm ước lượng làm tròn 3 chữ số; liệt kê ô mà một phương pháp khác có số thuận chiều hơn M1. Chiều thuận của từng metric X:

- cao hơn là thuận chiều: Δ_tầng (X1); A_trong, A_ngoài, A_gộp, A_ngắn (X2); tỷ lệ phát hiện và phát hiện-trong-d (X4, X5);
- thấp hơn là thuận chiều: PFA trên S theo tầng, tức PFA theo run của từng tầng (X1); báo sớm và trung vị độ trễ (X4); PFA theo run, PFA theo trọng số task, PFA trên S0, báo sớm, bỏ lỡ, trung vị và trung bình độ trễ (X5);
- EDD ghép cặp M1 − M1-out lớn hơn 0 là bất lợi cho M1, tức M1 có độ trễ lớn hơn trên run mà cả hai cùng phát hiện (X5).

Phạm vi theo mục 7.7: mọi metric trên ở phạm vi gộp; tỷ lệ phát hiện và PFA theo trọng số task theo scaffold (chỉ X5 có cả hai); EDD ghép cặp ở mọi phạm vi.
Không liệt kê:

- X3, vì đây là phép chẩn đoán, không có chiều thuận;
- tỷ lệ phát hiện theo tầng của X1, vì đây là độ nhạy 5b đã có ở E1, và mục 7.7 không xét các phân tích độ nhạy;
- báo động trên F⁺ theo tầng (X1), vì vế này gồm cả báo sớm lẫn phát hiện, nên không có chiều thuận rõ ràng;
- w, trung vị T, báo động trên F⁰ và báo động trên run thất bại, vì không có chiều thuận rõ ràng (mục 7.7 cũng không xét báo động trên F⁰);
- X1 và X2 theo scaffold, theo phạm vi của mục 7.7.

Ở X2 theo scaffold cũng có ô mà phương pháp khác có A cao hơn M1 (`pl-x2.md`). Ví dụ, ở mini-SWE-agent, A_trong là 0,451 [0,324; 0,593] với M1 và 0,627 [0,548; 0,711] với B1.

Cách mở rộng tiêu chí của mục 7.7 sang các metric X được chọn sau khi đã thấy E3. Đây là phần trình bày, không phải phân tích mới. Mọi chênh lệch trong danh sách chưa qua kiểm định. Với X5, số của M1 lấy từ E1.

**Danh sách.** Định dạng: ô: M1 x; phương pháp khác y. Trung vị và trung bình độ trễ ghi 1 chữ số thập phân, như `bang-thuan-chieu.md`.

X1, phạm vi gộp
- α = 0,1, Δ tầng thấp: M1 0,062; M2 0,074; B4 0,079
- α = 0,1, Δ tầng cao: M1 0,281; B3 0,331; M1-out 0,325
- α = 0,05, Δ tầng thấp: M1 0,019; M2 0,033
- α = 0,05, Δ tầng cao: M1 0,275; M1-out 0,282
- α = 0,1, PFA trên S, tầng thấp: M1 0,034; M2 0,033; B0 0,000; B2 0,016; B3 0,029; B4 0,027; M1-out 0,030
- α = 0,1, PFA trên S, tầng giữa: M1 0,095; M2 0,094; B0 0,054; M1-out 0,091
- α = 0,1, PFA trên S, tầng cao: M1 0,299; B1 0,194; B2 0,284
- α = 0,05, PFA trên S, tầng thấp: M1 0,011; M2 0,009; B0 0,000; B2 0,003; B4 0,008; M1-out 0,003
- α = 0,05, PFA trên S, tầng giữa: M1 0,042; B0 0,031; B1 0,034; B4 0,036; M1-out 0,025
- α = 0,05, PFA trên S, tầng cao: M1 0,188; B1 0,082; B2 0,146

X2, phạm vi gộp
- A_trong: M1 0,630; M1-out 0,650
- A_ngoài: M1 0,738; M1-out 0,742
- A_gộp: M1 0,738; M1-out 0,742
- A_ngắn: M1 0,330; B1 0,466; B2 0,443; M1-out 0,374

X4, phạm vi gộp
- α = 0,1, phát hiện-trong-3, d = −3: M1 0,015; M2 0,017; B2 0,023; B4 0,021; M1-out 0,019
- α = 0,1, phát hiện-trong-3, d = −2: M1 0,015; M2 0,018; B2 0,023; B4 0,021; M1-out 0,016
- α = 0,1, phát hiện-trong-3, d = −1: M1 0,014; M2 0,020; B0 0,015; B1 0,016; B2 0,023; B4 0,018; M1-out 0,018
- α = 0,1, phát hiện-trong-3, d = 0: M1 0,016; M2 0,021; B0 0,018; B1 0,021; B2 0,024; B3 0,018; B4 0,018; M1-out 0,021
- α = 0,1, phát hiện-trong-3, d = 1: M1 0,021; M2 0,025; B1 0,026; B2 0,026; M1-out 0,026
- α = 0,1, phát hiện-trong-3, d = 2: M1 0,026; B2 0,030; M1-out 0,030
- α = 0,1, báo sớm, d = −3: M1 0,054; M2 0,051; B3 0,047
- α = 0,1, báo sớm, d = −2: M1 0,056; M2 0,054; B3 0,049
- α = 0,1, báo sớm, d = −1: M1 0,063; M2 0,058; B0 0,062; B3 0,050
- α = 0,1, báo sớm, d = 0: M1 0,067; M2 0,063; B0 0,064; B3 0,052
- α = 0,1, báo sớm, d = 1: M1 0,069; M2 0,068; B0 0,068; B3 0,056
- α = 0,1, báo sớm, d = 2: M1 0,072; B3 0,059
- α = 0,1, báo sớm, d = 3: M1 0,077; B3 0,064
- α = 0,1, trung vị độ trễ, d = −3: M1 16,8; B1 15,5; B2 15,6
- α = 0,1, trung vị độ trễ, d = −2: M1 15,8; B1 15,1; B2 15,0
- α = 0,1, trung vị độ trễ, d = −1: M1 15,4; M2 15,0; B1 14,5; B2 14,3
- α = 0,1, trung vị độ trễ, d = 0: M1 14,7; M2 14,2; B1 13,9; B2 13,6
- α = 0,1, trung vị độ trễ, d = 1: M1 13,8; B1 13,1; B2 13,2
- α = 0,1, trung vị độ trễ, d = 2: M1 12,8; B2 12,6
- α = 0,05, phát hiện-trong-3, d = −3: M1 0,007; B2 0,009; B4 0,010; M1-out 0,008
- α = 0,05, phát hiện-trong-3, d = −2: M1 0,008; B2 0,009; B4 0,009
- α = 0,05, phát hiện-trong-3, d = −1: M1 0,010; B2 0,011
- α = 0,05, phát hiện-trong-3, d = 0: M1 0,009; B2 0,014
- α = 0,05, phát hiện-trong-3, d = 1: M1 0,009; M2 0,011; B1 0,011; B2 0,012; M1-out 0,010
- α = 0,05, phát hiện-trong-3, d = 2: M1 0,010; M2 0,016; B1 0,012; B2 0,015; M1-out 0,012
- α = 0,05, phát hiện-trong-3, d = 3: M1 0,013; M2 0,016; B2 0,015; M1-out 0,015
- α = 0,05, báo sớm, d = 1: M1 0,032; M2 0,031; B1 0,031; B3 0,031
- α = 0,05, báo sớm, d = 2: M1 0,034; M2 0,033; B0 0,032; B1 0,032; B3 0,033
- α = 0,05, báo sớm, d = 3: M1 0,036; M2 0,034; B3 0,035
- α = 0,05, trung vị độ trễ, d = −3: M1 22,8; M2 21,9; B2 22,0
- α = 0,05, trung vị độ trễ, d = −2: M1 22,0; M2 21,1; B2 21,0
- α = 0,05, trung vị độ trễ, d = −1: M1 21,0; M2 20,2; B2 20,0
- α = 0,05, trung vị độ trễ, d = 0: M1 20,2; M2 19,4; B2 19,0
- α = 0,05, trung vị độ trễ, d = 1: M1 19,8; M2 18,4; B2 18,9
- α = 0,05, trung vị độ trễ, d = 2: M1 19,1; M2 17,4; B2 18,0
- α = 0,05, trung vị độ trễ, d = 3: M1 18,3; M2 16,4

Ở X4, tỷ lệ phát hiện của M1 không có ô nào trong danh sách.

X5, M1-out so với M1 (M1 lấy từ E1)
- α = 0,1, gộp, PFA theo run: M1 0,089; M1-out 0,085
- α = 0,1, gộp, PFA theo trọng số task: M1 0,072; M1-out 0,064
- α = 0,1, gộp, phát hiện-trong-0: M1 0,002; M1-out 0,004
- α = 0,1, gộp, phát hiện-trong-1: M1 0,004; M1-out 0,006
- α = 0,1, gộp, phát hiện-trong-3: M1 0,014; M1-out 0,018
- α = 0,1, gộp, phát hiện-trong-5: M1 0,027; M1-out 0,031
- α = 0,1, OpenHands, PFA theo trọng số task: M1 0,093; M1-out 0,086
- α = 0,1, SWE-agent, PFA theo trọng số task: M1 0,066; M1-out 0,045
- α = 0,1, SWE-agent, phát hiện: M1 0,067; M1-out 0,120
- α = 0,1, Terminus2, phát hiện: M1 0,215; M1-out 0,216
- α = 0,1, mini-SWE-agent, PFA theo trọng số task: M1 0,084; M1-out 0,083
- α = 0,05, gộp, PFA theo run: M1 0,043; M1-out 0,033
- α = 0,05, gộp, PFA theo trọng số task: M1 0,035; M1-out 0,025
- α = 0,05, gộp, PFA trên S0: M1 0,034; M1-out 0,027
- α = 0,05, gộp, phát hiện-trong-5: M1 0,013; M1-out 0,014
- α = 0,05, OpenHands, PFA theo trọng số task: M1 0,041; M1-out 0,034
- α = 0,05, SWE-agent, PFA theo trọng số task: M1 0,038; M1-out 0,000
- α = 0,05, SWE-agent, phát hiện: M1 0,067; M1-out 0,147
- α = 0,05, mini-SWE-agent, PFA theo trọng số task: M1 0,044; M1-out 0,027

X5, EDD ghép cặp M1 − M1-out lớn hơn 0
- α = 0,1, gộp: 0,400 ± 0,548 [−0,200; 1,100]
- α = 0,1, OpenHands: 0,600 ± 0,548 [−0,500; 1,400]
- α = 0,1, mini-SWE-agent: 1,400 ± 0,548 [0,100; 2,000]
- α = 0,05, gộp: 0,200 ± 0,837 [−0,500; 1,600]
- α = 0,05, OpenHands: 0,200 ± 0,758 [−0,900; 1,400]
- α = 0,05, Terminus2: 2,600 ± 2,219 [−2,100; 7,900]

## 9. Đề xuất sửa bản thảo

Mỗi mục nêu câu bị thay hoặc câu thêm, kèm số. Số dòng theo bản Việt hiện tại. Nhãn "khám phá, đăng ký sau khi mở fold test" đi cùng mọi câu về X. Câu chữ cuối cùng viết ở Task 9, sau khi user duyệt danh sách này.

### 9.1 Định vị đóng góp: hai câu hỏi, hai phương án

Hai câu hỏi dưới đây được tách riêng. Mỗi câu hỏi chỉ dùng các câu "Cách đọc" đã khai báo trước, kèm số đầy đủ.

**Câu hỏi 1 — tín hiệu của M1 có chủ yếu đến từ độ dài run không** (thiết kế, pre-mortem 3).

- X1 ở phạm vi gộp (F2.5): khi α = 0,1, Δ_tầng của M1 là 0,062 [0,028; 0,098] ở tầng thấp và 0,267 [0,204; 0,331] ở tầng giữa, so với 0,000 [0,000; 0,000] và 0,121 [0,079; 0,165] của B0. Khi α = 0,05, các số tương ứng là 0,019 [0,000; 0,039] và 0,141 [0,098; 0,189] với M1, 0,000 [0,000; 0,000] và 0,057 [0,026; 0,090] với B0. Theo F2.5, M1 tách run F⁺ khỏi run S trong cùng mức độ dài ở hai tầng này. Tiền đề và các số này là của phạm vi gộp.
- X1 theo scaffold: có 6 ô ở tầng thấp hoặc tầng giữa mà điểm ước lượng Δ_tầng của M1 không lớn hơn của B0 (mục 3). Ví dụ, ở OpenHands, tầng thấp, α = 0,1, M1 có −0,003 [−0,048; 0,047] với 72 run F⁺; bốn ô ở SWE-agent có 5 run F⁺ mỗi tầng.
- X2: A_ngắn của M1 là 0,330 [0,259; 0,406]. Không có cách đọc khai báo trước cho A_ngắn nhỏ hơn 0,5 (F3.8).

**Câu hỏi 2 — M1 phát hiện thay đổi tại τ hay dự đoán run thất bại.** Đây là giới hạn đang mở của bản thảo ở mục 9.2, dòng 30–33.

- X3 (F4.6):
  - CI của D chứa 0 ở mọi ô; với M1 ở phạm vi gộp, D = 0,075 [−0,064; 0,215]. Theo F4.6, dữ liệu không tách được thay đổi tại τ khỏi xu hướng của ℓ trong run thất bại.
  - Hiệu tại τ giả trên run S của M1 là 0,849 [0,771; 0,925]. Theo F4.6, ℓ có xu hướng tăng theo k ngay cả khi run không thất bại.
- X5 (F6.7):
  - Hiệu tỷ lệ phát hiện M1 − M1-out là 0,013 [−0,008; 0,033] khi α = 0,1 và 0,027 [0,011; 0,043] khi α = 0,05. Theo F6.7, so sánh này nghiêng về M1 theo cấu tạo, nên hiệu không quy riêng được cho nhãn τ.
  - Báo sớm là 0,066 [0,049; 0,084] với M1 và 0,079 [0,060; 0,100] với M1-out khi α = 0,1, còn 0,030 [0,019; 0,043] và 0,038 [0,025; 0,052] khi α = 0,05.
  - Báo động trên F⁰ là 0,210 [0,167; 0,257] với M1 và 0,235 [0,188; 0,284] với M1-out khi α = 0,1, còn 0,127 [0,088; 0,172] và 0,128 [0,090; 0,171] khi α = 0,05.
  - D của M1-out là −0,026 [−0,109; 0,058]; CI chứa 0.
  - A_trong là 0,630 [0,577; 0,684] với M1 và 0,650 [0,596; 0,703] với M1-out; A_ngắn là 0,330 [0,259; 0,406] và 0,374 [0,301; 0,449]. E3 không có CI cho hiệu A giữa hai biến thể.

**Hai phương án; báo cáo không chọn.** Cả hai chỉ dùng các câu đọc ở trên.

- **Phương án A — giữ định vị hiện tại.**
  - Bài toán vẫn là phát hiện online τ; đóng góp 1 và 2 của mục 1.3 giữ nguyên.
  - Các câu "chưa đo / chưa tách" (tóm tắt, mục 1.4, chương 03 dòng 148, mục 9.2 dòng 30–33, chương 10) được thay bằng câu đọc của F4.6 và F6.7, như một giới hạn.
  - Câu ứng viên cho mục 9.2: "Đối chứng X3 không tách được thay đổi tại τ khỏi xu hướng của ℓ trong run thất bại (D = 0,075 [−0,064; 0,215]). So với biến thể train bằng nhãn kết cục run, hiệu tỷ lệ phát hiện M1 − M1-out là 0,013 [−0,008; 0,033] khi α = 0,1 và 0,027 [0,011; 0,043] khi α = 0,05; so sánh này nghiêng về M1 theo cấu tạo, nên hiệu không quy riêng được cho nhãn τ (mục 7.8)."
- **Phương án B — đổi định vị.** Bài toán được phát biểu là giám sát online run thất bại, với PFA kiểm soát trên run thành công và thời điểm báo động đánh giá theo τ. Câu ứng viên cho mục 1.3:
  - Đóng góp 1 (dòng 46), thay câu đầu bằng: "**Bài toán.** Bài xét bài toán giám sát online run của coding agent: báo động trên run thất bại, với PFA theo trọng số task trên run thành công được kiểm soát ở mức α bằng split conformal theo scaffold, và đánh giá thời điểm báo động theo step `incorrect` đầu tiên τ do người gán của CodeTraceBench."
  - Đóng góp 2 (dòng 48–50), thêm sau câu dòng 50: "Đối chứng tại τ (mục 7.8) không tách được thay đổi tại τ khỏi xu hướng của ℓ trong run thất bại, và hiệu tỷ lệ phát hiện so với biến thể train bằng nhãn kết cục run không quy riêng được cho nhãn τ."
  - Câu nêu bài toán ở tóm tắt (dòng 4), mục 1.4, chương 10, và có thể cả chương 04, đổi theo đóng góp 1 mới.

### 9.2 Từng mục

- **Tóm tắt** (dòng 14): thay câu "Bài chưa tách việc phát hiện τ khỏi việc dự đoán run thất bại, và chưa so trực tiếp với monitor dùng đích kết cục run."
  - Phương án A: "Phân tích khám phá sau khi mở fold test không tách được thay đổi tại τ khỏi xu hướng của điểm; hiệu tỷ lệ phát hiện M1 − biến thể train bằng nhãn kết cục run là 0,013 [−0,008; 0,033] ở α = 0,1, nghiêng về M1 theo cấu tạo và không quy riêng được cho nhãn τ."
  - Phương án B: câu nêu bài toán ở dòng 4 (câu mở đầu là dòng 3) đổi theo đóng góp 1 mới; câu dòng 14 như phương án A.
  - Tóm tắt đang có 298/300 từ (U7). Đếm như U7 (`wc -w` trên dòng 3–14), câu mới có 58 từ so với 27 từ của câu cũ, nên tóm tắt sẽ thành 329 từ và cần cắt 29 từ ở chỗ khác; cần claim cho 0,013 [−0,008; 0,033].
- **Mục 1.3** (dòng 46–52): chỉ sửa đóng góp 1 (dòng 46–47) và đóng góp 2 (dòng 48–50) nếu chọn phương án B. Với phương án A, chỉ thêm vào cuối đóng góp 3 (dòng 52): "; bốn phân tích khám phá và một biến thể train bằng nhãn kết cục run, đăng ký sau khi mở fold test, được báo riêng (mục 7.8)".
- **Mục 1.4** (dòng 74): thay vế "và chưa đo giá trị của τ so với nhãn kết cục run, nên chưa tách được việc M1 phát hiện τ khỏi việc dự đoán run thất bại (mục 9.2)". Thêm 1–2 câu, có claim:
  - X1: ở phạm vi gộp, α = 0,1, Δ_tầng của M1 là 0,062 [0,028; 0,098] ở tầng thấp và 0,267 [0,204; 0,331] ở tầng giữa, so với 0,000 và 0,121 [0,079; 0,165] của B0; theo scaffold có 6 ô đi ngược (mục 3).
  - X3: D = 0,075 [−0,064; 0,215], kèm câu đọc F4.6.
  - X5: hiệu tỷ lệ phát hiện M1 − M1-out là 0,013 [−0,008; 0,033] ở α = 0,1 và 0,027 [0,011; 0,043] ở α = 0,05; theo F6.7, so sánh này nghiêng về M1 theo cấu tạo, nên hiệu không quy riêng được cho nhãn τ.
- **Mục 6.6** (sau dòng 128): thêm một đoạn ≤ 120 từ. Amendment 3, chốt ở `4c7adb3` ngày 2026-10-26, sau khi mở fold test, đăng ký thêm năm phân tích khám phá, không kiểm định:
  - X1: báo động trên S và F⁺ theo tầng độ dài (Δ_tầng);
  - X2: AUROC trong nhóm (scaffold, task), kèm A_ngắn;
  - X3: đối chứng của độ nhạy 6 bằng cửa sổ lùi 10 step (D) và τ giả trên run S;
  - X4: dịch τ đi d ∈ {−3, …, +3} step khi đánh giá;
  - X5: M1-out, train bằng nhãn kết cục run và tune theo mục tiêu không dùng τ.
- **Mục 6.9:**
  - dòng 160–165: thêm một gạch "Amendment 3 chốt ở `4c7adb3` ngày 2026-10-26, sau E1 và sau khi bản Việt được duyệt, trước mọi run của nó".
  - dòng 168: thay "Không có amendment 3, và M1 không bị sửa…" bằng "M1 không bị sửa sau khi thấy kết quả trên fold test (amendment 2 E9); amendment 3 chỉ thêm phân tích khám phá".
  - Bảng 5: thêm dòng 13: "Amendment 3: bốn phân tích mô tả X1–X4 và biến thể M1-out (X5) | Amendment 3; #24 | Sau E1; đã thấy mọi kết quả E1, E2 và bản Việt | Phân tích khám phá, đăng ký sau khi mở fold test; không kiểm định, không đổi số nào đã có".
  - Bảng 5: thêm dòng 14, theo tiền lệ của dòng 10 (#19): "Danh sách các ô X có số thuận chiều hơn M1: mở rộng tiêu chí của mục 7.7 sang metric X, chọn sau khi thấy E3 | Báo cáo amendment 3, mục 8 | Sau E3 | Phần trình bày, không phải phân tích mới (mục 7.8)".
- **Mục 7.8 (mới), "Phân tích khám phá sau khi mở fold test":** ≤ 700 từ, mỗi X một đoạn, dùng đúng câu "Cách đọc" như mục 3–7 của báo cáo này. Số chính:
  - X1: Δ_tầng ở mục 3 cho M1 và B0;
  - X2: A_trong, A_ngoài, A_ngắn của M1;
  - X3: D và hiệu tại τ giả trên S;
  - X4: tỷ lệ phát hiện ở d = −3 và d = +3, và Δ M1 − B0;
  - X5: Δ phát hiện ở cả hai mức α kèm câu F6.7, báo sớm và báo động trên F⁰.

  Danh sách ở mục 8 của báo cáo này đi vào bản thảo theo cách của mục 7.7: một đoạn ngắn cuối mục 7.8 nêu tiêu chí, chiều thuận và các nhóm ô; danh sách đầy đủ ở phụ lục, mục G. Cần thêm một tệp sinh bằng `make_tables.py` ở Task 9, như `bang-thuan-chieu.md`.

  Bảng 13 là `bang-x.md`. Có hai cách đánh số; user chọn, rồi ghi vào ledger ở Task 9:
  - giữ "Bảng 13" dù mục 7.8 đứng trước Bảng 12 của mục 8.4;
  - đổi `bang-x` thành Bảng 12 và bảng của mục 8.4 thành Bảng 13; cách này sửa tiêu đề trong `make_tables.py` và `08-thao-luan.md`.
- **Mục 8.2:**
  - dòng 39: thay câu "Phân tích này chỉ nhìn vế F⁺: … chưa tách được tín hiệu khỏi độ dài run (mục 9.2)" bằng kết quả X1. Ở phạm vi gộp, α = 0,1, Δ_tầng của M1 là 0,062 [0,028; 0,098] và 0,267 [0,204; 0,331] so với 0,000 và 0,121 [0,079; 0,165] của B0. Kèm câu F2.5, giới hạn ở tầng cao, và 6 ô theo scaffold đi ngược (mục 3).
  - dòng 40: thay vế "tuy vậy, một xu hướng tăng theo k cũng cho hiệu dương, và bài chưa có đối chứng tại một τ giả" bằng X3: D = 0,075 [−0,064; 0,215], hiệu tại τ giả trên S 0,849 [0,771; 0,925], kèm hai câu F4.6.
  - dòng 44: thay câu "Tuy vậy, bài không đo khả năng phân biệt giữa các run của cùng một task…" bằng X2: A_trong 0,630 [0,577; 0,684], A_ngoài 0,738 [0,708; 0,769], A_ngắn 0,330 [0,259; 0,406] trên 194 cặp.
  - dòng 45: giữ câu về Disentangling và thêm rằng X2 dùng nhóm (scaffold, task), không phải (model, task).
- **Mục 8.3** (cuối mục, ≤ 60 từ): thêm X4. Trên 839 run F⁺, ở α = 0,1, tỷ lệ phát hiện của M1 là 0,303 [0,261; 0,343] khi d = −3 và 0,280 [0,241; 0,319] khi d = +3. Hiệu với B0 có CI chứa 0 ở mọi d.
- **Mục 9.2:**
  - dòng 29: thay vế "bài chưa có phân tích độ nhạy với τ dịch đi vài step" bằng X4, ở α = 0,1, khi d đi từ −3 tới +3:
    - báo sớm của M1 từ 0,054 [0,037; 0,072] tới 0,077 [0,058; 0,097];
    - phát hiện-trong-3 từ 0,015 [0,009; 0,022] tới 0,034 [0,024; 0,045].

    Kèm giới hạn F5.6: không mô hình hóa nhiễu nhãn ngẫu nhiên, không train lại.
  - dòng 30: thay câu "Bài chưa đo giá trị của nhãn τ so với nhãn kết cục run (mục 3.5)." bằng "Giá trị của nhãn τ so với nhãn kết cục run chỉ được xét qua một biến thể khám phá, M1-out (mục 7.8)."
  - dòng 33: thay vế "và một biến thể cùng pipeline train bằng nhãn kết cục run chưa được chạy" bằng X5: hiệu tỷ lệ phát hiện M1 − M1-out là 0,013 [−0,008; 0,033] ở α = 0,1 và 0,027 [0,011; 0,043] ở α = 0,05. Kèm giới hạn: so sánh này nghiêng về M1 theo cấu tạo, nên hiệu không quy riêng được cho nhãn τ; hiệu còn gộp tác động của nhãn train với mục tiêu tune (F6.7; thiết kế §4).
  - dòng 41 và 44: thay "bài không đo khả năng phân biệt giữa các run của cùng một task" và "độ nhạy 5a chỉ nhìn vế F⁺, và độ nhạy 6 chưa có đối chứng tại một τ giả" bằng dẫn chiếu tới X1–X3 (mục 7.8). Thêm giới hạn:
    - X2: model thay đổi trong nhóm, 493 cặp, SWE-agent không có nhóm (U5, F3.8);
    - X3 (ii): không phân biệt được "nhảy tại τ" với "xu hướng tăng tốc gần τ" (thiết kế §10).
- **Chương 03** (dòng 148): thay "Bài chưa đo giá trị của nhãn τ so với nhãn kết cục run: mọi phương pháp trong bài đều được đánh giá theo τ." bằng "Mọi phương pháp trong bài đều được đánh giá theo τ; giá trị của nhãn τ so với nhãn kết cục run chỉ được xét qua biến thể khám phá M1-out, và hiệu tỷ lệ phát hiện không quy riêng được cho nhãn τ (mục 7.8)."
- **Mục 9.5** (dòng 86–87): bỏ "không có amendment 3". "Bốn thay đổi … bốn dòng cuối" thành "Sáu thay đổi … sáu dòng cuối", thêm "amendment 3 (X1–X5), phân tích khám phá đăng ký sau khi mở fold test (#24); và việc mở rộng tiêu chí của mục 7.7 sang metric X, chọn sau khi thấy E3, chỉ là phần trình bày" (dòng 13 và 14 của Bảng 5).
- **Chương 10:**
  - dòng 23: thay câu "Bài cũng chưa tách được việc M1 phát hiện thay đổi tại τ khỏi việc dự đoán run thất bại." bằng một câu có claim theo phương án đã chọn, với số X3 và X5 như ở mục 1.4.
  - dòng 28: không bỏ hướng này. Thay "so với detector train bằng nhãn kết cục run, để đo giá trị của nhãn τ" bằng "tách tác động của nhãn train khỏi tác động của mục tiêu tune khi so với detector train bằng nhãn kết cục run, vì hiệu ở X5 không quy riêng được cho nhãn τ (F6.7)". Biến thể M1-out-τtune (thiết kế §4) chưa được chạy.
  - dòng 29: bỏ "dịch τ, đối chứng tại τ giả, báo động trên run S theo tầng độ dài", vì X4, X3, X1 đã làm. Giữ "hiệu chỉnh theo scaffold và nhóm task, fit B3 theo scaffold, và ablation riêng các feature ruff".
- **Phụ lục:**
  - dòng 3: "sáu mục" thành "bảy mục", thêm mục G "Phân tích khám phá của amendment 3" với Bảng A22–A26, trỏ tới `pl-x1.md` … `pl-x5.md`.
  - dòng 4: thêm "Bảng A22–A26 sinh từ run E3".
  - dòng 237: "11 run nguồn" thành "14 run nguồn", vì `pl-moi-truong.md` nay có thêm ba run của amendment 3.
  - Bảng A21 chưa có cấu hình đã chọn của M1-out. Có hai cách: thêm run T1 vào `TUNES` của `make_tables.py` ở Task 9, hoặc ghi một câu dẫn tới `params.json` của T2.

## 10. Kết quả review 3 vòng (CLAUDE.md §6)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục | Kết quả | Bằng chứng |
|---|---|---|
| Kiểm số tự động | `lỗi: 0`. | `python -I -X utf8 manuscript/scripts/check_numbers.py docs/2026-10-26-amendment-3/report.md`. Mọi giá trị kèm CI khớp đúng một bộ (giá trị, lo, hi) của nguồn: hàng E3, hoặc hàng E1 với số của M1 ở mục 7. |
| Số yếu, kiểm tay | Khớp hết; xem danh sách dưới bảng. | Đối chiếu với `table.csv` và `params.json` của E3, T1, T2, và với hàng E1 ở mục 7, 8. |
| Bảng sinh lại | Khớp. | `python -I -X utf8 manuscript/scripts/make_tables.py`, rồi `python -m pytest -q tests/test_manuscript.py`: pass, gồm `test_amend3_tables_put_values_under_their_labels` và `test_committed_tables_match_regenerated`. Ở commit đầu, `git diff --stat manuscript/tables` chỉ có `pl-moi-truong.md` (thêm ba run) cộng 6 tệp mới. Ở vòng sửa, chỉ `pl-x1.md` đổi: thêm bảng "X1: Δ_tầng theo scaffold", với một assertion mới cho ô "OpenHands: M1, α = 0,1" (thất bại trước khi thêm bảng, pass sau). |
| Trích dẫn | Không thêm citation mới. Disentangling chỉ được nhắc trong câu chép nguyên văn từ F3.8. | — |
| Nguồn số liệu | Mọi số là số của run thật. Báo cáo không tính số mới; các hiệu và khoảng trong văn bản đọc thẳng từ bảng. | Run ở mục 1, đều `code_dirty: false`. |
| Overclaim | Không có câu "M1 tốt hơn" hay "M1 thắng". Kết luận duy nhất là câu "Cách đọc" khi điều kiện của câu thỏa. | Mục 3–7. |

Các số yếu mà `check_numbers.py` in ra, theo nhóm:

- **Danh sách ở mục 8:** chạy lại script sinh danh sách (đọc `table.csv` của E3 và E1, áp tiêu chí của mục 7.7) cho ra đúng từng dòng của mục 8, gồm cả 6 dòng PFA trên S. So bằng `diff`, 0 dòng khác.
- **Danh sách X1 theo scaffold ở mục 3:** sinh bằng script từ các hàng `x1` của E3 (so điểm ước lượng của M1 và B0, làm tròn 3 chữ số, ở tầng thấp và tầng giữa). 6 dòng; số run 199, 72, 28, 5, 50, 131, 64 khớp cột `n_S`, `n_F`. Cận dưới chưa làm tròn −0,00018 khớp cột `lo` của hàng `delta_T_low`, gộp, M1, α = 0,05.
- **Số dòng mới ở mục 9:** dòng 46, 48–50 (mục 1.3), dòng 3 và 4 (tóm tắt), dòng 30–33 (mục 9.2), dòng 148 (chương 03), dòng 13 và 14 (Bảng 5) đã đối chiếu với `manuscript/vi/*.md`.
- **Tự kiểm ở mục 2:** 276, 677, 352, 1.198, 839, 0,4576, 24, 49, 12, 15, 200, 50, 361,4 khớp `params.json` của E3, T1, T2.
- **Số đếm ở mục 3, 4, 5:**
  - X1: 581, 301, 349, 178, 402, 499, 328, 333, 176, 429, 134, 90, 330, 136, 184 khớp cột `n_S`, `n_tasks_S`, `n_F`, `n_tasks_F`, `n_tasks` của các hàng `x1`, gộp.
  - X2: 493, 194, 228, 71, 190, 81, 75, 42 khớp cột `n_pairs_*` của các hàng `x2`.
  - X3: 10 khớp `n_kept` của hàng `x3`, SWE-agent, metric `d`.
  - X5: 1.551 và 329 khớp `n_runs`, `n_tasks` của hàng `fail_alarm`.
- **Trung vị T:** 17, 18, 34, 35, 65, 82, 72 khớp hàng `median_T`; 5 run S của mini-SWE-agent ở tầng cao khớp hàng `median_T`, cột `n_runs`.
- **Điểm ước lượng nêu lại không kèm CI** ở mục 3–7 (0,121; 0,057; 0,598; 0,466; 0,443; 0,303; 0,280; 16,8; 12,0; 0,066; 0,079; 0,030; 0,038; 0,210; 0,235; 0,127; 0,128; 0,281; 0,194): đều là ước lượng điểm của một ô đã kèm CI ở bảng cùng mục.
- **Khoảng ở mục 6 và 7:**
  - 0,018–0,022 và 0,014–0,018 là min–max của hàng Δ M1 − B0 ở X4;
  - 0,045–0,086 và 0,000–0,057 là min–max của PFA theo trọng số task của M1-out theo scaffold ở X5.
- **0,5:** ngưỡng của F3.8.
- **Số dòng và ngân sách từ ở mục 9:** số dòng đối chiếu với bản Việt hiện tại (`manuscript/vi/*.md`); ngân sách từ (120, 700, 60) và 298/300 từ lấy từ plan Task 9 và thiết kế U7. Lần kiểm này bắt được một số dòng sai của mục 1.3 (ghi 54, là dòng tiêu đề của mục 1.4) và đã sửa thành 46–52.
- **Số bị bộ lọc α bỏ qua:** ở bản đầu, mẫu `α = 0,1; 0,030` khiến `check_numbers.py` coi số đứng sau dấu chấm phẩy là một phần của mức α. Các số này (0,030 và 0,127 ở mục 7; 0,019 ở mục 3) đã được kiểm tay với E1 và E3. Ở vòng sửa, các câu đó đổi dấu chấm phẩy thành ", còn", nên mọi giá trị kèm CI ở mục 9.1 được script kiểm tự động.
- **Số từ của tóm tắt:** `sed -n 3,14p manuscript/vi/00-tom-tat.md | wc -w` cho 298, khớp U7. Câu cũ có 27 từ và câu đề xuất có 58 từ theo cùng cách đếm.

### Vòng 2 — Cách đọc có đúng câu khai báo trước không

- **Câu "Cách đọc":** mọi câu của F2.5, F3.8, F4.6, F5.6, F6.7 được chép nguyên văn. Riêng ở F3.8 và F6.7, các gạch đầu dòng được gộp thành một đoạn mà không đổi chữ. Sau mỗi câu chỉ có số và, khi điều kiện của câu thỏa, kết luận của chính câu đó.
- **Bốn chỗ phải chọn cách áp; mỗi chỗ ghi rõ trong văn bản:**
  1. **F2.5** nói "Δ_tầng của M1 cao hơn của B0" mà không nêu CI của hiệu. Báo cáo so điểm ước lượng và ghi rằng amendment không định nghĩa CI cho hiệu này.
  2. **F3.8** chỉ khai báo cách đọc khi A_ngắn lớn hơn 0,5. A_ngắn của M1 nhỏ hơn 0,5, với CI không chứa 0,5. Báo cáo ghi rằng điều kiện không thỏa và không đọc thêm.
  3. **F4.6**, câu thứ ba, nói về "hiệu gần 0" mà không định nghĩa "gần". Báo cáo không dùng câu này, vì mọi hiệu trên S có cận dưới CI lớn hơn 0. Đây là một cách áp, không phải định nghĩa mới.
  4. **F6.7**, câu "nhãn τ có làm tăng A_trong và A_ngắn không": E3 không có CI cho hiệu giữa hai biến thể. Báo cáo chỉ so điểm ước lượng và ghi rõ điều đó.
- **Mục 8 mở rộng tiêu chí của mục 7.7 sang metric X.** Phần mở rộng được chọn sau E3 và ghi là phần trình bày. Danh sách chiều thuận gồm thêm phát hiện-trong-d (X4, X5) và EDD ghép cặp của X5, theo đúng tập metric của mục 7.7.
  - Bản đầu của báo cáo (commit `e72ce53`) bỏ sót PFA trên S theo tầng của X1, vốn là một PFA theo run. Vì vậy câu "không bỏ metric nào của mục 7.7" ở bản đó sai. Review của Task 8 bắt được lỗi này; bản này thêm 6 dòng, sinh bằng cùng script.
  - Các metric X còn lại không có trong danh sách đều được nêu lý do ở mục 8: X3; tỷ lệ phát hiện theo tầng (độ nhạy 5b); báo động trên F⁺ theo tầng; w, trung vị T, báo động trên F⁰ và trên run thất bại; X1 và X2 theo scaffold.
- **Mục 9.1** ở bản đầu gộp hai câu hỏi và có hai câu ngoài các câu đọc đã khai báo: "X1 theo hướng ngược lại" và "các phép chẩn đoán khám phá không cho thấy tín hiệu của M1 đặc thù cho τ". Bản đầu cũng gán pre-mortem 3 cho câu hỏi về τ, trong khi pre-mortem 3 là câu hỏi về độ dài run. Bản này tách hai câu hỏi và chỉ dùng câu đọc của F2.5, F3.8, F4.6, F6.7.
- **Chương 10, dòng 28:** bản đầu đề xuất bỏ hướng "so với detector train bằng nhãn kết cục run", trái với F6.7. Bản này giữ hướng đó và đổi thành tách nhãn train khỏi mục tiêu tune.
- **Nhất quán với quyết định đã chốt:**
  - #24 và amendment 3 "Tính chất": nhãn khám phá, không kiểm định;
  - amendment 2 E9.3: M1 không bị sửa;
  - CLAUDE.md §4: không kết luận phương pháp nào tốt hơn.

### Vòng 3 — Phản biện

- **X1.** Câu hỏi khó nhất: "Δ_tầng của M1 cao hơn của B0 có thể chỉ vì B0 không thể báo động khi T ≤ 24, chứ không vì M1 có tín hiệu ngoài độ dài."
  - Ở tầng thấp, B0 có 0,000 ở cả hai vế, nên mức nền bằng 0 theo cấu tạo; F2.5 gọi đó là mức nền khi chỉ dùng độ dài.
  - Ở tầng giữa, B0 có báo động (0,121), và điểm ước lượng của M1 (0,267) vẫn cao hơn.
  - Chưa trả lời được: không có CI của hiệu, và độ dài vẫn thay đổi trong mỗi tầng; trung vị T của S và F⁺ chỉ cho biết vị trí giữa (17 và 18; 34 và 35). Đây là giới hạn cần ghi ở mục 9.2 của bản thảo.
  - Tiền đề của F2.5 là số gộp. Theo scaffold, 6 ô đi ngược (mục 3), trong đó có OpenHands ở tầng thấp với 72 run F⁺. Bốn ô ở SWE-agent chỉ có 5 run F⁺ mỗi tầng.
  - Ngoài ra, M2 và B4 có Δ tầng thấp cao hơn M1 (mục 8).
- **X2.** Câu hỏi khó nhất: "A_ngắn 0,330 có nghĩa là điểm cả run của M1 xếp theo độ dài?"
  - Báo cáo không trả lời, vì amendment không khai báo cách đọc cho A_ngắn nhỏ hơn 0,5. Chọn cách đọc bây giờ là chọn sau khi thấy số.
  - Nếu cần một cách đọc, phải viết amendment 4 ghi "đã thấy X1–X5"; đây là việc hỏi user.
  - Giới hạn U5 còn nguyên: model thay đổi trong nhóm, 493 cặp, SWE-agent không có nhóm.
- **X3.** Câu hỏi khó nhất: "Độ nhạy 6 là bằng chứng chính của chương 08 cho việc M1 phản ứng tại τ; X3 có làm mất bằng chứng đó không?"
  - Theo F4.6, dữ liệu không tách được thay đổi tại τ khỏi xu hướng của ℓ, và ℓ có xu hướng tăng theo k cả trên run S.
  - Câu ở mục 8.2 dòng 40 phải được thay (mục 9.2 của báo cáo này).
  - Giới hạn còn lại: (ii) không phân biệt "nhảy" với "tăng tốc" (thiết kế §10); H_giả với τ = 16 có thể lẫn hiệu ứng đầu run (F4.2).
- **X4.** Câu hỏi khó nhất: "Dịch đều d step có nói gì về nhiễu nhãn thật không?"
  - Không: F5.6 ghi rõ X4 không mô hình hóa nhiễu nhãn ngẫu nhiên.
  - Giới hạn còn lại: X4 chỉ dùng tập 839 run, nên số ở d = 0 khác số của E1 trên mọi run F⁺.
- **X5.** Câu hỏi khó nhất: "Nếu nhãn kết cục run cho số gần như nhãn τ, nhãn τ có giá trị gì cho detector?"
  - Theo F6.7, hiệu tỷ lệ phát hiện không quy riêng được cho nhãn τ.
  - Ở A_trong và A_ngắn, điểm ước lượng của M1 không cao hơn của M1-out.
  - Câu hỏi này đụng tới định vị đóng góp, nên mục 9.1 nêu hai phương án cho user chọn.
  - Giới hạn còn lại: hiệu gộp cả nhãn train lẫn mục tiêu tune; phương án M1-out-τtune (thiết kế §4) không được làm, theo lựa chọn của user.
- **Mâu thuẫn với chương khác:** các câu "chưa" ở tóm tắt (dòng 14), mục 1.4, chương 03 (dòng 148), mục 8.2 (dòng 39, 40, 44), mục 9.2 (dòng 29, 30, 33, 41, 44), mục 9.5 và chương 10 (dòng 23, 28, 29) nay mâu thuẫn với kết quả. Mục 9.2 của báo cáo này liệt kê từng chỗ cần sửa.
- **Nghe xuôi nhưng chưa có bằng chứng:** câu "A_gộp gần bằng A_ngoài" ở mục 4 dựa trên đẳng thức của F3.3 với w = 0,006, không phải nhận định thực nghiệm.

### Giới hạn còn lại

- Mọi kết quả X1–X5 là khám phá, sau khi mở fold test; không có kiểm định.
- X1 theo scaffold chỉ được liệt kê (mục 3), vì amendment không khai báo cách đọc riêng cho từng scaffold.
- Hai chỗ chưa có cách đọc khai báo trước (A_ngắn nhỏ hơn 0,5; hồ sơ ℓ) để trống. Muốn đọc thêm thì phải qua amendment 4.
