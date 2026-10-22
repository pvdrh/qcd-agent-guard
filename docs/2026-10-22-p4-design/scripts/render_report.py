"""Sinh bảng chính và phụ lục của báo cáo P4 từ table.csv của run E1 (và E2), theo danh sách bảng chốt ở design P4 §4.7.

Chạy từ gốc repo (chỉ đọc results/):
  python -I -X utf8 docs/2026-10-22-p4-design/scripts/render_report.py <thư mục ra> results/p4-eval/<run> [results/p4-latency/<run>]
Ghi <thư mục ra>/bang-chinh.md và <thư mục ra>/phu-luc.md. Danh sách bảng cố định trong file này và được commit trước run E1.
"""
import pathlib
import sys

import pandas as pd

RQ2 = ["M1", "M2", "B0", "B1", "B2", "B3", "B4", "B1'"]
RQ1 = ["M1", "A1", "A2", "A3", "A4", "A1e", "A1t", "M1k"]
AGENTS = ["OpenHands", "SWE-agent", "Terminus2", "mini-SWE-agent"]
APPENDIX = ["metric", "cp", "edd_paired", "pfa_expected", "sens1", "sens2", "sens5a", "sens5b", "sens6", "faap", "position", "f1", "rq3_n", "rq3a", "oracle"]


def seed(r, i):
    return "" if pd.isna(r.get(f"s{i}")) else f"{r[f's{i}']:.3f}"


def fmt(r):
    """mean ± sd [lo; hi]; ô không xác định ghi số seed xác định và giá trị từng seed (P4-D10)."""
    if r is None:
        return "—"
    if pd.isna(r.get("mean")):
        k = r.get("n_seeds_defined")
        return "—" if pd.isna(k) else f"không xác định ({int(k)}/5 seed: {'; '.join(seed(r, i) or '—' for i in range(5))})"
    s = f"{r['mean']:.3f}" + (f" ± {r['sd']:.3f}" if not pd.isna(r.get("sd")) else "")
    return s + (f" [{r['lo']:.3f}; {r['hi']:.3f}]" if not pd.isna(r.get("lo")) else "")


def pick(t, **kw):
    m = t
    for k, v in kw.items():
        m = m[m[k].isna()] if v is None else m[m[k] == v]
    return None if m.empty else m.iloc[0].to_dict()


def table(header, rows):
    return "\n".join(["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows]) + "\n"


def main_tables(t, ev, lat):
    out, src = [], f"Nguồn: `{ev}/table.csv`."
    met = t[t.section == "metric"]
    cols = ["pfa_run", "pfa_task", "detect", "premature", "missed", "edd_median"]
    for alpha in (0.1, 0.05):
        out.append(f"## Bảng 1 — RQ2, phạm vi gộp, α = {alpha}\n\n{src}\n\n" + table(
            ["Phương pháp", *cols], [[m, *(fmt(pick(met, method=m, scope="all", alpha=alpha, metric=c)) for c in cols)] for m in RQ2]))
    tst = t[t.section == "test"]
    out.append(f"## Bảng 2 — Kiểm định (hoán vị đổi dấu ở mức task, Holm trong họ)\n\n{src}\n\n" + table(
        ["Họ", "So với", "Phạm vi", "Δ tỷ lệ phát hiện [CI]", "Thống kê", "p", "p Holm"],
        [[r.family, r.ref, r.scope, fmt(r._asdict()), f"{r.stat:.3f}", f"{r.p:.5f}", f"{r.p_holm:.5f}"] for r in tst.itertuples(index=False)]))
    exp = t[t.section == "pfa_expected"]
    for alpha in (0.1, 0.05):
        rows = [[m, *(fmt(pick(met, method=m, scope=a, alpha=alpha, metric=c)) for a in AGENTS for c in ("pfa_task", "detect"))] for m in RQ2]
        rows.append(["kỳ vọng 1 − r/(n+1)", *(x for a in AGENTS for x in (fmt(pick(exp, scope=a, alpha=alpha)), ""))])
        out.append(f"## Bảng 3 — RQ2 theo scaffold, α = {alpha}\n\n{src}\n\n" + table(
            ["Phương pháp", *(f"{a}: {c}" for a in AGENTS for c in ("pfa_task", "detect"))], rows))
    for alpha in (0.1, 0.05):
        out.append(f"## Bảng 4 — RQ1, α = {alpha}\n\n{src} A1 được kiểm định trên phạm vi G3.\n\n" + table(
            ["Biến thể", "detect (gộp)", "pfa_task (gộp)", "detect (G3)", "pfa_task (G3)"],
            [[m, *(fmt(pick(met, method=m, scope=s, alpha=alpha, metric=c)) for s in ("all", "G3") for c in ("detect", "pfa_task"))] for m in RQ1]))
    a3, b3 = t[t.section == "rq3a"], t[t.section == "rq3b"]
    out.append(f"## Bảng 5 — RQ3, cách (a): ngưỡng từ scaffold nguồn\n\n{src}\n\n" + table(
        ["Scaffold đích", *(f"α = {al}: {c}" for al in (0.1, 0.05) for c in ("pfa_task", "detect"))],
        [[a, *(fmt(pick(a3, scope=a, alpha=al, metric=c)) for al in (0.1, 0.05) for c in ("pfa_task", "detect"))] for a in AGENTS]))
    out.append(f"## Bảng 5b — RQ3, cách (b): ngưỡng từ n task đích (trung bình ± độ lệch chuẩn qua 100 lần rút)\n\n{src}\n\n" + table(
        ["Scaffold đích", "n", *(f"α = {al}: {c}" for al in (0.1, 0.05) for c in ("pfa_task", "detect"))],
        [[a, int(n), *(fmt(pick(b3, scope=a, n=n, alpha=al, metric=c)) for al in (0.1, 0.05) for c in ("pfa_task", "detect"))]
         for a in AGENTS for n in sorted(b3[b3.scope == a].n.unique())]))
    orc = t[t.section == "oracle"]
    for beta in (0.1, 0.05):
        out.append(f"## Bảng 6 — Phát hiện ở PFA khớp nhau (ngưỡng oracle trên run S của fold test), β = {beta}; chỉ mô tả\n\n{src}\n\n" + table(
            ["Phương pháp", *(f"{s}: {c}" for s in ("all", *AGENTS) for c in ("detect", "pfa_task"))],
            [[m, *(fmt(pick(orc, method=m, scope=s, alpha=beta, metric=c)) for s in ("all", *AGENTS) for c in ("detect", "pfa_task"))] for m in RQ2[:-1]]))
    loc = ["loc_in_G", "loc_within_0", "loc_within_1", "loc_within_3"]
    for alpha in (0.1, 0.05):
        out.append(f"## Bảng 7 — Định vị trên run phát hiện, phạm vi gộp, α = {alpha}\n\n{src}\n\n" + table(
            ["Phương pháp", *loc], [[m, *(fmt(pick(met, method=m, scope="all", alpha=alpha, metric=c)) for c in loc)] for m in ("M1", "M2", "B2", "B3")]))
    if lat is not None:
        tl = pd.read_csv(pathlib.Path(lat) / "table.csv")
        cols = [f"{p}_p{q}" for p in ("total", "feature", "score") for q in (50, 95, 99)]
        out.append(f"## Bảng 8 — Độ trễ M1 (ms mỗi step)\n\nNguồn: `{lat}/table.csv`.\n\n" + table(
            ["Phạm vi", "Số step", *cols], [[s, int(g.n_steps.iloc[0]), *(f"{g[g.metric == c].value.item():.2f}" for c in cols)]
                                           for s, g in tl[tl.section == "time_ms"].groupby("scope", sort=False)]))
    return "# P4 — Bảng chính\n\n" + "\n".join(out)


def appendix(t, ev):
    out = [f"# P4 — Phụ lục\n\nNguồn: `{ev}/table.csv`. Mỗi section một bảng, đủ mọi hàng. Không lặp lại các section ngưỡng; "
           "`test` và `rq3b` đã đủ ở Bảng 2 và Bảng 5b; `selfcheck` ở `params.json`.\n"]
    for sec in APPENDIX:
        g = t[t.section == sec]
        cols = [c for c in ("method", "ref", "scope", "alpha", "metric", "seed", "n") if c in g and g[c].notna().any()]
        out.append(f"## {sec}\n\n" + table([*cols, "giá trị", *(f"s{i}" for i in range(5)), "n_runs", "n_tasks"],
                                           [[*("" if pd.isna(r[c]) else r[c] for c in cols), fmt(r), *(seed(r, i) for i in range(5)),
                                             *("" if pd.isna(r[c]) else int(r[c]) for c in ("n_runs", "n_tasks"))]
                                            for r in (x._asdict() for x in g.itertuples(index=False))]))
    return "\n".join(out)


if __name__ == "__main__":
    out_dir, ev, lat = pathlib.Path(sys.argv[1]), sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else None)
    t = pd.read_csv(pathlib.Path(ev) / "table.csv")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "bang-chinh.md").write_text(main_tables(t, ev, lat), encoding="utf-8")
    (out_dir / "phu-luc.md").write_text(appendix(t, ev), encoding="utf-8")
    print(out_dir)
