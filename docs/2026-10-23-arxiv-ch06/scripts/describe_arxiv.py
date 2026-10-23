"""Run mô tả dữ liệu cho bản arXiv (quyết định #22; plan chương 06, C4 phần 2). Chỉ đọc runs.parquet của P1.

- tau_check: số dòng manifest có τ > step_count (Phần A §5 yêu cầu báo số này);
- length: số run, trung vị và phân vị 90 của số step theo quần thể, trên các run được giữ (`include`), gộp và theo scaffold.
Không đọc dự đoán, ngưỡng hay kết quả của phương pháp nào.

Chạy từ gốc repo:
  python -I -X utf8 docs/2026-10-23-arxiv-ch06/scripts/describe_arxiv.py data/processed/codetracebench-aa213b8
Ghi results/p1-describe-arxiv/YYYYMMDD-HHMMSS_seed0/ gồm params.json, table.csv, env.txt (CLAUDE.md §12).
"""
import hashlib
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
import pandas as pd

from qcd.p3 import ROOT, _git_state, _now, write_run

POPS = ("S", "F+", "F0")


def describe(runs):
    """Các dòng (section, scope, metric, value), cùng dạng với results/p2-design-stats."""
    rows = [{"section": "tau_check", "scope": "manifest", "metric": "tau_gt_step_count",
             "value": int((runs.tau.notna() & (runs.tau > runs.step_count)).sum())}]
    inc = runs[runs.include.astype(bool)]
    for scope, x in [("all", inc)] + list(inc.groupby("agent")):
        for pop in POPS:
            n = x[x["pop"] == pop].n_steps.astype(float)
            rows += [{"section": "length", "scope": scope, "metric": f"{pop}_{m}", "value": v}
                     for m, v in (("n", len(n)), ("median", n.median()), ("q90", round(n.quantile(0.9), 1)))]
    return rows


def main(processed):
    started, start = _now(), _git_state((__file__,))
    path = pathlib.Path(processed, "runs.parquet")
    runs = pd.read_parquet(path, columns=["agent", "pop", "tau", "step_count", "n_steps", "include"])
    params = {"input": str(path), "input_sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "decision": "#22"}
    print(write_run("p1-describe-arxiv", describe(runs), params, started, ROOT / "results", extra=(__file__,), start=start))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
