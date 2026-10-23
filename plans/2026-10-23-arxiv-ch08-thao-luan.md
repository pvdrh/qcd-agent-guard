# arXiv v1 — Plan chương 08: Thảo luận

- **Ngày lập:** 2026-10-23. **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-23. User trả lời "duyệt" ở lượt trình C3 của Task 11; lượt trình đã nói trước rằng chỉ "duyệt" thì dùng phương án (a) cho cả K1–K11 (mục 2), nên K9 là Bảng 12 kèm 2 câu và không thêm `gong2024neuralcusum`.
- **Checkpoint sau C7:** user duyệt 2026-10-23 ("duyệt") bản chương có hai chỗ khác mục 2: K4 thu hẹp phạm vi, vì căn cứ ở mục 2 bỏ sót PFA cách (a) của SWE-agent và của mini-SWE-agent ở α = 0,05; Bảng 12 dùng số có trong bài báo Failure as a Process thay cho số V1–V3 của replication package. Chi tiết ở `manuscript/review-log.md`, mục Chương 08.
- **Plan tổng:** `plans/2026-10-23-arxiv-v1.md`, Task 11. **Outline:** `manuscript/outline.md`, mục 08 (duyệt 2026-10-23).
- **Tệp sẽ tạo:** `manuscript/vi/08-thao-luan.md`.
- **Tệp sẽ sửa:** glossary, `claims.md`, `citations.md` (thêm chương 08 vào các dòng đã có), `review-log.md`.
- **Chương trước:** 02 — Nền tảng (commit `598e3ce`). Tóm tắt trình cùng plan này.
- **Riêng chương này (brief Task 11):**
  - user chọn câu chữ của từng câu diễn giải then chốt ở C3 (mục 2 dưới);
  - có thêm checkpoint ⏸ sau C7: user đọc các câu đó trong văn cảnh.

## 1. Mục tiêu và tiêu chí xong

**Mục tiêu:**
- Diễn giải trung tính kết quả chương 07 cho RQ2, RQ1, RQ3 và độ trễ: điều số liệu cho thấy và điều không cho thấy.
- Bàn hai phản biện dễ gặp đã ghi ở `docs/2026-10-22-arxiv-prep/novelty-scan.md` §5:
  - detector có thể chỉ học độ khó task hoặc độ dài run (8.2);
  - τ có hợp lệ không (8.3).
- Nêu số LLM đã công bố "theo tác giả", kèm thiết lập và lý do không so trực tiếp (8.4; #13).
- Bàn điểm vận hành và chi phí (8.5).
- Không câu nào nói phương pháp nào "tốt hơn" hay "thắng" (CLAUDE.md §4). Cụm "khác biệt có ý nghĩa" chỉ dùng khi p Holm < 0,05, như chương 07.

**Nguồn số:**
- Chỉ dùng số đã có trong:
  - run E1 `results/p4-eval/20261022-201757_seed0`;
  - run E2 `results/p4-latency/20261022-202514_seed0`;
  - báo cáo P4;
  - `docs/2026-10-22-p4-results/llm-reference.md`;
  - ghi chú đọc toàn văn.
- Mọi số có claim.
- Không tính metric mới (#21). 8.2 và 8.3 chỉ dùng các phân tích độ nhạy đã đăng ký trước (Phần B §8; amendment 2 E5) và phân tích mô tả E10.

**Ý chính theo mục:**

| Mục | Câu then chốt | Độ dài |
|---|---|---|
| 8.1 Đọc kết quả | K1 (RQ2), K2 (RQ1), K3 (A4), K4 (RQ3), K5 (độ trễ so với τ) | khoảng 500 từ |
| 8.2 Nhiễu do độ dài run và độ khó task | K6 (độ dài run), K7 (độ khó task); đối chiếu Disentangling và Traverse | khoảng 300 từ |
| 8.3 Tính hợp lệ của τ | K8 | khoảng 300 từ |
| 8.4 Số LLM đã công bố | K9 | khoảng 200 từ, cộng bảng nếu chọn |
| 8.5 Điểm vận hành và chi phí | K10, K11 | khoảng 250 từ |

- **Nguồn cho 8.2:** ghi chú Disentangling (`2610.05572`) và Traverse tr. 14.
- **Nguồn cho 8.3:**
  - định nghĩa vận hành (mục 4.2) và quy trình gán nhãn (mục 2.3);
  - Executable Prefix Values (`2610.17633`);
  - t_err, t_lock, t_obs của Failure as a Process;
  - độ nhạy 7.
- **Chuyển sang 09 (1 câu):** các giới hạn được gom theo bốn loại đe dọa.

**Ranh giới:**
- Chương 07 giữ số và kiểm định; chương 08 chỉ nêu lại số làm căn cứ, với cùng claim.
- Chương 09 liệt kê giới hạn theo loại đe dọa; chương 08 chỉ nhắc giới hạn nào đổi cách đọc một kết quả, kèm trỏ sang 09.

**Độ dài:**
- Đích 1.500 từ (outline). Ngưỡng dừng 2.100 từ (+40%).
- **Thứ tự cắt:**
  1. 8.4 bỏ bảng, còn 2 câu;
  2. 8.2 bỏ đối chiếu Traverse;
  3. 8.1 gộp K2 và K3 thành một đoạn.

**Claim:**
- Số nêu lại từ chương 07 dùng cùng nguồn và cùng mẫu claim.
- Số mới ghim vào hàng E1, mỗi số một hàng, gồm các section:
  - `metric` (bỏ lỡ, báo sớm, phát hiện-trong-3, trung vị độ trễ, M1k, A3, A4);
  - `sens5a`, `sens5b`, `sens6`, `position`, `faap`, `oracle`.
- Số LLM ghim nguyên văn vào `llm-reference.md`. Số của ghi chú đọc toàn văn ghim vào ghi chú, như chương 03.

**Trích dẫn:**
- Thêm "08" vào các dòng đã có: `zhao2026faap`, `shen2026prefixvalues`, `esfandyaridoulabi2026disentangling`, `rahman2026traverse`, `li2026codetracer`.
- Thêm `gong2024neuralcusum` nếu K3 chọn (c).
- Không có khóa mới.

**Glossary** (sửa ở C5):
- điểm vận hành (operating point);
- AUROC trong cùng đơn vị (within-unit AUROC; đơn vị là cặp model–task), nếu K7 nêu;
- t_obs (dấu hiệu quan sát được đầu tiên), nếu K8 nêu sàn quan sát được.

**Xong khi:**
- chu trình C5–C9 đạt;
- mỗi câu K đúng phương án user chọn;
- mọi số có claim và `check_numbers.py` báo lỗi: 0;
- grep C6 không còn từ khẳng định chưa giải trình;
- checkpoint sau C7 đã có ý kiến user;
- `python -m pytest -q tests/` pass; đã commit.

## 2. Câu diễn giải then chốt — user chọn ở C3

Mỗi câu kèm số làm căn cứ và 2–3 cách viết. Số ở dạng "điểm [CI 95%]" là trung bình 5 seed kèm CI bootstrap theo cụm task, như chương 07.

- **Nếu bạn chỉ trả lời "duyệt", mình dùng phương án (a) ở mọi câu.** (a) luôn là cách viết ít suy luận nhất.
- Mọi phương án đều viết theo ngôi ẩn và giữ các giới hạn đã nêu.

### K1 — RQ2 ở endpoint chính (8.1)

**Căn cứ** (mục 7.1; E1 `section=test`):
- α = 0,1, khác biệt có ý nghĩa:
  - B1: Δ = 0,163 [0,131; 0,196], p Holm = 0,00005;
  - B2: Δ = 0,089 [0,046; 0,130], p Holm = 0,00020;
  - B3: Δ = 0,049 [0,017; 0,081], p Holm = 0,00984.
- α = 0,1, không có ý nghĩa: B0 Δ = 0,030 [−0,003; 0,062] và B4 Δ = 0,039 [0,001; 0,075], cả hai p Holm = 0,08998.
- α = 0,05: có ý nghĩa với B1–B4; với B0, p Holm = 0,18996.
- Δ dương ở cả 10 so sánh của họ RQ2.

**Cách viết:**
- **(a)** "Ở endpoint chính, tỷ lệ phát hiện của M1 cao hơn B1, B2 và B3 với khác biệt có ý nghĩa; với B0 và B4, chênh lệch không có ý nghĩa sau hiệu chỉnh Holm, nên số liệu không phân biệt được M1 với hai baseline này."
- **(b)** "Endpoint chính phân biệt được M1 với ba trong năm baseline; đếm step (B0) và FSM cycle-rate (B4) cho tỷ lệ phát hiện không khác M1 có ý nghĩa."
- **(c)** "Δ dương ở mọi so sánh, nhưng chỉ ba trong năm so sánh của họ chính có p Holm < 0,05."

### K2 — RQ1: các kênh (8.1)

**Căn cứ** (mục 7.2):
- α = 0,1: p Holm của A1, A2, A3 đều là 1,00000; của A4 là 0,35700.
- α = 0,05: A1, A2, A3 có CI của Δ không chứa 0 nhưng p Holm lần lượt 0,05684; 0,05049; 0,05684.
- Ở một số ô, các biến thể có tỷ lệ phát hiện cao hơn M1 (mục 7.7).

**Cách viết:**
- **(a)** "Bỏ riêng một kênh không làm tỷ lệ phát hiện thay đổi có ý nghĩa; dữ liệu không xác định được đóng góp riêng của từng kênh."
- **(b)** "Không có bằng chứng rằng một kênh riêng lẻ là cần thiết cho tỷ lệ phát hiện của M1 ở α = 0,1."
- **(c)** Như (a), thêm một câu đánh dấu là suy luận chưa kiểm: "Một cách giải thích là các kênh mang thông tin trùng nhau, nên các kênh còn lại bù cho kênh bị bỏ."

### K3 — A4: việc cộng dồn (8.1)

**Căn cứ:**
- Δ(M1 − A4) ở α = 0,05 là 0,033 [0,012; 0,054], p Holm = 0,01128; ở α = 0,1, p Holm = 0,35700.
- Tỷ lệ phát hiện của A4 so với M1:
  - α = 0,1: 0,257 [0,224; 0,289] so với 0,276;
  - α = 0,05: 0,158 [0,131; 0,186] so với 0,191.
- A4 khác M1 cả ở phần chặn (mục 9.2).
- Mô tả, E1 `metric`: phát hiện trong 3 step sau τ ở α = 0,1 là 0,031 với A4 và 0,014 với M1.
- Neural CUSUM: theo tác giả, CUSUM nhạy với thay đổi nhỏ hơn biểu đồ kiểu Shewhart, trên dữ liệu i.i.d. (tr. 2, 20).

**Cách viết:**
- **(a)** "Ở α = 0,05, M1 phát hiện nhiều hơn A4 với khác biệt có ý nghĩa; ở α = 0,1 thì không. Vì A4 khác M1 cả ở phần chặn, hiệu này không quy riêng được cho việc cộng dồn."
- **(b)** Như (a), thêm: "Ngược lại, A4 báo trong 3 step sau τ thường hơn M1 (0,031 so với 0,014 ở α = 0,1, chỉ mô tả)."
- **(c)** Như (b), thêm một câu dẫn lập luận của Gong et al. về CUSUM so với kiểu Shewhart, ghi "theo tác giả, trên dữ liệu i.i.d.".

### K4 — RQ3: chuyển scaffold (8.1)

**Căn cứ** (mục 7.3):
- Cách (a), ngưỡng từ scaffold nguồn, PFA theo trọng số task:
  - Terminus2: 0,319 [0,254; 0,387] ở α = 0,1 và 0,218 [0,161; 0,278] ở α = 0,05;
  - mini-SWE-agent: 0,146 [0,106; 0,188] ở α = 0,1;
  - OpenHands: 0,012 và 0,000, kèm tỷ lệ phát hiện 0,088 và 0,058.
- Cách (b), hiệu chỉnh lại trên scaffold đích: PFA 0,072–0,097 ở α = 0,1 và 0,031–0,051 ở α = 0,05.
- Giới hạn (mục 9.3):
  - lưới n bị cắt: Terminus2 và SWE-agent chỉ có n = 20;
  - model RQ3 train trên ít dữ liệu hơn M1.

**Cách viết:**
- **(a)** "Ngưỡng đặt từ scaffold nguồn không giữ được PFA ở scaffold đích: PFA vượt α ở Terminus2 và mini-SWE-agent, và gần 0 ở OpenHands. Hiệu chỉnh lại trên run S của scaffold đích đưa PFA về quanh α."
- **(b)** "Trên bốn scaffold này, chuyển detector sang scaffold mới cần hiệu chỉnh lại ngưỡng; với ngưỡng hiệu chỉnh lại, PFA nằm trong 0,072–0,097 ở α = 0,1."
- **(c)** Như (a), thêm: "Điều này khớp với điều kiện của split conformal: đảm bảo chỉ đúng khi run cần giám sát cùng phân phối với tập hiệu chỉnh (mục 2.2)."

### K5 — Độ trễ so với τ (8.1)

**Căn cứ** (báo cáo P4 §7, §9; E1 `metric`; mục 4.5):
- Ở α = 0,1, tỷ lệ phát hiện trong 3 step sau τ của M1, M2, B0–B4 là 0,014–0,020; M1 có giá trị thấp nhất (0,014).
- Trung vị độ trễ của M1: 15,0 [13,3; 17,0] step ở α = 0,1 và 21,5 [18,8; 24,8] ở α = 0,05.
- Endpoint chính không phạt độ trễ.

**Cách viết:**
- **(a)** "Mọi phương pháp chủ yếu báo động muộn so với τ: ở α = 0,1, tỷ lệ báo trong 3 step sau τ chỉ 0,014–0,020, và trung vị độ trễ của M1 là 15,0 step."
- **(b)** "Endpoint chính chỉ đo việc có báo động từ τ tới cuối run. Theo tiêu chí báo trong 3 step sau τ, không phương pháp nào vượt 0,020, và M1 có tỷ lệ thấp nhất (0,014)."
- **(c)** Như (a), thêm: "Vì vậy tỷ lệ phát hiện ở chương 07 không nên đọc là khả năng báo ngay khi lỗi xảy ra."

### K6 — Độ dài run (8.2)

**Căn cứ:**
- B0: xem K1.
- Độ nhạy 5a: trên các run F⁺ mà B0 không báo động, M1 phát hiện 0,180 [0,146; 0,215] ở α = 0,1 và 0,115 [0,088; 0,143] ở α = 0,05.
- Độ nhạy 5b: theo ba nhóm độ dài của run F⁺ (tam phân vị), M1 phát hiện 0,096 [0,067; 0,128], 0,317 [0,262; 0,372] và 0,424 [0,361; 0,485] ở α = 0,1.
- M1k (thêm chỉ số step k làm feature): 0,329 so với 0,276 ở α = 0,1, chỉ mô tả.
- PFA khớp nhau, β = 0,1, phạm vi gộp, chỉ mô tả: M1 0,323 (PFA 0,075), B0 0,275 (PFA 0,082).

**Cách viết:**
- **(a)** "Một phần tín hiệu của M1 gắn với độ dài run: tỷ lệ phát hiện tăng theo độ dài, và thêm chỉ số step làm feature thì tỷ lệ phát hiện tăng. Tuy vậy, M1 vẫn phát hiện 0,180 số run F⁺ mà B0 không báo động."
- **(b)** "Số liệu chưa tách được tín hiệu của M1 khỏi độ dài run, nhưng cho thấy M1 không trùng với đếm step: trên các run F⁺ mà B0 không báo động, M1 phát hiện 0,180."
- **(c)** Viết (a) và nêu hai cách giải thích, chưa tách được: thống kê cộng dồn có nhiều step hơn để vượt ngưỡng; run dài có nhiều step sau τ hơn.

### K7 — Độ khó task (8.2)

**Căn cứ:**
- A3 (bỏ kênh bám yêu cầu, gồm các feature mô tả task):
  - p Holm = 1,00000 ở α = 0,1;
  - tỷ lệ báo sớm M1 0,066 [0,049; 0,084], A3 0,062 [0,046; 0,079] (α = 0,1);
  - cờ A20 không bật: tỷ lệ báo sớm / (báo sớm + phát hiện) của M1 là 0,193 < 0,5.
- Độ nhạy 6 (độ tương phản quanh τ): trung bình ℓ_k trên [τ, τ+4] trừ trung bình trên [τ−5, τ−1] là 1,024 [0,909; 1,144] với M1.
- Độ nhạy 9 (vị trí báo động): báo động giả trên run S dồn về cuối run. Ở M1, α = 0,1, ba khoảng cuối của a/T chiếm 0,198, 0,172 và 0,184 số báo động trên run S.
- Disentangling (theo tác giả):
  - đơn vị là cặp (model, task) (tr. 5);
  - hơn 99,93% số cặp dương–âm của AUROC gộp là cặp khác đơn vị (tr. 1, 12);
  - tác giả khuyến nghị báo AUROC trong cùng đơn vị (tr. 17).
  - Bài này không đo khả năng phân biệt trong cùng đơn vị. Đo thêm là phân tích mới, #21 không cho phép.
- Traverse (theo tác giả): cách agent thất bại phụ thuộc task và phản hồi của môi trường hơn là thiết kế harness (tr. 14).

**Cách viết:**
- **(a)** "Các phân tích đã đăng ký không cho thấy M1 dựa vào mô tả task: bỏ kênh bám yêu cầu (A3) không đổi tỷ lệ phát hiện hay tỷ lệ báo sớm. Tuy vậy, bài không đo khả năng phân biệt giữa các run của cùng một task, nên không loại trừ được việc M1 học độ khó task qua hành vi của agent."
- **(b)** Như (a), thêm: "Trong cùng một run, ℓ_k sau τ cao hơn trước τ (độ tương phản 1,024), nhưng hiệu này cũng có thể đến từ xu hướng tăng của ℓ_k theo vị trí step."
- **(c)** "Bài chưa tách được phần tín hiệu do độ khó task. Theo Disentangling, chỉ số gộp trên nhiều cặp (model, task) có thể chủ yếu phản ánh khác biệt giữa các cặp; A3 và độ tương phản quanh τ chỉ là bằng chứng một phần."

### K8 — Tính hợp lệ của τ (8.3)

**Căn cứ:**
- τ là định nghĩa vận hành (mục 4.2).
- κ = 0,73 chỉ đo trên nhãn error-critical step, trên 15% trajectory (mục 2.3).
- 13/33 nhóm trùng được gán khác nhau (mục 6.1).
- Độ nhạy 7, trên 632 run thất bại ghép được với Failure as a Process (84 task, phần TB), τ′ = t_err, α = 0,1:
  - tỷ lệ phát hiện: M1 0,285 [0,232; 0,341], B0 0,233 [0,187; 0,281];
  - trung vị độ trễ: 18,4 và 30,9 step;
  - tỷ lệ báo trước t_lock: 0,090 và 0,070;
  - sàn quan sát được t_obs − t_err: trung vị 5 step (488 run).
- Executable Prefix Values (theo tác giả):
  - 81% nhãn lỗi đầu tiên của các judge LLM (132/162) nằm sau độ giảm quyết định của xác suất thành công, hoặc ở bước xác suất này không giảm (tr. 5);
  - nhãn người chỉ từ một người gán (tr. 8).

**Cách viết:**
- **(a)** "Kết quả phụ thuộc định nghĩa điểm thay đổi. Với τ′ = t_err trên phần TB ghép được, M1 phát hiện 0,285 số run thất bại, so với 0,233 của B0 (chỉ mô tả)."
- **(b)** Như (a), thêm: "Theo Shen et al., nhãn lỗi đầu tiên do LLM hay người gán thường nằm sau bước quyết định. Nếu τ của CodeTraceBench cũng vậy, thì độ trễ tính theo τ nhỏ hơn độ trễ so với bước quyết định, và một phần báo sớm có thể là báo trước nhãn nhưng sau bước quyết định. Bài không đo được điều này."
- **(c)** "τ là định nghĩa vận hành, độ tin cậy chưa được đo trực tiếp; kết quả của bài nên đọc là khả năng phát hiện step `incorrect` đầu tiên theo nhãn của CodeTraceBench."

### K9 — Số LLM đã công bố (8.4)

**Căn cứ** (`llm-reference.md`; #13):
- CodeTracer cùng GPT-5: macro F1 định vị tập bước 48,02 (theo tác giả).
  - Theo P2 tự kiểm, công thức F1 trong README chỉ đạt tối đa 40,50 trên split `verified`. Vì vậy chưa rõ số 48,02 được tính trên split nào và theo công thức nào.
- Failure as a Process, monitor tiền tố V1–V3, tại τ* (theo tác giả):
  - recall 14,4%, 18,2%, 28,8%;
  - precision 88,3%, 82,0%, 71,9%;
  - F1 24,7%, 29,8%, 41,1%.
- Lý do không so trực tiếp: khác metric (tập bước, điểm cắt), khác dữ liệu, khác định nghĩa nhãn, và τ* chọn trên chính tập đánh giá.

**Cách trình bày:**
- **(a)** Bảng 12 viết tay như outline (nguồn, phương pháp, metric, số theo tác giả, thiết lập, lý do không so), mỗi số ghim vào `llm-reference.md`, kèm 2 câu.
- **(b)** Không bảng; 3–4 câu nêu số và lý do.
- **(c)** Chỉ nêu lý do không so trực tiếp, không nêu số.

### K10 — Điểm vận hành (8.5)

**Căn cứ** (E1 `metric`, `oracle`; mục 7.4):
- M1 ở α = 0,1: phát hiện 0,276, bỏ lỡ 0,658 [0,617; 0,700], báo sớm 0,066.
- PFA thực đạt theo trọng số task ở α = 0,1: M1 0,072; B0–B4 0,073–0,091; B1′ 0,010.
- PFA khớp nhau bằng ngưỡng oracle, chỉ mô tả:
  - β = 0,1, phạm vi gộp: M1 0,323, M2 0,280, B0 0,275, B3 0,260, B4 0,258, B2 0,214, B1 0,128;
  - β = 0,05: M2 0,214, M1 0,212, B0 0,202.

**Cách viết:**
- **(a)** "Ở α = 0,1, M1 không báo động trên khoảng hai phần ba số run F⁺ (bỏ lỡ 0,658). Giá trị sử dụng của điểm vận hành này phụ thuộc chi phí của báo động giả và của bỏ lỡ trong từng cách dùng, mà bài không đo."
- **(b)** Như (a), thêm: "Khi PFA được đặt khớp bằng ngưỡng oracle, M1 có điểm ước lượng cao nhất ở β = 0,1 và gần bằng M2 ở β = 0,05 (0,212 so với 0,214). Đây chỉ là mô tả, vì ngưỡng oracle không triển khai được."
- **(c)** "PFA thực đạt khác nhau giữa các phương pháp ở cùng α danh nghĩa (0,072 với M1, 0,073–0,091 với B0–B4 ở α = 0,1). Vì vậy endpoint chính không đặt các phương pháp ở cùng mức báo động giả; Bảng 9 đặt PFA khớp nhau ở dạng mô tả."

### K11 — Độ trễ tính toán (8.5)

**Căn cứ** (mục 7.6; Phần B §7):
- Phát lại 2.765 run trên một laptop, chỉ đo M1: p95 21,88 ms, p99 40,95 ms mỗi step.
- RQ4 đặt ngân sách p95 ≤ 200 ms mỗi tool call cho plugin. RQ4 thuộc P5, chưa đo.

**Cách viết:**
- **(a)** "Độ trễ đo bằng phát lại (p95 21,88 ms mỗi step) nhỏ hơn ngân sách p95 ≤ 200 ms của RQ4. Tuy vậy, đây chưa phải số của plugin: phép đo chưa gồm adapter đọc payload và hook (P5)."
- **(b)** "Chưa trả lời được RQ4: phép đo hiện có là phát lại trên một laptop, chỉ cho M1, chưa gồm adapter và hook."
- **(c)** Như (a), thêm: "Bài không có số tài nguyên của baseline, nên đánh đổi giữa tỷ lệ phát hiện và chi phí tính chỉ có số của M1."

## 3. Giả định và ẩn số

1. **Câu chữ K1–K11:** user chọn ở C3. Đây là ẩn số duy nhất chặn bước viết.
2. **Claim cho số mới:**
   - Các section `sens5a`, `sens5b`, `sens6`, `position`, `faap`, `oracle` đều có trong `table.csv` của E1. Hàng tổng hợp (cột `seed` trống) lọc được theo section, method, metric, scope, alpha.
   - C5 viết claim trước khi viết câu. Lọc nào ra khác đúng 1 hàng thì xử lý theo điểm dừng 1.
3. **Định nghĩa của độ nhạy 7** (`qcd/p4_eval.py`, hàm `faap_section`; amendment 2 E5.6):
   - mẫu số là run thất bại (F⁺ và F⁰) ghép được với 1 ≤ t_err ≤ T;
   - "báo trước t_lock" là a < t_commit;
   - sàn quan sát được tính trên 488 run có cả t_err và t_surface.
   - Tên mốc dùng theo bài Failure as a Process: t_lock (`t_commit` trong repo), t_obs (`t_surface`). Căn cứ là ghi chú `2607.09510-failure-as-a-process.md`, dòng 72–73.
   - Nhãn FaaP chỉ dùng để đánh giá; chương chỉ nêu số tổng hợp (#11).
4. **Không phân tích mới (#21):** AUROC trong cùng đơn vị của Disentangling không được tính; chương chỉ nêu đây là điều bài chưa đo.
5. **Số của K7, độ nhạy 9:** chương nêu từng khoảng a/T có claim, không nêu tổng tự cộng.
6. **Bảng 12:** đánh số tạm theo thứ tự viết; đánh số lại ở Task 15–16.

## 4. Phương án trình bày đã cân nhắc

| Phương án | Ưu | Nhược | Chọn |
|---|---|---|---|
| A. Theo outline 8.1–8.5; câu then chốt do user chọn | Đúng brief Task 11 và CLAUDE.md §4 | Cần một lượt user chọn | **Chọn** |
| B. Gộp 8.2 và 8.3 vào chương 09 | Ngắn | Chương 09 là danh sách đe dọa; outline đặt diễn giải ở 08 | Không |
| C. Claude viết sẵn một cách diễn giải, user sửa sau | Nhanh | Trái brief Task 11 và CLAUDE.md §4 | Không |

## 5. Các bước

- **C3 ⏸:**
  - user chọn K1–K11 (mặc định (a));
  - user duyệt plan và nhận xét chương 02.
- **C4:** không có code. Rút số và viết claim trước, mỗi số một claim; chạy `check_numbers.py` để chắc mỗi lọc ra đúng 1 hàng.
- **C5:**
  - glossary;
  - thêm "08" vào các dòng citation;
  - viết chương, mỗi câu một dòng.
- **C6–C7:** theo plan tổng. Vòng 1 đối chiếu từng câu có số với claim hoặc nguồn.
- **⏸ sau C7:** trình các câu K trong văn cảnh (trích đoạn của chương) và chờ ý kiến user.
- **C8–C9:** pytest, commit.
- **Sau đó:** task-done Task 11; sang Task 12, làm C1–C2 cho chương 09; dừng ở C3 của chương 09.

## 6. Điểm dừng

- **Số không ghim được claim** (lọc ra 0 hoặc nhiều hàng): bỏ số đó hoặc báo user, không tự tính.
- **Câu mang tính kết luận nằm ngoài K1–K11:** đưa vào checkpoint sau C7 để user chọn.
- **Phản biện chỉ trả lời được bằng phân tích mới:** không làm (#21); ghi giới hạn, trỏ sang 09.
- **Quá dài:** sau 3 bước cắt vẫn hơn 2.100 từ thì báo user trước khi review.

## 7. Pre-mortem

- **Nguy cơ chính: câu diễn giải vượt số liệu.** Ví dụ: ngụ ý M1 hơn B0 hay B4 ở endpoint chính; đọc tỷ lệ phát hiện là "phát hiện sớm"; đọc PFA khớp nhau như kết quả triển khai được.
  - Đã phòng:
    - K1–K11 do user chọn;
    - grep C6;
    - cụm "khác biệt có ý nghĩa" chỉ dùng cho p Holm < 0,05;
    - checkpoint sau C7.
- **Nguy cơ thứ hai: lẫn số tự đo với số "theo tác giả".**
  - Đã phòng: số của công trình khác chỉ ở 8.2–8.4, luôn ghi "theo tác giả", ghim vào ghi chú hoặc `llm-reference.md`.
- **Nguy cơ thứ ba: trượt sang phân tích mới khi trả lời phản biện về độ khó task.**
  - Đã phòng: giả định 4 và điểm dừng 3.

## 8. Review 3 vòng (dạng gọn)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| Số của K1–K5 | Chương 07 (7.1–7.3) và claim của chương 07; E1 `section=metric` cho phát hiện-trong-3, trung vị độ trễ, A4 | Khớp; rút lại bằng pandas trên `table.csv` ngày 2026-10-23 |
| Số của K6, K7 | E1 `sens5a`, `sens5b`, `sens6`, `position`, `metric` (báo sớm của A3); báo cáo P4 §1.4 (A20 = 0,193) | Khớp |
| Số của K8 | E1 `faap`; mẫu số theo `qcd/p4_eval.py` `faap_section` | Khớp; n = 632 run, 84 task; sàn 488 run |
| Số của K9 | `llm-reference.md` §1, §2.1 | Khớp |
| Số của K10 | E1 `metric` (bỏ lỡ, PFA), `manuscript/tables/bang-pfa-khop-nhau.md` | Khớp |
| Số của K11 | Chương 07 (7.6), Phần B §7 (RQ4) | Khớp |
| Số theo tác giả (Disentangling, Traverse, EPV) | Ghi chú tr. 1, 12, 17; Traverse tr. 14; EPV tr. 5, 8 | Khớp |

### Vòng 2 — Thẩm định

- **Đủ năm mục của outline 08.** Có bảng tham chiếu LLM nếu K9 chọn (a). Thuật ngữ "điểm vận hành" vào glossary.
- **Đủ yêu cầu riêng của brief Task 11:**
  - mỗi câu then chốt có 2–3 cách viết và số làm căn cứ;
  - có checkpoint sau C7;
  - mọi số có claim;
  - đủ năm nội dung: diễn giải trung tính, độ khó task, τ, số LLM, điểm vận hành.
- **Nhất quán:**
  - chương 07: không thêm kiểm định, không đổi số;
  - chương 04 (4.5): endpoint không phạt độ trễ;
  - chương 02 (2.2): điều kiện cùng phân phối;
  - chương 03: Disentangling, EPV, Traverse;
  - #13 (số LLM), #19 (danh sách 7.7 là phần trình bày), #20, #21.
- **Có phương án đơn giản hơn không:** phương án C nhanh hơn nhưng trái brief.

### Vòng 3 — Phản biện

1. **"M1 không khác B0 có ý nghĩa; detector có hơn đếm step không?"** K1 nêu đúng kết quả kiểm định. K6 nêu các số mô tả có liên quan (độ nhạy 5a, PFA khớp nhau) mà không biến chúng thành kết luận.
2. **"Detector chỉ học độ khó task?"** K7 nêu phần bằng chứng có (A3, độ tương phản quanh τ) và phần chưa đo (AUROC trong cùng đơn vị).
3. **"τ không đáng tin thì kết quả còn nghĩa gì?"** K8 nêu kết quả theo τ′ = t_err và giới hạn của nhãn. Bàn tiếp ở 9.2.
4. **"Tỷ lệ phát hiện 0,276 có dùng được không?"** K10 nêu tỷ lệ bỏ lỡ và nói rõ bài không đo chi phí của từng cách dùng.
5. **"Vì sao CUSUM?"** K3 nêu kết quả A4 ở cả hai mức α, kèm cái giá về độ trễ.
