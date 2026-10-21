# paper_ai

Mã nguồn và tài liệu của một nghiên cứu về phát hiện sớm lỗi của AI coding agent bằng quickest change detection (QCD).

- Detector theo dõi từng bước của một run agent và báo động khi run bắt đầu đi sai.
- Detector nhẹ, không gọi LLM, chạy được ở tầng harness/eval.
- Sản phẩm đích là một plugin Claude Code (hook + skill).
- Dữ liệu chính: CodeTraceBench.

Trạng thái và mọi quyết định thiết kế: `docs/2026-10-19-advisor-decisions/decisions.md`. Plan tổng thể: `plans/2026-10-20-research-plan-codetracebench.md`. Pre-registration: Phần A `docs/2026-10-20-p0-probe/preregistration-part-a.md` (kèm amendment 1), Phần B `docs/2026-10-21-p2-design/preregistration-part-b.md` (chốt 2026-10-21; kèm amendment 1 `docs/2026-10-21-p3-design/preregistration-part-b-amendment-1.md`).

## Cấu trúc

- `qcd/` — package Python:
  - tải và dựng dữ liệu CodeTraceBench (P1);
  - bộ tính feature, lõi detector (CUSUM, ngưỡng conformal), các baseline (P2);
  - mô hình M1 (LightGBM) và M2 (LR), suy luận GBDT bằng Python thuần, tune và hiệu chỉnh ngưỡng (P3).
- `tests/` — test pytest.
- `results/<thí nghiệm>/<YYYYMMDD-HHMMSS>_seed<N>/` — mỗi run gồm:
  - `params.json`: commit code, tham số, sha256 đầu vào và đầu ra;
  - `table.csv`;
  - `env.txt`.
- `docs/` — tài liệu theo ngày: thiết kế, pre-registration, data card, ghi chú validate.
- `plans/` — plan từng giai đoạn.
- `paper/` — các bài tham khảo gốc.
- `CLAUDE.md` — quy tắc làm việc của dự án.

## Môi trường

- Python 3.10 với numpy, pandas, pyarrow, huggingface_hub, pytest; P3 cần thêm lightgbm 4.6.0 và scikit-learn.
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

## Dữ liệu bên ngoài

- **CodeTraceBench** (`NJU-LINK/CodeTraceBench`): card ghi license MIT, nhưng file LICENSE trả 404. Chi tiết ở data card.
- **Nhãn Failure-as-a-Process:** repo gốc không có license. Chỉ dùng để đánh giá, không đưa vào repo và không phân phối lại.
