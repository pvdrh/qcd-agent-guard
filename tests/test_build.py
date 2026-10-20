import json
import os

import pandas as pd
import pytest

from qcd.adapters import Step
from qcd.build import parse_run, step_rows

REPO = os.path.join(os.path.dirname(__file__), "..")
CTB = os.path.join(REPO, "data", "raw", "codetracebench")
P0_RUNS = os.path.join(REPO, "results", "p0-probe", "20261020-171655_seed0", "runs.csv")

MINI2 = {"info": {}, "trajectory_format": "mini-swe-agent-1", "messages": [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Please solve this issue: Do it.\n\nYou can execute bash commands and edit files."},
    {"role": "assistant", "content": "THOUGHT: a\n\n```bash\nls\n```"}, {"role": "user", "content": "<returncode>0</returncode>\n<output>\nx\n</output>"},
    {"role": "assistant", "content": "THOUGHT: b\n\n```bash\npwd\n```"}, {"role": "user", "content": "<returncode>0</returncode>\n<output>\n/app\n</output>"},
]}


def changed_since_p0(agent, bench, p0_n_rec):
    """Run mà amendment 1 / bản sửa P1 đổi kết quả tách step: OpenHands-SWE (log dài nhất) và run P0 đọc ra 0 step."""
    return (agent, bench) == ("OpenHands", "SWE") or p0_n_rec == 0


def test_parse_run_status(make_artifact, tmp_path):
    ok = make_artifact({"m/agent-logs/mini.traj.json": json.dumps(MINI2).encode()})
    bad_json = make_artifact({"m/agent-logs/mini.traj.json": b"{not json"}, name="bad.tar.zst")
    empty = make_artifact({"m/sessions/agent.log": b"x"}, name="empty.tar.zst")
    (tmp_path / "junk.tar.zst").write_bytes(b"not a zstd stream")
    got = {case: parse_run("mini-SWE-agent", "TB", n, rel, tmp_path)[2] for case, n, rel in [
        ("aligned", 2, ok.name), ("mismatch", 3, ok.name), ("no_path", 2, None), ("missing", 2, "missing.tar.zst"),
        ("bad_json", 2, bad_json.name), ("junk", 2, "junk.tar.zst"), ("no_trajectory", 2, empty.name)]}
    assert got == {"aligned": "aligned", "mismatch": "count_mismatch", "no_path": "no_artifact", "missing": "no_artifact",
                   "bad_json": "parse_error", "junk": "parse_error", "no_trajectory": "parse_error"}


def test_parse_run_returns_task_steps_and_content_digest(make_artifact, tmp_path):
    a = make_artifact({"m/agent-logs/mini.traj.json": json.dumps(MINI2).encode()}, name="a.tar.zst")
    b = make_artifact({"other/dir/mini.traj.json": json.dumps(MINI2).encode()}, name="b.tar.zst")  # cùng nội dung, khác đường dẫn
    c = make_artifact({"m/agent-logs/mini.traj.json": json.dumps({**MINI2, "info": {"x": 1}}).encode()}, name="c.tar.zst")
    task, steps, _, digest_a = parse_run("mini-SWE-agent", "TB", 2, a.name, tmp_path)
    assert (task, [s.command for s in steps]) == ("Do it.", ["ls", "pwd"])
    assert digest_a == parse_run("mini-SWE-agent", "TB", 2, b.name, tmp_path)[3] != parse_run("mini-SWE-agent", "TB", 2, c.name, tmp_path)[3]
    assert parse_run("mini-SWE-agent", "TB", 2, None, tmp_path) == (None, None, "no_artifact", None)


def test_step_rows_number_steps_from_1_and_store_args_as_json():
    rows = step_rows("t1", [Step("shell", "bash", "ls", obs="a", exit_code=0), Step("edit", "edit", args={"path": "/a.py"}, turn=1)])
    assert [(r["traj_id"], r["k"], r["kind"], r["args"], r["exit_code"], r["turn"]) for r in rows] == [
        ("t1", 1, "shell", "{}", 0, 0), ("t1", 2, "edit", '{"path": "/a.py"}', None, 1)]


@pytest.mark.skipif(not os.path.isdir(CTB), reason="cần CodeTraceBench ở data/raw/codetracebench")
def test_parse_run_matches_p0_counts_on_real_sample_where_rules_did_not_change():
    import pyarrow.parquet as pq

    man = pq.read_table(os.path.join(CTB, "bench_manifest.full.parquet")).to_pandas().set_index("traj_id")
    p0 = pd.read_csv(P0_RUNS)
    sample = p0.groupby(["agent", "bench", "a1"]).head(2)  # 2 run mỗi (scaffold, benchmark, trạng thái P0)
    checked = 0
    for r in sample.itertuples():
        if changed_since_p0(r.agent, r.bench, r.n_rec):
            continue
        m = man.loc[r.traj_id]
        _, steps, status, _ = parse_run(r.agent, r.bench, int(m.step_count), m.artifact_path, CTB)
        assert (status, None if steps is None else len(steps)) == (r.a1, None if pd.isna(r.n_rec) else int(r.n_rec)), r.traj_id
        checked += 1
    assert checked >= 15


def write_manifest(root, rows, verified):
    import pyarrow as pa
    import pyarrow.parquet as pq

    pq.write_table(pa.Table.from_pylist(rows), os.path.join(root, "bench_manifest.full.parquet"))
    pq.write_table(pa.Table.from_pylist([{"traj_id": t} for t in verified]), os.path.join(root, "bench_manifest.verified.parquet"))


def man_row(traj_id, agent, solved, step_count, incorrect, artifact_path):
    return {"traj_id": traj_id, "agent": agent, "model": "M", "task_name": "fix-git", "solved": solved, "step_count": step_count,
            "incorrect_stages": [{"incorrect_step_ids": incorrect, "stage_id": 1, "unuseful_step_ids": []}] if incorrect else [],
            "source_relpath": f"{agent.lower()}/M/x", "artifact_path": artifact_path, "difficulty": "hard", "trial_name": "t1"}


def mini_traj(n):
    msgs = MINI2["messages"][:2]
    for i in range(n):
        msgs += [{"role": "assistant", "content": f"THOUGHT: {i}\n\n```bash\necho {i}\n```"},
                 {"role": "user", "content": f"<returncode>0</returncode>\n<output>\n{i}\n</output>"}]
    return json.dumps({**MINI2, "messages": msgs}).encode()


def test_build_writes_runs_with_status_and_steps_without_label_columns(make_artifact, tmp_path):
    import pyarrow.parquet as pq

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
    manifest_columns = set(pq.read_schema(tmp_path / "bench_manifest.full.parquet").names)
    assert set(steps.columns) & (set(runs.reset_index().columns) | manifest_columns) == {"traj_id"}  # Phần A §8: không cột nhãn/metadata nào


def test_build_keeps_one_run_per_identical_trajectory_and_drops_conflicting_groups(make_artifact, tmp_path):
    from qcd.build import build

    for name, n in [("d1", 5), ("d2", 5), ("e1", 6), ("e2", 6), ("f", 7)]:
        make_artifact({"m/agent-logs/mini.traj.json": mini_traj(n)}, name=f"{name}.tar.zst")
    write_manifest(tmp_path, [man_row("d1", "mini-SWE-agent", False, 5, [2], "d1.tar.zst"), man_row("d2", "mini-SWE-agent", False, 5, [2], "d2.tar.zst"),
                              man_row("e1", "mini-SWE-agent", False, 6, [2], "e1.tar.zst"), man_row("e2", "mini-SWE-agent", False, 6, [4], "e2.tar.zst"),
                              man_row("f", "mini-SWE-agent", None, 7, [], "f.tar.zst")], verified=["d2"])
    runs = build(tmp_path, tmp_path / "out").set_index("traj_id")
    assert runs[["dup", "include"]].to_dict("index") == {
        "d1": {"dup": "duplicate", "include": False}, "d2": {"dup": "kept", "include": True},
        "e1": {"dup": "conflict", "include": False}, "e2": {"dup": "conflict", "include": False},
        "f": {"dup": None, "include": False}}  # f: solved không rõ → không thuộc quần thể nào (amendment 1)


def test_summary_counts_exclusions_and_compares_with_p0(tmp_path):
    from qcd.build import summary

    runs = pd.DataFrame([
        {"traj_id": "a", "agent": "mini-SWE-agent", "bench": "TB", "status": "aligned", "n_steps": 2, "include": True, "pop": "F+", "dup": "kept"},
        {"traj_id": "b", "agent": "mini-SWE-agent", "bench": "TB", "status": "count_mismatch", "n_steps": 2, "include": False, "pop": "S", "dup": None},
        {"traj_id": "c", "agent": "OpenHands", "bench": "TB", "status": "no_artifact", "n_steps": None, "include": False, "pop": "F0", "dup": None},
        {"traj_id": "d", "agent": "mini-SWE-agent", "bench": "TB", "status": "aligned", "n_steps": 2, "include": False, "pop": "F+", "dup": "duplicate"},
        {"traj_id": "e", "agent": "Terminus2", "bench": "TB", "status": "aligned", "n_steps": 9, "include": False, "pop": None, "dup": None}])
    p0 = tmp_path / "runs.csv"
    pd.DataFrame([{"traj_id": "a", "a1": "aligned", "n_rec": 2}, {"traj_id": "b", "a1": "aligned", "n_rec": 3},
                  {"traj_id": "c", "a1": "no_artifact", "n_rec": None}, {"traj_id": "d", "a1": "aligned", "n_rec": 2},
                  {"traj_id": "e", "a1": "aligned", "n_rec": 9}]).to_csv(p0, index=False)
    got = {(r["metric"], r["scope"]): r["value"] for r in summary(runs, p0)}
    assert got[("runs", "all")] == 5 and got[("runs", "mini-SWE-agent/TB")] == 3
    assert got[("status:aligned", "mini-SWE-agent/TB")] == 2 and got[("include", "all")] == 1 and got[("include:F+", "all")] == 1
    assert (got[("excluded:solved_null", "all")], got[("excluded:duplicate", "all")], got[("excluded:conflict", "all")]) == (1, 1, 0)
    assert (got[("diff_vs_p0:status", "all")], got[("diff_vs_p0:n_steps", "all")]) == (1, 1)
