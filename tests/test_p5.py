from qcd import p5


def test_objective_any_has_no_fold_guard_and_needs_failures():
    S = {"traj_id": "s", "agent": "OpenHands", "fold": 0, "pop": "S", "tau": None}
    F = {"traj_id": "f", "agent": "OpenHands", "fold": 1, "pop": "F+", "tau": 2}
    assert p5.objective_any([S], {"s": [0.0, 1.0]}, outer=0) is None
    assert p5.objective_any([S, F], {"s": [0.0, 1.0], "f": [0.0, 5.0, 6.0]}, outer=0) == 1.0


import json
import math
import pathlib

import numpy as np
import pytest


def test_trial_stats_resets_cusum_at_each_prompt():
    from qcd.adapters import Step
    seg = [("p", [Step("shell", "Bash", "x", {}, "", "Exit code 1\nE", 1, 0)] * 2), ("q", [Step("shell", "Bash", "x", {}, "", "ok", 0, 0)])]
    trees = ((~0, (), (), (), (), (), (), (1.0,)),)  # một cây một lá: margin = 1
    assert p5.trial_stats(seg, trees, 0.0, 0.0, math.inf) == [1.0, 2.0, 1.0]


def toy_trials():
    T = []
    for i in range(10):
        for pop, stats in (("S", [0.0, 1.0 + i / 10]), ("F", [0.0, 3.0 + i / 10, 9.0])):
            T.append({"traj_id": f"{pop}{i}", "task_name": f"t{i}", "fold": i % 5, "pop": pop, "T": len(stats)})
    return T


def test_rq4_rows_never_calibrates_on_test_fold_and_reports_sections():
    T = toy_trials()
    st = {("M1-6", s): {t["traj_id"]: ([0.0, 1.0 + int(t["traj_id"][1:]) / 10] if t["pop"] == "S" else [0.0, 3.0, 9.0]) for t in T} for s in range(5)}
    st.update({("B0", s): {t["traj_id"]: [1.0, 2.0] if t["pop"] == "S" else [1.0, 2.0, 3.0] for t in T} for s in range(5)})
    rows = p5.rq4_rows(T, st, ("M1-6", "B0"))
    secs = {r["section"] for r in rows}
    assert {"threshold", "metric", "expected", "shipped", "oracle", "tier", "position", "test"} <= secs
    assert all("flag" in r for r in rows if r["section"] == "metric")
    for r in rows:
        if r["section"] == "threshold":
            assert r["n_cal"] == sum(1 for t in T if t["pop"] == "S" and t["fold"] != r["outer"])
    assert all(r["n_test_tasks"] == 2 for r in rows if r["section"] == "expected")  # trọng số của E8.2 (M4)
    assert all(r["pfa"] is not None and r["n_F"] == 10 for r in rows if r["section"] == "oracle" and r["outer"] == "all")
    test = next(r for r in rows if r["section"] == "test")
    assert 0 < test["p"] <= 1 and test["mde"] >= 0
    assert test["mde_design"] == pytest.approx(0.0166 * math.sqrt(271 / 10) * 2.802)  # n_F = 10 task có trial F


def test_rq4_rows_failed_counts_and_expected_zero_when_h_inf():
    T = [{"traj_id": f"{pop}{i}", "task_name": f"t{i}", "fold": i % 5, "pop": pop, "T": 2 if pop == "S" else 3}
         for i in range(40) for pop in ("S", "F")]
    bad = [t["traj_id"] for t in T if t["pop"] == "S" and t["fold"] == 0][:3]  # 3 run S lỗi: với n_cal = 32, α = 0,1 thì r = 30 → h = +∞ ("failed")
    mk = lambda: {t["traj_id"]: ([0.0, 1.0] if t["pop"] == "S" else [0.0, 3.0, 9.0]) for t in T}
    ok, err = mk(), mk()
    for b in bad:
        err[b] = None
    st = {("M1-6", s): err if s == 0 else ok for s in range(5)}
    st.update({("B0", s): ok for s in range(5)})
    rows = p5.rq4_rows(T, st, ("M1-6", "B0"))
    failed = {(r["method"], r["seed"], r["pop"]): r["n"] for r in rows if r["section"] == "failed"}
    assert failed[("M1-6", 0, "S")] == 3 and failed[("M1-6", 1, "S")] == 0 and failed[("M1-6", 0, "F")] == 0
    exp = {(r["method"], r["alpha"], r["seed"], r["outer"]): r for r in rows if r["section"] == "expected"}
    thr = {(r["method"], r["alpha"], r["seed"], r["outer"]): r for r in rows if r["section"] == "threshold"}
    assert len(exp) == 2 * 2 * 5 * 5 and all(e["n_test_tasks"] == 8 for e in exp.values())
    inf = [k for k, r in thr.items() if math.isinf(r["h"]) and r["inf_reason"] == "failed"]
    assert inf and all(exp[k]["mean"] == 0.0 for k in inf)
    assert all(exp[k]["mean"] > 0 for k, r in thr.items() if not math.isinf(r["h"]))
    em = {(r["method"], r["alpha"], r["seed"]): r["mean"] for r in rows if r["section"] == "expected_mean"}
    assert len(em) == 2 * 2 * 5
    for (m, a, s), v in em.items():  # mỗi fold có 8 task test → trọng số bằng nhau → trung bình thường của 5 e_j
        assert v == pytest.approx(sum(exp[(m, a, s, j)]["mean"] for j in range(5)) / 5)
    assert em[("M1-6", 0.1, 0)] < em[("M1-6", 0.1, 1)]  # seed 0 có 4 fold với h = +∞ (e_j = 0)


def test_latency_selfcheck_needs_every_replayed_trial_logged(monkeypatch):
    class Tr:
        def __init__(self, name):
            self.name = name
    monkeypatch.setattr(p5, "_train", lambda run: ({"logit_pi": 0.0, "selected": {"delta": 0.0, "c": 1.0}}, {0: None}))
    monkeypatch.setattr(p5, "_segments", lambda t: None)
    monkeypatch.setattr(p5, "trial_stats", lambda *a: [1.0, 2.0])
    log = lambda s: {"event": "PostToolBatch", "mode": "observe", "session": s, "ws": [1.0, 2.0]}
    assert p5._latency_selfcheck([log("a"), log("b")], "r", [Tr("a"), Tr("b")]) == 0.0
    with pytest.raises(RuntimeError):
        p5._latency_selfcheck([log("a")], "r", [Tr("a"), Tr("b")])  # trial b phát lại mà không có log
    with pytest.raises(RuntimeError):
        p5._latency_selfcheck([], "r", [Tr("a")])


def test_rq4_and_latency_smoke_on_synthetic_tree(tmp_path, monkeypatch):
    """Chạy rq4 và latency xuyên suốt trên cây TB2 tổng hợp (3 task × 2 trial từ transcript spike); không khẳng định giá trị metric nào."""
    import hashlib
    import marshal
    import shutil
    import tempfile

    import lightgbm as lgb
    import pandas as pd

    from qcd import tb2
    from qcd.features import FEATURES
    fx = pathlib.Path(__file__).parent / "fixtures" / "claude_code" / "spike_transcript.jsonl"
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path))  # latency tạo thư mục qcd-latency-* ở đây, không ở %TEMP%
    root = tmp_path / "tb2"
    for task in ("a-task", "b-task", "c-task"):
        for k, pop in enumerate(("S", "F")):
            t = root / tb2.JOB / f"{task}__{k}{pop}"
            (t / "agent" / "sessions" / "projects" / "x").mkdir(parents=True)
            (t / "verifier").mkdir()
            shutil.copy(fx, t / "agent" / "sessions" / "projects" / "x" / "s.jsonl")
            if task == "a-task" and pop == "S":  # một subagent để chạy nhánh phát lại subagent
                (t / "agent" / "sessions" / "projects" / "x" / "s" / "subagents").mkdir(parents=True)
                shutil.copy(fx, t / "agent" / "sessions" / "projects" / "x" / "s" / "subagents" / "agent-a.jsonl")
            (t / "verifier" / "reward.txt").write_text("1" if pop == "S" else "0")
            (t / "result.json").write_text('{"exception_info": null}')
    ses = pd.DataFrame([tb2.structure(t) for t in tb2.trial_dirs(root)])
    out = pd.DataFrame([{**tb2.structure(t), **tb2.outcomes(t)} for t in tb2.trial_dirs(root)])
    runs = {}
    for name, df in (("ses", ses), ("out", out)):
        runs[name] = tmp_path / name
        runs[name].mkdir()
        df.to_csv(runs[name] / "table.csv", index=False)
        (runs[name] / "params.json").write_text("{}")
    rng = np.random.default_rng(0)
    X = rng.normal(size=(200, len(FEATURES)))
    b = lgb.train({"objective": "binary", "num_leaves": 4, "verbose": -1, "num_threads": 1}, lgb.Dataset(X, (X[:, 0] > 0).astype(float)), 5)
    js = b.dump_model()
    tr = tmp_path / "train"
    tr.mkdir()
    sha = {}
    for s in range(5):
        (tr / f"m1_s{s}.bin").write_bytes(marshal.dumps(p5.gbdt.compact(js)))
        sha[f"m1_s{s}.bin"] = hashlib.sha256((tr / f"m1_s{s}.bin").read_bytes()).hexdigest()
    (tr / "params.json").write_text(json.dumps({"variant": "M1-6", "selected": {"delta": 0.1, "c": 5.0}, "logit_pi": 0.0, "outputs": str(tr),
                                                 "outputs_sha256": sha}))
    res = tmp_path / "results"
    r1 = p5.rq4(runs["ses"], runs["out"], {"M1-6": tr}, root=root, results_root=res)
    assert (r1 / "table.csv").exists() and (r1 / "params.json").exists()
    r2 = p5.latency(runs["ses"], tr, r1, ["observe"], trials_per_task=1, root=root, results_root=res)
    assert (r2 / "table.csv").exists()
    assert json.loads((r2 / "params.json").read_text())["selfcheck_max_abs_diff"] <= 1e-6
    assert tb2.sub_batches(next(tb2.subagent_sessions(t) for t in tb2.trial_dirs(root) if tb2.subagent_sessions(t))[0])  # fixture là transcript subagent hợp lệ
    monkeypatch.setattr(p5, "_latency_selfcheck", lambda *a: (_ for _ in ()).throw(RuntimeError("lệch giả")))
    with pytest.raises(RuntimeError, match="lệch giả"):
        p5.latency(runs["ses"], tr, r1, ["observe"], trials_per_task=1, root=root, results_root=res)
    kept = sorted((res / "rq4-latency").iterdir())[-1]  # run vẫn được ghi
    assert "RuntimeError: lệch giả" in json.loads((kept / "params.json").read_text(encoding="utf-8"))["selfcheck_error"] and (kept / "table.csv").exists()
