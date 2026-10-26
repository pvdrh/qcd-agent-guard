# Outline bản arXiv v1

- **Ngày lập:** 2026-10-23. **Trạng thái:** ĐÃ DUYỆT ngày 2026-10-23 (user đồng ý các đề xuất trong lời trình duyệt; xem `review-log.md`, mục Outline).
- **Plan:** `plans/2026-10-23-arxiv-v1.md`, Task 4. Mỗi chương có plan riêng, lập từ mục tương ứng của outline này (bước C1, C2).
- **Căn cứ:**
  - thiết kế arXiv `docs/2026-10-22-arxiv-prep/design.md` §3, §4 (quyết định #21);
  - báo cáo P4 `docs/2026-10-22-p4-results/report.md`, kèm `bang-chinh.md`, `phu-luc.md`, `llm-reference.md` (#20);
  - tổng hợp đọc toàn văn `docs/2026-10-23-related-work-v2/README.md`;
  - danh sách bảng chính chốt trước E1 (design P4 §4.7).

## Cấu hình bài (bước intake của skill `academic-paper`, điền từ thiết kế đã duyệt)

| Mục | Giá trị | Căn cứ |
|---|---|---|
| Loại bài | Bài thực nghiệm, khuôn IMRaD mở rộng theo cấu trúc chương cố định | Design §4 |
| Lĩnh vực | Software engineering; arXiv cs.SE | #5, #6 |
| Tạp chí | Chờ GVHD (Q5); bản Anh tạm dùng template Springer `sn-jnl` | #21.2 |
| Ngôn ngữ, định dạng | Bản Việt viết trước bằng Markdown, trích dẫn pandoc `[@khóa]`; bản Anh viết sau bằng LaTeX | #4, #21.4 |
| Độ dài | Khoảng 25–35 trang một cột, cộng phụ lục | Design §4 |
| Văn phong | Ngôi ẩn; thuật ngữ theo glossary; mỗi câu một dòng | #1; plan, Global Constraints |
| Phạm vi | RQ1–RQ3 và độ trễ đo offline (E2); không có plugin, RQ4 | #21.1 |
| Tiêu chí review của tạp chí | Chưa có (`criteria_binding_unavailable`); outline không claim khớp tiêu chí của tạp chí nào | Skill `academic-paper`, bước 7 của structure architect |

## Quy ước của outline

- **Nguồn** ghi theo dạng tệp và mục, hoặc run và section của `table.csv`. "Phần A", "Phần B" là hai phần pre-registration; "báo cáo P4" là `docs/2026-10-22-p4-results/report.md`; "ghi chú" là các tệp trong `docs/2026-10-23-related-work-v2/`.
- **Bảng chính chốt trước E1** ghi là BC1–BC8, theo design P4 §4.7. Số thứ tự bảng trong bài đánh theo thứ tự xuất hiện, nên có thể khác.
- **Độ dài đích** tính bằng `wc -w` trên tệp Markdown, không tính bảng sinh bằng script. Lệch ±20% so với đích thì nêu lý do ở plan chương.
- **Claim:** "mọi số" nghĩa là mọi số mà `check_numbers.py` kiểm. Với 00, 01, 10, script bắt buộc điều này.
- **Thuật ngữ mới** của mỗi chương được thêm vào glossary trước khi viết (bước C5). Danh sách dưới đây là ứng viên; plan chương chốt.
- **Bảng mô tả** (định nghĩa, tham số, sai lệch) viết tay, số trong đó qua `check_numbers.py`. **Bảng và hình kết quả** sinh bằng script trong `manuscript/scripts/`, viết theo TDD ở plan của chương đầu tiên cần.

## Tổng quan mạch bài

Bài mở đầu bằng nhu cầu giám sát rẻ, ngay trong harness, cho run của coding agent, rồi đặt bài toán phát hiện online bước lỗi đầu tiên τ dưới ràng buộc PFA theo run (01).
Chương 02 nêu nền tảng: CUSUM, split conformal và nhãn τ của CodeTraceBench, kèm điều kiện của các kết quả gốc.
Chương 03 định vị so với các công trình gần đây và nêu tiêu chí so sánh, giới hạn của so sánh.
Chương 04–06 định nghĩa bài toán, phương pháp và thiết kế thực nghiệm đã đăng ký trước, kèm mọi sai lệch.
Chương 07 trình bày số liệu RQ2, RQ1, RQ3 và độ trễ, không kết luận phương pháp nào thắng.
Chương 08 diễn giải trung tính, chương 09 nêu các mối đe dọa tới tính hợp lệ, chương 10 kết luận theo câu chữ user chốt.

---

## 00 — Tóm tắt (`00-tom-tat.md`, khoảng 300 từ, cộng từ khóa)

- **Mục đích:** tóm tắt bài toán, phương pháp, thiết kế đánh giá, kết quả chính và giới hạn chính.
- **RQ:** cả RQ1–RQ3 và độ trễ.
- **Ý chính:**
  - bối cảnh và bài toán, một đến hai câu (design §3);
  - detector không gọi LLM; ngưỡng conformal theo scaffold (design §3);
  - đánh giá có pre-registration trên 4 scaffold, so với 5 baseline (báo cáo P4 §2);
  - kết quả chính: PFA và tỷ lệ phát hiện của M1 ở α = 0,1; kết quả kiểm định RQ2; A4 ở hai mức α; RQ3 cách (a) và (b); độ trễ p95 (báo cáo P4 §2–§4, §8);
  - một câu giới hạn: chưa so trực tiếp với CURA, PrefixGuard, EarlyEval; giá trị của τ so với nhãn kết cục run chỉ xét qua biến thể khám phá M1-out, và hiệu không quy riêng được cho nhãn τ (design §3; amendment 3; #25).
- **Bảng, hình:** không.
- **Claim:** mọi số (STRICT). Số lấy lại từ chương 07 và có cùng claim.
- **Thuật ngữ mới:** không.
- **Ghi chú:** viết sau cùng (Task 14). Giới hạn độ dài abstract của tạp chí chưa xác minh; tra ở Task 14.

## 01 — Mở đầu (`01-mo-dau.md`, khoảng 1.400 từ)

- **Mục đích:** nêu động cơ, bài toán, câu hỏi nghiên cứu, đóng góp và tóm tắt kết quả.
- **RQ:** đặt ra RQ1–RQ3 và câu hỏi độ trễ.
- **Mục con:**
  - 1.1 Bối cảnh và động cơ. Coding agent chạy nhiều bước trong harness; lỗi xảy ra giữa run; nhu cầu giám sát online rẻ, không gọi LLM. Nguồn: plan tổng thể §1; design §3. Paper tham khảo gốc trong `paper/` (AgentPack, AIDev, SWE-chat) chỉ là ứng viên; nếu dùng thì plan chương 01 phải có ghi chú đọc kèm câu gốc.
  - 1.2 Bài toán và câu hỏi nghiên cứu. Phát hiện online τ dưới ràng buộc PFA theo run; RQ1 (đóng góp từng kênh, gồm A4), RQ2 (so với baseline), RQ3 (chuyển scaffold), độ trễ đo offline; RQ4 để bản sau. Nguồn: Phần B §7; plan tổng thể §1.
  - 1.3 Đóng góp. Ba đến bốn ý theo design §3; không claim "đầu tiên"; mỗi ý nói rõ điểm khác so với công trình gần nhất (README ghi chú §6). Câu chữ do user chốt (Task 13).
  - 1.4 Tóm tắt kết quả. Số liệu trung tính kèm CI. Nguồn: chương 07.
  - 1.5 Cấu trúc bài.
- **Bảng, hình:** không.
- **Claim:** mọi số (STRICT).
- **Thuật ngữ mới:** không (dùng thuật ngữ đã thêm ở 02–07).
- **Chuyển sang 02:** bài toán cần hai công cụ là CUSUM và split conformal, cùng một nhãn bước là τ.

## 02 — Nền tảng (`02-nen-tang.md`, khoảng 1.300 từ)

- **Mục đích:** trình bày các khái niệm mà phương pháp dựa vào, kèm điều kiện của các kết quả gốc.
- **RQ:** nền cho cả ba RQ.
- **Mục con:**
  - 2.1 Phát hiện thay đổi nhanh nhất và CUSUM.
    - CUSUM của Page (1954); gia số log-likelihood ratio.
    - Kết quả tối ưu của Lorden (1971) và Moustakides (1986): nêu đúng điều kiện (dữ liệu i.i.d., mật độ đã biết, ràng buộc báo động giả dạng ARL). Không viết rằng CUSUM tối ưu trong bài toán của bài.
    - Nguồn: `nen-tang.md` (mục page1954, lorden1971, moustakides1986).
  - 2.2 Split conformal.
    - Exchangeability; ngưỡng là lượng tử ⌈(n+1)(1−α)⌉, bằng +∞ khi vượt n; đảm bảo biên.
    - Góc nhìn phát hiện outlier; hiệu chỉnh theo nhóm, ứng với hiệu chỉnh theo scaffold.
    - Áp lên thống kê max_k W_k của cả run, với mỗi task một run S trong tập hiệu chỉnh. Đại lượng được đảm bảo ≤ α là PFA theo trọng số task, ở dạng đảm bảo biên theo scaffold (Phần B §5); PFA theo run gộp chỉ được báo cáo, không được đảm bảo.
    - Nguồn: `nen-tang.md` (lei2018 phương trình (2), angelopoulos2023 §4.1 và §4.4, vovk2005, papadopoulos2002); Phần B §3.
  - 2.3 CodeTraceBench và τ.
    - Dataset: 4 scaffold, nhãn bước `incorrect` và `unuseful`. Quy trình gán nhãn: tác giả tự gán, có phần gán đôi.
    - τ là bước `incorrect` đầu tiên: định nghĩa vận hành của đề tài, không phải định nghĩa của bài gốc.
    - Card ghi "human-verified", bài gốc ghi do tác giả gán; số trajectory giữa card và bài lệch nhau.
    - Nguồn: `2604.11641-codetracer.md`; `nen-tang.md` (codetracebench-card); Phần A §3; data card §1, §4.
- **Bảng, hình:** không.
- **Claim:** số "theo tác giả" của CodeTraceBench (κ, số trajectory), ghim nguyên văn vào ghi chú.
- **Thuật ngữ mới:** split conformal, exchangeability, đảm bảo biên (marginal guarantee), log-likelihood ratio (sửa mục LLR).
- **Chuyển sang 03:** nhiều công trình gần đây dùng một hoặc hai trong các công cụ này; chương 03 xét từng hướng.

## 03 — Công trình liên quan (`03-cong-trinh-lien-quan.md`, khoảng 2.200 từ)

- **Mục đích:** định vị bài so với các công trình gần nhất, nêu rõ tiêu chí và giới hạn của so sánh (CLAUDE.md §2).
- **RQ:** bối cảnh cho cả ba RQ; mục 3.3 liên quan RQ3.
- **Mục con:**
  - 3.1 Định vị lỗi offline trong trajectory của agent.
    - CodeTracer, Failure as a Process, LongRCA Bench, AgentProcessBench.
    - Nguồn: các ghi chú cùng tên.
  - 3.2 Phát hiện online và dừng sớm.
    - Có bảo đảm báo động giả: CURA (Learn-then-Test), PrefixGuard v2 (split conformal trên điểm max), E-valuator (PAC trên max của run), Doomed from the Start (Clopper–Pearson theo cổng).
    - Không có bảo đảm: EarlyEval, AgentStop, Fail-Fast, StopLoss, Monitoring Web Agents, AgentForesight, SWE-PRM, Dubey, Cho et al.
    - Nêu rõ: đặt ngưỡng trên điểm max của run thành công có nhiều tiền lệ; ablation A4 dùng cùng dạng này.
    - Nguồn: các ghi chú; README ghi chú §5, §6.
  - 3.3 Chuyển giữa scaffold, model hay executor.
    - StopLoss và Fail-Fast hiệu chỉnh lại ngưỡng khi đổi executor hoặc policy, trên một scaffold.
    - EarlyEval có thiết lập chéo scaffold nhưng không hiệu chỉnh lại.
    - Dubey cho thấy điểm vận hành không chuyển được nếu không hiệu chỉnh lại; "hiệu chỉnh lại" ở đó gồm cả fit lại readout.
    - Nguồn: các ghi chú cùng tên.
  - 3.4 Tính hợp lệ của đánh giá: Disentangling (độ khó task), Executable Prefix Values (nhãn lỗi và điểm không quay lại), Failure as a Process (t_err không nhất thiết là lỗi đầu tiên). Nguồn: các ghi chú cùng tên.
  - 3.5 Bảng định vị và giới hạn của so sánh.
    - Tiêu chí: online hay offline; LLM lúc chạy; nhãn đích và ai gán; loại bảo đảm báo động giả; miền; số scaffold; có đo thời gian tính hay không.
    - So sánh dựa trên văn bản của các bài, không phải thực nghiệm. Hai giới hạn của design §3.
    - Nguồn: README ghi chú §2.
- **Bảng, hình:** bảng định vị (viết tay từ README ghi chú §2, khoảng 12 công trình cộng bài này).
- **Claim:** số "theo tác giả" ghim nguyên văn vào ghi chú, ghi "theo [tác giả, năm]".
- **Thuật ngữ mới:** Learn-then-Test, e-process, anytime-valid, prefix, process reward model (PRM), điểm không quay lại (point of no return).
- **Ghi chú:** viết sau 04–07 (Task 9). `triage.md` chỉ dùng để giải thích phạm vi quét, không trích như kết quả.
- **Chuyển sang 04:** từ các khác biệt về đích và bảo đảm, chương 04 định nghĩa chính xác bài toán của bài.

## 04 — Bài toán (`04-bai-toan.md`, khoảng 900 từ)

- **Mục đích:** định nghĩa run, quần thể, τ, báo động và các metric, làm ký hiệu chung cho các chương sau.
- **RQ:** nền cho cả ba RQ.
- **Mục con:**
  - 4.1 Run, step và điều kiện aligned. Nguồn: Phần A §1–§2.
  - 4.2 Quần thể S, F⁺, F⁰ và τ; bộ lọc. Nguồn: Phần A §3–§5; amendment 1 của Phần A.
  - 4.3 Thống kê, báo động, ngưỡng; PFA theo run và PFA theo trọng số task; nói rõ đại lượng nào được đảm bảo ≤ α (PFA theo trọng số task). Nguồn: Phần B §3, §5.
  - 4.4 Phát hiện, báo sớm, bỏ lỡ; phát hiện-trong-d; EDD; định vị τ̂. Nguồn: Phần B §5.
  - 4.5 Mục tiêu: tỷ lệ phát hiện lớn nhất dưới ràng buộc PFA ≤ α theo scaffold; endpoint chính không phạt độ trễ (trỏ sang 09). Nguồn: Phần B §3, §6.
- **Bảng, hình:** ứng viên Hình 1, sơ đồ khái niệm một run S và một run F⁺ với τ, a và ba kết cục (skill `diagram-design`); chốt ở plan chương 04.
- **Claim:** không dự kiến; số nhỏ đi qua danh sách kiểm tay.
- **Thuật ngữ mới:** run (thay cho session trong glossary), step, scaffold, aligned, S/F⁺/F⁰, bỏ lỡ, phát hiện-trong-d, PFA theo trọng số task. Sửa mục PFA của glossary: theo run, không theo session.
- **Chuyển sang 05:** cần một thống kê và một ngưỡng thỏa mục tiêu này.

## 05 — Phương pháp (`05-phuong-phap.md`, khoảng 1.800 từ)

- **Mục đích:** mô tả detector M1 đủ để cài lại.
- **RQ:** đối tượng của cả ba RQ.
- **Mục con:**
  - 5.1 Tổng quan: feature ba kênh → GBDT → LLR → CUSUM → ngưỡng conformal theo scaffold.
  - 5.2 Feature ba kênh, 49 feature: artifact code (A-edit qua ruff trên đoạn code agent sửa; A-test), process, bám yêu cầu; cách tách step. Nguồn: thiết kế P2 §2.1–§2.4; design P4 P4-D1 (số feature mỗi nhóm); data card §3; #14 (khóa action), #15 (quy tắc màn hình Terminus2).
  - 5.3 Bộ chấm điểm GBDT, LLR và CUSUM: ℓ_k = clip(logit(p_k) − logit(π), −c, c); W_k = max(0, W_{k−1} + ℓ_k − δ). Nguồn: Phần B §3; thiết kế P3 §5; `nen-tang.md` (ke2017).
  - 5.4 Ngưỡng split conformal theo scaffold: mỗi task một run S; thống kê max_k W_k; h = +∞ khi thiếu dữ liệu. Nguồn: Phần B §3; amendment 1 của Phần B; thiết kế P3 §5.
  - 5.5 Ước lượng điểm thay đổi τ̂. Nguồn: Phần B §5; glossary. Liên hệ với ước lượng của Moustakides (`nen-tang.md`) chỉ nêu khi đã kiểm cách đánh chỉ số.
  - 5.6 Suy luận GBDT bằng Python thuần và kiểm parity. Nguồn: thiết kế P3 §5.
  - 5.7 Biến thể M2, bộ chấm điểm là logistic regression (Phần B §1).
- **Bảng, hình:**
  - ứng viên Hình 2, sơ đồ pipeline (skill `diagram-design`);
  - bảng nhóm feature theo kênh (viết tay; số feature mỗi nhóm theo design P4 P4-D1).
- **Claim:** 49 feature và số feature mỗi kênh, ghim nguyên văn vào tài liệu thiết kế. Plan chương 05 có thể thêm thiết kế P2, P3 vào `TEXT` của `check_numbers.py`, kèm lý do.
- **Thuật ngữ mới:** kênh (artifact code, process, bám yêu cầu), A-edit, A-test, margin, drift δ, chặn ±c, parity.
- **Chuyển sang 06:** cách đánh giá M1 so với baseline, biến thể và khi đổi scaffold.

## 06 — Thiết kế thực nghiệm (`06-thiet-ke-thuc-nghiem.md`, khoảng 2.200 từ)

- **Mục đích:** mô tả đầy đủ thiết kế đã đăng ký trước và mọi sai lệch, để kiểm chứng và lặp lại được (CLAUDE.md §3).
- **RQ:** thiết kế cho RQ1 (6.4), RQ2 (6.3), RQ3 (6.5) và độ trễ (6.8).
- **Mục con:**
  - 6.1 Dữ liệu và bộ lọc: revision ghim, số run và task theo scaffold và quần thể, tập con `verified`. Nguồn: data card §1–§5, §7; Phần A §5; #12.
  - 6.2 Chia fold: 5 outer fold theo task, vai trò từng fold. Nguồn: Phần A §6–§7; Phần B §2.
  - 6.3 Baseline và tune: B0–B4, B1′; cùng thủ tục tune, cùng ngân sách, cùng cách đặt ngưỡng conformal; B3 chạy code gốc qua adapter; B4 cài lại và validate trên nebius, có lệch so với số công bố. Nguồn: thiết kế P2 §4; Phần B §1, §4, phụ lục; thiết kế P3 §4–§5; #14, #15; `docs/2026-10-21-fsm-validation/notes.md`; `docs/2026-10-21-dubey-b3/notes.md`; ghi chú `2608.02464-dubey.md`.
  - 6.4 Biến thể cho RQ1: A1–A4, A1e, A1t, M1k; tune lại với cùng ngân sách. Nguồn: Phần B §7; design P4 P4-D1; amendment 2.
  - 6.5 RQ3: leave-one-scaffold-out, vai trò fold, cách (a) và (b), lưới n. Nguồn: Phần B §7; amendment 2; design P4 §4.4.
  - 6.6 Metric: trỏ về định nghĩa ở 04; các phạm vi báo cáo. Nguồn: Phần B §5.
  - 6.7 Kiểm định: hoán vị đổi dấu ghép cặp ở mức task; Holm trong từng họ; Δ kèm CI bootstrap theo cụm task; 5 seed; quy tắc "khác biệt có ý nghĩa". Nguồn: Phần B §6; design P4 P4-D10, P4-D11.
  - 6.8 Đo độ trễ (E2): phát lại run bằng M1 seed 0 của outer fold chứa run. Nguồn: design P4 §4.6, P4-D16; báo cáo P4 §8.
  - 6.9 Pre-registration và sai lệch. Mốc commit của Phần A, Phần B và code ghim; các amendment. Bảng đối chiếu từng sai lệch với nguồn: amendment 1 của Phần A; amendment 1, 2 của Phần B; #14, #15 (trước khi chốt Phần B); #17; #19 (hai thay đổi sau khi mở fold test). Nguồn: các tài liệu đó; báo cáo P4 §1.2, §1.3.
  - 6.10 Môi trường: phần cứng, phiên bản Python và thư viện, ruff. Nguồn: `env.txt` và `params.json` của các run.
- **Bảng, hình:**
  - bảng dữ liệu theo scaffold và quần thể, sinh bằng script từ E1 (section `metric`, cột `n_runs`, `n_tasks`);
  - bảng baseline (viết tay);
  - bảng sai lệch so với pre-registration (viết tay).
- **Claim:** số run và task, số lần bootstrap và hoán vị, lưới n, số seed.
- **Thuật ngữ mới:** outer fold, inner CV, ablation, hoán vị đổi dấu, Holm, bootstrap theo cụm task, amendment, leave-one-scaffold-out.
- **Chuyển sang 07:** kết quả theo đúng thứ tự RQ2, RQ1, RQ3.

## 07 — Kết quả (`07-ket-qua.md`, khoảng 2.200 từ)

- **Mục đích:** trình bày số liệu RQ2, RQ1, RQ3 và độ trễ, không kết luận phương pháp nào thắng (CLAUDE.md §4).
- **RQ:** RQ2 (7.1), RQ1 (7.2), RQ3 (7.3), độ trễ (7.6).
- **Mục con:**
  - 7.1 RQ2. BC1 (phạm vi gộp, hai mức α) và BC2 (kiểm định); Δ và p Holm của từng baseline; CI của Δ và p Holm là hai thủ tục khác nhau; B1′ chỉ để tham chiếu. BC3 (theo scaffold) đặt ở phụ lục, thân bài tóm tắt một đoạn. Nguồn: báo cáo P4 §2; E1 section `test`, `metric`.
  - 7.2 RQ1. BC4; kết quả kiểm định A1–A4 ở hai mức α, gồm A4; các biến thể chỉ mô tả. Nguồn: báo cáo P4 §3.
  - 7.3 RQ3. BC5, gồm cách (a) và (b); phép so sạch là giữa (a) và (b) trên cùng scaffold đích. Nguồn: báo cáo P4 §4.
  - 7.4 Phát hiện ở PFA khớp nhau. BC6; ngưỡng oracle, chỉ mô tả, không triển khai được. Nguồn: báo cáo P4 §5.
  - 7.5 Định vị. BC7 đặt ở phụ lục cùng F1 theo README; thân bài nêu mẫu số khác nhau giữa các phương pháp. Nguồn: báo cáo P4 §6.
  - 7.6 Độ trễ. BC8; p50, p95, p99 mỗi step. Nguồn: báo cáo P4 §8; E2.
  - 7.7 Các ô mà phương pháp khác có số thuận chiều hơn M1. Ghi rõ tiêu chí của mục này được chọn sau khi thấy E1 (#19). Nguồn: báo cáo P4 §7.
- **Bảng, hình:**
  - BC1, BC2, BC4, BC5, BC6, BC8 ở thân bài; BC3, BC7 ở phụ lục.
  - Mọi bảng sinh bằng `make_tables.py` từ `table.csv` của E1 và E2, theo định dạng số kiểu Việt, cùng cách chọn hàng như `render_report.py` của P4. Script viết theo TDD ở plan chương 07.
  - Ứng viên Hình 3: tỷ lệ phát hiện so với PFA theo phương pháp, kèm CI (skill `dataviz`); chốt ở plan chương 07.
- **Claim:** mọi Δ và p Holm nêu trong văn bản; PFA và tỷ lệ phát hiện của M1; các số RQ3 nêu trong văn bản; độ trễ.
- **Thuật ngữ mới:** ngưỡng oracle, PFA khớp nhau.
- **Chuyển sang 08:** các số này đọc thế nào, và chưa nói được điều gì.

## 08 — Thảo luận (`08-thao-luan.md`, khoảng 1.500 từ)

- **Mục đích:** diễn giải trung tính; câu chữ diễn giải do user chốt (checkpoint của Task 11).
- **RQ:** cả ba RQ và độ trễ.
- **Mục con:**
  - 8.1 Đọc kết quả RQ2, RQ1, RQ3: điều số liệu cho thấy và không cho thấy; endpoint chính không phạt độ trễ; các phương pháp hiếm khi báo trong vòng 3 step sau τ. Nguồn: báo cáo P4 §2–§4, §9.
  - 8.2 Nhiễu do độ khó task: A3, tỷ lệ báo sớm, vị trí báo động (độ nhạy 9), độ dài run (độ nhạy 5); đối chiếu Disentangling. Nguồn: báo cáo P4 §3, §7; phụ lục P4 (`position`, `sens5a`, `sens5b`); ghi chú `2610.05572-disentangling-task-difficulty.md`.
  - 8.3 Tính hợp lệ của τ: định nghĩa vận hành; quy trình gán nhãn của bài gốc; Executable Prefix Values; t_err của Failure as a Process; độ nhạy 7 (τ' = t_err, chỉ số tổng hợp). Nguồn: ghi chú; phụ lục P4 (`faap`).
  - 8.4 Số LLM đã công bố: ghi "theo tác giả", nêu thiết lập và lý do không so trực tiếp. Nguồn: `llm-reference.md`; #13.4.
  - 8.5 Điểm vận hành và chi phí: PFA thực đạt khác nhau giữa các phương pháp; BC6; độ trễ so với ngân sách hook ở P5. Nguồn: báo cáo P4 §5, §8, §9; Phần B §7 (RQ4).
- **Bảng, hình:** bảng tham chiếu LLM (viết tay; mỗi số ghim nguyên văn vào `llm-reference.md`).
- **Claim:** các số chính nêu lại từ 07 dùng cùng claim; số LLM ghim vào `llm-reference.md`.
- **Thuật ngữ mới:** điểm vận hành (operating point).
- **Ghi chú:** grep các từ khẳng định ở bước C6; checkpoint ⏸ sau C7 (Task 11).
- **Chuyển sang 09:** các giới hạn được gom lại theo bốn loại đe dọa.

## 09 — Tính hợp lệ (`09-tinh-hop-le.md`, khoảng 1.200 từ)

- **Mục đích:** nêu đầy đủ các mối đe dọa tới tính hợp lệ và cách đã giảm thiểu, không né tránh (CLAUDE.md §2).
- **RQ:** cả ba RQ và độ trễ.
- **Mục con:**
  - 9.1 Internal: tune cùng thủ tục; hai điểm dừng của P3 và giới hạn của chúng; nguồn của độ lệch chuẩn theo seed; thay đổi code sau code review; thay đổi sau khi mở fold test (#19). Nguồn: báo cáo P4 §1.3, §9; thiết kế P3 §11; #17, #19.
  - 9.2 Construct: τ là định nghĩa vận hành; endpoint không phạt độ trễ; PFA theo run so với theo trọng số task; trần của F1; A4 khác M1 cả ở phần chặn ±c; B4 là bản cài lại lệch số công bố; B3 bỏ kênh log-prob và latency. Nguồn: báo cáo P4 §9; thiết kế P4 §11; #15; ghi chú `2608.02464-dubey.md`.
  - 9.3 External: một dataset; 4 scaffold; SWE-agent chỉ có 15 run F⁺; ghép Failure as a Process chỉ có phần TB; độ trễ đo trên một laptop bằng cách phát lại. Nguồn: báo cáo P4 §9; data card §7.
  - 9.4 Conclusion: kiểm định có điều kiện theo fold và model; Clopper–Pearson chỉ danh nghĩa; đảm bảo biên theo scaffold không kiểm định được; tập hiệu chỉnh nhỏ (đối chiếu Doomed from the Start); SWE-agent ở α = 0,05 có h = +∞ ở outer 0–2. Nguồn: báo cáo P4 §9; thiết kế P4 §11; ghi chú `2607.06503-doomed-from-the-start.md`.
  - 9.5 Tóm tắt các sai lệch so với pre-registration, trỏ về bảng ở 6.9.
- **Bảng, hình:** không bắt buộc; plan chương có thể chọn một bảng "mối đe dọa → cách giảm thiểu".
- **Claim:** số nêu lại từ 06, 07 dùng cùng claim.
- **Thuật ngữ mới:** threats to validity (internal, construct, external, conclusion).
- **Chuyển sang 10:** kết luận trong phạm vi các giới hạn trên.

## 10 — Kết luận (`10-ket-luan.md`, khoảng 400 từ)

- **Mục đích:** kết luận không vượt quá dữ liệu; câu chữ do user chốt (checkpoint của Task 14).
- **Ý chính:** tóm tắt câu trả lời cho từng RQ; hướng tiếp theo: plugin và RQ4, tách tác động của nhãn train khỏi mục tiêu tune khi so với nhãn kết cục run (#25), dataset khác, so trực tiếp với CURA, PrefixGuard, EarlyEval. Nguồn: design §1, §3; plan tổng thể P5, P7.
- **Claim:** mọi số (STRICT).

## 11 — Khai báo (`11-khai-bao.md`, khoảng 300 từ)

- **Ý chính:**
  - khai báo dùng AI, soạn bằng mode `disclosure` của skill `academic-paper` theo tạp chí được chọn;
  - công bố dữ liệu và code theo quyết định của GVHD (Task 18); nhãn Failure-as-a-Process không công bố theo run (#11);
  - tài trợ; xung đột lợi ích; đóng góp của tác giả.
- **Nguồn:** `venue-check.md` §1, §2, §3; ý kiến GVHD.
- **Ghi chú:** viết cùng Task 14; phần công bố code chờ Task 18.

## Phụ lục (`phu-luc.md`, khoảng 1.500 từ cộng bảng)

- **Mục đích:** đưa đủ các bảng đã đăng ký mà thân bài không chứa, và các phân tích độ nhạy.
- **Nội dung:**
  - BC3: RQ2 theo scaffold, hai mức α.
  - BC7: định vị; F1 theo README kèm hai trần (section `f1`).
  - Độ nhạy 1–10 của Phần B §8: section `sens1`, `sens2`, `sens5a`, `sens5b`, `sens6`, `faap`, `position`; M1k ở BC4; độ nhạy 3, 4 và 10 lấy từ các phạm vi của section `metric`.
  - Phát hiện-trong-d, a = T, T − a, F⁰, PFA trên S0 (section `metric`); EDD ghép cặp (`edd_paired`); Clopper–Pearson (`cp`); kỳ vọng PFA (`pfa_expected`); n khả thi của RQ3 (`rq3_n`).
  - Không gian tham số tune (Phần B, phụ lục).
- **Bảng:** sinh bằng script từ E1, theo danh sách APPENDIX của `render_report.py`; phần Failure as a Process chỉ có số tổng hợp (#11).
- **Ghi chú:** giá trị từng seed có thể để thành tệp bổ sung thay vì trong bài; chốt ở plan phụ lục (Task 15).

---

## Đối chiếu 1 — RQ → mục

| RQ | Đặt ra | Thiết kế | Kết quả | Thảo luận, giới hạn |
|---|---|---|---|---|
| RQ1 — đóng góp từng kênh, gồm A4 | 1.2 | 6.4 | 7.2 | 8.1, 8.2; 9.2 (A4 khác M1 cả ở phần chặn) |
| RQ2 — so với baseline | 1.2 | 6.3, 6.7 | 7.1, 7.4, 7.5, 7.7 | 8.1, 8.5; 9.1, 9.2 |
| RQ3 — chuyển scaffold | 1.2 | 6.5 | 7.3 | 8.1; 9.3, 9.4 |
| Độ trễ đo offline (E2) | 1.2 | 6.8 | 7.6 | 8.5; 9.3 |

## Đối chiếu 2 — bảng chính chốt trước E1 → vị trí

| Bảng (design P4 §4.7) | Nội dung | Vị trí |
|---|---|---|
| BC1 | RQ2, phạm vi gộp, α = 0,1 và 0,05 | 7.1 |
| BC2 | Kiểm định, 4 họ | 7.1, 7.2 |
| BC3 | RQ2 theo scaffold | Phụ lục; tóm tắt ở 7.1 |
| BC4 | RQ1 | 7.2 |
| BC5 | RQ3, cách (a) và (b) | 7.3 |
| BC6 | Phát hiện ở PFA khớp nhau | 7.4 |
| BC7 | Định vị | Phụ lục; tóm tắt ở 7.5 |
| BC8 | Độ trễ | 7.6 |

## Đối chiếu 3 — giới hạn bắt buộc → mục

| Giới hạn | Nguồn | Mục |
|---|---|---|
| Chưa so trực tiếp với CURA, PrefixGuard, EarlyEval | Design §3 | 3.5, 9.3, 10 |
| Giá trị của τ so với nhãn kết cục run chỉ xét qua M1-out (X5), hiệu không quy riêng được cho nhãn τ | Design §3; amendment 3; #25 | 3.5, 7.8, 9.2, 10 |
| Endpoint chính không phạt độ trễ; hiếm báo trong 3 step | Báo cáo P4 §9 | 4.5, 8.1, 9.2 |
| Kiểm định có điều kiện theo fold, model, tập hiệu chỉnh | Báo cáo P4 §9 | 9.4 |
| RQ3: lưới n bị cắt; SWE-agent 15 run F⁺; lẫn chuyển scaffold với ít dữ liệu train | Báo cáo P4 §9 | 7.3, 9.3 |
| SWE-agent ở α = 0,05: h = +∞ ở outer 0–2 | Báo cáo P4 §9 | 7.1, 9.4 |
| A4 khác M1 cả ở phần chặn ±c | Báo cáo P4 §9 | 7.2, 9.2 |
| Độ lệch chuẩn theo seed chỉ đến từ hiệu chỉnh ở một số outer | Báo cáo P4 §9 | 9.1 |
| PFA: Clopper–Pearson danh nghĩa; đảm bảo biên theo scaffold không kiểm định được; 10 ô của #17 | Báo cáo P4 §9 | 9.4 |
| Điểm vận hành: PFA thực đạt khác nhau; BC6 dùng ngưỡng oracle | Báo cáo P4 §9 | 7.4, 8.5 |
| Failure as a Process: chỉ phần TB; nhãn chỉ dùng để đánh giá | Báo cáo P4 §9; #11 | 8.3, 9.3, 11 |
| Độ trễ: chỉ M1, một laptop, phát lại; không có số của baseline | Báo cáo P4 §9 | 7.6, 9.3 |
| F1 theo README có trần thấp | Báo cáo P4 §9 | 7.5, 9.2 |
| B4 là bản cài lại lệch số công bố | Báo cáo P4 §9; #15 | 6.3, 9.2 |
| Hai điểm dừng của P3 chỉ là phép kiểm yếu; câu lý do chọn u_min ở Phần B §4 sai; warm-up của B4 dùng nhãn quần thể | Thiết kế P3 §11 | 6.3, 9.1 |
| Hai thay đổi sau khi mở fold test | #19 | 6.9, 7.7, 9.1 |
| Card CodeTraceBench ghi "human-verified"; số trajectory lệch giữa card và bài | Ghi chú CodeTracer; `nen-tang.md` | 2.3, 9.2 |
| Tập hiệu chỉnh nhỏ có thể làm conformal không đạt mục tiêu | Ghi chú Doomed from the Start | 9.4 |
| Kết quả tối ưu của CUSUM cần điều kiện không thỏa ở đây | `nen-tang.md` | 2.1, 9.2 |

## Bảng phân bổ bằng chứng (nguồn → chương)

| Nguồn | Chương |
|---|---|
| Phần A, amendment 1 | 04, 06 |
| Phần B, amendment 1, 2 | 04, 05, 06, 07, 09 |
| Thiết kế P2 (feature, baseline) | 05, 06 |
| Thiết kế P3, P4 (cài đặt, giới hạn) | 05, 06, 09 |
| Data card P1 | 02, 06, 09 |
| Báo cáo P4, `bang-chinh.md`, `phu-luc.md` | 07, 08, 09, phụ lục; số tóm tắt ở 00, 01, 10 |
| `llm-reference.md` | 08 |
| Run E1, E2, P3 final (`table.csv`) | 06, 07, phụ lục |
| Ghi chú đọc toàn văn (`docs/2026-10-23-related-work-v2/`) | 02, 03, 08, 09 |
| `venue-check.md` | 11 |
| Quyết định #11, #12, #14, #15, #17, #19 | 06, 09, 11 |

## Tổng số từ

| Chương | Đích (từ) |
|---|---|
| 00 Tóm tắt | 300 |
| 01 Mở đầu | 1.400 |
| 02 Nền tảng | 1.300 |
| 03 Công trình liên quan | 2.200 |
| 04 Bài toán | 900 |
| 05 Phương pháp | 1.800 |
| 06 Thiết kế thực nghiệm | 2.200 |
| 07 Kết quả | 2.200 |
| 08 Thảo luận | 1.500 |
| 09 Tính hợp lệ | 1.200 |
| 10 Kết luận | 400 |
| 11 Khai báo | 300 |
| Thân bài | 15.700 |
| Phụ lục | 1.500, cộng bảng |
