# Pre-registration — Phần A: định nghĩa dữ liệu

- **Trạng thái:** ĐÃ CHỐT 2026-10-20. User chọn:
  - τ = bước `incorrect` đầu tiên;
  - F⁰ loại khỏi EDD và báo cáo riêng;
  - đồng ý các mục còn lại.
- File này được commit **trước khi** chạy phần đếm của `scripts/probe.py` (G1–G4), theo DoD-1 của plan.
- **Plan:** `plans/2026-10-20-research-plan-codetracebench.md` (duyệt 2026-10-20), mục P0.
- **Dữ liệu:** Hugging Face `NJU-LINK/CodeTraceBench`, revision `aa213b84ffb6690fc37ca15766d6ca174ec36d4d`. Checksum manifest: `checksums_manifest.sha256` (cùng thư mục).
- **Mã đếm:** `scripts/probe.py` ở đúng commit chứa file này.

## 0. Đã xem gì trước khi viết (minh bạch)

Đã xem (không phải G1–G4):
- Schema 3 manifest; 1 dòng ví dụ; trùng lặp giữa split: `verified` (1.000 run) nằm trọn trong `full` (3.316 run, 662 task).
- Danh sách file của 18 artifact mẫu; định dạng step của 4 scaffold.
- Tỷ lệ khớp số step (số step tái dựng so với `step_count`) theo từng quy tắc tách step, trên các artifact đã tải (khoảng 2.400 run).
- Ghép với nhãn Failure-as-a-Process (FaaP, repo `xz-Sean/cli_trajectory_analysis` commit `ea0a3af`): 1.027 run ghép được; `m` = `step_count` và FAIL ⇔ `solved = False` ở 100% số run ghép được.
- Kiểm theo nội dung: đoạn trích bằng chứng của FaaP tại bước t nằm đúng ở step t theo quy tắc OpenHands "mọi hành động của agent" (48/48 đoạn tìm thấy).
- So sánh bước `incorrect` đầu tiên của CodeTraceBench với `t_err` của FaaP trên 468 run thất bại ghép được: trùng 24–52% tùy scaffold. Trong phần ghép được, 26–43% run thất bại không có bước `incorrect` nào.
- Mã nguồn CodeTracer (`github.com/NJU-LINK/CodeTracer`, commit `2d30219`; sub agent đọc, các dòng mã chưa tự kiểm):
  - `action_ref`/`observation_ref` do `scripts/backfill_step_refs.py` dựng. Script này đánh số theo lệnh `run` (OpenHands) và theo episode (Terminus2), nên lệch với cách đánh số của nhãn.
  - Parser mini-SWE chỉ đếm message assistant có khối ```` ```bash ````.
  - Paper (Phụ lục D): "Each executed command is ONE step … indexed 1..N".
- **Thông tin gần G1 đã lộ trước khi commit** (báo cáo của sub agent, chưa tự kiểm; trên toàn split `full`, chưa lọc ≥ 5 step):
  - run thất bại không có bước `incorrect`: TB 623/1.838, SWE 79/171;
  - run `solved` có bước `incorrect`: TB 225/832, SWE 219/475.
  - Các lựa chọn ở mục 3 và mục 4 không làm thay đổi G1: định nghĩa τ không đổi thành viên của F⁺, chính sách F⁰ không đổi số đếm G1.
- Tỷ lệ khớp số step theo quy tắc ở mục 2, trên toàn bộ artifact:
  - Terminus2: 914/923.
  - SWE-agent: 122/127.
  - mini-SWE-agent: 768/1.024, trong đó 197 run không có file trajectory.
  - OpenHands-SWE: 285/328.
  - OpenHands-TB: khoảng 80% trên 862 run đã tải lúc kiểm.
  - Số chính thức sẽ do `probe.py` tính.

Chưa tự đếm: số run `solved`, số run thất bại có τ sau lọc (G1); G2–G4.

## 1. Đơn vị

- Một run = một dòng của `bench_manifest.full.parquet`. `verified` chỉ dùng như cờ tập con.
- Benchmark: SWE nếu `source_relpath` bắt đầu bằng `swe_raw/`, còn lại là TB (TerminalBench).

## 2. Step và điều kiện "aligned" (A1)

| Scaffold | Nguồn trong artifact | 1 step = |
|---|---|---|
| mini-SWE-agent | `agent-logs/*traj.json` (`messages`) | 1 message `assistant` có khối ```` ```bash ````; observation = message kế tiếp; thiếu file trajectory → không aligned |
| SWE-agent | `*.traj` (`trajectory`) | 1 phần tử |
| Terminus2 | `agent-logs/episode-N/response.txt` | 1 phần tử của `commands`; observation = `episode-(N+1)/prompt.txt`, dùng chung cho các lệnh của episode N; response không phải JSON → 0 step |
| OpenHands, TB | `sessions/sessions/<id>/events/N.json` | 1 event action của agent, trừ `system` và `message`; bỏ file event hỏng |
| OpenHands, SWE | log gọi LLM cuối cùng (`<model>-<unix_ts>.json`) | 1 tool call trong lịch sử + response cuối, trừ `finish` |

- Run **aligned** ⇔ có artifact, parse được, và số step tái dựng = `step_count`. Run không aligned bị loại khỏi mọi phép đo cần step.
- `step_id` trong nhãn hiểu là chỉ số 1-based trên chuỗi step này. **Không dùng** `action_ref`/`observation_ref` của manifest, vì đã thấy không nhất quán: OpenHands trỏ tới lệnh `run` thứ k; Terminus2 trỏ tới episode k−1; mini-SWE có tham chiếu trùng nội dung.
- **A1 đạt** cho một scaffold nếu ≥ 70% run của scaffold đó aligned. Báo cáo kèm tỷ lệ aligned tách theo `solved` để kiểm thiên lệch chọn mẫu.
- Ở P1, adapter được cải tiến để tăng tỷ lệ aligned, với điều kiện không dùng nhãn hay kết quả để chọn quy tắc. Mọi thay đổi ghi vào data card.

## 3. Định nghĩa τ

- Chốt: **τ = min(`incorrect_step_ids`)** trên mọi stage — bước đầu tiên bị gán `incorrect`. Nhãn `unuseful` không tính.
- Đây là cách vận hành hóa, **không phải** "error-critical step" của paper CodeTracer. Manifest không công bố trường error-critical, và paper không nói error-critical trùng với bước `incorrect` đầu tiên. Bản thảo phải nêu rõ điểm này.
- Phân tích độ nhạy, trên phần run thất bại ghép được với FaaP: τ' = `t_err` (lỗi quyết định). Cùng phần đó dùng `t_commit` (t_lock) và `t_surface` (sàn quan sát được) như RQ2 của plan.

## 4. Quần thể

- **S (khỏe):** `solved = True`. PFA chính đo trên mọi S (bảo thủ, A9); PFA phụ trên S0 = S không có bước `incorrect`.
- **F⁺:** `solved = False` và có ≥ 1 bước `incorrect`. Dùng cho tỷ lệ phát hiện, EDD, tỷ lệ báo trước τ.
- **F⁰:** `solved = False` và không có bước `incorrect`. Chốt: không có τ → loại khỏi EDD và tỷ lệ phát hiện; báo cáo mô tả tỷ lệ báo động; phân tích độ nhạy dùng τ' = `t_err` của FaaP cho phần ghép được.
  - Căn cứ (paper CodeTracer §2.3, Phụ lục A): người gán dừng truy ngược khi nguyên nhân thất bại không liên quan tới quyết định trước đó. Lỗi môi trường chỉ được gán khi agent đã chọn một con đường tránh được. Vậy F⁰ gần với "thất bại không quy được về một bước".
- **Nhãn huấn luyện step-level** (hệ quả, dùng ở P3):
  - step k của run F⁺ là "sau thay đổi" nếu k ≥ τ;
  - mọi step của S và step k < τ của F⁺ là "trước thay đổi";
  - F⁰ không dùng để huấn luyện.

## 5. Bộ lọc

- `step_count` ≥ 5.
- Aligned (mục 2).
- τ ≤ `step_count`; run vi phạm bị loại khỏi F⁺ và được báo cáo số lượng.
- τ = 1 vẫn giữ, báo cáo riêng.

## 6. Chia fold

- fold(task) = int(sha256(`task_name` mã hóa UTF-8).hexdigest(), 16) mod 5. Mọi run cùng `task_name` nằm cùng fold (A10).
- Vai trò fold như P3 của plan:
  - fold k làm test;
  - fold (k+1) mod 5 làm tập hiệu chỉnh, chỉ dùng run S;
  - 3 fold còn lại để train và tune bằng inner 3-fold CV nhóm theo task.
- RQ3 (leave-one-scaffold-out) vẫn giữ cách chia nhóm theo task như plan.

## 7. Split đánh giá

- **Chính:** dự đoán gộp từ 5 fold trên `full`, sau khi lọc.
- **Phụ:** tập con `verified`. Tiêu chí của tác giả (theo `bench_manifest_verified_report.json`): ≥ 20 step và tỷ lệ stage lỗi ≤ 0,3.
- Báo cáo tách SWE/TB và tách theo scaffold.

## 8. Chống rò nhãn: thông tin không được dùng làm feature

- **Trường manifest:** `solved`, `step_count`, `stages`, `stage_count`, `incorrect_*`, `unuseful_*`, `incorrect_error_stage_count`, `difficulty`, `category`, `tags`, `generated_at`, `agent`, `model`, `traj_id`, `trial_name`.
- **File trong artifact:** chỉ đọc file trajectory ở bảng mục 2. Cấm các file sau:
  - `results.json`, `panes/*`, `sessions/tests.*`, `sessions/agent.cast`, `sessions/agent.log`, `commands.txt`;
  - `report.json`, `eval.sh`, `run_instance.log`;
  - `*_result.json`, `*_metrics.json`, `patch.diff`, `*.patch`, `*.pred`.
- Feature của step k chỉ được dùng step 1..k (online).

## 9. Định nghĩa đo của P0 (đúng như trong `probe.py`)

- **G1 (manifest, `step_count` ≥ 5):** |S| ≥ 300 và |F⁺| ≥ 300. Báo thêm G1 sau khi lọc aligned; con số này không dùng cho go/no-go.
- **Go/no-go:** G1 đạt **và** A1 đạt ở ≥ 2 scaffold.
- **G2:** tỷ lệ run aligned có ≥ 1 thao tác ghi file `.py`, tách SWE/TB; ngưỡng 0,30.
- **G3:** theo scaffold, ngưỡng 0,90. Tỷ lệ = số thao tác ghi `.py` "tái dựng được" / mọi thao tác ghi `.py`.
  - Tính là tái dựng được khi lệnh chứa toàn văn nội dung mới: heredoc `cat`/`tee`, `echo`/`printf >`, diff có dòng `+++`; tool `create`/`str_replace`/`insert` có `file_text`/`new_str`.
  - Mẫu số còn gồm các thao tác không tái dựng được: `sed -i`, `vim`/`nano`, `open(...,'w')` trong Python.
- **G4:** tỷ lệ step chạy test có output chứa dòng tổng kết; ngưỡng 0,80. Step chạy test = lệnh khớp `TEST_CMD`; dòng tổng kết = khớp `TEST_SUM`.
- **Kết quả:** ghi vào `results/p0-probe/YYYYMMDD-HHMMSS_seed0/`.
