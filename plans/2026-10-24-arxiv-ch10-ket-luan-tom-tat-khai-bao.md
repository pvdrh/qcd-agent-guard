# arXiv v1 — Plan chương 10 (Kết luận), tóm tắt 00 và khai báo 11

- **Ngày lập:** 2026-10-24. **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-24. User trả lời "duyệt" ở lượt trình C3 của Task 14; lượt trình đã nói trước cách hiểu (mục 2): (a) ở mọi câu có phương án (T1–T4, L1–L4, F1, F4, F5); danh sách việc dùng AI ở F1 là đủ và không có công cụ AI nào khác; F2 (tài trợ) và F3 (xung đột lợi ích) ghi "chờ user".
- **Plan tổng:** `plans/2026-10-23-arxiv-v1.md`, Task 14. **Outline:** `manuscript/outline.md`, mục 00, 10, 11 (duyệt 2026-10-23).
- **Tệp sẽ tạo:** `manuscript/vi/10-ket-luan.md`, `00-tom-tat.md`, `11-khai-bao.md`.
- **Tệp sẽ sửa:** `claims.md`; `citations.md` (thêm "10", "11" vào các dòng đã có); glossary (mục 1); `review-log.md`.
- **Chương trước:** 01 — Mở đầu (commit `da88479`). Tóm tắt trình cùng plan này.
- **Riêng nhóm này (brief Task 14):**
  - 00 và 10 thuộc `STRICT`: mọi số phải có claim;
  - câu chữ kết luận do user chốt ở C3, và user đọc lại sau C7 (⏸);
  - tóm tắt phải vừa giới hạn của tạp chí và của arXiv; plan tra trang chính thức, ghi ngày truy cập (bảng dưới);
  - 11: khai báo AI bằng mode `disclosure` của skill `academic-paper`; dữ liệu; code chờ GVHD; tài trợ và xung đột lợi ích do user cung cấp.

## 1. Mục tiêu và tiêu chí xong

**Mục tiêu:**
- 10 trả lời từng RQ trong phạm vi số liệu, rồi nêu hướng tiếp theo; không kết luận phương pháp nào thắng (CLAUDE.md §4).
- 00 tóm tắt bài toán, phương pháp, thiết kế đánh giá, kết quả chính và một giới hạn, vừa giới hạn độ dài ở bảng dưới.
- 11 không chứa thông tin tự điền: mục nào chưa có quyết định thì ghi "chờ GVHD" hoặc "chờ user".

**Giới hạn đã tra (truy cập ngày 2026-10-24):**

| Nơi | Giới hạn | Nguồn, câu gốc | Ghi chú |
|---|---|---|---|
| arXiv | Abstract tối đa 1.920 ký tự; trường metadata chỉ nhận ASCII; một số lệnh TeX chạy qua MathJax; không viết chữ "Abstract" | https://info.arxiv.org/help/prep.html: "abstracts longer than 1920 characters will not be accepted"; "Our metadata fields only accept ASCII input." | Brief ghi 1.920 ký tự là trí nhớ, nay đã xác minh. Bản Anh phải viết α, τ, F⁺ bằng TeX hoặc bằng chữ |
| EMSE (Springer) | Abstract 150–250 từ, không có viết tắt chưa định nghĩa hay tham chiếu không rõ; structured abstract được phép, không bắt buộc; 4–6 từ khóa; mục Declarations | https://link.springer.com/journal/10664/submission-guidelines: "Please provide an abstract of 150 to 250 words."; "The abstract should not contain any undefined abbreviations or unspecified references."; "Please provide 4 to 6 keywords which can be used for indexing purposes."; "Declarations include Funding, Competing interests, Ethics approval, Consent, Data, Materials and/or Code availability" | Khai báo LLM ở mục Methods (khớp `venue-check.md` §2). ASE, SQJ chưa mở trang riêng |
| IEEE TSE | 150–250 từ, một đoạn; 3–4 từ khóa | Chỉ có template IEEE Transactions chung qua kết quả tìm kiếm (bản sao tại sfu.ca/~ljilja/cnl/info/ieee_tj_template_17.pdf), không phải trang của TSE | Chưa xác minh cho TSE; kiểm lại nếu GVHD chọn TSE |
| JSS, IST | Không rõ | Trang guide for authors trả 403 (`venue-check.md` §2) | Kiểm lại nếu GVHD chọn |

**Hệ quả cho 00:**
- bản Việt một đoạn, tối đa 300 từ (`wc -w`, không tính dòng từ khóa);
- bản Anh (bước P7) phải tối đa 250 từ và 1.920 ký tự ASCII, nên C6 đo bằng một bản Anh nháp;
- 4 từ khóa, vừa cả EMSE (4–6) lẫn template IEEE (3–4).

**Ý chính theo tệp:**

| Tệp | Ý chính | Nguồn | Độ dài |
|---|---|---|---|
| 10 | Câu trả lời cho RQ2, RQ1, RQ3 và độ trễ (L1, L2); câu tổng kết (L4); hướng tiếp theo (L3) | Chương 07; câu K của chương 08; chương 09; chương 01, mục 1.4; design §1 (ngoài phạm vi); plan tổng thể P5, P7 | đích 400 từ |
| 00 | Bài toán (τ, PFA theo trọng số task, α); detector không gọi LLM, ngưỡng split conformal theo scaffold; đánh giá có pre-registration trên 4 scaffold, 5 baseline; kết quả theo T2; một câu giới hạn theo T3; từ khóa theo T4 | Outline mục 00; chương 01, mục 1.2–1.4; chương 07 | tối đa 300 từ |
| 11 | Khai báo dùng AI (F1); dữ liệu; code; tài trợ (F2); xung đột lợi ích (F3); tác giả và đóng góp (F4); đạo đức (F5) | `venue-check.md` §1–§3; data card §1; báo cáo P0 (dòng 8, 199); #11; design §8 điểm 4, 6; design §9 | đích 300 từ |

- **Ngưỡng dừng độ dài:** 10: 560 từ; 11: 420 từ; 00: 300 từ là giới hạn cứng.
- **Thứ tự cắt của 00:** T2(a) → T2(b); bỏ câu về độ trễ tính toán; gộp câu về thiết kế đánh giá.
- **Bảng, hình:** không.

**Claim** (00 và 10 thuộc `STRICT`; dùng lại mẫu claim của chương 01):
- M1 ở α = 0,1: PFA theo trọng số task 0,072 [0,055; 0,089], tỷ lệ phát hiện 0,276 [0,238; 0,312] (E1);
- p Holm = 0,08998 với B0 và B4 (E1);
- A4: Δ = 0,033 [0,012; 0,054], p Holm = 0,01128 ở α = 0,05; p Holm = 0,35700 ở α = 0,1 (E1);
- RQ3 cách (b): 0,072–0,097 (báo cáo P4);
- chỉ ở 10: 0,014–0,020 và trung vị độ trễ 15,0 step (báo cáo P4; E1);
- p95 21,88 ms mỗi step (E2);
- 49 feature (Phần B), nếu nêu.
- Không có số mới, kể cả số cộng từ số đã có (ví dụ không viết tổng 1.214 + 1.012 run).

**Trích dẫn:**
- 00: không có trích dẫn (EMSE: abstract không có tham chiếu không rõ).
- 10: nếu L3 nêu tên CURA, PrefixGuard, EarlyEval, Traverse thì thêm "10" vào các dòng `kumar2026cura`, `huang2026prefixguard`, `shi2026earlyeval`, `rahman2026traverse`.
- 11: thêm "11" vào `li2026codetracer` (CodeTraceBench) và `zhao2026faap` (nhãn Failure as a Process).
- Không có khóa mới.

**Thuật ngữ mới** (thêm vào glossary ở C5): Declarations (khai báo), Funding (tài trợ), Competing interests (xung đột lợi ích), Data availability (khai báo dữ liệu), Code availability (khai báo code), Author contributions (đóng góp của tác giả), Ethics approval (phê duyệt đạo đức).

**Xong khi:**
- chu trình C5–C9 đạt cho cả ba tệp, kể cả checkpoint ⏸ sau C7;
- T, L, F đúng phương án user chọn;
- `check_numbers.py` báo lỗi: 0;
- grep C6 không còn từ khẳng định chưa giải trình;
- 00 tối đa 300 từ; bản Anh nháp (chỉ để đo, không commit) tối đa 250 từ và 1.920 ký tự ASCII;
- 11 không có thông tin tự điền; các mục "chờ GVHD", "chờ user" được ghi vào review-log để Task 20 kiểm;
- `python -m pytest -q tests/` pass; đã commit.

## 2. Câu cần user chọn và thông tin user cung cấp (C3)

Theo CLAUDE.md §4 và design arXiv §7 (điểm duyệt 5), câu chữ kết luận do user chốt. **Nếu bạn chỉ trả lời "duyệt":**
- dùng (a) ở mọi câu có phương án;
- F1: danh sách việc dùng AI dưới đây được coi là đã đủ, và không có công cụ AI nào khác;
- F2, F3: ghi "chờ user".

### Tóm tắt (00)

- **T1 — Hình thức.**
  - (a) Một đoạn. Hợp cả EMSE, template IEEE và arXiv.
  - (b) Structured abstract (Context, Objective, Method, Results, Conclusions). Chỉ EMSE cho phép; template IEEE yêu cầu một đoạn; trên arXiv phải thụt dòng để giữ ngắt đoạn.
- **T2 — Mức số liệu.**
  - (a) Đủ ý của outline: hai số chính của M1 kèm CI; kết quả kiểm định RQ2 bằng lời, kèm p Holm của B0 và B4; A4 ở hai mức α, kèm Δ và p Holm; RQ3 cách (a) bằng lời, cách (b) bằng khoảng 0,072–0,097; p95 21,88 ms.
  - (b) Gọn: hai số chính của M1 kèm CI, và p95; kết quả kiểm định chỉ nói bằng lời. Nếu bản Anh nháp của (a) vượt giới hạn, mình cắt dần về (b).
- **T3 — Câu giới hạn.**
  - (a) Không nêu tên: "bài chưa so trực tiếp với các detector online gần đây có đích suy từ kết cục run, và chưa đo giá trị của τ so với nhãn kết cục run". Theo Bảng 11, đích của CURA, EarlyEval là kết cục run, của PrefixGuard là thất bại trong H bước tới, suy từ kết cục run.
  - (b) Nêu tên CURA, PrefixGuard, EarlyEval. EMSE yêu cầu abstract không có "unspecified references".
- **T4 — Từ khóa.**
  - (a) 4 từ khóa: coding agent; phát hiện thay đổi nhanh nhất; CUSUM; split conformal.
  - (b) 6 từ khóa: thêm giám sát online; pre-registration. Chỉ vừa EMSE.

### Kết luận (10)

Các câu về RQ1 và độ trễ không cần chọn: dùng lại câu K2, K3, K5 của chương 08, như chương 01, mục 1.4.

- **L1 — RQ2.**
  - (a) "Ở endpoint chính, tỷ lệ phát hiện của M1 cao hơn B1, B2 và B3 với khác biệt có ý nghĩa; số liệu không phân biệt được M1 với B0 và B4." Kèm câu B3 chạy thiếu kênh content-grounding, như chương 01, dòng 59.
  - (b) Như (a), thêm: "B0 chỉ đếm step; cùng với kết quả ở mục 8.2, điều này cho thấy một phần tín hiệu của M1 gắn với độ dài run."
- **L2 — RQ3.**
  - (a) Thêm điều rút ra, giới hạn trong dữ liệu: "Trên bốn scaffold của CodeTraceBench, ngưỡng mang từ các scaffold khác không giữ được PFA quanh α ở ba trong bốn scaffold đích khi α = 0,1, còn ngưỡng hiệu chỉnh lại trên run S của scaffold đích thì giữ được; vì vậy, khi dùng M1 cho một scaffold mới, ngưỡng cần được hiệu chỉnh lại."
  - (b) Chỉ nêu kết quả, bỏ vế "vì vậy…".
- **L3 — Hướng tiếp theo.**
  - (a) Theo outline: plugin và RQ4; so với detector train bằng nhãn kết cục run; dataset khác; so trực tiếp với CURA, PrefixGuard, EarlyEval.
  - (b) Như (a), thêm hai việc từ chương 09: đối chiếu τ với nhãn của Traverse khi bộ dữ liệu được công bố; chạy B3 với đủ kênh content-grounding.
- **L4 — Câu tổng kết.**
  - (a) Một câu chỉ dùng số, không đánh giá: "Ở α = 0,1, M1 phát hiện 0,276 số run F⁺ ở PFA theo trọng số task 0,072 mà không gọi LLM khi chạy, và báo động chủ yếu đến muộn so với τ."
  - (b) Không có câu tổng kết.

### Khai báo (11)

- **F1 — Khai báo dùng AI.**
  - Skill không có chính sách của Springer hay arXiv. Đường "venue" của mode `disclosure` sẽ dừng ở `UNKNOWN/HALTED/UNCURATED_POLICY` (`references/disclosure_mode_protocol.md`, dòng 16, 112). Đường "policy anchor" có anchor IEEE (`references/policy_anchor_table.md`, dòng 117).
  - (a) Chạy mode `disclosure` với anchor `ieee` để lấy đủ các trường: tên công trình AI, phần bài có dùng, mức độ dùng. Nội dung dùng chung cho mọi tạp chí. Vị trí đặt chốt khi có tạp chí: Springer ở Methods, IEEE ở Acknowledgments, Elsevier ở mục khai báo riêng. Bản v1 đặt ở 11.
  - (b) Viết tay từ các câu trích ở `venue-check.md` §2–§3; chạy mode `disclosure` ở P7, khi đã chốt tạp chí.
  - **Bạn xác nhận hoặc sửa danh sách việc dùng AI** (đầu vào bắt buộc của mode): Claude Code (model Claude Opus) dùng để viết code `qcd/` và test; chạy và tổng hợp thực nghiệm; đọc và ghi chú tài liệu; soạn bản thảo tiếng Việt; review. Cùng với đó là mọi công cụ AI khác bạn đã dùng cho đề tài ngoài các phiên này.
- **F2 — Tài trợ:** bạn cung cấp.
- **F3 — Xung đột lợi ích:** bạn cung cấp.
- **F4 — Tác giả và đóng góp.**
  - (a) Ghi "chờ GVHD" (Task 18).
  - (b) Bạn cung cấp ngay.
- **F5 — Đạo đức.**
  - (a) "Không áp dụng: bài chỉ dùng dữ liệu đã công bố, không có người tham gia nghiên cứu." Bạn xác nhận.
  - (b) Bạn tự viết.
- **Không cần chọn:**
  - Dữ liệu: CodeTraceBench trên Hugging Face, `NJU-LINK/CodeTraceBench`, revision `aa213b84ffb6690fc37ca15766d6ca174ec36d4d`; card ghi licence MIT nhưng tệp LICENSE trả 404 (data card §1). Nhãn Failure as a Process lấy từ repo `xz-Sean/cli_trajectory_analysis`, commit `ea0a3af`; repo không có licence, nên nhãn chỉ dùng để đánh giá và bài chỉ công bố số tổng hợp (#11).
  - Code: ghi ba phương án của design §9 (mở repo hiện tại; tách repo công khai; gửi theo yêu cầu), đánh dấu "chờ GVHD". Task 20, bước 6 chặn việc đăng cho tới khi có quyết định.

## 3. Giả định và ẩn số

1. **T, L, F:** user chọn ở C3. Đây là ẩn số chặn bước viết.
2. **Tạp chí chưa chốt (Q5):** 00 viết để vừa cả EMSE lẫn template IEEE. Nếu GVHD chọn JSS, IST hay TOSEM, giới hạn được kiểm lại ở Task 18 hoặc P7.
3. **Mode `disclosure`:** cần user xác nhận danh sách việc dùng AI ngoài pipeline (`disclosure_mode_protocol.md`, dòng 49); thiếu thì mode dừng.
4. **Giới hạn ký tự** chỉ áp cho bản Anh. Tỷ lệ số từ giữa bản Việt và bản Anh chưa biết, nên C6 đo bằng một bản Anh nháp.
5. **`STRICT`:** số nguyên dưới 10 script bỏ qua; kiểm tay ở vòng 1.
6. **Không có số mới, không phân tích mới** (#21).

## 4. Phương án trình bày đã cân nhắc

| Phương án | Ưu | Nhược | Chọn |
|---|---|---|---|
| A. Một plan, một chu trình cho ba tệp; viết 10 → 00 → 11 | Theo design §7 và brief; 00 tóm từ 01 và 10 đã viết | Plan dài hơn plan một chương | **Chọn** |
| B. Viết 00 trước 10 | — | 00 phải tóm cả phần kết luận chưa viết | Không |
| C. Hoãn 11 tới Task 18 | 11 viết một lần, đủ thông tin GVHD | Trái brief Task 14; review ở Task 16 thiếu 11 | Không |

## 5. Các bước

- **C3 ⏸:** user chọn T1–T4, L1–L4, F1, F4, F5 và cung cấp F2, F3 cùng danh sách việc dùng AI; duyệt plan; nhận xét chương 01.
- **C4:** viết claim cho 10 rồi 00; chạy `check_numbers.py` để chắc mỗi claim lọc ra đúng 1 hàng. Không có bảng, hình.
- **C5:**
  - thêm 7 dòng glossary;
  - viết 10, rồi 00;
  - với 11: gọi skill `academic-paper`, mode `disclosure` theo F1, với danh sách việc dùng AI user đã xác nhận; rồi viết 11;
  - thêm "10", "11" vào các dòng citation tương ứng.
- **C6:**
  - `check_numbers.py` và grep như plan tổng;
  - `wc -w` cho ba tệp;
  - dịch nháp 00 sang tiếng Anh trong scratchpad (không commit), đếm số từ và số ký tự ASCII, ký hiệu viết dạng TeX.
- **C7:** review 3 vòng, ghi vào `review-log.md`; ⏸ user đọc lại 10 và 00.
- **C8–C9:** pytest; commit `docs(manuscript): chương 10, tóm tắt 00 và khai báo 11`.
- **Sau đó:** task-done Task 14; sang Task 15 (phụ lục), làm C1–C2; dừng ở C3.

## 6. Điểm dừng

- **Bản Anh nháp của 00 vượt 250 từ hoặc 1.920 ký tự** sau khi đã cắt về T2(b): báo user.
- **Một câu kết luận chỉ đứng được khi nói phương pháp nào thắng, hoặc khi cần số mới:** không viết; báo user.
- **Mode `disclosure` dừng vì thiếu thông tin:** hỏi user, không tự điền.
- **F2–F5 chưa có thông tin:** ghi "chờ user" hoặc "chờ GVHD", và ghi vào review-log để Task 20 kiểm. Không tự viết "không có tài trợ".

## 7. Pre-mortem

- **Nguy cơ chính: kết luận hay tóm tắt overclaim,** ví dụ ngụ ý M1 hơn mọi baseline, bỏ B0 và B4, hay bỏ giới hạn.
  - Đã phòng: L1–L4 do user chọn; dùng lại câu K và câu của chương 01; grep C6; checkpoint ⏸ sau C7.
- **Nguy cơ thứ hai: tóm tắt vượt giới hạn khi sang bản Anh.**
  - Đã phòng: đo bằng bản Anh nháp ở C6; thứ tự cắt ở mục 1.
- **Nguy cơ thứ ba: khai báo sai sự thật,** ví dụ bỏ sót việc dùng AI, ghi tài trợ không đúng, hay ghi code công khai khi repo còn private (design §8, điểm 6).
  - Đã phòng: user xác nhận danh sách việc dùng AI; F2–F4 do user cung cấp; code ghi "chờ GVHD"; Task 20, bước 4 và 6 kiểm lại.

## 8. Review 3 vòng (dạng gọn)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| Giới hạn abstract của arXiv | info.arxiv.org/help/prep.html, mở ngày 2026-10-24 | 1.920 ký tự, chỉ ASCII; khớp con số brief ghi theo trí nhớ |
| Giới hạn của EMSE | link.springer.com/journal/10664/submission-guidelines, mở ngày 2026-10-24 | 150–250 từ; 4–6 từ khóa; Declarations; LLM ghi ở Methods, khớp `venue-check.md` §2 |
| Giới hạn của TSE | Chỉ có template IEEE chung | Ghi "chưa xác minh" |
| Số dự kiến | Claim của chương 01, 07, 08 | Đều đã có mẫu claim |
| Dữ liệu cho 11 | Data card §1; báo cáo P0, dòng 8, 199 | Khớp |
| Mode `disclosure` | `disclosure_mode_protocol.md`, dòng 16, 49, 112; `policy_anchor_table.md`, dòng 117 | Springer và arXiv chưa có trong skill; anchor IEEE có |
| Mô tả đích của CURA, PrefixGuard, EarlyEval ở T3(a) | Chương 03, Bảng 11 (dòng 111, 112, 115) và dòng 46 | Khớp |

### Vòng 2 — Thẩm định

- **Đủ yêu cầu của outline 00, 10, 11 và brief Task 14:** ba tệp; `STRICT`; giới hạn đã tra kèm ngày; mode `disclosure`; dữ liệu; code chờ GVHD; tài trợ và xung đột lợi ích do user cung cấp; checkpoint ⏸ sau C7.
- **Nhất quán:** #11 (nhãn Failure as a Process); #21 (không số mới); design §8, điểm 4 và 6; chương 01 (mục 1.3, 1.4); chương 08 (câu K); chương 09.
- **Có phương án đơn giản hơn không:** phương án B và C ở mục 4 đều kém hơn.

### Vòng 3 — Phản biện

1. **"Tóm tắt có khớp chương 01 và chương 07 không?"** Dùng chung mẫu claim; C7 so từng câu của 00 với mục 1.4.
2. **"Kết luận có vượt dữ liệu không?"** L2(a) giới hạn trong bốn scaffold của CodeTraceBench; L4(a) chỉ dùng số.
3. **"Khai báo AI có đủ không, khi Claude soạn phần lớn bản thảo?"** F1 liệt kê việc dùng theo từng loại và user xác nhận. Theo arXiv, tác giả chịu trách nhiệm toàn bộ nội dung, và công cụ AI không đứng tên tác giả (`venue-check.md` §3).
4. **"Nêu tên công trình trong abstract có bị coi là tham chiếu không rõ không?"** T3(a) tránh việc này.
