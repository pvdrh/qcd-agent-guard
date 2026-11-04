# Quy tắc làm việc — Paper nghiên cứu CNTT (đề xuất mô hình + so sánh với baseline)

## 0. Bối cảnh đề tài
- Đề tài: mô hình quickest change detection (QCD) kiểm tra chất lượng mã nguồn do AI coding agent sinh ra, chạy ở tầng harness/eval; đóng góp chính là mô hình được train để phù hợp ràng buộc realtime/nhẹ của harness; đóng gói thành Claude Code plugin (hook + skill) và publish lên marketplace.
- Trong file này, "luận văn"/"chương" hiểu là bản thảo paper/các mục của paper; "GVHD"/"hội đồng" hiểu là người hướng dẫn/reviewer.
- Paper tham khảo gốc: `paper/` (AgentPack 2509.21891, AIDev 2602.09185, SWE-chat 2604.20779).
- Cấu trúc thư mục:
  - `qcd/` — package code (pipeline dữ liệu P1; feature, detector, baseline P2); `tests/` — test pytest (`python -m pytest -q tests/`).
  - `results/` — kết quả run; `data/raw/` và `data/processed/` là junction sang D:, không commit (script tải + checksum: `qcd/download.py`).
  - `docs/` — tài liệu khảo cứu theo ngày (§11); `plans/` — kế hoạch từng đầu việc (§5).
  - `manuscript/` — bản thảo paper (bản Việt `vi/`, script kiểm số `scripts/check_numbers.py`; design arXiv §5.1).
- **Sổ quyết định (nguồn sự thật):** `docs/2026-10-19-advisor-decisions/decisions.md` — mọi quyết định có đánh số (#0 trở đi, số mới nhất xem cuối file). Đọc file này trước khi làm việc lớn.
- **Glossary thuật ngữ:** `docs/2026-10-19-terminology/glossary.md` — tra và tuân theo khi viết, không tự đặt cách dịch mới.
- Trạng thái (cập nhật 2026-10-26): đã chốt #0–#25 (hướng đề tài, change, tín hiệu, song ngữ, tạp chí SE, arXiv, ràng buộc $0/không người gán nhãn, thiết kế mô hình, dataset chính CodeTraceBench, kết quả P0 = GO, amendment 1 cho Phần A, thiết kế P2, sửa baseline/feature sau code review P2, quy tắc màn hình Terminus2 và giữ B4 sau review cuối P2, thiết kế P3 và amendment 1 cho Phần B, ghi nhận PFA điểm > α của baseline sau P3, thiết kế P4 và amendment 2 cho Phần B, xếp loại hai thay đổi sau E1 của P4, duyệt báo cáo P4, phạm vi và cách làm bản arXiv v1); tạp chí cụ thể chờ ý kiến GVHD (Q5); plan nghiên cứu `plans/2026-10-20-research-plan-codetracebench.md` đã duyệt 2026-10-20 (thay plan v1 `plans/2026-10-20-research-plan.md`); P0 xong (`docs/2026-10-20-p0-probe/report.md`); P1 xong (package `qcd/`, data card `docs/2026-10-20-p1-data-pipeline/data-card.md`); P2 xong (`docs/2026-10-21-p2-design/`, plan thực thi `plans/2026-10-21-p2-implementation.md`): pre-registration Phần B **đã chốt**, commit `36dbd4c`, code ghim `a18de8c`. Từ đây mọi thay đổi thủ tục đánh giá phải viết thành amendment (Phần B §10). P3 chạy xong 2026-10-22 (thiết kế `docs/2026-10-21-p3-design/`, #16, kèm amendment 1 cho Phần B; plan thực thi `plans/2026-10-21-p3-implementation.md`; run `results/p3-tune/…` và `results/p3-final/20261022-003359_seed0`): không điểm dừng nào kích hoạt theo thủ tục (seed 0 quyết định; seed 1–2 có kích hoạt ở B1 / mini-SWE-agent / α = 0,1, xem mục P3 của plan tổng thể); P3 không tính metric nào trên fold test. Thiết kế P4 duyệt 2026-10-22 (`docs/2026-10-22-p4-design/`, #18, kèm amendment 2 cho Phần B); plan thực thi `plans/2026-10-22-p4-implementation.md`. P4 chạy xong 2026-10-22 (run `results/p4-ablate-tune/…`, `results/p4-ablate-final/…`, `results/p4-rq3/…`, `results/p4-eval/20261022-201757_seed0`, `results/p4-latency/20261022-202514_seed0`; trạng thái chi tiết ở mục P4 của plan tổng thể): báo cáo số liệu `docs/2026-10-22-p4-results/report.md`, user duyệt 2026-10-22 (#20). Đang chuẩn bị bản arXiv v1 (#21): thiết kế `docs/2026-10-22-arxiv-prep/design.md` (bản Việt RQ1–RQ3 viết trước, mỗi chương có plan riêng, tạp chí chờ GVHD); plan thực thi `plans/2026-10-23-arxiv-v1.md` duyệt 2026-10-23, đang thực thi (native, nhánh main). Amendment 3 (#24) xong 2026-10-26: X1–X5 ở `results/p4-amend3-*`, báo cáo `docs/2026-10-26-amendment-3/report.md`, đã vào bản Việt; user chọn phương án A ở D3 (#25, amendment 4: cách đọc G1 cho A_ngắn, chốt sau khi đã thấy số). Ngày 2026-10-26 user chọn làm P5 trước v1 (#26): thiết kế `docs/2026-10-26-p5-design/design.md` (plugin Claude Code + RQ4, amendment 5), plan `plans/2026-10-26-p5-plugin-rq4.md`; plan arXiv tạm dừng ở Task 17 bước 3. Spike P5 xong (`docs/2026-10-26-p5-design/spike.md`); amendment 5 của Phần B (RQ4) chốt 2026-10-27 (#27), từ khi tải đợt 2 chỉ được sửa lỗi code. Sau đó (#28–#31): đóng băng code P5 (#29), duyệt báo cáo RQ4 (#30), bỏ phép đo phiên thật qua amendment 6 (#31); plan P5 chờ Task 15. Ngày 2026-11-02 làm X6 (learning curve của M1, amendment 7, #32): báo cáo `docs/2026-11-02-learning-curve/report.md`, user duyệt 2026-11-02 (#33); X6 có vào bản thảo hay không và amendment 8 chưa quyết. **Ngày 2026-11-02 user giao toàn quyền đổi hướng (#34):**
  - hướng mới là bộ giám sát hai tầng: M1 mở cổng → DeepSeek chấm prefix, ngưỡng conformal cho cả chuỗi;
  - plan `plans/2026-11-03-llm-cascade.md`;
  - kết quả (#35): run `results/cascade-eval/20261103-013308_seed0`, báo cáo `docs/2026-11-03-llm-cascade/report.md` user duyệt 2026-11-03 (#36);
  - không nạp thêm tiền DeepSeek (#36), nên plan điểm liên tục `plans/2026-11-03-llm-continuous-score.md` không chạy;
  - bản thảo tiếng Anh theo hướng mới ở `manuscript/en/` (bản đầy đủ, giữ làm hồ sơ);
  - bản nộp 15 trang hai cột (#37): `manuscript/en-short/main/` (13 trang) và tài liệu bổ sung `manuscript/en-short/supplement/`; dựng PDF bằng `python -X utf8 manuscript/scripts/build_pdf.py <thư mục>` (ra `manuscript/build/`; chỉ commit hai PDF `en-short-main.pdf`, `en-short-supplement.pdf` và hai gói LaTeX cho Overleaf `en-short-*-overleaf.zip` — `main.tex` + `refs.bib` + hình, biên dịch bằng XeLaTeX);
  - review độc lập 5 người (`docs/2026-11-03-paper-review/`) cho major revision; user chọn làm Bậc 2 trước khi định vị lại (#38): plan `plans/2026-11-03-post-review-analyses.md`, run `results/cascade-post/20261103-162445_seed0` và `results/cascade-retest/20261103-175059_seed0`, báo cáo `docs/2026-11-03-post-review/report.md`; user chọn định vị B, bài đánh giá lấy M1k làm comparator rẻ chính (#39); run bổ sung cho các số [KTP] (plan `plans/2026-11-03-ktp-supplement.md`, duyệt 2026-11-03): `results/cascade-supp/20261103-185251_seed0` và `results/cascade-retest/20261103-185306_seed0`, báo cáo Bậc 2 bản 3; bản thảo theo B (#40, plan `plans/2026-11-03-manuscript-b.md`): `manuscript/en-short/` 15 trang + bổ sung, review ở `docs/2026-11-03-manuscript-b/review.md`; sau đó (#41) thu hẹp tiêu đề, không phát hành code, bài không ghi phần AI làm (tác giả phải tự kiểm mã hóa 30 run trước khi nộp), hai phân tích reviewer đề nghị (#42, plan `plans/2026-11-04-reviewer-analyses.md`): run `results/cascade-rev/20261104-094545_seed0` và `results/cascade-revx/20261104-095756_seed0`, hiệu chỉnh theo scaffold × họ task đảo chiều so sánh với M1k ở α = 0,1 (phần lớn hay một phần nhờ báo động cuối run tùy mốc cắt), user chọn đo thêm rồi sửa định vị, bản thảo đã sửa (15 trang); kết luận chính (#43): lợi thế của monitor LLM so với detector rẻ không bền; lưới độ bền (#44, plan `plans/2026-11-04-robustness-grid.md`, run `results/cascade-grid/20261104-154601_seed0`): không monitor LLM nào hơn M1k ở mọi lựa chọn, so sánh phụ thuộc cách nhóm hiệu chỉnh và cách đếm báo động cuối run, bản thảo viết lại, phụ lục S5 dịch kế hoạch; tiêu đề "When Does an LLM Monitor Beat a Clock-Aware Detector?"; còn chờ trích dẫn, Q5, kiểm 30 run;
  - plan P5 và plan arXiv dừng hẳn.
- Dữ liệu thô đặt ở ổ D: (ổ E: chỉ còn ~16 GB trống), xem decisions #7.

## 1. Tính chính xác học thuật
- Mọi claim/số liệu/trích dẫn phải có nguồn kiểm chứng được (DOI, link, tác giả-năm); không bịa nguồn.
- Không tự suy diễn số liệu thực nghiệm; nếu chưa chạy thí nghiệm thật, phải nói rõ là giả định/minh họa.
- Phân biệt rõ fact đã kiểm chứng, suy luận logic, và ý kiến cá nhân trong văn bản.
- Thuật ngữ chuyên ngành dùng nhất quán theo glossary (§0).
- Mọi citation Claude đưa ra phải được user tự tra cứu và xác nhận tồn tại trước khi đưa vào bản nộp — không tin tưởng citation do Claude sinh ra.

## 2. Cấu trúc & phương pháp luận
- Mỗi chương nêu rõ: câu hỏi nghiên cứu → phương pháp → kết quả → thảo luận, liên kết logic giữa các phần.
- Giả thuyết/đề xuất phải có cơ sở lý thuyết hoặc lit review hỗ trợ trước khi đưa ra.
- Kết luận không được vượt quá phạm vi dữ liệu/kết quả đã trình bày (tránh overclaim).
- Khi so sánh với công trình liên quan, nêu rõ tiêu chí so sánh và giới hạn của so sánh đó.
- Nêu rõ giới hạn (limitations) của phương pháp/đóng góp, không né tránh.

## 3. Thực nghiệm so sánh thuật toán
- Định nghĩa rõ: bài toán, tập thuật toán so sánh (baseline + đề xuất), lý do chọn từng thuật toán.
- Metric đánh giá định nghĩa trước khi chạy thực nghiệm; không đổi metric sau khi thấy kết quả có lợi.
- Dataset: nêu rõ nguồn, kích thước, cách chia train/test, khả năng reproduce.
- Ghi lại đầy đủ môi trường chạy (hardware, ngôn ngữ, thư viện, phiên bản).
- Baseline phải được tune tham số hợp lý, không để chạy mặc định trong khi thuật toán đề xuất được tối ưu kỹ.
- Nếu implement lại baseline thay vì dùng code gốc, phải nêu rõ và validate lại bằng kết quả đã công bố (nếu có).
- Với yếu tố ngẫu nhiên (seed, khởi tạo...): chạy nhiều lần, báo cáo trung bình + độ lệch chuẩn, không chỉ 1 lần chạy đẹp nhất.
- Không kết luận "A tốt hơn B" chỉ từ chênh lệch nhỏ mà không có kiểm định thống kê khi cỡ mẫu cho phép.
- Phân tích cả trade-off (độ chính xác vs. thời gian/tài nguyên...), không chỉ chọn chiều thắng để PR cho đề xuất.
- Nêu rõ trường hợp thuật toán đề xuất thua kém baseline (nếu có) — không chỉ show kết quả có lợi.

## 4. Rule cho Claude khi hỗ trợ
- Số liệu benchmark/thời gian chạy/độ chính xác phải lấy từ run thật đã lưu trong `results/` (hoặc run user tự chạy); Claude không tự sinh số liệu minh họa rồi để lẫn như dữ liệu thật.
- Code thực nghiệm phải chạy được thật (không phải pseudo-code) trước khi đưa vào luận văn.
- Khi trích số liệu benchmark từ paper gốc (không tự chạy lại), ghi rõ "theo [tác giả, năm]" để phân biệt với số liệu tự đo.
- Claude không tự quyết định thuật toán nào "thắng" trong phần discussion — chỉ trình bày số liệu khách quan, kết luận thuộc về người viết.
- Không tự nhận "đã hoàn thành/đã đúng" khi chưa có bằng chứng verify được (chạy code thật, trích dẫn thật).

## 5. Plan trước khi làm việc lớn
- Trước khi viết 1 chương mới hoặc chạy thực nghiệm mới: plan trước, xin xác nhận, không viết thẳng full draft. Mục tiêu của plan là trả chi phí suy nghĩ **trước** khi làm, thay vì trả chi phí sửa **sau** khi làm.
- Một plan chỉ được coi là xong khi có đủ các phần sau (thiếu phần nào thì chưa được trình duyệt):
  1. **Mục tiêu + tiêu chí nghiệm thu (Definition of Done):** kết quả trông như thế nào thì gọi là xong, kiểm chứng bằng gì (file nào, bảng nào, test nào) — định nghĩa trước khi làm, không định nghĩa lại sau khi thấy kết quả.
  2. **Giả định & ẩn số:** liệt kê rõ điều đang giả định và điều chưa biết. Ẩn số nào ảnh hưởng thiết kế phải được giải quyết **trước khi thực thi** (hỏi user, đọc code/tài liệu, hoặc thử nghiệm nhỏ rẻ tiền) — không để lộ ra giữa chừng rồi vá.
  3. **Phương án đã cân nhắc:** nếu có nhiều cách tiếp cận, ghi các phương án + trade-off + lý do chọn (theo §9); nếu chỉ có một cách hợp lý, ghi một câu vì sao.
  4. **Các bước có checkpoint:** chia bước sao cho mỗi bước có đầu ra kiểm chứng được; ghi rõ bước nào phụ thuộc bước nào; bước đắt (nhiều giờ CPU, viết dài) đặt sau các bước rẻ có thể phủ quyết nó.
  5. **Chi phí ước lượng & điểm dừng:** việc tốn kém (chạy nhiều giờ, viết cả chương) ước lượng chi phí và nêu điều kiện dừng sớm nếu kết quả trung gian cho thấy hướng sai.
  6. **Pre-mortem 1 đoạn:** "nếu plan này thất bại thì khả năng cao nhất là vì gì" — và plan đã phòng điều đó ở bước nào.
- Plan viết xong phải qua review 3 vòng (§6) trước khi trình user duyệt — đặc biệt vòng 2 (thẩm định ý tưởng): bắt lỗi thiết kế ở khâu plan rẻ hơn nhiều so với sửa sau khi đã thực thi.
- Trong khi thực thi, nếu phát hiện điều làm plan sai (giả định đổ, phát sinh ẩn số mới, phạm vi phình): **dừng lại, cập nhật plan, xin duyệt lại** — không âm thầm làm tiếp rồi báo sau.
- Việc lớn (đổi hướng nghiên cứu, đổi phương pháp so sánh) phải dừng lại xin ý kiến, không tự ý mở rộng phạm vi.
- Mọi plan (implementation, outline chương, kế hoạch thực nghiệm...) lưu thành file `.md` trong `E:\paper_ai\plans`, đặt tên `YYYY-MM-DD-slug.md` (ví dụ: `2026-09-21-simulation-harness.md`), slug ngắn gọn, kebab-case. Plan đã duyệt thì ghi ngày duyệt vào đầu file; plan bị thay thế thì ghi rõ bị thay bởi plan nào, không xóa.

## 6. Tự review 3 vòng trước khi giao
- Phạm vi áp dụng: nội dung sẽ vào luận văn hoặc báo cáo gửi GVHD (chương/mục, bảng số liệu, hình, phân tích kết quả) **và plan trước khi trình duyệt** (§5). Sửa câu chữ nhỏ, format, việc phụ trợ thì không cần.
- 3 vòng làm riêng, tuần tự, không gộp; mỗi vòng ghi kết quả cụ thể, không khai "đạt" suông:
- **Vòng 1 — kiểm tra đúng/sai, có bằng chứng.** Mỗi mục ghi kết quả kèm bằng chứng đối chiếu (file/run/dòng nào):
  1. Số liệu trong văn bản khớp bảng/hình/file `results/` — ghi rõ đã đối chiếu run nào.
  2. Trích dẫn tồn tại; citation user chưa tra đã đánh dấu "chưa xác minh".
  3. Công thức/logic đúng; kết luận không vượt quá dữ liệu (overclaim).
  4. Số liệu là user tự chạy hay Claude minh họa — đã ghi rõ.
- **Vòng 2 — thẩm định ý tưởng & thiết kế.** Soi vào cách tiếp cận, không chỉ vào chi tiết:
  1. Cách tiếp cận/thiết kế này có hợp lý không, có phương án đơn giản hơn đạt cùng mục tiêu không?
  2. Với plan: đủ 6 phần theo §5 chưa, tiêu chí nghiệm thu có đo được thật không, ẩn số nào chưa được giải quyết mà vẫn để lọt xuống bước thực thi?
  3. Với nội dung thực nghiệm: thiết kế có lỗ hổng phương pháp luận không (leakage, đổi metric sau khi thấy số, baseline chưa tune, so sánh không cùng điều kiện — đối chiếu §3)?
  4. Ý tưởng có nhất quán với định vị đóng góp và các quyết định đã chốt trong `decisions.md` không — đối chiếu quyết định số mấy?
- **Vòng 3 — phản biện (devil's advocate).** Trả lời từng câu bằng nội dung cụ thể, không trả lời chung chung "không có vấn đề":
  1. Nếu là phản biện trong hội đồng, câu hỏi khó nhất về phần này là gì? Phần này trả lời được chưa, hay cần thêm limitation?
  2. Giả định nào chưa được kiểm chứng, edge case nào chưa xét?
  3. Có mâu thuẫn với chương khác không?
  4. Có chỗ nào "nghe xuôi tai nhưng chưa có bằng chứng" không?
- Kết quả 3 vòng ghi kèm khi giao: vấn đề đã sửa gì, giới hạn nào còn lại. Phát hiện vấn đề thì sửa hoặc nêu rõ giới hạn, không im lặng bỏ qua.
- Với chương hoàn chỉnh trước khi gửi GVHD: chạy thêm một lượt review độc lập bằng skill `academic-research-skills:academic-paper-reviewer` hoặc subagent riêng (context sạch, không bị neo theo mạch viết của phiên hiện tại).

## 7. Song song hóa bằng sub agent
- Khi có nhiều tác vụ độc lập (vd: tìm/tổng hợp nhiều nguồn tài liệu khác nhau, review nhiều chương song song, khảo sát nhiều thuật toán baseline khác nhau không phụ thuộc lẫn nhau), ưu tiên dùng nhiều sub agent chạy song song thay vì làm tuần tự để tăng tốc độ.
- Chỉ song song hóa các việc thực sự độc lập (không chia sẻ state, không phụ thuộc kết quả của nhau); việc có thứ tự logic bắt buộc (vd: outline → viết → review) vẫn phải làm tuần tự.
- Sau khi các sub agent hoàn thành, phải tự tổng hợp và kiểm tra tính nhất quán giữa các kết quả (thuật ngữ, số liệu, văn phong) trước khi gộp vào luận văn — tránh mỗi phần một giọng văn khác nhau.
- Không lạm dụng sub agent cho việc đơn giản, 1 bước — chỉ dùng khi thực sự có nhiều nhánh việc độc lập đáng kể.

## 8. Skills & agent nên dùng
- Lit review, fact-check nguồn, khảo sát thuật toán liên quan: dùng skill `academic-research-skills:deep-research`.
- Lập outline chương, kiểm tra trích dẫn: dùng skill `academic-research-skills:academic-paper` (mode `plan`/`outline`/`lit-review`/`citation-check`).
- Tự phản biện trước khi nộp thật: dùng skill `academic-research-skills:academic-paper-reviewer`.
- Debug code thực nghiệm/model bị lỗi (kể cả lỗi "âm thầm" như loss giảm nhưng model sai, data leakage, shape mismatch): dùng skill `superpowers:systematic-debugging` thay vì sửa mò.
- Viết code cài đặt thuật toán/pipeline dữ liệu (data loading, preprocessing, shape/NaN/leakage check): dùng skill `superpowers:test-driven-development` — test nhắm vào pipeline xử lý dữ liệu, không phải vào output của model (model không có "đúng/sai" tất định để assert).
- Trước khi báo bất kỳ phần thực nghiệm nào "đã xong": dùng skill `superpowers:verification-before-completion`.
- Trước khi quyết định thiết kế thí nghiệm/chọn baseline/chọn kiến trúc model: dùng skill `superpowers:brainstorming`.
- Review code thực nghiệm/training pipeline trước khi lấy số liệu đưa vào luận văn: dùng skill `code-review`.
- Khám phá/làm sạch/thống kê mô tả dataset dạng bảng (SWE-chat, AIDev, trajectory SWE-bench sau khi export): dùng skill `xlsx`.
- Vẽ biểu đồ: benchmark (accuracy/runtime), loss curve, confusion matrix, ROC/PR curve, ARL curve, QQ-plot/ACF — dùng skill `dataviz`.
- Vẽ sơ đồ kiến trúc/luồng xử lý thuật toán hoặc pipeline dữ liệu/model: dùng skill `diagram-design`.
- Tìm kiếm nhanh code/tài liệu trong repo: dùng agent `Explore`.
- Tác vụ nghiên cứu/tổng hợp độc lập, chạy song song (theo mục 7): dùng agent `general-purpose`.
- Các agent nội bộ của ARS (`research_architect_agent`, `synthesis_agent`, `report_compiler_agent`) tự động được gọi khi chạy `academic-pipeline`/`academic-paper` full mode, không cần gọi tay.

## 9. Hỏi lại khi thông tin mơ hồ hoặc cần ra quyết định
- Khi yêu cầu của user còn mơ hồ, thiếu thông tin cần thiết, hoặc có thể hiểu theo nhiều cách khác nhau: hỏi lại để làm rõ trước khi làm, không tự đoán rồi làm theo hướng có thể sai.
- Khi cần ra quyết định có ảnh hưởng đến luận văn (chọn hướng nghiên cứu, chọn dataset, chọn baseline, đổi phạm vi, đổi cấu trúc chương...) mà có nhiều phương án hợp lý: trình bày trade-off của từng phương án và hỏi user chọn, không tự quyết định âm thầm rồi thông báo sau.
- Quyết định đã chốt (kể cả quyết định tạm chờ GVHD xác nhận) phải ghi vào `docs/2026-10-19-advisor-decisions/decisions.md`, đánh số tiếp theo, kèm phương án, lý do và hệ quả cho plan liên quan.
- Ngoại lệ: việc nhỏ, có thể đảo ngược dễ dàng (sửa câu chữ, format, việc rõ ràng chỉ có một cách làm hợp lý) thì có thể tự làm và báo lại, không cần hỏi trước.
- Khi không chắc chắn về một fact/số liệu/trích dẫn, không tự bịa hoặc đoán — nói rõ "chưa xác minh" và hỏi user hoặc đề xuất cách kiểm chứng.

## 10. Văn phong học thuật
- Formal, khách quan; tránh ngôn ngữ cảm thán/quảng cáo ("vượt trội", "hoàn hảo", "tốt nhất") trừ khi có số liệu chứng minh kèm theo.
- Ngôi viết nhất quán theo quy định của trường (tạm thời: ngôi ẩn, xem decisions #1).
- Câu ngắn gọn, mỗi đoạn 1 ý chính, tránh câu ghép quá dài.
- Thuật ngữ tiếng Anh chuyên ngành giữ nguyên hoặc chú thích tiếng Việt nhất quán theo glossary (§0).
- Không dùng văn phong "chatty" của AI (không mở đầu kiểu "Chắc chắn rồi!", không thừa lời) trong nội dung đưa vào luận văn.

## 11. Lưu trữ tài liệu khảo cứu
- Mọi tài liệu khảo cứu (paper, note, bản tổng hợp, kết quả research...) đều phải lưu trong thư mục `E:\paper_ai\docs`.
- Mỗi ngày làm việc tạo 1 thư mục con mới trong `docs`, đặt tên theo cấu trúc `YYYY-MM-DD-slug` (ví dụ: `2026-09-21-lit-review-baselines`), với `slug` mô tả ngắn gọn, kebab-case nội dung chính của ngày hôm đó.
- Không gộp tài liệu của nhiều ngày/nhiều chủ đề vào cùng 1 thư mục; nếu trong ngày có nhiều chủ đề độc lập, có thể tạo nhiều thư mục cùng ngày với slug khác nhau.

## 12. Quy ước git & chạy thực nghiệm
- Commit theo conventional commits, mô tả tiếng Việt, scope theo thư mục/chủ đề: `feat(demo): ...`, `docs(decisions): ...`, `fix(experiments): ...`.
- Mỗi run kết quả ghi vào `results/<ten-thi-nghiem>/YYYYMMDD-HHMMSS_seedN/` gồm `params.json` + `table.csv` + `env.txt`; không sửa tay kết quả đã ghi — sai thì chạy lại thành run mới.
- Chỉ trích số từ run có `params.json` ghi `code_dirty: false` (script lưu `code_commit` và `git status --porcelain` của `qcd/` cùng chính script). Commit code trước rồi mới chạy; khi run đang chạy không commit và không sửa `qcd/`, vì script đọc HEAD lúc ghi `params.json` ở cuối run. Áp dụng từ P3; các run cũ thiếu trường này (`p0-*`, `p1-describe`, `p2-design-stats`) giữ nguyên như đã ghi.

## 13. Nguyên tắc chung khi làm mọi việc
- **Nghĩ trước khi làm, không đoán.** Hiểu rõ yêu cầu và đọc code/tài liệu liên quan trước khi sửa. Chỗ nào không biết hoặc không chắc thì hỏi user (xem §9), không tự đoán rồi làm.
- **Code ngắn nhất có thể, không over-engineer.** Chỉ viết đúng những gì việc hiện tại cần. Không thêm tham số, lớp trừu tượng, xử lý tổng quát hay tính năng "phòng khi sau này cần".
- **Chỉ sửa phần cần thiết.** Không refactor, đổi tên, format lại hay "cải thiện" những phần không liên quan đến việc đang làm. Thấy chỗ khác cần sửa thì báo user, không tự sửa.
- **Mọi việc đều có tiêu chí xong.** Trước khi bắt đầu, nêu rõ thế nào là xong và kiểm chứng bằng gì (test, file, lệnh, số liệu). Chỉ báo xong khi đã kiểm chứng theo đúng tiêu chí đó. Việc lớn thì theo DoD trong plan (§5).
