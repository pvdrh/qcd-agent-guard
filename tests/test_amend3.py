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


@pytest.fixture
def few_reps(monkeypatch):
    monkeypatch.setattr(metrics, "REPS", 50)


def _R(rows):
    """rows: (traj_id, scaffold, task, fold, pop, tau, T) → p4_eval.Runs."""
    return p4_eval.Runs([{"traj_id": t, "agent": a, "task_name": k, "fold": f, "pop": p, "tau": tau, "T": T, "bench": "TB",
                          "verified": False, "G": frozenset()} for t, a, k, f, p, tau, T in rows])


def _O(a, fail):
    """OUT của một phương pháp × α: 5 seed giống nhau."""
    a, fail = np.array(a), np.array(fail)
    return [(a, fail, np.zeros_like(a))] * 5


def _get(rows, **kw):
    hit = [r for r in rows if all(r.get(k) == v for k, v in kw.items())]
    assert len(hit) == 1, (kw, len(hit))
    return hit[0]


def test_x1_tiers_use_shared_task_list_and_count_failed_s_as_alarm(few_reps):
    R = _R([("s1", "OpenHands", "a", 0, "S", None, 4), ("s2", "OpenHands", "a", 0, "S", None, 4), ("f1", "OpenHands", "a", 0, "F+", 2, 5),
            ("f2", "OpenHands", "b", 0, "F+", 4, 6), ("s3", "OpenHands", "b", 0, "S", None, 10)])
    O = _O([1, 0, 3, 2, 0], [False, False, False, False, True])
    rows = amend3.x1_section(R, {("M", al): O for al in p3.ALPHAS}, 5, 10, ("M",))
    g = lambda metric: _get(rows, method="M", scope="OpenHands", alpha=0.1, metric=metric)["mean"]
    assert (g("pfa_run_T_low"), g("f_alarm_T_low"), g("delta_T_low"), g("detect_T_low")) == (0.5, 1.0, 0.5, 1.0)  # T = q1: tầng thấp
    assert (g("pfa_run_T_mid"), g("f_alarm_T_mid"), g("delta_T_mid"), g("detect_T_mid")) == (1.0, 1.0, 0.0, 0.0)  # T = q2: tầng giữa; S lỗi = báo động
    assert not [r for r in rows if r["method"] == "M" and r["metric"].endswith("T_high")]  # tầng không có run
    d, p = (_get(rows, method="M", scope="all", alpha=0.1, metric=m) for m in ("delta_T_low", "pfa_run_T_low"))
    assert d["n_tasks"] == p["n_tasks"] == 1 and (d["n_S"], d["n_F"]) == (2, 1)
    assert (d["n_tasks_S"], d["n_tasks_F"]) == (1, 1)
    dm = _get(rows, method="M", scope="all", alpha=0.1, metric="delta_T_mid")
    assert (dm["n_tasks_S"], dm["n_tasks_F"]) == (1, 1)
    assert _get(rows, method="", scope="all", metric="median_T", pop="S", tier="low")["mean"] == 4.0


def test_run_scores_use_max_statistic_and_infinities_for_failed_runs():
    R = _R([("s", "OpenHands", "a", 0, "S", None, 3), ("f", "OpenHands", "a", 0, "F+", 1, 3), ("g", "OpenHands", "a", 0, "F+", 1, 2)])
    preds = {("M", 0, 0): {"s": None, "f": None, "g": [0.0, 2.5]}}
    assert amend3.run_scores(R, preds, "M", 0).tolist() == [math.inf, -math.inf, 2.5]


def test_run_scores_raise_on_missing_prediction():
    R = _R([("g", "OpenHands", "a", 0, "F+", 1, 2)])
    with pytest.raises(KeyError):
        amend3.run_scores(R, {("M", 0, 0): {}}, "M", 0)


def test_x2_parts_match_hand_counts_with_ties_failed_runs_and_bootstrap_weights():
    M = np.array([5.0, 3.0, 5.0, 1.0, 2.0, math.inf])  # i1, j1, j2 (task a); i2, j3, j4 = S lỗi (task b)
    T, tix = np.array([10, 8, 12, 3, 20, 2]), np.array([0, 0, 0, 1, 1, 1])
    cells = [(np.array([0, 3]), np.array([1, 2, 4, 5]))]
    p = amend3.x2_values(amend3.x2_parts(M, T, tix, cells, np.array([[1.0, 1.0], [2.0, 1.0]])))
    assert p["auc_within"].tolist() == [1.5 / 4, 3 / 6] and p["auc_cross"].tolist() == [1 / 4, 2 / 8]  # hòa (i1, j2) = ½
    assert p["auc_short"].tolist() == [0.5 / 2, 1.0 / 3]
    assert p["auc_pooled"][0] == 2.5 / 8 and p["w_within"][0] == 0.5
    assert p["auc_pooled"][1] == pytest.approx(p["w_within"][1] * p["auc_within"][1] + (1 - p["w_within"][1]) * p["auc_cross"][1])


def test_x2_without_within_pairs_gives_nan_not_error():
    p = amend3.x2_values(amend3.x2_parts(np.array([1.0, 0.0]), np.array([5, 5]), np.array([0, 1]), [(np.array([0]), np.array([1]))],
                                         np.ones((1, 2))))
    assert math.isnan(p["auc_within"][0]) and p["auc_cross"][0] == 1.0 and math.isnan(p["auc_short"][0])


def test_h_contrast_is_zero_for_a_linear_trend_and_one_for_a_step_at_tau():
    lin, step = [float(k) for k in range(1, 31)], [0.0] * 19 + [1.0] * 11  # ℓ_k = k; ℓ_k = 1 từ k = 20
    assert amend3.h(lin, 20) == amend3.h(lin, 10) == 5.0
    assert amend3.h(step, 20) == 1.0 and amend3.h(step, 10) == 0.0


def test_fake_tau_formula():
    assert amend3.fake_tau(np.array([20, 10, 9]), 0.4576).tolist() == [9, 6, 6]


def test_ell_clips_with_selected_c_and_accepts_infinite_c():
    ell = amend3.ell_fn({"M": {"0": {"c": 3}, "1": {"c": math.inf}}}, {("M", 0, 0): 0.5, ("M", 1, 0): 0.5},
                        {("M", 0, 0): {"x": [5.0, -5.0, 1.0]}, ("M", 0, 1): {"y": [5.0]}})
    assert ell("M", 0, {"fold": 0, "traj_id": "x"}) == [3.0, -3.0, 1.0] and ell("M", 0, {"fold": 1, "traj_id": "y"}) == [5.0]


def test_x3_windows_profile_and_kept_sets(few_reps):
    R = _R([("r1", "OpenHands", "a", 0, "F+", 20, 30), ("r2", "OpenHands", "b", 0, "F+", 8, 12),
            ("r3", "OpenHands", "c", 0, "S", None, 20), ("r4", "OpenHands", "d", 0, "S", None, 9)])
    rows = amend3.x3_section(R, lambda m, s, r: [float(k) for k in range(1, r["T"] + 1)], 0.4576, ("M",))
    g = lambda metric: _get(rows, method="M", scope="all", metric=metric)
    assert g("sens6")["mean"] == g("h_true")["mean"] == g("h_fake")["mean"] == g("s_fake")["mean"] == 5.0 and g("d")["mean"] == 0.0
    assert (g("sens6")["n_kept"], g("h_true")["n_kept"], g("s_fake")["n_kept"]) == (2, 1, 1)  # r4: τ̃ = 6, T < τ̃ + 4
    assert g("prof_-15")["mean"] == 5.0 and g("prof_4")["mean"] == 24.0


def test_x3_stops_on_non_finite_ell(few_reps):
    R = _R([("r1", "OpenHands", "a", 0, "F+", 8, 12)])
    with pytest.raises(RuntimeError, match="X3"):
        amend3.x3_section(R, lambda m, s, r: [1.0] * 5 + [math.nan] + [1.0] * 6, 0.4576, ("M",))


def test_x4_shifts_tau_on_a_fixed_set_and_keeps_full_d0(few_reps):
    R = _R([("r1", "OpenHands", "a", 0, "F+", 5, 12), ("r2", "OpenHands", "b", 0, "F+", 2, 10), ("r3", "OpenHands", "c", 0, "F+", 8, 10)])
    OUT = {(m, al): _O([6, 1, 0], [False] * 3) for m in ("M1", "B0") for al in p3.ALPHAS}
    rows = amend3.x4_section(R, OUT, ("M1", "B0"))
    g = lambda metric: _get(rows, method="M1", alpha=0.1, metric=metric)
    assert g("detect_d-1")["mean"] == 1.0 and g("edd_median_d-1")["mean"] == 2.0 and g("edd_median_d1")["mean"] == 0.0
    assert g("detect_d2")["mean"] == 0.0 and g("premature_d2")["mean"] == 1.0 and g("detect_d-1")["n_fixed"] == 1  # chỉ r1: 4 ≤ τ ≤ T − 3
    assert g("detect_d0_full")["mean"] == pytest.approx(1 / 3) and g("premature_d0_full")["mean"] == pytest.approx(1 / 3)
    assert _get(rows, method="M1", alpha=0.1, metric="delta_detect_d0", ref="B0")["mean"] == 0.0


def test_x5_failed_alarm_rate_excludes_failed_f0_and_counts_failed_fplus_as_silent(few_reps):
    R = _R([("f1", "OpenHands", "a", 0, "F+", 1, 5), ("f2", "OpenHands", "a", 0, "F+", 1, 5), ("g1", "OpenHands", "b", 0, "F0", None, 5),
            ("g2", "OpenHands", "b", 0, "F0", None, 5), ("s1", "OpenHands", "c", 0, "S", None, 5)])
    O = _O([2, 0, 3, 0, 0], [False, True, False, True, False])
    rows = amend3.x5_section(R, {(m, al): O for m in ("M1", amend3.OUT_ID) for al in p3.ALPHAS})
    assert _get(rows, method=amend3.OUT_ID, scope="all", alpha=0.1, metric="fail_alarm")["mean"] == pytest.approx(2 / 3)
    assert _get(rows, method=amend3.OUT_ID, scope="all", alpha=0.1, metric="f0_alarm")["mean"] == 1.0
    assert _get(rows, method="M1", scope="all", alpha=0.1, metric="delta_detect", ref=amend3.OUT_ID)["mean"] == 0.0
    assert {"pfa_run", "pfa_task", "detect", "premature", "edd_median"} <= {r["metric"] for r in rows if r["method"] == amend3.OUT_ID}
    cp = [r for r in rows if r["section"] == "cp" and r["method"] == amend3.OUT_ID and r["scope"] == "all" and r["alpha"] == 0.1]
    assert len(cp) == 5 and sorted(r["seed"] for r in cp) == [0, 1, 2, 3, 4]


def test_regress_matches_e1_rows_including_blank_alpha():
    s = lambda v: {f"s{i}": v for i in range(5)}
    e1 = pd.DataFrame([{"section": "sens5b", "method": "M1", "scope": "all", "alpha": 0.1, "metric": "detect_T_low", "mean": 0.25, "lo": 0.1,
                        "hi": 0.4, **s(0.25)},
                       {"section": "sens6", "method": "M1", "scope": "all", "alpha": math.nan, "metric": "contrast", "mean": 1.0, "lo": 0.9,
                        "hi": 1.1, **s(1.0)}])
    ok = [{"section": "x1", "method": "M1", "scope": "all", "alpha": 0.1, "metric": "detect_T_low", "mean": 0.25, "lo": 0.1, "hi": 0.4, **s(0.25)},
          {"section": "x3", "method": "M1", "scope": "all", "alpha": None, "metric": "sens6", "mean": 1.0, "lo": 0.9, "hi": 1.1, **s(1.0)}]
    assert amend3.regress(ok, e1, ("M1",)) == (2, [])
    n, err = amend3.regress([{**ok[0], "hi": 0.4 + 1e-6}, ok[1], {**ok[0], "method": "B0"}], e1, ("M1", "B0"))
    assert n == 3 and len(err) == 2  # lệch ở cột hi; B0 không có hàng E1


from test_p4_eval import e2e  # noqa: E402,F401 — fixture: P3, ablation, RQ3 và E1 trên dữ liệu tổng hợp (REPS = 200, không B3)

X_NO_B3 = ("M1", "M2", "B0", "B1", "B2", "B4", amend3.OUT_ID)


@pytest.fixture(scope="module")
def am3(e2e, tmp_path_factory):
    d = tmp_path_factory.mktemp("am3")
    real = p3.configs
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(p3, "configs", lambda m: real(m)[:2])
        mp.setattr(amend3, "X_METHODS", X_NO_B3)
        mp.setattr(metrics, "REPS", 200)  # bằng REPS của E1 trong e2e, để tự kiểm hồi quy so được cả CI
        inp, work, res = {"x": "1"}, d / "work", d / "res"
        fin = amend3.final(amend3.tune(e2e["runs"], inp, work, res), e2e["runs"], inp, work, res)
        ev = amend3.evaluate(e2e["fin"], fin, e2e["ev"], processed=e2e["d"], results_root=res)
    return {"fin": fin, "ev": ev}


def test_eval_writes_x_sections_and_passes_self_checks(am3):
    tab = pd.read_csv(am3["ev"] / "table.csv")
    prm = json.loads((am3["ev"] / "params.json").read_text(encoding="utf-8"))
    assert set(tab.section) == {"x1", "x2", "x3", "x4", "x5", "cp"} and "traj_id" not in tab.columns
    assert all(v["mismatch"] == 0 for v in prm["selfcheck"]["thresholds"].values())
    assert prm["selfcheck"]["regression"]["rows"] > 0 and prm["selfcheck"]["regression"]["mismatch"] == 0
    assert set(prm["versions_extra"]) == {"scipy", "psutil", "ruff"}
    x2 = tab[(tab.section == "x2") & (tab.scope == "all") & (tab.method == "M1")].set_index("metric")
    w, a_in, a_out, a_pool = (x2.loc[k, "s0"] for k in ("w_within", "auc_within", "auc_cross", "auc_pooled"))
    assert a_pool == pytest.approx(w * a_in + (1 - w) * a_out)
    assert set(tab[tab.section == "x5"].method) == {"M1", amend3.OUT_ID} and 0 < prm["rho"] < 1


def test_eval_stops_when_an_e1_row_is_not_reproduced(am3, e2e, tmp_path):
    bad = tmp_path / "e1-copy"
    shutil.copytree(e2e["ev"], bad)
    t = pd.read_csv(bad / "table.csv", dtype=str, keep_default_na=False)
    i = t.index[(t.section == "sens5b") & (t.method == "M1") & (t["mean"] != "")][0]
    t.loc[i, "mean"] = repr(float(t.loc[i, "mean"]) + 1e-6)
    t.to_csv(bad / "table.csv", index=False)
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(amend3, "X_METHODS", X_NO_B3)
        mp.setattr(metrics, "REPS", 200)
        with pytest.raises(RuntimeError, match="tự kiểm hồi quy DoD 4"):
            amend3.evaluate(e2e["fin"], am3["fin"], bad, processed=e2e["d"], results_root=tmp_path)


def test_main_requires_matching_arguments():
    for argv in (["final"], ["eval", "--p3-final", "x"], ["tune", "--tune", "x"]):
        with pytest.raises(SystemExit) as e:
            amend3.main(argv)
        assert e.value.code == 2
