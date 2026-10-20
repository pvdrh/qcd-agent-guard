import numpy as np
import pandas as pd
import pytest

from qcd.labels import bench, fold, include, population, run_table, tau


@pytest.mark.parametrize("task, want", [
    ("abc", 0),
    ("fix-git", 2),
    ("instance_ansible__ansible-0fd88717c953b92ed8a50495d55e630eb5d59166-vba6da65a0f3baefda7a058ebbd0a8dcafb8512f5", 1),
    ("phân-tích", 0),  # mã hóa latin-1 sẽ cho 3
])
def test_fold_is_sha256_of_utf8_task_name_mod_5(task, want):
    assert fold(task) == want


def stage(incorrect, unuseful=()):
    return {"incorrect_step_ids": np.array(incorrect, dtype=np.int64), "stage_id": 1, "steps": np.array([], dtype=object),
            "unuseful_step_ids": np.array(unuseful, dtype=np.int64)}


def test_tau_is_first_incorrect_step_over_all_stages_ignoring_unuseful():
    assert tau(np.array([stage([7, 9], [1]), stage([4])], dtype=object)) == 4
    assert tau(np.array([stage([], [3])], dtype=object)) is None
    assert tau(np.array([], dtype=object)) is None


@pytest.mark.parametrize("solved, t, want", [(True, 4, "S"), (True, None, "S"), (False, 4, "F+"), (False, None, "F0"), (False, pd.NA, "F0"),
                                             (False, float("nan"), "F0"), (None, 4, None), (pd.NA, None, None)])  # solved không rõ: amendment 1
def test_population(solved, t, want):
    assert population(solved, t) == want


@pytest.mark.parametrize("source_relpath, want", [("swe_raw/openhands__pro/x", "SWE"), ("terminus2/A/b", "TB"), (None, "TB")])
def test_bench_from_source_relpath(source_relpath, want):
    assert bench(source_relpath) == want


@pytest.mark.parametrize("step_count, status, t, pop, want", [
    (5, "aligned", None, "S", True), (4, "aligned", None, "S", False), (30, "count_mismatch", None, "S", False),
    (10, "aligned", 10, "F+", True), (10, "aligned", 11, "F+", False), (10, "aligned", 1, "F+", True),
    (10, "aligned", pd.NA, "F0", True), (10, "aligned", None, None, False),
])
def test_include_applies_part_a_filters(step_count, status, t, pop, want):
    assert include(step_count, status, t, pop) == want


def test_run_table_keeps_labels_per_run():
    man = pd.DataFrame([
        {"traj_id": "a", "agent": "Terminus2", "model": "M", "task_name": "fix-git", "solved": False, "step_count": 12,
         "incorrect_stages": np.array([stage([9, 7])], dtype=object), "source_relpath": "terminus2/M/x", "artifact_path": "bench_artifacts/full/a.tar.zst",
         "difficulty": "hard", "category": "git", "trial_name": "t1"},
        {"traj_id": "b", "agent": "OpenHands", "model": "M", "task_name": "abc", "solved": True, "step_count": 30,
         "incorrect_stages": np.array([], dtype=object), "source_relpath": "swe_raw/openhands__pro/y", "artifact_path": None,
         "difficulty": "easy", "category": "x", "trial_name": "t2"},
        {"traj_id": "c", "agent": "Terminus2", "model": "M", "task_name": "abc", "solved": None, "step_count": 8,
         "incorrect_stages": np.array([stage([3])], dtype=object), "source_relpath": "terminus2/M/z", "artifact_path": "c.tar.zst",
         "difficulty": "easy", "category": "x", "trial_name": "t3"},
    ])
    t = run_table(man, verified={"b"})
    assert t.to_dict("records") == [
        {"traj_id": "a", "agent": "Terminus2", "bench": "TB", "model": "M", "task_name": "fix-git", "fold": 2, "verified": False, "solved": False,
         "step_count": 12, "tau": 7, "incorrect_steps": [7, 9], "pop": "F+", "artifact_path": "bench_artifacts/full/a.tar.zst"},
        {"traj_id": "b", "agent": "OpenHands", "bench": "SWE", "model": "M", "task_name": "abc", "fold": 0, "verified": True, "solved": True,
         "step_count": 30, "tau": None, "incorrect_steps": [], "pop": "S", "artifact_path": None},
        {"traj_id": "c", "agent": "Terminus2", "bench": "TB", "model": "M", "task_name": "abc", "fold": 0, "verified": False, "solved": None,
         "step_count": 8, "tau": 3, "incorrect_steps": [3], "pop": None, "artifact_path": "c.tar.zst"},
    ]
