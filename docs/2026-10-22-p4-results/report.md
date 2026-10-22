# Báo cáo số liệu P4 — thực nghiệm chính RQ1–RQ3 trên fold test

- **Ngày:** 2026-10-22.
- **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-22 (P4-10, quyết định #20). Citation trong `llm-reference.md` vẫn ghi "chưa xác minh" cho tới khi user tự tra.
- **Căn cứ:**
  - thiết kế `docs/2026-10-22-p4-design/design.md` (quyết định #18);
  - amendment 2 của Phần B, cùng thư mục;
  - plan thực thi `plans/2026-10-22-p4-implementation.md`.
- **Tệp đi kèm:**
  - `bang-chinh.md`: Bảng 1–8, sinh bằng `docs/2026-10-22-p4-design/scripts/render_report.py` từ `table.csv` của E1 và E2. Script này commit trước E1; sau E1 chỉ sửa phần phụ lục (mục 1.3).
  - `phu-luc.md`: mọi section của E1 trừ các section ngưỡng, kèm giá trị từng seed. `test` và `rq3b` đã đủ ở Bảng 2 và 5b; `selfcheck` nằm ở `params.json`.
  - `llm-reference.md`: số LLM đã công bố, ghi "theo tác giả".
  - `scripts/report_extras.py`: sinh hai bảng ở mục 1.4 và danh sách ở mục 7 từ `table.csv`. Script viết sau khi đã thấy kết quả E1 và chỉ đọc lại số đã có.
- **Quy ước trình bày:**
  - Báo cáo chỉ trình bày số, không kết luận phương pháp nào tốt hơn (CLAUDE.md §4).
  - Câu "khác biệt có ý nghĩa" chỉ dùng khi p Holm < 0,05 (P4-D11).
  - Mọi số là trung bình 5 seed. Khoảng trong ngoặc vuông là CI 95% bootstrap theo cụm task (P4-D10), trừ khi ghi khác.

## 1. Các run, nguồn gốc và tự kiểm

### 1.1. Các run

Mọi run chạy ngày 2026-10-22 trên laptop i5-8300H, 16 GB RAM. Mọi run có `code_dirty: false` cả lúc bắt đầu lẫn lúc kết thúc. Commit ghi lúc kết thúc trùng commit lúc bắt đầu.

| Bước | Run | Commit code | Thời gian |
|---|---|---|---|
| T1 — tune 6 biến thể M1 | `results/p4-ablate-tune/20261022-134500_seed0` | `69a5f11` | 13:13:41–13:45:00 |
| T2 — dự đoán 6 biến thể | `results/p4-ablate-final/20261022-135006_seed0` | `c359d68` | 13:45:52–13:50:07 |
| T3 — RQ3 | `results/p4-rq3/20261022-140716_seed0` | `f838dfa` | 13:51:12–14:07:17 |
| E1 — đánh giá trên fold test | `results/p4-eval/20261022-201757_seed0` | `640e55b` | 20:13:27–20:18:01 |
| E2 — độ trễ | `results/p4-latency/20261022-202514_seed0` | `017f62b` | 20:19:20–20:25:14 |

E1 dùng thêm dự đoán của P3 trong `results/p3-final/20261022-003359_seed0`, commit `0940957`.

### 1.2. Mốc đóng băng (kiểm trước E1)

- Amendment 2 commit lúc 10:45:54 (`b54617c`) và chốt lúc 10:47:37 (`a53163a`), trước khi T1 bắt đầu.
- Trước E1 chưa có `results/p4-eval/`.
- Diff của `qcd/` từ `69a5f11` (commit của T1) tới HEAD, trừ `p4_eval.py` và `metrics.py`, là rỗng. Vậy code train không đổi sau T1.
- `input_commits` trong `params.json` của E1:
  - diff của `qcd/` từ commit của T2 và của T3 tới commit của E1 đều rỗng;
  - diff từ commit của P3 gồm dòng tên cột của `m1_fit` trong `qcd/models.py` (Task 1) và ba file mới: `metrics.py`, `p4.py`, `p4_eval.py`.

### 1.3. Thay đổi code sau code review và sau E1 (P4-10)

**Sau code review, trước T1.** Code review độc lập không tìm ra lỗi Critical. Mọi sửa đổi nằm trong commit `69a5f11`.
- `qcd/p4_eval.py`:
  - ghi số ô h = 0 theo phương pháp (P4-D15);
  - in cảnh báo A20 sau khi ghi xong run (P4-D14);
  - thêm số đếm run có a = T (amendment 2 E3.1);
  - ghi phiên bản scipy, psutil, ruff (CLAUDE.md §3).
- `render_report.py`: thêm giá trị từng seed (P4-D10).
- Test đối chiếu thô theo design §9.
- `design.md`: sửa câu chữ P4-D15 (cách đọc `table.csv`) cho khớp code.
- Plan thực thi: phép kiểm mốc đóng băng chỉ khóa code train, không khóa `p4_eval.py` và `metrics.py`.

Từ T1 tới hết E2, `qcd/` không đổi.

**Sau E1.** Review vòng 3 của báo cáo phát hiện `render_report.py` không đưa giá trị từng seed của section `rq3a` (Bảng 5) và `oracle` (Bảng 6) vào tài liệu. Đây là chỗ lệch P4-D10, tức một lỗi code theo amendment 2 E9.1; user xác nhận cách xếp loại này (#19).
- Bản sửa (commit `3ae69f9`) chỉ thêm hai section này vào phụ lục, có test đi kèm.
- `table.csv` của E1 đã có các giá trị này, nên không chạy lại E1. Số trong mọi bảng không đổi.

### 1.4. Tự kiểm và các số đếm của E1

- **Ngưỡng tính lại:** 1.400 ô của P3 và 1.200 ô của T2 trùng tuyệt đối với `table.csv` của hai run đó (`mismatch` = 0). Kiểm sha256 của file dự đoán cũng đạt; nếu lệch, run đã dừng (P4-D15).
- **n khả thi của RQ3:** khớp danh sách đã chốt.
  - OpenHands {20, 50, 100};
  - SWE-agent {20};
  - Terminus2 {20};
  - mini-SWE-agent {20, 50}.
- **Run lỗi:** 0 ở mọi phương pháp × quần thể (S, F⁺, F⁰). Số đếm tính theo run × seed, theo quy ước của P3.
- **h = +∞:** mỗi phương pháp có 15/200 ô, đều ở SWE-agent, α = 0,05, outer 0–2, × 5 seed. Ở các fold này không phương pháp nào báo động.
  - Mẫu này giống P3 (105/1.400 ô) và do thiếu task hiệu chỉnh (#13.2).
  - Ngưỡng của RQ3 (7.200 ô) và ngưỡng oracle (1.400 ô) không có ô +∞.
  - Không có ô h = 0.
- **Cờ A20 (P4-D14):**
  - tỷ lệ báo sớm / (báo sớm + phát hiện) của M1 ở α = 0,1 là 0,193, không vượt 0,5, nên `a20_flag: false`;
  - A3 (bỏ kênh bám yêu cầu) được đặt cạnh M1 theo P4-D14. Tỷ lệ báo sớm trên run F⁺, phạm vi gộp (độ nhạy 9, phụ lục `metric`) là M1 0,066 [0,049; 0,084] và A3 0,062 [0,046; 0,079] ở α = 0,1; M1 0,030 [0,019; 0,043] và A3 0,027 [0,017; 0,040] ở α = 0,05. Tỷ lệ phát hiện và PFA của A3 nằm ở Bảng 4.
- **Cờ PFA (P4-D18).** Danh sách cờ xét mọi phương pháp và biến thể trong section `metric`, ở 4 scaffold và hai mức α. Không ô nào có cận dưới CI của PFA theo trọng số task > α.
  - CI này có điều kiện theo 5 tập hiệu chỉnh cố định. Vì vậy việc không có cờ không phải là kiểm định đảm bảo biên, cũng không phải kiểm định A6.
  - Ở Bảng 3, 9/56 ô (M1, M2, B0–B4 × 4 scaffold × 2 mức α) có PFA điểm > α, nhưng cận dưới CI ≤ α (bảng dưới).
  - Kỳ vọng tham chiếu 1 − r/(n+1) (dòng cuối Bảng 3; P4-D18) nằm trong khoảng 0,069–0,093 ở α = 0,1 và 0,017–0,044 ở α = 0,05. Ở cả hai mức, giá trị thấp nhất là của SWE-agent, nhưng vì hai lý do khác nhau:
    - α = 0,1: ngưỡng hữu hạn ở cả 5 fold. Ngưỡng conformal rời rạc khi n nhỏ (15–23 task hiệu chỉnh), nên 1 − r/(n+1) < α;
    - α = 0,05: 3/5 fold có h = +∞, kỳ vọng ở các fold này bằng 0.

| Phương pháp | Scaffold | α | PFA theo trọng số task [CI] |
|---|---|---|---|
| B2 | OpenHands | 0,05 | 0,054 [0,035; 0,076] |
| B3 | Terminus2 | 0,05 | 0,057 [0,022; 0,098] |
| M1 | Terminus2 | 0,05 | 0,056 [0,024; 0,093] |
| B0 | mini-SWE-agent | 0,05 | 0,067 [0,038; 0,098] |
| M2 | mini-SWE-agent | 0,05 | 0,070 [0,042; 0,102] |
| B1 | OpenHands | 0,1 | 0,103 [0,079; 0,129] |
| B2 | OpenHands | 0,1 | 0,103 [0,076; 0,133] |
| B0 | Terminus2 | 0,1 | 0,118 [0,070; 0,169] |
| M2 | mini-SWE-agent | 0,1 | 0,107 [0,071; 0,147] |

- **10 ô baseline của #17**, đặt cạnh PFA trên fold test. Ở P3, các ô này có PFA điểm > α trên nửa đo của fold hiệu chỉnh, ở seed 0.
  - Cột P3 là PFA theo trọng số task trên nửa đo, ngưỡng hiệu chỉnh trên nửa kia, kèm CI bootstrap theo cụm task của riêng seed 0 (amendment 1, điểm dừng (i)).
  - Theo E1.8 của amendment 1, CI này không phản ánh độ biến thiên của nửa hiệu chỉnh, và hai nửa cố định qua các seed.
  - Hai cột E1 tính trên fold test như Bảng 3.

| Phương pháp | Scaffold | α | P3, nửa hiệu chỉnh, seed 0: PFA [CI] | E1, fold test: PFA theo trọng số task, trung bình ± sd [CI] | E1, seed 0 |
|---|---|---|---|---|---|
| B0 | Terminus2 | 0,1 | 0,140 [0,062; 0,230] | 0,118 ± 0,006 [0,070; 0,169] | 0,125 |
| B1 | SWE-agent | 0,1 | 0,111 [0,000; 0,259] | 0,077 ± 0,014 [0,045; 0,113] | 0,064 |
| B1 | Terminus2 | 0,1 | 0,123 [0,057; 0,201] | 0,083 ± 0,023 [0,056; 0,113] | 0,082 |
| B1 | mini-SWE-agent | 0,05 | 0,059 [0,020; 0,108] | 0,033 ± 0,006 [0,013; 0,057] | 0,041 |
| B1 | mini-SWE-agent | 0,1 | 0,131 [0,069; 0,199] | 0,083 ± 0,014 [0,053; 0,117] | 0,065 |
| B2 | SWE-agent | 0,1 | 0,111 [0,000; 0,259] | 0,053 ± 0,000 [0,011; 0,106] | 0,053 |
| B2 | mini-SWE-agent | 0,05 | 0,061 [0,020; 0,110] | 0,028 ± 0,002 [0,009; 0,051] | 0,029 |
| B2 | mini-SWE-agent | 0,1 | 0,120 [0,061; 0,189] | 0,083 ± 0,006 [0,050; 0,119] | 0,087 |
| B3 | mini-SWE-agent | 0,05 | 0,071 [0,027; 0,127] | 0,033 ± 0,002 [0,011; 0,058] | 0,032 |
| B4 | Terminus2 | 0,1 | 0,101 [0,036; 0,178] | 0,071 ± 0,005 [0,034; 0,114] | 0,069 |

Nguồn: section `stop_i` của `results/p3-final/20261022-003359_seed0/table.csv` và section `metric` của E1. Ô B1 / mini-SWE-agent / α = 0,1 kích hoạt điểm dừng (i) ở seed 1 và 2 của P3 (#17). Trên fold test, giá trị từng seed của ô này là 0,065; 0,105; 0,086; 0,082; 0,077.

## 2. RQ2 — M1 so với baseline (Bảng 1, 2, 3)

- **Bảng 1:** sáu metric ở phạm vi gộp, hai mức α. Phạm vi gộp có 1.214 run S (502 task) và 1.012 run F⁺ (271 task).
  - M2 và B1′ chỉ mô tả, không thuộc họ kiểm định.
  - B1′ là StuckDetector nguyên bản, không có ngưỡng. Vì vậy số của B1′ giống nhau ở hai mức α: PFA theo run 0,007, phát hiện 0,037.
- **Bảng 2, họ RQ2.** Δ là hiệu tỷ lệ phát hiện M1 − baseline trên run F⁺ (P4-D11). Δ dương ở mọi so sánh của họ này.
  - **α = 0,1 (họ chính, Phần B §6):**
    - khác biệt có ý nghĩa với B1 (Δ = 0,163 [0,131; 0,196], p Holm = 0,00005), B2 (Δ = 0,089 [0,046; 0,130], p Holm = 0,00020) và B3 (Δ = 0,049 [0,017; 0,081], p Holm = 0,00984);
    - B0: Δ = 0,030 [−0,003; 0,062], p Holm = 0,08998;
    - B4: Δ = 0,039 [0,001; 0,075], p Holm = 0,08998.
  - **α = 0,05:**
    - khác biệt có ý nghĩa với B1 (p Holm = 0,00005), B2 (0,00066), B3 (0,00028) và B4 (0,00210);
    - B0: Δ = 0,020 [−0,009; 0,050], p Holm = 0,18996.
  - p chưa hiệu chỉnh của mọi so sánh nằm ở Bảng 2.
  - **CI của Δ và p Holm là hai thủ tục khác nhau.** CI của Δ là bootstrap percentile cho từng so sánh, không hiệu chỉnh bội. Vì vậy CI không chứa 0 không đồng nghĩa với p Holm < 0,05. Ví dụ: B4 ở α = 0,1 có CI không chứa 0 nhưng p Holm = 0,08998.
- **Bảng 3:** PFA theo trọng số task và tỷ lệ phát hiện theo từng scaffold, chỉ mô tả.
  - SWE-agent chỉ có 15 run F⁺ (15 task), nên mỗi run F⁺ ứng với 0,067 tỷ lệ phát hiện.

## 3. RQ1 — ablation (Bảng 2, 4)

- A1 được kiểm định trên G3 (674 run F⁺, 231 task); A2, A3, A4 trên mọi run F⁺.
- **Họ RQ1, α = 0,1:** không so sánh nào có p Holm < 0,05. p Holm của A1, A2, A3, A4 lần lượt là 1,00000; 1,00000; 1,00000; 0,35700.
- **Họ RQ1, α = 0,05:**
  - khác biệt có ý nghĩa với A4 (Δ = 0,033 [0,012; 0,054], p Holm = 0,01128);
  - A1, A2, A3 có CI của Δ không chứa 0 nhưng p Holm ≥ 0,05: A1 0,05684; A2 0,05049; A3 0,05684 (xem mục 2 về hai thủ tục).
- **Biến thể mô tả** (không kiểm định): A1e (bỏ A-edit), A1t (bỏ A-test), M1k (thêm chỉ số bước k, độ nhạy 8). Các ô mà biến thể có tỷ lệ phát hiện cao hơn hoặc PFA thấp hơn M1 được liệt kê ở mục 7.

## 4. RQ3 — chuyển scaffold (Bảng 5, 5b)

- **Cách (a), ngưỡng từ scaffold nguồn.** Cách này không có đảm bảo PFA trên scaffold đích.
  - Các ô có cận dưới CI của PFA > α là số mô tả. Chúng không thuộc danh sách cờ P4-D18, vì danh sách này chỉ xét section `metric` (mục 1.4), không xét RQ3.
  - Terminus2 là đích: PFA theo trọng số task 0,319 [0,254; 0,387] ở α = 0,1 và 0,218 [0,161; 0,278] ở α = 0,05.
  - mini-SWE-agent là đích, α = 0,1: 0,146 [0,106; 0,188].
  - OpenHands là đích: PFA 0,012 (α = 0,1) và 0,000 (α = 0,05); tỷ lệ phát hiện 0,088 và 0,058.
  - Giá trị từng seed nằm ở section `rq3a` của phụ lục.
- **Cách (b), ngưỡng từ n task đích.** Số liệu là trung bình ± độ lệch chuẩn qua 100 cặp (seed, lần rút).
  - PFA nằm trong khoảng 0,072–0,097 ở α = 0,1 và 0,031–0,051 ở α = 0,05.
- **Cách đọc:** model RQ3 train trên ít dữ liệu hơn M1 chính (mục 9). Phép so sạch là giữa (a) và (b) trên cùng scaffold đích, không phải giữa RQ3 và Bảng 1.

## 5. Phát hiện ở PFA khớp nhau (Bảng 6, chỉ mô tả)

- Ngưỡng oracle đặt trên run S của chính fold test (P4-D19). Vì vậy ngưỡng này không có đảm bảo nào và không triển khai được.
- Bảng này chỉ dùng để tách phần chênh lệch tỷ lệ phát hiện do chênh lệch PFA. Không có CI và không có kiểm định.
- PFA đạt được ghi cạnh tỷ lệ phát hiện, và vẫn khác nhau giữa các phương pháp. Ngưỡng oracle là ngưỡng nhỏ nhất có PFA ≤ β, mà PFA chỉ nhận giá trị rời rạc. Vì vậy PFA đạt được thường thấp hơn β, mỗi phương pháp một mức. Ví dụ: ở β = 0,1, gộp, PFA đạt được nằm trong khoảng 0,074–0,088.
- Ở SWE-agent, PFA đi theo bậc khoảng 0,05, vì mỗi fold test chỉ có khoảng 15–23 task S (P4-D19).
- Giá trị từng seed nằm ở section `oracle` của phụ lục.

## 6. Định vị và F1 theo README (Bảng 7; phụ lục `f1`)

- Định vị chỉ tính trên các run mà phương pháp đó phát hiện, nên mẫu số khác nhau giữa các phương pháp.
- F1 theo README tính trên 913 run `verified` (545 task). Giá trị nằm trong khoảng 0,001–0,004 ở cả 4 phương pháp (M1, M2, B2, B3) và cả hai mức α.
  - Hai trần không phụ thuộc phương pháp: 0,406 (tỷ lệ run có G khác rỗng) và 0,229 (trần chặt khi P có một phần tử).
  - Không đặt các số này cạnh số đã công bố (`llm-reference.md`, #13.4).

## 7. Các ô có số của phương pháp khác thuận chiều hơn M1 (CLAUDE.md §3)

**Phạm vi của danh sách.** Danh sách gồm các ô mà phương pháp khác có điểm ước lượng (làm tròn 3 chữ số) thuận chiều hơn M1:
- cao hơn: tỷ lệ phát hiện, phát hiện-trong-d (d ∈ {0, 1, 3, 5, 10}), các metric định vị;
- thấp hơn: PFA theo run, PFA theo trọng số task, PFA trên S0, báo sớm, bỏ lỡ, trung vị và trung bình EDD;
- EDD ghép cặp M1 − baseline > 0, tức M1 báo muộn hơn trên các run cả hai cùng phát hiện.

Danh sách xét:
- mọi metric trên ở phạm vi gộp;
- tỷ lệ phát hiện và PFA theo trọng số task theo scaffold (Bảng 3), cho biến thể RQ1 (Bảng 4) và ở PFA khớp nhau (Bảng 6);
- EDD ghép cặp ở mọi phạm vi có trong E1.

Không xét:
- các metric không có chiều thuận rõ ràng: IQR của EDD, T − a, a = T, tỷ lệ báo động trên F⁰;
- các phạm vi SWE, TB, `verified`;
- các phân tích độ nhạy. Các số này có đủ trong phụ lục.

Tiêu chí của danh sách được chọn sau khi đã thấy kết quả E1. User xác nhận đây là phần trình bày, không phải phân tích mới theo E9.2 (#19). Danh sách sinh bằng `scripts/report_extras.py`. Ngoài các so sánh ở Bảng 2, các chênh lệch này chưa qua kiểm định.

**Phạm vi gộp** (Bảng 1, Bảng 7 và phụ lục `metric`):
- α = 0,1:
  - detect_within_0: M1 0,002; M2 0,004; B0 0,004; B2 0,007; B3 0,004; B4 0,004;
  - detect_within_1: M1 0,004; M2 0,009; B0 0,009; B2 0,010; B3 0,008; B4 0,009;
  - detect_within_3: M1 0,014; M2 0,019; B0 0,017; B1 0,020; B2 0,020; B3 0,018; B4 0,015;
  - detect_within_5: M1 0,027; M2 0,029; B1 0,029; B2 0,039;
  - detect_within_10: M1 0,088; M2 0,090;
  - loc_in_G: M1 0,378; M2 0,387;
  - loc_within_0: M1 0,129; M2 0,164; B2 0,244;
  - loc_within_1: M1 0,237; M2 0,278; B2 0,322;
  - loc_within_3: M1 0,411; M2 0,436; B2 0,474;
  - pfa_run: M1 0,089; B0 0,087; B1 0,087; B1′ 0,007;
  - pfa_task: M1 0,072; B1′ 0,010;
  - pfa_s0: M1 0,067; M2 0,065; B0 0,066; B3 0,065; B1′ 0,002;
  - premature: M1 0,066; M2 0,062; B3 0,057; B1′ 0,003;
  - edd_median: M1 15,0; B1 13,9; B2 13,1;
  - edd_mean: M1 23,6; M2 22,0; B2 21,7.
- α = 0,05:
  - detect_within_0: M1 0,002; B2 0,004;
  - detect_within_3: M1 0,008; B2 0,012;
  - detect_within_5: M1 0,013; M2 0,016; B2 0,017;
  - loc_in_G: M1 0,332; M2 0,359;
  - loc_within_0: M1 0,120; M2 0,164; B2 0,177;
  - loc_within_1: M1 0,207; M2 0,281; B2 0,249;
  - loc_within_3: M1 0,358; M2 0,440; B2 0,402;
  - pfa_run: M1 0,043; B1 0,032; B2 0,042; B4 0,042; B1′ 0,007;
  - pfa_task: M1 0,035; B2 0,034; B3 0,034; B4 0,030; B1′ 0,010;
  - pfa_s0: M1 0,034; M2 0,031; B0 0,027; B1 0,025; B2 0,026; B3 0,032; B1′ 0,002;
  - premature: M1 0,030; M2 0,029; B1 0,029; B1′ 0,003;
  - edd_median: M1 21,5; M2 19,4; B2 19,5;
  - edd_mean: M1 33,0; M2 28,9; B2 29,3.

**Theo scaffold** (Bảng 3):
- α = 0,1:
  - OpenHands, detect: M1 0,334; B0 0,335; B3 0,345;
  - OpenHands, pfa_task: M1 0,093; M2 0,086; B0 0,090; B3 0,087; B1′ 0,001;
  - SWE-agent, detect: M1 0,067; M2 0,200; B0 0,133; B1 0,187; B3 0,267;
  - SWE-agent, pfa_task: M1 0,066; B2 0,053; B3 0,051; B4 0,053; B1′ 0,000;
  - Terminus2, detect: M1 0,215; B0 0,224; B3 0,226;
  - Terminus2, pfa_task: M1 0,071; M2 0,056; B1′ 0,008;
  - mini-SWE-agent, detect: M1 0,272; M2 0,305;
  - mini-SWE-agent, pfa_task: M1 0,084; B0 0,081; B1 0,083; B2 0,083; B1′ 0,027.
- α = 0,05:
  - OpenHands, pfa_task: M1 0,041; B4 0,039; B1′ 0,001;
  - SWE-agent, detect: M1 0,067; M2 0,133; B0 0,200; B1 0,093; B3 0,200;
  - SWE-agent, pfa_task: M1 0,038; M2 0,021; B0 0,021; B1 0,028; B2 0,011; B3 0,000; B4 0,011; B1′ 0,000;
  - Terminus2, pfa_task: M1 0,056; M2 0,038; B0 0,045; B1 0,028; B2 0,037; B4 0,048; B1′ 0,008;
  - mini-SWE-agent, detect: M1 0,131; M2 0,166;
  - mini-SWE-agent, pfa_task: M1 0,044; B1 0,033; B2 0,028; B3 0,033; B4 0,031; B1′ 0,027.

**RQ1** (Bảng 4):
- α = 0,1:
  - gộp, detect: M1 0,276; A1 0,277; A1e 0,286; A1t 0,283; M1k 0,329;
  - gộp, pfa_task: M1 0,072; A1 0,061; A3 0,066; A4 0,065; A1e 0,065; A1t 0,059; M1k 0,070;
  - G3, detect: M1 0,278; A2 0,283; M1k 0,334;
  - G3, pfa_task: M1 0,073; A1 0,060; A3 0,066; A4 0,066; A1e 0,066; A1t 0,060.
- α = 0,05:
  - gộp, detect: M1 0,191; A1t 0,198; M1k 0,220;
  - gộp, pfa_task: M1 0,035; A1 0,024; A2 0,029; A3 0,033; A4 0,030; A1e 0,026; A1t 0,026; M1k 0,027;
  - G3, detect: M1 0,221; M1k 0,243;
  - G3, pfa_task: M1 0,037; A1 0,023; A2 0,035; A3 0,035; A4 0,032; A1e 0,027; A1t 0,028; M1k 0,028.

**PFA khớp nhau** (Bảng 6), tỷ lệ phát hiện:
- β = 0,1:
  - OpenHands: M1 0,341; B3 0,373;
  - SWE-agent: M1 0,080; M2 0,133; B0 0,200; B1 0,280; B3 0,307; B4 0,133.
- β = 0,05:
  - gộp: M1 0,212; M2 0,214;
  - SWE-agent: M1 0,067; B0 0,133; B1 0,173; B3 0,267;
  - Terminus2: M1 0,193; B3 0,197;
  - mini-SWE-agent: M1 0,137; M2 0,225; B0 0,157; B4 0,183.

**EDD ghép cặp** (section `edd_paired`; M1 − baseline > 0, trung bình ± sd qua seed):
- α = 0,1:
  - gộp: M1 − B2 0,9 ± 0,2;
  - Terminus2: M1 − B1 12,7 ± 15,7; M1 − B2 11,0 ± 2,5;
  - mini-SWE-agent: M1 − B1 8,3 ± 1,0; M1 − B2 1,3 ± 0,4.
- α = 0,05:
  - Terminus2: M1 − B2 9,5 ± 5,8;
  - mini-SWE-agent: M1 − B1 16,0 ± 0,0.

## 8. Độ trễ của M1 (Bảng 8)

- **Phép đo:** phát lại 2.765 run (119.225 step) bằng M1 seed 0 của outer fold chứa run (P4-D16).
- **Tự kiểm:**
  - W_k phát lại khớp thống kê của P3, sai số lớn nhất 0,0;
  - ruff không trả None lần nào (`ruff_none` = 0).
- **Tổng ba thao tác, gộp:** p50 1,06 ms; p95 21,88 ms; p99 40,95 ms mỗi step.
  - p95 và p99 của phần tính feature (20,90 ms; 39,85 ms) gần bằng p95 và p99 của tổng.
  - Phần chấm điểm có p99 2,48 ms.
- **Tải CPU:** 23,6% lúc bắt đầu, 5,4% lúc kết thúc.
  - Đây là `psutil.cpu_percent(interval=1)` trên toàn hệ thống. Số lúc bắt đầu đo sau khi script đã nạp dữ liệu, ngay trước vòng phát lại.
- **Ghi chú trong `params.json`, nguyên văn:** "User xác nhận 2026-10-22 ~20:14: chạy E2 ngay sau E1, không chạy việc nặng khác trong lúc đo. Lúc bắt đầu E2: Docker Desktop/vmmem đã tắt, VS Code mở, RAM trống 5,74 GB, CPU tải 3%."
  - Số 3% trong ghi chú đo ngay trước khi chạy, bằng `Win32_Processor.LoadPercentage`.
  - Hai số CPU khác nhau vì khác thời điểm và khác cách đo.
- **Phạm vi:** chỉ đo M1, không đo baseline. Phép đo không phủ adapter đọc payload hay hook; các phần đó thuộc P5.

## 9. Giới hạn

Các mục từ design §11, cộng các mục do review vòng 3 nêu.

- **Endpoint chính không phạt độ trễ.** Tỷ lệ phát hiện tính mọi báo động ở a ≥ τ cho tới T. Độ trễ được báo riêng: EDD ở Bảng 1, phát hiện-trong-d ở phụ lục `metric`.
  - Mọi phương pháp hiếm khi báo trong vòng 3 step sau τ. Ở α = 0,1, tỷ lệ phát hiện trong 3 step là 0,014–0,020 với M1, M2, B0–B4.
  - Ở α = 0,1 và d ∈ {0, 1, 3}, tỷ lệ của M1 thấp hơn của hầu hết các phương pháp này (mục 7).
- **Kiểm định có điều kiện.** p của kiểm định hoán vị và CI của Δ chỉ phản ánh biến thiên do lấy mẫu task test. Chúng có điều kiện theo 5 outer fold cố định, các model đã train và các tập hiệu chỉnh.
- **RQ3:**
  - Lưới n bị cắt: không scaffold nào đủ task cho n = 200 hoặc 500; Terminus2 và SWE-agent chỉ có n = 20.
  - Tỷ lệ phát hiện khi SWE-agent là scaffold đích chỉ có ý nghĩa mô tả, vì chỉ có 15 run F⁺.
  - Model RQ3 train trên 2 fold của 3 scaffold, còn M1 chính train trên 3 fold của 4 scaffold. Chênh lệch giữa RQ3 và kết quả chính vì vậy lẫn giữa "chuyển scaffold" và "ít dữ liệu train".
- **SWE-agent ở α = 0,05:**
  - h = +∞ ở outer 0–2 cho mọi phương pháp (mục 1.4);
  - báo động chỉ có thể xảy ra ở outer 3 và 4, còn mẫu số gồm 15 run F⁺ của cả 5 fold.
- **A4** khác M1 ở cả phần cộng dồn lẫn phần chặn ±c. Vì vậy hiệu M1 − A4 không tách riêng được phần cộng dồn.
- **Độ lệch chuẩn theo seed:**
  - M1 ở outer 1 và 2 cho cùng một model qua 5 seed, nên ở hai outer này sd theo seed chỉ đến từ hiệu chỉnh (rút run, U);
  - điều tương tự đúng với M2, B0, B1, B2, B4 ở mọi outer, và có thể đúng với biến thể và RQ3 tùy cấu hình được chọn.
  - Một ô có sd = 0,000 có thể do một trong ba lý do:
    - model và ngưỡng như nhau qua seed;
    - metric thô: tỷ lệ phát hiện của M1 ở SWE-agent là 1/15 ở mọi seed;
    - phương pháp không có thành phần ngẫu nhiên (B1′).
- **PFA:**
  - Clopper–Pearson (section `cp`) coi các run là độc lập, nên chỉ có ý nghĩa danh nghĩa.
  - Đảm bảo PFA là đảm bảo biên theo scaffold. CI ở đây có điều kiện theo 5 tập hiệu chỉnh cố định, nên không kiểm định được đảm bảo biên hay A6.
  - 10 ô của #17 được đặt cạnh PFA trên fold test ở mục 1.4.
- **Điểm vận hành:**
  - Endpoint chính so tỷ lệ phát hiện ở cùng α danh nghĩa, trong khi PFA thực đạt khác nhau giữa các phương pháp (Bảng 1, 3).
  - Bảng 6 dùng ngưỡng oracle trên chính fold test, nên chỉ mô tả. PFA đạt được ở Bảng 6 cũng chưa bằng nhau hoàn toàn (mục 5).
- **FaaP** (section `faap` của phụ lục):
  - chỉ số step chỉ được kiểm nội dung ở OpenHands;
  - FaaP chỉ có phần TB;
  - nhãn FaaP không có license, nên chỉ dùng để đánh giá, và `table.csv` chỉ ghi số tổng hợp.
- **Độ trễ:**
  - chỉ đo M1, trên một laptop, bằng cách phát lại;
  - không có số tài nguyên của baseline, nên phần đánh đổi giữa độ chính xác và tài nguyên chỉ có số của M1.
- **F1 theo README** có trần thấp (mục 6), và P chỉ có một bước.
- **B4** là bản cài lại, lệch số công bố (#15).

## 10. Kết quả review 3 vòng (CLAUDE.md §6)

### Vòng 1 — Đúng/sai, có bằng chứng

Script `scripts/check_report.py` đối chiếu báo cáo với dữ liệu nguồn.

1. **Số liệu khớp nguồn.**
   - 233/233 số thập phân trong báo cáo có trong `bang-chinh.md`, `phu-luc.md`, `params.json` của E1 và E2, hoặc section `stop_i` của P3.
   - Các khẳng định có cấu trúc được tính lại từ `table.csv`:
     - Δ, CI và p Holm của Bảng 2;
     - 8 so sánh có p Holm < 0,05;
     - số của RQ3 (a) và khoảng của (b);
     - độ trễ;
     - các số đếm run và task;
     - các khoảng ở mục 1.4, 5, 6 và 9.
   - Hai bảng ở mục 1.4 và 233 cặp (phương pháp, số) ở mục 7 trùng output của `report_extras.py` theo cả hai chiều.
2. **Trích dẫn:** báo cáo không trích bài nào ngoài `llm-reference.md`, và mọi citation ở đó ghi "chưa xác minh".
   - Số FaaP đối chiếu với `docs/oracle_VARIANTS.md` trong bản repo tải về (`ea0a3af`).
   - Số CodeTracer lấy từ `research-notes.md` §3.
3. **Logic và overclaim:**
   - không câu nào kết luận phương pháp nào tốt hơn;
   - "khác biệt có ý nghĩa" chỉ dùng ở 8 so sánh có p Holm < 0,05.
4. **Nguồn số liệu:** mọi số lấy từ run thật (E1, E2, P3), không có số minh họa.

### Vòng 2 — Thẩm định thiết kế

1. **Cách tiếp cận:**
   - Báo cáo đọc lại các bảng đã chốt trước E1 (design §4.7).
   - Phần thêm sau E1 (mục 7, hai bảng ở mục 1.4) chỉ đọc lại số đã có, không thêm metric. Tiêu chí của mục 7 được ghi rõ là chọn sau E1.
2. **Tiêu chí P4-10:**
   - bảng sinh bằng script ✓;
   - bảng LLM có cột thiết lập và lý do không so trực tiếp ✓;
   - thay đổi `qcd/` sau code review được liệt kê ✓;
   - review 3 vòng ✓;
   - user duyệt ngày 2026-10-22 (#20) ✓.
3. **Phương pháp luận:**
   - không đổi metric sau khi thấy số;
   - phân tích PFA khớp nhau ghi rõ là chỉ mô tả;
   - RQ3 ghi rõ phép so sạch là (a) với (b).
   - Bản sửa `render_report.py` sau E1 xử lý như lỗi code theo E9.1 (mục 1.3). Bản sửa không đổi số nào. User xác nhận cách xếp loại này và không cần amendment 3 (#19).
4. **Nhất quán với các quyết định:**
   - #13.4 (CodeTracer);
   - #15 (B4);
   - #17 (10 ô baseline);
   - #18 (thiết kế P4, amendment 2).

### Vòng 3 — Phản biện (subagent, context sạch)

Kết quả: 0 Critical, 5 Important, 8 Minor. Reviewer tự đối chiếu khoảng 25 số và không thấy ô nào lệch. Mọi điểm đã được sửa.

- **Important:**
  1. Mục 7 thiếu PFA, phát hiện-trong-d, EDD trung bình và EDD ghép cặp, lại không nêu phạm vi. Đã mở rộng mục 7, nêu phạm vi và thời điểm chọn tiêu chí, commit script.
  2. Giải thích kỳ vọng PFA thấp ở SWE-agent sai ở α = 0,1. Đã tách lý do theo từng mức α (mục 1.4).
  3. CI của Δ không chứa 0 trong khi p Holm ≥ 0,05 mà không được giải thích, và p chưa hiệu chỉnh chỉ nêu cho B4. Đã giải thích hai thủ tục (mục 2, 3) và bỏ trích p chưa hiệu chỉnh riêng lẻ.
  4. Thiếu giới hạn về tính có điều kiện của kiểm định. Đã thêm vào mục 9.
  5. `llm-reference.md` ghi monitor của FaaP không định vị bước, trái nguồn. Đã thêm `decisive_step` và tỷ lệ ±2 bước "theo tác giả", kèm lý do không so trực tiếp.
- **Minor:**
  - tham chiếu "mục 8" sai thành "mục 9";
  - phạm vi danh sách cờ PFA;
  - phụ lục thiếu giá trị từng seed của `rq3a` và `oracle` (commit `3ae69f9`);
  - trích đủ ghi chú E2 và giải thích hai số CPU;
  - các nguyên nhân của sd = 0;
  - nêu đủ nội dung của commit `69a5f11`;
  - cách lấy mẫu của FaaP;
  - chú thích CI của P3 trong bảng #17.
- **Câu hỏi khó nhất** của reviewer: "đây có phải phát hiện *nhanh nhất* không?". Endpoint chính không phạt độ trễ, và ở α = 0,1 tỷ lệ phát hiện trong 0–3 step sau τ của M1 thấp hơn hầu hết baseline.
  - Đã nêu ở mục 9, kèm số.
  - Cách diễn giải điểm này trong bài thuộc người viết (CLAUDE.md §4).

### Review toàn nhánh (sau Task 16; subagent, context sạch)

- Kết quả: 0 Critical, 0 Important, 6 Minor.
- Theo reviewer:
  - các số chính của E1 tính lại độc lập từ file dự đoán đều khớp;
  - không thấy lỗi nào làm số trong `table.csv` lệch định nghĩa đã đăng ký, nên không cần chạy lại E1;
  - bản sửa `3ae69f9` đúng là sửa lỗi code và không đổi số nào.
- Một điểm của báo cáo đã sửa: câu "A3 được đặt cạnh M1 ở Bảng 4" không đúng, vì Bảng 4 không có tỷ lệ báo sớm. Mục 1.4 nay nêu thẳng các số đó.
- Các điểm còn lại được ghi để quyết sau, không sửa trong P4:
  - E1 chưa chặn khi sha256 của `runs.parquet` hoặc `code_dirty` của run đầu vào lệch; ở run này đã kiểm tay và khớp;
  - một test cho run S lỗi khi h = +∞;
  - RAM của máy không được ghi trong `env.txt`;
  - một số điểm nhỏ về hiệu năng và tên hàm.

### Giới hạn còn lại

- Các giới hạn ở mục 9.
- Tiêu chí của mục 7 chọn sau khi thấy kết quả. User xác nhận là phần trình bày (#19).
- Bản sửa `render_report.py` sau E1 (mục 1.3). User xác nhận là lỗi code theo E9.1 (#19).
