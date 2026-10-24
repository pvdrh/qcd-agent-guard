# Kiểm trích dẫn — nhóm 3

- **Ngày kiểm:** 2026-10-24.
- **Phạm vi:** 6 khóa `dubey2026`, `cho2026`, `wang2025openhands`, `nebius2024swetraj`, `ruff`, `ke2017`.
  - 26 vị trí có khóa trong `manuscript/vi/`. Grep lại cho đúng danh sách được giao; không có vị trí nào trong `manuscript/tables/`.
  - Thêm 6 câu liền kề không có khóa nhưng nói về cùng tài liệu: 03:96, 06:48, 06:57, 06:63, PL:124, PL:128.
- **Cách tra:**
  - Dữ liệu thô lấy bằng curl, lưu ở `C:/Users/duydz/AppData/Local/Temp/claude/e--paper-ai/62a6c335-8b30-4dc9-94c5-dbeb0fbec27f/scratchpad/cc-dl-b3/`.
  - Đọc bằng grep và `python -I`; text PDF tách theo trang bằng PyMuPDF.
  - "tr. N" là số thứ tự trang trong file PDF, cùng quy ước với ghi chú đọc.
- **Nguồn đã tra:** export.arxiv.org (API), arxiv.org (abs, HTML, PDF), api.datacite.org, doi.org, api.crossref.org, api.openalex.org, api2.openreview.net, api.github.com, raw.githubusercontent.com (chỉ README), API của huggingface.co, proceedings.neurips.cc, proceedings.iclr.cc.
- **Không tra được:**
  - dblp.org trả trang chống bot "Making sure you're not a bot!" (HTTP 202).
  - Hồ sơ OpenReview yêu cầu challenge (HTTP 403).
- Không đọc nội dung code của repo ngoài; chỉ đọc metadata của commit và tệp.

## `dubey2026`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Dubey, Sunny | Sunny Dubey (1 tác giả). DataCite ghi "Dubey, Sunny" | export.arxiv.org/api/query?id_list=2608.02464; arxiv.org/abs/2608.02464; api.datacite.org/dois/10.48550/arXiv.2608.02464 | khớp |
| Tiêu đề | Real-Time Detection and Repair of {LLM} Agent Failures | Real-Time Detection and Repair of LLM Agent Failures | arXiv API; DataCite | khớp |
| Năm | 2026 | v1 nộp 2026-08-03T16:34:46Z; DataCite publicationYear 2026 | arXiv API; DataCite | khớp |
| Nơi đăng | @misc, arXiv; không ghi venue | Preprint arXiv, primary cs.AI (kèm cs.LG, cs.SE). Không có journal_ref. OpenReview không có bản ghi trùng tiêu đề | arXiv API; trang abs; api2.openreview.net/notes/search | khớp |
| Volume/issue/trang | — | Không áp dụng. Comment ghi "16 pages, 5 figures"; PDF v1 có 16 trang | arXiv API; PDF v1 | khớp (không áp dụng) |
| DOI/arXiv ID/URL | doi 10.48550/arXiv.2608.02464; eprint 2608.02464; archiveprefix arXiv; không có primaryclass | DataCite: state findable. doi.org trả 302 tới https://arxiv.org/abs/2608.02464 | DataCite; doi.org | khớp (thiếu primaryclass, xem Đề xuất sửa) |
| Phiên bản/revision | Không ghi. citations.md: đã đọc v1; code ở commit `d756e2d` | arXiv chỉ có v1 (2026-08-03). Commit d756e2d509f7e01967aee43b713112ef29eb89ba tồn tại, ngày 2026-08-03T16:07:19Z, thông điệp "Name the README's video link…". Đây là commit cuối trước giờ nộp arXiv; commits?until=2026-08-03T16:34:46Z trả nó đầu tiên. HEAD hiện tại là 1b3e07f (2026-09-03) | arxiv.org/abs; api.github.com/repos/sunnydubey1111/agent-trajectory-sentinel/commits/d756e2d và …/commits?until=… | khớp |

- **Phiên bản:**
  - Bản đã đọc là v1, cũng là bản mới nhất (chỉ có v1, kiểm 2026-10-24).
  - Repo có thêm commit sau mốc ghim; điều này không đổi nội dung bài báo được trích.
  - Bên lề, bản thảo không nói về điểm này: GitHub API ghi giấy phép repo là Apache-2.0, còn bài ghi "the MIT licence on the repository" (tr. 13).
- **Thu hồi / rút bài / đính chính:** không thấy.
  - Trang abs không có thông báo withdrawn.
  - DOI do DataCite cấp, nên Crossref không có bản ghi; query.bibliographic cũng không trả bản ghi trùng.
  - OpenAlex W7172426896 có is_retracted = false.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 03:74 | Fit monitor trên episode khỏe; điểm thay đổi do bộ tiêm lỗi tạo ra; ngưỡng là phân vị của điểm max trên episode khỏe; agent dùng tool (tr. 2–4, 12) | Có: (2) tr. 3; (3) tr. 4; (4) tiêm lỗi "tr. 3, 5", agent dùng tool "tr. 2, 12". Trang của ý tiêm lỗi lệch: tr. 3 chỉ định nghĩa onset | `2608.02464-dubey.md` dòng 19, tr. 3: "From healthy episodes only we want a causal score"; dòng 28, tr. 6: "verified injection onset"; dòng 46–48, tr. 4 (công thức 6); dòng 21, tr. 12 | PDF v1 khớp. Tr. 2: "one-class [4] – fit on healthy episodes only, no failure labels" và "ground-truth onsets (failure injector…)". Tr. 4: công thức (6). Tr. 2: "770 use real tools". Tr. 12: "Mock-tool and research-loop tasks" | ủng hộ |
| 03:93 | Monitor chuyển sang model khác mà không hiệu chỉnh lại thì ở mức ngẫu nhiên, "và tóm tắt": "Ranking transfers to another project’s agents and frameworks; the operating point does not." (tr. 5) | Có (4), nhưng ghép hai ý giống bản thảo | Dòng 136, tr. 5: "monitors do not transfer across deployments without recalibration … sits at chance (AUROC 0.527…)". Dòng 134: "Riêng trên AFTraj-2K, thứ hạng điểm chuyển được còn điểm vận hành thì không". Dòng 138: câu trích | Câu trích khớp nguyên văn (PDF tr. 5 và HTML v1). Câu này nằm ở §5.1 "External corpora", ngay sau kết quả AFTraj-2K "imported with no change to the monitors … AUROC 0.745 … detects only 0.048". Kết quả chuyển model nằm ở đoạn trước ("Two structural findings") | ủng hộ một phần / nói quá. Câu trích tóm tắt kết quả AFTraj-2K, ở đó thứ hạng chuyển được. Nó không tóm tắt kết quả chuyển model: ở đó thứ hạng cũng không chuyển được (AUROC 0,527) |
| 03:94 | Hiệu chỉnh lại ở bài gồm cả fit lại readout, vì tác giả viết rằng readout fit dạng đóng làm việc hiệu chỉnh lại theo cấu hình triển khai có chi phí chấp nhận được (tr. 2) | Một phần: (4) có câu tr. 2; suy luận "gồm cả fit lại readout" chưa ghi | Dòng 140, tr. 2: "whose readout fits in closed form, which is what makes the per-deployment recalibration … affordable at all". Dòng 133 ghi đây là "Suy luận của Claude" | PDF tr. 2 khớp nguyên văn. Hai câu sau cũng ủng hộ cách hiểu này: tr. 5 "the same target recalibrated on itself reaches 0.885"; tr. 10 "carrying the calibration they were deployed with, and not refit on this data" | ủng hộ một phần: suy luận hợp lý, nhưng bài không mô tả từng bước hiệu chỉnh lại |
| 03:96 (câu liền sau, không có khóa) | "ở thiết lập chéo scaffold, EarlyEval không hiệu chỉnh lại, còn Dubey fit lại cả readout" | Không | Dòng 131–134: thí nghiệm chuyển của bài là đổi model; trên AFTraj-2K chỉ thứ hạng chuyển được. Không dòng nào nói Dubey fit lại ở thiết lập chéo framework | PDF tr. 5: AFTraj-2K "imported with no change to the monitors"; chuyển model làm "over a matched task, tool and injector plan". Tr. 12: "(1) No cross-deployment transfer." Không thấy thí nghiệm chéo framework nào có fit lại | không thấy trong ghi chú. Ở thiết lập chéo framework duy nhất của bài (AFTraj-2K, ATBench), monitor được giữ nguyên, nên câu này trái nguồn |
| 03:108 | Dubey báo số đo thời gian chấm điểm mỗi step (tr. 1) | Có (4), "(tr. 1)" | Dòng 92 và 146, tr. 1: "The monitor scores a step in ∼200 µs" | PDF tr. 1 khớp | ủng hộ. Vế "chỉ Dubey và Cho et al." là khẳng định phủ định về các công trình khác, nằm ngoài nhóm này |
| 03:128 (Bảng 1) | Online; không gọi LLM lúc chạy; nhãn đích là điểm thay đổi do tiêm lỗi; đảm bảo báo động giả: "Không; phân vị"; agent dùng tool; 3 framework | Một phần. Có: tiêm lỗi, agent dùng tool, 3 framework. Thiếu: online, không gọi LLM lúc chạy, không có đảm bảo (ngưỡng phân vị) | Dòng 15: online. Dòng 45: không gọi LLM; judge chỉ là lớp leo thang (tr. 3). Dòng 52: không thấy bảo đảm hữu hạn mẫu hay conformal; đây là phủ định, phạm vi đọc tr. 1–16 ghi ở dòng 10. Dòng 23: 3 framework (tr. 2) | PDF khớp. Tr. 2: "across bespoke, LangGraph and AutoGen loops". Tr. 3: "we use one as an escalation layer rather than a default" | ủng hộ; thiếu trong citations.md |
| 06:48 (Bảng 4, không có khóa) | B3 dùng "Max qua kênh của CUSUM trên echo state network (ESN)"; dữ liệu train "Chỉ run S" | Không ghi cho chương 06 | Dòng 41–43, tr. 3–4 (công thức 2–6) | PDF tr. 4 khớp: "each channel is accumulated separately and the alarm reads the loudest", và công thức (6) | ủng hộ; thiếu trong citations.md |
| 06:56 | Monitor online, có code công bố; dùng code gốc ở commit `d756e2d`; fit one-class trên run S "của cả bốn scaffold như thiết kế của tác giả"; kênh e+m hoặc e+m+x | Có (1), (2); e+m và e+m+x ở (6) | Dòng 153: repo đúng là code của bài (tr. 13). `2026-10-21-dubey-b3/notes.md` dòng 7: commit, cây làm việc sạch. Dòng 41: one-class. Dòng 36 và 158: kênh x là v3 | GitHub API: commit d756e2d509f7… tồn tại. PDF tr. 13 và comment arXiv có link repo. PDF tr. 12: "The healthy null must be collected under the exact serving distribution" | ủng hộ một phần. Fit one-class trên run khỏe là thiết kế của tác giả. Gộp bốn scaffold là lựa chọn của đề tài, khác yêu cầu của tác giả là null theo từng deployment |
| 06:57 (câu liền sau, không có khóa) | Kênh g "có trong code nhưng không thuộc không gian tune"; chương 09 dòng 48 lặp lại ý này | Không | `2026-10-21-dubey-b3/notes.md` dòng 13: `episode_from_trace(…, extended=False, grounding=False)` ở commit d756e2d. `2608.02464-dubey.md` dòng 182–183 | Không đối chiếu code (ngoài phạm vi). PDF tr. 4, Table 1 có v4 (+g) | ủng hộ (theo ghi chú code); thiếu trong citations.md |
| 06:58 | Ngưỡng gốc là phân vị 1 − β của điểm max trên các episode khỏe (tr. 4) | Có (3) | Dòng 46–48, tr. 4: "θ = Q_{1−β}({max_t s_t : healthy val episodes})" | PDF tr. 4 khớp: công thức (6), "with β the false-alarm budget" | ủng hộ |
| 09:46 | Telemetry đầy đủ gồm token-surprisal, log latency và kênh g; B3 thiếu cả ba (tr. 4) | Có (5) | Dòng 32–37 (Table 1, tr. 4); dòng 176 | PDF tr. 4, Table 1 khớp: "ut: 4 token-surprisal aggregates; mt: action one-hot, log latency, outlen, error" và "v4 (+g) 60 9 content-grounding dims" | ủng hộ |
| 09:47 | Bỏ token-surprisal không đổi AUROC (+0,000); latency bị loại khỏi cấu hình phát hành; kênh g nâng tỷ lệ phát hiện lỗi nội dung, gộp các corpus, từ 0,28 lên 0,59 (tr. 1, 5, 12) | Có (5) | Dòng 93 (tr. 5); dòng 107 (tr. 12); dòng 81 (tr. 1) | Khớp ở PDF và HTML v1. Tr. 5: "Ablating the token-surprisal channel inside four corpora that carry it moves the ESN by AUROC +0.000". Tr. 12: "…excluded from the shipped configuration". Tr. 1: "from 0.28 to 0.59 pooled content detection" | ủng hộ. Bản thảo bỏ điều kiện "trong bốn corpus có kênh này" |
| PL:121 | B3 chạy code `agent-trajectory-sentinel` ở commit `d756e2d` | Có (6) | `2026-10-21-dubey-b3/notes.md` dòng 7 | GitHub API: commit tồn tại. Bảng A20 ghi SHA đầy đủ, trùng | ủng hộ |
| PL:123 | Kênh e là embedding hash 32 chiều; kênh m gồm one-hot hành động, log latency, độ dài output, cờ lỗi; kênh x thêm 8 chiều hành vi dẫn xuất (tr. 4) | Có (6) | Dòng 32–36 (Table 1, tr. 4) | PDF tr. 4, Table 1 khớp: "et: 32-dim hash embedding"; "v3 (+x) 51 8 derived behavior dims" | ủng hộ |
| PL:124 (câu liền sau, không có khóa) | "giữ split nội bộ 85/15 của tác giả"; thống kê là max qua các kênh của điểm CUSUM từng step | Không | `2026-10-21-p2-design/research-notes.md` dòng 32 [CODE]: "Bên trong có split 85/15 với seed cố định". `2608.02464-dubey.md` dòng 157: max qua kênh, công thức 6 | Split 85/15 không đối chiếu được (code, ngoài phạm vi). Max qua kênh khớp PDF tr. 4 | ủng hộ (theo ghi chú); thiếu trong citations.md |
| PL:125 | B3 thiếu token-surprisal, log latency và kênh g (tr. 4) | Có (6) | Dòng 176 | Như 09:46, khớp | ủng hộ |

**Đối chiếu toàn văn**, 3 khẳng định nặng ký nhất, cả ba khớp nguyên văn với PDF v1 và HTML v1:

- câu trích "Ranking transfers…" ở tr. 5 (ngữ cảnh thì lệch, xem dòng 03:93);
- "+0.000" ở tr. 5;
- "from 0.28 to 0.59" ở tr. 1.

**Dạng trích tường thuật:** "Dubey" khớp với tác giả duy nhất trong refs.bib; bản thảo không ghi năm.

### Đề xuất sửa

- [Nặng] [bản thảo 03-cong-trinh-lien-quan.md:93]: "Dubey báo rằng monitor chuyển sang model khác mà không hiệu chỉnh lại thì ở mức ngẫu nhiên, và tóm tắt: "Ranking transfers to another project’s agents and frameworks; the operating point does not." [@dubey2026, tr. 5]." → "Dubey báo rằng monitor chuyển sang model khác mà không hiệu chỉnh lại thì ở mức ngẫu nhiên (AUROC 0,527) [@dubey2026, tr. 5]; còn khi chạy giữ nguyên monitor trên corpus AFTraj-2K của nhóm khác, tác giả viết: "Ranking transfers to another project’s agents and frameworks; the operating point does not." [@dubey2026, tr. 5]." (Lý do: câu trích nằm ở §5.1, tr. 5, ngay sau kết quả AFTraj-2K "imported with no change to the monitors". Khi chuyển model thì chính thứ hạng cũng không chuyển được, nên cụm "và tóm tắt" khiến câu trích trái với kết quả đứng ngay trước nó.)
- [Nặng] [bản thảo 03-cong-trinh-lien-quan.md:96]: "ở thiết lập chéo scaffold, EarlyEval không hiệu chỉnh lại, còn Dubey fit lại cả readout." → "ở thiết lập chéo scaffold, EarlyEval không hiệu chỉnh lại; Dubey chạy giữ nguyên monitor trên corpus của nhóm khác (AFTraj-2K, ATBench) [@dubey2026, tr. 5–6], còn hiệu chỉnh lại, gồm cả fit lại readout, được làm theo từng deployment, với thí nghiệm chuyển là đổi model trên cùng task, tool và injector plan [@dubey2026, tr. 2, 5]." (Lý do: PDF tr. 5 ghi AFTraj-2K "imported with no change to the monitors", và phép chuyển model làm "over a matched task, tool and injector plan"; abstract trên arXiv ghi "Ranking transfers with no retraining to two corpora from other groups"; không thấy thí nghiệm chéo framework nào có fit lại; câu định vị RQ3 ở dòng 97 vẫn đúng sau khi sửa.)
- [Vừa] [bản thảo 06-thiet-ke-thuc-nghiem.md:56]: "fit one-class trên run S của cả bốn scaffold như thiết kế của tác giả" → "fit one-class trên run S như thiết kế của tác giả, nhưng gộp cả bốn scaffold, trong khi tác giả yêu cầu null khỏe thu theo từng deployment [@dubey2026, tr. 12] (mục 9.2)". (Lý do: tr. 12 ghi "The healthy null must be collected under the exact serving distribution", tr. 11 ghi "need a healthy null per deployment"; câu hiện tại có thể bị đọc thành việc gộp bốn scaffold cũng là thiết kế của tác giả; dòng 09:49 đã nêu việc fit gộp là một giới hạn.)
- [Vừa] [citations.md, dòng `dubey2026`, mục (4)]: "chuyển model không hiệu chỉnh lại thì ở mức ngẫu nhiên, câu "Ranking transfers…" (tr. 5); readout fit dạng đóng làm hiệu chỉnh lại theo deployment có chi phí chấp nhận được (tr. 2)" → "chuyển model không hiệu chỉnh lại thì ở mức ngẫu nhiên, AUROC 0,527 (tr. 5, 12); câu "Ranking transfers to another project’s agents and frameworks; the operating point does not." thuộc §5.1, nói về AFTraj-2K chạy giữ nguyên monitor (tr. 5); readout fit dạng đóng làm hiệu chỉnh lại theo deployment có chi phí chấp nhận được (tr. 2); hiệu chỉnh lại gồm cả fit lại readout là suy luận từ tr. 2, "recalibrated on itself" (tr. 5) và "not refit on this data" (tr. 10); bài không mô tả từng bước." (Căn cứ: ghi chú dòng 133–134; PDF tr. 2, 5, 10.)
- [Vừa] [citations.md, dòng `dubey2026`, mục (4)]: "điểm thay đổi do bộ tiêm lỗi (tr. 3, 5)" → "điểm thay đổi do bộ tiêm lỗi (tr. 2, 5–6; tr. 3 chỉ định nghĩa onset τ)". (Lệch trang: trong PDF, "failure injector" ở tr. 2 và tr. 5, "verified injection onset" ở tr. 6; tr. 3 không có từ "inject".)
- [Vừa] [citations.md, dòng `dubey2026`, mục (4)]: "Bảng 1: 3 framework." → "Bảng 1: online, nhân quả theo bước (tr. 3); không gọi LLM lúc chạy, LLM judge chỉ là lớp leo thang (tr. 3); không có đảm bảo báo động giả, ngưỡng là phân vị (tr. 4), là khẳng định phủ định căn cứ lượt đọc toàn văn tr. 1–16; 3 framework (tr. 2)." (Ghi chú dòng 15, 45, 52, 23. Cách ghi này giống phần Bảng 1 của dòng `li2026codetracer`.)
- [Vừa] [citations.md, dòng `dubey2026`]: chưa có → thêm "(8) Chương 06 (Bảng 4) và phụ lục B.1: thống kê của B3 là max qua kênh của CUSUM trên ESN (công thức 4–6, tr. 3–4). (9) Chương 06 dòng 57 và chương 09 dòng 48: kênh g có trong code ở commit `d756e2d` (tham số `grounding` của `episode_from_trace`, `docs/2026-10-21-dubey-b3/notes.md` dòng 13), theo code. (10) Phụ lục B.1: split nội bộ 85/15 của tác giả, theo code (`research-notes.md` dòng 32).", và thêm `docs/2026-10-21-p2-design/research-notes.md` §1 vào cột "Ghi chú đọc". (Lý do: các câu này nói về tài liệu nhưng chưa có trong cột "Bài viết nói gì".)
- [Nhẹ] [bản thảo 03-cong-trinh-lien-quan.md:94]: "Hiệu chỉnh lại ở bài đó gồm cả fit lại readout, vì tác giả viết rằng…" → "Hiệu chỉnh lại ở bài đó nhiều khả năng gồm cả fit lại readout: tác giả viết rằng … [@dubey2026, tr. 2], và gọi monitor giữ nguyên hiệu chỉnh cũ là "not refit" [@dubey2026, tr. 10]; bài không mô tả từng bước." (Lý do: bài không định nghĩa thủ tục hiệu chỉnh lại; ghi chú dòng 133 ghi đây là suy luận.)
- [Nhẹ] [bản thảo 09-tinh-hop-le.md:47]: "bỏ token-surprisal không đổi AUROC (+0,000)" → "bỏ token-surprisal trong bốn corpus có kênh này không đổi AUROC (+0,000)". (PDF tr. 5: "inside four corpora that carry it".)
- [Nhẹ] [bản thảo 03-cong-trinh-lien-quan.md:81]: "…StopLoss và Dubey đặt ngưỡng trên giá trị lớn nhất của điểm qua cả run thành công…" (không có khóa) → "…StopLoss và Dubey [@dubey2026, tr. 4] đặt ngưỡng…". (Tùy chọn. Câu đúng với công thức (6), tr. 4.)
- [Nhẹ] [refs.bib `dubey2026`]: chưa có `primaryclass` → thêm `primaryclass = {cs.AI}`. (arXiv API ghi primary_category cs.AI; cách ghi giống mục `li2026codetracer`.)

## `cho2026`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Cho, Seonglae; Cardenoso Fernandez, Franklin; Mohammed, Umar; Wu, Zekun; Da Costa, Kleyton; Wicaksono, Ilham; Koshiyama, Adriano | 7 tác giả, cùng thứ tự: Seonglae Cho, Franklin Cardenoso Fernandez, Umar Mohammed, Zekun Wu, Kleyton Da Costa, Ilham Wicaksono, Adriano Koshiyama (arXiv, PDF tr. 1, BibTeX OpenReview). DataCite tách thành "Fernandez, Franklin Cardenoso" | arXiv API; trang abs; DataCite; api2.openreview.net (note 1cprFkvFT0) | khớp thứ tự và chính tả. Cách tách họ của tác giả thứ hai chưa có nguồn xác nhận: DataCite tách tự động; hồ sơ OpenReview đòi challenge nên không tra được |
| Tiêu đề | Automata from Agent Traces: Failure and Next-Step Prediction | Trùng | arXiv API; DataCite; OpenReview | khớp |
| Năm | 2026 | v1 nộp 2026-08-24T17:58:01Z; workshop năm 2026 | arXiv API; OpenReview | khớp |
| Nơi đăng | note = "Second Workshop on Agents in the Wild (AIWILD) at ICML 2026, theo chân trang 1 của PDF" | Chân trang tr. 1: "Published at the Second Workshop on Agents in the Wild: Safety, Security, and Beyond (AIWILD) at ICML 2026." OpenReview 1cprFkvFT0: venue "ICML 2026 AIWILD", booktitle "Second Workshop on Agents in the Wild: Safety, Security, and Beyond", track "Regular Paper (9 pages)". arXiv không có journal_ref, không có comment | PDF v1; api2.openreview.net; arXiv API | lệch nhẹ: refs.bib thiếu phụ đề "Safety, Security, and Beyond" |
| Volume/issue/trang | — | Không áp dụng. PDF arXiv v1 có 36 trang; bản workshop trên OpenReview là "Regular Paper (9 pages)" | PDF v1; OpenReview | khớp (không áp dụng). Các trang bài viết trích (tr. 8, 9, 36) chỉ có nghĩa với arXiv v1 |
| DOI/arXiv ID/URL | doi 10.48550/arXiv.2608.23670; eprint 2608.23670; không có primaryclass | DataCite: findable. doi.org trả 302 tới https://arxiv.org/abs/2608.23670. Primary cs.AI (kèm cs.CL, cs.LG) | DataCite; doi.org; arXiv API | khớp (thiếu primaryclass) |
| Phiên bản/revision | Không ghi. citations.md: đã đọc v1 | arXiv chỉ có v1 (2026-08-24). Bản camera-ready của workshop trên OpenReview sửa lần cuối 2026-07-05 | trang abs; OpenReview (mdate) | khớp |

- **Phiên bản:**
  - Bản đã đọc là v1, cũng là bản duy nhất trên arXiv (kiểm 2026-10-24).
  - Bản workshop (9 trang) khác bản arXiv (36 trang). Bài viết trích các trang của phụ lục (tr. 36), nên nên giữ arXiv v1 làm bản được trích.
- **Thu hồi / rút bài / đính chính:** không thấy.
  - Trang abs không có thông báo withdrawn.
  - Crossref không có bản ghi (DOI do DataCite cấp).
  - OpenAlex W7204266910 có is_retracted = false.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 03:75 | Dựng máy trạng thái hữu hạn từ trace; dừng run bằng luật cycle rate; đích là kết cục run (tr. 4–5, 8) | Có (5): FSM tr. 4; cycle rate tr. 8; kết cục run tr. 5 | `2608.23670-cho-automata.md`: dòng 28–30 (Theorem 3, tr. 4); dòng 38, tr. 8: "two rules, cycle-rate >0.778 and a minimum unique-state count with warm-up"; dòng 60, tr. 5 | PDF v1 khớp. Tr. 4: Theorem 3. Tr. 8: câu trên. Tr. 5: "Nine datasets have outcome labels and are used for failure prediction" | ủng hộ |
| 03:108 | Cho et al. báo số đo thời gian chấm điểm mỗi step (tr. 8) | Có (5) | Dòng 40, tr. 8: "The pipeline is FSM replay only (0.006 ms/step), no ML model." Dòng 117: bài tự lệch đơn vị | PDF khớp với câu dẫn ở tr. 8. Bài còn ghi "0.006 ms per step" ở tr. 36, "0.006 ms/trace" ở tr. 29, và "Per-trace replay completes in 0.003–0.015 ms" ở tr. 7 | ủng hộ; nguồn tự lệch đơn vị |
| 03:129 (Bảng 1) | Offline và online; không gọi LLM lúc chạy; đích là kết cục run; đảm bảo báo động giả: không; 12 dataset, có coding; số scaffold: không nêu | Một phần. Có: offline và online, kết cục run, 12 dataset có coding. Thiếu: không gọi LLM, không có đảm bảo, số scaffold không nêu | Dòng 17–19: offline và online. Dòng 42: monitor không gọi LLM. Dòng 43 và 47: không có bảo đảm báo động giả, chỉ có cận regret của Proposition 8 (tr. 15). Dòng 20: 12 dataset. Dòng 24: không mô tả scaffold riêng. Phạm vi đọc tr. 1–36 ghi ở dòng 10 | PDF khớp. Tr. 5: "We evaluate on twelve datasets across eight agent domains". Tr. 8: "no ML model" | ủng hộ (các ô phủ định dựa trên ghi chú); thiếu trong citations.md |
| 06:59 | B4 cài lại theo mô tả monitor FSM; bài gốc không công bố code và không cho công thức cycle rate | Có (1), (2), (3) | Code: `research-notes.md` dòng 43 ghi "Code: không công bố. Hugging Face Space seonglae/AgentStateGraph chỉ là bài viết tĩnh", nhưng không ghi phạm vi đã tìm; ghi chú toàn văn 2608.23670 không nhắc điều này. Công thức: dòng 69, đã tìm "cycle", "revisit", "unique-state" trong toàn văn 36 trang | Kiểm lại ngày 2026-10-24, không thấy code hay công thức. PDF v1 tr. 1–36 không có URL code hay câu công bố code; URL chỉ có trong danh mục tài liệu tham khảo. Trang abs không có comment. Bản ghi OpenReview không có trường code. Space trên HF là site tĩnh Astro (149 tệp, không có .py), tạo ngày 2026-09-21. Không có cụm "cycle rate =" | ủng hộ (phủ định, dựa trên ghi chú và lượt kiểm lại) |
| 06:63 (câu liền sau 06:62, không có khóa) | Bài gốc thiếu bảng ánh xạ lệnh và thiếu công thức | Không: "bảng ánh xạ lệnh" chưa có ở dòng nào | `research-notes.md` dòng 47: "Bảng ánh xạ 175 lệnh vào 7 nhóm không được công bố"; `2026-10-21-fsm-validation/notes.md` dòng 8 | PDF khớp với khẳng định phủ định. Tr. 16 (phụ lục B.1) chỉ nêu tên 7 nhóm. Tr. 23: "175 raw commands grouped into 7 categories". Tr. 3 (§3.2): "map it to a semantic category". Toàn văn không có "grep" hay "find_file" | ủng hộ (phủ định); thiếu trong citations.md |
| 09:45 | B4 lệch số công bố; bài gốc thiếu công thức và bảng ánh xạ lệnh | Lệch: mục (6) ghi "không công bố code và công thức cycle rate (như chương 06)", không có "bảng ánh xạ lệnh" | Như 06:59 và 06:63 | Như 06:59 và 06:63 | ủng hộ; nhưng citations.md ghi sai nội dung câu ở chương 09 |
| PL:127 | B4 cài lại theo mô tả monitor FSM cycle-rate; "6 ký hiệu activity do bài đặt" | Có (7) | Dòng 36 và 45 (tr. 8, 36); `research-notes.md` dòng 45–46: 7 nhóm của bài gốc | PDF tr. 16: 7 nhóm "search, navigate, edit, execute, submit, user, and assistant". Việc B4 dùng 6 nhóm (bỏ user) là lựa chọn của đề tài | ủng hộ; chữ "bài" dễ bị đọc là bài gốc |
| PL:128 (không có khóa) | "cycle_k = 1 − u_k/k là công thức của bài" | Có (7): "công thức cycle rate là của đề tài" | Dòng 92–95: đây là cách hiểu của Claude, bài gốc không xác nhận | — | ủng hộ; nhưng "bài" dễ bị đọc là Cho et al. |
| PL:129 | Giai đoạn khởi động bằng 10% độ dài trace trung bình (tr. 36) | Có (7) | Dòng 45 (tr. 36) | PDF tr. 36 khớp: "with a warm-up period (10% of mean trace length) before activation" | ủng hộ |
| PL:130 | Ngưỡng 0,778 của bài gốc (tr. 8) | Có (7) | Dòng 38 (tr. 8) | PDF khớp. Tr. 8: "cycle-rate >0.778". Tr. 9, chú thích Hình 4: "threshold (0.778)" | ủng hộ |

**Đối chiếu toàn văn**, 3 khẳng định nặng ký nhất, cả ba khớp:

- "0.778" ở tr. 8;
- "warm-up period (10% of mean trace length)" ở tr. 36;
- "Cycle rate (prefix revisits / step)" ở tr. 9. Đây là nhãn trục của Hình 4, có trong lớp text của PDF; bản HTML không có vì cụm này nằm trong hình.

Ngoài ra, số "theo tác giả" mà bản thảo dùng ở 06:62 đều khớp từng số với PDF:

- Table 40 (tr. 36): P 85,9%, R 95,5%, F1 0,904.
- Table 41 (tr. 36): bốn ngưỡng 0,750 / 0,842 / 0,917 / 0,957, với P 86,4 / 90,5 / 95,6 / 100% và R 85,2 / 65,3 / 38,9 / 11,3%.
- Table 25 (tr. 29): ngưỡng 0,885, P 0,956, R 0,451.

**Dạng trích tường thuật:** "Cho et al." đúng với 7 tác giả và tác giả đầu là Cho trong refs.bib; bản thảo không ghi năm.

### Đề xuất sửa

- [Vừa] [citations.md, dòng `cho2026`, mục (6)]: "Chương 09: B4 là bản cài lại vì bài không công bố code và công thức cycle rate (như chương 06)." → "Chương 09 (dòng 45) và chương 06 (dòng 63): B4 là bản cài lại, lệch số công bố; bài gốc thiếu công thức cycle rate và bảng ánh xạ lệnh vào nhóm activity. Đây là khẳng định phủ định: phụ lục B.1 (tr. 16) chỉ nêu tên 7 nhóm; tr. 23 ghi 175 lệnh gộp vào 7 nhóm mà không liệt kê; `research-notes.md` §2 dòng 47." (Lý do: câu 09:45 nói "thiếu công thức và bảng ánh xạ lệnh", không nói về code; ý "bảng ánh xạ lệnh" chưa có ở mục nào của citations.md.)
- [Vừa] [citations.md, dòng `cho2026`, mục (5)]: "Bảng 1: offline và online, 12 dataset có coding (tr. 5)." → "Bảng 1: offline và online (§4.3, phụ lục H.13); monitor không gọi LLM, chỉ phát lại FSM ("no ML model", tr. 8); không có đảm bảo báo động giả, chỉ có cận regret của Proposition 8 (tr. 15); 12 dataset có coding (tr. 5); số scaffold không nêu. Các ô "không" là khẳng định phủ định, căn cứ lượt đọc toàn văn tr. 1–36." (Căn cứ: ghi chú dòng 17–24, 42–47.)
- [Nhẹ] [citations.md, dòng `cho2026`, mục (2)]: "Bài không công bố code." → "Bài không công bố code. Đây là khẳng định phủ định, kiểm ngày 2026-10-24: PDF v1 tr. 1–36 không có link code; trang abs không có comment; bản ghi OpenReview 1cprFkvFT0 không có trường code. Hugging Face Space seonglae/AgentStateGraph là trang bài viết tĩnh (`research-notes.md` §2 dòng 43)." (Lý do: ghi chú toàn văn 2608.23670 không ghi điều này; `research-notes.md` không ghi phạm vi đã tìm.)
- [Nhẹ] [citations.md, dòng `cho2026`, mục (5)]: "có số đo thời gian replay (tr. 8)" → "có số đo thời gian replay, 0,006 ms/step (tr. 8, 36); bài tự lệch đơn vị: tr. 29 ghi 0,006 ms/trace, tr. 7 ghi 0,003–0,015 ms mỗi trace." (Căn cứ: ghi chú dòng 117.)
- [Nhẹ] [bản thảo phu-luc.md:127–128]: "với 6 ký hiệu activity do bài đặt" → "do bài này đặt"; "là công thức của bài" → "là công thức do bài này đặt; bài gốc không cho công thức". (Lý do: hai câu đứng ngay sau [@cho2026], nên "bài" dễ bị đọc là bài của Cho et al.)
- [Nhẹ] [refs.bib `cho2026`]: `note = {Second Workshop on Agents in the Wild (AIWILD) at ICML 2026, theo chân trang 1 của PDF}` → `note = {Second Workshop on Agents in the Wild: Safety, Security, and Beyond (AIWILD) at ICML 2026}`, và chuyển cụm "theo chân trang 1 của PDF" vào một dòng comment `%`. (Lý do: tên đầy đủ theo chân trang tr. 1 và BibTeX của OpenReview 1cprFkvFT0; trường note sẽ được in ra trong danh mục tài liệu.)
- [Nhẹ] [refs.bib `cho2026`]: chưa có `primaryclass` → thêm `primaryclass = {cs.AI}`. (arXiv API ghi primary_category cs.AI.)
- [Nhẹ] [citations.md, dòng `cho2026`, cột Tài liệu]: "Second Workshop on Agents in the Wild (AIWILD) at ICML 2026, theo chân trang 1" → "Second Workshop on Agents in the Wild: Safety, Security, and Beyond (AIWILD) at ICML 2026, theo chân trang 1; OpenReview 1cprFkvFT0 (venue ICML 2026 AIWILD, bản 9 trang; trang trích theo arXiv v1, 36 trang)". (Lý do: tên đầy đủ theo PDF tr. 1 và OpenReview. Về tên "Cardenoso Fernandez, Franklin": DataCite tách thành "Fernandez, Franklin Cardenoso", còn arXiv, PDF và OpenReview chỉ ghi "Franklin Cardenoso Fernandez"; user quyết cách tách họ.)

## `wang2025openhands`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | 24 tên, gồm "Xu, Frank F.", "Tran, Hoang H.", "Shao, Yanjun" | arXiv API, trang abs, DataCite, và tr. 1 của cả PDF arXiv v3 lẫn PDF kỷ yếu ICLR (…a4b6ad6b48850c0c331d1259fc66a69c-Paper-Conference.pdf) đều ghi "Frank F. Xu", "Hoang H. Tran", "Yanjun Shao", cùng thứ tự 24 tên. Chỉ trang HTML và BibTeX của kỷ yếu ICLR ghi "Xu, Frank F", "Tran, Hoang", "Shao, Daniel" | arXiv API; DataCite; proceedings.iclr.cc (trang hash, BibTeX, PDF) | khớp với PDF bản ghi. Metadata trên web ICLR tự lệch với PDF của chính ICLR |
| Tiêu đề | {OpenHands}: An Open Platform for {AI} Software Developers as Generalist Agents | Trùng | arXiv; ICLR | khớp |
| Năm | 2025 | ICLR 2025, meta citation_publication_date 2025-05-01. arXiv v1 năm 2024 | ICLR; arXiv | khớp |
| Nơi đăng | booktitle "International Conference on Learning Representations (ICLR 2025)"; editor Yue, Garg, Peng, Sha, Yu | BibTeX ICLR: booktitle "International Conference on Learning Representations", editor Y. Yue, A. Garg, N. Peng, F. Sha, R. Yu. Trang hash ghi "ICLR 2025". Comment arXiv: "Accepted by ICLR 2025" | ICLR BibTeX (…-Bibtex-Conference.bib); arXiv API | khớp |
| Volume/issue/trang | volume 2025; pages 65882--65919 | BibTeX ICLR: volume 2025, pages 65882--65919. Meta: citation_firstpage 65882, citation_lastpage 65919 | ICLR | khớp |
| DOI/arXiv ID/URL | url là PDF ICLR; note arXiv:2407.16741 | PDF ICLR trả HTTP 200. DataCite 10.48550/arXiv.2407.16741 ở trạng thái findable; doi.org trả 302. Bản ICLR không có DOI | proceedings.iclr.cc; DataCite; doi.org | khớp |
| Phiên bản/revision | Không ghi. citations.md: đã đọc v3; code ở commit `18365e0` | arXiv: v1 2024-07-23, v2 2024-10-04, v3 2025-04-18 (mới nhất). Text của PDF ICLR gần như trùng v3 (38 trang, tỷ lệ giống 0,9998). Code: xem ghi chú dưới bảng | trang abs; PDF; api.github.com | khớp |

Ghi chú về code của OpenHands:

- Repo All-Hands-AI/OpenHands đã chuyển hướng sang OpenHands/OpenHands (MIT, tạo 2024-03-13).
- Commit 18365e0323d92421ed2cc0b0d80f117056250981 tồn tại: ngày 2026-04-24, thông điệp "APP-1359 Removed V0 microagent Package (#14053)".
- Tệp `openhands/controller/stuck.py` có ở ref này (blob c951d89, 20.998 byte).
- Commit kế tiếp, 180a35f "Removed V0 controller (#14060)", có cha là 18365e0 và xóa tệp này.

- **Phiên bản:** bản đã đọc là v3, cũng là bản mới nhất, và trùng nội dung với PDF kỷ yếu ICLR.
- **Thu hồi / rút bài / đính chính:** không thấy.
  - Trang abs không có thông báo withdrawn.
  - Crossref không có bản ghi; query.bibliographic không trả bản ghi trùng.
  - OpenAlex W4403885061 có is_retracted = false.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 06:54 | B1 là luật phát hiện vòng lặp có sẵn trong harness OpenHands, port từ commit `18365e0`, bỏ hai luật không áp dụng được | Có (1), kèm câu "chi tiết lấy từ code, không từ bài báo" | `2026-10-21-p2-design/design.md` dòng 278–304 (§4.1); `research-notes.md` dòng 101–108 [CODE @18365e0] | Tìm "stuck" và "loop" trên toàn văn arXiv v3 và PDF ICLR: không có, nên đây không phải phát biểu của bài báo. GitHub API: commit tồn tại, và stuck.py có ở ref này | ủng hộ (qua code). Nội dung các luật không đối chiếu, vì chỉ đọc metadata |
| PL:106 | Port từ `openhands/controller/stuck.py` ở commit `18365e0`, bản V0, xét toàn bộ lịch sử run, gồm luật 1, 2, 4; chi tiết ở dòng 108–115 | Có (2) | `design.md` dòng 280–296; `research-notes.md` dòng 101–112 | Tệp có ở 18365e0 và bị xóa ở 180a35f "Removed V0 controller". Lịch sử tệp có commit "Mark V0 legacy files…" (2025-12-29), khớp nhãn V0. Nội dung luật không đối chiếu | ủng hộ (theo metadata) |

**Đối chiếu toàn văn:** khẳng định của citations.md "chi tiết lấy từ code, không từ bài báo" khớp, vì toàn văn bài không nhắc StuckDetector. Bản thảo không trích số liệu hay câu nào của bài báo.

**Dạng trích tường thuật:** không có.

### Đề xuất sửa

- [Nhẹ] [refs.bib (comment) và citations.md, dòng `wang2025openhands`]: câu hiện tại "Tên tác giả theo arXiv và PDF v3; BibTeX của ICLR ghi "Tran, Hoang" và "Shao, Daniel"" → thêm "PDF kỷ yếu ICLR (tr. 1) cũng in "Hoang H. Tran" và "Yanjun Shao"; chỉ trang HTML và BibTeX của kỷ yếu ghi khác; DataCite của DOI arXiv ghi "Tran, Hoang H." và "Shao, Yanjun"". (Đây là bằng chứng cho lựa chọn của user; không đổi danh sách tác giả.)
- [Nhẹ] [citations.md, dòng `wang2025openhands`, cột Link / DOI và Ghi chú đọc]: chưa có link code → thêm vào cột Link / DOI "Code: https://github.com/OpenHands/OpenHands (chuyển từ All-Hands-AI/OpenHands), commit 18365e0323d92421ed2cc0b0d80f117056250981; `openhands/controller/stuck.py` bị xóa ở commit kế tiếp 180a35f (2026-04-24)", và thêm `docs/2026-10-21-p2-design/research-notes.md` §4 vào cột Ghi chú đọc. (Lý do: B1 port từ code, còn bài báo không nhắc StuckDetector; SHA ngắn và tên repo cũ khiến người đọc khó tìm lại commit.)

## `nebius2024swetraj`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | {Nebius} | Tổ chức "nebius" trên Hugging Face. README không có mục trích dẫn và không ghi tác giả cá nhân; README trỏ tới hai bài blog của Nebius | huggingface.co/api/datasets/nebius/SWE-agent-trajectories; README ở revision 68195a1 | khớp (cách ghi là gợi ý, không có hướng dẫn chính thức) |
| Tiêu đề | {SWE-agent-trajectories} | id "nebius/SWE-agent-trajectories" | HF API | khớp |
| Năm | 2024 | createdAt 2024-12-08T16:43:05Z | HF API | khớp |
| Nơi đăng | howpublished "Hugging Face dataset, revision …" | Hugging Face Hub; không gated, không disabled | HF API | khớp |
| Volume/issue/trang (ở đây là kích thước) | — (citations.md: 80.036 trajectory) | README: "This dataset contains 80,036 trajectories"; `dataset_info`: split train, num_examples 80036; 12 shard parquet | HF API; README | khớp |
| DOI/arXiv ID/URL | url https://huggingface.co/datasets/nebius/SWE-agent-trajectories | Dataset tồn tại; không có DOI | HF API | khớp |
| Phiên bản/revision | 68195a1450865274106246d0d0296a1d6807b88e; note "Giấy phép CC-BY-4.0" | sha hiện tại là 68195a1450865274106246d0d0296a1d6807b88e (truy vấn /revision/<sha> trả cùng bản); lastModified 2024-12-23T12:42:05Z. Giấy phép: cardData license cc-by-4.0, tag license:cc-by-4.0; mục License của README ghi "Creative Commons Attribution 4.0" | HF API; README | khớp |

- **Phiên bản:**
  - Revision được ghim cũng là bản mới nhất (lastModified 2024-12-23, kiểm 2026-10-24).
  - README không có mục citation: kiểm bằng grep "cit", "bibtex" và danh sách heading.
- **Thu hồi / rút bài / đính chính:** không áp dụng cho dataset. API ghi `disabled: false`, `gated: false`.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 06:62 | B4 được đối chiếu trên `nebius/SWE-agent-trajectories`; ở cùng ngưỡng, recall thấp hơn số công bố 5,9–22,8 điểm %, còn precision cao hơn ở 4/5 ngưỡng | Có (1); các con số là kết quả của đề tài | `2026-10-21-fsm-validation/notes.md` dòng 15–16 (revision, 80.036 dòng), dòng 43–47 và 73 | Số công bố khớp PDF của Cho et al. (Table 41 tr. 36, Table 25 tr. 29). Tính lại từ `results/p2-fsm-validation/20261021-141514_seed0/table.csv` (code_dirty false), phần test, trung bình 5 seed: ΔR −22,8; −21,1; −13,5; −21,5; −5,9 và ΔP +4,7; +4,5; +0,3; +1,5; −0,9. Khớp | ủng hộ |

Việc coi đây là dữ liệu mà Cho et al. dùng là một suy luận, nhưng có căn cứ:

- Cho et al. tr. 16 ghi "SWE-agent (Yang et al., 2024) provides coding agent trajectories in Parquet format (80,036 available)" và "Labels derive from the target boolean field".
- Dataset nebius cũng ở dạng parquet, có 80.036 dòng và trường `target` kiểu bool.

### Đề xuất sửa

- [Nhẹ] [citations.md, dòng `nebius2024swetraj`, mục (1)]: "Card ghi 80.036 trajectory, khớp con số "80,036 available" của bài Cho et al." → thêm sau câu này: "Cho et al. không gọi tên nebius; dataset được nhận ra qua 80.036 dòng, định dạng Parquet và trường `target` kiểu bool (Cho et al. tr. 16; `dataset_info` của card)". (Lý do: bản thảo ở 06:62 ngầm coi đây là dữ liệu của bài gốc.)
- [Nhẹ] [refs.bib `nebius2024swetraj`]: `note = {Giấy phép CC-BY-4.0}` → nếu bản LaTeX cuối viết bằng tiếng Anh, dùng `note = {License: CC BY 4.0}`, hoặc chuyển vào comment. (Lý do: trường note sẽ được in ra trong danh mục tài liệu.)
- [Nhẹ] [bản thảo 11-khai-bao.md; ngoài phạm vi trích dẫn]: chương 11 chưa khai báo dataset này → user cân nhắc có cần khai báo không. (Lý do: mục License của README ghi CC BY 4.0, đồng thời yêu cầu tôn trọng giấy phép của từng repo gốc, và giấy phép Llama 3.1 khi dùng output của model.)

## `ruff`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | {Astral} | Tổ chức GitHub astral-sh, tên hiển thị "Astral". Không có CITATION.cff (HTTP 404 cả ở HEAD lẫn ở tag 0.15.12). README ở tag 0.15.12 và ở main không có "cite", "citation", "bibtex", "zenodo" hay "doi" | api.github.com/orgs/astral-sh; …/contents/CITATION.cff; raw.githubusercontent.com/astral-sh/ruff/0.15.12/README.md | khớp (cách ghi là gợi ý) |
| Tiêu đề | Ruff | "# Ruff" ở dòng 3 của README | README | khớp |
| Năm | 2026 | Release 0.15.12 phát hành (published) 2026-04-24T18:18:25Z | api.github.com/repos/astral-sh/ruff/releases/tags/0.15.12 | khớp |
| Nơi đăng | url GitHub | github.com/astral-sh/ruff; giấy phép MIT; tạo 2022-08-09; không archived | api.github.com/repos/astral-sh/ruff | khớp |
| Volume/issue/trang | — | Không áp dụng | — | khớp (không áp dụng) |
| DOI/arXiv ID/URL | https://github.com/astral-sh/ruff | Repo tồn tại; không có DOI | GitHub API | khớp |
| Phiên bản/revision | version 0.15.12; note "Phiên bản 0.15.12, phát hành 2026-04-24" | Tag 0.15.12: không phải draft, không phải prerelease; target_commitish 66f93cf7ed4d36325f35a452e4afa28268fbcd28. Bảng A20 ghi "ruff 0.15.12" | GitHub release API; `tables/pl-moi-truong.md` | khớp |

- **Phiên bản:** bài viết dùng 0.15.12, khớp với môi trường của run (Bảng A20). Bản thảo không khẳng định gì về bản mới hơn.
- **Thu hồi / rút bài / đính chính:** không áp dụng (phần mềm). Release vẫn còn và không bị đánh dấu prerelease.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 05:41 | Ruff 0.15.12 đếm lỗi cú pháp và lỗi thuộc hai nhóm luật F và S | Có (1): tên và phiên bản. Lựa chọn E9, F, S có ở (2), nhưng chỉ ghi cho phụ lục | `nen-tang.md` dòng 560–580 | README ở tag 0.15.12, dòng 261: "Enable Pyflakes (`F`) and a subset of the pycodestyle (`E`) codes by default"; dòng 341 liệt kê flake8-bandit. Phiên bản khớp Bảng A20 | ủng hộ |
| PL:94 | Ruff 0.15.12 chạy với `--isolated --select E9,F,S` và timeout 10 giây | Có (2) | `nen-tang.md` dòng 565 (nguồn phiên bản: env.txt, params.json) | Đây là cách dùng của đề tài, không phải phát biểu của tài liệu | ủng hộ |

**Đối chiếu toàn văn:** không áp dụng, vì không có bài báo. Câu gốc mà `nen-tang.md` dòng 578 dẫn, "An extremely fast Python linter and code formatter, written in Rust.", khớp dòng 14 của README ở tag 0.15.12 và mô tả của repo.

### Đề xuất sửa

- [Nhẹ] [refs.bib `ruff`]: `note = {Phiên bản 0.15.12, phát hành 2026-04-24}` → nếu bản LaTeX cuối viết bằng tiếng Anh, dùng `note = {Version 0.15.12, released 2026-04-24}`. (Lý do: trường `version` không được các style BibTeX cổ điển in ra, nên thông tin phiên bản cần nằm ở note; trường note sẽ được in ra.)
- [Nhẹ] [citations.md, dòng `ruff`, mục (1)]: "Tên công cụ lint dùng cho nhóm A-edit, kèm phiên bản." → "Chương 05: tên công cụ lint của nhóm A-edit, kèm phiên bản; đếm lỗi cú pháp và hai nhóm luật F, S, theo cấu hình của đề tài như (2)." (Lý do: câu 05:41 nêu hai nhóm luật F và S.)

## `ke2017`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Ke, Guolin; Meng, Qi; Finley, Thomas; Wang, Taifeng; Chen, Wei; Ma, Weidong; Ye, Qiwei; Liu, Tie-Yan | 8 tên, cùng thứ tự, ở meta citation_author, BibTeX NeurIPS và metadata của PDF | proceedings.neurips.cc (trang hash, …-Bibtex.bib, PDF) | khớp |
| Tiêu đề | {LightGBM}: A Highly Efficient Gradient Boosting Decision Tree | Trùng | NeurIPS | khớp |
| Năm | 2017 | 2017 | NeurIPS | khớp |
| Nơi đăng | booktitle "Advances in Neural Information Processing Systems 30"; editor; publisher Curran Associates, Inc. | BibTeX NeurIPS: booktitle "Advances in Neural Information Processing Systems" và volume {30}, cùng editor và publisher. Chân trang tr. 1: "31st Conference on Neural Information Processing Systems (NIPS 2017), Long Beach" | NeurIPS BibTeX; PDF | khớp nội dung; khác cách ghi (số volume gộp vào booktitle) |
| Volume/issue/trang | Không có trường pages, không có trường volume | BibTeX NeurIPS để `pages = {}`; trang hash không có citation_firstpage. Các nguồn khác:<br>• DBLP: không tra được (trang chống bot, HTTP 202);<br>• OpenAlex W2753094203 ghi 3108–3116, nhưng bản ghi này lỗi: tiêu đề cụt, chỉ 6/8 tác giả.<br>Không nguồn chính thức nào tra được ghi "3149–3157" | proceedings.neurips.cc; dblp.org; api.openalex.org | khớp với NeurIPS (không có số trang) |
| DOI/arXiv ID/URL | url là PDF NeurIPS | PDF trả HTTP 200, 9 trang. Không có DOI; Crossref không có bản ghi trùng | NeurIPS; Crossref | khớp |
| Phiên bản/revision | — (citations.md ghi phần mềm dùng là lightgbm 4.6.0) | PDF kỷ yếu, metadata modDate 2018-02-12. Phiên bản phần mềm không thuộc bài báo | PDF | khớp (không áp dụng) |

- **Phiên bản:** chỉ có một bản trong kỷ yếu NeurIPS. Bản đã đọc chính là PDF của kỷ yếu.
- **Thu hồi / rút bài / đính chính:** không thấy.
  - Crossref không có bản ghi.
  - Hai bản ghi OpenAlex W2768348081 và W2753094203 đều có is_retracted = false.
  - Trang kỷ yếu không có thông báo.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 05:59 | M1 dùng LightGBM 4.6.0, tức một cài đặt GBDT (05:10 gọi đây là "bộ chấm điểm GBDT"); objective binary, không đặt trọng số lớp, không dừng sớm là cấu hình của đề tài | Có (1) | `nen-tang.md` dòng 381, tr. 1: "We call our new GBDT implementation with GOSS and EFB LightGBM." | PDF NeurIPS tr. 1 khớp nguyên văn | ủng hộ |

- **Đối chiếu toàn văn:** câu trích ở tr. 1 khớp.
- **Ngoài vị trí được giao:** câu "LightGBM xử lý trực tiếp giá trị thiếu" ở 05:48 (và quy tắc giá trị thiếu ở 05:110) không gắn khóa.
  - Bài NIPS 2017 không có chữ "missing"; đã tìm trên toàn văn 9 trang.
  - Vì vậy, nếu cần dẫn nguồn cho câu này thì nguồn không phải là bài báo.

### Đề xuất sửa

- [Nhẹ] [refs.bib `ke2017`]: `booktitle = {Advances in Neural Information Processing Systems 30}` → `booktitle = {Advances in Neural Information Processing Systems}`, và thêm `volume = {30}`. (Theo BibTeX chính thức của NeurIPS.)
- [Nhẹ] [refs.bib (comment) và citations.md, dòng `ke2017`]: "Số trang chưa xác định từ nguồn của nhà xuất bản (BibTeX của NeurIPS để trống; README LightGBM ghi 3149-3157)" → thêm "DBLP không tra được (trang chống bot, 2026-10-24); OpenAlex W2753094203 ghi 3108–3116 nhưng là bản ghi lỗi; không nguồn chính thức nào tra được ghi 3149–3157". (Lý do: ghi đủ căn cứ cho việc giữ nguyên, không ghi số trang.)
- [Nhẹ] [bản thảo 05-phuong-phap.md:48 và :110]: câu "LightGBM xử lý trực tiếp giá trị thiếu" không gắn khóa, nên hiện không phải lỗi trích dẫn → nếu cần nguồn, dẫn tài liệu phần mềm LightGBM 4.6.0, không dẫn [@ke2017]. (Lý do: bài NIPS 2017 không nói về giá trị thiếu; tìm "missing" trên toàn văn 9 trang không có.)

## Tổng hợp nhóm 3

### 1. Bảng đếm

| Mục | Số |
|---|---|
| Số khóa | 6 |
| Metadata, 42 trường (7 trường × 6 khóa): khớp / lệch / không tra được | 41 / 1 / 0. Trường lệch duy nhất là nơi đăng của `cho2026`, thiếu phụ đề workshop. Hai lượt tra phụ không thành: DBLP (trang của `ke2017`) và hồ sơ OpenReview (cách tách họ ở `cho2026`); hai trường này vẫn đối chiếu được qua nguồn khác |
| Vị trí trích có khóa (26): ủng hộ / một phần / không thấy | 23 / 3 / 0. Ba vị trí "một phần": `dubey2026` 03:93, 03:94 và 06:56 |
| Câu liền kề không có khóa đã xét (6) | 1 trái nguồn: 03:96 (`dubey2026`). 5 ủng hộ nhưng cần ghi thêm vào citations.md hoặc sửa chữ: 06:48, 06:57, 06:63, PL:124, PL:128 |
| Lệch trang | 0 trong bản thảo; 1 trong citations.md (`dubey2026` (4), ý tiêm lỗi ghi "tr. 3, 5") |
| Chỗ thiếu trong citations.md | 8 khẳng định:<br>• `dubey2026`: suy luận "fit lại readout"; câu chéo scaffold ở 03:96; các ô Bảng 1; kênh g có trong code; split 85/15; max qua kênh;<br>• `cho2026`: các ô Bảng 1; thiếu bảng ánh xạ lệnh |
| Đối chiếu toàn văn: khớp / không tìm thấy / không tra được | 8 / 0 / 0, gồm `dubey2026` 3, `cho2026` 3, `wang2025openhands` 1, `ke2017` 1. Câu trích của Dubey khớp nguyên văn nhưng bị đặt sai ngữ cảnh |
| Đề xuất sửa: Nặng / Vừa / Nhẹ | 2 / 7 / 20 |

### 2. Mọi đề xuất sửa, xếp theo mức

**Nặng (2)**

1. `dubey2026`, bản thảo 03:93: câu trích "Ranking transfers…" nói về AFTraj-2K chạy giữ nguyên monitor (§5.1, tr. 5), không tóm tắt kết quả chuyển model, vốn ở mức ngẫu nhiên (AUROC 0,527). Cần tách hai kết quả, theo câu đề xuất ở mục `dubey2026`.
2. `dubey2026`, bản thảo 03:96: câu "ở thiết lập chéo scaffold … Dubey fit lại cả readout" trái với nguồn. Trên corpus của nhóm khác (AFTraj-2K, ATBench), monitor được giữ nguyên ("imported with no change to the monitors", tr. 5); hiệu chỉnh lại chỉ được làm theo từng deployment, và thí nghiệm chuyển của bài là đổi model trên cùng task, tool và injector plan.

**Vừa (7)**

3. `dubey2026`, bản thảo 06:56: cụm "của cả bốn scaffold như thiết kế của tác giả" mơ hồ, vì tác giả yêu cầu null khỏe theo từng deployment (tr. 11–12). Cần tách "one-class như tác giả" khỏi "gộp bốn scaffold".
4. `dubey2026`, citations.md (4): ghi đúng ngữ cảnh của câu trích tr. 5; ghi suy luận "fit lại readout" kèm tr. 2, 5, 10.
5. `dubey2026`, citations.md (4): sửa trang của ý tiêm lỗi, "tr. 3, 5" → "tr. 2, 5–6".
6. `dubey2026`, citations.md (4): bổ sung các ô Bảng 1 (online; không gọi LLM; không có đảm bảo, ngưỡng phân vị), kèm trang và ghi chú phủ định.
7. `dubey2026`, citations.md: thêm (8) max qua kênh CUSUM-ESN (Bảng 4, PL:124; tr. 3–4), (9) kênh g có trong code (06:57, 09:48), (10) split 85/15 (PL:124, theo code); thêm `research-notes.md` vào cột Ghi chú đọc.
8. `cho2026`, citations.md (6): sửa nội dung ghi cho chương 09 (câu ở đó nói về công thức và bảng ánh xạ lệnh, không nói về code), và thêm ý "thiếu bảng ánh xạ lệnh" cho 06:63 và 09:45.
9. `cho2026`, citations.md (5): bổ sung các ô Bảng 1 (không gọi LLM; không có đảm bảo, chỉ có cận regret; số scaffold không nêu), kèm ghi chú phủ định.

**Nhẹ (20)**

10. `dubey2026`, bản thảo 03:94: đánh dấu ý "fit lại readout" là suy luận; thêm tr. 10 ("not refit").
11. `dubey2026`, bản thảo 09:47: thêm điều kiện "trong bốn corpus có kênh này".
12. `dubey2026`, bản thảo 03:81: thêm [@dubey2026, tr. 4] (tùy chọn).
13. `dubey2026`, refs.bib: thêm `primaryclass = {cs.AI}`.
14. `cho2026`, citations.md (2): ghi căn cứ và phạm vi của khẳng định "không công bố code" (PDF tr. 1–36, trang abs, OpenReview, Space HF).
15. `cho2026`, citations.md (5): ghi việc nguồn tự lệch đơn vị thời gian replay (ms/step ở tr. 8 và 36; ms/trace ở tr. 7 và 29).
16. `cho2026`, bản thảo phu-luc.md:127–128: đổi "do bài đặt" và "công thức của bài" thành "do bài này đặt", để không bị đọc là bài gốc.
17. `cho2026`, refs.bib: ghi note bằng tên workshop đầy đủ ("…: Safety, Security, and Beyond (AIWILD) at ICML 2026"); chuyển cụm "theo chân trang 1 của PDF" vào comment.
18. `cho2026`, refs.bib: thêm `primaryclass = {cs.AI}`.
19. `cho2026`, citations.md (cột Tài liệu): thêm phụ đề workshop và OpenReview 1cprFkvFT0 (bản 9 trang, khác arXiv v1). User quyết cách tách họ "Cardenoso Fernandez".
20. `wang2025openhands`, refs.bib (comment) và citations.md: ghi thêm bằng chứng rằng PDF kỷ yếu ICLR cũng in "Hoang H. Tran" và "Yanjun Shao".
21. `wang2025openhands`, citations.md: thêm URL repo hiện tại, SHA đầy đủ của 18365e0, commit xóa tệp 180a35f, và `research-notes.md` §4.
22. `nebius2024swetraj`, citations.md: ghi căn cứ nhận diện dataset (80.036 dòng, Parquet, trường `target` kiểu bool; Cho et al. tr. 16).
23. `nebius2024swetraj`, refs.bib: note đang viết tiếng Việt và sẽ được in ra; dịch sang tiếng Anh hoặc chuyển vào comment.
24. `nebius2024swetraj`, chương 11 (ngoài phạm vi trích dẫn): cân nhắc khai báo dataset, gồm CC BY 4.0, giấy phép từng repo gốc và giấy phép Llama 3.1.
25. `ruff`, refs.bib: note đang viết tiếng Việt; trường `version` không được BibTeX cổ điển in ra.
26. `ruff`, citations.md (1): ghi thêm rằng chương 05 nêu nhóm luật F và S.
27. `ke2017`, refs.bib: đổi booktitle thành "Advances in Neural Information Processing Systems" và thêm `volume = {30}`.
28. `ke2017`, refs.bib (comment) và citations.md: ghi rằng DBLP không tra được và OpenAlex có bản ghi lỗi (3108–3116); giữ nguyên việc không ghi số trang.
29. `ke2017`, bản thảo 05:48 và 05:110: câu "LightGBM xử lý trực tiếp giá trị thiếu" không có trong bài NIPS 2017. Nếu cần nguồn, dẫn tài liệu phần mềm, không dẫn [@ke2017].
