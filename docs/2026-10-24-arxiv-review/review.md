# Báo cáo review độc lập — bản thảo arXiv v1 (bản tiếng Việt)

- **Ngày:** 2026-10-24.
- **Người review:** reviewer độc lập, không tham gia viết bản thảo. Một phiên Claude có context sạch đóng vai người tổng hợp, theo quy trình skill `academic-research-skills:academic-paper-reviewer`, mode `full`, đường không có sprint contract (`editorial_decision_standards.md` §0, hàng thứ ba). Năm ghế review chạy bằng năm subagent riêng (mục 2).
- **Đối tượng:** 13 tệp trong `manuscript/vi/` (00–11 và phụ lục), các bảng trong `manuscript/tables/` và ba hình trong `manuscript/figures/` mà các chương liên kết.
- **Tài liệu đối chiếu:**
  - `manuscript/outline.md`;
  - `docs/2026-10-22-arxiv-prep/design.md` §3;
  - `docs/2026-10-22-p4-results/report.md`, gọi tắt "báo cáo P4";
  - `docs/2026-10-23-related-work-v2/README.md`, gọi tắt "README ghi chú";
  - `docs/2026-10-19-terminology/glossary.md`.
  - Không mở tài liệu nào khác (ghi chú con, pre-registration, data card, `results/`).
- **Giới hạn của review:**
  - không chạy thực nghiệm; chỉ chạy lệnh chỉ đọc (in ra màn hình) để đối chiếu số;
  - không truy cập internet, nên không kiểm được sự tồn tại của trích dẫn;
  - tạp chí chưa chọn: `criteria_binding_unavailable`, không nhận định khớp tiêu chí của tạp chí cụ thể nào;
  - `NOT_CALIBRATED`.
- **Quy ước vị trí:** `tệp:dòng`.
  - Chương viết tắt bằng số đầu tệp: `07:28` là `manuscript/vi/07-ket-qua.md` dòng 28; `PL:131` là `manuscript/vi/phu-luc.md` dòng 131.
  - Bảng ghi tên tệp trong `manuscript/tables/`. "Bảng A8", "Bảng A14"... là tên bảng trong phụ lục của bản thảo.
  - "Nguồn" của mỗi phát hiện ghi ghế đã nêu nó (EIC, R1, R2, R3, DA) hoặc "người tổng hợp" nếu chỉ người tổng hợp nêu. Mọi phát hiện đã được người tổng hợp kiểm lại trên tệp nguồn trước khi đưa vào.

---

## 0. Tóm tắt điều hành

- **Khuyến nghị:** Major Revision. Cả bốn ghế chấm điểm (EIC, R1, R2, R3) đều chọn Major Revision.
  - Với bản arXiv: không có lỗi Critical.
  - Nên xử lý trước khi đăng: các mục chạm diễn giải và định vị (F01–F05, F12, F15, F22, F27) và các mục sẵn sàng đăng (F06, R01–R03).
- **Số phát hiện:** 0 Critical, 12 Major, 58 Minor (tổng 70; chưa tính các quan sát ở mục 6.5).
- **Critical:** không có. Ứng viên CRITICAL duy nhất của Devil's Advocate (DA-C1, về so sánh với B3) đã được phân xử công khai ở mục 3.4 và hạ xuống Major (F01).
- **Chạm tới kết luận hoặc định vị đóng góp** (sửa sẽ đổi diễn giải hoặc câu chữ của một kết luận; không mục nào đảo chiều một kết luận đã đăng ký): F01, F02, F03, F04, F05, F08, F09, F12, F15, F22, F23, F27, F29, F33.
- **Cần phân tích, metric hoặc run mới** (chỉ gắn cờ, không giả định làm được):
  - phân tích mới: F01, F03, F07, F08 (chỉ cần báo cáo số đã có trong run tune), F15, F21, F22, F27, F29;
  - metric mới: F05, F28;
  - run mới: F01, F05 (tùy chọn), F10 (tùy chọn), F22, F23, F34.
- **Đối chiếu số:** mọi số thập phân kết quả trong 13 tệp đều có trong bảng sinh bằng script hoặc trong báo cáo P4. Không thấy số nào lệch giữa các chương, giữa chương và phụ lục, hay giữa bản thảo và báo cáo P4 (mục 6.4). Lệch ở đây là lệch về câu chữ và phạm vi diễn giải, không phải về số.
- **Nguồn gốc:** năm ghế chạy trong năm context riêng và không thấy output của nhau. Tất cả cùng họ model với công cụ đã soạn bản thảo (mục 2).

---

## 1. Pha 0 — Phân tích lĩnh vực và cấu hình hội đồng

| Chiều | Kết quả |
|---|---|
| Lĩnh vực chính | Software engineering: giám sát và đánh giá LLM coding agent ở tầng harness (AI4SE) |
| Lĩnh vực phụ | Thống kê tuần tự (QCD, CUSUM); conformal inference; ML cho phân tích trajectory của agent |
| Paradigm | Định lượng |
| Loại phương pháp | Mô hình thống kê/ML cùng đánh giá so sánh có pre-registration trên benchmark công khai |
| Tầng tạp chí | `criteria_binding_unavailable`; EMSE hoặc TSE đang được cân nhắc, chưa chọn |
| Độ chín | Bản trước khi nộp: cấu trúc đủ, số liệu sinh bằng script; còn thiếu tiêu đề, khai báo, xác minh trích dẫn |

Cấu hình hội đồng (không được người dùng xác nhận, vì review chạy không tương tác):

- **Thẻ 1 — Journal-Fit Reviewer (EIC).** Associate editor của một tạp chí SE thực nghiệm, phụ trách AI4SE và đánh giá coding agent, quen chuẩn open science. Trọng tâm: độ phù hợp, tính mới, cách đóng khung đóng góp khi kết quả chính là "không phân biệt được với baseline đơn giản", mức sẵn sàng đăng.
- **Thẻ 2 — Peer Reviewer 1 (Methodology).** Nhà thống kê về sequential change detection và conformal inference. Trọng tâm: đảm bảo PFA, thiết kế endpoint, kiểm định, công bằng tune, khả năng nhận diện của ablation và RQ3, dị biệt khi gộp.
- **Thẻ 3 — Peer Reviewer 2 (Domain).** Nhà nghiên cứu coding agent và phân tích thất bại trên trajectory. Trọng tâm: định vị so với văn liệu, tính hợp lệ của τ, độ trung thành của baseline, các claim "không công trình nào", thuật ngữ.
- **Thẻ 4 — Peer Reviewer 3 (Perspective).** Kỹ sư nghiên cứu developer tooling và observability. Trọng tâm: giá trị thực dụng của điểm vận hành, ý nghĩa thực tế của đảm bảo PFA, triển khai, độ trễ tính toán, tái lập, licence.
- **Ghế 5 — Devil's Advocate** (cố định, không có thẻ cấu hình).

---

## 2. Nguồn gốc thực thi của hội đồng (provenance)

- Năm ghế chạy bằng năm subagent riêng, khởi chạy song song, mỗi ghế một context mới. Mỗi ghế chỉ nhận thẻ cấu hình của mình cùng danh sách tệp đầu vào, không nhận output của ghế khác hay nhận định của người tổng hợp.
- Trước khi các ghế trả kết quả, người tổng hợp đã tự đọc toàn bộ đầu vào và viết một bản nháp riêng. Các phát hiện chỉ người tổng hợp nêu được ghi nguồn "người tổng hợp".
- Người tổng hợp kiểm lại từng phát hiện của các ghế trên tệp nguồn trước khi đưa vào. Hai chỗ không được dùng:
  - nhận định của ghế EIC về `hinh-ket-cuc.svg` bị bác (mục 3.4);
  - ghế R3 dẫn `design.md` dòng 201, nằm ngoài phạm vi đầu vào (chỉ §3), nên bằng chứng đó không được dùng.

| Trục provenance | Trạng thái |
|---|---|
| Tách vai (role-separated) | true |
| Tách context giữa các ghế | true (năm subagent, năm context mới) |
| Không thấy output của ghế khác | true (các ghế chạy song song, không nhận output của nhau) |
| Khác họ model | false (cùng họ Claude) |
| Khác nhà cung cấp | false |
| Khác người review | false (không có người review) |

- **Độc lập nhị phân:** không tính. Tách vai và tách context không chứng minh lỗi độc lập.
- **Công bố lỗi tương quan:** mọi ghế dùng cùng họ model với công cụ đã soạn bản thảo (`11:11`: "Claude soạn bản tiếng Việt theo plan từng chương do tác giả duyệt"). Điểm mù của hội đồng có thể trùng điểm mù của quá trình soạn. Nên có thêm một lượt review của người (GVHD) hoặc của một model khác trước khi nộp tạp chí.
- Artifact `review-panel-provenance/1.0` không được dựng, vì yêu cầu không chạy script ghi tệp.

---

## 3. Quyết định biên tập

### 3.1 Quyết định

**Major Revision.** Không có lỗi làm sụp một claim cốt lõi. Các vấn đề chính nằm ở cách diễn giải kết quả gộp, construct của τ, cách đóng khung đóng góp, và khả năng kiểm chứng. Phần lớn sửa được bằng viết lại và phân tích mô tả trên dự đoán đã có. Một số phân tích cần run mới và nằm ngoài pre-registration.

### 3.2 Vấn đề chặn (theo thứ tự nguồn)

| Ref | Vấn đề chặn | Ghế | Evidence anchor | Mục roadmap |
|---|---|---|---|---|
| B1 | Đảm bảo PFA là đảm bảo trộn qua hai nhóm task; cặp số tiêu đề ghép PFA của task SWE với tỷ lệ phát hiện của run TB | EIC, R1, R2, R3, DA | table: `pl-do-nhay-3.md:7` — M1, α = 0,1: PFA phần TB 0,169 [0,131; 0,209] | REV-F03 |
| B2 | Đóng khung đóng góp vượt bằng chứng (không phân biệt được với bộ đếm step, báo động muộn, kênh mới không có hiệu ứng đo được) | EIC, R1, R2, R3, DA | table: `bang-kiem-dinh.md:12` — B0, α = 0,1: p Holm 0,08998 | REV-F05 |
| B3 | Chưa tách được M1 phát hiện τ hay dự đoán thất bại và độ dài run | EIC, R1, R2, R3, DA | text: `05:57` "Nhãn step là y = 1 khi run thuộc F⁺ và k ≥ τ, còn lại y = 0" | REV-F22 |

### 3.3 Tóm tắt các ghế

| Ghế | Vai | Khuyến nghị | Confidence |
|---|---|---|---|
| Journal-Fit Reviewer (EIC) | Associate editor, tạp chí SE thực nghiệm | Major Revision | 4 |
| Reviewer 1 | Thống kê tuần tự và conformal | Major Revision | 4 |
| Reviewer 2 | Coding agent, phân tích thất bại trên trajectory | Major Revision | 4 |
| Reviewer 3 | Developer tooling, observability | Major Revision | 4 |
| Devil's Advocate | Ghế phản biện cố định | Không áp dụng (chỉ nêu phát hiện) | Theo từng phát hiện |

Confidence chỉ nói về phạm vi chuyên môn của ghế, không phải trọng số.

### 3.4 Đồng thuận, bất đồng và phân xử

Các ghế cùng họ model (mục 2), nên đồng thuận dưới đây là xác nhận chéo giữa các context, chưa phải xác nhận độc lập.

- **Đồng thuận cả bốn ghế chấm điểm (DA cũng nêu):** F02 (phạm vi bất lợi không được nêu), F03 (đảm bảo trộn SWE/TB), F05 (ý nghĩa của đóng góp), F22 (τ hay kết cục run).
- **Đồng thuận ba ghế chấm điểm:** F01 (R1, R2, R3, cùng DA; EIC chỉ nêu phần `verified`).
- **Hai ghế, có DA:** F04 (EIC, R1, DA); F06 (EIC, R3, DA); F15 (R1, R3, DA); F27 (R1, DA).
- **Bất đồng 1 — DA-C1 (CRITICAL) so với các ghế khác (Major).**
  - Nội dung DA-C1: kết quả "M1 phát hiện nhiều hơn B3 với khác biệt có ý nghĩa" là hiệu ứng của một scaffold. Toàn bộ Δ đến từ mini-SWE-agent, nơi B3 thấp bất thường (0,095), thấp hơn cả B0 (0,169). Một cách giải thích đơn giản hơn là B3 hỏng riêng ở scaffold này.
  - Phân xử: **không xác nhận ở mức CRITICAL**, giữ ở mức Major (F01). Lý do:
    1. kết luận đã đăng ký đặt ở phạm vi gộp, và số gộp ủng hộ nó (`bang-kiem-dinh.md:15`);
    2. ở α = 0,05, chênh lệch với B3 phân tán hơn: OpenHands +13,4, Terminus2 +10,6, mini-SWE-agent +36,8 (tổng d_r, R2 tính; người tổng hợp kiểm lại), nên không chỉ do một scaffold;
    3. so với B1 và B2, lợi thế của M1 có mặt ở cả ba scaffold lớn, nên kết luận RQ2 không sụp nếu so sánh với B3 bị loại;
    4. chưa có bằng chứng trực tiếp rằng adapter của B3 hỏng; đây là giả thuyết cần kiểm.
  - Phát hiện này một mình không chặn việc chấp nhận, nhưng là một mục bắt buộc sửa.
- **Bất đồng 2 — mức của F15 (độ phân tán của RQ3 cách (b)).** R3 xếp Major. R1 và DA đặt nó trong một cụm Major. Bản nháp của người tổng hợp xếp Minor. Phân xử: Major. Lý do: R3 chỉ ra rằng độ lệch chuẩn được báo là của trung bình 5 fold. Người tổng hợp kiểm lại: độ lệch chuẩn lý thuyết của một lần hiệu chỉnh chia √5 khớp số trong Bảng 8. Khuyến nghị hiệu chỉnh lại ở kết luận phụ thuộc vào con số này.
- **Bất đồng 3 — mức của F12 (định vị ở mở đầu và với láng giềng gần nhất).** R2 xếp Major. Bản nháp của người tổng hợp xếp Minor. Phân xử: Major, vì mở đầu dựng khoảng trống rộng hơn thực tế, và mô tả Monitoring Web Agents bỏ một chi tiết làm yếu điểm phân biệt (a).
- **Bất đồng 4 — mức của F23 (RQ3 cách (b) là hệ quả theo cấu trúc).** EIC và R1 xếp Major (trong cụm cùng F04, F15). Người tổng hợp xếp Minor cho phần còn lại sau khi tách F04 và F15. Phân xử: Minor, vì bài đã nói đảm bảo là hệ quả của bổ đề (`01:29`) và đã nêu việc lẫn với cỡ dữ liệu train (`07:61`). Phần còn thiếu là cách đóng khung điểm phân biệt (c) và một phép đối chứng mới.
- **Bất đồng 5 — mức của F29 (RQ1 so ở cùng α danh nghĩa nhưng khác PFA thực đạt).** R1 xếp Major (confidence 3). Phân xử: Minor. Chênh PFA giữa M1 và A4 ở α = 0,05 là 0,005; theo ước lượng nội suy của chính R1, nó giải thích khoảng một phần ba Δ. Kết quả A4 là kết quả phụ của RQ1, và đã có caveat về phần chặn. Mục này vẫn mang cờ có thể đổi câu chữ kết luận về A4.
- **Nhận định bị bác.** Ghế EIC cho rằng `figures/hinh-ket-cuc.svg` ghi "Run F+" thay cho "F⁺". Tệp SVG dùng `F<tspan dy="-5" font-size="9">+</tspan>`, hiển thị thành dấu + nâng lên, tức F⁺. Không đưa vào danh sách.

### 3.5 Lý do quyết định

Bài đặt một bài toán rõ ràng, cài đặt cẩn thận và đánh giá theo pre-registration với bảng sai lệch đầy đủ. Lý thuyết được nêu đúng điều kiện, kiểm định được thiết kế hợp lý, và mọi số kiểm được đều khớp nguồn. Cả năm ghế ghi nhận đây là nền tốt cho một bài SE thực nghiệm.

Không chọn Minor Revision vì bốn lý do, mỗi lý do đều được nhiều ghế nêu độc lập.
1. Ở endpoint chính, M1 không phân biệt được với B0 và B4, mà theo phụ lục B4 gần một bộ đếm step. Báo động đến muộn, và kênh artifact code không có hiệu ứng đo được. Phần đóng góp chưa phản ánh những điều này (F05).
2. Cặp số tiêu đề ghép PFA đo chủ yếu trên task SWE với tỷ lệ phát hiện đo chủ yếu trên run TB; trên task TB, PFA của M1 là 0,169 (F03). Chênh lệch gộp với B3 và B0 đến từ mini-SWE-agent (F01), và thân bài không nêu các phạm vi mà M1 kém hơn (F02).
3. Nhãn train và định nghĩa báo động giả đều phụ thuộc kết cục run, nên chưa tách được M1 phát hiện τ hay dự đoán thất bại (F22). Lập luận chống nhiễu độ dài ở 8.2 chỉ nhìn một chiều (F27).
4. Pre-registration là một đóng góp nhưng người đọc chưa kiểm được (F06).

Không chọn Reject vì không có lỗi thiết kế không sửa được. Có thể sửa bằng viết lại, phân tích mô tả trên dự đoán đã có, công bố tài liệu pre-registration, và một số phân tích bổ sung có ghi rõ là ngoài pre-registration (F03, F07, F22, F27). Ghế EIC đề xuất một hướng khả thi: đóng khung lại thành một nghiên cứu thực nghiệm có kết quả âm, có pre-registration.

---

## 4. Nhận xét kiểu tạp chí

### 4.1 Tóm tắt bài

Bài xét bài toán phát hiện online step `incorrect` đầu tiên τ, theo nhãn người gán của CodeTraceBench, trên run của coding agent. Ràng buộc là PFA theo trọng số task trên run thành công không vượt α ở từng scaffold, với ngưỡng đặt bằng split conformal.

Detector M1 không gọi LLM khi chạy. Nó dùng 49 feature rẻ từ ba kênh (artifact code qua ruff, process, bám yêu cầu), một bộ chấm điểm GBDT cho xấp xỉ LLR, và CUSUM; suy luận GBDT bằng Python thuần.

Đánh giá có pre-registration trên 2.765 run của 4 scaffold. M1 được so với 5 baseline (đếm step, StuckDetector của OpenHands, CUSUM Bernoulli, monitor của Dubey, FSM cycle-rate), với 4 ablation, và khi chuyển scaffold (RQ3). Độ trễ tính toán được đo bằng phát lại.

Kết quả chính ở α = 0,1:
- M1 có PFA theo trọng số task 0,072 và tỷ lệ phát hiện 0,276;
- M1 cao hơn B1, B2, B3 với khác biệt có ý nghĩa, và không phân biệt được với B0, B4;
- bỏ riêng từng kênh không đổi tỷ lệ phát hiện có ý nghĩa; A4 khác có ý nghĩa chỉ ở α = 0,05;
- ngưỡng mang từ scaffold nguồn không giữ PFA ở phần lớn scaffold đích; hiệu chỉnh lại thì giữ được ở mức trung bình;
- báo động đến muộn (trung vị 15 step sau τ); p95 độ trễ tính toán 21,88 ms mỗi step.

### 4.2 Điểm mạnh

- **S1 — Pre-registration có mốc thời gian và bảng sai lệch đầy đủ** (EIC, R1, R3, DA, người tổng hợp). Bảng 4 liệt kê 11 sai lệch theo thứ tự thời gian, gồm cả ba thay đổi sau khi mở fold test (`06:146–172`; `09:67–70`). Anchor: text `06:156` "Không có amendment 3, và M1 không bị sửa sau khi thấy kết quả trên fold test".
- **S2 — Lý thuyết nêu đúng điều kiện, không overclaim** (cả năm ghế). Bài nêu ba điều kiện của kết quả tối ưu CUSUM và nói rõ không dựa vào chúng; nói rõ đảm bảo PFA là hệ quả của bổ đề phân vị mẫu. R1 và DA kiểm lại điều kiện r > n ⟺ n < 1/α − 1 và thấy đúng. Anchor: text `02:19` "không khẳng định CUSUM tối ưu cho bài toán của bài"; `01:29` "không phải kết quả lý thuyết mới của bài"; `02:45` "Đơn vị exchangeable là run, không phải step".
- **S3 — Kiểm định hợp lý và tái tính được** (R1, EIC, người tổng hợp). Hoán vị đổi dấu ở mức task, Holm trong từng họ, CI bootstrap theo cụm task. R1 và người tổng hợp tính lại p Holm từ p thô ở `bang-kiem-dinh.md` và thấy khớp cả 18 dòng; ví dụ ở α = 0,1, B4 có 2 × 0,04499 = 0,08998, còn B0 bị nâng lên 0,08998 do tính đơn điệu của thủ tục Holm. Anchor: text `07:31` "CI của Δ và p Holm là hai thủ tục khác nhau".
- **S4 — Báo cáo trung thực các kết quả không có lợi cho M1** (cả năm ghế). Tóm tắt nêu M1 không phân biệt được với hai baseline và báo động đến muộn. Anchor: text `00:11` "Báo động chủ yếu đến muộn so với τ".
- **S5 — Nỗ lực trung thành với baseline** (R2, R3, R1). B3 chạy code gốc qua adapter; B4 được đối chiếu với số công bố và nêu độ lệch; B1 port kèm lý do từng chỗ khác. Anchor: text `06:58` "Mọi phương pháp, trừ B1′, dùng cùng thủ tục tune và cùng tập hiệu chỉnh".
- **S6 — Chi tiết tái lập ở mức kỹ thuật** (R1, R2, R3). Quy tắc tách step theo scaffold (Bảng A1), định nghĩa đủ 49 feature (Bảng A2), phép thử ruff trên đoạn code (A.3), kiểm parity trên 25 model (`05:111–113`), commit của từng run (Bảng A20).
- **S7 — Công trình liên quan có tiêu chí và giới hạn so sánh rõ** (R2, EIC). Anchor: text `03:78` "cả dạng ngưỡng lẫn việc dùng CUSUM đều không phải điểm phân biệt của bài"; `03:135` "So sánh dựa trên văn bản của các bài, không phải thực nghiệm chạy lại."
- **S8 — RQ3 cho một bài học vận hành rõ** (R3, R2). Không hiệu chỉnh lại thì PFA trên scaffold đích dao động từ 0,012 tới 0,319 (`bang-rq3.md:7–10`).
- **S9 — Một số lợi thế mô tả của M1 mà thân bài ít khai thác** (R3, DA). Trên các run cả hai cùng phát hiện, M1 báo sớm hơn B0 7,9 step [−12,1; −5,0], sớm hơn B3 10,3 step và B4 4,9 step (`pl-edd-cap.md:7, 10, 11`); chỉ 3,7% run phát hiện có báo động ở step cuối, so với 18,2% của B3 (`pl-bao-dong-khac.md:7, 13`).
- **S10 — Tính toàn vẹn số liệu** (người tổng hợp; R1, R2 kiểm một phần). Mọi số kết quả kiểm được đều khớp bảng sinh bằng script và báo cáo P4 (mục 6.4).

### 4.3 Các điểm yếu Major (tổng hợp)

| ID | Vị trí chính | Loại | Ghế | Cờ |
|---|---|---|---|---|
| F01 | `07:28`; `bang-rq2-scaffold.md:7–13` | Diễn giải, phân tích | R1, R2, R3, DA, EIC | ĐỔI DIỄN GIẢI RQ2; PHÂN TÍCH MỚI; RUN MỚI |
| F02 | `01:50`; `07:99–100`; `08:29–32` | Báo cáo chọn lọc | EIC, R1, R2, R3, DA | ĐỔI DIỄN GIẢI RQ2 |
| F03 | `04:48–49`; `pl-do-nhay-3.md:7, 9`; `bang-du-lieu.md:8–9` | Construct validity | EIC, R1, R2, R3, DA | PHÂN TÍCH MỚI; ĐỔI DIỄN GIẢI PFA, RQ2 |
| F04 | `00:10`; `01:65`; `08:17–19`; `10:14` | Diễn giải | EIC, R1, DA | ĐỔI CÂU CHỮ KẾT LUẬN RQ3 |
| F05 | `01:45–50`; `00:14`; `PL:131` | Ý nghĩa, định vị | EIC, R1, R2, R3, DA | ĐỔI ĐỊNH VỊ ĐÓNG GÓP; METRIC MỚI; RUN MỚI (tùy chọn) |
| F06 | `06:148–153`; `11:26`; tham chiếu nội bộ | Minh bạch, tái lập | EIC, R3, DA | ẢNH HƯỞNG KIỂM CHỨNG ĐÓNG GÓP 3 |
| F07 | `02:55–65`; `06:13–15`; `09:22–27` | Construct validity | R2, DA, EIC | PHÂN TÍCH MỚI |
| F12 | `01:10–13`; `03:62–66`; `03:119`; `03:136` | Định vị | R2 | ĐỔI CÂU CHỮ ĐIỂM PHÂN BIỆT (a) |
| F15 | `07:60`; `08:20`; `10:14–15`; `bang-rq3.md:18–24` | Diễn giải, thực tiễn | R3, R1, DA | PHÂN TÍCH MỚI; ĐỔI CÂU CHỮ KẾT LUẬN RQ3 |
| F22 | `05:57`; `04:45`; `02:55`; `03:137` | Construct validity | EIC, R1, R2, R3, DA | RUN MỚI; PHÂN TÍCH MỚI; CÓ THỂ ĐỔI ĐÓNG GÓP 1 |
| F27 | `08:32`; `pl-do-nhay-5.md:7` | Lập luận | R1, DA | PHÂN TÍCH MỚI; ĐỔI DIỄN GIẢI 8.2 |
| R01 | `11:10`; README ghi chú dòng 12 | Sẵn sàng đăng | EIC, R3 | — |

---

## 5. Chi tiết các phát hiện về nội dung

### F01 — Chênh lệch gộp của RQ2 tập trung ở một scaffold (Major)

- **Vị trí:** `00:8`; `01:58`; `07:28–29`; `08:9`; `10:7`. Bằng chứng ở `bang-rq2-scaffold.md:7, 9, 12, 13` (Bảng A8), `bang-du-lieu.md:3–6`, `bang-pfa-khop-nhau.md:7, 12`, `PL:122–124`.
- **Loại:** diễn giải, phân tích. **Nguồn:** R1 (W2), R2 (W3), R3 (W2), DA (C1, hạ xuống Major ở mục 3.4), EIC (W4, phần `verified`), người tổng hợp.
- **Cờ:** [ĐỔI DIỄN GIẢI KẾT LUẬN RQ2]. [CẦN PHÂN TÍCH MỚI]: Δ theo scaffold kèm CI; kiểm định phân tầng hoặc tương tác phương pháp × scaffold; độ nhạy bỏ một scaffold — đều là phân tích sau E1. [CẦN RUN MỚI]: chẩn đoán adapter và fit B3 theo scaffold.
- **Bằng chứng:**
  - text `07:28`: "B3 (Δ = 0,049 [0,017; 0,081], p Holm = 0,00984)".
  - Bảng A8, α = 0,1, tỷ lệ phát hiện theo thứ tự OpenHands / SWE-agent / Terminus2 / mini-SWE-agent: M1 0,334 / 0,067 / 0,215 / 0,272; B3 0,345 / 0,267 / 0,226 / 0,095; B0 0,335 / 0,133 / 0,224 / 0,169. Số run F⁺ (Bảng 2): 373 / 15 / 286 / 338.
  - Tỷ lệ gộp là trung bình có trọng số theo số run F⁺. Kiểm lại: (373·0,334 + 15·0,067 + 286·0,215 + 338·0,272) / 1.012 = 0,276, khớp Bảng 5.
  - Đóng góp của từng scaffold vào Δ(M1 − B3): −0,004; −0,003; −0,003; +0,059; tổng 0,049. Với B0: mini-SWE-agent góp +0,034 trong tổng 0,031. R1, R2, DA và người tổng hợp tính độc lập và ra cùng kết quả.
  - Ở PFA khớp nhau, β = 0,1: M1 − B3 = 0,323 − 0,260 = 0,063, trong đó mini-SWE-agent góp khoảng +0,075 (DA; `bang-pfa-khop-nhau.md:7, 12`).
  - Ở α = 0,1, M1 không có tỷ lệ phát hiện cao nhất ở scaffold nào: B3 cao nhất ở OpenHands, SWE-agent, Terminus2; M2 (0,305) cao nhất ở mini-SWE-agent.
  - Ở mini-SWE-agent, B3 (0,095) thấp hơn cả B0 (0,169), trong khi ở ba scaffold còn lại B3 ≥ B0. Phụ lục không nói B3 được fit chung hay theo từng scaffold (`PL:124`: "Monitor được fit one-class trên run S của tập train"). Văn bản đưa vào adapter gồm "`message`, action và 100 ký tự đầu của observation" (`PL:122`).
  - Chiều ngược lại: ở α = 0,05, chênh lệch với B3 phân tán hơn (mục 3.4). So với B1, B2 và B4, M1 cao hơn ở cả OpenHands, Terminus2 và mini-SWE-agent (`bang-rq2-scaffold.md:7, 10, 11, 13`).
  - Mục 7.7 có liệt kê các ô theo scaffold (`07:107`), nhưng chương 08 và 10 không rút ra hệ quả.
- **Vì sao quan trọng:** kết luận "M1 > B3 với khác biệt có ý nghĩa" đứng ở mức gộp đã đăng ký. Ở α = 0,1, toàn bộ chênh lệch và hơn thế đến từ một scaffold, nơi B3 thấp bất thường và vốn đã chạy thiếu kênh g (`09:38–39`). B3 là monitor học duy nhất chạy từ code đã công bố. Người đọc tóm tắt sẽ hiểu đây là ưu thế chung so với phương pháp của Dubey.
- **Đề xuất sửa:**
  1. thêm vào 7.1 bảng phân rã chênh lệch theo scaffold cho mọi so sánh của họ chính (số học từ Bảng A8), và một đoạn ở 8.1;
  2. sửa câu ở tóm tắt, 1.4, 8.1 và 10 thành dạng "ở phạm vi gộp, ...; ở α = 0,1, phần lớn chênh lệch với B3 và B0 đến từ mini-SWE-agent";
  3. nêu B3 được fit trên phạm vi nào; tìm và báo nguyên nhân B3 thấp ở mini-SWE-agent; nếu được, thêm độ nhạy fit B3 theo scaffold (run mới, ghi là sau E1).

### F02 — Các phạm vi đã đăng ký mà M1 kém hơn không được nêu trong thân bài (Major)

- **Vị trí:** `01:50`; `07:99–100`; `08:29–32`; `06:171` (Bảng 4, dòng 10). Bằng chứng ở `pl-do-nhay-3.md:7–9, 13–14` (Bảng A14) và `pl-do-nhay-5.md:7–9, 12–13` (Bảng A15).
- **Loại:** báo cáo chọn lọc, diễn giải. **Nguồn:** EIC (W4), R1 (W2), R2 (W5), R3 (W2), DA (M2), người tổng hợp.
- **Cờ:** [ĐỔI DIỄN GIẢI KẾT LUẬN RQ2]. Không cần run mới.
- **Bằng chứng:**
  - `01:50` nêu "các ô mà phương pháp khác có số thuận chiều hơn M1 được nêu (mục 7.7)". Nhưng `07:99` loại khỏi danh sách "các phạm vi SWE, TB, `verified`, và các phân tích độ nhạy", với tiêu chí chọn sau E1 (`07:100`: "Tiêu chí được chọn sau khi đã thấy kết quả E1").
  - Bảng A14, α = 0,1, tập con `verified`: M1 0,150 [0,107; 0,196]; B0 0,221; B3 0,221 [0,170; 0,274]; B4 0,180; M2 0,179. B3 và M1 có PFA gần như bằng nhau (0,073 và 0,074), nên chênh lệch không đến từ PFA.
  - Bảng A14, α = 0,1, phần SWE: M1 0,033; B0 0,064; B3 0,073; M2 0,049.
  - Bảng A15, độ nhạy 5b, nhóm T > 49: M1 0,424; B0 0,593; B3 0,504; B4 0,437; M2 0,442. Mục 8.2 chỉ nêu ba số tam phân vị của M1 (`08:30`).
- **Vì sao quan trọng:** người đọc thân bài sẽ không biết ưu thế gộp của M1 không lặp lại ở tập con `verified` (tập con theo tiêu chí của chính tác giả bộ dữ liệu) và ở phần SWE. Tiêu chí loại các phạm vi này được chọn sau khi thấy E1, và loại đúng những chỗ M1 kém hơn. Đóng góp 3 lại dẫn danh sách này như bằng chứng của việc báo cáo cân bằng.
- **Đề xuất sửa:**
  1. mở rộng 7.7 ra mọi phạm vi và mọi phân tích độ nhạy đã đăng ký, hoặc liệt kê các ô bị loại và nói rõ việc loại là quyết định sau E1;
  2. thêm vào 8.1 hoặc 8.2 một đoạn mô tả: trên `verified` và phần SWE, tỷ lệ phát hiện của M1 thấp hơn B0 và B3; trên nhóm run dài, B0, B3, B4 và M2 cao hơn M1;
  3. nêu một câu trong tóm tắt và kết luận rằng ưu thế gộp không lặp lại ở `verified`.

### F03 — Đảm bảo PFA là đảm bảo trộn qua hai nhóm task; cặp số tiêu đề ghép hai nhóm khác nhau (Major)

- **Vị trí:** `00:4, 7`; `04:48–49`; `10:3, 5`; `02:53`. Chương 09 không có mục tương ứng. Bằng chứng ở `pl-do-nhay-3.md:7, 8, 9, 13, 14` (Bảng A14), `bang-du-lieu.md:8–9` (Bảng 2), `pl-cp.md:7, 31`.
- **Loại:** construct validity, phương pháp. **Nguồn:** EIC (W3), R1 (W1), R2 (W5), R3 (W1), DA (M3, m6), người tổng hợp.
- **Cờ:** [CẦN PHÂN TÍCH MỚI]: PFA và tỷ lệ phát hiện theo scaffold × nhóm task và theo backbone; ngưỡng tính lại theo nhóm (scaffold × nhóm task) từ thống kê đã lưu, không train lại (R1). [ĐỔI DIỄN GIẢI ĐẢM BẢO PFA VÀ KẾT LUẬN RQ2]. Mọi phân tích này là sau E1, cần ghi rõ hoặc qua amendment.
- **Bằng chứng:**
  - Bảng A14, α = 0,1, PFA theo trọng số task của M1: phần TB 0,169 [0,131; 0,209], phần SWE 0,023 [0,011; 0,038]. Của B0: 0,125 và 0,065. Tỷ lệ phát hiện: M1 ở TB 0,299, ở SWE 0,033; B0 0,263 và 0,064.
  - Bảng 2: số task có run S là 335 (SWE) và 167 (TB); số run F⁺ là 90 (SWE) và 922 (TB).
  - Cặp số tiêu đề tái tạo đúng từ hai nhóm (EIC, R1, R3 tính; người tổng hợp kiểm lại): (335·0,023 + 167·0,169) / 502 ≈ 0,072 và (90·0,033 + 922·0,299) / 1.012 ≈ 0,275. Vậy PFA tiêu đề đến chủ yếu từ task SWE, còn tỷ lệ phát hiện tiêu đề gần như là của TB.
  - Tỷ phần báo động giả (theo trọng số task) rơi vào task TB: M1 0,79; B0 0,49 (R1; người tổng hợp kiểm lại cho hai giá trị này). Ở phần TB, PFA của M1 cao nhất trong các phương pháp có ngưỡng (M2 0,154; B4 0,150; B0 0,125; B3 0,125; B2 0,107; B1 0,095).
  - Nếu áp quy tắc gắn cờ của chính bài (cận dưới CI > α) cho phần TB ở α = 0,1, thì M1 (cận dưới 0,131), M2 (0,117) và B4 (0,114) đều bị gắn cờ (R3).
  - PFA theo run của M1 qua 5 seed ở α = 0,1: OpenHands 0,099–0,115, mini-SWE-agent 0,097–0,108 (`pl-cp.md:7, 31`; R3). Đại lượng này không được đảm bảo, nhưng là đại lượng người vận hành trải nghiệm.
  - Thân bài chỉ có câu `04:49`: "ở phạm vi gộp, theo SWE/TB và trên tập con `verified`, PFA chỉ có ý nghĩa mô tả." Không câu nào bàn hệ quả.
  - `02:53`: "Các trajectory sinh từ 4 scaffold và 5 backbone"; bài không có kết quả theo backbone.
- **Vì sao quan trọng:**
  - Ràng buộc tính theo trọng số task nên do task SWE chi phối (2/3 số task có run S); endpoint tính theo run F⁺ nên do TB chi phối (91%). Một detector có thể tăng tỷ lệ phát hiện bằng cách dồn báo động giả vào run S của task TB mà vẫn thỏa ràng buộc theo scaffold. So với B0, M1 dồn nhiều báo động giả hơn vào TB, và có tỷ lệ phát hiện cao hơn chính ở TB, thấp hơn ở SWE. Các kiểm định đã đăng ký vẫn hợp lệ; cách diễn giải RQ2 thay đổi.
  - Người triển khai chỉ chạy task kiểu TerminalBench trên các scaffold có cả hai nhóm task (ít nhất OpenHands và mini-SWE-agent, theo Bảng A1 và `06:24`) có thể gặp PFA gần 0,17 chứ không ≤ 0,1. Đây là cùng loại dịch chuyển phân phối mà RQ3 xét giữa các scaffold, nhưng xảy ra bên trong một scaffold.
- **Đề xuất sửa:**
  1. nói rõ ở tóm tắt, 1.2, 4.3 và 10 rằng đảm bảo là biên theo scaffold trên hỗn hợp task và backbone của CodeTraceBench, không theo nhóm task và không theo run; nêu thành phần 922/1.012 run F⁺ thuộc TB ở 6.1;
  2. báo PFA và tỷ lệ phát hiện theo scaffold × nhóm task, và theo backbone (phân tích mô tả mới trên dự đoán E1); so phát hiện ở PFA khớp nhau trong từng nhóm task;
  3. thêm phân tích độ nhạy hiệu chỉnh theo nhóm (scaffold × nhóm task), dùng chính kết quả mà bài đã trích ở `02:41`; báo số ô có h = +∞ phát sinh; ghi rõ là sau E1.

### F04 — Tiêu chí "quanh α" của RQ3 chưa định nghĩa; con số "ba trong bốn" gộp vi phạm với bảo thủ (Major)

- **Vị trí:** `00:10`; `01:65`; `08:17–19`; `10:14`. Bằng chứng ở `bang-rq3.md:7–10` (Bảng 8) và `04:75`.
- **Loại:** diễn giải. **Nguồn:** EIC (W6), R1 (W6), DA (m3), người tổng hợp.
- **Cờ:** [ĐỔI CÂU CHỮ KẾT LUẬN RQ3]. Hướng "cần hiệu chỉnh lại" không đổi. Không cần run mới.
- **Bằng chứng:**
  - text `08:17`: "PFA vượt α ở Terminus2, ở cả hai mức α, và ở mini-SWE-agent khi α = 0,1; PFA gần 0 ở OpenHands."
  - Bảng 8, cách (a), α = 0,1: Terminus2 0,319 [0,254; 0,387]; mini-SWE-agent 0,146 [0,106; 0,188]; OpenHands 0,012 [0,005; 0,021] với tỷ lệ phát hiện 0,088 (cách (b) cho 0,197–0,203); SWE-agent 0,089 [0,038; 0,149].
  - Ràng buộc của bài là "không vượt α" (`04:75`: "ở mỗi scaffold và mỗi α, PFA theo trọng số task không vượt α.").
  - "Quanh α" không được định nghĩa ở đâu trong bài hay trong báo cáo P4.
- **Vì sao quan trọng:** theo ràng buộc của chính bài, ngưỡng nguồn vi phạm ở 2/4 scaffold đích khi α = 0,1. OpenHands thỏa ràng buộc nhưng quá bảo thủ, nên mất tỷ lệ phát hiện. SWE-agent chưa xác định được vì CI rộng. Con số "ba trong bốn" ở tóm tắt và kết luận phụ thuộc vào việc tính trường hợp bảo thủ là thất bại, và hai hiện tượng này có hệ quả ngược nhau cho người dùng.
- **Đề xuất sửa:** viết lại ở cả bốn chỗ, ví dụ: "ở α = 0,1, ngưỡng nguồn vượt α ở 2/4 scaffold đích (Terminus2, mini-SWE-agent), quá bảo thủ ở OpenHands (PFA 0,012; tỷ lệ phát hiện 0,088 so với khoảng 0,20 khi hiệu chỉnh lại) và chưa xác định được ở SWE-agent (CI rộng)". Nếu giữ cụm "quanh α" thì định nghĩa tiêu chí (ví dụ CI chứa α) và áp cùng tiêu chí cho cả cách (a) lẫn cách (b).

### F05 — Ý nghĩa của đóng góp so với bằng chứng (Major)

- **Vị trí:** `01:7–8`; `01:45–50`; `00:14`; `03:130`; `08:65–72`. Bằng chứng ở `bang-kiem-dinh.md:12, 16, 21`; `PL:131`; `pl-phat-hien-trong-d.md:7–14`; `pl-do-nhay-7.md:7, 11, 13`; `pl-do-nhay-9-vi-tri.md:7`; `bang-rq2.md:7–8`; `bang-rq1.md:7–8, 12, 14`.
- **Loại:** ý nghĩa, định vị đóng góp. **Nguồn:** EIC (W1, W7), R1 (W3), R2 (W4), R3 (W4, W5), DA (M5, M6, m5), người tổng hợp.
- **Cờ:** [ĐỔI ĐỊNH VỊ ĐÓNG GÓP VÀ CÂU CHỮ CỦA TÓM TẮT, KẾT LUẬN]. [CẦN METRIC MỚI] nếu thêm endpoint có phạt độ trễ, precision của báo động theo tỷ lệ thành công, hoặc "phát hiện khi run còn ít nhất m step". [CẦN RUN MỚI] (tùy chọn) nếu mô phỏng việc dừng run sau báo động.
- **Bằng chứng:**
  1. **Không phân biệt được với bộ đếm step.** Ở endpoint chính, p Holm = 0,08998 với cả B0 (s_k = k) và B4 (`bang-kiem-dinh.md:12, 16`). Theo phụ lục, B4 cũng gần một bộ đếm step: `PL:131` "B4 gần với một bộ đếm step; B0 là đối chứng cho tính chất này." Thêm chỉ số step k làm feature (M1k) tăng tỷ lệ phát hiện 0,053 (0,329 so với 0,276; `bang-rq1.md:7, 14`), nhiều hơn chênh lệch của M1 so với B0, B3 hay B4 (DA).
  2. **Báo động đến muộn.** Ở α = 0,1, phát hiện-trong-3 của M1 là 0,014, thấp nhất trong M1, M2, B0–B4 (0,014–0,020); chỉ khoảng 5% số phát hiện của M1 nằm trong 3 step sau τ (0,014/0,276). Trung vị độ trễ phát hiện là 15,0 step (`bang-rq2.md:7`). Trên run S có báo động, 55,4% số báo động rơi vào 30% cuối run (0,198 + 0,172 + 0,184; `pl-do-nhay-9-vi-tri.md:7`; R2).
  3. **Thời gian báo trước t_lock.** Ở độ nhạy 7, M1 báo trước t_commit (ứng với t_lock theo `PL:220`, "chưa đối chiếu nguyên văn") trên 0,090 run thất bại, thấp hơn B2 (0,120) và B4 (0,139) (`pl-do-nhay-7.md:7, 11, 13`). Mục 8.3 chỉ đặt M1 cạnh B0 (`08:49`). Động cơ của bài lại là can thiệp sớm: `01:8` "cần ngăn hoặc phát hiện lỗi quyết định sớm trong trajectory".
  4. **Kênh artifact code không có hiệu ứng đo được.** Kênh này là điểm phân biệt được nêu ở `01:47–48` và `03:130`. A1 có Δ = 0,013 [−0,013; 0,039], p Holm = 1,00000 ở α = 0,1 (`bang-kiem-dinh.md:21`). Ở phạm vi gộp, A1 đạt 0,277 và A1e (bỏ nhóm A-edit) đạt 0,286, đều nhỉnh hơn M1 0,276 (`bang-rq1.md:7, 8, 12`). Bài không có ablation riêng cho 5 feature ruff (`a_syn`, `a_flake`, `a_sec`, `a_lint_delta`, `a_lint_w10`), trong khi lint là phần được nêu là mới (EIC). Lợi thế, không có ý nghĩa, của M1 so với B0 lại đến từ mini-SWE-agent, đúng scaffold mà 12 feature suy từ nội dung sửa bị để trống (`05:42`; R2).
  5. **M2 gần bằng M1.** Hồi quy logistic đạt 0,272 so với 0,276 (`bang-rq2.md:7–8`), nên bằng chứng chưa cho thấy cần GBDT (R1).
  6. **Thiếu góc nhìn vận hành.** Bài tự nêu giá trị điểm vận hành "phụ thuộc chi phí của báo động giả và của bỏ lỡ trong từng cách dùng, mà bài không đo" (`08:69`). Phần đánh đổi chi phí chỉ có số của M1 (`09:52`), dù B0 gần như không tốn gì. Theo phép tính của R3 (người tổng hợp kiểm lại; giả định tỷ lệ báo động trong từng quần thể không đổi), chỉ khoảng 49% số báo động là "phát hiện" theo định nghĩa của bài. Nếu tỷ lệ thành công của harness là 0,8, chỉ khoảng 45% báo động rơi vào run thất bại.
  7. Từ khóa có "phát hiện thay đổi nhanh nhất" (`00:14`). Báo cáo P4 ghi câu hỏi khó nhất của lượt review trước là "đây có phải phát hiện *nhanh nhất* không?" (báo cáo P4, dòng 393).
- **Vì sao quan trọng:** với tạp chí SE, câu hỏi "so what" sẽ là trung tâm. Bài trung thực ở từng điểm riêng lẻ, nhưng mục 1.3 vẫn đóng khung detector và kênh artifact code là đóng góp. Mục này chưa phản ánh việc bằng chứng không tách được M1 khỏi một bộ đếm step ở endpoint chính.
- **Đề xuất sửa:**
  1. định vị lại đóng góp chính, theo gợi ý của EIC: (a) công thức hóa bài toán cùng giao thức đánh giá có hiệu chỉnh và pre-registration; (b) bằng chứng thực nghiệm rằng feature rẻ không gọi LLM chưa vượt baseline độ dài ở endpoint này; (c) bài học vận hành của RQ3;
  2. nêu kết quả null của A1 và A1e ngay trong đóng góp 2 (`01:47–48`); nếu muốn giữ claim về lint thì cần ablation riêng cho các feature ruff (run mới);
  3. bỏ hoặc giải thích cụm "nhanh nhất" trong từ khóa và tiêu đề (khi có tiêu đề);
  4. thêm một mục hàm ý cho người xây harness: chi phí bằng 0 của B0, hành động dự kiến sau báo động (cảnh báo, dừng, hay leo thang), và những gì điểm vận hành hiện tại hỗ trợ được;
  5. đưa phát hiện-trong-d và báo trước t_lock của mọi phương pháp vào 8.3 và 8.5;
  6. nếu muốn có endpoint phạt độ trễ hoặc metric precision, đó là metric mới; nên báo như phân tích khám phá hoặc đăng ký qua amendment.

### F06 — Khả năng kiểm chứng pre-registration và các tham chiếu nội bộ (Major)

- **Vị trí:** `00:6`; `01:49`; `06:16`, `06:69`, `06:148–153`, `06:163`; `09:70`; `11:26`; `PL:5`, `PL:15`, `PL:31`; các tham chiếu "#n" ở 06, 09 và phụ lục.
- **Loại:** minh bạch, tái lập. **Nguồn:** EIC (W5), R3 (W7), DA (m7), người tổng hợp.
- **Cờ:** [ẢNH HƯỞNG KHẢ NĂNG KIỂM CHỨNG ĐÓNG GÓP 3]. Không cần run mới.
- **Bằng chứng:**
  - `06:150`: "Phần A commit `1241f2a` ngày 2026-10-20, trước khi đếm số liệu P0". Repo chưa công bố: `11:26` "**[Chờ GVHD.]** Ba phương án đang xét".
  - Tham chiếu nội bộ người đọc không tra được: `06:16` "quyết định #22"; `06:69` "P3 có hai điểm dừng đăng ký trước"; `06:163` "#14, #15 do user quyết"; `09:70` tên script `render_report.py`; `PL:5` đường dẫn `docs/2026-10-22-p4-results/phu-luc.md`; `PL:31` "thiết kế P2 §2.3".
  - Bài không định nghĩa P0–P4; E1 chỉ được định nghĩa ngầm ở `06:153`.
  - Đóng góp 3 nêu "Một đánh giá có pre-registration trên 4 scaffold" (`01:49`).
- **Vì sao quan trọng:** commit trong một repo chưa công bố không cho người đọc kiểm mốc thời gian, và lịch sử git do tác giả kiểm soát. Pre-registration là một đóng góp được nêu, nên phải kiểm được. DA ghi chú rằng mức nghiêm trọng phụ thuộc chuẩn mực đăng ký có dấu thời gian của bên thứ ba, mà DA không neo được bằng nguồn; người tổng hợp vẫn xếp Major vì đây là đóng góp được nêu ở tóm tắt.
- **Đề xuất sửa:**
  1. công bố Phần A, Phần B, các amendment, bảng sai lệch, trích các quyết định liên quan, code và output của run (trừ nhãn Failure as a Process) thành một bản lưu trữ có DOI, và dẫn trong bài;
  2. nếu không có đăng ký bên ngoài, gọi đúng tên, ví dụ "pre-registration nội bộ, có mốc thời gian git" (EIC);
  3. thêm một bảng ngắn định nghĩa các giai đoạn (P0–P4, E1, E2), hoặc thay bằng tên mô tả; thay "#n" bằng tham chiếu tới tài liệu bổ sung;
  4. chốt khai báo code trước khi đăng.

### F07 — Độ tin cậy và độ đầy đủ của nhãn τ chưa được định lượng (Major)

- **Vị trí:** `02:55–58`, `02:63–65`; `04:11`; `06:13–15`; `09:22–27`. Bằng chứng ở `bang-du-lieu.md:7`, `pl-do-nhay-7.md:5, 7`, `PL:222`.
- **Loại:** construct validity. **Nguồn:** R2 (W2), DA (M8), EIC (W2, phần 13/33), người tổng hợp.
- **Cờ:** [CẦN PHÂN TÍCH MỚI]. Có thể đổi độ lớn các tỷ lệ; không nhất thiết đổi chiều so sánh.
- **Bằng chứng:**
  - `02:65`: "13/33 nhóm trajectory trùng được gán τ hoặc quần thể khác nhau giữa các bản"; `09:22`: "τ là định nghĩa vận hành (mục 4.2), và độ tin cậy của nó chưa được đo"; κ chỉ đo trên error-critical step (`02:58`).
  - 539 run F⁰ chiếm 34,8% số run thất bại (539/1.551) và không có step `incorrect` nào (R2). Trong phần ghép với Failure as a Process, Bảng A17 có cột tỷ lệ phát hiện theo τ′ = t_err trên riêng run F⁰ (`PL:222`), tức có run F⁰ mang lỗi quyết định theo nguồn nhãn kia mà CodeTraceBench không gán `incorrect`.
  - Điều kiện aligned chỉ là khớp số step (`04:11`), không kiểm khớp nội dung của step τ (R2).
- **Vì sao quan trọng:**
  - 13/33 (khoảng 39%) nhóm trajectory giống hệt nhau mang τ hoặc quần thể khác nhau là bằng chứng trực tiếp về nhiễu ở chính construct đích. Bộ lọc loại các nhóm này (`06:13`), nhưng các run không trùng không có phép kiểm tương tự.
  - Nếu một phần mâu thuẫn là ở quần thể (cùng trajectory nhưng khác `solved`), tập hiệu chỉnh S có thể lẫn run thất bại, và đảm bảo PFA đặt trên một quần thể khác với quần thể bài mô tả (DA).
  - Báo sớm, độ trễ phát hiện và định vị nhạy với sai số của τ; tỷ lệ phát hiện ít nhạy hơn vì báo động thường đến muộn. Nếu nhãn bỏ sót step lỗi sớm hơn, như F⁰ gợi ý, một phần "báo sớm" có thể là cảnh báo đúng (R2).
- **Đề xuất sửa:**
  1. tách 13 nhóm mâu thuẫn theo loại (khác τ hay khác quần thể) và báo số đếm;
  2. thêm phân tích độ nhạy với τ dịch ±1 và ±3 step, báo tỷ lệ phát hiện, báo sớm và độ trễ (phân tích mới, chưa đăng ký);
  3. kiểm khớp nội dung của step τ trên một mẫu nhỏ ở mỗi scaffold;
  4. nêu trong 9.2 metric nào nhạy và metric nào ít nhạy với sai số nhỏ của τ, kèm lý do.

### F08 — Cấu hình đã chọn sau tune không được báo cáo (Minor)

- **Vị trí:** `05:71`; `06:64`; `PL:142` (Bảng A3); `08:14`; `01:63`; `10:12`.
- **Nguồn:** R1 (W5, câu hỏi 3), người tổng hợp. **Cờ:** [CẦN BÁO CÁO THÊM — số đã có trong run tune]; [CÓ THỂ ĐỔI CÂU CHỮ KẾT LUẬN RQ1 VỀ A4].
- **Bằng chứng:** Bảng A3 chỉ cho không gian tham số. `05:71` "Hai tham số c ∈ {3, ∞} và δ ∈ {0; 0,5; 1} được tune cùng tham số của GBDT". Kết luận `08:14`: "Vì A4 khác M1 cả ở phần chặn ±c (mục 6.4), hiệu này không quy riêng được cho việc cộng dồn."
- **Vì sao quan trọng:** nếu M1 chọn c = ∞ ở mọi outer fold thì A4 không khác M1 ở phần chặn, và câu kết luận về A4 đổi. Cấu hình đã chọn cũng là thông tin tái lập cơ bản.
- **Đề xuất sửa:** thêm bảng cấu hình đã chọn theo outer fold cho M1, A1–A3, B2, B3, B4; sửa câu về A4 theo bảng đó.

### F09 — Tóm tắt nêu kết quả A4 mà không kèm caveat về phần chặn (Minor)

- **Vị trí:** `00:9` so với `01:63`, `08:14`, `10:12`. **Nguồn:** R1 (minor), người tổng hợp. **Cờ:** [ĐỔI CÂU CHỮ KẾT LUẬN RQ1 Ở TÓM TẮT].
- **Bằng chứng:** `00:9` "so với biến thể bỏ phần cộng dồn, M1 phát hiện nhiều hơn với khác biệt có ý nghĩa ở α = 0,05"; thân bài luôn kèm "Vì A4 khác M1 cả ở phần chặn ±c" (`01:63`).
- **Đề xuất sửa:** thêm vào tóm tắt "(A4 bỏ cả phần chặn ±c)", hoặc sửa theo F08 và F29.

### F10 — Còn feature có tính chất đồng hồ, trái với lý do thiết kế (Minor)

- **Vị trí:** `05:34–37`; `PL:73`, `PL:83`; `06:21`. **Nguồn:** người tổng hợp. **Cờ:** [CẦN RUN MỚI] chỉ nếu muốn báo biến thể bỏ các feature này.
- **Bằng chứng:** `05:35` "khoảng cách tới một sự kiện trước đó bị chặn ở 50"; `PL:73` `a_since_edit` = "min(k − step sửa gần nhất, 50)"; `PL:83` `t_since_pass` = "min(k − lần test pass gần nhất, 50)"; trung vị độ dài run là 34 (F⁺) và 25 (S) (`06:21`).
- **Vì sao quan trọng:** ngưỡng chặn 50 lớn hơn trung vị độ dài run, nên các feature này tăng tuyến tính theo k trong phần lớn run, đúng loại "đồng hồ" mà `05:36` muốn loại. Điểm này liên quan trực tiếp tới cách giải thích bằng độ dài run (F27).
- **Đề xuất sửa:** nêu trong 5.2 và 9.2 rằng các feature khoảng cách bị chặn ở 50 vẫn mang thông tin thời gian trong phạm vi độ dài điển hình.

### F11 — Lập luận "M1 không dựa vào mô tả task" ở 8.2 chưa đứng được (Minor)

- **Vị trí:** `08:34–35`; `09:35`; `pl-do-nhay-9-vi-tri.md:7, 9, 11–13`. **Nguồn:** DA (m1), R1 (minor), người tổng hợp.
- **Bằng chứng:**
  - `08:34` "Các phân tích đã đăng ký không cho thấy M1 dựa vào mô tả task": lý do thứ nhất là A3 không có ý nghĩa. Đây chỉ là thiếu ý nghĩa thống kê, không phải bằng chứng vắng mặt (DA).
  - Lý do thứ hai là `08:35` "tỷ lệ báo động của M1 trên run S ở α = 0,1 rơi vào khoảng đầu tiên, (0; 0,1], là 0,000". Bảng A18 cho thấy B0 (đếm step, không dùng mô tả task), B2, B3, B4 cũng có 0,000 ở khoảng này. Chính `09:35` thừa nhận "phân bố vị trí báo động cũng chịu ảnh hưởng của việc cộng dồn".
- **Đề xuất sửa:** bỏ hoặc viết lại đoạn này; nếu giữ, nêu rõ logic và đặt cạnh B0, A4.

### F12 — Định vị ở mở đầu và với láng giềng gần nhất chưa chính xác (Major)

- **Vị trí:** `01:10–13`; `03:62`, `03:66`; `03:119` (Bảng 11); `03:136`. Bằng chứng ở README ghi chú dòng 64, 72 và §5.
- **Loại:** định vị. **Nguồn:** R2 (W6), người tổng hợp.
- **Cờ:** [ĐỔI CÂU CHỮ CỦA ĐIỂM PHÂN BIỆT (a) VÀ CỦA MỞ ĐẦU]. Không cần run mới.
- **Bằng chứng:**
  - Mục 1.1 dựng khoảng trống bằng hai công trình offline: `01:13` "Cách làm này không báo được lỗi trong lúc run còn chạy." Mục này không nhắc các monitor online trên coding agent ở `03:62–65` (EarlyEval, AgentStop, Fail-Fast, StopLoss).
  - EarlyEval là láng giềng gần nhất về miền và mô hình: cùng SWE-bench Verified và TerminalBench, trùng 3/4 scaffold (OpenHands, mini-SWE-agent, Terminus-2), cũng dùng LightGBM (README ghi chú dòng 64; `03:62`). Thế nhưng `03:136` xếp EarlyEval chung với lý do "ba công trình này khác bài về miền, nhãn đích hoặc loại đảm bảo".
  - README ghi chú dòng 72 mô tả nhãn của Monitoring Web Agents là "LLM judge gán, đối chiếu người trên 150 trajectory"; README §5 gọi thiết kế đánh giá của bài này là gần nhất. Bản thảo chỉ ghi "k* (LLM làm giám khảo)" (`03:119`) và "k* do LLM làm giám khảo gán" (`03:66`).
- **Vì sao quan trọng:** người đọc mở đầu dễ hiểu rằng giám sát online cho coding agent là khoảng trống, trong khi khoảng trống thực sự hẹp hơn: đích τ do người gán, cùng đảm bảo PFA theo scaffold. Bỏ chi tiết đối chiếu người của k* làm khoảng cách với Monitoring Web Agents, tức điểm phân biệt (a), trông lớn hơn thực tế.
- **Đề xuất sửa:**
  1. viết lại 1.1, nêu các monitor online dùng đích kết cục run trên coding agent;
  2. thêm vào 3.5 một đoạn coi EarlyEval là láng giềng gần nhất về miền, scaffold và mô hình, và Monitoring Web Agents là láng giềng gần nhất về thiết kế đánh giá;
  3. bổ sung việc đối chiếu người trên 150 trajectory vào `03:66` và Bảng 11.

### F13 — Câu về tính mới của kênh artifact code rộng hơn điều bài kiểm được (Minor)

- **Vị trí:** `01:48`; `03:64–65`. **Nguồn:** R2 (W4), EIC (W1), người tổng hợp.
- **Bằng chứng:** `01:48` "Trong phạm vi khảo sát (mục 3.5), không công trình nào dùng feature lấy từ mã nguồn agent sinh ra." README ghi chú §6(b) giới hạn hẹp hơn: "(lint, phân tích tĩnh)". Fail-Fast "fine-tune một LM nhỏ chấm prefix ở mỗi bước" (`03:64`) và StopLoss "chấm các tool step gần nhất" (`03:65`) đều nhận mã nguồn agent ghi làm đầu vào.
- **Đề xuất sửa:** viết chính xác hơn, ví dụ "feature tường minh từ lint (ruff) trên nội dung file `.py` mà agent ghi, dùng làm tín hiệu online không gọi LLM" (gần với `03:130`).

### F14 — Bảng 11 bỏ một trong năm công trình có đảm bảo báo động giả (Minor)

- **Vị trí:** `03:40`, `03:57–58`, `03:101–123`. **Nguồn:** người tổng hợp.
- **Bằng chứng:** `03:40` "năm công trình có đảm bảo cho báo động giả" (CURA, PrefixGuard v2, E-valuator, Doomed from the Start, Schirmer et al.); Bảng 11 có bốn công trình đầu, không có Schirmer et al. (`03:57`).
- **Đề xuất sửa:** thêm một hàng cho Schirmer et al., hoặc nêu tiêu chí chọn 15 công trình của Bảng 11.

### F15 — Độ phân tán của một lần hiệu chỉnh lại bị báo thấp (Major)

- **Vị trí:** `06:94–97`; `07:60`; `08:20`; `10:14–15`; `00:10`. Bằng chứng ở `bang-rq3.md:18–24`, `pl-rq3-n.md:8–9`, `02:35`, `05:80`.
- **Loại:** diễn giải, thực tiễn. **Nguồn:** R3 (W3), R1 (W6), DA (M7), người tổng hợp.
- **Cờ:** [CẦN PHÂN TÍCH MỚI]: phân bố PFA theo từng fold, tức theo từng lần hiệu chỉnh, từ output RQ3 đã có. [ĐỔI CÂU CHỮ KẾT LUẬN RQ3]: thêm độ phân tán.
- **Bằng chứng:**
  - Bài báo "trung bình ± độ lệch chuẩn qua 100 cặp (seed, lần rút)" (`06:96`) với metric "gộp 5 fold" (`06:97`). Mỗi cặp vì vậy là trung bình của 5 lần hiệu chỉnh khác nhau (R3).
  - Phép tính lý thuyết theo phân phối Beta mà bài nêu ở `02:35` (R3, DA tính; người tổng hợp kiểm lại; không phải số đo): với α = 0,1 và n = 20, PFA có điều kiện ~ Beta(2, 19), độ lệch chuẩn khoảng 0,063. Chia √5 được khoảng 0,028, khớp ±0,026–0,033 ở `bang-rq3.md:18, 21–23`. Với một lần hiệu chỉnh: P(PFA > 0,15) ≈ 0,18 và P(PFA > 0,2) ≈ 0,07.
  - Ở SWE-agent và Terminus2, mỗi lần rút lấy 20 task trong tối thiểu 32 và 44 task (`pl-rq3-n.md:8–9`), nên các lần rút trùng nhau nhiều (R3).
  - `08:20` viết "đưa PFA về quanh α ở cả bốn scaffold" mà không kèm "trung bình", khác `00:10` và `10:14`.
- **Vì sao quan trọng:** người triển khai hiệu chỉnh lại một lần, với một tập task. Con số họ cần là phân bố PFA của chính lần hiệu chỉnh đó, không phải trung bình qua 5 fold. Khuyến nghị ở `10:15` ("ngưỡng cần được hiệu chỉnh lại") phụ thuộc trực tiếp vào con số này.
- **Đề xuất sửa:**
  1. báo phân bố PFA theo từng lần hiệu chỉnh (tỷ lệ lần có PFA > α và > 1,5α), hoặc thêm bảng lý thuyết từ n sang các phân vị của PFA có điều kiện;
  2. viết lại `08:20` và `10:14`, ví dụ: "trung bình đạt quanh α; với n = 20, một lần hiệu chỉnh có thể cho PFA khoảng 0,2";
  3. đưa yêu cầu tối thiểu (n ≥ 9 task có run S ở α = 0,1; n ≥ 19 ở α = 0,05; `05:80`) vào kết luận.

### F16 — Chưa có luồng lọc dữ liệu đầy đủ từ 3.316 xuống 2.765 run (Minor)

- **Vị trí:** `06:7–17`; `06:24`. **Nguồn:** người tổng hợp.
- **Bằng chứng:** `06:8` "Split `full` có 3.316 dòng manifest"; `06:17` "Còn lại 2.765 run được giữ (S 1.214, F⁺ 1.012, F⁰ 539)". Chỉ có vài con số rời: 106 run Terminus2 bị loại, 0 run vi phạm τ ≤ `step_count`, 197 run mini-SWE-agent trên TB không có file trajectory.
- **Vì sao quan trọng:** 551 dòng bị loại. Số loại theo từng tiêu chí cần để đánh giá thiên lệch chọn mẫu, nhất là khi phần lớn run mini-SWE-agent bị loại là run thất bại (`06:24`), và chính scaffold này dẫn dắt F01.
- **Đề xuất sửa:** thêm một bảng luồng lọc (số dòng còn lại sau từng tiêu chí, theo scaffold), lấy từ data card.

### F17 — Bài không nêu tên 9 ô có PFA điểm > α, và không bàn độ lệch so với kỳ vọng tham chiếu (Minor)

- **Vị trí:** `07:35–36`; `bang-rq2-scaffold.md:23, 31`; báo cáo P4 dòng 86–96. **Nguồn:** người tổng hợp, R1 (minor).
- **Bằng chứng:** `07:35` "có 9/56 ô có PFA điểm lớn hơn α nhưng cận dưới CI không lớn hơn α." Báo cáo P4 liệt kê 9 ô, gồm `| M1 | Terminus2 | 0,05 | 0,056 [0,024; 0,093] |` (dòng 90). Kỳ vọng tham chiếu của ô này là 0,038; của M1 ở SWE-agent, α = 0,05 là 0,017 so với PFA 0,038 (R1).
- **Đề xuất sửa:** liệt kê 9 ô (bảng nhỏ trong phụ lục), nói rõ một ô là của M1; bình luận ngắn về các ô lệch xa kỳ vọng tham chiếu.

### F18 — Mục tiêu tune lệch với ràng buộc đánh giá (Minor)

- **Vị trí:** `06:61`. **Nguồn:** R1 (W8), người tổng hợp.
- **Bằng chứng:** `06:61` "với ngưỡng trong mẫu theo scaffold (cặp nhỏ thứ ⌈0,9·n⌉ của mọi run S trong fold đó)". Tune chỉ ở α = 0,1 và dùng mọi run S (gần PFA theo run), trong khi đánh giá đặt ngưỡng trên một run mỗi task. Task TB có trung bình khoảng 4,5 run S, task SWE khoảng 1,4 (`bang-du-lieu.md:8–9`), nên hai cách đặt ngưỡng cân hai nhóm khác nhau (liên quan F03).
- **Vì sao quan trọng:** mọi so sánh ở α = 0,05, gồm kết quả A4 duy nhất có ý nghĩa của RQ1, dùng cấu hình tune cho α = 0,1 theo một ràng buộc khác.
- **Đề xuất sửa:** nêu rõ điều này ở 6.3 và một dòng ở 9.1.

### F19 — Giai đoạn P0 không được mô tả (Minor)

- **Vị trí:** `06:150`. **Nguồn:** người tổng hợp.
- **Bằng chứng:** `06:150` "Phần A commit `1241f2a` ngày 2026-10-20, trước khi đếm số liệu P0".
- **Đề xuất sửa:** mô tả ngắn P0 đã tính gì, và có đại lượng nào dựa trên nhãn được xem trước khi chốt Phần B không (đi kèm F06).

### F20 — Mẫu và các cột của độ nhạy 7 chưa được định nghĩa rõ (Minor)

- **Vị trí:** `08:48`, `08:50`, `08:61`; `PL:219–222`; `pl-do-nhay-7.md:5`. **Nguồn:** R3 (W4, minor), người tổng hợp.
- **Bằng chứng:**
  - `08:48` "trên 632 run thất bại (F⁺ và F⁰; 84 task)"; Bảng 12 mô tả prefix monitor của Failure as a Process trên "2.659 tiền tố của 600 trajectory Terminal-Bench" (`08:61`); `08:50` "Chỉ số step của hai nguồn chỉ được kiểm khớp nội dung ở OpenHands".
  - `PL:222` chỉ định nghĩa cột cuối của Bảng A17. Hai cột "báo trước t_commit" và "trung vị thời gian báo trước" chưa có mẫu số hay điều kiện (τ′ ≤ a < t_commit, hay chỉ a < t_commit).
- **Đề xuất sửa:** nêu kích thước tập nhãn của Failure as a Process, cách ghép, số run ghép được theo scaffold, và số run không thuộc OpenHands vẫn được giữ dù chưa kiểm khớp chỉ số step; định nghĩa đủ các cột của Bảng A17.

### F21 — Độ nhạy 6, bằng chứng trực tiếp nhất về thay đổi quanh τ, không được bàn và chưa có đối chứng (Minor)

- **Vị trí:** `PL:215–217`; `pl-do-nhay-6.md:7`; chương 08. **Nguồn:** DA (M1), R2 (W1(b)), R3 (W6), R1 (câu hỏi 1), người tổng hợp. **Cờ:** [CẦN PHÂN TÍCH MỚI] cho phép đối chứng.
- **Bằng chứng:** Bảng A16: hiệu trung bình ℓ_k trên [τ, τ + 4] trừ trên [τ − 5, τ − 1] của M1 là 1,024 [0,909; 1,144]; theo scaffold, cao nhất ở mini-SWE-agent (1,462), scaffold có 12 feature để trống. Chương 08 dẫn độ nhạy 5, 7, 8, 9 nhưng không dẫn độ nhạy 6.
- **Vì sao quan trọng:** đây là số ủng hộ tiền đề "có thay đổi quan sát được tại τ". Tuy vậy, một xu hướng tăng theo k cũng cho hiệu dương, nên số này cần một phép đối chứng.
- **Đề xuất sửa:** bàn độ nhạy 6 ở 8.2; tính cùng hiệu tại một τ giả (τ ± 10, hoặc cùng vị trí tương đối trên run S) để tách thay đổi tại τ khỏi xu hướng theo thời gian.

### F22 — Chưa tách được M1 phát hiện τ hay dự đoán thất bại và độ dài run (Major)

- **Vị trí:** `01:45–46`; `05:57`; `04:45`; `02:55`; `03:137`; `09:28`; `10:25`. Bằng chứng ở `pl-bao-dong-khac.md:7, 9` (Bảng A10), `bang-rq2.md:7, 9, 13`, `pl-f1.md:22`, `07:76–77`.
- **Loại:** construct validity. **Nguồn:** EIC (W2), R1 (W3), R2 (W1, W2), R3 (W6), DA (M1, M9, "Unexamined Premise"), người tổng hợp.
- **Cờ:** [CẦN RUN MỚI]: biến thể cùng pipeline train bằng nhãn kết cục run, chấm bằng các metric theo τ; phân tích khám phá ngoài pre-registration. [CẦN PHÂN TÍCH MỚI]: số run S có step `incorrect`, phân bố vị trí τ. [CÓ THỂ ĐỔI ĐỊNH VỊ ĐÓNG GÓP 1].
- **Bằng chứng:**
  - Nhãn train phụ thuộc kết cục: `05:57` "Nhãn step là y = 1 khi run thuộc F⁺ và k ≥ τ, còn lại y = 0". Báo động giả cũng định nghĩa theo kết cục: `04:45` "Trên run S, mọi báo động là báo động giả, kể cả khi run có step `incorrect`."
  - Quy trình gán nhãn khác nhau theo kết cục: `02:55` "người gán truy ngược từ test lỗi của run thất bại tới error-critical step, và đánh dấu step thừa hoặc thử-sai trong run thành công".
  - Ước lượng suy ra (R2, DA; người tổng hợp kiểm lại; cần tác giả xác nhận): trần F1 0,406 là tỷ lệ run có G khác rỗng trên 913 run `verified` (`07:76–77`), tức khoảng 371 run. Trừ 205 run F⁺ còn khoảng 166, tức khoảng 34% trong 488 run S `verified` có ít nhất một step `incorrect`.
  - Bảng A10, α = 0,1: M1 báo động trên 0,210 [0,167; 0,257] run F⁰, so với PFA trên S0 là 0,067; B0 có 0,260 so với 0,066 (`pl-bao-dong-khac.md:7, 9`).
  - Phép tính của R2 (người tổng hợp kiểm lại; không có CI): trên mọi run thất bại (F⁺ ∪ F⁰), tỷ lệ run có báo động bất kỳ là khoảng 0,296 với M1 và 0,294 với B0, ở PFA theo run gần bằng nhau (0,089 và 0,087). Trên run F⁺, tỷ lệ có báo động bất kỳ là 0,342 với M1 và 0,339 với B4 (R1), nên τ chủ yếu chỉ tách phần báo sớm.
  - Không có baseline học có giám sát trên nhãn kết cục run, dù đây là loại của các công trình gần nhất (EarlyEval, PrefixGuard, StopLoss) và có thể dựng bằng chính pipeline M1 (DA).
  - Bài tự nêu: `03:137` "Bài chưa đo giá trị của nhãn τ so với nhãn kết cục run".
- **Vì sao quan trọng:** ở mức kết cục run, M1 báo động trên tỷ lệ run thất bại gần như bằng B0. Mẫu này nhất quán với việc M1 phản ứng với độ dài hoặc thất bại nói chung hơn là với step được gán `incorrect`. Nếu một detector train bằng nhãn kết cục cho kết quả tương đương trên các metric theo τ, đóng góp "bài toán" (đích τ) phải viết lại, và bài rơi vào nhóm dự đoán thất bại online mà nó chưa so trực tiếp.
- **Đề xuất sửa:**
  1. thêm một phân tích khám phá, ghi rõ ngoài pre-registration: giữ nguyên 49 feature, GBDT, CUSUM và ngưỡng conformal, chỉ đổi nhãn (y = 1 cho mọi step của run thất bại, hoặc cho H step cuối); đánh giá trên cùng các metric theo τ, cộng báo động trên F⁰, phát hiện-trong-d và báo trước t_lock;
  2. báo số run S có G ≠ ∅, phân bố vị trí step `incorrect` đầu tiên trên S và trên F⁺, số run có τ = 1; làm rõ step "thử-sai" trong run thành công được gán `incorrect` hay `unuseful`;
  3. nếu không làm được biến thể này, thêm lập luận vì sao τ hữu ích cho người dùng (ví dụ dùng τ̂ để quay lui), kèm số định vị hiện có, và đưa giới hạn này lên tóm tắt;
  4. bàn trong 9.2 rằng `solved` dựa trên test pass, nên một phần "báo động giả" có thể là cảnh báo đúng về chất lượng code (nhận định của R2, chưa xác minh bằng nguồn).

### F23 — PFA ở RQ3 cách (b) là hệ quả theo cấu trúc; chi phí chuyển scaffold về tỷ lệ phát hiện chưa đo được sạch (Minor)

- **Vị trí:** `03:131`; `07:55–61`; `10:14–15`; `05:79–84`. **Nguồn:** EIC (W6), R1 (W6), DA (M7). Mức nghiêm trọng có bất đồng (mục 3.4).
- **Cờ:** [CẦN RUN MỚI] (đối chứng cùng cỡ dữ liệu train); [ĐỔI CÁCH ĐÓNG KHUNG ĐIỂM PHÂN BIỆT (c)].
- **Bằng chứng:** cách (b) hiệu chỉnh trên run S của chính scaffold đích, nên theo `05:84`, PFA kỳ vọng không vượt 1 − r/(n+1). Với n ∈ {20, 50, 100} và α = 0,1, giá trị này là 0,095–0,099 (tính từ công thức ở `05:79`); số quan sát được là 0,072–0,097 (`07:60`). `07:61` "Mô hình của RQ3 được train trên ít dữ liệu hơn M1 chính". RQ3 không có baseline nào (DA).
- **Vì sao quan trọng:** kết quả "hiệu chỉnh lại thì giữ được PFA" là xác nhận lý thuyết, đúng cho mọi detector, không phải bằng chứng mới. Đại lượng có thông tin là mức mất tỷ lệ phát hiện khi train trên scaffold khác, nhưng đại lượng này lẫn với việc có ít dữ liệu train hơn.
- **Đề xuất sửa:** nói rõ ở 7.3 và 1.3 rằng PFA ở cách (b) được đảm bảo theo cấu trúc; đóng khung (c) là bằng chứng về việc ngưỡng nguồn không chuyển được; nếu muốn ước chi phí chuyển scaffold, thêm một đối chứng cùng cỡ dữ liệu train có scaffold đích.

### F24 — Chưa nêu giới hạn về việc không so với monitor dùng LLM (Minor)

- **Vị trí:** `01:17`; `09:53`; `03:111–115`. **Nguồn:** EIC (W7).
- **Bằng chứng:** `01:17` "bài chọn một detector không gọi LLM khi chạy"; `09:53` chỉ liệt kê CURA, PrefixGuard, EarlyEval, cả ba không gọi LLM khi chấm (Bảng 11).
- **Vì sao quan trọng:** lựa chọn "không gọi LLM" được biện minh bằng chi phí, nhưng bài không so chi phí hay độ chính xác với một monitor dùng LLM trên τ (ví dụ kiểu Fail-Fast, StopLoss ở `03:64–65`).
- **Đề xuất sửa:** thêm vào 9.3 một gạch đầu dòng về giới hạn này, kèm lý do.

### F25 — Việc để RQ4 sang bản sau không có trong bảng sai lệch (Minor)

- **Vị trí:** `01:39`; `06:155–172`. **Nguồn:** EIC (W8).
- **Bằng chứng:** `01:39` "Pre-registration còn có RQ4, độ trễ mỗi tool call khi M1 chạy như plugin trong hook của Claude Code"; `06:155` "Bảng 4 liệt kê mọi sai lệch so với các văn bản này, theo thứ tự thời gian." Bảng 4 không có dòng nào về RQ4.
- **Đề xuất sửa:** thêm một dòng vào Bảng 4 ghi thời điểm quyết định, lý do, và việc quyết định không phụ thuộc kết quả.

### F26 — Giao thức tìm kiếm văn liệu chưa được báo, và văn liệu SE còn hẹp (Minor)

- **Vị trí:** `03:5`; `01:48`. **Nguồn:** EIC (W9), R2 (W9, minor 11).
- **Bằng chứng:** `03:5` "Phạm vi khảo sát gồm một lượt tìm kiếm web ngày 2026-10-22 và lượt đọc toàn văn 23 công trình ngày 2026-10-23"; không có nguồn, chuỗi tìm kiếm hay tiêu chí chọn. README ghi chú liệt kê 26 ghi chú đọc toàn văn (gồm nhóm I, đọc cho chương 02), nên cách đếm 23 cần nói rõ.
- **Vì sao quan trọng:** các câu "không công trình nào" được giới hạn "trong phạm vi khảo sát", nên phạm vi đó phải tái lập được. R2 gợi ý các hướng văn liệu SE chưa có trong bài (phát hiện bất thường trên log, runtime monitoring và verification, phân tích tĩnh và bảo mật của code do LLM sinh); R2 chưa xác minh tài liệu cụ thể nào.
- **Đề xuất sửa:** báo nguồn, chuỗi tìm kiếm, ngày, tiêu chí chọn và danh sách 17 mục chỉ đọc abstract ở phụ lục; nói rõ cách đếm 23; quét lại trước khi nộp; nếu thêm văn liệu SE, tác giả tự tra nguồn trước.

### F27 — Lập luận chống nhiễu độ dài ở 8.2 dựa trên độ nhạy 5a một chiều (Major)

- **Vị trí:** `08:29–32`; `09:34–36`; `PL:211`. Bằng chứng ở `pl-do-nhay-5.md:7, 9` (Bảng A15) và `bang-rq2.md:9`.
- **Loại:** lập luận, phân tích. **Nguồn:** R1 (W4), DA (M4).
- **Cờ:** [CẦN PHÂN TÍCH MỚI]; [ĐỔI DIỄN GIẢI Ở 8.2].
- **Bằng chứng:**
  - `08:32` "trên các run F⁺ ngắn tới mức B0 không thể báo động, M1 vẫn phát hiện 0,180 [0,146; 0,215]". Bảng A15 chỉ có vế F⁺; không có tỷ lệ báo động trên run S trong cùng điều kiện.
  - Tập "B0 không thể báo động" chiếm 68,8% run F⁺ (B0 bỏ lỡ 0,688; `bang-rq2.md:9`). Ước lượng xấp xỉ của R1 và DA (người tổng hợp kiểm lại; 5a tính theo seed × fold × scaffold nên chỉ là xấp xỉ): trên 31,2% run F⁺ còn lại, M1 phát hiện khoảng 0,49 còn B0 khoảng 0,79.
- **Vì sao quan trọng:** phương pháp nào có báo động giả trên run S ngắn thì cũng "phát hiện" được một phần run F⁺ ngắn. Muốn cho thấy tín hiệu ngoài độ dài, cần tỷ lệ báo động trên run S cùng tầng độ dài, hoặc so ở PFA khớp nhau theo từng tầng. Đây là phản bác chính của bài đối với cách giải thích bằng độ dài run, nên lỗ hổng này chạm phần thảo luận trung tâm.
- **Đề xuất sửa:**
  1. báo tỷ lệ báo động trên run S và tỷ lệ phát hiện trên run F⁺ trong cùng tầng độ dài (hoặc AUROC trong từng tầng);
  2. thêm phép đối xứng của 5a: B0 trên các run mà M1 không báo động;
  3. trong 8.2, nêu cả số của B0 và B3 ở tầng dài (F02), và viết lại câu "Tuy vậy..." theo kết quả.

### F28 — Hai lựa chọn của endpoint (tính a = T là phát hiện, loại F⁰) làm lệch so sánh theo hai chiều ngược nhau (Minor)

- **Vị trí:** `04:32`; `04:57`. **Nguồn:** DA (m4), R2 (minor 15). **Cờ:** [CẦN METRIC MỚI].
- **Bằng chứng:** báo động ở step cuối vẫn là phát hiện; tỷ lệ này là 0,182 với B3 so với 0,037 với M1 (`pl-bao-dong-khac.md:7, 13`), có lợi cho B3. Run F⁰ (khoảng 35% run thất bại) bị loại khỏi cả phát hiện lẫn PFA; trên F⁰, B0 báo động nhiều hơn M1 (0,260 so với 0,210; dòng 9), nên việc loại này có lợi cho M1.
- **Đề xuất sửa:** bàn hai điểm này ở 9.2; nếu báo một endpoint thay thế (bỏ a = T, hoặc "phát hiện khi run còn ít nhất m step"), báo như phân tích khám phá.

### F29 — RQ1 so ở cùng α danh nghĩa nhưng khác PFA thực đạt (Minor)

- **Vị trí:** `06:74–82`; `07:45–48`; `00:9`. Bằng chứng ở `bang-rq1.md:22–26`. **Nguồn:** R1 (W5). Mức nghiêm trọng có bất đồng (mục 3.4).
- **Cờ:** [CẦN PHÂN TÍCH MỚI] (phát hiện ở PFA khớp nhau cho A1–A4); [CÓ THỂ ĐỔI CÂU CHỮ KẾT LUẬN RQ1 VỀ A4].
- **Bằng chứng:** ở α = 0,05, phạm vi gộp, PFA của M1 là 0,035 còn A4 là 0,030; ở phạm vi G3, M1 0,037 còn A1 0,023. Phân tích PFA khớp nhau (E10) chỉ áp cho RQ2. Ước lượng nội suy của R1: chênh PFA giải thích khoảng một phần ba Δ của A4, và gần trọn Δ của A1 ở G3.
- **Đề xuất sửa:** báo phát hiện ở PFA khớp nhau cho A1–A4 theo thủ tục của 7.4; trong tóm tắt, nói rõ kết quả A4 thuộc họ α = 0,05 và lẫn cả phần chặn lẫn chênh PFA.

### F30 — CI ở tóm tắt và 1.4 không kèm ghi chú "có điều kiện theo fold và mô hình" (Minor)

- **Vị trí:** `00:7`; `01:57`; `06:109`; `09:59`. **Nguồn:** R1 (W7).
- **Bằng chứng:** CI là bootstrap trên dự đoán cố định (`06:109`); `09:59` nói kiểm định và CI có điều kiện theo 5 outer fold, các mô hình đã train và các tập hiệu chỉnh. Tóm tắt và 1.4 báo CI mà không nhắc điều này.
- **Đề xuất sửa:** thêm ghi chú ngắn cạnh CI ở tóm tắt và 1.4.

### F31 — Mục 7.4 không nêu số của Bảng 9 (Minor)

- **Vị trí:** `07:63–71`; `bang-pfa-khop-nhau.md:7, 9, 21–23`. **Nguồn:** R1 (minor).
- **Bằng chứng:** mục 7.4 chỉ nêu khoảng PFA đạt được, không nêu tỷ lệ phát hiện, ví dụ ở β = 0,1, phạm vi gộp: M1 0,323, B0 0,275; ở β = 0,05: M1 0,212, B0 0,202, M2 0,214.
- **Đề xuất sửa:** thêm một hai câu mô tả, kèm nhắc rằng ngưỡng oracle không triển khai được.

### F32 — B4 khó được coi là monitor của Cho et al. (Minor)

- **Vị trí:** `06:44`, `06:53`, `06:55–56`; `PL:127–131`; `00:8`. **Nguồn:** R2 (W7).
- **Bằng chứng:** `06:53` "công thức dùng ở đây là của đề tài"; `PL:131` "theo công thức, B4 gần với một bộ đếm step"; phép đối chiếu với số công bố không có tiêu chí đạt (`06:55–56`).
- **Vì sao quan trọng:** câu "không phân biệt được với baseline tỷ lệ chu trình" (`00:8`) dễ bị đọc như một kết luận về monitor của Cho et al.
- **Đề xuất sửa:** gọi B4 là "heuristic tỷ lệ chu trình theo mô tả của Cho et al." ở Bảng 3, 7.1, 8.1 và tóm tắt.

### F33 — RQ3 không đo việc chuyển sang một harness chưa thấy khi thiết kế (Minor)

- **Vị trí:** `01:36`; `05:50`; `10:15`; `PL:17–27`. **Nguồn:** R2 (W10), R3 (W2). **Cờ:** [ĐỔI PHẠM VI CÂU `10:15`].
- **Bằng chứng:** RQ3 hỏi "khi chuyển sang một scaffold không có trong dữ liệu train" (`01:36`), nhưng quy tắc theo scaffold được thiết kế khi đã thấy cả bốn định dạng: `05:50` "Hai quy tắc khác xuất phát từ cách Terminus2 ghi trajectory." Mô tả task được lấy theo "5 mẫu cố định" (`PL:27`). `09:46`: "dataset này không có harness Claude Code."
- **Đề xuất sửa:** nêu rõ ở 6.5 và 9.3 rằng RQ3 đo việc chuyển mô hình và ngưỡng khi đã có adapter viết tay cho scaffold đích; liệt kê điều kiện khi chuyển sang harness mới (adapter tách step, cách trích mô tả task, run S có nhãn `solved`); thu hẹp câu `10:15`.

### F34 — Phạm vi của số đo độ trễ tính toán chưa được nêu đủ (Minor)

- **Vị trí:** `00:11`; `07:84–87`; `08:71–72`; `05:110`; `PL:94`. Bằng chứng ở `bang-do-tre.md:7–11` và báo cáo P4 dòng 282. **Nguồn:** R3 (W8, minor). **Cờ:** [CẦN RUN MỚI] nếu đo lại có tách phần ruff.
- **Bằng chứng:**
  - Phép đo chạy trong một tiến trình đã nạp sẵn dữ liệu (báo cáo P4 dòng 282: "Số lúc bắt đầu đo sau khi script đã nạp dữ liệu, ngay trước vòng phát lại."); chưa đo khởi động, nạp model JSON, lưu và khôi phục trạng thái theo run.
  - p95 gộp 21,88 ms bị Terminus2 kéo xuống: Terminus2 chiếm 49.258/119.225 ≈ 41% số step với p95 3,17 ms, còn SWE-agent có p95 39,58 ms.
  - Phần feature (p95 20,90 ms) chiếm gần hết; phần ruff chưa được tách. Ruff có timeout 10 giây (`PL:94`). "Python thuần" chỉ đúng cho phần suy luận GBDT (`05:110`); detector vẫn cần ruff 0.15.12.
  - Chỉ có một run đo, tải CPU chỉ đo ở hai thời điểm (`07:87`).
- **Đề xuất sửa:** nêu khoảng p95 theo scaffold; tách phần ruff; liệt kê các thành phần hook chưa đo; nói rõ giới hạn của phép so với ngân sách 200 ms (`08:71`); nêu yêu cầu ghim phiên bản ruff.

### F35 — Khai báo dùng AI cần chính xác hơn về vai trò và trạng thái kiểm chứng (Minor)

- **Vị trí:** `11:8–13`; README ghi chú dòng 12. **Nguồn:** R3 (W9).
- **Bằng chứng:** `11:9` "Pre-registration, thiết kế thực nghiệm và các quyết định do tác giả duyệt" không cho biết ai soạn; `11:13` "Review: Claude tự review từng chương"; `11:10` hứa "tác giả tự tra mọi trích dẫn trước khi nộp", trong khi README ghi chú vẫn ghi citation "chưa xác minh".
- **Đề xuất sửa:** phân biệt "soạn" và "duyệt"; ghi ngày tác giả tra xong citation; nêu có hay không lượt người kiểm độc lập các phép tính then chốt (code ngưỡng conformal, code metric).

### R01 — Trích dẫn chưa được xác minh (Major, sẵn sàng đăng)

- **Vị trí:** `11:10`; README ghi chú dòng 12. **Nguồn:** EIC (W5), R3 (W9), người tổng hợp.
- **Bằng chứng:** README ghi chú dòng 12: "mọi citation ở đây đều **chưa xác minh** cho tới khi user tự tra"; `11:10` "tác giả tự tra mọi trích dẫn trước khi nộp." Danh mục tài liệu tham khảo không nằm trong đầu vào, nên review không kiểm được khóa trích dẫn nào giải được.
- **Đề xuất sửa:** tra toàn bộ trích dẫn trước khi đăng arXiv; kiểm mọi khóa `[@...]` giải được; nêu quy ước số trang (`tr. N` là số thứ tự trang trong PDF theo README ghi chú dòng 10, khác số trang tạp chí như ở `02:8`).

### R02 — Bản thảo chưa có tiêu đề (Minor, sẵn sàng đăng)

- **Vị trí:** `00:1` ("# Tóm tắt"); không tệp nào có tiêu đề bài. **Nguồn:** EIC (W5), người tổng hợp.
- **Đề xuất sửa:** thêm tiêu đề khớp với cách đóng khung mới (F05), tránh "nhanh nhất".

### R03 — Phần khai báo còn chỗ trống (Minor, sẵn sàng đăng)

- **Vị trí:** `11:26`, `11:30`, `11:34`, `11:38`. **Nguồn:** EIC (W5), người tổng hợp.
- **Bằng chứng:** `11:30` "**[Chờ user.]**"; `11:26` "**[Chờ GVHD.]**".
- **Đề xuất sửa:** điền trước khi đăng; bỏ các từ quy trình nội bộ (xem V03).

### R04 — Licence của dữ liệu chưa rõ (Minor, sẵn sàng đăng)

- **Vị trí:** `11:20`. **Nguồn:** R3 (minor), người tổng hợp.
- **Bằng chứng:** "tệp LICENSE trả lỗi 404 khi kiểm ngày 2026-10-20."
- **Đề xuất sửa:** lưu bản chụp card, hoặc hỏi tác giả bộ dữ liệu, trước khi công bố artifact phái sinh (bảng feature, dự đoán); nêu rõ sẽ chia sẻ gì.

### R05 — Bảng chỉ có chú thích kèm liên kết, chưa nhúng vào bài (Minor, sẵn sàng đăng)

- **Vị trí:** ví dụ `06:19`, `07:15`, `07:25`, `07:43`. **Nguồn:** EIC (W5).
- **Bằng chứng:** `07:15` "Bảng 5. RQ2 ở phạm vi gộp, hai mức α; M2 và B1′ chỉ mô tả ([bang-rq2.md](../tables/bang-rq2.md))." Người đọc bản Markdown chỉ thấy chú thích.
- **Đề xuất sửa:** nhúng bảng khi dựng bản đăng (LaTeX hoặc Markdown đã render).

---

## 6. Lượt kiểm nhất quán

### 6.1 Thuật ngữ so với glossary

| ID | Vị trí | Severity | Bằng chứng | Đề xuất sửa |
|---|---|---|---|---|
| T01 | `09:33` | Minor | "ℓ_k chỉ xấp xỉ log tỷ số hợp lý"; glossary dòng 35 dùng "tỷ số log-likelihood", như `02:14` và `01:47` (người tổng hợp) | Đổi thành "tỷ số log-likelihood (LLR)" |
| T02 | `04:67`; `06:138`, `06:144`; `07:3`, `07:80`, `07:95–96`, `07:105–106`, `07:110`; `bang-rq2.md:5`; `01:68–69`; `10:17–18` | Minor | "độ trễ" trần dùng cho cả a − τ (`04:67` "độ trễ là a − τ"; cột "trung vị độ trễ") lẫn thời gian tính (`06:138` "Đo độ trễ"; mục 7.6). Glossary dòng 109 nói chương 07 gọi tắt thời gian tính là "độ trễ", nhưng chương 07 cũng dùng "độ trễ" cho a − τ ở 7.7 (người tổng hợp, R2) | Dùng nhất quán "độ trễ phát hiện" (a − τ) và "độ trễ tính toán"; thêm dòng "độ trễ phát hiện" vào glossary |
| T03 | `03:13`, `03:127` và cả chương 03 | Minor | Chương 03 dùng "bước" 32 lần, "step" 3 lần; τ được gọi là "bước `incorrect` đầu tiên" (`03:13`, `03:127`), còn các chương khác viết "step `incorrect` đầu tiên" (`01:45`, `04:19`, `10:3`). Glossary dòng 41: "step (bước)" (người tổng hợp, EIC, R2) | Dùng "step" như glossary; "bước" chỉ để giải thích lần đầu |
| T04 | `01:46`; `03:11`; `03:129`; `09:23` | Minor | "nhãn bước" (nhãn theo step của CodeTraceBench) trùng tên với "nhãn step" của glossary dòng 59, vốn là nhãn train y (`05:57`) (người tổng hợp) | Phân biệt "nhãn theo step (của bộ dữ liệu)" với "nhãn step y"; thêm vào glossary |
| T05 | nhiều chỗ | Minor | Thuật ngữ dùng mà glossary chưa có: "phạm vi gộp" (16 lần, ví dụ `01:55`), "hiệu chỉnh lại" (18 lần; trung tâm của RQ3), "adapter" (8), "episode" (13), "content-grounding" (`01:59`), "token-surprisal", "telemetry" (`09:38`), "cổng" (`03:54`), "lint" (`01:47`), "FSM" (`06:44`), "warm-up" (`09:16`), "ngưỡng trong mẫu" (`06:61`), "GBDT", "detector", "error-critical step" (`02:58`). Glossary dòng 3: "Thêm thuật ngữ mới vào bảng trước khi dùng trong bản thảo." (người tổng hợp, R2) | Thêm các mục này vào glossary trước bản Anh |
| T06 | `02:10`; `06:43`; `00:5`; `04:67`; `06:44` | Minor | Thiếu giải thích ở lần đầu: "ARL₀" (`02:10` "E₀N chính là ARL₀") không kèm "độ dài chạy trung bình" (glossary dòng 11); "ESN" ở Bảng 3 không mở rộng; "GBDT" không mở rộng ở đâu; "IQR" không mở rộng; "FSM" ở chương 06 không mở rộng (chỉ có "máy trạng thái hữu hạn" ở `03:70`) (người tổng hợp) | Mở rộng ở lần đầu của mỗi chương theo quy ước glossary |
| T07 | `pl-do-nhay-7.md:5`; `PL:220`; `03:23` | Minor | Bảng A17 dùng tên trường "t_commit", văn bản dùng t_lock; glossary dòng 22 định nghĩa thời gian báo trước theo t_lock; `PL:220` ghi ánh xạ t_commit ↔ t_lock "chưa đối chiếu nguyên văn"; `03:23` mô tả t_lock mà không dùng tên tiếng Việt của glossary ("điểm không cứu được", dòng 21) (người tổng hợp, R2) | Thống nhất một tên trong bảng và văn bản, kèm trạng thái của ánh xạ |
| T08 | `03:17`; `03:82`; `03:83` | Minor | Tên scaffold lệch glossary dòng 40: "Terminus" (`03:17`), "Terminus-2" (`03:82`), "mini-swe-agent" (`03:83`); `03:17` gọi các scaffold là "harness", trong khi glossary tách hai khái niệm (R2) | Dùng "Terminus2", "mini-SWE-agent"; giữ "harness" cho lớp điều phối, hoặc ghi rõ là tên gọi của bài gốc |
| T09 | `05:41`; `08:61` | Minor | `05:41` "chọn trước bằng một probe trên nội dung step": glossary dòng 125 dành tên "phép thử ruff trên đoạn code" cho việc này và tách khỏi "Probe" đọc trạng thái ẩn; `08:61` "2.659 tiền tố", trong khi glossary dòng 80 dùng "prefix" (R2) | Đổi thành "phép thử ruff trên đoạn code" và "prefix" |
| T10 | `05:72` | Minor | "Thống kê có giá trị NaN được tính là run lỗi" — "run lỗi" theo nghĩa detector gặp lỗi, dễ nhầm với run thất bại (R2) | Đổi thành "run mà phương pháp gặp lỗi" như `06:110` |

### 6.2 Văn phong và giọng

| ID | Vị trí | Severity | Bằng chứng | Đề xuất sửa |
|---|---|---|---|---|
| V01 | `03:18`, `03:28` | Minor | "Bài chỉ định vị offline bằng một verifier là LLM" (nói về Traverse); "Bài có thêm một prefix monitor là LLM" (nói về Failure as a Process). Ở chỗ khác, "Bài" là chính bài này (`03:78`, `03:136–137`) (người tổng hợp) | Dùng tên công trình làm chủ ngữ: "Traverse chỉ định vị...", "Failure as a Process có thêm..." |
| V02 | `04:3`; `06:53`; `PL:127–128`; `11:5`; `11:26` | Minor | "theo pre-registration của đề tài"; "công thức dùng ở đây là của đề tài"; "do đề tài đặt". "Đề tài" là giọng luận văn; phần còn lại dùng "bài" (người tổng hợp) | Dùng "bài" hoặc câu ngôi ẩn |
| V03 | `06:163` | Minor | "#14, #15 do user quyết" (người tổng hợp, EIC) | Viết "do tác giả quyết định" và bỏ "#n" (F06) |
| V04 | `00:6` | Minor | "Đánh giá có pre-registration trên 4 scaffold so M1 với 5 baseline, với các ablation, và khi chuyển scaffold." Câu ghép lỏng (người tổng hợp) | Ví dụ: "Đánh giá có pre-registration trên 4 scaffold gồm so sánh với 5 baseline, ablation và chuyển scaffold." |
| V05 | `01:23`, `01:74–76`; `04:81` | Minor | Cách gọi chương lẫn lộn: "chương 04", "Chương 02" so với tiêu đề "# 4."; `04:81` "Mục 5 mô tả" thực ra là chương 05 (người tổng hợp) | Thống nhất một kiểu; sửa `04:81` |
| V06 | `02:65`; `06:15` | Minor | "13/33 nhóm trajectory trùng được gán τ hoặc quần thể khác nhau giữa các bản": "bản" chưa được định nghĩa (EIC) | Viết rõ "giữa các dòng manifest có cùng nội dung trajectory" |

**Quan sát tích cực về giọng (không tính lỗi).** Grep trên 13 tệp không thấy "chúng tôi", "chúng ta", "vượt trội", "tốt nhất", "hoàn hảo", "đáng kể", "rõ rệt", "rất". Câu ngắn, mỗi câu một dòng, ngôi ẩn nhất quán, có rào đón đúng mức. Cụm "cấu hình mạnh nhất của tác giả" (`01:59`, `09:39`, `10:8`) có tính đánh giá nhưng có nguồn; có thể đổi thành "cấu hình đầy đủ của tác giả".

### 6.3 Mâu thuẫn giữa các phần

| ID | Vị trí | Severity | Bằng chứng | Đề xuất sửa |
|---|---|---|---|---|
| C01 | `03:104` so với `05:25` | Minor | "Bảng 11" (chương 03) xuất hiện trước "Bảng 1" (chương 05). Outline dòng 27: "Số thứ tự bảng trong bài đánh theo thứ tự xuất hiện" (người tổng hợp, EIC) | Đánh số lại theo thứ tự đọc |
| C02 | `05:3` | Minor | "commit của code dùng cho mọi kết quả nêu ở mục 6.9", nhưng mục 6.9 chỉ có commit của pre-registration; commit của các run nằm ở Bảng A20 (`pl-moi-truong.md:27–39`) (người tổng hợp) | Trỏ tới phụ lục F (Bảng A20) |
| C03 | `03:102` so với README ghi chú dòng 60 | Minor | `03:102` "chỉ Dubey và Cho et al. báo số đo thời gian chấm điểm mỗi bước"; README ghi cho Cho et al. "Replay 0,003–0,015 ms mỗi trace", tức mỗi trace, không phải mỗi bước (người tổng hợp, R2) | Đối chiếu ghi chú và PDF rồi sửa câu |
| C04 | `03:96`; `08:45`; `09:26`; glossary dòng 82 | Minor | Executable Prefix Values được mô tả theo ba cách: "bước sớm nhất mà xác suất thành công được chứng nhận thấp hơn một ngưỡng nhỏ" (`03:96`, khớp glossary), "bước mà xác suất thành công của agent giảm nhiều nhất" (`08:45`), "bước mà xác suất thành công giảm" (`09:26`) (người tổng hợp, R2) | Đối chiếu ghi chú; nếu bài gốc có hai mốc thì gọi tên riêng từng mốc, nếu không thì thống nhất theo glossary |
| C05 | `06:176` so với `pl-moi-truong.md:7–8` và báo cáo P4 dòng 408 | Minor | `06:176` ghi "i5-8300H, 16 GB RAM" và dẫn "`env.txt` của các run"; Bảng A20 chỉ có "Intel64 Family 6 Model 158 Stepping 10", không có RAM; báo cáo P4: "RAM của máy không được ghi trong `env.txt`" (người tổng hợp) | Dẫn báo cáo P4 §1.1 cho tên CPU và RAM, hoặc ghi rõ là thông tin do tác giả cung cấp |
| C06 | `PL:130` so với `PL:128` | Minor | `PL:128` định nghĩa s_k có thừa số 1[k ≥ w]; `PL:130` "s_k > 0,778 khi và chỉ khi cycle_k > 0,778 với u_k ≥ u_min, hoặc L_k ≥ 5" bỏ điều kiện k ≥ w (người tổng hợp) | Thêm "và k ≥ w" |
| C07 | `bang-dinh-vi.md:5`, `bang-dinh-vi.md:16` | Minor | Tiêu đề cột "\|τ̂ − τ\| = 0" chứa ký tự gạch đứng không escape, nên bảng Markdown bị vỡ cột; Bảng A2 đã escape (`PL:84`) (EIC) | Escape trong script sinh bảng |
| C08 | `06:113` | Minor | "mười phân tích độ nhạy ... được bàn ở mục 8.2, mục 8.3", nhưng hai mục này chỉ bàn độ nhạy 5, 7, 8 (M1k) và 9; độ nhạy 1, 2, 3, 4, 6, 10 không được bàn (R1) | Sửa câu, hoặc bàn đủ (đi kèm F02, F21) |
| C09 | `01:68`; `08:23`; `09:29`; `10:17` so với báo cáo P4 dòng 294 | Minor | Báo cáo P4: "Ở α = 0,1 và d ∈ {0, 1, 3}, tỷ lệ của M1 thấp hơn của hầu hết các phương pháp này". Bản thảo chỉ nêu khoảng "0,014–0,020 với M1, M2 và B0–B4", không nêu M1 nằm ở đầu dưới (R1, R3) | Đưa câu của báo cáo P4 vào bốn chỗ trên (đi kèm F05) |
| C10 | `00:7` so với `04:49` | Minor | Tóm tắt đặt PFA gộp 0,072 [0,055; 0,089] ngay sau câu về ràng buộc theo scaffold, trong khi `04:49` nói PFA gộp "chỉ có ý nghĩa mô tả" (R1, DA) | Ghi rõ trong tóm tắt rằng đây là PFA gộp, chỉ mô tả, và đảm bảo đặt theo scaffold |
| C11 | `PL:226` so với `PL:236–238` | Minor | "cờ A20" (`PL:226`) trùng tên với "Bảng A20" (R1) | Đổi tên cờ, ví dụ "cờ báo sớm của P4-D14" |
| C12 | `03:43–44`, `03:54`, `03:65`, `03:90`, `03:111–114`, `03:15–18` so với README ghi chú | Minor | Mô tả công trình khác thiếu hoặc lệch so với ghi chú đọc (R2): PrefixGuard ghi miền "Web, tool, coding, CLI" (`03:112`), README ghi "Web, tool-use, TerminalBench" (dòng 63); CURA thiếu "có biến thể anytime-valid" (dòng 62) và "FPR theo từng miền con có chỗ vượt α" (dòng 138), điểm sau là tiền lệ trực tiếp cho F03; Doomed from the Start thiếu caveat "bảo đảm hình thức cần thêm chứng nhận" (dòng 71); Traverse thiếu việc nhãn lấy từ CodeTracer được "verify and standardize" lại (dòng 188); StopLoss thiếu "FK thực đạt vượt xa mức danh định trong một cấu hình" (dòng 135); `03:90` chưa nói rõ Dubey thuộc nhóm nào | Sửa theo ghi chú đọc, kèm số trang |
| C13 | `pl-moi-truong.md:29–30` so với `09:52` | Minor | Bảng A20 liệt kê hai run `p3-b3-timing` là run nguồn của số liệu, trong khi `09:52` nói baseline không có số tài nguyên (R2) | Nêu số nào trong bài lấy từ hai run này |
| C14 | `00:11` so với `01:69`, `10:18`; `08:20` so với `00:10`, `10:14` | Minor | Tóm tắt nêu "độ trễ tính toán có p95 21,88 ms mỗi step" mà không kèm "khi phát lại, chưa gồm adapter và hook" như `01:69` và `10:18`; `08:20` "đưa PFA về quanh α" thiếu chữ "trung bình" so với `00:10` và `10:14` (R3) | Đồng bộ caveat ở tóm tắt và 8.1 |

### 6.4 Đối chiếu số liệu

- **Cách làm:** một lệnh Python chỉ đọc trích mọi số thập phân kiểu Việt trong 13 tệp và tìm trong toàn bộ `manuscript/tables/*.md` cùng báo cáo P4; một lệnh thứ hai làm tương tự cho số nguyên (thêm README ghi chú). Sau đó đối chiếu tay theo ngữ cảnh. R1 và R2 cũng tự kiểm một phần (Holm, Δ = thống kê/1.012, các phép phân rã).
- **Kết quả:** mọi số kết quả xuất hiện ở tóm tắt, 1.4, chương 07, 08, 10 và phụ lục đều có trong bảng hoặc báo cáo P4, đúng ngữ cảnh. Không có số nào lệch. Một số điểm đã đối chiếu:
  - PFA 0,072 [0,055; 0,089], tỷ lệ phát hiện 0,276 [0,238; 0,312], bỏ lỡ 0,658 [0,617; 0,700] (`bang-rq2.md:7`);
  - mọi Δ, CI và p Holm của 18 dòng kiểm định (`bang-kiem-dinh.md`), gồm tính lại thủ tục Holm từ p thô;
  - các khoảng: 0,014–0,020 (phát hiện-trong-3); 0,072–0,097 và 0,031–0,051 (RQ3 cách (b)); 0,074–0,088 (PFA khớp nhau, β = 0,1); 0,069–0,093 và 0,017–0,044 (kỳ vọng tham chiếu); 0,001–0,004 (F1);
  - các số đếm: 2.765 run (S 1.214, F⁺ 1.012, F⁰ 539; tổng khớp); 1.214 run S (502 task) và 1.012 run F⁺ (271 task); A1 trên G3 với 674 run F⁺ (373 + 15 + 286) và 231 task; 913 run `verified` (488 + 205 + 220); 15/200 ô với h = +∞ (3 outer × 5 seed); 9/56 ô; 119.225 step;
  - phân tích theo độ dài (0,096; 0,317; 0,424), độ nhạy 5a (0,180), M1k (0,329; PFA 0,070), độ nhạy 7 (0,285 so với 0,233), a/T (0,000; 0,198; 0,172; 0,184);
  - độ trễ tính toán (p50 1,06; p95 21,88; p99 40,95; feature p95 20,90, p99 39,85; chấm điểm p99 2,48 ms) và tải CPU (23,6%, 5,4%).
- **Không đối chiếu được trong phạm vi đầu vào** (nguồn là data card, pre-registration hoặc bài khác): 3.302, 3.316, 3.326, 13/33, 113,9, 0,825, 22,8, 632, 84, 2.659, 269/30.811, 85/15, 10,719, 10,250, và các số "theo tác giả" 40,3 (khớp README), 82,7, 69,0, 99,93, 48,02, 18,2, 28,8, 82%.
- **Kiểm đại số:** điều kiện r > n ⟺ n < 1/α − 1 (`05:80`) đúng; cận 1 − r/(n+1) ≤ α (`05:84`) đúng; F1 của một run bằng 2/(|G| + 1) khi τ̂ ∈ G (`PL:171`) đúng; 19 + 8 + 18 + 4 = 49 feature, và đếm được 12 feature có dấu † ở Bảng A2.

### 6.5 Quan sát về tài liệu kế hoạch (không tính lỗi của bản thảo)

- Design §3 dòng 47 viết "PFA theo run trên run thành công được kiểm soát ở mức α bằng split conformal", và outline dòng 35 viết "dưới ràng buộc PFA theo run (01)". Bản thảo đã sửa đúng thành PFA theo trọng số task và nhất quán ở mọi chỗ (`01:27`, `02:44`, `04:48`, `09:31`). Bốn ghế (EIC, R1, R3, người tổng hợp) cùng nêu điểm này. Nên cập nhật design và outline để bản Anh không lặp lại cách viết cũ.
- Outline (dòng 305) nói "hai thay đổi sau khi mở fold test", bản thảo có ba (`06:170–172`, `09:70`). Bản thảo nhất quán nội bộ; outline đã cũ.
- Độ dài thân bài theo outline khoảng 15.700 từ. Nếu tạp chí giới hạn trang (ví dụ TSE theo design §4), cần cắt mạnh, nhất là chương 04–06 và phụ lục (EIC).

---

## 7. Tóm tắt báo cáo của từng ghế

Mỗi ghế được tóm tắt ngắn, kèm nơi các weakness của ghế được ghi nhận trong báo cáo này. Báo cáo gốc của từng ghế đã được người tổng hợp đọc đủ; không đính kèm nguyên văn vì độ dài.

### 7.1 Journal-Fit Reviewer (EIC)

- **Khuyến nghị:** Major Revision. **Confidence:** 4. `criteria_binding_unavailable`.
- **Đánh giá chung:** chủ đề hợp với độc giả SE thực nghiệm; quy trình là điểm mạnh rõ. Vấn đề chính là khung đóng góp không khớp bằng chứng: M1 không phân biệt được với đếm step, không kênh nào có đóng góp đo được, và ở tập `verified` cùng nhóm run dài M1 thấp hơn B0 và B3. Ghế đề xuất đóng khung lại thành một nghiên cứu thực nghiệm có kết quả âm, có pre-registration.
- **Ánh xạ weakness:** W1 → F05; W2 → F22; W3 → F03; W4 → F02, F01; W5 → F06, R01, R02, R03, R05; W6 → F04, F23; W7 → F24, F05; W8 → F25; W9 → F26.
- **Minor của ghế:** C01, C07, V03, T03, V06, mục 6.5. Nhận định về `hinh-ket-cuc.svg` bị bác (mục 3.4).

### 7.2 Reviewer 1 (Methodology)

- **Khuyến nghị:** Major Revision. **Confidence:** 4.
- **Đánh giá chung:** thủ tục cẩn thận; đảm bảo PFA phát biểu đúng; kiểm định tính lại khớp. Các kết luận gộp chưa được soi dị biệt: đảm bảo trộn SWE/TB, chênh lệch do một scaffold dẫn dắt, M1 thấp nhất ở cửa sổ ngắn sau τ, nhiễu độ dài chưa tách, ablation và RQ3 chỉ nhận diện được một phần. Phần lớn sửa được bằng phân tích phân tầng trên dự đoán đã lưu.
- **Ánh xạ weakness:** W1 → F03; W2 → F01, F02, C08; W3 → F05, C09; W4 → F27; W5 → F29, F08, F09; W6 → F23, F04, F15; W7 → F30; W8 → F18.
- **Minor của ghế:** C10, F09, F31, F11, F17, C11, F05 (M2 ≈ M1), mục 6.5.

### 7.3 Reviewer 2 (Domain)

- **Khuyến nghị:** Major Revision. **Confidence:** 4.
- **Đánh giá chung:** chương định vị thận trọng, tập baseline hợp lý, báo cáo trung thực. Các đóng góp cốt lõi chưa đứng vững trong lĩnh vực: chưa đo giá trị của τ so với nhãn kết cục; τ là construct phụ thuộc kết cục; khác biệt với B3 đến từ mini-SWE-agent; claim về kênh artifact code rộng hơn ghi chú; kết quả gộp chủ yếu phản ánh TerminalBench.
- **Ánh xạ weakness:** W1 → F22, F21; W2 → F22, F07; W3 → F01; W4 → F13, F05; W5 → F03, F02; W6 → F12; W7 → F32; W8 → C03, C12; W9 → F26; W10 → F33.
- **Minor của ghế:** T08, T03, T09, T02, T10, T05, T07, C04, C12, F26, C13, F15, F22, F28, F05.

### 7.4 Reviewer 3 (Perspective)

- **Khuyến nghị:** Major Revision. **Confidence:** 4.
- **Đánh giá chung:** quy trình tốt hơn mức thường gặp; detector nhẹ, có đảm bảo phát biểu chính xác. Từ góc nhìn người vận hành, khoảng cách nằm giữa con số tiêu đề và giá trị thực dụng: điểm vận hành ghép hai nhóm task, độ phân tán của một lần hiệu chỉnh bị báo thấp, báo động muộn, chưa có precision hay chi phí so với B0, giả định về đích τ chưa kiểm, code và pre-registration chưa công khai.
- **Ánh xạ weakness:** W1 → F03; W2 → F02, F01, F33; W3 → F15; W4 → F05, F20, C09; W5 → F05; W6 → F22, F21; W7 → F06 (bằng chứng từ `design.md` dòng 201 nằm ngoài phạm vi đầu vào, không dùng); W8 → F34; W9 → F35.
- **Minor của ghế:** C14, C09, F34, F20, F03, F06, R04, F15, mục 6.5.

### 7.5 Devil's Advocate

**Calibration status:** `NOT_CALIBRATED`.

**Điểm bài làm tốt thật sự (theo ghế DA).** Kỷ luật pre-registration hiếm thấy; cách phát biểu đảm bảo đúng và hẹp; báo trung thực các kết quả không có ý nghĩa; so với B1, B2 (và B4), lợi thế của M1 nhất quán ở cả bốn scaffold.

**Phản biện mạnh nhất (nguyên văn của ghế DA):**

> Chính dữ liệu của bài không cho thấy M1 phát hiện τ tốt hơn các baseline đơn giản theo một nghĩa khái quát được. Chúng khớp hơn với một bộ phân loại kết cục run, báo động muộn, và có lợi thế tập trung ở một scaffold và một họ task.
>
> (1) τ không độc lập với kết cục. Nhãn train y = 1 chỉ có khi run thất bại và k ≥ τ. Quy trình gán nhãn khác nhau tùy kết cục. Khoảng một phần ba run S trong `verified` cũng có step `incorrect`. Trong khi đó endpoint tính mọi báo động trong [τ, T]. Các số khớp với cách đọc này: chỉ ~5% số phát hiện của M1 nằm trong 3 step sau τ; trung vị độ trễ là 15 step; không phân biệt được M1 với B0 (s_k = k); thêm chỉ số step k làm phát hiện tăng 0,053, nhiều hơn hiệu của M1 so với B0, B3 hay B4.
>
> (2) Hiệu có ý nghĩa với B3, monitor học duy nhất chạy từ code công bố, đến hoàn toàn từ mini-SWE-agent. Đây lại là scaffold có dữ liệu kém nhất. Mini-SWE-agent góp +0,059 vào Δ = 0,049, ba scaffold kia góp −0,010. Trên `verified`, ở PFA gần bằng nhau, B3 phát hiện 0,221 còn M1 chỉ 0,150.
>
> (3) Đảm bảo theo scaffold là đảm bảo trộn. Trên task TB, nơi có 91% run F⁺, PFA của M1 là 0,169 [0,131; 0,209]. Trên task SWE, M1 chỉ phát hiện 0,033.
>
> (4) Kênh artifact code, điểm mới thứ hai, không có đóng góp đo được. RQ3(b) chỉ là hệ quả của bổ đề phân vị.
>
> Phần còn đứng vững hẹp hơn nhiều: một giao thức đánh giá minh bạch, cho thấy tín hiệu rẻ báo động muộn trên khoảng một phần tư run F⁺, ngang bộ đếm step, và chỉ vượt ổn định B1, B2.

**Danh sách vấn đề của ghế DA và phân xử.**

CRITICAL:

| # | Chiều | Vấn đề | Vị trí | Evidence Anchor | Confidence | Phân xử |
|---|---|---|---|---|---|---|
| C1 | Overgeneralization; alternative paths | Kết quả "M1 phát hiện nhiều hơn B3 với khác biệt có ý nghĩa" là hiệu ứng của một scaffold; B3 có thể hỏng riêng ở mini-SWE-agent | `00:8`; `01:58`; `07:28`; `10:7` | table: `bang-rq2-scaffold.md:12` — B3 ở mini-SWE-agent 0,095, thấp hơn B0 0,169 | 4 | Hạ xuống Major, gộp vào F01 (mục 3.4) |

MAJOR: M1 → F22, F21; M2 → F02; M3 → F03; M4 → F27; M5 → F05; M6 → F05, F20; M7 → F15, F23; M8 → F07; M9 → F22.

MINOR: m1 → F11; m2 → C10; m3 → F04; m4 → F28; m5 → F05; m6 → F03; m7 → F06 (ghế đánh dấu [FIELD-NORM UNVERIFIED]).

**Các cách giải thích và con đường bị bỏ qua (theo ghế DA).**
1. Độ dài run và kết cục, không phải thay đổi tại τ (F22, F27). Đường thử: M1 train bằng nhãn kết cục; so ở PFA khớp nhau theo từng tầng độ dài; đối chứng cho độ nhạy 6.
2. Dồn ngân sách báo động giả giữa hai nhóm task trong scaffold trộn (F03). Đường thử: hiệu chỉnh theo scaffold × nhóm task.
3. B3 hỏng riêng ở mini-SWE-agent, hoặc thiên lệch chọn mẫu ở đó (F01, F16).
4. Khác biệt về mức giám sát: M1 có giám sát bằng nhãn thất bại, B3 là one-class (F22).
5. Nhiễu nhãn τ làm giảm phát hiện-trong-d và định vị (F07).
6. Các endpoint thay thế đã có sẵn số: báo trước t_lock, bỏ a = T, tính F⁰ (F05, F28).

Ghế DA lưu ý mọi phân tích đề nghị đều là hậu kiểm so với pre-registration, cần báo như phân tích thăm dò hoặc qua amendment.

**Góc nhìn của các bên chưa có mặt (theo ghế DA).** Người vận hành harness hoặc plugin (cần run S có nhãn `solved` để hiệu chỉnh, trong khi phiên dùng thật không có test oracle; họ trải nghiệm PFA theo run); người vận hành benchmark (dừng sớm mất khoảng 7% run thành công ở α = 0,1, đổi lại trung vị 16,8 step còn lại trên run phát hiện); người dùng agent cho task kiểu SWE-bench (phát hiện 0,033); nhà cung cấp model (không có số theo backbone); người bảo trì CodeTraceBench (quy trình gán nhãn phụ thuộc kết cục, 13/33 nhóm trùng mâu thuẫn).

**Tiền đề chưa kiểm (theo ghế DA).** τ được giả định là điểm thay đổi độc lập với kết cục tương lai, trong khi lớp "sau thay đổi" chỉ tồn tại trong các run sẽ thất bại (`05:57`, `02:55`, `04:45`). Scaffold được giả định là nhóm đủ đồng nhất cho đảm bảo, trong khi PFA theo nhóm task của M1 là 0,169 so với 0,023.

**Quan sát (không phải lỗi, theo ghế DA).** EDD ghép cặp có lợi cho M1 và ít được khai thác; chênh lệch a = T giữa B3 và M1 có lợi cho M1; 15/200 ô h = +∞ được xử lý minh bạch; nhiều ô "5 seed" là cùng một mô hình, bài đã nêu (`09:14`).

---

## 8. Câu hỏi cho tác giả

1. Trong từng outer fold, M1 chọn c và δ nào? Nếu c = ∞ ở mọi fold, câu về A4 sẽ đổi ra sao? (F08; R1)
2. Vì sao B3 chỉ đạt 0,095 ở mini-SWE-agent, thấp hơn cả B0? B3 được fit chung bốn scaffold hay theo từng scaffold? 100 ký tự đầu của observation ở scaffold này (có thẻ `<returncode>`, Bảng A1) còn chứa output không? (F01; R1, R2, DA)
3. PFA và tỷ lệ phát hiện theo scaffold × nhóm task (SWE, TB) và theo backbone là bao nhiêu? Có phải Terminus2 chỉ chạy task TB và SWE-agent chỉ chạy task SWE? Nếu vậy, RQ3 lẫn chuyển scaffold với chuyển nhóm task. (F03; R1, R2, R3)
4. "Quanh α" trong RQ3 được định nghĩa thế nào, và có được đăng ký trước không? (F04; R1)
5. Kết quả có còn đứng khi τ bị dịch ±1 hoặc ±3 step? 13 nhóm trùng mâu thuẫn khác nhau ở τ hay ở quần thể? (F07; DA, người tổng hợp)
6. Pre-registration và bảng sai lệch sẽ được công bố ở đâu, với mốc thời gian nào kiểm được bởi bên thứ ba? (F06; EIC)
7. P0 đã tính những gì, và có đại lượng nào dựa trên nhãn được xem trước khi chốt Phần B không? (F19)
8. Hiệu ℓ_k của độ nhạy 6 có còn dương khi so với một τ giả? Vì sao hiệu này cao nhất ở mini-SWE-agent (1,462), nơi 12 feature để trống? (F21; R1, R2, DA)
9. Có chạy được một biến thể cùng pipeline train bằng nhãn kết cục run, chấm bằng các metric theo τ, và báo như phân tích khám phá không? (F22; EIC, R2, R3, DA)
10. Khuyến nghị thực hành cho người xây harness là B0 hay M1? Hành động dự kiến sau báo động là gì (cảnh báo, dừng, leo thang)? Với tỷ lệ chi phí nào thì điểm vận hành ở α = 0,1 là hợp lý? (F05; EIC, R2, R3)
11. Vì sao B3 không có kênh content-grounding g? Kết luận M1 > B3 có còn đứng với cấu hình đầy đủ không? (F01; EIC)
12. Bao nhiêu run S có ít nhất một step `incorrect`, bao nhiêu run có τ = 1, và step "thử-sai" trong run thành công được gán `incorrect` hay `unuseful`? (F22; R2)
13. Hai cột "báo trước t_commit" và "trung vị thời gian báo trước" của Bảng A17 có mẫu số và điều kiện gì? (F20; R3)
14. Plugin sẽ chạy detector trong tiến trình thường trú hay mỗi tool call một tiến trình? Trạng thái theo run được lưu và khôi phục thế nào? Ruff chiếm bao nhiêu phần trong p95 của phần feature? (F34; R3)

---

## 9. Lộ trình sửa (theo thứ tự nguồn, không xếp hạng công việc)

Thứ tự dưới đây là thứ tự truy vết về phát hiện, không phải thứ tự nên làm. Tác giả tự chọn mục nào sẽ làm, không làm, hoặc thấy không đúng.

**Bắt buộc sửa (must_fix):**
- [ ] REV-F01 — phân rã RQ2 theo scaffold; sửa câu ở tóm tắt, 1.4, 8.1, 10; nêu phạm vi fit của B3 và tìm nguyên nhân B3 thấp ở mini-SWE-agent. Loại việc: viết lại; phân tích mô tả; run mới nếu fit lại B3.
- [ ] REV-F02 — báo các phạm vi đã đăng ký mà M1 kém hơn (`verified`, SWE, 5b); mở rộng 7.7. Loại việc: viết lại.
- [ ] REV-F03 — nói rõ tính biên theo hỗn hợp nhóm task của đảm bảo PFA; báo PFA và phát hiện theo scaffold × nhóm task và theo backbone; cân nhắc hiệu chỉnh theo nhóm. Loại việc: viết lại; phân tích mới.
- [ ] REV-F04 — sửa câu RQ3 ở bốn chỗ hoặc định nghĩa "quanh α". Loại việc: câu chữ.
- [ ] REV-F05 — định vị lại đóng góp; nêu null của A1 và A1e; xử lý cụm "nhanh nhất"; thêm mục hàm ý và các số về tính kịp thời. Loại việc: viết lại 1.3, 8.3, 8.5, tóm tắt, kết luận; metric mới nếu thêm.
- [ ] REV-F06 — công bố tài liệu pre-registration có mốc thời gian; định nghĩa hoặc thay các nhãn nội bộ. Loại việc: tài liệu bổ sung; viết lại.
- [ ] REV-F07 — tách loại mâu thuẫn của 13 nhóm; phân tích độ nhạy theo sai số của τ; cập nhật 9.2. Loại việc: phân tích mới.
- [ ] REV-F12 — viết lại 1.1; định vị EarlyEval và Monitoring Web Agents chính xác. Loại việc: viết lại.
- [ ] REV-F15 — báo phân bố PFA theo từng lần hiệu chỉnh; sửa `08:20`, `10:14`; nêu n tối thiểu. Loại việc: phân tích mới; câu chữ.
- [ ] REV-F22 — thêm biến thể train bằng nhãn kết cục run (khám phá); báo số run S có step `incorrect`; đưa số trên F⁰ vào chương 08. Loại việc: run mới; phân tích mới; viết lại.
- [ ] REV-F27 — báo tỷ lệ báo động trên run S theo tầng độ dài; viết lại phản bác ở 8.2. Loại việc: phân tích mới; viết lại.
- [ ] REV-R01 — tra toàn bộ trích dẫn; kiểm khóa; nêu quy ước số trang. Loại việc: kiểm tra.

**Nên sửa (should_fix):**
- [ ] REV-F08 (cấu hình đã chọn) · REV-F09 (caveat A4 ở tóm tắt) · REV-F10 (feature đồng hồ còn sót) · REV-F11 (lập luận về mô tả task) · REV-F13 (câu tính mới) · REV-F14 (Bảng 11) · REV-F16 (luồng lọc dữ liệu) · REV-F17 (9 ô PFA) · REV-F18 (mục tiêu tune) · REV-F19 (P0) · REV-F20 (độ nhạy 7) · REV-F21 (độ nhạy 6) · REV-F23 (RQ3 cách (b) theo cấu trúc) · REV-F24 (giới hạn về monitor dùng LLM) · REV-F25 (RQ4 trong bảng sai lệch) · REV-F26 (giao thức tìm kiếm) · REV-F28 (a = T và F⁰) · REV-F29 (RQ1 ở PFA khớp nhau) · REV-F30 (CI có điều kiện) · REV-F31 (số của Bảng 9) · REV-F32 (tên của B4) · REV-F33 (phạm vi của RQ3) · REV-F34 (phạm vi của số đo độ trễ) · REV-F35 (khai báo dùng AI).
- [ ] REV-R02 (tiêu đề) · REV-R03 (khai báo) · REV-R04 (licence dữ liệu) · REV-R05 (nhúng bảng).
- [ ] REV-T01 … REV-T10 (thuật ngữ) · REV-V01 … REV-V06 (văn phong) · REV-C01 … REV-C14 (nhất quán).

---

## 10. Đánh giá theo tiêu chí (NOT_CALIBRATED)

Không cộng điểm, không lấy trung bình. Điểm mạnh ở một tiêu chí không bù cho thiếu sót ở tiêu chí khác. Cột "Các ghế" ghi đánh giá của EIC / R1 / R2 / R3.

| Tiêu chí | Các ghế | Đánh giá tổng hợp | Evidence anchor | Lý do | Ảnh hưởng quyết định |
|---|---|---|---|---|---|
| Originality | PARTLY / PARTLY / PARTLY / MEETS | PARTLY_MEETS | `03:125–131`; `03:75–78`; `bang-kiem-dinh.md:21` | Tổ hợp mới trong phạm vi khảo sát, nhưng từng thành phần có tiền lệ, kênh phân biệt không có hiệu ứng đo được, và RQ3 cách (b) là hệ quả theo cấu trúc | Có (F05, F12, F23) |
| Methodological Rigor | MEETS / PARTLY / PARTLY / MEETS | PARTLY_MEETS | `05:82–93`; `06:119–136`; `pl-do-nhay-3.md:7` | Pre-registration, kiểm định và đảm bảo đúng; nhưng đảm bảo trộn, construct phụ thuộc kết cục và lập luận chống nhiễu độ dài một chiều là các điểm chạm quyết định | Có (F03, F22, F27) |
| Evidence Sufficiency | PARTLY / PARTLY / PARTLY / PARTLY | PARTLY_MEETS | `09:46`; `03:136–137`; `02:65` | Một dataset, nhãn có nhiễu, chưa có biến thể train theo kết cục, chưa so với monitor theo kết cục | Có |
| Argument Coherence | PARTLY / PARTLY / MEETS / PARTLY | PARTLY_MEETS | `00:10`; `01:8`; `01:45–50` | Kết luận rào đón tốt, nhưng động cơ "phát hiện sớm" không khớp kết quả báo muộn, và câu RQ3 cùng phần đóng góp chưa khớp bằng chứng | Có (F04, F05) |
| Writing Quality | PARTLY / MEETS / MEETS / MEETS | MEETS | mục 6.2 | Ngắn gọn, ngôi ẩn; còn tham chiếu nội bộ, bảng chỉ có liên kết, và trôi thuật ngữ | Không |
| Literature Integration | MEETS / MEETS (chỉ phần thống kê) / PARTLY / NOT_ASSESSED | PARTLY_MEETS | `03:99–137`; README ghi chú | Có nguồn và tiêu chí; ghế phụ trách lĩnh vực (R2) chỉ ra định vị ở mở đầu và với láng giềng gần nhất chưa chính xác, và thiếu giao thức tìm kiếm | Có (F12) |
| Significance & Impact | PARTLY / PARTLY / PARTLY / PARTLY | PARTLY_MEETS | `bang-kiem-dinh.md:12, 16`; `pl-phat-hien-trong-d.md:7` | Giá trị thực dụng chưa được chứng minh: không phân biệt được với bộ đếm step, báo động muộn, bằng chứng cho task kiểu SWE gần như không có | Có (F05) |
