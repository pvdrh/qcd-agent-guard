import json
import os

import pandas as pd
import pytest

from qcd.adapters import Step
from qcd.build import parse_run, step_rows

REPO = os.path.join(os.path.dirname(__file__), "..")
CTB = os.path.join(REPO, "data", "raw", "codetracebench")
P0_RUNS = os.path.join(REPO, "results", "p0-probe", "20261020-171655_seed0", "runs.csv")
LABEL_COLUMNS = {"solved", "step_count", "stages", "stage_count", "incorrect_stages", "incorrect_steps", "unuseful_step_ids", "reasoning", "tau", "pop",
                 "difficulty", "category", "tags", "verified", "fold"}  # Phần A §8 và nhãn suy ra

MINI2 = {"info": {}, "trajectory_format": "mini-swe-agent-1", "messages": [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Please solve this issue: Do it.\n\nYou can execute bash commands and edit files."},
    {"role": "assistant", "content": "THOUGHT: a\n\n```bash\nls\n```"}, {"role": "user", "content": "<returncode>0</returncode>\n<output>\nx\n</output>"},
    {"role": "assistant", "content": "THOUGHT: b\n\n```bash\npwd\n```"}, {"role": "user", "content": "<returncode>0</returncode>\n<output>\n/app\n</output>"},
]}


def test_parse_run_status(make_artifact, tmp_path):
    ok = make_artifact({"m/agent-logs/mini.traj.json": json.dumps(MINI2).encode()})
    bad_json = make_artifact({"m/agent-logs/mini.traj.json": b"{not json"}, name="bad.tar.zst")
    (tmp_path / "junk.tar.zst").write_bytes(b"not a zstd stream")
    got = {case: parse_run("mini-SWE-agent", "TB", n, rel, tmp_path)[2] for case, n, rel in [
        ("aligned", 2, ok.name), ("mismatch", 3, ok.name), ("no_path", 2, None), ("missing", 2, "missing.tar.zst"),
        ("bad_json", 2, bad_json.name), ("junk", 2, "junk.tar.zst")]}
    assert got == {"aligned": "aligned", "mismatch": "count_mismatch", "no_path": "no_artifact", "missing": "no_artifact",
                   "bad_json": "parse_error", "junk": "parse_error"}


def test_parse_run_returns_task_and_steps(make_artifact, tmp_path):
    ok = make_artifact({"m/agent-logs/mini.traj.json": json.dumps(MINI2).encode()})
    task, steps, _ = parse_run("mini-SWE-agent", "TB", 2, ok.name, tmp_path)
    assert (task, [s.command for s in steps]) == ("Do it.", ["ls", "pwd"])
    assert parse_run("mini-SWE-agent", "TB", 2, None, tmp_path)[:2] == (None, None)


def test_step_rows_number_steps_from_1_and_carry_no_label_columns():
    rows = step_rows("t1", [Step("shell", "bash", "ls", obs="a", exit_code=0), Step("edit", "edit", args={"path": "/a.py"}, file_after="x = 1\n", turn=1)])
    assert [(r["traj_id"], r["k"], r["kind"], r["args"], r["exit_code"], r["file_after"], r["turn"]) for r in rows] == [
        ("t1", 1, "shell", "{}", 0, None, 0), ("t1", 2, "edit", '{"path": "/a.py"}', None, "x = 1\n", 1)]
    assert not set(rows[0]) & LABEL_COLUMNS


@pytest.mark.skipif(not os.path.isdir(CTB), reason="cần CodeTraceBench ở data/raw/codetracebench")
def test_parse_run_matches_p0_counts_on_real_sample():
    import pyarrow.parquet as pq

    man = pq.read_table(os.path.join(CTB, "bench_manifest.full.parquet")).to_pandas().set_index("traj_id")
    p0 = pd.read_csv(P0_RUNS)
    sample = p0.groupby(["agent", "bench", "a1"]).head(2)  # 2 run mỗi (scaffold, benchmark, trạng thái P0)
    for r in sample.itertuples():
        m = man.loc[r.traj_id]
        _, steps, status = parse_run(r.agent, r.bench, int(m.step_count), m.artifact_path, CTB)
        assert (status, None if steps is None else len(steps)) == (r.a1, None if pd.isna(r.n_rec) else int(r.n_rec)), r.traj_id


def write_manifest(root, rows, verified):
    import pyarrow as pa
    import pyarrow.parquet as pq

    pq.write_table(pa.Table.from_pylist(rows), os.path.join(root, "bench_manifest.full.parquet"))
    pq.write_table(pa.Table.from_pylist([{"traj_id": t} for t in verified]), os.path.join(root, "bench_manifest.verified.parquet"))


def man_row(traj_id, agent, solved, step_count, incorrect, artifact_path):
    return {"traj_id": traj_id, "agent": agent, "model": "M", "task_name": "fix-git", "solved": solved, "step_count": step_count,
            "incorrect_stages": [{"incorrect_step_ids": incorrect, "stage_id": 1, "unuseful_step_ids": []}] if incorrect else [],
            "source_relpath": f"{agent.lower()}/M/x", "artifact_path": artifact_path, "difficulty": "hard"}


def mini_traj(n):
    msgs = MINI2["messages"][:2]
    for i in range(n):
        msgs += [{"role": "assistant", "content": f"THOUGHT: {i}\n\n```bash\necho {i}\n```"},
                 {"role": "user", "content": f"<returncode>0</returncode>\n<output>\n{i}\n</output>"}]
    return json.dumps({**MINI2, "messages": msgs}).encode()


def test_build_writes_runs_with_status_and_steps_of_parsed_runs(make_artifact, tmp_path):
    from qcd.build import build

    make_artifact({"m/agent-logs/mini.traj.json": mini_traj(5)}, name="a.tar.zst")
    make_artifact({"m/agent-logs/mini.traj.json": mini_traj(5)}, name="b.tar.zst")
    write_manifest(tmp_path, [man_row("a", "mini-SWE-agent", False, 5, [2], "a.tar.zst"), man_row("b", "mini-SWE-agent", True, 6, [], "b.tar.zst"),
                              man_row("c", "OpenHands", False, 9, [], None)], verified=["a"])
    out = tmp_path / "out"
    build(tmp_path, out)
    runs = pd.read_parquet(out / "runs.parquet").set_index("traj_id")
    steps = pd.read_parquet(out / "steps.parquet")
    assert runs[["status", "include", "pop", "task"]].to_dict("index") == {
        "a": {"status": "aligned", "include": True, "pop": "F+", "task": "Do it."},
        "b": {"status": "count_mismatch", "include": False, "pop": "S", "task": "Do it."},
        "c": {"status": "no_artifact", "include": False, "pop": "F0", "task": None}}
    assert runs.n_steps.tolist()[:2] == [5, 5] and pd.isna(runs.loc["c", "n_steps"])
    assert runs.loc["a", "tau"] == 2 and pd.isna(runs.loc["b", "tau"]) and bool(runs.loc["a", "verified"])
    assert steps.groupby("traj_id").k.apply(list).to_dict() == {"a": [1, 2, 3, 4, 5], "b": [1, 2, 3, 4, 5]}
    assert not set(steps.columns) & LABEL_COLUMNS


def test_summary_counts_and_compares_with_p0(tmp_path):
    from qcd.build import summary

    runs = pd.DataFrame([
        {"traj_id": "a", "agent": "mini-SWE-agent", "bench": "TB", "status": "aligned", "n_steps": 2, "include": True, "pop": "F+"},
        {"traj_id": "b", "agent": "mini-SWE-agent", "bench": "TB", "status": "count_mismatch", "n_steps": 2, "include": False, "pop": "S"},
        {"traj_id": "c", "agent": "OpenHands", "bench": "TB", "status": "no_artifact", "n_steps": None, "include": False, "pop": "F0"}])
    p0 = tmp_path / "runs.csv"
    pd.DataFrame([{"traj_id": "a", "a1": "aligned", "n_rec": 2}, {"traj_id": "b", "a1": "aligned", "n_rec": 3},
                  {"traj_id": "c", "a1": "no_artifact", "n_rec": None}]).to_csv(p0, index=False)
    got = {(r["metric"], r["scope"]): r["value"] for r in summary(runs, p0)}
    assert got[("runs", "all")] == 3 and got[("runs", "mini-SWE-agent/TB")] == 2
    assert got[("status:aligned", "mini-SWE-agent/TB")] == 1 and got[("include", "all")] == 1 and got[("include:F+", "all")] == 1
    assert (got[("diff_vs_p0:status", "all")], got[("diff_vs_p0:n_steps", "all")]) == (1, 1)
