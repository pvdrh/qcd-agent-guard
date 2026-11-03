"""Hình 1 của bản thảo định vị B: đường lời gọi LLM–phát hiện của ba kiểu cổng (M1, ngẫu nhiên, thời gian), hai mức α.

Chạy từ gốc repo:  python -I -X utf8 docs/2026-11-03-manuscript-b/fig_frontier.py
Đọc hàng `frontier`, `metric`, `calls` của results/cascade-post/20261103-162445_seed0 và `metric` của run chính (M1, M1k);
ghi manuscript/en-short/figures/fig-frontier.svg. Màu: slot 1–3 của bảng màu dataviz (đã chạy validate_palette.js, light);
aqua < 3:1 so với nền nên mọi chuỗi có nhãn trực tiếp, marker và kiểu nét riêng.
"""
import math
import pathlib

import pandas as pd

POST = "results/cascade-post/20261103-162445_seed0/table.csv"
EVAL = "results/cascade-eval/20261103-013308_seed0/table.csv"
OUT = pathlib.Path("manuscript/en-short/figures/fig-frontier.svg")
BLUE, ORANGE, AQUA, INK, MUTED, RULE = "#2a78d6", "#eb6834", "#1baf7a", "#1a1a19", "#555555", "#bdbdbd"
LEFT, PANEL, GAP, TOP, H = 56, 270, 64, 58, 210


def data():
    P, E = pd.read_csv(POST), pd.read_csv(EVAL)
    fr = P[P.section == "frontier"]
    out = {}
    for a in (0.1, 0.05):
        f = fr[fr.alpha == a]
        pick = lambda pre: f[f.method.str.match(pre)].sort_values("calls_S")
        cg = [(r.calls_S, r.detect, r.method[1:]) for r in pick(r"C\d").itertuples()]
        gr = [(r.calls_S, r.detect, r.detect_draw_lo, r.detect_draw_hi) for r in pick(r"Grand").itertuples()]
        gt = [(r.calls_S, r.detect) for r in pick(r"Gt\d").itertuples()]
        m = lambda t, meth: float(t[(t.section == "metric") & (t.method == meth) & (t.scope == "all") & (t.metric == "detect") & (t.alpha == a)]["mean"].iloc[0])
        k34 = (float(P[(P.section == "calls") & (P.method == "Gt") & (P.alpha == a) & (P.metric == "calls_S")]["mean"].iloc[0]), m(P, "Gt"))
        gt = sorted(gt + [k34])
        ck = f[f.method == "CK0.5"].iloc[0]
        out[a] = dict(cg=cg, gr=gr, gt=gt, k34=k34, m1=m(E, "M1"), m1k=m(E, "M1k"), ck=(float(ck.calls_S), float(ck.detect)))
    return out


def svg(d):
    w = LEFT + 2 * PANEL + GAP + 96
    o = [f'<svg viewBox="0 0 {w} {TOP + H + 58}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="t d" '
         'font-family="Arial, Helvetica, sans-serif" font-size="11">',
         '<title id="t">LLM calls against detection for three gates</title>',
         '<desc id="d">Detection rate on failed runs against mean LLM calls per successful run, at alpha 0.1 (left) and 0.05 (right), '
         'for the M1 gate over gate levels, a random gate over open probabilities (band: 2.5 to 97.5 percent of 100 draws) and a time gate '
         'over start steps. M1 and M1k use no LLM call; all gates reach the LLM-only monitor L when fully open.</desc>',
         '<rect width="100%" height="100%" fill="#ffffff"/>']
    # chú giải một hàng phía trên hai panel
    lx = LEFT
    for color, dash, mark, text in ((BLUE, "", "c", "M1 gate (γ = 8 … 0)"), (ORANGE, "6,3", "t", "Random gate (q = 0.05 … 0.75; band: 100 draws)"),
                                    (AQUA, "2,3", "d", "Time gate (k₀ = 40 … 1)")):
        y = 14
        o.append(f'<line x1="{lx}" y1="{y}" x2="{lx + 26}" y2="{y}" stroke="{color}" stroke-width="2"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
        mx = lx + 13
        o.append({"c": f'<circle cx="{mx}" cy="{y}" r="4" fill="{color}" stroke="#ffffff" stroke-width="1.5"/>',
                  "t": f'<path d="M{mx},{y - 5} l4.5,8 h-9 z" fill="{color}" stroke="#ffffff" stroke-width="1.5"/>',
                  "d": f'<path d="M{mx},{y - 4} l4,4 l-4,4 l-4,-4 z" fill="{color}" stroke="#ffffff" stroke-width="1.5"/>'}[mark])
        o.append(f'<text x="{lx + 32}" y="{y + 4}" fill="{INK}">{text}</text>')
        lx += 40 + 6.2 * len(text)
    for j, a in enumerate((0.1, 0.05)):
        v = d[a]
        ys = [y for _, y, *_ in v["cg"]] + [y for _, y in v["gt"]] + [x[3] for x in v["gr"]] + [x[2] for x in v["gr"]] + [v["m1"], v["m1k"], v["ck"][1]]
        ymin, ymax = math.floor(min(ys) * 50) / 50, math.ceil(max(ys) * 50) / 50
        xmax = max(c for c, *_ in v["cg"]) * 1.06
        x0 = LEFT + j * (PANEL + GAP)
        sx = lambda c: round(x0 + 12 + c / xmax * (PANEL - 24), 1)
        sy = lambda y: round(TOP + H - (y - ymin) / (ymax - ymin) * H, 1)
        o.append(f'<text x="{x0}" y="{TOP - 14}" font-weight="700" fill="{INK}">α = {a:g}</text>')
        for i in range(int(round((ymax - ymin) / 0.02)) + 1):
            tk = round(ymin + 0.02 * i, 2)
            o.append(f'<line x1="{x0}" y1="{sy(tk)}" x2="{x0 + PANEL}" y2="{sy(tk)}" stroke="#000000" stroke-opacity="0.08"/>')
            o.append(f'<text x="{x0 - 6}" y="{sy(tk) + 4}" fill="{MUTED}" text-anchor="end">{tk:.2f}</text>')
        o.append(f'<line x1="{x0}" y1="{TOP + H}" x2="{x0 + PANEL}" y2="{TOP + H}" stroke="{RULE}"/>')
        for c in range(0, int(xmax) + 1, 5):
            o.append(f'<text x="{sx(c)}" y="{TOP + H + 14}" fill="{MUTED}" text-anchor="middle">{c}</text>')
        o.append(f'<text x="{x0 + PANEL / 2}" y="{TOP + H + 32}" fill="{MUTED}" text-anchor="middle">LLM calls per successful run</text>')
        # dải lần rút của cổng ngẫu nhiên, rồi các đường; nét và marker khác nhau để không chỉ dựa vào màu
        band = [(sx(c), sy(hi)) for c, _, _, hi in v["gr"]] + [(sx(c), sy(lo)) for c, _, lo, _ in reversed(v["gr"])]
        o.append('<polygon fill="{}" fill-opacity="0.15" stroke="none" points="{}"/>'.format(ORANGE, " ".join(f"{x},{y}" for x, y in band)))
        o.append('<polyline fill="none" stroke="{}" stroke-width="2" stroke-dasharray="6,3" points="{}"/>'.format(
            ORANGE, " ".join(f"{sx(c)},{sy(y)}" for c, y, *_ in v["gr"])))
        o.append('<polyline fill="none" stroke="{}" stroke-width="2" stroke-dasharray="2,3" points="{}"/>'.format(
            AQUA, " ".join(f"{sx(c)},{sy(y)}" for c, y in v["gt"])))
        o.append('<polyline fill="none" stroke="{}" stroke-width="2" points="{}"/>'.format(BLUE, " ".join(f"{sx(c)},{sy(y)}" for c, y, _ in v["cg"])))
        for c, y, *_ in v["gr"]:
            o.append(f'<path d="M{sx(c)},{sy(y) - 5} l4.5,8 h-9 z" fill="{ORANGE}" stroke="#ffffff" stroke-width="1.5"/>')
        for c, y in v["gt"]:
            r = 5.5 if (c, y) == v["k34"] else 4
            o.append(f'<path d="M{sx(c)},{sy(y) - r} l{r},{r} l-{r},{r} l-{r},-{r} z" fill="{AQUA}" stroke="#ffffff" stroke-width="1.5"/>')
        for c, y, g in v["cg"]:
            o.append(f'<circle cx="{sx(c)}" cy="{sy(y)}" r="{6 if g == "0.5" else 4}" fill="{BLUE}" stroke="#ffffff" stroke-width="2"/>')
        cx, cy = v["ck"]  # cổng M1k (hậu nghiệm): vòng rỗng
        o.append(f'<circle cx="{sx(cx)}" cy="{sy(cy)}" r="5" fill="#ffffff" stroke="{BLUE}" stroke-width="2"/>')
        o.append(f'<text x="{sx(cx) + 8}" y="{sy(cy) - 6}" fill="{INK}">M1k gate</text>')
        # nhãn trực tiếp
        c5 = [p for p in v["cg"] if p[2] == "0.5"][0]
        o.append(f'<text x="{sx(c5[0]) + 8}" y="{sy(c5[1]) - 9}" fill="{INK}" font-weight="700">γ* = 0.5</text>')
        o.append(f'<text x="{sx(v["k34"][0]) + 8}" y="{sy(v["k34"][1]) + 16}" fill="{INK}">k₀ = 34</text>')
        cl = v["cg"][-1]
        o.append(f'<text x="{sx(cl[0])}" y="{sy(cl[1]) - 9}" fill="{INK}" text-anchor="middle">L</text>')
        for name, y in (("M1", v["m1"]), ("M1k", v["m1k"])):
            fill = INK if name == "M1" else "#ffffff"
            o.append(f'<rect x="{sx(0) - 4}" y="{sy(y) - 4}" width="8" height="8" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
            pos = f'x="{sx(0)}" y="{sy(y) + 17}" text-anchor="middle"'
            o.append(f'<text {pos} fill="{INK}">{name}</text>')
    o.append(f'<text x="14" y="{TOP + H / 2}" fill="{MUTED}" text-anchor="middle" transform="rotate(-90 14 {TOP + H / 2})">Detection rate (F⁺)</text>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(svg(data()), encoding="utf-8", newline="\n")
    print("→", OUT)
