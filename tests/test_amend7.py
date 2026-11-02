"""Amendment 7 (docs/2026-11-02-learning-curve/preregistration-part-b-amendment-7.md): tập con train, tự kiểm LC100, hồi quy E1, trên dữ liệu tổng hợp."""
import json
import math
import pathlib
import shutil

import pandas as pd
import pytest

from qcd import amend7, metrics, p3
from test_p3 import _runs


@pytest.fixture(scope="module")
def runs():
    return _runs()


def test_keep_tasks_is_nested_deterministic_and_takes_ceil_per_fold(runs):
    n = {j: len({r["task_name"] for r in runs if r["fold"] == j and r["pop"] in ("S", "F+")}) for j in range(5)}
    for d in range(2):
        prev = set()
        for f in amend7.FRACS:
            keep = amend7.keep_tasks(runs, f, d)
            assert keep == amend7.keep_tasks(runs, f, d)  # tất định
            assert prev <= keep  # lồng nhau (L1.4)
            for j in range(5):
                got = {r["task_name"] for r in runs if r["fold"] == j and r["task_name"] in keep}
                assert len(got) == math.ceil(f * n[j])  # L1.3
            prev = keep
    assert amend7.keep_tasks(runs, 0.5, 0) != amend7.keep_tasks(runs, 0.5, 1)  # lượt rút khác → tập khác
    assert amend7.keep_tasks(runs, 1.0, 0) == {r["task_name"] for r in runs if r["pop"] in ("S", "F+")}


def test_subset_keeps_whole_tasks_without_f0(runs):
    sub = amend7.subset(runs, 0.5, 0)
    keep = amend7.keep_tasks(runs, 0.5, 0)
    assert {r["pop"] for r in sub} <= {"S", "F+"}
    assert {r["traj_id"] for r in sub} == {r["traj_id"] for r in runs if r["task_name"] in keep and r["pop"] in ("S", "F+")}


def test_max_diff():
    a = {"x": [0.0, 1.0], "y": None}
    assert amend7.max_diff(a, {"x": [0.0, 1.0], "y": None}) == 0.0
    assert amend7.max_diff(a, {"x": [0.0, 1.5], "y": None}) == 0.5
    assert amend7.max_diff(a, {"x": [0.0, 1.0], "y": [1.0]}) == math.inf  # khác chỗ None
    assert amend7.max_diff(a, {"x": [0.0], "y": None}) == math.inf  # khác độ dài
    assert amend7.max_diff(a, {"x": [0.0, 1.0]}) == math.inf  # khác tập run
    for x, y in (([1.0, math.nan], [1.0, 0.5]), ([math.nan, 1.0], [0.5, 1.0])):  # NaN một phía là lệch, ở mọi vị trí
        assert amend7.max_diff({"x": x}, {"x": y}) == math.inf
    assert amend7.max_diff({"x": [math.nan, 1.0]}, {"x": [math.nan, 1.0]}) == 0.0  # NaN cả hai phía là trùng


def test_regress_flags_mismatch_and_missing_rows():
    s = lambda v: {f"s{i}": v for i in range(5)}
    e1 = pd.DataFrame([{"section": "metric", "method": "M1", "scope": "all", "alpha": a, "metric": m, "mean": 0.2, "lo": 0.1, "hi": 0.3, **s(0.2)}
                       for a in (0.05, 0.1) for m in ("detect", "pfa_task")])
    ok = [{"section": "x6", "method": "LC100", "scope": "all", "alpha": a, "metric": m, "mean": 0.2, "lo": 0.1, "hi": 0.3, **s(0.2)}
          for a in (0.05, 0.1) for m in ("detect", "pfa_task")]
    assert amend7.regress(ok, e1) == []
    assert len(amend7.regress([{**ok[0], "hi": 0.3 + 1e-6}, *ok[1:]], e1)) == 1
    assert amend7.regress(ok[1:], e1) == ["cần 4 hàng LC100, có 3"]
    e1n = e1.assign(lo=[math.nan, 0.1, 0.1, 0.1])  # CI không báo (metrics.summary → None; CSV → NaN)
    assert amend7.regress([{**ok[0], "lo": None}, *ok[1:]], e1n) == []
    assert len(amend7.regress([{**ok[0], "lo": None}, *ok[1:]], e1)) == 1  # None một phía là lệch, không TypeError


from test_p4_eval import e2e  # noqa: E402,F401 — fixture: P3 và E1 trên dữ liệu tổng hợp (REPS = 200)


@pytest.fixture(scope="module")
def am7(e2e, tmp_path_factory):
    d = tmp_path_factory.mktemp("am7")
    real, real_ms, seen = p3.configs, p3.method_stats, []

    def spy(method, cfgs, train, score, *a, **kw):
        seen.append(({r["traj_id"] for r in train}, {r["traj_id"] for r in score}, a, cfgs))
        return real_ms(method, cfgs, train, score, *a, **kw)

    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(p3, "configs", lambda m: real(m)[:2])
        mp.setattr(metrics, "REPS", 200)  # bằng REPS của E1 trong e2e, để tự kiểm hồi quy so được cả CI
        inp, work, res = {"x": "1"}, d / "work", d / "res"
        tune = amend7.tune(e2e["runs"], inp, work, res)
        mp.setattr(p3, "method_stats", spy)
        fin = amend7.final(tune, e2e["runs"], inp, work, res, p3_final=e2e["fin"])
        mp.setattr(p3, "method_stats", real_ms)
        ev = amend7.evaluate(fin, e2e["ev"], processed=e2e["d"], results_root=res)
    return {"tune": tune, "fin": fin, "ev": ev, "seen": seen, "work": work, "res": res}


def test_final_fits_on_train_folds_of_the_seed_draw_and_scores_full_folds(am7, e2e):
    runs = e2e["runs"]
    by = {r["traj_id"]: r for r in runs}
    seen = am7["seen"]
    assert len(seen) == 4 * 5 * 5  # (LC100, LC25, LC50, LC75) × seed × outer
    sel = json.loads((am7["tune"] / "params.json").read_text(encoding="utf-8"))["selected"]
    p3sel = json.loads((e2e["fin"] / "params.json").read_text(encoding="utf-8"))["selected"]["M1"]
    cfgs_all = p3.configs("M1")[:2]
    for i, (train, score, a, cfgs) in enumerate(seen):
        f = (1.0, *amend7.FRACS)[i // 25]
        s, k = a[0][0], i % 5  # thứ tự gọi: f → seed → outer
        assert s == (i // 5) % 5
        want = p3sel[str(k)] if f == 1.0 else cfgs_all[sel[f"{amend7.mid(f)}:{s}"][str(k)]]
        assert len(cfgs) == 1 and json.dumps(cfgs[0], sort_keys=True) == json.dumps(want, sort_keys=True)  # L2, L3.1–L3.2
        folds = {by[t]["fold"] for t in train}
        assert k not in folds and (k + 1) % 5 not in folds  # không fold test, không fold hiệu chỉnh
        keep = amend7.keep_tasks(runs, f, s)
        assert all(by[t]["task_name"] in keep and by[t]["pop"] in ("S", "F+") for t in train)
        full = {r["traj_id"] for r in runs if (r["fold"] == (k + 1) % 5 and r["pop"] == "S") or r["fold"] == k}
        assert score == full  # fold hiệu chỉnh và fold test đầy đủ ở mọi f
    prm = json.loads((am7["fin"] / "params.json").read_text(encoding="utf-8"))
    assert prm["lc100_max_abs_diff"] <= amend7.TOL and prm["methods"] == ["LC100", "LC25", "LC50", "LC75"]


def test_final_stops_when_lc100_differs_from_p3(am7, e2e, tmp_path):
    bad = tmp_path / "p3-copy"
    shutil.copytree(e2e["fin"], bad)
    prm = json.loads((bad / "params.json").read_text(encoding="utf-8"))
    src = pd.read_parquet(pathlib.Path(prm["outputs"]) / "predictions.parquet")
    i = src.index[(src.method == "M1") & src.stats.notna()][0]
    src.at[i, "stats"] = [x + 1e-6 for x in src.at[i, "stats"]]
    out = tmp_path / "preds"
    out.mkdir()
    src.to_parquet(out / "predictions.parquet", index=False)
    prm["outputs"], prm["outputs_sha256"] = str(out), {"predictions.parquet": p3.sha256(out / "predictions.parquet")}
    (bad / "params.json").write_text(json.dumps(prm), encoding="utf-8")
    real = p3.configs
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(p3, "configs", lambda m: real(m)[:2])
        with pytest.raises(RuntimeError, match="L3.1"):
            amend7.final(am7["tune"], e2e["runs"], {"x": "1"}, am7["work"], am7["res"], p3_final=bad)


def test_eval_writes_x6_rows_and_passes_self_checks(am7):
    tab = pd.read_csv(am7["ev"] / "table.csv")
    assert set(tab.section) == {"x6"} and "traj_id" not in tab.columns
    for alpha in p3.ALPHAS:
        t = tab[tab.alpha == alpha]
        assert set(t[t.metric == "detect"].method) == {"LC25", "LC50", "LC75", "LC100"}
        assert set(t[t.metric == "pfa_task"].method) == {"LC25", "LC50", "LC75", "LC100"}
        g = t[t.metric == "g"].iloc[0]
        det = t[t.metric == "detect"].set_index("method")["mean"]
        assert g["mean"] == pytest.approx(det["LC100"] - det["LC50"])  # g = hiệu tỷ lệ phát hiện (L4.2)
    prm = json.loads((am7["ev"] / "params.json").read_text(encoding="utf-8"))
    assert prm["selfcheck"] == {"thresholds_mismatch": 0, "regression_mismatch": 0}


def test_eval_stops_when_e1_row_is_not_reproduced(am7, e2e, tmp_path):
    bad = tmp_path / "e1-copy"
    shutil.copytree(e2e["ev"], bad)
    t = pd.read_csv(bad / "table.csv", dtype=str, keep_default_na=False)
    i = t.index[(t.section == "metric") & (t.method == "M1") & (t.scope == "all") & (t.metric == "detect")][0]
    t.loc[i, "mean"] = repr(float(t.loc[i, "mean"]) + 1e-6)
    t.to_csv(bad / "table.csv", index=False)
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(metrics, "REPS", 200)
        with pytest.raises(RuntimeError, match="L4.3"):
            amend7.evaluate(am7["fin"], bad, processed=e2e["d"], results_root=tmp_path)


def test_main_requires_matching_arguments():
    for argv in (["final"], ["eval"], ["tune", "--final", "x"]):
        with pytest.raises(SystemExit) as e:
            amend7.main(argv)
        assert e.value.code == 2
