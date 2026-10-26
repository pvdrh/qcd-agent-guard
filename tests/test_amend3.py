"""Amendment 3 (design docs/2026-10-26-amendment-3/design.md §8): M1-out, X1–X5 và tự kiểm hồi quy, trên dữ liệu tổng hợp."""
import json
import math
import shutil

import numpy as np
import pandas as pd
import pytest

from qcd import amend3, metrics, p3, p4_eval
from test_p3 import _runs


@pytest.fixture(scope="module")
def runs():
    return _runs()


@pytest.fixture
def two_configs(monkeypatch):
    real = p3.configs
    monkeypatch.setattr(p3, "configs", lambda m: real(m)[:2])


def test_outcome_runs_label_every_step_of_failed_runs_and_hide_tau(runs):
    out = amend3.outcome_runs(runs)
    for r, o in zip(runs, out):
        assert o["tau"] is None and o["y"].tolist() == [float(r["pop"] != "S")] * len(r["X"]) and o["X"] is r["X"]
    assert all(r["y"] is None for r in runs if r["pop"] == "F0") and any(r["tau"] for r in runs)  # run gốc không đổi


def test_objective_out_counts_alarms_on_failed_runs_without_reading_tau():
    val = [{"traj_id": t, "agent": "OpenHands", "pop": p, "fold": 2, "tau": None}
           for t, p in (("s1", "S"), ("s2", "S"), ("f1", "F+"), ("f2", "F0"), ("f3", "F0"))]
    stats = {"s1": [0.0, 1.0], "s2": [0.0, 2.0], "f1": [5.0], "f2": [0.5], "f3": None}
    assert amend3.objective_out(val, stats, 0) == 0.5  # ngưỡng = cặp thứ ⌈0,9·2⌉ = 2 của S; f1 báo, f2 không; f3 (F⁰ lỗi) bị loại
    assert amend3.objective_out(val, {**stats, "f2": [3.0]}, 0) == 1.0  # đổi báo động trên F⁰ thì mục tiêu đổi
    swapped = [{**r, "pop": {"F+": "F0", "F0": "F+"}.get(r["pop"], r["pop"]), "tau": 99} for r in val[:4]] + val[4:]
    assert amend3.objective_out(swapped, stats, 0) == 0.5  # không đọc tau, không phân biệt F⁺ với F⁰
    assert amend3.objective_out(val, {**stats, "f1": None}, 0) == 0.0  # F⁺ lỗi: không báo động, vẫn ở mẫu số (F1.5)
    with pytest.raises(ValueError, match="D13"):
        amend3.objective_out(val, stats, 2)


def test_ties_counts_configs_equal_to_the_best_mean():
    rows = [{"outer": 0, "config_id": i, "objective": x} for i, x in ((0, 0.5), (0, 0.7), (1, 0.6), (1, 0.6), (2, None))]
    assert amend3.ties(rows) == {"0": 2}


def test_tune_and_final_train_on_all_populations_and_write_predictions(runs, tmp_path, two_configs, monkeypatch):
    seen, real = [], p3.method_stats

    def spy(method, cfgs, train, score, *a, **kw):
        seen.append({r["pop"] for r in train})
        assert all(r["tau"] is None for r in train + score)
        return real(method, cfgs, train, score, *a, **kw)

    monkeypatch.setattr(p3, "method_stats", spy)
    inp = {"x": "1"}
    t1 = amend3.tune(runs, inp, tmp_path / "work", tmp_path / "res")
    t2 = amend3.final(t1, runs, inp, tmp_path / "work", tmp_path / "res")
    assert seen and all(s == {"S", "F+", "F0"} for s in seen)
    t1p, prm = (json.loads((t / "params.json").read_text(encoding="utf-8")) for t in (t1, t2))
    assert set(t1p["selected"][amend3.OUT_ID]) == set(t1p["ties"]) == {str(k) for k in range(5)}
    assert prm["methods"] == [amend3.OUT_ID] and set(prm["selected"][amend3.OUT_ID]) == {str(k) for k in range(5)}
    pred = pd.read_parquet(prm["outputs"] + "/predictions.parquet")
    assert set(pred.method) == {amend3.OUT_ID} and set(pred.role) == {"cal", "test"} and pred.margins.map(len).gt(0).all()
    tab = pd.read_csv(t2 / "table.csv")
    assert {"threshold", "stop_i", "fit"} <= set(tab.section) and len(tab[(tab.section == "fit") & (tab.param == "pi")]) == 25
    with pytest.raises(SystemExit, match="không phải run tune"):
        amend3.final(t2, runs, inp, tmp_path / "work", tmp_path / "res")
