# arXiv v1 — Plan chương 01: Mở đầu

- **Ngày lập:** 2026-10-23. **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-24. User trả lời "duyệt" ở lượt trình C3 của Task 13; lượt trình đã nói trước rằng chỉ "duyệt" thì dùng phương án (a) cho cả D1–D6 (mục 2): D1 có câu khác biệt theo #23; D2 có câu "trong phạm vi khảo sát", không có số p95; D3 có câu về sai lệch và mục 7.7; D4 chỉ ba ý; D5 tóm tắt đủ bốn ý; D6 chỉ dùng các công trình đã đọc toàn văn.
- **Plan tổng:** `plans/2026-10-23-arxiv-v1.md`, Task 13. **Outline:** `manuscript/outline.md`, mục 01 (duyệt 2026-10-23).
- **Tệp sẽ tạo:** `manuscript/vi/01-mo-dau.md`.
- **Tệp sẽ sửa:** `claims.md`, `citations.md` (thêm chương 01 vào các dòng đã có), `review-log.md`. Glossary: không thêm (outline).
- **Chương trước:** 09 — Tính hợp lệ (commit `371cbf2`). Tóm tắt trình cùng plan này.
- **Riêng chương này (brief Task 13):**
  - chương thuộc `STRICT`: mọi số phải có claim, nếu không `check_numbers.py` báo lỗi;
  - user chốt câu chữ đóng góp ở C3 (điểm duyệt 5 của design arXiv §7);
  - phần tóm tắt kết quả chỉ nhắc lại số đã có ở chương 07, mỗi số có claim.

## 1. Mục tiêu và tiêu chí xong

**Mục tiêu:**
- Nêu động cơ, bài toán và câu hỏi nghiên cứu, đóng góp, tóm tắt kết quả và cấu trúc bài.
- Không claim "đầu tiên" (#21). Không dùng các claim mà `novelty-scan.md` §5 ghi là không còn an toàn: giám sát coding agent online không dùng LLM, đưa CUSUM vào LLM agent, kiểm soát báo động giả theo run bằng conformal, GBDT trên feature rẻ với chi phí cỡ ms, "chưa ai xét chuyển scaffold".
- Đóng góp (a) viết theo #23: không ngụ ý rằng nhãn lỗi đầu tiên do người gán trên coding agent chỉ có ở CodeTraceBench.
- Không gọi đảm bảo PFA là kết quả lý thuyết mới (mục 9.4).

**Ý chính theo mục:**

| Mục | Ý chính | Nguồn | Độ dài |
|---|---|---|---|
| 1.1 Bối cảnh và động cơ | Coding agent chạy nhiều step trong harness; lỗi quyết định thường xảy ra sớm (theo tác giả Failure as a Process, trung vị ở bước 7, tr. 5); các công trình định vị lỗi trên trajectory coding làm offline và gọi LLM (CodeTracer, Traverse); giám sát online cần rẻ, không gọi LLM, và kiểm soát được báo động giả | Plan tổng thể §1; design arXiv §3; ghi chú 2604.11641, 2607.09510, 2609.17930; D6 | khoảng 350 từ |
| 1.2 Bài toán và câu hỏi nghiên cứu | Phát hiện online τ dưới ràng buộc PFA trên run thành công; RQ1 (đóng góp từng kênh, gồm A4), RQ2 (so với baseline), RQ3 (chuyển scaffold), độ trễ đo offline; RQ4 (plugin) để bản sau | Phần B §7; chương 04 | khoảng 300 từ |
| 1.3 Đóng góp | Ba ý D1–D3, câu chữ do user chọn; mỗi ý nêu điểm khác so với công trình gần nhất | Design arXiv §3; README ghi chú §6; #23; `novelty-scan.md` §5 | khoảng 350 từ |
| 1.4 Tóm tắt kết quả | Theo D5; số của chương 07, câu diễn giải theo các câu K user đã duyệt ở chương 08 | Chương 07; chương 08 | khoảng 300 từ |
| 1.5 Cấu trúc bài | Một đoạn liệt kê chương 02–10 | Outline | khoảng 100 từ |

- **Chuyển sang 02 (1 câu):** bài toán cần hai công cụ, CUSUM và split conformal, cùng một nhãn bước là τ.

**Độ dài:** đích 1.400 từ (outline). Ngưỡng dừng 1.960 từ (+40%). Thứ tự cắt: (1) 1.5 còn một câu; (2) 1.4 theo D5(b); (3) 1.1 bỏ câu về Traverse (vẫn giữ ở 1.3).

**Bảng, hình:** không.

**Claim** (mọi số, `STRICT`): dùng lại mẫu claim đã có ở các chương trước:
- 49 feature (Phần B); 1.214 run S (502 task) và 1.012 run F⁺ (271 task) (báo cáo P4);
- PFA theo trọng số task 0,072 [0,055; 0,089] và tỷ lệ phát hiện 0,276 [0,238; 0,312] ở α = 0,1 (E1);
- p Holm = 0,08998 với B0 và B4 (E1);
- Δ = 0,033 [0,012; 0,054], p Holm = 0,01128 với A4 ở α = 0,05; p Holm = 0,35700 ở α = 0,1 (E1);
- 0,072–0,097 (RQ3, cách (b), báo cáo P4);
- 0,014–0,020 và trung vị 15,0 step (báo cáo P4; E1);
- p95 21,88 ms mỗi step (E2), nếu D2 chọn (b) hoặc D5 chọn (a).
- Không có số mới.

**Trích dẫn:** thêm "01" vào các dòng đã có của các công trình được nêu tên: `li2026codetracer`, `zhao2026faap`, `rahman2026traverse`. Các công trình online khác (Monitoring Web Agents, AgentForesight, Dubey, Failure as a Process) chỉ được trỏ qua mục 3.5, không nêu tên ở chương 01. Không có khóa mới, trừ khi D6 chọn (b).

**Xong khi:**
- chu trình C5–C9 đạt;
- D1–D6 đúng phương án user chọn;
- `check_numbers.py` báo lỗi: 0 với chương thuộc `STRICT`;
- grep C6 không còn từ khẳng định chưa giải trình, đặc biệt "đầu tiên" ngoài thuật ngữ "step `incorrect` đầu tiên";
- `python -m pytest -q tests/` pass; đã commit.

## 2. Câu cần user chọn (C3)

Theo CLAUDE.md §4 và design arXiv §7 (điểm duyệt 5), câu chữ đóng góp do user chốt. **Nếu bạn chỉ trả lời "duyệt", mình dùng (a) ở cả sáu chỗ.**

### D1 — Đóng góp về bài toán và đích (1.3, ý 1)

**Căn cứ:** design arXiv §3; README ghi chú §6, điểm (a); #23; chương 03, mục 3.5.

- **(a)** "Bài xét bài toán phát hiện online step `incorrect` đầu tiên τ do người gán của CodeTraceBench trên run của coding agent, với PFA theo trọng số task trên run thành công được kiểm soát ở mức α bằng split conformal theo scaffold. Nhãn lỗi đầu tiên do người gán trên trajectory coding đã có ở Traverse, nhưng chỉ dùng cho định vị offline; các công trình phát hiện online so với nhãn bước dùng nhãn do LLM gán hoặc từ lỗi tiêm vào, hoặc dùng mốc t_lock (mục 3.5)."
- **(b)** Chỉ câu đầu của (a); phần khác biệt để ở mục 3.5.

### D2 — Đóng góp về detector (1.3, ý 2)

**Căn cứ:** design arXiv §3; README ghi chú §6, điểm (b); chương 05.

- **(a)** "Một detector không gọi LLM khi chạy: 49 feature rẻ từ ba kênh, gồm kênh artifact code lấy từ chính mã nguồn agent sinh ra qua lint; bộ chấm điểm GBDT cho một xấp xỉ log tỷ số hợp lý, cộng dồn bằng CUSUM; suy luận bằng Python thuần. Trong phạm vi khảo sát (mục 3.5), không công trình nào dùng feature lấy từ mã nguồn agent sinh ra."
- **(b)** Như (a), thêm: "Khi phát lại, độ trễ tính toán có p95 21,88 ms mỗi step (mục 7.6)."
- **(c)** Như (a), bỏ câu "Trong phạm vi khảo sát…".

### D3 — Đóng góp về đánh giá (1.3, ý 3)

**Căn cứ:** design arXiv §3; README ghi chú §6, điểm (c); chương 06.

- **(a)** "Một đánh giá có pre-registration trên 4 scaffold: so với 5 baseline, ablation từng kênh và phần cộng dồn, và chuyển sang scaffold mới chỉ bằng hiệu chỉnh lại ngưỡng split conformal. Các sai lệch so với pre-registration được liệt kê (mục 6.9), và các ô mà phương pháp khác có số thuận chiều hơn M1 được nêu (mục 7.7)."
- **(b)** Chỉ câu đầu của (a).

### D4 — Có ý đóng góp thứ tư không (1.3)

- **(a)** Không; chỉ ba ý.
- **(b)** Thêm ý "gói tái lập: code, pre-registration, script kiểm số". Cách công bố code còn chờ ý kiến GVHD (design arXiv §7, điểm 8), nên không khuyến nghị.

### D5 — Tóm tắt kết quả (1.4)

**Căn cứ:** chương 07; các câu K đã duyệt ở chương 08.

- **(a)** Đủ bốn ý, mỗi ý một đến hai câu, dùng lại câu K của chương 08:
  - RQ2: ở α = 0,1, M1 có tỷ lệ phát hiện 0,276 [0,238; 0,312] ở PFA theo trọng số task 0,072 [0,055; 0,089]; khác biệt có ý nghĩa với B1, B2, B3; với B0 và B4, số liệu không phân biệt được (p Holm = 0,08998);
  - RQ1: bỏ riêng một kênh không làm tỷ lệ phát hiện thay đổi có ý nghĩa; với A4, khác biệt có ý nghĩa ở α = 0,05, không có ở α = 0,1, và không quy riêng được cho việc cộng dồn;
  - RQ3: ngưỡng từ scaffold nguồn không giữ được PFA quanh α ở ba trong bốn scaffold đích khi α = 0,1; hiệu chỉnh lại đưa PFA về 0,072–0,097;
  - độ trễ: các phương pháp chủ yếu báo động muộn (phát hiện-trong-3 chỉ 0,014–0,020; trung vị độ trễ của M1 15,0 step); độ trễ tính toán p95 21,88 ms mỗi step khi phát lại.
- **(b)** Ngắn: chỉ RQ2 và RQ3 kèm số, một câu về việc báo động muộn; RQ1 và độ trễ tính toán trỏ sang chương 07.

### D6 — Nguồn cho phần động cơ (1.1)

- **(a)** Chỉ dùng các công trình đã đọc toàn văn và có ghi chú (CodeTracer, Failure as a Process, Traverse). Không cần đọc thêm.
- **(b)** Thêm một đến hai câu về việc coding agent được dùng rộng rãi, dẫn AIDev, SWE-chat hoặc AgentPack (PDF có trong `paper/`). Cần thêm một bước ở C4: đọc và lập ghi chú kèm câu gốc, thêm khóa vào `refs.bib` và `citations.md` (trạng thái "chưa xác minh"). Ước lượng khoảng 1 giờ.

## 3. Giả định và ẩn số

1. **D1–D6:** user chọn ở C3. Đây là ẩn số duy nhất chặn bước viết.
2. **`STRICT`:** mọi số trong chương phải có claim. Số nguyên dưới 10 (ví dụ 4 scaffold, 5 baseline, bước 7) script bỏ qua.
3. **1.4 dùng lại câu K đã duyệt** của chương 08 (K1, K2, K3, K4, K5), để tóm tắt không lệch phần thảo luận.
4. **Không có số mới, không phân tích mới** (#21).

## 4. Phương án trình bày đã cân nhắc

| Phương án | Ưu | Nhược | Chọn |
|---|---|---|---|
| A. Theo outline 1.1–1.5; đóng góp là danh sách ba ý | Đúng outline; người đọc tạp chí SE quen dạng này | Cần user chốt câu chữ | **Chọn** |
| B. Gộp 1.4 vào 1.3 (mỗi đóng góp kèm kết quả) | Ngắn hơn | Lẫn đóng góp với kết quả, dễ đọc thành claim "thắng" | Không |
| C. Bỏ 1.4, để tóm tắt kết quả ở phần tóm tắt 00 | Ngắn | Trái outline; người đọc chương 01 không thấy kết quả chính | Không |

## 5. Các bước

- **C3 ⏸:** user chọn D1–D6 (mặc định (a)), duyệt plan, nhận xét chương 09.
- **C4:** nếu D6 chọn (b), đọc và lập ghi chú cho các paper được chọn. Viết claim trước; chạy `check_numbers.py` để chắc mỗi lọc ra đúng 1 hàng.
- **C5:** thêm "01" vào các dòng citation; viết chương, mỗi câu một dòng.
- **C6–C7:** theo plan tổng; vòng 1 đối chiếu từng câu đóng góp với README ghi chú §6, #23 và `novelty-scan.md` §5.
- **C8–C9:** pytest, commit.
- **Sau đó:** task-done Task 13; sang Task 14 (chương 10, tóm tắt 00, khai báo 11), làm C1–C2; dừng ở C3.

## 6. Điểm dừng

- **Số không ghim được claim:** bỏ số đó hoặc báo user.
- **Một câu đóng góp chỉ đứng được nếu claim "đầu tiên"** hoặc dùng một claim mà `novelty-scan.md` §5 ghi là không còn an toàn: không viết; báo user.
- **Quá dài:** sau 3 bước cắt vẫn hơn 1.960 từ thì báo user trước khi review.

## 7. Pre-mortem

- **Nguy cơ chính: phần đóng góp hay phần tóm tắt overclaim,** ví dụ ngụ ý "đầu tiên", hay ngụ ý M1 hơn B0 và B4.
  - Đã phòng: D1–D5 do user chọn; câu K đã duyệt; grep C6; danh sách claim không còn an toàn.
- **Nguy cơ thứ hai: tóm tắt lệch với chương 07, 08.**
  - Đã phòng: dùng chung claim và câu K.
- **Nguy cơ thứ ba: `STRICT` báo lỗi ở số không ngờ tới** (ví dụ số trong phần cấu trúc bài).
  - Đã phòng: C4 viết claim trước; phần cấu trúc bài không dùng số ngoài số chương.

## 8. Review 3 vòng (dạng gọn)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| Ba điểm phân biệt và cách viết (a) | README ghi chú §6; #23; chương 03, mục 3.5 (dòng 125–131) | D1–D3 khớp; D1 nêu Traverse theo #23, và vế "nhãn do LLM gán hoặc từ lỗi tiêm vào, hoặc mốc t_lock" theo chương 03, dòng 129 |
| Claim không còn an toàn | `novelty-scan.md` §5 | Không phương án nào dùng các claim này |
| Số của 1.4 | Claim của chương 07, 08 | Đều đã có claim |
| Động cơ | Ghi chú 2607.09510 dòng 157 (tr. 5, trung vị bước 7); ghi chú 2604.11641 (offline, LLM); chương 03, mục 3.1 (Traverse offline) | Khớp |

### Vòng 2 — Thẩm định

- **Đủ yêu cầu của outline 01 và brief Task 13:** năm mục; `STRICT`; câu đóng góp do user chốt; tóm tắt chỉ dùng số của chương 07.
- **Nhất quán:** chương 03 (3.5), chương 08 (câu K), chương 09 (9.4: đảm bảo PFA không phải kết quả lý thuyết mới); #21, #23.
- **Có phương án đơn giản hơn không:** phương án C ngắn hơn nhưng trái outline.

### Vòng 3 — Phản biện

1. **"Đóng góp có mới không, khi từng thành phần đều có tiền lệ?"** D1–D3 nêu tổ hợp và điểm khác so với công trình gần nhất, kèm "trong phạm vi khảo sát"; không nói "đầu tiên".
2. **"M1 có hơn baseline không?"** 1.4 nêu đúng kết quả kiểm định, kể cả B0 và B4.
3. **"Plugin ở đâu?"** 1.2 nói RQ4 và plugin để bản sau.
