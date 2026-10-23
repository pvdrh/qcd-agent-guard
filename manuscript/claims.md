# Claim — số được ghim vào hàng nguồn

Mỗi dòng ghim một chuỗi số của bản thảo vào đúng một hàng nguồn (plan `plans/2026-10-23-arxiv-v1.md`, Task 1).

- **Tệp:** tên tệp chứa chuỗi, ví dụ `07-ket-qua.md`.
- **Run:** `e1` (E1, `results/p4-eval/20261022-201757_seed0`), `e2` (E2, `results/p4-latency/20261022-202514_seed0`), `p3` (P3 final, `results/p3-final/20261022-003359_seed0`), `d6` (run mô tả dữ liệu của #22, `results/p1-describe-arxiv/20261023-134848_seed0`); hoặc đường dẫn một tệp văn bản nguồn, khi đó Mẫu phải có nguyên văn trong tệp đó.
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
