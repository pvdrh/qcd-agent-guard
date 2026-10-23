# arXiv v1 — Plan chương 03: Công trình liên quan

- **Ngày lập:** 2026-10-23. **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-23. User trả lời "Chọn B" ở lượt trình C3 của Task 9; hiểu là duyệt plan này với phương án B ở mục 2, điểm 1 (đọc toàn văn 4 bài trước khi trích), vì đó là lựa chọn duy nhất plan còn để ngỏ.
- **Plan tổng:** `plans/2026-10-23-arxiv-v1.md`, Task 9. **Outline:** `manuscript/outline.md`, mục 03 (duyệt 2026-10-23).
- **Tệp sẽ tạo:** `manuscript/vi/03-cong-trinh-lien-quan.md`; nếu chọn phương án B ở mục 2, điểm 1: 4 ghi chú đọc toàn văn mới trong `docs/2026-10-23-related-work-v2/`.
- **Tệp sẽ sửa:** glossary, `claims.md`, `citations.md`, `refs.bib`, `review-log.md`; `docs/2026-10-23-related-work-v2/README.md` nếu có ghi chú mới.
- **Chương trước:** 07 — Kết quả (commit `6d3e4c1`). Tóm tắt trình cùng plan này.

## 1. Mục tiêu và tiêu chí xong

**Mục tiêu:**
- Định vị bài so với các công trình gần nhất, theo các trục cố định, và nêu rõ tiêu chí cùng giới hạn của phép so sánh (CLAUDE.md §2).
- Mọi câu nói về một công trình khác có căn cứ là câu gốc kèm trang trong ghi chú đọc toàn văn; mỗi công trình có một dòng trong `citations.md`.
- Không claim "đầu tiên". Điểm phân biệt chỉ viết "trong phạm vi khảo sát", kèm ngày và cách quét.

**Ý chính theo mục** (nguồn là ghi chú cùng tên trong `docs/2026-10-23-related-work-v2/`, trừ khi ghi khác):

*Mở chương (2 câu).* Phạm vi khảo sát: quét ngày 2026-10-22 bằng tìm kiếm web (skill `deep-research`, chế độ three-way-scan); đọc toàn văn 19 công trình ngày 2026-10-23; phân loại thêm 10 đầu mối theo abstract. Nguồn: `novelty-scan.md` (đầu văn bản); README ghi chú; `triage.md` chỉ dùng để mô tả phạm vi, không trích như kết quả.

*3.1 Định vị lỗi offline trong trajectory của agent*
- CodeTracer: chẩn đoán offline cả trajectory bằng LLM; nhãn bước do tác giả gán, κ = 0,73 trên phần gán đôi (theo tác giả). τ của bài này là bước `incorrect` đầu tiên, không phải "error-critical step" (chương 04).
- Failure as a Process: ba mốc t_err, t_lock, t_obs trên CLI coding agent; t_err "not necessarily the first error"; có thí nghiệm prefix monitor bằng LLM.
- LongRCA Bench: bước root-cause quyết định sớm nhất trên run thất bại; độ khớp chính xác giữa người gán 40,3% (theo tác giả).
- AgentProcessBench: nhãn bước +1/0/−1 do chuyên gia gán, κ = 0,767 (theo tác giả); không có coding.
- Điểm chung: đọc cả trajectory sau khi run kết thúc; không có ngưỡng báo động.

*3.2 Phát hiện online và dừng sớm*
- **Có bảo đảm báo động giả:**
  - CURA: Learn-then-Test, Pr(FPR ≤ α) ≥ 1 − δ, FPR theo run; một ngưỡng chung.
  - PrefixGuard: chỉ bản v2 có split conformal trên điểm max của run thành công; hiệu chỉnh theo benchmark và horizon, không theo scaffold.
  - E-valuator: ngưỡng PAC đặt trên max của run; tỷ số mật độ ước bằng bộ phân loại có hiệu chỉnh tỷ lệ tiên nghiệm, cùng dạng với ℓ_k của mục 5.3.
  - Doomed from the Start: kiểm soát recall của run thành công bằng Clopper–Pearson theo cổng; offline; cần hidden state.
- **Không có bảo đảm:** EarlyEval, AgentStop, Fail-Fast, StopLoss, Monitoring Web Agents, AgentForesight, SWE-PRM, Dubey, Cho et al.; mỗi công trình một câu (nhãn đích, có gọi LLM hay không, miền).
- **Nêu rõ:** đặt ngưỡng trên điểm max của run thành công có nhiều tiền lệ (E-valuator, PrefixGuard v2, StopLoss, Dubey); ablation A4 dùng cùng dạng này. Nguồn: README §6.
- **Đích đánh giá:** phần lớn dùng kết cục run; Monitoring Web Agents và AgentForesight dùng bước lỗi sớm nhất, nhưng nhãn do LLM hoặc bộ tiêm lỗi gán.
- Nếu chọn phương án B: thêm các công trình đọc mới vào đúng nhóm.

*3.3 Chuyển giữa scaffold, model hay executor*
- StopLoss và Fail-Fast hiệu chỉnh lại ngưỡng khi đổi executor hoặc policy, trên một scaffold.
- EarlyEval có thiết lập chéo scaffold nhưng không hiệu chỉnh lại ngưỡng.
- Dubey: chuyển model mà không hiệu chỉnh lại thì monitor ở mức ngẫu nhiên; "hiệu chỉnh lại" ở đó gồm cả fit lại readout. Câu gốc: "Ranking transfers to another project's agents and frameworks; the operating point does not."
- Nguồn: README §5, §6; ghi chú cùng tên.

*3.4 Tính hợp lệ của đánh giá*
- Disentangling: AUROC gộp chủ yếu đến từ khác biệt giữa các task (độ khó task).
- Executable Prefix Values: một phần nhãn lỗi do người gán nằm sau điểm không quay lại.
- Failure as a Process: t_err không nhất thiết là lỗi đầu tiên.
- Mục này chỉ nêu công trình; hệ quả cho bài bàn ở 8.2, 8.3 và 9.2.

*3.5 Bảng định vị và giới hạn của so sánh*
- **Bảng 11** (viết tay, số tạm): 14 công trình gần nhất cộng bài này. Cột: online hay offline; LLM lúc chạy; nhãn đích (ai gán); bảo đảm báo động giả; miền; số scaffold; thời gian tính. Ô lấy từ bảng tổng hợp ở README §2, vốn lập từ ghi chú.
- **Ba điểm phân biệt, trong phạm vi khảo sát** (README §6; design arXiv §3):
  - đích là τ của CodeTraceBench (bước `incorrect` đầu tiên do người gán), kèm phát hiện online trên coding agent;
  - kênh artifact code (lint trên mã agent sinh ra);
  - ngưỡng conformal theo scaffold, chuyển scaffold chỉ bằng hiệu chỉnh lại ngưỡng, trên 4 scaffold.
- **Giới hạn của so sánh:**
  - so sánh dựa trên văn bản của các bài, không phải thực nghiệm;
  - bài chưa so trực tiếp với CURA, PrefixGuard, EarlyEval;
  - bài chưa đo giá trị của nhãn τ so với nhãn kết cục run (design arXiv §3).

**Ranh giới:** nền tảng CUSUM và conformal ở chương 02; số LLM đã công bố ở 8.4; hệ quả về tính hợp lệ ở 8.2, 8.3, 9.2; tập hiệu chỉnh nhỏ (Doomed from the Start) ở 9.4.

**Độ dài:**
- Đích 2.200 từ (outline). Ước lượng bản đầu: 2.600–3.200 từ. Căn cứ: khoảng 19 công trình, mỗi công trình 1–3 câu, cộng Bảng 11 (khoảng 500 từ tính cả ký tự bảng).
- **Thứ tự cắt:**
  1. nhóm "không có bảo đảm" ở 3.2: mỗi công trình còn đúng một câu;
  2. bỏ cột "thời gian tính" của Bảng 11, đưa thành một câu;
  3. 3.4 còn ba câu, trỏ sang 8.2, 8.3.
- Sau khi cắt mà vẫn hơn 3.080 từ (+40%): báo user trước khi review.

**Claim** (`claims.md`): số "theo tác giả" ghim nguyên văn vào ghi chú (κ = 0,73; 40,3%; κ = 0,767; các số khác nếu có trong câu). Số nào không ghim được thì không viết.

**Trích dẫn mới:** 15 khóa từ ghi chú đã đọc (CURA, PrefixGuard, EarlyEval, Fail-Fast, StopLoss, Disentangling, Executable Prefix Values, E-valuator, AgentStop, Doomed from the Start, Monitoring Web Agents, AgentForesight, SWE-PRM, LongRCA Bench, AgentProcessBench), cộng 4 khóa nếu chọn phương án B. Bốn khóa đã có: `li2026codetracer`, `zhao2026faap`, `dubey2026`, `cho2026`.
- Thông tin thư mục lấy từ mục "Thông tin" của ghi chú; phiên bản đã đọc ghi trong `citations.md`.
- Mỗi dòng của `citations.md` liệt kê mọi điều chương viết về công trình, kèm trang của câu gốc trong ghi chú.

**Glossary** (sửa ở C5): Learn-then-Test; e-process; anytime-valid; prefix; process reward model (PRM); điểm không quay lại (point of no return).

**Xong khi** chu trình C5–C9 đạt:
- mỗi câu nói về một công trình khác có câu gốc kèm trang trong ghi chú, và review vòng 1 đối chiếu từng câu;
- `check_numbers.py` báo lỗi: 0;
- grep C6 không còn "đầu tiên" theo nghĩa claim; mọi điểm phân biệt có "trong phạm vi khảo sát";
- `python -m pytest -q tests/` pass; đã commit.

## 2. Giả định và ẩn số

1. **Công trình mức thấp chưa đọc toàn văn — cần user chọn.** Brief của Task 9 chỉ cho trích công trình mức thấp (`novelty-scan.md` §3, 14 bài mới đọc abstract) sau khi đọc toàn văn theo prompt khuôn của Task 2.
   - **(A)** Không trích bài nào trong 14 bài; chương chỉ dùng 19 công trình đã đọc. Đoạn mở chương nêu rằng 14 bài này chỉ được đọc abstract.
   - **(B, khuyến nghị)** Đọc toàn văn 4 bài chạm vào điểm phân biệt hoặc câu hỏi phản biện dễ gặp, rồi mới trích:
     - 2605.06788 Conformal Agent Error Attribution: conformal cho tập bước lỗi, liên quan tới loại bảo đảm (điểm phân biệt thứ ba);
     - 2609.17930 (Traverse): nhãn lỗi đầu do người xác minh, liên quan tới điểm phân biệt thứ nhất; phản biện có thể đòi đánh giá trên bộ này;
     - 2607.02510 Online Safety Monitoring for LLMs: ngưỡng đơn giản cạnh tranh với kiểm định tuần tự, tức câu hỏi "vì sao CUSUM" (trả lời bằng A4);
     - 2608.25379: CUSUM trên tín hiệu từng bước của chuỗi suy luận, là tiền lệ dùng CUSUM.
     - Cách làm: 2 subagent song song, mỗi subagent 2 bài, dùng nguyên prompt khuôn của Task 2; ghi chú vào `docs/2026-10-23-related-work-v2/`; kiểm ngẫu nhiên 2 câu gốc với PDF; cập nhật README (mục lục, bảng §2). Chi phí khoảng 20–30 phút chạy nền.
     - Điểm dừng: nếu bài nào chạm một trong ba điểm phân biệt → dừng, báo user, như Task 2 Bước 6.
   - **(C)** Đọc cả 14 bài: tốn khoảng gấp ba (B), phần lớn không đổi định vị.
2. **Phiên bản trích:** ghi chú đã ghi phiên bản đọc (ví dụ PrefixGuard đọc cả v1 và v2; AgentForesight, E-valuator, Doomed from the Start đọc v2). Chương mô tả theo bản đã đọc; điểm nào chỉ có ở một bản thì ghi rõ bản.
3. **Bảng 11 lấy từ README §2** đã lập ở Task 2 và qua kiểm ngẫu nhiên câu gốc; review vòng 1 đối chiếu lại từng ô với ghi chú.
4. **CUSUM dựa trên học máy** (neural CUSUM, score-based CUSUM trong `docs/2026-10-19-qcd-related-work/related-work.md`) mới đọc qua tóm tắt, và thuộc nền tảng (chương 02). Plan chương 02 quyết có đọc toàn văn hay không; chương 03 không trích.
5. **Không đặt số của các bài cạnh số của bài** (thiết lập khác nhau); số "theo tác giả" chỉ dùng để mô tả công trình đó.

## 3. Phương án trình bày đã cân nhắc

| Phương án | Ưu | Nhược | Chọn |
|---|---|---|---|
| A. Theo trục (offline, online có/không bảo đảm, chuyển scaffold, tính hợp lệ), kèm bảng định vị | Thấy ngay các điểm phân biệt; khớp outline | Một công trình có thể xuất hiện ở hai mục | **Chọn** |
| B. Mỗi công trình một đoạn | Dễ viết | Dài; người đọc tự rút điểm khác | Không |
| C. Chỉ bảng | Ngắn | Không nêu được giới hạn và sắc thái (ví dụ PrefixGuard v1/v2) | Không |

## 4. Các bước

- **C4 (chỉ khi chọn B):**
  1. gửi 2 subagent (`general-purpose`, chạy nền) với prompt khuôn của Task 2, mỗi subagent 2 bài;
  2. khi xong: kiểm đủ 4 ghi chú; lấy ngẫu nhiên 2 câu gốc (lệnh của Task 2 Bước 4, lọc theo 4 tệp mới), mở đúng trang PDF và so từng chữ;
  3. thêm 4 dòng vào mục lục và bảng §2 của README; xét điểm dừng;
  4. commit `docs(related-work): ghi chú đọc toàn văn 4 công trình cho chương 03`.
- **C5:** glossary; khóa mới vào `refs.bib` và `citations.md`; claim; viết chương, mỗi câu một dòng.
- **C6–C9:** theo plan tổng. Vòng 1: bảng đối chiếu "câu trong chương ↔ câu gốc và trang trong ghi chú" cho mọi câu nói về công trình khác.
- **Sau C9:** task-done Task 9; sang Task 10, làm C1–C2 cho chương 02; dừng ở C3 của chương 02, trình kèm tóm tắt chương 03.

## 5. Điểm dừng

- **Bài đọc mới chạm điểm phân biệt:** dừng, báo user trước khi viết.
- **Câu không có căn cứ:** một câu về công trình khác không tìm được câu gốc trong ghi chú → bỏ câu đó, không suy diễn.
- **Quá dài:** sau khi cắt vẫn hơn 3.080 từ → báo user trước khi review.

## 6. Pre-mortem

- **Nguy cơ chính: mô tả sai công trình khác** (Review Focus 2 của plan tổng), ví dụ gán bảo đảm conformal cho PrefixGuard v1, hay viết rằng E-valuator là anytime-valid.
  - Đã phòng: mỗi câu có câu gốc kèm trang; các chỗ dễ sai đã ghi ở README §5 và được nêu đúng trong mục 1; vòng 1 đối chiếu từng câu.
- **Nguy cơ thứ hai: claim mới lạ quá mức.** Đã phòng: không dùng "đầu tiên"; mọi điểm phân biệt kèm "trong phạm vi khảo sát" và ngày quét.
- **Nguy cơ thứ ba: chương dài.** Đã phòng bằng thứ tự cắt.

## 7. Review 3 vòng (dạng gọn)

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| Đủ ghi chú cho mọi công trình ở outline 03 | 19 ghi chú trong `docs/2026-10-23-related-work-v2/` (mục lục README §1) | Đủ |
| Các chỗ dễ mô tả sai | README §5: E-valuator không anytime-valid; PrefixGuard chỉ v2 có conformal; CURA là Learn-then-Test; EarlyEval không hiệu chỉnh lại; Dubey "hiệu chỉnh lại" gồm fit lại readout | Đã đưa vào mục 1 đúng như ghi chú |
| Số "theo tác giả" dự kiến | κ = 0,73 (ghi chú CodeTracer, tr. 3); 40,3% (LongRCA Bench); κ = 0,767 (AgentProcessBench) | Có trong README §2; ghim vào ghi chú khi viết |
| Phạm vi quét | `novelty-scan.md` (2026-10-22, 59 lượt gọi web); `triage.md` (2026-10-23, 10 đầu mối theo abstract); 19 ghi chú toàn văn (2026-10-23) | Khớp |

### Vòng 2 — Thẩm định

- **Đủ năm mục của outline 03**; bảng định vị đúng tiêu chí outline; hai giới hạn của design §3 nằm ở 3.5.
- **Yêu cầu riêng của brief:** mỗi câu về công trình khác có dòng `citations.md`; không claim "đầu tiên"; công trình mức thấp chỉ trích sau khi đọc toàn văn (mục 2, điểm 1).
- **Nhất quán:** #21 (bỏ mọi claim "đầu tiên"; định vị lại đóng góp); chương 04 (τ khác "error-critical step"); chương 05 (ℓ_k cùng dạng với E-valuator).

### Vòng 3 — Phản biện

1. **Câu hỏi khó nhất:** "Sao không so trực tiếp với CURA hay PrefixGuard?" Chương nêu đây là giới hạn (3.5); lý do (khác miền, khác đích, khác loại bảo đảm) lấy từ bảng.
2. **"Ngưỡng trên max của run thành công không mới":** chương nói thẳng điều này ở 3.2 và chỉ ra A4 dùng cùng dạng; điểm phân biệt là theo scaffold và chuyển scaffold, không phải dạng ngưỡng.
3. **Phạm vi quét có thể sót bài:** nêu ngày quét và cách quét; 14 bài mức thấp mới đọc abstract (mục 2, điểm 1).
