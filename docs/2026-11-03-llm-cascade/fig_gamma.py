"""Hình đường chi phí–phát hiện theo mức cổng γ, sinh từ table.csv của run cascade-eval; cùng kiểu với hình learning curve X6.

Chạy từ gốc repo:
  python -I -X utf8 docs/2026-11-03-llm-cascade/fig_gamma.py results/cascade-eval/<run>
Ghi manuscript/en/figures/fig-gamma-curve.svg.
"""
import json
import math
import pathlib
import sys

import pandas as pd

OUT = pathlib.Path("manuscript/en/figures/fig-gamma-curve.svg")
ACCENT, MUTED, RULE = "#b2182b", "#555555", "#bdbdbd"
LEFT, PANEL, GAP, TOP, H = 60, 260, 70, 40, 200


def data(run):
    """(α → [(γ, calls/run S, mean, lo, hi)] theo calls tăng dần, α → (M1 mean, lo, hi), α → B0 mean, γ*)."""
    t = pd.read_csv(pathlib.Path(run) / "table.csv", low_memory=False)
    prm = json.loads((pathlib.Path(run) / "params.json").read_text(encoding="utf-8"))

    def det(m, a):
        x = t[(t.section == "metric") & (t.method == m) & (t.scope == "all") & (t.metric == "detect") & (t.alpha == a)]
        if len(x) != 1:
            raise ValueError(f"{m}/{a}: {len(x)} hàng")
        return tuple(float(x[c].iloc[0]) for c in ("mean", "lo", "hi"))

    def calls(m, a):
        x = t[(t.section == "cost") & (t.method == m) & (t.alpha == a) & (t["pop"] == "S")]
        if len(x) != 1:
            raise ValueError(f"cost {m}/{a}: {len(x)} hàng")
        return float(x["calls_per_run"].iloc[0])

    pts, m1, b0 = {}, {}, {}
    for a in (0.1, 0.05):
        pts[a] = sorted(((g, calls(f"C{g}", a), *det(f"C{g}", a)) for g in prm["gammas"]), key=lambda p: p[1])
        m1[a], b0[a] = det("M1", a), det("B0", a)[0]
    return pts, m1, b0, prm["gamma_star"]


def svg(pts, m1, b0, gstar):
    lo_all = min(min(p[3] for p in pts[a]) for a in pts) if pts else 0
    lo_all = min(lo_all, *(m1[a][1] for a in m1), *b0.values())
    hi_all = max(max(p[4] for p in pts[a]) for a in pts)
    ymin, ymax = math.floor(lo_all * 20) / 20, math.ceil(hi_all * 20) / 20
    ticks = [round(ymin + 0.05 * i, 2) for i in range(int(round((ymax - ymin) / 0.05)) + 1)]
    xmax = max(max(p[1] for p in pts[a]) for a in pts) * 1.08
    w = LEFT + 2 * PANEL + GAP + 70
    o = [f'<svg viewBox="0 0 {w} {TOP + H + 60}" xmlns="http://www.w3.org/2000/svg" role="img" '
         'aria-labelledby="fig-g-title fig-g-desc" font-family="Arial, Helvetica, sans-serif" font-size="11">',
         '<title id="fig-g-title">Cost–detection trade-off of the gated monitor</title>',
         '<desc id="fig-g-desc">Detection rate on failed runs (mean over 5 seeds, 95% CI) against the mean number of LLM calls per successful run, '
         'for gate levels gamma in {0, 0.5, 1, 2, 4, 8}, at alpha = 0.1 (left) and 0.05 (right). The square at zero calls is M1; '
         'the dashed line is B0; gamma = 0 is the LLM-only monitor L.</desc>',
         '<rect width="100%" height="100%" fill="#ffffff"/>']
    sy = lambda v: round(TOP + H - (v - ymin) / (ymax - ymin) * H, 1)
    for j, a in enumerate((0.1, 0.05)):
        x0 = LEFT + j * (PANEL + GAP)
        sx = lambda c: round(x0 + 10 + c / xmax * (PANEL - 20), 1)
        o.append(f'<text x="{x0}" y="{TOP - 16}" font-weight="700">α = {a:g}</text>')
        for tk in ticks:
            o.append(f'<line x1="{x0}" y1="{sy(tk)}" x2="{x0 + PANEL}" y2="{sy(tk)}" stroke="#000000" stroke-opacity="0.08"/>')
            o.append(f'<text x="{x0 - 6}" y="{sy(tk) + 4}" fill="{MUTED}" text-anchor="end">{tk:.2f}</text>')
        o.append(f'<line x1="{x0}" y1="{TOP + H}" x2="{x0 + PANEL}" y2="{TOP + H}" stroke="{RULE}"/>')
        step = 10 if xmax > 40 else 5
        for c in range(0, int(xmax) + 1, step):
            o.append(f'<text x="{sx(c)}" y="{TOP + H + 14}" fill="{MUTED}" text-anchor="middle">{c}</text>')
        o.append(f'<text x="{x0 + PANEL / 2}" y="{TOP + H + 34}" fill="{MUTED}" text-anchor="middle">LLM calls per successful run</text>')
        o.append(f'<line x1="{x0}" y1="{sy(b0[a])}" x2="{x0 + PANEL}" y2="{sy(b0[a])}" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="5,4"/>')
        o.append(f'<text x="{x0 + PANEL + 4}" y="{sy(b0[a]) + 4}" fill="{MUTED}">B0</text>')
        p = pts[a]
        o.append('<polyline fill="none" stroke="{}" stroke-width="2" points="{}"/>'.format(ACCENT, " ".join(f"{sx(q[1])},{sy(q[2])}" for q in p)))
        for g, c, mean, lo, hi in p:
            o.append(f'<line x1="{sx(c)}" y1="{sy(lo)}" x2="{sx(c)}" y2="{sy(hi)}" stroke="{ACCENT}" stroke-width="1.5"/>')
            r = 6 if g == gstar else 4
            o.append(f'<circle cx="{sx(c)}" cy="{sy(mean)}" r="{r}" fill="{ACCENT}" stroke="#ffffff" stroke-width="2"/>')
            # các γ khác nằm sát nhau → chỉ ghi nhãn L và γ*; thứ tự còn lại nêu trong chú thích hình
            if g == 0:
                o.append(f'<text x="{sx(c)}" y="{sy(lo) + 14}" fill="#000000" text-anchor="middle">L (γ = 0)</text>')
            elif g == gstar:
                o.append(f'<text x="{sx(c) + 9}" y="{sy(mean) + 4}" fill="#000000" font-weight="700">γ* = {g:g}</text>')
        mm, ml, mh = m1[a]
        o.append(f'<line x1="{sx(0)}" y1="{sy(ml)}" x2="{sx(0)}" y2="{sy(mh)}" stroke="#000000" stroke-width="1.5"/>')
        o.append(f'<rect x="{sx(0) - 4}" y="{sy(mm) - 4}" width="8" height="8" fill="#000000" stroke="#ffffff" stroke-width="2"/>')
        o.append(f'<text x="{sx(0)}" y="{sy(mh) - 6}" fill="#000000" text-anchor="middle">M1</text>')
    o.append(f'<text x="14" y="{TOP + H / 2}" fill="{MUTED}" text-anchor="middle" transform="rotate(-90 14 {TOP + H / 2})">Detection rate (F⁺)</text>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


def main(run):
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(svg(*data(run)), encoding="utf-8", newline="\n")
    print("→", OUT)


if __name__ == "__main__":
    main(*sys.argv[1:])
