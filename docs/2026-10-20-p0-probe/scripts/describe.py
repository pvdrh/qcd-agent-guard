"""P0: thống kê mô tả từ runs.csv của probe.py (không đọc artifact). Quần thể và fold theo Phần A.

Chạy từ gốc repo:
  python -I -X utf8 docs/2026-10-20-p0-probe/scripts/describe.py results/p0-probe/<run>/runs.csv
Ghi results/p0-describe/YYYYMMDD-HHMMSS_seed0/ gồm params.json, table.csv, env.txt.
"""
import datetime, hashlib, json, pathlib, platform, sys
import pandas as pd

runs_csv = sys.argv[1]
r = pd.read_csv(runs_csv)
r["fold"] = r.task_name.map(lambda t: int(hashlib.sha256(t.encode("utf-8")).hexdigest(), 16) % 5)  # Phần A §6
r["pop"] = r.solved.map({True: "S"}).fillna(r.tau.notna().map({True: "F+", False: "F0"}))
f = r[(r.step_count >= 5) & (r.a1 == "aligned")]  # Phần A §5 (τ > step_count: 0 run, xem probe)
assert (f.tau.dropna() <= f.step_count[f.tau.notna()]).all()

rows = []
def add(section, scope, metric, value):
    rows.append({"section": section, "scope": scope, "metric": metric, "value": round(float(value), 4)})

for scope, g in [("all", r)] + [(f"{a}/{b}", x) for (a, b), x in r.groupby(["agent", "bench"])]:
    gf = f[f.index.isin(g.index)]
    add("population", scope, "n_manifest", len(g))
    add("population", scope, "n_aligned", (g.a1 == "aligned").sum())
    add("population", scope, "n_filtered", len(gf))
    for p in ("S", "F+", "F0"):
        add("population", scope, p, (gf["pop"] == p).sum())
    add("population", scope, "S_with_incorrect", ((gf["pop"] == "S") & gf.tau.notna()).sum())
    add("population", scope, "F+_tau==1", ((gf["pop"] == "F+") & (gf.tau == 1)).sum())
    assert sum((gf["pop"] == p).sum() for p in ("S", "F+", "F0")) == len(gf)
    for name, x in (("aligned", g[g.a1 == "aligned"].step_count), ("filtered", gf.step_count)):
        for q in (0.1, 0.5, 0.9):
            add("step_count", scope, f"{name}_q{int(q * 100)}", x.quantile(q))
        add("step_count", scope, f"{name}_mean", x.mean())
    fp = gf[gf["pop"] == "F+"]
    if len(fp):
        for q in (0.25, 0.5, 0.75):
            add("tau", scope, f"tau_q{int(q * 100)}", fp.tau.quantile(q))
            add("tau", scope, f"tau_over_steps_q{int(q * 100)}", (fp.tau / fp.step_count).quantile(q))
            add("tau", scope, f"steps_from_tau_q{int(q * 100)}", (fp.step_count - fp.tau + 1).quantile(q))

for k in range(5):
    gk = f[f.fold == k]
    add("fold", f"fold{k}", "n_tasks", gk.task_name.nunique())
    for p in ("S", "F+", "F0"):
        add("fold", f"fold{k}", p, (gk["pop"] == p).sum())
    for a, ga in gk.groupby("agent"):
        add("fold", f"fold{k}/{a}", "S", (ga["pop"] == "S").sum())
assert f.groupby("task_name").fold.nunique().max() == 1
for a, ga in f.groupby("agent"):
    add("fold", f"min_over_folds/{a}", "S", ga[ga["pop"] == "S"].groupby("fold").size().reindex(range(5), fill_value=0).min())

v = f[f.verified]
for p in ("S", "F+", "F0"):
    add("verified", "all", p, (v["pop"] == p).sum())
for m, gm in f.groupby("model"):
    for p in ("S", "F+", "F0"):
        add("model", m, p, (gm["pop"] == p).sum())

out = pathlib.Path("results", "p0-describe", datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "_seed0")
out.mkdir(parents=True)
pd.DataFrame(rows).to_csv(out / "table.csv", index=False, encoding="utf-8")
params = {"runs_csv": runs_csv, "filter": "step_count>=5 and a1==aligned (Phần A §5)", "fold": "sha256(task_name utf-8) mod 5 (Phần A §6)",
          "prereg": "docs/2026-10-20-p0-probe/preregistration-part-a.md"}
(out / "params.json").write_text(json.dumps(params, indent=2, ensure_ascii=False), encoding="utf-8")
(out / "env.txt").write_text(f"{platform.platform()}\npython={sys.version}\npandas={pd.__version__}\n", encoding="utf-8")
print(out)
