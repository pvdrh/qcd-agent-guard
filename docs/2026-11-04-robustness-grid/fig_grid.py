"""Hình lưới độ bền (plan robustness-grid, bước 5): Δ phát hiện của 5 cặp ở 6 điều kiện chính, α = 0,1, hai loại khoảng.

Chạy từ gốc repo:  python -I -X utf8 docs/2026-11-04-robustness-grid/fig_grid.py
Đọc hàng `grid` của results/cascade-grid/20261104-154601_seed0; ghi manuscript/en-short/figures/fig-grid.svg.
Màu: slot 1–2 của bảng màu dataviz (như fig_frontier.py, đã chạy validate_palette.js); nhãn hàng ghi cách hiệu chỉnh nên màu không là mã duy nhất.
"""
import pathlib

import pandas as pd

RUN = "results/cascade-grid/20261104-154601_seed0/table.csv"
OUT = pathlib.Path("manuscript/en-short/figures/fig-grid.svg")
BLUE, ORANGE, INK, MUTED, RULE = "#2a78d6", "#eb6834", "#1a1a19", "#555555", "#bdbdbd"
PAIRS = (("L", "M1k"), ("L2", "M1k"), ("C0.5", "M1k"), ("B0", "M1k"), ("C0.5", "M1"))
ROWS = [(cal, cnt, cut) for cal in ("scaffold", "cell") for cnt, cut in (("all", ""), ("credit", "last3"), ("sym", "last3"))]
ROWN = {"all": "all alarms", "credit": "credit-only", "sym": "symmetric"}
LEFT, PANEL, GAP, TOP, RH, GG = 178, 108, 8, 58, 16, 8
XMIN, XMAX = -0.15, 0.25


def data():
    t = pd.read_csv(RUN, keep_default_na=False)
    g = t[(t.section == "grid") & (t.metric == "delta_detect") & (t.alpha.astype(str) == "0.1")]
    out = {}
    for m, ref in PAIRS:
        for cal, cnt, cut in ROWS:
            r = g[(g.method == m) & (g.ref == ref) & (g.calibration == cal) & (g["count"] == cnt) & (g.cut == cut)]
            assert len(r) == 1, (m, ref, cal, cnt, cut)
            r = r.iloc[0]
            out[(m, ref, cal, cnt)] = tuple(float(r[k]) for k in ("mean", "lo", "hi", "rlo", "rhi"))
    return out


def name(m):
    return 'C<tspan font-size="8" dy="2">0.5</tspan><tspan dy="-2"> </tspan>' if m == "C0.5" else m + " "


def svg(d):
    w = LEFT + 5 * PANEL + 4 * GAP + 6
    yrow = lambda i: TOP + 8 + i * RH + (GG if i >= 3 else 0)
    bottom = yrow(5) + 16
    h = bottom + 34
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="t d" '
         'font-family="Arial, Helvetica, sans-serif" font-size="11">',
         '<title id="t">Robustness grid of detection differences</title>',
         '<desc id="d">Difference in detection rate on failed runs at alpha 0.1 for five pairs of detectors, under per-scaffold and '
         'per-family calibration and three ways of counting alarms near the end of a run; dots are point estimates, thick bars '
         'fixed-threshold 95% intervals and thin bars recalibrating-bootstrap 95% intervals.</desc>',
         '<rect width="100%" height="100%" fill="#ffffff"/>']
    # chú giải một hàng
    lx, ly = LEFT, 14
    o.append(f'<line x1="{lx}" y1="{ly}" x2="{lx + 30}" y2="{ly}" stroke="{INK}" stroke-width="1.5" stroke-opacity="0.55"/>')
    o += [f'<line x1="{x}" y1="{ly - 4}" x2="{x}" y2="{ly + 4}" stroke="{INK}" stroke-width="1.5"/>' for x in (lx, lx + 30)]
    o.append(f'<line x1="{lx + 7}" y1="{ly}" x2="{lx + 23}" y2="{ly}" stroke="{INK}" stroke-width="4.5"/>')
    o.append(f'<circle cx="{lx + 15}" cy="{ly}" r="4" fill="{INK}" stroke="#ffffff" stroke-width="1.5"/>')
    o.append(f'<text x="{lx + 38}" y="{ly + 4}" fill="{INK}">Δ detection; thick: fixed-threshold 95% CI; thin, capped: recalibrating bootstrap 95% interval</text>')
    for k, (color, text) in enumerate(((BLUE, "calibrated per scaffold"), (ORANGE, "calibrated per scaffold and task family"))):
        x = LEFT + k * 190
        o.append(f'<rect x="{x}" y="{ly + 14}" width="10" height="10" fill="{color}"/>')
        o.append(f'<text x="{x + 16}" y="{ly + 23}" fill="{INK}">{text}</text>')
    # nhãn hàng
    for i, (cal, cnt, _) in enumerate(ROWS):
        lab = ("Per scaffold" if cal == "scaffold" else "Per family") + f" · {ROWN[cnt]}"
        o.append(f'<text x="{LEFT - 8}" y="{yrow(i) + 4}" fill="{INK}" text-anchor="end">{lab}</text>')
    for j, (m, ref) in enumerate(PAIRS):
        x0 = LEFT + j * (PANEL + GAP)
        sx = lambda v: round(x0 + (min(max(v, XMIN), XMAX) - XMIN) / (XMAX - XMIN) * PANEL, 1)
        o.append(f'<text x="{x0 + PANEL / 2}" y="{TOP - 8}" font-weight="700" fill="{INK}" text-anchor="middle">{name(m)}− {ref}</text>')
        for tk in (-0.1, 0.0, 0.1, 0.2):
            o.append(f'<line x1="{sx(tk)}" y1="{TOP}" x2="{sx(tk)}" y2="{bottom}" stroke="#000000" stroke-opacity="{0.45 if tk == 0 else 0.08}"/>')
            o.append(f'<text x="{sx(tk)}" y="{bottom + 13}" fill="{MUTED}" text-anchor="middle" font-size="10">{f"{tk:g}".replace("-", "−")}</text>')
        o.append(f'<line x1="{x0}" y1="{bottom}" x2="{x0 + PANEL}" y2="{bottom}" stroke="{RULE}"/>')
        for i, (cal, cnt, _) in enumerate(ROWS):
            mean, lo, hi, rlo, rhi = d[(m, ref, cal, cnt)]
            c, y = (BLUE if cal == "scaffold" else ORANGE), yrow(i)
            o.append(f'<line x1="{sx(rlo)}" y1="{y}" x2="{sx(rhi)}" y2="{y}" stroke="{c}" stroke-width="1.5" stroke-opacity="0.7"/>')
            for e in (rlo, rhi):  # đầu mút: phân biệt với vạch dày khi in nhỏ
                o.append(f'<line x1="{sx(e)}" y1="{y - 4}" x2="{sx(e)}" y2="{y + 4}" stroke="{c}" stroke-width="1.5"/>')
            o.append(f'<line x1="{sx(lo)}" y1="{y}" x2="{sx(hi)}" y2="{y}" stroke="{c}" stroke-width="4.5"/>')
            o.append(f'<circle cx="{sx(mean)}" cy="{y}" r="4" fill="{c}" stroke="#ffffff" stroke-width="1.5"/>')
    o.append(f'<text x="{LEFT + (5 * PANEL + 4 * GAP) / 2}" y="{bottom + 28}" fill="{MUTED}" text-anchor="middle">'
             'Difference in detection rate on F⁺ runs (α = 0.1)</text>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    d = data()
    assert all(XMIN <= v <= XMAX for vals in d.values() for v in vals), "giá trị ngoài trục"
    OUT.write_text(svg(d), encoding="utf-8", newline="\n")
    print("→", OUT)
