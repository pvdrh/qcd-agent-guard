"""Sinh các bảng và danh sách phụ của report.md (P4) từ table.csv của E1 và của run final P3; in ra stdout dạng Markdown.

Chạy từ gốc repo (chỉ đọc results/):
  python -I -X utf8 docs/2026-10-22-p4-results/scripts/report_extras.py results/p4-eval/<run> results/p3-final/<run>
Viết sau khi đã thấy kết quả E1: chỉ đọc lại số đã có trong table.csv, không tính metric mới.
"""
import sys

import pandas as pd

AGENTS = ["OpenHands", "SWE-agent", "Terminus2", "mini-SWE-agent"]
MAIN = ["M1", "M2", "B0", "B1", "B2", "B3", "B4"]
OTHERS = ["M2", "B0", "B1", "B2", "B3", "B4", "B1'"]
VARIANTS = ["A1", "A2", "A3", "A4", "A1e", "A1t", "M1k"]
HIGH = ["detect", "detect_within_0", "detect_within_1", "detect_within_3", "detect_within_5", "detect_within_10",
        "loc_in_G", "loc_within_0", "loc_within_1", "loc_within_3"]
LOW = ["pfa_run", "pfa_task", "pfa_s0", "premature", "missed", "edd_median", "edd_mean"]
CELLS17 = [("B0", "Terminus2", 0.1), ("B1", "SWE-agent", 0.1), ("B1", "Terminus2", 0.1), ("B1", "mini-SWE-agent", 0.05),
           ("B1", "mini-SWE-agent", 0.1), ("B2", "SWE-agent", 0.1), ("B2", "mini-SWE-agent", 0.05), ("B2", "mini-SWE-agent", 0.1),
           ("B3", "mini-SWE-agent", 0.05), ("B4", "Terminus2", 0.1)]


def v(x, d=3):
    return f"{x:.{d}f}".replace(".", ",").replace("-", "−")


def a_(x):
    return "0,1" if x == 0.1 else "0,05"


def pfa_over_alpha(t):
    m = t[(t.section == "metric") & (t.metric == "pfa_task") & t.method.isin(MAIN) & t.scope.isin(AGENTS)]
    over = m[m["mean"] > m.alpha].sort_values(["alpha", "scope", "method"])
    print(f"<!-- {len(over)}/{len(m)} ô có PFA điểm > α; {(m.lo > m.alpha).sum()} ô có cận dưới CI > α -->")
    print("| Phương pháp | Scaffold | α | PFA theo trọng số task [CI] |\n|---|---|---|---|")
    for r in over.itertuples():
        print(f"| {r.method} | {r.scope} | {a_(r.alpha)} | {v(r.mean)} [{v(r.lo)}; {v(r.hi)}] |")


def cells17(t, p3):
    print("| Phương pháp | Scaffold | α | P3, nửa hiệu chỉnh, seed 0: PFA [CI] | E1, fold test: PFA theo trọng số task, trung bình ± sd [CI] | E1, seed 0 |")
    print("|---|---|---|---|---|---|")
    for m, s, a in CELLS17:
        x = p3[(p3.section == "stop_i") & (p3.method == m) & (p3.scaffold == s) & (p3.alpha == a) & (p3.seed == 0)]
        y = t[(t.section == "metric") & (t.method == m) & (t.scope == s) & (t.alpha == a) & (t.metric == "pfa_task")]
        assert len(x) == 1 and len(y) == 1, (m, s, a)
        x, y = x.iloc[0], y.iloc[0]
        print(f"| {m} | {s} | {a_(a)} | {v(x.pfa)} [{v(x.lo)}; {v(x.hi)}] | {v(y['mean'])} ± {v(y.sd)} [{v(y.lo)}; {v(y.hi)}] | {v(y.s0)} |")


def favourable(t, sec, methods, scopes, metrics, label):
    """Ô mà phương pháp khác có điểm ước lượng (3 chữ số) thuận chiều hơn M1: metric HIGH cao hơn, metric LOW thấp hơn."""
    print(f"\n{label}")
    for a in (0.1, 0.05):
        for s in scopes:
            for met in metrics:
                x = t[(t.section == sec) & (t.scope == s) & (t.alpha == a) & (t.metric == met)].set_index("method")["mean"].dropna()
                if "M1" not in x:
                    continue
                d = 1 if met.startswith("edd") else 3
                hit = [f"{k} {v(x[k], d)}" for k in methods if k in x and
                       (round(x[k], 3) > round(x["M1"], 3) if met in HIGH else round(x[k], 3) < round(x["M1"], 3))]
                if hit:
                    print(f"- {'β' if sec == 'oracle' else 'α'} = {a_(a)}, {s}, {met}: M1 {v(x['M1'], d)}; " + "; ".join(hit))


def paired(t):
    print("\nEDD ghép cặp (M1 − baseline > 0: M1 báo muộn hơn trên run cả hai cùng phát hiện)")
    e = t[(t.section == "edd_paired") & (t["mean"] > 0)].sort_values(["alpha", "scope", "ref"])
    for r in e.itertuples():
        print(f"- α = {a_(r.alpha)}, {r.scope}, M1 − {r.ref}: {v(r.mean, 1)} ± {v(r.sd, 1)}")


if __name__ == "__main__":
    t = pd.read_csv(sys.argv[1] + "/table.csv", low_memory=False)
    p3 = pd.read_csv(sys.argv[2] + "/table.csv", low_memory=False)
    print("## Ô của Bảng 3 có PFA điểm > α\n")
    pfa_over_alpha(t)
    print("\n## 10 ô của #17\n")
    cells17(t, p3)
    print("\n## Mục 7")
    favourable(t, "metric", OTHERS, ["all"], HIGH + LOW, "Phạm vi gộp (Bảng 1, Bảng 7 và phụ lục `metric`)")
    favourable(t, "metric", OTHERS, AGENTS, ["detect", "pfa_task"], "Theo scaffold (Bảng 3)")
    favourable(t, "metric", VARIANTS, ["all", "G3"], ["detect", "pfa_task"], "RQ1 (Bảng 4)")
    favourable(t, "oracle", OTHERS, ["all", *AGENTS], ["detect"], "PFA khớp nhau (Bảng 6)")
    paired(t)
