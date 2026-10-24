# Kiểm trích dẫn — nhóm 1

Ngày kiểm: 2026-10-24. Phạm vi: 10 khóa, 55 vị trí trích trong `manuscript/vi/` (grep lại khớp danh sách được giao; `manuscript/tables/*.md` không chứa khóa nào của nhóm).

**Nguồn tra (dữ liệu thô, lưu ở `scratchpad/cc-dl-b1/`):**
- `export.arxiv.org/api/query` (tiêu đề, tác giả, ngày, comment, journal_ref, category);
- `arxiv.org/abs/<id>` (lịch sử phiên bản, thông báo withdrawn);
- `api.datacite.org` và `doi.org` (DOI 10.48550);
- `api.crossref.org` (DOI ACM và bộ lọc `updates:<doi>`);
- `api.openalex.org` (`is_retracted`);
- toàn văn: `arxiv.org/html/<id>v<N>` và `arxiv.org/pdf/<id>v<N>` của đúng bản đã đọc. Text PDF trích bằng `pdftotext`, tìm theo trang bằng script `python -I`.

**Quy ước:**
- "tr. N" là số thứ tự trang trong file PDF, giống quy ước của các ghi chú đọc.
- "L<n>" là số dòng trong ghi chú đọc.
- Vị trí ghi dạng `tệp:dòng`, với tệp viết tắt bằng số chương (01 = `01-mo-dau.md`, PL = `phu-luc.md`).
- Cột "Đối chiếu toàn văn": "[chính]" là một trong tối đa 3 khẳng định chọn để đối chiếu cho mỗi tài liệu; "kiểm thêm" là các câu khác đã tra, không tính vào bảng đếm.
- Mức "ủng hộ một phần / nói quá" được xếp Vừa khi lõi của khẳng định đúng và chỉ phạm vi bị nói quá. Được xếp Nặng khi lõi trái nguồn.

## `li2026codetracer`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | 16 tên: Li, Han; Yao, Yifan; Zhu, Letian; Feng, Rili; Ye, Hongyi; Wang, Jiaming; He, Yancheng; Zou, Pengyu; Zhang, Lehan; Lei, Xinping; Huang, Haoyang; Deng, Ken; Sun, Ming; Zhang, Zhaoxiang; Ye, He; Liu, Jiaheng | API arXiv và DataCite: 16 tên, khớp từng tên và thứ tự (so tự động). Byline trong bài: v1, v2 có 16 tên; v3 có 17 tên, thêm "Zizheng Zhan" giữa Ken Deng và Ming Sun (HTML v3; PDF v3 tr. 1). Khối citation trong README của card HF ở revision `aa213b8` (tạo 2026-04-14, trước v3): 16 tên | export.arxiv.org/api; api.datacite.org; arxiv.org/html/2604.11641v1, v2, v3; arxiv.org/pdf/2604.11641v3; huggingface.co (README @aa213b8) | Lệch so với byline v3, là bản đã đọc; khớp metadata arXiv. Đã ghi trong comment refs.bib và citations.md, chưa chọn nguồn |
| Tiêu đề | {CodeTracer}: Towards Traceable Agent States | CodeTracer: Towards Traceable Agent States | API arXiv, DataCite | Khớp |
| Năm | 2026 | v1 2026-04-13; DataCite publicationYear 2026 | trang abs, DataCite | Khớp |
| Nơi đăng | Preprint (@misc) | Không có journal_ref, không có DOI nơi đăng; primary cs.SE. OpenAlex W7154201446 chỉ có location arXiv; tìm theo tiêu đề trên Crossref không thấy bản đăng | API arXiv, OpenAlex, Crossref | Khớp |
| Volume/issue/trang | — | Không áp dụng (preprint; PDF v3 23 trang) | — | Không áp dụng |
| DOI/arXiv ID | eprint 2604.11641; doi 10.48550/arXiv.2604.11641; primaryclass cs.SE | DataCite: findable, version 3. doi.org trả 302 tới arxiv.org/abs/2604.11641 | doi.org, DataCite | Khớp |
| Phiên bản | refs.bib không ghi; citations.md ghi đã đọc v3 (2026-04-15) | v1 2026-04-13, v2 2026-04-14, v3 2026-04-15 (mới nhất) | arxiv.org/abs/2604.11641 | Khớp: đã đọc bản mới nhất |

- **Phiên bản:**
  - v3 là bản mới nhất (kiểm 2026-10-24).
  - Khác biệt thấy được giữa các bản: v3 thêm tác giả Zizheng Zhan. Metadata arXiv không cập nhật theo.
  - Không so phần nội dung khác giữa các bản.
- **Thu hồi / rút bài / đính chính:** không thấy.
  - Trang abs không có thông báo withdrawn.
  - DataCite: state findable.
  - Crossref `filter=updates:10.48550/arXiv.2604.11641`: 0 kết quả.
  - OpenAlex: `is_retracted` = false.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 01:11 | CodeTracer định vị lỗi bằng LLM trên run đã thu sẵn (tr. 7, 11) | Có, mục (10), chương 01 | L38 (tr. 7): "under three localization methods … under matched budgets"; L18 (tr. 11): "on previously collected runs" | Kiểm thêm: khớp (PDF tr. 7, tr. 11) | Ủng hộ |
| 01:25 | CodeTraceBench là trajectory coding agent trên 4 scaffold, có nhãn step do người gán | Có, (10) | L26 (tr. 2): 4 framework; L53 (tr. 3): "All annotations are performed by the authors of this paper." | Kiểm thêm: tr. 2 "four widely used agent frameworks"; tr. 3 câu trên | Ủng hộ |
| 02:52 | Bộ trajectory trên họ SWE-bench và TerminalBench, do bài CodeTracer xây (tr. 2) | Có, (1) và (7) | L25 (tr. 2): SWE-bench Verified/Pro, MultiSWE-bench, SWE-PolyBench, TerminalBench | Kiểm thêm: khớp (tr. 2) | Ủng hộ |
| 02:53 | 4 scaffold, 5 backbone; stage có thứ tự; nhãn `incorrect`/`unuseful` (tr. 2, 6, 11) | Có, (7) | L26 (tr. 2); L22 (tr. 6): "segmented into ordered stages"; L145 (tr. 11): "labels such as “incorrect,” “unuseful,”" | Kiểm thêm: khớp cả ba trang | Ủng hộ |
| 02:55 | Truy ngược từ test lỗi tới error-critical step; đánh dấu step thừa hoặc thử-sai ở run thành công (tr. 3, 14) | Có, (7) | L67 (tr. 3): "starting from the failing test output"; L69 (tr. 14); L73 (tr. 3): "redundant and trial-and-error steps" | Kiểm thêm: khớp (tr. 3, 14) | Ủng hộ |
| 02:56 | Step mơ hồ mặc định `incorrect` (tr. 14) | Có, (7) | L77 (tr. 14): "annotators default to incorrect and note the ambiguity" | Kiểm thêm: khớp (tr. 14) | Ủng hộ |
| 02:57 | Hướng dẫn gán nhãn không định nghĩa "incorrect"; định nghĩa chỉ có trong prompt của phương pháp (tr. 17, 20) | Có, (7), ghi là phủ định | L81 (phủ định; phạm vi đọc L11: tr. 1–23); L83 (tr. 17): "a wrong state-changing intervention given the evidence"; L85 (tr. 20) | Kiểm thêm: tr. 3 và tr. 14 chỉ dùng "incorrect" trong quy tắc biên, không có câu định nghĩa; tr. 17, 20 khớp | Ủng hộ (phủ định, dựa trên ghi chú; phạm vi đọc có ghi) |
| 02:58 | Nhãn do tác giả gán; 15% gán đôi; κ = 0,73 trên error-critical step (tr. 3) | Có, (7) | L51, L53 (tr. 3) | [chính] Khớp: tr. 3 "a random 15% subset … double annotated; … error-critical step label reached Cohen’s κ=0.73" | Ủng hộ |
| 02:63 | Nhãn phụ thuộc cách hiểu của người gán, nhất là trajectory dài (tr. 11) | Có, (7) | L145 (tr. 11): "still involve annotator interpretation, especially for long trajectories" | Kiểm thêm: khớp (tr. 11) | Ủng hộ |
| 03:11 | Định vị bằng LLM trên run thu sẵn, ngân sách offline ngang nhau (tr. 7, 11) | Có, (6) | L18 (tr. 11): "matched offline budgets on previously collected runs"; L38 (tr. 7) | Kiểm thêm: khớp | Ủng hộ |
| 03:12 | Mọi nhãn theo step do chính tác giả gán (tr. 3) | Có, (6) | L53 (tr. 3) | Như 02:58 | Ủng hộ |
| 03:13 | 15% gán đôi, κ = 0,73 (tr. 3) | Có, (6) | L51 (tr. 3) | Như 02:58 | Ủng hộ |
| 03:114 | Bảng 1: offline; có LLM; đích là tập step `incorrect` (tác giả); không có báo động; coding; 4 scaffold | Có, (6) | L16; L36; L42: "Ngưỡng, báo động, bảo đảm thống kê: không thấy trong bài"; L159 (tr. 6): "against the gold incorrect step set G" | — | Ủng hộ (ô "không có báo động": phủ định, dựa trên ghi chú) |
| 04:7 | Dữ liệu là split `full` của CodeTraceBench | Có, (1) | L98 (tr. 7): split full 3,32K | — | Ủng hộ |
| 04:18 | Trajectory chia thành stage có thứ tự; nhãn step gồm `incorrect`, `unuseful` (không ghi trang) | Có, (2) (tr. 6, 11) | L22 (tr. 6); L145 (tr. 11) | Như 02:53 | Ủng hộ |
| 04:20–21 | Error-critical step là "the earliest decision that triggers the downstream cascade" (tr. 14). Câu sau: bài không nói step này trùng step `incorrect` đầu tiên | Có, (3) và (4) | L69 (tr. 14); L88–90 (phủ định; phạm vi L11) | [chính] Khớp nguyên văn tr. 14 (cùng cụm cũng có ở tr. 3) | Ủng hộ; câu 21 là phủ định, dựa trên ghi chú |
| 06:11 | Bài ghi 3.326 trajectory sau lọc, theo tác giả (tr. 2–3) | Có, (5) | L97 (tr. 2–3) | Kiểm thêm: tr. 2 "Starting from 7,936 raw trajectories … four successive filters"; tr. 3 "we retain 3,326 trajectories" | Ủng hộ |
| 08:69 | Bảng 12: CodeTracer + GPT-5, macro F1 48,02; offline; tập đánh giá không nêu rõ (tr. 7) | Có, (8) | L127; L120–124 (tr. 7): "intersection subset" so với "Overall uses the full evaluation set" | [chính] Khớp: Table 3 (tr. 7), hàng GPT-5 "45.02 51.46 48.02 31.1"; chú thích "(macro, step level)" | Ủng hộ |
| 09:23 | 15% gán đôi, κ = 0,73 trên error-critical step (tr. 3) | Có, (9) | L51 (tr. 3) | Như 02:58 | Ủng hộ |
| 11:20 | Dùng split `full`, HF `NJU-LINK/CodeTraceBench`, revision `aa213b84…` | Có, (11) (không phải điều bài viết) | — | Kiểm thêm (API HF): revision `aa213b84ffb6690fc37ca15766d6ca174ec36d4d` tồn tại; cardData license `mit`; danh sách tệp ở revision này không có LICENSE, khớp câu 11:21 | Ủng hộ |

Ngoài ra:
- **Dạng trích tường thuật:** không có câu nêu tên tác giả.
- **Cột "Chương":** ghi 01, 02, 03, 04, 06, 08, 09, 11, khớp đủ.

### Đề xuất sửa

- [Vừa] [refs.bib; citations.md]: danh sách tác giả hiện có 16 tên, thiếu một tên so với byline của bản đã đọc. User chọn một trong hai phương án.
  - Bằng chứng:
    - byline HTML/PDF v3 có 17 tên;
    - v1, v2, API arXiv, DataCite và khối citation của card HF (tạo 2026-04-14, trước v3) đều có 16 tên.
  - Phương án A, theo byline v3:
    - `author = {Li, Han and Yao, Yifan and Zhu, Letian and Feng, Rili and Ye, Hongyi and Wang, Jiaming and He, Yancheng and Zou, Pengyu and Zhang, Lehan and Lei, Xinping and Huang, Haoyang and Deng, Ken and Zhan, Zizheng and Sun, Ming and Zhang, Zhaoxiang and Ye, He and Liu, Jiaheng}`;
    - comment: `% 17 tác giả theo byline PDF/HTML v3 (bản đã đọc); v1, v2, metadata arXiv/DataCite và citation của card HF ghi 16, không có Zizheng Zhan.`
  - Phương án B, giữ 16 tên: sửa comment thành `% 16 tác giả theo metadata arXiv/DataCite và byline v1–v2; byline v3 (bản đã đọc) thêm Zizheng Zhan sau Ken Deng.`
  - Cột "Tài liệu" của citations.md ghi theo phương án được chọn.
- [Nhẹ] [bản thảo 04-bai-toan.md:18] (tùy chọn): `[@li2026codetracer]` → `[@li2026codetracer, tr. 6, 11]`. Câu nêu điều cụ thể của bài, và ghi trang sẽ nhất quán với 02:53.

## `zhao2026faap`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | 7 tên: Zhao, Xiangxin; Li, Han; Li, Shuaiting; Zhao, Tianyi; Barr, Earl T.; Sarro, Federica; Ye, He | API arXiv, DataCite và byline HTML v1: cùng 7 tên, cùng thứ tự | API arXiv, DataCite, arxiv.org/html/2607.09510v1 | Khớp |
| Tiêu đề | Failure as a Process: An Anatomy of {CLI} Coding Agent Trajectories | Giống hệt | API arXiv | Khớp |
| Năm | 2026 | v1 2026-07-10 | trang abs | Khớp |
| Nơi đăng | Preprint | Không có journal_ref. Comment "12 pages, 6 figures". Primary cs.SE. Crossref không có bản đăng | API arXiv, Crossref | Khớp |
| Volume/issue/trang | — | Không áp dụng | — | Không áp dụng |
| DOI/arXiv ID | 2607.09510; 10.48550/arXiv.2607.09510; không có primaryclass | DataCite findable, version 1; doi.org trả 302 tới trang abs | doi.org, DataCite | Khớp (thiếu primaryclass, xem D) |
| Phiên bản | citations.md: đã đọc v1 | Chỉ có v1 (2026-07-10) | trang abs | Khớp |

- **Phiên bản:** chỉ có v1.
- **Thu hồi / rút bài / đính chính:** không thấy.
  - Trang abs không có thông báo withdrawn.
  - Crossref updates: 0.
  - OpenAlex W7168134016: `is_retracted` = false.
- **Repo dữ liệu (tra 2026-10-24):** `github.com/xz-Sean/cli_trajectory_analysis` trả 404.
  - Kết quả theo từng đường tra:
    - trang web: 404;
    - `api.github.com/repos/...`: 404;
    - commit `ea0a3af`: 404;
    - `raw.githubusercontent.com` README: 404;
    - `git info/refs`: 401;
    - tìm repo theo tên `cli_trajectory_analysis`: 0 kết quả.
  - Tài khoản `xz-Sean` vẫn tồn tại, có 4 repo công khai, không có repo này.
  - Ghi chú đọc (L85–88) ghi repo còn mở được ngày 2026-10-23. Bài trỏ tới repo này ở tr. 2; ghi chú ghi tr. 11.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 01:7 | Trên trajectory thất bại của coding agent CLI, lỗi quyết định có trung vị ở step thực thi thứ 7 (tr. 5) | Có, (5) | L93; L157 (tr. 5): "median onset of just 7 execution steps" | [chính] Khớp nguyên văn (PDF tr. 5) | Ủng hộ |
| 01:8 | Tác giả kết luận cần ngăn hoặc phát hiện lỗi quyết định sớm thay vì sửa cuối run (tr. 5) | Có, (5) | L153 (tr. 5): "rather than relying on late-stage repair" | Kiểm thêm: khớp (tr. 5) | Ủng hộ |
| 03:21–25 | Ba mốc trên trajectory thất bại (tr. 4). Các gạch đầu dòng định nghĩa: t_err là lỗi quyết định; t_lock là step mà sau đó không thấy agent hồi phục; t_obs là dấu hiệu quan sát được đầu tiên | Một phần: (2) chỉ nêu tên ba mốc (tr. 4), không ghi định nghĩa t_lock, t_obs | L57 (tr. 4): "t_lock, the point after which the trajectory becomes empirically unrecoverable, with no subsequent correct recovery observed" | Kiểm thêm: khớp (tr. 4) | Ủng hộ; citations.md thiếu phần định nghĩa |
| 03:27 | LLM soạn nháp, hai người gán độc lập kiểm và chốt mọi nhãn (tr. 4) | Có, (2) | L28, L30 (tr. 4): "All final reported labels are determined by humans." | Kiểm thêm: khớp (tr. 4) | Ủng hộ |
| 03:28 | t_err "not necessarily the first error to appear" (tr. 4) | Có, (2) | L59 (tr. 4) | [chính] Khớp nguyên văn (tr. 4) | Ủng hộ |
| 03:29 (và 03:37, không có khóa) | Có prefix monitor là LLM, đọc t step đầu, đoán run đã qua t_lock (tr. 4). Câu 37: monitor không có ngưỡng theo mức báo động giả cho trước | Có, (2), có ghi phủ định | L38 (tr. 4); L45: "Cách đặt ngưỡng, loại bảo đảm: không thấy trong bài" (phạm vi L10: tr. 1–12) | Kiểm thêm: tr. 4 khớp; từ "threshold" không xuất hiện trong text PDF v1 | Ủng hộ; câu 37 là phủ định, dựa trên ghi chú |
| 03:116 | Bảng 1: offline, có prefix monitor; có LLM; t_err, t_lock, t_obs (người chốt); không đảm bảo; coding; 3 scaffold | Có, (2) | L15–18 (tr. 2–3: MiniSWE, OpenHands, Terminus2); L30; L45 | — | Ủng hộ (ô "Không": phủ định, dựa trên ghi chú) |
| 06:124 | Một độ nhạy dùng nhãn của bài, chỉ để đánh giá, chỉ trên phần TB ghép được | Có, (1) | L17 (Terminal-Bench); L20–22 (71,4% từ trajectory TB của CodeTracer, tr. 3) | — | Ủng hộ |
| 08:52 | t_err là lỗi quyết định, "not necessarily the first error to appear" (tr. 4) | Có, (3) | L59 (tr. 4) | Như 03:28 | Ủng hộ |
| 08:70 | Bảng 12: prefix monitor; recall 18,2% (chỉ tên task) và 28,8% (thêm yêu cầu), precision 82%; 2.659 prefix của 600 trajectory, cắt theo tỷ lệ của t_lock; nhãn theo t_lock (tr. 4, 6) | Có, (3) | L40, L42 (tr. 4); L101, L105 (tr. 6) | [chính] Khớp: tr. 4 "We evaluate it on 2,659 prefixes from 600 trajectories … cutting each run at fractions of its t_lock"; tr. 6 "lifts recall from 18.2% to 28.8%", "82% precision" | Ủng hộ |
| 09:25 (nửa đầu) | t_err không nhất thiết là lỗi đầu tiên (tr. 4) | Có, (4) | L59 | Như 03:28 | Ủng hộ |
| 11:22–23 | Nhãn lấy từ repo `xz-Sean/cli_trajectory_analysis` (commit `ea0a3af`); repo không có licence | Có, (6) | L80–88: link dữ liệu trong bài; trang repo (WebFetch 2026-10-23) không có LICENSE | Kiểm thêm 2026-10-24: repo và commit trả 404 (xem Metadata); không kiểm lại được licence | Ủng hộ về nguồn gốc nhãn; link hiện không truy cập được |
| PL:219–220 | Độ nhạy 7 dùng τ′ = t_err trên phần TB ghép được, chỉ báo số tổng hợp. Câu 220: theo README, `t_commit` ứng với t_lock và `t_surface` ứng với t_obs (chưa đối chiếu nguyên văn) | Có, (7) | L71–74: README qua bản tóm tắt WebFetch, chưa đọc nguyên văn; "t_commit" không có trong bài | Không tra được: README trả 404 (2026-10-24). Kiểm thêm: chuỗi "t_commit" không có trong text PDF v1, khớp L72 | Ủng hộ; câu 220 không kiểm được nguyên văn |

Ngoài ra:
- **Ngoài danh sách vị trí, 08:58 (không có khóa):** câu viết "báo động trước t_commit, mốc ứng với t_lock".
  - Phép ánh xạ này lấy từ README, không có trong bài.
  - Mục (3) của citations.md (chương 08) không ghi phép ánh xạ, và câu không có lời rào "chưa đối chiếu nguyên văn" như ở PL:220.
- **Dạng trích tường thuật:** không có câu nêu tên tác giả.
- **Cột "Chương":** ghi 01, 03, 06, 08, 09, 11, PL, khớp đủ.

### Đề xuất sửa

- [Vừa] [citations.md, dòng `zhao2026faap`, mục (2)]: bổ sung định nghĩa ba mốc mà 03:23–25 nêu.
  - Hiện tại: "(2) Chương 03: ba mốc t_err, t_lock, t_obs (tr. 4); …"
  - Đề xuất: "(2) Chương 03: ba mốc (tr. 4): t_err là lỗi quyết định; t_lock là step mà sau đó trajectory 'empirically unrecoverable, with no subsequent correct recovery observed'; t_obs là dấu hiệu lỗi quan sát được đầu tiên; …"
  - Lý do: citations.md phải ghi mọi điều bản thảo khẳng định. Bằng chứng: PDF tr. 4; ghi chú L57.
- [Vừa] [bản thảo 11-khai-bao.md:22–23; phu-luc.md:220; citations.md (6), (7)]: repo nhãn không còn truy cập công khai ngày 2026-10-24; nên tra lại trước khi chốt.
  - Nếu repo vẫn 404, sửa 11-khai-bao.md:23:
    - Hiện tại: "Repo này không có licence, …"
    - Đề xuất: "Repo này không có licence khi kiểm ngày 2026-10-20; ngày 2026-10-24, repo không còn truy cập công khai (GitHub trả 404), …"
  - Sửa phu-luc.md:220:
    - Hiện tại: "Theo README của repo tác giả, chưa đối chiếu nguyên văn, …"
    - Đề xuất: "Theo README của repo tác giả, đọc qua bản tóm tắt ngày 2026-10-23, chưa đối chiếu nguyên văn và không còn truy cập được ngày 2026-10-24, …"
  - Thêm cùng ghi chú vào (6), (7) của citations.md.
  - Bằng chứng: các mã HTTP ở mục Metadata.
- [Vừa] [bản thảo 08-thao-luan.md:58; citations.md (3)] (ngoài danh sách vị trí):
  - Bản thảo, hiện tại: "báo động trước t_commit, mốc ứng với t_lock".
  - Bản thảo, đề xuất: "báo động trước t_commit, trường mà README của repo tác giả cho là ứng với t_lock (chưa đối chiếu nguyên văn; phụ lục E)".
  - citations.md (3): thêm "Chương 08: t_commit ứng với t_lock theo README của repo, không phải điều bài viết (như (7))".
  - Lý do: "t_commit" không có trong bài (PDF v1; ghi chú L72), và README hiện không tra được.
- [Nhẹ] [refs.bib `zhao2026faap`]: thêm `primaryclass = {cs.SE}`. Nguồn: API arXiv.

## `rahman2026traverse`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | 18 tên, Rahman, Salman … Palangi, Hamid | API arXiv, DataCite và byline HTML v1: 18 tên, cùng thứ tự và chính tả (so tự động) | API arXiv, DataCite, arxiv.org/html/2609.17930v1 | Khớp |
| Tiêu đề | Locating Hidden Failures Makes Long-Horizon Agents More Reliable | Giống hệt | API arXiv | Khớp |
| Năm | 2026 | v1 2026-09-15 | trang abs | Khớp |
| Nơi đăng | Preprint; `note` tiếng Việt | Không có journal_ref; primary cs.LG; Crossref không có bản đăng | API arXiv, Crossref | Khớp |
| Volume/issue/trang | — | Không áp dụng | — | Không áp dụng |
| DOI/arXiv ID | 2609.17930; 10.48550/arXiv.2609.17930; không có primaryclass | DataCite findable, version 1; doi.org trả 302 | doi.org, DataCite | Khớp |
| Phiên bản | note: "bài viết dựa trên v1 (2026-09-15)" | Chỉ có v1 | trang abs | Khớp |

- **Phiên bản:** chỉ có v1. Bản v1 còn chỗ giữ chỗ (ghi chú L16–18).
- **Thu hồi / rút bài / đính chính:** không thấy.
  - Trang abs không có thông báo withdrawn.
  - Crossref updates: 0.
  - OpenAlex W7213527400: `is_retracted` = false.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 01:12 | Định vị lỗi bằng verifier là LLM; phát hiện online chỉ là hướng mở (tr. 11, 19) | Có, (8) | L24 (tr. 11): "A verifier reads a trajectory τ and predicts the first-mistake index"; L28–30 (tr. 19) | Kiểm thêm: khớp. Bài không dùng từ "online"; tr. 19 viết "it can be caught while a run is still in progress", nên "online" là diễn giải | Ủng hộ |
| 01:47 | Nhãn lỗi đầu tiên do người gán trên trajectory coding đã có ở Traverse, chỉ dùng cho định vị offline (tr. 7, 11) | Có, (8) | L122 (tr. 7); L24 (tr. 11) | — | Ủng hộ |
| 03:16 | Rahman et al. gán nhãn đúng/sai cho từng step và đánh dấu lỗi đầu tiên của mỗi run thất bại, trên SWE-bench, TerminalBench và BixBench (tr. 5, 9) | Có, (1) (cùng mức nói quá) | L150 (tr. 5): "each step labelled correct or incorrect and the first mistake of every failed run marked by hand"; L152 (tr. 9); L130 và L110 (tr. 7): phần BixBench chỉ có nhãn lỗi đầu | [chính] Khớp với tr. 5 và tr. 9 ("102 agentic science trajectories … with full step-level labels"). Nhưng tr. 7 viết: "agentic science is graded only on its final answer, so we annotate its first mistake but not every step". Nguồn tự mâu thuẫn | Ủng hộ một phần: vế "từng step" không đúng cho BixBench theo tr. 7 |
| 03:17 | Hai người gán độc lập, người thứ ba phân xử; κ = 0,73 về step (tr. 7) | Có, (2) | L122 (tr. 7) | [chính] Khớp: tr. 7 "on which step it is (κ = 0.73); a third annotator resolves disagreements" | Ủng hộ |
| 03:18 | Phần SWE/TB lấy một phần từ CodeTracer, nhãn từng step được "verify and standardize"; bốn scaffold SWE-agent, OpenHands, mini-SWE-agent, Terminus2, mà bài gọi là harness (tr. 6–7) | Có, (3) và (9) | L48 (tr. 6): "harnesses such as SWE-agent, OpenHands, mini-SWE-agent, and Terminus"; L110 (tr. 7); L258 (tr. 14) | Kiểm thêm: tr. 6 và tr. 7 khớp. Con số "bốn" và tên "Terminus2" nằm ở tr. 14: "all four harnesses we examine (mini-SWE-agent, OpenHands, Terminus2 and SWE-agent)" | Ủng hộ |
| 03:19 | Chỉ định vị offline bằng verifier LLM; online là hướng mở (tr. 11, 19) | Có, (4) | L24, L28–30 | Như 01:12 | Ủng hộ |
| 03:115 | Bảng 1: offline; có LLM; lỗi đầu tiên (hai người gán, người thứ ba phân xử); không có báo động; coding, CLI, khoa học; 4 scaffold (phần coding, CLI) | Có, (5) cùng (1)–(3) | L73: "Ngưỡng, báo động, bảo đảm thống kê: không thấy trong bài"; L37–40 (Bảng 6, tr. 30) | — | Ủng hộ (ô "không có báo động": phủ định, dựa trên ghi chú; phạm vi L12: tr. 1–37) |
| 09:25–26 | Một step chỉ là lỗi khi "sends the task away from any path that could still solve it" (tr. 7). Câu 26: chưa đối chiếu τ với nhãn Traverse vì bộ dữ liệu chưa có link công bố | Vế tr. 7 có ở (7). Vế "chưa đối chiếu" có ở (6), (7). Lý do "chưa có link công bố" thiếu trong citations.md | L84 (tr. 7); L159: "Link tải và giấy phép của bộ dữ liệu: không thấy trong bài. Trang abs cũng không có link … Chưa tra nơi khác." | [chính] Khớp nguyên văn tr. 7. Kiểm thêm 2026-10-24: tìm "traverse" trên HF datasets (17 kết quả) và GitHub không thấy bộ dữ liệu của Rahman et al. | Câu 25: ủng hộ. Câu 26: phủ định, dựa trên ghi chú, phạm vi là bài và trang abs; thiếu trong citations.md |

Ngoài ra:
- **Dạng trích tường thuật:** 03:16 "Rahman et al.": họ của tác giả đầu là Rahman, 18 tác giả nên dùng "et al.". Đúng.
- **Cột "Chương":** ghi 01, 03, 09, khớp đủ.
- **Ngoài danh sách, 02:66:** câu nêu điều về Traverse ("hai người gán độc lập", "một phần từ CodeTracer") nhưng không có khóa. Cột "Chương" của dòng này không có 02.

### Đề xuất sửa

- [Vừa] [bản thảo 03-cong-trinh-lien-quan.md:16; citations.md (1)]: tách phạm vi nhãn từng step khỏi phần BixBench.
  - Hiện tại: "Bộ Traverse của Rahman et al. gán nhãn đúng hoặc sai cho từng step và đánh dấu lỗi đầu tiên của mỗi run thất bại, trên SWE-bench, TerminalBench và BixBench [@rahman2026traverse, tr. 5, 9]."
  - Đề xuất: "Bộ Traverse của Rahman et al. đánh dấu lỗi đầu tiên của mỗi run thất bại trên SWE-bench, TerminalBench và BixBench, và gán nhãn đúng hoặc sai cho từng step; theo tác giả, phần BixBench chỉ có nhãn lỗi đầu tiên [@rahman2026traverse, tr. 5, 7, 9]."
  - Sửa (1) của citations.md tương ứng, kèm tr. 7.
  - Lý do: tr. 7 mâu thuẫn với tr. 9.
- [Vừa] [citations.md, dòng `rahman2026traverse`]: thêm mục cho lý do ở 09:26.
  - Đề xuất: "(10) Chương 09: bộ dữ liệu chưa có link công bố khi viết bài: khẳng định phủ định, căn cứ lượt đọc toàn văn v1 tr. 1–37 và trang abs (kiểm 2026-10-23); bài viết 'We release the benchmark…' (tr. 5) nhưng không cho link."
  - Lý do: bản thảo khẳng định điều này nhưng citations.md chưa ghi.
- [Nhẹ] [bản thảo 03-cong-trinh-lien-quan.md:18] (tùy chọn): `[@rahman2026traverse, tr. 6–7]` → `[@rahman2026traverse, tr. 6–7, 14]`.
  - Lý do: tr. 6 liệt kê harness với "such as" và ghi "Terminus"; số "bốn" và tên "Terminus2" ở tr. 14.
- [Nhẹ] [refs.bib `rahman2026traverse`]: thêm `primaryclass = {cs.LG}`.
  - Chuyển `note` tiếng Việt thành comment `% Giới thiệu bộ Traverse; bài viết dựa trên v1 (2026-09-15)`.
  - Lý do: `note` sẽ in ra danh mục tài liệu của bản LaTeX tiếng Anh.
- [Nhẹ] [bản thảo 02-nen-tang.md:66] (tùy chọn, ngoài danh sách): thêm `[@rahman2026traverse, tr. 6–7]` sau câu về Traverse, và thêm 02 vào cột "Chương". Có thể giữ tham chiếu chéo "mục 3.1" như hiện tại.

## `zhang2026longrca`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | 17 tên, Zhang, Yunfei … Pei, Dan | API arXiv (v4), DataCite và byline HTML v4: 17 tên, cùng thứ tự | API arXiv, DataCite, arxiv.org/html/2608.15242v4 | Khớp |
| Tiêu đề | {LongRCA} Bench: Root-Cause Localization in Long-Horizon Agent Trajectories | Giống hệt | API arXiv | Khớp |
| Năm | 2026 | v1 2026-08-15 | trang abs | Khớp |
| Nơi đăng | Preprint; `note` tiếng Việt | Không có journal_ref. Comment: "34 pages, 11 figures. Yunfei Zhang and Boyu Feng contributed equally. Changhua Pei is the corresponding author". Primary cs.AI. Crossref không có bản đăng | API arXiv, Crossref | Khớp |
| Volume/issue/trang | — | Không áp dụng | — | Không áp dụng |
| DOI/arXiv ID | 2608.15242; 10.48550/arXiv.2608.15242; không có primaryclass | DataCite findable, version 4; doi.org trả 302 | doi.org, DataCite | Khớp |
| Phiên bản | note: "Bài viết dựa trên v4 (2026-09-21)" | v1 08-15, v2 08-20, v3 08-21, v4 2026-09-21 (mới nhất) | trang abs | Khớp |

- **Phiên bản:** v4 là bản mới nhất, đã đọc.
- **Thu hồi / rút bài / đính chính:** không thấy.
  - Trang abs không có thông báo withdrawn.
  - Crossref updates: 0.
  - OpenAlex W7203726780: `is_retracted` = false.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 03:31 | Tìm step root-cause quyết định sớm nhất trên run thất bại, dùng toàn bộ lịch sử run (tr. 3) | Có, (1) | L20 (tr. 3): "retrospective failure attribution over completed failed executions, using the full history"; L48 (tr. 3) | [chính] Khớp: tr. 3 "The reference root r* is the earliest recorded step introducing a decisive error that is relevant to the failed execution" | Ủng hộ |
| 03:32 | Trên 310 cặp nhãn của trajectory gán nhiều lần, khớp chính xác 40,3% về step (tr. 4) | Có, (2) | L124–126; L211 (tr. 4) | [chính] Khớp: tr. 4 "The 294 multiply annotated trajectories yield 310 pairs: … step exact agreement is 40.3%" | Ủng hộ |
| 09:24 | Trên một bộ nhãn khác, hai người gán chỉ khớp chính xác 40,3% về step (tr. 4) | Có, (3) | Như trên; L113 (tr. 4): 22 người gán; L124: tính trước khi giải quyết bất đồng | Như 03:32 | Ủng hộ. "hai người gán" là cách nói theo cặp; nguồn có 22 người gán, 310 cặp |

Ngoài ra:
- **Dạng trích tường thuật:** không có câu nêu tên tác giả.
- **Cột "Chương":** ghi 03, 09, khớp đủ.

### Đề xuất sửa

- [Nhẹ] [refs.bib `zhang2026longrca`]: thêm `primaryclass = {cs.AI}`; chuyển `note` tiếng Việt thành comment `% Bài viết dựa trên v4 (2026-09-21)`, hoặc ghi `note = {Version 4}` nếu muốn in phiên bản.
- [Nhẹ] [bản thảo 09-tinh-hop-le.md:24] (tùy chọn):
  - Hiện tại: "hai người gán chỉ khớp chính xác 40,3% về step"
  - Đề xuất: "các cặp người gán chỉ khớp chính xác 40,3% về step (310 cặp)"
  - Lý do: tránh hiểu là chỉ có hai người gán (bài có 22 người; tr. 4).

## `fan2026agentprocessbench`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | 12 tên, Fan, Shengda … Lin, Yankai | Crossref (ACM): 12 tên, cùng thứ tự và chính tả ("Chen, Zhi-Yuan"), có ORCID. API arXiv (v2), DataCite và byline HTML v2: giống hệt | api.crossref.org; API arXiv; DataCite | Khớp |
| Tiêu đề | {AgentProcessBench}: Diagnosing Step-Level Process Quality in Tool-Using Agents | Crossref và arXiv giống hệt | Crossref, API arXiv | Khớp |
| Năm | 2026 | Crossref: published-online 2026-08-08, published-print 2026-08-09; arXiv v1 2026-03-15 | Crossref | Khớp |
| Nơi đăng | booktitle "Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2 (KDD '26)" | Crossref: type proceedings-article; container-title "Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2"; event "KDD '26", Jeju Island Republic of Korea; publisher ACM, New York, NY, USA. API arXiv không có journal_ref hay DOI; PDF v2 tr. 1 ghi DOI, KDD 2026, 9–13/8/2026 | Crossref; HTML/PDF v2 | Khớp |
| Volume/issue/trang | Không có | Crossref: page 8823–8834 (12 trang). PDF arXiv v2: 12 trang, đánh số 1–12 | Crossref | Thiếu trường `pages` |
| DOI/arXiv ID | doi 10.1145/3770855.3817494; eprint 2603.14465; không có primaryclass | doi.org trả 302 tới dl.acm.org/doi/10.1145/3770855.3817494. Trang ACM DL trả 403 (chặn Cloudflare), không tra được. DataCite 10.48550/arXiv.2603.14465 findable, version 2 | doi.org, Crossref, DataCite | Khớp; trang ACM không tra được |
| Phiên bản | citations.md: đã đọc arXiv v2 (2026-06-01) | arXiv v1 2026-03-15, v2 2026-06-01 (mới nhất); bản ACM 2026-08-08 | trang abs, Crossref | Đã đọc bản arXiv mới nhất; bản ACM chưa đối chiếu |
| ISBN (thêm) | — | PDF v2 tr. 1: "ISBN: 979-8-4007-2259-2/2026/08"; bản ghi Crossref không có ISBN | HTML v2 | Không bắt buộc |

- **Phiên bản:**
  - Bản ACM in sau arXiv v2 và chưa so nội dung, vì dl.acm.org trả 403.
  - Bản ACM tr. 8823–8834 có 12 trang, bằng số trang PDF v2.
  - Suy luận, chưa kiểm: nếu bố cục trùng, tr. N của v2 ứng với tr. 8822 + N của bản ACM.
- **Thu hồi / rút bài / đính chính:** không thấy.
  - Bản ghi Crossref không có `update-to` hay `updated-by`; `relation` rỗng.
  - `filter=updates:10.1145/3770855.3817494`: 0 kết quả.
  - OpenAlex W7196971042: `is_retracted` = false.
  - Trang abs arXiv: không có thông báo withdrawn.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 03:33 | Nhãn +1, 0, −1 cho từng step của agent dùng tool; bốn benchmark hỏi đáp và gọi tool; không có coding (tr. 2, 4) | Có, (1) | L20 (tr. 2): "ternary signal: +1 … 0 … −1"; L26 (tr. 4): HotpotQA, GAIA, BFCL, τ²-Bench; L28–31: không có task sửa mã, nhưng tr. 3 viết "code generation [14, 22]" ([22] là BFCL) | [chính] tr. 2 khớp. [chính] tr. 4 khớp: "We aggregate tasks from four established benchmarks: HotpotQA, GAIA, BFCL, and τ²-Bench" | Ủng hộ; vế "không có coding" là phủ định, dựa trên ghi chú (phạm vi L12: tr. 1–12) |
| 03:34 | Hai chuyên gia gán độc lập, κ = 0,767; một metric tìm step −1 đầu tiên (tr. 5–6) | Có, (2) và (3) | L112 (tr. 5); L72 (tr. 6) | [chính] Khớp: tr. 5 "labeled independently by two experts … Cohen’s κ of 0.767". Kiểm thêm: tr. 6 "we identify the first step labeled as −1" | Ủng hộ |

Ngoài ra:
- **Dạng trích tường thuật:** không có câu nêu tên tác giả.
- **Cột "Chương":** ghi 03, khớp.

### Đề xuất sửa

- [Vừa] [refs.bib và citations.md `fan2026agentprocessbench`]: trang trích (tr. 2, 4, 5–6) theo arXiv v2, trong khi mục BibTeX trỏ bản ACM (tr. 8823–8834).
  - Cần ghi rõ cơ sở số trang. Đề xuất thêm vào comment refs.bib và cột "Tài liệu": "Số trang trích theo arXiv 2603.14465v2 (tr. 1–12); bản ACM tr. 8823–8834 (Crossref) chưa đối chiếu: dl.acm.org trả 403 ngày 2026-10-24."
  - Cách khác: sau khi đối chiếu bản ACM, đổi số trang trích sang trang ACM.
  - Lý do: người đọc tra "tr. 5" trong kỷ yếu KDD sẽ không thấy trang này.
- [Nhẹ] [refs.bib `fan2026agentprocessbench`]: thêm các trường sau.
  - `pages = {8823--8834}`, `publisher = {ACM}`, `address = {New York, NY, USA}`, `primaryclass = {cs.AI}`.
  - Tùy chọn: `isbn = {979-8-4007-2259-2}` (theo PDF v2 tr. 1; Crossref không ghi).
  - Nguồn: Crossref (tra 2026-10-24).
- [Nhẹ] [citations.md, cột "Tài liệu" của `fan2026agentprocessbench`]: thêm "tr. 8823–8834 (theo Crossref)".
- [Nhẹ] [bản thảo 03-cong-trinh-lien-quan.md:33] (tùy chọn):
  - Hiện tại: "không có coding"
  - Đề xuất: "không có task sửa mã của coding agent"
  - Lý do: phần tổng quan của bài (tr. 3) xếp BFCL [22] cạnh SWE-bench [14] dưới "code generation". Reviewer có thể vin vào câu này nếu bản thảo viết quá tuyệt đối.

## `feng2026conformal`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Feng, Naihe; Sui, Yi; Hou, Shiyi; Wu, Ga; Cresswell, Jesse C. | API arXiv, DataCite và byline HTML v1: giống hệt, cùng thứ tự | API arXiv, DataCite, HTML v1 | Khớp |
| Tiêu đề | Conformal Agent Error Attribution | Giống hệt | API arXiv | Khớp |
| Năm | 2026 | v1 2026-05-07 | trang abs | Khớp |
| Nơi đăng | Preprint | Không có journal_ref. Comment "10 pages". Primary cs.LG (thêm cs.MA). PDF ghi "Preprint." | API arXiv | Khớp |
| Volume/issue/trang | — | Không áp dụng | — | Không áp dụng |
| DOI/arXiv ID | 2605.06788; 10.48550/arXiv.2605.06788; không có primaryclass | DataCite findable, version 1; doi.org trả 302 | doi.org, DataCite | Khớp |
| Phiên bản | citations.md: đã đọc v1 | Chỉ có v1 | trang abs | Khớp |

- **Phiên bản:** chỉ có v1.
- **Thu hồi / rút bài / đính chính:** không thấy.
  - Trang abs không có thông báo withdrawn.
  - Crossref updates: 0.
  - OpenAlex W7160867429: `is_retracted` = false.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 03:35 | Feng et al. dùng split conformal dựng đoạn step liên tiếp chứa lỗi quyết định, coverage biên, chỉ trên trajectory đã thất bại của hệ đa agent (tr. 2–5, 15) | Có, (1) và (2) | L241 (tr. 2): "guaranteed to contain the decisive error"; L21 (tr. 3); L53–55 (tr. 4); L78 (tr. 5); L89 (tr. 15): "coverage is valid marginally" | [chính] tr. 3 khớp: "an agent trajectory which has failed to complete the desired task". [chính] tr. 5 và tr. 15 khớp: Theorem 3.4 lấy q̂ là phân vị ⌈(n+1)(1−α)⌉/n của điểm hiệu chỉnh, kèm "valid marginally". Bài không dùng cụm "split conformal"; thủ tục là phân vị trên tập hiệu chỉnh tách riêng, tức split conformal theo cách gọi thông dụng | Ủng hộ |

Ngoài ra:
- **Dạng trích tường thuật:** "Feng et al.": họ của tác giả đầu là Feng, 5 tác giả nên dùng "et al.". Đúng.
- **Câu 03:37 (sau, cùng ý):** "đọc cả trajectory sau khi run kết thúc" là đúng với bài này (ghi chú L19–25).
- **Cột "Chương":** ghi 03, khớp.

### Đề xuất sửa

- [Nhẹ] [refs.bib `feng2026conformal`]: thêm `primaryclass = {cs.LG}`.

## `esfandyaridoulabi2026disentangling`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | EsfandyariDoulabi, Mohsen; Arkoh, Lawrence; Tadesse, Biruk; Patel, Vaishvi; Sharma, Mehul; d'Amorim, Marcelo; Assunção, Wesley | API arXiv và DataCite: giống hệt, gồm cả "Assunção" (ç, ã). Byline HTML v1 ghi "d’Amorim" (dấu nháy cong) | API arXiv, DataCite, HTML v1 | Khớp |
| Tiêu đề | Disentangling Task Difficulty from Run-Level Failure in Agent Failure Prediction | Giống hệt | API arXiv | Khớp |
| Năm | 2026 | v1 2026-10-04 | trang abs | Khớp |
| Nơi đăng | Preprint | Không có journal_ref; primary cs.LG (thêm cs.SE); Crossref không có bản đăng | API arXiv, Crossref | Khớp |
| Volume/issue/trang | — | Không áp dụng | — | Không áp dụng |
| DOI/arXiv ID | 2610.05572; 10.48550/arXiv.2610.05572; không có primaryclass | DataCite findable, version 1; doi.org trả 302 | doi.org, DataCite | Khớp |
| Phiên bản | citations.md: đã đọc v1 | Chỉ có v1 | trang abs | Khớp |

- **Phiên bản:** chỉ có v1.
- **Thu hồi / rút bài / đính chính:** không thấy.
  - Trang abs không có thông báo withdrawn.
  - Crossref updates: 0.
  - OpenAlex W7220649427: `is_retracted` = false.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 03:101 | AUROC gộp có thể phản ánh khác biệt tỷ lệ thất bại giữa task hơn là giữa run cùng task; hơn 99,93% cặp dương–âm thuộc hai cặp (model, task) khác nhau (tr. 1–2) | Có, (1) và (2) | L217 (tr. 1): "more than 99.93% of the underlying positive–negative pairs are cross-unit"; L190 (tr. 2) | [chính] Khớp: tr. 1 nguyên văn; tr. 2 "distinguish tasks with different baseline failure rates rather than distinguish successful and failed executions of the same task" | Ủng hộ |
| 08:45 | Khuyến nghị báo AUROC trong cùng cặp (model, task) bên cạnh AUROC gộp (tr. 5, 17) | Có, (3) | L62 (tr. 5): "We define a unit as a (model, task) pair."; L192 (tr. 17) | [chính] Khớp: tr. 17 "We recommend reporting within-unit AUROC, the same-unit pair weight, and the pooled–within gap alongside the aggregate score." [chính] Khớp: tr. 5 câu định nghĩa đơn vị | Ủng hộ |
| 09:41 | Chỉ số mà Disentangling khuyến nghị (tr. 17) | Có, (4) | L192 | Như 08:45 | Ủng hộ |

Ngoài ra:
- **Dạng trích tường thuật:** bài gọi tài liệu theo tiêu đề rút gọn "Disentangling", không theo tên tác giả.
- **Cột "Chương":** ghi 03, 08, 09, khớp đủ.

### Đề xuất sửa

- [Nhẹ] [refs.bib `esfandyaridoulabi2026disentangling`]: thêm `primaryclass = {cs.LG}`.
  - Tùy chọn: viết `Assun{\c{c}}{\~a}o` thay cho ký tự UTF-8, để an toàn với BibTeX 8-bit. LaTeX từ 2018 mặc định UTF-8, nên đây chỉ là phòng hờ.

## `shen2026prefixvalues`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Shen, Bingyu; Tang, Jiaqi; Wei, Lan; Sheng, Yi; Li, J. Jenny; Li, Boyang | API arXiv, DataCite và byline HTML v1: giống hệt, cùng thứ tự | API arXiv, DataCite, HTML v1 | Khớp |
| Tiêu đề | Executable Prefix Values for Locating Agent Failures | Giống hệt | API arXiv | Khớp |
| Năm | 2026 | v1 2026-10-13 | trang abs | Khớp |
| Nơi đăng | Preprint | Không có journal_ref. Comment "46 pages, 12 figures, 60 tables". Primary cs.AI. Crossref không có bản đăng | API arXiv, Crossref | Khớp |
| Volume/issue/trang | — | Không áp dụng | — | Không áp dụng |
| DOI/arXiv ID | 2610.17633; 10.48550/arXiv.2610.17633; không có primaryclass | DataCite findable, version 1; doi.org trả 302 | doi.org, DataCite | Khớp |
| Phiên bản | citations.md: đã đọc v1 | Chỉ có v1 | trang abs | Khớp |

- **Phiên bản:** chỉ có v1.
- **Thu hồi / rút bài / đính chính:** không thấy.
  - Trang abs không có thông báo withdrawn.
  - Crossref updates: 0.
  - OpenAlex W7221810942: `is_retracted` = false.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 03:102 | Ước xác suất thành công từ mỗi step bằng cách chạy lại agent. Ở 66% nhãn "lỗi đầu tiên" của LLM giám khảo, xác suất không giảm tại step được gán. Trên 40 trajectory do một người gán, một phần nhãn nằm sau điểm không quay lại, tức step sớm nhất có xác suất được chứng nhận dưới một ngưỡng nhỏ (tr. 1–2, 4–5, 25) | Có, (1)–(4) | L197 (tr. 1); L21 (tr. 2); L54 (tr. 4): Wilson, ϵ = 0,15; L85 (tr. 5); L94 (tr. 25): "10 after the point of no return" | [chính] Khớp: tr. 1 "For 66% of the labels, the agent’s success probability does not drop at the labeled step" (lặp lại ở tr. 2). [chính] Khớp: tr. 25 "2 of the 23 labels fall inside the decisive interval, 10 after the point of no return". Kiểm thêm: tr. 4 Wilson một phía 95% dưới ϵ = 0.15; tr. 5 "labelled the same 40 trajectories" | Ủng hộ |
| 08:53 | Mốc là step quyết định, nơi xác suất thành công giảm nhiều nhất, ước bằng cách chạy lại agent từ trạng thái trung gian; bên cạnh điểm không quay lại (tr. 2–3) | Có, (5) và (7) | L42–45; L21 (tr. 2) | [chính] Khớp: tr. 3 "t* = arg max_t Δ_t"; tr. 2 "restarting the agent from reconstructed intermediate states of its real trajectory" | Ủng hộ |
| 09:27 | Nhãn lỗi đầu tiên của LLM hay của một người gán nhiều khi không trùng step mà xác suất thành công giảm (tr. 1, 5) | Có, (6) | L197 (tr. 1); L96 (tr. 5): "V does not drop at 9/12 of the probed labels of the model and 5/10 of the human’s" | Kiểm thêm: khớp tr. 5 | Ủng hộ |

Ngoài ra:
- **Dạng trích tường thuật:** bài gọi tài liệu theo tiêu đề, không theo tên tác giả.
- **Cột "Chương":** ghi 03, 08, 09, khớp đủ.

### Đề xuất sửa

- [Nhẹ] [refs.bib `shen2026prefixvalues`]: thêm `primaryclass = {cs.AI}`.

## `kim2026adaptive`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Kim, Nayoung; Mancenido, Mickey; Liu, Huan | API arXiv, DataCite và byline HTML v1: giống hệt | API arXiv, DataCite, HTML v1 | Khớp |
| Tiêu đề | Adaptive Triggering for Bias Correction in {LLM} Reasoning | Giống hệt | API arXiv | Khớp |
| Năm | 2026 | v1 2026-08-26 | trang abs | Khớp |
| Nơi đăng | Preprint | Không có journal_ref. Comment "10 pages, 6 figures, Under review". Primary cs.CL. Crossref không có bản đăng | API arXiv, Crossref | Khớp |
| Volume/issue/trang | — | Không áp dụng | — | Không áp dụng |
| DOI/arXiv ID | 2608.25379; 10.48550/arXiv.2608.25379; không có primaryclass | DataCite findable, version 1; doi.org trả 302 | doi.org, DataCite | Khớp |
| Phiên bản | citations.md: đã đọc v1 | Chỉ có v1 | trang abs | Khớp |

- **Phiên bản:** chỉ có v1.
- **Thu hồi / rút bài / đính chính:** không thấy.
  - Trang abs không có thông báo withdrawn.
  - Crossref updates: 0.
  - OpenAlex W7204484568: `is_retracted` = false.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 03:76 | Kim et al. cộng dồn tín hiệu thiên kiến từng bước bằng CUSUM để chọn lúc chèn bước tự sửa trên BBQ; (k, h) chọn theo mục tiêu downstream thay vì tỷ lệ kích hoạt giả (tr. 1, 3–4) | Có, (1) và (2) | L21 (tr. 1): "A per-step bias signal updates a CUSUM statistic"; L71–74 (tr. 3); L26 (tr. 4): BBQ; L102 (tr. 3): "rather than a proxy false-trigger rate" | [chính] Khớp nguyên văn tr. 3. [chính] Khớp: tr. 1–3 "S_t = max(0, S_{t−1} + b_t − k)"; tr. 4 "we insert a reflection message before the next reasoning step". "Bước tự sửa" là diễn giải của "reflection message / targeted correction" | Ủng hộ |

Ngoài ra:
- **Dạng trích tường thuật:** "Kim et al.": họ của tác giả đầu là Kim, 3 tác giả nên dùng "et al.". Đúng.
- **Câu 03:82 (không có khóa):** "Kim et al. dùng CUSUM để quyết định lúc can thiệp" nhất quán với nguồn.
- **Cột "Chương":** ghi 03, khớp.

### Đề xuất sửa

- [Nhẹ] [refs.bib `kim2026adaptive`]: thêm `primaryclass = {cs.CL}`.

## `gandhi2025sweprm`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Gandhi, Shubham; Tsay, Jason; Ganhotra, Jatin; Kate, Kiran; Rizk, Yara | API arXiv (v2), DataCite và byline HTML v2: giống hệt | API arXiv, DataCite, HTML v2 | Khớp |
| Tiêu đề | When Agents go Astray: Course-Correcting {SWE} Agents with {PRMs} | Giống hệt, kể cả "go" viết thường | API arXiv | Khớp |
| Năm | 2025 | v1 2025-09-02 | trang abs | Khớp |
| Nơi đăng | @misc; `note` tiếng Việt ghi NeurIPS 2025 Workshop SEA | API arXiv: không có comment, không có journal_ref; primary cs.AI (thêm cs.SE). Chân trang PDF v2 tr. 1 (pdftotext): "39th Conference on Neural Information Processing Systems (NeurIPS 2025) Workshop: Scaling Environments for Agents (SEA)". Crossref không có bản đăng | API arXiv; arxiv.org/pdf/2509.02360v2; Crossref | Khớp |
| Volume/issue/trang | — | Không áp dụng | — | Không áp dụng |
| DOI/arXiv ID | 2509.02360; 10.48550/arXiv.2509.02360; không có primaryclass | DataCite findable, version 2; doi.org trả 302 | doi.org, DataCite | Khớp |
| Phiên bản | note: "Bài viết dựa trên v2 (2025-10-21)" | v1 2025-09-02, v2 2025-10-21 (mới nhất) | trang abs | Khớp |

- **Phiên bản:** v2 là bản mới nhất, đã đọc.
- **Thu hồi / rút bài / đính chính:** không thấy.
  - Trang abs không có thông báo withdrawn.
  - Crossref updates: 0.
  - OpenAlex W4416711632: `is_retracted` = false.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 03:73 | SWE-PRM prompt một LLM có sẵn làm PRM, gọi mỗi 5 step để sửa hướng SWE-agent, và chỉ báo tỷ lệ giải (tr. 5–7) | Có, (1) và (2). (2) ghi "Chỉ báo tỷ lệ giải", cùng mức nói quá | L45 (tr. 5); L43 (tr. 6): "invoked every n = 5 steps"; L63–65 và L87–90 (tr. 6): metric gồm Resolution Rate, Patch Generation Rate, Average Steps, Cost | [chính] Khớp: tr. 5 "serialized into a structured text prompt"; tr. 7 "Do off-the-shelf SWE-PRMs improve performance…". [chính] Khớp: tr. 6 "the PRM is invoked every n = 5 steps". [chính] Vế "chỉ báo tỷ lệ giải": không tìm thấy. Tr. 6 định nghĩa bốn đại lượng: Resolution Rate, Patch Generation Rate, Average Steps, Cost; Bảng 2–3 (tr. 7) báo cả bốn | Ủng hộ một phần / nói quá: lõi đúng (không đánh giá theo nhãn step), nhưng vế "chỉ … tỷ lệ giải" trái với tr. 6–7 |

Ngoài ra:
- **Dạng trích tường thuật:** tài liệu được gọi theo tên phương pháp ("SWE-PRM"), không theo tên tác giả.
- **Cột "Chương":** ghi 03, khớp.

### Đề xuất sửa

- [Vừa] [bản thảo 03-cong-trinh-lien-quan.md:73; citations.md (2)]: sửa vế "chỉ báo tỷ lệ giải".
  - Bản thảo, hiện tại: "… và chỉ báo tỷ lệ giải [@gandhi2025sweprm, tr. 5–7]."
  - Bản thảo, đề xuất: "… và chỉ đánh giá theo kết cục run (tỷ lệ giải, tỷ lệ sinh patch, số step trung bình, chi phí), không theo nhãn step [@gandhi2025sweprm, tr. 5–7]."
  - citations.md (2), hiện tại: "Chỉ báo tỷ lệ giải, không đánh giá theo nhãn bước (tr. 6–7)."
  - citations.md (2), đề xuất: "Chỉ đánh giá theo kết cục run và chi phí (tỷ lệ giải, tỷ lệ sinh patch, số bước, chi phí; tr. 6–7), không đánh giá theo nhãn bước."
  - Xếp Vừa, không phải Nặng, vì lõi của khẳng định đúng: bài không đánh giá theo nhãn step.
- [Nhẹ] [refs.bib `gandhi2025sweprm`]: thêm `primaryclass = {cs.AI}`.
  - Thay `note` tiếng Việt bằng `note = {NeurIPS 2025 Workshop on Scaling Environments for Agents (SEA)}`.
  - Chuyển "bài viết dựa trên v2 (2025-10-21)" thành comment `%`.
  - Lý do: `note` in ra danh mục của bản tiếng Anh.

## Tổng hợp nhóm 1

### 1. Bảng đếm

| Hạng mục | Kết quả |
|---|---|
| Số khóa | 10 |
| Metadata: khớp / lệch / không tra được | 9 / 1 / 0. Khóa lệch: `li2026codetracer`, tác giả so với byline v3. Trang ACM DL của `fan2026agentprocessbench` trả 403, nhưng Crossref đủ để kiểm |
| Vị trí trích: ủng hộ / một phần / không thấy | 53 / 2 / 0, trên 55 vị trí. Hai vị trí một phần: 03:16 (Traverse, BixBench) và 03:73 (SWE-PRM, "chỉ báo tỷ lệ giải") |
| Số chỗ thiếu trong citations.md | 2 trong danh sách vị trí: định nghĩa ba mốc ở 03:21–25 (zhao) và lý do "chưa có link công bố" ở 09:26 (rahman). Thêm 1 ngoài danh sách: 08:58 (zhao, t_commit ↔ t_lock) |
| Đối chiếu toàn văn: khớp / không tìm thấy / không tra được | 26 / 1 / 0, trên 27 khẳng định chính. Ngoài ra đã kiểm thêm khoảng 25 câu, đều khớp. README repo FaaP (PL:220) không tra được vì repo 404, nhưng đây là nguồn ngoài bài |
| Thu hồi / rút bài / đính chính | 0. Không có thông báo withdrawn; OpenAlex `is_retracted` = false cho cả 11 DOI; Crossref không có update notice |
| Dạng trích tường thuật | 3 chỗ (Rahman et al., Feng et al., Kim et al.), đều đúng |
| Cột "Chương" | Khớp cho cả 10 khóa |

### 2. Danh sách đề xuất sửa theo mức

**Nặng (0):** không có.

**Vừa (8):**
1. [refs.bib; citations.md] `li2026codetracer`: danh sách tác giả có 16 tên, trong khi byline v3 (bản đã đọc) có 17, thêm Zizheng Zhan sau Ken Deng. v1, v2, metadata arXiv/DataCite và citation của card HF có 16. User chọn phương án A hay B (chi tiết ở mục của khóa).
2. [citations.md (2)] `zhao2026faap`: thêm định nghĩa t_err, t_lock, t_obs mà 03:23–25 nêu (tr. 4).
3. [bản thảo 11-khai-bao.md:22–23; phu-luc.md:220; citations.md (6), (7)] `zhao2026faap`: repo nhãn trả 404 ngày 2026-10-24. Ghi ngày truy cập và tình trạng; câu về README không còn kiểm nguyên văn được.
4. [bản thảo 08-thao-luan.md:58; citations.md (3)] `zhao2026faap` (ngoài danh sách vị trí): "t_commit, mốc ứng với t_lock" lấy từ README, không có trong bài. Thêm lời rào hoặc tham chiếu phụ lục E.
5. [bản thảo 03-cong-trinh-lien-quan.md:16; citations.md (1)] `rahman2026traverse`: phần BixBench chỉ có nhãn lỗi đầu tiên theo tr. 7; tr. 9 nói ngược lại. Viết lại câu và thêm tr. 7.
6. [citations.md] `rahman2026traverse`: thêm mục cho 09:26, "bộ dữ liệu chưa có link công bố" (phủ định, phạm vi là bài v1 và trang abs).
7. [refs.bib; citations.md] `fan2026agentprocessbench`: trang trích theo arXiv v2 nhưng mục BibTeX là bản ACM (tr. 8823–8834). Ghi rõ cơ sở số trang hoặc đổi sang trang ACM sau khi đối chiếu.
8. [bản thảo 03-cong-trinh-lien-quan.md:73; citations.md (2)] `gandhi2025sweprm`: "chỉ báo tỷ lệ giải" nói quá. Bài báo cáo tỷ lệ giải, tỷ lệ sinh patch, số step, chi phí (tr. 6–7).

**Nhẹ (15):**
1. [bản thảo 04-bai-toan.md:18] `li2026codetracer` (tùy chọn): thêm "tr. 6, 11".
2. [refs.bib] `zhao2026faap`: `primaryclass = {cs.SE}`.
3. [refs.bib] `rahman2026traverse`: `primaryclass = {cs.LG}`; chuyển `note` tiếng Việt thành comment.
4. [bản thảo 03-cong-trinh-lien-quan.md:18] `rahman2026traverse` (tùy chọn): thêm tr. 14, nơi có "all four harnesses … Terminus2".
5. [bản thảo 02-nen-tang.md:66] `rahman2026traverse` (tùy chọn, ngoài danh sách): câu về Traverse không có khóa; có thể thêm khóa và chương 02 vào cột "Chương".
6. [refs.bib] `zhang2026longrca`: `primaryclass = {cs.AI}`; chuyển `note` tiếng Việt thành comment.
7. [bản thảo 09-tinh-hop-le.md:24] `zhang2026longrca` (tùy chọn): "hai người gán" thành "các cặp người gán (310 cặp)".
8. [refs.bib] `fan2026agentprocessbench`: thêm `pages = {8823--8834}`, `publisher = {ACM}`, `address = {New York, NY, USA}`, `primaryclass = {cs.AI}`; tùy chọn `isbn`.
9. [citations.md] `fan2026agentprocessbench`: thêm "tr. 8823–8834 (theo Crossref)" vào cột "Tài liệu".
10. [bản thảo 03-cong-trinh-lien-quan.md:33] `fan2026agentprocessbench` (tùy chọn): "không có coding" thành "không có task sửa mã của coding agent".
11. [refs.bib] `feng2026conformal`: `primaryclass = {cs.LG}`.
12. [refs.bib] `esfandyaridoulabi2026disentangling`: `primaryclass = {cs.LG}`; tùy chọn `Assun{\c{c}}{\~a}o`.
13. [refs.bib] `shen2026prefixvalues`: `primaryclass = {cs.AI}`.
14. [refs.bib] `kim2026adaptive`: `primaryclass = {cs.CL}`.
15. [refs.bib] `gandhi2025sweprm`: `primaryclass = {cs.AI}`; `note` tiếng Anh cho SEA; phiên bản chuyển thành comment.

**Ghi chú chung, chưa kiểm:** chưa biên dịch thử với `.bst` của template sn-jnl, nên chưa biết các trường `eprint`, `archiveprefix`, `primaryclass` và `note` sẽ hiển thị ra sao. Nên biên dịch thử một lần trước khi chốt định dạng.
