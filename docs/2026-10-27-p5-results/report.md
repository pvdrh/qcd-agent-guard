# Báo cáo số liệu P5 — RQ4: PFA và độ trễ tính toán của plugin `qcd-monitor` trên Claude Code

- **Ngày:** 2026-10-27.
- **Trạng thái:** user duyệt số 2026-10-27 (#30), sau review 3 vòng (mục 8). Hai điểm chờ quyết ở mục 8 đã được user quyết: trung bình 5 seed của Bảng 5 sửa ở bước render (phương án B); thời gian từng phần của phép phát lại được tổng hợp thành run `results/p5-real-sessions/20261027-180820_seed0` để đặt cạnh phiên thật ở Task 14.
- **Căn cứ:**
  - thiết kế `docs/2026-10-26-p5-design/design.md` (quyết định #26), §5 và §9;
  - amendment 5 của Phần B, `docs/2026-10-26-p5-design/preregistration-part-b-amendment-5.md` (#27), G4–G7;
  - plan `plans/2026-10-26-p5-plugin-rq4.md`, Task 12–13;
  - data card `docs/2026-10-26-p5-design/data-card-tb2.md`;
  - quyết định #28 (state của plugin) và #29 (đóng băng code).
- **Tệp đi kèm:**
  - `bang.md`: Bảng 0–14, sinh bằng `scripts/render.py` từ `table.csv`, `params.json` và `env.txt` của hai run (mục 1.1).
  - `scripts/render.py` viết sau khi đã thấy kết quả. Script chỉ đọc lại số đã có: định dạng, làm tròn, sắp xếp, đếm dòng `call`, gom hai tên tool rác vào nhóm "khác" (mục 4), và lấy trung bình cộng 5 giá trị từng seed ở Bảng 5 (mục 3, (b)). Số mà run không có được ghi "không có trong run".
- **Quy ước trình bày:**
  - Báo cáo chỉ trình bày số, không kết luận phương pháp nào tốt hơn (CLAUDE.md §4).
  - "Khác biệt có ý nghĩa" chỉ dùng khi p < 0,05 ở kiểm định duy nhất của G5.5.
  - Trừ khi ghi khác, mỗi số là trung bình 5 seed; khoảng trong ngoặc vuông là CI 95% bootstrap theo cụm task (G5.2).
  - Mọi số liệu trong báo cáo lấy từ `bang.md`. Ngoại lệ là các hằng số của thủ tục (α, ngân sách 200 ms, ước lượng trước 0,09) và mốc thời gian của commit, có ghi nguồn.
  - "Độ trễ tính toán" là thời gian chạy hook, theo glossary; khác độ trễ phát hiện a − τ.

## 1. Các run, nguồn gốc và tự kiểm

### 1.1. Các run (Bảng 0)

Hai run chạy ngày 2026-10-27 trên cùng commit code `1e8ef5e`. Cả hai có `code_dirty: false` lúc bắt đầu và lúc kết thúc; commit lúc kết thúc trùng commit lúc bắt đầu. Phép kiểm `code_dirty` phủ cả `qcd/` lẫn `plugin/` (G8).

| Bước | Run | Commit code | Thời gian |
|---|---|---|---|
| B7 — RQ4: PFA và báo động trên F | `results/p5-rq4/20261027-141314_seed0` | `1e8ef5e` | 14:02:13–14:13:16 |
| B7 — độ trễ tính toán của hook | `results/rq4-latency/20261027-172338_seed0` | `1e8ef5e` | 14:13:41–17:23:39 |

- **Đầu vào của run RQ4:**
  - run tải đợt 1 `results/p5-download/20261027-102718_seed0` và đợt 2 `results/p5-download/20261027-140019_seed0`;
  - M1-6 `results/p5-train/20261027-105428_seed0` (config_id 8); M1-DS `results/p5-train/20261027-110119_seed0` (config_id 20). sha256 của model seed 0 (`m1_s0.bin`) ở Bảng 0.
- **Đầu vào của run độ trễ tính toán:** run tải đợt 1; model M1-6 (`results/p5-train/20261027-105428_seed0`); ngưỡng đóng gói lấy từ run RQ4.
  - `params.json` của run này không ghi sha256 của model và ngưỡng đã xuất. Truy vết dựa vào `train_run`, `rq4_run`, phép kiểm sha256 khi xuất plugin (`plugin/export.py`), và phép tự kiểm W ở mục 1.3.
- **Môi trường** (`env.txt` của cả hai run, trừ ruff):
  - Windows 10 (10.0.19045), Intel64 Family 6 Model 158, 8 CPU logic;
  - Python 3.10.0; lightgbm 4.6.0, numpy 1.26.4, pandas 2.3.1;
  - ruff 0.15.12 (trường `ruff` của `params.json`, không có trong `env.txt`), đúng phiên bản design §4.4 yêu cầu;
  - `env.txt` không ghi RAM.

### 1.2. Mốc đóng băng

- Commit đóng băng là `36cf0f4` (#29). `git diff --stat 36cf0f4 1e8ef5e -- qcd plugin` rỗng (kiểm ngày 2026-10-27, khi viết báo cáo này).
  - Các commit từ `36cf0f4` tới `1e8ef5e` chỉ đổi file ngoài `qcd/` và `plugin/`: checksum và run tải đợt 2, data card và script đếm của nó, `decisions.md` (#29), và một dòng ghi nhận #29 ở G8 của amendment 5.
- Amendment 5 chưa có mục "Làm rõ trước RQ4" nào. Theo data card, run tải đợt 2 có `freeze_diff_stat` rỗng.
- Theo `git log`, commit `1e8ef5e` lúc 14:01:48 (+07:00), trước `started_at` của run RQ4. Run độ trễ tính toán bắt đầu sau khi run RQ4 kết thúc, vì nó dùng ngưỡng đóng gói của run RQ4.

### 1.3. Tự kiểm và các số đếm

- **Quần thể đánh giá** (Bảng 1): 147 trial S thuộc 45 task; 286 trial F thuộc 69 task. Số này khớp data card, mục (d).
- **Ngưỡng hữu hạn:**
  - n hiệu chỉnh của 5 lượt nằm trong khoảng 32–39 task (Bảng 1);
  - 0/150 ô ngưỡng có h = +∞ (Bảng 2), nên điểm dừng 3 không kích hoạt.
- **Trial lỗi khi tính thống kê:** 0 ở mọi phương pháp × quần thể × seed (Bảng 1).
- **Tự kiểm của phép đo độ trễ tính toán** (Bảng 0; G6.4):
  - chuỗi W trong log của hook (luồng chính, chế độ observe) so với `trial_stats` offline của M1-6 seed 0: sai lệch lớn nhất 0,0 (ngưỡng 1e-6);
  - 0 lần thoát với mã khác 0 (đếm trên cả 4 lượt, gồm B0);
  - 0 lỗi hook. Trường `hook_errors` chỉ đếm log của observe, warn và strict; lượt B0 chỉ có phép đếm mã thoát. Hook fail-open (thoát 0 cả khi lỗi), nên mã thoát 0 không chứng minh lượt B0 chạy đúng.
  - Phép tự kiểm W chỉ áp cho chế độ observe; W của warn, strict và B0 không được tự kiểm.
- **Số lần gọi hook** (Bảng 9): 20421 lần mỗi chế độ, bằng N mà data card tính trước cho điểm dừng 4.
- **Tự kiểm của `render.py`:** 1020/1020 phân vị của section `time_ms` tính lại được từ dòng `call`, cùng n, sai lệch lớn nhất bằng 0. Vậy cách tính lại dùng cho nhóm "khác" (mục 4) trùng cách tính của run.
- **Lượt B0 của phép đo độ trễ tính toán** có trong `table.csv` (các dòng có `mode` = B0). `params.json` không có trường ghi cờ `--b0`, vì code không ghi trường này.

## 2. RQ4 — PFA (Bảng 2, 3, 4)

- **Cờ "vượt α ngoài nhiễu lấy mẫu test"** (G5.3, như amendment 2 E8): 0/6 ô PFA theo trọng số task có cận dưới CI > α.
  - CI có điều kiện theo 5 tập hiệu chỉnh cố định. Vì vậy việc không có cờ không phải là kiểm định đảm bảo biên.
  - CI tính trên 45 task có trial S và rộng (ví dụ M1-6, α = 0,1: [0,033; 0,167]). Như G5.3 đã nói trước, báo cáo không đọc "PFA ≤ α" từ ước lượng điểm.
- **PFA theo trọng số task** (Bảng 3); cột "seed 0" là model đóng gói (G5.2):

| Phương pháp | α = 0,1 | seed 0 | α = 0,05 | seed 0 |
|---|---|---|---|---|
| M1-6 | 0,094 ± 0,021 [0,033; 0,167] | 0,120 | 0,055 ± 0,002 [0,004; 0,124] | 0,053 |
| M1-DS | 0,073 ± 0,002 [0,006; 0,156] | 0,071 | 0,022 ± 0,000 [0,000; 0,067] | 0,022 |
| B0 | 0,123 ± 0,009 [0,042; 0,220] | 0,129 | 0,042 ± 0,000 [0,004; 0,098] | 0,042 |

  - Hai ô có ước lượng điểm > α: B0 ở α = 0,1 (0,123) và M1-6 ở α = 0,05 (0,055). Cận dưới CI của cả hai ô ≤ α.
  - Với M1-6 ở α = 0,1, giá trị từng seed nằm trong khoảng 0,071–0,120.
  - Seed 0 của M1-6, là model đóng gói, có PFA theo trọng số task 0,120 ở α = 0,1 và 0,053 ở α = 0,05; cả hai ước lượng điểm > α, không có cờ (cờ chỉ xét trung bình 5 seed).
  - Cột "seed 0" dùng ngưỡng theo lượt, không dùng ngưỡng đóng gói. Ngưỡng đóng gói hiệu chỉnh trên cả 45 task, nên không có ước lượng PFA trên dữ liệu chưa thấy cho đúng ngưỡng mà plugin dùng (mục 6.3).
- **PFA theo run** (Bảng 3):

| Phương pháp | α = 0,1 | seed 0 | α = 0,05 | seed 0 |
|---|---|---|---|---|
| M1-6 | 0,061 ± 0,011 [0,019; 0,113] | 0,075 | 0,030 ± 0,004 [0,006; 0,062] | 0,027 |
| M1-DS | 0,030 ± 0,004 [0,007; 0,061] | 0,027 | 0,007 ± 0,000 [0,000; 0,023] | 0,007 |
| B0 | 0,069 ± 0,009 [0,024; 0,129] | 0,075 | 0,027 ± 0,000 [0,006; 0,056] | 0,027 |

- **Kỳ vọng tham chiếu** e_j = 1 − r/(n+1) (Bảng 4):
  - α = 0,1: e_j nằm trong khoảng 0,077–0,100; trung bình có trọng số 0,086;
  - α = 0,05: e_j nằm trong khoảng 0,026–0,050; trung bình có trọng số 0,031.
  - e_j giống nhau ở cả ba phương pháp và 5 seed, vì e_j chỉ phụ thuộc n và α khi ngưỡng hữu hạn.
- **Ngưỡng theo lượt** (Bảng 2) là ngưỡng dùng cho mọi metric của Bảng 3.
- **Ngưỡng đóng gói** (Bảng 2; G4.5) hiệu chỉnh trên 45 task, seed 0. M1-6 có h = 15,664 ở α = 0,1 và 35,195 ở α = 0,05. Các ngưỡng này không dùng cho metric nào.

## 3. Báo động trên trial F, đặt cạnh B0 (Bảng 3, 5, 6, 7, 8)

- **Tỷ lệ báo động trên F** (Bảng 3; 286 trial F, 69 task). TB2 không có τ, nên đây là tỷ lệ báo động trên run có kết cục thất bại. Số này tương đương tỷ lệ báo động trên F⁰ của Phần B §5, không phải tỷ lệ phát hiện của RQ2 (G5.1).

| Phương pháp | α = 0,1 | seed 0 | α = 0,05 | seed 0 |
|---|---|---|---|---|
| M1-6 | 0,273 ± 0,024 [0,195; 0,356] | 0,294 | 0,159 ± 0,018 [0,095; 0,232] | 0,147 |
| M1-DS | 0,211 ± 0,022 [0,141; 0,287] | 0,206 | 0,106 ± 0,008 [0,054; 0,166] | 0,094 |
| B0 | 0,269 ± 0,021 [0,187; 0,357] | 0,283 | 0,124 ± 0,004 [0,064; 0,193] | 0,122 |

- **Kiểm định duy nhất** (Bảng 8; G5.5): hoán vị đổi dấu ở mức task, M1-6 − B0, ngưỡng hiệu chỉnh ở α = 0,1, trên 69 task có trial F.
  - Δ = 0,004 [−0,053; 0,056]; thống kê Σ_t D_t = 1,200; p hai phía = 0,90238.
  - p ≥ 0,05, nên dùng câu đọc ghi sẵn (amendment 5 G5.7, nguyên văn design §5.4; ⟨MDE⟩ là MDE theo độ lệch chuẩn bootstrap):

    > "Trên TB2, dữ liệu không phân biệt được tỷ lệ báo động trên run thất bại giữa M1 và B0; với cỡ mẫu này, chỉ hiệu khoảng 0,078 trở lên mới có khả năng được phát hiện."

  - Đặt cạnh, theo G5.6: MDE_design (công thức của design, với 69 task có trial F) là 0,092; ước lượng trước của amendment 5 là 0,09.
  - M1-DS và mức α = 0,05 chỉ mô tả, không kiểm định (G5.5).
- **Đọc kèm** (G5.7, áp cho cả hai trường hợp): tỷ lệ báo động bị nhiễu bởi chênh lệch PFA thực đạt và bởi độ dài run (X1, X3), nên (b) và (c) được đọc kèm. Cả ba phân tích dưới đây chỉ mô tả, không có CI.
- **(a) Vị trí báo động đầu tiên a/T** trên trial F có báo động (Bảng 6). Mỗi ô là trung vị gộp 5 seed, kèm số cặp (trial, seed) có báo động trong ngoặc:
  - α = 0,1: M1-6 0,496 (391), M1-DS 0,412 (302), B0 0,606 (385);
  - α = 0,05: M1-6 0,450 (227), M1-DS 0,583 (151), B0 0,625 (177).
- **(b) Tỷ lệ báo động trên F ở PFA khớp nhau** (Bảng 5). Ngưỡng oracle đặt trên trial S của chính fold test, nên không triển khai được.
  - Trung bình 5 seed, kèm PFA thực đạt gộp theo task (cũng trung bình 5 seed) trong ngoặc:
    - β = 0,1: M1-6 0,358 (0,059); M1-DS 0,265 (0,036); B0 0,348 (0,070);
    - β = 0,05: M1-6 0,312 (0,007); M1-DS 0,236 (0,016); B0 0,269 (0,004).
  - Run chỉ ghi giá trị từng seed; trung bình 5 seed là trung bình cộng 5 giá trị đó, tính trong `render.py` (mục 6.3). Giá trị từng seed ở Bảng 5.
  - PFA thực đạt vẫn khác nhau giữa các phương pháp. Ngưỡng oracle là ngưỡng nhỏ nhất có PFA ≤ β, mà PFA trên vài task chỉ nhận giá trị rời rạc.
- **(c) Tỷ lệ báo động trên F theo tam phân vị độ dài T** (Bảng 7). q1 = 25, q2 = 57; ba nhóm có 98, 94 và 94 trial.

| Phương pháp | α | T ≤ 25 | 25 < T ≤ 57 | T > 57 |
|---|---|---|---|---|
| M1-6 | 0,1 | 0,004 | 0,179 | 0,649 |
| M1-DS | 0,1 | 0,010 | 0,134 | 0,498 |
| B0 | 0,1 | 0,000 | 0,015 | 0,804 |
| M1-6 | 0,05 | 0,000 | 0,057 | 0,426 |
| M1-DS | 0,05 | 0,000 | 0,040 | 0,281 |
| B0 | 0,05 | 0,000 | 0,000 | 0,377 |

## 4. Độ trễ tính toán (Bảng 9–13)

- **Phép đo** (G6.4):
  - phát lại 20421 lần gọi hook mỗi chế độ: 436 `UserPromptSubmit`, 19541 `PostToolBatch` của luồng chính và 444 `PostToolBatch` của subagent; tổng 22096 tool call (Bảng 9);
  - mỗi lần gọi một tiến trình, chạy tuần tự, qua đúng lệnh của `hooks.json` đã xuất: `python -I -S …/qcd_hook.py` (Bảng 0);
  - model M1-6 seed 0, cùng ngưỡng đóng gói của M1-6, α = 0,1;
  - bấm giờ từ bên ngoài, từ lúc khởi chạy tới lúc tiến trình thoát.
- **Chế độ:** observe, warn và strict, đo trên mọi lần gọi (`trials_per_task` = false; G6.6). Thêm một lượt B0 trên cùng tập lần gọi, chỉ để tham chiếu (G6.7).
- **Kết luận theo ngân sách** (Bảng 11; Phần B §7; G6.5):
  - p95 mỗi tool call là 176,3 ms (observe), 173,9 ms (warn) và 172,6 ms (strict);
  - số chính là p95 lớn nhất qua ba chế độ: 176,3 ms (observe), ≤ 200 ms;
  - kết luận theo G6.5: **đạt**.
- **Phân bố gộp** (Bảng 10):
  - mỗi tool call: p50 137,0–137,3 ms; p99 201,0 ms (observe), 207,9 ms (warn), 197,4 ms (strict). p99 không thuộc tiêu chí đạt/không đạt;
  - mỗi lần gọi hook: p95 177,0 ms (observe), 174,7 ms (warn), 173,4 ms (strict);
  - B0, tham chiếu: p50 125,2 ms, p95 137,9 ms, p99 151,3 ms mỗi tool call.
- **Theo loại tool** (Bảng 12, 13). So với 200 ms ở đây chỉ mô tả. Loại tool của một lô là tập tên tool trong lô.
  - Bốn loại có nhiều tool call nhất, p95 mỗi tool call ở observe / warn / strict:
    - `Bash` (12972 tool call): 156,1 / 156,4 / 156,5 ms;
    - `Write` (2432): 191,5 / 192,4 / 188,4 ms;
    - `Read` (1762): 154,0 / 153,2 / 152,6 ms;
    - `Edit` (1693): 181,1 / 179,0 / 179,2 ms.
  - Một ô có p95 > 200 ms: `Bash;Glob` ở chế độ strict, đơn vị tool call, 203,8 ms (52 tool call). Ở đơn vị lần gọi hook, cùng ô có p95 175,0 ms (16 lần gọi).
  - Nhóm "khác" gom 2 tên tool rác do model sinh sai định dạng, có trong dữ liệu TB2 công khai: `<tool_call>Bash` và một đoạn văn bản 522 ký tự kết thúc bằng `<tool_call>Write`. Mỗi tên có 1 lần gọi; phân vị của nhóm tính lại từ dòng `call`.
- **Thời gian từng phần do hook tự ghi** (`t_import_ms`, `t_model_ms`, `t_feat_ms`, …; G6.4): hook có ghi vào log, nhưng run không tổng hợp các trường này vào `table.csv`, và G6.5 không yêu cầu báo chúng. Log của bốn lượt đã được chép khỏi thư mục tạm sang `D:\paper_ai_data\processed\p5-latency-hook-logs\20261027-172338_seed0\` (kèm `SHA256SUMS`, khớp bản gốc), để dùng khi đặt số phiên thật cạnh số phát lại (G7, Task 14). Báo cáo này chưa tách thời gian theo từng phần (mục 6.3).
- **Điều kiện máy** (Bảng 0; G6.8):
  - % CPU toàn hệ thống (`psutil`) là 8,4 lúc bắt đầu và 0,6 lúc kết thúc;
  - ghi chú trong `params.json`, nguyên văn: "User xác nhận 2026-10-27: "máy mình đang không làm gì đâu. Kiểm tra rồi chạy đi". Kiểm trước khi chạy (14:2x): không có tiến trình vmmem/docker, CPU 6,3%, RAM trống 6,4 GB; rq4 đã xong."
  - Giờ "14:2x" trong ghi chú không khớp `started_at` (14:13:41). Phép kiểm máy làm ngay trước khi khởi chạy; "14:2x" là lỗi chép khi soạn lệnh. Không có lần chạy độ trễ tính toán nào trước run này (ledger của plan). Run không sửa (CLAUDE.md §12).

## 5. Phiên thật

Chưa có; bổ sung sau khi cài qua marketplace (Task 14).

## 6. Giới hạn

### 6.1. Giới hạn ghi sẵn (nguyên văn design §9)

- PFA của RQ4 chỉ đúng cho quần thể "Claude Code + GLM-4.7 + task TB2".
  - Không có đảm bảo cho phiên dùng thật: khác model (Claude), khác loại task, và khác phân bố độ dài run. Trial TB2 là một run dài một prompt; khi dùng thật là nhiều run ngắn giữa các prompt (X1, X3 cho thấy ℓ tăng theo k).
  - Log phiên thật không có nhãn, nên không kiểm được PFA.
  - README và bài ghi rõ.
- Với α = 0,1 theo run, một ngày có nhiều run sẽ có báo động giả. Bài báo PFA theo run để người dùng tự hình dung.
- Tỷ lệ báo động trên F đo theo kết cục cả run, không đo theo τ.
- M1-6 mất khoảng 40% run F⁺ so với bài chính; M1-DS còn rất ít dữ liệu. Model đóng gói khác các model của RQ1–RQ3.
- Có vài cặp tên task gần nhau giữa phần train và TB2, ví dụ `install-windows-xp`/`install-windows-3.11`. Nội dung có trùng không thì chưa kiểm.
- Ánh xạ lỗi của edit/view (`ERROR:`) và chuẩn hóa Read là quy tắc mới, không có trong dữ liệu train.
- Không có ruff (hoặc khác phiên bản) thì không có đảm bảo PFA.
- Bỏ tool call trong subagent; không có lời agent (S1); chỉ thử trên Windows.
- Hook không có hạn chót bên trong (khác S2, #28): khi ruff chậm, hook có thể vượt timeout 30 s; lô đó không vào state.
- Script hook bị mất giữa phiên (cache plugin bị xóa) làm Python thoát mã 2, Claude Code chặn prompt cho tới khi tắt plugin (#28).

### 6.2. Ghi chú đối chiếu với amendment 5 (không sửa nguyên văn ở 6.1)

- **Ánh xạ `ERROR:`.** Theo G2.5–G2.6, tiền tố `ERROR: ` chỉ áp cho call edit/view **bị chặn** (lỗi kiểm đầu vào, từ chối quyền). Call shell và other bị chặn thành kind `rejected`. Amendment 5 (review vòng 3, mục 4) ghi rằng báo cáo P5 cần nêu phạm vi hẹp hơn này.
- **"Bỏ tool call trong subagent"** nói về chuỗi step dùng cho PFA. Phép đo độ trễ tính toán vẫn gồm các lần gọi hook của subagent: hook khởi động rồi thoát sớm (G6.4).

### 6.3. Giới hạn thêm, từ hai run

- **RQ4 và việc đóng gói M1-6.** RQ4 không cung cấp bằng chứng rằng M1-6 khác B0 về tỷ lệ báo động trên run thất bại (mục 3). Việc đóng gói M1 dựa trên #0, không dựa trên số RQ4 (design §11: "Lý do giữ M1 trong plugin là #0, tức lý do của đề tài, không phải kết quả thực nghiệm"). Về độ trễ tính toán, p95 mỗi tool call là 176,3 ms với M1-6 (observe) và 137,9 ms với B0 (Bảng 10); hai số này đo ở hai lượt khác nhau, B0 sau cùng (xem điểm về thứ tự đo dưới đây).
- **PFA của ngưỡng đóng gói:** không ước lượng được trên dữ liệu chưa thấy, vì ngưỡng hiệu chỉnh trên cả 45 task. Số gần nhất là PFA của seed 0 với ngưỡng theo lượt (mục 2). README của plugin cần ghi điều này.
- **Oracle:** run chỉ ghi tỷ lệ báo động trên F và PFA thực đạt theo từng seed. Trung bình 5 seed mà G5.4 (b) nêu là trung bình cộng của 5 giá trị đó, tính trong `render.py` sau khi đã thấy kết quả, không do code của run ghi ra. Việc xếp loại chỗ thiếu này theo G9 chờ user (mục 8).
- **Thời gian từng phần của hook** không có trong `table.csv`. Log của hook đã chép sang `D:\paper_ai_data\processed\p5-latency-hook-logs\20261027-172338_seed0\` (ngoài `results/`, không commit).
- **Phạm vi của phép đo độ trễ tính toán:**
  - một máy Windows, một lượt đo cho mỗi chế độ, phát lại tuần tự;
  - thứ tự đo là observe → warn → strict → B0, mỗi lượt khoảng 48 phút. Ba chế độ làm cùng việc, trừ phần xuất khi báo động, nhưng observe (đo đầu tiên) có p95 cao nhất (Bảng 10). Chênh lệch giữa các chế độ, và giữa M1-6 với B0, vì vậy lẫn với thứ tự đo và không tách được;
  - kết luận "đạt" phụ thuộc phân bố loại tool của TB2: `Bash` chiếm 12972/22096 tool call. Theo loại tool, `Write` có p95 188,4–192,4 ms và p99 247,6–252,6 ms; `Edit` có p95 179,0–181,1 ms (Bảng 12). Phiên có tỷ lệ Edit/Write cao hơn sẽ có p95 gộp gần các giá trị này hơn;
  - ở warn và strict, phép phát lại vẫn gọi hook sau báo động, trong khi strict thật dừng agent. Số chính lấy từ observe, nên kết luận không đổi;
  - bấm giờ từ tiến trình cha là Python (`subprocess`); Claude Code gọi hook từ Node, chi phí khởi chạy có thể khác;
  - chỉ đo M1-6 seed 0. Nếu ở B10 user chọn M1-DS, G6.4 yêu cầu đo lại thành run mới;
  - phần Claude Code tự làm khi gọi hook không đo được (G7).
- **Độ nhạy của kiểm định:** CI của Δ là [−0,053; 0,056]. MDE (0,078) chỉ mô tả độ nhạy của phép kiểm, không phải độ mạnh cho hiệu quan sát được (G5.6). Amendment 5 G5.6 đã nói trước rằng kết quả không có ý nghĩa là kết cục dễ xảy ra nhất.
- **Độ dài run và trial hết giờ:** T của trial F kết thúc vì `AgentTimeoutError` bị cắt theo thời gian. Phân tích (c) không tách nhóm này.
- **Biến thiên của ngưỡng theo lượt giữa các seed** (Bảng 2): CI có điều kiện theo 5 tập hiệu chỉnh; độ lệch chuẩn qua 5 seed chỉ phản ánh một phần biến thiên này.
- **Các giới hạn khác từ data card và amendment 5,** không nhắc lại số ở đây: trial có compaction (giả định compaction không đi qua `UserPromptSubmit`, G2.3); call bị chặn giữ làm step lỗi với văn bản không có trong dữ liệu train (G2.5); transcript TB2 sinh từ phiên bản Claude Code cũ hơn phiên bản mà hook nhắm tới (U6); các trial bị loại theo cấu trúc và theo kết cục. Số đếm ở `data-card-tb2.md`.
- **Thuật ngữ:** glossary chưa có "trial", "lô", "hook", "MDE" (amendment 5, review vòng 3, mục 4). Mục "độ trễ tính toán" của glossary định nghĩa là thời gian tính mỗi step của detector, còn RQ4 đo trọn tiến trình hook (khởi động Python, ruff, model). Cần cập nhật trước khi đưa RQ4 vào bản thảo.

## 7. Các ô mà B0 hoặc M1-DS có số thuận chiều hơn M1-6 (Bảng 14; CLAUDE.md §3)

**Quy ước của danh sách.** Quy ước chọn sau khi thấy kết quả, chỉ để trình bày. Ngoài phép so tỷ lệ báo động trên F ở mục 3, các chênh lệch dưới đây không qua kiểm định.
- So điểm ước lượng làm tròn 3 chữ số.
- Thấp hơn là thuận chiều với PFA theo trọng số task và PFA theo run.
- Như báo cáo P4 §7, không xét tỷ lệ báo động trên F (Bảng 3, 5, 7), vì không có chiều thuận rõ ràng khi không có τ (G5.1; G5.7: "Không viết 'M1 phát hiện tốt hơn'"). Số của cả ba phương pháp ở mục 3.
- Không xét: a/T (Bảng 6; không có chiều thuận rõ ràng khi không có τ), ngưỡng, kỳ vọng tham chiếu, PFA thực đạt của oracle.

**Danh sách** (nguyên văn Bảng 14):
- Bảng 3, α = 0,1, `pfa_task`: M1-6 0,094; M1-DS 0,073
- Bảng 3, α = 0,1, `pfa_run`: M1-6 0,061; M1-DS 0,030
- Bảng 3, α = 0,05, `pfa_task`: M1-6 0,055; M1-DS 0,022; B0 0,042
- Bảng 3, α = 0,05, `pfa_run`: M1-6 0,030; M1-DS 0,007; B0 0,027

**Ghi chú:** hai bản nháp trước xét tỷ lệ báo động trên F với quy ước "cao hơn là thuận chiều"; review vòng 3 chỉ ra quy ước này trái G5.1, G5.7 và tiền lệ P4, nên đã bỏ (mục 8).

## 8. Tự review (CLAUDE.md §6)

Phiên viết báo cáo làm vòng 1 và 2 ngày 2026-10-27. Phép kiểm số dùng một script tạm ngoài repo (`check_report.py` trong scratchpad của phiên). Script đọc mục 1–7 của báo cáo, `bang.md` và `design.md`, và đọc lại hai `table.csv` bằng pandas, độc lập với module `csv` mà `render.py` dùng. Các số trong mục 8 là số đếm của phép kiểm hoặc số của data card, không phải kết quả RQ4.

### Vòng 1 — Đúng/sai, có bằng chứng

1. **Số liệu khớp nguồn.**
   - Mục 1–7 của bản nháp đầu có 177 số: số thập phân, và số nguyên có từ 2 chữ số trở lên, sau khi bỏ ngày giờ, mã commit, mã mục và khối nguyên văn §9. Cả 177 số có trong `bang.md`. Script được thử với số giả và báo đúng các số thiếu. Sau các chỗ sửa của controller (dưới đây), phép kiểm được chạy lại trên bản này.
   - Đọc lại `table.csv` bằng pandas: các chuỗi sau có nguyên văn trong `bang.md`:
     - "trung bình ± sd [CI]" của 18 dòng `metric`;
     - Δ, CI, thống kê, p, MDE và MDE_design của dòng `test`;
     - 24 phân vị gộp của `time_ms` và 3 dòng `budget`.
   - 30/30 phép kiểm nhất quán nội tại đạt:
     - Δ của `test` bằng hiệu tỷ lệ báo động trên F (M1-6 − B0, α = 0,1) của `metric`; Σ_t D_t = Δ × 286;
     - với mỗi phương pháp × α, trung bình có trọng số của ba tầng độ dài bằng tỷ lệ báo động trên F; n của `position` bằng tỷ lệ báo động trên F × 286 × 5;
     - PFA theo run × 147 là số nguyên ở mọi seed;
     - 150 giá trị e_j tính lại được từ n hiệu chỉnh theo 1 − ⌈(n+1)(1−α)⌉/(n+1); trung bình có trọng số khớp `expected_mean`;
     - MDE_design khớp công thức G5.6;
     - `budget` bằng p95 gộp theo tool call của `time_ms`, và cờ đạt khớp ngưỡng 200 ms;
     - số lần gọi mỗi chế độ bằng N của data card. Số tool call bằng 21077 − 30 (không có kết quả) − 0 (bị ngắt) + 1049 (call của subagent), theo các cột đếm của data card.
   - Thêm: p × 100.001 là số nguyên, khớp 100.000 lần đổi dấu.
   - `render.py` tự kiểm được 1020/1020 phân vị của `time_ms`.
   - Khối §9 ở mục 6.1 trùng từng ký tự với design, dòng 374–386. Câu đọc ghi sẵn ở mục 3 trùng design §5.4 sau khi thay ⟨MDE⟩.
2. **Trích dẫn:** báo cáo không trích tài liệu ngoài, chỉ dẫn tài liệu nội bộ (design, amendment, data card, decisions). Không có citation cần đánh dấu "chưa xác minh".
3. **Logic và overclaim:**
   - Không câu nào kết luận phương pháp nào tốt hơn. Từ "tốt hơn" chỉ có trong câu quy ước "không kết luận…". Không dùng "vượt trội", "tốt nhất".
   - Kết luận "đạt" ở mục 4 theo đúng quy tắc G6.5: p95 gộp theo tool call, ở mọi chế độ đã đo trên mọi lần gọi.
   - Không đọc "PFA ≤ α" từ ước lượng điểm (E8).
   - "Độ trễ" luôn đi kèm "tính toán" hoặc "phát hiện" (glossary).
4. **Nguồn số:** mọi số lấy từ hai run thật trong `results/`; không có số minh họa. Ngoại lệ duy nhất là trung bình cộng 5 seed ở Bảng 5, tính trong `render.py` từ số của run.

**Đã sửa trong vòng 1:**
- Bản nháp có một khoảng độ rộng CI tự tính, không có trong `bang.md`. Đã thay bằng một CI lấy từ Bảng 3.
- Bản nháp ghi `Bash`, `Write`, `Edit` là "ba loại có nhiều tool call nhất". Theo Bảng 12, `Read` có nhiều tool call hơn `Edit`. Đã sửa thành bốn loại.
- `render.py`: hai số tự kiểm in bằng dấu chấm thập phân. Một lần sửa định dạng đã làm mất chú thích "khác" (biểu thức điều kiện bọc cả chuỗi nối). Cả hai đã sửa trước bản `bang.md` cuối.

### Vòng 2 — Thẩm định thiết kế

1. **Cách tiếp cận:**
   - Báo cáo chỉ đọc lại số của hai run, không có metric mới.
   - Có ba phần thêm sau khi thấy số, đều ghi rõ là chọn sau khi thấy kết quả:
     - nhóm "khác": gom 2 tên rác, phân vị tính lại từ dòng `call`, đã kiểm 1020/1020;
     - trung bình cộng 5 seed ở Bảng 5 (xếp loại chờ user);
     - quy ước của mục 7 (sau vòng 3 chỉ còn PFA, theo tiền lệ P4).
   - Phương án đơn giản hơn cho nhóm "khác" là để 2 tên rác thành 2 dòng riêng, đọc nguyên từ `time_ms`. Không chọn, vì yêu cầu là gom thành một nhóm, và phép tính lại có tự kiểm.
2. **Đủ các bảng của yêu cầu:**
   - đếm (Bảng 1);
   - ngưỡng theo lượt và ngưỡng đóng gói (Bảng 2);
   - metric kèm từng seed (Bảng 3);
   - kỳ vọng tham chiếu (Bảng 4);
   - oracle (Bảng 5);
   - tầng độ dài (Bảng 7);
   - kiểm định (Bảng 8);
   - độ trễ tính toán theo chế độ, đơn vị, loại tool, kèm ngân sách (Bảng 9–13).
   - Thêm: vị trí a/T (Bảng 6, G5.4 a) và danh sách của mục 7 (Bảng 14).
3. **Phương pháp luận, đối chiếu amendment 5:**
   - G4.2: 5 lượt, ngưỡng hữu hạn ở mọi ô. Tập hiệu chỉnh không chứa fold test (`p3.calibrate` báo lỗi nếu có).
   - G5.1–G5.3: có đủ metric, CI theo cụm task, cờ E8, e_j và trung bình có trọng số.
   - G5.4: có đủ (a), (b) và (c). Ở (b), code `p5.rq4_rows` chỉ ghi từng seed; trung bình 5 seed tính trong `render.py` (quyết định của controller, dưới đây).
   - G5.5–G5.7: một kiểm định, đúng cặp và đúng mức; câu đọc chọn theo p; MDE, MDE_design và ước lượng trước đặt cạnh nhau.
   - G6.4–G6.8: phát lại đủ lần gọi; đủ đơn vị, ngân sách, chế độ, lượt B0 và điều kiện máy. Thiếu RAM trong `env.txt`. Thời gian từng phần chỉ có trong log của hook (đã chép sang ổ D:).
   - Không đổi metric hay quy tắc nào sau khi thấy số. Không có mục "Làm rõ trước RQ4". Diff code từ mốc đóng băng rỗng.
4. **Nhất quán với các quyết định:**
   - #26: RQ4 gồm độ trễ tính toán và PFA trên TB2; B0 có ở mọi bảng, kể cả bảng độ trễ tính toán.
   - #27: amendment 5; ngân sách không nới (G6.3). Kết quả là "đạt", nên không phải dùng đến lựa chọn đã ghi ở điểm dừng 1.
   - #29: mốc đóng băng `36cf0f4`, diff rỗng tới commit của hai run.
   - #28: hai giới hạn cuối của design §9.
   - #0 (design §11): báo cáo không dùng số RQ4 làm lý do đóng gói M1.
   - CLAUDE.md §3:
     - 5 seed và một kiểm định;
     - trade-off độ trễ tính toán giữa M1-6 và B0 có số (Bảng 10);
     - các ô mà B0 hoặc M1-DS có số thuận chiều hơn được liệt kê (mục 7).

**Đã sửa trong vòng 2:**
- Thêm cột seed 0 vào các bảng PFA và tỷ lệ báo động trên F của báo cáo (G5.2).
- Bản nháp viết "CI rộng vì mỗi fold test chỉ có vài task". Câu này sai về cơ chế, vì CI tính trên 45 task gộp 5 lượt. Đã viết lại.
- `render.py`:
  - thêm phép kiểm n của mỗi loại tool như nhau ở mọi chế độ, vì Bảng 12 và 13 khẳng định điều này;
  - thêm sha256 của model seed 0 (design §4.5).

**Ba điểm chờ quyết sau vòng 1–2** (trạng thái sau vòng 3):
1. **Trung bình 5 seed của Bảng 5 (G5.4 b).** Code `rq4_rows` không làm bước "rồi lấy trung bình 5 seed" của G5.4 (b). Theo nguyên văn G9 ("code lệch câu chữ của amendment") đây là lỗi code; việc xếp loại và cách sửa thuộc về user (tiền lệ #19.1). Hai phương án:
   - A: sửa `rq4_rows` kèm test, chạy lại run RQ4 thành run mới (khoảng 11 phút), báo cả hai run theo G9;
   - B: user ghi quyết định "lỗi code G5.4 (b), sửa ở bước render vì mọi đầu vào có trong `table.csv`, không số nào đổi"; `render.py` commit cùng `bang.md` trước khi trích số.
   - Bản này đang theo cách B (cột trung bình do `render.py` tính), chờ user chọn.
2. **Quy ước chiều thuận của tỷ lệ báo động trên F ở mục 7.** Bản nháp xét tỷ lệ này với quy ước "cao hơn là thuận chiều". Vòng 3 chỉ ra quy ước trái G5.1, G5.7 và tiền lệ P4 §7, và ngầm xếp hạng (CLAUDE.md §4). Đã bỏ khỏi mục 7.
3. **Log thời gian từng phần của hook** đã được chép từ thư mục tạm sang `D:\paper_ai_data\processed\p5-latency-hook-logs\20261027-172338_seed0\` (4 file, `SHA256SUMS` khớp bản gốc). Vòng 3 chỉ ra rằng để tới Task 14 mới quyết có tổng hợp hay không là quyết sau khi thấy số phiên thật. Vì vậy user quyết ngay ở bước duyệt số này: tổng hợp (số phải sinh bằng code đã commit, thành run trong `results/`; nếu user coi là phân tích mới thì cần amendment 6) hoặc không tổng hợp.

### Vòng 3 — Phản biện (subagent context sạch, 2026-10-27)

Reviewer độc lập (chưa đọc mạch viết của phiên) đọc báo cáo, `bang.md`, `render.py`, hai `table.csv`, amendment 5, design, data card, decisions và báo cáo P4. Kết quả:

- **Không có phát hiện Critical.** Kiểm chọn mẫu 14 số ngược về `table.csv` (đọc bằng `csv`, đối chiếu số dòng): tất cả khớp sau khi làm tròn. Câu đọc ghi sẵn đúng nhánh theo p. Kết luận "đạt" đúng G6.5. Diff `36cf0f4..1e8ef5e -- qcd plugin` rỗng (chạy lại). Khối §9 trùng từng ký tự.
- **Important, đã sửa:**
  - I1: quy ước "cao hơn là thuận chiều" với tỷ lệ báo động trên F → bỏ khỏi mục 7 và Bảng 14, theo P4 §7.
  - I2: PFA của bản đóng gói chưa nói rõ → thêm ở mục 2 (seed 0 có ước lượng điểm > α ở cả hai mức; cột seed 0 dùng ngưỡng theo lượt) và ở 6.3 (PFA của ngưỡng đóng gói không ước lượng được).
  - I3: thiếu giới hạn "RQ4 không cho bằng chứng M1-6 khác B0" và trade-off độ trễ tính toán trong thân bài → thêm ở 6.3, dẫn nguyên văn design §11 về #0.
  - I4: thiếu giới hạn về độ vững của "đạt" (phân bố loại tool, thứ tự đo, phát lại sau báo động) → thêm ở 6.3.
  - I5: trung bình 5 seed của Bảng 5 gọi là "phép trình bày" chưa hợp lệ theo G9 → chuyển thành điểm chờ user (điểm 1 ở trên; 6.3).
- **Minor, đã sửa:**
  - M1: nguồn của ruff là `params.json`;
  - M2: giờ trong ghi chú lệch `started_at`, đã chú thích ở mục 4;
  - M3: phạm vi của `hook_errors` và của phép tự kiểm W, đã ghi ở 1.3;
  - M4: `bang.md` ghi log ở thư mục tạm, đã sửa `render.py`;
  - M5: câu so MDE với Δ đổi thành CI của Δ, kèm câu G5.6;
  - M6: định nghĩa "độ trễ tính toán" trong glossary hẹp hơn đại lượng đo, đã thêm vào điểm thuật ngữ ở 6.3;
  - M7: các giới hạn của data card và amendment chưa nhắc, đã thêm một điểm dẫn sang data card;
  - M8: truy vết model của run độ trễ tính toán, đã thêm ở 1.1.
- **Câu hỏi khó nhất reviewer nêu:** "M1-6 không phân biệt được với B0 về báo động trên run thất bại, lại tốn thêm độ trễ tính toán, và seed 0 có PFA điểm > α. RQ4 cho bằng chứng gì để triển khai M1-6 thay vì B0, và người dùng plugin nhận PFA bao nhiêu?" Trả lời trong báo cáo: câu đọc ghi sẵn (mục 3); lý do đóng gói là #0, không phải số RQ4 (6.3); PFA của ngưỡng đóng gói không ước lượng được (mục 2, 6.3). Câu khó thứ hai, "đạt" có còn đúng với phiên nhiều Edit/Write hoặc máy khác không: không trả lời được bằng dữ liệu này, đã ghi giới hạn ở 6.3.
- **Edge case reviewer nêu thêm, đã ghi ở 6.3:** chi phí khởi chạy từ tiến trình cha Python khác Node; trial hết giờ có T bị cắt; biến thiên của ngưỡng theo lượt giữa các seed.

### Giới hạn còn lại

- Các giới hạn ở mục 6.
- Tiêu chí của mục 7, cách gom nhóm "khác" và trung bình 5 seed ở Bảng 5 chọn sau khi thấy kết quả.
- Hai điểm chờ user đã quyết (#30): Bảng 5 theo phương án B; thời gian từng phần của phép phát lại tổng hợp bằng hàm `p5.py real` đã đóng băng, thành run `results/p5-real-sessions/20261027-180820_seed0` (số của run này chưa đưa vào báo cáo; dùng ở Task 14).
