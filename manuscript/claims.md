# Claim — số được ghim vào hàng nguồn

Mỗi dòng ghim một chuỗi số của bản thảo vào đúng một hàng nguồn (plan `plans/2026-10-23-arxiv-v1.md`, Task 1).

- **Tệp:** tên tệp chứa chuỗi, ví dụ `07-ket-qua.md`.
- **Run:** `e1` (E1, `results/p4-eval/20261022-201757_seed0`), `e2` (E2, `results/p4-latency/20261022-202514_seed0`), `p3` (P3 final, `results/p3-final/20261022-003359_seed0`), `d6` (run mô tả dữ liệu của #22, `results/p1-describe-arxiv/20261023-134848_seed0`), `am3` (E3 của amendment 3, `results/p4-amend3-eval/20261026-113849_seed0`); hoặc đường dẫn một tệp văn bản nguồn, khi đó Mẫu phải có nguyên văn trong tệp đó.
- **Lọc:** các cặp `cột=giá trị` cách nhau bằng dấu chấm phẩy; phải lọc ra đúng 1 hàng của `table.csv`.
- **Mẫu:** chuỗi kỳ vọng; `{cột}` điền 3 chữ số thập phân, `{cột:5}` điền 5 chữ số, `{cột:i}` điền số nguyên có dấu chấm hàng nghìn.

`check_numbers.py` báo lỗi khi lọc không ra đúng 1 hàng, hoặc khi chuỗi kỳ vọng không có trong Tệp. Mọi số ở `00-tom-tat.md`, `01-mo-dau.md`, `10-ket-luan.md` phải có claim; các số chính của chương 07, 08 cũng nên có.

| Tệp | Run | Lọc | Mẫu |
|---|---|---|---|
| brief.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | 49 feature |
| brief.md | docs/2026-10-22-p4-results/report.md |  | CI 95% bootstrap theo cụm task |
| brief.md | e1 | section=metric; method=M1; metric=pfa_run; scope=all; alpha=0.1 | {n_runs:i} run S ({n_tasks:i} task) |
| brief.md | e1 | section=metric; method=M1; metric=detect; scope=all; alpha=0.1 | {n_runs:i} run F⁺ ({n_tasks:i} task) |
| brief.md | e1 | section=metric; method=M1; metric=pfa_run; scope=all; alpha=0.1 | PFA theo run {mean} [{lo}; {hi}] |
| brief.md | e1 | section=metric; method=M1; metric=detect; scope=all; alpha=0.1 | tỷ lệ phát hiện {mean} [{lo}; {hi}] |
| brief.md | docs/2026-10-22-p4-results/report.md |  | p Holm < 0,05 |
| brief.md | e1 | section=test; ref=A4; alpha=0.05 | Δ = {mean} [{lo}; {hi}], p Holm = {p_holm:5} |
| brief.md | e1 | section=test; ref=A4; alpha=0.1 | p Holm = {p_holm:5} |
| brief.md | docs/2026-10-22-p4-results/report.md |  | 2.765 run (119.225 step) |
| brief.md | e2 | section=time_ms; scope=all; metric=total_p95 | p95 {value:2} ms |
| brief.md | e2 | section=time_ms; scope=all; metric=total_p99 | p99 {value:2} ms |
| brief.md | docs/2026-10-22-arxiv-prep/venue-check.md |  | 12 trang |
| brief.md | docs/2026-10-22-arxiv-prep/venue-check.md |  | 220 USD/trang |
| brief.md | docs/2026-10-22-arxiv-prep/venue-check.md |  | 16 trang |
| brief.md | docs/2026-10-22-arxiv-prep/venue-check.md |  | APC 1.450 USD |
| brief.md | docs/2026-10-22-arxiv-prep/design.md |  | 25–35 trang |
| 05-phuong-phap.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | 49 feature |
| 05-phuong-phap.md | docs/2026-10-21-p2-design/design.md |  | 19 feature |
| 05-phuong-phap.md | docs/2026-10-21-p2-design/design.md |  | 8 feature |
| 05-phuong-phap.md | docs/2026-10-21-p2-design/design.md |  | 18 feature |
| 05-phuong-phap.md | docs/2026-10-21-p2-design/design.md |  | 4 feature |
| 05-phuong-phap.md | docs/2026-10-22-p4-design/design.md |  | 12 feature |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | 2.765 run được giữ (S 1.214, F⁺ 1.012, F⁰ 539) |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-20-p1-data-pipeline/data-card.md |  | S 488, F⁺ 205, F⁰ 220 |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-20-p1-data-pipeline/data-card.md |  | 13/33 nhóm |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-20-p1-data-pipeline/data-card.md |  | 3.316 dòng |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-20-p1-data-pipeline/data-card.md |  | 3.302 file |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-20-p1-data-pipeline/data-card.md |  | 197 run |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-20-p1-data-pipeline/preregistration-part-a-amendment-1.md |  | 106 run |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-23-related-work-v2/2604.11641-codetracer.md |  | 3.326 |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-20-p0-probe/report.md |  | 0,825 |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-20-p0-probe/preregistration-part-a.md |  | ngưỡng 0,90 |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | tối đa 30 cấu hình |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | 5 seed (0–4) |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | ⌈0,9·n⌉ |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-21-p2-design/design.md |  | 12 cấu hình |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | n ∈ {20, 50, 100, 200, 500} |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | rút 20 lần |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-22-p4-design/preregistration-part-b-amendment-2.md |  | 100 cặp (seed, lần rút) |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-22-p4-design/preregistration-part-b-amendment-2.md |  | 10.000 lần |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | 100.000 lần |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | 100.001 |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-19-advisor-decisions/decisions.md |  | 5,9–22,8 điểm % |
| 06-thiet-ke-thuc-nghiem.md | docs/2026-10-22-p4-results/report.md |  | i5-8300H, 16 GB RAM |
| 06-thiet-ke-thuc-nghiem.md | d6 | section=tau_check; scope=manifest; metric=tau_gt_step_count | vi phạm τ ≤ `step_count` là {value:i} |
| 06-thiet-ke-thuc-nghiem.md | d6 | section=length; scope=all; metric=F+_median | của run F⁺ là {value:i} |
| 06-thiet-ke-thuc-nghiem.md | d6 | section=length; scope=all; metric=S_median | của run S là {value:i} |
| 06-thiet-ke-thuc-nghiem.md | d6 | section=length; scope=all; metric=F+_q90 | lần lượt là {value:1} |
| 06-thiet-ke-thuc-nghiem.md | d6 | section=length; scope=all; metric=S_q90 | và {value:i} (run |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 15/200 ô |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 1.214 run S (502 task) và 1.012 run F⁺ (271 task) |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | PFA theo run 0,007, phát hiện 0,037 |
| 07-ket-qua.md | e1 | section=metric; method=M1; metric=pfa_task; scope=all; alpha=0.1 | PFA theo trọng số task {mean} [{lo}; {hi}] |
| 07-ket-qua.md | e1 | section=metric; method=M1; metric=detect; scope=all; alpha=0.1 | tỷ lệ phát hiện {mean} [{lo}; {hi}] |
| 07-ket-qua.md | e1 | section=metric; method=M1; metric=pfa_task; scope=all; alpha=0.05 | của M1 là {mean} [{lo}; {hi}] |
| 07-ket-qua.md | e1 | section=metric; method=M1; metric=detect; scope=all; alpha=0.05 | và {mean} [{lo}; {hi}]. |
| 07-ket-qua.md | e1 | section=test; ref=B1; alpha=0.1 | Δ = {mean} [{lo}; {hi}], p Holm = {p_holm:5} |
| 07-ket-qua.md | e1 | section=test; ref=B2; alpha=0.1 | Δ = {mean} [{lo}; {hi}], p Holm = {p_holm:5} |
| 07-ket-qua.md | e1 | section=test; ref=B3; alpha=0.1 | Δ = {mean} [{lo}; {hi}], p Holm = {p_holm:5} |
| 07-ket-qua.md | e1 | section=test; ref=B0; alpha=0.1 | p Holm đều là {p_holm:5} |
| 07-ket-qua.md | e1 | section=test; ref=B0; alpha=0.1 | Δ = {mean} [{lo}; {hi}] với B0 |
| 07-ket-qua.md | e1 | section=test; ref=B4; alpha=0.1 | Δ = {mean} [{lo}; {hi}] với B4 |
| 07-ket-qua.md | e1 | section=test; ref=B4; alpha=0.1 | nhưng p Holm = {p_holm:5}. |
| 07-ket-qua.md | e1 | section=test; ref=B1; alpha=0.05 | B1 (p Holm = {p_holm:5}) |
| 07-ket-qua.md | e1 | section=test; ref=B2; alpha=0.05 | B2 ({p_holm:5}) |
| 07-ket-qua.md | e1 | section=test; ref=B3; alpha=0.05 | B3 ({p_holm:5}) |
| 07-ket-qua.md | e1 | section=test; ref=B4; alpha=0.05 | B4 ({p_holm:5}) |
| 07-ket-qua.md | e1 | section=test; ref=B0; alpha=0.05 | Δ = {mean} [{lo}; {hi}] và p Holm = {p_holm:5} |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 9/56 ô |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 0,069–0,093 |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 0,017–0,044 |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 15–23 task |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 15 run F⁺ (15 task) |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 0,067 tỷ lệ phát hiện |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 674 run F⁺, 231 task |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 1,00000; 1,00000; 1,00000; 0,35700 |
| 07-ket-qua.md | e1 | section=test; ref=A4; alpha=0.05 | Δ = {mean} [{lo}; {hi}], p Holm = {p_holm:5} |
| 07-ket-qua.md | e1 | section=test; ref=A1; alpha=0.05 | A1 (p Holm = {p_holm:5}) |
| 07-ket-qua.md | e1 | section=test; ref=A2; alpha=0.05 | A2 ({p_holm:5}) |
| 07-ket-qua.md | e1 | section=test; ref=A3; alpha=0.05 | A3 ({p_holm:5}) |
| 07-ket-qua.md | e1 | section=rq3a; scope=Terminus2; metric=pfa_task; alpha=0.1 | là {mean} [{lo}; {hi}] |
| 07-ket-qua.md | e1 | section=rq3a; scope=Terminus2; metric=pfa_task; alpha=0.05 | và {mean} [{lo}; {hi}] ở |
| 07-ket-qua.md | e1 | section=rq3a; scope=mini-SWE-agent; metric=pfa_task; alpha=0.1 | là {mean} [{lo}; {hi}] ở |
| 07-ket-qua.md | e1 | section=rq3a; scope=OpenHands; metric=pfa_task; alpha=0.1 | PFA là {mean} ở |
| 07-ket-qua.md | e1 | section=rq3a; scope=OpenHands; metric=pfa_task; alpha=0.05 | và {mean} ở |
| 07-ket-qua.md | e1 | section=rq3a; scope=OpenHands; metric=detect; alpha=0.1 | phát hiện {mean} |
| 07-ket-qua.md | e1 | section=rq3a; scope=OpenHands; metric=detect; alpha=0.05 | và {mean}, |
| 07-ket-qua.md | docs/2026-10-22-p4-design/preregistration-part-b-amendment-2.md |  | 100 cặp (seed, lần rút) |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 0,072–0,097 |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 0,031–0,051 |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 0,074–0,088 |
| 07-ket-qua.md | e1 | section=f1; method=M1; alpha=0.1 | tính trên {n_runs:i} run |
| 07-ket-qua.md | e1 | section=f1; method=M1; alpha=0.1 | ({n_tasks:i} task) |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 0,001–0,004 |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 0,406 |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 0,229 |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 2.765 run (119.225 step) |
| 07-ket-qua.md | e2 | section=time_ms; scope=all; metric=total_p50 | có p50 {value:2} ms |
| 07-ket-qua.md | e2 | section=time_ms; scope=all; metric=total_p95 | p95 {value:2} ms và |
| 07-ket-qua.md | e2 | section=time_ms; scope=all; metric=total_p99 | p99 {value:2} ms mỗi step |
| 07-ket-qua.md | e2 | section=time_ms; scope=all; metric=feature_p95 | feature có p95 {value:2} ms |
| 07-ket-qua.md | e2 | section=time_ms; scope=all; metric=feature_p99 | và p99 {value:2} ms; |
| 07-ket-qua.md | e2 | section=time_ms; scope=all; metric=score_p99 | chấm điểm có p99 {value:2} ms |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 23,6% |
| 07-ket-qua.md | docs/2026-10-22-p4-results/report.md |  | 5,4% |
| 03-cong-trinh-lien-quan.md | docs/2026-10-23-related-work-v2/2604.11641-codetracer.md |  | 15% trajectory |
| 03-cong-trinh-lien-quan.md | docs/2026-10-23-related-work-v2/2604.11641-codetracer.md |  | κ = 0,73 trên nhãn error-critical step |
| 03-cong-trinh-lien-quan.md | docs/2026-10-23-related-work-v2/README.md |  | κ = 0,73 |
| 03-cong-trinh-lien-quan.md | docs/2026-10-23-related-work-v2/2608.15242-longrca-bench.md |  | 310 cặp |
| 03-cong-trinh-lien-quan.md | docs/2026-10-23-related-work-v2/2608.15242-longrca-bench.md |  | khớp chính xác 40,3% |
| 03-cong-trinh-lien-quan.md | docs/2026-10-23-related-work-v2/README.md |  | κ = 0,767 |
| 03-cong-trinh-lien-quan.md | docs/2026-10-23-related-work-v2/2609.02783-earlyeval.md |  | 82,7% |
| 03-cong-trinh-lien-quan.md | docs/2026-10-23-related-work-v2/2609.02783-earlyeval.md |  | 69,0% |
| 03-cong-trinh-lien-quan.md | docs/2026-10-23-related-work-v2/2610.05572-disentangling-task-difficulty.md |  | 99,93% |
| 03-cong-trinh-lien-quan.md | docs/2026-10-23-related-work-v2/2610.17633-executable-prefix-values.md |  | 66% |
| 03-cong-trinh-lien-quan.md | docs/2026-10-23-related-work-v2/README.md |  | 40 trajectory |
| 03-cong-trinh-lien-quan.md | docs/2026-10-23-related-work-v2/README.md |  | 12 dataset |
| 02-nen-tang.md | docs/2026-10-23-related-work-v2/2604.11641-codetracer.md |  | 15% trajectory |
| 02-nen-tang.md | docs/2026-10-23-related-work-v2/2604.11641-codetracer.md |  | κ = 0,73 trên nhãn error-critical step |
| 02-nen-tang.md | docs/2026-10-20-p1-data-pipeline/data-card.md |  | 13/33 nhóm |
| 08-thao-luan.md | e1 | section=test; ref=B0; alpha=0.1 | (p Holm = {p_holm:5} với cả hai) |
| 08-thao-luan.md | e1 | section=test; ref=B4; alpha=0.1 | = {p_holm:5} với cả hai |
| 08-thao-luan.md | e1 | section=test; ref=B4; alpha=0.05 | có ý nghĩa (p Holm = {p_holm:5}) |
| 08-thao-luan.md | e1 | section=test; ref=B0; alpha=0.05 | còn với B0 thì không (p Holm = {p_holm:5}) |
| 08-thao-luan.md | e1 | section=test; ref=A4; alpha=0.05 | Δ = {mean} [{lo}; {hi}], p Holm = {p_holm:5} |
| 08-thao-luan.md | e1 | section=test; ref=A4; alpha=0.1 | ở α = 0,1 thì không (p Holm = {p_holm:5}) |
| 08-thao-luan.md | e1 | section=rq3a; scope=SWE-agent; metric=pfa_task; alpha=0.1 | {mean} [{lo}; {hi}] ở α = 0,1 |
| 08-thao-luan.md | e1 | section=rq3a; scope=SWE-agent; metric=pfa_task; alpha=0.05 | {mean} [{lo}; {hi}] ở α = 0,05 |
| 08-thao-luan.md | e1 | section=rq3a; scope=mini-SWE-agent; metric=pfa_task; alpha=0.05 | với {mean} [{lo}; {hi}] |
| 08-thao-luan.md | docs/2026-10-22-p4-results/report.md |  | 0,072–0,097 |
| 08-thao-luan.md | docs/2026-10-22-p4-results/report.md |  | 0,031–0,051 |
| 08-thao-luan.md | docs/2026-10-22-p4-results/report.md |  | 0,014–0,020 |
| 08-thao-luan.md | e1 | section=metric; method=M1; metric=edd_median; scope=all; alpha=0.1 | M1 là {mean:1} step |
| 08-thao-luan.md | e1 | section=sens5b; method=M1; metric=detect_T_low; scope=all; alpha=0.1 | là {mean} [{lo}; {hi}], |
| 08-thao-luan.md | e1 | section=sens5b; method=M1; metric=detect_T_mid; scope=all; alpha=0.1 | {mean} [{lo}; {hi}] và |
| 08-thao-luan.md | e1 | section=sens5b; method=M1; metric=detect_T_high; scope=all; alpha=0.1 | {mean} [{lo}; {hi}] (độ nhạy 5b) |
| 08-thao-luan.md | e1 | section=metric; method=M1k; metric=detect; scope=all; alpha=0.1 | phát hiện {mean} [{lo}; {hi}] so với |
| 08-thao-luan.md | e1 | section=metric; method=M1; metric=detect; scope=all; alpha=0.1 | {mean} của M1 |
| 08-thao-luan.md | e1 | section=metric; method=M1k; metric=pfa_task; scope=all; alpha=0.1 | PFA theo trọng số task {mean} so với |
| 08-thao-luan.md | e1 | section=metric; method=M1; metric=pfa_task; scope=all; alpha=0.1 | {mean} (chỉ mô tả) |
| 08-thao-luan.md | e1 | section=sens5a; method=M1; metric=detect_b0_silent; scope=all; alpha=0.1 | phát hiện {mean} [{lo}; {hi}] (độ nhạy 5a) |
| 08-thao-luan.md | e1 | section=test; ref=A3; alpha=0.1 | (p Holm = {p_holm:5} ở α = 0,1) |
| 08-thao-luan.md | e1 | section=metric; method=M1; metric=premature; scope=all; alpha=0.1 | ({mean} [{lo}; {hi}] với M1 |
| 08-thao-luan.md | e1 | section=metric; method=A3; metric=premature; scope=all; alpha=0.1 | {mean} [{lo}; {hi}] với A3 |
| 08-thao-luan.md | qcd/p4_eval.py |  | (0; 0,1] |
| 08-thao-luan.md | e1 | section=position; method=M1; metric=S_bin1; scope=all; alpha=0.1 | là {mean}, còn |
| 08-thao-luan.md | e1 | section=position; method=M1; metric=S_bin8; scope=all; alpha=0.1 | cuối là {mean} |
| 08-thao-luan.md | e1 | section=position; method=M1; metric=S_bin9; scope=all; alpha=0.1 | , {mean} và |
| 08-thao-luan.md | e1 | section=position; method=M1; metric=S_bin10; scope=all; alpha=0.1 | {mean} (độ nhạy 9) |
| 08-thao-luan.md | e1 | section=faap; method=M1; metric=detect_terr; scope=all; alpha=0.1 | trên {n_runs:i} run thất bại (F⁺ và F⁰; {n_tasks:i} task) |
| 08-thao-luan.md | e1 | section=faap; method=M1; metric=detect_terr; scope=all; alpha=0.1 | M1 phát hiện {mean} [{lo}; {hi}] số run thất bại |
| 08-thao-luan.md | e1 | section=faap; method=B0; metric=detect_terr; scope=all; alpha=0.1 | so với {mean} [{lo}; {hi}] của B0 |
| 08-thao-luan.md | docs/2026-10-23-related-work-v2/2604.11641-codetracer.md |  | 48,02 |
| 08-thao-luan.md | docs/2026-10-23-related-work-v2/2607.09510-failure-as-a-process.md |  | 18,2% |
| 08-thao-luan.md | docs/2026-10-23-related-work-v2/2607.09510-failure-as-a-process.md |  | 28,8% |
| 08-thao-luan.md | docs/2026-10-23-related-work-v2/2607.09510-failure-as-a-process.md |  | 82% |
| 08-thao-luan.md | docs/2026-10-22-p4-results/llm-reference.md |  | 2.659 |
| 08-thao-luan.md | docs/2026-10-22-p4-results/llm-reference.md |  | 600 trajectory Terminal-Bench |
| 08-thao-luan.md | e1 | section=metric; method=M1; metric=missed; scope=all; alpha=0.1 | (bỏ lỡ {mean} [{lo}; {hi}]) |
| 08-thao-luan.md | e2 | section=time_ms; scope=all; metric=total_p95 | p95 {value:2} ms mỗi step |
| 08-thao-luan.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | p95 ≤ 200 ms |
| 09-tinh-hop-le.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | tối đa 30 cấu hình |
| 09-tinh-hop-le.md | docs/2026-10-23-related-work-v2/2604.11641-codetracer.md |  | 15% trajectory |
| 09-tinh-hop-le.md | docs/2026-10-23-related-work-v2/2604.11641-codetracer.md |  | κ = 0,73 trên nhãn error-critical step |
| 09-tinh-hop-le.md | docs/2026-10-20-p1-data-pipeline/data-card.md |  | 13/33 nhóm |
| 09-tinh-hop-le.md | docs/2026-10-22-p4-results/report.md |  | 0,014–0,020 |
| 09-tinh-hop-le.md | docs/2026-10-23-related-work-v2/2608.02464-dubey.md |  | +0,000 |
| 09-tinh-hop-le.md | docs/2026-10-23-related-work-v2/2608.02464-dubey.md |  | 0,28 |
| 09-tinh-hop-le.md | docs/2026-10-23-related-work-v2/2608.02464-dubey.md |  | 0,59 |
| 09-tinh-hop-le.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | 12 feature |
| 09-tinh-hop-le.md | docs/2026-10-20-p1-data-pipeline/data-card.md |  | 197 run |
| 09-tinh-hop-le.md | docs/2026-10-22-p4-results/report.md |  | 15 run F⁺ (15 task) |
| 09-tinh-hop-le.md | e1 | section=metric; method=M1; metric=pfa_task; scope=SWE-agent; alpha=0.1 | và {n_runs:i} run S |
| 09-tinh-hop-le.md | docs/2026-10-22-p4-results/report.md |  | n = 20 |
| 09-tinh-hop-le.md | docs/2026-10-22-p4-results/report.md |  | 15–23 task |
| 09-tinh-hop-le.md | docs/2026-10-22-p4-results/report.md |  | 15/200 ô |
| 09-tinh-hop-le.md | docs/2026-10-22-p4-results/report.md |  | 10 ô |
| 09-tinh-hop-le.md | docs/2026-10-22-p4-results/report.md |  | 9/56 ô |
| 09-tinh-hop-le.md | docs/2026-10-23-related-work-v2/2608.15242-longrca-bench.md |  | khớp chính xác 40,3% |
| 01-mo-dau.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | 49 feature |
| 01-mo-dau.md | docs/2026-10-22-p4-results/report.md |  | CI 95% bootstrap theo cụm task |
| 01-mo-dau.md | docs/2026-10-22-p4-results/report.md |  | p Holm < 0,05 |
| 01-mo-dau.md | docs/2026-10-22-p4-results/report.md |  | 1.214 run S (502 task) và 1.012 run F⁺ (271 task) |
| 01-mo-dau.md | e1 | section=metric; method=M1; metric=pfa_task; scope=all; alpha=0.1 | PFA theo trọng số task {mean} [{lo}; {hi}] |
| 01-mo-dau.md | e1 | section=metric; method=M1; metric=detect; scope=all; alpha=0.1 | tỷ lệ phát hiện {mean} [{lo}; {hi}] |
| 01-mo-dau.md | e1 | section=test; ref=B0; alpha=0.1 | (p Holm = {p_holm:5} với cả hai) |
| 01-mo-dau.md | e1 | section=test; ref=B4; alpha=0.1 | = {p_holm:5} với cả hai |
| 01-mo-dau.md | e1 | section=test; ref=A4; alpha=0.05 | Δ = {mean} [{lo}; {hi}], p Holm = {p_holm:5} |
| 01-mo-dau.md | e1 | section=test; ref=A4; alpha=0.1 | thì không (p Holm = {p_holm:5}) |
| 01-mo-dau.md | docs/2026-10-22-p4-results/report.md |  | 0,072–0,097 |
| 01-mo-dau.md | docs/2026-10-22-p4-results/report.md |  | 0,014–0,020 |
| 01-mo-dau.md | e1 | section=metric; method=M1; metric=edd_median; scope=all; alpha=0.1 | của M1 là {mean:1} step |
| 01-mo-dau.md | e2 | section=time_ms; scope=all; metric=total_p95 | p95 {value:2} ms mỗi step |
| 10-ket-luan.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | 49 feature |
| 10-ket-luan.md | e1 | section=metric; method=M1; metric=detect; scope=all; alpha=0.1 | M1 phát hiện {mean} số run F⁺ |
| 10-ket-luan.md | e1 | section=metric; method=M1; metric=pfa_task; scope=all; alpha=0.1 | PFA theo trọng số task {mean} mà |
| 10-ket-luan.md | e1 | section=test; ref=A4; alpha=0.05 | (p Holm = {p_holm:5}) |
| 10-ket-luan.md | e1 | section=test; ref=A4; alpha=0.1 | (p Holm = {p_holm:5}) |
| 10-ket-luan.md | docs/2026-10-22-p4-results/report.md |  | 0,072–0,097 |
| 10-ket-luan.md | docs/2026-10-22-p4-results/report.md |  | 0,014–0,020 |
| 10-ket-luan.md | e1 | section=metric; method=M1; metric=edd_median; scope=all; alpha=0.1 | của M1 là {mean:1} step |
| 10-ket-luan.md | e2 | section=time_ms; scope=all; metric=total_p95 | p95 {value:2} ms mỗi step |
| 00-tom-tat.md | docs/2026-10-21-p2-design/preregistration-part-b.md |  | 49 feature |
| 00-tom-tat.md | e1 | section=metric; method=M1; metric=pfa_task; scope=all; alpha=0.1 | PFA {mean} [{lo}; {hi}] |
| 00-tom-tat.md | e1 | section=metric; method=M1; metric=detect; scope=all; alpha=0.1 | tỷ lệ phát hiện {mean} [{lo}; {hi}] |
| 00-tom-tat.md | docs/2026-10-22-p4-results/report.md |  | CI 95% |
| 00-tom-tat.md | e1 | section=test; ref=B0; alpha=0.1 | (p Holm = {p_holm:5} với cả hai) |
| 00-tom-tat.md | e1 | section=test; ref=B4; alpha=0.1 | = {p_holm:5} với cả hai |
| 00-tom-tat.md | docs/2026-10-22-p4-results/report.md |  | 0,072–0,097 |
| 00-tom-tat.md | e2 | section=time_ms; scope=all; metric=total_p95 | p95 {value:2} ms mỗi step |
| phu-luc.md | e1 | section=sens5b; method=M1; scope=all; alpha=0.1; metric=detect_T_low | tam phân vị q1 = {q1:i}, q2 = {q2:i} |
| phu-luc.md | e1 | section=faap; method=M1; scope=all; alpha=0.1; metric=detect_terr | {n_runs:i} run thất bại (F⁺ và F⁰; {n_tasks:i} task) |
| phu-luc.md | e1 | section=faap; scope=all; metric=floor_median | trung vị {mean:i} step |
| phu-luc.md | e1 | section=faap; scope=all; metric=floor_mean | trung bình {mean} |
| phu-luc.md | e1 | section=faap; scope=all; metric=floor_iqr | IQR {mean} trên {n_runs:i} run |
| phu-luc.md | docs/2026-10-22-p4-results/report.md |  | 0,193 |
| 00-tom-tat.md | e1 | section=metric; method=M1; metric=pfa_task; scope=TB; alpha=0.1 | PFA của M1 là {mean}. |
| 01-mo-dau.md | e1 | section=metric; method=M1; metric=pfa_task; scope=TB; alpha=0.1 | PFA theo trọng số task của M1 là {mean} [{lo}; {hi}] |
| 10-ket-luan.md | e1 | section=metric; method=M1; metric=pfa_task; scope=TB; alpha=0.1 | task TB, PFA của M1 là {mean} |
| 09-tinh-hop-le.md | docs/2026-10-20-p0-probe/report.md |  | 35% |
| 00-tom-tat.md | am3 | section=x5; method=M1; ref=M1out; metric=delta_detect; scope=all; alpha=0.1 | run, {mean} [{lo}; {hi}] |
| 01-mo-dau.md | am3 | section=x5; method=M1; ref=M1out; metric=delta_detect; scope=all; alpha=0.1 | là {mean} [{lo}; {hi}] |
| 10-ket-luan.md | am3 | section=x5; method=M1; ref=M1out; metric=delta_detect; scope=all; alpha=0.1 | là {mean} [{lo}; {hi}] |
| 07-ket-qua.md | am3 | section=x1; method=M1; scope=all; alpha=0.1; metric=delta_T_low | Δ_tầng của M1 là {mean} ở tầng thấp |
| 07-ket-qua.md | am3 | section=x1; method=M1; scope=all; alpha=0.1; metric=delta_T_mid | và {mean} ở tầng giữa |
| 07-ket-qua.md | am3 | section=x1; method=B0; scope=all; alpha=0.1; metric=delta_T_mid | và {mean} của B0 (Bảng 12) |
| 07-ket-qua.md | am3 | section=x1; method=M1; scope=all; alpha=0.05; metric=delta_T_low | Δ_tầng của M1 là {mean} [{lo}; {hi}], với CI chứa 0 |
| 07-ket-qua.md | am3 | section=x1; scope=all; metric=median_T; tier=high; pop=F+ | ({mean:i} so với |
| 07-ket-qua.md | am3 | section=x2; method=M1; scope=all; metric=auc_within | A_trong của M1 là {mean}, thấp hơn |
| 07-ket-qua.md | am3 | section=x2; method=M1; scope=all; metric=auc_cross | A_ngoài {mean} [{lo}; {hi}] |
| 07-ket-qua.md | am3 | section=x2; method=B0; scope=all; metric=auc_within | của B0 ({mean}) |
| 07-ket-qua.md | am3 | section=x2; method=M1; scope=all; metric=auc_short | A_ngắn của M1 là {mean}, |
| 07-ket-qua.md | am3 | section=x3; method=M1; scope=all; metric=d | D của M1 là {mean} [{lo}; {hi}] |
| 07-ket-qua.md | am3 | section=x3; method=M1; scope=all; metric=s_fake | τ giả của M1 là {mean} [{lo}; {hi}] |
| 07-ket-qua.md | am3 | section=x4; method=M1; scope=all; alpha=0.1; metric=detect_d-3 | {mean} [{lo}; {hi}] khi d = −3 |
| 07-ket-qua.md | am3 | section=x4; method=M1; scope=all; alpha=0.1; metric=detect_d3 | {mean} [{lo}; {hi}] khi d = +3 |
| 07-ket-qua.md | am3 | section=x5; method=M1; ref=M1out; metric=delta_detect; scope=all; alpha=0.1 | M1-out là {mean} [{lo}; {hi}] |
| 07-ket-qua.md | am3 | section=x5; method=M1; ref=M1out; metric=delta_detect; scope=all; alpha=0.05 | và {mean} [{lo}; {hi}] |
| 07-ket-qua.md | e1 | section=metric; method=M1; metric=premature; scope=all; alpha=0.1 | báo sớm là {mean} với M1 |
| 07-ket-qua.md | am3 | section=x5; method=M1out; scope=all; alpha=0.1; metric=premature | và {mean} với M1-out |
| 07-ket-qua.md | e1 | section=metric; method=M1; metric=f0_alarm; scope=all; alpha=0.1 | báo động trên F⁰ là {mean} và |
| 07-ket-qua.md | am3 | section=x5; method=M1out; scope=all; alpha=0.1; metric=f0_alarm | {mean}; D của M1-out |
| 07-ket-qua.md | am3 | section=x3; method=M1out; scope=all; metric=d | D của M1-out là {mean} [{lo}; {hi}] |
| 08-thao-luan.md | am3 | section=x1; method=M1; scope=all; alpha=0.1; metric=delta_T_low | Δ_tầng của M1 là {mean} [{lo}; {hi}] ở tầng thấp |
| 08-thao-luan.md | am3 | section=x1; method=M1; scope=all; alpha=0.1; metric=delta_T_mid | {mean} [{lo}; {hi}] ở tầng giữa |
| 08-thao-luan.md | am3 | section=x3; method=M1; scope=all; metric=d | cho D = {mean} [{lo}; {hi}] |
| 08-thao-luan.md | am3 | section=x3; method=M1; scope=all; metric=s_fake | run S là {mean} [{lo}; {hi}] |
| 08-thao-luan.md | am3 | section=x2; method=M1; scope=all; metric=auc_within | A_trong của M1 là {mean} [{lo}; {hi}] |
| 08-thao-luan.md | am3 | section=x2; method=M1; scope=all; metric=auc_cross | A_ngoài là {mean} [{lo}; {hi}] |
| 08-thao-luan.md | am3 | section=x2; method=M1; scope=all; metric=auc_short | A_ngắn của M1 là {mean} [{lo}; {hi}] |
| 08-thao-luan.md | am3 | section=x4; method=M1; scope=all; alpha=0.1; metric=detect_d-3 | {mean} [{lo}; {hi}] khi d = −3 |
| 08-thao-luan.md | am3 | section=x4; method=M1; scope=all; alpha=0.1; metric=detect_d3 | {mean} [{lo}; {hi}] khi d = +3 |
| 09-tinh-hop-le.md | am3 | section=x4; method=M1; scope=all; alpha=0.1; metric=premature_d-3 | báo sớm của M1 đi từ {mean} [{lo}; {hi}] |
| 09-tinh-hop-le.md | am3 | section=x4; method=M1; scope=all; alpha=0.1; metric=premature_d3 | tới {mean} [{lo}; {hi}], |
| 09-tinh-hop-le.md | am3 | section=x4; method=M1; scope=all; alpha=0.1; metric=detect_within_3_d-3 | phát hiện-trong-3 từ {mean} [{lo}; {hi}] |
| 09-tinh-hop-le.md | am3 | section=x4; method=M1; scope=all; alpha=0.1; metric=detect_within_3_d3 | tới {mean} [{lo}; {hi}]; X4 |
| 09-tinh-hop-le.md | am3 | section=x3; method=M1; scope=all; metric=d | (D = {mean} [{lo}; {hi}]) |
| 09-tinh-hop-le.md | am3 | section=x5; method=M1; ref=M1out; metric=delta_detect; scope=all; alpha=0.1 | M1-out là {mean} [{lo}; {hi}] |
| 09-tinh-hop-le.md | am3 | section=x5; method=M1; ref=M1out; metric=delta_detect; scope=all; alpha=0.05 | và {mean} [{lo}; {hi}] |
