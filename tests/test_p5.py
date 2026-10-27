from qcd import p5


def test_objective_any_has_no_fold_guard_and_needs_failures():
    S = {"traj_id": "s", "agent": "OpenHands", "fold": 0, "pop": "S", "tau": None}
    F = {"traj_id": "f", "agent": "OpenHands", "fold": 1, "pop": "F+", "tau": 2}
    assert p5.objective_any([S], {"s": [0.0, 1.0]}, outer=0) is None
    assert p5.objective_any([S, F], {"s": [0.0, 1.0], "f": [0.0, 5.0, 6.0]}, outer=0) == 1.0


import math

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
