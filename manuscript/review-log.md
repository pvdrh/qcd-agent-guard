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

## Outline (2026-10-23)

- Tệp: `manuscript/outline.md` (plan arxiv-v1, Task 4). Skill `academic-paper`, mode `outline-only`, chạy trong phiên: intake điền từ thiết kế đã duyệt, bỏ bước tìm tài liệu, khuôn của structure architect áp thẳng vào outline.

### Vòng 1 — Đúng/sai, có bằng chứng
| Mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| Các mục nguồn được trỏ tới có tồn tại | `grep` tiêu đề của Phần A (§1–§9), Phần B (§1–§10), thiết kế P2 (§2.1–§2.4, §4), P3 (§4, §5, §11), P4 (§4.4, §4.6, §4.7, §11; P4-D1, D10, D11, D16, D18), data card (§1–§7), báo cáo P4 (§1.2–§9) | Có đủ |
| Tệp ghi chú được trỏ tới | `ls` `docs/2026-10-21-fsm-validation/notes.md`, `docs/2026-10-21-dubey-b3/notes.md`, 19 ghi chú của Task 2 | Có đủ |
| Section và phạm vi của phụ lục | E1 `table.csv`: section `metric`, `cp`, `edd_paired`, `pfa_expected`, `sens1`, `sens2`, `sens5a`, `sens5b`, `sens6`, `faap`, `position`, `f1`, `rq3_n`; scope `verified`, `SWE`, `TB`, `G3`, từng scaffold; metric `pfa_s0` | Có đủ; khớp danh sách APPENDIX của `render_report.py` |
| Đại lượng được đảm bảo ≤ α | Phần B §5: "PFA theo trọng số task … Đây là đại lượng được đảm bảo ≤ α" | Bản đầu ghi đảm bảo áp cho PFA theo run (mục 2.2): sai. Đã sửa 2.2 và 4.3 |
| Số trong outline | 4 scaffold, 5 baseline (Phần B §1); 15 run F⁺ của SWE-agent, outer 0–2, 3 step (báo cáo P4 §9); 49 feature (Phần B mục 20); 25–35 trang (design §4) | Khớp. Số từ đích là chỉ tiêu của plan, không phải số liệu |
| Không chương nào claim "đầu tiên" | `grep -n "đầu tiên" manuscript/outline.md`: 5 chỗ, đều là thuật ngữ ("bước lỗi đầu tiên", "bước incorrect đầu tiên"), mô tả bài khác, hoặc lời dặn không claim | Đạt |

- Citation: outline không trích tài liệu; chỉ trỏ tới ghi chú, mọi tài liệu ở trạng thái "chưa xác minh".
- Số liệu: outline không đưa số kết quả mới; số kết quả chỉ được nêu tên metric và nguồn.

### Vòng 2 — Thẩm định
- RQ1–RQ3 và độ trễ đều có mục thiết kế, kết quả, thảo luận (đối chiếu 1).
- BC1–BC8 đều có chỗ: sáu bảng ở thân bài, BC3 và BC7 ở phụ lục kèm đoạn tóm tắt ở thân bài (đối chiếu 2). Global Constraints cho phép thân bài hoặc phụ lục.
- Hai giới hạn của design §3 có chỗ ở 3.5, 8.3, 9.2, 9.3, 10 (đối chiếu 3), cùng mọi mục của báo cáo P4 §9 và thiết kế P3 §11.
- Nhất quán với #21 (phạm vi, A4, không claim "đầu tiên", `sn-jnl`), #11 (Failure as a Process chỉ có số tổng hợp), #13.4 (số LLM không so trực tiếp), #19 (tiêu chí của 7.7 chọn sau E1).
- Phương án đơn giản hơn: gộp 04 vào 05, gộp 09 vào 08. Không chọn, vì cấu trúc chương đã chốt ở design §4; bài SE thực nghiệm thường tách riêng phần threats to validity.

### Vòng 3 — Phản biện
1. Câu hỏi khó nhất về outline: tổng 15.700 từ có quá dài so với 25–35 trang không? Ước lượng dựa trên giả định một từ tiếng Anh ứng với khoảng 1,4 âm tiết tiếng Việt; giả định này chưa đo. Plan từng chương kiểm lại độ dài; nếu GVHD chọn TSE thì bản Anh phải cắt mạnh (U4).
2. Giả định chưa kiểm:
   - mục 1.1 cần nguồn cho câu "nhu cầu giám sát online rẻ": paper gốc trong `paper/` chưa có ghi chú đọc kèm câu gốc, plan chương 01 phải xử lý;
   - các hình ứng viên (Hình 1–3) có thể bị bỏ ở plan chương;
   - giới hạn độ dài abstract chưa tra.
3. Mâu thuẫn với tài liệu khác: số thứ tự bảng trong bài sẽ khác "Bảng 1–8" của báo cáo P4. Outline gọi bảng chính là BC1–BC8 để tránh nhầm.
4. Nghe xuôi nhưng chưa có bằng chứng: liên hệ τ̂ với ước lượng của Moustakides (5.5) để ở dạng điều kiện ("chỉ nêu khi đã kiểm cách đánh chỉ số"), không viết như fact.

### Đã sửa; giới hạn còn lại
- Đã sửa: đại lượng được đảm bảo ≤ α là PFA theo trọng số task (2.2, 4.3). Bản tóm tắt gửi GVHD thêm cùng chi tiết này ở mục 1.
- Còn lại: độ dài đích là ước lượng; danh sách hình và thuật ngữ mới là ứng viên, chốt ở plan chương.

### Ý kiến user (điền ở checkpoint Task 4, Bước 5)
- 2026-10-23, nguyên văn: "duyệt plan và đồng ý theo đề xuất nhé".
- Ghi nhận: outline được duyệt, không yêu cầu sửa. Các đề xuất trong lời trình duyệt được giữ:
  - độ dài đích theo từng chương, tổng thân bài khoảng 15.700 từ (ước lượng, kiểm lại ở plan từng chương);
  - BC3 và BC7 ở phụ lục, thân bài có đoạn tóm tắt;
  - Hình 1–3 là ứng viên, chốt ở plan chương;
  - thuật ngữ mới thêm vào glossary theo từng chương (bước C5).

## Chương 04 — Bài toán (2026-10-23)

- Plan: `plans/2026-10-23-arxiv-ch04-bai-toan.md`, duyệt 2026-10-23. User viết "duyệt chương 5"; hiểu là checkpoint của Task 5, tức plan chương 04. Hình 1 dùng bộ màu đề xuất. Commit: xem `git log` của commit "docs(manuscript): chương 04 — Bài toán".
- `check_numbers.py`: lỗi 0; cần kiểm tay 1 số; chương không có claim.
- Độ dài (`wc -w`): bản đầu 1.838 từ; sau khi cắt theo plan còn 1.461, vẫn vượt ngưỡng dừng 1.300 (đích 900). User chọn "Cắt còn ~1.300 (Recommended)" (2026-10-23). Bản cuối 1.365 từ.
- Hình 1: `manuscript/figures/hinh-ket-cuc.svg`, nguồn `hinh-ket-cuc.html` (skill `diagram-design`, profile `paper-qcd`). Self-check của skill: OK; SVG parse được dạng XML.

### Vòng 1 — Đúng/sai, có bằng chứng
| Số hoặc mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| 10 (d ∈ {0, 1, 3, 5, 10}, dòng 66): số duy nhất trong danh sách kiểm tay | Phần B §5; `qcd/p4_eval.py:34` (`DS`) | Khớp |
| Số dưới 10, script không kiểm: 4 scaffold; ít nhất 5 step; τ = 1; α ∈ {0,05; 0,1}; ngưỡng định vị 0, 1, 3; ba tỷ lệ cộng lại bằng 1 | Phần A §2, §5; Phần B §3, §5, §6; `qcd/labels.py:9` (`MIN_STEPS = 5`); `qcd/p4_eval.py:227` | Khớp |
| Run là một trajectory duy nhất | Phần A §1; amendment 1 của Phần A, D2; `qcd/build.py:44` (`dedup`) | Khớp sau khi thêm nguồn amendment 1. Quy tắc nhóm trùng chuyển sang 6.1 |
| Step, aligned | Phần A §2; `qcd/labels.py:39–41` (`include`: `status == "aligned"`) | Khớp |
| Online | Phần A §8 (danh sách trường và tệp cấm; "chỉ dùng step 1..k") | Khớp sau khi thêm "metadata …, kể cả `step_count`" |
| τ | Phần A §3; `qcd/labels.py:21–24` (`tau`) | Khớp |
| τ không phải error-critical step | Phần A §3; ghi chú CodeTracer, tr. 14 và mục "Bước lỗi đầu tiên" | Khớp |
| Quần thể; `solved` không xác định | Phần A §4; amendment 1 của Phần A, D1; `qcd/labels.py:27–31` (`population`) | Khớp |
| G, S0 | Phần A §4; Phần B §5; `qcd/p4_eval.py:136` | Khớp |
| Bộ lọc | Phần A §5; `include` | Khớp. τ ≤ T trùng τ ≤ `step_count`, vì run aligned có T = `step_count`. Phần A ghi run vi phạm "bị loại khỏi F⁺", code loại mọi run vi phạm: 0 run bị ảnh hưởng (plan chương §2, điểm 1) |
| U; báo động đầu tiên | Phần B §3; design P2 §3; `qcd/detect.py:26–28` (`tie_u`), 55–58 (`first_alarm`, so tuple theo thứ tự từ điển) | Khớp |
| Ngưỡng theo scaffold và α; h = +∞ | Phần B §3; `qcd/detect.py:45–47` (`conformal_threshold`) | Khớp |
| B1′ không kiểm soát α | Phần B §1, §3 | Khớp |
| Mọi báo động trên S là báo động giả | Phần A §4 ("PFA chính đo trên mọi S (bảo thủ)") | Khớp |
| PFA theo run; PFA theo trọng số task | Phần B §5; `qcd/metrics.py:24` (`ratio`), 32 (`task_mean`); `qcd/p4_eval.py:197` | Khớp |
| Đảm bảo biên theo scaffold | Design P2 §3; Phần B §5; amendment 2 E8.1, E8.3 | Khớp; câu nêu đủ ba điều: PFA theo trọng số task, theo từng scaffold, đảm bảo biên |
| Ba kết cục | Phần B §5; `qcd/detect.py:61–62` (`outcome`); `qcd/p4_eval.py:213` | Khớp |
| Phát hiện-trong-d, mẫu số mọi F⁺ | Phần B §5; `qcd/p4_eval.py:218` | Khớp |
| Độ trễ a − τ (EDD) | Phần B §5 | Khớp |
| Định vị chỉ cho M1, M2, B2, B3 | Phần B §5; design P2 §3; amendment 2 E3.4; `qcd/detect.py:65–67` (`tau_hat`); `qcd/p4_eval.py:227` | Khớp |
| Endpoint chính, họ kiểm định phụ | Phần B §6 | Khớp |
| Endpoint không phạt độ trễ | Báo cáo P4 §9 | Khớp |
| So khi PFA khớp nhau | Amendment 2 E10; outline mục 7.4 | Khớp |
| Hình 1 | Vị trí τ và a trong hình là minh họa; chú thích ghi "Sơ đồ minh họa, không chứa số liệu" | Đạt (CLAUDE.md §4) |

- Citation: 1 khóa (`li2026codetracer`), trạng thái "chưa xác minh" trong `citations.md`. Câu trích ở tr. 14 đã đối chiếu với ghi chú đọc toàn văn.
- Số liệu: chương không có số kết quả, không có số minh họa lẫn với số thật.

### Vòng 2 — Thẩm định
- Có đủ các ý của outline mục 04 và plan chương §1, trừ các ý đã chuyển đi:
  - quy tắc nhóm run trùng (sang 6.1) và run lỗi (sang 6.6), theo plan;
  - EDD ghép cặp, tỷ lệ a = T, T − a, F1 (sang 6.6) và mục tiêu tune (sang 6.3), theo lựa chọn của user về độ dài.
  - Plan chương 06 phải nhận các ý này.
- Thêm ý "online" khi đánh giá phát lại (ngoài outline), như plan chương đã nêu.
- Nhất quán với:
  - #21: không có số kết quả, không claim;
  - #11: không nhắc nhãn Failure as a Process;
  - #13: hiệu chỉnh trên run S; chi tiết 1 run mỗi task để ở 5.4;
  - #8: PFA theo run được báo cáo nhưng không phải đại lượng được đảm bảo, đúng Phần B §5.
- Phương án đơn giản hơn là bỏ hình (phương án C của plan); không chọn.

### Vòng 3 — Phản biện
1. **Câu hỏi khó nhất:** vì sao báo động trước τ trên run F⁺ không tính là báo động giả, và vì sao ràng buộc chỉ đặt trên run S?
   - Chương nêu định nghĩa và hệ quả: báo sớm được báo riêng và không bị ràng buộc.
   - Pre-registration không ghi lý do, nên chương không tự thêm.
   - Đề xuất đưa câu hỏi này vào 9.2 (plan chương 09).
2. **Giả định chưa kiểm, edge case:**
   - đảm bảo biên cần exchangeability giữa task hiệu chỉnh và task test (5.4, 9.4);
   - run có τ = 1: mọi báo động đều là phát hiện, nên trên nhóm này tỷ lệ phát hiện không phản ánh việc tránh báo sớm. Chương giữ câu "được báo riêng" của Phần A §5; số run có τ = 1 thuộc 6.1;
   - run S có G khác rỗng vẫn tính báo động giả, tức cách đo bảo thủ; PFA trên S0 bổ sung cho điều này.
3. **Mâu thuẫn với chương khác:**
   - outline, mục "Tổng quan mạch bài", ghi "ràng buộc PFA theo run", lệch 4.3. Sửa ở plan chương 01;
   - các plan chương sau phải giữ các trỏ 2.1, 2.3, 5.2, 5.4, 5.5, 6.1, 6.3, 6.6, 6.7, 6.9, 7.4, 9.2. Riêng 5.2 phải sửa nếu bảng tách step chuyển sang phụ lục.
4. **Nghe xuôi nhưng chưa có bằng chứng:**
   - "bài CodeTracer không nói step này trùng với step `incorrect` đầu tiên" là khẳng định phủ định, căn cứ lượt đọc toàn văn tr. 1–23. Đã ghi ở `citations.md` để user tra ở Task 17;
   - câu "không giả định đã biết phân phối" so với QCD cổ điển: chương 02 phải nêu điều kiện của kết quả cổ điển, kèm trích dẫn.
- Grep từ khẳng định: 5 chỗ "đầu tiên" (dòng 19, 21, 40, 55, 64). Cả 5 đều là thuật ngữ ("step `incorrect` đầu tiên", "báo động đầu tiên"), không có claim.

### Đã sửa; giới hạn còn lại
- **Đã sửa:**
  - script báo "dấu chấm thập phân kiểu Anh: 9.2" vì câu viết "mục 2.3 và 9.2"; đổi thành "mục 2.3 và mục 9.2";
  - thêm nguồn amendment 1 của Phần A cho "trajectory duy nhất";
  - câu về online thêm metadata và `step_count`;
  - rút độ dài từ 1.838 xuống 1.365 từ, theo lựa chọn của user.
- **Hình 1:** τ nghiêng bằng Arial trông như T, nên các ký hiệu toán dùng Times New Roman nghiêng.
- **Còn lại:** độ dài vượt đích 900 khoảng 50%. Plan chương 05 kiểm lại cách ước lượng số từ (`wc -w` đếm âm tiết) trước khi đặt đích.

### Ý kiến user (điền ở checkpoint C3 của chương sau, hoặc ở Task 16)
- 2026-10-23 (C3 của chương 05), nguyên văn: "duyệt chương 5".
- Ghi nhận: user duyệt plan chương 05, không nhận xét gì về chương 04. Chương 04 giữ nguyên bản commit `8441aa3`.

## Chương 05 — Phương pháp (2026-10-23)

- Plan: `plans/2026-10-23-arxiv-ch05-phuong-phap.md`, duyệt 2026-10-23 (user viết "duyệt chương 5" sau lượt trình C3 của Task 6). Commit: xem `git log` của commit "docs(manuscript): chương 05 — Phương pháp".
- `check_numbers.py`: lỗi 0; cần kiểm tay 9 số của chương 05; 6 claim mới (49, 19, 8, 18, 4, 12 feature).
- Độ dài (`wc -w`): bản đầu 2.021 từ; bản cuối 2.095 (đích 1.800, ngưỡng dừng 2.520). Đã áp bước cắt 2 của plan (M2 còn 2 câu). Bước 1 (chuyển chi tiết parity) và bước 3 (bớt cột tín hiệu của Bảng 1) không áp: chương dưới ngưỡng dừng, và parity là kết quả đo duy nhất của chương.
- Hình 2: `manuscript/figures/hinh-pipeline.svg`, nguồn `hinh-pipeline.html` (skill `diagram-design`, kiểu Architecture, profile `paper-qcd`). Self-check của skill: OK; SVG parse được dạng XML; đã xem bản render.

### Vòng 1 — Đúng/sai, có bằng chứng

| Số hoặc mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| Dòng 35: 20 (cửa sổ đếm) | design P2 §2.3 ("cửa sổ ≤ 20 step"); `qcd/features.py:36` (`WIN` = 20) | Khớp |
| Dòng 35: 50 (chặn khoảng cách) | design P2 §2.3; `qcd/features.py:36` (`SINCE_CAP` = 50) | Khớp |
| Dòng 45: 10 (cửa sổ tỷ lệ chu trình) | design P2 §2.3 (`p_cycle10`); `qcd/features.py:184` (`heads[-10:]`) | Khớp |
| Dòng 71: 0,5 (δ) | Phần B, phụ lục, hàng M1 ("δ {0; 0,5; 1}") | Khớp |
| Dòng 80: 19 | Suy từ r ≤ n: ⌈(n+1)(1−α)⌉ ≤ n ⇔ n ≥ 1/α − 1 = 19 ở α = 0,05; design P2 §1, điểm 2 ("n ≥ 19") | Khớp |
| Dòng 111: 50 (run kiểm parity mỗi model) | design P3 D9 (50 run rút bằng `random.Random(f"{k}:{s}")` từ fold test); P3 `table.csv` section `parity`, cột `steps` 1.666–2.919 | Khớp |
| Dòng 111: 10 (10⁻⁶) | design P3 D9 (max \|Δ margin\| và max \|Δ p\| ≤ 1e-6) | Khớp |
| Dòng 113: 25 (số model) | P3 `table.csv` section `parity`: 25 hàng, seed 0–4 × outer 0–4 | Khớp |
| Dòng 113: 10 (10⁻¹⁵) | P3 `table.csv` section `parity`: `max_d_prob` 1,11·10⁻¹⁶–1,67·10⁻¹⁶; `max_d_margin` = 0,0 ở cả 25 hàng. Run `results/p3-final/20261022-003359_seed0`: `code_dirty: false`, commit `0940957`, lightgbm 4.6.0 | Khớp |
| Số dưới 10 (script bỏ qua) | c ∈ {3, ∞}: Phần B phụ lục; 7 framework: design P2 §2.3 (pytest, unittest, Jest, cargo, Maven, go test, mocha); n < 9: suy từ r ≤ n ở α = 0,1; 5 seed × 5 outer fold: P3 `table.csv` | Khớp |
| Claim số feature | `qcd/features.py:21–31`: `FEATURES_P` 9 + 9 = 18, `FEATURES_AEDIT` 19, `FEATURES_ATEST` 8, `FEATURES_R` 4, tổng 49; `CONTENT_DERIVED` 12. Script khớp nguyên văn với Phần B, design P2 §2.3, design P4 P4-D16 | Khớp |
| LLR (5.3) | `qcd/models.py:48–50` (`llr_stats`): `max(min(m − logit_pi, c), −c)`, rồi `cusum(·, δ)`; Phần B §3 viết logit(p_k) − logit(π), design P3 D4 margin = logit p_k | Khớp |
| CUSUM (5.3) | `qcd/detect.py:11–17` (`cusum`): W_0 = 0, W_k = max(0, W_{k−1} + x − δ); NaN → `ValueError`, tính là run lỗi (design P3 D8) | Khớp |
| Tập hiệu chỉnh (5.4) | `qcd/detect.py:31–36` (`one_run_per_task`): mỗi task `random.Random(f"{seed}:{task}").choice(sorted(ids))`; n = số task | Khớp |
| Ngưỡng (5.4) | `qcd/detect.py:39–47` (`_kth`, `conformal_threshold`): cặp nhỏ thứ ⌈(n+1)(1−α)⌉, làm tròn 9 chữ số trước khi lấy trần để tránh sai số dấu phẩy động; (∞, 1) khi r > n | Khớp Phần B §3 |
| Báo động, U (5.1, 5.4) | `qcd/detect.py:55–58` (`first_alarm`): so tuple (s_k, U) > (h, u_h), tức thứ tự từ điển; `qcd/detect.py:26–28` (`tie_u`): U từ sha256 của "seed:traj_id" | Khớp |
| τ̂ (5.5) | `qcd/detect.py:65–67` (`tau_hat`); design P2 §3; Phần B §5 (M1, M2, B2, B3); amendment 2 của Phần B, E3.4 (B3) | Khớp |
| Lập luận chặn PFA (5.4) | "Báo động ⇔ (M, U) > (h, u_h)": run hữu hạn nên max đạt tại một step. Cận 1 − r/(n+1): design P2 §3; `nen-tang.md` mục lei2018 (eq. (2), JASA tr. 2) | Đúng |
| LightGBM (5.3) | design P3 D2 (objective binary, không trọng số lớp, không early stopping); P3 `params.json` `versions.lightgbm` = 4.6.0 | Khớp |
| Bảng 1 và các câu về kênh (5.2) | design P2 §2.2–§2.3; data card §3 và design P2 §2.1 (hai quy tắc Terminus2, #15); Phần A §9 (G3, ngưỡng 0,90) và #11 (mini-SWE-agent G3 = 0,825); design P2 §1, điểm 7 và §2.5 | Khớp sau khi sửa (xem dưới) |
| "Không gọi LLM" (5.1) | Import của `qcd/features.py` (hashlib, json, math, numbers, os, re, sys) và `qcd/textops.py` (hashlib, json, posixpath, re, shlex, subprocess, textwrap, collections); ruff chạy qua subprocess; design P2 §1 (#0) | Đúng |
| Suy luận Python thuần, parity (5.6) | docstring `qcd/gbdt.py:1–8` (NumericalDecision của LightGBM 4.6.0; chỉ import json, math); design P3 D9 (phép kiểm đọc feature, không đọc nhãn) | Khớp |
| M2 (5.7) | Phần B §1, phụ lục; design P3 D3 (SimpleImputer median + cờ thiếu → StandardScaler → LogisticRegression L2; margin = `decision_function`) | Khớp |
| Trích dẫn | `refs.bib`, `citations.md`: page1954, ke2017, lei2018, ruff, đều "chưa xác minh". Câu dùng khớp `nen-tang.md`: lei2018 eq. (2) tr. 2, Remark 1 tr. 3, Remark 3 tr. 4 (bản JASA trên trang tác giả); ke2017 tr. 1; page1954 chỉ là nguồn gốc của CUSUM | Đúng |
| Số tự chạy hay minh họa | Số đo duy nhất là parity, lấy từ run P3 tự chạy. Hình 2 không chứa số đo | Đúng |

### Vòng 2 — Thẩm định

- **Đủ bảy mục 5.1–5.7 của outline**; Bảng 1 và Hình 2 đúng như plan. Phụ lục nhận định nghĩa đủ 49 feature và các quy tắc tách step, như user đã duyệt.
- **Kiểu hình:** plan ghi "dạng data flow"; kiểu Data flow của skill dành cho pipeline chia theo vai trò người dùng, nên Hình 2 dùng kiểu Architecture (luồng trái sang phải, hai vùng "lúc chạy" và "trước khi chạy"). Màu nhấn chỉ dùng cho đầu ra báo động, cùng nghĩa với Hình 1.
- **Lỗi thiết kế bắt được khi viết:** bản đầu viết rằng U thay giả định phân phối liên tục "mà phép xếp hạng cần". Theo Lei et al. (Remark 1), cận trên của PFA không cần giả định đó; giả định liên tục, hay phá thế hòa, chỉ cần để PFA không thấp hơn α quá nhiều. Đã sửa, và đặt câu này cạnh lý do phá thế hòa (so sánh cùng mức), đúng design P2 §3.
- **Thêm điều kiện còn thiếu của split conformal:** mô hình chỉ học trên fold train, tách khỏi fold hiệu chỉnh và fold test (Phần B §2).
- **Nhất quán với các quyết định:** #8 và #12 (không dùng chỉ số step làm feature; suy luận Python thuần); #11 (mini-SWE-agent để trống 12 feature); #13 (mỗi task một run); #14 (khóa action); #15 (màn hình Terminus2); #21 (không kết luận phương pháp nào thắng). Thủ tục khớp Phần B §1–§3, §5, §8 và amendment 2 E3.

### Vòng 3 — Phản biện

1. **Câu hỏi khó nhất:** vì sao gọi ℓ_k là LLR khi bộ chấm điểm không được hiệu chỉnh xác suất và các step không độc lập?
   - Chương nêu suy diễn Bayes kèm điều kiện, nói rõ ℓ_k chỉ là xấp xỉ, và trỏ 9.2.
   - Đảm bảo PFA không dựa vào điều này: ngưỡng conformal chỉ cần exchangeability của cặp (M, U) cả run.
2. **Model đổi theo outer fold thì đảm bảo còn không?** Ngưỡng đặt theo từng outer fold, seed, scaffold và α, bằng chính model của fold đó. Kết quả gộp 5 fold chỉ là mô tả (amendment 2 E8; chương 04, mục 4.3).
3. **Rò thông tin tương lai:**
   - Phần A §8 cấm metadata;
   - màn hình Terminus2 chỉ gắn vào lệnh cuối của lô;
   - không có bộ đếm cộng dồn; chuỗi liên tiếp chỉ nhìn về trước;
   - phép kiểm parity đọc feature, không đọc nhãn.
4. **"Hash tên task là phép chia ngẫu nhiên" là giả định.** Chương viết "được coi như"; exchangeability không kiểm định được (trỏ 9.4).
5. **Parity chỉ kiểm 50 run mỗi model.** Phép phát lại khi đo độ trễ kiểm W_k trên mọi run (design P4 P4-D16). Chương 06, mục 6.8 phải nêu phép kiểm này.
6. **Grep C6:** không có từ nào trong danh sách, kể cả "tối ưu".
7. **Mâu thuẫn với chương 04:** không có. Các chỗ chương 04 trỏ tới (5.2 tách step, 5.4 điều kiện, 5.5 τ̂) đều có nội dung. Câu h = +∞ ở 5.4 nói rõ hơn 4.3 (các run của scaffold trong fold test), không trái.
8. **Chỗ nghe xuôi nhưng cần bằng chứng:**
   - "run F⁺ thường dài hơn run S": `results/p2-design-stats/20261021-094740_seed0/table.csv`, section `length` (trung vị 34 so với 25 step). Run này có từ trước P3, không có trường `code_dirty`; plan chương 06 chọn nguồn số khi báo ở 6.1.
   - "Nhiều thao tác sửa chỉ chứa một đoạn": báo cáo P0 §4; design P2 §2.2 (OpenHands/TB: 3.790 `str_replace`, 1.901 `create`).
   - "chạy được trong hook": chỉ là mục đích thiết kế, chương ghi "thuộc bản sau của bài".

### Đã sửa; giới hạn còn lại

- **Đã sửa ở vòng 1–3:**
  - câu về Remark 1;
  - các bộ đếm theo chuỗi liên tiếp (`p_rep_consec`, `p_err_streak`, `t_fail_streak`) không bị chặn ở 20, nên câu về cửa sổ nêu thêm "chuỗi liên tiếp, đặt lại khi bị ngắt";
  - kênh bám yêu cầu gồm cả lời giải thích của agent và path;
  - "biểu thức chính quy" thành "quy tắc phân tích văn bản", vì có cả tách lệnh shell;
  - quy tắc ảnh chụp màn hình áp cho mọi phép tìm mẫu, không riêng mẫu lỗi;
  - điều kiện mô hình học trên fold train;
  - câu h = +∞ nói rõ fold test;
  - tách bullet có hai câu; nói rõ hai cách tính của parity.
- **Giới hạn còn lại:**
  - độ dài vượt đích khoảng 16%;
  - nghĩa của hai nhóm luật F và S của ruff, và khóa action của `think` (gồm `message`), để ở phụ lục.
- **Việc cho chương khác** (ghi cả vào ledger):
  - 06: 6.1 báo độ dài run S và F⁺; 6.1 hoặc 6.4 nêu ngưỡng G3 và giá trị của mini-SWE-agent; 6.2 nêu fold chia bằng sha256 tên task (Phần A §6); 6.3 mô tả lần train cuối (5 seed × 5 outer fold), vì 5.6 trỏ tới; 6.6 tính thống kê NaN là run lỗi; 6.8 nêu phép kiểm phát lại W_k.
  - 02: 2.1 viết gia số của CUSUM cổ điển là LLR một bước (Lorden 1971, eq. (2)–(3)), vì 5.3 trỏ tới.
  - 09: 9.2 thêm giới hạn "ℓ_k chỉ xấp xỉ LLR".
  - Phụ lục (Task 15): như ranh giới ở plan chương 05, thêm nghĩa nhóm luật F, S và mã E9 của ruff.

### Ý kiến user (điền ở checkpoint C3 của chương sau, hoặc ở Task 16)
- 2026-10-23 (C3 của chương 06), nguyên văn: "duyệt".
- Ghi nhận: user duyệt plan chương 06 (phương án A, #22), không nhận xét gì về chương 05. Chương 05 giữ nguyên bản commit `f91b4b6`.
