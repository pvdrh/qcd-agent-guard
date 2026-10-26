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

## Chương 06 — Thiết kế thực nghiệm (2026-10-23)

- Plan: `plans/2026-10-23-arxiv-ch06-thiet-ke-thuc-nghiem.md`, duyệt 2026-10-23 (user trả lời "duyệt"; phương án A, quyết định #22). Commit: xem `git log` của commit "docs(manuscript): chương 06 — Thiết kế thực nghiệm".
- C4: `make_tables.py` sinh Bảng 2 (`manuscript/tables/bang-du-lieu.md`); run mô tả `results/p1-describe-arxiv/20261023-134848_seed0` (#22; code `a448a55`, `code_dirty: false`). Test viết trước, đã thấy fail: 4 test mới trong `tests/test_manuscript.py`.
- `check_numbers.py`: lỗi 0; cần kiểm tay 9 số của chương 06; 27 claim mới. Script đọc thêm đúng run mô tả này (khóa claim `d6`).
- Độ dài (`wc -w`): bản đầu 3.379 từ; sau 3 bước cắt của plan còn 3.214, vẫn trên ngưỡng dừng 3.080 (đích 2.200). User chọn "Cắt còn ~3.000 (Recommended)" (2026-10-23). Bản cuối 3.063 từ; khoảng 700 từ là hai bảng viết tay, trong đó 116 là ký tự `|` và `---`.

### Vòng 1 — Đúng/sai, có bằng chứng

| Số hoặc mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| Dòng 21: 90 (tên đại lượng "phân vị 90") | Run `d6`, metric `S_q90`, `F+_q90` | Khớp |
| Dòng 22: 20 và 0,3 (tiêu chí `verified`) | Phần A §7 ("≥ 20 step và tỷ lệ stage lỗi ≤ 0,3") | Khớp |
| Dòng 109, 129: 95 (CI 95%) | Phần B §5, §6; amendment 2 E1.1 | Khớp |
| Dòng 130: 0,05 (ngưỡng p Holm) | Phần B §6 ("p đã hiệu chỉnh Holm trong họ của nó < 0,05") | Khớp |
| Dòng 171, 172: 10, 11 | Số thứ tự dòng của Bảng 4, không phải số liệu | — |
| Dòng 176: 10 | "Windows 10"; `env.txt` của P3 final, E1, E2 ghi `Windows-10-10.0.19045` | Khớp |
| Claim của run `d6` | `results/p1-describe-arxiv/20261023-134848_seed0/table.csv`: `tau_gt_step_count` 0; trung vị S 25, F⁺ 34; phân vị 90 là 52 và 113,9 (trùng `p2-design-stats`, section `length`). `input_sha256` trùng sha256 của `runs.parquet` ghi trong `params.json` của E1 | Khớp |
| Claim theo văn bản | 2.765 run (Phần B); S 488, F⁺ 205, F⁰ 220, 13/33 nhóm, 3.316 dòng, 3.302 file, 197 run (data card §1, §4, §7); 106 run (amendment 1 của Phần A, D1); 3.326 (ghi chú CodeTracer, §2.2, tr. 2–3); 0,825 (báo cáo P0); ngưỡng 0,90 (Phần A §9); tối đa 30 cấu hình, 5 seed (0–4), ⌈0,9·n⌉, lưới n, rút 20 lần, 100.000 lần, 100.001 (Phần B §4, §6, §7); 12 cấu hình (design P2 §4.2); 10.000 lần, 100 cặp (amendment 2 E1, E6); 5,9–22,8 điểm % (#15); i5-8300H, 16 GB RAM (báo cáo P4 §1.1) | Script khớp nguyên văn |
| Bảng 2 | Sinh bằng `make_tables.py`; test `test_committed_data_table_matches_e1` so với bảng sinh lại từ E1. Theo scaffold khớp data card §4 (ví dụ OpenHands S 226 + 311 = 537; F⁺ 33 + 340 = 373; F⁰ 58 + 167 = 225) | Khớp |
| Bảng 3 | design P2 §4.0–§4.5; Phần B, phụ lục (12 cấu hình của B2; u_min của B4; B0, B1 không có tham số) | Khớp |
| Mô tả B1, B3, B4 | B1: design P2 §4.1 (port @`18365e0`, luật 1, 2, 4). B3: design P2 §4.3; ngưỡng gốc θ = Q₁₋β trên episode khỏe (ghi chú Dubey, tr. 4). B4: `research-notes.md` §2 ("Code: không công bố"); ghi chú Cho (không có công thức cycle rate, tr. 9); #15 (số đối chiếu); `fsm-validation/notes.md` §1 | Khớp |
| Tune, lần train cuối, điểm dừng | Phần B §4, §9; amendment 1 E1.2 (seed 0 quyết định); #17 | Khớp sau khi sửa câu điểm dừng (ii) |
| 6.4–6.8 | Phần B §3, §5–§8; amendment 2 E1–E7, E10; P4-D11, P4-D16; E2 `params.json` (`max_abs_diff` 0,0; `ruff_none` 0) | Khớp |
| Mốc commit (6.9) | `git log` của 5 tài liệu pre-registration; báo cáo P4 §1.1–§1.2 | Khớp |
| Bảng 4 | Từng dòng đối chiếu với nguồn ghi trong dòng, xem vòng 2 | Khớp |
| Trích dẫn | 6 khóa mới (wang2025openhands, dubey2026, cho2026, zhao2026faap, holm1979, nebius2024swetraj), đều "chưa xác minh". `holm1979` theo OpenAlex; DOI OpenAlex ghi không phân giải được, chưa đối chiếu được với bản gốc. `li2026codetracer` thêm chương 06 và điểm (5) | Đúng |
| Số tự chạy hay minh họa | Mọi số là số đếm của dữ liệu, hằng số của thủ tục, hoặc số tự kiểm của run; không có kết quả nào của fold test | Đúng |

### Vòng 2 — Thẩm định

- **Đủ mười mục 6.1–6.10 của outline.** Ngoài outline, 6.6 nêu thêm danh sách phân tích độ nhạy và phân tích E10, vì mọi phân tích đã đăng ký phải được nêu (Phần B §10).
- **Theo lựa chọn cắt của user:** quy tắc metric không xác định, CI Clopper–Pearson, cách đối chiếu PFA với α theo từng ô (E8) chuyển sang phụ lục; mục 7.1 dùng chúng.
- **Nhận đủ các việc chương 04, 05 chuyển sang:** quy tắc run trùng và số run sau lọc (6.1); mục tiêu tune (6.3); run lỗi, EDD ghép cặp, a = T, T − a, F1 (6.6); số run vi phạm τ ≤ `step_count` và độ dài run (6.1, run #22); ngưỡng G3 (6.1); fold chia bằng sha256 (6.2); lần train cuối (6.3); thống kê NaN là run lỗi (6.6); phép kiểm phát lại (6.8).
- **Kiểm Bảng 4 (Review Focus 5)**, theo thứ tự thời gian:
  1. Amendment 1 của Phần A (D1–D3, ghi thêm `rejected`): trước P2, chưa có feature.
  2. Thay đổi bản nháp Phần B: điểm 1–14 (§10 cho phép), điểm 15–19 và 21 (#14, #15): trước khi chốt, không dùng nhãn.
  3. `79e574d`, `4783aee` sửa `qcd/dubey.py`, `qcd/dubey_runner.py` sau `a18de8c`: trước P3; design P3 D7 có test lô bằng lẻ.
  4. Amendment 1 của Phần B: chốt ở `7199213`, trước P3.
  5. #17: ghi nhận, không đổi thủ tục.
  6. Amendment 2: chốt ở `a53163a`, sau P3, trước P4; điều đã thấy ghi ở đầu amendment.
  7. `3815160` sửa câu chữ E1.2 (11:47), sau mốc chốt (10:47), trước T1 (13:13).
  8. `69a5f11`: trước T1 (báo cáo P4 §1.3).
  9. `3ae69f9`: sau E1 (#19, điểm 1).
  10. Mục 7 của báo cáo P4: sau E1 (#19, điểm 2).
  11. Run #22: sau E1, chỉ đọc dữ liệu.
  - Thiết kế P2, P3 không đổi sau mốc chốt của mình (`git log`).
- **Nhất quán với các quyết định:** #11 (G3), #12, #13 (mỗi task 1 run), #14, #15, #16–#19, #21 (không kết luận phương pháp nào thắng), #22.

### Vòng 3 — Phản biện

1. **Câu hỏi khó nhất:** baseline có được tune công bằng với M1 không?
   - Cùng ngân sách tối đa 30 cấu hình, cùng mục tiêu, cùng tập hiệu chỉnh; cấu hình mặc định của tác giả B3 luôn có mặt.
   - B0, B1 không có tham số, B4 chỉ có u_min. Chương nêu rõ đây là do định nghĩa, không phải bất lợi bị giấu.
2. **Đã thấy gì trước khi chốt amendment 2?** Bảng 4 dòng 6 liệt kê đủ ba thứ; fold xoay vòng làm chúng chạm tới mọi fold, nhưng chỉ trong vai trò hiệu chỉnh hoặc validation (amendment 2, đầu văn bản).
3. **Run #22 chạy sau E1 có làm lệch kết quả không?** Run chỉ đọc `runs.parquet` (τ, `step_count`, quần thể, số step), không đọc dự đoán hay ngưỡng; hai số nó báo không đổi thủ tục nào. Bảng 4 dòng 11 ghi rõ.
4. **B4 lệch số công bố, B3 bỏ kênh log-prob:** nêu ở 6.3 và trỏ 9.2.
5. **Grep C6:** không có từ nào trong danh sách. Câu "fold test được mở lần đầu" dùng "lần đầu", không phải claim "đầu tiên".
6. **Mâu thuẫn với chương 04, 05:** không có. Mọi chỗ hai chương trỏ tới (6.1, 6.2, 6.3, 6.4, 6.6, 6.7, 6.8, 6.9) đều có nội dung.
7. **Chỗ nghe xuôi nhưng cần bằng chứng:**
   - "Mọi run chạy trên một laptop i5-8300H": báo cáo P4 §1.1 ghi cho các run P4; `env.txt` của P3 final trùng chuỗi platform và processor.
   - "phép đối chiếu không có tiêu chí đạt hay không": thiết kế P2 §4.4 và `fsm-validation/notes.md` §1.

### Đã sửa; giới hạn còn lại

- **Đã sửa:**
  - claim của số 52 có đoạn code nên không xóa được số khỏi danh sách kiểm tay; đổi mẫu;
  - câu điểm dừng (ii) viết lại thành "không lớn hơn max(B0, B1)", đúng Phần B §9;
  - thêm trang cho 3.326 (tr. 2–3) và cập nhật dòng `li2026codetracer`;
  - ngưỡng gốc của B3 viết theo bài (phân vị 1 − β, tr. 4), thay cho "ngưỡng 95%" của thiết kế P2;
  - `check_numbers.py`: glob `p[134]` kéo theo run `p1-pipeline` cũ (14 run nguồn); đổi thành danh sách chỉ thêm run của #22 (11 run nguồn).
- **Giới hạn còn lại:**
  - độ dài vượt đích khoảng 39%;
  - `holm1979` chưa đối chiếu được với bản gốc; `clopper1934` đã tra Crossref nhưng chưa thêm, vì câu Clopper–Pearson chuyển sang phụ lục.
- **Việc cho chương khác** (ghi cả vào ledger):
  - 07: mục 7.1 phải nêu cách đối chiếu PFA với α theo từng ô và cờ E8, CI Clopper–Pearson chỉ danh nghĩa; nêu các số tự kiểm của E1 (0 run lỗi, 15/200 ô h = +∞ ở mỗi phương pháp).
  - 09: 9.2 nêu B4 lệch số công bố và B3 bỏ kênh log-prob; 9.3 nêu thiên lệch do lọc aligned và tên task trùng; 9.1 nêu hai điểm dừng của P3.
  - Phụ lục (Task 15) nhận thêm: định nghĩa đủ B1–B4; không gian tham số; số cột biến thể; n khả thi của RQ3 theo scaffold; mười phân tích độ nhạy; quy tắc metric không xác định, Clopper–Pearson (thêm `clopper1934`), cách đọc PFA (E8); phiên bản thư viện, môi trường B3; danh sách run và commit.

### Ý kiến user (điền ở checkpoint C3 của chương sau, hoặc ở Task 16)
- 2026-10-23 (C3 của chương 07), nguyên văn: "duyeejt" (hiểu là "duyệt" gõ Telex chưa chuyển dấu).
- Ghi nhận: user duyệt plan chương 07, không nhận xét gì về chương 06. Chương 06 giữ nguyên bản commit `3e91b91`.

## Chương 07 — Kết quả (2026-10-23)

- Plan: `plans/2026-10-23-arxiv-ch07-ket-qua.md`, duyệt 2026-10-23 (user trả lời "duyeejt", hiểu là "duyệt"). Commit: xem `git log` của commit "docs(manuscript): chương 07 — Kết quả".
- C4: `make_tables.py` sinh 8 bảng của báo cáo P4 bằng `render_report.main_tables` rồi đổi sang kiểu Việt, và danh sách 7.7 bằng các hàm của `report_extras.py`; `make_figures.py` vẽ Hình 3. 6 test mới viết trước, đã thấy fail (commit `2d8b805`, `9a286ed`).
- `check_numbers.py`: lỗi 0 trên 14 tệp (3 chương cũ, chương 07, 10 bảng); cần kiểm tay 8 số của chương 07; 56 claim mới.
- Độ dài (`wc -w`): 1.915 từ, dưới đích 2.200; không cắt.
- Hình 3: `manuscript/figures/hinh-phat-hien-pfa.svg`; đã xem bản render; `validate_palette.js` của skill `dataviz` (xem vòng 2).

### Vòng 1 — Đúng/sai, có bằng chứng

| Số hoặc mục kiểm | Nguồn đối chiếu | Kết quả |
|---|---|---|
| Dòng 4, 23: 95 (CI 95%) | Phần B §5; amendment 2 E1.1 | Khớp |
| Dòng 5, 46, 48: 0,05 (ngưỡng p Holm) | Phần B §6 | Khớp |
| Dòng 31: 0,05 (B4 ở α = 0,1 có p Holm không nhỏ hơn 0,05) | Câu này là quy tắc; giá trị p Holm 0,08998 có claim | Khớp |
| Dòng 71: 0,05 (bậc PFA ở SWE-agent) | Báo cáo P4 §5 ("PFA đi theo bậc khoảng 0,05") | Khớp |
| Dòng 100: 10 | "Bảng 4, dòng 10" của chương 06, không phải số liệu | — |
| Δ và p Holm (7.1, 7.2) | Claim theo hàng của E1 section `test` (lọc `ref`, `alpha`): B0–B4 ở hai mức α, A1–A4 ở α = 0,05; p Holm của A1–A4 ở α = 0,1 ghim nguyên văn vào báo cáo P4 §3 | Script khớp |
| Số của M1 (7.1) | Claim theo hàng của E1 section `metric` (`method=M1; scope=all`), PFA theo trọng số task và tỷ lệ phát hiện ở hai mức α | Script khớp |
| RQ3 (7.3) | Claim theo hàng của `rq3a` (Terminus2, mini-SWE-agent, OpenHands); hai khoảng của cách (b) ghim nguyên văn vào báo cáo P4 §4. Đầu mút đối chiếu với Bảng 5b của `bang-chinh.md`: mini-SWE-agent n = 50 là 0,072 và Terminus2 n = 20 là 0,097 (α = 0,1); mini-SWE-agent n = 50 là 0,031 và OpenHands n = 20 là 0,051 (α = 0,05) | Khớp |
| 7.4, 7.5 | Khoảng 0,074–0,088, 0,001–0,004 và hai trần 0,406, 0,229 ghim vào báo cáo P4 §5, §6; 913 run và 545 task ghim vào hàng `f1` của M1 | Khớp |
| Độ trễ (7.6) | Claim theo hàng của E2 section `time_ms`, scope `all`; 2.765 run (119.225 step), 23,6%, 5,4% ghim vào báo cáo P4 §8 | Script khớp |
| Tự kiểm E1 (7.1) | 15/200 ô, 9/56 ô ghim vào báo cáo P4 §1.4; `params.json` của E1: `failed_runs` toàn 0, `h_inf` 15 ở mỗi phương pháp, `h_zero` 0, `pfa_flags` rỗng | Khớp |
| Kỳ vọng tham chiếu | E1 section `pfa_expected`: SWE-agent thấp nhất ở cả hai mức (0,0689 và 0,0173) | Khớp |
| Tóm tắt 7.7 | Đối chiếu từng câu với `bang-thuan-chieu.md` bằng script: phát hiện-trong-d (d = 0, 1, 3, 5, 10 ở α = 0,1; d = 0, 3, 5 ở α = 0,05); đủ bốn metric định vị; bỏ lỡ không có ô nào; tỷ lệ phát hiện theo scaffold ở cả bốn scaffold (α = 0,1), ở SWE-agent, mini-SWE-agent (α = 0,05); RQ1: M1k cao hơn ở cả bốn ô, PFA thấp hơn ở mọi biến thể khi α = 0,05, trừ A2 khi α = 0,1 (G3: trừ cả M1k); PFA khớp nhau và EDD ghép cặp đúng các ô | Khớp |
| Bảng 5–10 và bảng phụ lục | Test `test_paper_tables_are_the_eight_p4_tables_with_the_same_numbers`: mọi số của bảng mới trùng theo thứ tự với bảng tương ứng của `bang-chinh.md` (đã duyệt, #20); `check_numbers.py` khớp mọi bộ "giá trị [CI]" với hàng nguồn | Khớp |
| Hình 3 | `fig3_data` lấy 32 hàng của E1 section `metric` (`scope=all`); test so tệp đã commit với tệp sinh lại | Khớp |
| Trích dẫn | `clopper1934` (Crossref), "chưa xác minh" | Đúng |
| Số tự chạy hay minh họa | Mọi số từ E1, E2 hoặc báo cáo P4; Hình 3 vẽ từ E1 | Đúng |

### Vòng 2 — Thẩm định

- **Đủ bảy mục của outline 07, đúng thứ tự của brief** (RQ2, RQ1 gồm A4, RQ3, PFA khớp nhau, định vị, độ trễ, rồi 7.7).
- **Đủ yêu cầu của brief:** 8 bảng sinh bằng script; test kiểm số và đủ 8 bảng; Hình 3 có test cho dữ liệu; mọi Δ và p Holm có claim; mục 7.7 đủ nội dung báo cáo P4 §7 và ghi rõ tiêu chí chọn sau E1.
- **Hình 3 và skill `dataviz`:**
  - dạng "emphasis" (một màu nhấn, phần còn lại xám) theo `choosing-a-form.md`;
  - validator báo FAIL "Chroma floor" cho màu xám `#555555`. Phép kiểm này dành cho bảng màu phân loại; màu xám nền của dạng emphasis cố ý không có sắc độ, nên không áp dụng;
  - WARN tách màu CVD ΔE 7,2 (protan) nằm trong vùng 6–8, hợp lệ khi có mã hóa phụ: tên phương pháp ghi trên từng dòng, và M1 luôn ở dòng đầu;
  - normal-vision và tương phản: PASS;
  - hình in nên không có lớp hover; Bảng 5 là bảng số liệu của hình.
- **Nhận các việc chương 06 chuyển sang:** cách đọc PFA theo từng ô (E8), CI Clopper–Pearson danh nghĩa, số tự kiểm của E1 (7.1).
- **Nhất quán với các quyết định:** #19 (7.7), #20 (bảng đã duyệt), #21 (không kết luận phương pháp nào thắng).

### Vòng 3 — Phản biện

1. **Câu hỏi khó nhất:** Δ dương ở mọi so sánh RQ2, nhưng PFA thực đạt khác nhau; chênh lệch phát hiện có phải do chênh lệch PFA?
   - Mục 7.4 trả lời ở dạng mô tả. Hình 3 đặt PFA cạnh tỷ lệ phát hiện của từng phương pháp.
   - Chương không kết luận; diễn giải thuộc chương 08.
2. **M1k (thêm chỉ số step k) có tỷ lệ phát hiện cao hơn M1 ở cả bốn ô.** Chương nêu ở 7.7, không bình luận. Chương 08 phải đặt điều này cạnh B0 và câu hỏi độ dài run (8.2).
3. **Chọn ô ở 7.7 có thiên lệch không?** Tiêu chí chọn sau E1 và chương nói rõ; danh sách đầy đủ sinh bằng script; thân bài nêu mọi nhóm.
4. **Grep C6:** không có từ nào trong danh sách. Cụm "khác biệt có ý nghĩa" chỉ dùng cho p Holm < 0,05.
5. **Mâu thuẫn với chương khác:** không có. Chương 06 trỏ "mục 7.1 dùng chúng khi đọc PFA": 7.1 có đủ. Chương 04 trỏ 7.4: có. Chương 05 trỏ 7.6: có.
6. **Chỗ nghe xuôi nhưng cần bằng chứng:** câu về phần feature chiếm phần lớn độ trễ chỉ viết dưới dạng số (p95 20,90 so với 21,88 ms); không thêm nhận định.

### Đã sửa; giới hạn còn lại

- **Đã sửa:**
  - danh sách 7.7 còn mã `loc_in_G` (regex chỉ nhận chữ thường) → commit `9a286ed`;
  - hai mẫu claim "ăn" mất từ nối của mẫu sau nên 0,058 và 40,95 không được ghim → rút gọn mẫu.
- **Giới hạn còn lại:**
  - bảng giữ 3 chữ số thập phân cho trung vị độ trễ, như `render_report`, để test so số khớp tuyệt đối;
  - bảng phụ lục (BC3, BC7, danh sách 7.7) chờ Task 15 ghép.
- **Việc cho chương khác** (ghi cả vào ledger):
  - 08: đặt M1k và B0 cạnh câu hỏi độ dài run (8.2); đọc kết quả PFA khớp nhau (7.4) cạnh Bảng 6; số LLM đã công bố (8.4); độ trễ đặt cạnh ngân sách p95 ≤ 200 ms của RQ4, ghi rõ đây là phép phát lại, không phải plugin.
  - 09: 9.4 nêu kiểm định có điều kiện theo fold, CI Clopper–Pearson danh nghĩa, 10 ô của #17, SWE-agent ở α = 0,05 có h = +∞.
  - Phụ lục (Task 15): BC3, BC7, danh sách 7.7 (đã sinh trong `manuscript/tables/`), section `cp`.

### Ý kiến user (điền ở checkpoint C3 của chương sau, hoặc ở Task 16)
- 2026-10-23 (C3 của chương 03), nguyên văn: "Chọn B".
- Ghi nhận: user duyệt plan chương 03 với phương án B, không nhận xét gì về chương 07. Chương 07 giữ nguyên bản commit `6d3e4c1`.

## Chương 03 — Công trình liên quan (2026-10-23)

- Plan: `plans/2026-10-23-arxiv-ch03-cong-trinh-lien-quan.md`, duyệt 2026-10-23 (user trả lời "Chọn B"). Commit: xem `git log` của commit "docs(manuscript): chương 03 — Công trình liên quan".
- C4 (phương án B): 4 ghi chú đọc toàn văn mới, commit `d0d63d2`; kiểm 2 câu gốc rút ngẫu nhiên và câu κ của Traverse với PDF: khớp từng chữ (README ghi chú §4).
- Điểm dừng §5 kích hoạt: Traverse chạm một phần điểm (a). User chọn "Giữ (a), viết lại chính xác" (#23).
- `check_numbers.py`: lỗi 0 trên 15 tệp; 12 claim mới ghim số "theo tác giả" vào ghi chú; cần kiểm tay 3 số của chương 03 (23, 17, 15: số đếm của phạm vi khảo sát và của Bảng 11).
- Độ dài (`wc -w`): 3.159 từ sau 3 bước cắt của plan (> 3.080) → hỏi user, user chọn "Cắt còn ~2.900"; bản cuối 2.995 từ, gồm 2.543 từ ngoài Bảng 11, 316 từ trong bảng và các dấu `|` mà `wc -w` cũng đếm.

### Vòng 1 — Đúng/sai, có bằng chứng

Mọi câu nói về công trình khác được đối chiếu với câu gốc kèm trang trong ghi chú `docs/2026-10-23-related-work-v2/`.

| Dòng | Ý trong chương | Căn cứ (ghi chú, trang) | Kết quả |
|---|---|---|---|
| 5 | 23 công trình đọc toàn văn; 17 chỉ đọc abstract | README §1: 19 ghi chú (nhóm A–D, G) + 4 (nhóm H); `novelty-scan.md` §3: 14 bài mức thấp, đã đọc 4 → 10; `triage.md`: 10 đầu mối, đã đọc 3 → 7 | Khớp (đếm tay) |
| 10–12 | CodeTracer: LLM trên run thu sẵn, ngân sách offline ngang nhau; nhãn do tác giả gán; 15% gán đôi, κ = 0,73 | tr. 7, 11 ("matched offline budgets on previously collected runs"); tr. 3 ("All annotations are performed by the authors of this paper."); ghi chú: 15%, κ = 0,73 trên nhãn error-critical step (tr. 3) | Khớp; hai số có claim |
| 15–18 | Traverse: nhãn từng bước và lỗi đầu tiên; ba miền; hai người gán, người thứ ba phân xử, κ = 0,73 về bước; nguồn CodeTracer, 4 harness; chỉ offline | tr. 5, 9; tr. 7 (câu κ, đã so với PDF); tr. 6 (câu "draw on existing agent trace datasets … SWE-agent, OpenHands, mini-SWE-agent, and Terminus"); tr. 11 (verifier đọc trajectory); tr. 19 (online là hướng mở) | Khớp; κ có claim (README §2) |
| 20–28 | Failure as a Process: ba mốc; LLM soạn nháp, hai người chốt; "not necessarily the first error to appear"; prefix monitor là LLM | tr. 4 (cả bốn câu gốc) | Khớp |
| 30–31 | LongRCA Bench: bước root-cause sớm nhất trên run thất bại, dùng cả lịch sử; 310 cặp, khớp chính xác 40,3% | tr. 3; tr. 4 (câu "310 pairs … step exact agreement is 40.3%") | Khớp; hai số có claim |
| 32–33 | AgentProcessBench: nhãn +1/0/−1, bốn benchmark, không coding; κ = 0,767; metric bước −1 đầu tiên | tr. 2, 4, 5, 6 | Khớp; κ có claim (README §2) |
| 34 | Feng et al.: split conformal, đoạn bước liên tiếp, coverage biên, chỉ run thất bại, hệ đa agent | tr. 2 (contiguous sets), tr. 3 (failed trajectory), tr. 4 (phân vị ⌈(n+1)(1−α)⌉/n), tr. 5 (Định lý 3.4), tr. 15 ("coverage is valid marginally") | Khớp |
| 36 | Các công trình ở 3.1 đều offline, trừ prefix monitor của Failure as a Process, vốn không có ngưỡng theo mức báo động giả | README §2 (cột online/offline, bảo đảm); ghi chú Failure as a Process | Khớp (khẳng định phủ định theo lượt đọc toàn văn) |
| 43–44 | CURA: sáu tín hiệu, cộng theo dấu, CUSUM, không LLM; Learn-then-Test trên run thành công, Pr(FPR ≤ α) ≥ 1 − δ, FPR theo run; kết cục run; một ngưỡng chung | tr. 3–4 (câu gốc "CURA makes no calls to the monitored agent and no LLM calls of its own.", "normalize-and-accumulate", W_t, "Pr(τ_θ < ∞ \| Y = 0) ≤ α", "observed only after termination"); ngưỡng chung: ghi chú (không thấy ngưỡng theo miền, agent) | Khớp |
| 46–48 | PrefixGuard: thất bại trong H bước, nhãn từ kết cục run, một mô hình mỗi cặp benchmark–horizon; chỉ v2 có split conformal trên max, cận biên; v1 không nêu quy tắc hay bảo đảm; ngưỡng theo benchmark | v2 tr. 3–4, 18, 19, 17, 10; v1 tr. 21; ghi chú "So sánh v1 và v2" (v1 không có từ "conformal") | Khớp |
| 50–52 | E-valuator: tỷ số mật độ bằng bộ phân loại kèm hiệu chỉnh tỷ lệ tiên nghiệm; verifier là LLM hoặc PRM; PAC trên max của run thành công; không anytime-valid | tr. 3, 4–5, 6–7 | Khớp |
| 54–55 | Doomed from the Start: cổng ở các vòng đầu, độ tin cậy cao theo tập hiệu chỉnh; probe trên hidden state; offline bằng replay; TextCraft, WebShop | tr. 3, 4, 7, 13 | Khớp |
| 57–58 | Schirmer et al.: ngưỡng không đổi trên tín hiệu verifier; CRC hoặc cận xác suất cao; báo động giả theo chuỗi; "on par" trên MATH và báo sớm hơn; e-valuator-PAC cao nhất trên Red Teaming; bỏ qua cấu trúc thời gian | tr. 1–3; tr. 3 ("on par"); tr. 4 (độ trễ; "e-valuator-PAC achieves the highest power on Red Teaming"); tr. 5 | Khớp sau khi sửa (mục "Đã sửa") |
| 62–71 | Mười công trình không có bảo đảm, mỗi công trình một câu | EarlyEval tr. 1–2, 6, 11; AgentStop tr. 3–5, 7; Fail-Fast tr. 1–4; StopLoss tr. 1, 3–4, 15; Monitoring Web Agents tr. 1, 3–4, 6; AgentForesight tr. 1, 6–7, 19; SWE-PRM tr. 5–7; Dubey tr. 2–4, 12; Cho et al. tr. 4–5, 8; Kim et al. tr. 1, 3–4 | Khớp |
| 76–78 | Tiền lệ của dạng ngưỡng và của CUSUM | E-valuator tr. 4–5; PrefixGuard v2 tr. 18; StopLoss tr. 4; Dubey công thức 6, tr. 4; Schirmer et al. tr. 2; CURA tr. 4; Kim et al. tr. 1, 3 | Khớp |
| 82–88 | 3.3: StopLoss đổi executor, cùng Terminus-2; Fail-Fast ba policy, mini-swe-agent; CURA đổi regime; EarlyEval giấu scaffold, 82,7% → 69,0%; Dubey mức ngẫu nhiên, câu "Ranking transfers …", readout dạng đóng | StopLoss tr. 4; Fail-Fast tr. 1–2, 7; CURA tr. 7, 15; EarlyEval tr. 2, 6–7; Dubey tr. 2, 5 | Khớp; hai số có claim |
| 90 | Trong phạm vi khảo sát, hiệu chỉnh lại khi đổi executor, policy hay regime đều trên một scaffold; thiết lập chéo scaffold thì không hiệu chỉnh lại | Các dòng 82–86; README §6 (c) và mục bổ sung | Khớp |
| 95–96 | Disentangling: 99,93% cặp khác đơn vị; Executable Prefix Values: 66%, 40 trajectory, điểm không quay lại | Disentangling tr. 1–2; Executable Prefix Values tr. 1–2, 4–5, 25 | Khớp; ba số có claim |
| 102 | Chỉ Dubey và Cho et al. báo số đo thời gian chấm mỗi bước; StopLoss là proxy | Dubey tr. 1 ("∼200 µs"); Cho et al. tr. 8 ("0.006 ms/step"); StopLoss tr. 16 ("amortized scoring proxy"); các ghi chú còn lại: không đo | Khớp |
| 108–123 | Bảng 11 | Từng ô đối chiếu với README §2 và ghi chú cùng tên; ô thời gian tính của AgentForesight không dùng (không có câu gốc) | Khớp |
| 127–131 | Ba điểm phân biệt | README §6 và mục bổ sung sau nhóm H; #23 | Khớp |
| — | Trích dẫn | 19 khóa mới, 4 dòng cũ bổ sung chương 03; tất cả "chưa xác minh"; hai DOI ACM có bản ghi Crossref | Đúng |
| — | Số tự chạy hay minh họa | Chương không có số tự đo; mọi số là số tác giả công trình khác báo, có claim | Đúng |

### Vòng 2 — Thẩm định

- **Đủ năm mục của outline 03.** Bảng 11 theo đúng tiêu chí của outline; tiêu chí thời gian tính thành một câu (bước cắt 2 của plan). Hai giới hạn của design §3 nằm ở 3.5.
- **Đủ yêu cầu của brief Task 9:**
  - mỗi công trình được trích có dòng trong `citations.md`, ghi mọi điều chương viết, kèm trang;
  - không có claim "đầu tiên": mọi chữ "đầu tiên" trong chương là định nghĩa (lỗi đầu tiên, bước `incorrect` đầu tiên);
  - công trình mức thấp chỉ được trích sau khi đọc toàn văn (4 bài, phương án B).
- **Khác plan, đã ghi ruling:**
  - CURA thêm vào 3.3;
  - đoạn tiền lệ nói cả M1 lẫn A4 dùng cùng dạng ngưỡng, và CUSUM cũng có tiền lệ (CURA, Kim et al.);
  - Bảng 11 có 15 công trình (thêm Traverse).
- **Nhất quán với quyết định và chương khác:**
  - #21: bỏ claim "đầu tiên"; #23: câu (a);
  - chương 04: τ khác error-critical step;
  - chương 05: ℓ_k cùng dạng E-valuator; quy tắc ngưỡng ở 5.4 cùng dạng PrefixGuard v2;
  - chương 06: B3, B4 lấy từ Dubey, Cho et al.; RQ3 ở 6.5.

### Vòng 3 — Phản biện

1. **Câu hỏi khó nhất:** "Traverse có nhãn lỗi đầu tiên gán đôi toàn bộ, có phân xử, lại lấy một phần từ CodeTracer; sao không đánh giá trên Traverse, hoặc ít nhất đối chiếu τ với nhãn của Traverse?"
   - Chương 03 nêu Traverse ở 3.1 và trong câu (a).
   - Chương 09 phải nêu giới hạn này (#23): bộ dữ liệu chưa có link công bố, và #21 không cho chạy thêm.
2. **"CUSUM có gì mới khi CURA đã dùng CUSUM với ngưỡng trên run thành công?"** Chương nói thẳng rằng dạng ngưỡng và CUSUM không phải điểm phân biệt. Vai trò của việc cộng dồn được đo bằng A4 (mục 7.2).
3. **"Sao không so trực tiếp với CURA, PrefixGuard, EarlyEval?"** Nêu là giới hạn ở 3.5, kèm lý do theo Bảng 11 (khác miền, nhãn đích hoặc loại bảo đảm).
4. **Phạm vi quét có thể sót bài:**
   - chương nêu ngày quét, cách quét và 17 bài chỉ đọc abstract;
   - đầu mối 2607.20129 (do Kim et al. trích) chưa mở; theo câu trích, bài này không phải giám sát agent (README ghi chú).
5. **Giả định chưa kiểm chứng:** ô của Bảng 11 lập từ README §2; vòng 1 đã đối chiếu lại với ghi chú.
6. **Mâu thuẫn với chương khác:** không thấy. Chương 04 (τ), 05 (5.3, 5.4), 06 (6.3, 6.5), 07 (7.2) khớp với những gì chương 03 trỏ tới.
7. **Chỗ nghe xuôi nhưng là suy luận:**
   - "hiệu chỉnh lại ở bài Dubey gồm cả fit lại readout" là suy luận từ câu tr. 2; chương viết rõ căn cứ ("vì tác giả viết rằng …");
   - "một ngưỡng chung cho cả pipeline" của CURA là khẳng định phủ định theo lượt đọc toàn văn; `citations.md` ghi điều này.

### Đã sửa; giới hạn còn lại

- **Đã sửa:**
  - viết lại (a) theo #23 sau khi đọc Traverse;
  - câu về Schirmer et al.: bản đầu viết "ngang về tỷ lệ phát hiện". Trên MATH, e-valuator-anytime có tỷ lệ phát hiện cao hơn ở mức dung sai nhỏ (tr. 3), nên đổi thành trích nguyên chữ "on par" của tác giả;
  - `check_numbers.py` bắt "(3.1)", "8.3", "9.2" và "Claude Sonnet 4.6" là dấu chấm thập phân kiểu Anh: đổi thành "mục 3.1", "mục 8.3", "mục 9.2" và bỏ số phiên bản của model;
  - README §6 thiếu CURA trong danh sách gần điểm (c): đã bổ sung;
  - Bảng 11 bỏ số "khoảng 1 s" của AgentForesight (không có câu gốc).
- **Giới hạn còn lại:**
  - độ dài 2.995 từ, đích 2.200 (user chọn "Cắt còn ~2.900");
  - 19 khóa mới chưa xác minh (Task 17);
  - Traverse v1 còn chỗ giữ chỗ chưa hoàn thiện; bản sau có thể đổi số hoặc mô tả.
- **Việc cho chương khác** (ghi cả vào ledger):
  - 01 và tóm tắt: đóng góp viết theo câu (a) mới (#23).
  - 08: Disentangling (độ khó task, 8.2); Executable Prefix Values (nhãn và điểm không quay lại, 8.3); Traverse tr. 14 (cách agent thất bại phụ thuộc task hơn scaffold).
  - 09: chưa đối chiếu τ với nhãn Traverse và khác biệt định nghĩa lỗi (Traverse tr. 7) (#23); tập hiệu chỉnh nhỏ (Doomed from the Start tr. 11).

### Ý kiến user (điền ở checkpoint C3 của chương sau, hoặc ở Task 16)
- 2026-10-23 (C3 của chương 02), nguyên văn: "duyệt".
- Ghi nhận: user duyệt plan chương 02 (phương án B), không nhận xét gì về chương 03. Chương 03 giữ nguyên bản commit `02c9aca` và `914204a`.

## Chương 02 — Nền tảng (2026-10-23)

- Plan: `plans/2026-10-23-arxiv-ch02-nen-tang.md`, duyệt 2026-10-23 (user trả lời "duyệt", hiểu là phương án B). Commit: xem `git log` của commit "docs(manuscript): chương 02 — Nền tảng".
- C4 (phương án B): 3 ghi chú đọc toàn văn mới (nhóm I), commit `6c74753`; kiểm 2 câu gốc rút ngẫu nhiên và các chỗ chương trích với PDF: khớp (README ghi chú §4). Không bài nào chạm ba điểm phân biệt; điểm dừng §5 của plan không kích hoạt.
- `check_numbers.py`: lỗi 0 trên 16 tệp; 3 claim mới (15% trajectory, κ = 0,73, 13/33 nhóm); chương 02 không còn số cần kiểm tay.
- Độ dài (`wc -w`): 1.750 từ, 1.632 từ nếu bỏ phần trong ngoặc trích dẫn (đích 1.300; ngưỡng dừng 1.820). Đã làm đủ 3 bước cắt của plan; phần vượt chủ yếu do phương án B (khoảng 200 từ ở 2.1 và 2.2).

### Vòng 1 — Đúng/sai, có bằng chứng

Mọi phát biểu lý thuyết và mọi câu về CodeTraceBench được đối chiếu với ghi chú: nhóm F (`nen-tang.md`), nhóm I, ghi chú CodeTracer. Trang của Lorden và Moustakides là trang tạp chí.

| Dòng | Ý trong chương | Căn cứ (ghi chú, trang) | Kết quả |
|---|---|---|---|
| 8 | Thiết lập QCD cổ điển: quan sát độc lập, f₀ trước m, f₁ từ m; f₀, f₁ đã biết, m chưa biết | lorden1971 tr. 1897; moustakides1986 tr. 1379 (m là chỉ số quan sát đầu tiên có F₁) | Khớp |
| 9 | Thời điểm dừng; tiêu chí Lorden Ē₁N, eq. (1) | moustakides1986 tr. 1379 ("We define optimality of a s.t. in the sense of Lorden"); lorden1971 eq. (1), tr. 1897 | Khớp |
| 10 | Ràng buộc E₀N ≥ γ; E₀N là ARL₀ | lorden1971 tr. 1897 (ràng buộc), tr. 1898 (Page gọi E₀N, E₁N là average run length) | Khớp; "ARL₀" là ký hiệu của glossary |
| 11 | Bài toán tối ưu; n(γ) là infimum | moustakides1986 tr. 1379 ("We would like to minimize D(N) over those s.t. ..."); lorden1971 Theorem 3, tr. 1901 (định nghĩa n(γ)) | Khớp |
| 13 | Đệ quy CUSUM; báo động khi vượt ngưỡng | lorden1971 eq. (2)–(3), tr. 1897–1898; moustakides1986 eq. (4)–(5), tr. 1380 (N_P = inf{n ≥ 1: S_n ≥ μ}) | Khớp; Page (1954) chỉ trích làm nguồn gốc |
| 14 | Gia số là LLR một quan sát; ℓ_k xấp xỉ đại lượng này | Đệ quy ở dòng 13; chương 05, mục 5.3 | Khớp |
| 15 | Lorden Theorem 3 (n(γ) ~ log γ / I₁, Page đạt tiệm cận); Moustakides Theorem 1 (tối ưu đúng) | lorden1971 tr. 1901 (Theorem 3 và Remark ngay trước; câu "Theorem 3 establishes that this is asymptotically the best one can do."); moustakides1986 tr. 1382 (Theorem 1), tr. 1379 (câu "generalization of an existing result ... optimal asymptotically") | Khớp |
| 17 | Ba điều kiện của hai kết quả | lorden1971 tr. 1897; moustakides1986 tr. 1379 | Khớp |
| 18 | Bài toán của bài khác ở cả ba điểm | Chương 05, mục 5.3 (step không độc lập); chương 04, mục 4.5 (run hữu hạn, ràng buộc trên xác suất có báo động, không giả định biết phân phối) | Khớp |
| 19–20 | Không dựa vào kết quả tối ưu; A4 bỏ cộng dồn lẫn phần chặn | Brief Task 10; chương 06, mục 6.4 (A4: s_k = logit p_k − logit π, không chặn) | Khớp |
| 21 | Score-based CUSUM: hiệu Hyvärinen score; cần mô hình cả hai phân phối; cận ARL giả định i.i.d. | 2302.00250: eq. (8), tr. 6; Algorithm 1, tr. 7 (đã so với PDF); Theorem 3, tr. 9 | Khớp |
| 22 | Neural CUSUM: bộ phân loại học online giữa dữ liệu mới và dữ liệu tham chiếu; gia số không gắn trực tiếp với LLR; phân tích ARL để công việc sau; ngưỡng bằng mô phỏng | 2210.17312: tr. 3; tr. 11 (hai câu, đã so với PDF); tr. 15 | Khớp |
| 23 | Bài ước LLR bằng bộ phân loại có giám sát trên nhãn step; ngưỡng split conformal | Chương 05, mục 5.3–5.4 | Khớp |
| 27–30 | Conformal gắn với phân vị mẫu; exchangeable; bổ đề với r và +∞ khi r > n; hạng phân phối đều | lei2018 tr. 2 (câu "related to a simple result about sample quantiles"), eq. (2) | Khớp |
| 31 | Split conformal: chia dữ liệu, điểm trên phần hiệu chỉnh, giá trị nhỏ thứ r làm ngưỡng | angelopoulos2023 Theorem 1 (v6 tr. 6; q̂ là phân vị ⌈(n+1)(1−α)⌉/n) | Khớp |
| 32 | Ý tưởng tương tự dưới tên inductive conformal inference | lei2018 tr. 4 (câu "Similar ideas have appeared ...") | Khớp |
| 34 | Đảm bảo biên | angelopoulos2023 eq. (1), tr. 4 (câu "marginal coverage"); lei2018 Remark 3 | Khớp |
| 35 | Coverage có điều kiện ~ Beta(n + 1 − l, l), l = ⌊(n+1)α⌋; càng phân tán khi n nhỏ | angelopoulos2023 §3.2, tr. 14–15 | Khớp; vế "càng phân tán" suy từ phương sai của phân phối Beta, ghi ở `citations.md` |
| 36–37 | Cận dưới; cận trên 1 − α + 1/(n+1) cần liên tục hoặc phá thế hòa; bài phá thế hòa | angelopoulos2023 eq. (1), chú thích 1 (tr. 5); lei2018 Remark 1 (tr. 3); chương 05, mục 5.4 | Khớp |
| 39–40 | Phát hiện outlier, xác suất báo nhầm ≤ α; run S là dữ liệu sạch | angelopoulos2023 §4.4, eq. (14), Proposition 3 (tr. 19–20); chương 05, mục 5.4 | Khớp |
| 41 | Hiệu chỉnh theo nhóm; nhóm là scaffold | angelopoulos2023 §4.1, Proposition 1 (tr. 16–17) | Khớp |
| 42 | Giả định cùng phân phối; RQ3 | angelopoulos2023 §4.5 (câu "assumes that the incoming test points come from the same distribution", tr. 20); chương 06, mục 6.5 | Khớp |
| 44–45 | PFA theo trọng số task; đơn vị exchangeable là run | Chương 05, mục 5.4; chương 04, mục 4.3 | Khớp (suy luận logic, nhất quán với 5.4) |
| 47–48 | Volkhonskiy et al.: p-value conformal, C_n theo eq. (9), báo động khi C_n ≥ h; Ville cho S_n; đảm bảo mất khi chuyển sang C_n | 1706.03415: eq. (9), tr. 7; tr. 4 (Ville); tr. 7 (câu "the theoretical validity is lost ..."); đã so với PDF | Khớp |
| 52–53 | Họ SWE-bench và TerminalBench; 4 scaffold, 5 backbone; stage; nhãn `incorrect`, `unuseful` | CodeTracer tr. 2, 6, 11 | Khớp |
| 55–57 | Truy ngược; step thừa, thử-sai; step mơ hồ mặc định `incorrect`; "incorrect" chỉ được định nghĩa trong prompt | CodeTracer tr. 3, 14, 17, 20 | Khớp; vế "không định nghĩa" là khẳng định phủ định, căn cứ lượt đọc toàn văn |
| 58 | Tác giả gán; 15%, κ = 0,73 | CodeTracer tr. 3 | Khớp; hai số có claim |
| 59 | Card: "human-verified step-level annotations" | `nen-tang.md`, mục codetracebench-card (câu gốc trên trang card) | Khớp |
| 61–66 | τ là định nghĩa vận hành; nhãn phụ thuộc người gán; κ không đo trên τ; số trajectory lệch; 13/33; Traverse | Chương 04, mục 4.2; CodeTracer tr. 11; chương 06, mục 6.1 (claim "13/33 nhóm" ghim vào data card); chương 03, mục 3.1; #23 | Khớp |
| 68 | CURA dùng CUSUM; PrefixGuard v2 split conformal trên max của run thành công; E-valuator tỷ số mật độ bằng bộ phân loại | CURA tr. 4; PrefixGuard v2 tr. 18–19; E-valuator Eq. 3, tr. 6; chương 03, mục 3.2 | Khớp |
| — | Trích dẫn | 8 khóa mới (5 tài liệu nền, 3 bài nhóm I); 6 dòng cũ thêm chương 02 (page1954, lei2018, li2026codetracer, kumar2026cura, huang2026prefixguard, sadhuka2025evaluator); tất cả "chưa xác minh" (39 dòng) | Đúng |
| — | Số tự chạy hay minh họa | Chương không có số tự đo; 15%, κ = 0,73 là số tác giả CodeTracer báo; 13/33 lấy từ data card P1 | Đúng |

### Vòng 2 — Thẩm định

- **Đủ ba mục của outline 02;** không có bảng, hình. Các chỗ chương 04 (dòng 22, 68, 80) và chương 05 (dòng 65) trỏ tới đều có nội dung: 2.1 nêu độ trễ theo Lorden, ARL₀ và gia số LLR; 2.3 nêu nguồn gốc và giới hạn của nhãn.
- **Đủ yêu cầu riêng của brief Task 10:** kết quả lý thuyết phát biểu đúng như nguồn, kèm định lý, phương trình, trang; không câu nào nói CUSUM tối ưu cho bài toán của bài (dòng 19 nói ngược lại); khoảng cách để mục 9.2.
- **Khác plan, đã ghi ruling:**
  - nháp viết song song với lúc 2 subagent đọc;
  - câu về Neural CUSUM viết theo ghi chú (gia số "not directly related to likelihood ratio"), không theo mô tả của plan;
  - độ dài 1.750 từ, hơn ước lượng khoảng 1.600 của plan, dưới ngưỡng dừng 1.820.
- **Nhất quán:**
  - chương 03: mục 3.2 (CURA, PrefixGuard v2, E-valuator; dạng ngưỡng và CUSUM có tiền lệ); Traverse ở 3.1 (#23);
  - chương 04: 4.2 (τ khác error-critical step), 4.4 (EDD không phải độ trễ kỳ vọng cổ điển), 4.5 (ba khác biệt với QCD cổ điển);
  - chương 05: 5.3 (ℓ_k xấp xỉ LLR, step không độc lập), 5.4 (Lei eq. (2), Remark 1, Remark 3; phá thế hòa), 5.5 (không nêu liên hệ τ̂ với Moustakides);
  - chương 06: 6.1 (số trajectory, 13/33), 6.4 (A4), 6.5 (RQ3);
  - #21 (không claim "đầu tiên"), #23.
- **Có phương án đơn giản hơn không:** phương án A của plan (không trích ba bài nhóm I) ngắn hơn khoảng 200 từ, nhưng để hở hai câu hỏi dễ gặp: CUSUM với gia số học từ dữ liệu, và conformal cho phát hiện thay đổi.

### Vòng 3 — Phản biện

1. **"Không có kết quả tối ưu nào áp dụng được, vậy vì sao dùng CUSUM?"**
   - Dòng 19–20 không biện minh bằng tính tối ưu: A4 đo đóng góp của việc cộng dồn (mục 7.2), và A4 khác M1 cả ở phần chặn (mục 9.2).
   - Tác giả Neural CUSUM có lập luận CUSUM so với kiểu Shewhart (tr. 2, 20), nhưng trên dữ liệu i.i.d.; nếu dùng thì ở chương 08, ghi "theo tác giả".
2. **"Neural CUSUM đã ghép bộ phân loại với CUSUM; bài khác gì?"**
   - Dòng 21–23 nêu tiền lệ.
   - Khác ở cách học (có giám sát trên nhãn step, so với online không nhãn), dạng gia số (điểm từng step, so với hiệu trung bình trên batch) và ngưỡng (split conformal, so với mô phỏng ARL).
   - Chương 03 không coi dạng của ℓ_k là điểm phân biệt (E-valuator, mục 3.2).
3. **"Sao không dùng conformal martingale để có đảm bảo trên cả dãy?"** Theo Volkhonskiy et al., đảm bảo lý thuyết mất khi chuyển sang thống kê dừng C_n (dòng 48). Bài đặt ngưỡng trên giá trị lớn nhất của run, nên đảm bảo áp cho chính quy tắc báo động; đổi lại cần run S đã kết thúc để hiệu chỉnh. Dòng 48 nêu cả hai vế.
4. **"Đảm bảo conformal có đúng khi step phụ thuộc nhau?"** Dòng 45: đơn vị exchangeable là run. Các run cùng task được xử lý bằng cách lấy mỗi task một run (mục 5.4).
5. **"Nhãn τ đáng tin đến đâu?"** Dòng 61–66: κ chỉ đo trên error-critical step và 15% trajectory; 13/33 nhóm trùng gán khác nhau; chưa đối chiếu với Traverse. Bàn ở 9.2.
6. **Từ khóa của C6:** "chứng minh" ở dòng 15 là định lý của Lorden và Moustakides; "đầu tiên" ở dòng 61, 66 là thuật ngữ định nghĩa (step `incorrect` đầu tiên, lỗi đầu tiên).
7. **Giả định chưa kiểm:**
   - số mục, định lý của Angelopoulos và Bates theo arXiv v6, chưa kiểm bản FnT;
   - Lei et al. theo bản JASA online-first;
   - Neural CUSUM theo arXiv v6, bản OpenReview không mở được;
   - score-based CUSUM theo arXiv v1, bản AISTATS chưa đọc.
   Đã ghi ở `citations.md` để user tra ở Task 17.

### Đã sửa

- Ba bước cắt của plan: đoạn đổi phân phối còn một câu; bỏ chi tiết truy ngược; gộp hai kết quả tối ưu.
- "Nền tảng của conformal prediction là…" đổi thành "gắn với…", sát câu gốc của Lei et al. ("is related to").
- Dòng 48 thêm cái giá của cách dùng conformal ở bài (cần tập hiệu chỉnh gồm run S đã kết thúc).
- Câu về Neural CUSUM: bỏ "bài chỉ chứng minh cận độ trễ" (khẳng định phủ định), thay bằng điều tác giả viết (phân tích ARL để cho công việc sau).
- "xác suất phủ" đổi thành "coverage", theo glossary.

### Giới hạn còn lại

- Chương dài 1.750 từ, hơn đích 1.300; cắt thêm ở Task 16 nếu cần.
- Page (1954), Papadopoulos et al. (2002), Vovk et al. (2005) chỉ được trích làm nguồn gốc; công thức CUSUM lấy từ Lorden và Moustakides.
- Lorden và Moustakides đọc từ bản quét; bản của Moustakides lấy từ bản lưu Wayback của trang tác giả.

### Việc cho chương khác

- 09, mục 9.2: khoảng cách giữa điều kiện của Lorden, Moustakides và bài toán (độc lập, mật độ đã biết, ràng buộc ARL trên dãy không giới hạn); dòng 19 trỏ tới đây.
- 09, mục 9.4: coverage có điều kiện phân tán khi tập hiệu chỉnh nhỏ (dòng 35).
- 08: lập luận CUSUM so với kiểu Shewhart của Neural CUSUM (tr. 2, 20) khi bàn A4, ghi "theo tác giả".
- 03 (Task 16): cân nhắc trỏ từ đoạn "Dạng ngưỡng và CUSUM đều có tiền lệ" ở 3.2 sang 2.1 và 2.2 (Neural CUSUM, Volkhonskiy et al.).

### Ý kiến user (điền ở checkpoint C3 của chương sau, hoặc ở Task 16)
- 2026-10-23 (C3 của chương 08), nguyên văn: "duyệt".
- Ghi nhận: user duyệt plan chương 08 với phương án (a) cho cả K1–K11, không nhận xét gì về chương 02. Chương 02 giữ nguyên bản commit `598e3ce`. Việc "08: lập luận CUSUM so với kiểu Shewhart của Neural CUSUM" ở trên không làm, vì K3 chọn (a).

## Chương 08 — Thảo luận (2026-10-23)

- Plan: `plans/2026-10-23-arxiv-ch08-thao-luan.md`, duyệt 2026-10-23 (user trả lời "duyệt", tức phương án (a) cho cả K1–K11). Commit: xem `git log` của commit "docs(manuscript): chương 08 — Thảo luận".
- C4: 41 claim mới (tổng 162), viết trước khi viết chương; `check_numbers.py` lỗi 0 trước khi có chương, tức mỗi lọc ra đúng 1 hàng.
- `check_numbers.py`: lỗi 0 trên 17 tệp; chương 08 không còn số cần kiểm tay, sau khi sửa 6 mẫu claim chồng nhau (mục "Đã sửa").
- Độ dài (`wc -w`): 1.408 từ, 1.394 từ nếu bỏ phần trong ngoặc trích dẫn (đích 1.500; ngưỡng dừng 2.100). Không cần cắt.

### Câu K so với phương án (a) đã duyệt

| Câu | Dòng | Khác bản (a) trong plan | Lý do |
|---|---|---|---|
| K1 | 9–10 | Thêm "(α = 0,1)" và p Holm của B0, B4; thêm một câu về α = 0,05 | Endpoint chính là α = 0,1; ở α = 0,05, khác biệt với B4 có ý nghĩa (p Holm = 0,00210), bỏ câu này thì người đọc chỉ thấy một mức α |
| K2 | 12 | Thêm "(A1, A2 hoặc A3)" và "ở cả hai mức α" | Cho rõ phạm vi; ở α = 0,05, p Holm là 0,05684; 0,05049; 0,05684 |
| K3 | 13–14 | Thêm Δ, CI, p Holm; "phần chặn ±c (mục 6.4)" | Số làm căn cứ, cùng claim với chương 07 |
| K4 | 16–20 | Thu hẹp phạm vi: "không giữ được PFA quanh α ở ba trong bốn scaffold đích khi α = 0,1"; thêm PFA của SWE-agent (hai mức α) và của mini-SWE-agent ở α = 0,05 | Căn cứ của plan bỏ sót hai ô này. Ở SWE-agent, PFA là 0,089 [0,038; 0,149] và 0,040 [0,011; 0,079]; ở mini-SWE-agent, α = 0,05, PFA là 0,053 [0,028; 0,081]: đều quanh α. Bản (a) "không giữ được PFA ở scaffold đích" vì vậy rộng hơn dữ liệu |
| K5 | 22–23 | Thêm câu "Endpoint chính không phạt độ trễ" (mục 4.5); ghi rõ dải 0,014–0,020 là của M1, M2, B0–B4 | Dải này không gồm các biến thể của RQ1: A1, A1e, M1k, A4 có phát hiện-trong-3 từ 0,022 tới 0,031, còn B1′ có 0,001 |
| K6 | 29–32 | Thêm số của độ nhạy 5b, M1k (kèm PFA) và độ nhạy 5a; "run F⁺ mà B0 không báo động" thành "run F⁺ ngắn tới mức B0 không thể báo động" | Định nghĩa của độ nhạy 5a (Phần B §8): run có T ≤ ngưỡng của B0 ở cùng scaffold, fold và seed |
| K7 | 34, 36–37 | "không đổi tỷ lệ phát hiện hay tỷ lệ báo sớm" thành "không làm tỷ lệ phát hiện thay đổi có ý nghĩa (…), và tỷ lệ báo sớm gần như không đổi (…; chỉ mô tả)"; thêm "kênh duy nhất dùng mô tả task"; thêm câu về khuyến nghị của Disentangling (dòng 37) | Tỷ lệ báo sớm không qua kiểm định; brief Task 11 yêu cầu đối chiếu 2610.05572. Câu ở dòng 37 chỉ nêu khuyến nghị, không áp kết quả của Disentangling vào số của bài (phần đó thuộc (c)) |
| K8 | 41–50 | Thêm đoạn về định nghĩa: τ, κ, t_err của Failure as a Process, mốc của Executable Prefix Values; thêm 632 run (84 task), CI và giới hạn ghép chỉ số step | Brief Task 11 yêu cầu bàn 2610.17633. Chương chỉ nêu định nghĩa mốc của bài đó, không nêu phát hiện "nhãn thường muộn hơn bước quyết định" (thuộc (b)) |
| K9 | 54–63 | Bảng 12 dùng số có trong bài báo, ghim vào ghi chú đọc toàn văn; không dùng số V1–V3 và F1 của `llm-reference.md` | Bài báo Failure as a Process chỉ có recall 18,2% và 28,8%, precision 82% (tr. 6; kiểm bằng pdftotext). Số V1–V3 và F1 chỉ có trong `docs/oracle_VARIANTS.md` của replication package, không có khóa trong `refs.bib`, và plan không cho thêm khóa |
| K10 | 67–69 | Thêm câu định nghĩa "điểm vận hành"; thêm CI của tỷ lệ bỏ lỡ | Thuật ngữ mới của outline 08 |
| K11 | 71–72 | "(P5)" thành "vốn thuộc bản sau của bài (mục 6.8)"; thêm "mỗi tool call" cho ngân sách | Chương 05, 06 không dùng tên P5; ngân sách ở Phần B §7 tính theo tool call |

**Câu ngoài K1–K11** (điểm dừng 2 của plan, đưa vào checkpoint sau C7):

- dòng 3–5, 27, 74: câu mở chương, mở 8.2, chuyển sang 09;
- dòng 35: vị trí báo động (độ nhạy 9), chỉ mô tả; brief Task 11 yêu cầu nêu "vị trí báo động";
- dòng 43–45: định nghĩa mốc của Failure as a Process và Executable Prefix Values;
- dòng 54 và 63: hai câu kèm Bảng 12.

**Không đưa vào chương:**

- Traverse tr. 14 (bước cắt 2 của plan, làm sớm): câu gốc nói cách agent thất bại phụ thuộc task và phản hồi của môi trường, không nói về độ khó task; đưa vào 8.2 sẽ thêm một suy luận ngoài K7(a).
- Outline 8.5 có "PFA thực đạt khác nhau giữa các phương pháp; BC6". K10(a) không có ý này, nên ý này chỉ còn ở mục 7.4.

### Vòng 1 — Đúng/sai, có bằng chứng

Mọi số có claim (41 dòng); bảng dưới đối chiếu phần chữ.

| Dòng | Ý trong chương | Căn cứ | Kết quả |
|---|---|---|---|
| 4–5 | Quy ước số; độ nhạy gọi theo số thứ tự, kết quả ở phụ lục | Chương 07, dòng 4–5 (mục 6.6, 6.7); chương 06, dòng 113 | Khớp |
| 9–10 | K1: B1, B2, B3 có ý nghĩa; B0, B4 p Holm 0,08998; ở α = 0,05, B4 có ý nghĩa, B0 không | E1 `section=test`; chương 07, dòng 28–30; endpoint chính ở glossary và chương 04, mục 4.5 | Khớp |
| 12 | K2: A1–A3 không có ý nghĩa ở hai mức α | Chương 07, dòng 46, 48 (1,00000 ở α = 0,1; 0,05684; 0,05049; 0,05684 ở α = 0,05) | Khớp |
| 13–14 | K3: A4 có ý nghĩa ở α = 0,05, không ở α = 0,1; A4 không chặn | E1 `section=test`, `ref=A4`; chương 06, mục 6.4 (dòng 79); báo cáo P4 §9 | Khớp |
| 16–19 | K4: PFA cách (a) theo scaffold; ba trong bốn scaffold khi α = 0,1 | E1 `section=rq3a`: Terminus2 0,319 [0,254; 0,387] và 0,218 [0,161; 0,278]; mini-SWE-agent 0,146 [0,106; 0,188] ở α = 0,1; OpenHands 0,012 và 0,000; SWE-agent và mini-SWE-agent ở α = 0,05 có CI chứa α | Khớp |
| 20 | Cách (b) đưa PFA về quanh α ở cả bốn scaffold | E1 `section=rq3b`: 28 hàng, PFA 0,0715–0,0974 ở α = 0,1 và 0,0312–0,0509 ở α = 0,05, đủ 4 scaffold và mọi n; dải ghim vào báo cáo P4 §4 | Khớp |
| 22 | Endpoint chính không phạt độ trễ | Chương 04, dòng 77 (mục 4.5) | Khớp |
| 23 | K5: "Mọi phương pháp chủ yếu báo động muộn"; dải 0,014–0,020 với M1, M2, B0–B4; trung vị 15,0 | Báo cáo P4 §9 (dòng 293); E1 `metric`. Kiểm câu "chủ yếu" trên cả 15 phương pháp bằng hai trung bình đã có (`detect`, `detect_within_3`): ít nhất 82,4% số run phát hiện có a > τ + 3 ở α = 0,1 (thấp nhất là B1) và 89,4% ở α = 0,05; số này chỉ dùng để review, không đưa vào chương | Khớp |
| 29–32 | K6: độ nhạy 5b, M1k, độ nhạy 5a | E1 `sens5b`, `metric` (M1k), `sens5a`; định nghĩa ở Phần B §8 mục 5, 8 | Khớp |
| 34 | K7: A3 là kênh duy nhất dùng mô tả task; p Holm 1,00000; tỷ lệ báo sớm | Chương 05, Bảng 1 (chỉ kênh bám yêu cầu dùng mô tả task); chương 06, dòng 78; E1 `test`, `metric` (`premature`); Phần B §8 mục 9 (so báo sớm của M1 với A3) | Khớp |
| 35 | Vị trí: mười khoảng a/T; khoảng đầu (0; 0,1] là 0,000; ba khoảng cuối | E1 `position` (`S_bin1`, `S_bin8`–`S_bin10`); `qcd/p4_eval.py` dòng 349 (⌈10·a/T⌉); mẫu số là run S có báo động | Khớp |
| 36–37 | Bài không đo phân biệt trong cùng task; Disentangling: đơn vị (model, task), khuyến nghị AUROC trong cùng đơn vị | P4 không có phân tích này; ghi chú 2610.05572, dòng 62 (tr. 5), dòng 192 (tr. 17); chương 03, mục 3.4 | Khớp |
| 41–42 | τ là định nghĩa vận hành; κ không đo trên τ | Chương 04, mục 4.2; chương 02, dòng 64 | Khớp |
| 44 | t_err là lỗi quyết định, "not necessarily the first error to appear" | Ghi chú 2607.09510, dòng 57, 59 (tr. 4) | Khớp |
| 45 | Executable Prefix Values: bước mà xác suất thành công giảm nhiều nhất, ước bằng cách chạy lại agent | Ghi chú 2610.17633, dòng 21 (tr. 2), dòng 44 (t∗ = argmax Δ_t, tr. 2–3) | Khớp |
| 47–50 | K8: 632 run thất bại (F⁺ và F⁰; 84 task); M1 0,285, B0 0,233; chỉ số step chỉ kiểm ở OpenHands | E1 `faap`; `qcd/p4_eval.py` `faap_section` (mẫu số 1 ≤ t_err ≤ T); báo cáo P4 §9 | Khớp |
| 60 | CodeTracer với GPT-5: macro F1 48,02; offline; tập đánh giá không nêu rõ | Ghi chú 2604.11641, dòng 119–120, 127 (Table 3, tr. 7); `llm-reference.md` §2.1 | Khớp |
| 61 | Failure as a Process: prefix monitor là LLM; 2.659 tiền tố, 600 trajectory, cắt theo t_lock; recall 18,2%, 28,8%; precision 82%; nhãn theo t_lock | Ghi chú 2607.09510, dòng 38–42 (tr. 4), dòng 100–105 (tr. 6); PDF (pdftotext): "lifts recall from 18.2% to 28.8%", "at 82% precision" | Khớp |
| 63 | Không đặt cạnh số chương 07; F1 theo README không so với F1 của CodeTracer | Chương 07, dòng 78; `llm-reference.md` §2 | Khớp |
| 67–69 | K10: định nghĩa điểm vận hành; bỏ lỡ 0,658 | E1 `metric` (`missed`); glossary | Khớp |
| 71–72 | K11: p95 21,88 ms mỗi step; ngân sách p95 ≤ 200 ms mỗi tool call; chưa gồm adapter và hook | E2; Phần B §7 (RQ4, dòng 178); báo cáo P4 §8; chương 06, mục 6.8 | Khớp |
| — | Trích dẫn | Không có khóa mới; 4 dòng cũ thêm chương 08 (li2026codetracer, zhao2026faap, esfandyaridoulabi2026disentangling, shen2026prefixvalues); tất cả "chưa xác minh" (39 dòng) | Đúng |
| — | Số tự chạy hay minh họa | Số của bài lấy từ E1, E2; số của công trình khác ghi "theo tác giả" (Bảng 12) hoặc nêu như định nghĩa, không có số minh họa | Đúng |

### Vòng 2 — Thẩm định

- **Đủ năm mục của outline 08** và đủ năm nội dung của brief Task 11: diễn giải trung tính; nhiễu do độ khó task (A3, tỷ lệ báo sớm, vị trí báo động, 2610.05572); tính hợp lệ của τ (2610.17633); số LLM ghi "theo tác giả" và không so trực tiếp; điểm vận hành.
- **Không phân tích mới (#21):** mọi số lấy từ hàng đã có của E1, E2 hoặc từ ghi chú. Phép kiểm "chủ yếu" ở dòng 23 dùng hai trung bình đã có và không vào chương. Các số mô tả có nhãn "chỉ mô tả" (M1k, báo sớm, độ nhạy 7).
- **Ngưỡng oracle (Bảng 9) không được dùng ở 8.5,** vì K10 chọn (a).
- **Nhất quán:**
  - chương 07: không thêm kiểm định, không đổi số; 8.1 thêm PFA cách (a) của SWE-agent và của mini-SWE-agent ở α = 0,05, là hai ô chương 07 chưa nêu (xem "Việc cho chương khác");
  - chương 04 (4.2 τ, 4.5 endpoint không phạt độ trễ), chương 05 (Bảng 1, M1k chỉ để mô tả), chương 06 (6.4 A4, 6.8 đo độ trễ, dòng 113 trỏ tới 8.2 và 8.3);
  - chương 03, mục 3.4 (Disentangling, Executable Prefix Values được hứa dùng ở 8.2, 8.3);
  - chương 02, mục 2.3 (κ không đo trên τ);
  - #11 (nhãn Failure as a Process chỉ dùng để đánh giá, chỉ số tổng hợp), #13 (số LLM theo tác giả, không so trực tiếp), #20, #21.
- **Có phương án đơn giản hơn không:** bỏ Bảng 12 (bước cắt 1) ngắn hơn, nhưng K9 chọn (a); chương đã dưới đích độ dài.

### Vòng 3 — Phản biện

1. **"M1 không khác B0 có ý nghĩa, và tỷ lệ phát hiện tăng theo độ dài. M1 có hơn đếm step không?"** Dòng 9 nêu đúng kết quả kiểm định. Dòng 29–32 nêu các số mô tả: độ nhạy 5b, M1k, và 0,180 trên các run mà B0 không thể báo động. Không câu nào biến các số này thành kết luận về M1 so với B0.
2. **"Tỷ lệ phát hiện tăng theo độ dài có phải vì tín hiệu của M1, hay vì run dài có nhiều step sau τ hơn để vượt ngưỡng?"** Chương chưa tách hai cách giải thích này. K6(c) có nêu, nhưng user chọn (a); cụm "gắn với" ở dòng 29 chỉ là liên hệ, không phải nguyên nhân. Đưa vào checkpoint.
3. **"Báo động trên run S dồn về cuối run thì có chứng tỏ M1 không học độ khó task?"** Không: việc cộng dồn của CUSUM cũng đẩy báo động về sau. Dòng 35 chỉ mô tả, và dòng 36 nói rõ không loại trừ được việc M1 học độ khó task. Đưa vào checkpoint, kèm lựa chọn thêm một câu caveat.
4. **"τ không đáng tin thì kết quả còn nghĩa gì?"** Dòng 41–50: τ là định nghĩa vận hành; với τ′ = t_err, số mô tả nêu ở dòng 49. Giới hạn của phép ghép ở dòng 50; bàn tiếp ở 9.2.
5. **"Tỷ lệ phát hiện 0,276 có dùng được không?"** Dòng 68–69: bỏ lỡ 0,658; chi phí của từng cách dùng không được đo.
6. **Edge case:** ở SWE-agent, RQ3 chỉ có 94 run S và 15 run F⁺, nên "PFA nằm quanh α" ở dòng 18 dựa trên CI rộng ([0,038; 0,149]). CI được nêu cùng số.
7. **Từ khóa của C6:** "đầu tiên" ở dòng 35 là khoảng a/T thứ nhất; ở dòng 41 là định nghĩa của τ (step `incorrect` đầu tiên). Cả hai là thứ tự, không phải nhận định. Không có hit nào khác.

### Đã sửa

- K4: căn cứ của plan bỏ sót SWE-agent và mini-SWE-agent ở α = 0,05. Phạm vi của câu được thu hẹp trước khi viết (bảng "Câu K" ở trên).
- 6 mẫu claim chồng nhau ("so với…", "(0; 0,1]…", dãy ba khoảng a/T, nhóm độ dài cao) làm regex ghim bỏ sót 4 số; đã tách mẫu, chương 08 không còn số cần kiểm tay.
- K11: "(P5)" đổi thành "bản sau của bài", theo chương 05, 06.
- Bảng 12: số của Failure as a Process lấy theo bài báo, không theo replication package.

### Giới hạn còn lại

- Dòng 29 ("gắn với độ dài run") và dòng 35 (vị trí) có cách đọc khác chưa được nêu (Vòng 3, điểm 2 và 3).
- 8.2 không có Traverse; 8.5 không nhắc PFA thực đạt khác nhau (chỉ còn ở 7.4).
- Bảng 12 không có số theo từng biến thể V1–V3 của Failure as a Process.

### Việc cho chương khác

- 07 (Task 16): mục 7.3 chưa nêu PFA cách (a) của SWE-agent (hai mức α) và của mini-SWE-agent ở α = 0,05; 8.1 hiện là nơi duy nhất có các số này.
- 09, mục 9.2: t_err khác τ về định nghĩa; chỉ số step ghép với Failure as a Process chỉ được kiểm ở OpenHands; vị trí báo động chịu ảnh hưởng của việc cộng dồn. Mục 9.3: RQ3 ở SWE-agent có 94 run S.
- 03 (Task 16): "prefix monitor" đã vào glossary ở chương này; chương 03 dùng thuật ngữ này trước khi có dòng glossary.

### Ý kiến user (checkpoint sau C7 của Task 11; điền tiếp ở C3 của chương sau hoặc ở Task 16)
- 2026-10-23 (checkpoint sau C7 của chương 08), nguyên văn: "duyệt".
- Ghi nhận: giữ nguyên chương như bản trình (lượt trình đã nói trước cách hiểu này): K4 dùng bản thu hẹp phạm vi; Bảng 12 dùng số theo bài báo; không thêm câu về cách giải thích khác ở dòng 29 (K6) và dòng 35 (vị trí báo động); không thêm hàng V1–V3; không thêm Traverse.
- 2026-10-23 (C3 của chương 09), nguyên văn: "duyệt".
- Ghi nhận: user duyệt plan chương 09 với phương án (a) cho cả V1–V4, không nhận xét thêm về chương 08. Chương 08 giữ nguyên bản commit `297a8a2`.

## Chương 09 — Tính hợp lệ (2026-10-23)

- Plan: `plans/2026-10-23-arxiv-ch09-tinh-hop-le.md`, duyệt 2026-10-23 (user trả lời "duyệt", tức phương án (a) cho cả V1–V4). Commit: xem `git log` của commit "docs(manuscript): chương 09 — Tính hợp lệ".
- C4: 18 claim viết trước khi viết chương. Sau bước cắt còn 17, vì bỏ claim "5,9–22,8 điểm %" khi câu về B4 chỉ còn trỏ sang mục 6.3. Vòng 2 thêm claim "khớp chính xác 40,3%" (LongRCA), nên còn 18; tổng 180.
- `check_numbers.py`: lỗi 0 trên 18 tệp; chương 09 không có số cần kiểm tay.
- Độ dài (`wc -w`): 1.648 từ; 1.620 từ nếu bỏ phần trong ngoặc trích dẫn (đích 1.200, ngưỡng dừng 1.680).
  - Bản đầu 1.937 từ, vượt ngưỡng dừng; sau đủ 3 bước cắt của plan còn 1.517.
  - Sau đó tăng lại vì:
    - thêm lại hai ý bị cắt mất (dòng 37, 52);
    - một chỗ sửa ở vòng 1 (dòng 15–16);
    - hai chỗ bổ sung ở vòng 2 (dòng 23, 24–25).
  - Phần vượt đích là do chương có khoảng 38 đe dọa, mỗi đe dọa một câu.

### Câu V so với phương án (a) đã duyệt

| Câu | Dòng | Bản trong chương |
|---|---|---|
| V1 | 26 | Đúng (a): nhãn lỗi đầu tiên nhiều khi không trùng bước mà xác suất thành công giảm; bài không đo độ lệch này cho τ |
| V2 | 61 | Đúng (a); bỏ chữ "(mục 5.4)" thứ hai vì câu trước đã trỏ |
| V3, V4 | 35–36 | Nội dung của (a), gộp thành hai câu trong cùng gạch đầu dòng về độ dài run và độ khó task (bước cắt 3): "Tỷ lệ phát hiện tăng theo độ dài run có thể một phần vì …; phân bố vị trí báo động cũng chịu ảnh hưởng của việc cộng dồn. Bài chưa tách được phần do tín hiệu và phần do các cơ chế này." |

### Vòng 1 — Đúng/sai, có bằng chứng

| Dòng | Ý trong chương | Căn cứ | Kết quả |
|---|---|---|---|
| 10 | Cùng thủ tục tune, tối đa 30 cấu hình; B0, B1, B4 ít tham số | Chương 06, dòng 58–67 (mục 6.3); Phần B (claim "tối đa 30 cấu hình") | Khớp |
| 11 | Điểm dừng (i): không kích hoạt ở seed 0; kích hoạt ở B1 / mini-SWE-agent / α = 0,1 ở seed 1 và 2 | #17; plan tổng thể, mục P3 | Khớp |
| 12 | Giới hạn của điểm dừng (i); không kiểm được SWE-agent và Terminus2 ở α = 0,05 | Thiết kế P3 §11; plan tổng thể, mục P3 (14 ô không kiểm được, vì nửa hiệu chỉnh chỉ có 7–17 task, dưới 19) | Khớp |
| 13 | Điểm dừng (ii) là phép phủ quyết yếu | Thiết kế P3 §11 | Khớp |
| 14 | Cùng một mô hình qua 5 seed; sd chỉ từ hiệu chỉnh | Báo cáo P4 §9; thiết kế P4 §11 | Khớp |
| 15–16 | Sửa code sau code review P2, P4 và runner B3 trước khi mở fold test; warm-up của B4 dùng nhãn quần thể | Bảng 4, dòng 2, 3, 8; thiết kế P3, D5 | Khớp |
| 22–23 | τ là định nghĩa vận hành; 15% trajectory, κ = 0,73 trên error-critical step; 13/33 nhóm; LongRCA: khớp chính xác 40,3% về bước | Chương 04, mục 4.2; CodeTracer tr. 3 (claim); chương 06, dòng 15 (claim); ghi chú 2608.15242, dòng 211 (tr. 4); chương 03, dòng 31 | Khớp |
| 24–25 | t_err không nhất thiết là lỗi đầu tiên; điều kiện lỗi của Traverse, vế mà định nghĩa `incorrect` của CodeTracer không có; chưa đối chiếu với Traverse vì bộ dữ liệu chưa có link | Ghi chú 2607.09510 tr. 4; ghi chú 2609.17930, dòng 84 (tr. 7, ba điều kiện, câu trích nguyên văn); chương 02, dòng 57, 66; #23 (hệ quả cho chương 09) | Khớp; "chỉ coi … khi" đúng vì đây là một trong ba điều kiện cần |
| 26 | V1(a) | Chương 03, mục 3.4; ghi chú 2610.17633 (tr. 1: 66% nhãn không có độ giảm; tr. 5: một người gán) | Khớp |
| 27 | Chỉ số step của Failure as a Process chỉ kiểm ở OpenHands | Báo cáo P4 §9; chương 08, dòng 50 | Khớp |
| 28 | Chưa đo giá trị của nhãn τ so với nhãn kết cục run | Design arXiv §3; chương 03, mục 3.5 | Khớp |
| 29 | Endpoint không phạt độ trễ; 0,014–0,020 | Chương 04, dòng 77; báo cáo P4 §9 (claim) | Khớp |
| 30 | Báo sớm không bị ràng buộc; pre-registration không ghi lý do | Chương 04, dòng 62; review chương 04, vòng 3 | Khớp |
| 31–32 | PFA theo trọng số task là đại lượng được đảm bảo; F1; A4 | Glossary; chương 07, mục 7.5; chương 06, dòng 79 | Khớp |
| 33 | Không thỏa điều kiện của kết quả tối ưu; ℓ_k xấp xỉ log tỷ số hợp lý | Chương 02, dòng 17–19; chương 05, dòng 66 | Khớp |
| 34–36 | Độ dài run, độ khó task; khuyến nghị của Disentangling; V3, V4 | Chương 08, mục 8.2; ghi chú 2610.05572, dòng 192 (tr. 17) | Khớp |
| 37 | B4 cài lại, lệch số công bố, không có tiêu chí đạt | Chương 06, dòng 53–56; #15 | Khớp |
| 38–39 | B3 thiếu token-surprisal, log latency, kênh g; số của tác giả | Ghi chú 2608.02464, dòng 32–37 (Table 1, tr. 4), 81 (tr. 1), 93 (tr. 5), 181 (tr. 12); `qcd/dubey_runner.py` dòng 23 gọi `episode_from_trace` mà không truyền `grounding`; `derail/telemetry/adapter.py` dòng 613 (`grounding: bool = False`) trong repo của Dubey | Khớp; câu cuối dòng 39 là suy luận, có "có thể" (vòng 3) |
| 40 | Thiếu exit code, toàn văn file, 12 feature trống ở mini-SWE-agent; quy tắc màn hình Terminus2 | Data card §7; chương 05, dòng 42; #15 | Khớp |
| 46–48 | Một dataset, 4 scaffold, không có harness Claude Code; quần thể được giữ; 197 run; task mang hai tên | Chương 06, mục 6.1, 6.2; plan tổng thể §2 (A19), §6; data card §7 | Khớp |
| 49 | SWE-agent 15 run F⁺ (15 task), 94 run S | Báo cáo P4 (claim); E1 `metric`, M1, SWE-agent, `pfa_task`, `n_runs` = 94 | Khớp |
| 50–53 | RQ3 n = 20, ít dữ liệu train; Failure as a Process chỉ phần TB; độ trễ chỉ M1, không có số tài nguyên của baseline; chưa so với CURA, PrefixGuard, EarlyEval | Báo cáo P4 §8, §9; thiết kế P4 §11; chương 07, dòng 61; chương 06, dòng 114; chương 03, mục 3.5 | Khớp |
| 59–61 | Kiểm định có điều kiện; Clopper–Pearson danh nghĩa; đảm bảo biên không kiểm định được; V2(a) | Báo cáo P4 §1.4, §9; chương 05, mục 5.4; plan tổng thể §6 | Khớp |
| 62–63 | Coverage có điều kiện phân tán; Doomed from the Start; 15–23 task; h = +∞, 15/200 ô | Chương 02, dòng 35; ghi chú 2607.06503, dòng 161 (tr. 11); báo cáo P4 §1.4 (claim) | Khớp |
| 64–65 | 10 ô của #17 và chiều lệch; 9/56 ô | #17; báo cáo P4 §1.4 (claim) | Khớp |
| 69–70 | Bảng 4; ba thay đổi sau E1 | Chương 06, mục 6.9 (Bảng 4, dòng 9–11); #19, #22 | Khớp |
| — | Trích dẫn | Không có khóa mới; 14 dòng cũ thêm chương 09; tất cả "chưa xác minh" (39 dòng) | Đúng |
| — | Số tự chạy hay minh họa | Số của bài từ E1, báo cáo P4, data card, Phần B; số của công trình khác ghi "theo tác giả" (CodeTracer, LongRCA, Dubey). Không có số minh họa | Đúng |

**Chỗ trỏ tới 9.x** (bảng ở mục 3 của plan): 18/18 có nội dung. 02:19 → dòng 33; 02:35 → 62; 02:62 và 04:22 → 22–27; 03:97 → 24–26, 34; 04:77 → 29; 05:66 → 33; 05:93 → 60; 06:15 → 22; 06:24 và 06:31 → 48; 06:56 → 37; 06:70 → 11–13; 06:136 → 59; 06:144 → 52; 06:166 → 64; 07:61 → 50; 08:50 → 27.

### Vòng 2 — Thẩm định

- **Đủ yêu cầu của outline 09 và brief Task 12:**
  - bốn loại đe dọa;
  - mục riêng cho thay đổi sau khi mở fold test (9.5, tên mục ghi rõ);
  - hai giới hạn của design §3 (dòng 28, 53);
  - khoảng cách với lý thuyết CUSUM (dòng 33).
- **Việc review-log các chương 02–08 để lại cho chương 09:** đã làm hết (bảng vòng 1).
- **Bổ sung sau khi đối chiếu nguồn ở vòng 2:**
  - #23 (hệ quả cho chương 09) yêu cầu nêu hai điều: định nghĩa lỗi của Traverse có vế mà CodeTraceBench không có; bộ dữ liệu Traverse chưa có link. Bản trước thiếu cả hai, nay ở dòng 24–25.
  - README ghi chú §6 ghi LongRCA Bench (độ khớp giữa người gán thấp) cho chương 08 và 09. Plan chương 09 bỏ sót ý này; nay ở dòng 23.
- **Khác plan, đã ghi ruling hoặc nêu ở đây:**
  - B3 thiếu cả kênh content-grounding g, ngoài token-surprisal và latency (ledger, Task 12). Plan chỉ ghi "không có kênh log-prob và latency".
  - Câu về B4 chỉ còn trỏ sang mục 6.3 (bước cắt 1), nhưng giữ lý do không có tiêu chí đạt, vì chương 06, dòng 56 trỏ sang 9.2.
  - Tên mục 9.5 thêm "và thay đổi sau khi mở fold test".
  - Độ dài 1.648 từ: hơn đích 1.200, dưới ngưỡng dừng.
- **Nhất quán:**
  - chương 06: Bảng 4 không lặp lại ở 9.5;
  - chương 08: 9.2 thêm V3, V4 ở dạng giới hạn; chương 08 không nêu hai ý này, nhưng không có câu nào trái nhau;
  - các quyết định #11, #17 (chiều lệch có lợi cho baseline), #19, #21 (không chạy lại B3), #22, #23.
- **Có phương án đơn giản hơn không:** phương án B (một bảng chung) ngắn hơn, nhưng ô bảng dài và khó trỏ tới từng đe dọa.

### Vòng 3 — Phản biện

1. **"So sánh có công bằng với baseline không?"** Chương nêu bốn điểm đã biết chiều:
   - B3 thiếu kênh g, mà theo tác giả kênh này nâng tỷ lệ phát hiện lỗi nội dung từ 0,28 lên 0,59;
   - B4 lệch số công bố;
   - điểm dừng (ii) dùng ước lượng lạc quan của M1;
   - mười ô của #17 nghiêng về phía có lợi cho baseline.

   Chương không chạy lại B3 với kênh g (#21); đây là giới hạn còn lại. Câu cuối dòng 39 viết "có thể", vì hiệu của kênh g được đo trên dữ liệu của tác giả, không phải trên CodeTraceBench.
2. **"Đảm bảo PFA đứng được đến đâu?"** Dòng 47 và 60–63:
   - đảm bảo chỉ cho quần thể run được giữ;
   - là đảm bảo biên, không kiểm định được với 5 tập hiệu chỉnh cố định;
   - tập hiệu chỉnh của SWE-agent nhỏ, và có h = +∞ ở α = 0,05.
3. **"τ có ý nghĩa gì nếu không đáng tin?"** Dòng 22–28:
   - độ tin cậy chưa được đo trên τ; ở một bộ nhãn bước khác, người gán khớp thấp;
   - mỗi công trình đặt mốc lỗi theo cách riêng;
   - chưa so với nhãn kết cục run.
4. **Mâu thuẫn với chương khác:**
   - chương 06, dòng 51 viết B3 "chỉ dùng các kênh không cần log-prob", nhưng B3 cũng không dùng kênh g, vốn không cần log-prob. Câu này cần sửa ở Task 16;
   - không thấy mâu thuẫn nào khác.
5. **"Nghe xuôi tai nhưng chưa có bằng chứng":**
   - dòng 39 (B3 có thể yếu hơn) đã bàn ở điểm 1;
   - dòng 35 nêu một cách giải thích ở dạng "có thể", không kết luận.
6. **Từ khóa của C6:**
   - "lỗi đầu tiên" ở dòng 24 và 26 là thuật ngữ;
   - bản đầu có "cấu hình tốt nhất" ở điểm dừng (ii), đã đổi thành "mục tiêu tune của cấu hình được chọn";
   - không còn hit nào khác.

### Đã sửa

- Làm đủ ba bước cắt của plan:
  - mỗi đe dọa còn một câu, trỏ sang chương có chi tiết;
  - 9.5 gộp ba gạch đầu dòng thành một câu;
  - các ý về nhãn gộp vào một gạch đầu dòng.
- Thêm lại hai ý bị cắt mất:
  - lý do phép đối chiếu B4 không có tiêu chí đạt (chỗ trỏ 06:56);
  - baseline không có số tài nguyên (thiết kế P4 §11).
- Dòng 15: bản đầu viết "mọi lần sửa code sau code review" đều trước khi mở fold test. Bản sửa `render_report.py` xảy ra sau E1, nên câu đổi thành "các lần sửa sau code review của P2 và P4 … ; lần sửa duy nhất sau đó nêu ở mục 9.5".
- Dòng 39 thêm "gộp các corpus" cho khớp nguồn ("detection nội dung gộp").
- "cấu hình tốt nhất" đổi thành "mục tiêu tune của cấu hình được chọn".
- Vòng 2:
  - thêm LongRCA ở dòng 23;
  - thêm khác biệt định nghĩa lỗi và lý do chưa đối chiếu Traverse ở dòng 24–25 (#23).

### Giới hạn còn lại

- Chương dài hơn đích khoảng 450 từ. Ở Task 16 có thể cắt thêm, ví dụ gom các đe dọa đã đủ ở chương khác vào một câu trỏ chung.
- B3 thiếu kênh g là giới hạn của thực nghiệm, không sửa được trong bản v1 (#21).

### Việc cho chương khác

- 06 (Task 16): dòng 51 viết B3 "chỉ dùng các kênh không cần log-prob". Nên nói rõ B3 không dùng kênh content-grounding g, và cân nhắc thêm một dòng vào Bảng 4 nếu user xếp đây là sai lệch so với thiết kế B3.
- 10: kết luận phát biểu trong phạm vi các giới hạn của chương này (dòng 72).
- 01 (Task 13): phần đóng góp không gọi đảm bảo PFA là kết quả lý thuyết mới (V2 đã nêu ở 9.4).

### Ý kiến user (điền ở checkpoint C3 của chương sau, hoặc ở Task 16)
- 2026-10-24 (C3 của chương 01), nguyên văn: "duyệt".
- Ghi nhận: user duyệt plan chương 01 với phương án (a) cho cả D1–D6, không nhận xét gì về chương 09. Chương 09 giữ nguyên bản commit `371cbf2`. Câu hỏi có xếp việc B3 thiếu kênh g thành sai lệch (thêm một dòng vào Bảng 4) hay không chưa được trả lời; để lại cho Task 16, như lượt trình đã nói.

## Chương 01 — Mở đầu (2026-10-24)

- Plan: `plans/2026-10-23-arxiv-ch01-mo-dau.md`, duyệt 2026-10-24 (user trả lời "duyệt", tức phương án (a) cho cả D1–D6). Commit: xem `git log` của commit "docs(manuscript): chương 01 — Mở đầu".
- C4: D6(a), nên không đọc thêm. 14 claim viết trước khi viết chương (tổng 194); `check_numbers.py` lỗi 0 trước khi có chương, tức mỗi claim lọc ra đúng 1 hàng hoặc có nguyên văn trong tệp nguồn.
- `check_numbers.py`: lỗi 0 trên 19 tệp. Chương thuộc `STRICT`, nên mọi số từ 10 trở lên và mọi số thập phân đều đã ghim bằng claim; số nguyên dưới 10 kiểm tay ở vòng 1.
- Độ dài (`wc -w`): 1.548 từ (đích 1.400, +11%, trong mức ±20% của outline; ngưỡng dừng 1.960). Không cần cắt.

### Câu D so với phương án (a) đã duyệt

| Câu | Dòng | Bản trong chương |
|---|---|---|
| D1 | 45–46 | Đúng (a); thêm trích dẫn `[@rahman2026traverse, tr. 7, 11]` sau "Traverse" |
| D2 | 47–48 | (a), đổi một cụm theo glossary: "một xấp xỉ log tỷ số hợp lý" thành "một xấp xỉ của tỷ số log-likelihood (LLR)" |
| D3 | 49–50 | Đúng (a) |
| D4 | 43–50 | (a): ba ý |
| D5 | 54–70 | (a): RQ2, RQ1, RQ3, độ trễ phát hiện và độ trễ tính toán, dùng lại câu K1–K5 của chương 08. Thêm câu về B3 (dòng 59), cụm "tính trung bình qua các lần rút" (dòng 66) và câu trỏ sang giới hạn (dòng 70); xem mục "Đã sửa" |
| D6 | 7–8, 10–12 | (a): chỉ Failure as a Process, CodeTracer, Traverse |

### Vòng 1 — Đúng/sai, có bằng chứng

| Dòng | Ý trong chương | Căn cứ | Kết quả |
|---|---|---|---|
| 5–6 | Step là hành động kèm observation; kết cục chỉ biết khi run kết thúc | Chương 04, mục 4.1 | Khớp; dòng 6 là suy luận trực tiếp từ định nghĩa |
| 7–8 | Lỗi quyết định có trung vị ở step thực thi thứ 7; tác giả kết luận cần ngăn hoặc phát hiện sớm | Ghi chú 2607.09510, dòng 157 và 153 (tr. 5) | Khớp; ghi "theo tác giả". Số 7 dưới 10, script không kiểm, đã kiểm tay |
| 10–13 | CodeTracer, Traverse làm việc sau khi run kết thúc và dùng LLM; Traverse nêu online là hướng mở | Ghi chú 2604.11641, dòng 18, 38 (tr. 7, 11); ghi chú 2609.17930, dòng 30, 69 (tr. 9–11, 19); chương 03, dòng 10, 18, 36 | Khớp |
| 15–19 | Ba yêu cầu; quan hệ với QCD | Chương 02, mục 2.1; chương 04, mục 4.1, 4.5 | Ba yêu cầu là lựa chọn thiết kế, không phải khẳng định thực nghiệm |
| 23–30 | Định nghĩa bài toán: τ, F⁺, S, PFA theo trọng số task, endpoint chính, đảm bảo biên, bổ đề phân vị mẫu, phát lại | Chương 04, mục 4.1–4.5; chương 05, mục 5.4; chương 09, dòng 60–61 | Khớp. "Lần đầu vượt ngưỡng" là cách nói giản lược của phép so thứ tự từ điển (s_k, U) > (h, u_h) ở mục 4.3 |
| 32–39 | RQ1–RQ3, độ trễ tính toán, RQ4 | Phần B §7; chương 06, mục 6.7, 6.8 | Khớp |
| 45–46 | D1 | #23; chương 03, dòng 125–129; README ghi chú §6 | Khớp |
| 47–48 | D2 | Chương 05, mục 5.1, 5.2, 5.6; README ghi chú §6, điểm (b) | Khớp |
| 49–50 | D3 | Chương 06, mục 6.3, 6.4, 6.9; chương 07, mục 7.3, 7.7 | Khớp |
| 54–55 | Quy ước số; cỡ mẫu | Chương 07, dòng 3–5, 18 (claim) | Khớp |
| 57–59 | RQ2; B3 thiếu kênh g | E1 `test`, α = 0,1: Δ dương ở cả năm baseline; p Holm của B1, B2, B3 là 0,00005, 0,00020, 0,00984; của B0 và B4 là 0,08998 (claim). Chương 09, dòng 38–39 | Khớp |
| 61–63 | RQ1 | E1 `test`: p Holm của A1, A2, A3 là 0,05684, 0,05049, 0,05684 ở α = 0,05 và 1,00000 ở α = 0,1; A4 có claim | Khớp. A2 ở α = 0,05 sát ngưỡng (0,05049) nhưng không nhỏ hơn 0,05 |
| 65–66 | RQ3 | Chương 07, dòng 55–60; báo cáo P4, mục RQ3: số của cách (b) là trung bình ± độ lệch chuẩn qua 100 cặp (seed, lần rút). Ba trong bốn scaffold đích: Terminus2 0,319, mini-SWE-agent 0,146, OpenHands 0,012 ở α = 0,1 | Khớp |
| 68–69 | Độ trễ phát hiện; độ trễ tính toán | Chương 08, dòng 22–23 (K5, claim); E2 (claim); chương 08, dòng 72 | Khớp |
| 70 | Hai giới hạn | Chương 09, dòng 28, 53 | Khớp |
| 74–79 | Cấu trúc bài; chuyển sang chương 02 | Outline (mục 02–10, Phụ lục); chương 02, mục 2.1–2.3 | Khớp |
| — | Số nguyên dưới 10 | 4 scaffold, 5 baseline, 5 seed (chương 06, 07); step thứ 7 (Failure as a Process, tr. 5); phát hiện-trong-3 (chương 04, mục 4.4) | Khớp |
| — | Trích dẫn | 3 khóa, đều có trong `refs.bib` và `citations.md`; thêm "01" vào 3 dòng; cả 3 "chưa xác minh" (39 dòng) | Đúng |
| — | Số tự chạy hay minh họa | Số của bài lấy từ E1, E2, báo cáo P4 và Phần B; số của Failure as a Process ghi "theo tác giả". Không có số minh họa | Đúng |

### Vòng 2 — Thẩm định

- **Đủ yêu cầu của outline 01 và brief Task 13:**
  - năm mục;
  - `STRICT`, lỗi 0;
  - câu đóng góp theo (a) user đã chốt;
  - số của 1.4 đều có claim.
  - Brief viết rằng 1.4 chỉ nhắc lại số đã có ở chương 07, nhưng D5(a) đã duyệt dùng thêm hai số của mục 8.1 (0,014–0,020 và 15,0), lấy từ cùng E1 và báo cáo P4. Câu dẫn ở dòng 54 ghi nguồn là "chương 07 và mục 8.1".
- **Nhất quán với các quyết định:**
  - #21: không có số mới, không phân tích mới.
  - #23: D1 nêu Traverse và ba loại nhãn của các công trình online.
  - `novelty-scan.md` §5: không dùng claim nào trong năm claim không còn an toàn.
    - Không gọi LLM chỉ được nêu như lựa chọn thiết kế (dòng 17, 47), không nói là mới.
    - Không có câu "đầu tiên" nào về CUSUM hay conformal.
    - Chi phí ms chỉ là kết quả ở 1.4, không phải đóng góp (D2(a) không có số p95).
    - Không có câu "chưa ai xét chuyển scaffold".
  - Chương 08: câu K. Chương 09: dòng 38–39 (B3) và 60–61 (đảm bảo biên, bổ đề phân vị mẫu).
- **Có phương án đơn giản hơn không:** D5(b) ngắn hơn khoảng 150 từ, nhưng user đã chọn (a); độ dài vẫn dưới ngưỡng dừng.

### Vòng 3 — Phản biện

1. **"Đóng góp 1 chỉ là đặt bài toán trên một bộ dữ liệu có sẵn?"**
   - D1 nêu tổ hợp và điểm khác so với Traverse và các công trình online, trong phạm vi khảo sát.
   - Giới hạn đã nêu ở mục 9.2: độ tin cậy của τ chưa được đo, và τ chưa được đối chiếu với nhãn của Traverse.
2. **"Dòng 58 nói M1 có khác biệt có ý nghĩa với B3, nhưng B3 chạy thiếu kênh g?"** Bản đầu không nhắc điều này; đã thêm dòng 59, theo chương 09.
3. **"Không gọi LLM có phải điểm mới không?"** Chương không nói vậy. Dubey và Cho et al. cũng không gọi LLM (Bảng 11, chương 03); điểm khác được nêu là kênh artifact code (dòng 48).
4. **Mâu thuẫn với chương khác:**
   - Dòng 66 thêm "tính trung bình qua các lần rút". Chương 07, 08 chỉ viết "PFA nằm trong khoảng", nên đây là cách viết chính xác hơn, không mâu thuẫn.
   - Bản đầu của dòng 77 viết phụ lục có "định nghĩa đủ của các feature". Chương 05, dòng 23 có hứa điều này, nhưng outline phụ lục chưa liệt kê. Dòng 77 đổi theo mục đích phụ lục ghi trong outline (xem "Việc cho chương khác").
5. **Câu "nghe xuôi tai nhưng chưa có bằng chứng":**
   - Dòng 13 suy ra từ dòng 10–12 và chương 03, dòng 36: cả hai công trình đọc cả trajectory sau khi run kết thúc.
   - Dòng 17 ("đủ rẻ") là yêu cầu thiết kế; số đo nằm ở dòng 69.
6. **Grep C6:** 3 hit (dòng 24, 45, 46). Cả ba đều là thuật ngữ: "step `incorrect` đầu tiên" (τ) và "nhãn lỗi đầu tiên" (nhãn first error của Traverse), không phải claim về thứ tự công bố. Không còn hit nào khác.

### Đã sửa

- Dòng 29: thêm "là đảm bảo biên (mục 4.3)", cho khớp chương 04 và chương 09.
- Dòng 54: câu dẫn ghi nguồn là "chương 07 và mục 8.1" (vòng 2).
- Dòng 59: thêm câu B3 thiếu kênh content-grounding, theo chương 09, dòng 38–39 (vòng 3, câu 2).
- Dòng 66: thêm "tính trung bình qua các lần rút" (báo cáo P4: số của cách (b) là trung bình qua 100 cặp).
- Dòng 77: đổi nội dung phụ lục theo outline (vòng 3, câu 4).

### Giới hạn còn lại

- Ba citation của chương đều "chưa xác minh"; user tra trước khi nộp (CLAUDE.md §1).
- D2 dùng "tỷ số log-likelihood (LLR)" theo glossary, thay cho "log tỷ số hợp lý" trong bản (a). Nếu user muốn giữ chữ của (a), cần sửa cả glossary.
- Dòng 59 là câu thêm ngoài D5(a). User có thể bỏ ở checkpoint C3 của Task 14.

### Việc cho chương khác

- 09 (Task 16): dòng 33 viết "log tỷ số hợp lý"; glossary và chương 02, dòng 14 dùng "tỷ số log-likelihood (LLR)". Nên thống nhất theo glossary.
- 08 (Task 16): dòng 9 (K1) chưa nhắc B3 thiếu kênh g. Cân nhắc thêm một vế trỏ sang mục 9.2, như chương 01, dòng 59.
- Phụ lục (Task 15): chương 05, dòng 23 hứa "định nghĩa đủ từng feature nêu ở phụ lục"; dòng 49 hứa quy tắc tách step theo scaffold. Outline phụ lục chưa liệt kê hai nội dung này, nên plan phụ lục cần thêm. Khi đó có thể viết lại chương 01, dòng 77.
- 00 tóm tắt, 10 kết luận (Task 14): dùng cùng mẫu claim với chương 01 cho các số trùng; câu đóng góp lấy theo D1–D3 đã chốt.

### Ý kiến user (điền ở checkpoint C3 của chương sau, hoặc ở Task 16)
- 2026-10-24 (C3 của Task 14), nguyên văn: "duyệt".
- Ghi nhận: user duyệt plan chung của chương 10, tóm tắt 00 và khai báo 11 theo cách hiểu lượt trình đã nói trước, không nhận xét gì về chương 01. Chương 01 giữ nguyên bản commit `da88479`, gồm cả câu về B3 ở dòng 59 và cụm "tỷ số log-likelihood (LLR)" ở D2 (hai chỗ lượt trình đã nêu riêng).

## Chương 10 — Kết luận, tóm tắt 00 và khai báo 11 (2026-10-24)

- Plan: `plans/2026-10-24-arxiv-ch10-ket-luan-tom-tat-khai-bao.md`, duyệt 2026-10-24 (user trả lời "duyệt": (a) ở mọi câu có phương án; danh sách việc dùng AI ở F1 là đủ, không có công cụ AI khác; F2, F3 ghi "chờ user"). Commit: xem `git log` của commit "docs(manuscript): chương 10, tóm tắt 00 và khai báo 11".
- C4: 19 claim viết trước khi viết (9 cho 10, 10 cho 00). Ở C5, hai mẫu claim của 00 đổi theo câu đã rút gọn, rồi bỏ hai claim của A4 khi cắt tóm tắt (mục "Đã sửa"); còn 17, tổng 211.
- `check_numbers.py`: lỗi 0 trên 22 tệp. 00 và 10 thuộc `STRICT`, nên mọi số từ 10 trở lên và mọi số thập phân đều đã ghim; 11 có 1 số cần kiểm tay (dòng 20: 404).
- Độ dài (`wc -w`):
  - 00: 299 từ, không tính dòng từ khóa (giới hạn cứng 300). Bản Anh nháp (scratchpad, không commit) có 237 từ, hoặc 245 nếu tính "α = 0,1" là ba từ, và 1.606 ký tự, toàn ASCII; vừa EMSE (150–250 từ) và arXiv (1.920 ký tự), nhưng biên về số từ hẹp.
  - 10: 478 từ (đích 400, +19,5%; ngưỡng dừng 560).
  - 11: 417 từ (đích 300, +39%; ngưỡng dừng 420). Lý do: anchor IEEE buộc mỗi việc dùng AI phải kèm phần bài bị ảnh hưởng và mức độ dùng (G8), và mục Declarations của EMSE có bảy đầu mục.

### Câu T, L, F so với phương án đã duyệt

| Câu | Tệp, dòng | Bản trong bài |
|---|---|---|
| T1 | 00:3–12 | (a): một đoạn |
| T2 | 00:7–11 | (a) đã cắt một phần về (b) theo thứ tự cắt của plan: giữ hai số của M1 kèm CI, p Holm của B0 và B4, khoảng 0,072–0,097 và p95; bỏ Δ và p Holm của A4, kết quả A4 chỉ nói bằng lời |
| T3 | 00:12 | Đúng (a) |
| T4 | 00:14 | Đúng (a): 4 từ khóa |
| L1 | 10:7–8 | Đúng (a), kèm câu B3 |
| L2 | 10:14–15 | Nội dung (a); thêm "(PFA trung bình 0,072–0,097)"; câu "vì vậy…" tách thành dòng riêng |
| L3 | 10:22–27 | Đúng (a) |
| L4 | 10:5 | Đúng (a), nguyên văn |
| F1 | 11:3–15 | (a): mode `disclosure`, anchor `ieee` (bản ghi dưới) |
| F2, F3 | 11:28–34 | "[Chờ user.]" |
| F4 | 11:36–38 | (a): "[Chờ GVHD.]" |
| F5 | 11:40–42 | Đúng (a) |

### Mode `disclosure`, anchor `ieee` (F1)

- Đã đọc `references/disclosure_mode_protocol.md` (Inputs, Phase 1–2) và `references/policy_anchor_disclosure_protocol.md` (§2, §3.4) cùng mục `ieee` của `references/policy_anchor_table.md` trước khi soạn, theo hợp đồng dispatch của skill.
- **Phân loại (Phase 2), hợp của danh sách user xác nhận và lịch sử commit:**

| Loại | Trạng thái | Căn cứ |
|---|---|---|
| Research assistance | USED | Danh sách F1 (đọc và ghi chú tài liệu); `docs/2026-10-23-related-work-v2/` |
| Citation checking | USED | Đối chiếu claim với câu gốc và trang trong `citations.md` và ở review vòng 1; user vẫn tự tra |
| Drafting assistance | USED | Danh sách F1 (soạn bản thảo tiếng Việt) |
| Revision assistance | USED | Danh sách F1 (review); review 3 vòng, kiểm nhất quán |
| Editing assistance | USED | Đi kèm việc soạn: mỗi câu một dòng, thuật ngữ theo glossary |
| Analysis assistance | USED | Danh sách F1 (code `qcd/`, test, chạy và tổng hợp thực nghiệm) |
| Visual / artwork / media | USED | Lịch sử commit: `8441aa3` (Hình 1), `f91b4b6` (Hình 2), `2d8b805` (Hình 3, script); không dùng mô hình sinh ảnh |
| Peer review simulation | NOT USED tính tới 2026-10-24 | `academic-paper-reviewer` dùng ở Task 16; khi đó cập nhật 11 |
| Other / unclassified | NOT USED | User xác nhận không có công cụ AI khác |

- `external_use_inventory_confirmed`: KNOWN(none), theo câu trả lời "duyệt" ngày 2026-10-24 cho lượt trình đã nêu trước cách hiểu này.
- **Bảng G10:** không có `ai_used`, có loại USED, nên rơi vào dòng 4: render đầy đủ theo anchor.
- **Các trường của IEEE:**
  - dòng 1, tên hệ AI: 11:5. Bằng chứng: 141/141 commit có dòng "Co-Authored-By: Claude Opus 5.5". Model của các subagent không được ghi riêng, nên câu viết "chủ yếu là";
  - dòng 5–6 (cặp bắt buộc, G8): mỗi gạch đầu dòng ở 11:8–13 nêu phần bài bị ảnh hưởng kèm mức độ dùng;
  - dòng 16: code và hình gộp vào cùng một khai báo;
  - dòng 15 (ngoại lệ copyediting): không áp dụng, vì việc dùng AI ở đây là nội dung chính.
- **Câu ngoài anchor:** 11:15 (tác giả chịu trách nhiệm toàn bộ nội dung; công cụ AI không đứng tên tác giả) lấy theo chính sách arXiv và Springer (`venue-check.md` §2, §3); anchor IEEE không có trường này.
- **Vị trí** (bỏ khỏi tệp, ghi ở đây): Springer đặt ở Methods; IEEE đặt ở Acknowledgments ("acknowledgments section of any article submitted to an IEEE publication"); Elsevier đặt ở mục khai báo AI riêng. Bản v1 để ở chương 11; chốt ở Task 18 hoặc P7.

### Vòng 1 — Đúng/sai, có bằng chứng

| Tệp, dòng | Ý | Căn cứ | Kết quả |
|---|---|---|---|
| 10:3–4 | Bài toán, M1 | Chương 01, mục 1.2, 1.3; chương 05; claim "49 feature" | Khớp |
| 10:5 | L4: 0,276 và 0,072; không gọi LLM; báo động muộn | E1 (claim); chương 05, mục 5.1; K5 | Khớp |
| 10:7–8 | RQ2; B3 thiếu kênh g | E1 `test`, α = 0,1 (B1, B2, B3 có p Holm < 0,05; B0, B4 là 0,08998); chương 09, dòng 38–39 | Khớp |
| 10:10–12 | RQ1; A4 | E1 `test`: A1–A3 không có ý nghĩa ở cả hai mức (đã kiểm ở Task 13); A4 có claim | Khớp |
| 10:14–15 | RQ3 | Chương 07, dòng 55–60; chương 08, K4; báo cáo P4 (cách (b) là trung bình) | Khớp; phần "vì vậy" giới hạn trong bốn scaffold |
| 10:17–18 | Độ trễ | K5 (claim); E2 (claim); chương 08, mục 8.5 | Khớp |
| 10:20 | Ba giới hạn | Chương 09, dòng 22, 46, 52; chương 04, mục 4.1 | Khớp |
| 10:24–27 | Hướng tiếp theo | Design §1 (ngoài phạm vi); plan tổng thể P5; chương 09, dòng 28, 46, 53 | Khớp |
| 00:3–6 | Bối cảnh, bài toán, detector, thiết kế đánh giá | Chương 01, mục 1.1–1.3; chương 04, mục 4.5 | Khớp |
| 00:7–11 | Kết quả | Cùng claim với chương 01; chương 07, 08 | Khớp |
| 00:12 | T3(a) | Chương 03, Bảng 11 (dòng 111, 112, 115) và dòng 46; chương 09, dòng 28 | Khớp |
| 00:14 | Từ khóa | Glossary ("phát hiện thay đổi nhanh nhất", "split conformal") | Khớp |
| 11:5–15 | Khai báo AI | Bản ghi mode `disclosure` ở trên; chương 06, dòng 49–53 (B1 port, B3 qua adapter, B4 cài lại) | Khớp |
| 11:19–22 | Dữ liệu | Data card §1, dòng 20; báo cáo P0 (ngày 2026-10-20), dòng 8, 199, 232; #11 | Khớp; số 404 → báo cáo P0, dòng 232 |
| 11:26 | Ba phương án code | Design §9 | Khớp |
| — | Trích dẫn | Không có khóa mới; thêm "10" vào 3 dòng, "11" vào 2 dòng; tất cả "chưa xác minh" (39 dòng) | Đúng |
| — | Số tự chạy hay minh họa | Số lấy từ E1, E2 và báo cáo P4; không có số minh họa | Đúng |

### Vòng 2 — Thẩm định

- **Đủ yêu cầu của outline 00, 10, 11 và brief Task 14:**
  - ba tệp; `STRICT` lỗi 0;
  - giới hạn đã tra kèm ngày truy cập (plan, mục 1);
  - khai báo AI soạn bằng mode `disclosure`;
  - dữ liệu; code ghi "chờ GVHD"; tài trợ và xung đột lợi ích ghi "chờ user".
- **Nhất quán giữa 00, 01 và 10:** dùng chung mẫu claim và câu K. Câu B3 có ở 01 và 10 nhưng không có ở 00 (vòng 3, câu 2).
- **Nhất quán với quyết định:**
  - #11: nhãn Failure as a Process chỉ công bố số tổng hợp;
  - #21: không có số mới;
  - #23: 00, dòng 4 viết τ "do người gán của CodeTraceBench", không ngụ ý chỉ CodeTraceBench có loại nhãn này;
  - design §8, điểm 4 và 6.
- **Có phương án đơn giản hơn không:** để cắt 00, có thể bỏ hẳn câu về độ trễ tính toán (bước cắt 2 của plan). Chỉ cần cắt một phần T2 là đủ, nên câu này được giữ.

### Vòng 3 — Phản biện

1. **"Câu 'ngưỡng cần được hiệu chỉnh lại' có vượt dữ liệu không?"** Câu chỉ phát biểu trên bốn scaffold của CodeTraceBench (L2(a), user đã chọn). Mô hình của RQ3 được train trên ít dữ liệu hơn (mục 9.3), nhưng điều rút ra chỉ nói về ngưỡng, không nói về tỷ lệ phát hiện.
2. **"Tóm tắt nói M1 có khác biệt có ý nghĩa với ba baseline, nhưng không nhắc B3 thiếu kênh g."** Bị bỏ vì giới hạn 300 từ; câu này có ở 01, dòng 59 và 10, dòng 8. Nêu cho user ở checkpoint sau C7.
3. **"Tóm tắt không có caveat về phần chặn ±c của A4."** 00, dòng 9 chỉ so M1 với biến thể, không quy hiệu cho việc cộng dồn.
4. **"Khai báo AI có đủ không?"**
   - Mọi loại USED đều có phần bài bị ảnh hưởng và mức độ dùng.
   - Model của subagent không được ghi riêng, nên câu viết "chủ yếu là".
   - `academic-paper-reviewer` ở Task 16 sẽ thêm một loại USED; khi đó phải cập nhật 11.
5. **"Bản Anh của tóm tắt có viết tắt chưa định nghĩa không?"** Bản nháp đã viết đầy đủ LLM, PFA, gradient-boosted trees, cumulative sum. Ở P7, viết α, τ bằng TeX vì trường abstract của arXiv chỉ nhận ASCII.
6. **Grep C6:** 2 hit (00:4, 10:3), đều là thuật ngữ "step `incorrect` đầu tiên"; không còn hit nào khác.
7. **Câu "nghe xuôi tai nhưng chưa có bằng chứng":** 11:10 ("tác giả tự tra mọi trích dẫn trước khi nộp") là việc bắt buộc của design §8, điểm 1, chưa xảy ra. Task 20, bước 1 kiểm điều này trước khi đăng.

### Đã sửa

- 00: bản đầu dài 373 từ. Đã gọn câu chữ (lần một còn 335 từ), rồi cắt T2 một phần: bỏ Δ và hai p Holm của A4, cùng hai claim tương ứng; đổi hai mẫu claim theo câu đã gọn. Kết quả: 299 từ.
- 00: bản Anh nháp đầu có 263 từ, vượt 250; bản gọn có 237 từ. Bản Việt không phải đổi.
- 10: bản đầu dài 493 từ (+23%); gọn câu giới hạn và câu RQ3, còn 478 từ.
- 11:
  - bỏ comment HTML ghi vị trí khai báo (chuyển vào mục trên) và câu dư ở mục tác giả: từ 505 còn 412 từ;
  - dòng 8 sửa "viết code của … các baseline" thành "port hoặc cài lại các baseline, riêng B3 là adapter cho code gốc", theo chương 06, dòng 49–53;
  - dòng 9 sửa "mọi số trong bài" thành "mọi số liệu thực nghiệm", vì bài còn có số của pre-registration và số "theo tác giả" (vòng 1).

### Giới hạn còn lại

- 11 còn bốn chỗ chờ: tài trợ và xung đột lợi ích (chờ user); code và tác giả (chờ GVHD). Task 20 phải kiểm không còn chỗ "[Chờ" nào trước khi đăng.
- 00 không có câu về B3 (vòng 3, câu 2).
- Bản Anh nháp của 00 chỉ còn dư 5 từ so với giới hạn 250 của EMSE.

### Việc cho chương khác

- Task 16: sau khi chạy `academic-paper-reviewer`, thêm loại "Peer review simulation" vào 11, dòng 13.
- Task 18: chốt vị trí khai báo AI theo tạp chí; điền mục code và tác giả.
- P7 (bản Anh): tóm tắt tối đa 250 từ và 1.920 ký tự ASCII, định nghĩa đủ viết tắt; nếu GVHD chọn tạp chí khác EMSE thì kiểm lại giới hạn.

### Ý kiến user (checkpoint sau C7 của Task 14; điền tiếp ở C3 của task sau hoặc ở Task 16)
- 2026-10-24 (checkpoint sau C7 của Task 14), nguyên văn: "duyệt".
- Ghi nhận: giữ nguyên ba tệp như bản trình (lượt trình đã nói trước cách hiểu này). 00 giữ bản cắt T2 về phía (b), tức bỏ Δ và p Holm của A4, và không thêm câu về việc B3 thiếu kênh content-grounding. 10 giữ cụm "(PFA trung bình 0,072–0,097)" ở dòng 14. 11 giữ khai báo AI như bản trình, gồm cụm "chủ yếu là `Claude Opus 5.5`". User chưa gửi thông tin tài trợ và xung đột lợi ích, nên hai mục này vẫn là "[Chờ user.]"; mục code và đóng góp của tác giả vẫn chờ GVHD.
- 2026-10-24 (C3 của Task 15, plan phụ lục), nguyên văn: "duyệt theo đề xuất nhé".
- Ghi nhận: chọn (a) cho P1 (phụ lục chỉ chứa bảng gọn, trỏ tới phụ lục P4 cho các hàng còn lại; đóng gói quyết ở Task 19) và (a) cho P2 (đáp ứng đủ các lời hứa của chương 05–06 trong phụ lục). Không có nhận xét thêm về 00, 10, 11.

## Phụ lục (2026-10-24)

- Plan: `plans/2026-10-24-arxiv-phu-luc.md`, duyệt 2026-10-24 (user trả lời "duyệt theo đề xuất nhé": P1 (a), P2 (a)). Commit: C4 `d022cb5`; sửa nhãn cột `6deed54`; C9 xem `git log` của commit "docs(manuscript): phụ lục".
- C4: 15 bảng `pl-*.md` sinh từ E1; 4 test mới RED → GREEN; nhãn cột `detect_terr_f0` của plan sai nghĩa, đã sửa (ledger, ruling của Task 15).
- `check_numbers.py`: lỗi 0 trên 38 tệp; 6 claim mới (tổng 217). Phụ lục không thuộc `STRICT`; các số cần kiểm tay của phụ lục được đối chiếu ở vòng 1.
- Độ dài (lệnh đo của plan: bỏ các dòng bảng rồi `wc -w`): văn xuôi 2.796 từ (đích 2.000, +40%; ngưỡng dừng 2.800), trong đó 377 từ là 20 chú thích bảng; ba bảng viết tay A1–A3 có 1.502 từ (plan ước 1.500).
  - Bản đầu dài 4.441 từ. Đã áp bước cắt 1 (B.1 chỉ giữ phần Bảng 3 chưa có, bỏ B0) và bước cắt 2 (mỗi phân tích độ nhạy còn một hoặc hai câu); bước cắt 3 không áp dụng, vì Bảng A1 không có cột "Ghi chú". Phần còn lại là gọn câu chữ và bỏ chi tiết cài đặt đã có ở thiết kế P2 (giới hạn ký tự, công thức đếm của từng framework test).

### Vòng 1 — Đúng/sai, có bằng chứng

| Mục kiểm | Căn cứ | Kết quả |
|---|---|---|
| 18 chỗ thân bài hứa (grep "phụ lục") | 01:77 → D, E; 05:23 → A.2, Bảng A2; 05:41 → A.3; 05:49 → A.1, Bảng A1; 05:119 (phụ lục Phần B) → B.2, dòng 136; 06:35 → B.1; 06:67 → B.2, Bảng A3; 06:95 → C, Bảng A7; 06:105 → C, Bảng A6; 06:111 → C, Bảng A4, A5; 06:113 và 08:5 → E; 06:177 → F, Bảng A20 (thư viện, mục `dubey_*`, 11 run kèm commit); 07:34 → Bảng A8; 07:39 → Bảng A4; 07:75 → Bảng A12; 07:103 → D, dòng 195. 06:170 nói về phụ lục của báo cáo P4 | Đủ |
| Số cần kiểm tay của phụ lục | Data card §3 (dòng 26: 269/30.811, 0,87%, 91, 104, 0,21%); thiết kế P2 §2.1–§2.4, §4 (200, 20, 50, 10, 150, 0,9, 1,25, 1,5, 0,95, 100, 85/15, 0,1, 0,778); phụ lục Phần B (Bảng A3); Phần B §5 (913; E1 section `f1` có `n_runs` = 913); chương 07 dòng 36 (15 run F⁺); ghi chú đọc Dubey (32 chiều); Bảng A20 (11 run) | Khớp |
| Số có claim | E1: q1 = 24, q2 = 49 (`sens5b`); 632 run, 84 task (`faap`, `detect_terr`); sàn quan sát được: trung vị 5, trung bình 10,719, IQR 10,250 trên 488 run; báo cáo P4 dòng 77: 0,193 | Khớp |
| Định nghĩa feature so với code | Test `test_appendix_lists_every_feature_and_every_fragment_unsafe_ruff_code` pass (49 tên; 8 mã), và fail trên bản sao thiếu `a_revert` hay thừa `F403`. Đối chiếu các mục "sửa sau review" của thiết kế P2: `action_key` (`qcd/textops.py:286`) khớp; `error_signature` (`qcd/textops.py:261`) thay mỗi dãy chữ số bằng 0, đã sửa câu; `r_path_task` (`qcd/features.py:108–113`) khớp; `git log a18de8c..640e55b` trên bốn tệp feature và baseline rỗng | Khớp sau khi sửa |
| Định nghĩa baseline so với code | B1 (`qcd/baselines.py:18–46`): ba luật, observation lỗi, s_k; B2 (`:56–65`): p0, p1, chặn 0,95; B4 (`:68–110`): ký hiệu, w, s_k. Ký hiệu submit thiếu định nghĩa ở bản đầu, đã thêm | Khớp sau khi sửa |
| Nhãn của bảng sinh so với code | `detect_terr_f0` (`qcd/p4_eval.py:431`) là phát hiện theo τ′ trên F⁰, đã sửa nhãn; `f0_alarm` (`:244`) là báo động trên F⁰; F1 (`:255–265`) khớp dòng 170–172; hiệu EDD ghép cặp là a của M1 trừ a của baseline (`:249`), khớp dòng 190 | Khớp sau khi sửa |
| #11 (G3) | `pl-do-nhay-7.md` chỉ có hàng phương pháp × α ở phạm vi gộp; section `faap` của E1 không có cột định danh run, chỉ có 4 phạm vi; văn xuôi chỉ có số tổng hợp | Đạt |
| Trích dẫn | 7 khóa (`wang2025openhands`, `page1954`, `dubey2026`, `cho2026`, `zhao2026faap`, `clopper1934`, `ruff`), đều có trong `refs.bib` và `citations.md`, đều "chưa xác minh"; thêm "PL" và mục "Phụ lục" vào cột "Bài viết nói gì". Trang: Dubey tr. 4 (Table 1); Cho tr. 8 và tr. 36 (ghi chú đọc, dòng 38, 45) | Đúng |
| Overclaim | Không có câu so sánh phương pháp. "B4 gần với một bộ đếm step" ghi là tính chất của công thức (dòng 131); "giá trị âm nghĩa là M1 báo động sớm hơn" là định nghĩa của hiệu (dòng 190) | Không có |
| Số tự chạy hay minh họa | Số lấy từ E1, data card, thiết kế P2, Phần B và báo cáo P4; không có số minh họa | Đúng |

### Vòng 2 — Thẩm định

1. **Cách đơn giản hơn:** chỉ giữ bảng và trỏ sang thiết kế P2 cho mục A, B, tức P2 (b); user đã chọn (a). Văn xuôi dài hơn đích vì 20 chú thích bảng (377 từ) và danh sách định nghĩa chung của A.2, đều phục vụ các lời hứa của chương 05–06; phần độ nhạy đã ở mức một hoặc hai câu mỗi mục.
2. **§5 của CLAUDE.md:** tiêu chí xong đạt: test tên feature và mã ruff pass; mọi lời hứa có mục; `check_numbers` lỗi 0. Không điểm dừng nào kích hoạt: mọi bảng sinh được; không định nghĩa nào lệch code tới mức làm sai một câu của chương 05 hay 06; văn xuôi 2.796 < 2.800.
3. **Phương pháp luận:** không metric mới, không run mới. Sửa nhãn cột là sửa trình bày, chỉ đổi một dòng tiêu đề của `pl-do-nhay-7.md`, không đổi số. Quy tắc chọn phạm vi cố định trong plan, trước khi sinh bảng.
4. **Nhất quán với quyết định đã chốt:** #11 (chỉ số tổng hợp của Failure as a Process); #14, #15 (B1 theo bản gốc, khóa action của think, u_min theo scaffold, quy tắc màn hình Terminus2); #20 (run E1); #21.

### Vòng 3 — Phản biện

1. **"Định nghĩa trong phụ lục có đủ để cài lại không?"** Phụ lục tóm tắt; regex chính xác (mẫu lỗi editor, phân loại `t_fw` và `t_adhoc`, dạng dòng tổng kết của từng framework) chỉ có trong code và thiết kế P2. Nếu repo không công khai, người đọc không cài lại đúng từng ký tự; giới hạn này phụ thuộc quyết định khai báo code ở Task 18.
2. **Giả định chưa kiểm chứng:**
   - Ánh xạ `t_commit` ↔ t_lock và `t_surface` ↔ t_obs theo README của repo Failure as a Process, chưa đối chiếu nguyên văn; dòng 220 ghi rõ.
   - Quy tắc chọn kênh e+m của Dubey lấy từ code của tác giả, không từ bài; `citations.md` ghi rõ.
   - Edge case: ô "không xác định" (8 ô ở Bảng A11, 2 ô ở Bảng A19) và ô không có CI (ví dụ SWE-agent với B0 ở Bảng A11) được giải thích bằng quy tắc ở dòng 157–158 và dòng 191.
3. **Mâu thuẫn với chương khác:**
   - 05:41 gọi phép thử ruff là "probe", trong khi dòng "Probe" của glossary là bộ phân loại đọc trạng thái ẩn của LLM. Phụ lục dùng "phép thử", glossary thêm dòng "Ruff fragment probe"; Task 16 sửa 05:41 cho khớp.
   - 07:34 và 07:75 viết "bảng ở phụ lục"; Task 16 thay bằng Bảng A8, Bảng A12.
   - Bảng 3 (06:43) "Max qua kênh của CUSUM trên ESN" khớp B.1; 05:42 "12 feature" khớp 12 dấu †; 05:44 "7 framework test" khớp dòng 89.
4. **Chỗ "nghe xuôi tai":**
   - "e chỉ phụ thuộc scaffold và α" (dòng 165) suy từ định nghĩa, vì r và n chỉ phụ thuộc α và tập hiệu chỉnh; section `pfa_expected` của E1 không có chiều phương pháp.
   - "ví dụ với tên định nghĩa ở phần file không thấy" (dòng 95) là minh họa, khớp việc mã F821 (tên chưa định nghĩa) nằm trong danh sách (Phần B, dòng 247); không phải số đo.
5. **Grep C6:** 2 hit "đầu tiên" (dòng 27, 39), theo nghĩa thủ tục ("mẫu khớp đầu tiên", "chương trình chạy đầu tiên").

### Đã sửa

- Bản đầu 4.441 từ, còn 2.796 (xem trên).
- Khi cắt, ba chỗ mất độ chính xác đã được khôi phục: định nghĩa token của `r_path_task` (đưa vào ô của Bảng A2); danh sách mẫu lỗi thực thi và danh sách ký hiệu activity của B4; phạm vi "của các run được giữ" của số episode Terminus2.
- Chữ ký lỗi: "mỗi dãy chữ số thay bằng 0", theo code; sửa cả dòng glossary vừa thêm.
- Nhãn cột `detect_terr_f0` của Bảng A17 (commit `6deed54`).
- `citations.md`, dòng `page1954`: "(1987) Chương 02" sửa thành "(2) Chương 02", lỗi đánh số có từ trước.
- Glossary thêm 12 dòng: sàn quan sát được, tam phân vị, phép thử ruff trên đoạn code, chữ ký lỗi, trạng thái trừu tượng, ký hiệu activity, ESN, MLE, condensation, one-hot, dedent, embedding hash.

### Giới hạn còn lại

- Văn xuôi 2.796 từ, sát ngưỡng dừng 2.800.
- Phụ lục trỏ tới phụ lục của báo cáo P4 trong repo (P1 (a)); nếu repo không công khai, người đọc không xem được các hàng còn lại. Việc này quyết ở Task 18 (khai báo code) và Task 19 (đóng gói).
- Mẫu lỗi editor chỉ được tóm tắt; danh sách đủ ở thiết kế P2 §2.1 và trong code.

### Việc cho chương khác

- Task 16: thay "bảng ở phụ lục" và "nêu ở phụ lục" bằng số Bảng A cụ thể (07:34 → A8; 07:39 → A4; 07:75 → A12; 06:95 → A7; 06:105 → A6; 06:111 → A4, A5; 06:177 → A20); sửa "probe" ở 05:41 theo glossary; đánh số lại bảng thân bài (G6 của plan phụ lục).
- Task 17: user tra 7 citation, gồm các mục "Phụ lục" mới.
- Task 18, 19: trạng thái công khai của repo và cách đóng gói phụ lục báo cáo P4.

### Ý kiến user (thu ở Task 16, bước 4)
- 2026-10-24 (Task 16, bước 4, checkpoint 6 của design §7), nguyên văn: "duyệt".
- Ghi nhận: user duyệt bản Việt hoàn chỉnh như bản trình (commit `7336ced`), gồm phụ lục với Bảng A21 và bảng con chín ô; không nhận xét riêng về phụ lục. Không yêu cầu cắt độ dài (chương 10 650 từ, phụ lục 2.974 từ, thân bài khoảng 20.000 từ), nên giữ nguyên. Hai câu mới ở chương 11 (Claude soạn bản nháp pre-registration, tác giả chọn phương án và duyệt; bài chưa qua lượt kiểm độc lập của người cho code ngưỡng conformal và code metric) giữ như bản trình.

## Review độc lập (Task 16, 2026-10-24)

- Báo cáo: `docs/2026-10-24-arxiv-review/review.md`. Một subagent context sạch chạy `academic-paper-reviewer` ở mode `full`, với năm ghế (EIC, R1 phương pháp, R2 lĩnh vực, R3 góc nhìn vận hành, Devil's Advocate) chạy trong năm context riêng.
- Khuyến nghị: Major Revision, cả bốn ghế chấm điểm cùng chọn. 0 Critical, 12 Major, 58 Minor (tổng 70). Phần đối chiếu số của reviewer không thấy số nào lệch giữa các chương, phụ lục và báo cáo P4.
- Mọi ghế cùng họ model với công cụ đã soạn bản thảo (báo cáo, mục 2). Vì vậy bài vẫn cần GVHD đọc trước khi nộp tạp chí.
- Theo brief Task 16, bước 2: phát hiện chạm kết luận, hoặc cần phân tích hay run mới, phải dừng hỏi user. Global Constraints của plan v1 cũng cấm run mới, amendment 3 và metric mới trên fold test.

### Kiểm nhanh hai sự thật trước khi phân loại (chỉ đọc run đã có)

- F08: theo `results/p3-tune/20261021-223406_seed0/params.json` (`selected`, `configs`), M1 chọn c = 3 ở outer fold 0 và 3, c = ∞ ở outer fold 1, 2, 4, và δ = 0 ở cả 5 fold. Câu "A4 khác M1 cả ở phần chặn ±c" (07, 08, 10) vẫn đúng; chỉ cần ghi cụ thể là 2/5 outer fold.
- F01, câu hỏi 2 và 11 của reviewer: B3 được fit một lần trên run S của cả bốn scaffold trong các fold train (`qcd/p3.py:224`). Code ở commit `d756e2d` có tùy chọn kênh g (`episode_from_trace(..., grounding=False)`, `docs/2026-10-21-dubey-b3/notes.md` dòng 13), nhưng không gian tune của B3 trong thiết kế P2 §4.3 và phụ lục Phần B chỉ gồm e+m và e+m+x. Như vậy B3 thiếu kênh g là lựa chọn thiết kế đã chốt trước kết quả, không phải chỗ code lệch đăng ký.

### Phân loại

Ký hiệu cột "Xử lý":
- **Sửa:** sửa câu chữ, thuật ngữ, tính nhất quán hay tài liệu hóa, từ nguồn đã có; không đổi kết luận.
- **Q1:** cần phân tích, metric hoặc run mới, ngoài phạm vi plan v1; chờ user chọn phạm vi.
- **Q2:** đổi câu chữ của kết luận hoặc định vị đóng góp, dùng số đã có (phần lớn là các phân tích độ nhạy đã đăng ký, hiện chỉ có ở phụ lục); chờ user chọn cách đóng khung.
- **Q3:** câu hỏi còn treo từ Task 13 về kênh g của B3.
- **Task 17, 18, 19:** thuộc task sau, cần user hoặc GVHD.

| ID | Mức | Xử lý | Ghi chú |
|---|---|---|---|
| F01 | Major | Q2; Sửa; Q1 | Q2: câu RQ2 ở 00, 01, 07, 08, 10 nêu ưu thế gộp với B3 và B0 ở α = 0,1 đến từ mini-SWE-agent (Bảng A8, độ nhạy 3). Sửa: nêu B3 fit gộp bốn scaffold; thêm vế trỏ 9.2 ở 08:9. Q1: kiểm định phân tầng; fit lại B3 theo scaffold |
| F02 | Major | Q2 | Đưa số của `verified`, phần SWE (độ nhạy 3) và nhóm T > 49 (độ nhạy 5b) vào thân bài; sửa câu 01:50 về danh sách 7.7 |
| F03 | Major | Q2; Q1 | Q2: đảm bảo là biên theo hỗn hợp task của scaffold; PFA của M1 ở phần TB 0,169, phần SWE 0,023 (độ nhạy 3). Q1: theo scaffold × nhóm task, theo backbone; hiệu chỉnh theo nhóm |
| F04 | Major | Q2 | Câu RQ3 ở 00, 01, 08, 10 theo Bảng 8: vượt α ở Terminus2 và mini-SWE-agent, quá bảo thủ ở OpenHands, CI rộng ở SWE-agent; bỏ hoặc định nghĩa "quanh α". Gộp việc của Task 11 (số cách (a) ở 7.3) |
| F05 | Major | Q2; Q1 | Q2: định vị đóng góp, kết quả A1 và A1e, cụm "nhanh nhất" ở từ khóa. Q1: endpoint phạt độ trễ, precision |
| F06 | Major | Sửa; Task 18 | Sửa: định nghĩa P0–P4, E1, E2; thay "#n" bằng tên tài liệu; gọi đúng "pre-registration nội bộ, có mốc thời gian git". Task 18: công bố bản lưu trữ có DOI |
| F07 | Major | Sửa; Q1 | Sửa: 9.2 nêu metric nào nhạy với sai số của τ. Q1: dịch τ ±1, ±3; kiểm nội dung step τ |
| F08 | Minor | Sửa | Bảng cấu hình đã chọn (run tune P3) ở phụ lục; câu A4 ghi "2/5 outer fold" |
| F09 | Minor | Q2 | Caveat A4 trong tóm tắt (tóm tắt đang 299/300 từ) |
| F10 | Minor | Sửa | 5.2, 9.2: feature khoảng cách chặn ở 50 vẫn mang thông tin thời gian |
| F11 | Minor | Sửa | Viết lại đoạn 8.2 về mô tả task: A3 không có ý nghĩa không chứng minh được là không dùng; khoảng a/T đầu bằng 0 cũng đúng với B0 |
| F12 | Major | Q2 | 1.1 nêu các monitor online dùng đích kết cục run; 3.5 nêu láng giềng gần nhất (EarlyEval về miền, Monitoring Web Agents về thiết kế đánh giá); thêm việc đối chiếu người của k* |
| F13 | Minor | Sửa | Thu hẹp câu tính mới của kênh artifact code ở 01:48 theo README ghi chú §6(b) |
| F14 | Minor | Sửa | Thêm Schirmer et al. vào Bảng 11, hoặc nêu tiêu chí chọn |
| F15 | Major | Q2; Q1 | Q2: thêm "trung bình" ở 08:20, 10:14; nêu n tối thiểu. Q1: phân bố PFA theo từng lần hiệu chỉnh trên fold test |
| F16 | Minor | Sửa | Bảng luồng lọc từ data card |
| F17 | Minor | Sửa | Liệt kê 9 ô PFA điểm > α ở phụ lục (báo cáo P4) |
| F18 | Minor | Sửa | 6.3, 9.1: tune ở α = 0,1 với ngưỡng trong mẫu trên mọi run S |
| F19 | Minor | Sửa | Mô tả ngắn P0 |
| F20 | Minor | Sửa | Định nghĩa đủ các cột của Bảng A17; số run ghép theo scaffold |
| F21 | Minor | Sửa; Q1 | Sửa: bàn độ nhạy 6 ở 8.2, kèm việc chưa có đối chứng. Q1: τ giả |
| F22 | Major | Sửa; Q2; Q1 | Sửa: giới hạn ở 9.2; số run có τ = 1. Q2: có đưa giới hạn này lên tóm tắt không. Q1: biến thể train bằng nhãn kết cục run |
| F23 | Minor | Q2; Q1 | Q2: nói rõ PFA của cách (b) được đảm bảo theo cấu trúc. Q1: đối chứng cùng cỡ dữ liệu train |
| F24 | Minor | Sửa | 9.3: không so với monitor dùng LLM trên τ |
| F25 | Minor | Sửa | Thêm dòng RQ4 vào Bảng 4 |
| F26 | Minor | Sửa | Nêu giao thức tìm kiếm văn liệu; giải thích cách đếm 23 công trình |
| F27 | Major | Q2; Q1 | Q2: viết lại câu "Tuy vậy..." ở 8.2 (độ nhạy 5a chỉ nhìn vế F⁺). Q1: báo động trên run S theo tầng độ dài |
| F28 | Minor | Sửa; Q1 | Sửa: 9.2 bàn hai lựa chọn của endpoint bằng số đã có. Q1: endpoint thay thế |
| F29 | Minor | Q2; Q1 | Q2: câu A4 ở tóm tắt. Q1: PFA khớp nhau cho A1–A4 |
| F30 | Minor | Q2; Sửa | Ghi chú "có điều kiện theo fold và mô hình" ở tóm tắt (Q2) và 1.4 |
| F31 | Minor | Sửa | Thêm số của Bảng 9 vào 7.4 |
| F32 | Minor | Sửa | Gọi B4 là heuristic tỷ lệ chu trình theo mô tả của Cho et al. |
| F33 | Minor | Sửa | 6.5, 9.3: RQ3 đo chuyển mô hình và ngưỡng khi đã có adapter viết tay; thu hẹp 10:15 |
| F34 | Minor | Sửa; Q1 | Sửa: nêu phạm vi phép đo độ trễ. Q1: đo lại có tách ruff |
| F35 | Minor | Sửa; Task 17 | Phân biệt soạn và duyệt; thêm "Peer review simulation" vào 11 (việc của Task 14) |
| R01 | Major | Task 17 | User tra citation |
| R02 | Minor | Task 18 | Tiêu đề, chọn sau Q2 |
| R03 | Minor | Task 18, 20 | Các chỗ "[Chờ" |
| R04 | Minor | Task 18 | Licence của dữ liệu |
| R05 | Minor | Task 19 | Nhúng bảng khi dựng bản đăng |
| T01–T10 | Minor | Sửa | Thuật ngữ; T05 thêm khoảng 15 dòng glossary. T01 và T09 trùng việc của Task 13 và Task 15 |
| V01–V06 | Minor | Sửa | Văn phong |
| C01–C14 | Minor | Sửa | Nhất quán. C01 là việc đánh số lại bảng (G6). C09, C10, C14 nằm ở tóm tắt, sửa cùng Q2. C03, C04, C12 đối chiếu ghi chú đọc trước khi sửa |

Việc Task 16 nhận từ các chương trước mà báo cáo không nêu: thay "bảng ở phụ lục" bằng số Bảng A (Sửa); câu 06:51 về kênh của B3 (Sửa, cùng Q3); trỏ từ 3.2 sang 2.1, 2.2 (Sửa, tùy chọn).

### Trạng thái

- 2026-10-24: dừng ở bước 2, hỏi user Q1–Q3 trước khi sửa.
- 2026-10-24: user chọn (a) cho cả ba câu (AskUserQuestion): Q1 giữ phạm vi v1 (không run mới, không metric mới trên fold test, không amendment 3; các phân tích reviewer đề nghị ghi thành giới hạn ở chương 09 và hướng tiếp theo ở chương 10); Q2 giữ cấu trúc ba đóng góp, nêu rõ kết quả âm ở 1.3, tóm tắt và kết luận, đưa số đã đăng ký từ phụ lục lên thân bài, bỏ "nhanh nhất" khỏi từ khóa; Q3 không xếp kênh g của B3 thành sai lệch, giữ ở giới hạn 9.2.
- 2026-10-24: user duyệt bản Việt hoàn chỉnh sau các sửa (bước 4); ý kiến ghi ở mục "Ý kiến user" của phần phụ lục.

### Kết quả xử lý (bước 2)

Commit: `3567e0a` (code: bảng cấu hình đã chọn, chín ô PFA, escape dấu |) và commit "docs(manuscript): review độc lập toàn bài và các sửa đổi" (các chương, glossary, claim, citation). Sau các sửa: `check_numbers.py` lỗi 0 trên 39 tệp, 221 claim; grep C6 chỉ còn "đầu tiên" (thuật ngữ) và "chứng minh" theo nghĩa toán học (02:15) hay phủ định (08:42).

| ID | Kết quả | Chỗ sửa |
|---|---|---|
| F01 | Đã sửa phần mô tả; phần cần phân tích mới ghi thành giới hạn (Q1 (a)) | 7.1 (số theo scaffold của Bảng A8, hai mức α), 8.1, 1.4, 10, tóm tắt; 06 nêu B3 fit gộp bốn scaffold; 9.2 nêu nguyên nhân B3 thấp ở mini-SWE-agent chưa được tìm; 10 thêm vào hướng tiếp theo |
| F02 | Đã sửa | 7.1 (`verified`, SWE), 8.2 (nhóm T > 49), 7.7, 1.3, 1.4, 10; tóm tắt nêu ưu thế với B3 không có trên `verified` |
| F03 | Đã sửa phần mô tả; phần theo backbone, theo scaffold × nhóm task, hiệu chỉnh theo nhóm ghi thành giới hạn | 4.3, 7.1, 8.1, 9.3, 9.4 (kèm tiền lệ của CURA), 1.2, 1.4, 10, tóm tắt |
| F04 | Đã sửa | 7.3 (thêm số của SWE-agent và mini-SWE-agent ở α = 0,05, việc của Task 11), 8.1, 1.4, 10, tóm tắt; bỏ cụm "quanh α" |
| F05 | Đã sửa theo Q2 (a); metric mới không làm | 1.3 (kết quả âm ở đóng góp 2), 8.1 (M1 ở đầu dưới của phát hiện-trong-3), 8.3 (báo trước t_commit của M1, B0, B2, B4), 8.5 (đoạn hàm ý: không phân biệt được với B0; M1 báo sớm hơn B0 trên run cả hai cùng phát hiện; hành động sau báo động chưa được đánh giá); từ khóa bỏ "phát hiện thay đổi nhanh nhất" |
| F06 | Đã sửa phần câu chữ; công bố bản lưu trữ có DOI để Task 18 | 06 mở đầu (định nghĩa P0–P4, run E1, E2, ký hiệu #n), 6.9 ("pre-registration nội bộ"), 1.3 |
| F07 | Đã sửa phần câu chữ; dịch τ và kiểm nội dung step τ ghi thành giới hạn | 9.2 |
| F08 | Đã sửa | Bảng A21 mới (`pl-cau-hinh.md`); 5.3, 6.3, 7.2, 8.1, 9.2, 1.4, 10 ghi "ở hai outer fold" |
| F09 | Đã sửa | Tóm tắt bỏ câu A4 (để giữ 300 từ); 1.4, 7.2, 8.1, 10 giữ kèm caveat |
| F10 | Đã sửa | 5.2, 9.2 |
| F11 | Đã sửa | 8.2 |
| F12 | Đã sửa | 1.1 (EarlyEval, Fail-Fast, StopLoss), 3.2 (k* đối chiếu người trên 150 trajectory), Bảng 1, 3.5 (láng giềng gần nhất) |
| F13 | Đã sửa | 1.3, 3.5 |
| F14 | Đã sửa | Bảng 1 thêm Schirmer et al.; 16 công trình |
| F15 | Đã sửa phần câu chữ; phân bố theo từng lần hiệu chỉnh trên fold test ghi thành giới hạn | 7.3, 8.1, 9.4, 1.4, 10, tóm tắt ("trung bình") |
| F16 | Đã sửa | 6.1 (luồng lọc theo data card §4) |
| F17 | Đã sửa | Bảng A5 thêm bảng con chín ô (khớp báo cáo P4), 7.1 |
| F18 | Đã sửa | 6.3, 9.1 |
| F19 | Đã sửa | 6.9 |
| F20 | Đã sửa | Phụ lục E (số run ghép theo scaffold, định nghĩa hai cột về t_commit), 8.3 |
| F21 | Đã sửa phần bàn; τ giả ghi thành giới hạn | 8.2, 9.2, 10 |
| F22 | Đã sửa phần câu chữ; biến thể train bằng nhãn kết cục run ghi thành giới hạn (đã có trong hướng tiếp theo) | 9.2 (gồm số 35% của P0, kèm quần thể), 1.4, 10, tóm tắt |
| F23 | Đã sửa | 3.5, 6.5, 7.3, 8.1, 10 |
| F24 | Đã sửa | 9.3 |
| F25 | Đã sửa | Bảng 5 thêm dòng 11 (RQ4); 9.5 |
| F26 | Đã sửa | 3 (mở đầu): cách quét, cách đếm 23 công trình |
| F27 | Đã sửa phần câu chữ; báo động trên run S theo tầng độ dài ghi thành giới hạn | 8.2, 9.2, 10 |
| F28 | Đã sửa | 9.2 |
| F29 | Đã sửa phần câu chữ; PFA khớp nhau cho RQ1 ghi thành giới hạn | 7.2, 8.1, 9.2 |
| F30 | Đã sửa | Tóm tắt, 1.4 |
| F31 | Đã sửa | 7.4 |
| F32 | Đã sửa | Bảng 4, 6.3, phụ lục B.1, tóm tắt ("heuristic tỷ lệ chu trình") |
| F33 | Đã sửa | 6.5, 9.3, 10 |
| F34 | Đã sửa phần câu chữ; đo lại có tách ruff ghi thành giới hạn | 7.6, 9.3 |
| F35 | Đã sửa | 11 (Claude soạn, tác giả duyệt; lượt review độc lập; chưa có người kiểm độc lập code ngưỡng và metric) |
| R01 | Để Task 17 | User tra citation |
| R02 | Để Task 18 | Tiêu đề, sau khi chốt cách đóng khung |
| R03 | Để Task 18, Task 20 | Các chỗ "[Chờ" |
| R04 | Để Task 18 | Licence của dữ liệu |
| R05 | Để Task 19 | Nhúng bảng khi dựng bản đăng |
| T01 | Đã sửa | 9.2 |
| T02 | Đã sửa | Glossary ("độ trễ phát hiện", "độ trễ tính toán"); 4.4, 6.8, 7.6 và mở đầu chương 07 |
| T03 | Đã sửa | Chương 03 (29 chỗ "bước" thành "step", giữ "bước suy luận", "bước tự sửa" của Kim et al.), 8.3, 9.2 |
| T04 | Đã sửa | Glossary ("nhãn theo step"); 1.3, 3.1, 3.5, 9.2 |
| T05 | Đã sửa | Glossary thêm 18 dòng |
| T06 | Đã sửa | 2.1 (ARL₀), 4.4 (IQR), 5.1 (GBDT), Bảng 4 (ESN, FSM) |
| T07 | Đã sửa | Glossary (Lead time ghi tên trường t_commit); 3.1 ("điểm không cứu được") |
| T08 | Đã sửa | 3.1, 3.3 |
| T09 | Đã sửa | 5.2 ("phép thử"), 8.4 ("prefix") |
| T10 | Đã sửa | 5.3 |
| V01 | Đã sửa | 3.1 |
| V02 | Đã sửa | 4 (mở đầu), 6.3, phụ lục B.1, 11 |
| V03 | Đã sửa | Bảng 5 |
| V04 | Đã sửa | Tóm tắt |
| V05 | Đã sửa một phần | 4.5 ("Chương 05" thay "Mục 5"); giữ cách gọi "chương 0X" theo tên tệp ở mọi chỗ khác |
| V06 | Đã sửa | 2.3, 6.1, 9.2 |
| C01 | Đã sửa | Đánh số lại bảng thân bài theo thứ tự đọc: Bảng 11 cũ thành Bảng 1, Bảng 1–10 cũ thành Bảng 2–11, Bảng 12 giữ nguyên; `citations.md` theo số mới |
| C02 | Đã sửa | 5 (mở đầu) trỏ Bảng A20 |
| C03 | Giữ nguyên vì ghi chú con có câu gốc "0.006 ms/step" (tr. 8); dòng tóm tắt "mỗi trace" của README lệch | — |
| C04 | Đã sửa | 8.3 gọi tên hai mốc của Executable Prefix Values (step quyết định, điểm không quay lại) |
| C05 | Đã sửa | 6.10 |
| C06 | Đã sửa | Phụ lục B.1 thêm k ≥ w |
| C07 | Đã sửa | `bang-dinh-vi.md` (Bảng A12) escape dấu \|; test mới |
| C08 | Đã sửa | 6.6 nêu đúng các độ nhạy được bàn (3, 5, 6, 7, 8, 9) |
| C09 | Đã sửa | 1.4, 8.1, 10 |
| C10 | Đã sửa | Tóm tắt ("phạm vi gộp") |
| C11 | Đã sửa | Phụ lục E bỏ tên "cờ A20" |
| C12 | Đã sửa phần lệch thật; giữ nguyên miền của PrefixGuard vì ghi chú con có SkillsBench (coding) ở v1 tr. 6 | 3.1 (Traverse), 3.2 (CURA, Doomed, StopLoss), 3.3 (Dubey) |
| C13 | Đã sửa | Phụ lục F: hai run `p3-b3-timing` đo thời gian và bộ nhớ của B3 ở P3 để lập kế hoạch tính toán; thân bài không dẫn số nào từ chúng |
| C14 | Đã sửa | Tóm tắt ("khi phát lại"), 8.1 ("trung bình") |

Việc Task 16 nhận từ các chương trước: thay "bảng ở phụ lục", "nêu ở phụ lục" bằng số Bảng A hoặc mục phụ lục (5.1, 5.2, 5.7, 6.3, 6.5, 6.6, 6.10, 7.1, 7.5); trỏ từ 3.2 sang 2.1, 2.2; câu 06:51 về kênh của B3 (Q3 (a)); "Peer review simulation" ở 11.

### Độ dài sau khi sửa (văn xuôi, `wc -w`, không tính dòng bảng)

| Tệp | Trước | Sau |
|---|---|---|
| 00 | 299 (không tính tiêu đề, từ khóa) | 298 |
| 01 | 1.548 | 1.806 |
| 03 | 2.543 | 2.925 |
| 06 | 2.363 | 2.790 |
| 07 | 1.915 | 2.555 |
| 08 | 1.258 | 1.755 |
| 09 | 1.648 | 2.310 |
| 10 | 478 | 650 |
| Phụ lục | 2.796 | 2.974 |

Các chương 02, 04, 05, 11 tăng dưới 100 từ. Phần tăng chủ yếu là số đã đăng ký đưa lên thân bài và các giới hạn mới. Chương 10 vượt ngưỡng dừng 560 của plan Task 14, phụ lục vượt ngưỡng 2.800 của plan Task 15; cả hai do sửa theo review, nêu ở checkpoint bước 4.

## Kiểm trích dẫn (Task 17, 2026-10-24)

- **Báo cáo:**
  - `docs/2026-10-24-arxiv-review/citation-check.md`, commit `ca9f83a`;
  - bốn báo cáo nhóm trong `citation-check/`.
- **Kết quả kiểm:**
  - 39 khóa khớp đủ ba phía: bài, `refs.bib`, `citations.md`.
  - Không tài liệu nào không tồn tại, bị rút hay có đính chính.
  - 180 vị trí trích: 166 ủng hộ, 13 một phần, 1 lệch trang.
  - Phát hiện theo mức: 4 Nặng, 44 Vừa, 70 Nhẹ.
  - Claude tìm thêm 3 tên chưa có trích dẫn.
- **Bước 2 sửa:**
  - 39 chỗ trong 02, 03, 04, 05, 06, 08, 09, 11 và phụ lục;
  - `refs.bib`: thêm `primaryclass` cho 24 mục, cập nhật bản đã đăng hoặc trang của 7 mục, thêm 3 mục mới;
  - `citations.md`: 32 dòng sửa hoặc bổ sung, 3 dòng mới.

### Vòng 1 — Đúng/sai, có bằng chứng

1. **Bốn phát hiện Nặng.** Claude tự đối chiếu cả bốn với bản HTML trên arXiv của tài liệu, không chỉ dựa vào báo cáo nhóm.
   - **03:54, E-valuator:**
     - Abstract viết "remains valid at every step of an agent’s trajectory".
     - Bản HTML v2 viết rằng Ville cho ngưỡng không cần dữ liệu hiệu chỉnh "when (M_t) is an exact e-process".
     - Ghi chú đọc dòng 87 (tr. 7): "when the density ratios are estimated, false alarm rate control may not hold".
     - Câu mới nói đảm bảo phủ mọi step, và giải thích vì sao ngưỡng Ville chỉ dùng ở baseline.
   - **03:93, 03:96, Dubey:**
     - §5.1 (HTML v1) viết "imported with no change to the monitors … AUROC 0.745 … detects only 0.048", rồi mới đến câu trích "Ranking transfers…".
     - Kết quả chuyển model (AUROC 0,527) nằm ở đoạn "Two structural findings" và ở giới hạn (1), tr. 12.
     - Câu mới tách hai kết quả. Câu kết của 3.3 nay nói ở thiết lập chéo framework, EarlyEval và Dubey đều không hiệu chỉnh lại.
   - **03:108, AgentForesight:** ghi chú đọc dòng 94 và 129 có câu "1.03 s/call on a single H200" (Table 7, tr. 24). Câu mới thêm AgentForesight, kèm số đo trên GPU.
2. **Các câu mới đưa vào bản thảo hoặc `citations.md`,** đối chiếu với ghi chú đọc hoặc bản HTML trên arXiv:

   | Tài liệu | Câu | Nơi đối chiếu |
   |---|---|---|
   | Failure as a Process | t_lock "empirically unrecoverable" | Ghi chú dòng 57 |
   | Fail-Fast | "evaluation-fold predictions" | Ghi chú dòng 68 |
   | Fail-Fast | "persistent pin of the latest patch-producing step" | Ghi chú dòng 42 |
   | Traverse | "first mistake but not every step" | Ghi chú dòng 110 |
   | AgentStop | SimpleQA, FRAMES | Ghi chú dòng 25 |
   | AgentForesight | AutoGen, MetaGPT, Smolagents | Ghi chú dòng 24 |
   | Angelopoulos và Bates | "with any one fixed calibration set …" | Bản HTML v6 |
   | CURA | "replayed on the calibration successes" (Table 12), "totals reproduce Table 12" (Table 18) | Bản HTML v1 |
   | StopLoss | "truncates each action (reasoning plus commands) to 700 characters" | Bản HTML v1 |
   | PrefixGuard | "covering 17 distinct agent implementations" | Ghi chú dòng 37 |

3. **Failure as a Process.**
   - Repo nhãn trả 404 ngày 2026-10-24, ở cả API lẫn web.
   - README ở commit `ea0a3af` trong bản lưu cục bộ, dòng 34, ghi nguyên văn "`t_commit` = $t_{lock}$ (failure lock-in) · `t_surface` = $t_{obs}$ (first observable)". Vì vậy PL:220 bỏ cụm "chưa đối chiếu nguyên văn", còn 08:58 ghi rõ phép ánh xạ là của README.
   - Ngày 2026-10-20 trong câu licence ở chương 11 theo báo cáo P0, dòng 199: GitHub API trả `license: null`.
4. **Ba trích dẫn mới.**
   - **Metadata:** lấy từ BibTeX của proceedings.iclr.cc, Crossref (DOI 10.52202/079017-1601 phân giải được) và API arXiv. Ba DOI 10.48550 đều phân giải được.
   - **Cách dùng:** chỉ trích tên. Bài viết không mô tả nội dung của chúng.
5. **Không có số mới từ `results/`.** `check_numbers.py` báo lỗi 0 trên 39 tệp, 221 claim; citation chưa xác minh tăng từ 39 lên 42. Các số mới trong 03 đều là số của tài liệu, kèm khóa:
   - 0,527 và 1,03 s;
   - 17 agent;
   - phép phát lại trên tập hiệu chỉnh của CURA.

### Vòng 2 — Thẩm định

1. **Không sửa nào đụng tới kết luận hay số của bài.** Bốn phát hiện Nặng chỉ là câu mô tả công trình liên quan.
   - Câu định vị RQ3 (03:97) vẫn đúng: không công trình nào trong phạm vi khảo sát chuyển chéo scaffold chỉ bằng hiệu chỉnh lại ngưỡng.
   - Câu mới về Dubey còn cho thấy một tiền lệ cùng chiều với RQ3 (a): khi monitor giữ nguyên, thứ hạng chuyển được nhưng điểm vận hành thì không. Bài không thêm câu diễn giải nào từ điểm này.
2. **Câu mới ở 03:107 định nghĩa cột "Online hay offline" theo thiết kế của phương pháp.** Có câu này thì Doomed được ghi "Online", nhất quán với các dòng khác của Bảng 1.
3. **Ba trích dẫn mới:** việc thêm có thể đảo ngược. Báo cáo §7 để user quyết ở bước 3.
4. **Locator theo bản khác với bản ghi trong `refs.bib`:**
   - `lei2018` chuyển sang số mục.
   - `angelopoulos2023`, `fan2026agentprocessbench`, `volkhonskiy2017` ghi rõ trang hoặc số mục theo bản nào, trong note hoặc comment của `refs.bib` và trong `citations.md`.
   - `volkhonskiy2017` giữ "tr.": PDF trên PMLR tự đánh số 1–22 như bản arXiv.

### Vòng 3 — Phản biện

1. **Hội đồng có thể hỏi vì sao bản trước mô tả sai bốn chỗ.**
   - Ba chỗ do ghép hai câu của nguồn thành một ý: Dubey tr. 5, E-valuator tr. 1 và tr. 5.
   - Một chỗ do `citations.md` ghi sai rằng ghi chú đọc không có câu gốc (AgentForesight).
   - Lượt kiểm này bắt được cả bốn, và mọi câu sửa đều có câu gốc kèm trang. Cột "Bài viết nói gì" nay ghi cả những ô phủ định của Bảng 1, để user tra ở bước 3.
2. **Giả định chưa kiểm:**
   - Trang ACM của AgentProcessBench (dl.acm.org trả 403).
   - Cách đánh số mục của bản Foundations and Trends (Angelopoulos và Bates).
   - Trang bản in của Lei et al. (tandfonline trả 403).
   - JSTOR của Holm (1979).

   Cả bốn đều ghi trong `refs.bib` hoặc `citations.md` và để user tra.
3. **Mâu thuẫn giữa các chương:**
   - Không chương nào khác dựa vào ý "Dubey fit lại readout" hay "E-valuator không anytime-valid". Đã grep "chéo scaffold", "readout", "anytime".
   - Câu về thời gian tính chỉ có ở 03:108.
4. **Câu "nghe xuôi nhưng chưa có bằng chứng":**
   - "Nhiều khả năng gồm cả fit lại readout" (03:94) là suy luận, nay ghi rõ là suy luận ở cả bản thảo lẫn `citations.md`.
   - Câu ở 06:56 nói tác giả yêu cầu "run khỏe riêng cho từng deployment". Câu gốc: "need a healthy null per deployment" (tr. 11) và "The healthy null must be collected under the exact serving distribution" (tr. 12). Bài không đặt cách dịch mới cho "serving distribution".

### Đã sửa

Kết quả từng phát hiện ở mục "Kết quả xử lý (bước 2)" của báo cáo `citation-check.md`.

### Giới hạn còn lại

Để user quyết ở bước 3:
- danh sách tác giả `li2026codetracer`: 16 hay 17 người;
- URL JSTOR của `holm1979`;
- cách tách họ của `cho2026` và `wang2025openhands`;
- ba trích dẫn mới.

Đề xuất Nhẹ không làm ở bước này:
- 02:22, ghi rằng abstract của Neural CUSUM nêu bảo đảm cho cả ARL và EDD;
- trích Holm ở 01:56, vì chương 01 là tệp STRICT và 06:131 đã trích;
- `address` cho `vovk2005`; `isbn` cho hai mục ACM.

### Việc cho chương khác

- **Task 18:**
  - khai báo dataset `nebius/SWE-agent-trajectories` ở chương 11;
  - trích dataset CodeTraceBench trong danh mục tài liệu, nếu tạp chí đòi.
- **Task 19:**
  - trường `note` viết tiếng Việt trong `refs.bib`;
  - cách style của `sn-jnl` in `eprint`;
  - mục riêng cho PrefixGuard v1.

### Ý kiến user (thu ở Task 17, bước 3)

## Amendment 3 (2026-10-26)

Plan `plans/2026-10-26-amendment-3.md`; báo cáo số liệu `docs/2026-10-26-amendment-3/report.md` (commit `4ef4604`).

### Ý kiến user (thu ở plan amendment 3, D3)

Câu trả lời nguyên văn qua AskUserQuestion ngày 2026-10-26:

- "Bài nên được định vị theo hướng nào sau khi có kết quả X3 và X5?" → "A — giữ bài toán phát hiện τ".
- "Với X2, A_ngắn = 0,330 (dưới 0,5) nhưng amendment không khai báo cách đọc cho trường hợp này. Xử lý thế nào?" → "Viết amendment 4".
- "Nếu thêm câu đề xuất, tóm tắt sẽ thành 329 từ, vượt giới hạn 300. Xử lý thế nào?" → "Cắt chỗ khác (Recommended)".
- "Bạn có duyệt báo cáo số liệu và các điểm mặc định nêu ở trên (đánh số bảng, Bảng A21, vị trí danh sách ô bất lợi, bảng X1 theo scaffold) không?" → "Duyệt".

### Review 3 vòng (Task 9)

Phạm vi: các mục đã sửa theo báo cáo amendment 3 mục 9.2, phương án A, cùng các điểm của #25. Bản sửa chưa qua review độc lập (bước 4) và chưa được user duyệt (⏸ D4).

**Đã sửa:**

- tóm tắt;
- chương 01: mục 1.3 (đóng góp 3), 1.4, 1.5;
- chương 03: gạch cuối mục 3.5;
- chương 06: mục 6.6, 6.9;
- chương 07: dòng mở đầu và mục 7.8 (mới);
- chương 08: mục 8.2, 8.3, 8.4 (đánh số bảng);
- chương 09: mục 9.2, 9.5;
- chương 10;
- phụ lục: dòng 3, 4, mục F, mục G mới;
- `claims.md`; `citations.md` (Bảng 12 của chương 08 thành Bảng 13);
- `make_tables.py`; `tests/test_manuscript.py`;
- `docs/2026-10-22-arxiv-prep/design.md` §5.2.

#### Vòng 1 — Đúng/sai, có bằng chứng

| Mục | Kết quả | Bằng chứng |
|---|---|---|
| Kiểm số | `lỗi: 0`; citation chưa xác minh: 42, không đổi; run nguồn: 14; claim: 259 (thêm 38). | `python -I -X utf8 manuscript/scripts/check_numbers.py`. Mọi giá trị kèm CI ở các mục đã sửa khớp một bộ (giá trị, lo, hi) của E3 hoặc E1. |
| Claim | Số mới ở tóm tắt, mục 1.4 và chương 10 (0,013 [−0,008; 0,033]) ghim vào hàng `x5`, `delta_detect`, `ref=M1out`, α = 0,1 của E3. Thêm claim cho các số chính của mục 7.8, 8.2, 9.2. | Lần chạy đầu báo 9 lỗi "phải có claim", vì mẫu claim chứa "ở α = 0,1" mà `check_numbers.py` xóa cụm α trước khi so. Đã bỏ cụm α khỏi mẫu. Claim của 0,235 (mục 7.8) bị claim kề bên dùng mất chữ "và"; đã đổi mẫu thành "{mean}; D của M1-out". |
| Số yếu trên dòng đã sửa | Khớp hết. | Xem danh sách dưới bảng. |
| Sự kiện, kiểm lại trên E3 | Khớp. | Xem danh sách dưới bảng. |
| Bảng sinh lại | Khớp. | `python -I -X utf8 manuscript/scripts/make_tables.py`. `git diff --stat manuscript/tables` có `bang-x.md` (tiêu đề Bảng 13 thành Bảng 12), `pl-cau-hinh.md` (thêm 5 hàng M1-out, nguồn thêm run T1) và tệp mới `pl-x-thuan-chieu.md`. |
| Test | 306 passed, 0 failed. | `.superpowers/sdd/2026-10-26-amendment-3/pytest-t9.txt`. Xem chi tiết dưới bảng. |
| Trích dẫn | Không thêm khóa. Khóa `esfandyaridoulabi2026disentangling` giữ nguyên ở mục 8.2 và 9.2. | `check_numbers.py`: 0 lỗi khóa trích dẫn. |
| Overclaim | Không có câu nào nói M1 thắng hay tốt hơn. Mọi câu kết luận về X là câu cách đọc của amendment 3, hoặc cách đọc G1 kèm nhãn "đăng ký sau khi đã thấy số". | Grep các dòng thêm vào: không có "tốt hơn", "vượt trội", "thắng", "ưu thế", "chứng minh". Câu "Ưu thế gộp" cũ của tóm tắt đổi thành "Chênh lệch gộp". |
| Số tự chạy hay minh họa | Mọi số lấy từ E1, E3, T1. Không có số minh họa. | — |

Số yếu trên dòng đã sửa, đối chiếu tay:

- 0,000 và 0,121: Δ_tầng của B0 ở α = 0,1 (E3, `x1`).
- 16 = 4 scaffold × 2 tầng × 2 mức α.
- 65 và 82: hàng `median_T`, tầng cao.
- 493 và 194: `n_pairs_within` và `n_pairs_short`.
- 352 và 839: `n_kept` và `n_fixed` của E3, khớp amendment 3.
- 0,018–0,022 và 0,014–0,018: min–max của `delta_detect_d*` ở hai mức α.
- 0,235: `f0_alarm` của M1-out.
- 10: cửa sổ lùi 10 step (F4.2).
- 13, 14, 15: số dòng của Bảng 5.
- 14 run nguồn: số dòng của `pl-moi-truong.md`.
- 0,5: ngưỡng của F3.8 và G1.
- 0,210, 0,260, 50 và 95 thuộc câu cũ, không đổi.

Sự kiện kiểm lại bằng script đọc `table.csv` của E3:

- 6/16 ô theo scaffold có Δ_tầng của M1 không lớn hơn của B0: một ô hòa ở Terminus2, một ô OpenHands, bốn ô SWE-agent.
- CI của D chứa 0 ở cả 15 ô.
- Hiệu tại τ giả trên S có cận dưới lớn hơn 0 ở cả 15 ô.
- A_ngắn lớn nhất là 0,466, của B1.
- Commit `4c7adb3` là commit chốt amendment 3, lúc 10:37:51 ngày 2026-10-26.

Test:

- Hai test mới thất bại trước khi sửa code:
  - `test_x_favourable_list_is_the_list_of_the_amendment_3_report`: `AttributeError: ... no attribute 'x_favourable'`;
  - phần M1-out của `test_config_table_reads_the_configuration_selected_at_each_outer_fold`: `KeyError: ('M1-out, outer 0', 'c')`.
- Danh sách ở phụ lục G có 75 dòng, trùng từng dòng với báo cáo amendment 3, mục 8.

Số từ (đếm bằng `wc -w`, trước → sau):

| Mục | Ngân sách | Trước → sau |
|---|---|---|
| Tóm tắt (dòng 3–13 sau khi sửa) | ≤ 300 | 298 → 299 |
| 1.3 | không ghi | 338 → 365 |
| 1.4 | ≤ 60 | 542 → 583 (+41; hai câu mới 66 từ, thay một vế 27 từ) |
| 1.5 | không ghi | 119 → 126 |
| 3.5 | không ghi | 1.038 → 1.086 |
| 6.6 | ≤ 120 | 401 → 524 (đoạn mới 125 từ, gồm 5 dấu gạch đầu dòng) |
| 6.9 | 1 dòng | 783 → 1.000 (3 dòng Bảng 5, 2 gạch mốc thời gian, sửa 1 câu) |
| 7 (mở đầu) | — | 74 → 90 |
| 7.8 | ≤ 700 | 0 → 765 |
| 8.2 | ≤ +200 | 487 → 698 (+211) |
| 8.3 | ≤ 60 | 260 → 321 (+61) |
| 9.2 | ≤ +150 | 1.015 → 1.195 (+180) |
| 9.5 | 1 câu | 134 → 182 (+48, vẫn một câu) |
| 10 | ≤ 60 | 637 → 690 (+53) |
| Phụ lục | — | mở đầu 134 → 148; F 131 → 137; G mới 401 |

#### Vòng 2 — Thẩm định cách làm

- **Nhất quán với quyết định:**
  - #24: mọi kết quả X mang nhãn "khám phá, đăng ký sau khi mở fold test"; X5 chỉ mô tả; không có kiểm định.
  - #25, phương án A:
    - giữ đóng góp 1–2 của mục 1.3;
    - X3 và X5 vào mục 9.2 như giới hạn, bằng câu cách đọc F4.6 và F6.7.
  - #25, amendment 4:
    - G1 dùng ở mục 7.8 và 8.2, kèm nhãn "đăng ký sau khi đã thấy số";
    - mục 6.9 và 9.5 có dòng amendment 4.
  - #25, tóm tắt: 299 từ.
  - #25, bốn điểm mặc định đã làm: đánh số bảng, Bảng A21, danh sách ô ở mục 7.8 và phụ lục G, bảng X1 theo scaffold trong Bảng A22.
  - Amendment 3, "Tính chất": kết quả báo ở mục riêng (7.8), tách khỏi kết quả theo đăng ký.
- **Mục 7.8 tách khỏi kết quả theo đăng ký:**
  - tiêu đề riêng;
  - câu mở đầu chương 07 nói mục 7.8 báo riêng phân tích khám phá;
  - Bảng 5 thêm dòng 13–15;
  - không câu nào của mục 7.1–7.7 bị sửa.
- **Không đổi kết quả đã đăng ký:**
  - Mọi số của E1, E2 giữ nguyên; mục 8.1 không đổi.
  - Các câu "chưa" mà X1–X5 đã trả lời được thay ở:
    - tóm tắt, mục 1.4, chương 03;
    - mục 8.2 (ba câu);
    - mục 9.2 (dòng 29, 30, 33, 41, 44), mục 9.5;
    - chương 10 (dòng 23, 28, 29).
  - Câu "bài chưa tách được việc M1 phát hiện thay đổi tại τ khỏi việc dự đoán run sẽ thất bại" ở mục 9.2 được giữ theo phương án A, kèm số X3 và X5.
- **Cách áp câu cách đọc:**
  - F2.5: chỉ so điểm ước lượng của phạm vi gộp, ghi rõ ở mục 7.8, 8.2 và 9.2.
  - F3.8: A_ngắn nhỏ hơn 0,5 nên dùng G1 của amendment 4, kèm nhãn.
  - F4.6: câu thứ ba (hiệu gần 0) không dùng, vì mọi hiệu trên S có cận dưới CI lớn hơn 0.
  - F5.6: có ở mục 7.8, 8.3 và 9.2.
  - F6.7: mọi chỗ nêu kết luận "không quy riêng được cho nhãn τ" đều giữ lý do "so sánh nghiêng về M1 theo cấu tạo".
- **Các điểm mang từ review Task 8:**
  - 6 ô X1 theo scaffold được gọi là "M1 không lớn hơn B0", kèm một ô hòa và bốn ô SWE-agent có 5 run F⁺.
  - Câu tầng cao "vẫn lẫn độ dài" có ở mục 7.8, 8.2 và 9.2.
  - Cách gọi xu hướng:
    - "xu hướng của ℓ" ở mục 7.8, 8.2, 9.2;
    - "xu hướng của điểm" ở tóm tắt;
    - "xu hướng của điểm theo step ℓ" ở mục 1.4 và chương 10, nơi ℓ chưa được định nghĩa.
  - Phụ lục G nêu tên các metric bị loại theo danh sách của mục 7.7: IQR của độ trễ, T − a, a = T.
- **Ngoài danh sách tệp của brief:**
  - Chương 03, gạch cuối mục 3.5: báo cáo mục 9.2 liệt kê chỗ này cho phương án A, nên đã sửa.
  - `citations.md`: hai chỗ "Bảng 12" của chương 08 đổi thành "Bảng 13", theo tiền lệ C01.
- **Có cách đơn giản hơn không:**
  - Bảng ở phụ lục G là danh sách sinh bằng script, như `bang-thuan-chieu.md`.
  - `config_table` đọc được run T1 mà không cần sửa cách đọc `params.json`; chỉ thêm M1-out vào nhóm biến thể LightGBM.

#### Vòng 3 — Phản biện

- **Câu hỏi khó nhất cho mục 7.8:** "X1 nói M1 tách run F⁺ khỏi run S trong cùng mức độ dài, còn X2 cho A_ngắn = 0,330. Hai kết quả có mâu thuẫn không?"
  - Hai đại lượng khác nhau:
    - X1 đo báo động online theo ngưỡng, trong một tầng mà độ dài vẫn thay đổi;
    - A_ngắn xếp hạng điểm cả run (max) trên các cặp cùng task có run F⁺ ngắn hơn.
  - G1 ghi rằng A_ngắn không tách được phần do cách tính điểm khỏi phần do tín hiệu, và không nói về báo động online. Mục 8.2 nêu câu này.
  - Còn lại:
    - X1 không có CI cho hiệu giữa M1 và B0;
    - ở α = 0,05, tầng thấp, CI của M1 chứa 0;
    - G1 là cách đọc chọn sau khi thấy số.
- **Câu hỏi khó nhất cho mục 8.2:** "Độ nhạy 6 là bằng chứng M1 phản ứng tại τ. Sau X3, chương 08 còn giữ được gì?"
  - Mục 8.2 không còn câu nào nói M1 phản ứng tại τ.
  - Câu nêu hiệu 1,024 được theo ngay sau bởi X3 và câu đọc F4.6.
- **Mâu thuẫn giữa các chương:**
  - **1.3 với 7.8.** Đóng góp 1 vẫn phát biểu bài toán phát hiện online τ. Trong khi đó:
    - X3 không tách được thay đổi tại τ khỏi xu hướng của ℓ;
    - hiệu với M1-out không quy riêng được cho nhãn τ.

    Đây là phương án A do user chọn (#25). Đóng góp 1 phát biểu bài toán và thiết lập đánh giá, không nói M1 phát hiện được thay đổi tại τ. Các giới hạn nằm ở tóm tắt, mục 1.4, 9.2, chương 03 và chương 10. Đây vẫn là điểm phản biện dễ tấn công nhất.
  - **1.4 với 7.8.** Mục 1.4 chỉ nêu X3 và X5. X1 không vào mục 1.4 vì ngân sách 60 từ; nếu thêm X1 thì phải kèm câu tầng cao và 6 ô theo scaffold.
  - **9.2 với 8.2.** Cùng số và cùng câu đọc. Mục 9.2 thêm các giới hạn:
    - X3 không phân biệt bước nhảy với xu hướng tăng nhanh dần;
    - hiệu ở X5 gộp nhãn train với mục tiêu tune;
    - X2: model thay đổi trong nhóm, chỉ 493 cặp, SWE-agent không có nhóm;
    - X1 chỉ so điểm ước lượng.
  - **9.1, dòng 16.** Câu "lần sửa duy nhất sau đó nêu ở mục 9.5" vẫn đúng:
    - code của amendment 3 là code mới, không sửa code đánh giá đã đăng ký;
    - phép hồi quy tính lại 276 hàng của E1 không lệch hàng nào.

    Bản thảo chưa ghi phép hồi quy này.
- **Giả định chưa kiểm chứng, edge case:**
  - Amendment 4 còn là bản nháp. Mục 6.9 chưa có commit chốt của nó; cần bổ sung sau ⏸ D4.
  - Ở mini-SWE-agent, A_trong của M1 thấp hơn của B1 (`pl-x2.md`). X2 theo scaffold không vào danh sách ô, theo phạm vi của mục 7.7.
- **Nghe xuôi nhưng chưa có bằng chứng:**
  - Cụm "như ở cả hai mức α" ở mục 7.8 chỉ đúng cho điểm ước lượng.
  - Câu "A_trong thấp hơn A_ngoài" so hai điểm ước lượng, không có CI của hiệu.
  - Mục 7.8 ghi rõ phép so chỉ dùng điểm ước lượng.

#### Giới hạn còn lại

- Vượt ngân sách số từ:
  - mục 7.8: 765/700;
  - mục 8.2: +211/+200;
  - mục 9.2: +180/+150;
  - mục 1.4: hai câu, 66 từ;
  - mục 6.6: 125 từ, gồm 5 dấu gạch đầu dòng;
  - mục 6.9: 3 dòng bảng và 2 gạch mốc thời gian, thay cho 1 dòng.

  Phần vượt đến từ các câu cách đọc và nhãn bắt buộc. User quyết ở ⏸ D4.
- Mục 1.4 không có X1.
- `manuscript/outline.md` (dòng 53, 238, 291) còn ghi "chưa đo giá trị của τ so với nhãn kết cục run". Đây là tài liệu lập kế hoạch, không sửa ở Task 9.
- Câu "10 ô còn lại" ở báo cáo amendment 3, mục 3, nên là "10 trong 16 ô". Task này không sửa báo cáo.

### Review độc lập (Task 9)

Reviewer độc lập (bước 4, context sạch, chỉ đọc) đã kiểm và thấy đúng:

- khoảng 40 số kiểm thử, nhãn khám phá, đánh số lại bảng, Bảng A21, phụ lục G;
- phương án A và ngân sách của tóm tắt.

Reviewer nêu 2 phát hiện quan trọng, 13 phát hiện nhỏ và các chỗ vượt ngân sách số từ. Cách xử lý từng mục ở dưới; số dòng theo bản sau khi sửa.

#### Quan trọng

| Mục | Phát hiện | Xử lý |
|---|---|---|
| I1 | Câu G1 ở mục 7.8 ("số liệu không cho thấy tín hiệu ngoài độ dài") đọc như mâu thuẫn với kết luận X1, vì thiếu vế giới hạn của G1.3. | Đã sửa, 07:148. Sau "theo nghĩa của amendment 3" thêm "; cách đọc này không nói về báo động online theo ngưỡng, phần đó thuộc X1", kèm nhãn của m1. Mục 8.2 (08:50) dùng cùng câu chữ. |
| I2 | Cụm "như ở cả hai mức α" mở rộng kết luận F2.5 sang α = 0,05, trong khi ở tầng thấp CI của M1 chứa 0. | Đã sửa, 07:139–141. Câu đọc tách thành ba câu ngắn: mức nền của B0; kết luận của F2.5 ở cả hai mức α; giới hạn "Phép so chỉ dùng điểm ước lượng gộp; ở tầng thấp khi α = 0,05, Δ_tầng của M1 là 0,019 [0,000; 0,039], với CI chứa 0." Số 0,019 [0,000; 0,039] được ghim bằng claim mới (hàng `x1`, M1, α = 0,05, `delta_T_low`). |

#### Nhỏ

| Mục | Phát hiện | Xử lý |
|---|---|---|
| m1 | G1 cần nhãn tại chỗ dùng. | Đã sửa, 07:148: "Theo cách đọc G1 (amendment 4, đăng ký sau khi đã thấy số)". 08:50 cũng dùng dạng này. Câu mở đầu mục 7.8 (07:134) bỏ phần nhãn trùng. |
| m2 | "không phương pháp nào có A_ngắn lớn hơn 0,5" chỉ đúng ở phạm vi gộp (B1 ở mini-SWE-agent là 0,571). | Đã sửa, 07:147: thêm "ở phạm vi gộp". |
| m3 | Câu hỏi về độ khó task có số nhưng không có câu kết. | Đã sửa, 08:49: "Amendment 3 không khai báo cách kết luận từ hiệu A_trong − A_ngoài, nên câu hỏi này vẫn mở." Câu nói "cách kết luận", vì F3.8 có nêu phép so cho biết điều gì, chỉ không có quy tắc kết luận. |
| m4 | "năm phân tích khám phá" (6.6) lệch với "bốn phân tích … và một biến thể" (01:52, 06:196). | Đã sửa theo câu chữ của amendment 3, "bốn phân tích mô tả X1–X4 và (một) biến thể hậu nghiệm M1-out (X5)", ở 06:130, 06:196, 01:53 và 09:98. Câu ở 01:52 được tách thành hai câu. |
| m5 | Tóm tắt: thêm "trong run thất bại"; lý do F6.7 phải bổ nghĩa cho phép so; khôi phục "có điều kiện theo fold" nếu đủ chỗ. | Đã sửa, 00:13: "… khỏi xu hướng của điểm trong run thất bại; hiệu tỷ lệ phát hiện M1 − biến thể …, 0,013 [−0,008; 0,033] ở α = 0,1, không quy riêng được cho nhãn τ vì so sánh nghiêng về M1 theo cấu tạo." Để bù, bỏ "khi phát lại," (00:12) và chữ "kênh" trong "gồm kênh lint" (00:4). Tóm tắt có 300 từ (`sed -n 3,13p … \| wc -w`). Không khôi phục "có điều kiện theo fold": cần thêm 4 từ, vượt 300. Mẫu claim của tóm tắt đổi thành "run, {mean} [{lo}; {hi}]". |
| m6 | 10:28 thiếu lý do F6.7. | Đã sửa, 10:29: thêm "(so sánh nghiêng về M1 theo cấu tạo)". |
| m7 | 09:32 dẫn "(mục 3.5)". | Đã sửa thành "(mục 7.8)". |
| m8 | Thân bài chưa dẫn Bảng A22–A26. | Đã sửa, 07:133: thêm "(Bảng A22–A26, phụ lục G)". |
| m9 | "điểm theo step ℓ" chưa được định nghĩa ở chương 01, 10. | Đã sửa, 01:76 và 10:23: "xu hướng của ℓ_k (mục 5.3) trong run thất bại". Không dùng "thống kê theo step", vì ở bài này thống kê là W_k (CUSUM), còn X3 đo trên ℓ_k (mức tăng theo step); dùng "thống kê theo step" sẽ sai đại lượng. ℓ_k theo glossary (dòng 35) và mục 5.3. Thay đổi này cũng bỏ cụm "theo step ℓ" như phần ngân sách yêu cầu. |
| m10 | Câu quá dài. | Đã sửa: 09:92 thành danh sách 7 gạch (09:92–100); 10:23 tách hai câu (10:23–24); 03:148 tách ba câu (03:148–150); 07:139 tách ba câu (cùng I2). |
| m11 | 08:41 "6 ô". | Đã sửa thành "6 trong 16 ô". |
| m12 | `pl-cau-hinh.md`: bảng M2, B2, B3, B4 dẫn cả run T1 làm nguồn, dù T1 không có hàng nào trong các bảng này. | Đã sửa trong `config_table`: ghi run gốc của từng phương pháp, và mỗi bảng con chỉ dẫn các run có hàng trong bảng đó. Test thêm vào `test_config_table_reads_the_configuration_selected_at_each_outer_fold`. Trước khi sửa, test thất bại: nguồn của bảng M2 là cả 4 run. Sau khi sửa, test pass: M2 chỉ có `p3-tune/20261022-000540`; bảng LightGBM có `p3-tune/20261021-223406`, `p4-ablate-tune` và `p4-amend3-tune`. Bảng sinh lại chỉ đổi 5 dòng "Nguồn:" của `pl-cau-hinh.md`. |
| m13 | `outline.md` dòng 53, 238, 291 còn "chưa đo giá trị của τ so với nhãn kết cục run". | Đã sửa theo phương án A. Dòng 53 và 291: chỉ xét qua M1-out, hiệu không quy riêng được cho nhãn τ (amendment 3; #25). Dòng 238: hướng tiếp theo là tách tác động của nhãn train khỏi tác động của mục tiêu tune. |

#### Ngân sách số từ

Đã làm các chỗ cắt reviewer đề xuất:

- 6.6: bỏ "(#24)", "(độ nhạy 5b)"; "kèm hiệu tại τ giả trên run S" thành "và τ giả trên S"; viết gọn X1 và X5 để bù cho câu chữ m4.
- 7.8: gộp câu định nghĩa điểm vào câu G1.2; tách câu đọc X1; bỏ "(scaffold × tầng × α)" và "của các cặp khác task".
- 8.2: "Theo cách đọc khai báo trước" thành "Theo cách đọc" (08:41); bỏ "với M1" (08:44); bỏ "trong đó model thay đổi," (08:52).
- 8.3: bỏ "đi d step".
- 9.2: dòng 49 thành "X1 chỉ so điểm ước lượng của Δ_tầng, và ở tầng cao vẫn lẫn độ dài (mục 7.8)".
- 1.4 và chương 10: bỏ "theo step ℓ" (m9).

Số từ cuối, đếm như các lần trước (tách theo khoảng trắng). Tóm tắt và đoạn của 6.6 đếm bằng `wc -w`, như U7.

| Mục | Ngân sách | Trước amendment 3 → bản này | Đạt |
|---|---|---|---|
| Tóm tắt | ≤ 300 | 298 → 300 | Đạt |
| 1.4 | ≤ 60 | hai câu mới 59 từ; mục 542 → 582 | Đạt |
| 6.6 | ≤ 120 | đoạn mới 120 từ; mục 401 → 519 | Đạt |
| 7.8 | ≤ 700 | 769 | Vượt |
| 8.2 | ≤ +200 | 487 → 711 (+224) | Vượt |
| 8.3 | ≤ 60 | +58 | Đạt |
| 9.2 | ≤ +150 | 1.015 → 1.184 (+169) | Vượt |
| 9.5 | 1 câu | 134 → 198; nay là một câu dẫn và danh sách, theo m10 | — |
| 10 | ≤ 60 | 637 → 697 (+60) | Đạt |

Phần còn vượt là nội dung bắt buộc, giữ nguyên:

- **7.8 (+69):** các câu cách đọc nguyên văn của F2.5, F3.8, F4.6, F5.6, F6.7 và G1; nhãn G1 tại chỗ dùng (m1); vế phạm vi của G1.3 (I1); giới hạn CI ở α = 0,05 (I2); danh sách nhóm ô.
- **8.2 (+24):** câu m3 (+17) và câu G1 đủ vế phạm vi, cho khớp với mục 7.8 (I1).
- **9.2 (+19):** giới hạn mà báo cáo mục 9.2 bắt buộc:
  - X3 không phân biệt bước nhảy với xu hướng tăng nhanh dần;
  - X5 gộp nhãn train với mục tiêu tune;
  - các giới hạn của X2;
  - X4 kèm CI.

User quyết ở ⏸ D4.

#### Kiểm lại sau khi sửa

- `check_numbers.py`: `lỗi: 0`; citation chưa xác minh: 42; claim: 260.
- Số yếu trên các dòng sửa ở vòng này đều là số đã kiểm ở vòng 1: 10, 13, 16, 493, 194, 0,5, 50.
- pytest: 306 passed, 0 failed (`.superpowers/sdd/2026-10-26-amendment-3/pytest-t9b.txt`).

#### Vòng sửa 2

Re-review xác nhận mọi phát hiện của vòng 1 đã được xử lý. Re-review cũng thấy vài chỗ cắt ngân sách làm mất giới hạn hoặc phạm vi. Xử lý từng chỗ:

| Mục | Phát hiện | Xử lý |
|---|---|---|
| 1 | Tóm tắt nêu p95 21,88 ms mà không nói là đo khi phát lại. | Đã khôi phục "khi phát lại," (00:12). Để giữ ≤ 300 từ, cắt 3 từ không mang giới hạn hay phạm vi của số nào: "Ngưỡng mang từ" → "Ngưỡng từ" (00:11); "chỉ đặt theo scaffold" → "chỉ theo scaffold" (00:9); "đến chủ yếu từ" → "chủ yếu từ" (00:8). Tóm tắt có 300 từ. |
| 2 | Mục 9.2 mất giới hạn "độ dài vẫn thay đổi trong mỗi tầng". | Đã khôi phục (09:49). |
| 3 | 08:41 đặt "6 trong 16 ô" trong câu chỉ nói α = 0,1, trong khi 16 ô gồm cả hai mức α. | Kiểm trên các hàng `x1` theo scaffold của E3 (`delta_T_low`, `delta_T_mid`; M1 so với B0, làm tròn 3 chữ số): mỗi mức α có 3 trong 8 ô với M1 ≤ B0. Câu sửa thành "theo scaffold, ở α = 0,1, có 3 trong 8 ô mà M1 không lớn hơn B0". Mục 7.8 giữ "6 trong 16 ô", vì câu đó đứng sau câu nói rõ cả hai mức α. |
| 4 | Định nghĩa X1 thiếu: vế S là PFA theo run, và điểm cắt của tầng. | Đã thêm vào phụ lục G, ngay dưới chú thích Bảng A22 (phu-luc:254): "Ba tầng dùng q1 = 24 và q2 = 49 của độ nhạy 5b; vế S của Δ_tầng (cột "PFA trên S") là PFA theo run, không theo trọng số task." Chú thích này viết tay trong `phu-luc.md`, không sinh bằng script, nên không đổi `make_tables.py` hay test. |
| 5a | 06:134 "…, và τ giả trên S" đọc không trôi. | Viết lại, giữ nguyên số từ: "- X3: D = hiệu ℓ (độ nhạy 6) trừ hiệu ở 10 step trước τ; hiệu tại τ giả trên S;". Đoạn 6.6 vẫn 120 từ. |
| 5b | 8.3 dùng d trước khi nói τ dịch đi d step. | Đã khôi phục "dịch τ đi d step:" (08:68). |
| 5c | 08:44 thiếu "với M1". | Đã khôi phục "với M1", thêm 2 từ. |

Ngân sách cập nhật, chỉ những mục thay đổi so với bảng ở trên:

- tóm tắt: 300 từ;
- 6.6: 120 từ;
- 8.2: 487 → 717 (+230, vượt +200);
- 8.3: +61 (vượt 60 một từ, do "đi d step");
- 9.2: 1.015 → 1.192 (+177, vượt +150);
- phụ lục G: 432 từ.

Phần vượt là các giới hạn và phạm vi được khôi phục theo vòng sửa này.

Kiểm lại:

- `check_numbers.py`: `lỗi: 0`, citation chưa xác minh 42, claim 260.
- Số yếu mới là 24 và 49 ở phu-luc:254, tức q1 và q2 của độ nhạy 5b, trùng hàng `sens5b` của E1.
- pytest: 306 passed, 0 failed (`.superpowers/sdd/2026-10-26-amendment-3/pytest-t9c.txt`).

### Ý kiến user (thu ở plan amendment 3, D4)

Câu trả lời nguyên văn qua AskUserQuestion ngày 2026-10-26, sau review độc lập và hai vòng sửa của Task 9:

- "Bạn có duyệt các mục đã sửa trong bản Việt không?" → "Duyệt".
- "Câu chữ của amendment 4 (cách đọc G1 cho A_ngắn dưới 0,5, đăng ký sau khi đã thấy số) đã được chưa?" → "Duyệt và chốt".
- "Mục 7.8, 8.2 và 9.2 đang vượt ngân sách từ 3–18%. Xử lý thế nào?" → "Chấp nhận (Recommended)".
- "Mục 1.4 hiện chỉ nêu X3 và X5, không nêu X1 (kết quả duy nhất ủng hộ M1, nhưng phải kèm giới hạn). Có thêm X1 vào không?" → "Giữ như hiện tại".
