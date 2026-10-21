"""P2: so hai bảng feature (features.parquet) theo từng dòng (traj_id, k); không đọc cột nhãn. Dùng cho Phần B, điểm 9, 10 và 20.

Chạy từ gốc repo, với hai bảng dựng ở hai commit khác nhau (sha256 phải khớp `outputs_sha256` trong params.json của run):
  python -I -X utf8 docs/2026-10-21-p2-design/scripts/diff_features.py OLD.parquet NEW.parquet
In số dòng đổi theo feature và scaffold, và bảng chéo cũ × mới của p_err, r_path_task, t_fail (-1 = None).
"""
import sys

import pandas as pd

old, new = pd.read_parquet(sys.argv[1]), pd.read_parquet(sys.argv[2])
LABELS = {"pop", "tau", "solved", "incorrect_steps", "label"}
assert not (LABELS & (set(old.columns) | set(new.columns))), "cột nhãn trong bảng feature"
assert list(old.columns) == list(new.columns), (set(old.columns) ^ set(new.columns))
key = ["traj_id", "k"]
assert old[key].equals(new[key])
scaf = old.traj_id.str.split("-", n=1).str[0]
print("rows", len(old), "cols", len(old.columns), "scaffolds", dict(scaf.value_counts()))
for c in old.columns:
    if c in key or c == "time_ms" or old[c].dtype == object:
        continue
    a, b = old[c], new[c]
    d = ~((a == b) | (a.isna() & b.isna()))
    if d.any():
        print(f"{c}: {int(d.sum())} rows changed", dict(scaf[d].value_counts()))
for c in ("p_err", "r_path_task", "t_fail"):
    t = pd.crosstab(old[c].fillna(-1), new[c].fillna(-1))
    print(f"--- {c} old(rows) x new(cols), -1 = None\n{t}")
