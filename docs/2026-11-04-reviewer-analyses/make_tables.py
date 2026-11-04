"""In bảng của report.md từ run cascade-rev và kiểm mọi số trong văn bản của report.md (plan 2026-11-04-reviewer-analyses, bước 3).

  python -I -X utf8 docs/2026-11-04-reviewer-analyses/make_tables.py          # in bảng markdown
  python -I -X utf8 docs/2026-11-04-reviewer-analyses/make_tables.py check    # kiểm số trong report.md
"""
import pathlib
import sys

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUN = ROOT / "results/cascade-rev/20261104-094545_seed0/table.csv"
RUNX = ROOT / "results/cascade-revx/20261104-095756_seed0/table.csv"
REPORT = pathlib.Path(__file__).with_name("report.md")
M = ("M1", "M1k", "B0", "L", "L2", "C0.5")
PAIRS = (("L", "M1"), ("C0.5", "M1"), ("L", "M1k"), ("C0.5", "M1k"))

t = pd.read_csv(RUN, keep_default_na=False)
t["a"] = t.alpha.map(lambda v: float(v) if v != "" else float("nan"))
tx = pd.read_csv(RUNX, keep_default_na=False)
tx["a"] = tx.alpha.map(lambda v: float(v) if v != "" else float("nan"))


def f(v):
    s = f"{float(v):.3f}"
    return s.lstrip("-") if float(s) == 0 else s.replace("-", "−")


def ci(r):
    return f"{f(r['mean'])} [{f(r.lo)}, {f(r.hi)}]"


def one(_t=None, **kw):
    x = t if _t is None else _t
    for k, v in kw.items():
        x = x[x.a == v] if k == "alpha" else x[x[k] == v]
    assert len(x) == 1, kw
    return x.iloc[0]


def tables():
    out = []
    for alpha in (0.1, 0.05):
        out.append(f"\n**Phát hiện / PFA theo task, α = {alpha}** (hiệu chỉnh theo scaffold → theo ô)\n")
        out.append("| Detector | Tất cả | TB | SWE |\n|---|---|---|---|")
        for m in M:
            cells = []
            for scope in ("all", "TB", "SWE"):
                g = lambda cal, met: f(one(section="cellcal", calibration=cal, method=m, scope=scope, alpha=alpha, metric=met)["mean"])
                cells.append(f"{g('scaffold', 'detect')} / {g('scaffold', 'pfa_task')} → {g('cell', 'detect')} / {g('cell', 'pfa_task')}")
            out.append(f"| {m} | " + " | ".join(cells) + " |")
    out.append("\n**Δ phát hiện (CI 95% bootstrap theo task)**\n")
    out.append("| α | Tương phản | Phạm vi | Theo scaffold | Theo ô |\n|---|---|---|---|---|")
    for alpha in (0.1, 0.05):
        for m, ref in PAIRS:
            for scope in ("all", "TB", "SWE"):
                g = lambda cal: ci(one(section="cellcal", calibration=cal, method=m, ref=ref, scope=scope, alpha=alpha, metric="delta_detect"))
                out.append(f"| {alpha} | {m} − {ref} | {scope} | {g('scaffold')} | {g('cell')} |")
    out.append("\n**Ô–fold có ngưỡng ∞**\n")
    out.append("| Hiệu chỉnh | α | Ô–fold ∞ | Run F⁺ trong ô ∞ |\n|---|---|---|---|")
    for cal in ("scaffold", "cell"):
        for alpha in (0.1, 0.05):
            r = one(section="cellcal", calibration=cal, alpha=alpha, metric="inf_threshold_cells")
            out.append(f"| {cal} | {alpha} | {int(float(r['mean']))}/{int(float(r.n_cells))} | {int(float(r.fplus_runs_in_inf_cells))} |")
    out.append("\n**Mục B — phát hiện khi không tính báo động trong c bước cuối** (hiệu chỉnh theo scaffold)\n")
    out.append("| Ngưỡng | τ trong vùng loại | α | " + " | ".join(M) + " |\n|---|---|---|" + "---|" * len(M))
    for cut in ("last1", "last3", "last5", "rel10", "rel20"):
        share = f(one(section="late_cut", cut=cut, metric="tau_in_cut_share")["mean"])
        for alpha in (0.1, 0.05):
            vals = [f(one(section="late_cut", cut=cut, method=m, alpha=alpha, metric="detect_before_end")["mean"]) for m in M]
            out.append(f"| {cut} | {share} | {alpha} | " + " | ".join(vals) + " |")
    out.append("\n**Mục B — Δ phát hiện (CI 95%)**\n")
    out.append("| Ngưỡng | α | " + " | ".join(f"{m} − {ref}" for m, ref in PAIRS) + " |\n|---|---|" + "---|" * len(PAIRS))
    for cut in ("last1", "last3", "last5", "rel10", "rel20"):
        for alpha in (0.1, 0.05):
            vals = [ci(one(section="late_cut", cut=cut, method=m, ref=ref, alpha=alpha, metric="delta_detect_before_end")) for m, ref in PAIRS]
            out.append(f"| {cut} | {alpha} | " + " | ".join(vals) + " |")
    out.append("\n**Mục C — Δ phát hiện khi không tính báo động trong c bước cuối, hiệu chỉnh theo ô** (run cascade-revx; phạm vi tất cả / TB)\n")
    out.append("| Ngưỡng | α | Phạm vi | τ trong vùng loại | " + " | ".join(f"{m} − {ref}" for m, ref in PAIRS) + " |\n|---|---|---|---|" + "---|" * len(PAIRS))
    for cut in ("last1", "last3", "last5", "rel10", "rel20"):
        for alpha in (0.1, 0.05):
            for scope in ("all", "TB"):
                share = f(one(tx, scope=scope, cut=cut, metric="tau_in_cut_share")["mean"])
                vals = [ci(one(tx, scope=scope, cut=cut, method=m, ref=ref, alpha=alpha, metric="delta_detect_before_end")) for m, ref in PAIRS]
                out.append(f"| {cut} | {alpha} | {scope} | {share} | " + " | ".join(vals) + " |")
    return "\n".join(out)


def pins():
    """Số trong văn bản (ngoài bảng) → hàng của run."""
    d = lambda cal, m, ref, scope, alpha: ci(one(section="cellcal", calibration=cal, method=m, ref=ref, scope=scope, alpha=alpha, metric="delta_detect"))
    v = lambda cal, m, scope, alpha, met: f(one(section="cellcal", calibration=cal, method=m, scope=scope, alpha=alpha, metric=met)["mean"])
    return [
        d("cell", "L", "M1k", "all", 0.1), d("cell", "L", "M1k", "TB", 0.1), d("scaffold", "L", "M1k", "all", 0.1),
        d("cell", "C0.5", "M1k", "all", 0.1), d("scaffold", "C0.5", "M1k", "all", 0.1), d("cell", "L", "M1k", "all", 0.05),
        d("cell", "L", "M1", "all", 0.1),
        f"M1k {v('scaffold', 'M1k', 'all', 0.1, 'detect')} → {v('cell', 'M1k', 'all', 0.1, 'detect')}",
        f"L {v('scaffold', 'L', 'all', 0.1, 'detect')} → {v('cell', 'L', 'all', 0.1, 'detect')}",
        f"M1 {v('scaffold', 'M1', 'all', 0.1, 'detect')} → {v('cell', 'M1', 'all', 0.1, 'detect')}",
        f"PFA theo task của M1k trên TB là {v('scaffold', 'M1k', 'TB', 0.1, 'pfa_task')}",
        f"trên SWE {v('scaffold', 'M1k', 'SWE', 0.1, 'pfa_task')}",
        f"còn {v('cell', 'M1k', 'TB', 0.1, 'pfa_task')}",
        f"L {v('scaffold', 'L', 'all', 0.1, 'pfa_task')} và M1k {v('scaffold', 'M1k', 'all', 0.1, 'pfa_task')}",
        f"L {v('cell', 'L', 'all', 0.1, 'pfa_task')} và M1k {v('cell', 'M1k', 'all', 0.1, 'pfa_task')}",
        ci(one(section="late_cut", cut="last1", method="L", ref="M1", alpha=0.1, metric="delta_detect_before_end")),
        ci(one(section="late_cut", cut="rel20", method="L", ref="M1k", alpha=0.1, metric="delta_detect_before_end")),
        ci(one(section="late_cut", cut="last5", method="L", ref="M1k", alpha=0.1, metric="delta_detect_before_end")),
        ci(one(tx, scope="all", cut="last3", method="L", ref="M1k", alpha=0.1, metric="delta_detect_before_end")),
        ci(one(tx, scope="all", cut="last3", method="C0.5", ref="M1k", alpha=0.1, metric="delta_detect_before_end")),
        ci(one(tx, scope="TB", cut="last3", method="L", ref="M1k", alpha=0.1, metric="delta_detect_before_end")),
        ci(one(tx, scope="all", cut="rel20", method="L", ref="M1k", alpha=0.1, metric="delta_detect_before_end")),
    ]


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        rep = REPORT.read_text(encoding="utf-8")
        bad = [p for p in pins() if p not in rep]
        tab_bad = [ln for ln in tables().splitlines() if ln.startswith("|") and ln not in rep]
        print(f"số trong văn bản: {len(pins()) - len(bad)}/{len(pins())}; dòng bảng thiếu: {len(tab_bad)}")
        for x in bad + tab_bad:
            print("  ✗", x)
        sys.exit(1 if bad or tab_bad else 0)
    print(tables())
