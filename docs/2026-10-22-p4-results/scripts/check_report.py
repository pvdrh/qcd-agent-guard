"""Review vòng 1 của report.md (P4): đối chiếu số trong báo cáo với table.csv / params.json của E1, E2, P3 và với output của report_extras.py.

Chạy từ gốc repo:
  python -I -X utf8 docs/2026-10-22-p4-results/scripts/report_extras.py results/p4-eval/<run> results/p3-final/<run> > extras.md
  python -I -X utf8 docs/2026-10-22-p4-results/scripts/check_report.py extras.md
Đường dẫn run ghi cứng bên dưới; assert lỗi hoặc dòng "thiếu/lệch" khác "không" nghĩa là báo cáo lệch nguồn.
"""
# Vòng 1: đối chiếu số trong report.md với nguồn. (1) mọi số thập phân phải có trong nguồn;
# (2) các khẳng định có cấu trúc được tính lại từ table.csv / params.json và phải có trong đúng dòng.
import json, re, sys, pathlib
import pandas as pd
D = pathlib.Path("docs/2026-10-22-p4-results")
rep = (D / "report.md").read_text(encoding="utf-8")
E1, E2, P3 = "results/p4-eval/20261022-201757_seed0", "results/p4-latency/20261022-202514_seed0", "results/p3-final/20261022-003359_seed0"
t = pd.read_csv(E1 + "/table.csv", low_memory=False)
lat = pd.read_csv(E2 + "/table.csv")
p3 = pd.read_csv(P3 + "/table.csv", low_memory=False)
pe = json.load(open(E1 + "/params.json", encoding="utf-8")); pl = json.load(open(E2 + "/params.json", encoding="utf-8"))
v = lambda x: f"{x:.3f}".replace(".", ",")
# (1) presence
corpus = (D / "bang-chinh.md").read_text(encoding="utf-8") + (D / "phu-luc.md").read_text(encoding="utf-8")
corpus += json.dumps(pe) + json.dumps(pl)
corpus += " ".join(f"{x:.3f}" for x in p3[p3.section == "stop_i"][["pfa", "lo", "hi"]].to_numpy().ravel())
nums = set(re.findall(r"(?<![\w.,])-?\d+,\d+(?![\d])", rep.replace("−", "-")))
miss = [n for n in sorted(nums) if n.replace(",", ".") not in corpus]
print("(1) số thập phân trong report:", len(nums), "| không thấy trong nguồn:", miss)
# (2) structured claims
bad = []
def need(frag, where):
    lines = [l for l in rep.splitlines() if where in l]
    if not any(frag in l for l in lines): bad.append((frag, where))
te = t[t.section == "test"]
for r in te.itertuples():
    a = "0,1" if r.alpha == 0.1 else "0,05"
    need(f"{r.p_holm:.5f}".replace(".", ","), f"{r.ref}")  # p Holm có mặt ở dòng nhắc ref
for fam, ref in [(0.1, "B1"), (0.1, "B2"), (0.1, "B3"), (0.1, "B0"), (0.1, "B4"), (0.05, "B0"), (0.05, "A4")]:
    r = te[(te.alpha == fam) & (te.ref == ref)].iloc[0]
    need(f"Δ = {v(r['mean'])} [{v(r.lo)}; {v(r.hi)}]".replace("-", "−"), f"{ref}")
sig = {(round(r.alpha, 2), r.ref): r.p_holm < 0.05 for r in te.itertuples()}
print("(2) p Holm < 0,05:", sorted(k for k, s in sig.items() if s))
ra = t[t.section == "rq3a"]
for s, a, m in [("Terminus2", 0.1, "pfa_task"), ("Terminus2", 0.05, "pfa_task"), ("mini-SWE-agent", 0.1, "pfa_task")]:
    r = ra[(ra.scope == s) & (ra.alpha == a) & (ra.metric == m)].iloc[0]
    need(f"{v(r['mean'])} [{v(r.lo)}; {v(r.hi)}]", "")
for a, m, val in [(0.1, "pfa_task", 0.012), (0.05, "pfa_task", 0.000), (0.1, "detect", 0.088), (0.05, "detect", 0.058)]:
    r = ra[(ra.scope == "OpenHands") & (ra.alpha == a) & (ra.metric == m)].iloc[0]
    assert round(r["mean"], 3) == val, (a, m, r["mean"])
rb = t[(t.section == "rq3b") & (t.metric == "pfa_task")]
print("(2) RQ3b pfa range α=0,1:", v(rb[rb.alpha == 0.1]["mean"].min()), v(rb[rb.alpha == 0.1]["mean"].max()),
      "α=0,05:", v(rb[rb.alpha == 0.05]["mean"].min()), v(rb[rb.alpha == 0.05]["mean"].max()))
a = lat[lat.scope == "all"].set_index("metric")["value"]
for k in ("total_p50", "total_p95", "total_p99", "feature_p95", "feature_p99", "score_p99"):
    need(f"{a[k]:.2f}".replace(".", ",") + " ms", "")
assert pl["steps"] == 119225 and pl["runs"] == 2765 and pl["max_abs_diff"] == 0.0 and pl["ruff_none"] == 0
need(f"{pl['cpu_percent_start']}".replace(".", ",") + "%", "CPU"); need(f"{pl['cpu_percent_end']}".replace(".", ",") + "%", "CPU")
need(v(pe["a20_ratio"]), "A20") if False else need(v(pe["a20_ratio"]), "α = 0,1 là")
m = t[(t.section == "metric") & (t.metric == "pfa_task") & t.method.isin(["M1", "M2", "B0", "B1", "B2", "B3", "B4"]) & t.scope.isin(["OpenHands", "SWE-agent", "Terminus2", "mini-SWE-agent"])]
assert len(m) == 56 and (m["mean"] > m.alpha).sum() == 9 and (m.lo > m.alpha).sum() == 0
f1 = t[(t.section == "f1") & (t.metric == "f1")]["mean"]
print("(2) F1 range:", v(f1.min()), v(f1.max()), "| ceilings:", t[(t.section == "f1") & t.metric.str.startswith("ceiling")][["metric", "mean"]].to_dict("records"))
k = t[(t.section == "metric") & (t.method == "M1") & (t.alpha == 0.1)]
for sc, met, nr, nt in [("all", "pfa_task", 1214, 502), ("all", "detect", 1012, 271), ("SWE-agent", "detect", 15, 15), ("G3", "detect", 674, 231)]:
    r = k[(k.scope == sc) & (k.metric == met)].iloc[0]; assert (r.n_runs, r.n_tasks) == (nr, nt), (sc, met, r.n_runs, r.n_tasks)
b1p = t[(t.section == "metric") & (t.method == "B1'") & (t.scope == "all")].set_index(["alpha", "metric"])["mean"]
assert round(b1p[(0.1, "pfa_run")], 3) == round(b1p[(0.05, "pfa_run")], 3) == 0.007 and round(b1p[(0.1, "detect")], 3) == 0.037
print("(2) thiếu/lệch:", bad if bad else "không")
# (3) các khẳng định mới sau review vòng 3
w = t[(t.section == "metric") & (t.scope == "all") & (t.alpha == 0.1) & (t.metric == "detect_within_3") & t.method.isin(["M1", "M2", "B0", "B1", "B2", "B3", "B4"])]["mean"]
assert (v(w.min()), v(w.max())) == ("0,014", "0,020"), (w.min(), w.max()); need("0,014–0,020", "3 step")
o = t[(t.section == "oracle") & (t.scope == "all") & (t.alpha == 0.1) & (t.metric == "pfa_task")]["mean"]
assert (v(o.min()), v(o.max())) == ("0,074", "0,088"); need("0,074–0,088", "β = 0,1")
th = p3[(p3.section == "threshold") & (p3.scaffold == "SWE-agent") & (p3.alpha == 0.1)]
assert th.n.min() == 15 and th.n.max() == 23 and pd.to_numeric(th.h).lt(float("inf")).all(); need("15–23 task hiệu chỉnh", "α = 0,1")
ext = open(sys.argv[1], encoding="utf-8").read()
for ln in [l for l in ext.splitlines() if l.startswith("| ") and not l.startswith("| Phương pháp")]:
    assert ln in rep, ("bảng mục 1.4 lệch", ln)
sec7 = rep.split("## 7.")[1].split("## 8.")[0].replace("′", "'")
pairs = lambda s: re.findall(r"(?:M1 − B\d \d+,\d ± \d+,\d|(?:M1k|M1|M2|B0|B1'|B1|B2|B3|B4|A1e|A1t|A1|A2|A3|A4) \d+,\d+)", s)
ex7 = ext.split("## Mục 7")[1].replace(": ", " ")
pr, pe_ = pairs(sec7), pairs(ex7)
assert sorted(pr) == sorted(pe_), (len(pr), len(pe_), set(pe_) ^ set(pr))
print("(3) mục 7: cặp trong report", len(pr), "= trong output script", len(pe_))
src = open("data/raw/faap/ea0a3af/docs/oracle_VARIANTS.md", encoding="utf-8").read()
llm = (D / "llm-reference.md").read_text(encoding="utf-8")
for n in ["86.8%", "88.0%", "86.1%", "84/300", "28%", "2659", "t_commit ≥ 4"]:
    assert n.replace("t_commit ≥ 4", "t_commit ≥ 4") in src, n
for n in ["86,8%", "88,0%", "86,1%", "84/300", "28%", "2.659", "t_commit ≥ 4"]:
    assert n in llm, n
print("(3) llm-reference: số mới khớp oracle_VARIANTS.md")
print("(3) thiếu/lệch:", bad if bad else "không")
# (4) review cuối: tỷ lệ báo sớm của M1 cạnh A3 ở phạm vi gộp (P4-D14, độ nhạy 9)
pm = t[(t.section == "metric") & (t.scope == "all") & (t.metric == "premature")].set_index(["method", "alpha"])
for a in (0.1, 0.05):
    for meth in ("M1", "A3"):
        r = pm.loc[(meth, a)]
        need(f"{meth} {v(r['mean'])} [{v(r.lo)}; {v(r.hi)}]", "A3")
if bad:
    raise SystemExit(f"báo cáo lệch nguồn: {bad}")
print("(4) báo sớm M1 cạnh A3: khớp")
