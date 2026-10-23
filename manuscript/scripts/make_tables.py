"""Sinh bảng của bản thảo từ table.csv của run (design arXiv v1 §5.2; plan chương 06, C4).

Chạy từ gốc repo:
  python -I -X utf8 manuscript/scripts/make_tables.py
Ghi manuscript/tables/bang-du-lieu.md (số run và task theo phạm vi × quần thể, section metric của E1).
"""
import pathlib
import sys

import pandas as pd

E1 = "results/p4-eval/20261022-201757_seed0/table.csv"
OUT = pathlib.Path("manuscript/tables")
POPS = (("pfa_run", "S"), ("detect", "F⁺"), ("f0_alarm", "F⁰"))  # metric có mẫu số là đúng quần thể đó
SCOPES = (("OpenHands", "OpenHands"), ("SWE-agent", "SWE-agent"), ("Terminus2", "Terminus2"),
          ("mini-SWE-agent", "mini-SWE-agent"), ("all", "Gộp"), ("SWE", "SWE"), ("TB", "TB"), ("verified", "`verified`"))


def vi_int(x):
    return f"{int(x):,}".replace(",", ".")


def data_table(csv):
    """Ô = "run (task)"; số đếm phải như nhau ở mọi phương pháp và mức α của cùng (metric, phạm vi)."""
    t = pd.read_csv(csv, low_memory=False)
    m = t[t.section == "metric"]
    rows = ["| Phạm vi | " + " | ".join(p for _, p in POPS) + " |", "|---" * (len(POPS) + 1) + "|"]
    for scope, name in SCOPES:
        cells = []
        for metric, _ in POPS:
            c = m[(m.metric == metric) & (m.scope == scope)][["n_runs", "n_tasks"]].drop_duplicates()
            if len(c) != 1:
                raise ValueError(f"{metric}/{scope}: {len(c)} bộ số đếm khác nhau")
            cells.append(f"{vi_int(c.n_runs.iloc[0])} ({vi_int(c.n_tasks.iloc[0])})")
        rows.append(f"| {name} | " + " | ".join(cells) + " |")
    return "\n".join(rows) + "\n"


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "bang-du-lieu.md").write_text(data_table(E1), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
