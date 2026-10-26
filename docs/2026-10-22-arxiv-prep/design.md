# Thiết kế chuẩn bị bản preprint arXiv v1

- **Ngày:** khảo sát 2026-10-22, thiết kế 2026-10-23.
- **Trạng thái:** user đồng ý hướng thiết kế trong hội thoại ngày 2026-10-22 và 2026-10-23 (quyết định #21). User đọc bản viết và cho viết plan thực thi ngày 2026-10-23: `plans/2026-10-23-arxiv-v1.md`. §5.1 và §5.2 được sửa khi lập plan (xem đầu plan).
- **Căn cứ:**
  - Quyết định #4 (song ngữ, tiếng Việt trước), #5 (tạp chí SE), #6 (arXiv khi có kết quả chính), #20 (duyệt báo cáo P4), #21.
  - Báo cáo P4 `docs/2026-10-22-p4-results/report.md`, kèm `bang-chinh.md`, `phu-luc.md`, `llm-reference.md`.
  - Khảo sát ngày 2026-10-22: `novelty-scan.md` (quét tài liệu mới) và `venue-check.md` (chính sách tạp chí và arXiv), cùng thư mục với file này.
- **Quy ước:**
  - "Bản Việt" là bản thảo tiếng Việt bằng Markdown; "bản Anh" là bản tiếng Anh bằng LaTeX để nộp arXiv.
  - Mọi citation ở trạng thái **chưa xác minh** cho tới khi user tự tra (CLAUDE.md §1).

---

## 1. Mục tiêu và tiêu chí xong

**Mục tiêu.** Có một preprint arXiv (cs.SE) của bài báo, phạm vi RQ1–RQ3 cộng độ trễ đo offline. Đóng góp được định vị đúng so với các công trình mới. Mọi số truy được về run, mọi citation do user tự tra. Bài nộp lên arXiv do user tự làm.

| ID | Tiêu chí | Kiểm chứng bằng |
|---|---|---|
| AX-1 | Bản Việt đủ các chương ở §4. Mỗi chương có plan riêng được user duyệt trước khi viết, qua review 3 vòng (§6). Cả bản qua một lượt review độc lập bằng `academic-paper-reviewer` (context sạch). User duyệt bản Việt. | `manuscript/vi/`; các plan chương trong `plans/`; `manuscript/review-log.md`; báo cáo review độc lập. |
| AX-2 | Mọi con số trong bản Việt và bản Anh (theo phạm vi kiểm ở §5.2) có trong nguồn ở §5.2. Bảng và hình sinh bằng script từ `table.csv` của run. Script kiểm số chạy pass. | Output của `manuscript/scripts/check_numbers.py`; `python -m pytest -q tests/` pass. |
| AX-3 | Mọi tài liệu được trích có một dòng trong `manuscript/citations.md`, trạng thái "user đã tra (ngày)". Mô tả về công trình khác dựa trên full text đã đọc, có ghi chú kèm trang. | `citations.md`; ghi chú đọc full text trong `docs/`. |
| AX-4 | Bản Anh bằng LaTeX, biên dịch được trong một thư mục sạch. Số khớp bản Việt (script). | Log biên dịch; gói nguồn để nộp arXiv. |
| AX-5 | Ý kiến của GVHD được ghi vào `decisions.md`: tạp chí (Q5), danh sách tác giả, đồng ý đăng, cách công bố code. Đã kiểm lại chính sách preprint của tạp chí được chọn. | `decisions.md`. |
| AX-6 | User đã nộp lên arXiv; link được ghi vào `decisions.md` và plan tổng thể. Việc arXiv chấp nhận bài không thuộc tiêu chí. | `decisions.md`. |

**Ngoài phạm vi:**
- Plugin và RQ4 (P5).
- Mọi thực nghiệm hay run mới trên fold test; amendment 3.
- So sánh huấn luyện bằng nhãn kết cục run thay cho τ (để dành cho bản tạp chí nếu cần, #21).
- Bản PDF tiếng Việt.
- Nộp tạp chí (P7 bước 3).

## 2. Điều đã chốt (#21, chỉ viện dẫn)

1. Bản v1 viết tiếng Việt trước, gồm RQ1–RQ3 và độ trễ đo offline (E2). Plugin và RQ4 để bản tạp chí và arXiv v2.
2. Tạp chí đích chốt sau khi hỏi GVHD. Trong lúc chờ, bản Anh dùng template Springer (`sn-jnl`), dùng chung cho EMSE, ASE và SQJ.
3. Định vị lại đóng góp, không dùng claim "đầu tiên". Câu hỏi "vì sao cần CUSUM" trả lời bằng A4 đã pre-register. Không chạy thêm thực nghiệm.
4. Bản Việt viết bằng Markdown trước. Cách làm bản Anh (mặc định viết thẳng LaTeX) được xác nhận lại khi tới bước đó.
5. Mỗi chương có plan riêng, user duyệt trước khi viết.

## 3. Đóng góp định vị lại (bản nháp để user chốt câu chữ)

Theo CLAUDE.md §4, câu chữ của đóng góp, thảo luận và kết luận do user chốt. Claude soạn bản trung tính, mỗi ý kèm nguồn.

- **Bài toán.** Phát hiện online bước lỗi đầu tiên τ của run coding agent: chỉ nhìn phần run đã diễn ra, τ là nhãn do người gán của CodeTraceBench. PFA theo run trên run thành công được kiểm soát ở mức α bằng split conformal.
  - Nguồn: Phần A §3; Phần B §3, §5.
- **Detector không gọi LLM.**
  - 49 feature rẻ từ 3 kênh: artifact code (ruff), process, bám yêu cầu.
  - Bộ chấm điểm GBDT → LLR → CUSUM; ngưỡng conformal theo từng scaffold.
  - Chi phí đo được ở E2: báo cáo P4 §8, Bảng 8.
- **Đánh giá có pre-registration trên 4 scaffold.**
  - So với 5 baseline: đếm bước, StuckDetector của OpenHands, CUSUM Bernoulli, bản gốc của Dubey, FSM cycle-rate.
  - Ablation từng kênh và A4.
  - Chuyển scaffold chỉ bằng hiệu chỉnh lại ngưỡng.
  - Nguồn: báo cáo P4 §2–§4.

**Phân biệt với công trình mới** (`novelty-scan.md` §5): chỉ nêu các điểm còn đứng được trong phạm vi quét.
- Đích là τ do người gán, và độ trễ đo so với τ.
- Kênh artifact code.
- Ngưỡng conformal theo scaffold và chuyển scaffold chỉ bằng hiệu chỉnh lại, trên 4 scaffold.

Phần giới hạn phải nêu rõ:
- Bài chưa so trực tiếp với CURA, PrefixGuard, EarlyEval.
- Bài chưa đo giá trị của nhãn τ so với nhãn kết cục run.

## 4. Cấu trúc bản thảo và nguồn

Kiểu bài thực nghiệm của tạp chí SE, khoảng 25–35 trang một cột, cộng phụ lục. Nếu GVHD chọn TSE, bài phải cắt xuống khoảng 12 trang hai cột; quyết định này nên có trước khi viết bản Anh.

| File `manuscript/vi/` | Nội dung | Nguồn chính |
|---|---|---|
| `01-mo-dau.md` | Động cơ, RQ1–RQ3, đóng góp (§3), tóm tắt kết quả | Plan tổng thể §1; báo cáo P4; `novelty-scan.md` |
| `02-nen-tang.md` | QCD và CUSUM; split conformal; CodeTraceBench và τ | Phần A §3; tài liệu gốc (cần đọc và tra) |
| `03-cong-trinh-lien-quan.md` | Định vị lỗi offline; phát hiện online và dừng sớm; hai bài về tính hợp lệ (độ khó task, τ); bảng định vị | `novelty-scan.md`; `related-work.md` cũ; ghi chú đọc full text (§6) |
| `04-bai-toan.md` | Run, quần thể S/F⁺/F⁰, τ, báo động, PFA, phát hiện, báo sớm, EDD | Phần A; Phần B §3, §5; glossary |
| `05-phuong-phap.md` | Feature 3 kênh, GBDT, LLR, CUSUM, ngưỡng conformal, τ̂, suy luận GBDT bằng Python thuần | Phần B §1–§3; thiết kế P2, P3; data card |
| `06-thiet-ke-thuc-nghiem.md` | Dữ liệu và bộ lọc, chia fold, baseline và tune, biến thể, RQ3, metric, thống kê, pre-registration, amendment và sai lệch (#19), môi trường | Phần A §6; Phần B §4, §6–§8; amendment 1, 2; #19; `env.txt` của run |
| `07-ket-qua.md` | RQ2, RQ1 (cả A4), RQ3, PFA khớp nhau (chỉ mô tả), định vị, độ trễ | Báo cáo P4 §2–§6, §8; `bang-chinh.md`; `phu-luc.md` |
| `08-thao-luan.md` | Diễn giải trung tính; nhiễu do độ khó task (A3, tỷ lệ báo sớm, vị trí báo động); tính hợp lệ của τ; số LLM đã công bố ("theo tác giả", không so trực tiếp); điểm vận hành | Báo cáo P4 §5, §7, §9; `llm-reference.md`; `novelty-scan.md` |
| `09-tinh-hop-le.md` | Threats to validity: internal, construct, external, conclusion; các thay đổi sau khi đã mở fold test | Báo cáo P4 §9; plan tổng thể §6; #14, #15, #19 |
| `10-ket-luan.md` | Kết luận do user chốt; hướng tiếp (plugin, nhãn kết cục run, dataset khác) | — |
| `00-tom-tat.md`, `11-khai-bao.md` | Tóm tắt, từ khóa; khai báo dùng AI, công bố dữ liệu và code, tài trợ, xung đột lợi ích | `venue-check.md` (vị trí khai báo AI theo tạp chí) |
| `phu-luc.md` | Độ nhạy 1–10, F1 theo README, ghép FaaP, bảng theo scaffold | `phu-luc.md` của P4 |

**Thứ tự viết:** 04 → 05 → 06 → 07 → 03 → 02 → 08 → 09 → 01 → 10 (kèm 00 và 11) → phụ lục.
- Viết các chương bám sát pre-registration và số liệu trước, sau đó mới tới các chương diễn giải. Như vậy mở đầu và tóm tắt phản ánh đúng nội dung đã viết.
- Chương 03 cần đọc full text (§6). Việc đọc chạy song song với 04–07.

**Văn phong:**
- Bản Việt dùng ngôi ẩn (#1) và thuật ngữ theo glossary.
- Bản Anh tạm dùng "we". Điểm này xác nhận lại khi tới bước bản Anh.

## 5. Cách làm

### 5.1 Thư mục

Thêm thư mục gốc `manuscript/` (cập nhật CLAUDE.md §0 và README):

- `vi/`: một file mỗi chương. Trích dẫn viết theo cú pháp pandoc `[@khoa]` để chuyển sang LaTeX về sau.
- `tables/`: bảng do script sinh; bản Việt dùng dấu phẩy thập phân.
- `figures/`: hình do script sinh; PNG để xem trong Markdown, PDF cho LaTeX.
- `scripts/`: `make_tables.py`, `make_figures.py`, `check_numbers.py`.
- `refs.bib`.
- `citations.md`: bảng trạng thái citation (§6).
- `claims.md`: claim ghim số vào đúng hàng nguồn và đúng chương (§5.2; thêm khi lập plan).
- `outline.md`: outline cả bài (§7; thêm khi lập plan).
- `review-log.md`: kết quả review 3 vòng của từng chương.
- `en/`: tạo ở bước bản Anh.

PDF của tài liệu tham khảo để trong `paper/`. Thư mục này đã gitignore (`paper/*.pdf`) nên không commit.

### 5.2 Số liệu

- **Nguồn được phép:**
  - `table.csv` và `params.json` của mọi run `results/p3-*`, `results/p4-*` có `code_dirty: false`: 10 run, gồm E1 `results/p4-eval/20261022-201757_seed0` và E2 `results/p4-latency/20261022-202514_seed0` (mở rộng khi lập plan; bản đầu chỉ gồm các run ở báo cáo P4 §1.1);
  - thêm ngày 2026-10-26 (#24, #25): ba run của amendment 3, gồm run đánh giá E3 `results/p4-amend3-eval/20261026-113849_seed0` (khóa `am3` của `check_numbers.py`), run tune T1 `results/p4-amend3-tune/20261026-113502_seed0` và run final T2 `results/p4-amend3-final/20261026-113626_seed0`; cùng mẫu đường dẫn `results/p4-*` nên script tự nhận;
  - `report.md`, `bang-chinh.md`, `phu-luc.md`;
  - data card P1;
  - pre-registration Phần A (kèm amendment 1) và Phần B (kèm amendment 1, 2), cho số của thủ tục (thêm khi lập plan);
  - với số "theo tác giả" của công trình khác: `llm-reference.md` và ghi chú đọc full text.
- **Bảng:** sinh bằng `make_tables.py` từ `table.csv`, không chép tay.
- **Hình:** sinh bằng `make_figures.py` (skill `dataviz`); sơ đồ pipeline vẽ bằng skill `diagram-design`. Danh sách hình chốt trong plan của chương 05 và 07.
- **`check_numbers.py`:** mọi số thập phân và mọi số nguyên từ 10 trở lên trong văn bản phải có trong nguồn, sau khi chuẩn hóa dấu phẩy thập phân thành dấu chấm và bỏ dấu chấm ngăn cách hàng nghìn.
  - Số không có trong nguồn chỉ được giữ khi có trong danh sách cho phép, kèm lý do. Ví dụ: năm, α, số chương.
  - Thêm khi lập plan, vì phép kiểm "có trong nguồn" yếu. Đo ngày 2026-10-23: nguồn chứa 99,8% mọi giá trị 0,000–1,000 viết 3 chữ số thập phân, và 98–100% mọi số nguyên từ 10 đến 999.
    - Mỗi bộ "giá trị [lo; hi]" phải khớp một hàng nguồn.
    - Claim trong `claims.md` ghim số vào đúng hàng nguồn và đúng chương. Bắt buộc với mọi số ở tóm tắt, mở đầu, kết luận.
    - Số không kèm CI, không có claim, và thuộc nhóm kiểm yếu (số nguyên dưới 1.000, số có tối đa 4 chữ số thập phân) được in ra để đối chiếu tay ở review vòng 1.
  - Ở bước bản Anh, script kiểm thêm số giữa bản Việt và bản Anh khớp nhau.
  - Cách làm theo `docs/2026-10-22-p4-results/scripts/check_report.py`.
- **TDD cho các script:** test trong `tests/test_manuscript.py`. Ví dụ: chèn một số sai thì `check_numbers.py` phải báo; bảng sinh ra phải khớp `table.csv`.

### 5.3 Bản Anh (bước sau, xác nhận lại khi tới)

- LaTeX với template Springer `sn-jnl`, tải từ trang chính thức của Springer Nature vào một thư mục riêng, đọc trước khi dùng. MiKTeX chưa có class này (kiểm ngày 2026-10-22).
- Dịch từng chương từ bản Việt, theo cột tiếng Anh của glossary.
- Bảng LaTeX sinh bằng chính `make_tables.py`.
- Thử biên dịch trong thư mục sạch rồi đóng gói nguồn. arXiv không nhận PDF sinh từ LaTeX mà bắt buộc nộp nguồn (`venue-check.md` §3).

## 6. Related work và citation

- **Đọc full text** các công trình sẽ mô tả chi tiết:
  - CodeTracer, Failure as a Process, Dubey, Cho et al., AgentForesight;
  - CURA, PrefixGuard (cả v1 và v2, để biết phần conformal có từ v1 không), EarlyEval;
  - Fail-Fast, StopLoss, Disentangling, Executable Prefix Values, E-valuator, AgentStop, Doomed;
  - Monitoring Web Agents.
  - Cách làm: subagent chạy song song (CLAUDE.md §7); mỗi bài một ghi chú gồm phiên bản đã đọc, phương pháp, số sẽ trích (kèm trang hoặc bảng), và câu gốc làm căn cứ cho mỗi điều bài viết nói về công trình đó.
  - Ghi chú lưu trong `docs/<ngày>-related-work-v2/`.
  - Phân loại nhanh 10 đầu mối chưa mở (`novelty-scan.md` §3).
- **Tài liệu nền** (cần đọc và tra):
  - CUSUM (Page 1954) và các kết quả tối ưu;
  - split conformal;
  - LightGBM;
  - các scaffold (OpenHands, SWE-agent, mini-SWE-agent, Terminus 2);
  - ruff (trích như phần mềm).
- **`citations.md`:** mỗi tài liệu một dòng, gồm khóa, thông tin đầy đủ, link hoặc DOI, chương dùng, câu bài viết nói về tài liệu, và trạng thái ("chưa xác minh" / "user đã tra (ngày)").
  - Script kiểm mọi khóa `[@...]` trong bản Việt đều có trong `refs.bib` và `citations.md`.
- **Kiểm tra trích dẫn:** chạy skill `academic-paper` (mode `citation-check`) trên bản Việt hoàn chỉnh. Sau đó user tra từng dòng.
- **Số liệu khác nhau giữa các nguồn:** số trajectory của CodeTraceBench khác nhau giữa card HF và paper (`novelty-scan.md` §4). Bài dùng số của data card P1, ghi "theo card" hoặc "theo tác giả" khi trích số của họ.

## 7. Review và các điểm user duyệt

**Review:**
- Mỗi chương: review 3 vòng theo CLAUDE.md §6, kết quả ghi vào `review-log.md`.
- Cả bản Việt: một lượt `academic-paper-reviewer` bằng subagent context sạch. Báo cáo lưu vào `docs/`.
- Bản Anh: script kiểm số khớp bản Việt, kiểm thuật ngữ theo glossary, và một lượt đọc độc lập.

**Plan riêng từng chương:**
- Lưu `plans/<ngày>-arxiv-ch<NN>-<slug>.md`, đủ 6 phần của CLAUDE.md §5 ở dạng gọn:
  1. mục tiêu và tiêu chí xong (các ý chính, mỗi ý kèm nguồn; độ dài);
  2. giả định và ẩn số;
  3. phương án trình bày đã cân nhắc;
  4. các bước;
  5. điểm dừng;
  6. pre-mortem.
- Plan kèm review 3 vòng ở dạng gọn.
- Tóm tắt (00) và khai báo (11) đi chung plan của chương 10, vì cả ba ngắn và viết sau cùng.

**Các điểm user duyệt, theo thứ tự:**
1. design doc này;
2. plan thực thi tổng (`plans/2026-10-23-arxiv-v1.md`);
3. outline cả bài (skill `academic-paper`, mode outline);
4. plan từng chương, trước khi viết chương đó;
5. câu chữ của đóng góp, thảo luận và kết luận (CLAUDE.md §4);
6. bản Việt hoàn chỉnh sau review độc lập;
7. tra citation;
8. ý kiến GVHD: tạp chí, tác giả, đồng ý đăng, cách công bố code. Nên hỏi sớm, trước bước bản Anh;
9. bản Anh và metadata arXiv (tiêu đề, abstract, category, licence, comments);
10. user tự nộp.

## 8. Điều kiện bắt buộc trước khi đăng

1. Không còn dòng "chưa xác minh" trong `citations.md`.
2. Đã kiểm lại chính sách preprint của tạp chí được chọn ở ngày nộp.
   - Nếu chọn TSE: khi nộp tạp chí, thêm notice của IEEE lên preprint.
   - Nếu chọn tạp chí Springer: khi nộp tạp chí, khai DOI và licence của preprint.
3. GVHD và mọi tác giả đồng ý; danh sách tác giả đã chốt.
4. Có khai báo dùng AI đúng vị trí tạp chí yêu cầu: Methods với Springer, Acknowledgments với IEEE. Theo arXiv, công cụ AI không đứng tên tác giả, và tác giả chịu trách nhiệm toàn bộ nội dung (`venue-check.md` §3).
5. Đã chọn licence. Gợi ý: licence mặc định của arXiv. Đây là suy luận, chưa phải fact; licence trên arXiv không thu hồi được.
6. Mục công bố code khớp với thực tế: repo `pvdrh/paper_ai` đang private (HTTP 404 khi không đăng nhập, kiểm ngày 2026-10-22). Không đưa nhãn Failure-as-a-Process vào bất kỳ thứ gì công bố.
7. Nguồn LaTeX biên dịch được trong thư mục sạch.
8. Quét nhanh lại tài liệu mới ngay trước khi nộp. Nếu có công trình trùng mới: dừng và báo user.
9. User có tài khoản arXiv đã được endorsement cho cs.SE.

## 9. Ẩn số và cách giải quyết

| Ẩn số | Ảnh hưởng | Giải quyết |
|---|---|---|
| Tạp chí GVHD chọn (Q5) | Template, độ dài; TSE thì phải cắt mạnh | User hỏi GVHD trong lúc viết bản Việt; ghi quyết định trước bước bản Anh |
| Template `sn-jnl` chạy được trên arXiv | Phải đổi template | Thử biên dịch nguồn mẫu ngay khi bắt đầu bản Anh |
| Cách công bố code | Câu chữ mục khai báo | Hỏi cùng GVHD: mở repo, tách repo công khai, hoặc gửi theo yêu cầu |
| Endorsement arXiv | Bài nộp bị chậm | User tạo tài khoản sớm, dùng email trường nếu có |
| Công trình mới xuất hiện trong lúc viết | Định vị sai | Quét lại trước khi nộp (§8 điểm 8) |
| PrefixGuard v1 đã có phần conformal chưa | Câu chữ về thứ tự công bố | Đọc v1 ở §6 |

## 10. Chi phí và rủi ro

**Chi phí.** Không có run nặng; chỉ có script sinh bảng và hình. Công chủ yếu nằm ở:
- đọc khoảng 16 bài (subagent song song);
- 10 chương, mỗi chương gồm plan, viết, review 3 vòng và lượt duyệt của user;
- bản Anh.

Thời gian thực tế phụ thuộc chủ yếu vào các lượt duyệt của user và ý kiến GVHD.

**Pre-mortem.** Nếu việc này thất bại, khả năng cao nhất là vì bài **mô tả sai hoặc overclaim so với công trình khác**: lĩnh vực ra bài liên tục, và phần lớn thông tin hiện có mới qua tóm tắt web. Thiết kế phòng điều này ở bốn chỗ:
- đọc full text, ghi chú kèm câu gốc (§6);
- `citations.md` có câu bài viết nói về từng tài liệu, user tra từng dòng;
- không có claim "đầu tiên";
- quét lại trước khi nộp.

Rủi ro thứ hai là **số trong bài lệch số của run**. Thiết kế phòng bằng bảng sinh bằng script và `check_numbers.py`.

## 11. Review 3 vòng (CLAUDE.md §6)

### Vòng 1 — Đúng/sai, có bằng chứng

- **Số của A4:** khớp báo cáo P4 §3.
  - α = 0,05: Δ = 0,033 [0,012; 0,054], p Holm = 0,01128.
  - α = 0,1: p Holm = 0,35700.
  - Giới hạn về phần chặn ±c: báo cáo P4 §9.
- **Chính sách tạp chí và arXiv:** khớp `venue-check.md`. Các câu then chốt có trong bản text đã tải: phí và review của EMSE, ASE, SQJ; chính sách preprint của Springer; MOPC của IEEE.
- **Repo private:** HTTP 404 khi không đăng nhập, ngày 2026-10-22.
- **Công cụ:** MiKTeX có pdflatex, latexmk, biber; không có `sn-jnl.cls`; có pandoc (kiểm ngày 2026-10-22).
- **Citation:** mọi citation đều chưa xác minh; file đã ghi rõ ở phần quy ước.
- **Số liệu:** không có số mới nào. Mọi số trích từ báo cáo P4 hoặc hai file khảo sát.

### Vòng 2 — Thẩm định thiết kế

- **Phạm vi tối thiểu:** không chạy thêm, không amendment, nên không có rủi ro đổi metric sau khi thấy số (CLAUDE.md §3).
- **Nhất quán với quyết định:**
  - #4: tiếng Việt trước.
  - #5: tạp chí SE.
  - #6: arXiv khi có kết quả chính.
  - #20: báo cáo P4 là nguồn số.
  - #1: ngôi ẩn cho bản Việt.
  - CLAUDE.md §4: user chốt kết luận.
  - CLAUDE.md §5: plan từng chương, theo lựa chọn của user.
- **Phương án đơn giản hơn:** viết thẳng tiếng Anh, hoặc duyệt outline một lần. User đã cân nhắc và không chọn.
- **Lỗ hổng phương pháp luận:** bài không có phân tích nào mới. Các thay đổi sau khi đã mở fold test đã được xếp loại ở #19 và phải nêu trong chương 06 và 09.

### Vòng 3 — Phản biện

- **Câu khó nhất của reviewer:** "Khác gì CURA, PrefixGuard, EarlyEval?"
  - Trả lời bằng các điểm phân biệt ở §3 và A4.
  - Hai điểm chưa trả lời được thì ghi vào giới hạn: chưa so trực tiếp với các bài đó; chưa đo giá trị của nhãn τ so với nhãn kết cục run.
- **Giả định chưa kiểm:**
  - Template Springer chạy được trên arXiv.
  - Licence mặc định của arXiv không xung đột với tạp chí được chọn.
  - GVHD chọn tạp chí không giới hạn trang.
  - Cả ba đều có bước kiểm ở §8 và §9.
- **Mâu thuẫn với tài liệu khác:**
  - Plan tổng thể xếp arXiv ở P7, sau bản tiếng Anh đầy đủ. #21 đưa bản v1 lên trước P5, theo tinh thần của #6.
  - Cập nhật trạng thái trong plan tổng thể cùng commit với file này.
- **Chỗ nghe xuôi tai nhưng chưa có bằng chứng:** "các điểm còn đứng được" chỉ đúng trong phạm vi một lần quét, có 10 đầu mối chưa mở. Phòng bằng việc phân loại các đầu mối đó ở §6 và quét lại ở §8.
