"""Hình của bản thảo, sinh từ table.csv của run (plan chương 07, C4; skill dataviz, dạng emphasis cho hình in).

Chạy từ gốc repo:
  python -I -X utf8 manuscript/scripts/make_figures.py
Ghi manuscript/figures/hinh-phat-hien-pfa.svg (Hình 3).
"""
import pathlib
import sys

import pandas as pd

E1 = "results/p4-eval/20261022-201757_seed0/table.csv"
OUT = pathlib.Path("manuscript/figures/hinh-phat-hien-pfa.svg")
METHODS = ("M1", "M2", "B0", "B1", "B2", "B3", "B4", "B1'")
ACCENT, MUTED, RULE = "#b2182b", "#555555", "#bdbdbd"
LEFT, PANEL, GAP, ROW = 70, 240, 40, 20
COLS = (("pfa_task", "PFA theo trọng số task", 0.14, (0, 0.05, 0.1)), ("detect", "Tỷ lệ phát hiện", 0.35, (0, 0.1, 0.2, 0.3)))


def fig3_data(csv):
    """Mỗi (α, phương pháp): PFA theo trọng số task và tỷ lệ phát hiện ở phạm vi gộp, kèm CI (section metric của E1)."""
    t = pd.read_csv(csv, low_memory=False)
    m = t[(t.section == "metric") & (t.scope == "all")]
    rows = []
    for a in (0.1, 0.05):
        for k in METHODS:
            r = {"alpha": a, "method": k}
            for met in ("pfa_task", "detect"):
                x = m[(m.method == k) & (m.alpha == a) & (m.metric == met)]
                if len(x) != 1:
                    raise ValueError(f"{k}/{a}/{met}: {len(x)} hàng")
                r.update({f"{met}_{c}": float(x[c].iloc[0]) for c in ("mean", "lo", "hi")})
            rows.append(r)
    return rows


def _vi(v):
    return f"{v:g}".replace(".", ",")


def svg(rows):
    """Lưới 2 × 2: hàng là α, cột là metric; mỗi phương pháp một dòng, chấm là trung bình, vạch là CI 95%."""
    h = 24 + 2 * 236
    o = [f'<svg viewBox="0 0 640 {h}" xmlns="http://www.w3.org/2000/svg" role="img" '
         'aria-labelledby="hinh-phat-hien-pfa-title hinh-phat-hien-pfa-desc" font-family="Arial, Helvetica, sans-serif" font-size="11">',
         '<title id="hinh-phat-hien-pfa-title">PFA theo trọng số task và tỷ lệ phát hiện, phạm vi gộp</title>',
         '<desc id="hinh-phat-hien-pfa-desc">Trung bình 5 seed và CI 95% của PFA theo trọng số task và tỷ lệ phát hiện cho 8 phương pháp, '
         'ở α = 0,1 (hàng trên) và α = 0,05 (hàng dưới); đường nét đứt là mức α.</desc>',
         '<rect width="100%" height="100%" fill="#ffffff"/>']
    for i, a in enumerate((0.1, 0.05)):
        top = 24 + i * 236
        rows_a = [r for r in rows if r["alpha"] == a]
        o.append(f'<text x="8" y="{top}" font-weight="700">α = {_vi(a)}</text>')
        for j, (met, label, xmax, ticks) in enumerate(COLS):
            x0, y0, axis = LEFT + j * (PANEL + GAP), top + 12, top + 178
            sx = lambda v: round(x0 + v / xmax * PANEL, 1)
            for tk in ticks:
                o.append(f'<line x1="{sx(tk)}" y1="{y0}" x2="{sx(tk)}" y2="{axis}" stroke="#000000" stroke-opacity="0.08"/>')
                o.append(f'<text x="{sx(tk)}" y="{axis + 13}" fill="{MUTED}" text-anchor="middle">{_vi(tk)}</text>')
            o.append(f'<line x1="{x0}" y1="{axis}" x2="{x0 + PANEL}" y2="{axis}" stroke="{RULE}"/>')
            o.append(f'<text x="{x0 + PANEL / 2}" y="{axis + 28}" fill="{MUTED}" text-anchor="middle">{label}</text>')
            if met == "pfa_task":
                o.append(f'<line x1="{sx(a)}" y1="{y0}" x2="{sx(a)}" y2="{axis}" stroke="#000000" stroke-dasharray="3,3"/>')
            for k, r in enumerate(rows_a):
                y = y0 + 10 + k * ROW
                c = ACCENT if r["method"] == "M1" else MUTED
                if j == 0:
                    o.append(f'<text x="{LEFT - 8}" y="{y + 4}" text-anchor="end">{r["method"].replace(chr(39), "′")}</text>')
                o.append(f'<line x1="{sx(r[met + "_lo"])}" y1="{y}" x2="{sx(r[met + "_hi"])}" y2="{y}" stroke="{c}" stroke-width="1.5"/>')
                fill = "#ffffff" if r["method"] == "B1'" else c
                o.append(f'<circle cx="{sx(r[met + "_mean"])}" cy="{y}" r="4" fill="{fill}" stroke="{c}" stroke-width="1.5"/>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


def main():
    OUT.write_text(svg(fig3_data(E1)), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
