# arXiv v1 — Plan chương 02: Nền tảng

- **Ngày lập:** 2026-10-23. **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-23. User trả lời "duyệt" ở lượt trình C3 của Task 10; lượt trình đã nói trước rằng chỉ "duyệt" thì hiểu là chọn phương án B ở mục 2, điểm 1 (đọc toàn văn 3 bài trước khi trích).
- **Plan tổng:** `plans/2026-10-23-arxiv-v1.md`, Task 10. **Outline:** `manuscript/outline.md`, mục 02 (duyệt 2026-10-23).
- **Tệp sẽ tạo:** `manuscript/vi/02-nen-tang.md`; nếu chọn phương án B ở mục 2, điểm 1: ghi chú đọc toàn văn mới trong `docs/2026-10-23-related-work-v2/`.
- **Tệp sẽ sửa:** glossary, `claims.md`, `citations.md`, `refs.bib`, `review-log.md`; README ghi chú nếu có ghi chú mới.
- **Chương trước:** 03 — Công trình liên quan (commit `02c9aca`; sửa thuật ngữ "đảm bảo" ở `914204a`). Tóm tắt trình cùng plan này.

## 1. Mục tiêu và tiêu chí xong

**Mục tiêu:**
- Trình bày ba nền tảng mà phương pháp dựa vào (QCD và CUSUM, split conformal, CodeTraceBench), kèm điều kiện của các kết quả gốc.
- Cung cấp đúng những gì các chương đã viết trỏ tới:
  - mục 2.1: độ trễ kỳ vọng và ARL₀ của QCD cổ điển (chương 04, mục 4.4, 4.5); gia số CUSUM là LLR một bước (chương 05, mục 5.3);
  - mục 2.3: nguồn gốc và giới hạn của nhãn (chương 04, mục 4.2).
- Mọi phát biểu lý thuyết có nguồn kèm định lý, phương trình và trang, lấy từ ghi chú nhóm F (`docs/2026-10-23-related-work-v2/nen-tang.md`).
- Không viết rằng CUSUM tối ưu cho bài toán của bài (brief Task 10).

**Ý chính theo mục:**

*Mở chương (1–2 câu).* Ba nền tảng và chương nào dùng chúng.

*2.1 Phát hiện thay đổi nhanh nhất và CUSUM* (khoảng 400 từ)
- Bài toán cổ điển: X_1, X_2, … độc lập; trước thời điểm thay đổi m có mật độ f₀, từ m trở đi có f₁; f₀ và f₁ đã biết, m chưa biết. Nguồn: Lorden (1971), tr. 1; Moustakides (1986), tr. 1.
- Tiêu chí Lorden: độ trễ xấu nhất sup_m ess sup E_m[(N − m + 1)⁺ | X_1, …, X_{m−1}] (eq. 1), với ràng buộc báo động giả E₀N ≥ γ, tức ARL₀ (Lorden, tr. 1).
- CUSUM của Page [@page1954]: T_n = max(0, T_{n−1} + log f₁(X_n)/f₀(X_n)), báo động khi T_n vượt ngưỡng. Công thức lấy từ Lorden, eq. (2)–(3), tr. 1–2, vì toàn văn Page (1954) không đọc được. Gia số là LLR của một quan sát.
- Hai kết quả, phát biểu đúng như nguồn:
  - Lorden, Theorem 3 (tr. 5): khi γ → ∞, độ trễ nhỏ nhất ~ log γ / I₁, với I₁ = E₁ log[f₁(X)/f₀(X)]; thủ tục Page đạt cận này một cách tiệm cận (Remark trước Theorem 3, tr. 5).
  - Moustakides, Theorem 1 (tr. 4): thủ tục Page tối ưu đúng (không chỉ tiệm cận) theo tiêu chí Lorden, dưới cùng các điều kiện.
- Điều kiện của cả hai: dữ liệu độc lập, f₀ và f₁ đã biết, ràng buộc báo động giả dạng ARL trên chuỗi không giới hạn. Bài toán của bài khác ở cả ba điểm (mục 4.5), nên bài không dùng các kết quả tối ưu này; khoảng cách được bàn ở chương 09.
- Khi f₀, f₁ chưa biết: bài ước LLR từ bộ phân loại (mục 5.3). Nếu chọn phương án B (mục 2, điểm 1): một câu về các hướng học thống kê cho CUSUM.
- Không nêu nhận xét của Moustakides về ước lượng thời điểm thay đổi (tr. 9): chỉ số lệch một với τ̂ của mục 5.5, như đã quyết ở plan chương 05.

*2.2 Split conformal* (khoảng 450 từ)
- Exchangeability và bổ đề phân vị mẫu: với U_1, …, U_{n+1} exchangeable, P(U_{n+1} ≤ U_(r)) ≥ 1 − α, với r = ⌈(n+1)(1−α)⌉, và ngưỡng bằng +∞ khi r > n [@lei2018, eq. (2)]; lý do là hạng của U_{n+1} phân phối đều.
- Split conformal: chia mẫu, fit trên một phần, tính điểm trên phần hiệu chỉnh, lấy phân vị trên [@angelopoulos2023, Theorem 1, tr. 6]. Nguồn gốc là inductive conformal [@papadopoulos2002; @vovk2005], theo cách Lei et al. nêu (JASA tr. 4).
- Đảm bảo biên: xác suất lấy trên cả tập hiệu chỉnh và điểm mới (Angelopoulos, eq. (1), tr. 4; Lei, Remark 3). Độ phủ có điều kiện theo một tập hiệu chỉnh cố định là một biến ngẫu nhiên (Angelopoulos §3.2, tr. 14); điều này liên quan tới scaffold có tập hiệu chỉnh nhỏ (mục 9.4).
- Cận trên cần thống kê có phân phối liên tục, hoặc phá thế hòa ngẫu nhiên (Lei, Remark 1; Angelopoulos, chú thích 1, tr. 5).
- Góc nhìn phát hiện outlier: hiệu chỉnh trên dữ liệu sạch, báo outlier khi điểm vượt ngưỡng, xác suất báo nhầm không vượt α (Angelopoulos §4.4, eq. (14), Proposition 3, tr. 19–20). Ở bài này, run S đóng vai dữ liệu sạch, điểm là max_k của thống kê, và báo động trên một run S mới là báo động giả.
- Hiệu chỉnh theo nhóm cho đảm bảo trong từng nhóm (Angelopoulos §4.1, Proposition 1, tr. 16–17); ứng với ngưỡng theo scaffold.
- Đảm bảo cần điểm mới cùng phân phối với tập hiệu chỉnh (Angelopoulos §4.5–4.6, tr. 20–22); ứng với việc chuyển scaffold phải hiệu chỉnh lại (RQ3).
- Cách áp dụng cụ thể chỉ nêu 2 câu, trỏ mục 4.3 và 5.4: mỗi task một run S trong tập hiệu chỉnh, nên đại lượng được đảm bảo là PFA theo trọng số task; PFA theo run chỉ được báo cáo.

*2.3 CodeTraceBench và τ* (khoảng 350 từ)
- Dataset: trajectory của coding agent trên SWE-bench và TerminalBench; 4 scaffold, 5 backbone; trajectory chia thành stage có thứ tự; nhãn bước `incorrect` và `unuseful` [@li2026codetracer, tr. 2, 6, 11].
- Quy trình gán nhãn, theo bài:
  - run thất bại: truy ngược từ output test lỗi tới error-critical step (tr. 14);
  - run thành công: đánh dấu bước thừa và bước thử-sai (tr. 3);
  - bước mơ hồ được mặc định gán `incorrect` (tr. 14);
  - "incorrect" chỉ được định nghĩa trong prompt của phương pháp (tr. 17, 20), không có trong hướng dẫn gán nhãn: khẳng định phủ định theo lượt đọc toàn văn.
- Ai gán: chính các tác giả; theo tác giả, 15% trajectory được gán đôi, κ = 0,73 trên nhãn error-critical step (tr. 3). Card dùng cụm "human-verified".
- τ là bước `incorrect` đầu tiên, định nghĩa vận hành của bài (trỏ mục 4.2), không phải error-critical step.
- Giới hạn của nhãn, mỗi ý một câu kèm trỏ: tác giả tự nêu nhãn còn phụ thuộc cách hiểu của người gán (tr. 11); số trajectory giữa bài và card lệch nhau (mục 6.1); 13/33 nhóm trajectory trùng được gán khác nhau (mục 6.1); Traverse gán lại một phần (mục 3.1). Bàn ở mục 9.2.

*Chuyển sang 03 (1 câu).* CURA dùng CUSUM, PrefixGuard v2 dùng split conformal trên max của run thành công, E-valuator ước LLR bằng bộ phân loại (mục 3.2).

**Ranh giới:** định nghĩa bài toán ở chương 04; công thức của phương pháp ở chương 05; số đếm của dữ liệu ở chương 06; khoảng cách giữa điều kiện lý thuyết và bài toán ở chương 09.

**Độ dài:**
- Đích 1.300 từ (outline). Ước lượng bản đầu: 1.300–1.500 từ; thêm khoảng 100 từ nếu chọn phương án B.
- **Thứ tự cắt:**
  1. 2.2: đoạn đổi phân phối còn một câu;
  2. 2.3: bỏ chi tiết quy trình truy ngược, giữ câu "ai gán" và κ;
  3. 2.1: gộp hai kết quả tối ưu thành một câu.
- Sau khi cắt mà vẫn hơn 1.820 từ (+40%): báo user trước khi review.

**Claim** (`claims.md`): κ = 0,73 và 15% trajectory, ghim nguyên văn vào ghi chú CodeTracer như chương 03. Chương không dùng số nào khác của nguồn ngoài (không dùng Bảng 1 của Angelopoulos và Bates).

**Trích dẫn:**
- Mới: `lorden1971`, `moustakides1986`, `angelopoulos2023`, `vovk2005`, `papadopoulos2002`; cộng các khóa của phương án B nếu chọn.
- Đã có: `page1954`, `lei2018`, `li2026codetracer`.
- Quy ước, theo ghi chú nhóm F (mục "Việc để user tra ở Task 17"):
  - Lei et al. theo số hiệu bản JASA, như chương 05;
  - Angelopoulos và Bates theo số mục của arXiv v6, ghi rõ ở `citations.md`;
  - Vovk et al. dùng ấn bản 2005, như Lei et al. dẫn;
  - Page (1954), Papadopoulos et al. (2002), Vovk et al. (2005) chỉ trích làm nguồn gốc của phương pháp, vì toàn văn không đọc được.

**Glossary** (sửa ở C5): split conformal; exchangeability; inductive conformal; stopping time (thời điểm dừng); phát hiện outlier; kiểm lại mục Log-likelihood ratio và Marginal guarantee đã có.

**Xong khi** chu trình C5–C9 đạt:
- mỗi phát biểu lý thuyết có nguồn kèm định lý, phương trình và trang, và review vòng 1 đối chiếu từng câu với ghi chú;
- không có câu nào nói CUSUM tối ưu cho bài toán của bài;
- `check_numbers.py` báo lỗi: 0;
- `python -m pytest -q tests/` pass; đã commit.

## 2. Giả định và ẩn số

1. **CUSUM dựa trên học máy và conformal cho phát hiện thay đổi — cần user chọn.** Plan chương 03 đã để việc này cho chương 02 (mục 2, điểm 4 của plan đó). Hai hướng gần với bài, chưa đọc toàn văn:
   - CUSUM với LLR học từ dữ liệu: Neural network-based CUSUM (OpenReview `_LBb7fPtns`) đưa output mạng neural ước lượng LLR vào CUSUM, gần với ℓ_k của mục 5.3; score-based CUSUM (Wu et al., arXiv 2302.00250) thay LLR bằng hiệu Hyvärinen score. Nguồn hiện có: `docs/2026-10-19-qcd-related-work/related-work.md`, chỉ là tóm tắt.
   - Conformal cho phát hiện điểm thay đổi: Volkhonskiy et al. (2017), "Inductive conformal martingales for change-point detection", được Angelopoulos và Bates dẫn (arXiv v6, tr. 31).
   - **(A)** Không trích. Mục 2.1 chỉ nói bài ước LLR bằng bộ phân loại (mục 5.3) và E-valuator dùng cùng dạng (mục 3.2). Rẻ nhất; một reviewer quen QCD có thể hỏi về CUSUM học từ dữ liệu.
   - **(B, khuyến nghị)** Đọc toàn văn 3 công trình (Neural CUSUM, score-based CUSUM, Volkhonskiy et al. 2017) bằng 2 subagent chạy nền, prompt khuôn của Task 2; kiểm ngẫu nhiên 2 câu gốc với PDF; cập nhật README ghi chú. Thêm 1–2 câu vào 2.1 và 2.2. Chi phí khoảng 20–30 phút chạy nền.
     - Điểm dừng: bài nào chạm một trong ba điểm phân biệt thì dừng và báo user, như chương 03.
   - **(C)** Như B, thêm bản robust của score-based CUSUM (arXiv 2407.11094) và Vovk (2021), "Testing randomness online". Gấp khoảng 1,7 lần B; ít đổi nội dung chương.
2. **Kết quả lý thuyết chỉ lấy từ phần đã đọc.** Lorden và Moustakides đã đọc toàn văn (bản quét); Lei et al. và Angelopoulos–Bates đọc chọn lọc, đủ cho các mục định trích. Page, Papadopoulos, Vovk không đọc được toàn văn nên chỉ trích làm nguồn gốc.
3. **Trang của bản quét:** ghi chú nhóm F dùng số trang PDF kèm trang tạp chí ("tr. 5 = tạp chí 1901"). Chương trích theo trang tạp chí, vì đó là trang người đọc tra được; `citations.md` ghi cả hai.
4. **Tránh trùng chương 04 và 05:** 2.2 chỉ nêu khái niệm chung và hai câu về cách áp dụng; chi tiết ở 4.3 và 5.4.
5. **Nhãn CodeTraceBench:** dùng đúng chữ của nguồn. Bài nói tác giả gán, card nói "human-verified". Chương không suy ra nguồn gốc nhãn từ việc lược đồ nhãn của card trùng tên trường với file đầu ra của công cụ CodeTracer (ghi chú CodeTracer, tr. 17). Quan sát này để cho mục 9.2.

## 3. Phương án trình bày đã cân nhắc

| Phương án | Ưu | Nhược | Chọn |
|---|---|---|---|
| A. Ba mục theo outline, mỗi khái niệm kèm điều kiện và chỗ bài dùng nó | Người đọc thấy ngay khoảng cách giữa lý thuyết và bài toán | Phải giữ ranh giới với 04, 05 | **Chọn** |
| B. Trình bày đầy đủ, có công thức của phương pháp | Đọc độc lập được | Trùng 04, 05; dài | Không |
| C. Gộp nền tảng vào chương 04 và 05 | Ngắn | Lệch outline đã duyệt; chương 04, 05 đã viết và trỏ tới 2.1, 2.3 | Không |

## 4. Các bước

- **C4 (chỉ khi chọn B):**
  1. gửi 2 subagent (`general-purpose`, chạy nền) với prompt khuôn của Task 2: một subagent đọc Neural CUSUM và score-based CUSUM, một subagent đọc Volkhonskiy et al. (2017);
  2. khi xong: kiểm đủ ghi chú; rút ngẫu nhiên 2 câu gốc trong các tệp mới (lệnh của Task 2 Bước 4), mở đúng trang PDF và so từng chữ;
  3. thêm dòng vào mục lục và bảng tổng hợp của README; xét điểm dừng;
  4. commit `docs(related-work): ghi chú đọc toàn văn cho chương 02`.
- **C5:** glossary; khóa mới vào `refs.bib` và `citations.md`; claim; viết chương, mỗi câu một dòng.
- **C6–C9:** theo plan tổng. Vòng 1: bảng đối chiếu "câu trong chương ↔ định lý, phương trình, trang trong ghi chú" cho mọi phát biểu lý thuyết và mọi câu về CodeTraceBench.
- **Sau C9:** task-done Task 10; sang Task 11, làm C1–C2 cho chương 08; dừng ở C3 của chương 08, trình kèm tóm tắt chương 02.

## 5. Điểm dừng

- **Bài đọc mới chạm điểm phân biệt:** dừng, báo user trước khi viết.
- **Phát biểu lý thuyết không có nguồn kèm trang:** bỏ câu đó, không suy diễn.
- **Quá dài:** sau khi cắt vẫn hơn 1.820 từ thì báo user trước khi review.

## 6. Pre-mortem

- **Nguy cơ chính: phát biểu sai điều kiện của kết quả lý thuyết**, hoặc ngụ ý CUSUM tối ưu cho bài. Ví dụ: bỏ mất "mật độ đã biết"; gọi ràng buộc ARL là xác suất báo động giả; nói đảm bảo split conformal đúng cho một tập hiệu chỉnh cố định.
  - Đã phòng: mỗi câu lý thuyết lấy từ ghi chú nhóm F kèm định lý và trang; mục 2.1 có câu nói rõ bài không dùng kết quả tối ưu; vòng 1 đối chiếu từng câu.
- **Nguy cơ thứ hai: trùng chương 04, 05.** Đã phòng bằng ranh giới ở mục 1 và giả định 4.
- **Nguy cơ thứ ba: mô tả nhãn quá mạnh hoặc quá yếu.** Đã phòng bằng giả định 5: dùng đúng chữ của bài và của card.

## 7. Review 3 vòng (dạng gọn)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| Lorden: eq. (1)–(3), Theorem 3, điều kiện | `nen-tang.md`, mục lorden1971 (đọc toàn văn 12/12 trang) | Có đủ, kèm trang |
| Moustakides: Theorem 1, điều kiện, tiêu chí Lorden | `nen-tang.md`, mục moustakides1986 (đọc toàn văn 9/9 trang) | Có đủ, kèm trang |
| Lei: eq. (2), Remark 1, Remark 3 | `nen-tang.md`, mục lei2018; chương 05 đã trích cùng số hiệu JASA | Khớp |
| Angelopoulos–Bates: eq. (1), Theorem 1, §3.2, §4.1, §4.4, §4.5–4.6, chú thích 1 | `nen-tang.md`, mục angelopoulos2023 (arXiv v6) | Có đủ, kèm trang |
| CodeTraceBench: nhãn, quy trình, κ, card | Ghi chú CodeTracer (tr. 2, 3, 6, 11, 14, 17, 20); `nen-tang.md`, mục codetracebench-card | Có đủ |
| Chỗ chương 04, 05 trỏ tới 2.1, 2.3 | 04-bai-toan.md dòng 22, 68, 80; 05-phuong-phap.md dòng 65 | Plan cover cả bốn chỗ |

### Vòng 2 — Thẩm định

- **Đủ ba mục của outline 02**; không có bảng, hình (đúng outline).
- **Đủ yêu cầu riêng của brief Task 10:** kết quả lý thuyết chỉ phát biểu đúng như nguồn; không nói CUSUM tối ưu cho bài; khoảng cách để chương 09.
- **Nhất quán:**
  - chương 04, mục 4.5 (ba khác biệt với QCD cổ điển);
  - chương 05: 5.3 (ℓ_k), 5.4 (Lei eq. (2), Remark 1, Remark 3), 5.5 (không nêu liên hệ τ̂ với Moustakides);
  - chương 03: CURA, PrefixGuard v2, E-valuator;
  - #21 (không claim "đầu tiên"), #23 (Traverse).
- **Có phương án đơn giản hơn không:** phương án C (gộp vào 04, 05) ngắn hơn nhưng lệch outline đã duyệt và các con trỏ đã viết.

### Vòng 3 — Phản biện

1. **Câu hỏi khó nhất:** "Không có kết quả tối ưu nào áp dụng được, vậy vì sao dùng CUSUM?" Mục 2.1 không biện minh bằng tính tối ưu. Việc cộng dồn có giúp hay không được đo bằng ablation A4 (mục 7.2); chương 08 bàn.
2. **"Đảm bảo conformal có còn đúng khi step trong run phụ thuộc nhau?"** Có, vì đơn vị exchangeable là run (qua max_k), không phải step. Mục 2.2 nêu rõ đơn vị này, kèm trỏ 5.4.
3. **"Nhãn τ đáng tin đến đâu?"** Mục 2.3 nêu đủ các bằng chứng hiện có (κ chỉ trên error-critical step và 15% trajectory; nhóm trùng gán khác nhau; Traverse) và trỏ 9.2.
