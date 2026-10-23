# Nhật ký review của bản arXiv v1

Mỗi chương một mục, theo khuôn ở `plans/2026-10-23-arxiv-v1.md` §5 (chu trình chương, bước C7). Các checkpoint của user cũng ghi ở đây.

## Tóm tắt gửi GVHD (2026-10-23)

- Tệp: `docs/2026-10-23-gvhd-brief/brief.md` (plan arxiv-v1, Task 3). Người đọc: GVHD.
- `python -I -X utf8 manuscript/scripts/check_numbers.py docs/2026-10-23-gvhd-brief/brief.md`: lỗi 0; cần kiểm tay 0; 17 claim có cột Tệp là `brief.md`.
- Cài ba số sai vào một bản sao (0,267 thay 0,276; 272 task; APC 1.540 USD): script báo 5 dòng lỗi, thoát mã 1.

### Vòng 1 — Đúng/sai, có bằng chứng
| Số hoặc mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| 1.214 run S (502 task); 1.012 run F⁺ (271 task) | E1 `table.csv`, section `metric`, M1, scope `all`, α = 0,1, metric `pfa_run` và `detect`: cột `n_runs`, `n_tasks` | Khớp (claim) |
| PFA theo run 0,089 [0,071; 0,108]; tỷ lệ phát hiện 0,276 [0,238; 0,312] | E1, hai hàng trên: `mean`, `lo`, `hi` | Khớp (claim) |
| A4: Δ = 0,033 [0,012; 0,054], p Holm = 0,01128 (α = 0,05); p Holm = 0,35700 (α = 0,1) | E1, section `test`, ref A4, hai mức α | Khớp (claim) |
| RQ2 ở α = 0,1: có ý nghĩa với B1, B2, B3; không với B0, B4; Δ dương ở cả 5 so sánh | Báo cáo P4 §2; E1 section `test` (p Holm của B0, B4 là 0,08998) | Khớp |
| CI 95% bootstrap theo cụm task; ngưỡng p Holm < 0,05 | Báo cáo P4, phần quy ước trình bày | Khớp (claim nguyên văn) |
| 2.765 run (119.225 step), M1 seed 0, laptop i5-8300H | Báo cáo P4 §8 và §1.1 | Khớp (claim nguyên văn) |
| p95 21,88 ms; p99 40,95 ms | E2 `table.csv`, section `time_ms`, scope `all`, `total_p95`, `total_p99` | Khớp (claim) |
| 49 feature | Phần B, mục 20 (bảng feature) | Khớp (claim nguyên văn) |
| Tên baseline B0–B4; A4 là "bỏ phần cộng dồn của CUSUM" | Phần B §1, §7 | Khớp |
| Định nghĩa run S, F⁺ và tỷ lệ phát hiện (a ≥ τ) | Phần A (định nghĩa F⁺); Phần B §5 | Khớp |
| Mô tả CURA, PrefixGuard, EarlyEval | `novelty-scan.md` §2, hàng 1–3 (CURA, EarlyEval đọc toàn văn; PrefixGuard đọc toàn văn v2) | Khớp; đối chiếu lại với ghi chú toàn văn của Task 2 khi xong |
| Bảng tạp chí; 12 trang, 220 USD/trang, 16 trang, APC 1.450 USD | `venue-check.md` §1, §2, §4 | Khớp (claim nguyên văn) |
| 25–35 trang một cột; khoảng 12 trang hai cột nếu chọn TSE | Design arXiv §4 | Khớp (claim nguyên văn) |
| Licence arXiv không thu hồi được; endorsement | `venue-check.md` §3 | Khớp |
| Lịch sử git, licence CodeTraceBench | Kiểm khi lập plan ngày 2026-10-23 (plan arxiv-v1, Task 18) | Khớp; kiểm lại đầy đủ nếu mở repo |

- Citation: bản tóm tắt không trích theo dạng citation. Ba arXiv ID đã được mở lại trên trang abstract ngày 2026-10-22 (`novelty-scan.md`); user chưa tra.
- Mọi số lấy từ run thật (E1, E2, `code_dirty: false`) hoặc tài liệu của dự án; không có số minh họa.

### Vòng 2 — Thẩm định
- Đủ năm nội dung của Task 3: nội dung bài; trạng thái kèm số có claim; công trình trùng hướng kèm hai giới hạn; bốn câu (a)–(d) kèm phương án và fact đã kiểm; lịch.
- Nhất quán với #21.3 (không claim "đầu tiên"; A4), #21.2 (`sn-jnl` tạm thời), #11 (nhãn Failure-as-a-Process), #4 (tiếng Việt trước), #6 (arXiv).
- Độ dài khoảng 2 trang kể cả bảng. Gửi thẳng thiết kế arXiv thì đơn giản hơn, nhưng tài liệu đó dài và viết cho nội bộ.

### Vòng 3 — Phản biện
1. Câu hỏi khó nhất của GVHD: với ba công trình gần, đóng góp có còn đủ cho tạp chí không? Bản tóm tắt nêu điểm phân biệt và hai giới hạn; quyết định thuộc GVHD và user. Câu khó thứ hai: tỷ lệ phát hiện 0,276 ở α = 0,1 có đủ dùng không? Bản tóm tắt chỉ nêu số; điểm vận hành bàn ở chương 08.
2. Giả định chưa kiểm: APC của TOSEM lấy từ kết quả tìm kiếm; licence của CodeTraceBench chưa rõ; mô tả ba công trình theo lượt quét 2026-10-22. Cả ba đều ghi rõ trong bản tóm tắt.
3. Mâu thuẫn: bản đầu ghi "mỗi số là trung bình 5 seed" cho cả độ trễ, trong khi độ trễ đo bằng M1 seed 0 (báo cáo P4 §8). Đã tách độ trễ ra mục riêng.
4. Nghe xuôi nhưng chưa có bằng chứng:
   - "chuyển scaffold chỉ cần hiệu chỉnh lại ngưỡng": RQ3 cách (a) có PFA vượt α khi Terminus2 là đích. Đã đổi thành mô tả thiết kế.
   - "A4 trả lời vì sao cần CUSUM": kết quả khác nhau giữa hai mức α. Đã đổi thành "được xét bằng A4".

### Đã sửa; giới hạn còn lại
- Đã sửa: độ trễ tách khỏi câu "trung bình 5 seed"; thêm định nghĩa S, F⁺, tỷ lệ phát hiện; EarlyEval ghi "không có bảo đảm về dừng nhầm" đúng như `novelty-scan.md`; câu về A4 và RQ3 viết lại trung tính; thêm tùy chọn open access của Springer và mức giảm phí của TOSEM.
- Đối chiếu với ghi chú toàn văn của Task 2 (`docs/2026-10-23-related-work-v2/`, commit `61a8e00`):
  - CURA dùng CUSUM, ngưỡng Learn-then-Test, không có τ: khớp (`2608.27808-cura.md`).
  - PrefixGuard: ngưỡng split conformal chỉ có từ v2 (`2605.06455-prefixguard.md`). Đã thêm "có từ phiên bản v2" và ghi rằng A4 cùng dạng quy tắc.
  - EarlyEval: không có bảo đảm, có nhiều scaffold: khớp (`2609.02783-earlyeval.md`).
  - Thay câu "đang được đọc lại" bằng kết quả đọc toàn văn; nêu Failure as a Process là công trình gần điểm thứ nhất nhất (README của thư mục ghi chú, §6).
- Thêm giới hạn của A4 (báo cáo P4 §9): A4 khác M1 ở cả phần cộng dồn lẫn phần chặn ±c.
- Licence CodeTraceBench: card khai báo MIT; repo dataset không có tệp LICENSE (HF API ở revision ghim trả 404 ngày 2026-10-23). Đã sửa câu "licence chưa rõ" cho đúng fact.
- `check_numbers.py` sau khi sửa: lỗi 0, kiểm tay 0, 17 claim.
- Còn lại: cách xưng hô "Thầy/Cô" để user chỉnh.
