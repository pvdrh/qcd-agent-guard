"""P1: thống kê mô tả cho data card từ dữ liệu đã xử lý (không dùng nhãn ngoài cột include để lọc).

Chạy từ gốc repo:
  python -I -X utf8 docs/2026-10-20-p1-data-pipeline/scripts/describe_processed.py data/processed/codetracebench-aa213b8 data/raw/codetracebench results/p1-pipeline/<run>
Ghi results/p1-describe/YYYYMMDD-HHMMSS_seed0/ gồm params.json, table.csv, env.txt.
"""
import datetime, json, os, pathlib, platform, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))  # gốc repo (đáng tin)
import pandas as pd
from qcd.adapters import read_artifact

out_dir, root, pipeline_run = sys.argv[1], sys.argv[2], sys.argv[3]
runs = pd.read_parquet(os.path.join(out_dir, "runs.parquet"))
steps = pd.read_parquet(os.path.join(out_dir, "steps.parquet"))
inc = runs[runs.include]
st = steps.merge(inc[["traj_id", "agent", "bench"]], on="traj_id")  # chỉ run được giữ (Phần A §5)
rows = []


def add(metric, scope, num, den=1):
    rows.append({"metric": metric, "scope": scope, "num": int(num), "den": int(den), "value": round(num / den, 4) if den else None})


for scope, g in [("all", st)] + [(f"{a}/{b}", x) for (a, b), x in st.groupby(["agent", "bench"])]:
    add("steps", scope, len(g))
    for k, n in g.kind.value_counts().items():
        add(f"kind:{k}", scope, n, len(g))
    sh = g[g.kind.isin(["shell", "python"])]
    add("exit_code available | shell/python", scope, sh.exit_code.notna().sum(), len(sh))
    add("message non-empty", scope, g.message.str.len().gt(0).sum(), len(g))
    add("obs non-empty", scope, g.obs.str.len().gt(0).sum(), len(g))
for scope, g in [("all", inc)] + [(f"{a}/{b}", x) for (a, b), x in inc.groupby(["agent", "bench"])]:
    add("task non-empty", scope, g.task.str.len().gt(0).sum(), len(g))
    add("task chars q50", scope, g.task.str.len().median())
for scope, g in [("verified", inc[inc.verified])] + [(f"model:{m}", x) for m, x in inc.groupby("model")]:
    for p in ("S", "F+", "F0"):
        add(f"include:{p}", scope, (g["pop"] == p).sum())

# Terminus2: response không phải JSON thuần → không sinh step (Phần A §2). Prompt kế tiếp cho biết harness đã chạy lệnh
# (kèm cảnh báo "Previous response had warnings") hay từ chối ("Previous response had parsing errors").
dec = json.JSONDecoder()
eps, kinds, lost_cmds = 0, {"warnings_executed": 0, "parsing_errors_rejected": 0, "other": 0}, 0
for r in inc[inc.agent == "Terminus2"].itertuples():
    files = read_artifact(os.path.join(root, r.artifact_path))
    prompts = {int(m.group(1)): b.decode("utf-8", "replace") for n, b in files.items() if (m := re.search(r"episode-(\d+)/prompt\.txt$", n))}
    for n, b in files.items():
        m = re.search(r"episode-(\d+)/response\.txt$", n)
        if not m:
            continue
        eps += 1
        txt = b.decode("utf-8", "replace")
        try:
            json.loads(txt)
            continue
        except ValueError:
            pass
        nxt = prompts.get(int(m.group(1)) + 1, "")
        kind = "warnings_executed" if nxt.startswith("Previous response had warnings") else "parsing_errors_rejected" if nxt.startswith("Previous response had parsing errors") else "other"
        kinds[kind] += 1
        if kind == "warnings_executed" and "{" in txt:
            try:
                j, _ = dec.raw_decode(txt[txt.index("{"):])
                lost_cmds += len(j.get("commands") or []) if isinstance(j, dict) else 0
            except ValueError:
                pass
for k, v in kinds.items():
    add(f"Terminus2 episodes without steps: {k}", "Terminus2/TB", v, eps)
add("Terminus2 executed commands without steps", "Terminus2/TB", lost_cmds, int(st[st.agent == "Terminus2"].shape[0]))

# Amendment 1: nhóm trajectory trùng trong các run đạt bộ lọc
grp = runs[runs.dup.isin(["kept", "duplicate", "conflict"])].groupby("digest").dup.agg(lambda d: "conflict" if (d == "conflict").any() else "consistent")
add("duplicate groups", "all", len(grp))
add("duplicate groups with conflicting labels", "all", (grp == "conflict").sum(), len(grp))

res = pathlib.Path("results", "p1-describe", datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "_seed0")
res.mkdir(parents=True)
pd.DataFrame(rows).to_csv(res / "table.csv", index=False)
(res / "params.json").write_text(json.dumps({"processed": out_dir, "root": root, "population": "runs.include (Phần A §5 + amendment 1)",
                                              "pipeline_run": pipeline_run}, indent=2, ensure_ascii=False), encoding="utf-8")
(res / "env.txt").write_text(f"{platform.platform()}\npython={sys.version}\npandas={pd.__version__}\n", encoding="utf-8")
print(res)
print(pd.DataFrame(rows).to_string(index=False))
