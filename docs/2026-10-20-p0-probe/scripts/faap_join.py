"""P0 / A11: ghép nhãn Failure-as-a-Process (FaaP) với CodeTraceBench; so τ (Phần A) với t_err/t_commit của FaaP.

FaaP: github.com/xz-Sean/cli_trajectory_analysis commit ea0a3af (không có license → chỉ dùng đánh giá, không phân phối lại).
Khóa ghép: case_id = task__scaffold__model ↔ (task_name, agent, model) phần TB; nhiều trial thì chọn run có step_count = m.
Chạy từ gốc repo:
  python -I -X utf8 docs/2026-10-20-p0-probe/scripts/faap_join.py D:/paper_ai_data/faap/ea0a3af/data/traj_data_v2_all89tasks.json D:/paper_ai_data/codetracebench results/p0-probe/<run>/runs.csv
Ghi results/p0-faap/YYYYMMDD-HHMMSS_seed0/ gồm params.json, table.csv, env.txt.
"""
import collections, datetime, hashlib, json, os, pathlib, platform, sys
import pandas as pd

AG = {"miniswe": "mini-SWE-agent", "openhands": "OpenHands", "terminus2": "Terminus2"}
MO = {"claude": ["Anthropic/Claude-Sonnet-4-20250514-Thinking"], "deepseek-v3.2": ["DeepSeek/DeepSeek-V3.2", "DeepSeek/DeepSeekChat"],
      "gpt5": ["OpenAI/GPT-5"], "kimi": ["Moonshot/Kimi-K2-250905"], "qwen": ["Qwen/Qwen3-Coder-480B-A35B-Instruct"], "devstral": [], "gemini": []}

faap_path, root, runs_csv = sys.argv[1:4]
recs = json.load(open(faap_path, encoding="utf-8"))
man = pd.read_parquet(os.path.join(root, "bench_manifest.full.parquet"))
runs = pd.read_csv(runs_csv).set_index("traj_id")
tb = man[~man.source_relpath.astype(str).str.startswith("swe_raw")]
idx = collections.defaultdict(list)
for r in tb.itertuples():
    idx[(r.task_name, r.agent, r.model)].append(r)

status, joined = collections.Counter(), []
for a in recs:
    task, sc, mo = a["case_id"].split("__")
    if not MO[mo]:
        status["model_not_in_ctb"] += 1
        continue
    cand = [r for m in MO[mo] for r in idx[(task, AG[sc], m)]]
    same = [r for r in cand if int(r.step_count) == a["m"]]
    if not cand:
        status["no_candidate"] += 1
    elif len(same) != 1:
        status["unique_candidate_m_mismatch" if len(cand) == 1 else f"ambiguous({len(same)}_same_m)"] += 1
    else:
        status["joined_unique_candidate" if len(cand) == 1 else "joined_resolved_by_m"] += 1
        x = runs.loc[same[0].traj_id]
        joined.append({"scaffold": AG[sc], "faap_fail": "t_commit" in a, "solved": bool(x.solved), "a1": x.a1, "step_count": int(x.step_count),
                       "tau": None if pd.isna(x.tau) else int(x.tau), "t_err": a.get("t_err"), "t_commit": a.get("t_commit"), "t_surface": a.get("t_surface")})
assert len(set(r["scaffold"] for r in joined)) <= 3
j = pd.DataFrame(joined)
for c in ("t_err", "t_commit", "t_surface"):
    j[c] = pd.to_numeric(j[c], errors="coerce")  # None/không phải số → NaN

rows = []
def add(metric, scope, num, den):
    rows.append({"metric": metric, "scope": scope, "num": int(num), "den": int(den), "value": round(num / den, 4) if den else None})

add("faap_records", "all", len(recs), 1)
for k, v in sorted(status.items()):
    add(f"status:{k}", "all", v, len(recs))
add("joined", "all", len(j), len(recs))
add("outcome_agree (FAIL <=> not solved)", "all", (j.faap_fail != j.solved).sum(), len(j))
for sc, g in [("all", j)] + list(j.groupby("scaffold")):
    add("joined", sc, len(g), 1)
    use = g[(g.a1 == "aligned") & (g.step_count >= 5)]  # Phần A §5
    add("joined_usable (aligned, >=5 steps)", sc, len(use), len(g))
    fail = use[~use.solved]
    add("failed: F0 (no incorrect step)", sc, fail.tau.isna().sum(), len(fail))
    add("failed F0 with FaaP t_err (tau' available)", sc, (fail.tau.isna() & fail.t_err.notna()).sum(), fail.tau.isna().sum())
    fp = fail[fail.tau.notna() & fail.t_err.notna()]
    d = fp.tau.astype(int) - fp.t_err.astype(int)
    add("F+: tau == t_err", sc, (d == 0).sum(), len(fp))
    add("F+: |tau - t_err| <= 1", sc, (d.abs() <= 1).sum(), len(fp))
    add("F+: tau < t_err", sc, (d < 0).sum(), len(fp))
    add("F+: tau > t_err", sc, (d > 0).sum(), len(fp))
    fc = fail[fail.tau.notna() & fail.t_commit.notna()]
    add("F+: tau == t_commit", sc, (fc.tau.astype(int) == fc.t_commit.astype(int)).sum(), len(fc))

out = pathlib.Path("results", "p0-faap", datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "_seed0")
out.mkdir(parents=True)
pd.DataFrame(rows).to_csv(out / "table.csv", index=False, encoding="utf-8")
params = {"faap_repo": "xz-Sean/cli_trajectory_analysis", "faap_commit": "ea0a3af006276c31db3807c48b3ef7b5ac2aa72b",
          "faap_file_sha256": hashlib.sha256(open(faap_path, "rb").read()).hexdigest(), "ctb_revision": "aa213b84ffb6690fc37ca15766d6ca174ec36d4d",
          "runs_csv": runs_csv, "join": "TB rows; (task_name, agent, model); exactly one candidate with step_count == m",
          "tau": "Phần A §3 (min incorrect_step_ids)", "faap_fail": "record has t_commit"}
(out / "params.json").write_text(json.dumps(params, indent=2, ensure_ascii=False), encoding="utf-8")
(out / "env.txt").write_text(f"{platform.platform()}\npython={sys.version}\npandas={pd.__version__}\n", encoding="utf-8")
print(out)
print(pd.DataFrame(rows).to_string(index=False))
