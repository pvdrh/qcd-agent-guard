# Kiểm trích dẫn — nhóm 4

Ngày tra: 2026-10-24. Phạm vi: 12 khóa, 43 vị trí trích. Vị trí lấy bằng `grep -n "@<key>"` trên `manuscript/vi/*.md` và `manuscript/tables/*.md`; các bảng không có vị trí nào; danh sách vị trí khớp đúng danh sách được giao.

Ghi chú chung về cách tra:
- Nguồn đã dùng:
  - Crossref: `works/<doi>` cho mọi DOI không phải arXiv; `works?filter=updates:<doi>` để tìm thông báo đính chính hay thu hồi.
  - doi.org: mã HTTP của 13 DOI.
  - arXiv: API, trang abs (lịch sử phiên bản), `arxiv.org/bibtex`, `arxiv.org/html`.
  - DataCite cho 3 DOI arXiv; PMLR (mục lục v60, trang bài và BibTeX của v60, v206); Springer (trang sách, trang chương); OpenAlex.
- Không truy cập được (2026-10-24):
  - Project Euclid: trang chặn bot Incapsula ("Request unsuccessful"), cả trang `.full` lẫn link `download/pdf_1`.
  - JSTOR: trang "Client Challenge", cả qua curl lẫn WebFetch.
  - tandfonline.com: HTTP 403.
  - DBLP API: trang "Making sure you're not a bot!".
  - Máy chủ trang tác giả Moustakides (`www.ssp.ece.upatras.gr`): curl hết thời gian (mã 28).
  - nowpublishers.com: chuyển hướng 301 sang emerald.com, ngoài danh sách nguồn được phép, nên không mở tiếp.
- Đối chiếu toàn văn:
  - Tải mới 5 PDF arXiv (1604.04173v2, 2107.07511v6, 1706.03415v1, 2302.00250v1, 2210.17312v6) và bản JASA trên trang tác giả (`stat.cmu.edu/~ryantibs/papers/conformal-jasa.pdf`).
    - MD5 của 6 file trùng các bản trong `paper/related-v2/`.
    - Trích chữ bằng pdftotext và PyMuPDF. Với 1706.03415v1, 2302.00250v1, 2210.17312v6 dùng thêm bản HTML của arXiv (công thức lấy từ thuộc tính alttext).
  - Lorden 1971, Moustakides 1986: Project Euclid bị chặn, nên đã xem ảnh trang của hai bản quét lưu trong repo.
    - `paper/related-v2/lorden1971/LORams71.pdf`, bản của CaltechAUTHORS; MD5 5061d60e5cb653433bc0fa83b635e26f, trùng MD5 ghi ở nen-tang.md:75.
    - `paper/related-v2/moustakides1986/seq1986.pdf`, bản lưu Wayback của link trên trang tác giả; hôm nay không tải lại được.
    - Hai bản này không lấy độc lập từ Project Euclid.
  - PMLR: tải PDF bản đăng của Volkhonskiy et al. (v60) và Wu et al. (v206) để so số hiệu.
- Dữ liệu tải về: `C:/Users/duydz/AppData/Local/Temp/claude/e--paper-ai/62a6c335-8b30-4dc9-94c5-dbeb0fbec27f/scratchpad/cc-dl-b4/`.
- "Ủng hộ (chỉ tên)": bản thảo chỉ dùng tên thủ tục; không có câu gốc để đối chiếu và không cần.
- "Ghi chú đọc" trong bảng là đường dẫn tương đối từ `docs/2026-10-23-related-work-v2/`.
- "tr." của ghi chú đọc:
  - Lorden, Moustakides: trang tạp chí, quy từ trang PDF theo công thức trong ghi chú.
  - Lei: trang bản JASA trên trang tác giả.
  - Các tài liệu arXiv: trang PDF.

## `lorden1971`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Lorden, G. | G. Lorden | Crossref; trang đầu bản quét (tr. 1897) | khớp |
| Tiêu đề | Procedures for Reacting to a Change in Distribution | Procedures for Reacting to a Change in Distribution | Crossref | khớp |
| Năm | 1971 | 1971-12 (published-print) | Crossref | khớp |
| Nơi đăng | The Annals of Mathematical Statistics | The Annals of Mathematical Statistics; Institute of Mathematical Statistics | Crossref | khớp |
| Volume/issue/trang | 42(6), 1897--1908 | 42, 6, 1897-1908 | Crossref | khớp |
| DOI/arXiv ID/URL | 10.1214/aoms/1177693055 | 10.1214/aoms/1177693055; doi.org 302 → projecteuclid.org/euclid.aoms/1177693055 | Crossref; doi.org | khớp, DOI phân giải |
| Phiên bản | bản tạp chí | chỉ có bản tạp chí | Crossref | khớp |

- Phiên bản:
  - Bản tạp chí là bản duy nhất.
  - Ghi chú đọc dùng bản quét bản in: trang PDF N = trang tạp chí 1896 + N. Đã kiểm trên ảnh: PDF tr. 1 = 1897, tr. 2 = 1898, tr. 5 = 1901.
- Thu hồi / rút bài / đính chính: không thấy.
  - Crossref không có `update-to`, `updated-by`, `relation`.
  - `filter=updates` trả 0 kết quả.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 02-nen-tang.md:8 | Quan sát độc lập; f₀ trước m, f₁ từ m; f₀, f₁ đã biết, m chưa biết (tr. 1897) | có, mục (1) | nen-tang.md:92–93, tr. 1897: "X_1, X_2, … độc lập; F0 và F1 đã biết; m chưa biết" | khớp, tr. 1897: "independent random variables … Both F₀ and F₁ are known but m is unknown" | ủng hộ |
| 02-nen-tang.md:9 | Ē₁N = sup_m ess sup E_m[(N − m + 1)⁺ \| X_1, …, X_{m−1}] (eq. (1), tr. 1897) | có, mục (2) | nen-tang.md:82–83, eq. 1, tr. 1897 | khớp: eq. (1), tr. 1897; tác giả gọi đây là tiêu chí kiểu "minimax" | ủng hộ |
| 02-nen-tang.md:10 | Ràng buộc E₀N ≥ γ; E₀N là ARL₀ (tr. 1897–1898) | có, mục (2) | nen-tang.md:84 (tr. 1897); nen-tang.md:56 (tr. 1898): "Page gọi E0N và E1N là average run length (A.R.L.)" | khớp. Tr. 1897: "a condition of the form E₀N ≥ γ". Tr. 1898: "which he called the average run length (A.R.L.) under P₀ and P₁" | ủng hộ |
| 02-nen-tang.md:13 | Thủ tục Page: T_n = max(0, T_{n−1} + LLR), báo động khi vượt ngưỡng (eq. (2)–(3)) | có, mục (3) | nen-tang.md:85 và :55, eq. 2–3, tr. 1897–1898 | khớp. Eq. (2), tr. 1897: "stop the first time T_n > γ". Eq. (3), tr. 1898: T_n = (T_{n−1} + log f₁(X_n)/f₀(X_n))⁺ | ủng hộ |
| 02-nen-tang.md:15 | n(γ) ~ log γ / I₁, với I₁ < ∞; thủ tục Page đạt cận này tiệm cận ("Theorem 3 và đoạn Remark ngay trước, tr. 1901") | có, mục (4) | nen-tang.md:88–91; nen-tang.md:100, tr. 1901: "Theorem 3 establishes that this is asymptotically the best one can do." | Theorem 3, tr. 1901: khớp nguyên văn. Câu về thủ tục Page không nằm trong đoạn "REMARK.", vốn nói về N = min(N_1, …, N_k). Câu đó nằm ở đoạn kế tiếp, ngay trước Theorem 3: "Applying Theorem 2, we obtain an N* (Page's procedure) satisfying E₀N* ≥ α⁻¹ and Ē₁N* asymptotically at most \|log α\|/I₁" | ủng hộ; locator "đoạn Remark" chưa chính xác |
| 02-nen-tang.md:17 | Ba điều kiện: quan sát độc lập; f₀, f₁ đã biết; ràng buộc qua kỳ vọng thời điểm dừng trên dãy không giới hạn, không qua xác suất báo động trong dãy hữu hạn (tr. 1897) | có, mục (5); ghi rõ vế cuối đọc từ eq. (1) và ràng buộc E₀N ≥ γ | nen-tang.md:92–94 | khớp ba điều kiện, tr. 1897. Vế "không qua xác suất …" là suy luận, không phải câu của tác giả | ủng hộ |
| 09-tinh-hop-le.md:40 | Bài toán không thỏa điều kiện của kết quả tối ưu cho CUSUM (không có locator) | có, mục (6) | nen-tang.md:92–94 | như 02:17 | ủng hộ |

- Dạng tường thuật: 02:9 và 02:15 viết "Lorden", khớp họ của tác giả duy nhất; câu không ghi năm.
- Cột "Chương": "02, 09", đủ.

### Đề xuất sửa

- [Nhẹ] [bản thảo 02-nen-tang.md:15]: "[@lorden1971, Theorem 3 và đoạn Remark ngay trước, tr. 1901]" → "[@lorden1971, Theorem 3 và đoạn ngay trước, tr. 1901]" (Ở tr. 1901 của bản quét, đoạn "REMARK." nói về N = min(N_1, …, N_k). Câu "Applying Theorem 2, we obtain an N* (Page's procedure) …" nằm ở đoạn kế tiếp, ngay trước Theorem 3.)
- [Nhẹ] [citations.md, dòng lorden1971, mục (4)]: "đoạn Remark ngay trước cho thấy thủ tục Page đạt cận này tiệm cận" → "đoạn ngay trước Theorem 3 (sau đoạn REMARK) cho thấy thủ tục Page đạt cận này tiệm cận" (cùng bằng chứng; ghi chú nen-tang.md:91 cũng dùng chữ "Đoạn Remark").

## `moustakides1986`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Moustakides, George V. | George V. Moustakides | Crossref; trang đầu bản quét (tr. 1379) | khớp |
| Tiêu đề | Optimal Stopping Times for Detecting Changes in Distributions | Optimal Stopping Times for Detecting Changes in Distributions | Crossref | khớp |
| Năm | 1986 | 1986-12-01 | Crossref | khớp |
| Nơi đăng | The Annals of Statistics | The Annals of Statistics; Institute of Mathematical Statistics | Crossref | khớp |
| Volume/issue/trang | 14(4), 1379--1387 | 14, 4, 1379-1387 | Crossref | khớp |
| DOI/arXiv ID/URL | 10.1214/aos/1176350164 | 10.1214/aos/1176350164; doi.org 302 → projecteuclid.org/journals/annals-of-statistics/volume-14/issue-4/…/10.1214/aos/1176350164.full | Crossref; doi.org | khớp, DOI phân giải |
| Phiên bản | bản tạp chí | chỉ có bản tạp chí | Crossref | khớp |

- Phiên bản:
  - Ghi chú đọc dùng bản quét bản in: trang PDF N = trang tạp chí 1378 + N.
  - Đã kiểm trên ảnh: tr. 1 = 1379, tr. 2 = 1380, tr. 3 = 1381, tr. 4 = 1382, tr. 5 = 1383.
- Thu hồi / rút bài / đính chính: không thấy.
  - Crossref không có trường update.
  - `filter=updates` trả 0 kết quả.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 02-nen-tang.md:8 | Thiết lập QCD: độc lập; f₀, f₁ đã biết; m chưa biết (tr. 1379) | có, mục (1) | nen-tang.md:127–128, tr. 1379: "X_i độc lập cùng phân phối; F0, F1 đã biết; thời điểm thay đổi m chưa biết" | khớp, tr. 1379: "independent and identically distributed … The two distributions are known, but the time of change m is assumed unknown" | ủng hộ |
| 02-nen-tang.md:9 | Quy tắc phát hiện là stopping time (tr. 1379) | có, mục (1) | nen-tang.md:129; :148, tr. 1379: "We define optimality of a s.t. in the sense of Lorden [3]." | khớp, tr. 1379; bài cho phép s.t. có ngẫu nhiên hóa | ủng hộ |
| 02-nen-tang.md:11 | Bài toán: cực tiểu độ trễ xấu nhất trong các s.t. thỏa ràng buộc (tr. 1379) | có, mục (1) | nen-tang.md:130–131; :150, tr. 1379: "We would like to minimize D(N) over those s.t. … constraint on the rate of false detections" | khớp: eq. (1)–(3), tr. 1379 | ủng hộ |
| 02-nen-tang.md:13 | Cùng công thức cộng T_n = max(0, T_{n−1} + LLR), báo động khi vượt ngưỡng (eq. (4)–(5), tr. 1380) | có, mục (2); có ghi "dạng nhân" | nen-tang.md:132–134, tr. 1380: "S_n = max{S_{n−1}, 1}·l(X_n), N_P = inf{n ≥ 1: S_n ≥ μ}" | eq. (4)–(5), tr. 1380, ở dạng nhân. Tác giả ghi: "Page's s.t. is defined a little differently here than it is usually defined in the literature… The two definitions are equivalent when μ > 1" | ủng hộ một phần: nguồn cho dạng nhân tương đương khi μ > 1, không phải đúng công thức như bản thảo viết |
| 02-nen-tang.md:15 | Moustakides chứng minh Page tối ưu đúng theo tiêu chí Lorden, không chỉ tiệm cận ("Theorem 1, tr. 1382") | có, mục (3) | nen-tang.md:135–137: Lemma 2 và 3 ở tr. 1381, Theorem 1 ở tr. 1382. nen-tang.md:146, tr. 1379: "…generalization of an existing result where it was shown that Page's stopping time is optimal asymptotically." | Theorem 1, tr. 1382: với ∞ > γ > 1 và φ liên tục, không tăng, N_P đạt sup_N E{Σ_{k<N} φ(S_k)} trên các s.t. có E{N} = γ. Kết luận tối ưu theo D(N) ở tr. 1383: "Using Theorem 1 we can easily show that N_P minimizes D̄(N)"; kết luận này nối với D(N) qua Lemma 3 và Lemma 2 (tr. 1381) | ủng hộ một phần: nội dung đúng (abstract tr. 1379, §2); locator "Theorem 1" hẹp hơn chỗ có kết luận |
| 02-nen-tang.md:17 | Ba điều kiện của kết quả tối ưu (tr. 1379) | thiếu một phần. Mục (1) có: độc lập, F₀/F₁ đã biết, E∞N ≥ γ. Không có vế "kỳ vọng trên dãy không giới hạn, không qua xác suất trong dãy hữu hạn"; vế này chỉ có ở dòng lorden1971, mục (5). Số thứ tự trong cột nhảy từ (3) sang (6) | nen-tang.md:127–131 | khớp, tr. 1379: eq. (3) E∞{N} ≥ γ > 0, "constraint on the rate of false detections" | ủng hộ |
| 09-tinh-hop-le.md:40 | Như chương 02 | có, mục (6) | nen-tang.md:127–131 | như 02:17 | ủng hộ |

- Dạng tường thuật: 02:15 viết "Moustakides", khớp họ của tác giả duy nhất.
- Cột "Chương": "02, 09", đủ.

### Đề xuất sửa

- [Vừa] [bản thảo 02-nen-tang.md:15]: "[@moustakides1986, Theorem 1, tr. 1382]" → "[@moustakides1986, Lemma 2–3 và Theorem 1, tr. 1381–1383]" (Theorem 1 tự nó phát biểu cho hàm φ tổng quát, với E{N} = γ > 1. Kết luận "N_P minimizes D̄(N)" nằm ở tr. 1383 và nối với D(N) qua Lemma 3, tr. 1381: D(N) ≥ D̄(N), bằng nhau khi N = N_P.)
- [Vừa] [citations.md, dòng moustakides1986, mục (3)]: "Theorem 1 (tr. 1382): thủ tục Page tối ưu theo tiêu chí Lorden, không chỉ tiệm cận" → "Lemma 2–3 (tr. 1381), Theorem 1 (tr. 1382) và lập luận đầu tr. 1383: thủ tục Page tối ưu theo tiêu chí Lorden, không chỉ tiệm cận; Theorem 1 phát biểu cho hàm φ tổng quát với E{N} = γ > 1" (cùng bằng chứng).
- [Vừa] [citations.md, dòng moustakides1986, cột "Bài viết nói gì"]: thêm mục sau, rồi đánh số lại (6) thành (5) (02:17 khẳng định điều này cho cả hai tài liệu; cột hiện chỉ có ý này ở dòng lorden1971):
  - "(4) Chương 02 (mục 2.1): ba điều kiện của kết quả tối ưu: X_i độc lập cùng phân phối; F₀, F₁ đã biết; báo động giả ràng buộc qua E∞N ≥ γ, eq. (3) (tr. 1379), tức kỳ vọng thời điểm dừng trên dãy không giới hạn. Vế 'không qua xác suất báo động trong dãy hữu hạn' suy từ dạng ràng buộc, không phải câu của tác giả."
- [Nhẹ] [bản thảo 02-nen-tang.md:13]: "… vượt một ngưỡng [@lorden1971, eq. (2)–(3), tr. 1897–1898; @moustakides1986, eq. (4)–(5), tr. 1380]." → "… vượt một ngưỡng [@lorden1971, eq. (2)–(3), tr. 1897–1898]; Moustakides viết thủ tục này ở dạng nhân, tương đương khi ngưỡng lớn hơn 1 [@moustakides1986, eq. (4)–(5), tr. 1380]." (Tr. 1380: "Page's s.t. is defined a little differently here … The two definitions are equivalent when μ > 1".)
- [Nhẹ] [citations.md, dòng moustakides1986, mục (2)]: thêm vào cuối mục: "; tác giả ghi định nghĩa này hơi khác cách thường dùng, tương đương khi μ > 1 (tr. 1380)".

## `page1954`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Page, E. S. | E. S. PAGE | Crossref | khớp |
| Tiêu đề | Continuous Inspection Schemes | CONTINUOUS INSPECTION SCHEMES (in hoa toàn bộ) | Crossref | khớp |
| Năm | 1954 | 1954 | Crossref | khớp |
| Nơi đăng | Biometrika | Biometrika; Oxford University Press | Crossref | khớp |
| Volume/issue/trang | 41(1-2), 100--115 | 41, 1-2, 100-115 | Crossref | khớp; dạng gạch nối của issue xem đề xuất |
| DOI/arXiv ID/URL | 10.1093/biomet/41.1-2.100 | 10.1093/biomet/41.1-2.100; doi.org 302 → academic.oup.com/biomet/article-lookup/doi/10.1093/biomet/41.1-2.100 | Crossref; doi.org | khớp, DOI phân giải |
| Phiên bản | bản tạp chí | chỉ có bản tạp chí | Crossref | khớp |

- Phiên bản: chỉ có bản tạp chí. Toàn văn chưa đọc: bản ở OUP cần thuê bao, và academic.oup.com không thuộc danh sách nguồn được phép nên không thử.
- Thu hồi / rút bài / đính chính: không thấy (Crossref không có trường update; `filter=updates` 0 kết quả).

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 02-nen-tang.md:13 | "Thủ tục CUSUM của Page": chỉ tên; công thức trích Lorden và Moustakides | có, mục (1), (2) | nen-tang.md:53: "Chỉ nên trích Page (1954) làm nguồn gốc của thủ tục CUSUM ('Page's procedure')" | không tra được (không có bản mở). Nguồn thứ cấp: Lorden tr. 1897 (bản quét) ghi "the following procedure due to Page (1954)" | ủng hộ (chỉ tên) |
| 05-phuong-phap.md:69 | "Thống kê là CUSUM của ℓ_k [@page1954]: W_0 = 0, W_k = max(0, W_{k−1} + ℓ_k − δ)". Trích dẫn gắn với tên thủ tục; công thức là định nghĩa của bài (Phần B §3) | có chương 05 trong cột "Chương"; cột "Bài viết nói gì" chỉ có ý chung ở mục (1), không có mục riêng cho chương 05 | nen-tang.md:53 | không tra được | ủng hộ (chỉ tên) |
| 06-thiet-ke-thuc-nghiem.md:55 | "B2 là CUSUM cổ điển [@page1954]": chỉ tên | thiếu: cột "Chương" thiếu 06; không có mục cho mục 6.3 | nen-tang.md:53 | không tra được | ủng hộ (chỉ tên) |
| phu-luc.md:117 | "**B2** là CUSUM Bernoulli [@page1954] …" | có, mục (3) | nen-tang.md:53 ủng hộ tên CUSUM; ghi chú không có gì về trường hợp Bernoulli | không tra được | ủng hộ một phần: trích dẫn gắn với "CUSUM Bernoulli", một biến thể chưa kiểm được là có trong bài gốc |

- Tài liệu chưa đọc toàn văn: bản thảo không mô tả công thức hay tính chất nào của bài gốc như thể đã đọc. Chỗ gần nhất là phu-luc.md:117, xem đề xuất.

### Đề xuất sửa

- [Vừa] [citations.md, dòng page1954, cột "Chương"]: "02, 05, PL" → "02, 05, 06, PL" (06-thiet-ke-thuc-nghiem.md:55).
- [Vừa] [citations.md, dòng page1954, cột "Bài viết nói gì"]: thêm hai mục sau (05:69 và 06:55 chưa được mô tả):
  - "(4) Chương 05 (mục 5.3): thống kê của M1 là CUSUM của ℓ_k; chỉ dẫn tên thủ tục. Công thức W_k = max(0, W_{k−1} + ℓ_k − δ) là định nghĩa của bài (Phần B §3), không lấy từ bài gốc."
  - "(5) Chương 06 (mục 6.3): B2 là CUSUM cổ điển trên một tín hiệu lỗi; chỉ dẫn tên thủ tục, không mô tả nội dung bài gốc."
- [Nhẹ] [bản thảo phu-luc.md:117]: "**B2** là CUSUM Bernoulli [@page1954] trên x_k = `p_err`, …" → "**B2** là CUSUM [@page1954] trên dãy Bernoulli x_k = `p_err`, …" (Bài gốc chưa đọc, nên chưa kiểm được Page (1954) có xét trường hợp Bernoulli. ℓ_k là LLR của phân phối Bernoulli, tức eq. (3) của Lorden (1971, tr. 1898) với f₀, f₁ Bernoulli.)
- [Nhẹ] [refs.bib page1954]: "number = {1-2}" → "number = {1--2}" (dấu gạch nối của số issue; Crossref ghi issue "1-2").

## `lei2018`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Lei, Jing; G'Sell, Max; Rinaldo, Alessandro; Tibshirani, Ryan J.; Wasserman, Larry | Jing Lei; Max G’Sell; Alessandro Rinaldo; Ryan J. Tibshirani; Larry Wasserman (cùng thứ tự) | Crossref; arXiv API | khớp (Crossref dùng dấu ’ trong G’Sell) |
| Tiêu đề | Distribution-Free Predictive Inference for Regression | Distribution-Free Predictive Inference for Regression (bản arXiv viết "For") | Crossref; arXiv API | khớp |
| Năm | 2018 | online 2018-06-08; bản in 2018-07-03 | Crossref | khớp |
| Nơi đăng | Journal of the American Statistical Association | Journal of the American Statistical Association; Informa UK Limited | Crossref | khớp |
| Volume/issue/trang | 113(523), 1094--1111 | 113, 523, 1094-1111 | Crossref | khớp |
| DOI/arXiv ID/URL | 10.1080/01621459.2017.1307116 | 10.1080/01621459.2017.1307116; doi.org 302 → tandfonline.com/doi/full/…; trang đích trả 403 | Crossref; doi.org | khớp, DOI phân giải |
| Phiên bản | refs.bib trỏ bản in (1094–1111). Comment % ghi trang trích theo bản online-first trên trang tác giả (1–18) | Bản in 1094–1111. Bản trên trang tác giả ghi "VOL. 0, NO. 0, 1–18" (online-first), 18 trang. arXiv 1604.04173: v1 2016-04-14, v2 2017-03-08 | Crossref; stat.cmu.edu/~ryantibs/papers/conformal-jasa.pdf; arXiv abs | lệch: locator "tr." theo bản online-first, còn refs.bib theo bản in |

- Phiên bản:
  - Các "tr. N" trong bản thảo theo bản online-first (1–18); danh mục sẽ in 1094–1111.
  - Ánh xạ sang trang in không kiểm được, vì tandfonline.com trả 403.
  - Eq. (2), Remark 1, Remark 3 là số hiệu của bản JASA. Trong arXiv v2, eq. (2) giữ cùng số và nằm ở tr. 6, cùng trang với câu về hạng; Remark 1 và Remark 3 đổi thành Remark 2.1 và Remark 2.3, ở tr. 8 (đã kiểm).
  - Header bản trên trang tác giả (đọc bằng PyMuPDF, chữ số mã hóa riêng đã giải): "2018, VOL. 0, NO. 0, 1–18".
- Thu hồi / rút bài / đính chính: không thấy.
  - Crossref không có trường update.
  - `filter=updates` trả 0 kết quả; T&F có crossmark policy nhưng không có thông báo nào.
  - arXiv: không rút.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 02-nen-tang.md:27 | Ý tưởng cơ bản của conformal gắn với một tính chất của phân vị mẫu (tr. 2) | có, mục (4) | nen-tang.md:280, tr. 2: "The basic idea behind the theory of conformal prediction is related to a simple result about sample quantiles." | khớp (JASA trang tác giả, tr. 2, §2) | ủng hộ |
| 02-nen-tang.md:29 | P(U_{n+1} ≤ U_(r)) ≥ 1 − α, U_(r) = +∞ khi r > n (eq. (2)) | có, mục (1), (4) | nen-tang.md:267–269 (eq. (2), JASA tr. 2) | khớp. Eq. (2), tr. 2: q̂ = U_(⌈(n+1)(1−α)⌉) nếu ⌈(n+1)(1−α)⌉ ≤ n, ngược lại ∞. Bài ghi lập luận vẫn đúng dưới exchangeability | ủng hộ |
| 02-nen-tang.md:30 | Hạng của U_{n+1} phân phối đều trên {1, …, n + 1} (tr. 2) | có, mục (4) (ghi tr. 2) | nen-tang.md:270, xếp dưới eq. (2), tr. 2 | Câu bắt đầu ở cuối tr. 2: "The finite-sample coverage property in (2) is easy to verify: by". Vế về hạng ở đầu tr. 3: "exchangeability, the rank of U_{n+1} … is uniformly distributed over the set {1, …, n + 1}" | lệch trang (đúng là tr. 2–3) |
| 02-nen-tang.md:32 | Theo Lei et al., ý tưởng tương tự có tên inductive conformal inference (tr. 4) | có, mục (4) | nen-tang.md:285, tr. 4: "Similar ideas have appeared in the online prediction literature known under the name inductive conformal inference" | khớp (tr. 4, §2.2) | ủng hộ |
| 02-nen-tang.md:34 | Đảm bảo là biên, lấy trên cả tập hiệu chỉnh lẫn điểm mới (Remark 3) | có, mục (3) | nen-tang.md:276 (Remark 3, JASA tr. 4) | khớp, tr. 4: "taken over the iid samples (X_i, Y_i), i = 1, …, n, n + 1, and thus they assert average (or marginal) coverage" | ủng hộ |
| 02-nen-tang.md:36 | Cận trên cần phân phối liên tục hoặc phá thế hòa ngẫu nhiên (Remark 1) | có, mục (2) | nen-tang.md:275; :282–283 (tr. 3) | khớp. Remark 1, tr. 3: "used to avoid ties … By using a random tie-breaking rule, this assumption could be avoided entirely." | ủng hộ |
| 05-phuong-phap.md:85 | Theo bổ đề phân vị mẫu (eq. (2)): nếu exchangeable, xác suất cặp mới lớn hơn cặp nhỏ thứ r không vượt 1 − r/(n+1) ≤ α | có một phần: mục (1) có eq. (2), nhưng không có dạng 1 − r/(n+1) và việc áp cho cặp (M, U) | nen-tang.md:267–271 | Eq. (2) chỉ cho P(U_{n+1} ≤ q̂) ≥ 1 − α. Dạng 1 − r/(n+1) suy từ lập luận hạng đều (tr. 2–3), không in trong eq. (2) | ủng hộ; dạng 1 − r/(n+1) là suy ra |
| 05-phuong-phap.md:91 | Đảm bảo là biên … "không phải cho một tập hiệu chỉnh cố định" (Remark 3) | có một phần: mục (3) có "biên, lấy trên cả n + 1 mẫu", không có vế "tập hiệu chỉnh cố định" | nen-tang.md:276: "Đây không phải bảo đảm có điều kiện theo x." | Remark 3 (tr. 4) đặt đảm bảo biên đối lập với coverage có điều kiện theo X_{n+1} = x; Remark 3 không nói về tập hiệu chỉnh cố định. Câu tương ứng có ở Angelopoulos & Bates (v6, tr. 14) | ủng hộ một phần |
| 05-phuong-phap.md:98 | Cần thống kê liên tục để xác suất báo động không thấp hơn α quá nhiều; phá thế hòa ngẫu nhiên thay được giả định này (Remark 1) | có, mục (2) | nen-tang.md:275; :282–283 | khớp (Remark 1, tr. 3) | ủng hộ |

- Dạng tường thuật: 02:32 viết "Lei et al.": 5 tác giả, họ đầu là Lei, đúng.
- Cột "Chương": "02, 05", đủ.

### Đề xuất sửa

- [Vừa] [bản thảo 02-nen-tang.md:30]: "[@lei2018, tr. 2]" → "[@lei2018, tr. 2–3]" (pdftotext trang 3 của conformal-jasa.pdf mở đầu bằng "exchangeability, the rank of Un+1 among U1, . . . , Un, Un+1 is uniformly distributed over the set {1, . . . , n + 1}").
- [Vừa] [citations.md, dòng lei2018, mục (4)]: "bổ đề phân vị mẫu và lý do hạng phân phối đều (eq. (2), tr. 2)" → "bổ đề phân vị mẫu (eq. (2), tr. 2) và lý do hạng phân phối đều (tr. 2–3)" (cùng bằng chứng).
- [Vừa] [refs.bib lei2018; bản thảo 02-nen-tang.md:27, 30, 32]: trang trích theo bản online-first (1–18), còn refs.bib ghi bản in 1094–1111, nên người đọc bản in sẽ không tìm thấy "tr. 2". Đề xuất một trong hai cách:
  - (a) Đổi locator sang số mục, vốn chung cho các bản JASA: 02:27 "tr. 2" → "§2"; 02:30 "tr. 2" → "§2"; 02:32 "tr. 4" → "§2.2".
  - (b) Giữ trang và thêm trường note (viết bằng ngôn ngữ của bản cuối) ghi rằng trang trích theo bản online-first 1–18 trên trang tác giả.
  - Ánh xạ sang trang in chưa xác minh được (tandfonline.com trả 403).
- [Vừa] [bản thảo 05-phuong-phap.md:91]: "… không phải cho một tập hiệu chỉnh cố định [@lei2018, Remark 3]." → "… không phải cho một tập hiệu chỉnh cố định [@lei2018, Remark 3; @angelopoulos2023, §3.2]." (Remark 3 chỉ đối lập với coverage có điều kiện theo X_{n+1} = x. Angelopoulos & Bates v6, tr. 14: "with any one fixed calibration set, the coverage on an infinite validation set will be some number that is not exactly 1 − α".)
- [Vừa] [citations.md, dòng lei2018, cột "Bài viết nói gì"]: thêm mục sau (05:85 và 05:91 khẳng định thêm so với các mục hiện có):
  - "(5) Chương 05 (mục 5.4):
    - áp bổ đề phân vị mẫu (eq. (2)) cho cặp (M, U) theo thứ tự từ điển; cận 1 − r/(n+1) ≤ α suy từ lập luận hạng phân phối đều (tr. 2–3), không phải công thức in trong eq. (2);
    - Remark 3 (tr. 4) cho vế 'đảm bảo là biên'; vế 'không phải cho một tập hiệu chỉnh cố định' là suy luận, vì Remark 3 đối lập với coverage có điều kiện theo X_{n+1} = x;
    - Remark 1 (tr. 3): như (2)."

## `angelopoulos2023`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Angelopoulos, Anastasios N.; Bates, Stephen | Anastasios N. Angelopoulos; Stephen Bates | Crossref; arXiv API | khớp |
| Tiêu đề | Conformal Prediction: A Gentle Introduction | Bản FnT: như refs.bib. arXiv: "A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification" | Crossref; arXiv API | khớp; note trong refs.bib ghi đúng tiêu đề bản arXiv |
| Năm | 2023 | 2023-03-27 | Crossref | khớp |
| Nơi đăng | Foundations and Trends in Machine Learning | Foundations and Trends® in Machine Learning; nhà xuất bản theo Crossref: Emerald | Crossref | khớp |
| Volume/issue/trang | 16(4), 494--591 | 16, 4, 494-591 | Crossref | khớp |
| DOI/arXiv ID/URL | 10.1561/2200000101 | 10.1561/2200000101; doi.org 302 → emerald.com/ftmal/article/16/4/494/1332423/…; arXiv 2107.07511 | Crossref; doi.org; arXiv | khớp, DOI phân giải |
| Phiên bản | refs.bib trỏ bản FnT; mọi locator theo arXiv v6 (theo comment %) | Bản FnT 2023. arXiv: v1 2021-07-15 đến v6 2022-12-07; v6 là bản mới nhất | Crossref; arXiv abs | lệch: locator theo arXiv v6, refs.bib trỏ bản FnT; chưa kiểm bản FnT có đánh số giống không |

- Phiên bản: bản FnT không truy cập được ở bước này. nowpublishers.com chuyển 301 sang emerald.com, ngoài danh sách nguồn được phép; bản đó cũng cần thuê bao.
- Thu hồi / rút bài / đính chính: không thấy.
  - Crossref không có trường update; `filter=updates` trả 0 kết quả.
  - arXiv: không rút.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 02-nen-tang.md:31 | Split conformal: chia dữ liệu thành phần fit và phần hiệu chỉnh, tính điểm trên phần hiệu chỉnh, lấy giá trị nhỏ thứ r làm ngưỡng (Theorem 1) | có một phần: mục (1) có Theorem 1 và phân vị ⌈(n+1)(1−α)⌉/n, không có vế chia dữ liệu | nen-tang.md:310 (Theorem 1, tr. 6); :339, tr. 6: "…called split conformal prediction." | khớp. Theorem 1 (tr. 6) dẫn tới bước 3–4 của §1.1 (tr. 5): q̂ là phân vị ⌈(n+1)(1−α)⌉/n của điểm hiệu chỉnh. Việc tách tập hiệu chỉnh ở §1, tr. 4: "fresh i.i.d. pairs … unseen during training … for use as calibration data" | ủng hộ |
| 02-nen-tang.md:34 | Đảm bảo biên, lấy trên cả tập hiệu chỉnh lẫn điểm mới (eq. (1)) | có, mục (2) | nen-tang.md:309; :335, tr. 4: "…marginal (averaged) over the randomness in the calibration and test points." | khớp (tr. 4) | ủng hộ |
| 02-nen-tang.md:35 | Coverage có điều kiện theo tập hiệu chỉnh có phân phối Beta(n + 1 − l, l), l = ⌊(n+1)α⌋ (§3.2); tập nhỏ thì phân tán hơn | có, mục (4); có ghi vế sau là suy ra | nen-tang.md:315; :342, tr. 14: "The key idea is that the coverage of conformal prediction conditionally on the calibration set is a random quantity." | khớp, tr. 14: "∼ Beta (n + 1 − l, l), where l = ⌊(n + 1)α⌋" | ủng hộ |
| 02-nen-tang.md:36 | Cận trên 1 − α + 1/(n+1) cần liên tục hoặc phá thế hòa (eq. (1), chú thích 1) | có, mục (2), (3) | nen-tang.md:328; :337, tr. 5 | khớp. Eq. (1) ở tr. 4. Chú thích 1, tr. 5: "a small modification involving tie-breaking is needed to additionally satisfy the upper bound". Vế "phân phối liên tục" có ở Lei Remark 1, cùng câu trích | ủng hộ |
| 02-nen-tang.md:39 | Phát hiện outlier: xác suất báo nhầm một điểm sạch ≤ α (§4.4, eq. (14), Proposition 3) | có, mục (5) | nen-tang.md:324–326; :344, :346 (tr. 19) | khớp. Tr. 19: eq. (14) "P (C(X_test) = outlier) ≤ α". Proposition 3 ở tr. 20 | ủng hộ |
| 02-nen-tang.md:41 | Hiệu chỉnh riêng từng nhóm cho đảm bảo trong từng nhóm (§4.1, Proposition 1) | có, mục (6) | nen-tang.md:323 (tr. 16–17) | khớp: §4.1 ở tr. 16, Proposition 1 ở tr. 17 | ủng hộ |
| 02-nen-tang.md:42 | Mọi đảm bảo giả định điểm mới cùng phân phối với tập hiệu chỉnh (§4.5) | có, mục (7) | nen-tang.md:327; :348, tr. 20: "All previous conformal methods rely on Theorem 1, which assumes that the incoming test points come from the same distribution as the calibration points." | khớp (tr. 20) | ủng hộ |

- Dạng tường thuật: không có.
- Cột "Chương": "02", đủ.

### Đề xuất sửa

- [Vừa] [refs.bib angelopoulos2023]: mọi locator trong bản thảo theo arXiv v6, còn mục trỏ bản FnT. Các locator đó là Theorem 1, eq. (1), chú thích 1, §3.2, §4.1, §4.4, eq. (14), Proposition 1, Proposition 3, §4.5. Chỉ có comment % nói điều này, và comment không in ra. Đề xuất một trong ba cách:
  - (a) Thêm vào note câu "Section, equation, theorem and footnote numbers follow arXiv:2107.07511v6", viết bằng ngôn ngữ của bản cuối.
  - (b) User tra bản FnT để xác nhận đánh số trước khi giữ nguyên.
  - (c) Trích thẳng arXiv v6.
- [Nhẹ] [bản thảo 02-nen-tang.md:31]: "[@angelopoulos2023, Theorem 1]" → "[@angelopoulos2023, §1, Theorem 1]" (vế chia dữ liệu nằm ở §1, tr. 4; Theorem 1 chỉ dẫn tới bước 3–4 của §1.1).
- [Nhẹ] [citations.md, dòng angelopoulos2023, mục (1)]: thêm vào cuối mục: "; §1 (tr. 4): mô hình đã fit trước, tập hiệu chỉnh gồm n điểm chưa dùng khi train".
- [Nhẹ] [refs.bib angelopoulos2023, wu2023scusum, gong2024neuralcusum]: trường note viết tiếng Việt sẽ in ra trong danh mục tài liệu. Nếu bản LaTeX cuối viết tiếng Anh thì dịch hoặc bỏ.

## `papadopoulos2002`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Papadopoulos, Harris; Proedrou, Kostas; Vovk, Volodya; Gammerman, Alex | Harris Papadopoulos; Kostas Proedrou; Volodya Vovk; Alex Gammerman (cùng thứ tự) | Crossref (chương); citation_author trên trang chương Springer | khớp |
| Tiêu đề | Inductive Confidence Machines for Regression | Inductive Confidence Machines for Regression | Crossref | khớp |
| Năm | 2002 | 2002 (online 2002-09-20) | Crossref | khớp |
| Nơi đăng | Machine Learning: {ECML} 2002; editors Elomaa, T.; Mannila, H.; Toivonen, H.; LNCS; Springer | Machine Learning: ECML 2002; LNCS; editors Tapio Elomaa, Heikki Mannila, Hannu Toivonen; Springer Berlin Heidelberg | Crossref (bản ghi sách 10.1007/3-540-36755-1); trang chương Springer | khớp |
| Volume/issue/trang | LNCS 2430; 345--356 | "Lecture Notes in Computer Science (LNCS, volume 2430)"; 345–356 | trang sách Springer; Crossref | khớp |
| DOI/arXiv ID/URL | 10.1007/3-540-36755-1_29 | 10.1007/3-540-36755-1_29; doi.org 302 → link.springer.com | Crossref; doi.org | khớp, DOI phân giải |
| Phiên bản | chương kỷ yếu | chương kỷ yếu | Crossref | khớp |

- Phiên bản: chỉ có bản kỷ yếu. Toàn văn chưa đọc, chỉ đọc abstract.
- Thu hồi / rút bài / đính chính: không thấy (Crossref không có trường update; `filter=updates` 0 kết quả).

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 02-nen-tang.md:32 | Là một trong các nguồn của "inductive conformal inference", theo Lei et al. | có, mục (1) | nen-tang.md:195: "Lei et al. (2018, bản JASA, tr. 4) … dẫn Papadopoulos et al. (2002) cùng sách này"; :285 | Lei, JASA tr. 4: "(Papadopoulos et al. 2002; Vovk, Gammerman, and Shafer 2005)" khớp. Bản thảo không mô tả nội dung bài gốc | ủng hộ |

- Dạng tường thuật: không có (câu nêu tên Lei et al.).
- Cột "Chương": "02", đủ.

### Đề xuất sửa

- Không có.

## `vovk2005`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Vovk, Vladimir; Gammerman, Alexander; Shafer, Glenn | Vladimir Vovk; Alexander Gammerman; Glenn Shafer. Bản ghi Crossref của ấn bản 1 không có trường tác giả | trang sách Springer; Crossref | khớp |
| Tiêu đề | Algorithmic Learning in a Random World | Algorithmic Learning in a Random World | Crossref; Springer | khớp |
| Năm | 2005 | 2005; eBook phát hành 2005-12-05 | Crossref; Springer | khớp |
| Nơi đăng (NXB) | Springer | Crossref: Springer-Verlag. Trang sách Springer: "Springer New York, NY" | Crossref; Springer | khớp; nơi xuất bản không ghi (tùy chọn) |
| Volume/issue/trang | không có | XVI, 324 trang | Springer | không áp dụng |
| DOI/arXiv ID/URL | 10.1007/b106715 | 10.1007/b106715; doi.org 302 → link.springer.com | Crossref; doi.org | khớp, DOI phân giải |
| Phiên bản | ấn bản 1 (2005) | Ấn bản 1: DOI 10.1007/b106715. Ấn bản 2: 2022, Springer International Publishing, DOI 10.1007/978-3-031-06649-8 (Crossref, có đủ 3 tác giả) | Crossref, cả hai DOI | khớp: Lei et al. (JASA tr. 4) dẫn "Vovk, Gammerman, and Shafer 2005", tức ấn bản 1 |

- Phiên bản: refs.bib trỏ đúng ấn bản 1, là bản Lei et al. dẫn. Toàn văn chưa đọc.
- Thu hồi / rút bài / đính chính: không thấy (Crossref không có trường update; `filter=updates` 0 kết quả).

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 02-nen-tang.md:32 | Là một trong các nguồn của "inductive conformal inference", theo Lei et al. | có, mục (1) | nen-tang.md:195; :285 | Lei, JASA tr. 4: "Vovk, Gammerman, and Shafer 2005" khớp. Bản thảo không mô tả mục hay định lý nào của sách | ủng hộ |

- Cột "Chương": "02", đủ.

### Đề xuất sửa

- [Nhẹ] [refs.bib vovk2005] (tùy chọn): chưa có địa chỉ xuất bản → thêm "address = {New York, NY}" (theo trang sách Springer). Ghi chú nen-tang.md:163 cho biết trang chương ghi "Boston, MA", nên chọn một nơi và dùng nhất quán.

## `volkhonskiy2017`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Volkhonskiy, Denis; Burnaev, Evgeny; Nouretdinov, Ilia; Gammerman, Alexander; Vovk, Vladimir | PMLR: Volkhonskiy, Burnaev, Nouretdinov, Gammerman, Vovk. arXiv API, DataCite và BibTeX của arXiv: Volkhonskiy, Nouretdinov, Gammerman, Vovk, Burnaev | trang bài và BibTeX của PMLR; arXiv API; DataCite | khớp với bản đăng PMLR và với PDF; metadata arXiv xếp khác |
| Tiêu đề | Inductive Conformal Martingales for Change-Point Detection | Inductive Conformal Martingales for Change-Point Detection | PMLR; arXiv | khớp |
| Năm | 2017 | 2017 (PMLR đăng 2017-05-31; arXiv v1 2017-06-11) | PMLR; arXiv | khớp |
| Nơi đăng | booktitle "Conformal and Probabilistic Prediction and Applications"; series PMLR; editors Gammerman, Vovk, Luo, Papadopoulos | booktitle "Proceedings of the Sixth Workshop on Conformal and Probabilistic Prediction and Applications"; series PMLR; publisher PMLR; cùng editors; hội thảo 13–16/06/2017, Stockholm | BibTeX và mục lục v60 của PMLR | khớp một phần: booktitle rút gọn, thiếu publisher |
| Volume/issue/trang | 60; không có trường pages | 60:132–153 | mục lục v60 và BibTeX của PMLR | lệch: thiếu trang |
| DOI/arXiv ID/URL | doi 10.48550/arXiv.1706.03415; eprint 1706.03415 | PMLR: https://proceedings.mlr.press/v60/volkhonskiy17a.html; nhà xuất bản không cấp DOI. DOI arXiv: DataCite "findable", doi.org 302 → arxiv.org/abs/1706.03415 | PMLR; DataCite; doi.org | lệch: mục @inproceedings mang DOI của preprint và thiếu URL bản đăng |
| Phiên bản | đã đọc arXiv v1 | arXiv chỉ có v1. PDF trên PMLR tự đánh số trang 1–22 như bản arXiv. So từng trang chữ trích ra: 13/22 trang trùng hoàn toàn sau khi chuẩn hóa khoảng trắng. Ở các trang đã đo (1, 4, 7, 8), tỷ lệ giống 0,968–0,999; phần lệch là ký hiệu toán bị trích khác nhau. Các câu được trích nằm cùng trang ở hai bản | PDF trên PMLR; PDF arXiv | khớp nội dung; locator tr. 4 và tr. 7 đúng cho cả hai bản |

- Phiên bản: có bản đăng PMLR v60. refs.bib đã chọn kiểu @inproceedings của PMLR nhưng thiếu trang, publisher, URL, và mang DOI của preprint.
- Thu hồi / rút bài / đính chính: không thấy. arXiv chỉ có v1, không rút; trang PMLR bình thường.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 02-nen-tang.md:47 | Đổi mỗi quan sát thành p-value conformal; C_n = max{0, C_{n−1} + log g_n(p_n)}; báo động khi C_n vượt ngưỡng (eq. (9), tr. 7) | có, mục (1) | 1706.03415-conformal-martingales-cpd.md:113, tr. 7: "C_n = max{0, C_{n−1} + log(g_n(p_n))}". :123, tr. 7: "The stopping rule for CP detection has the form τ_CM = inf{n : C_n ≥ h}". :47: p-value, tr. 3 | khớp. HTML arXiv v1, §3.3: "C_n = max{0, C_{n−1} + log(g_n(p_n))}, (9)" và "τ_CM = inf{n: C_n ≥ h}" | ủng hộ |
| 02-nen-tang.md:48 | Đảm bảo báo động giả chỉ đúng cho conformal martingale gốc; theo tác giả, mất khi chuyển sang C_n (tr. 4, 7) | có, mục (2) | 1706.03415-…md:141, tr. 4: "According to Ville's inequality (Ville, 1939), in this case P(∃n : S_n ≥ C) ≤ 1/C". :148, tr. 7: "the theoretical validity is lost because of the transition from S_n to C_n" | khớp: tr. 4 (§2.2) và tr. 7 (§3.4), ở cả PDF arXiv lẫn PDF PMLR. "Original CMs" ở tr. 7 cũng chỉ martingale chưa cắt, đúng nghĩa "gốc" trong bản thảo | ủng hộ |

- Dạng tường thuật: 02:47 viết "Volkhonskiy et al.": 5 tác giả, họ đầu là Volkhonskiy theo refs.bib, PMLR, PDF và metadata arXiv. Đúng.
- Cột "Chương": "02", đủ.
- Ngoài các vị trí có khóa: 03-cong-trinh-lien-quan.md:83 nhắc "Volkhonskiy et al." và "Neural CUSUM" mà không kèm khóa, và nói hai công trình "đã ghép CUSUM với … conformal". Bài gốc không gọi C_n là CUSUM (ghi chú 1706.03415-…md:115).

### Đề xuất sửa

- [Vừa] [refs.bib volkhonskiy2017]: bổ sung theo BibTeX của PMLR (mục lục v60 ghi "PMLR 60:132-153"; trang bài: proceedings.mlr.press/v60/volkhonskiy17a.html):
  - booktitle hiện là "Conformal and Probabilistic Prediction and Applications" → "booktitle = {Proceedings of the Sixth Workshop on Conformal and Probabilistic Prediction and Applications}";
  - thêm "pages = {132--153}", "publisher = {PMLR}", "url = {https://proceedings.mlr.press/v60/volkhonskiy17a.html}";
  - bỏ "doi = {10.48550/arXiv.1706.03415}" (DOI của preprint, không phải của bản đăng) hoặc chỉ giữ eprint.
- [Vừa] [citations.md, dòng volkhonskiy2017]: sửa đoạn "… header ghi '60:1–22'; dải trang trong tập PMLR chưa đối chiếu. Thứ tự tác giả theo PDF; metadata trang abs arXiv xếp khác" thành:
  - "… PMLR 60:132–153 (mục lục và BibTeX của PMLR, tra 2026-10-24).
  - PDF trên PMLR cũng tự đánh số 1–22; các câu được trích (tr. 4, 7) có cùng nội dung và cùng trang như arXiv v1.
  - Thứ tự tác giả theo PDF và PMLR; metadata arXiv xếp khác."
- [Nhẹ] [bản thảo 02-nen-tang.md:47–48] (tùy chọn): locator "tr. 7" và "tr. 4, 7" là số in trên PDF (1–22), còn danh mục sẽ ghi 132–153 sau khi sửa refs.bib. Để tránh nhầm, có thể đổi sang số mục: "[@volkhonskiy2017, eq. (9), tr. 7]" → "[@volkhonskiy2017, §3.3, eq. (9)]"; "[@volkhonskiy2017, tr. 4, 7]" → "[@volkhonskiy2017, §2.2, §3.4]".
- [Nhẹ] [bản thảo 03-cong-trinh-lien-quan.md:83]: "Neural CUSUM và Volkhonskiy et al. đã ghép CUSUM với một bộ phân loại hay với conformal" → "Neural CUSUM [@gong2024neuralcusum] và Volkhonskiy et al. [-@volkhonskiy2017] đã ghép phép cộng dồn kiểu CUSUM với một bộ phân loại hay với p-value conformal". Lý do: câu tường thuật chưa có khóa, và Volkhonskiy et al. không gọi C_n là CUSUM (1706.03415-…md:115). Nếu thêm khóa thì thêm 03 vào cột "Chương" của dòng volkhonskiy2017 và gong2024neuralcusum.

## `wu2023scusum`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Wu, Suya; Diao, Enmao; Banerjee, Taposh; Ding, Jie; Tarokh, Vahid | cùng thứ tự ở arXiv, DataCite và PMLR | arXiv API; DataCite; PMLR | khớp |
| Tiêu đề | Quickest Change Detection for Unnormalized Statistical Models | arXiv: như refs.bib. Bản đăng PMLR: "Score-based Quickest Change Detection for Unnormalized Models" | arXiv; PMLR | khớp với arXiv; khác bản đăng |
| Năm | 2023 | arXiv v1 2023-02-01; PMLR 2023-04-11 | arXiv; PMLR | khớp |
| Nơi đăng | @misc, arXiv | AISTATS 2023: "Proceedings of The 26th International Conference on Artificial Intelligence and Statistics", PMLR 206; editors Ruiz, Dy, van de Meent | BibTeX của PMLR | lệch: chưa dùng bản đã đăng |
| Volume/issue/trang | không có | PMLR 206:10546–10565 | PMLR | lệch: thiếu, vì đang dùng @misc |
| DOI/arXiv ID/URL | 10.48550/arXiv.2302.00250; eprint 2302.00250 | DataCite "findable", version 1; doi.org 302 → arxiv.org/abs/2302.00250. arXiv comment: "A version of this paper has been accepted by … AISTATS 2023"; không có journal_ref | arXiv API; DataCite; doi.org | khớp |
| Phiên bản | v1 (2023-02-01) | arXiv chỉ có v1. Đã so với PDF của bản PMLR: eq. (8) (trang PDF 4) và Theorem 3, eq. (12) (trang PDF 5) cùng số hiệu, cùng nội dung; Algorithm 1 cùng đầu vào; giả định i.i.d. ở §4.1 "Problem Background" (trang PDF 3) | PDF wu23b.pdf trên PMLR | khớp nội dung với bản đăng ở các chỗ được trích |

- Phiên bản: bản đã đăng có ở PMLR 206. Locator trong bản thảo (eq. (8), Theorem 3) giữ nguyên được nếu chuyển sang bản đăng.
- Thu hồi / rút bài / đính chính: không thấy (arXiv chỉ có v1, không rút).

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 02-nen-tang.md:21 | Score-based CUSUM thay LLR bằng hiệu Hyvärinen score, dùng được cho mật độ chưa chuẩn hóa, vẫn cần mô hình của cả hai phân phối; cận ARL giả định dữ liệu i.i.d. (eq. (8), Theorem 3) | có, mục (1)–(3) | 2302.00250-score-based-cusum.md:65 (eq. 8, tr. 6). :73, tr. 7: "Input: Hyvarinen score functions SH(·, P∞) and SH(·, P1) of pre- and post-change distributions". :128 (Theorem 3, tr. 9). :27 (i.i.d., tr. 3) | khớp. HTML arXiv v1: eq. (8) "z_λ(X) = λ(S_H(X, P∞) − S_H(X, P1))"; Theorem 3 "E∞[T_SCUSUM] ≥ e^τ"; phần đóng góp: "delay and false alarm analysis of the SCUSUM algorithm in the i.i.d. setting" | ủng hộ |

- Dạng tường thuật: câu không nêu tên tác giả.
- Cột "Chương": "02", đủ.

### Đề xuất sửa

- [Vừa] [refs.bib wu2023scusum]: thay mục @misc arXiv bằng bản đã đăng. Bằng chứng: trang PMLR v206/wu23b và BibTeX của PMLR; eq. (8) và Theorem 3 trong PDF bản PMLR cùng số hiệu và nội dung với arXiv v1. Nếu giữ bản arXiv thì ghi lý do vào citations.md. Mục đề xuất:
  - `@inproceedings{wu2023scusum, author = {Wu, Suya and Diao, Enmao and Banerjee, Taposh and Ding, Jie and Tarokh, Vahid}, title = {Score-based Quickest Change Detection for Unnormalized Models}, booktitle = {Proceedings of The 26th International Conference on Artificial Intelligence and Statistics}, editor = {Ruiz, Francisco and Dy, Jennifer and van de Meent, Jan-Willem}, series = {Proceedings of Machine Learning Research}, volume = {206}, pages = {10546--10565}, publisher = {PMLR}, year = {2023}, url = {https://proceedings.mlr.press/v206/wu23b.html}}`
- [Vừa] [citations.md, dòng wu2023scusum]: "bản PMLR chưa đọc" → "bản PMLR (wu23b.pdf) đối chiếu 2026-10-24: eq. (8) ở trang PDF 4, Theorem 3 (eq. (12)) ở trang PDF 5, cùng số hiệu và nội dung với arXiv v1; giả định i.i.d. ở §4.1 (trang PDF 3)". Nếu chuyển refs.bib thì sửa cả cột "Tài liệu".

## `gong2024neuralcusum`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Gong, Tingnan; Lee, Junghwan; Cheng, Xiuyuan; Xie, Yao | v6: cùng thứ tự (arXiv API, DataCite). v1: Lee, Xie, Cheng. v4: Lee, Cheng, Xie. v5: Lee, Gong, Cheng, Xie | arXiv API; DataCite; trang abs v1, v4, v5 | khớp với v6 |
| Tiêu đề | Neural network-based {CUSUM} for online change-point detection | v6: như refs.bib. v1–v4: "Training Neural Networks for Sequential Change-point Detection" | arXiv | khớp với v6 |
| Năm | 2024 | v6: 2024-03-09; BibTeX do arXiv xuất: 2024. DataCite ("Issued") và OpenAlex W4307934029: 2022, theo v1 | arXiv; DataCite; OpenAlex | khớp với v6 và BibTeX của arXiv; khác năm ở DataCite |
| Nơi đăng | @misc, arXiv | Không thấy bản đăng. Crossref (query.bibliographic): không có. OpenAlex W4307934029: chỉ có vị trí arXiv. DBLP: chặn bot. OpenReview: không thuộc danh sách nguồn, không tra | Crossref; OpenAlex | khớp (chưa thấy bản đăng) |
| Volume/issue/trang | không có | không có | không áp dụng | không áp dụng |
| DOI/arXiv ID/URL | 10.48550/arXiv.2210.17312; eprint 2210.17312 | DataCite "findable", version 6; doi.org 302 → arxiv.org/abs/2210.17312 | DataCite; doi.org | khớp |
| Phiên bản | v6 (note) | v1 2022-10-31 đến v6 2024-03-09; v6 là bản mới nhất | arXiv abs | khớp |

- Phiên bản:
  - Bài ICASSP 2023 có trong Crossref: "Training Neural Networks for Sequential Change-Point Detection", Lee, Xie, Cheng, 2023-06-04, DOI 10.1109/ICASSP49357.2023.10095005.
  - Đó là bài khác (bản đầu, tác giả khác), không thay được arXiv v6.
- Thu hồi / rút bài / đính chính: không thấy (arXiv không rút).

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 02-nen-tang.md:22 | Gia số lấy từ bộ phân loại neural học online, phân biệt dữ liệu mới với dữ liệu tham chiếu; theo tác giả, gia số không gắn trực tiếp với LLR; phân tích ARL để cho công việc sau; ngưỡng chọn bằng mô phỏng (tr. 3, 11, 15) | có, mục (1)–(3) | 2210.17312-neural-cusum.md:78, tr. 3: "we convert the change-point detection problem into a binary classification problem". :114, tr. 11: "here the increments are not directly related to likelihood ratio". :150, tr. 11: "We leave the analysis of theoretical ARL to future work". :155 (tr. 15) | khớp. pdftotext v6: cả bốn câu trên đúng trang; tr. 15: "convert simulating τ … into simulating fixed length T sequences" | ủng hộ |

- Lưu ý: abstract (tr. 1, ghi chú :222) nói có "learning guarantees for … ARL and EDD". Bản thảo theo thân bài (tr. 11); citations.md mục (2) đã ghi điểm này.
- Dạng tường thuật: không nêu tên tác giả.
- Cột "Chương": "02", đủ.

### Đề xuất sửa

- [Nhẹ] [citations.md, dòng gong2024neuralcusum]: "DOI 10.1109/ICASSP49357.2023.10095005, theo trang công bố của Duke" → "DOI 10.1109/ICASSP49357.2023.10095005 (Crossref: 'Training Neural Networks for Sequential Change-Point Detection', Lee, Xie, Cheng, 2023-06-04)".
- [Nhẹ] [bản thảo 02-nen-tang.md:22] (tùy chọn): "… phân tích ARL lý thuyết được để cho công việc sau, …" → "… phân tích ARL lý thuyết được để cho công việc sau (dù abstract nêu bảo đảm học cho cả ARL và EDD), …". Lý do: tr. 1 và tr. 11 của cùng bản v6 nói khác nhau. Nêu ra để người đọc tra abstract không tưởng bản thảo trích sai.

## `holm1979`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Holm, Sture | Sture Holm | OpenAlex W2121044470 | khớp (một nguồn) |
| Tiêu đề | A Simple Sequentially Rejective Multiple Test Procedure | A Simple Sequentially Rejective Multiple Test Procedure | OpenAlex | khớp |
| Năm | 1979 | 1979 | OpenAlex | khớp |
| Nơi đăng | Scandinavian Journal of Statistics | Scandinavian Journal of Statistics | OpenAlex | khớp |
| Volume/issue/trang | 6; không có number; 65--70 | volume 6, issue null, 65–70 | OpenAlex (biblio) | khớp volume và trang; issue không tra được |
| DOI/arXiv ID/URL | không có | OpenAlex ghi DOI 10.2307/4615733. doi.org trả 404. Crossref trả "Resource not found". JSTOR https://www.jstor.org/stable/4615733 trả trang "Client Challenge" (curl và WebFetch) | doi.org; Crossref; JSTOR; OpenAlex | không tra được nguồn nhà xuất bản |
| Phiên bản | bản tạp chí | không tra được | không tra được | không tra được |

- Phiên bản: không tra được ngoài OpenAlex. Vị trí PDF mà OpenAlex trỏ tới (ime.usp.br) không phải nguồn nhà xuất bản; không mở.
- Thu hồi / rút bài / đính chính: không tra được qua Crossref, vì Crossref không có bản ghi. OpenAlex ghi `is_retracted: false`.

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 06-thiet-ke-thuc-nghiem.md:131 | "mỗi họ hiệu chỉnh Holm riêng [@holm1979]": chỉ tên thủ tục | có, mục (1) | citations.md ghi "Chưa đọc"; không có mục trong nen-tang.md | không tra được (JSTOR chặn) | ủng hộ (chỉ tên) |

- Tài liệu chưa đọc toàn văn: bản thảo không mô tả nội dung bài.
- Cột "Chương": "06", đủ.

### Đề xuất sửa

- [Vừa] [refs.bib holm1979]: mục chưa có DOI hay URL → thêm "url = {https://www.jstor.org/stable/4615733}", sau khi user mở bằng trình duyệt và xác nhận trang là bài của Holm (1979).
  - Không thêm trường doi: doi.org trả 404 và Crossref không có bản ghi (tra 2026-10-24).
  - Bằng chứng gián tiếp: 4615733 là hậu tố của DOI 10.2307/4615733 (tiền tố JSTOR) mà OpenAlex W2121044470 gán cho bài này. Trang JSTOR không mở được bằng công cụ (trang "Client Challenge").
- [Nhẹ] [refs.bib holm1979]: thiếu trường number; OpenAlex không ghi số issue. User xem số issue trên trang JSTOR rồi bổ sung nếu trang có ghi.
- [Nhẹ] [citations.md, dòng holm1979, cột "Link / DOI"]: thêm kết quả tra 2026-10-24 (doi.org 404; Crossref không có bản ghi; JSTOR "Client Challenge"), và thêm URL JSTOR sau khi user xác nhận.
- [Nhẹ] [bản thảo 01-mo-dau.md:56] (tùy chọn): "p Holm" xuất hiện lần đầu trong thân bài ở 01-mo-dau.md:56, còn khóa chỉ có ở 06:131. Tùy quy ước của tạp chí, có thể trích ở lần nhắc đầu; nếu vậy thì thêm 01 vào cột "Chương".

## `clopper1934`

### Metadata

| Trường | refs.bib | Nguồn chính thức | Nguồn tra | Kết quả |
|---|---|---|---|---|
| Tác giả | Clopper, C. J.; Pearson, E. S. | C. J. CLOPPER; E. S. PEARSON | Crossref | khớp |
| Tiêu đề | The Use of Confidence or Fiducial Limits Illustrated in the Case of the Binomial | như refs.bib, in hoa toàn bộ | Crossref | khớp |
| Năm | 1934 | 1934 | Crossref | khớp |
| Nơi đăng | Biometrika | Biometrika; Oxford University Press | Crossref | khớp |
| Volume/issue/trang | 26(4), 404--413 | 26, 4, 404-413 | Crossref | khớp |
| DOI/arXiv ID/URL | 10.1093/biomet/26.4.404 | 10.1093/biomet/26.4.404; doi.org 302 → academic.oup.com/biomet/article-lookup/doi/10.1093/biomet/26.4.404 | Crossref; doi.org | khớp, DOI phân giải |
| Phiên bản | bản tạp chí | chỉ có bản tạp chí | Crossref | khớp |

- Phiên bản: chỉ có bản tạp chí; toàn văn chưa đọc.
- Thu hồi / rút bài / đính chính: không thấy (Crossref không có trường update; `filter=updates` 0 kết quả).

### Dùng trong bài

| Vị trí | Bài viết khẳng định | Có trong citations.md | Ghi chú đọc (dòng, trang, trích) | Đối chiếu toàn văn | Kết quả |
|---|---|---|---|---|---|
| 07-ket-qua.md:48 | "CI Clopper–Pearson của PFA theo run … [@clopper1934]": chỉ tên thủ tục | có, mục (1) | citations.md ghi "Chưa đọc toàn văn; chỉ tra Crossref" | không áp dụng | ủng hộ (chỉ tên) |
| phu-luc.md:160 | "**CI Clopper–Pearson** [@clopper1934] …": chỉ tên thủ tục | có, mục (2) | như trên | không áp dụng | ủng hộ (chỉ tên) |

- Tài liệu chưa đọc toàn văn: bản thảo không mô tả nội dung bài.
- Dạng tường thuật: "Clopper–Pearson" là tên thủ tục, không phải câu tường thuật về tác giả.
- Cột "Chương": "07, PL", đủ.

### Đề xuất sửa

- [Nhẹ] [bản thảo 06-thiet-ke-thuc-nghiem.md:121] (tùy chọn): lần đầu nhắc "CI Clopper–Pearson" trong thân bài là 06:121, chưa có khóa (cũng nhắc lại ở 09-tinh-hop-le.md:73). Có thể thêm "[@clopper1934]" ở 06:121; nếu thêm thì thêm 06 vào cột "Chương".

## Tổng hợp nhóm 4

### Bảng đếm

| Hạng mục | Số |
|---|---|
| Số khóa | 12 |
| Metadata khớp / lệch / không tra được | 9 / 2 / 1. Lệch: volkhonskiy2017, wu2023scusum. Không tra được: holm1979, chỉ có OpenAlex; JSTOR, Crossref, doi.org đều không xác nhận được |
| Khóa có locator theo bản khác với bản trong refs.bib (đếm riêng, không tính vào "lệch") | 2: lei2018 (bản online-first so với bản in); angelopoulos2023 (arXiv v6 so với FnT) |
| Vị trí trích (khóa × vị trí) | 43 |
| Vị trí: ủng hộ / ủng hộ một phần / không thấy trong ghi chú / lệch trang | 38 / 4 / 0 / 1 |
| — trong 38 "ủng hộ", số vị trí chỉ dùng tên thủ tục | 6: page1954 ×3, holm1979 ×1, clopper1934 ×2 |
| — 4 "ủng hộ một phần" | moustakides1986 02:13 (dạng nhân); moustakides1986 02:15 (locator Theorem 1); page1954 phu-luc:117 ("CUSUM Bernoulli"); lei2018 05:91 (vế "tập hiệu chỉnh cố định") |
| — 1 "lệch trang" | lei2018 02:30 (tr. 2 → tr. 2–3) |
| Chỗ thiếu trong citations.md | 6: page1954 06:55 (cả cột "Chương"); page1954 05:69 (không có mục riêng); moustakides1986 02:17; lei2018 05:85; lei2018 05:91; angelopoulos2023 02:31 (vế chia dữ liệu) |
| Đối chiếu toàn văn: khớp / khớp một phần / không tìm thấy / không tra được | 20 / 1 / 0 / 5 khóa |
| — chi tiết "khớp" | lorden1971 3, moustakides1986 2, lei2018 3, angelopoulos2023 3, volkhonskiy2017 3, wu2023scusum 3, gong2024neuralcusum 3 |
| — "khớp một phần" | moustakides1986 Theorem 1: có ở tr. 1382 nhưng phát biểu khác dạng |
| — "không tra được" | page1954, papadopoulos2002, vovk2005, holm1979, clopper1934. Cả năm chỉ được trích tên hoặc trích qua Lei, nên không cần đối chiếu |
| — ghi chú nguồn đối chiếu | Lorden và Moustakides đối chiếu trên bản quét lưu trong repo, vì Project Euclid chặn bot |
| Đề xuất sửa: Nặng / Vừa / Nhẹ | 0 / 16 / 18 |

### Đề xuất sửa theo mức

**Nặng:** không có. Không thấy tài liệu không tồn tại, ID trỏ sai bài, bài bị rút hay thu hồi, hoặc khẳng định trái với nguồn.

**Vừa (16):**

- [Vừa] [bản thảo 02-nen-tang.md:15] moustakides1986: "[@moustakides1986, Theorem 1, tr. 1382]" → "[@moustakides1986, Lemma 2–3 và Theorem 1, tr. 1381–1383]" (Theorem 1 phát biểu cho φ tổng quát với E{N} = γ > 1; kết luận "N_P minimizes D̄(N)" ở tr. 1383, nối với D(N) qua Lemma 3 và Lemma 2).
- [Vừa] [citations.md, moustakides1986, mục (3)] moustakides1986: "Theorem 1 (tr. 1382): thủ tục Page tối ưu theo tiêu chí Lorden…" → "Lemma 2–3 (tr. 1381), Theorem 1 (tr. 1382) và lập luận đầu tr. 1383: …; Theorem 1 phát biểu cho hàm φ tổng quát với E{N} = γ > 1".
- [Vừa] [citations.md, moustakides1986] moustakides1986: chưa có mục cho 02:17 → thêm "(4) Chương 02 (mục 2.1): ba điều kiện … E∞N ≥ γ, eq. (3) (tr. 1379) …" và đánh số lại (6) thành (5) (nguyên văn ở mục moustakides1986).
- [Vừa] [citations.md, page1954, cột "Chương"] page1954: "02, 05, PL" → "02, 05, 06, PL" (06-thiet-ke-thuc-nghiem.md:55).
- [Vừa] [citations.md, page1954, cột "Bài viết nói gì"] page1954: chưa có mục cho 05:69 và 06:55 → thêm "(4) Chương 05 (mục 5.3) …" và "(5) Chương 06 (mục 6.3) …" (nguyên văn ở mục page1954).
- [Vừa] [bản thảo 02-nen-tang.md:30] lei2018: "[@lei2018, tr. 2]" → "[@lei2018, tr. 2–3]" (vế về hạng phân phối đều nằm đầu tr. 3 của bản JASA trên trang tác giả).
- [Vừa] [citations.md, lei2018, mục (4)] lei2018: "(eq. (2), tr. 2)" cho lý do hạng đều → "(tr. 2–3)".
- [Vừa] [refs.bib lei2018; bản thảo 02-nen-tang.md:27, 30, 32] lei2018: "tr. 2", "tr. 2", "tr. 4" theo bản online-first 1–18, còn refs.bib ghi bản in 1094–1111 → đổi sang "§2", "§2", "§2.2", hoặc ghi trong note rằng trang theo bản online-first (ánh xạ sang bản in chưa xác minh được, tandfonline 403).
- [Vừa] [bản thảo 05-phuong-phap.md:91] lei2018: "[@lei2018, Remark 3]" → "[@lei2018, Remark 3; @angelopoulos2023, §3.2]" (Remark 3 không nói về tập hiệu chỉnh cố định; Angelopoulos & Bates v6 tr. 14 có câu tương ứng).
- [Vừa] [citations.md, lei2018] lei2018: chưa có mục cho 05:85 và 05:91 → thêm "(5) Chương 05 (mục 5.4): áp bổ đề cho cặp (M, U); cận 1 − r/(n+1) suy từ lập luận hạng đều (tr. 2–3); … Remark 3 … Remark 1 …" (nguyên văn ở mục lei2018).
- [Vừa] [refs.bib angelopoulos2023] angelopoulos2023: locator theo arXiv v6 nhưng mục trỏ bản FnT → ghi trong note rằng số mục, phương trình, định lý theo arXiv:2107.07511v6, hoặc user xác nhận đánh số trên bản FnT, hoặc trích thẳng arXiv v6.
- [Vừa] [refs.bib volkhonskiy2017] volkhonskiy2017: mục thiếu pages, publisher, url và mang DOI preprint → "booktitle = {Proceedings of the Sixth Workshop on Conformal and Probabilistic Prediction and Applications}", thêm "pages = {132--153}", "publisher = {PMLR}", "url = {https://proceedings.mlr.press/v60/volkhonskiy17a.html}", bỏ "doi = {10.48550/arXiv.1706.03415}".
- [Vừa] [citations.md, volkhonskiy2017] volkhonskiy2017: "dải trang trong tập PMLR chưa đối chiếu" → "PMLR 60:132–153 (PMLR, tra 2026-10-24); PDF trên PMLR tự đánh số 1–22, câu được trích cùng trang với arXiv v1".
- [Vừa] [refs.bib wu2023scusum] wu2023scusum: @misc arXiv → @inproceedings bản AISTATS 2023, "Score-based Quickest Change Detection for Unnormalized Models", PMLR 206:10546–10565 (nguyên văn mục BibTeX ở mục wu2023scusum; eq. (8) và Theorem 3 cùng số hiệu ở bản PMLR).
- [Vừa] [citations.md, wu2023scusum] wu2023scusum: "bản PMLR chưa đọc" → "bản PMLR đối chiếu 2026-10-24: eq. (8) ở trang PDF 4, Theorem 3 (eq. (12)) ở trang PDF 5, cùng số hiệu và nội dung với arXiv v1".
- [Vừa] [refs.bib holm1979] holm1979: chưa có DOI hay URL → thêm "url = {https://www.jstor.org/stable/4615733}" sau khi user xác nhận trên trình duyệt; không thêm doi (doi.org 404, Crossref không có bản ghi).

**Nhẹ (18):**

- [Nhẹ] [bản thảo 02-nen-tang.md:15] lorden1971: "Theorem 3 và đoạn Remark ngay trước" → "Theorem 3 và đoạn ngay trước" (câu về thủ tục Page ở đoạn sau đoạn "REMARK.").
- [Nhẹ] [citations.md, lorden1971, mục (4)] lorden1971: "đoạn Remark ngay trước" → "đoạn ngay trước Theorem 3 (sau đoạn REMARK)".
- [Nhẹ] [bản thảo 02-nen-tang.md:13] moustakides1986: trích Moustakides chung với công thức dạng cộng → tách thành "Moustakides viết thủ tục này ở dạng nhân, tương đương khi ngưỡng lớn hơn 1 [@moustakides1986, eq. (4)–(5), tr. 1380]".
- [Nhẹ] [citations.md, moustakides1986, mục (2)] moustakides1986: thêm "; tác giả ghi định nghĩa này hơi khác cách thường dùng, tương đương khi μ > 1 (tr. 1380)".
- [Nhẹ] [bản thảo phu-luc.md:117] page1954: "CUSUM Bernoulli [@page1954] trên x_k = `p_err`" → "CUSUM [@page1954] trên dãy Bernoulli x_k = `p_err`" (chưa kiểm được bài gốc xét trường hợp Bernoulli).
- [Nhẹ] [refs.bib page1954] page1954: "number = {1-2}" → "number = {1--2}".
- [Nhẹ] [bản thảo 02-nen-tang.md:31] angelopoulos2023: "[@angelopoulos2023, Theorem 1]" → "[@angelopoulos2023, §1, Theorem 1]".
- [Nhẹ] [citations.md, angelopoulos2023, mục (1)] angelopoulos2023: thêm "; §1 (tr. 4): mô hình đã fit trước, tập hiệu chỉnh gồm n điểm chưa dùng khi train".
- [Nhẹ] [refs.bib angelopoulos2023, wu2023scusum, gong2024neuralcusum]: note tiếng Việt sẽ in ra trong danh mục → dịch hoặc bỏ nếu bản cuối viết tiếng Anh.
- [Nhẹ] [refs.bib vovk2005] vovk2005 (tùy chọn): chưa có địa chỉ xuất bản → thêm "address = {New York, NY}".
- [Nhẹ] [bản thảo 02-nen-tang.md:47–48] volkhonskiy2017 (tùy chọn): "tr. 7", "tr. 4, 7" → "§3.3, eq. (9)" và "§2.2, §3.4", vì refs.bib sẽ ghi trang 132–153.
- [Nhẹ] [bản thảo 03-cong-trinh-lien-quan.md:83] volkhonskiy2017, gong2024neuralcusum: "Neural CUSUM và Volkhonskiy et al. đã ghép CUSUM với …" → thêm khóa "[@gong2024neuralcusum]", "[-@volkhonskiy2017]" và viết "phép cộng dồn kiểu CUSUM" (bài gốc không gọi C_n là CUSUM).
- [Nhẹ] [citations.md, gong2024neuralcusum] gong2024neuralcusum: "theo trang công bố của Duke" → "theo Crossref (Lee, Xie, Cheng, 2023-06-04)".
- [Nhẹ] [bản thảo 02-nen-tang.md:22] gong2024neuralcusum (tùy chọn): thêm "(dù abstract nêu bảo đảm học cho cả ARL và EDD)".
- [Nhẹ] [refs.bib holm1979] holm1979: chưa có number → user kiểm số issue trên JSTOR rồi bổ sung.
- [Nhẹ] [citations.md, holm1979, cột "Link / DOI"] holm1979: thêm kết quả tra 2026-10-24 và URL JSTOR sau khi user xác nhận.
- [Nhẹ] [bản thảo 01-mo-dau.md:56] holm1979 (tùy chọn): trích Holm ở lần nhắc đầu trong thân bài.
- [Nhẹ] [bản thảo 06-thiet-ke-thuc-nghiem.md:121] clopper1934 (tùy chọn): thêm "[@clopper1934]" ở lần nhắc đầu "CI Clopper–Pearson".
