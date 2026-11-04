"""In bảng của report.md từ run cascade-grid và kiểm số trong report.md (plans/2026-11-04-robustness-grid.md, bước 4).

  python -I -X utf8 docs/2026-11-04-robustness-grid/make_tables.py          # in bảng markdown và kết quả quy tắc R1–R3
  python -I -X utf8 docs/2026-11-04-robustness-grid/make_tables.py check    # kiểm số trong report.md
"""
import pathlib
import sys

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUN = ROOT / "results/cascade-grid/20261104-154601_seed0"
REPORT = pathlib.Path(__file__).with_name("report.md")
M = ("M1", "M1k", "B0", "L", "L2", "C0.5")
PAIRS = (("L", "M1"), ("L2", "M1"), ("C0.5", "M1"), ("L", "M1k"), ("L2", "M1k"), ("C0.5", "M1k"), ("B0", "M1k"))
PRIMARY = [(cal, cnt, cut) for cal in ("scaffold", "cell") for cnt, cut in (("all", ""), ("credit", "last3"), ("sym", "last3"))]
CUTS = ("last1", "last3", "last5", "rel10", "rel20")
CALN = {"scaffold": "theo scaffold", "cell": "theo ô"}
CNTN = {"all": "mọi báo động", "credit": "credit-only", "sym": "đối xứng"}

t = pd.read_csv(RUN / "table.csv", keep_default_na=False)
t["a"] = t.alpha.map(lambda v: float(v) if v != "" else float("nan"))


def f(v):
    s = f"{float(v):.3f}"
    return s.lstrip("-") if float(s) == 0 else s.replace("-", "−")


def one(**kw):
    x = t
    for k, v in kw.items():
        x = x[x.a == v] if k == "alpha" else x[x[k] == v]
    assert len(x) == 1, (kw, len(x))
    return x.iloc[0]


def gd(m, ref, alpha, cal, cnt, cut):
    return one(section="grid", method=m, ref=ref, alpha=alpha, calibration=cal, count=cnt, cut=cut, metric="delta_detect")


def cell(r):
    return f"{f(r['mean'])} [{f(r.lo)}, {f(r.hi)}] / [{f(r.rlo)}, {f(r.rhi)}]"


def both(r, sign):
    """Δ cùng dấu `sign` và cả khoảng ngưỡng cố định lẫn khoảng hiệu chỉnh lại loại 0."""
    return (float(r["mean"]) > 0 and float(r.lo) > 0 and float(r.rlo) > 0) if sign > 0 else (float(r["mean"]) < 0 and float(r.hi) < 0 and float(r.rhi) < 0)


def rule(m, ref, alpha):
    """Quy tắc đọc của plan §4 trên 6 điều kiện chính: R1 hơn bền, R2 kém bền, R3 trái dấu giữa các điều kiện, '—' cùng dấu nhưng không bền."""
    rs = [gd(m, ref, alpha, *p) for p in PRIMARY]
    if all(both(r, 1) for r in rs):
        return "R1"
    if all(both(r, -1) for r in rs):
        return "R2"
    signs = {float(r["mean"]) > 0 for r in rs if float(r["mean"]) != 0}
    return "R3" if len(signs) == 2 else "—"


def tables():
    out = [f"Run: `{RUN.relative_to(ROOT).as_posix()}`\n"]
    for alpha in (0.1, 0.05):
        out.append(f"\n**Bảng 1 (α = {alpha}). Δ phát hiện ở 6 điều kiện chính** — mỗi ô: Δ [khoảng ngưỡng cố định] / [khoảng hiệu chỉnh lại]\n")
        out.append("| Cặp | " + " | ".join(f"{CALN[c]}, {CNTN[n]}" for c, n, _ in PRIMARY) + " | Quy tắc |")
        out.append("|---|" + "---|" * (len(PRIMARY) + 1))
        for m, ref in PAIRS:
            out.append(f"| {m} − {ref} | " + " | ".join(cell(gd(m, ref, alpha, *p)) for p in PRIMARY) + f" | {rule(m, ref, alpha)} |")
    for alpha in (0.1, 0.05):
        out.append(f"\n**Bảng 2 (α = {alpha}). Phát hiện và PFA theo task (điểm; PFA kèm khoảng hiệu chỉnh lại)**\n")
        out.append("| Detector | " + " | ".join(f"{CALN[c]}, {CNTN[n]}" for c, n, _ in PRIMARY) + " |")
        out.append("|---|" + "---|" * len(PRIMARY))
        for m in M:
            cs = []
            for c, n, cut in PRIMARY:
                d = one(section="grid", method=m, ref="", alpha=alpha, calibration=c, count=n, cut=cut, metric="detect")
                p = one(section="grid", method=m, ref="", alpha=alpha, calibration=c, count=n, cut=cut, metric="pfa_task")
                cs.append(f"{f(d['mean'])} / {f(p['mean'])} [{f(p.rlo)}, {f(p.rhi)}]")
            out.append(f"| {m} | " + " | ".join(cs) + " |")
    out.append("\n**Bảng 3. Độ nhạy theo mốc cắt** — Δ; `*` khi cả hai loại khoảng loại 0 (cùng dấu với Δ)\n")
    out.append("| α | Cặp | Hiệu chỉnh | Cách đếm | " + " | ".join(CUTS) + " |")
    out.append("|---|---|---|---|" + "---|" * len(CUTS))
    for alpha in (0.1, 0.05):
        for m, ref in PAIRS:
            for cal in ("scaffold", "cell"):
                for cnt in ("credit", "sym"):
                    cs = []
                    for cut in CUTS:
                        r = gd(m, ref, alpha, cal, cnt, cut)
                        cs.append(f(r["mean"]) + ("*" if both(r, 1 if float(r["mean"]) > 0 else -1) else ""))
                    out.append(f"| {alpha} | {m} − {ref} | {CALN[cal]} | {CNTN[cnt]} | " + " | ".join(cs) + " |")
    out.append("\n**Bảng 4. Tỷ lệ báo động nhầm trên run S rơi vào c bước cuối** (ngưỡng của mọi báo động; trung bình 5 seed)\n")
    out.append("| α | Hiệu chỉnh | Detector | " + " | ".join(CUTS) + " |")
    out.append("|---|---|---|" + "---|" * len(CUTS))
    for alpha in (0.1, 0.05):
        for cal in ("scaffold", "cell"):
            for m in M:
                out.append(f"| {alpha} | {CALN[cal]} | {m} | " + " | ".join(f(one(section="fa_end", calibration=cal, method=m, alpha=alpha, cut=c)["mean"]) for c in CUTS) + " |")
    out.append("\n**Bảng 5. Oracle khớp PFA đúng β trong từng ô (seed, fold, scaffold, họ task)** — phát hiện; Δ của các cặp\n")
    out.append("| β | " + " | ".join(M) + " | " + " | ".join(f"{m} − {r}" for m, r in PAIRS) + " |")
    out.append("|---|" + "---|" * (len(M) + len(PAIRS)))
    for b in (0.05, 0.1):
        d = {m: float(one(section="oracle_cell", method=m, alpha=b)["detect"]) for m in M}
        out.append(f"| {b} | " + " | ".join(f(d[m]) for m in M) + " | " + " | ".join(f(d[m] - d[r]) for m, r in PAIRS) + " |")
    out.append("\n**Bảng 6. Lần rút bootstrap có ngưỡng vô hạn** (tỷ lệ trên lần rút × ô–fold × seed)\n")
    out.append("| Hiệu chỉnh | α = 0.1 | α = 0.05 |\n|---|---|---|")
    for cal in ("scaffold", "cell"):
        out.append(f"| {CALN[cal]} | " + " | ".join(f(one(section="inf_draws", calibration=cal, alpha=a)["mean"]) for a in (0.1, 0.05)) + " |")
    return "\n".join(out)


def pins():
    """(chuỗi trong report.md, đúng/sai): mục 1–3 của báo cáo."""
    nm = lambda m: "$C_{0.5}$" if m == "C0.5" else m
    c = lambda m, ref, a, cal, cnt, cut="last3": cell(gd(m, ref, a, cal, cnt, cut if cnt != "all" else ""))
    mean = lambda m, ref, a, cal, cnt, cut="last3": f(gd(m, ref, a, cal, cnt, cut if cnt != "all" else "")["mean"])
    orc = lambda m, b: float(one(section="oracle_cell", method=m, alpha=b)["detect"])
    od = lambda m, r, b: f(orc(m, b) - orc(r, b))
    fa = lambda m: f(one(section="fa_end", calibration="scaffold", method=m, alpha=0.1, cut="last3")["mean"])
    inf = lambda cal, a: f"{100 * float(one(section='inf_draws', calibration=cal, alpha=a)['mean']):.1f}%"
    flips = {a: [(m, r, cal) for m, r in PAIRS for cal in ("scaffold", "cell")
                 if (float(gd(m, r, a, cal, "credit", "last3")["mean"]) > 0) != (float(gd(m, r, a, cal, "sym", "last3")["mean"]) > 0)] for a in (0.1, 0.05)}
    lm05 = [gd("L", "M1k", 0.05, *q) for q in PRIMARY]
    out = [(f"| {nm(m)} − {ref} | {rule(m, ref, 0.1)} | {rule(m, ref, 0.05)} |", True) for m, ref in PAIRS]
    out += [("Không cặp nào đạt R1 hay R2.", all(rule(m, r, a) not in ("R1", "R2") for m, r in PAIRS for a in (0.1, 0.05)))]
    out += [(c("C0.5", "M1", 0.1, "scaffold", "credit"), True), (c("C0.5", "M1", 0.1, "scaffold", "sym"), True),
            (c("C0.5", "M1", 0.1, "cell", "all"), True), (c("C0.5", "M1", 0.1, "cell", "credit"), True), (c("C0.5", "M1", 0.1, "cell", "sym"), True),
            ("Cả 6 ước lượng điểm đều dương", all(float(gd("C0.5", "M1", 0.1, *q)["mean"]) > 0 for q in PRIMARY)),
            (c("L", "M1k", 0.1, "scaffold", "credit"), True), (c("L", "M1k", 0.1, "cell", "all"), True),
            ("không điều kiện chính nào có khoảng hiệu chỉnh lại của L − M1k loại 0",
             all(float(r.rlo) <= 0 <= float(r.rhi) for r in (gd("L", "M1k", 0.1, *q) for q in PRIMARY))),
            (c("L2", "M1k", 0.1, "cell", "all"), True), (c("L2", "M1k", 0.05, "cell", "all"), True),
            (c("L2", "M1k", 0.1, "cell", "credit"), True), (c("L2", "M1k", 0.1, "cell", "sym"), True),
            (f'{mean("L2", "M1k", 0.1, "scaffold", "all")}, {mean("L2", "M1k", 0.1, "scaffold", "credit")} và {mean("L2", "M1k", 0.1, "scaffold", "sym")}', True),
            (c("B0", "M1k", 0.1, "scaffold", "all"), True), (c("B0", "M1k", 0.1, "cell", "all"), True),
            (f'L − M1k = {od("L", "M1k", 0.1)}, L2 − M1k = {od("L2", "M1k", 0.1)}, $C_{{0.5}}$ − M1k = {od("C0.5", "M1k", 0.1)}', True),
            (f'lần lượt {od("L", "M1k", 0.05)}, {od("L2", "M1k", 0.05)}, {od("C0.5", "M1k", 0.05)}', True),
            (f'B0 − M1k là {od("B0", "M1k", 0.1)} và {od("B0", "M1k", 0.05)}', True),
            (f'({od("C0.5", "M1k", 0.1)} ở β = 0,1, so với {mean("C0.5", "M1k", 0.1, "cell", "all")} khi hiệu chỉnh theo ô)', True),
            (f'theo scaffold: {mean("L", "M1k", 0.1, "scaffold", "sym")} so với {mean("L", "M1k", 0.1, "scaffold", "credit")}', True),
            (f'theo ô: {mean("L", "M1k", 0.1, "cell", "sym")} so với {mean("L", "M1k", 0.1, "cell", "credit")}', True),
            ("Ở c = 3 và α = 0,1, không cặp nào đổi dấu giữa hai thước đo.", flips[0.1] == []),
            ("hai cặp theo ô đổi dấu: $C_{0.5}$ − M1 và $C_{0.5}$ − M1k, cả hai có |Δ| ≤ 0.015",
             flips[0.05] == [("C0.5", "M1", "cell"), ("C0.5", "M1k", "cell")]
             and all(abs(float(gd(m, r, 0.05, cal, k, "last3")["mean"])) <= 0.015 for m, r, cal in flips[0.05] for k in ("credit", "sym"))),
            (f'L {fa("L")}, L2 {fa("L2")}, $C_{{0.5}}$ {fa("C0.5")}', True), (f'M1 {fa("M1")}, M1k {fa("M1k")}, B0 {fa("B0")}', True),
            ("L thấp hơn M1k ở cả 6 điều kiện chính về ước lượng điểm, nhưng chỉ 2 trong 6 có hai loại khoảng loại 0",
             all(float(r["mean"]) < 0 for r in lm05) and sum(both(r, -1) for r in lm05) == 2),
            (c("L", "M1k", 0.05, "scaffold", "credit"), True), (c("L", "M1k", 0.05, "scaffold", "sym"), True),
            (f'{inf("cell", 0.05)} số tổ hợp', True), (f'theo scaffold là {inf("scaffold", 0.05)}', True),
            (f'tỷ lệ này là {inf("cell", 0.1)} theo ô và {inf("scaffold", 0.1)} theo scaffold', True)]
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        txt = REPORT.read_text(encoding="utf-8")
        bad = [s for s, ok in pins() if s not in txt or not ok]
        print(f"kiểm {len(pins())} mục; sai hoặc không thấy: {len(bad)}")
        for s in bad:
            print("  ", s)
    else:
        print(tables())
