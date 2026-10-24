# Kiểm trích dẫn bản Việt (Task 17, bước 1)

- **Ngày:** 2026-10-24.
- **Công cụ:** skill `academic-research-skills:academic-paper`, mode `citation-check`, agent `citation_compliance_agent`.
- **Đầu vào** (commit `4456cfc`):
  - `manuscript/vi/` (00→11, phụ lục);
  - `manuscript/tables/`;
  - `manuscript/refs.bib`;
  - `manuscript/citations.md`.
- **Báo cáo chi tiết từng tài liệu:** [citation-check/nhom-1.md](citation-check/nhom-1.md) … [nhom-4.md](citation-check/nhom-4.md).
  - Các báo cáo này nhắc tới thư mục `scratchpad/cc-dl-b*`: đó là dữ liệu tải về tạm thời, không lưu trong repo.

## Cách làm

1. **Chỉ mục khóa bằng script.** So khóa `[@…]` trong bài với `refs.bib` và `citations.md`, so cột "Chương", kiểm định dạng DOI.
2. **Bốn subagent context sạch (Claude Opus 5.5),** chia theo nhóm khóa:

   | Nhóm | Số khóa | Nội dung |
   |---|---|---|
   | 1 | 10 | CodeTracer, dữ liệu và nhãn lỗi |
   | 2 | 11 | Monitor online và ngưỡng |
   | 3 | 6 | Nguồn của baseline, phần mềm, dataset |
   | 4 | 12 | Nền tảng thống kê |

   Mỗi subagent làm bốn việc:
   - **So metadata với nguồn chính thức,** lấy dữ liệu thô bằng curl: arXiv API và trang abs; Crossref; DataCite; doi.org; OpenAlex; GitHub API; Hugging Face API; trang kỷ yếu ICLR, NeurIPS, PMLR.
   - **Tra thu hồi, rút bài, đính chính:** trường update của Crossref, `is_retracted` của OpenAlex, thông báo withdrawn của arXiv.
   - **Kiểm từng vị trí trích.** Điều bài viết khẳng định có trong cột "Bài viết nói gì" không, và ghi chú đọc có câu gốc ủng hộ không.
   - **Đối chiếu tối đa 3 khẳng định nặng ký nhất của mỗi tài liệu với toàn văn:** bản HTML hoặc PDF của arXiv, bản quét lưu trong repo.
3. **Claude tự kiểm** những việc nằm ngoài bốn nhóm:
   - tên công trình được nhắc mà chưa có trích dẫn;
   - trích nguyên văn thiếu nguồn hay trang;
   - độ mới của nguồn và tỷ lệ tự trích.

   Claude cũng tự đối chiếu với nguồn cả bốn phát hiện mức Nặng, và câu README của Failure as a Process (mục 3.5).

**Giới hạn:**
- Lượt tra của Claude không thay việc user tra (CLAUDE.md §1). Mọi dòng của `citations.md` vẫn ở trạng thái "chưa xác minh" cho tới bước 3.
- Một số trang chặn truy cập tự động: DBLP, OpenReview, JSTOR, Project Euclid, ACM DL, tandfonline. Trường nào cần các trang này thì được đối chiếu qua nguồn khác, hoặc ghi "không tra được".

## Tóm tắt

| Chỉ số | Số |
|---|---|
| Khóa được trích trong bài | 39 |
| Mục `refs.bib` / dòng `citations.md` | 39 / 39 |
| Khóa trích trong bài nhưng thiếu ở `refs.bib` hay `citations.md` | 0 |
| Mục `refs.bib` không được trích | 0 |
| Tài liệu không tồn tại / bị rút / có đính chính | 0 / 0 / 0 |
| Bản đã đọc cũ hơn bản mới nhất | 0 |
| Vị trí trích đã kiểm (khóa × vị trí) | 180 |
| — ủng hộ | 166 |
| — ủng hộ một phần hoặc nói quá, gồm 2 chỗ trái nguồn ở 03:54, 03:93 | 13 |
| — lệch trang | 1 |
| Câu không có khóa nhưng nói về tài liệu, trái nguồn | 2 (03:96, 03:108) |
| Khẳng định đối chiếu với toàn văn: khớp / không tìm thấy | 86 / 2. Ngoài ra Moustakides Theorem 1 khớp một phần, và 5 tài liệu chỉ được trích tên nên không cần đối chiếu |
| Phát hiện của bốn nhóm: Nặng / Vừa / Nhẹ | 4 / 44 / 70 |
| Phát hiện thêm của Claude | 3 tên chưa có trích dẫn (mục 3.6) |
| Nguồn trong 5 năm gần nhất (2021–2026) | 29/39 (74,4%) |
| Tự trích | Chưa tính được, vì danh sách tác giả chờ Task 18 |

## 1. Chỉ mục và mồ côi

- **Khóa khớp đủ ba phía.** 39 khóa trong bài khớp đủ với 39 mục `refs.bib` và 39 dòng `citations.md`. Không có khóa mồ côi theo chiều nào.
- **Cột "Chương" lệch một chỗ.** `page1954` được trích ở 06:55 ("B2 là CUSUM cổ điển"), nhưng cột "Chương" thiếu 06.
- **Định dạng DOI:** không mục nào có tiền tố URL hay dấu chấm cuối.
- **`holm1979` không có cả DOI lẫn URL.**
  - DOI 10.2307/4615733 mà OpenAlex gán vẫn trả 404 ở doi.org, và Crossref không có bản ghi (kiểm lại ngày 2026-10-24).
  - JSTOR stable 4615733 chặn công cụ, nên user cần mở bằng trình duyệt.

## 2. Phát hiện mức Nặng

Cả bốn phát hiện đều ở chương 03. Claude đã đối chiếu từng phát hiện với bản HTML trên arXiv của tài liệu. Cả bốn chỉ cần sửa câu chữ, không đụng tới kết luận của bài.

| ID | Vị trí | Bản thảo viết | Nguồn viết | Hướng sửa |
|---|---|---|---|---|
| N1 | 03:54, E-valuator | "Đảm bảo này không anytime-valid (đúng ở mọi thời điểm)" | Abstract: "a sequential hypothesis test that remains valid at every step of an agent's trajectory". Proposition 1 (tr. 4) kiểm soát Pr[∃t ∈ [T]: M_t > c_α], với xác suất ≥ 1 − δ theo tập hiệu chỉnh. Ngưỡng Ville chỉ đúng với e-process chính xác; vì tỷ số mật độ là ước lượng, ngưỡng này chỉ dùng ở baseline (tr. 5, 7) | Viết lại: đảm bảo phủ mọi step của run vì đặt trên max của M_t; đảm bảo dạng PAC, không dựa trên bất đẳng thức Ville |
| N2 | 03:93, Dubey | Monitor chuyển sang model khác thì ở mức ngẫu nhiên, "và tóm tắt: 'Ranking transfers to another project's agents and frameworks; the operating point does not.'" | Câu trích nằm ở §5.1 (tr. 5). Nó đứng ngay sau kết quả trên AFTraj-2K, corpus của nhóm khác, "imported with no change to the monitors": AUROC 0,745, nhưng chỉ phát hiện 0,048 ở ngân sách 5%. Kết quả chuyển model (qwen2.5:7b → llama3.1:8b, AUROC 0,527) nằm ở đoạn trước | Tách hai kết quả. Câu trích tóm tắt kết quả chéo framework khi giữ nguyên monitor, không tóm tắt kết quả chuyển model |
| N3 | 03:96, Dubey | "ở thiết lập chéo scaffold, … Dubey fit lại cả readout" | Trên corpus của nhóm khác (AFTraj-2K, ATBench), monitor được giữ nguyên. Hiệu chỉnh lại chỉ được làm theo từng deployment, với phép chuyển là đổi model trên cùng task, tool và injector plan (tr. 2, 5, 12) | Sửa câu kết của mục 3.3. Ở thiết lập chéo framework, Dubey giữ nguyên monitor: thứ hạng chuyển được, điểm vận hành thì không. Câu định vị RQ3 ở dòng 97 vẫn đúng |
| N4 | 03:108, AgentForesight | "chỉ Dubey và Cho et al. báo số đo thời gian chấm điểm mỗi step" | "AgentForesight-7B serves audits locally at 1.03 s/call on a single H200 and 4.73 s/call on the smaller RTX 4500 Ada" (Table 7, tr. 24); "Wall-clock latency is hard-measured from the eval logs" (tr. 23). Ghi chú đọc có câu này (dòng 94, 129), nhưng `citations.md` (4) lại ghi là không có | Thêm AgentForesight vào câu, kèm số đo trên GPU; sửa mục (4) của `citations.md` |

## 3. Phát hiện mức Vừa (44)

### 3.1 Bản thảo nói quá hoặc chưa chính xác

| Vị trí | Vấn đề | Nguồn |
|---|---|---|
| 03:16, Traverse | Câu viết "gán nhãn đúng hoặc sai cho từng step" cho cả ba benchmark, nhưng phần BixBench chỉ có nhãn lỗi đầu tiên | tr. 7; ghi chú dòng 130. Tr. 9 của bài viết ngược lại |
| 03:73, SWE-PRM | "chỉ báo tỷ lệ giải" là nói quá. Bài báo cả tỷ lệ sinh patch, số step và chi phí; điểm cốt lõi là bài không đánh giá theo nhãn step | tr. 6–7 |
| 03:89, Fail-Fast | Bài tự mâu thuẫn về dữ liệu dùng để chọn ngưỡng, còn bản thảo chỉ lấy theo tr. 1 | tr. 1: validation; tr. 3: "only calibration and threshold selection are fitted on evaluation-fold predictions" |
| 03:118, PrefixGuard | Ô "Số scaffold" ghi "Theo benchmark", trong khi bài có số cụ thể | v2 tr. 5: "covering 17 distinct agent implementations" |
| 03:121, Doomed | Ô "Online hay offline" ghi "Offline (replay)". Các dòng khác cũng chỉ được đánh giá trên run đã thu nhưng ghi "Online", và Doomed được thiết kế để dừng run ngay lúc chạy | tr. 1: "inference-time early stopping"; tr. 7 |
| 06:56, B3 | "fit one-class trên run S của cả bốn scaffold như thiết kế của tác giả": câu này dễ được hiểu là việc gộp bốn scaffold cũng thuộc thiết kế của tác giả | tr. 11–12: "need a healthy null per deployment" |
| 08:58, t_commit | "t_commit, mốc ứng với t_lock": phép ánh xạ này lấy từ README của repo, không có trong bài | Xem mục 3.5 |
| 05:91, Lei et al. | Vế "không phải cho một tập hiệu chỉnh cố định" không có trong Remark 3; câu tương ứng nằm ở Angelopoulos & Bates §3.2 | Lei, Remark 3, tr. 4; Angelopoulos & Bates v6, tr. 14 |
| 02:15, Moustakides | Locator "Theorem 1, tr. 1382" quá hẹp. Theorem 1 phát biểu cho hàm φ tổng quát; kết luận "N_P minimizes D̄(N)" ở tr. 1383, nối với D(N) qua Lemma 2–3 | tr. 1381–1383 |
| 02:30, Lei et al. | Lệch trang: vế hạng phân phối đều nằm ở tr. 2–3, không phải tr. 2 | Bản JASA trên trang tác giả |

### 3.2 Locator theo bản khác với bản ghi trong `refs.bib`

| Khóa | Locator trong bài theo bản | `refs.bib` trỏ tới |
|---|---|---|
| `lei2018` | JASA online-first trên trang tác giả (tr. 1–18) | Bản in, tr. 1094–1111 |
| `angelopoulos2023` | arXiv 2107.07511v6 (số mục, công thức, định lý) | Bản Foundations and Trends; chưa kiểm được bản này có cùng cách đánh số không |
| `fan2026agentprocessbench` | arXiv 2603.14465v2 (tr. 1–12) | Bản ACM, tr. 8823–8834 (theo Crossref) |
| `volkhonskiy2017` | PDF tự đánh số 1–22 | Sau khi sửa: PMLR 60:132–153 |

### 3.3 Metadata và bản đã đăng

- **`volkhonskiy2017`:** bài đã đăng ở COPA 2017, PMLR 60:132–153. `refs.bib` thiếu pages, publisher, url, và đang mang DOI của bản preprint.
- **`wu2023scusum`:** bài đã đăng ở AISTATS 2023, PMLR 206:10546–10565, với tiêu đề "Score-based Quickest Change Detection for Unnormalized Models". eq. (8) và Theorem 3 giữ nguyên số hiệu ở bản này.
- **`li2026codetracer`, số tác giả:**
  - `refs.bib` ghi 16 tác giả, khớp metadata arXiv và DataCite, PDF v1 và v2, và khối citation của card.
  - PDF v3, tức bản đã đọc, ghi 17 tác giả: thêm Zizheng Zhan sau Ken Deng.
  - User chọn theo nguồn nào ở bước 3.
- **`holm1979`:** chưa có URL (mục 1).
- **`pham2026agentstop`:** thiếu trang 1051–1069 (Crossref). Mức Nhẹ.

### 3.4 `citations.md` thiếu điều bản thảo khẳng định

Cột "Bài viết nói gì" phải ghi mọi điều bản thảo khẳng định về tài liệu, vì user tra từng dòng dựa vào cột này. Bốn nhóm ghi tổng cộng 33 chỗ thiếu và 5 mục ghi sai, trên 18 khóa.

**Các ô của Bảng 1 và các khẳng định phủ định chưa ghi**, gồm hai loại:
- câu "không có đảm bảo báo động giả";
- ô số scaffold.

Thuộc các khóa: `dubey2026`, `cho2026`, `huang2026prefixguard`, `sadhuka2025evaluator`, `ruan2026doomed`, `shi2026earlyeval`, `wang2026failfast`, `liang2026stoploss`, `pham2026agentstop`, `pan2026webagents`, `zhang2026agentforesight`, `schirmer2026safety`.

**Khẳng định của các chương chưa được ghi:**

| Khóa | Còn thiếu |
|---|---|
| `page1954` | Chương 05 và 06 |
| `moustakides1986` | Ba điều kiện ở 02:17 |
| `lei2018` | Hai câu ở chương 05 |
| `angelopoulos2023` | Vế chia dữ liệu |
| `zhao2026faap` | Định nghĩa ba mốc ở 03:23–25; vế t_commit ở chương 08 |
| `rahman2026traverse` | Lý do "chưa có link công bố" ở 09:26 |
| `dubey2026` | Kênh g có trong code; split 85/15; max qua kênh |

**Mục ghi sai:**

| Khóa | Mục | Lỗi |
|---|---|---|
| `dubey2026` | (4) | Ngữ cảnh của câu trích tr. 5, và trang của ý tiêm lỗi |
| `cho2026` | (6) | Câu ở chương 09 nói về công thức và bảng ánh xạ lệnh, không nói về code |
| `sadhuka2025evaluator` | (4) | Lặp lại khẳng định N1 |
| `zhang2026agentforesight` | (4) | Ghi rằng ghi chú đọc không có câu gốc về thời gian |
| `wang2026failfast` | (4) | Chỉ ghi tr. 1 |

### 3.5 Nguồn ngoài bài không còn truy cập được

Repo nhãn của Failure as a Process, `xz-Sean/cli_trajectory_analysis`, trả 404 ngày 2026-10-24 ở cả API lẫn web, dù tài khoản tác giả vẫn còn. Bài gốc ghi dữ liệu ở repo này (tr. 11). Repo có ở commit `ea0a3af` khi P0 tải về.
- **Câu cần sửa:** câu về licence ở 11:22–23, và câu về README ở PL:220.
- **README vẫn đối chiếu được.** Bản lưu cục bộ của commit đó (`D:/paper_ai_data/faap/ea0a3af/README.md`, dòng 34) ghi nguyên văn: "`t_err` = $t_{err}$ · `t_commit` = $t_{lock}$ (failure lock-in) · `t_surface` = $t_{obs}$ (first observable)." Vì vậy câu "chưa đối chiếu nguyên văn" ở PL:220 nay sửa được.

### 3.6 Tên được nhắc mà chưa có trích dẫn (Claude kiểm)

| Tên trong bài | Số lần nhắc | Vị trí nhắc đầu trong thân bài | Nguồn chính thức đã tra |
|---|---|---|---|
| SWE-bench | 5 | 02:52 | Jimenez et al. "SWE-bench: Can Language Models Resolve Real-World GitHub Issues?", ICLR 2024, tr. 54107–54157 (BibTeX của proceedings.iclr.cc); arXiv 2310.06770v3 |
| TerminalBench, Terminus2 | 8; 24 | 02:52; 04:9 | Merrill et al. (85 tác giả). "Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces", arXiv 2601.11868, chỉ có v1 (2026-01-17). Mục 3.1 của bài mô tả Terminus 2: "a simple scaffold, Terminus 2, which serves as a neutral testbed" |
| SWE-agent, mini-SWE-agent | 44; 29 | 04:9 | Yang et al. "SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering", NeurIPS 2024 (Advances in Neural Information Processing Systems 37), tr. 50528–50652, DOI 10.52202/079017-1601 (Crossref; doi.org phân giải được); arXiv 2405.15793. README của `SWE-agent/mini-swe-agent` đề nghị trích bài này: "please consider citing the SWE-agent paper" |
| OpenHands | 17 | 04:9 | Đã có `wang2025openhands`, nhưng được trích lần đầu ở 06:54 |

- **Phạm vi dùng:** cả ba tài liệu mới chỉ được dùng làm tên benchmark hoặc scaffold. Ghi chú đọc chỉ cần metadata, như với `holm1979` và `clopper1934`.
- **Bài tham khảo cũng trích như vậy:** Traverse trích SWE-bench là Jimenez et al. (2024) và TerminalBench là Merrill et al. (2026) (ghi chú Traverse, dòng 35).

## 4. Phát hiện mức Nhẹ (70), theo loại

### `refs.bib`
- 25 mục arXiv thiếu `primaryclass`. Giá trị lấy từ API arXiv.
- Một số mục `@misc` có trường `note` viết tiếng Việt; các style BibTeX sẽ in trường này ra bản tiếng Anh: `rahman2026traverse`, `zhang2026longrca`, `gandhi2025sweprm`, `huang2026prefixguard`, `sadhuka2025evaluator`, `ruan2026doomed`, `schirmer2026safety`, `zhang2026agentforesight`, `angelopoulos2023`, `wu2023scusum`, `gong2024neuralcusum`, `nebius2024swetraj`, `ruff`.
- `ke2017`: booktitle và volume nên ghi theo BibTeX của NeurIPS.
- `page1954`: number nên là `1--2`.
- `pham2026agentstop` và `fan2026agentprocessbench`: thiếu trang, publisher, address.
- `cho2026`: note nên ghi tên đầy đủ của workshop.
- `huang2026prefixguard`: chưa ghi cách tìm lại v1.

### Bản thảo, đề xuất tùy chọn
- Locator: Lorden "đoạn ngay trước" thay cho "đoạn Remark ngay trước"; Moustakides viết thủ tục ở dạng nhân (tr. 1380); Angelopoulos "§1, Theorem 1"; Volkhonskiy dùng số mục.
- Thêm khóa ở những câu nêu tên tài liệu mà chưa có khóa:
  - 03:83: Neural CUSUM, Volkhonskiy et al.;
  - 03:137: Fail-Fast, StopLoss;
  - 02:66: Traverse.
- 03:145: "cùng SWE-bench Verified" thành "cùng họ SWE-bench", vì CodeTraceBench gồm nhiều biến thể SWE-bench.
- 03:46 và 09:77: FPR 0,108 của CURA đo khi replay trên chính các run thành công của tập hiệu chỉnh.
- 09:47: thêm điều kiện "trong bốn corpus có kênh này".
- 09:24: "các cặp người gán" thay cho "hai người gán".
- PL:117, PL:127–128: tránh để "bài" bị đọc là bài gốc của Cho et al.; "CUSUM trên dãy Bernoulli" thay cho "CUSUM Bernoulli".
- Trích Holm và Clopper–Pearson ở lần nhắc đầu (01:56, 06:121).

### `citations.md`
Ghi thêm căn cứ cho các khẳng định:
- `cho2026`: phạm vi đã tìm cho khẳng định "không công bố code"; nguồn tự lệch đơn vị thời gian replay.
- `nebius2024swetraj`: căn cứ nhận diện dataset (80.036 dòng, Parquet, trường `target`).
- `wang2025openhands`: SHA đầy đủ của commit và URL repo hiện tại.
- `wang2025openhands`: bằng chứng về các cách ghi tên tác giả.
- `ruff`: nhóm luật F, S ở chương 05.
- `gong2024neuralcusum`: nguồn DOI.

## 5. Thu hồi, rút bài, đính chính

Không tài liệu nào bị rút, bị thu hồi, có đính chính hay có expression of concern. Các nguồn đã tra:
- trường `update-to`, `updated-by`, `relation` của Crossref, và bộ lọc `updates`;
- `is_retracted` của OpenAlex;
- thông báo withdrawn trên trang abs của arXiv.

Retraction Watch được tra gián tiếp qua Crossref, vì Crossref đã tích hợp dữ liệu này.

## 6. Độ mới, tự trích, trích nguyên văn

- **Độ mới:** 29/39 nguồn (74,4%) thuộc 2021–2026, riêng năm 2026 có 22 nguồn. Bảy nguồn cũ hơn 10 năm đều là tài liệu nền tảng:
  - nguồn gốc của CUSUM và tính tối ưu của nó: Page, Lorden, Moustakides;
  - hai thủ tục thống kê được gọi theo tên: Holm, Clopper–Pearson;
  - nền tảng của conformal prediction: Papadopoulos et al., Vovk et al.
- **Tự trích:** tính sau khi chốt tác giả ở Task 18.
- **Trích nguyên văn thiếu nguồn hay trang:** chỉ có 02:59, "human-verified step-level annotations".
  - Câu này trích card dataset trên Hugging Face, không trích bài CodeTracer. Câu có trỏ "(mục 6.1)", nơi ghi tên repo và revision.
  - Mức Nhẹ. Nếu tạp chí đòi trích dataset trong danh mục tài liệu, việc này thuộc Task 18–19.

## 7. Việc ở bước 2 và việc để lại

**Bước 2 sửa:**
- mọi phát hiện Nặng và Vừa ở mục 2, 3.1–3.6, trừ các việc liệt kê dưới đây;
- các đề xuất Nhẹ về locator và về khóa thiếu;
- `primaryclass`, `number`, trang và publisher trong `refs.bib`;
- các bổ sung cho `citations.md`.

**Để user quyết ở bước 3:**
- Danh sách tác giả của `li2026codetracer`: 16 hay 17 người.
- URL JSTOR của `holm1979` (mở bằng trình duyệt), và số issue nếu trang có ghi.
- Cách tách họ "Cardenoso Fernandez" (`cho2026`); cách ghi "Tran, Hoang H." và "Shao, Yanjun" (`wang2025openhands`).
- Ba trích dẫn mới ở mục 3.6. Nếu user không muốn thêm, gỡ ra không ảnh hưởng gì khác.

**Để task sau:**
- **Task 18:**
  - khai báo dataset `nebius/SWE-agent-trajectories` ở chương 11 (CC BY 4.0; README yêu cầu tôn trọng giấy phép của từng repo gốc);
  - trích dataset CodeTraceBench trong danh mục tài liệu, nếu tạp chí đòi.
- **Task 19:**
  - dịch hoặc chuyển thành comment các trường `note` viết tiếng Việt;
  - kiểm style `.bst` của `sn-jnl` có in `eprint`, `archiveprefix` không; nếu không, thêm `howpublished = {arXiv:<id>}`;
  - quyết có tách mục riêng cho PrefixGuard v1 hay không.

## Kết quả xử lý (bước 2)

Mọi sửa nằm trong commit "docs(manuscript): sửa trích dẫn theo báo cáo kiểm (Task 17, bước 2)". Sau khi sửa:
- `check_numbers.py` báo lỗi 0 trên 39 tệp, 221 claim, citation chưa xác minh 42;
- grep C6 chỉ thấy "lỗi đầu tiên" (thuật ngữ) và "chứng minh" (nghĩa toán học);
- review 3 vòng ghi ở `manuscript/review-log.md`, mục "Kiểm trích dẫn".

| Phát hiện | Kết quả | Chỗ sửa |
|---|---|---|
| N1, E-valuator | Đã sửa | 03:54 viết lại thành hai câu; `citations.md` (4), (5) |
| N2, N3, Dubey | Đã sửa | 03:93 tách hai kết quả; 03:94 ghi rõ là suy luận; câu kết 3.3 ở 03:96; `citations.md` (4), thêm (7)–(9) |
| N4, AgentForesight | Đã sửa | 03:108; `citations.md` (4), (5) |
| 03:16, Traverse | Đã sửa | Nhãn từng step chỉ ở hai phần đầu; `citations.md` (1), thêm (10)–(12) |
| 03:73, SWE-PRM | Đã sửa | 03:73; `citations.md` (2) |
| 03:89, Fail-Fast | Đã sửa | 03:89 ghi cả tr. 1 và tr. 3; `citations.md` (4), thêm (6) |
| 03:118, PrefixGuard | Đã sửa | Ô thành "17 agent (v2)"; `citations.md` (5) |
| 03:121, Doomed | Đã sửa | Ô thành "Online", và 03:107 thêm định nghĩa cột; `citations.md` (4) |
| 06:56, B3 | Đã sửa | Tách "fit one-class như tác giả" khỏi "gộp bốn scaffold", kèm tr. 11–12 |
| 08:58, t_commit | Đã sửa | Ghi phép ánh xạ là của README, kèm trỏ phụ lục E; `citations.md` (3) |
| PL:220 và 11:22–23, repo Failure as a Process | Đã sửa | PL:220 dẫn README ở commit `ea0a3af`; chương 11 ghi repo trả 404 ngày 2026-10-24 và ngày kiểm licence; `citations.md` (6), (7) |
| 05:91, Lei et al. | Đã sửa | Thêm `[@angelopoulos2023, §3.2]`; `citations.md` thêm mục cho chương 05 ở cả hai dòng |
| 02:15, Moustakides | Đã sửa | Locator "Lemma 2–3 và Theorem 1, tr. 1381–1383"; 02:13 tách câu dạng nhân; `citations.md` (2), (3), thêm (4), (5) |
| 02:30, Lei et al., lệch trang | Đã sửa | 02:27, 02:30, 02:32 dùng số mục (§2, §2.2); `refs.bib` (comment) và `citations.md` |
| Locator theo bản khác | Đã sửa | `angelopoulos2023` thêm note trong `refs.bib`; `fan2026agentprocessbench` ghi trong comment và cột "Tài liệu"; `volkhonskiy2017` giữ "tr." (PDF trên PMLR đánh số 1–22) và ghi rõ |
| `volkhonskiy2017`, `wu2023scusum` | Đã sửa | Chuyển sang bản đăng ở PMLR 60 và PMLR 206 |
| `pham2026agentstop`, `fan2026agentprocessbench` | Đã sửa | Thêm trang, publisher, address |
| `ke2017`, `page1954`, `cho2026` | Đã sửa | booktitle và volume; `number = {1--2}`; note ghi tên workshop đầy đủ |
| `primaryclass` | Đã sửa | 24 mục arXiv, cộng mục `wu2023scusum` viết lại |
| `citations.md` thiếu hay sai | Đã sửa | 32 dòng (mục 3.4 và các đề xuất Nhẹ về căn cứ) |
| `page1954`, cột "Chương" | Đã sửa | Thêm 06; thêm mục cho chương 05 và 06 |
| Tên chưa có trích dẫn (mục 3.6) | Đã sửa, chờ user duyệt ở bước 3 | Thêm `jimenez2024swebench`, `merrill2026terminalbench` (02:52, 04:9) và `yang2024sweagent` (04:9); trích thêm `wang2025openhands` ở 04:9 |
| Khóa thiếu ở câu nêu tên | Đã sửa | 02:66 (Traverse); 03:83 (Neural CUSUM, Volkhonskiy et al.); 03:137 (Fail-Fast, StopLoss); 06:121 (Clopper–Pearson) |
| Locator và câu chữ, mức Nhẹ | Đã sửa | 02:15 Lorden "đoạn ngay trước"; 02:31 "§1, Theorem 1"; 03:18 thêm tr. 14; 04:18 thêm tr. 6, 11; 03:46 FPR của CURA đo trên tập hiệu chỉnh; 03:145 "họ SWE-bench"; 09:24 "các cặp người gán"; 09:47 "trong bốn corpus có kênh này"; PL:117, PL:127–128 |
| `holm1979`, URL | Chờ user | JSTOR chặn công cụ. `citations.md` ghi URL ứng viên `https://www.jstor.org/stable/4615733` để user mở; `refs.bib` chưa thêm |
| `li2026codetracer`, 16 hay 17 tác giả | Chờ user | Bước 3 |
| Cách ghi tên ở `cho2026`, `wang2025openhands` | Chờ user | `citations.md` ghi đủ các cách ghi của từng nguồn |
| Không làm | Ghi nhận | 02:22 (Neural CUSUM, abstract và tr. 11); trích Holm ở 01:56; `address` của `vovk2005`; `isbn` của mục ACM |
| Để Task 18, Task 19 | Ghi nhận | Mục 7 |
