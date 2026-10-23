# paper_ai

Mã nguồn và tài liệu của một nghiên cứu về phát hiện sớm lỗi của AI coding agent bằng quickest change detection (QCD).

- Detector theo dõi từng bước của một run agent và báo động khi run bắt đầu đi sai.
- Detector nhẹ, không gọi LLM, chạy được ở tầng harness/eval.
- Sản phẩm đích là một plugin Claude Code (hook + skill).
- Dữ liệu chính: CodeTraceBench.

Trạng thái và mọi quyết định thiết kế: `docs/2026-10-19-advisor-decisions/decisions.md`. Plan tổng thể: `plans/2026-10-20-research-plan-codetracebench.md`. Pre-registration: Phần A `docs/2026-10-20-p0-probe/preregistration-part-a.md` (kèm amendment 1), Phần B `docs/2026-10-21-p2-design/preregistration-part-b.md` (chốt 2026-10-21; kèm amendment 1 `docs/2026-10-21-p3-design/preregistration-part-b-amendment-1.md` và amendment 2 `docs/2026-10-22-p4-design/preregistration-part-b-amendment-2.md`).

## Cấu trúc

- `qcd/` — package Python:
  - tải và dựng dữ liệu CodeTraceBench (P1);
  - bộ tính feature, lõi detector (CUSUM, ngưỡng conformal), các baseline (P2);
  - mô hình M1 (LightGBM) và M2 (LR), suy luận GBDT bằng Python thuần, tune và hiệu chỉnh ngưỡng (P3);
  - biến thể M1, RQ3, hàm metric và đánh giá trên fold test (P4).
- `tests/` — test pytest.
- `results/<thí nghiệm>/<YYYYMMDD-HHMMSS>_seed<N>/` — mỗi run gồm:
  - `params.json`: commit code, tham số, sha256 đầu vào và đầu ra;
  - `table.csv`;
  - `env.txt`.
- `docs/` — tài liệu theo ngày: thiết kế, pre-registration, data card, ghi chú validate.
- `plans/` — plan từng giai đoạn.
- `manuscript/` — bản thảo arXiv v1: `vi/` (bản Việt, một file mỗi chương), `scripts/check_numbers.py` (kiểm số liệu và khóa trích dẫn: `python -I -X utf8 manuscript/scripts/check_numbers.py`), `claims.md`, `citations.md`, `refs.bib`, `review-log.md`. Plan: `plans/2026-10-23-arxiv-v1.md`.
- `paper/` — các bài tham khảo gốc.
- `CLAUDE.md` — quy tắc làm việc của dự án.

## Môi trường

- Python 3.10 với numpy, pandas, pyarrow, huggingface_hub, pytest; P3 cần thêm lightgbm 4.6.0 và scikit-learn; P4 cần thêm scipy và psutil.
- ruff 0.15.12 (CLI). Phiên bản được ghim, vì feature lint phụ thuộc vào nó.
- Phiên bản thật của từng run nằm trong `env.txt` của run đó.
- Baseline B3 (Dubey) chạy code gốc của tác giả trong một venv Python 3.13 riêng: xem `docs/2026-10-21-dubey-b3/notes.md`.

## Chạy lại

Dữ liệu không nằm trong repo: `data/raw` và `data/processed` là junction sang ổ khác. Script đọc dữ liệu tải về được chạy với `python -I`.

```
python -I -X utf8 qcd/download.py data/raw/codetracebench
python -I -X utf8 qcd/build.py data/raw/codetracebench data/processed/codetracebench-aa213b8 results/p0-probe/20261020-171655_seed0/runs.csv
python -I -X utf8 qcd/features.py data/processed/codetracebench-aa213b8
python -m pytest -q tests/
```

- `download.py`: tải CodeTraceBench ở revision `aa213b8…` và kiểm sha256.
- `build.py`: dựng bảng run và bảng step (data card: `docs/2026-10-20-p1-data-pipeline/data-card.md`).
- `features.py`: tính 49 feature mỗi step, ghi `features.parquet` và một run trong `results/p2-features`.
- Probe ruff trên đoạn code: `docs/2026-10-21-p2-design/scripts/ruff_fragments.py`.
- Validate baseline FSM trên `nebius/SWE-agent-trajectories`: `docs/2026-10-21-fsm-validation/`.

P3 (tune hai đợt rồi final; `<run đợt N>` là thư mục run do lệnh trước in ra):

```
python -I -X utf8 qcd/p3.py tune 1 --workers 4
python -I -X utf8 qcd/p3.py tune 2 --after results/p3-tune/<run đợt 1> --workers 4
python -I -X utf8 qcd/p3.py final --tune results/p3-tune/<run đợt 1> results/p3-tune/<run đợt 2> --workers 4
```

- `tune 1`: M1, B0, B1 trên inner CV; thoát mã 10 nếu điểm dừng (ii) kích hoạt.
- `tune 2`: M2, B2, B4, B3. Bị ngắt thì chạy lại đúng lệnh, các khối đã xong đọc từ cache.
- `final`: fit theo outer fold, ngưỡng conformal, điểm dừng (i) (thoát mã 11 nếu kích hoạt), parity M1. Dự đoán ghi vào `data/processed/codetracebench-aa213b8/p3/`.
- Thiếu RAM thì giảm `--workers`; số worker không đổi kết quả.
- Đo thời gian và RAM của B3 trước `tune 2`: `docs/2026-10-21-p3-design/scripts/b3_timing.py`.

P4 (dự đoán của biến thể M1 và RQ3, rồi mới đánh giá trên fold test; `<run>` là thư mục run do lệnh trước in ra):

```
python -I -X utf8 qcd/p4.py ablate tune
python -I -X utf8 qcd/p4.py ablate final --tune results/p4-ablate-tune/<run>
python -I -X utf8 qcd/p4.py rq3
python -I -X utf8 qcd/p4_eval.py evaluate --p3-final results/p3-final/<run> --ablate-final results/p4-ablate-final/<run> --rq3 results/p4-rq3/<run>
python -I -X utf8 qcd/p4_eval.py latency --p3-final results/p3-final/<run> --note "<ghi chú về tình trạng máy>"
python -I -X utf8 docs/2026-10-22-p4-design/scripts/render_report.py docs/<ngày>-p4-results results/p4-eval/<run> results/p4-latency/<run>
```

- `ablate tune`, `ablate final`: 6 biến thể M1 (A1–A3, A1e, A1t, M1k). `final` thoát mã 11 nếu điểm dừng (i) kích hoạt ở seed 0.
- `rq3`: leave-one-scaffold-out.
- `ablate tune` và `rq3` bị ngắt thì chạy lại đúng lệnh; các khối tune đã xong đọc từ cache.
- `ablate final` và `rq3` ghi dự đoán vào `data/processed/codetracebench-aa213b8/p4/`.
- `evaluate` (E1) mở fold test, nên chỉ chạy sau khi mọi dự đoán đã đóng băng (design P4 §4.1). Run tự tính lại ngưỡng của P3 và của `ablate final`, và dừng nếu lệch.
- `latency` (E2) phát lại M1 để đo ms mỗi step; chạy khi máy rảnh.
- `render_report.py` sinh `bang-chinh.md` và `phu-luc.md`.

## Dữ liệu bên ngoài

- **CodeTraceBench** (`NJU-LINK/CodeTraceBench`): card ghi license MIT, nhưng file LICENSE trả 404. Chi tiết ở data card.
- **Nhãn Failure-as-a-Process:** repo gốc không có license. Chỉ dùng để đánh giá, không đưa vào repo và không phân phối lại.
