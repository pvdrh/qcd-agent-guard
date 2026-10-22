"""P4 phần train trên dữ liệu tổng hợp (design P4 §9): biến thể M1, vai trò fold và danh sách trắng của RQ3, chạy trọn ablate và rq3."""
import json

import numpy as np
import pandas as pd
import pytest

from qcd import p3, p4
from qcd.features import FEATURES, FEATURES_AEDIT, FEATURES_ATEST
from test_p3 import _runs


@pytest.fixture(scope="module")
def runs():
    return _runs()


@pytest.fixture
def two_configs(monkeypatch):
    real = p3.configs
    monkeypatch.setattr(p3, "configs", lambda m: real(m)[:2])


def _spy(monkeypatch):
    seen, real = [], p3.method_stats

    def spy(method, cfgs, train, score, *a, **kw):
        seen.append((train, score))
        return real(method, cfgs, train, score, *a, **kw)

    monkeypatch.setattr(p3, "method_stats", spy)
    return seen


def test_variant_columns_follow_drop_lists_and_keep_originals(runs):
    r0 = {**runs[0], "X": np.tile(np.arange(len(FEATURES), dtype=float), (5, 1))}  # cột i mang giá trị i
    for v, width in (("A1", 22), ("A2", 31), ("A3", 45), ("A1e", 30), ("A1t", 41), ("M1k", 50)):
        X = p4.variant_runs([r0], v)[0]["X"]
        assert X.shape == (5, width)
        assert [FEATURES[int(i)] for i in X[0, :min(width, len(FEATURES))]] == [f for f in FEATURES if f not in p4.DROP[v]]
    assert p4.variant_runs([r0], "M1k")[0]["X"][:, -1].tolist() == [1, 2, 3, 4, 5]
    assert r0["X"].shape == (5, 49) and set(p4.DROP["A1"]) == set(FEATURES_AEDIT) | set(FEATURES_ATEST)


def test_ablate_tune_and_final_end_to_end(runs, tmp_path, two_configs, monkeypatch):
    seen = _spy(monkeypatch)
    work, res = tmp_path / "work", tmp_path / "results"
    t1 = p4.ablate_tune(runs, {"x": "1"}, work, res, variants=("A1", "M1k"))
    tab, prm = pd.read_csv(t1 / "table.csv"), json.loads((t1 / "params.json").read_text(encoding="utf-8"))
    assert len(tab) == 2 * 15 * 2 and set(tab.method) == {"A1", "M1k"} and set(prm["selected"]) == {"A1", "M1k"}  # hàng đã đổi nhãn
    assert {train[0]["X"].shape[1] for train, _ in seen} == {22, 50}
    seen.clear()
    fin = p4.ablate_final(t1, runs, {"x": "1"}, work, res)
    for train, score in seen:  # fit trên 3 fold train, chấm fold hiệu chỉnh + fold test
        tf, sf = {r["fold"] for r in train}, {r["fold"] for r in score}
        assert len(tf) == 3 and len(sf) == 2 and not tf & sf and {r["pop"] for r in train} <= {"S", "F+"}
    tab, prm = pd.read_csv(fin / "table.csv"), json.loads((fin / "params.json").read_text(encoding="utf-8"))
    assert (tab.section == "threshold").sum() == 2 * 5 * 5 * 4 * 2 and (tab.section == "fit").sum() == 2 * 5 * 5
    path = prm["outputs"] + "/predictions.parquet"
    pred = pd.read_parquet(path)
    assert not p3.LABELS & set(pred.columns) and set(pred.method) == {"A1", "M1k"} and pred.margins.notna().all()
    assert p3.sha256(path) == prm["outputs_sha256"]["predictions.parquet"] and isinstance(prm["stop_i_trigger"], list)


def test_rq3_roles_partition_folds_and_exclude_target():
    for k in range(5):
        for t in p3.AGENTS:
            ro = p4.rq3_roles(k, t)
            assert sorted([*ro["tune"], *ro["cal"], ro["test"]]) == list(range(5)) and t not in ro["src"] and len(ro["src"]) == 3
    assert p4.rq3_roles(0, "OpenHands")["tune"] == (3, 4) and p4.rq3_roles(0, "OpenHands")["cal"] == (1, 2)


def test_allowed_rejects_runs_outside_whitelist(runs):
    ok = [r for r in runs if r["fold"] == 1 and r["agent"] == "OpenHands" and r["pop"] == "S"]
    assert p4.allowed(ok, (1,), ("OpenHands",), ("S",), "x") == ok
    for bad in ([r for r in runs if r["fold"] == 0], [r for r in runs if r["agent"] == "Terminus2"], [r for r in runs if r["pop"] == "F+"]):
        with pytest.raises(ValueError, match="danh sách trắng"):
            p4.allowed(ok + bad[:1], (1,), ("OpenHands",), ("S",), "x")


def test_rq3_keeps_target_and_test_folds_out_of_fitting(runs, tmp_path, two_configs, monkeypatch):
    seen = _spy(monkeypatch)
    res = p4.rq3(runs, {"x": "1"}, tmp_path / "work", tmp_path / "results", targets=("OpenHands", "Terminus2"))
    for train, score in seen:  # tune: fit 1 fold, chấm fold kia; final: fit 2 fold tune, chấm 2 fold hiệu chỉnh + fold test
        tf, sf = {r["fold"] for r in train}, {r["fold"] for r in score}
        assert not tf & sf and len(tf | sf) in (2, 5) and {r["pop"] for r in train} <= {"S", "F+"}
        assert len({r["agent"] for r in train}) == 3  # chỉ 3 scaffold nguồn
    prm = json.loads((res / "params.json").read_text(encoding="utf-8"))
    assert set(prm["selected"]) == {f"{k}:{t}" for k in range(5) for t in ("OpenHands", "Terminus2")}
    pr = p4.read_rq3(prm["outputs"] + "/predictions.parquet")
    assert len(pr) == 2 * 5 * 5 * 3  # (đích, seed, outer, vai trò): không ghi đè dù run S nguồn có ở 2 đích
    for (t, s, k, role), d in pr.items():
        rs = [r for r in runs if r["traj_id"] in d]
        if role == "test":
            assert {r["agent"] for r in rs} == {t} and {r["fold"] for r in rs} == {k}
        else:
            assert {r["pop"] for r in rs} == {"S"} and {r["fold"] for r in rs} <= set(p4.rq3_roles(k, t)["cal"])
            assert ({r["agent"] for r in rs} == {t}) == (role == "tgt_cal")
    src = {t: set(pr[(t, 0, 0, "src_cal")]) for t in ("OpenHands", "Terminus2")}
    assert src["OpenHands"] & src["Terminus2"]


def test_main_rejects_incomplete_commands():
    for argv in (["ablate"], ["ablate", "final"], ["rq3", "tune"]):
        with pytest.raises(SystemExit):
            p4.main(argv)
