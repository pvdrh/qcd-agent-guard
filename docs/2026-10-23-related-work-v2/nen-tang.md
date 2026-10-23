# Tài liệu nền (nhóm F): thông tin thư mục và kết quả có thể trích

- Ngày lập: 2026-10-23. Nhóm F của Task 2, plan `plans/2026-10-23-arxiv-v1.md`.
- Phạm vi: 14 tài liệu ứng viên. Plan các chương 02, 05, 06 sẽ chốt danh sách trích thật.
- Quy ước:
  - Mọi URL truy cập ngày 2026-10-23.
  - "(tr. N)" ở câu gốc là số thứ tự trang trong file PDF ghi ngay trên khối câu gốc (đúng giá trị tham số `pages` của Read).
  - Với hai bài tạp chí bản quét (Lorden 1971, Moustakides 1986), số trang tạp chí in trên từng trang được ghi kèm trong phần mô tả, dạng "tr. 5 = tạp chí 1901".
  - Câu gốc lấy từ trang web ghi "(trang web: URL)".
- Cách kiểm câu gốc:
  - PDF có lớp text (arXiv, NeurIPS, bản JASA): đối chiếu tự động với text do `pdftotext` trích, đúng trang ghi. Mọi câu đều khớp.
  - PDF bản quét (Lorden, Moustakides): đối chiếu bằng mắt trên ảnh trang.
  - Dấu nháy đơn giữ đúng ký tự của nguồn: PDF dùng ’, trang web dùng '.
- PDF tải về: `paper/related-v2/<khóa>/`, không commit. Chỉ tải khi có bản mở. Nguồn tải ghi ở từng mục.
- Không tải dataset hay code. Card CodeTraceBench chỉ đọc file README.md và metadata qua API của Hugging Face.

## Bảng tóm tắt

| Khóa | Thông tin thư mục | Toàn văn | Ghi chú chính |
|---|---|---|---|
| page1954 | Đủ (OUP, Crossref) | Không đọc được (thuê bao, không có bản mở) | Chỉ nên trích làm nguồn gốc của CUSUM |
| lorden1971 | Đủ | Đã đọc 12/12 trang (bản quét, CaltechAUTHORS) | Theorem 2–3: CUSUM tối ưu tiệm cận |
| moustakides1986 | Đủ | Đã đọc 9/9 trang (bản quét, trang tác giả qua Wayback) | Theorem 1: CUSUM tối ưu đúng theo tiêu chí Lorden |
| vovk2005 | Đủ, kèm ấn bản 2 (2022) | Không đọc được | Chưa xác định mục định nghĩa inductive conformal |
| papadopoulos2002 | Đủ | Không đọc được (chỉ abstract) | Inductive Confidence Machine |
| lei2018 | Đủ; chưa xác định ánh xạ trang bản in | Đọc chọn lọc arXiv v2 và bản JASA của tác giả | Số định lý hai bản khác nhau |
| angelopoulos2023 | Đủ | arXiv v6: có. Bản FnT: không | Số mục theo arXiv v6 |
| ke2017 | Thiếu số trang (chưa xác định được) | Đọc tr. 1–3 (PDF kỷ yếu NeurIPS) | Phiên bản dùng: lightgbm 4.6.0 |
| wang2025openhands | Đủ; 2 tên tác giả lệch giữa arXiv và ICLR | Đọc tr. 1–3 (arXiv v3) | Event stream |
| yang2024sweagent | Đủ | Đọc tr. 1–2 (arXiv v3) | ACI |
| minisweagent | Đủ (phần mềm) | Không có bài báo; đã đọc README | README yêu cầu trích bài SWE-agent |
| merrill2026terminalbench | Đủ; danh sách tác giả 84 hay 85 tùy nguồn | Đọc tr. 1–2, 6, 51–52 (arXiv v1) | Terminus 2 không có bài riêng |
| ruff | Đủ (phần mềm) | Không có bài báo | Không có hướng dẫn trích dẫn chính thức |
| codetracebench-card | Đủ | Đã đọc toàn bộ card | Một số số liệu trong card không khớp nhau |

## page1954 — Continuous Inspection Schemes

- Thông tin thư mục:
  - Tác giả: E. S. Page. Trang OUP ghi đơn vị Statistical Laboratory, University of Cambridge.
  - Năm và tiêu đề: 1954. "Continuous Inspection Schemes". Crossref ghi tiêu đề in hoa toàn bộ.
  - Nơi đăng: *Biometrika*, tập 41, số 1–2, tr. 100–115. Trang OUP ghi ngày 01/06/1954.
  - Nhà xuất bản: Oxford University Press.
  - DOI: 10.1093/biomet/41.1-2.100. ISSN 0006-3444 (bản in), 1464-3510 (bản điện tử), theo Crossref.
- Nguồn đã mở:
  - https://doi.org/10.1093/biomet/41.1-2.100, chuyển hướng tới https://academic.oup.com/biomet/article-lookup/doi/10.1093/biomet/41.1-2.100.
  - https://api.crossref.org/works/10.1093/biomet/41.1-2.100.
  - Đã thử JSTOR nhưng trang không tải được qua công cụ. Không dùng.
- Đã đọc: chỉ trang thông tin.
  - Trang OUP yêu cầu thuê bao hoặc mua và không hiển thị abstract.
  - Không tìm được bản mở trên arXiv hay trang tác giả, nên không tải PDF.
  - Toàn văn: không đọc được.
- Kết quả có thể trích:
  - Chỉ nên trích Page (1954) làm nguồn gốc của thủ tục CUSUM ("Page's procedure"). Không nên mô tả định nghĩa, công thức hay ARL như thể đã đọc bài gốc.
  - Mô tả thủ tục Page qua các nguồn thứ cấp đã đọc toàn văn:
    - Lorden (1971), eq. (2)–(3), tr. 1–2 (tạp chí 1897–1898): thống kê T_n và công thức đệ quy T_n = (T_{n−1} + log f1(X_n)/f0(X_n))^+.
    - Cũng ở tr. 2 (tạp chí 1898), Lorden ghi rằng Page gọi E0N và E1N là average run length (A.R.L.).
    - Moustakides (1986), tr. 2 (tạp chí 1380): Page's stopping time viết ở dạng nhân, kèm ghi chú rằng dạng này hơi khác cách định nghĩa thường gặp.
  - Hai nguồn trên đều liệt kê Page (1954), Biometrika 41, 100–115, khớp Crossref: Lorden (1971), tài liệu [6], tr. 12 = tạp chí 1908; Moustakides (1986), tài liệu [4], tr. 9 = tạp chí 1387.
- Trạng thái: chưa xác minh (user tra ở Task 17 của plan arxiv-v1).

## lorden1971 — Procedures for Reacting to a Change in Distribution

- Thông tin thư mục:
  - Tác giả: G. Lorden (California Institute of Technology).
  - Năm và tiêu đề: 1971. "Procedures for Reacting to a Change in Distribution".
  - Nơi đăng: *The Annals of Mathematical Statistics*, tập 42, số 6, tr. 1897–1908, tháng 12/1971.
  - Nhà xuất bản: Institute of Mathematical Statistics. ISSN 0003-4851.
  - DOI: 10.1214/aoms/1177693055.
  - Bài nhận ngày 27/07/1970 (in ở tr. 1897).
- Nguồn đã mở:
  - https://api.crossref.org/works/10.1214/aoms/1177693055.
  - Project Euclid (https://projecteuclid.org/journals/annals-of-mathematical-statistics/volume-42/issue-6/Procedures-for-Reacting-to-a-Change-in-Distribution/10.1214/aoms/1177693055.full): bị chặn bot (Incapsula), không đọc được.
  - Kho CaltechAUTHORS của cơ quan tác giả: https://authors.library.caltech.edu/records/n9ryc-0sr08 (resolver CaltechAUTHORS:LORams71).
    - PDF: https://authors.library.caltech.edu/records/n9ryc-0sr08/files/LORams71.pdf?download=1.
    - MD5 của file tải về khớp với MD5 ghi trên trang (5061d60e5cb653433bc0fa83b635e26f).
    - Trang ghi điều khoản: "No commercial reproduction, distribution, display or performance rights in this work are provided."
  - Lưu tại `paper/related-v2/lorden1971/LORams71.pdf`.
- Đã đọc: toàn văn, 12/12 trang PDF.
  - Bản quét, không có lớp text.
  - Trang PDF N ứng với trang tạp chí 1896 + N. Số trang tạp chí in trên từng trang.
- Kết quả có thể trích:
  - Tiêu chí độ trễ kiểu minimax Ē1N (eq. 1, tr. 1 = tạp chí 1897).
    - Định nghĩa: sup theo thời điểm thay đổi m của ess sup E_m[(N − m + 1)^+ | X_1, …, X_{m−1}].
    - Báo động giả được kiểm soát bằng ràng buộc E0N ≥ γ (tr. 1).
  - Thủ tục Page (eq. 2) và công thức đệ quy (eq. 3), tr. 1–2 (tạp chí 1897–1898).
  - Theorem 1 (tr. 3 = tạp chí 1899): trường hợp phân phối sau thay đổi thuộc một họ {Fθ} (composite).
  - Theorem 2 (tr. 4 = tạp chí 1900): từ stopping variable N với P0(N < ∞) ≤ α, dựng N* = min_k {N_k + k − 1}. Khi đó E0N* ≥ 1/α và Ē1N* ≤ E1N.
  - Theorem 3 (tr. 5 = tạp chí 1901).
    - Gọi n(γ) là infimum của Ē1N trên các stopping variable thỏa E0N ≥ γ.
    - Khi γ → ∞, n(γ) ~ log γ / I1, với I1 = E1 log[f1(X)/f0(X)] < ∞.
    - Đoạn Remark ngay trước Theorem 3 (tr. 5) cho thấy thủ tục Page đạt cận này một cách tiệm cận, nhờ Theorem 2 áp dụng cho SPRT một phía.
  - Điều kiện của các kết quả, theo bài (tr. 1):
    - X_1, X_2, … độc lập; F0 và F1 đã biết; m chưa biết.
    - Ràng buộc báo động giả là kỳ vọng thời điểm dừng dưới P0 (kiểu ARL), không phải xác suất báo động giả trong một run hữu hạn.
- Câu gốc, từ PDF `paper/related-v2/lorden1971/LORams71.pdf`:

> "A problem of optimal stopping is formulated and simple rules are proposed which are asymptotically optimal in an appropriate sense." (tr. 1)
> "The problem is of central importance in quality control and also has applications in reliability theory and other areas." (tr. 1)

> "Theorem 3 establishes that this is asymptotically the best one can do." (tr. 5)

> "Carrying out Page’s procedure numerically is best handled by the recursive relation (3)." (tr. 10)

- Trạng thái: chưa xác minh (user tra ở Task 17 của plan arxiv-v1).

## moustakides1986 — Optimal Stopping Times for Detecting Changes in Distributions

- Thông tin thư mục:
  - Tác giả: George V. Moustakides. Đơn vị in trên bài: Institut de Recherche en Informatique et Systemes Aleatoires (Rennes).
  - Năm và tiêu đề: 1986. "Optimal Stopping Times for Detecting Changes in Distributions".
  - Nơi đăng: *The Annals of Statistics*, tập 14, số 4, tr. 1379–1387, tháng 12/1986 (Crossref ghi 1986-12-01).
  - Nhà xuất bản: Institute of Mathematical Statistics. ISSN 0090-5364, 2168-8966.
  - DOI: 10.1214/aos/1176350164.
  - Bài nhận tháng 01/1985, sửa tháng 10/1985 (in ở tr. 1379).
- Nguồn đã mở:
  - https://api.crossref.org/works/10.1214/aos/1176350164.
  - Project Euclid: bị chặn bot, không đọc được.
  - Trang danh sách bài của tác giả (Đại học Patras), mục [J10], có link PDF `downloads/journals/seq1986.pdf`.
    - Máy chủ gốc www.ssp.ece.upatras.gr không kết nối được ngày 2026-10-23.
    - Đã mở bản lưu Wayback của trang: http://web.archive.org/web/20240418095255/http://www.ssp.ece.upatras.gr/moustakides/articles.html.
  - PDF tải từ bản lưu Wayback của chính link trên trang tác giả: http://web.archive.org/web/20260716090119/https://www.ssp.ece.upatras.gr/moustakides/downloads/journals/seq1986.pdf.
  - Lưu tại `paper/related-v2/moustakides1986/seq1986.pdf`.
- Đã đọc: toàn văn, 9/9 trang PDF.
  - Bản quét bản in tạp chí, không có lớp text.
  - Trang PDF N ứng với trang tạp chí 1378 + N.
- Kết quả có thể trích:
  - Thiết lập (tr. 1 = tạp chí 1379):
    - X_i độc lập cùng phân phối; F0, F1 đã biết; thời điểm thay đổi m chưa biết.
    - Cho phép stopping time có ngẫu nhiên hóa.
    - Tiêu chí tối ưu theo Lorden: D(N) = sup_m ess sup E_m{[N − m + 1]^+ | 𝒴_{m−1}} (eq. 1–2).
    - Ràng buộc "rate of false detections": E∞{N} ≥ γ > 0 (eq. 3).
  - Page's stopping time dạng nhân (eq. 4–5, tr. 2 = tạp chí 1380): S_n = max{S_{n−1}, 1}·l(X_n), N_P = inf{n ≥ 1: S_n ≥ μ}.
    - Bài giả định l(X_1) không có nguyên tử dưới P∞.
    - Trường hợp tổng quát phải ngẫu nhiên hóa quyết định dừng mỗi khi S_n = μ (tr. 8–9 = tạp chí 1386–1387).
  - Kết quả chính: Page's stopping time tối ưu theo tiêu chí Lorden, không chỉ tối ưu tiệm cận.
    - Lemma 2 và Lemma 3 ở tr. 3 (tạp chí 1381).
    - Theorem 1 ở tr. 4 (tạp chí 1382); chứng minh ở tr. 8 (tạp chí 1386).
    - Trường hợp 1 ≥ γ > 0 xử lý riêng ở tr. 2.
  - Nhận xét cuối bài (tr. 9 = tạp chí 1387):
    - Tiêu chí D(N) chỉ xét tình huống xấu nhất trước thay đổi, nên có thể coi là bảo thủ.
    - Thủ tục Page kết hợp phát hiện với ước lượng: n lớn nhất ≤ N_P mà S_n ≤ 1 là ước lượng hợp lý cực đại của thời điểm thay đổi m.
    - Khi đối chiếu với định nghĩa τ̂ trong glossary, cần kiểm cách đánh chỉ số. Bài định nghĩa m là chỉ số của quan sát đầu tiên có phân phối F1 (tr. 1).
- Câu gốc, từ PDF `paper/related-v2/moustakides1986/seq1986.pdf`:

> "It is shown that Page’s stopping time is optimal for the detection of changes in distributions, in a well defined sense." (tr. 1)
> "This work is a generalization of an existing result where it was shown that Page’s stopping time is optimal asymptotically." (tr. 1)

> "We define optimality of a s.t. in the sense of Lorden [3]." (tr. 1)

> "We would like to minimize D(N) over those s.t. from the allowable class that satisfy the following constraint on the rate of false detections:" (tr. 1)

> "The criterion D(N) that we used takes into account only the worst possible situation before a change occurs; thus, it may be considered as conservative." (tr. 9)

> "In any case, Page’s s.t. is very popular and widely used in practice because it has the important property of combining detection and estimation." (tr. 9)

- Trạng thái: chưa xác minh (user tra ở Task 17 của plan arxiv-v1).

## vovk2005 — Algorithmic Learning in a Random World

- Thông tin thư mục, ấn bản 1:
  - Tác giả: Vladimir Vovk, Alexander Gammerman, Glenn Shafer.
  - Năm và tiêu đề: 2005. *Algorithmic Learning in a Random World*.
  - Nhà xuất bản: Springer. Hai trang Springer ghi khác nhau: trang sách ghi "Springer New York, NY", trang chương ghi "Springer, Boston, MA".
  - Số trang: XVI, 324. Ấn bản 1.
  - DOI: 10.1007/b106715.
  - ISBN: bản in 978-0-387-00152-4; eBook 978-0-387-25061-8. Trang Springer ghi eBook phát hành 05/12/2005.
  - Crossref (DOI 10.1007/b106715): ghi năm 2005, ISBN 0387001522, nhà xuất bản Springer-Verlag, không có trường tác giả.
- Thông tin thư mục, ấn bản 2 (để chọn khi trích):
  - Vovk, Gammerman, Shafer (2022). *Algorithmic Learning in a Random World*, 2nd ed. Springer Cham.
  - DOI: 10.1007/978-3-031-06649-8.
  - ISBN: hardcover 978-3-031-06648-1 (14/12/2022); softcover 978-3-031-06651-1 (14/12/2023); eBook 978-3-031-06649-8 (13/12/2022).
  - Số trang: XXVI, 476. 13 chương.
- Nguồn đã mở:
  - https://link.springer.com/book/10.1007/b106715.
  - https://link.springer.com/chapter/10.1007/0-387-25061-1_4.
  - https://link.springer.com/book/10.1007/978-3-031-06649-8.
  - https://www.alrw.net/ (trang sách của tác giả; không có PDF sách).
  - Crossref cho cả hai DOI.
- Đã đọc: chỉ trang thông tin. Cả hai ấn bản đều cần thuê bao và không có bản mở. Toàn văn: không đọc được, không tải.
- Mục lục ấn bản 1, theo trang Springer (thứ tự trên trang khớp với hậu tố DOI chương _1 … _10):
  1. Introduction (1–15)
  2. Conformal prediction (17–51)
  3. Classification with conformal predictors (53–96)
  4. Modifications of conformal predictors (97–130)
  5. Probabilistic prediction I: impossibility results (131–142)
  6. Probabilistic prediction II: Venn predictors (143–168)
  7. Beyond exchangeability (169–187)
  8. On-line compression modeling I: conformal prediction (189–221)
  9. On-line compression modeling II: Venn prediction (223–240)
  10. Perspectives and contrasts (241–273)
- Kết quả có thể trích:
  - Trích sách làm nguồn gốc của conformal prediction và tính hợp lệ dưới giả định randomness (i.i.d.). Xem câu gốc từ trang Springer bên dưới.
  - Mục cụ thể định nghĩa inductive (split) conformal predictor: chưa xác định được, vì chưa đọc toàn văn. Tên chương 4 gợi ý nội dung này, nhưng chưa xác minh.
  - Thông tin từ nguồn thứ cấp:
    - Lei et al. (2018, bản JASA, tr. 4) gọi chung split conformal là "inductive conformal inference" và dẫn Papadopoulos et al. (2002) cùng sách này.
    - Angelopoulos và Bates (arXiv v6, tr. 50) ghi rằng Theorem D.1 vẫn đúng dưới exchangeability và dẫn [1] là sách này.
    - Cũng nguồn đó (tr. 30) ghi Glenn Shafer đặt thuật ngữ "conformal predictor" ngày 01/12/2003 khi viết sách.
  - Ấn bản 2 có chương mới dùng conformal testing để bảo vệ thuật toán trước thay đổi phân phối (theo trang Springer). Đây là đầu mối cho phần công trình liên quan; chưa đọc.
  - Tên tác giả không thống nhất giữa các nguồn: trang ECML 2002 ghi "Volodya Vovk", sách ghi "Vladimir Vovk".
- Câu gốc:

> "Based on these approximations, a new set of machine learning algorithms have been developed that can be used to make predictions and to estimate their confidence and credibility in high-dimensional spaces under the usual assumption that the data are independent and identically distributed (assumption of randomness)." (trang web: https://link.springer.com/book/10.1007/b106715)

> "The third new chapter harnesses conformal testing procedures for protecting machine-learning algorithms against changes in the distribution of the data." (trang web: https://link.springer.com/book/10.1007/978-3-031-06649-8)

- Trạng thái: chưa xác minh (user tra ở Task 17 của plan arxiv-v1).

## papadopoulos2002 — Inductive Confidence Machines for Regression

- Thông tin thư mục:
  - Tác giả: Harris Papadopoulos, Kostas Proedrou, Volodya Vovk, Alex Gammerman. Trang Springer ghi cả bốn thuộc University of London; kho Royal Holloway cũng ghi nhận bài.
  - Năm và tiêu đề: 2002. "Inductive Confidence Machines for Regression".
  - Nơi đăng: T. Elomaa, H. Mannila, H. Toivonen (eds.), *Machine Learning: ECML 2002 — 13th European Conference on Machine Learning, Helsinki, Finland, August 19–23, 2002, Proceedings*.
  - Tùng thư: Lecture Notes in Computer Science, tập 2430 (phân nhánh LNAI), tr. 345–356.
  - Nhà xuất bản: Springer, Berlin, Heidelberg.
  - DOI: 10.1007/3-540-36755-1_29.
  - ISBN: bản in 978-3-540-44036-9; online 978-3-540-36755-0.
  - Ngày: trang chương ghi "Published: 20 September 2002"; trang sách ghi bản softcover phát hành 05/08/2002.
- Nguồn đã mở:
  - https://link.springer.com/chapter/10.1007/3-540-36755-1_29 (metadata và abstract).
  - https://link.springer.com/book/10.1007/3-540-36755-1.
  - https://api.crossref.org/works/10.1007/3-540-36755-1_29.
  - https://pure.royalholloway.ac.uk/en/publications/inductive-confidence-machines-for-regression/ (không có file toàn văn).
- Đã đọc: chỉ trang thông tin và abstract. Toàn văn cần thuê bao, không thấy bản mở, nên không đọc được.
- Kết quả có thể trích:
  - Theo abstract: bài đề xuất Inductive Confidence Machine (ICM), thay suy diễn transductive bằng suy diễn inductive.
  - Phạm vi chính là hồi quy, dựa trên Ridge Regression.
  - Abstract cho biết ICM nhanh hơn nhiều so với các kỹ thuật transductive.
  - Thông tin từ nguồn thứ cấp:
    - Angelopoulos và Bates (arXiv v6, tr. 30) gọi bài này ([2]) là bước phát triển split-conformal predictors năm 2002.
    - Cũng nguồn đó (tr. 50) ghi chứng minh tính hợp lệ của split conformal "first appearing in [2]".
  - Không trích định lý hay mục cụ thể của bài gốc, vì chưa đọc toàn văn.
  - Tên gọi "Inductive Confidence Machine" khác với "inductive conformal predictor" hay "split conformal" ở các tài liệu sau. Khi viết nên nói rõ mối liên hệ này là theo cách các nguồn thứ cấp nêu.
- Câu gốc:

> "In this paper we make a radical step of replacing transductive inference with inductive inference and define what we call the Inductive Confidence Machine (ICM); our main concern in this paper is the use of ICM in regression problems." (trang web: https://link.springer.com/chapter/10.1007/3-540-36755-1_29)

> "The inductive approach described in this paper may be the only option available when dealing with large data sets." (trang web: https://link.springer.com/chapter/10.1007/3-540-36755-1_29)

- Trạng thái: chưa xác minh (user tra ở Task 17 của plan arxiv-v1).

## lei2018 — Distribution-Free Predictive Inference for Regression

- Thông tin thư mục:
  - Tác giả: Jing Lei, Max G'Sell, Alessandro Rinaldo, Ryan J. Tibshirani, Larry Wasserman (Department of Statistics, Carnegie Mellon University).
  - Năm và tiêu đề: 2018. "Distribution-Free Predictive Inference for Regression".
  - Nơi đăng: *Journal of the American Statistical Association*, tập 113, số 523, tr. 1094–1111.
  - DOI: 10.1080/01621459.2017.1307116.
  - Ngày (Crossref): đăng online 2018-06-08; bản in 2018-07-03.
  - ISSN 0162-1459, 1537-274X. Nhà xuất bản theo Crossref: Informa UK Limited (Taylor & Francis).
  - Lịch sử bài in trên bản JASA: Received April 2016, Revised February 2017.
  - Bản arXiv: arXiv:1604.04173, v1 14/04/2016, v2 08/03/2017, 50 trang.
- Nguồn đã mở:
  - https://arxiv.org/abs/1604.04173.
  - https://arxiv.org/pdf/1604.04173v2, lưu tại `paper/related-v2/lei2018/1604.04173v2.pdf`.
  - Bản JASA trên trang tác giả: https://www.stat.cmu.edu/~ryantibs/papers/conformal-jasa.pdf, lưu tại `paper/related-v2/lei2018/conformal-jasa.pdf`.
    - Đây là bản online-first. Đầu trang ghi "2018, VOL. 0, NO. 0, 1–18" kèm DOI của bài. File có 18 trang.
  - https://api.crossref.org/works/10.1080/01621459.2017.1307116.
  - tandfonline.com trả lỗi 403, không đọc được.
- Đã đọc: arXiv v2 tr. 1–10 và bản JASA tr. 1–4. Chưa đọc phần chứng minh ở phụ lục và phần thực nghiệm.
- Số hiệu khác nhau giữa hai bản:
  - Theorem 2.1 và 2.2 (arXiv) ứng với Theorem 1 và 2 (JASA).
  - Remark 2.1 và 2.3 (arXiv) ứng với Remark 1 và 3 (JASA).
  - Phương trình (2) cùng số ở cả hai bản.
  - Bản in tr. 1094–1111 dài 18 trang (Crossref). Ánh xạ từ trang bản online-first sang trang bản in: chưa xác định được.
- Kết quả có thể trích:
  - Bổ đề phân vị mẫu: eq. (2), JASA tr. 2, arXiv tr. 6.
    - Cho U_1, …, U_n, U_{n+1} i.i.d. Bài ghi rằng lập luận vẫn đúng khi chỉ giả định exchangeable.
    - Khi đó P(U_{n+1} ≤ q̂_{1−α}) ≥ 1 − α. Ở đây q̂_{1−α} = U_(⌈(n+1)(1−α)⌉) nếu ⌈(n+1)(1−α)⌉ ≤ n, và q̂_{1−α} = ∞ nếu ngược lại.
    - Lý do: hạng của U_{n+1} phân phối đều trên {1, …, n+1}.
    - Dạng công thức này trùng với quy tắc ngưỡng ở `docs/2026-10-21-p2-design/preregistration-part-b.md` §3, mục "Hiệu chỉnh": cặp nhỏ thứ r = ⌈(n+1)(1−α)⌉ nếu r ≤ n, ngược lại h = +∞.
  - Theorem 2 (JASA tr. 4), tức Theorem 2.2 (arXiv tr. 10), cho split conformal theo Algorithm 2 (chia đôi mẫu, n chẵn):
    - Độ phủ ≥ 1 − α.
    - Nếu phần dư có phân phối liên tục thì độ phủ ≤ 1 − α + 2/(n+2).
  - Remark 1 (JASA tr. 3), tức Remark 2.1 (arXiv tr. 8): giả định liên tục chỉ cần cho cận trên. Dùng quy tắc phá thế hòa ngẫu nhiên thì bỏ được giả định này.
  - Remark 3 (JASA tr. 4), tức Remark 2.3 (arXiv tr. 8–9): bảo đảm là biên (marginal), lấy trên cả n + 1 mẫu. Đây không phải bảo đảm có điều kiện theo x.
  - JASA tr. 4 (arXiv tr. 10): split conformal trùng ý tưởng với "inductive conformal inference" (Papadopoulos et al. 2002; Vovk et al. 2005).
- Câu gốc, từ PDF `paper/related-v2/lei2018/conformal-jasa.pdf`:

> "The basic idea behind the theory of conformal prediction is related to a simple result about sample quantiles." (tr. 2)

> "For the second part only, we require that the residuals have a continuous distribution, which is quite a weak assumption, and is used to avoid ties when ranking the (absolute) residuals." (tr. 3)
> "By using a random tie-breaking rule, this assumption could be avoided entirely." (tr. 3)

> "Similar ideas have appeared in the online prediction literature known under the name inductive conformal inference (Papadopoulos et al. 2002; Vovk, Gammerman, and Shafer 2005)." (tr. 4)

- Trạng thái: chưa xác minh (user tra ở Task 17 của plan arxiv-v1).

## angelopoulos2023 — Conformal Prediction: A Gentle Introduction

- Thông tin thư mục:
  - Tác giả: Anastasios N. Angelopoulos, Stephen Bates. Trang Emerald ghi cả hai thuộc University of California, Berkeley.
  - Năm và tiêu đề: 2023. "Conformal Prediction: A Gentle Introduction".
  - Nơi đăng: *Foundations and Trends in Machine Learning*, tập 16, số 4, tr. 494–591. Ngày đăng 27/03/2023.
  - DOI: 10.1561/2200000101. ISSN 1935-8237 (bản in), 1935-8245 (bản điện tử).
  - Nhà xuất bản: Crossref ghi "Emerald". Link nowpublishers.com/article/Details/MAL-101 hiện chuyển hướng sang emerald.com.
  - Bản arXiv mang tiêu đề khác: "A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification", arXiv:2107.07511.
    - Có v1 (15/07/2021) đến v6 (07/12/2022). v6 là bản mới nhất, 51 trang.
- Nguồn đã mở:
  - https://arxiv.org/abs/2107.07511.
  - https://arxiv.org/pdf/2107.07511v6, lưu tại `paper/related-v2/angelopoulos2023/2107.07511v6.pdf`.
  - https://www.emerald.com/ftmal/article/16/4/494/1332423/Conformal-Prediction-A-Gentle-Introduction (đọc được metadata; trang ghi cần thuê bao).
  - https://api.crossref.org/works/10.1561/2200000101.
- Đã đọc:
  - arXiv v6, các trang 1–8, 14–22, 28–33, 35–36 và 49–51.
  - Bản FnT: không đọc được (thuê bao).
  - Số mục và số định lý dưới đây theo arXiv v6. Chưa xác định được bản FnT có đánh số giống hay không.
- Kết quả có thể trích:
  - Eq. (1) (tr. 4): 1 − α ≤ P(Y_test ∈ C(X_test)) ≤ 1 − α + 1/(n+1). Bài gọi đây là marginal coverage: xác suất lấy trên tính ngẫu nhiên của cả tập hiệu chỉnh lẫn điểm kiểm tra.
  - Theorem 1 (tr. 6): bảo đảm độ phủ của split conformal, với q̂ là phân vị ⌈(n+1)(1−α)⌉/n của điểm hiệu chỉnh. Bài gán định lý cho Vovk, Gammerman, Saunders [5] (1999).
  - Phụ lục D (tr. 50–51):
    - Theorem D.1 kèm chứng minh. Khi α < 1/(n+1) thì q̂ = ∞.
    - Định lý vẫn đúng dưới exchangeability, bài dẫn [1] (Vovk et al. 2005).
    - Theorem D.2 (cận trên) cần điểm có phân phối liên tục. Chứng minh dẫn "Theorem 2.2 of [83]", với [83] là Lei et al. (2018) (tr. 35).
  - §3.2 (tr. 14–15): độ phủ có điều kiện theo tập hiệu chỉnh là một biến ngẫu nhiên, phân phối Beta(n + 1 − l, l), với l = ⌊(n+1)α⌋.
    - Bài dẫn Vovk [14] cho kết quả này.
    - Bảng 1 (tr. 15), với δ = 0,1 và α = 0,1, cho cỡ tập hiệu chỉnh n(ε) cần để sai lệch độ phủ không quá ε (theo tác giả):
      - ε = 0,1: 22.
      - ε = 0,05: 102.
      - ε = 0,01: 2.491.
      - ε = 0,005: 9.812.
      - ε = 0,001: 244.390.
  - §4.1 (tr. 16–17): group-balanced conformal, hiệu chỉnh riêng cho từng nhóm. Proposition 1 (tr. 17) cho bảo đảm theo từng nhóm.
  - §4.4 (tr. 19–20): phát hiện outlier.
    - Hiệu chỉnh trên dữ liệu sạch, báo outlier khi điểm vượt q̂.
    - Eq. (14): P(C(X_test) = outlier) ≤ α. Bảo đảm này là Proposition 3 (tr. 20).
  - §4.5–4.6 (tr. 20–22): covariate shift và distribution drift. Các phương pháp ở các mục trước đều giả định điểm kiểm tra cùng phân phối với điểm hiệu chỉnh.
  - Chú thích 1 (tr. 5): cần phá thế hòa ngẫu nhiên thì mới đạt cận trên, nhưng bước ngẫu nhiên hóa này thường bị bỏ qua trong thực hành.
  - §7 (tr. 30): split-conformal predictors phát triển năm 2002 cùng Papadopoulos và Proedrou. [2] là Papadopoulos et al. (2002) (tr. 32).
  - Đầu mối phụ, không thuộc nhóm F và chưa mở: tr. 31 dẫn hai công trình dùng công cụ conformal để phát hiện điểm thay đổi trong chuỗi thời gian.
    - [61] Vovk (2021), "Testing randomness online".
    - [106] Volkhonskiy et al. (2017), "Inductive conformal martingales for change-point detection".
- Câu gốc, từ PDF `paper/related-v2/angelopoulos2023/2107.07511v6.pdf`:

> "In words, the probability that the prediction set contains the correct label is almost exactly 1 − α; we call this property marginal coverage, since the probability is marginal (averaged) over the randomness in the calibration and test points." (tr. 4)

> "Due to the discreteness of Y, a small modification involving tie-breaking is needed to additionally satisfy the upper bound (see [4] for details; this randomization is usually ignored in practice)." (tr. 5)

> "We note that the above is only a special case of conformal prediction, called split conformal prediction." (tr. 6)
> "This is the most widely-used version of conformal prediction, and it will be our primary focus." (tr. 6)

> "The key idea is that the coverage of conformal prediction conditionally on the calibration set is a random quantity." (tr. 14)

> "Conformal prediction can also be adapted to handle unsupervised outlier detection." (tr. 19)

> "In particular, we will guarantee that it does not return too many false positives." (tr. 19)

> "All previous conformal methods rely on Theorem 1, which assumes that the incoming test points come from the same distribution as the calibration points." (tr. 20)

> "This is a standard proof of validity for split-conformal prediction first appearing in [2], but we reproduce it here for completeness." (tr. 50)

- Trạng thái: chưa xác minh (user tra ở Task 17 của plan arxiv-v1).

## ke2017 — LightGBM: A Highly Efficient Gradient Boosting Decision Tree

- Thông tin thư mục:
  - Tác giả: Guolin Ke, Qi Meng, Thomas Finley, Taifeng Wang, Wei Chen, Weidong Ma, Qiwei Ye, Tie-Yan Liu. Đơn vị theo PDF tr. 1: Microsoft Research, Peking University, Microsoft Redmond.
  - Năm và tiêu đề: 2017. "LightGBM: A Highly Efficient Gradient Boosting Decision Tree".
  - Nơi đăng: *Advances in Neural Information Processing Systems 30* (NIPS 2017).
    - Biên tập: I. Guyon, U. Von Luxburg, S. Bengio, H. Wallach, R. Fergus, S. Vishwanathan, R. Garnett. Nhà xuất bản: Curran Associates, Inc.
    - Hội nghị: 31st Conference on Neural Information Processing Systems, Long Beach, CA, USA (chân trang tr. 1).
  - URL: https://proceedings.neurips.cc/paper_files/paper/2017/file/6449f44a102fde848669bdd9eb6b76fa-Paper.pdf.
  - DOI: trang kỷ yếu không ghi.
  - Số trang: chưa xác định được từ nguồn của nhà xuất bản. BibTeX chính thức để trống trường `pages`; README repo LightGBM ghi "pp. 3149-3157".
- Phần mềm:
  - Repo: https://github.com/lightgbm-org/LightGBM. GitHub API cho biết repo đã chuyển từ microsoft/LightGBM.
  - Giấy phép MIT. Repo không có CITATION.cff; mục "Reference Papers" trong README liệt kê bài này.
  - Dự án dùng lightgbm 4.6.0, theo `results/p4-eval/20261022-201757_seed0/env.txt` và `params.json`. PyPI ghi bản 4.6.0 tải lên ngày 2025-02-15.
- Nguồn đã mở:
  - https://papers.nips.cc/paper_files/paper/2017/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html.
  - BibTeX: https://papers.nips.cc/paper_files/paper/2017/file/6449f44a102fde848669bdd9eb6b76fa-Bibtex.bib.
  - PDF từ trang kỷ yếu NeurIPS, lưu tại `paper/related-v2/ke2017/6449f44a102fde848669bdd9eb6b76fa-Paper.pdf`. Đây là bản mở của nhà xuất bản, không phải arXiv hay trang tác giả.
  - GitHub API và README của repo; https://pypi.org/pypi/lightgbm/4.6.0/json.
- Đã đọc: tr. 1–3 trên tổng 9 trang (abstract, phần mở đầu, §2, Alg. 1–2, đầu §3).
- Kết quả có thể trích:
  - LightGBM là GBDT kết hợp GOSS (§3) và EFB (§4), xây trên thuật toán dựa histogram (Alg. 1, §2.1).
  - Theo tác giả, LightGBM tăng tốc huấn luyện GBDT thông thường tới hơn 20 lần với độ chính xác gần như không đổi (abstract, tr. 1).
  - Dùng khi nêu bộ chấm điểm GBDT của detector là LightGBM, kèm số phiên bản phần mềm.
- Câu gốc, từ PDF `paper/related-v2/ke2017/6449f44a102fde848669bdd9eb6b76fa-Paper.pdf`:

> "We call our new GBDT implementation with GOSS and EFB LightGBM." (tr. 1)
> "Our experiments on multiple public datasets show that, LightGBM speeds up the training process of conventional GBDT by up to over 20 times while achieving almost the same accuracy." (tr. 1)

> "Since the histogram-based algorithm is more efficient in both memory consumption and training speed, we will develop our work on its basis." (tr. 2)

- Trạng thái: chưa xác minh (user tra ở Task 17 của plan arxiv-v1).

## wang2025openhands — OpenHands: An Open Platform for AI Software Developers as Generalist Agents

- Thông tin thư mục:
  - Tác giả (24 người, theo arXiv và PDF): Xingyao Wang, Boxuan Li, Yufan Song, Frank F. Xu, Xiangru Tang, Mingchen Zhuge, Jiayi Pan, Yueqi Song, Bowen Li, Jaskirat Singh, Hoang H. Tran, Fuqiang Li, Ren Ma, Mingzhang Zheng, Bill Qian, Yanjun Shao, Niklas Muennighoff, Yizhe Zhang, Binyuan Hui, Junyang Lin, Robert Brennan, Hao Peng, Heng Ji, Graham Neubig.
  - Tiêu đề: "OpenHands: An Open Platform for AI Software Developers as Generalist Agents".
  - Nơi đăng: ICLR 2025 (International Conference on Learning Representations).
    - BibTeX kỷ yếu ICLR: biên tập Y. Yue, A. Garg, N. Peng, F. Sha, R. Yu; pages 65882–65919; volume 2025.
    - URL: https://proceedings.iclr.cc/paper_files/paper/2025/file/a4b6ad6b48850c0c331d1259fc66a69c-Paper-Conference.pdf.
  - arXiv: 2407.16741, v1 23/07/2024, v2 04/10/2024, v3 18/04/2025. Đã đọc v3; đầu trang ghi "Published as a conference paper at ICLR 2025".
  - DOI: 10.48550/arXiv.2407.16741 (DOI do arXiv cấp). Không thấy DOI cho bản kỷ yếu.
  - Tên tác giả lệch giữa hai nguồn: BibTeX ICLR ghi "Tran, Hoang" và "Shao, Daniel", còn arXiv và PDF ghi "Hoang H. Tran" và "Yanjun Shao". User cần chọn một nguồn.
- Repo:
  - https://github.com/OpenHands/OpenHands, giấy phép MIT, tạo ngày 2024-03-13.
  - GitHub API cho biết repo đã chuyển từ All-Hands-AI/OpenHands. Bài báo và card CodeTraceBench vẫn dùng link All-Hands-AI/OpenHands.
  - README hiện tại (HEAD, 2026-10-23) không có mục trích dẫn; repo không có CITATION.cff.
- Nguồn đã mở:
  - https://arxiv.org/abs/2407.16741.
  - https://arxiv.org/pdf/2407.16741v3, lưu tại `paper/related-v2/wang2025openhands/2407.16741v3.pdf`.
  - https://proceedings.iclr.cc/paper_files/paper/2025/hash/a4b6ad6b48850c0c331d1259fc66a69c-Abstract-Conference.html và BibTeX https://proceedings.iclr.cc/paper_files/paper/2722-/bibtex.
  - GitHub API và README.
- Đã đọc: tr. 1–3 của PDF v3, cộng tìm từ khóa trên toàn văn bằng `pdftotext`.
- Kết quả có thể trích:
  - OpenHands (tên cũ OpenDevin) là nền tảng mở cho agent làm việc qua viết code, dòng lệnh và duyệt web (abstract, tr. 1).
  - Kiến trúc event stream (§2.1, tr. 3): trạng thái của agent gồm chuỗi hành động và quan sát theo thứ tự thời gian.
  - Runtime là sandbox Docker (§2.2).
  - CodeActAgent là agent tổng quát mặc định (tr. 5, theo text trích từ PDF).
  - Dùng khi mô tả scaffold OpenHands trong CodeTraceBench; card ghi định dạng "OpenHands event stream".
  - Phiên bản OpenHands dùng để sinh trajectory của CodeTraceBench: card không ghi.
- Câu gốc, từ PDF `paper/related-v2/wang2025openhands/2407.16741v3.pdf`:

> "In this paper, we introduce OpenHands (f.k.a. OpenDevin), a platform for the development of powerful and flexible AI agents that interact with the world in similar ways to those of a human developer: by writing code, interacting with a command line, and browsing the web." (tr. 1)

> "A key component of this state is the event stream, which is a chronological collection of past actions and observations, including the agent’s own actions and user interactions (e.g., instructions, feedback)." (tr. 3)

> "Released under a permissive MIT license allowing commercial use, OpenHands is poised to support a diverse array of research and real-world applications across academia and industry." (tr. 3)

- Trạng thái: chưa xác minh (user tra ở Task 17 của plan arxiv-v1).

## yang2024sweagent — SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering

- Thông tin thư mục:
  - Tác giả: John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, Ofir Press (Princeton Language and Intelligence, Princeton University). Theo PDF, hai tác giả đầu đóng góp ngang nhau.
  - Năm và tiêu đề: 2024. "SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering".
  - Nơi đăng: *Advances in Neural Information Processing Systems 37* (NeurIPS 2024), tr. 50528–50652.
    - Biên tập: A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, C. Zhang. Nhà xuất bản: Curran Associates, Inc.
    - Trang kỷ yếu ghi ngày công bố 2024-12-16.
  - DOI: 10.52202/079017-1601. Crossref xác nhận DOI này và ghi nhà xuất bản là "Neural Information Processing Systems Foundation, Inc. (NeurIPS)".
  - arXiv: 2405.15793, v1 06/05/2024, v2 30/05/2024, v3 11/11/2024. Đã đọc v3.
  - Tên tác giả hơi khác giữa các nguồn: BibTeX NeurIPS ghi "Jimenez, Carlos" và "Narasimhan, Karthik"; BibTeX trong README ghi "Carlos E Jimenez" và "Karthik R Narasimhan".
- Repo:
  - https://github.com/SWE-agent/SWE-agent, giấy phép MIT.
  - GitHub API cho biết repo đã chuyển từ princeton-nlp/SWE-agent. Card CodeTraceBench vẫn dùng link princeton-nlp/SWE-agent.
  - README, mục "Citation & contact", cho BibTeX `yang2024sweagent`: booktitle "The Thirty-eighth Annual Conference on Neural Information Processing Systems", year 2024, url trỏ về arXiv.
- Nguồn đã mở:
  - https://arxiv.org/abs/2405.15793.
  - https://arxiv.org/pdf/2405.15793v3, lưu tại `paper/related-v2/yang2024sweagent/2405.15793v3.pdf`.
  - https://papers.neurips.cc/paper_files/paper/2024/hash/5a7c947568c1b1328ccc5230172e1e7c-Abstract-Conference.html và BibTeX https://papers.neurips.cc/paper_files/paper/24337-/bibtex.
  - https://api.crossref.org/works/10.52202/079017-1601.
  - GitHub API và README.
- Đã đọc: tr. 1–2 của PDF v3.
- Kết quả có thể trích:
  - Khái niệm agent-computer interface (ACI) (§2, tr. 2): gồm các lệnh mà agent dùng và định dạng phản hồi từ máy tính.
  - SWE-agent là một LM kết hợp với ACI cho các tác vụ kỹ nghệ phần mềm.
  - Theo tác giả, với GPT-4 Turbo, SWE-agent giải 12,47% trong 2.294 task của SWE-bench (tr. 2). Chỉ cần nếu bài nhắc tới kết quả này.
- Câu gốc, từ PDF `paper/related-v2/yang2024sweagent/2405.15793v3.pdf`:

> "SWE-agent’s custom agent-computer interface (ACI) significantly enhances an agent’s ability to create and edit code files, navigate entire repositories, and execute tests and other programs." (tr. 1)

> "We refer to the interface LM agents use to interact with computers as the agent-computer interface (ACI)." (tr. 2)

- Trạng thái: chưa xác minh (user tra ở Task 17 của plan arxiv-v1).

## minisweagent — mini-SWE-agent (repo GitHub)

- Thông tin thư mục (phần mềm):
  - Repo: https://github.com/SWE-agent/mini-swe-agent.
  - Giấy phép MIT. Văn bản giấy phép trên PyPI ghi "Copyright (c) 2025 Kilian A. Lieret and Carlos E. Jimenez".
  - Repo tạo ngày 2025-06-28 (GitHub API).
  - Phiên bản trên PyPI:
    - Bản đầu tiên: 1.1.0 (2025-07-23).
    - Bản 1.x cuối cùng: 1.17.5 (2026-01-30).
    - Bản 2.x đầu tiên: 2.0.0a1 (2026-02-02).
    - Bản mới nhất: 2.4.6 (kiểm ngày 2026-10-23).
  - README nhánh `main` là bản v2; bản v1 nằm ở nhánh `v1`.
  - Không có bài báo riêng, không có CITATION.cff.
- Cách trích dẫn chính thức: mục "Attribution" trong README (cả nhánh `main` và `v1`) đề nghị trích bài SWE-agent (`yang2024sweagent`, xem mục trên).
  - Terminal-Bench (arXiv v1, tr. 6) cũng trích Mini-SWE-Agent bằng (Yang et al., 2024).
- Nguồn đã mở:
  - GitHub API.
  - README nhánh main: https://github.com/SWE-agent/mini-swe-agent/blob/main/README.md.
  - README nhánh v1: https://github.com/SWE-agent/mini-swe-agent/blob/v1/README.md.
  - https://pypi.org/pypi/mini-swe-agent/json.
- Đã đọc: README của cả hai nhánh. Không có bài báo để đọc.
- Kết quả có thể trích, theo README nhánh v1:
  - Chỉ dùng bash và không dùng giao diện tool-calling của LM.
  - Lịch sử tuyến tính: trajectory chính là chuỗi messages gửi cho LM.
  - Mỗi hành động chạy bằng `subprocess.run` độc lập, không giữ một shell có trạng thái.
- Phiên bản mini-SWE-agent dùng để sinh trajectory của CodeTraceBench: card không ghi.
  - Card ghi định dạng "SWE-agent trajectory format".
  - Link agent trong card trỏ tới princeton-nlp/SWE-agent, tức repo SWE-agent chứ không phải repo mini-swe-agent.
- Câu gốc. Văn bản là phần hiển thị của Markdown, đã bỏ ký hiệu in đậm và định dạng code:

> "Does not have any tools other than bash — it doesn't even use the tool-calling interface of the LMs." (trang web: https://github.com/SWE-agent/mini-swe-agent/blob/v1/README.md)

> "Executes actions with subprocess.run — every action is completely independent (as opposed to keeping a stateful shell session running)." (trang web: https://github.com/SWE-agent/mini-swe-agent/blob/v1/README.md)

> "If you found this work helpful, please consider citing the SWE-agent paper in your work:" (trang web: https://github.com/SWE-agent/mini-swe-agent/blob/v1/README.md)

- Trạng thái: chưa xác minh (user tra ở Task 17 của plan arxiv-v1).

## merrill2026terminalbench — Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces (kèm Terminus 2)

- Thông tin thư mục:
  - Tiêu đề: "Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces".
  - Nơi đăng: ICLR 2026 (The Fourteenth International Conference on Learning Representations).
    - BibTeX kỷ yếu: biên tập C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, A. Faust; pages 40903–40986; volume 2026.
    - URL: https://proceedings.iclr.cc/paper_files/paper/2026/file/444a3737adaee10d86ad2ef5f74468e6-Paper-Conference.pdf.
  - OpenReview: https://openreview.net/forum?id=a7Qa4CcHak, lấy từ BibTeX trong README repo; chưa mở.
  - arXiv: 2601.11868, chỉ có v1 (17/01/2026), chuyên mục cs.SE. DOI 10.48550/arXiv.2601.11868.
  - Tác giả, đủ theo BibTeX kỷ yếu ICLR (84 người): Mike Merrill, Alexander Shaw, Nicholas Carlini, Boxuan Li, Harsh Raj, Ivan Bercovich, Lin Shi, Jeong Shin, Thomas Walshe, E. Kelly Buchanan, Junhong Shen, Guanghao Ye, Haowei Lin, Jason Poulos, Maoyu Wang, Marianna Nezhurina, Di Lu, Orfeas Menis Mastromichalakis, Zhiwei Xu, Zizhao Chen, Yue Liu, Robert Zhang, Leon Liangyu Chen, Anurag Kashyap, Jan-Lucas Uslu, Jeffrey Li, Jianbo Wu, Minghao Yan, Song Bian, Vedang Sharma, Ke Sun, Steven Dillmann, Akshay Anand, Andrew Lanpouthakoun, Bardia Koopah, Changran Hu, Etash Guha, Gabriel Dreiman, Jiacheng Zhu, Karl Krauth, Li Zhong, Niklas Muennighoff, Robert Amanfu, Shangyin Tan, Shreyas Pimpalgaonkar, Tushar Aggarwal, Xiangning Lin, Xin Lan, Xuandong Zhao, Yiqing Liang, Yuanli Wang, Zilong (Ryan) Wang, Changzhi Zhou, David Heineman, Hange Liu, Harsh Trivedi, John Yang, Junhong Lin, Manish Shetty, Michael Yang, Nabil Omi, Negin Raoof, Shanda Li, Terry Yue Zhuo, Wuwei Lin, Yiwei Dai, Yuxin Wang, Wenhao Chai, Shang Zhou, Dariush Wahdany, Ziyu She, Jiaming Hu, Zhikang Dong, Yuxuan Zhu, Sasha Cui, Ahson Saiyed, Arinbjörn Kolbeinsson, Christopher Rytting, Ryan Marten, Yixin Wang, Jenia Jitsev, Alex Dimakis, Andy Konwinski, Ludwig Schmidt.
  - Danh sách tác giả lệch giữa các nguồn. User cần chọn một nguồn:
    - arXiv v1 có 85 tác giả. Thêm "Jesse Hu" ở vị trí 79, sau Arinbjörn Kolbeinsson.
    - Jenia Jitsev ở vị trí 17 trên arXiv, 81 trong BibTeX ICLR và 16 trong README repo. README repo có 84 tác giả và không có Jesse Hu.
    - Một số tên có tên đệm ở nguồn này nhưng không có ở nguồn kia, ví dụ "Mike A. Merrill" và "Mike Merrill", "Gabriel H. S. Dreiman" và "Gabriel Dreiman".
- Terminus 2:
  - Không có bài báo hay BibTeX riêng.
  - Mô tả chính thức trong bài Terminal-Bench: §3.1 (tr. 6) và Phụ lục F (tr. 51, Hình 34).
  - Trang tài liệu của Harbor: https://harborframework.com/docs/terminus-2. Trang này chuyển hướng (308) tới tệp `docs/content/docs/agents/terminus-2.mdx` trong repo harbor-framework/harbor, commit 26106c6d9c66848a1440faf5724d336affac52aa.
- Repo:
  - Terminal-Bench 1: https://github.com/harbor-framework/terminal-bench-1, chuyển từ laude-institute/terminal-bench, giấy phép Apache-2.0. README mục "Citing Us" cho BibTeX `merrill2026terminalbench` (ICLR 2026).
  - Harbor: https://github.com/harbor-framework/harbor, chuyển từ laude-institute/harbor, giấy phép Apache-2.0.
    - CITATION.cff yêu cầu trích dạng phần mềm: "Harbor: A framework for evaluating and optimizing agents and models in container environments", tác giả "Harbor Framework Team".
    - Concept DOI: 10.5281/zenodo.20953922. Đã kiểm doi.org phân giải được (302 tới zenodo.org).
    - version v0.24.0, date-released 2026-10-05.
- Trang chính thức https://www.tbench.ai/ (2026-10-23): hiện giới thiệu Terminal-Bench 4.0. Trang không có mục về Terminus và không có hướng dẫn trích dẫn.
- Liên hệ với card CodeTraceBench:
  - Card trỏ Terminus2 tới https://github.com/TerminalBench/Terminus2. GitHub API trả 404 ngày 2026-10-23.
  - Card không ghi phiên bản Terminal-Bench (1.0 hay 2.0) và phiên bản Terminus 2 dùng để sinh trajectory. Chưa xác định được; có thể tra trong bài CodeTracer (nhóm A).
- Nguồn đã mở:
  - https://arxiv.org/abs/2601.11868.
  - https://arxiv.org/pdf/2601.11868v1, lưu tại `paper/related-v2/merrill2026terminalbench/2601.11868v1.pdf`.
  - https://proceedings.iclr.cc/paper_files/paper/2026/hash/444a3737adaee10d86ad2ef5f74468e6-Abstract-Conference.html và BibTeX https://proceedings.iclr.cc/paper_files/paper/9913-/bibtex.
  - GitHub API, README của terminal-bench-1 và harbor, CITATION.cff của harbor.
  - Tệp terminus-2.mdx.
  - https://www.tbench.ai/.
- Đã đọc: PDF tr. 1–2, 6 và 51–52, cộng tìm "Terminus" trên toàn văn bằng `pdftotext`.
- Kết quả có thể trích:
  - Terminal-Bench 2.0 gồm 89 task (abstract, tr. 1).
  - Harness Harbor hỗ trợ các agent Claude Code, Codex CLI, OpenHands, Mini-SWE-Agent và Terminus 2 (tr. 2).
  - Terminus 2 dùng đúng một công cụ là một terminal headless và chỉ chạy lệnh Bash (tr. 6).
  - Vòng lặp của Terminus 2 (tr. 51): LM sinh phím gõ, phím chạy trong tmux bên trong Docker, rồi output được trả lại cho model.
  - Terminus 2 có module tóm tắt ngữ cảnh (tr. 51).
- Câu gốc, từ PDF `paper/related-v2/merrill2026terminalbench/2601.11868v1.pdf`:

> "To this end, we present Terminal-Bench 2.0: a carefully curated hard benchmark composed of 89 tasks in computer terminal environments inspired by problems from real workflows." (tr. 1)

> "Tasks are specified using the Harbor task format and are run using the Harbor harness, which supports popular agents, including Claude Code, Codex CLI, OpenHands, and Mini-SWE-Agent, as well as our own agent, Terminus 2, which we developed as a neutral testbed for comparing model performance (Section 3.4)." (tr. 2)

> "To account for the constraints and biases of most agents, and to remain true to the benchmark’s premise, we created a simple scaffold, Terminus 2, which serves as a neutral testbed for comparing model performance." (tr. 6)
> "Terminus 2 has a single tool, a headless terminal, and completes tasks using only Bash commands." (tr. 6)

> "The agent operates in a simple loop where a language model produces keystrokes which are executed in a tmux shell inside a Docker container." (tr. 51)
> "After execution the results of the command’s output is returned to the model." (tr. 51)

> "Additionally, Terminus 2 incorporates a context summarization module which makes calls to a language model to condense the agent’s context when it reaches its model’s context limit." (tr. 51)

- Câu gốc từ trang tài liệu Harbor:

> "Terminus-2 is Harbor's reference agent implementation, designed as a research-preview agent for evaluating language models' capabilities in terminal environments." (trang web: https://harborframework.com/docs/terminus-2)

- Trạng thái: chưa xác minh (user tra ở Task 17 của plan arxiv-v1).

## ruff — Ruff (repo GitHub của Astral)

- Thông tin thư mục (phần mềm):
  - Tên: Ruff. Phát triển bởi Astral; PyPI ghi `author_email` là "Astral Software Inc." <hey@astral.sh>.
  - Repo: https://github.com/astral-sh/ruff, giấy phép MIT, tạo ngày 2022-08-09. Tài liệu: https://docs.astral.sh/ruff/.
  - Phiên bản dự án dùng: ruff 0.15.12. Nguồn: `results/p4-eval/20261022-201757_seed0/params.json`, `results/p4-latency/20261022-202514_seed0/params.json`, `results/p2-features/20261021-155710_seed0/env.txt`.
  - Bản 0.15.12 phát hành 2026-04-24, theo GitHub release https://github.com/astral-sh/ruff/releases/tag/0.15.12 và ngày tải lên PyPI.
- Cách trích dẫn:
  - Repo không có CITATION.cff và README không có mục trích dẫn (kiểm HEAD ngày 2026-10-23). Không có hướng dẫn trích dẫn chính thức.
  - Gợi ý của người ghi chú, không phải hướng dẫn chính thức, user quyết: trích dạng phần mềm kèm phiên bản và URL, ví dụ "Astral. Ruff (phiên bản 0.15.12) [phần mềm]. https://github.com/astral-sh/ruff".
- Nguồn đã mở:
  - GitHub API cho repo và cho release 0.15.12.
  - README dạng raw.
  - https://pypi.org/pypi/ruff/0.15.12/json.
- Đã đọc: README và metadata. Không có bài báo để đọc.
- Kết quả có thể trích: chỉ dùng để ghi tên công cụ và phiên bản, ở mục môi trường chạy và mục mô tả feature.
- Câu gốc:

> "An extremely fast Python linter and code formatter, written in Rust." (trang web: https://github.com/astral-sh/ruff)

- Trạng thái: chưa xác minh (user tra ở Task 17 của plan arxiv-v1).

## codetracebench-card — CodeTraceBench (card dataset trên Hugging Face)

- Thông tin thư mục (dataset):
  - Tên: NJU-LINK/CodeTraceBench. URL: https://huggingface.co/datasets/NJU-LINK/CodeTraceBench.
  - Revision dự án ghim (`qcd/download.py`): aa213b84ffb6690fc37ca15766d6ca174ec36d4d.
    - Ngày 2026-10-23, HF API trả sha của nhánh main đúng bằng revision này.
    - Card ở main và card ở revision ghim giống nhau từng byte.
  - Thời điểm theo HF API: createdAt 2026-04-14T08:36:48Z; lastModified 2026-04-14T09:07:53Z.
  - Giấy phép MIT, theo phần YAML của card và mục "License". Có tag arxiv:2604.11641. Dataset không gated.
- Cách trích dẫn theo card (mục "Citation"): BibTeX `li2026codetracer`.
  - Tiêu đề: "CodeTracer: Towards Traceable Agent States".
  - Tác giả: Li, Han; Yao, Yifan; Zhu, Letian; Feng, Rili; Ye, Hongyi; Wang, Jiaming; He, Yancheng; Zou, Pengyu; Zhang, Lehan; Lei, Xinping; Huang, Haoyang; Deng, Ken; Sun, Ming; Zhang, Zhaoxiang; Ye, He; Liu, Jiaheng.
  - journal "arXiv preprint arXiv:2604.11641", năm 2026.
  - Bài CodeTracer do nhóm A đọc, xem `2604.11641-codetracer.md`.
- Nguồn đã mở:
  - Card raw ở revision ghim: https://huggingface.co/datasets/NJU-LINK/CodeTraceBench/raw/aa213b84ffb6690fc37ca15766d6ca174ec36d4d/README.md.
  - Card raw ở main.
  - HF API: https://huggingface.co/api/datasets/NJU-LINK/CodeTraceBench.
  - GitHub API cho các link trong card.
  - Không tải dữ liệu.
- Đã đọc: toàn bộ card (217 dòng).
- Kết quả có thể trích (theo card):
  - Quy mô và nhãn: 4.316 trajectory, có "human-verified step-level annotations", với nhãn bước incorrect và unuseful.
  - Split:
    - verified: 1.000 trajectory (489 SWE-bench và 511 TerminalBench).
    - full: 3.316 trajectory (2.670 TerminalBench và 646 SWE-bench).
  - Agent (số trajectory và định dạng):
    - OpenHands: 1.242, "OpenHands event stream".
    - mini-SWE-agent: 1.024, "SWE-agent trajectory format".
    - Terminus2: 923, "Session recordings".
    - SWE-agent: 127, "SWE-agent trajectory format".
  - Model: Claude Sonnet 4, DeepSeek-V3.2, Kimi-K2, GPT-5, Qwen3-Coder-480B.
  - Task: 26 category, 3 mức khó. Mỗi trajectory có 1–666 bước và 1–67 stage.
  - Định nghĩa nhãn:
    - Incorrect steps: "Wrong state-changing actions (mislocalized edits, bad hypotheses, regressions)".
    - Unuseful steps: "Redundant exploration (repeated reads/searches without new evidence)".
  - Mô tả một số trường:
    - `incorrect_error_stage_count`: "Stages with >=50% incorrect steps".
    - `generated_at`: "ISO timestamp of annotation generation".
  - Số artifact: 3.291 file `bench_artifacts/full/*.tar.zst`.
- Quan sát số học trên card. Card không giải thích, và ghi chú này không suy diễn nguyên nhân:
  - 1.000 + 3.316 = 4.316.
  - Tổng bốn agent là 1.242 + 1.024 + 923 + 127 = 3.316. Con số này bằng split full, không bằng 4.316.
  - Có 3.291 artifact, ít hơn 25 so với 3.316 trajectory của split full.
  - Việc đối chiếu với bài CodeTracer và với data card của dự án thuộc nhóm A.
- Cách card mô tả nhãn:
  - Card dùng cụm "human-verified" (người kiểm), không nói rõ nhãn do người gán từ đầu hay do người kiểm lại nhãn đã sinh sẵn.
  - Đề tài đang gọi τ là "nhãn người gán". Khi viết nên dùng đúng cách mô tả của nguồn (card hoặc bài CodeTracer, nhóm A).
- Link agent trong card:
  - mini-SWE-agent trỏ tới princeton-nlp/SWE-agent.
  - Terminus2 trỏ tới github.com/TerminalBench/Terminus2, nhưng GitHub API trả 404.
  - OpenHands trỏ tới All-Hands-AI/OpenHands, nay chuyển hướng sang OpenHands/OpenHands.
  - Card không ghi phiên bản của scaffold nào.
- Câu gốc:

> "CodeTraceBench is a large-scale benchmark of 4,316 agent trajectories with human-verified step-level annotations for evaluating trajectory diagnosis systems." (trang web: https://huggingface.co/datasets/NJU-LINK/CodeTraceBench/blob/aa213b84ffb6690fc37ca15766d6ca174ec36d4d/README.md)
> "Each trajectory records the full action-observation sequence of a coding agent, annotated with incorrect and unuseful step labels." (trang web: https://huggingface.co/datasets/NJU-LINK/CodeTraceBench/blob/aa213b84ffb6690fc37ca15766d6ca174ec36d4d/README.md)

> "This dataset is released under the MIT License." (trang web: https://huggingface.co/datasets/NJU-LINK/CodeTraceBench/blob/aa213b84ffb6690fc37ca15766d6ca174ec36d4d/README.md)

- Trạng thái: chưa xác minh (user tra ở Task 17 của plan arxiv-v1).

## Việc để user tra ở Task 17

1. Chọn nguồn danh sách tác giả:
   - Terminal-Bench: arXiv có 85 tác giả, còn ICLR và README có 84. Thứ tự tác giả cũng khác nhau.
   - OpenHands: hai tên khác nhau giữa arXiv và ICLR ("Hoang H. Tran" và "Hoang Tran"; "Yanjun Shao" và "Daniel Shao").
2. Số trang của LightGBM (NIPS 2017): nguồn của nhà xuất bản không ghi; README repo ghi 3149–3157.
3. Lei et al. (2018): chọn số định lý theo bản JASA hay bản arXiv. Ánh xạ trang bản in 1094–1111 chưa xác định.
4. Angelopoulos và Bates: số mục theo arXiv v6. Cần kiểm bản FnT 2023 nếu trích kèm số mục.
5. Vovk et al.: chọn ấn bản 2005 hay 2022. Mục định nghĩa inductive conformal predictor chưa xác định.
6. Page (1954) và Papadopoulos et al. (2002): chưa đọc được toàn văn. Chỉ nên trích ở mức "nguồn gốc của phương pháp".
7. Moustakides (1986): PDF lấy từ bản lưu Wayback của trang tác giả, vì máy chủ gốc không truy cập được. Nên đối chiếu thêm với bản Project Euclid nếu truy cập được.
8. Phiên bản scaffold (OpenHands, SWE-agent, mini-SWE-agent, Terminus 2) và phiên bản Terminal-Bench sinh dữ liệu CodeTraceBench: card không ghi, cần tra bài CodeTracer.
