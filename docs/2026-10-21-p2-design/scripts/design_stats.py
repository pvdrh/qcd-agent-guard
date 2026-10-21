"""P2: số liệu mô tả làm căn cứ cho thiết kế P2 và Phần B (không chạy detector nào).

1. Trần macro F1 theo đúng công thức README của CodeTraceBench (F1 = 0 khi tập gold rỗng).
2. Số run S theo scaffold × fold (run được giữ), để biết fold nào đặt được ngưỡng conformal ở α = 0,05 / 0,1.
3. Cấu trúc `args` của step `edit` theo scaffold, làm căn cứ cho phần trích thao tác sửa file của bộ tính feature.
4. Độ dài run (số step) của S so với F⁺ — căn cứ cho baseline đếm bước B0 (review vòng 3).
5. Mức gom cụm theo task: số run và số task của S theo scaffold × fold, của F⁺ toàn bộ.
6. Observation của Terminus2 chứa ảnh chụp toàn màn hình (lỗi cũ còn trên màn hình).

Chạy từ gốc repo:
  python -I -X utf8 docs/2026-10-21-p2-design/scripts/design_stats.py data/processed/codetracebench-aa213b8 data/raw/codetracebench
Ghi results/p2-design-stats/YYYYMMDD-HHMMSS_seed0/ gồm params.json, table.csv, env.txt.
"""
import datetime, json, math, os, pathlib, platform, subprocess, sys

import pandas as pd

out_dir, root = sys.argv[1], sys.argv[2]
rows = []


def add(section, scope, metric, value):
    rows.append({"section": section, "scope": scope, "metric": metric, "value": value})


def gold(stages):
    """Tập bước incorrect gộp mọi stage, như README: {s for stage in gt for s in stage['incorrect_step_ids']}."""
    return {s for st in (stages if stages is not None else []) for s in (st.get("incorrect_step_ids") if st.get("incorrect_step_ids") is not None else [])}


for split in ("verified", "full"):
    g = pd.read_parquet(os.path.join(root, f"bench_manifest.{split}.parquet"))["incorrect_stages"].map(gold)
    sizes = g.map(len)
    add("codetracer_ceiling", split, "entries", len(g))
    add("codetracer_ceiling", split, "empty_gold", int((sizes == 0).sum()))
    add("codetracer_ceiling", split, "max_macro_f1_pct", round(100 * (sizes > 0).sum() / len(g), 2))
    add("codetracer_ceiling", split, "mean_gold_size_nonempty", round(sizes[sizes > 0].mean(), 2))

runs = pd.read_parquet(os.path.join(out_dir, "runs.parquet"))
inc = runs[runs.include]
for alpha in (0.05, 0.1):
    add("calibration", "all", f"n_min_alpha_{alpha}", math.ceil((1 - alpha) / alpha))
s_counts = inc[inc["pop"] == "S"].groupby(["agent", "fold"]).size().unstack(fill_value=0)
for agent, row in s_counts.iterrows():
    for fold, n in row.items():
        add("calibration", agent, f"S_fold{fold}", int(n))
    add("calibration", agent, "folds_n_ge_19", int((row >= 19).sum()))
    add("calibration", agent, "folds_n_ge_9", int((row >= 9).sum()))

for (agent, fold), x in inc[inc["pop"] == "S"].groupby(["agent", "fold"]):
    add("clustering", agent, f"S_tasks_fold{fold}", x.task_name.nunique())
    add("clustering", agent, f"S_max_runs_per_task_fold{fold}", int(x.task_name.value_counts().max()))
fp = inc[inc["pop"] == "F+"]
add("clustering", "all", "F+_runs", len(fp))
add("clustering", "all", "F+_tasks", fp.task_name.nunique())
add("clustering", "all", "F+_max_runs_per_task", int(fp.task_name.value_counts().max()))
add("clustering", "all", "F+_runs_in_tasks_ge3", int(fp.task_name.map(fp.task_name.value_counts()).ge(3).sum()))

for scope, x in [("all", inc)] + list(inc.groupby("agent")):
    for pop in ("S", "F+"):
        n = x[x["pop"] == pop].n_steps.astype(float)
        add("length", scope, f"{pop}_median", n.median())
        add("length", scope, f"{pop}_q90", round(n.quantile(0.9), 1))

steps = pd.read_parquet(os.path.join(out_dir, "steps.parquet"), columns=["traj_id", "kind", "args", "obs"])
t2 = steps.merge(inc[inc.agent == "Terminus2"][["traj_id"]], on="traj_id")
t2 = t2[t2.obs.str.len() > 0]
add("terminus2_obs", "Terminus2", "nonempty_obs", len(t2))
for marker in ("Current Terminal Screen", "Current terminal state", "New Terminal Output"):
    add("terminus2_obs", "Terminus2", f"contains:{marker}", int(t2.obs.str.contains(marker, regex=False).sum()))
ed = steps[steps.kind == "edit"].merge(inc[["traj_id", "agent", "bench"]], on="traj_id")
for (agent, bench), x in ed.groupby(["agent", "bench"]):
    a = x["args"].map(lambda v: json.loads(v) if isinstance(v, str) else (v or {}))
    add("edit_args", f"{agent}/{bench}", "edit_steps", len(x))
    for cmd, n in a.map(lambda d: str(d.get("command", ""))).value_counts().items():
        add("edit_args", f"{agent}/{bench}", f"command={cmd}", int(n))
    for keys, n in a.map(lambda d: ",".join(sorted(d))).value_counts().head(8).items():
        add("edit_args", f"{agent}/{bench}", f"keys={keys}", int(n))

res = pathlib.Path("results", "p2-design-stats", datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "_seed0")
res.mkdir(parents=True)
pd.DataFrame(rows).to_csv(res / "table.csv", index=False)
git = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True).stdout.strip()
(res / "params.json").write_text(json.dumps({"processed": out_dir, "root": root, "population": "runs.include (Phần A §5 + amendment 1)",
                                             "code_commit": git("rev-parse", "HEAD"), "script_dirty": bool(git("status", "--porcelain", __file__))},
                                            indent=2, ensure_ascii=False), encoding="utf-8")
(res / "env.txt").write_text(f"{platform.platform()}\npython={sys.version}\npandas={pd.__version__}\n", encoding="utf-8")
print(res)
