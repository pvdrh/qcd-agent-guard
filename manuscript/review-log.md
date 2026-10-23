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
