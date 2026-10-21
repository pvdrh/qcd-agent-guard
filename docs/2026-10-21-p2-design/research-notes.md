# Ghi chú khảo cứu cho thiết kế P2 — baseline và metric định vị

- **Ngày:** 2026-10-21.
- **Nguồn:** 4 sub agent đọc paper và code ngày 2026-10-21; không chạy code nào của repo ngoài.
- **Quy ước:**
  - **[CODE @sha]:** đọc mã nguồn ở commit ghi kèm.
  - **[PAPER]:** đọc full text (HTML hoặc LaTeX) qua sub agent.
  - **[TỰ KIỂM]:** mình tự đối chiếu lại trên file hoặc dữ liệu.
  - Mọi citation ở trạng thái **chưa xác minh** cho tới khi user tự tra (CLAUDE.md §1). Số liệu của paper là "theo tác giả".

## 1. Dubey — `agent-trajectory-sentinel` (arXiv 2608.02464)

- **Repo:** `github.com/sunnydubey1111/agent-trajectory-sentinel`. HEAD `1b3e07fee53ae13407173c3ea932adb4a43e8230` (2026-09-03). Commit cuối trước khi đăng arXiv: `d756e2d509f7e01967aee43b713112ef29eb89ba`. Từ commit đó tới HEAD, `derail/monitor/esn.py` chỉ đổi comment và thêm một property chỉ đọc (theo sub agent, đọc diff).
- **License:** file LICENSE ghi Apache-2.0, trong khi paper (tr. 13) ghi MIT. Hai nguồn mâu thuẫn.
- **Môi trường [CODE]:**
  - Python ≥ 3.13. Lock lõi: numpy 2.4.6, scipy 1.17.1, scikit-learn 1.9.0, pandas 3.0.3.
  - Chỉ chạy CPU. Không cần mạng hay LLM; embedding là hash trigram ký tự, trừ khi bật `use_sentence_transformers`.
  - Không có pyproject. Runner của tác giả gắn cứng tên dataset → dùng API Python.
- **Đầu vào:** mỗi step là một dict gồm `text`, `action`, `error`, `task`, `token_logprobs`, `logprobs_available`, `latency_s`, `output_tokens`, `tool_events`. Hàm nạp: `episode_from_trace`.
- **Kênh [CODE]:**
  - `e`: embedding hash 32 chiều của `text`.
  - `u`: surprisal token. Không có log-prob thì kênh này là hằng số.
  - `m`: 7 chiều — loại action (4 loại), log latency, log output_tokens, cờ lỗi.
  - `x`: 8 chiều, tùy chọn — drift, retry, tool success, tỷ lệ context.
- **Quy tắc chọn kênh của tác giả:** dùng e+u+m nếu ≥ 90% trace có log-prob, ngược lại dùng e+m (`run_real_traces.py`) [TỰ KIỂM]. Hai benchmark ngoài của họ chạy với e+m+x.
- **Mô hình** (mặc định trong code, [TỰ KIỂM] `esn.py` dòng 92–108):
  - Mỗi kênh: K = 8 reservoir, mỗi reservoir 128 nút; spectral radius 0,9; leak 0,3; input scale 0,5; density 0,1.
  - Readout ridge, λ = 0,01, dự đoán input của step kế tiếp.
  - Điểm mỗi step: z(surprise) + 0,5·z(disagreement).
  - CUSUM: `max(0, S + fused − k)` với k = 0,5. Mặc định trong code là `cusum=False`; bản dùng cho số chính của paper bật CUSUM.
  - Thống kê cuối: max qua các kênh. 3 step đầu có điểm 0.
- **Huấn luyện:** chỉ dùng run khỏe. Bên trong có split 85/15 với seed cố định. Tham số `seed` chỉ đổi reservoir.
- **Ngưỡng:** quantile 95% ("higher") của điểm max mỗi episode trên 20% run khỏe để validation. Không có hiệu chỉnh (n+1). Báo động tại bước đầu tiên có điểm > θ (bất đẳng thức chặt, `derail/evaluation/metrics.py`) [TỰ KIỂM].
- **Cách harness của tác giả dựng `text`:** lời agent nối với tóm tắt từng tool call dạng `[name(args) -> result[:100]]` (`derail/harness/agent_loop.py`) [TỰ KIỂM một phần].
- **Số trong paper (theo tác giả):**
  - Phát hiện 0,707 ± 0,068 ở báo động giả 4,4%, AUC 0,872 ± 0,015. Các số này **từ simulator** (§6, "a mechanism study"), không phải dữ liệu thật.
  - Khoảng 200 µs mỗi step cho monitor; adapter thêm trung vị 674 µs.
  - Chuyển deployment mà không hiệu chỉnh lại: AUROC 0,527; hiệu chỉnh lại thì 0,885.
  - Miền dữ liệu là đặt chỗ và nghiên cứu, không có coding.

## 2. FSM — Cho et al., "Automata from Agent Traces: Failure and Next-Step Prediction" (arXiv 2608.23670, chỉ có v1)

- **Code:** không công bố. Hugging Face Space `seonglae/AgentStateGraph` chỉ là bài viết tĩnh.
- **Trừu tượng hóa trạng thái [PAPER §3.2, App. B.1]:**
  - Thứ tự ưu tiên: tên function của tool call → tag action → token lệnh đầu tiên, ánh xạ vào nhóm ngữ nghĩa.
  - SWE-agent có 7 nhóm: search, navigate, edit, execute, submit, user, assistant. Cộng hậu tố loại message, thành 24 ký hiệu (7 chính + 17 hiếm).
  - **Bảng ánh xạ 175 lệnh vào 7 nhóm không được công bố.**
- **Dựng FSM [PAPER §3.3–3.4]:**
  - Dựng prefix tree, rồi gộp các trạng thái có cùng activity cuối, tức directly-follows automaton.
  - Bỏ transition chỉ xuất hiện 1 lần, trừ khi đó là transition duy nhất đi ra từ trạng thái nguồn.
  - |Q| = |A| + 1 (Định lý 3). Phương pháp không có siêu tham số.
- **Monitor online [PAPER §4.3, H.13]:** dùng luật, không phải GBDT.
  - "cycle-rate > 0,778", kèm số trạng thái phân biệt tối thiểu và warm-up bằng 10% độ dài trace trung bình.
  - Luật "stuck": ở cùng một trạng thái ≥ 5 step liên tiếp.
  - **Không có công thức cycle rate.** Không nêu giá trị tối thiểu của số trạng thái, không nêu cách kết hợp AND/OR.
- **Dữ liệu SWE-agent:** "80,036 available; we use a 2,000-trace sample"; split 80/20 với seed không nêu. Bài không gọi tên nebius; nhận ra dataset qua số 80.036.
- **Số cần đối chiếu (theo tác giả):**
  - Table 40 (monitor): precision 85,9%, recall 95,5%, F1 0,904.
  - Baseline "báo mọi run": F1 0,914, tỷ lệ thất bại 84,3%.
  - Table 41 (chỉ dùng cycle rate):

    | Ngưỡng | Precision | Recall | F1 |
    |---|---|---|---|
    | > 0,750 | 86,4% | 85,2% | 0,858 |
    | > 0,842 | 90,5% | 65,3% | 0,759 |
    | > 0,917 | 95,6% | 38,9% | 0,553 |
    | > 0,957 | 100% | 11,3% | 0,203 |

  - Table 25: cycle-rate > 0,885 cho P 0,956, R 0,451.
  - AUROC 0,799 (Table 14) là của pipeline GBT offline trên feature FSM (200 cây, depth 3), **không phải** của monitor. Bài còn có thêm 4 số AUROC "held-out" khác, từ 0,773 đến 0,813.
- **Nhận xét của mình:**
  - Theo Định lý 3, trạng thái sau step k chính là activity của step k. Vì vậy cycle rate tính được trực tiếp từ chuỗi ký hiệu, không cần dựng automaton.
  - Nếu cycle rate = 1 − (số trạng thái phân biệt)/(số step) thì nó gần như tăng đơn điệu theo độ dài run khi bảng ký hiệu nhỏ. Điều này phù hợp với việc monitor chỉ đạt F1 ngang mức "báo mọi run".

## 3. CodeTracer — metric định vị (arXiv 2604.11641 v3, repo `NJU-LINK/CodeTracer` @ `2d302191dd07e7c0c2da6f7a5e9451c7cbb62d34`)

- **Định nghĩa [PAPER App. C]:**
  - Dự đoán P là một **tập** bước; gold G là tập bước `incorrect`.
  - Với mỗi instance: Rec = |P∩G|/|G|, Prec = |P∩G|/|P|.
  - "Macro" là trung bình theo trajectory.
  - Không có metric định vị nào khác: không top-k, không cửa sổ ±k, không trúng bước lỗi đầu tiên.
- **Công thức trong README của dataset** (`README.md` dòng 122–133 ở revision `aa213b8`) [TỰ KIỂM]:
  - F1 = 0 khi P hoặc G rỗng.
  - Lấy trung bình trên mọi entry của split `verified`.
- **Không tái tạo được số đã công bố** [TỰ KIỂM, `results/p2-design-stats/20261021-091656_seed0`]:
  - `verified` có 595/1.000 entry với G rỗng → trần macro F1 = 40,50, thấp hơn 48,02 (GPT-5 + CodeTracer, theo tác giả). Trung bình |G| = 4,19 trên các entry có G.
  - `full` có 1.565/3.316 entry với G rỗng → trần 52,80.
- **Split không nhất quán** trong paper: §3.2 ghi "verified (1.06K)"; §4.1 ghi "intersection subset"; chú thích Table 3 ghi "full evaluation set". File report của dataset ghi `verified_count` 1.060, còn split phát hành có 1.000 entry.
- **F1 trong Table 3:** ở các dòng Bare LLM và CodeTracer, F1 gần bằng trung bình điều hòa của macro P và macro R, khác với trung bình của F1 từng instance mà App. C mô tả. Đây là suy luận của sub agent, chưa tự kiểm.
- **Đầu vào lấy từ nhãn [CODE @2d30219]:**
  - `batch_run.py` luôn truyền `--annotation-tree`. `tree_builder.py` dựng cây từ `llm_analysis`; nếu thiếu, gán gold `incorrect_step_ids` thành "change".
  - README cũ (`7301538`, dòng 141) ghi: "Build the analysis tree from ground-truth annotations instead of heuristics".
  - Số trong Table 3 có dùng cấu hình này hay không: **chưa xác định**.
- **Định nghĩa nhãn [PAPER App. D]:**
  - `incorrect`: "a wrong state-changing intervention given the evidence".
  - `unuseful`: bước khám phá thừa.
  - Error-critical step (§2.3): "the earliest decision that triggers the downstream cascade"; κ = 0,73 trên 15% số run được gán đôi.

## 4. Luật phát hiện "kẹt" trong harness thật

- **OpenHands StuckDetector** — `openhands/controller/stuck.py` @ `18365e0323d92421ed2cc0b0d80f117056250981`, commit cuối trước khi file bị xóa ở `180a35f`. License MIT.
  - Lịch sử xét: toàn bộ ở chế độ headless. Bỏ `MessageAction` của user, `NullAction`, `NullObservation`. Còn < 3 event thì không xét.
  - Lấy N action cuối và N observation cuối thành **hai danh sách riêng**, không ghép thành cặp.
  - **Luật 1:** 4 action cuối giống nhau **và** 4 observation cuối giống nhau.
  - **Luật 2:** 3 action cuối giống nhau **và** 3 observation cuối đều là `ErrorObservation`, không so nội dung lỗi. Biến thể: 3 output IPython kết thúc bằng cùng một trong 3 thông báo SyntaxError.
  - **Luật 3 (độc thoại):** 3 `MessageAction` giống nhau, không có observation xen giữa.
  - **Luật 4 (xen kẽ):** trong 6 action cuối có a0=a2=a4 và a1=a3=a5; 6 observation cuối có cùng mẫu.
  - **Luật 5:** vòng lặp do tràn context (≥ 10 lần condensation).
  - **Cách so "giống nhau":**
    - Observation của lệnh shell chỉ so `command` và `exit_code`, bỏ qua output.
    - Các trường còn lại so bằng `==` của dataclass. Phép so này có xét `thought`, không xét id hay timestamp.
- **Bản V1** (software-agent-sdk @ `0996c33`): ngưỡng mặc định 4/3/3/6; chỉ xét 20 event cuối; luật 2 nhắc agent ở lần lặp thứ 3 và kết luận "kẹt" ở lần thứ 4.
- **SWE-agent, mini-SWE-agent, Terminus2:** không có luật phát hiện lặp. Chỉ có giới hạn lỗi định dạng (3 lần), timeout và chi phí.
- **Harness khác:**
  - Gemini CLI: chu kỳ dài 1–5 lặp 5 lần.
  - Cline: cảnh báo ở 3 lần, dừng ở 5 lần gọi tool giống hệt liên tiếp.
  - Roo Code: chặn ở lần thứ 4.
  - opencode: 3 lần. Chưa xác minh bản hiện tại còn luật này hay không.

## 5. Hệ quả cho thiết kế (đã đưa vào `design.md`)

- **Dubey:** chạy code gốc ở commit `d756e2d` trong môi trường Python 3.13 riêng. Bật CUSUM; chọn kênh e+m hoặc e+m+x bằng tune. Thay ngưỡng quantile của tác giả bằng ngưỡng conformal chung.
- **FSM:** cài lại monitor cycle-rate + luật stuck. Validate bằng các điểm vận hành của Table 40/41 trên mẫu 2.000 trace nebius. AUROC 0,799 thuộc pipeline không dùng làm baseline.
- **CodeTracer:** chỉ trích số "theo tác giả" kèm cột thiết lập. Định vị đo bằng metric QCD. F1 theo công thức README để ở phụ lục, ghi rõ trần 40,50 (user chọn 2026-10-21).
- **Luật cố định:** port luật 1, 2, 4 của StuckDetector OpenHands. Luật 3 và 5 không áp dụng được vì chuỗi step không có message action hay condensation.
