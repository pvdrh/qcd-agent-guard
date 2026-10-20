# Báo cáo P0 — Thăm dò CodeTraceBench

- **Ngày:** 2026-10-20.
- **Plan:** `plans/2026-10-20-research-plan-codetracebench.md` (duyệt 2026-10-20), mục P0.
- **Pre-registration Phần A:** `preregistration-part-a.md`, commit `1241f2a`. Phần A được commit trước khi chạy phần đếm.
- **Dữ liệu:**
  - CodeTraceBench (Hugging Face `NJU-LINK/CodeTraceBench`), revision `aa213b84ffb6690fc37ca15766d6ca174ec36d4d`, checksum ở `checksums_manifest.sha256`.
  - Nhãn Failure-as-a-Process (FaaP), repo `xz-Sean/cli_trajectory_analysis`, commit `ea0a3af006276c31db3807c48b3ef7b5ac2aa72b` (2026-07-09). Không có license nên chỉ lưu ở `D:/paper_ai_data/faap/ea0a3af/`, không đưa vào repo.
- **Các run** (mọi số trong báo cáo lấy từ đây; script ở `scripts/`):

| Run | Script | Nội dung | Loại |
|---|---|---|---|
| `results/p0-probe/20261020-171655_seed0` | `probe.py` | A1, G1–G4, go/no-go | Đúng định nghĩa Phần A §9 |
| `results/p0-describe/20261020-172654_seed0` | `describe.py` | Thống kê mô tả sau lọc, kích thước fold, phân bố theo model | Mô tả, không đọc artifact |
| `results/p0-diag/20261020-172805_seed0` | `diag_g3g4.py` | Chẩn đoán G3/G4 | **Sau khi thấy kết quả, không thuộc pre-registration**, không đọc nhãn |
| `results/p0-faap/20261020-173059_seed0` | `faap_join.py` | Ghép FaaP (A11), so τ với t_err | Mô tả |
| `results/p0-latency/20261020-164652_seed0` | `latency.py` | Thời gian khởi động Python và ruff (A15) | Đo |

## 1. Tóm tắt

1. **GO.** G1 đạt và A1 đạt ở cả 4 scaffold (ngưỡng: ≥ 2 scaffold).
2. **G2 đạt.** **G3 đạt** ở OpenHands, SWE-agent, Terminus2 và **không đạt** ở mini-SWE-agent. **G4 không đạt** ở mọi scaffold.
3. **Chẩn đoán G4.** G4 thấp một phần do định nghĩa đếm: 52% "step chạy test" là script tự viết (`python test_x.py`), vốn không có dòng tổng kết. Tuy vậy, tính riêng lệnh chạy framework test, tỷ lệ có dòng tổng kết vẫn chỉ 0,44–0,55. Phương án dự phòng A5 (exit code) dùng được cho OpenHands và mini-SWE-agent, gần như không có ở SWE-agent và Terminus2.
4. **Chẩn đoán G3.** Quy tắc đếm của G3 không thấy các lần sửa file `.py` qua script (`python - <<EOF`, `cp`/`mv`, `patch`). Tính thêm các step này thì Terminus2 còn 0,87–0,90, sát ngưỡng 0,90. Ở các scaffold chạy SWE-bench, phần lớn thao tác sửa chỉ cho **một đoạn** code (`str_replace`), không cho toàn văn file.
5. **FaaP ghép được 1.027 run, trong đó 886 dùng được sau lọc Phần A.** FaaP chỉ công bố số tổng của monitor LLM, không có kết quả theo từng trajectory. Vì vậy RQ2 chỉ trích được số của họ "theo tác giả" (dự phòng A11). Nhãn t_err/t_commit/t_surface vẫn dùng được cho phân tích độ nhạy.
6. **Rủi ro mới cho Phần B:**
   - Phần SWE-bench chỉ có 85 run F⁺.
   - 35% run `solved` có bước `incorrect`.
   - SWE-agent có 15–23 run S mỗi fold. Ở α = 0,05, hiệu chỉnh riêng theo scaffold cần ≥ 19, nên 3/5 fold không đủ.
7. **A12 (điều khoản dùng output của model nguồn):** các văn bản không cho kết luận chắc chắn. Đề xuất hoãn quyết định phát hành model đã train tới P5 (mục 7).

## 2. Kết quả theo ngưỡng đã đăng ký

Nguồn: `results/p0-probe/20261020-171655_seed0/table.csv`.

| Điều kiện | Ngưỡng | Kết quả | Đạt |
|---|---|---|---|
| G1, manifest, `step_count` ≥ 5 | \|S\| ≥ 300 và \|F⁺\| ≥ 300 | S = 1.306; F⁺ = 1.307 | Đạt |
| G1 sau lọc aligned (tham khảo) | — | S = 1.148; F⁺ = 1.074 | — |
| A1 OpenHands | ≥ 0,70 | 1.002/1.242 = 0,807 | Đạt |
| A1 SWE-agent | ≥ 0,70 | 122/127 = 0,961 | Đạt |
| A1 Terminus2 | ≥ 0,70 | 914/923 = 0,990 | Đạt |
| A1 mini-SWE-agent | ≥ 0,70 | 768/1.024 = 0,750 | Đạt |
| G2 SWE-bench | ≥ 0,30 | 355/592 = 0,600 | Đạt |
| G2 TerminalBench | ≥ 0,30 | 1.140/2.214 = 0,515 | Đạt |
| G3 OpenHands | ≥ 0,90 | 3.262/3.370 = 0,968 | Đạt |
| G3 SWE-agent | ≥ 0,90 | 435/435 = 1,000 | Đạt |
| G3 Terminus2 | ≥ 0,90 | 3.458/3.760 = 0,920 | Đạt |
| G3 mini-SWE-agent | ≥ 0,90 | 1.426/1.728 = 0,825 | **Không đạt** |
| G4 (toàn bộ) | ≥ 0,80 | 739/3.269 = 0,226 | **Không đạt** |
| G4 theo scaffold | ≥ 0,80 | OpenHands 0,237; SWE-agent 0,299; Terminus2 0,180; mini-SWE-agent 0,232 | **Không đạt** |
| **Go/no-go** | G1 và A1 ở ≥ 2 scaffold | G1 đạt; A1 đạt 4/4 | **GO** |

Ghi chú:
- G2–G4 tính trên mọi run aligned. Mọi run aligned đều có ≥ 5 step, nên quần thể này trùng với quần thể sau lọc của Phần A.
- **Lý do không aligned:**
  - mini-SWE-agent: 197 run không có file trajectory (`agent-logs/` rỗng), 59 run lệch số step.
  - OpenHands: 25 run không có artifact, 215 run lệch số step.
  - Terminus2 và SWE-agent: lần lượt 9 và 5 run lệch số step.
- **Thiên lệch chọn mẫu do lọc aligned:**
  - Tỷ lệ aligned của run `solved` so với run thất bại: OpenHands 0,841 so với 0,779; mini-SWE-agent 0,816 so với 0,716. Lọc aligned loại nhiều run thất bại hơn ở hai scaffold này.
  - Ở mức scaffold × benchmark, mini-SWE-agent/TB chỉ đạt 583/833 = 0,6999. A1 được đăng ký theo scaffold nên không đổi kết luận.
  - Phần A §2 cho phép cải tiến adapter ở P1 để tăng tỷ lệ aligned, với điều kiện không dùng nhãn.

## 3. Thống kê mô tả sau lọc của Phần A

Nguồn: `results/p0-describe/20261020-172654_seed0/table.csv`. Lọc: aligned và `step_count` ≥ 5.

| Scaffold / benchmark | Run (manifest) | Sau lọc | S | F⁺ | F⁰ | S có bước `incorrect` | τ = 1 |
|---|---|---|---|---|---|---|---|
| OpenHands / SWE | 328 | 285 | 205 | 28 | 52 | 37 | 0 |
| OpenHands / TB | 914 | 717 | 260 | 320 | 137 | 87 | 0 |
| SWE-agent / SWE | 127 | 122 | 94 | 15 | 13 | 55 | 0 |
| Terminus2 / TB | 923 | 914 | 306 | 320 | 288 | 52 | 3 |
| mini-SWE-agent / SWE | 191 | 185 | 139 | 42 | 4 | 112 | 0 |
| mini-SWE-agent / TB | 833 | 583 | 144 | 349 | 90 | 55 | 35 |
| **Tổng** | 3.316 | 2.806 | 1.148 | 1.074 | 584 | 398 | 38 |

| Scaffold / benchmark | Số step: trung vị (trung bình; p90) | τ: trung vị | τ / số step: trung vị | Số step từ τ đến hết: trung vị |
|---|---|---|---|---|
| OpenHands / SWE | 33 (33,5; 44,6) | 19 | 0,60 | 13 |
| OpenHands / TB | 37 (50,1; 90,8) | 16 | 0,36 | 26 |
| SWE-agent / SWE | 33 (37,8; 62,0) | 21 | 0,55 | 13 |
| Terminus2 / TB | 40,5 (66,4; 151,7) | 17 | 0,39 | 25 |
| mini-SWE-agent / SWE | 17 (18,2; 29,0) | 11,5 | 0,71 | 6 |
| mini-SWE-agent / TB | 20 (24,1; 41,8) | 7 | 0,33 | 14 |
| **Tổng** | 31 (45,7; 88) | 12 | 0,38 | 17 |

Nhận xét (chỉ mô tả):
- **F⁺ dồn vào TerminalBench:** 989/1.074 run. Phần SWE-bench chỉ có 85 run F⁺, nên các metric phát hiện tách riêng SWE-bench sẽ có khoảng tin cậy rộng.
- **S có bước `incorrect`:** 398/1.148 (35%) trên toàn bộ. Ở SWE-bench tỷ lệ này cao hơn nhiều: mini-SWE-agent 112/139, SWE-agent 55/94. PFA chính đo trên mọi S (Phần A §4), nên sẽ chịu ảnh hưởng của nhóm này. PFA phụ đo trên S0.
- **F⁰ chiếm 584/1.658 run thất bại (35%).** F⁰ không có τ nên bị loại khỏi EDD (Phần A §4).
- **τ = 1:** 38 run, trong đó 35 run thuộc mini-SWE-agent/TB. Phần A giữ các run này và báo cáo riêng.
- **Số step trung bình mỗi run:** 45,7. Plan (§5, chi phí) cần con số này để ước lượng thời gian tính feature.
- **Kích thước fold** (fold theo Phần A §6, không task nào nằm ở hai fold):
  - Gộp mọi scaffold, mỗi fold có 186–277 run S.
  - Tách theo scaffold, số run S nhỏ nhất của một fold: OpenHands 72, Terminus2 44, mini-SWE-agent 47, **SWE-agent 15**. SWE-agent có 17, 17 và 15 run S ở fold 1, 2, 3.
  - Ngưỡng conformal hữu hạn khi n ≥ ⌈(1−α)/α⌉, tức 19 ở α = 0,05 và 9 ở α = 0,1. Nếu hiệu chỉnh riêng theo scaffold, SWE-agent không đặt được ngưỡng α = 0,05 ở 3/5 fold. Cách hiệu chỉnh (gộp hay theo scaffold) sẽ chốt ở Phần B.
- **Tập con `verified` sau lọc:** S 468, F⁺ 211, F⁰ 235.
- **Theo model (sau lọc):**

| Model | S | F⁺ | F⁰ |
|---|---|---|---|
| Anthropic/Claude-Sonnet-4-20250514-Thinking | 174 | 190 | 113 |
| OpenAI/GPT-5 | 505 | 150 | 133 |
| DeepSeek/DeepSeek-V3.2 + DeepSeek/DeepSeekChat | 198 + 4 | 211 + 48 | 147 + 5 |
| Moonshot/Kimi-K2-250905 | 148 | 264 | 97 |
| Qwen/Qwen3-Coder-480B-A35B-Instruct | 119 | 211 | 89 |

## 4. Chẩn đoán G3/G4 (sau khi thấy kết quả, không thuộc pre-registration)

- Mục này **không đổi** kết luận đạt/không đạt ở mục 2. Nó chỉ giải thích nguyên nhân và cung cấp đầu vào cho thiết kế feature ở P2.
- Script không đọc nhãn (`solved`, τ) và dùng đúng chuỗi step của `probe.py`.
- Nguồn: `results/p0-diag/20261020-172805_seed0/` (`table.csv`, ví dụ ở `examples.txt`). Các phân loại dưới đây dựa trên regex nên chỉ là xấp xỉ.

### 4.1 G4 — dòng tổng kết của lệnh chạy test

Phân loại 3.269 step mà `TEST_CMD` coi là chạy test:

| Loại | Số step | Có dòng tổng kết (regex đã đăng ký) | Regex rộng hơn | Có trong step đó hoặc 3 step kế | Có exit code | Tổng kết rộng hoặc exit code |
|---|---|---|---|---|---|---|
| Chạy framework test (pytest, unittest, jest…) | 1.295 | 0,44 | 0,49 | 0,55 | 0,68 | 0,87 |
| Script tự viết (`python …test….py`) | 1.710 | 0,08 | 0,08 | 0,13 | 0,58 | 0,58 |
| Không chạy test: xem file, cài gói, chữ "pytest"/"unittest" chỉ nằm trong heredoc | 264 | — | — | — | — | — |

- "Regex rộng hơn" bắt thêm các dạng mà regex đã đăng ký bỏ sót, ví dụ `1 warning, 1 error in 0.51s`. Với lệnh framework test, phần hụt do regex là 0–0,09 tùy scaffold (0,05 trên toàn bộ).
- Tỷ lệ dòng tổng kết của lệnh framework test theo scaffold:
  - OpenHands/SWE 0,21; OpenHands/TB 0,66; SWE-agent 0,48; Terminus2 0,63; mini-SWE-agent/SWE 0,48; mini-SWE-agent/TB 0,64.
  - Ở OpenHands/SWE, nhiều lệnh pytest không chạy được, ví dụ exit code 127 (không tìm thấy lệnh) hay 2 (lỗi tham số hoặc lỗi thu thập test).
- **Exit code có trong observation** (mọi step chạy lệnh shell):
  - OpenHands/SWE 6.149/6.201 = 0,99; OpenHands/TB 20.673/24.364 = 0,85.
  - mini-SWE-agent/SWE 2.855/3.374 = 0,85; mini-SWE-agent/TB 12.336/14.040 = 0,88.
  - **SWE-agent 11/2.803 = 0,004; Terminus2 168/56.311 = 0,003.**
- **Kết luận:**
  - G4 không đạt không chỉ do cách đếm.
  - Kết quả test (dòng tổng kết hoặc exit code) có cho 0,92–0,99 lệnh framework test ở OpenHands và mini-SWE-agent, nhưng chỉ khoảng 0,57–0,63 ở SWE-agent và Terminus2.
  - Dự phòng A5 ("dựa vào exit code") chỉ áp dụng được cho 2 scaffold.

### 4.2 G3 — thao tác sửa file `.py`

**Loại thao tác** trong 9.293 thao tác G3 đếm:

| Loại | Số | Tỷ lệ |
|---|---|---|
| Toàn văn file (`create`, `cat > f <<EOF`, `echo > f`) | 4.741 | 51,0% |
| Đoạn code: tool `str_replace`/`insert`/sửa theo khoảng dòng của OpenHands | 2.608 | 28,1% |
| Đoạn code: ghi nối `>>` | 1.255 | 13,5% |
| Không tái dựng được: `sed -i` 572, `open(…,'w')` trong `python -c` 65, vim/nano 52 | 689 | 7,4% |

- G3 đã đăng ký tính cả "đoạn code" là tái dựng được.
- Tỷ lệ thao tác cho **toàn văn file:**
  - OpenHands/SWE 5,5%; OpenHands/TB 35,6%; SWE-agent 16,3%;
  - Terminus2 59,4%; mini-SWE-agent/SWE 12,4%; mini-SWE-agent/TB 85,8%.
- Ruff chạy trên một đoạn code thì nhóm luật F (ví dụ tên chưa định nghĩa) dễ báo sai. Đây là vấn đề thiết kế của P2.

**Thao tác sửa mà G3 không thấy** (số step không có thao tác G3 đếm nhưng khớp mẫu):

| Mẫu | Số step | Nơi xuất hiện nhiều nhất |
|---|---|---|
| Script Python ghi file `.py` (`python - <<EOF … open(…,'w')`/`write_text`) | 245 | mini-SWE-agent/SWE 153; Terminus2 71 |
| `cp`/`mv` tạo file `.py` | 174 | Terminus2 120 |
| `patch < …` / `git apply` | 36 | Terminus2 16; mini-SWE-agent/SWE 13 |
| `perl -i` | 5 | — |

- Ở mini-SWE-agent/SWE, số step sửa "ẩn" (170) gấp khoảng 2,6 lần số step sửa G3 đếm được (65).
- **Phân tích độ nhạy G3'** = số thao tác tái dựng được / (số thao tác G3 đếm + số step sửa ẩn). Đây là xấp xỉ vì mỗi step ẩn được tính là 1 thao tác. Hai giá trị: tính cả `cp`/`mv` | không tính `cp`/`mv`.
  - OpenHands: 0,954 | 0,963.
  - SWE-agent: 0,998 | 0,998.
  - **Terminus2: 0,871 | 0,898**, dưới ngưỡng 0,90 ở cả hai cách.
  - mini-SWE-agent: 0,740 | 0,748.
- **Kết luận:**
  - Theo luật đã đăng ký, RQ1 chạy kênh artifact trên OpenHands, SWE-agent và Terminus2.
  - Biên an toàn của Terminus2 mỏng: G3' ở mức 0,87–0,90.
  - Ở OpenHands/SWE-bench và SWE-agent, kênh artifact chủ yếu chỉ có đoạn code.

## 5. Ghép Failure-as-a-Process (A11)

Nguồn: `results/p0-faap/20261020-173059_seed0/table.csv`.

- **Cách ghép:** `case_id` (`task__scaffold__model`) ↔ (`task_name`, `agent`, `model`) phần TerminalBench. Nếu có nhiều trial thì chọn run có `step_count` = `m`.
- **Kết quả ghép:**
  - 1.794 bản ghi FaaP.
  - 516 bản ghi thuộc model không có trong CodeTraceBench (Devstral, Gemini); 245 không có run ứng viên; 6 không phân định được.
  - **Ghép được 1.027 run.** 100% khớp kết quả (FAIL ⇔ `solved` = False). Mọi run có đúng 1 ứng viên đều có `m` = `step_count`.
- **Dùng được sau lọc Phần A: 886 run.** Trong 614 run thất bại:
  - F⁰ có 203 run (33%): OpenHands 30%, Terminus2 44%, mini-SWE-agent 25%. Cả 203 run đều có t_err, nên phân tích độ nhạy cho F⁰ (Phần A §4) làm được.
  - F⁺ có t_err: 411 run.
    - τ = t_err ở 36,7% (OpenHands 22,5%, Terminus2 34,2%, mini-SWE-agent 52,3%); |τ − t_err| ≤ 1 ở 43,6%.
    - τ muộn hơn t_err ở 42,3%, sớm hơn ở 20,9%.
    - τ = t_commit ở 19,5%.
  - Hai bộ nhãn lệch nhau đáng kể. Vì vậy kết quả EDD phụ thuộc định nghĩa τ, và phân tích độ nhạy ở Phần A §3 là cần thiết.
- **Phạm vi dùng:**
  - `results/` của FaaP chỉ có số tổng: `oracle_results*.json` gồm đường PR và điểm vận hành, không có dự đoán theo từng trajectory.
  - Vì vậy **không so được** monitor LLM của FaaP với detector trên cùng tập run. RQ2 chỉ trích số của họ "theo tác giả" và nêu rõ khác tập dữ liệu (dự phòng A11).
- **Nguồn gốc nhãn FaaP chưa rõ:**
  - `docs/CODEBOOK.md` dòng 16: "one LLM annotator per trajectory (independent)".
  - Paper (arXiv 2607.09510 — chưa xác minh, user cần tra): "Claude Opus 4.6 first generates a structured annotation draft … after which two independent human annotators review the complete trajectory … All final reported labels are determined by humans."
  - Chưa xác định được file đã phát hành là bản nháp của LLM hay nhãn người đã chốt. Bản thảo phải ghi rõ điểm này khi dùng nhãn FaaP.
- **License:** repo FaaP không có license (GitHub API trả `license: null`). Chỉ dùng để đánh giá và trích dẫn, không phân phối lại.

## 6. Thời gian chạy (A15)

Nguồn: `results/p0-latency/20261020-164652_seed0`. Máy: i5-8300H, Windows 10, Python 3.10.0, ruff 0.15.12; mỗi lệnh chạy 30 lần sau 1 lần khởi động.

| Lệnh | p50 (ms) | p95 (ms) |
|---|---|---|
| `python -I -c pass` | 68,9 | 115,9 |
| ruff E,F,S trên `json/decoder.py` (356 dòng) | 27,2 | 31,9 |
| ruff E,F,S trên `argparse.py` (2.577 dòng) | 31,4 | 38,6 |

- Riêng khởi động Python và ruff đã tốn khoảng 155 ms ở p95. Ngân sách p95 là 200 ms (DoD-4), nên còn khoảng 45 ms cho tính feature và suy luận.
- Ruff chỉ cần chạy ở step có sửa file `.py`. P5 sẽ đo lại trên plugin thật.

## 7. Điều khoản dữ liệu (A12)

- **Phương pháp:** sub agent tải trang ngày 2026-10-20 và kiểm từng trích dẫn bằng grep; bản lưu ở thư mục tạm của phiên. Mình tự đối chiếu lại 3 trích dẫn đánh dấu ✓; các dòng còn lại theo báo cáo của sub agent [SA].
- **Lưu ý:** đây là tóm tắt nội dung văn bản, **không phải kết luận pháp lý**.

| Nhà cung cấp | Văn bản | Nội dung liên quan | Nguồn |
|---|---|---|---|
| OpenAI | Services Agreement (hiệu lực 2026-01-01) | Cấm dùng Output để phát triển model cạnh tranh, trừ "Permitted Exception": model "primarily intended to categorize, classify, or organize data (e.g., embeddings or classifiers), if these models are not distributed or made commercially available to third parties" ✓ | openai.com/policies/services-agreement/ |
| Anthropic | Usage Policy | "Use outputs to train an AI model (e.g., "model scraping" or "model distillation") without prior authorization from Anthropic" ✓. Không giới hạn ở model cạnh tranh. | anthropic.com/legal/aup |
| Anthropic | Commercial Terms (2025-06-17) | Cấm "train competing AI models" [SA] | anthropic.com/legal/commercial-terms |
| DeepSeek | Open Platform Terms of Service | Cho phép rõ: "…academic research, derivative product development, training other models (such as model distillation)…" ✓ | cdn.deepseek.com/policies/en-US/deepseek-open-platform-terms-of-service.html |
| Moonshot (Kimi) | Kimi OpenPlatform Terms of Service | Cấm phát triển model có khả năng cạnh tranh; không nhắc tới output [SA] | platform.kimi.ai/docs/agreement/modeluse |
| Alibaba (Qwen) | International Product Terms §4.48 Model Studio | Cấm dùng Output để train sản phẩm cạnh tranh [SA] | alibabacloud.com, product terms v3.8.0 |

- **Phạm vi áp dụng:** mọi văn bản chỉ ràng buộc bên đã chấp nhận điều khoản ("Customer"/"you"). Không văn bản nào nói về bên thứ ba lấy output từ dataset công khai [SA].
- **Weights mở:** DeepSeek-V3.2 dùng MIT; Kimi-K2-Instruct-0905 dùng Modified MIT; Qwen3-Coder-480B-A35B-Instruct dùng Apache-2.0 [SA].
- **Những gì chưa xác định:**
  - Paper và card CodeTraceBench không nói các run được sinh qua API chính thức hay qua weights tự host, nên chưa xác định được điều khoản nào áp dụng lúc sinh dữ liệu.
  - Card ghi "license: mit" nhưng file LICENSE trả 404.
- **Hệ quả:**
  - Plan (A12) đã có dự phòng: không phát hành model đã train, chỉ phát hành code và hướng dẫn tự train.
  - Nếu muốn phát hành model, có thể chỉ train trên run của model có điều khoản cho phép:
    - chỉ DeepSeek: S 202, F⁺ 259;
    - bỏ Anthropic và OpenAI: S 469, F⁺ 734.
  - Đề xuất quyết định ở P5, khi đã có kết quả chính.

## 8. Ghi chú chất lượng dữ liệu

- **`action_ref`/`observation_ref` của manifest không nhất quán với cách đánh số step của nhãn** (Phần A §2). Theo sub agent đọc mã CodeTracer, các trường này do `scripts/backfill_step_refs.py` dựng; mình chưa tự kiểm từng dòng mã. Không dùng các trường này.
- **Số trajectory lệch giữa các nguồn:**
  - Card ghi "4,316 agent trajectories", trong khi `full` có 3.316 và `verified` có 1.000. Vì `verified` nằm trọn trong `full`, con số 4.316 là cộng trùng.
  - Paper (mã nguồn LaTeX) ghi `verified` "1.06K", còn manifest có 1.000 run `verified`.
  - Paper ghi "236 tasks", trùng số task TerminalBench trong manifest; `full` có 662 task (236 TerminalBench + 426 SWE-bench).
  - Báo cáo dùng số đếm thực tế từ manifest.
- **mini-SWE-agent:** 197 run không có file trajectory (A1, mục 2).
- **So với CodeTracer ở RQ2 cần thận trọng:** theo sub agent, lệnh `codetracer-batch` trong repo CodeTracer truyền vào một cây dựng từ annotation. Mình chưa kiểm bài gốc có dùng cấu hình này hay không. Nếu có, số đã công bố của CodeTracer có thể đã dùng thông tin từ nhãn, nên bảng so sánh phải có cột "thiết lập".

## 9. Hệ quả cho các bước sau (đề xuất, chờ chốt ở #11)

| Việc | Đề xuất | Căn cứ |
|---|---|---|
| Go/no-go | GO, chuyển sang P1 | Mục 2 |
| Phạm vi RQ1, kênh artifact | Theo luật đã đăng ký: OpenHands, SWE-agent, Terminus2. mini-SWE-agent để trống feature artifact. Báo cáo kèm G3' và tách riêng số của Terminus2. | Mục 2, 4.2 |
| Kênh test | Dùng dòng tổng kết và exit code khi có; để trống khi không có (GBDT nhận giá trị thiếu). Chốt chi tiết ở P2/Phần B. | Mục 4.1 |
| FaaP | Dùng nhãn cho phân tích độ nhạy (τ', F⁰) trên 886 run; RQ2 chỉ trích số tổng "theo tác giả"; không phân phối lại | Mục 5 |
| A12 | Hoãn quyết định phát hành model tới P5 | Mục 7 |
| Đưa vào Phần B | Cách hiệu chỉnh khi SWE-agent < 19 run S/fold; F⁺ phần SWE-bench chỉ 85; PFA trên mọi S khi 35% S có bước `incorrect`; feature artifact trên đoạn code (P2) | Mục 3, 4.2 |
| Cập nhật tài liệu | Plan: dòng FaaP của RQ2 đổi sang "theo tác giả". Glossary: ghi định nghĩa τ đã chốt ở Phần A. | Mục 5; Phần A §3 |

## 10. Tự review 3 vòng (CLAUDE.md §6)

**Vòng 1 — đúng/sai, có bằng chứng.**
1. **Số liệu.** Mọi số ở mục 2–6 đã đối chiếu bằng script với `table.csv` của run tương ứng (bảng ở đầu báo cáo).
   - Các số tính thêm từ các file đó (tổng SWE/TB, tỷ lệ % theo loại, G3', tổng theo model) được tính lại khi đối chiếu.
   - Số ở Phần A §0 (trước khi đăng ký, chưa lọc) khác số ở mục 5 (sau lọc). Báo cáo dùng số sau lọc.
   - Đã sửa 4 chỗ sau khi đối chiếu:
     - G4 của mini-SWE-agent: 0,233 → 0,232 (136/585);
     - khoảng hụt do regex: "0,03–0,09" → "0–0,09";
     - τ = t_err ở mini-SWE-agent: 52,4% → 52,3% (78/149);
     - "236 tasks" của paper không phải lệch số mà trùng số task TerminalBench.
2. **Trích dẫn.**
   - Arxiv 2607.09510 (FaaP) và 2604.11641 (CodeTracer) cần user tự tra trước khi đưa vào bản thảo (CLAUDE.md §1).
   - Trích dẫn điều khoản: 3 câu đánh dấu ✓ đã tự kiểm; còn lại là [SA].
3. **Logic.** Mục 4 ghi rõ là chẩn đoán sau, không đổi kết luận của mục 2. G3' là xấp xỉ.
4. **Nguồn số liệu.** Mọi số đều từ run thật trong `results/`; không có số minh họa.

**Vòng 2 — thiết kế.**
1. **Chẩn đoán sau có làm "lệch metric" không?** Không: G3/G4 vẫn báo đúng như đăng ký, phần chẩn đoán chỉ làm đầu vào cho P2. Chẩn đoán không dùng nhãn, nên không có rò nhãn.
2. **Nhất quán với các quyết định đã chốt:**
   - #10: CodeTraceBench là dataset chính.
   - #7: chi phí $0. Không gọi API; FaaP dùng file có sẵn.
   - #8: GBDT nhận giá trị thiếu, nên để trống feature artifact/test là khả thi.
3. **Có cách đơn giản hơn không?** Bỏ hẳn kênh test sẽ đơn giản hơn, nhưng mất tín hiệu ở OpenHands và mini-SWE-agent, nơi kết quả test có cho ≥ 0,92 lệnh framework test.

**Vòng 3 — phản biện.**
1. **Câu hỏi khó nhất:** "τ của CodeTraceBench chỉ trùng t_err của FaaP ở 37% số run. EDD đo trên τ nào mới có ý nghĩa?"
   - Trả lời: Phần A đã chốt τ chính và phân tích độ nhạy với t_err/t_commit/t_surface. Bản thảo phải nêu đây là limitation.
2. **Giả định chưa kiểm:**
   - Phân loại lệnh test và các mẫu sửa ẩn bằng regex có thể sai lệch, ví dụ `cp` file `.py` để sao lưu bị tính là sửa.
   - Exit code của Terminus2 và SWE-agent có thể nằm ở chỗ khác ngoài các file trajectory được đọc. Nhưng Phần A §8 cấm đọc các file khác, nên điều này không đổi kết luận.
3. **Mâu thuẫn với tài liệu khác:** plan giả định FaaP có kết quả theo từng trajectory (A11). Thực tế không có, đã nêu ở mục 5 và mục 9.
4. **Chỗ "nghe xuôi tai" chưa có bằng chứng:** nhận định "ruff trên đoạn code dễ báo sai luật F" chưa được đo. Cần kiểm ở P2 trước khi chọn luật ruff.

## 11. Giới hạn của P0

- Toàn bộ là đếm và mô tả; chưa có kết quả nào của detector.
- A1 chỉ kiểm số step khớp, chưa kiểm nội dung step khớp nhãn. Riêng OpenHands/TB đã có một lần kiểm thăm dò trước Phần A (không lưu trong `results/`): mọi đoạn trích của FaaP tìm thấy trong trajectory (48/48) đều nằm đúng step t.
- Thời gian chạy đo trên máy dev với file thư viện chuẩn, chưa phải trên hook thật.

## 12. Đính chính sau code review P1 (2026-10-20)

Các số ở mục 2–5 được tính đúng theo định nghĩa của P0 và giữ nguyên. Code review pipeline P1 cho thấy vài điểm cần đọc lại (amendment 1, quyết định #12, `docs/2026-10-20-p1-data-pipeline/data-card.md`):

- **G1:** số đếm trên manifest đã tính cả 106 run Terminus2 có `solved` = null như run thất bại. Sau khi loại các run này và gộp trajectory trùng, G1 vẫn đạt: S 1.214, F⁺ 1.012 (`results/p1-pipeline/20261020-230601_seed0`).
- **A1, OpenHands:** trong 215 run "lệch số step" ở mục 2, có 101 run (GPT-5, TB) thực ra lưu event ở `agent-logs/<id>.json`, file mà P0 không đọc. Đọc file này thì cả 101 run đều aligned. Một phần thiên lệch chọn mẫu ở mục 2 đến từ đây.
- **A1, OpenHands/SWE:** lấy log có nhiều tool call nhất thay vì log mới nhất thì aligned 317/328. Có 11 run chứa nhiều lần chạy dài bằng nhau nên bị loại.
- **Trajectory trùng:** một số dòng manifest khác `traj_id` nhưng cùng trajectory (mini-SWE-agent/TB, DeepSeek). Có 33 nhóm, 13 nhóm có nhãn mâu thuẫn. Bảng theo model ở mục 3 đã đếm trùng các run này.
- **G3:** P0 coi lệnh `edit a:b … end_of_edit` kiểu cũ của SWE-agent là lệnh shell, nên không đếm vào G3.
