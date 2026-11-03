# Review độc lập — báo cáo Bậc 2 (`report.md`)

- **Người review:** subagent, context sạch, chỉ đọc (không sửa file nào khác, không gọi API LLM, không chấm lại).
- **Đối tượng:** `docs/2026-11-03-post-review/report.md` và `qualitative.md`, so với plan `plans/2026-11-03-post-review-analyses.md` (§4, §4J).
- **Nguồn đối chiếu:** `results/cascade-post/20261103-162445_seed0`, `results/cascade-retest/20261103-175059_seed0`, `results/cascade-eval/20261103-013308_seed0` (đều `code_dirty: false`, commit `91ac794`); code `qcd/cascade_post.py`, `qcd/cascade.py`, `qcd/metrics.py`, `qcd/p4_eval.py`.
- **Kiểm tra phụ của người review** (script nháp ở `scratchpad/review-bac2/`, chỉ đọc dữ liệu đã có, **không phải run đăng ký**): ngưỡng `Gt` theo scaffold, phân tầng nhãn theo độ dài, McNemar cho retest, nội suy oracle. Số từ các kiểm tra này chỉ dùng để chỉ ra vấn đề. Muốn đưa vào bài thì phải chạy thành run có `params.json`.

## Tóm tắt

- **Khớp:** mọi số then chốt của các họ P1/P2 (`test_post`), CI tính lại (`recal`), bảng chung (`metric`, `calls`), frontier, tách scaffold, `timing`, `saved`, `subgroup` và R1–R5 khớp bảng, trừ 6 số lệch do làm tròn hai lần (mục 12).
- **Cách đọc định trước:** áp đúng hàng và đúng ngưỡng cho Q-clock, Q-gate, Q-ceiling, Q-robust và retest.
- **Vấn đề chính:** nằm ở các câu diễn giải và lời gợi ý định vị:
  - một khẳng định sai về nguồn gốc kết quả Q-gate (mục 1);
  - một câu biến "không chứng minh được" thành "không hơn" (mục 2);
  - oracle "khớp PFA" thật ra không khớp PFA gộp giữa các detector (mục 3);
  - công cụ của Q-robust chưa được kiểm chứng (mục 4);
  - retest cho thấy lệch có hệ thống giữa hai phiên chấm, chứ không chỉ nhiễu (mục 5);
  - ba diễn giải mô tả bị nhiễu bởi độ dài hoặc thành phần mẫu (mục 6, 7, 10).
- **Code:** `Gt`, `Lm`, `Lcs`, cổng ngẫu nhiên, `boot_seed`, `exact_oracle`/`oracle_seed`, `family_rows`, `retest_cmd` làm đúng như plan mô tả. Không tìm thấy lỗi làm đổi số đã báo cáo. Có hai điểm lệch nhỏ so với plan (mục 13).

**Đếm theo mức độ:** High 2, Medium 8, Low 6.

---

## Các phát hiện

### 1. [High] Q-gate: "phần hơn chỉ đến từ OpenHands" sai với `Gt`; phần hơn so với `Gt` chủ yếu là tác động phụ của cổng thời gian suy biến trên mini-SWE-agent

- **Vị trí:** `report.md` §3.3, mục "Ba điều làm yếu", ý 1 (dòng 99–102); bảng §4, hàng Q-gate (dòng 251).
- **Bằng chứng** (`p1_scaffold`, α = 0,1):
  - C₀.₅ − `Gt` theo scaffold: OpenHands **+0,114** [0,060; 0,168]; mini-SWE-agent **+0,142** [0,080; 0,202]; Terminus2 −0,074; SWE-agent −0,093 (15 run).
  - Phần hơn so với `Gt` vì vậy đến từ **hai** scaffold, và lớn nhất ở mini-SWE-agent. Câu "chỉ đến từ OpenHands" chỉ đúng với C₀.₅ − Grand̄.
  - Đóng góp vào Δ gộp +0,067: mini-SWE-agent 338 × 0,142 ≈ 48 trên tổng ≈ 68, tức khoảng 70%. Bỏ mini-SWE-agent thì Δ ≈ +0,030 (mô tả).
- **Vì sao phần của mini-SWE-agent là tác động phụ** (kiểm tra phụ, tính lại `TH` bằng `cascade_post.slow`):
  - k₀ = 34 chung cho mọi scaffold. Tỷ lệ bước mở của `Gt` trên run S: mini-SWE-agent **4,5%**, OpenHands 16,2%, SWE-agent 18,6%, Terminus2 **34,9%**. Trung vị T của run S mini-SWE-agent là 16; chỉ 8,7% run S có T ≥ 34.
  - Ở α = 0,1, mini-SWE-agent có **9/25 ô ngưỡng h = −1**: mọi run chạm bước 34 đều báo động.
  - **86%** báo động của `Gt` trên mini-SWE-agent rơi đúng vào bước 34 (76% ở α = 0,05).
  - Trên scaffold này, `Gt` thực chất là luật độ dài "báo khi run dài tới bước 34", không phải "LLM với cổng thời gian".
  - Ngược lại, trên Terminus2 `Gt` mở nhiều hơn cổng M1 (34,9% so với khoảng 24%). Đó chính là scaffold `Gt` thắng.
  - Dấu của Δ theo scaffold đi theo chênh lệch tỷ lệ mở, không nói được gì về chất lượng chọn bước.
- **Tiền đề "cùng tỷ lệ mở":** chỉ đúng trên 60 run S pilot. Trên dữ liệu đánh giá, số lời gọi trên mỗi run S là 5,06 (`Gt`) so với 7,66 (C₀.₅) ở α = 0,1.
- **Plan đã hứa nhưng chưa làm:** plan §8 vòng 3 hứa "báo cáo thêm k₀ theo scaffold, chỉ để mô tả". Báo cáo chưa có.
- **Sửa:**
  - Viết lại ý 1 và hàng Q-gate ở §4.
  - Giữ cách đọc "có" theo quy tắc, nhưng nêu rõ: nửa `Gt` của Q-gate bị nhiễu bởi tỷ lệ mở khác nhau theo scaffold, và suy biến thành luật độ dài trên mini-SWE-agent.
  - Nửa Grand̄ chỉ đến từ OpenHands, và CI tính lại calibration của nó chứa 0 ([−0,005; 0,068]).
  - Thêm bảng tỷ lệ mở của `Gt` theo scaffold và số ô h = −1.
  - Thêm vào §5 (Hạn chế).

### 2. [High] Gợi ý định vị biến "không chứng minh được" thành "không hơn"

- **Vị trí:** §4, gạch đầu dòng thứ nhất của "Gợi ý định vị" (dòng 257).
- **Bằng chứng:**
  - Q-clock "không chứng minh được" vì p Holm = 0,084. Ước lượng điểm vẫn dương: C₀.₅ − M1k = +0,040, CI cố định [0,001; 0,078], p thô 0,042. CI tính lại calibration là [−0,017; 0,105].
  - Với L thì khác: L − M1k ≈ 0 ở α = 0,1 (p 0,93) và **âm có ý nghĩa** ở α = 0,05 (−0,080, p Holm 4·10⁻⁵).
  - Câu "LLM prefix monitor không hơn bộ dò rẻ có đồng hồ" gộp hai trường hợp này, và khẳng định một kết luận âm mà kiểm định không cho phép.
- **Sửa:** tách theo detector. Ví dụ:
  - "L không hơn M1k (thua ở α = 0,05)";
  - "C₀.₅ hơn M1k 0,040 ở α = 0,1 nhưng không đạt ngưỡng Holm định trước, và không hơn ở α = 0,05; chưa có bằng chứng vững về phần hơn."
- **Researcher cần biết:** Q-clock là một near-miss. p thô 0,042 bị nhân 2 trong Holm do có thêm so sánh L − M1k trong họ P1. Quy tắc định trước vẫn phải theo, nhưng không được viết thành "không có khác biệt".

### 3. [Medium] Oracle "khớp PFA": khớp theo từng ô, nhưng PFA gộp khác nhau có hệ thống giữa các detector và có lợi cho detector LLM

- **Vị trí:** §3.5, mục oracle (dòng 154–169), đặc biệt câu "L (0,244) ngang M1 (0,249)" và câu thay cho cụm "matched false-alarm level".
- **Bằng chứng** (`oracle_exact`, `pfa_task` gộp theo 502 task):

  | β | M1 | M1k | C₀.₅ | L | Lcs | Gt |
  |---|---|---|---|---|---|---|
  | 0,05 | 0,039 | 0,039 | 0,044 | 0,047 | 0,049 | 0,050 |
  | 0,1 | 0,082 | 0,082 | 0,089 | 0,095 | 0,099 | 0,094 |

  - Lời giải thích của báo cáo đúng về cơ chế: ô tính theo 805 cặp (task, scaffold), số gộp tính theo 502 task. Nhưng báo cáo không nói rằng **mức lệch khác nhau theo detector**.
  - Nội suy đường oracle tại cùng PFA gộp (kiểm tra phụ):
    - quanh PFA ≈ 0,047: L 0,244, M1 ≈ 0,269. L **dưới** M1, không "ngang";
    - quanh PFA ≈ 0,044: C₀.₅ 0,316, M1k ≈ 0,298.
- **Sửa:**
  - In cả hai khái niệm PFA.
  - Câu thay cho "matched false-alarm level" phải nói rõ: khớp theo ô (seed, fold, scaffold); PFA gộp không khớp, và cao hơn ở các detector LLM.
  - Bỏ chữ "ngang".

### 4. [Medium] Q-robust: lời giải thích độ lệch hợp lý, nhưng công cụ chưa được kiểm chứng; không nên rút ra cả "nhạy" lẫn "giữ" như kết luận vững

- **Vị trí:** §3.5, dòng 149–153; §4, hàng Q-robust (dòng 253); `qcd/cascade_post.py:302-326` (`boot_seed`).
- **Code đúng với mô tả:**
  - ngưỡng tính lại bằng `wthreshold` trên multiset đã nhân bản;
  - cùng `Wf` cho mọi detector, và cho cả hai vai trò test/hiệu chỉnh của một fold;
  - PFA theo trọng số task.
- **Lời giải thích hợp lý.** Tính nhanh: kỳ vọng hạng gốc của thống kê thứ tự r trong mẫu bootstrap thấp hơn r.
  - Mất độ phủ kỳ vọng: n = 20 → 0,020 (α = 0,1) và 0,027 (α = 0,05); n = 26 → 0,016 / 0,021; n = 44 → 0,009 / 0,010; n = 72 → 0,006 / 0,006.
  - Các n này ứng với cỡ hiệu chỉnh mỗi scaffold mỗi fold: SWE-agent ≈ 19, Terminus2 ≈ 26, mini-SWE-agent ≈ 44, OpenHands ≈ 72.
  - Kết quả khớp với độ dịch quan sát được: tâm CI của PFA cao hơn ước lượng điểm 0,006–0,018.
- **Nhưng có ba điểm báo cáo nói chưa đúng hoặc chưa đủ:**
  1. **Độ lệch khác nhau theo detector.**
     - Ở α = 0,05, tâm CI phát hiện dịch +0,036 đến +0,049 với L, L2, Lm, Lcs, C₀.₅, nhưng chỉ +0,011 đến +0,015 với M1, M1k, B0.
     - Vì vậy các Δ (LLM − rẻ) ở α = 0,05 dịch +0,026 đến +0,030 (ví dụ L − M1: điểm −0,051, tâm CI −0,023). Câu "CI của Δ ghép cặp bị ảnh hưởng ít hơn" sai ở mức này.
     - Ở α = 0,1, độ dịch của các Δ nhỏ (−0,008 đến +0,015). Riêng Lcs − L là −0,024. Vậy độ lệch tâm không quyết định cách đọc Q-robust.
  2. **Độ rộng mới là vấn đề.**
     - Với k = α(n+1) chỉ khoảng 2–7, ta ở vùng thống kê thứ tự cực trị, nơi bootstrap n-out-of-n không nhất quán. Nguồn thường dẫn là Bickel & Freedman 1981 và Bickel, Götze & van Zwet 1997 (m-out-of-n); **chưa xác minh, user phải tra**.
     - Nên chưa biết CI rộng gần gấp đôi (L − M1: 0,080 → 0,141) là biến thiên calibration thật hay do công cụ.
     - Hai CI còn khác nhau về cách rút: cố định dùng 10.000 lần, rút task gộp; tính lại dùng 2.000 lần, rút trong từng fold. Phần chênh độ rộng không thuần là do calibration.
  3. **Cơ chế được mô tả quá đơn giản.** Câu "phát hiện và PFA cùng tăng" không đúng với mọi detector. Với Lcs và `Gt` ở α = 0,1, tâm CI phát hiện nằm **dưới** ước lượng điểm (−0,014; −0,004), vì ngưỡng thấp hơn cũng làm tăng báo động sớm.
- **Thêm cách đọc ngoài plan:** quy tắc §4J chỉ có nhánh "nhạy". Câu "C₀.₅ > M1, C₀.₅ > L vẫn giữ" là cách đọc thêm, lại dựa trên chính công cụ mà báo cáo nói là lệch.
- **Sửa:**
  - Ghi Q-robust là "nhạy theo công cụ định trước; công cụ chưa được kiểm chứng ở vùng α này". Bỏ "giữ", hoặc ghi rõ là cách đọc không định trước.
  - Nếu muốn kiểm, viết thành amendment: m-out-of-n, hoặc mô phỏng nhỏ với phân phối biết trước để đo độ phủ của chính thủ tục.

### 5. [Medium] Retest: lời giải thích "max khuếch đại dao động" không giải thích được chiều lệch; dữ liệu cho thấy lệch có hệ thống giữa hai phiên chấm trên run S

- **Vị trí:** §3.6, cách đọc (dòng 202–204); §4, hàng Retest (dòng 254).
- **Bằng chứng** (kiểm tra phụ trên `scores.jsonl` gốc và chấm lại; không chấm thêm):
  - **Mức bước đối xứng:** p tăng ở 7,72% số bước, giảm ở 7,78%. Tỷ lệ bước có p = 100 là 0,153 so với 0,155.
  - **Mức run S không đối xứng:**
    - trong 306 run S, **15 run** mới có max p = 100, chỉ **2 run** mất;
    - McNemar chính xác p = 0,0023 (một kiểm định hậu nghiệm, không định trước).
  - Nếu chỉ có nhiễu trong phiên thì max khuếch đại dao động như nhau ở **cả hai** phiên, nên kỳ vọng tỷ lệ chạm trần phải bằng nhau. Chiều tăng 0,105 → 0,147 vì vậy chỉ ra khác biệt giữa hai phiên: snapshot, cách phục vụ, hoặc thời điểm.
  - Đây đúng là khả năng báo cáo nêu (đổi snapshot), nhưng báo cáo lại quy hiện tượng cho nhiễu.
- **Hệ quả cho triển khai:** áp ngưỡng hiệu chỉnh trên điểm ngày 1 cho điểm ngày 2, PFA theo run của L tăng 0,070 → 0,084 (α = 0,1) và 0,024 → 0,032 (α = 0,05). Câu "kết quả gộp ổn định" chỉ đúng cho tỷ lệ phát hiện.
- **Sửa:**
  - Viết lại cách đọc.
  - Thêm hạn chế: đảm bảo conformal cần bộ chấm LLM dừng (stationary) giữa lúc hiệu chỉnh và lúc chạy.
  - Đây có thể là một phát hiện nội dung cho bài đánh giá, không chỉ là hạn chế của replay.
- **Ghi chú nhỏ:** câu "cùng một prefix cho điểm khác nhau ở khoảng 15% số bước" nên gắn với khả năng hai phiên không cùng snapshot, không quy hết cho tính bất định ở temperature 0.

### 6. [Medium] Theo nhãn: "báo động nhiều hơn ở mọi detector" bị nhiễu bởi độ dài; cần so với B0

- **Vị trí:** §3.4, mục "Theo nhãn" (dòng 119–132); gợi ý định vị "báo động giả tập trung ở run có lỗi đã được sửa" (dòng 261).
- **Bằng chứng:**
  - B0 (s_k = k, `qcd/baselines.py:8`) là bộ dò thuần độ dài. Nó cho đúng mức tăng thô như các detector khác: PFA theo task 0,118 so với 0,066 (cùng bảng `labels`).
  - Trên Terminus2, run S có `incorrect` dài hơn rõ: trung vị T 38 so với 26.
- **Kiểm tra phụ** (α = 0,1, mức run, phân tầng scaffold × tứ phân vị T trong scaffold; chênh có/không `incorrect`, thô → phân tầng):

  | Detector | Thô | Phân tầng |
  |---|---|---|
  | M1 | 0,062 | 0,028 |
  | M1k | 0,066 | 0,032 |
  | B0 | 0,063 | 0,040 (phần độ dài còn lại trong tứ phân vị) |
  | L | 0,076 | 0,073 |
  | C₀.₅ | 0,112 | 0,108 |

- **Đọc kết quả:** với detector LLM, phần tăng sống sót qua kiểm soát độ dài thô. Với detector rẻ, nó giảm khoảng một nửa, về gần mức B0. Diễn giải "báo động đúng về lỗi tự sửa" vì vậy hợp lý hơn với detector LLM, nhưng báo cáo chưa cho thấy điều đó.
- **Qualitative.md phân tầng hơn câu trong báo cáo:**
  - "8/10 rơi vào run có lỗi thật" gồm 4 run báo đúng bước có nhãn và 4 run do Claude nhận định;
  - trong 4 run có nhãn, `parallelize-graph` có quan sát trống, nên chỉ dựa vào nhãn;
  - trong 4 run nhận định, `get-bitcoin-nodes` là "vật lộn với cổng", khó gọi là lỗi.
- **Sửa:**
  - Thêm dòng B0 và một bảng có kiểm soát độ dài (mô tả, ghi là bổ sung ngoài plan).
  - Đổi "lỗi thật" thành "theo nhãn hoặc theo nhận định".
  - Bỏ "ở mọi detector" như bằng chứng.

### 7. [Medium] Giả thuyết monitor "dễ dãi" với backbone cùng nhà cung cấp: so sánh M1 bị nhiễu bởi thành phần mẫu; phát hiện không ủng hộ

- **Vị trí:** §3.7, mục backbone cùng nhà cung cấp (dòng 235–238).
- **Bằng chứng:**
  - Run S của DeepSeek **100% là TB** (196 run). Nhóm "khác" có 459/1.018 run S là SWE, tất cả là GPT-5.
  - PFA của M1 là 0,023 trên SWE so với 0,169 trên TB. Vậy "M1 ngược lại: 0,137 so với 0,068" chủ yếu là hiệu ứng thành phần.
  - So trong TB theo backbone:
    - M1: DeepSeek-V3.2 0,139; Claude 0,133; Kimi 0,179; Qwen 0,166. Không bất thường.
    - L: DeepSeek-V3.2 0,048 [0,023; 0,076]; Kimi 0,080 [0,042; 0,125]; Claude 0,094; Qwen 0,102. Thấp hơn, nhưng CI chồng với Kimi.
  - Phát hiện trên F⁺ DeepSeek **không thấp hơn**: L 0,351 so với 0,322 gộp; DeepSeek-V3.2 0,335 so với 0,340–0,378 ở các backbone TB khác. Giả thuyết "dễ dãi" dự báo phát hiện thấp hơn.
  - Run S của DeepSeek dài hơn (T trung bình 38,6 so với 29,2; B0 PFA 0,146 so với 0,078).
- **Sửa:**
  - So trong TB.
  - In cả phát hiện.
  - Hạ xuống "quan sát yếu: PFA của L trên DeepSeek-V3.2 thấp hơn các backbone TB khác, CI chồng nhau; phát hiện không thấp hơn".
  - Bỏ câu về M1.

### 8. [Medium] Báo cáo chọn lọc theo mức α: các tách scaffold và CI tính lại ở α = 0,05 bất lợi cho C₀.₅ bị bỏ

- **Vị trí:** §3.2 (dòng 86), §3.3, §3.5 (bảng dòng 138–147); cam kết "báo cáo in đủ, kể cả kết quả bất lợi" (dòng 12).
- **Bằng chứng** (`p1_scaffold`, α = 0,05):
  - C₀.₅ − M1k: Terminus2 **−0,074** [−0,130; −0,019]; mini-SWE-agent **−0,050** [−0,096; −0,005]. M1k thắng C₀.₅ trên hai scaffold.
  - C₀.₅ − Grand̄: Terminus2 −0,035 [−0,047; −0,024]; mini-SWE-agent −0,018 [−0,034; −0,002]. Cổng ngẫu nhiên thắng trên hai scaffold.
  - `recal` ở α = 0,05 cũng không được in:
    - C₀.₅ − `Gt` [−0,006; 0,113] và C₀.₅ − Grand̄ [−0,011; 0,071] đều chứa 0. Kết quả này mâu thuẫn trực tiếp với câu vòng 3 "phần còn lại 0,023 nay có ý nghĩa sau Holm".
    - Năm so sánh chính ở α = 0,05 và P2 ở α = 0,1 cũng bị bỏ.
- **Sửa:** in đủ 22 hàng `delta_detect` của `recal` và cả hai mức α của tách scaffold.

### 9. [Medium] "Lcs có phát hiện cao nhất trong mọi detector của run này: 0,427 và 0,231" sai ở α = 0,05

- **Vị trí:** §3.4, dòng 118 (và tiền đề của vòng 3, dòng 298).
- **Bằng chứng** (`metric`, all, α = 0,05): C₀.₅L2 **0,243** và CK **0,237** đều cao hơn Lcs 0,231. Trong frontier, CK1 là 0,240. Ở α = 0,1 thì Lcs cao nhất (0,427).
- **Sửa:** "cao nhất ở α = 0,1; ở α = 0,05 thấp hơn C₀.₅L2 và CK". Nhắc rằng PFA của các detector này khác nhau.

### 10. [Medium] SWE và TB: thiếu PFA theo họ task; trên SWE các detector gần như không phân biệt được

- **Vị trí:** §3.7, mục "Họ task" (dòng 224–233).
- **Bằng chứng** (`subgroup`, α = 0,1):

  | Detector | Phát hiện SWE | PFA SWE | PFA TB |
  |---|---|---|---|
  | L | 0,096 | 0,095 | 0,097 |
  | C₀.₅ | 0,100 | 0,066 | 0,156 |
  | M1 | 0,033 | 0,023 | 0,169 |
  | M1k | 0,056 | 0,021 | 0,167 |

  - Trên SWE, tỷ lệ báo động trên F⁺ sau onset xấp xỉ tỷ lệ báo động trên S. Không detector nào phân biệt rõ.
  - Trên TB, detector rẻ được báo động giả nhiều gấp khoảng 1,7 lần L, vì ngưỡng theo scaffold cho phép PFA dồn về TB.
  - Câu "gần như toàn bộ phát hiện đến từ TB" phần lớn là do 91% run F⁺ thuộc TB.
- **Sửa:**
  - Thêm cột PFA theo họ task.
  - Đổi cách viết thành "trên task SWE không detector nào phân biệt được F⁺ với S".
  - Ghi rằng so sánh LLM với detector rẻ trên TB diễn ra ở các mức PFA rất khác nhau.

### 11. [Low] Q-ceiling: "giới hạn ở α nhỏ" và "Lcs bù được phần lớn" không khớp số

- **Vị trí:** §4, gợi ý định vị (dòng 258); §3.4.
- **Bằng chứng:**
  - Ngưỡng của L nằm ở 100 trong 84/100 ô ở α = 0,1 và 85/100 ô ở α = 0,05; 15 ô còn lại ở α = 0,05 là +∞ (`threshold` của run chính).
  - Phần lợi của Lm/Lcs gần như nhau ở hai mức α: Lm 0,062 / 0,054; Lcs 0,092 / 0,099.
  - Trần điểm vì vậy ràng buộc L ở **cả** α = 0,1, không riêng α nhỏ. "Bù được phần lớn" không có điểm quy chiếu.
- **Bổ sung có ích (kiểm tra phụ):** điểm chấm lại chỉ có khoảng 12 giá trị (0, 12, 30, 35, 50, 60, 70, 75, 85, 90, 95, 100). 66% số bước là 0 và 15,5% là 100. Điều này ủng hộ cách đọc "độ phân giải".
- **Sửa:** viết "trần điểm ràng buộc L ở cả hai mức α". Nêu điểm quy chiếu khi nói "bù được" (ví dụ Lcs 0,231 so với M1k 0,220 ở α = 0,05, không kiểm định).

### 12. [Low] 6 số lệch do làm tròn hai lần; tuyên bố "391/391 khớp" vì vậy không đúng

- **Vị trí và giá trị** (báo cáo → giá trị trong bảng):

  | Vị trí | Báo cáo | Giá trị trong bảng | Đúng |
  |---|---|---|---|
  | §3.5, oracle M1k β = 0,05 | 0,281 | 0,28050 | 0,280 |
  | §3.4, C₀.₅ không `incorrect` | 0,064 | 0,063486 | 0,063 |
  | §3.4, L không `incorrect` | 0,073 | 0,072489 | 0,072 |
  | §3.7, L2 a = T | 0,132 | 0,131475 | 0,131 |
  | §3.6, cận dưới CI của R1 | 0,828 | 0,827485 | 0,827 |
  | §3.6, R5 PFA C₀.₅ α = 0,05 gốc / lại | 0,028 / 0,028 | 0,027451 | 0,027 / 0,027 |

- **Mẫu lỗi:** mọi trường hợp đều làm tròn qua 4 chữ số rồi mới tới 3 chữ số.
- **Sửa:**
  - Sửa 6 số.
  - Sửa `check_report.py`: so với **đúng ô** (section, method, scope, α, metric), làm tròn một lần từ giá trị đầy đủ.
  - Sửa câu vòng 1 (dòng 276).

### 13. [Low] Mô tả mẫu retest và R4 lệch nhẹ so với dữ liệu và plan

- **Vị trí:** §3.6, dòng 177 và bảng R4; `qcd/cascade_post.py:759`.
- **Bằng chứng:**
  - 23.589 bước gồm 23.511 bước có điểm, **69 bước không có điểm** (lỗi hoặc không parse được, không phải bị từ chối; mang điểm trước), và 9 bước bị từ chối. Lần gốc trên cùng tập có 82 bước không có điểm và 9 bước bị từ chối. Câu "được chấm lại đủ mọi bước … 9 bước bị từ chối" bỏ qua 69 bước này.
  - Plan §4H yêu cầu R4 tách "run S đổi báo động" và "run F⁺ đổi phát hiện/sớm/sót". Code gộp hai loại thành một tỷ lệ trên 561 run.
  - Hàng L2 ở α = 0,05 (R4 0,019) không được in.
- **Sửa:**
  - Ghi đủ 69 bước.
  - Hoặc tách R4 theo quần thể, hoặc ghi rõ R4 gộp S và F⁺ là lệch khỏi plan.

### 14. [Low] §3.1: "có thêm các ô vượt α" mơ hồ và thiếu

- **Vị trí:** dòng 67–72.
- **Bằng chứng:**
  - Danh sách có M1k trên OpenHands, nhưng M1k là detector của run chính, không phải detector mới.
  - Danh sách bỏ các ô ở α = 0,05: M1 trên Terminus2 0,056; M1k trên Terminus2 0,054; B0 trên mini-SWE-agent 0,067; C₀.₅L2 trên SWE-agent 0,070 [0,028; 0,121].
  - Ô vượt kỳ vọng rõ nhất trong toàn bảng là C₀.₅L2 trên SWE-agent ở α = 0,05: kỳ vọng 0,017, CI không chứa kỳ vọng.
- **Sửa:** ghi rõ "thêm" so với cái gì, và liệt kê đủ cả hai mức α.

### 15. [Low] Một số tự kiểm không lưu trong run

- **Vị trí:** §2, dòng 39 và 46.
- **Bằng chứng:**
  - "Lệch lớn nhất 7·10⁻¹⁸" của oracle không có trong `table.csv` hay `params.json`.
  - Phần tự kiểm đường vector hóa trên 18 detector chỉ được bảo đảm gián tiếp: `run_all` sẽ dừng nếu lệch.
- **Sửa:** ghi giá trị vào `params.json` ở lần chạy sau, hoặc trích log phiên.

### 16. [Low] Một số mục plan đã tính nhưng không báo cáo

- **Bằng chứng:**
  - Trung vị và IQR của (a − τ)/(T − τ + 1) (`rel_pos_*`, plan §4G);
  - CI của `post_alarm_share` (§4E);
  - phân vị theo lần rút của frontier cổng ngẫu nhiên (§4B);
  - k₀ theo scaffold (plan §8; xem mục 1).
- **Sửa:** in thêm, hoặc ghi lý do không in.

---

## Kiểm code (mục 4 của yêu cầu)

| Hàm | Kết luận |
|---|---|
| `time_gate`, `pick_k0`, `gate_rule_time` | Đúng plan §4A. k₀ = 34, mở 24,2% bước của run S pilot. Vấn đề là thiết kế (một k₀ chung), không phải code. |
| `lm`, `lcs` | Đúng §4D. Điểm LLM là số nguyên, nên `Lm` giữ thứ tự theo p_k. |
| `rand_u`, `grand_loop` | Lần rút d = 0 trùng `Grand` (code dừng nếu lệch). Cổng mở khi U < q, như `rand_w`. Grand̄ = trung bình f_r qua 5 seed × 100 lần rút. Bootstrap của Grand̄ lấy trung bình qua lần rút với cùng `Wf`. |
| `boot_seed`, `wthreshold`, `boot_counts_folds` | Đúng mô tả. Rút trong từng fold. Cùng `Wf[f]` cho vai trò test của split f và vai trò hiệu chỉnh của split f − 1. Giữ run đã chọn mỗi task (cũng là điều `one_run_per_task` tất định sẽ làm với task trùng). PFA theo trọng số task. Độ lệch xem mục 4. |
| `exact_oracle`, `oracle_seed` | Đúng: (1 − λ)·PFA(A) + λ·PFA(B) = β theo ô. Run không có bước mở không bao giờ báo động. Gán (không cộng) theo ô là đúng vì mỗi run thuộc đúng một ô. Vấn đề là PFA gộp (mục 3), không phải code. |
| `family_rows` | Sign-flip theo task, 100.000 vector seed 0, Holm trong họ 4 (P1) và họ 2 (P1/P2) ở từng α. Đã kiểm lại các p Holm từ p thô. |
| `retest_cmd` | R1 (bootstrap theo run), R2, R3, κ đúng. R4/R5 áp ngưỡng run chính lên điểm chấm lại, đúng. R4 gộp S và F⁺ (mục 13). |

Không phát hiện lỗi code làm đổi số đã báo cáo.

## Điều researcher cần biết trước khi chọn định vị

1. **Quy tắc định trước dẫn tới "bài đánh giá".** Q-clock không đạt ngưỡng. Nhưng đây là near-miss: C₀.₅ − M1k = +0,040, p thô 0,042, p Holm 0,084. Bài không được viết là "LLM monitor không hơn" (mục 2).
2. **Q-gate "có" yếu hơn bề ngoài.**
   - Nửa `Gt` chủ yếu do cổng thời gian suy biến thành luật độ dài trên mini-SWE-agent (mục 1).
   - Nửa Grand̄ chỉ đến từ OpenHands, CI tính lại chứa 0, và đảo chiều trên 2 scaffold ở α = 0,05 (mục 8).
3. **Q-robust dựa trên một công cụ chưa được kiểm chứng.** Không nên viết "L > M1 không vững" hay "C₀.₅ > M1 vững" như kết luận chắc chắn (mục 4).
4. **Oracle "matched" không khớp PFA gộp.** Mọi câu so sánh ở PFA khớp cần nói rõ là khớp theo ô (mục 3).
5. **Bộ chấm LLM có thể không dừng giữa các ngày.** Retest cho thấy lệch có hệ thống trên run S (p ≈ 0,002, hậu nghiệm). Với bài đánh giá về "LLM prefix monitor dưới kiểm soát conformal", đây là một phát hiện nội dung đáng giữ, và là hạn chế cho mọi khung định vị (mục 5).
6. **Trên task SWE, không detector nào phân biệt được.** Phần lớn kết luận thật ra là kết luận về Terminal-Bench (mục 10).
7. **Các diễn giải nhóm cần phân tầng trước khi lên bài.** Cụ thể là theo nhãn (độ dài) và theo nhà cung cấp (thành phần TB/SWE) (mục 6, 7).
