"""Hình learning curve của X6 (amendment 7), sinh từ table.csv của run eval; cùng kiểu với Hình 3 (manuscript/scripts/make_figures.py).

Chạy từ gốc repo:
  python -I -X utf8 docs/2026-11-02-learning-curve/hinh_learning_curve.py
Ghi docs/2026-11-02-learning-curve/hinh-learning-curve.svg.
"""
import pathlib
import sys

import pandas as pd

EVAL = "results/amend7-eval/20261102-162639_seed0/table.csv"
E1 = "results/p4-eval/20261022-201757_seed0/table.csv"
OUT = pathlib.Path("docs/2026-11-02-learning-curve/hinh-learning-curve.svg")
FRACS = ((25, "LC25"), (50, "LC50"), (75, "LC75"), (100, "LC100"))
ACCENT, MUTED, RULE = "#b2182b", "#555555", "#bdbdbd"
LEFT, PANEL, GAP, TOP, H = 56, 240, 64, 40, 180
YMIN, YMAX, YTICKS = 0.10, 0.35, (0.10, 0.15, 0.20, 0.25, 0.30, 0.35)


def data(eval_csv, e1_csv):
    """(α → [(tỷ lệ %, mean, lo, hi)], α → detect của B0 ở E1); thiếu hàng thì báo lỗi."""
    t, e = pd.read_csv(eval_csv), pd.read_csv(e1_csv, low_memory=False)
    pts, b0 = {}, {}
    for a in (0.1, 0.05):
        pts[a] = []
        for pct, m in FRACS:
            x = t[(t.metric == "detect") & (t.method == m) & (t.alpha == a)]
            if len(x) != 1:
                raise ValueError(f"{m}/{a}: {len(x)} hàng")
            pts[a].append((pct, *(float(x[c].iloc[0]) for c in ("mean", "lo", "hi"))))
        y = e[(e.section == "metric") & (e.method == "B0") & (e.scope == "all") & (e.metric == "detect") & (e.alpha == a)]
        if len(y) != 1:
            raise ValueError(f"B0/{a}: {len(y)} hàng E1")
        b0[a] = float(y["mean"].iloc[0])
    return pts, b0


def _vi(v):
    return f"{v:g}".replace(".", ",")


def svg(pts, b0):
    """Hai panel cạnh nhau (α = 0,1 trái, α = 0,05 phải): chấm là trung bình 5 seed, vạch đứng là CI 95%, nét đứt là B0."""
    w = LEFT + 2 * PANEL + GAP + 56
    o = [f'<svg viewBox="0 0 {w} {TOP + H + 56}" xmlns="http://www.w3.org/2000/svg" role="img" '
         'aria-labelledby="hinh-lc-title hinh-lc-desc" font-family="Arial, Helvetica, sans-serif" font-size="11">',
         '<title id="hinh-lc-title">Learning curve của M1: tỷ lệ phát hiện theo lượng dữ liệu train</title>',
         '<desc id="hinh-lc-desc">Tỷ lệ phát hiện của M1 (trung bình 5 seed, CI 95%) khi train trên 25, 50, 75 và 100% số task của các fold train, '
         'ở α = 0,1 (trái) và α = 0,05 (phải); đường nét đứt là B0 ở E1. Khám phá, đăng ký sau khi mở fold test.</desc>',
         '<rect width="100%" height="100%" fill="#ffffff"/>']
    sy = lambda v: round(TOP + H - (v - YMIN) / (YMAX - YMIN) * H, 1)
    for j, a in enumerate((0.1, 0.05)):
        x0 = LEFT + j * (PANEL + GAP)
        sx = lambda pct: round(x0 + 20 + (pct - 25) / 75 * (PANEL - 40), 1)
        o.append(f'<text x="{x0}" y="{TOP - 16}" font-weight="700">α = {_vi(a)}</text>')
        for tk in YTICKS:
            o.append(f'<line x1="{x0}" y1="{sy(tk)}" x2="{x0 + PANEL}" y2="{sy(tk)}" stroke="#000000" stroke-opacity="0.08"/>')
            o.append(f'<text x="{x0 - 6}" y="{sy(tk) + 4}" fill="{MUTED}" text-anchor="end">{_vi(round(tk, 2))}</text>')
        o.append(f'<line x1="{x0}" y1="{TOP + H}" x2="{x0 + PANEL}" y2="{TOP + H}" stroke="{RULE}"/>')
        for pct, _ in FRACS:
            o.append(f'<text x="{sx(pct)}" y="{TOP + H + 14}" fill="{MUTED}" text-anchor="middle">{pct}%</text>')
        o.append(f'<text x="{x0 + PANEL / 2}" y="{TOP + H + 32}" fill="{MUTED}" text-anchor="middle">Tỷ lệ task của fold train</text>')
        o.append(f'<line x1="{x0}" y1="{sy(b0[a])}" x2="{x0 + PANEL}" y2="{sy(b0[a])}" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="5,4"/>')
        o.append(f'<text x="{x0 + PANEL + 4}" y="{sy(b0[a]) + 4}" fill="{MUTED}">B0</text>')
        p = pts[a]
        o.append('<polyline fill="none" stroke="{}" stroke-width="2" points="{}"/>'.format(ACCENT, " ".join(f"{sx(q[0])},{sy(q[1])}" for q in p)))
        for pct, mean, lo, hi in p:
            o.append(f'<line x1="{sx(pct)}" y1="{sy(lo)}" x2="{sx(pct)}" y2="{sy(hi)}" stroke="{ACCENT}" stroke-width="1.5"/>')
            o.append(f'<circle cx="{sx(pct)}" cy="{sy(mean)}" r="4" fill="{ACCENT}" stroke="#ffffff" stroke-width="2"/>')
        o.append(f'<text x="{x0 + PANEL + 4}" y="{sy(p[-1][1]) + 4}" fill="#000000">M1</text>')
    o.append(f'<text x="14" y="{TOP + H / 2}" fill="{MUTED}" text-anchor="middle" transform="rotate(-90 14 {TOP + H / 2})">Tỷ lệ phát hiện</text>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


def main():
    OUT.write_text(svg(*data(EVAL, E1)), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
