"""P3 trên dữ liệu tổng hợp (design P3 §9): cấu hình, fold, mục tiêu, điểm dừng, chống rò nhãn, chạy trọn tune + final."""
import json
import math
import os

import numpy as np
import pandas as pd
import pytest

from qcd import p3
from qcd.adapters import Step
from qcd.baselines import b4_symbol, stuck_stats
from qcd.detect import INF, tune_objective
from qcd.dubey import DUBEY_PY, to_dubey_steps
from qcd.features import FEATURES


def _runs(n_tasks=60, seed=0):
    """Run tổng hợp đủ khóa như p3.load(); fold = chỉ số task mod 5; F⁺ có tín hiệu mạnh ở feature 0 từ τ."""
    rng = np.random.default_rng(seed)
    out = []
    for t in range(n_tasks):
        for a in p3.AGENTS:
            for j in range(int(rng.integers(1, 3))):
                T, pop = int(rng.integers(6, 15)), str(rng.choice(["S", "S", "F+", "F0"]))
                tau = int(rng.integers(2, T + 1)) if pop == "F+" else None
                X = rng.normal(size=(T, len(FEATURES)))
                X[rng.random((T, len(FEATURES))) < 0.1] = np.nan
                if tau:
                    X[tau - 1:, 0] = 4.0
                perr = [float(x > 1.5) for x in np.nan_to_num(X[:, 0])]
                steps = [Step("shell", "bash", f"ls {int(rng.integers(0, 3))}", obs=f"o{int(rng.integers(0, 2))}") for _ in range(T)]
                out.append({"traj_id": f"t{t:03d}-{a}-{j}", "agent": a, "task_name": f"task{t}", "fold": t % 5, "pop": pop, "tau": tau,
                            "X": X, "y": None if pop == "F0" else (np.arange(1, T + 1) >= (tau or T + 1)).astype(float),
                            "perr": perr, "b1": stuck_stats(steps), "b4sym": [b4_symbol(s) for s in steps],
                            "dubey": to_dubey_steps(f"task {t}", steps, perr)})
    return sorted(out, key=lambda r: r["traj_id"])


@pytest.fixture(scope="module")
def runs():
    return _runs()


@pytest.fixture
def two_configs(monkeypatch):
    real = p3.configs
    monkeypatch.setattr(p3, "configs", lambda m: real(m)[:2])


def test_configs_follow_registered_budget():
    m1, b3 = p3.configs("M1"), p3.configs("B3")
    assert len(m1) == len(b3) == 30 and m1[0] == p3.M1_DEFAULT and b3[0] == p3.B3_DEFAULT
    assert len({json.dumps(c, sort_keys=True) for c in m1}) == 30 and m1 == p3.configs("M1")  # không lặp, tất định
    assert len(p3.product(p3.M1_GRID)) == 5184 and len(p3.product(p3.B3_GRID)) == 324
    assert [len(p3.configs(m)) for m in ("M2", "B2", "B4", "B0", "B1")] == [24, 12, 5, 1, 1]


def test_splits_use_ten_train_pairs_and_never_test_or_cal():
    sp = p3.splits()
    assert len(sp) == 10 and sum(map(len, sp.values())) == 15
    for pair, ks in sp.items():
        for k, v in ks:
            roles = p3.outer_roles(k)
            assert set(pair) | {v} == set(roles["train"]) and not set(pair) & {k, roles["cal"], v}


def test_b2_fit_error_when_p0_is_zero(runs):
    train = [dict(r, perr=[0.0] * len(r["perr"])) for r in p3.pick(runs, (0, 1))]
    with pytest.raises(p3.FitError):
        p3.b2_params(train, 1.5, "pooled")  # p0 = 0 → p1 = 1,5 · p0 = 0
    out = p3.method_stats("B2", [{"rule": 1.5, "scope": "pooled"}], train, p3.pick(runs, (2,)))
    assert "error" in out[(0, 0)]
