# Kiểm trích dẫn — nhóm 2

Ngày kiểm: 2026-10-24. Phạm vi: 11 khóa, 56 lượt trích ở các vị trí được giao, cộng 2 chỗ ngoài danh sách có liên quan (03:108 phần AgentForesight, 03:137).

Cách tra:
- Ký hiệu nguồn:
  - API = `export.arxiv.org/api/query`;
  - abs = `arxiv.org/abs/<id>` (lịch sử phiên bản, thông báo withdrawn);
  - DC = `api.datacite.org/dois/10.48550/arXiv.<id>`;
  - CR = `api.crossref.org/works/<doi>` và `works?filter=updates:<doi>`;
  - OA = `api.openalex.org`;
  - doi.org = mã HTTP khi phân giải.
- Toàn văn: `arxiv.org/pdf/<id>v<N>`, tải bằng curl rồi trích bằng `pdftotext`. "tr. N" trong báo cáo là thứ tự trang PDF, cùng quy ước với ghi chú đọc.
  - Đã tải cả bản HTML (`arxiv.org/html/<id>v<N>`), dùng để kiểm chéo.
  - Bản tải lưu ở `C:/Users/duydz/AppData/Local/Temp/claude/e--paper-ai/62a6c335-8b30-4dc9-94c5-dbeb0fbec27f/scratchpad/cc-dl-b2/`.
- Ghi chú đọc: `E:/paper_ai/docs/2026-10-23-related-work-v2/<id>-*.md`. "L" là số dòng trong ghi chú.
- Không tra được: trang ACM DL của AgentStop trả 403 (trang thử thách Cloudflare "Just a moment..."). Metadata ACM lấy từ Crossref.

## `kumar2026cura`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Kumar, Divake; Tayebati, Sina; Naik, Devashri; Rios, Amanda Sofie; Ahuja, Nilesh; Tickoo, Omesh; Krishnan, Ranganath; Trivedi, Amit Ranjan (8) | Divake Kumar; Sina Tayebati; Devashri Naik; Amanda Sofie Rios; Nilesh Ahuja; Omesh Tickoo; Ranganath Krishnan; Amit Ranjan Trivedi | API; DC; PDF v1 tr. 1 | khớp (đủ, đúng thứ tự) |
| Tiêu đề | {CURA}: Certified Runtime Alarms for Computer-Use Agents | CURA: Certified Runtime Alarms for Computer-Use Agents | API; DC | khớp |
| Năm | 2026 | v1 2026-08-28; DC publicationYear 2026 | abs; DC | khớp |
| Nơi đăng | @misc (preprint) | Không có journal_ref, không có comment | API; abs | khớp |
| Volume/issue/trang | — | — | — | không áp dụng |
| DOI/arXiv ID | doi 10.48550/arXiv.2608.27808; eprint 2608.27808; không có primaryclass | DC "findable"; doi.org 302 → arxiv.org/abs/2608.27808; primary cs.AI | DC; doi.org; API | khớp; thiếu primaryclass |
| Phiên bản | (refs.bib không ghi); citations.md: đã đọc v1 (2026-08-28) | Chỉ có v1: Fri, 28 Aug 2026 00:50:47 UTC | abs | khớp |

- Phiên bản: chỉ có v1, cũng là bản đã đọc.
- Thu hồi / rút bài / đính chính: không thấy.
  - abs: không có thông báo withdrawn.
  - DC: relatedIdentifiers rỗng.
  - CR: không có bản ghi cho DOI 10.48550 (404, DOI thuộc DataCite); `filter=updates:` trả 0.
  - OA: is_retracted = false.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 02-nen-tang.md:68 | CURA dùng CUSUM (tr. 4) | Có, mục (6), chương 02 | L45 (tr. 4): "CUSUM: W_t = max(0, W_{t−1} + S_t − k), với k = 0,5" | khớp: tr. 4 "CUSUM (Page 1954) accumulates this evidence, W0 = 0, Wt = max(0, Wt−1 + St − k)" | ủng hộ |
| 03-cong-trinh-lien-quan.md:44 | Chuẩn hóa sáu tín hiệu hành vi harness quan sát được, cộng theo dấu cố định trước, cộng dồn bằng CUSUM, không gọi LLM (tr. 4) | Có, (1) | L43–47 (tr. 4): "where sign_j ∈ {±1} is fixed a priori so larger values indicate risk"; L52 (tr. 4): "no LLM calls of its own" | khớp: tr. 4 "For online monitoring, CURA uses six signals available at step t"; "CURA makes no calls to the monitored agent and no LLM calls of its own." | ủng hộ |
| 03:45 | Một ngưỡng chung cho cả pipeline computer-use, chọn bằng Learn-then-Test trên run thành công; Pr(FPR ≤ α) ≥ 1 − δ, FPR theo run; đích là kết cục run (tr. 3–4) | Có, (2), (3); "một ngưỡng chung" đã ghi là phủ định, căn cứ toàn văn tr. 1–25 | L57–64, L66–67 (tr. 3–4); L62: "Không thấy trong bài ngưỡng riêng theo miền hay theo agent"; L83 (tr. 3): "Failure, Y = 1[score < 0.99], is observed only after termination." Phạm vi đọc ghi ở L11 (tr. 1–25) | khớp: tr. 4 "Fixed-sequence testing gives Pr(FPR(θ̂α) ≤ α) ≥ 1 − δ"; tr. 3 "Pr(τθ < ∞ \| Y = 0) ≤ α"; Bảng 18 (tr. 18) dùng một θ = 16,97 cho cả 10 miền | ủng hộ (vế "một ngưỡng chung" là phủ định, dựa trên ghi chú có ghi phạm vi đọc) |
| 03:46 (a) | Có biến thể anytime-valid (tr. 4) | Có, (9) | L69 (tr. 4; G.2 tr. 16): betting martingale trên conformal p-value, bất đẳng thức Ville | khớp: tr. 4 "We additionally evaluate an anytime-valid alternative: a betting martingale Mt over conformal p-values" | ủng hộ |
| 03:46 (b) | Theo tác giả, dưới ngưỡng chung ở α = 0,1, một miền có FPR 0,108 trên 65 run thành công (tr. 18) | Có, (9) | L145 (Bảng 18, tr. 18): "FPR của multi_apps 0,108 trên 65 run thành công" | khớp: chú thích Table 18 (tr. 18) "Per-domain detection at the certified α = 0.10 threshold (θ = 16.97)"; dòng multi_apps có npass 65, FPR 0.108 | ủng hộ. Lưu ý: chú thích Table 18 ghi "totals reproduce Table 12", và Table 12 (tr. 16) là "replayed on the calibration successes" |
| 03:90 | Khi đổi sang regime có planner khác: tín hiệu chuyển được với suy giảm, ngưỡng thì không. Ngưỡng phải hiệu chỉnh lại trên run thành công; bộ điểm tổng hợp phải fit lại theo regime (tr. 7, 15) | Có, (4) | L194 (tr. 7): "The signals transfer with degradation, but the threshold does not"; L195 (tr. 7); L163 (tr. 15): "the composite is a per-regime instrument that must be refit" | khớp: tr. 7 và tr. 15 đúng nguyên văn | ủng hộ. Câu tr. 15 nằm ở phụ lục E (agent UI-TARS-1.5-7B), nhưng tác giả viết như kết luận chung |
| 03:117 (Bảng 1) | Online; LLM lúc chạy: không; kết cục run; Learn-then-Test theo run; computer-use; 1 pipeline | Có, (1)–(3), (5) | L17, L52, L82, L65–67, L19, L171 | khớp (như các dòng trên) | ủng hộ |
| 09-tinh-hop-le.md:66 | Bài chưa so trực tiếp với CURA | Có, (7) | — (không khẳng định nội dung tài liệu) | — | ủng hộ |
| 09:77 | CURA cũng báo một miền có FPR vượt α dưới một ngưỡng chung (tr. 18) | Có, (9) | L145 | khớp (0,108 > 0,10, Table 18) | ủng hộ |
| 10-ket-luan.md:31 | Hướng tiếp theo: so trực tiếp với CURA | Có, (8) | — | — | ủng hộ |

- Khẳng định ngầm ở 03:108 (CURA không báo số đo thời gian chấm điểm mỗi step): có ở mục (5). Ghi chú L151 nói không có số đo, và toàn văn khớp: tr. 13 chỉ có "For the monitor, the relevant figure is what it adds, which is nothing". Con số latency duy nhất trong bài, ở tr. 13, là của lời gọi agent, không phải của monitor.
- Cột "Chương" (02, 03, 09, 10): khớp. Không có trích dẫn dạng tường thuật theo tên tác giả.

### Đề xuất sửa

- [Nhẹ] [refs.bib]: không có primaryclass → thêm `primaryclass = {cs.AI}` (API: primary_category cs.AI).
- [Nhẹ] [bản thảo 03-cong-trinh-lien-quan.md:46 và 09-tinh-hop-le.md:77] (tùy chọn): "FPR 0,108 trên 65 run thành công" → "FPR 0,108 trên 65 run thành công (replay trên run thành công của tập hiệu chỉnh)". Lý do: Table 18 (tr. 18) "totals reproduce Table 12"; Table 12 (tr. 16) "replayed on the calibration successes". Nếu không ghi, người đọc có thể hiểu đây là FPR đo trên tập giữ riêng.

## `huang2026prefixguard`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Huang, Xinmiao; Hu, Jinwei; He, Qisong; Roy, Rajarshi; Wu, Changshun; Dong, Yi; Huang, Xiaowei (7, theo v2) | v2: Xinmiao Huang; Jinwei Hu; Qisong He; Rajarshi Roy; Changshun Wu; Yi Dong; Xiaowei Huang. v1: 6 người, không có Qisong He (meta `citation_author` của abs v1) | API; DC; abs v1; PDF v1, v2 tr. 1 | khớp với v2 |
| Tiêu đề | {PrefixGuard}: Online Failure Warning and Trace-Grounded Diagnosis for {LLM} Agents | v2: "PrefixGuard: Online Failure Warning and Trace-Grounded Diagnosis for LLM Agents". v1 trên abs: "PrefixGuard: From LLM-Agent Traces to Online Failure-Warning Monitors". v1 trên PDF tr. 1: "PrefixGuard: From Large Language Model Agent Traces to Online Failure-Warning Monitors" | API; DC; abs v1; PDF v1 | refs.bib khớp v2; citations.md ghi tiêu đề v1 theo PDF, khác tiêu đề v1 trên trang abs |
| Năm | 2026 | v1 2026-05-07; v2 2026-09-27; DC 2026 | abs; DC | khớp |
| Nơi đăng | @misc | Comment "Under Review"; không có journal_ref | API; abs | khớp |
| Volume/issue/trang | — | — | — | không áp dụng |
| DOI/arXiv ID | doi 10.48550/arXiv.2605.06455; eprint 2605.06455; không có primaryclass | DC "findable", version 2; doi.org 302 → abs; primary cs.AI | DC; doi.org; API | khớp; thiếu primaryclass |
| Phiên bản | note: v2 (2026-09-27); v1 (2026-05-07) khác tiêu đề, không có Qisong He | v1 Thu, 7 May 2026 15:49:48 UTC; v2 Sun, 27 Sep 2026 14:35:01 UTC | abs | khớp |

- Phiên bản: bản mới nhất là v2 (2026-09-27); đã đọc cả v1 và v2.
  - v2 đổi tiêu đề, thêm tác giả Qisong He và thêm ngưỡng split conformal. Chữ "conformal" xuất hiện 0 lần trong PDF v1 và HTML v1.
  - Bản thảo đã ghi rõ v1 hay v2 ở mỗi chỗ trích.
- refs.bib nên ghi tiêu đề nào: tiêu đề v2.
  - Lý do: v2 là bản mới nhất; DOI 10.48550 dùng chung cho mọi phiên bản và DataCite ghi tiêu đề v2; mọi khẳng định trừ vế v1 của 03:49 đều dựa trên v2.
  - Vì 03:49 trích v1 (tr. 21) và khẳng định phủ định về v1, mục BibTeX cần giúp người đọc tìm được v1. Hai cách, user chọn:
    - ghi v1 vào note;
    - tách thành một mục riêng cho v1.
- Thu hồi / rút bài / đính chính: không thấy.
  - abs không có thông báo withdrawn.
  - DC: relatedIdentifiers rỗng.
  - CR: `filter=updates:` trả 0.
  - OA: is_retracted = false.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 02-nen-tang.md:68 | v2 dùng split conformal trên giá trị lớn nhất của run thành công (v2, tr. 18–19) | Có, (6) | L187 (v2, tr. 18): "let m_i = max_t r_{i,t} and sort these maxima"; L188 (v2, tr. 19): "The bound is marginal over calibration and future trajectories." | khớp: v2 tr. 18, phương trình (9) k = ⌈(n + 1)(1 − α)⌉; tr. 19 câu "marginal" | ủng hộ |
| 03:48 | Dự đoán thất bại trong H step tới; nhãn suy từ kết cục run; một mô hình cho mỗi cặp benchmark–horizon (v2, tr. 3–4, 18) | Có, (1) | L89 (v2, tr. 4): "we derive horizon-specific targets p_t without step-level annotations"; L77 (v2, tr. 18): "Each benchmark and horizon has a separately trained GRU." | khớp: v2 tr. 3 "probability that the run ends in failure within H further steps"; tr. 18 câu GRU | ủng hộ |
| 03:49 (v2) | Chỉ v2 có ngưỡng split conformal, là thống kê thứ tự của điểm max trên run thành công; cận báo động giả là biên (v2, tr. 18–19) | Có, (2) | L220–228 (v2, tr. 18–19) | khớp (như trên) | ủng hộ |
| 03:49 (v1) | v1 không nêu quy tắc chọn ngưỡng hay đảm bảo (v1, tr. 21) | Có, (3); đã ghi là phủ định, căn cứ v1 tr. 1–35 | L218 (v1, tr. 21): "Thresholds are selected by calibration-set successful-trajectory FAR constraints"; L212: đã đọc hết v1 tr. 1–35, "conformal" không xuất hiện | khớp: chú thích Table 13 (v1 tr. 21) đúng nguyên văn; "conformal" 0 lần trong PDF và HTML v1 | ủng hộ (phủ định, dựa trên ghi chú; phạm vi đọc ghi ở L21) |
| 03:50 | Ngưỡng theo benchmark, không theo agent hay scaffold; trích "Performance on unseen tasks and agents remains unmeasured." (v2, tr. 10, 17) | Có, (4) | L76 (v2, tr. 17); L58 (v2, tr. 17): "Trajectory IDs are disjoint across train, calibration, validation, and test"; L162 (v2, tr. 10) | khớp: câu trích ở v2 tr. 10 đúng nguyên văn; tr. 17 có câu chia theo trajectory ID | ủng hộ (vế "không theo agent hay scaffold" là phủ định, dựa trên ghi chú L76) |
| 03:118 (Bảng 1) | Online; không LLM; thất bại trong H step tới; v2 split conformal biên, v1 không; web, tool, coding, CLI; Số scaffold: "Theo benchmark" | Có, (5), trừ ô "Số scaffold" | L69–71 (v1 tr. 14; v2 tr. 3); L35–37 (v2 tr. 5); L47–51 (Bảng 7, v2 tr. 17): WebArena 3, τ²-Bench 4, SkillsBench 5, TerminalBench 9 agent; L37 (v2, tr. 5): "covering 17 distinct agent implementations" | khớp: v2 tr. 5 "covering 17 distinct agent implementations and 39 backbone models in total" | ủng hộ một phần: bài có số agent/scaffold (17; 3–9 mỗi benchmark), nhưng ô ghi "Theo benchmark". README của ghi chú dùng "Hiệu chỉnh theo benchmark và horizon" cho cột Scaffold, nên ô này có vẻ đã chép ý về mức hiệu chỉnh vào cột số scaffold. citations.md chưa ghi ô này |
| 09-tinh-hop-le.md:66 | Chưa so trực tiếp với PrefixGuard | Có, (7) | — | — | ủng hộ |
| 10-ket-luan.md:31 | Hướng tiếp theo: so trực tiếp | Có, (8) | — | — | ủng hộ |

- Khẳng định ngầm ở 03:108 (không báo thời gian chấm điểm): có ở mục (5). Ghi chú L152 và toàn văn đều không có độ trễ suy luận mỗi bước; v2 Bảng 6 chỉ báo thời gian huấn luyện và thời gian dựng DFA.
- Cột "Chương" (02, 03, 09, 10): khớp. Không có trích dẫn tường thuật theo tên tác giả.

### Đề xuất sửa

- [Vừa] [bản thảo 03-cong-trinh-lien-quan.md:118]: ô "Số scaffold" = "Theo benchmark" → "17 agent (3–9 mỗi benchmark; v2)" (lý do: v2 tr. 5 "covering 17 distinct agent implementations"; Bảng 7, v2 tr. 17; ghi chú L37, L47–51. Nếu "Theo benchmark" vốn muốn nói mức hiệu chỉnh ngưỡng, ý đó đã có ở 03:50 và không thuộc cột này).
- [Vừa] [citations.md] dòng huang2026prefixguard, mục (5): chưa ghi ô số scaffold → thêm "Bảng 1, ô số scaffold: 17 agent implementation, lần lượt 3/4/5/9 ở WebArena/τ²-Bench/SkillsBench/TerminalBench (v2, tr. 5; Bảng 7, tr. 17)" (lý do: bản thảo khẳng định ở 03:118 mà citations.md chưa có).
- [Nhẹ] [citations.md] cột Tài liệu: tiêu đề v1 chỉ ghi theo PDF → ghi cả hai, "PDF v1 tr. 1: '…From Large Language Model Agent Traces to Online Failure-Warning Monitors'; trang abs v1: 'PrefixGuard: From LLM-Agent Traces to Online Failure-Warning Monitors'" (lý do: meta `citation_title` của arxiv.org/abs/2605.06455v1 khác tiêu đề in trên PDF).
- [Nhẹ] [refs.bib]: không có primaryclass, note bằng tiếng Việt → thêm `primaryclass = {cs.AI}` và đổi note sang tiếng Anh hoặc chuyển thành comment `%`, ví dụ `note = {Version 2, 27 Sep 2026. Version 1 (arXiv:2605.06455v1, 7 May 2026) was titled ``PrefixGuard: From LLM-Agent Traces to Online Failure-Warning Monitors'' and had six authors}`; cách khác là tách mục `huang2026prefixguardv1` (6 tác giả, tiêu đề v1, eprint 2605.06455v1) cho vế v1 ở 03:49, user chọn (lý do: bản LaTeX là bản Anh; 03:49 trích v1 tr. 21).

## `sadhuka2025evaluator`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Sadhuka, Shuvom; Prinster, Drew; Fannjiang, Clara; Scalia, Gabriele; Berger, Bonnie; Regev, Aviv; Wang, Hanchen (7) | Shuvom Sadhuka; Drew Prinster; Clara Fannjiang; Gabriele Scalia; Bonnie Berger; Aviv Regev; Hanchen Wang | API; DC; PDF v2 tr. 1 | khớp |
| Tiêu đề | {E-valuator}: Reliable Agent Verifiers with Sequential Hypothesis Testing | E-valuator: Reliable Agent Verifiers with Sequential Hypothesis Testing | API; DC | khớp |
| Năm | 2025 | v1 2025-12-02; DC publicationYear 2025; v2 2026-05-28 | abs; DC | khớp (năm của v1) |
| Nơi đăng | @misc | Không có journal_ref, không có comment | API | khớp |
| Volume/issue/trang | — | — | — | không áp dụng |
| DOI/arXiv ID | doi 10.48550/arXiv.2512.03109; eprint 2512.03109; không có primaryclass | DC "findable", version 2; doi.org 302 → abs; primary cs.LG | DC; doi.org; API | khớp; thiếu primaryclass |
| Phiên bản | note: v1 2025-12-02; bài dựa trên v2 (2026-05-28) | v1 Tue, 2 Dec 2025; v2 Thu, 28 May 2026 14:15:57 UTC | abs | khớp |

- Phiên bản: v2 là bản mới nhất và là bản đã đọc. Ghi chú L11 ghi "Chưa so nội dung với v1"; không ảnh hưởng, vì bài chỉ dựa trên v2.
- Thu hồi / rút bài / đính chính: không thấy.
  - abs, DC: không có.
  - CR: `filter=updates:` trả 0.
  - OA: is_retracted = false.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 02-nen-tang.md:68 | E-valuator ước tỷ số mật độ bằng bộ phân loại (tr. 6) | Có, (6) | L43 (tr. 6): "To estimate our density ratios, we use classifier-based density ratio estimation." | khớp: tr. 6 §2.5, Eq. (3) | ủng hộ |
| 03:52 | Tỷ số mật độ ước bằng bộ phân loại, kèm hiệu chỉnh theo tỷ lệ tiên nghiệm; trên điểm verifier sau mỗi step (LLM giám khảo hoặc PRM); đích là kết cục run; toán học và hỏi đáp (tr. 3, 6–7) | Có, (1), (2) | L33 (tr. 3): "After each step t, a black-box verifier model v takes as input the trajectory H_t"; L37, L39 (tr. 7); L105 (tr. 3): nhãn Y "of whether the final output, o_T, is correct"; L20 (tr. 7) | khớp: Eq. (3) (tr. 6) có thừa số p(Y = 1)/p(Y = 0); tr. 7 có Claude Haiku 3.5 làm verifier, PRM, GSM8k/MATH/AIME, HotpotQA/MedQA/MMLU-Pro | ủng hộ |
| 03:53 | Ngưỡng là thống kê thứ tự của max theo cả run thành công; đảm bảo PAC: với xác suất ≥ 1 − δ theo tập hiệu chỉnh, FAR theo run ≤ α (tr. 4–5) | Có, (3) | L53–57 (tr. 4–5); L65 (tr. 4); L73 (tr. 4): "with probability at least 1−δ … the procedure controls the false alarm rate" | khớp: Proposition 1 (tr. 4) "Pr_Dcal(Pr_HN(∃ t ∈ [T] : Mt > cα \| Dcal) ≤ α) ≥ 1 − δ"; tr. 5 "We apply it to the maximum of a sequentially-computed scoring process" | ủng hộ |
| 03:54 | "Đảm bảo này không anytime-valid (đúng ở mọi thời điểm): ngưỡng Ville cho e-process chính xác chỉ được dùng ở baseline" (tr. 5, 7) | Có, (4), nhưng (4) lặp lại đúng khẳng định cần sửa | Vế sau: L85–87 (tr. 5, 7): "this procedure guarantees false-alarm-rate control only on exact test martingales". Vế đầu mâu thuẫn với chính ghi chú: L67 "Tính 'hợp lệ ở mọi bước' đến từ việc đặt ngưỡng trên max của cả run"; L69 (tr. 5) "which is what yields FAR control over a random-length trajectory" | Vế sau khớp (tr. 7). Vế đầu: không tìm thấy câu nào nói bài không anytime-valid; tr. 1 nói ngược lại, "E-valuator develops a sequential hypothesis test that remains valid at every step of an agent's trajectory"; Proposition 1 (tr. 4) kiểm soát ∃t ∈ [T] | ủng hộ một phần / nói quá. Đảm bảo đặt trên max qua cả run, nên vẫn đúng ở mọi thời điểm dừng trong run, kể cả theo định nghĩa trong glossary ("đúng dù thời điểm dừng được chọn tùy ý"). Điều nguồn ủng hộ: đảm bảo chỉ có xác suất ≥ 1 − δ theo tập hiệu chỉnh và không dựa trên Ville. Schirmer et al. (tr. 12) cũng mô tả biến thể PAC là "weakens the exact anytime-valid guarantee to a high-probability guarantee over the calibration sample". Câu này cũng lệch với 03:53 và 03:81 của chính bản thảo |
| 03:119 (Bảng 1) | Online; Có (verifier); kết cục run; PAC (α, δ), theo run; toán, hỏi đáp; Số scaffold: "Không áp dụng" | Có, (2), (3), (5); ô "Không áp dụng" chưa có | L15–17, L31–39, L105, L71, L20; L25: "không có khái niệm scaffold" | khớp | ủng hộ |

- Khẳng định ngầm ở 03:108: có ở mục (5). Ghi chú L95 nói bài không đo độ trễ; tr. 27 chỉ có câu "under a minute on a standard laptop" cho toàn bộ thí nghiệm.
- Cột "Chương" (02, 03): khớp. Không có trích dẫn tường thuật.

### Đề xuất sửa

- [Nặng] [bản thảo 03-cong-trinh-lien-quan.md:54]: "Đảm bảo này không anytime-valid (đúng ở mọi thời điểm): ngưỡng Ville cho e-process chính xác chỉ được dùng ở baseline [@sadhuka2025evaluator, tr. 5, 7]." → "Đảm bảo này phủ mọi step của run vì đặt trên max của M_t, nhưng chỉ đúng với xác suất ít nhất 1 − δ theo tập hiệu chỉnh, không phải đảm bảo chính xác theo bất đẳng thức Ville: ngưỡng Ville cho e-process chính xác chỉ được dùng ở baseline, vì tỷ số mật độ là ước lượng [@sadhuka2025evaluator, tr. 4–5, 7]." (lý do: tr. 1 "remains valid at every step of an agent's trajectory"; Proposition 1, tr. 4, kiểm soát ∃t ∈ [T]; ghi chú L67, L69; vế về Ville khớp tr. 7).
- [Vừa] [citations.md] dòng sadhuka2025evaluator: mục (4) "Không anytime-valid: ngưỡng Ville cho e-process chính xác chỉ dùng ở baseline (tr. 5, 7)" → "Đảm bảo PAC phủ ∃t ∈ [T] (Proposition 1, tr. 4); tác giả viết 'remains valid at every step' (tr. 1); đảm bảo không dựa trên Ville: ngưỡng Ville cho e-process chính xác chỉ dùng ở baseline (tr. 5, 7)", và thêm "Bảng 1, ô số scaffold 'Không áp dụng': bài không có khái niệm scaffold, mỗi dataset một tổ hợp agent–verifier (tr. 7; ghi chú L25)" (lý do: mục (4) lặp lại khẳng định cần sửa; ô Bảng 1 chưa có).
- [Nhẹ] [refs.bib]: không có primaryclass, note bằng tiếng Việt → thêm `primaryclass = {cs.LG}`; đổi note sang tiếng Anh (vd. `note = {Version 2, 28 May 2026}`) hoặc chuyển thành comment `%` (lý do: API ghi primary_category cs.LG; bản LaTeX là bản Anh).

## `ruan2026doomed`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Ruan, Kai; Huang, Zihe; Zhou, Ziqi; Wei, Qianshan; Lin, Jinghao; Wang, Xuan; Sun, Hao (7) | Kai Ruan; Zihe Huang; Ziqi Zhou; Qianshan Wei; Jinghao Lin; Xuan Wang; Hao Sun | API; DC; PDF v2 tr. 1 | khớp |
| Tiêu đề | Doomed from the Start: Early Abort of {LLM} Agent Episodes via a Recall-Controlled Probe Cascade | Doomed from the Start: Early Abort of LLM Agent Episodes via a Recall-Controlled Probe Cascade | API; DC | khớp |
| Năm | 2026 | v1 2026-07-07; v2 2026-07-16 | abs | khớp |
| Nơi đăng | @misc | Không có journal_ref, không có comment | API | khớp |
| Volume/issue/trang | — | — | — | không áp dụng |
| DOI/arXiv ID | doi 10.48550/arXiv.2607.06503; eprint 2607.06503; không có primaryclass | DC "findable", version 2; doi.org 302 → abs; primary cs.AI | DC; doi.org; API | khớp; thiếu primaryclass |
| Phiên bản | note: bài dựa trên v2 (2026-07-16) | v1 Tue, 7 Jul 2026; v2 Thu, 16 Jul 2026 16:47:09 UTC | abs | khớp |

- Phiên bản: v2 là bản mới nhất và là bản đã đọc.
- Thu hồi / rút bài / đính chính: không thấy (abs, DC; CR `filter=updates:` trả 0; OA is_retracted = false).

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 03-cong-trinh-lien-quan.md:56 | Một cổng dừng ở mỗi vòng trong các vòng đầu; ngưỡng mỗi cổng giữ một tỷ lệ run thành công cho trước, ở độ tin cậy cao theo tập hiệu chỉnh (tr. 3) | Có, (1) | L21 (tr. 3): "An abort cascade places a gate at each of the first R_g rounds."; L53 (tr. 3): "the gate provably passes at least a t_r fraction of successful episodes"; L65 (tr. 3) | khớp: tr. 3 đúng nguyên văn, kèm "holds with high confidence over the calibration draw" | ủng hộ |
| 03:57 | Đảm bảo hình thức cho cả chuỗi cổng chỉ có khi dùng thêm một mẫu chứng nhận độc lập (tr. 7) | Có, (6) | L69 (tr. 7): "an independent post-selection sample upgrades a frozen cascade to a formal distribution-free guarantee" | khớp: tr. 7 đúng nguyên văn, kèm "Formal validity comes from the independent certificate" | ủng hộ |
| 03:58 | Probe đọc hidden state; đánh giá offline bằng replay; đích là kết cục episode; TextCraft và WebShop (tr. 3–4, 7, 13) | Có, (2), (3) | L39 (tr. 3); L27 (tr. 7): "Teacher-forced replay supports our offline evaluation."; L99 (tr. 13); L29 (tr. 4, 6) | khớp: tr. 7, tr. 13 | ủng hộ |
| 03:121 (Bảng 1) | Online hay offline: "Offline (replay)"; không LLM, cần hidden state; kết cục episode; recall của run thành công theo cổng; ngoài coding; Số scaffold: "Không nêu" | Có, (2)–(4); ô "Không nêu" chưa có | L25: "thiết kế cho lúc chạy, nhưng đánh giá offline"; L19 (tr. 1): "inference-time early stopping for LLM agents"; L93 (tr. 7): "For online use, vLLM provides native selected-layer hidden-state extraction"; L32: không mô tả scaffold | khớp (tr. 1, tr. 7) | ủng hộ một phần. Phương pháp được thiết kế để dừng lúc chạy; chỉ phần đánh giá là replay. Các dòng khác của Bảng 1 cũng đánh giá trên run đã thu nhưng ghi "Online": EarlyEval (ghi chú EarlyEval L23–24), AgentStop (ghi chú AgentStop L19, tr. 5), Monitoring Web Agents (ghi chú L19, tr. 6), và cả "Bài này" (09:64, đo bằng phát lại). Vì vậy cột này không nhất quán |
| 09-tinh-hop-le.md:78 | Theo tác giả, recall thực đạt của cổng phân vị conformal dao động xuống dưới mục tiêu khi tập hiệu chỉnh nhỏ (tr. 11) | Có, (5) | L161 (tr. 11): "The quantile gate controls recall only on average over the calibration draw" | khớp: tr. 11 "its realized recall fluctuates below target, violating it for Llama (0.933 vs. 0.95)" | ủng hộ |

- Khẳng định ngầm ở 03:108: có ở mục (4). Ghi chú L131 (tr. 7): "wall-clock latency and dollar cost remain unmeasured".
- Cột "Chương" (03, 09): khớp. Dạng "theo tác giả Doomed from the Start" (09:78) gọi theo tên bài, không theo tên tác giả: chấp nhận được.

### Đề xuất sửa

- [Vừa] [bản thảo 03-cong-trinh-lien-quan.md:121]: "Offline (replay)" → "Online; đánh giá bằng replay teacher-forced", hoặc giữ ô và thêm chú thích chung cho Bảng 1 rằng cột này nói về thiết kế, còn hầu hết công trình online, kể cả bài này, được đánh giá trên run đã thu (lý do: tr. 1 "inference-time early stopping"; tr. 7 "Teacher-forced replay supports our offline evaluation. For online use, vLLM provides…"; các dòng EarlyEval, AgentStop, Monitoring Web Agents cũng đánh giá trên log nhưng ghi "Online").
- [Vừa] [citations.md] dòng ruan2026doomed, mục (4): chưa ghi ô số scaffold → thêm "Bảng 1, ô số scaffold 'Không nêu': không thấy mô tả scaffold hay harness ngoài tên môi trường (phủ định, ghi chú L32; đọc tr. 1–15)"; nếu sửa ô "Online hay offline" theo đề xuất trên, ghi luôn tr. 1 và tr. 7 (lý do: bản thảo khẳng định ở 03:121 mà citations.md chưa có).
- [Nhẹ] [refs.bib]: không có primaryclass, note bằng tiếng Việt → thêm `primaryclass = {cs.AI}`; đổi note sang tiếng Anh (`note = {Version 2, 16 Jul 2026}`) hoặc chuyển thành comment `%` (lý do: API ghi primary_category cs.AI; bản LaTeX là bản Anh).

## `schirmer2026safety`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Schirmer, Mona; Jazbec, Metod; Timans, Alexander; Naesseth, Christian; Waldron, Maja; Nalisnick, Eric (6) | Mona Schirmer; Metod Jazbec; Alexander Timans; Christian Naesseth; Maja Waldron; Eric Nalisnick (OA ghi "Christian A. Naesseth") | API; DC; PDF v1 tr. 1; OA | khớp |
| Tiêu đề | Online Safety Monitoring for {LLMs} | Online Safety Monitoring for LLMs | API; DC | khớp |
| Năm | 2026 | v1 2026-07-02 | abs | khớp |
| Nơi đăng | @misc; note "ICML 2026 Workshop on Hypothesis Testing, theo chân trang 1 của PDF v1" | Comment arXiv: "ICML 2026 Hypothesis Testing Workshop"; PDF tr. 1: "ICML 2026 Workshop on Hypothesis Testing, Seoul, South Korea, 2026." | API; PDF | khớp (note tiếng Việt) |
| Volume/issue/trang | — | — | — | không áp dụng |
| DOI/arXiv ID | doi 10.48550/arXiv.2607.02510; eprint 2607.02510; không có primaryclass | DC "findable"; doi.org 302 → abs; primary cs.AI | DC; doi.org; API | khớp; thiếu primaryclass |
| Phiên bản | citations.md: đã đọc v1 (2026-07-02) | Chỉ có v1: Thu, 2 Jul 2026 17:59:43 UTC | abs | khớp |

- Phiên bản: chỉ có v1.
- Thu hồi / rút bài / đính chính: không thấy (abs, DC; CR `filter=updates:` trả 0; OA is_retracted = false).

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 03-cong-trinh-lien-quan.md:60 | Một ngưỡng không đổi đặt thẳng lên tín hiệu verifier ở mỗi step; hiệu chỉnh bằng conformal risk control (trung bình theo phép rút tập hiệu chỉnh) hoặc cận trên xác suất cao; báo động giả theo chuỗi đầu ra LLM (tr. 1–3) | Có, (1) | L43 (tr. 2): "a single, time-invariant threshold λ applied uniformly across all signals s_t"; L98 (tr. 2); L100 (tr. 3); L96 (tr. 2) | khớp: tr. 2 đúng nguyên văn | ủng hộ |
| 03:61 | Trên MATH, "on par" với hai biến thể E-valuator và báo động sớm hơn; trên Red Teaming, biến thể PAC của E-valuator có tỷ lệ phát hiện cao nhất; ngưỡng không đổi bỏ qua cấu trúc thời gian (tr. 3–5) | Có, (2), (3) | L190 (tr. 3): "Despite their simplicity, CRC and UCB are surprisingly on par with the more complex e-valuator monitors."; L196 (tr. 4); L202 (tr. 4); L215 (tr. 5) | khớp: tr. 3 (kèm "Risk controlling monitors raise alarms earlier."), tr. 4 "e-valuatorPAC achieves the highest power on Red Teaming", tr. 5 "it ignores temporal structure in the signal" | ủng hộ |
| 03:120 (Bảng 1) | Online; Có (PRM hoặc LLM bảo vệ); chuỗi đầu ra không an toàn; CRC hoặc cận xác suất cao, theo chuỗi; đầu ra LLM, không phải agent; "Không áp dụng" | Có, (4) | L15–23, L114–121, L140, L89–92, L29 | khớp | ủng hộ |

- Khẳng định ngầm ở 03:108 (không đo thời gian tính): đúng theo ghi chú L134, nhưng citations.md chưa ghi.
- Cột "Chương" (03): khớp.
- Trích tường thuật "Schirmer et al." (03:60, 03:81): đúng họ tác giả đầu trong refs.bib; 6 tác giả nên dùng "et al." là đúng; không ghi năm.

### Đề xuất sửa

- [Vừa] [citations.md] dòng schirmer2026safety: chưa ghi điều câu 03:108 ngầm khẳng định → thêm "Câu 03:108 (tiêu chí thời gian tính): không đo thời gian chạy của monitor hay verifier (phủ định, ghi chú L134; đọc tr. 1–12)" (lý do: 03:108 khẳng định ngầm về mọi công trình trong Bảng 1).
- [Nhẹ] [refs.bib]: không có primaryclass, note bằng tiếng Việt → thêm `primaryclass = {cs.AI}`; note → `note = {ICML 2026 Workshop on Hypothesis Testing}` (lý do: API ghi primary cs.AI và comment "ICML 2026 Hypothesis Testing Workshop"; PDF tr. 1 có chân trang tương ứng; giữ @misc là hợp lý vì đây là bài workshop).

## `shi2026earlyeval`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Shi, Yuling; Sun, Zhensu; Dong, Junsen; Wan, Chengcheng; Lo, David; Gu, Xiaodong (6) | Yuling Shi; Zhensu Sun; Junsen Dong; Chengcheng Wan; David Lo; Xiaodong Gu | API; DC; PDF v1 tr. 1 | khớp |
| Tiêu đề | {EarlyEval}: Cheaper Agent Evaluation via Early Outcome Prediction | EarlyEval: Cheaper Agent Evaluation via Early Outcome Prediction | API; DC | khớp |
| Năm | 2026 | v1 2026-09-02 | abs | khớp |
| Nơi đăng | @misc | Không có journal_ref; comment "Code and data available at https://github.com/inphotoo/earlyeval" | API | khớp |
| Volume/issue/trang | — | — | — | không áp dụng |
| DOI/arXiv ID | doi 10.48550/arXiv.2609.02783; eprint 2609.02783; không có primaryclass | DC "findable"; doi.org 302 → abs; primary cs.CL | DC; doi.org; API | khớp; thiếu primaryclass |
| Phiên bản | citations.md: đã đọc v1 (2026-09-02) | Chỉ có v1: Wed, 2 Sep 2026 16:15:18 UTC | abs | khớp |

- Phiên bản: chỉ có v1.
- Thu hồi / rút bài / đính chính: không thấy (abs, DC; CR `filter=updates:` trả 0; OA is_retracted = false).

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 01-mo-dau.md:14 | Monitor online trên coding agent, dự đoán kết cục run, không báo một step lỗi do người gán (tr. 1–2) | Có, (8), phần khẳng định dương; vế phủ định chưa ghi | L25 (tr. 3): "monitors the run as it unfolds"; L166 (tr. 1); L80: "Không có nhãn bước, không có thời điểm lỗi: không thấy trong bài" (đọc tr. 1–12, L14) | khớp: tr. 1 "trains a pair of LightGBM success and failure classifiers"; tr. 3 | ủng hộ (vế phủ định dựa trên ghi chú) |
| 03-cong-trinh-lien-quan.md:65 | Dừng run khi một trong hai bộ LightGBM (thành công, thất bại) trên feature hành vi, văn bản, lời giải tham chiếu vượt ngưỡng định trước; đích là kết cục run khi đánh giá benchmark (tr. 1–2, 6, 11) | Có, (1), (2) | L166 (tr. 1); L71 (tr. 2): "The thresholds are fixed in advance"; L160 (tr. 11); L27–38 (tr. 6) | khớp: tr. 1, tr. 2 đúng nguyên văn | ủng hộ |
| 03:92 | Giấu scaffold khỏi tập train nhưng không hiệu chỉnh lại ngưỡng; precision cao nhất của bộ dự đoán thành công giảm từ 82,7% xuống 69,0% (tr. 2, 6–7) | Có, (3), (4) | L41 (tr. 6); L150 (tr. 7): "causing peak precision to drop from 82.7% (no same model) to 69.0% (no same scaffold)"; L173, L64 (phủ định) | khớp: tr. 7 đúng nguyên văn; tr. 6 "(2) no same scaffold in training" | ủng hộ (vế "không hiệu chỉnh lại" là phủ định, dựa trên ghi chú) |
| 03:122 (Bảng 1) | Online; Không; kết cục run; đảm bảo: Không; coding, dùng tool; 6 (TerminalBench) | Có, (2), (5); ô "Đảm bảo: Không" chưa ghi thành khẳng định phủ định | L22, L58, L75; L67–68: "từ 'conformal' không xuất hiện trong bài"; L27–38 | khớp: tr. 6 liệt kê 6 scaffold; "conformal" 0 lần trong PDF; "guarantee" chỉ có 1 lần, trong tên một tài liệu tham khảo (tr. 12) | ủng hộ |
| 03:145 | Gần bài nhất về miền, scaffold và mô hình: cùng SWE-bench Verified và TerminalBench, ba trong bốn scaffold trùng, dùng LightGBM (tr. 4–6); khác ở đích là kết cục run và không có đảm bảo báo động giả | Có, (8); "không có đảm bảo" chưa ghi | L27–38 (tr. 6); L53 (tr. 4–5); L174: trùng mini-SWE-agent, OpenHands, Terminus-2 | khớp: tr. 6 "The scaffolds include miniSWE-agent, … OpenHands, and Terminus-2" | ủng hộ. Vế "cùng SWE-bench Verified" nói về dữ liệu của bài và dựa trên CodeTracer: ghi chú CodeTracer L25 (tr. 2) liệt kê SWE-bench Verified cùng SWE-bench Pro, MultiSWE-bench, SWE-PolyBench. Card chỉ ghi "SWE-bench", còn chương 02:52 viết "họ SWE-bench" |
| 09-tinh-hop-le.md:66 | Chưa so trực tiếp | Có, (6) | — | — | ủng hộ |
| 10-ket-luan.md:31 | Hướng tiếp theo | Có, (7) | — | — | ủng hộ |

- Khẳng định ngầm ở 03:108: có ở mục (5) ("well under a millisecond" chỉ là phát biểu, không phải số đo; ghi chú L141–142).
- Cột "Chương" (01, 03, 09, 10): khớp. Không có trích dẫn tường thuật.

### Đề xuất sửa

- [Vừa] [citations.md] dòng shi2026earlyeval: chưa ghi hai khẳng định phủ định → thêm "Mục 3.2 ('Không có đảm bảo'), Bảng 1 và mục 3.5: không có đảm bảo báo động giả; ngưỡng cố định trước trên xác suất đã Platt scaling (tr. 2, 5). Đây là khẳng định phủ định, căn cứ lượt đọc toàn văn tr. 1–12; chữ 'conformal' không xuất hiện (ghi chú L67–68)" và "Chương 01: không báo step lỗi do người gán, vì bài không có nhãn bước (phủ định, ghi chú L80)" (lý do: bản thảo khẳng định ở 03:122, 03:145, 01:14 mà citations.md chưa có).
- [Nhẹ] [bản thảo 03-cong-trinh-lien-quan.md:145]: "cùng SWE-bench Verified và TerminalBench" → "cùng họ SWE-bench (EarlyEval dùng SWE-bench Verified) và TerminalBench", nếu chưa xác định được phần SWE của CodeTraceBench thuộc SWE-bench Verified (lý do: ghi chú CodeTracer L25, tr. 2, liệt kê 4 benchmark họ SWE-bench; card chỉ ghi "SWE-bench"; chương 02:52 viết "họ SWE-bench").
- [Nhẹ] [refs.bib]: không có primaryclass → thêm `primaryclass = {cs.CL}` (lý do: API ghi primary_category cs.CL).

## `wang2026failfast`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Wang, Chenyu; Lyu, Yunbo; He, Junda; Yang, Zhou; Zhong, Chenxing; Harel, Yaniv; Lo, David (7) | Chenyu Wang; Yunbo Lyu; Junda He; Zhou Yang; Chenxing Zhong; Yaniv Harel; David Lo | API; DC; PDF v1 tr. 1 | khớp |
| Tiêu đề | Fail-Fast, Restart-Smart: Early Failure Prediction and Restart for {SWE} Agentic Tasks | Fail-Fast, Restart-Smart: Early Failure Prediction and Restart for SWE Agentic Tasks | API; DC | khớp |
| Năm | 2026 | v1 2026-08-04 | abs | khớp |
| Nơi đăng | @misc | Không có journal_ref, không có comment | API | khớp |
| Volume/issue/trang | — | — | — | không áp dụng |
| DOI/arXiv ID | doi 10.48550/arXiv.2608.03222; eprint 2608.03222; không có primaryclass | DC "findable"; doi.org 302 → abs; primary cs.SE | DC; doi.org; API | khớp; thiếu primaryclass |
| Phiên bản | citations.md: đã đọc v1 (2026-08-04) | Chỉ có v1: Tue, 4 Aug 2026 06:55:46 UTC | abs | khớp |

- Phiên bản: chỉ có v1.
- Thu hồi / rút bài / đính chính: không thấy (abs, DC; CR `filter=updates:` trả 0; OA is_retracted = false).

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 01-mo-dau.md:14 | Monitor online trên coding agent, dự đoán kết cục run, không báo step lỗi do người gán (tr. 1–4) | Có, (5), phần khẳng định dương; vế phủ định chưa ghi | L128 (tr. 1): "to predict failure from observable prefixes without policy logits or hidden states"; L86: không có nhãn bước | khớp: tr. 1–2 "per-step failure prediction" | ủng hộ |
| 03-cong-trinh-lien-quan.md:67 | Fine-tune một LM nhỏ chấm prefix ở mỗi step; chọn ngưỡng bằng grid search dưới FPR mục tiêu; đích là kết cục run cộng tiến độ test; SWE-bench Verified (tr. 1–4) | Có, (1)–(3) | L44 (tr. 3–4); L52 (tr. 3–4); L62 (tr. 3): "budget-constrained grid search, maximizing recall subject to the target false-positive rate"; L82–84 (tr. 3); L23 (tr. 4) | khớp: tr. 3 đúng nguyên văn; tr. 3 ghi monitor bỏ qua các step trước mốc ϕmin = 20 | ủng hộ ("ở mỗi step" theo đúng cách tác giả gọi "per-step failure prediction", tr. 1–2; thực tế dự đoán bắt đầu sau 20 step đầu, tr. 3) |
| 03:89 | Chuyển monitor sang ba policy khác, không cập nhật trọng số, sau khi hiệu chỉnh ngưỡng trên dữ liệu validation; mọi đánh giá trên mini-SWE-agent (tr. 1–2, 7) | Có, (4) | L152 (tr. 2); L154 (tr. 1): "after threshold calibration on validation data". Ghi chú L64–70 nêu hai mô tả khác nhau trong bài; L68 (tr. 3): "only calibration and threshold selection are fitted on evaluation-fold predictions"; L114 (tr. 7) | khớp: tr. 2 "transfers without weight updates to three other policies"; tr. 1 "after threshold calibration on validation data"; tr. 7 "limited to SWE-bench Verified with mini-swe-agent". Nhưng tr. 3: "only calibration and threshold selection are fitted on evaluation-fold predictions", kèm cross-fit lồng theo instance | ủng hộ một phần: bản thảo lấy một trong hai mô tả mâu thuẫn của bài (tr. 1 và tr. 3) mà không nêu mâu thuẫn |
| 03:124 (Bảng 1) | Online; Có (LM nhỏ); kết cục run, tiến độ test; đảm bảo: Không; coding; 1 | Có, (1)–(4); ô "Đảm bảo: Không" chưa ghi thành phủ định | L16, L52, L81–82; L72: "Không thấy phát biểu bảo đảm hữu hạn mẫu nào. Không thấy các từ 'conformal' hay 'guarantee'"; L25 | khớp: "conformal" và "guarantee" đều 0 lần trong PDF | ủng hộ |

- Khẳng định ngầm ở 03:108 (không báo số đo thời gian chấm điểm): đúng theo ghi chú. Bài chỉ có ước tính "0.1%–0.6% estimated compute overhead" (tr. 4; L102, L162). citations.md chưa ghi.
- Ngoài danh sách, 03:137 viết "Fail-Fast và StopLoss cũng đưa nội dung các step, gồm cả code agent ghi, vào một LM chấm điểm" mà không có khóa trích dẫn.
  - Fail-Fast: ghi chú L42 (tr. 3) ủng hộ: "[WINDOW], the recent eight steps of thought, action, and observation, plus a persistent pin of the latest patch-producing step".
  - StopLoss: toàn văn tr. 13 ghi action gồm "reasoning plus commands", cắt còn 700 ký tự. Code do agent ghi chỉ có mặt khi nằm trong lệnh, và bị cắt bớt.
- Cột "Chương" (01, 03): khớp. Không có trích dẫn tường thuật.

### Đề xuất sửa

- [Vừa] [bản thảo 03-cong-trinh-lien-quan.md:89]: "sau khi hiệu chỉnh ngưỡng trên dữ liệu validation" → "sau khi hiệu chỉnh lại ngưỡng (tr. 1 ghi là trên dữ liệu validation; tr. 3 ghi việc hiệu chỉnh và chọn ngưỡng được fit trên dự đoán của evaluation fold, có kiểm lại bằng cross-fit lồng theo instance)", khóa [@wang2026failfast, tr. 1–3, 7] (lý do: tr. 3 "The monitor is trained entirely out-of-fold; only calibration and threshold selection are fitted on evaluation-fold predictions."; ghi chú L64–70 đã nêu mâu thuẫn này).
- [Vừa] [citations.md] dòng wang2026failfast: mục (4) chỉ ghi "sau khi hiệu chỉnh ngưỡng trên validation (tr. 1–2)", và còn thiếu ba khẳng định phủ định → sửa (4) theo câu mới, ghi cả tr. 1 và tr. 3; thêm "Mục 3.2 và Bảng 1: không có đảm bảo báo động giả (phủ định, ghi chú L72; đọc tr. 1–12)", "03:108: không đo thời gian chấm điểm, chỉ ước tính 0,1–0,6% compute (tr. 4)", "Chương 01: không có nhãn step do người gán (phủ định, L86)" (lý do: bản thảo khẳng định ở 03:89, 03:124, 03:108, 01:14).
- [Nhẹ] [bản thảo 03-cong-trinh-lien-quan.md:137]: câu "Fail-Fast và StopLoss cũng đưa nội dung các step, gồm cả code agent ghi, vào một LM chấm điểm" chưa có khóa → thêm [@wang2026failfast, tr. 3; @liang2026stoploss, tr. 3, 13] và dòng tương ứng trong citations.md; có thể viết vế StopLoss sát nguồn hơn: "StopLoss đưa ba cặp action–observation gần nhất, mỗi action cắt còn 700 ký tự (tr. 3, 13)" (lý do: Fail-Fast tr. 3 "[WINDOW] … plus a persistent pin of the latest patch-producing step"; StopLoss tr. 13 "truncates each action (reasoning plus commands) to 700 characters").
- [Nhẹ] [refs.bib]: không có primaryclass → thêm `primaryclass = {cs.SE}` (lý do: API ghi primary_category cs.SE).

## `liang2026stoploss`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Liang, Jiarong; Ma, Xueguang; Jiang, Dongfu; Zhang, Yuxuan; Nie, Ping; Chen, Wenhu (6) | Jiarong Liang; Xueguang Ma; Dongfu Jiang; Yuxuan Zhang; Ping Nie; Wenhu Chen | API; DC; PDF v1 tr. 1 | khớp |
| Tiêu đề | {StopLoss}: Teaching Agents to Predict Failure and Stop Early | StopLoss: Teaching Agents to Predict Failure and Stop Early | API; DC | khớp |
| Năm | 2026 | v1 2026-10-18 | abs | khớp |
| Nơi đăng | @misc | Không có journal_ref, không có comment; PDF ghi "Preprint" | API; PDF | khớp |
| Volume/issue/trang | — | — | — | không áp dụng |
| DOI/arXiv ID | doi 10.48550/arXiv.2610.25525; eprint 2610.25525; không có primaryclass | DC "findable"; doi.org 302 → abs; primary cs.AI | DC; doi.org; API | khớp; thiếu primaryclass |
| Phiên bản | citations.md: đã đọc v1 (2026-10-18) | Chỉ có v1: Sun, 18 Oct 2026 20:39:02 UTC | abs | khớp |

- Phiên bản: chỉ có v1.
- Thu hồi / rút bài / đính chính: không thấy (abs, DC; CR `filter=updates:` trả 0; OA is_retracted = false).

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 01-mo-dau.md:14 | Monitor online trên coding agent, dự đoán kết cục run, không báo step lỗi do người gán (tr. 1, 3–4) | Có, (5), phần khẳng định dương; vế phủ định chưa ghi | L18 (tr. 1); L81: không có nhãn bước, không có nhãn do người gán | khớp: tr. 1 "a small external monitor that learns failure recognition from completed trajectories and their verifier outcomes" | ủng hộ |
| 03-cong-trinh-lien-quan.md:68 | Fine-tune LM 7–8B chấm các tool step gần nhất; ngưỡng là thống kê thứ tự của điểm max trên run thành công; trích "an empirical calibration constraint, not a guarantee under distribution shift" (tr. 1, 3–4, 15) | Có, (1), (2) | L18 (tr. 1): "a fine-tuned language model can score the most recent tool steps"; L48 (tr. 3, 5); L57–58 (tr. 4; B.2 tr. 15); L63 (tr. 4) | khớp: tr. 3 "We adapt a pretrained 7B–8B causal language model with LoRA"; câu trích ở tr. 4 đúng nguyên văn; tr. 15 "set b = ⌊ρn⌋ and τ = z(b+1) + 10−9" | ủng hộ |
| 03:69 | Ở ngưỡng danh định 5%, tỷ lệ run thành công bị dừng nhầm thực đạt lên tới 27,8% ở một cấu hình (tr. 9, 18) | Có, (5) | L103 (Bảng 8, tr. 18; tr. 9); L153 (tr. 9): "the frozen threshold yields false-kill rates of 1.0% and 27.8%" | khớp: tr. 9 đúng nguyên văn; Table 8 (tr. 18) có dòng "Pro / Luna … 27.8", chú thích ghi "frozen nominal-5% thresholds" | ủng hộ |
| 03:88 | Train trên run của executor GPT, hiệu chỉnh lại ngưỡng cho executor Claude bằng run thành công của executor này, không cập nhật tham số monitor; cả hai trong Terminus2 (tr. 4) | Có, (3) | L25 (tr. 4); L159 (tr. 4): "to adjust thresholds without updating monitor parameters"; L32 (tr. 4) | khớp: tr. 4 đúng nguyên văn, có "both use stock Terminus-2" | ủng hộ |
| 03:108 | StopLoss báo một proxy thời gian trên GPU (tr. 16) | Có, (4) | L126 (tr. 16): "This is an amortized scoring proxy, not measured online request latency" | khớp: tr. 16 đúng nguyên văn | ủng hộ (vế về StopLoss; vế về AgentForesight của cùng câu xem mục `zhang2026agentforesight`) |
| 03:125 (Bảng 1) | Online; Có (LM 7–8B); kết cục run; đảm bảo: Không; coding; 1 | Có, (1)–(3) | L16, L51, L80; L63 ("not a guarantee"); L20; L30 | khớp | ủng hộ |

- Cột "Chương" (01, 03): khớp. Không có trích dẫn tường thuật.
- Câu 03:137 (ngoài danh sách, thiếu khóa) có vế về StopLoss; xem mục `wang2026failfast`.

### Đề xuất sửa

- [Vừa] [citations.md] dòng liang2026stoploss, mục (5): chưa ghi vế phủ định ở 01:14 → thêm "Chương 01: không có nhãn step do người gán; nhãn window suy từ kết cục run (phủ định, ghi chú L81; tr. 3)" (lý do: bản thảo khẳng định ở 01:14 mà citations.md chưa có).
- [Nhẹ] [refs.bib]: không có primaryclass → thêm `primaryclass = {cs.AI}` (lý do: API ghi primary_category cs.AI).

## `pham2026agentstop`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Pham, Dzung; Katevas, Kleomenis; Shahin Shamsabadi, Ali; Haddadi, Hamed (4) | CR: Dzung Pham; Kleomenis Katevas; Ali (given) / Shahin Shamsabadi (family); Hamed Haddadi. API: cùng thứ tự. DC tách tên khác: "Shamsabadi, Ali Shahin" | CR; API; DC; PDF v1 tr. 1 | khớp với CR/ACM |
| Tiêu đề | {AgentStop}: Terminating Local {AI} Agents Early to Save Energy in Consumer Devices | AgentStop: Terminating Local AI Agents Early to Save Energy in Consumer Devices | CR; API | khớp |
| Năm | 2026 | CR published 2026-05-26; arXiv v1 2026-05-01 | CR; abs | khớp |
| Nơi đăng | @inproceedings; booktitle "Proceedings of the ACM Conference on AI and Agentic Systems (CAIS '26)" | CR: container-title "Proceedings of the ACM Conference on AI and Agentic Systems"; event "CAIS '26", San Jose CA USA; publisher ACM, New York, NY, USA; type proceedings-article. Comment arXiv: "ACM CAIS '26" | CR; API | khớp |
| Volume/issue/trang | (không có) | Trang 1051–1069 | CR; OA (W7162122341) | thiếu trong refs.bib và citations.md |
| DOI/arXiv ID | doi 10.1145/3786335.3813163; eprint 2605.15206; không có primaryclass | CR có bản ghi; doi.org 302 → dl.acm.org/doi/10.1145/3786335.3813163; DOI arXiv 10.48550/arXiv.2605.15206 (DC); primary cs.LG | CR; doi.org; DC; API | khớp; thiếu primaryclass |
| Phiên bản | citations.md: đã đọc arXiv v1 (2026-05-01) | arXiv chỉ có v1. Bản ACM ra ngày 2026-05-26; trang ACM trả 403 nên không so được toàn văn bản ACM với arXiv v1 | abs; dl.acm.org (403) | khớp với arXiv; bản ACM không tra được |

- Phiên bản: arXiv chỉ có v1, cũng là bản đã đọc.
  - PDF arXiv tr. 1 in "ACM Reference Format: … In ACM Conference on AI and Agentic Systems (CAIS '26), May 26–29, 2026, San Jose, CA, USA. ACM, New York, NY, USA, 20 pages."
  - Theo Crossref, bản ACM dài 19 trang (1051–1069). Chưa xác định hai bản có khác nội dung hay không.
- Thu hồi / rút bài / đính chính: không thấy.
  - CR: không có `update-to` hay `updated-by`; `relation` rỗng; `filter=updates:10.1145/3786335.3813163` trả 0.
  - OA: is_retracted = false, cho cả bản ACM và bản arXiv.
  - abs: không có thông báo withdrawn.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 03-cong-trinh-lien-quan.md:66 | GBDT trên log-prob token của LLM agent và vài tín hiệu rẻ, quyết định dừng tại một step cố định; đích là kết cục run; có thí nghiệm coding (tr. 3–5, 7) | Có, (1), (2) | L35–39 (tr. 4, 11); L42 (tr. 4): "we train one GBDT per combination of agent, target task, and agent step"; L21 (tr. 4): "will only run once after the associated agent step is finished"; L82 (tr. 3); L25, L28 (tr. 4–5) | khớp: tr. 4 đúng nguyên văn; tr. 3 "along with their final outcome … ∈ {0, 1}"; tr. 5 "Bash-only evaluation on SWE-Bench" | ủng hộ |
| 03:123 (Bảng 1) | Online, một step cố định; không gọi LLM, cần log-prob; kết cục run; đảm bảo: Không; hỏi đáp, coding; 1 | Có, (1)–(3); thiếu "hỏi đáp" và "Đảm bảo: Không" | L19–21; L49 (tr. 4–5); L80; L63: "Không thấy trong bài bất kỳ bảo đảm thống kê nào"; L25 (SimpleQA, FRAMES; SWE-Bench Verified); L26 (smolagents) | khớp: "conformal" và "guarantee" đều 0 lần trong PDF; tr. 8 "Each line is created by varying the classification threshold." | ủng hộ |

- Khẳng định ngầm ở 03:108: có ở mục (3). Mức năng lượng GBDT "less than 0.01 mWh per inference" lấy từ tài liệu [23], không phải số tác giả tự đo (tr. 4; ghi chú L106).
- Cột "Chương" (03): khớp. Không có trích dẫn tường thuật.

### Đề xuất sửa

- [Vừa] [citations.md] dòng pham2026agentstop, mục (3): chưa ghi miền hỏi đáp và khẳng định "không có đảm bảo" → thêm "Bảng 1: miền hỏi đáp (SimpleQA, FRAMES) và coding (SWE-Bench Verified) (tr. 4–5). Không có đảm bảo báo động giả: ngưỡng chỉ được quét để vẽ đường đánh đổi (tr. 8). Đây là khẳng định phủ định, ghi chú L63; đọc tr. 1–20." (lý do: bản thảo khẳng định ở 03:123 và đề mục "Không có đảm bảo" của 03:63).
- [Nhẹ] [citations.md] cột Tài liệu: chưa có trang → thêm "tr. 1051–1069 (theo Crossref)" (lý do: CR và OA đều ghi trang 1051–1069).
- [Nhẹ] [refs.bib]: thiếu pages, publisher, address, primaryclass → thêm `pages = {1051--1069}`, `publisher = {ACM}`, `address = {New York, NY, USA}`, `primaryclass = {cs.LG}` (lý do: CR, OA, API).

## `pan2026webagents`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Pan, Sitong; Shen, Yipeng; Lu, Yilin; Ding, Caiwen; Cheng, Lu; Wang, Qianwen (6) | Sitong Pan; Yipeng Shen; Yilin Lu; Caiwen Ding; Lu Cheng; Qianwen Wang | API; DC; PDF v1 tr. 1 | khớp |
| Tiêu đề | Monitoring Web Agents Without Internal Signals: Observable Trajectories and Key-Step Supervision | Monitoring Web Agents Without Internal Signals: Observable Trajectories and Key-Step Supervision | API; DC | khớp |
| Năm | 2026 | v1 2026-09-02 | abs | khớp |
| Nơi đăng | @misc | Comment "preprint"; không có journal_ref | API | khớp |
| Volume/issue/trang | — | — | — | không áp dụng |
| DOI/arXiv ID | doi 10.48550/arXiv.2609.02057; eprint 2609.02057; không có primaryclass | DC "findable"; doi.org 302 → abs; primary cs.AI | DC; doi.org; API | khớp; thiếu primaryclass |
| Phiên bản | citations.md: đã đọc v1 (2026-09-02) | Chỉ có v1: Wed, 2 Sep 2026 03:34:47 UTC | abs | khớp |

- Phiên bản: chỉ có v1.
- Thu hồi / rút bài / đính chính: không thấy (abs, DC; CR `filter=updates:` trả 0; OA is_retracted = false).

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 03-cong-trinh-lien-quan.md:70 | Chấm rủi ro của prefix trên web agent bằng feature quan sát được; chỉ tính là phát hiện khi điểm cắt nằm tại hoặc sau k*, do LLM làm giám khảo gán (tr. 1, 3–4, 6) | Có, (1), (2) | L17 (tr. 1); L35 (tr. 3): "under black-box observability"; L93 (tr. 6): "A failed trajectory is detected only if this cut occurs at or after its annotated key step k*"; L79 (tr. 4) | khớp: tr. 6 và tr. 4 ("we implement an LLM-as-judge framework … Gemini-3.5-Flash") đúng nguyên văn | ủng hộ |
| 03:71 | Nhãn k* của LLM được đối chiếu với nhãn người trên 150 trajectory (tr. 4) | Có, (4) | L81 (tr. 4); L77 | khớp: tr. 4 "We evaluated the LLM judge against human labels on 150 trajectories."; chi tiết ở tr. 12–13 | ủng hộ |
| 03:126 (Bảng 1) | Online; Macro: không, Micro: có; k* (LLM giám khảo, đối chiếu người trên 150 trajectory); đảm bảo: Không; web; 1 | Có, (3), (4); ô "Đảm bảo: Không" chưa ghi thành phủ định | L15–19; L37–39 (tr. 3); L59 (tr. 9); L77–81; L63–64; L20; L27 (tr. 5) | khớp: "conformal" và "guarantee" đều 0 lần trong PDF | ủng hộ |
| 03:147 | Gần bài nhất về thiết kế đánh giá: chỉ tính phát hiện khi cắt tại hoặc sau k*, tỷ lệ cắt nhầm theo run trên run thành công (tr. 6); khác: k* do LLM gán, miền web, không có đảm bảo | Có, (4); "không có đảm bảo" chưa ghi | L93 (tr. 6); L68 (Eq. 6, tr. 6) | khớp: Eq. (6) tr. 6, FCR(γ) = #{successful trajs. with kγ < T} / #{successful trajs.} | ủng hộ |

- Khẳng định ngầm ở 03:108 (không đo thời gian tính): đúng theo ghi chú L125 (tr. 21: "Latencies use the illustrative values …"). citations.md chưa ghi.
- Cột "Chương" (03): khớp. Không có trích dẫn tường thuật.

### Đề xuất sửa

- [Vừa] [citations.md] dòng pan2026webagents: chưa ghi hai khẳng định phủ định → thêm "Mục 3.2, Bảng 1 và mục 3.5: không có đảm bảo báo động giả; với mỗi ngân sách FCR, bài báo tỷ lệ phát hiện lớn nhất trên chính tập báo cáo (tr. 7). Khẳng định phủ định, ghi chú L63–64; đọc tr. 1–21" và "03:108: không đo thời gian thực; mô hình độ trễ của Micro dùng giá trị minh họa (tr. 21)" (lý do: bản thảo khẳng định ở 03:126, 03:147, 03:108).
- [Nhẹ] [refs.bib]: không có primaryclass → thêm `primaryclass = {cs.AI}` (lý do: API ghi primary_category cs.AI).

## `zhang2026agentforesight`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Zhang, Boxuan; Zhu, Jianing; Shi, Zeru; Liu, Dongfang; Tang, Ruixiang (5) | Boxuan Zhang; Jianing Zhu; Zeru Shi; Dongfang Liu; Ruixiang Tang | API; DC; PDF v2 tr. 1 | khớp |
| Tiêu đề | {AgentForesight}: Online Auditing for Early Failure Prediction in Multi-Agent Systems | AgentForesight: Online Auditing for Early Failure Prediction in Multi-Agent Systems | API; DC | khớp |
| Năm | 2026 | v1 2026-05-09; v2 2026-05-13 | abs | khớp |
| Nơi đăng | @misc | Comment "33 pages, 7 figures"; không có journal_ref; PDF ghi "Preprint." | API | khớp |
| Volume/issue/trang | — | — | — | không áp dụng |
| DOI/arXiv ID | doi 10.48550/arXiv.2605.08715; eprint 2605.08715; không có primaryclass | DC "findable", version 2; doi.org 302 → abs; primary cs.CL | DC; doi.org; API | khớp; thiếu primaryclass |
| Phiên bản | note: bài dựa trên v2 (2026-05-13) | v1 Sat, 9 May 2026; v2 Wed, 13 May 2026 23:06:48 UTC | abs | khớp |

- Phiên bản: v2 là bản mới nhất và là bản đã đọc.
- Thu hồi / rút bài / đính chính: không thấy (abs, DC; CR `filter=updates:` trả 0; OA is_retracted = false).

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 03-cong-trinh-lien-quan.md:72 | Hỏi một LLM 7B ở mọi prefix, báo động tại lỗi quyết định sớm nhất; nhãn từ lỗi tiêm vào hoặc đồng thuận của nhiều LLM; hệ đa agent (tr. 1, 6–7, 19) | Có, (1)–(3) | L40 (tr. 7): "the auditor is queried at every prefix τ_{0:k} with greedy decoding"; L17 (tr. 1); L66 (tr. 1): "annotated at the step of their decisive error via consensus among multiple LLM judges"; L63, L68 (tr. 5, 19) | khớp: tr. 7 và tr. 1 đúng nguyên văn; tr. 19 có GPT-5.4 làm proposer/verifier | ủng hộ |
| 03:127 (Bảng 1) | Online; Có (7B); lỗi quyết định sớm nhất (lỗi tiêm vào, LLM); đảm bảo: Không; đa agent; 3 framework | Có, (1)–(3); thiếu "3 framework" và "Đảm bảo: Không" | L24 (tr. 7): AutoGen, MetaGPT, Smolagents; L50: "Loại bảo đảm: không thấy trong bài" | khớp: tr. 7 "AutoGen [53], MetaGPT [17], Smolagents [41]"; "conformal" và "guarantee" đều 0 lần trong PDF | ủng hộ |
| 03:108 (ngoài danh sách: câu không trích khóa này nhưng khẳng định ngầm về nó) | "Trong các công trình của bảng, chỉ Dubey và Cho et al. báo số đo thời gian chấm điểm mỗi step", tức AgentForesight không báo | Mục (4) ghi "không có câu gốc kèm trang về thời gian tính trong ghi chú (README §2 ghi 'khoảng 1 s'), nên không dùng". Ghi như vậy là sai: ghi chú có câu gốc kèm trang | L94 (Table 7, tr. 24); L129 (tr. 24): "AgentForesight-7B serves audits locally at 1.03 s/call on a single H200 and 4.73 s/call on the smaller RTX 4500 Ada" | Trái với nguồn: tr. 23 "Wall-clock latency is hard-measured from the eval logs as total elapsed seconds [chia cho tổng số lần gọi]"; Table 7 (tr. 24): 1,03 s/call (H200). Auditor được gọi một lần ở mỗi prefix (tr. 7), nên đây là số đo thời gian chấm điểm mỗi step | ủng hộ một phần / nói quá; thực chất là trái với nguồn (mức Nặng) |

- Đối chiếu khẳng định ngầm ở 03:108 với cả 11 khóa của nhóm:
  - 9 khóa không có số đo thời gian chấm điểm mỗi step, khớp với câu: CURA, PrefixGuard, E-valuator, Doomed, Schirmer, EarlyEval, AgentStop, Fail-Fast, Monitoring Web Agents.
  - StopLoss có proxy trên GPU (tr. 16), khớp với câu.
  - AgentForesight có số đo (tr. 23–24), trái với câu.
- Cột "Chương" (03): khớp. Không có trích dẫn tường thuật.

### Đề xuất sửa

- [Nặng] [bản thảo 03-cong-trinh-lien-quan.md:108]: "trong các công trình của bảng, chỉ Dubey và Cho et al. báo số đo thời gian chấm điểm mỗi step, còn StopLoss báo một proxy trên GPU [@dubey2026, tr. 1; @cho2026, tr. 8; @liang2026stoploss, tr. 16]" → "trong các công trình của bảng, Dubey, Cho et al. và AgentForesight báo số đo thời gian chấm điểm mỗi step (AgentForesight: 1,03 s mỗi lần gọi auditor 7B trên một GPU H200, đo từ log đánh giá), còn StopLoss báo một proxy trên GPU [@dubey2026, tr. 1; @cho2026, tr. 8; @zhang2026agentforesight, tr. 23–24; @liang2026stoploss, tr. 16]" (lý do: tr. 23 "Wall-clock latency is hard-measured from the eval logs"; Table 7, tr. 24; ghi chú L94, L129; README của ghi chú cũng ghi "Khoảng 1 s mỗi lần gọi").
- [Vừa] [citations.md] dòng zhang2026agentforesight: mục (4) "không có câu gốc kèm trang về thời gian tính trong ghi chú … nên không dùng" → "Thời gian tính (chương 03, câu 03:108): 1,03 s mỗi lần gọi trên một H200, 4,73 s trên RTX 4500 Ada, đo wall-clock từ log đánh giá (tr. 23–24; ghi chú L94, L129)", và thêm "Bảng 1: 3 framework AutoGen, MetaGPT, Smolagents (tr. 7); không có đảm bảo báo động giả, FAR chỉ là số đo (phủ định, ghi chú L50; đọc tr. 1–33)" (lý do: ghi chú có câu gốc kèm trang; hai ô Bảng 1 ở 03:127 chưa có trong citations.md).
- [Nhẹ] [refs.bib]: không có primaryclass, note bằng tiếng Việt → thêm `primaryclass = {cs.CL}`; đổi note sang tiếng Anh (`note = {Version 2, 13 May 2026}`) hoặc chuyển thành comment `%` (lý do: API ghi primary_category cs.CL; bản LaTeX là bản Anh).

## Tổng hợp nhóm 2

### 1. Bảng đếm

| Hạng mục | Số |
|---|---|
| Số khóa | 11 |
| Metadata (theo khóa, refs.bib so với nguồn chính thức): khớp / lệch / không tra được | 11 / 0 / 0. Kèm theo: 11/11 mục thiếu `primaryclass`; `pham2026agentstop` thiếu trang 1051–1069; citations.md của `huang2026prefixguard` ghi tiêu đề v1 theo PDF, khác tiêu đề v1 trên trang abs. Trang ACM DL trả 403, đã thay bằng Crossref |
| Phiên bản mới hơn bản đã đọc | 0 (cả 11 khóa đã đọc bản mới nhất) |
| Thu hồi / rút bài / đính chính | 0 (không thấy; tra abs, DataCite, Crossref `updates`, OpenAlex) |
| Vị trí trích trong danh sách: ủng hộ / một phần / không thấy / lệch trang | 56 lượt: 52 / 4 / 0 / 0. Bốn lượt một phần: 03:54 (E-valuator), 03:89 (Fail-Fast), 03:118 (PrefixGuard), 03:121 (Doomed) |
| Ngoài danh sách | 2: 03:108 trái với nguồn ở vế AgentForesight; 03:137 được ủng hộ nhưng thiếu khóa trích dẫn |
| Chỗ thiếu trong citations.md | 16 điều chưa ghi, trên 10 khóa. Ngoài ra có 3 mục ghi sai hoặc cần sửa: sadhuka (4), wang (4), zhang (4) |
| Đối chiếu toàn văn (3 khẳng định mỗi tài liệu): khớp / không tìm thấy / không tra được | 33 lượt: 32 / 1 / 0. Lượt không tìm thấy là vế "không anytime-valid" của 03:54; tr. 1 nói ngược lại |
| Cột "Chương" | 11/11 khớp |
| Trích tường thuật | 1 dạng ("Schirmer et al."), đúng |

### 2. Mọi đề xuất sửa, theo mức

Tổng: 2 Nặng, 13 Vừa, 17 Nhẹ. Số Nhẹ đếm theo các dòng đề xuất ở mục từng khóa (11 dòng refs.bib và 5 dòng khác), cộng 1 đề xuất chung về build. Trong danh sách dưới đây, các dòng refs.bib cùng loại được gộp lại.

**Nặng**

- [Nặng] [bản thảo 03-cong-trinh-lien-quan.md:54] (`sadhuka2025evaluator`): "Đảm bảo này không anytime-valid (đúng ở mọi thời điểm): ngưỡng Ville cho e-process chính xác chỉ được dùng ở baseline [@sadhuka2025evaluator, tr. 5, 7]." → "Đảm bảo này phủ mọi step của run vì đặt trên max của M_t, nhưng chỉ đúng với xác suất ít nhất 1 − δ theo tập hiệu chỉnh, không phải đảm bảo chính xác theo bất đẳng thức Ville: ngưỡng Ville cho e-process chính xác chỉ được dùng ở baseline, vì tỷ số mật độ là ước lượng [@sadhuka2025evaluator, tr. 4–5, 7]." (lý do: tr. 1 "remains valid at every step of an agent's trajectory"; Proposition 1, tr. 4, kiểm soát ∃t ∈ [T]; ghi chú L67, L69).
- [Nặng] [bản thảo 03-cong-trinh-lien-quan.md:108] (`zhang2026agentforesight`): "chỉ Dubey và Cho et al. báo số đo thời gian chấm điểm mỗi step, còn StopLoss báo một proxy trên GPU" → "Dubey, Cho et al. và AgentForesight báo số đo thời gian chấm điểm mỗi step (AgentForesight: 1,03 s mỗi lần gọi auditor 7B trên một GPU H200, đo từ log đánh giá), còn StopLoss báo một proxy trên GPU", thêm khóa [@zhang2026agentforesight, tr. 23–24] (lý do: tr. 23 "Wall-clock latency is hard-measured from the eval logs"; Table 7, tr. 24; ghi chú L94, L129).

**Vừa**

- [Vừa] [bản thảo 03-cong-trinh-lien-quan.md:118] (`huang2026prefixguard`): ô "Số scaffold" = "Theo benchmark" → "17 agent (3–9 mỗi benchmark; v2)" (lý do: v2 tr. 5 "covering 17 distinct agent implementations"; Bảng 7, tr. 17).
- [Vừa] [bản thảo 03-cong-trinh-lien-quan.md:121] (`ruan2026doomed`): "Offline (replay)" → "Online; đánh giá bằng replay teacher-forced", hoặc thêm chú thích chung cho cột "Online hay offline" (lý do: tr. 1 "inference-time early stopping"; tr. 7 "For online use, vLLM provides…"; các dòng khác của Bảng 1 cũng đánh giá trên run đã thu nhưng ghi "Online").
- [Vừa] [bản thảo 03-cong-trinh-lien-quan.md:89] (`wang2026failfast`): "sau khi hiệu chỉnh ngưỡng trên dữ liệu validation" → "sau khi hiệu chỉnh lại ngưỡng (tr. 1 ghi là trên dữ liệu validation; tr. 3 ghi việc hiệu chỉnh và chọn ngưỡng được fit trên dự đoán của evaluation fold, có kiểm lại bằng cross-fit lồng theo instance)", khóa [@wang2026failfast, tr. 1–3, 7] (lý do: tr. 3 "only calibration and threshold selection are fitted on evaluation-fold predictions"; ghi chú L64–70).
- [Vừa] [citations.md] `sadhuka2025evaluator`: mục (4) lặp lại khẳng định cần sửa, ô scaffold Bảng 1 chưa có → sửa (4) theo câu mới của 03:54, ghi tr. 1 và tr. 4; thêm "Bảng 1, ô số scaffold: Không áp dụng (tr. 7; ghi chú L25)" (lý do: như đề xuất Nặng thứ nhất).
- [Vừa] [citations.md] `zhang2026agentforesight`: mục (4) ghi sai rằng ghi chú không có câu gốc về thời gian → "1,03 s mỗi lần gọi trên H200, 4,73 s trên RTX 4500 Ada, đo wall-clock (tr. 23–24; L94, L129)"; thêm "3 framework (tr. 7)" và "không có đảm bảo báo động giả (phủ định, L50)" (lý do: ghi chú L94, L129; 03:127).
- [Vừa] [citations.md] `huang2026prefixguard`: ô scaffold Bảng 1 chưa có → thêm "Bảng 1, ô số scaffold: 17 agent, 3/4/5/9 theo benchmark (v2, tr. 5; Bảng 7, tr. 17)" (lý do: 03:118).
- [Vừa] [citations.md] `ruan2026doomed`: ô scaffold Bảng 1 chưa có → thêm "Bảng 1, ô số scaffold: Không nêu (phủ định, L32; đọc tr. 1–15)"; nếu sửa ô "Online hay offline", ghi thêm tr. 1 và tr. 7 (lý do: 03:121).
- [Vừa] [citations.md] `wang2026failfast`: mục (4) chỉ ghi tr. 1–2, còn thiếu ba khẳng định phủ định → sửa (4), ghi cả tr. 1 và tr. 3; thêm "không có đảm bảo báo động giả (phủ định, L72)", "03:108: chỉ ước tính 0,1–0,6% compute (tr. 4)", "chương 01: không có nhãn step do người gán (phủ định, L86)" (lý do: 03:89, 03:124, 03:108, 01:14).
- [Vừa] [citations.md] `shi2026earlyeval`: chưa ghi hai khẳng định phủ định → thêm "không có đảm bảo báo động giả, ngưỡng cố định trước (tr. 2, 5; phủ định, L67–68)" và "chương 01: không có nhãn bước (phủ định, L80)" (lý do: 03:122, 03:145, 01:14).
- [Vừa] [citations.md] `liang2026stoploss`: chưa ghi vế phủ định ở 01:14 → thêm "chương 01: không có nhãn step do người gán (phủ định, L81; tr. 3)" (lý do: 01:14).
- [Vừa] [citations.md] `pham2026agentstop`: chưa ghi miền hỏi đáp và khẳng định "không có đảm bảo" → thêm "Bảng 1: miền hỏi đáp (SimpleQA, FRAMES) và coding (tr. 4–5); không có đảm bảo báo động giả, ngưỡng chỉ được quét để vẽ đường đánh đổi (tr. 8; phủ định, L63)" (lý do: 03:123).
- [Vừa] [citations.md] `pan2026webagents`: chưa ghi hai khẳng định phủ định → thêm "không có đảm bảo báo động giả; tỷ lệ phát hiện ở mỗi ngân sách FCR là số lớn nhất trên chính tập báo cáo (tr. 7; phủ định, L63–64)" và "03:108: độ trễ của Micro chỉ là mô hình với giá trị minh họa (tr. 21)" (lý do: 03:126, 03:147, 03:108).
- [Vừa] [citations.md] `schirmer2026safety`: chưa ghi điều 03:108 ngầm khẳng định → thêm "03:108: không đo thời gian chạy của monitor hay verifier (phủ định, L134)" (lý do: 03:108).

**Nhẹ**

- [Nhẹ] [refs.bib] cả 11 mục: không có `primaryclass` → thêm cs.AI cho kumar2026cura, huang2026prefixguard, ruan2026doomed, schirmer2026safety, liang2026stoploss, pan2026webagents; cs.LG cho sadhuka2025evaluator, pham2026agentstop; cs.CL cho shi2026earlyeval, zhang2026agentforesight; cs.SE cho wang2026failfast (lý do: primary_category của arXiv API; dòng này gộp 11 dòng [refs.bib] ở mục từng khóa).
- [Nhẹ] [refs.bib] `huang2026prefixguard`, `sadhuka2025evaluator`, `ruan2026doomed`, `schirmer2026safety`, `zhang2026agentforesight`: note bằng tiếng Việt → viết note bằng tiếng Anh hoặc chuyển thành comment `%`; câu cụ thể có ở mục từng khóa (lý do: bản LaTeX là bản Anh, theo decisions #21 và `sn-jnl`; đa số style BibTeX in trường note của @misc).
- [Nhẹ] [refs.bib] `huang2026prefixguard`: chưa ghi cách tìm v1 → ghi v1 vào note bằng tiếng Anh (arXiv:2605.06455v1, tiêu đề v1, 6 tác giả), hoặc tách mục `huang2026prefixguardv1` cho vế v1 ở 03:49; user chọn (lý do: 03:49 trích v1 tr. 21).
- [Nhẹ] [refs.bib] `pham2026agentstop`: thiếu pages, publisher, address → thêm `pages = {1051--1069}`, `publisher = {ACM}`, `address = {New York, NY, USA}` (lý do: CR; OA).
- [Nhẹ] [citations.md] `pham2026agentstop` cột Tài liệu: chưa có trang → thêm "tr. 1051–1069 (theo Crossref)" (lý do: CR; OA).
- [Nhẹ] [citations.md] `huang2026prefixguard` cột Tài liệu: tiêu đề v1 chỉ ghi theo PDF → ghi thêm tiêu đề v1 trên trang abs, "PrefixGuard: From LLM-Agent Traces to Online Failure-Warning Monitors" (lý do: meta `citation_title` của abs v1).
- [Nhẹ] [bản thảo 03-cong-trinh-lien-quan.md:46 và 09-tinh-hop-le.md:77] `kumar2026cura` (tùy chọn): "FPR 0,108 trên 65 run thành công" → "FPR 0,108 trên 65 run thành công (replay trên run thành công của tập hiệu chỉnh)" (lý do: Table 18, tr. 18, "totals reproduce Table 12"; Table 12, tr. 16, "replayed on the calibration successes").
- [Nhẹ] [bản thảo 03-cong-trinh-lien-quan.md:145] `shi2026earlyeval`: "cùng SWE-bench Verified và TerminalBench" → "cùng họ SWE-bench (EarlyEval dùng SWE-bench Verified) và TerminalBench", nếu chưa xác định được phần SWE của CodeTraceBench thuộc Verified (lý do: ghi chú CodeTracer L25; chương 02:52).
- [Nhẹ] [bản thảo 03-cong-trinh-lien-quan.md:137] `wang2026failfast`/`liang2026stoploss`: câu về Fail-Fast và StopLoss chưa có khóa → thêm [@wang2026failfast, tr. 3; @liang2026stoploss, tr. 3, 13] và dòng tương ứng trong citations.md; có thể viết vế StopLoss sát nguồn hơn: mỗi action, gồm reasoning và lệnh, bị cắt còn 700 ký tự (lý do: Fail-Fast tr. 3; StopLoss tr. 13).
- [Nhẹ] [refs.bib] kiểm khi build bản Anh (Task 19): chưa biết style của `sn-jnl` có in `eprint`/`archiveprefix` không → nếu không in, thêm `howpublished = {arXiv:<id>}` cho các mục @misc hoặc dùng style có hỗ trợ eprint (lý do: nếu style bỏ qua eprint, mục @misc sẽ không hiện số arXiv; việc này cần kiểm, chưa xác minh).
