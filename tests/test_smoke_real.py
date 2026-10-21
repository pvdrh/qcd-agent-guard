"""Smoke test baseline trên mẫu run thật của CodeTraceBench — KHÔNG đọc cột nhãn (quyết định #13).

Chỉ kiểm thống kê chạy được, hữu hạn, đúng độ dài; không tính metric nào cần nhãn (không gọi outcome, tune_objective).
"""
import hashlib
import math
from pathlib import Path

import pytest

from qcd.baselines import b2_stats, b4_stats, b4_symbol, b4_warmup, stat_b0, stuck_asis_alarm, stuck_stats
from qcd.detect import conformal_threshold, first_alarm, tie_u
from qcd.dubey import DUBEY_PY, run_dubey, to_dubey_steps
from qcd.features import run_features, steps_from_frame

DATA = Path(__file__).resolve().parents[1] / "data" / "processed" / "codetracebench-aa213b8"
LABELS = {"pop", "tau", "solved", "incorrect_steps", "step_count"}
pytestmark = pytest.mark.skipif(not DATA.is_dir(), reason="chưa có dữ liệu đã xử lý")


@pytest.fixture(scope="module")
def sample():
    """6 run `include` mỗi scaffold, theo thứ tự sha256(traj_id): (traj_id, agent, task, steps, p_err)."""
    import pandas as pd
    runs = pd.read_parquet(DATA / "runs.parquet", columns=["traj_id", "agent", "task_name", "include", "task"])
    assert not LABELS & set(runs.columns)
    runs = runs[runs.include].assign(h=lambda d: d.traj_id.map(lambda t: hashlib.sha256(t.encode()).hexdigest()))
    runs = runs.sort_values("h").groupby("agent").head(6)
    steps = pd.read_parquet(DATA / "steps.parquet", filters=[("traj_id", "in", list(runs.traj_id))])
    out = []
    for r in runs.itertuples():
        st = steps_from_frame(steps[steps.traj_id == r.traj_id].sort_values("k"))
        out.append((r.traj_id, r.agent, r.task, st, [f["p_err"] for f in run_features(r.task, st)]))
    assert len(out) == 24 and len({a for _, a, *_ in out}) == 4
    return out


def test_baseline_statistics_on_real_runs(sample):
    w = b4_warmup([len(st) for *_, st, _ in sample])
    by = {}  # (baseline, scaffold) → [(traj_id, thống kê)]
    for tid, agent, task, st, errs in sample:
        T = len(st)
        stats = {"B0": stat_b0(T), "B1": stuck_stats(st), "B2": b2_stats(errs, 0.2, 0.4),  # p0, p1 cố định, không ước từ nhãn
                 "B4": b4_stats([b4_symbol(s) for s in st], w, 3)}
        assert all(len(s) == T and all(map(math.isfinite, s)) for s in stats.values())
        assert all(a < b for a, b in zip(stats["B0"], stats["B0"][1:]))
        a = stuck_asis_alarm(st)
        assert a is None or 1 <= a <= T
        for name, s in stats.items():
            by.setdefault((name, agent), []).append((tid, s))
    alarms = 0
    for runs in by.values():  # α = 0,5: với 6 run mỗi nhóm, r = ⌈7·0,5⌉ = 4 ≤ n nên ngưỡng hữu hạn (α = 0,1 cho h = ∞, kiểm suông)
        thr = conformal_threshold([(max(s), tie_u(0, tid)) for tid, s in runs], 0.5)
        assert len(thr) == 2 and math.isfinite(thr[0])
        for tid, s in runs:
            a = first_alarm(s, tie_u(0, tid), thr)
            assert a is None or 1 <= a <= len(s)
            alarms += a is not None
    assert alarms > 0


@pytest.mark.skipif(not Path(DUBEY_PY).exists(), reason="chưa dựng venv Dubey")
def test_dubey_on_real_runs(sample):
    eps = {tid: to_dubey_steps(task, st, errs) for tid, _, task, st, errs in sample}
    ids = list(eps)  # fit trên 12 run đầu của mẫu, không xét nhãn
    cfg = {"channels": ["e", "m"], "K": 8, "reservoir_size": 128, "leak_rate": 0.3, "spectral_radius": 0.9, "cusum_k": 0.5}
    out = run_dubey({i: eps[i] for i in ids[:12]}, {i: eps[i] for i in ids[12:]}, cfg, seed=0)
    assert sorted(out) == sorted(ids[12:])
    for i in ids[12:]:
        assert len(out[i]["stat"]) == len(eps[i]) and all(map(math.isfinite, out[i]["stat"]))
