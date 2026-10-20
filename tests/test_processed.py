"""Kiểm dữ liệu đã xử lý của P1 (checkpoint P1 trong plan). Bỏ qua nếu chưa chạy qcd/build.py."""
import os

import pandas as pd
import pytest

from tests.test_build import CTB, P0_RUNS, REPO, changed_since_p0

OUT = os.path.join(REPO, "data", "processed", "codetracebench-aa213b8")
pytestmark = pytest.mark.skipif(not os.path.isfile(os.path.join(OUT, "steps.parquet")), reason="chưa có dữ liệu đã xử lý")


@pytest.fixture(scope="module")
def runs():
    return pd.read_parquet(os.path.join(OUT, "runs.parquet"))


@pytest.fixture(scope="module")
def steps():
    return pd.read_parquet(os.path.join(OUT, "steps.parquet"))


def test_shape_and_keys(runs, steps):
    assert len(runs) == 3316 and runs.traj_id.is_unique
    assert not steps.duplicated(["traj_id", "k"]).any()
    assert set(steps.traj_id) <= set(runs.traj_id)


def test_no_missing_values_where_required(runs, steps):
    assert not runs[["traj_id", "agent", "bench", "model", "task_name", "fold", "step_count", "status", "include"]].isna().any().any()
    assert not steps[["traj_id", "k", "kind", "tool", "command", "args", "message", "obs", "turn"]].isna().any().any()
    assert runs.tau.notna().eq(runs.incorrect_steps.str.len() > 0).all()
    assert runs["pop"].isna().eq(runs.solved.isna()).all()
    parsed = runs.status.isin(["aligned", "count_mismatch"])
    assert runs.task[parsed].notna().all() and runs.n_steps[parsed].notna().all() and runs.digest[parsed].notna().all()


def test_steps_table_has_no_label_or_metadata_columns(runs, steps):
    import pyarrow.parquet as pq

    manifest = set(pq.read_schema(os.path.join(CTB, "bench_manifest.full.parquet")).names) if os.path.isdir(CTB) else set()
    assert set(steps.columns) & (set(runs.columns) | manifest) == {"traj_id"}


def test_no_task_in_two_folds(runs):
    assert runs.groupby("task_name").fold.nunique().max() == 1 and set(runs.fold) <= set(range(5))


def test_aligned_runs_have_step_count_steps_numbered_1_to_n(runs, steps):
    al = runs[runs.status == "aligned"].set_index("traj_id")
    ks = steps[steps.traj_id.isin(al.index)].groupby("traj_id").k.agg(["min", "max", "count"])
    assert (ks["min"] == 1).all() and (ks["max"] == ks["count"]).all() and ks["count"].eq(al.step_count.loc[ks.index]).all()


def test_included_runs_satisfy_part_a_and_amendment_1(runs):
    inc = runs[runs.include]
    assert inc.status.eq("aligned").all() and inc.step_count.ge(5).all() and (inc.tau.isna() | (inc.tau <= inc.step_count)).all()
    assert inc["pop"].notna().all() and inc.dup.isin(["unique", "kept"]).all()
    assert inc.digest.is_unique  # mỗi trajectory chỉ một lần


def test_differences_from_p0_only_where_rules_changed(runs):
    p0 = pd.read_csv(P0_RUNS).set_index("traj_id")
    j = runs.set_index("traj_id").join(p0[["a1", "n_rec"]])
    diff = (j.status != j.a1) | (pd.to_numeric(j.n_steps).fillna(-1) != j.n_rec.fillna(-1))
    assert all(changed_since_p0(r.agent, r.bench, r.n_rec) for r in j[diff].itertuples())


def test_terminus2_screen_only_on_last_command_of_each_episode(runs, steps):
    t2 = steps[steps.traj_id.isin(runs.traj_id[runs.agent == "Terminus2"])]
    not_last = t2.duplicated(["traj_id", "turn"], keep="last")
    assert t2.obs[not_last].eq("").all()
