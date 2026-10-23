# Bản preprint arXiv v1 — tóm tắt và các điểm xin ý kiến

- Ngày: 2026-10-23.
- Mục đích: báo cáo trạng thái đề tài và xin ý kiến Thầy/Cô về bốn điểm, trước khi làm bản tiếng Anh để đăng arXiv (nhóm cs.SE).

## 1. Nội dung bài báo

Bài báo xét bài toán phát hiện online bước lỗi đầu tiên τ trong một run của AI coding agent, tức là chỉ dựa vào phần run đã diễn ra; τ là nhãn do người gán của dataset CodeTraceBench.
Detector không gọi LLM lúc chạy: 49 feature rẻ từ ba kênh (artifact code qua ruff, process, bám yêu cầu) đi qua bộ chấm điểm GBDT, log-likelihood ratio rồi CUSUM.
Ngưỡng báo động đặt bằng split conformal theo từng scaffold, để xác suất báo động giả theo run (PFA) trên run thành công không vượt mức α (đảm bảo biên theo scaffold, áp cho PFA tính theo trọng số task); khi chuyển sang scaffold khác, model giữ nguyên và chỉ ngưỡng được hiệu chỉnh lại (RQ3).
Đánh giá trên 4 scaffold theo thủ tục đã đăng ký trước (pre-registration), so với 5 baseline và các ablation.

## 2. Trạng thái

- Các giai đoạn P0–P4 đã xong; báo cáo số liệu P4 được duyệt ngày 2026-10-22.
- Bản arXiv v1 gồm RQ1–RQ3 và độ trễ đo offline; phần plugin Claude Code (RQ4) để bản sau.
- Một số kết quả trên fold test; các tỷ lệ là trung bình 5 seed, khoảng trong ngoặc vuông là CI 95% bootstrap theo cụm task.
  - Phạm vi gộp có 1.214 run S (502 task) và 1.012 run F⁺ (271 task).
    Run S là run thành công; run F⁺ là run thất bại có ít nhất một bước bị gán nhãn sai, tức là có τ.
    Tỷ lệ phát hiện là tỷ lệ run F⁺ có báo động đầu tiên tại hoặc sau τ.
  - Ở α = 0,1 (họ kiểm định chính), M1 có PFA theo run 0,089 [0,071; 0,108] và tỷ lệ phát hiện 0,276 [0,238; 0,312].
  - RQ2: hiệu tỷ lệ phát hiện M1 − baseline dương ở cả 5 so sánh.
    Ở α = 0,1, khác biệt có ý nghĩa (p Holm < 0,05) với B1 (StuckDetector của OpenHands), B2 (CUSUM Bernoulli) và B3 (code gốc của Dubey); không có ý nghĩa với B0 (đếm bước) và B4 (FSM cycle-rate).
  - RQ1, ablation A4 (bỏ phần cộng dồn của CUSUM): ở α = 0,05 có Δ = 0,033 [0,012; 0,054], p Holm = 0,01128; ở α = 0,1 có p Holm = 0,35700.
- Độ trễ của M1 đo riêng, offline: phát lại 2.765 run (119.225 step) bằng M1 seed 0 trên laptop i5-8300H, thời gian xử lý mỗi step có p95 21,88 ms, p99 40,95 ms.
- Bản thảo chỉ trình bày số liệu, không kết luận phương pháp nào tốt hơn.

## 3. Công trình mới trùng hướng và cách định vị

- Lượt quét tài liệu ngày 2026-10-22 thấy ba công trình gần nhất, đều đăng năm nay:
  - CURA (arXiv 2608.27808): CUSUM trên telemetry, ngưỡng Learn-then-Test, miền computer-use, không có τ.
  - PrefixGuard (arXiv 2605.06455): ngưỡng split-conformal trên điểm max của run thành công (có từ phiên bản v2), đích suy từ kết cục run, không có τ, không dùng CUSUM.
  - EarlyEval (arXiv 2609.02783): LightGBM trên feature rẻ, không gọi LLM, nhiều scaffold, đích là kết cục run, không có bảo đảm về dừng nhầm.
- Vì vậy bản thảo không dùng claim "đầu tiên". Các điểm phân biệt còn đứng được trong phạm vi quét:
  - đích là τ do người gán, và độ trễ đo so với τ;
  - kênh artifact code;
  - ngưỡng conformal theo từng scaffold, chuyển scaffold chỉ bằng hiệu chỉnh lại ngưỡng, trên 4 scaffold.
- Câu hỏi "vì sao cần CUSUM thay vì đặt ngưỡng thẳng lên điểm" được xét bằng ablation A4 đã đăng ký trước; kết quả ở mục 2 khác nhau giữa hai mức α.
  A4 đặt ngưỡng conformal trên điểm max của run thành công, cùng dạng quy tắc với PrefixGuard v2.
  A4 khác M1 ở cả phần cộng dồn lẫn phần chặn ±c, nên hiệu M1 − A4 không tách riêng được tác dụng của phần cộng dồn.
- Bản thảo sẽ nêu rõ hai giới hạn: chưa so trực tiếp với CURA, PrefixGuard, EarlyEval; chưa đo giá trị của nhãn τ so với nhãn kết cục run.
- Lượt đọc toàn văn các công trình liên quan ngày 2026-10-23 không thấy công trình nào có đủ một trong ba điểm phân biệt trên.
  Gần nhất với điểm thứ nhất là Failure as a Process: prefix monitor dùng LLM, đối chiếu với nhãn t_lock do người chốt, trên coding agent; t_lock khác τ và bài không đặt ngưỡng.

## 4. Bốn điểm xin ý kiến

**(a) Tạp chí đích.** Thông tin từ trang chính thức, truy cập ngày 2026-10-22:

| Tạp chí | Preprint arXiv | Review | Chi phí | Độ dài, template |
|---|---|---|---|---|
| EMSE (Springer) | Được, bất kỳ lúc nào trong review | Single-blind | Không thu phí nộp, phí đăng (open access là tùy chọn có phí) | Không thấy giới hạn; khuyến nghị template Springer Nature |
| ASE (Springer) | Được | Single-blind | Như EMSE | Không thấy giới hạn; bắt buộc `sn-jnl` |
| SQJ (Springer) | Được | Single-blind | Như EMSE | Không thấy giới hạn; bắt buộc `sn-jnl` |
| IEEE TSE | Được; khi nộp phải thêm notice của IEEE lên preprint | Single-anonymous | Phần vượt 12 trang hai cột sau dàn trang tính 220 USD/trang | Kỳ vọng dưới 16 trang khi nộp |

- TOSEM, JSS, IST chưa kiểm được vì trang chính thức chặn truy cập tự động. Theo kết quả tìm kiếm (chưa mở được trang để xác nhận), TOSEM đã chuyển sang open access với APC 1.450 USD; Việt Nam có trong danh sách miễn hoặc giảm phí, mức cụ thể chưa rõ.
- Bản thảo dự kiến dài khoảng 25–35 trang một cột, cộng phụ lục; nếu chọn TSE thì phải cắt còn khoảng 12 trang hai cột.
- Trong lúc chờ, bản tiếng Anh tạm dùng template `sn-jnl`, dùng chung cho EMSE, ASE và SQJ.

**(b) Danh sách và thứ tự tác giả,** kèm đơn vị và email liên hệ.

**(c) Đồng ý đăng preprint arXiv trước khi nộp tạp chí.**
- Springer không coi preprint là đã xuất bản; khi nộp phải khai DOI và licence của preprint. IEEE cũng cho phép, kèm notice khi nộp và phiên bản mới có DOI khi được nhận.
- Licence chọn trên arXiv không thu hồi được, nên cần thống nhất trước khi nộp.
- Tài khoản arXiv cần endorsement cho bài đầu tiên trong một nhóm. Nếu Thầy/Cô đã có bài trong cs.SE, xin Thầy/Cô endorse.

**(d) Cách công bố code và dữ liệu.**
- Kiểm sơ bộ lịch sử git ngày 2026-10-23 không thấy nhãn Failure-as-a-Process theo run hay tệp bí mật nào từng được commit.
- Nhãn Failure-as-a-Process chỉ dùng để đánh giá và sẽ không được công bố theo run.
- Repo có τ theo run lấy từ CodeTraceBench. Card của dataset khai báo giấy phép MIT, nhưng repo dataset không có tệp LICENSE riêng (kiểm ngày 2026-10-23).
- Ba phương án:
  - mở repo hiện tại, sau khi kiểm lại toàn bộ lịch sử git;
  - tách một repo công khai chỉ gồm code và kết quả tổng hợp;
  - gửi code theo yêu cầu.

## 5. Lịch dự kiến

- Bản tiếng Việt viết trước, từng chương có kế hoạch riêng, rồi qua một lượt review độc lập.
- Sau đó làm bản tiếng Anh bằng LaTeX theo tạp chí được chọn, kiểm lại toàn bộ trích dẫn, rồi mới đăng arXiv.
- Xin Thầy/Cô cho biết có muốn đọc bản tiếng Việt trước khi làm bản tiếng Anh không.
