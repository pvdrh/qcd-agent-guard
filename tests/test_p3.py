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


def test_select_rounds_ties_and_prefers_lower_id():
    assert p3.select({0: [0.1, 0.2, 0.3], 1: [0.3, 0.2, 0.1 + 1e-12]}) == 0  # bằng nhau sau làm tròn 9 chữ số → id nhỏ (D1)
    assert p3.select({0: [0.1, 0.1, 0.1], 1: [0.2, 0.2, 0.2]}) == 1
    assert p3.select({0: [None, 0.5, None], 1: [0.4, 0.4, 0.4]}) == 0  # bỏ split không xác định khi lấy trung bình (D5)
    assert p3.select({0: [None] * 3, 1: [None] * 3}) == 0  # không split nào có F⁺ → id 0 (u_min = 2)


def test_failed_runs_are_encoded_per_population():
    s, f = {"traj_id": "s", "pop": "S", "agent": "A", "tau": None}, {"traj_id": "f", "pop": "F+", "agent": "A", "tau": 1}
    assert p3.encode(s, None, 0)["stats"] == [INF] and p3.encode(f, None, 0)["stats"] == []
    enc = [p3.encode(dict(s, traj_id=f"s{i}"), [float(i)], 0) for i in range(10)] + [p3.encode(f, None, 0)]
    assert tune_objective(enc) == 0.0  # F⁺ lỗi có τ = 1 là bỏ lỡ, không phải phát hiện (D8)
    assert p3.alarmed(None, 0.5, (INF, 1.0)) and not p3.alarmed([1.0], 0.5, (INF, 1.0))  # S lỗi: báo động kể cả khi h = +∞


def test_tripwire_stops_on_failures():
    ok = {f"r{i}": [0.0] for i in range(200)}
    assert p3.tripwire("M1", "x", {**ok, "bad": None}) == 1  # 1/201 < 1%
    with pytest.raises(RuntimeError, match="tripwire"):
        p3.tripwire("B4", "x", {**ok, "bad": None})  # phương pháp tất định: lỗi nào cũng dừng
    with pytest.raises(RuntimeError, match="tripwire"):
        p3.tripwire("M1", "x", {**ok, **{f"b{i}": None for i in range(3)}})  # 3/203 > 1%


def test_objective_rejects_test_and_cal_folds(runs):
    val = p3.pick(runs, (2,))
    stats = {r["traj_id"]: [0.0] for r in val}
    assert p3.objective(val, stats, 0) is not None  # outer 0: fold 2 là fold train
    for outer in (2, 1):  # fold test của outer 2; fold hiệu chỉnh của outer 1
        with pytest.raises(ValueError, match="D13"):
            p3.objective(val, stats, outer)
    assert p3.objective([r for r in val if r["pop"] == "S"], stats, 0) is None  # không có F⁺ → không xác định


def test_write_run_never_reuses_a_run_dir(tmp_path):
    a = p3.write_run("x", [{"a": 1}], {}, p3._now(), tmp_path)
    b = p3.write_run("x", [{"a": 1}], {}, p3._now(), tmp_path)  # cùng một giây: không được ghi đè hay báo lỗi
    assert a != b and (a / "params.json").exists() and (b / "params.json").exists()


def test_stage_handoff_is_strict(runs, tmp_path, two_configs):
    """§4.3, §4.4: đợt 2 chỉ nhận run đợt 1 cùng đầu vào; final chỉ nhận đúng cặp run (đợt 2 có after = run đợt 1)."""
    w, r = tmp_path / "w", tmp_path / "r"
    t1 = p3.tune(1, runs, {"x": "1"}, w, r)
    t1b = p3.tune(1, runs, {"x": "1"}, w, r)
    t2 = p3.tune(2, runs, {"x": "1"}, w, r, after=t1, methods=("B4",))
    with pytest.raises(SystemExit, match="đợt 1"):
        p3.tune(2, runs, {"x": "1"}, w, r, after=t2, methods=("B4",))
    with pytest.raises(SystemExit, match="đầu vào"):
        p3.tune(2, runs, {"x": "2"}, w, r, after=t1, methods=("B4",))
    with pytest.raises(SystemExit, match="after"):
        p3.final([t1b, t2], runs, {"x": "1"}, w, r, methods=("M1", "B0", "B1", "B4"))
    with pytest.raises(SystemExit, match="đầu vào"):
        p3.final([t1, t2], runs, {"x": "2"}, w, r, methods=("M1", "B0", "B1", "B4"))


def test_main_exit_codes_do_not_collide_with_argparse(monkeypatch, tmp_path):
    monkeypatch.setattr(p3, "_git_state", lambda *a: ("c" * 40, False))
    monkeypatch.setattr(p3, "load", lambda processed: [])
    monkeypatch.setattr(p3, "input_hashes", lambda processed: {})
    run = tmp_path / "run"
    run.mkdir()
    (run / "params.json").write_text(json.dumps({"stop_ii": {"stop": True}}), encoding="utf-8")
    monkeypatch.setattr(p3, "tune", lambda *a, **kw: run)
    with pytest.raises(SystemExit) as e:
        p3.main(["tune", "1"])
    assert e.value.code == p3.EXIT_STOP_II and p3.EXIT_STOP_II not in (0, 1, 2)
    with pytest.raises(SystemExit) as e:
        p3.main(["tune"])  # thiếu stage: argparse thoát mã 2, không được đọc nhầm là điểm dừng (ii)
    assert e.value.code == 2 and p3.EXIT_STOP_I not in (0, 1, 2, p3.EXIT_STOP_II)


def test_tune_records_timing_failures_by_role_and_m2_width(runs, tmp_path, two_configs):
    """§4.5: bảng tune có cột thời gian; D8: run lỗi đếm theo phương pháp × vai trò; D3: số cột sau biến đổi của M2."""
    t = p3.tune(1, runs, {"x": "1"}, tmp_path / "w", tmp_path / "r", methods=("B0", "M2"))
    tab, prm = pd.read_csv(t / "table.csv"), json.loads((t / "params.json").read_text(encoding="utf-8"))
    assert "block_seconds" in tab.columns and (tab.block_seconds >= 0).all()
    assert prm["failed_runs"] == {"B0": {"S": 0, "F+": 0}, "M2": {"S": 0, "F+": 0}} and set(prm["seconds"]) == {"B0", "M2"}
    assert len(prm["m2_width"]) == 10 and all(w == 2 * len(FEATURES) for _, _, w in prm["m2_width"])  # 10 cặp × 1 giá trị C


def test_same_qcd_refuses_unknown_commit():
    with pytest.raises(SystemExit, match="qcd/"):
        p3._same_qcd("0" * 40)


def test_git_failure_is_loud():
    import subprocess
    with pytest.raises(subprocess.CalledProcessError):
        p3._git("rev-parse", "--verify", "no-such-ref-p3")  # git lỗi không được đọc thành commit rỗng và cây sạch


def test_cache_survives_docs_only_commits(runs, tmp_path, two_configs, monkeypatch):
    """D10: khóa cache theo cây qcd/ và đầu vào; commit chỉ sửa tài liệu không bắt tính lại hàng giờ B3."""
    calls, real = [], p3.method_stats
    monkeypatch.setattr(p3, "method_stats", lambda *a, **kw: calls.append(a[0]) or real(*a, **kw))
    monkeypatch.setattr(p3, "_git_state", lambda *a: ("a" * 40, False))
    p3.tune(1, runs, {"x": "1"}, tmp_path / "w", tmp_path / "r", methods=("B0",))
    monkeypatch.setattr(p3, "_git_state", lambda *a: ("b" * 40, False))  # HEAD khác, cây qcd/ giữ nguyên
    p3.tune(1, runs, {"x": "1"}, tmp_path / "w", tmp_path / "r2", methods=("B0",))
    assert len(calls) == 10


def test_run_records_script_dirtiness_start_state_and_full_env(tmp_path):
    """CLAUDE.md §12: code_dirty kiểm cả chính script tạo run; §3: env có pyarrow và venv Dubey (nơi B3 chạy)."""
    probe = p3.ROOT / "tests" / "_p3_dirty_probe.py"
    probe.write_text("# tạm\n", encoding="utf-8")
    try:
        res = p3.write_run("x", [{"a": 1}], {}, p3._now(), tmp_path, extra=(str(probe),), start=("s" * 40, False))
    finally:
        probe.unlink()
    prm = json.loads((res / "params.json").read_text(encoding="utf-8"))
    assert prm["code_dirty"] is True and prm["code_commit_start"] == "s" * 40 and prm["code_dirty_start"] is False
    env = (res / "env.txt").read_text(encoding="utf-8")
    assert "pyarrow=" in env and ("dubey_python=" in env or not os.path.exists(DUBEY_PY))


def test_cache_reuses_blocks_only_for_same_key(runs, tmp_path, two_configs, monkeypatch):
    monkeypatch.setattr(p3, "_git_state", lambda *a: ("c" * 40, False))  # cây sạch → dùng cache
    calls = []
    real = p3.method_stats
    monkeypatch.setattr(p3, "method_stats", lambda *a, **kw: calls.append(a[0]) or real(*a, **kw))
    p3.tune(1, runs, {"x": "1"}, tmp_path / "work", tmp_path / "res", methods=("B0",))
    n = len(calls)
    p3.tune(1, runs, {"x": "1"}, tmp_path / "work", tmp_path / "res2", methods=("B0",))
    assert n == 10 and len(calls) == n  # lần 2: mọi khối đọc từ cache
    p3.tune(1, runs, {"x": "2"}, tmp_path / "work", tmp_path / "res3", methods=("B0",))
    assert len(calls) == 2 * n  # đầu vào khác → khóa khác → tính lại


@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_b3_block_runs_through_runner(runs, two_configs):
    pair, ks = next(iter(sorted(p3.splits().items())))
    out = p3.tune_block("B3", runs, pair, ks)
    assert len(out["rows"]) == 2 * len(ks) and out["fit_errors"] == 0
    assert all(r["objective"] is not None for r in out["rows"])


def test_calibrate_reports_why_threshold_is_infinite():
    cal = [{"traj_id": f"r{i}", "task_name": f"t{i}", "fold": 1} for i in range(20)]
    stats = {r["traj_id"]: [float(i)] for i, r in enumerate(cal)}
    (h, _), n, why = p3.calibrate(cal, stats, 0, 0.05, outer=0)
    assert n == 20 and h < INF and why == ""
    assert p3.calibrate([], stats, 0, 0.05, outer=0)[2] == "few"  # scaffold không có run S trong fold hiệu chỉnh
    bad = {**stats, "r19": None}  # r = ⌈21 · 0,95⌉ = 20 = n: run lỗi (M = +∞) nằm đúng ở vị trí thứ 20
    assert p3.calibrate(cal, bad, 0, 0.05, outer=0)[0][0] == INF and p3.calibrate(cal, bad, 0, 0.05, outer=0)[2] == "failed"


def test_calibrate_rejects_test_fold_runs():
    """D13: hàm hiệu chỉnh (dùng cho ngưỡng và điểm dừng (i)) báo lỗi khi nhận run của fold test."""
    cal = [{"traj_id": "r0", "task_name": "t0", "fold": 3}]
    with pytest.raises(ValueError, match="D13"):
        p3.calibrate(cal, {"r0": [1.0]}, 0, 0.1, outer=3)


def _cal_runs(n_tasks=150):
    """Mỗi task 1 run S của OpenHands; fold = t mod 5 → mỗi fold hiệu chỉnh 30 task, nửa fold 15 task."""
    return [{"traj_id": f"r{t:03d}", "task_name": f"t{t:03d}", "fold": t % 5, "pop": "S", "agent": "OpenHands"} for t in range(n_tasks)]


def test_stop_i_pools_finite_folds_reports_each_fold_and_triggers():
    runs = _cal_runs()
    cell = lambda rows: {(r["scaffold"], r["alpha"]): r for r in rows if r["section"] == "stop_i"}
    rows = p3.stop_i({("M1", 0, k): {r["traj_id"]: [0.0] for r in runs} for k in range(5)}, runs, 0)
    c = cell(rows)
    assert c[("OpenHands", 0.1)]["folds"] == 5 and c[("OpenHands", 0.1)]["status"] == "pass"
    assert c[("OpenHands", 0.05)]["status"] == "untestable"  # nửa fold 15 task < 19: h = +∞ ở mọi fold
    assert c[("SWE-agent", 0.1)]["status"] == "untestable"
    second = set()
    for k in range(5):
        cf = (k + 1) % 5
        second |= p3.halves([r for r in runs if r["fold"] == cf], cf)[1]
    hot = {r["traj_id"]: [100.0] if r["task_name"] in second else [0.0] for r in runs}  # nửa đo vượt ngưỡng của nửa hiệu chỉnh
    rows = p3.stop_i({("M1", 0, k): hot for k in range(5)}, runs, 0)
    assert cell(rows)[("OpenHands", 0.1)]["status"] == "trigger" and cell(rows)[("OpenHands", 0.1)]["pfa"] == 1.0
    folds = [r for r in rows if r["section"] == "stop_i_fold" and r["scaffold"] == "OpenHands" and r["alpha"] == 0.1]
    assert sorted(r["outer"] for r in folds) == list(range(5)) and all(r["pfa"] == 1.0 for r in folds)  # D11: giá trị từng fold
    inf = [r for r in rows if r["section"] == "stop_i_fold" and r["scaffold"] == "OpenHands" and r["alpha"] == 0.05]
    assert len(inf) == 5 and all(r["inf_reason"] == "few" and r["pfa"] is None for r in inf)


def test_stop_ii_tie_stops():
    rows = [{"method": m, "outer": k, "config_id": 0, "objective": 0.5} for m in ("M1", "B0", "B1") for k in range(5) for _ in range(3)]
    sel = {"M1": {k: 0 for k in range(5)}}
    assert p3.stop_ii(rows, sel)["stop"] is True  # M1 = max(B0, B1) → dừng (Phần B §9: M1 ≤ max)
    assert p3.stop_ii([dict(r, objective=0.6) if r["method"] == "M1" else r for r in rows], sel)["stop"] is False


def test_b3_fits_on_s_runs_only(runs, monkeypatch):
    seen = {}

    def fake(fit, score, jobs, channels):
        seen["fit"] = set(fit)
        return [{"runs": {t: {"stat": [0.0] * len(v)} for t, v in score.items()}} for _ in jobs]

    monkeypatch.setattr(p3, "run_dubey_batch", fake)
    train = p3.pick(runs, (0, 1))
    p3.method_stats("B3", [p3.B3_DEFAULT], train, p3.pick(runs, (2,)))
    assert seen["fit"] == {r["traj_id"] for r in train if r["pop"] == "S"}  # Phần B §2: B3 chỉ fit trên run S


def test_pair_grouping_matches_fitting_each_split(runs, two_configs):
    pair, ks = next((p, k) for p, k in sorted(p3.splits().items()) if len(k) == 2)
    rows = p3.tune_block("M1", runs, pair, ks)["rows"]
    for k, v in ks:  # fit tất định: chấm riêng từng fold validation phải cho cùng mục tiêu như khi gộp theo cặp
        val = p3.pick(runs, (v,))
        res = p3.method_stats("M1", p3.configs("M1"), p3.pick(runs, pair), val)
        for i in range(2):
            assert [r["objective"] for r in rows if r["outer"] == k and r["config_id"] == i] == [p3.objective(val, res[(i, 0)]["stats"], k)]


def test_parity_fails_on_nan_difference(runs):
    """D9: lệch NaN cũng là lệch; max() của Python bỏ qua NaN nếu NaN không đứng đầu."""
    from qcd.models import m1_fit
    train = p3.pick(runs, (1, 2))
    cfg = {"num_leaves": 7, "learning_rate": 0.1, "n_estimators": 5, "min_child_samples": 5, "feature_fraction": 1.0,
           "bagging_fraction": 1.0, "lambda_l2": 0}
    booster = m1_fit(np.concatenate([r["X"] for r in train]), np.concatenate([r["y"] for r in train]), cfg, 0)
    model = json.loads(json.dumps(booster.dump_model()))
    assert p3.parity(booster, model, runs, 0, 0)["max_d_margin"] <= 1e-12
    model["tree_info"][-1]["tree_structure"] = {"leaf_value": math.nan}
    with pytest.raises(RuntimeError, match="parity"):
        p3.parity(booster, model, runs, 0, 0)


def test_halves_and_pooled(runs):
    cal = p3.pick(runs, (1,), ("S",))
    first, second = p3.halves(cal, 1)
    tasks = {r["task_name"] for r in cal}
    assert first | second == tasks and not first & second and len(first) == math.ceil(len(tasks) / 2)
    assert p3.halves(cal, 1) == (first, second)
    assert p3.pooled([], 0.1)[3] == "untestable" and p3.pooled([1.0] * 30, 0.1)[3] == "trigger"
    pfa, lo, hi, status = p3.pooled([0.0] * 27 + [1.0] * 3, 0.1)
    assert status == "pass" and pfa == pytest.approx(0.1) and lo < 0.1 < hi


def test_tune_and_final_end_to_end(runs, tmp_path, two_configs, monkeypatch):
    seen = []
    real = p3.method_stats

    def spy(method, cfgs, train, score, *a, **kw):
        seen.append(({r["fold"] for r in train}, {r["fold"] for r in score}, {r["pop"] for r in train}))
        return real(method, cfgs, train, score, *a, **kw)

    monkeypatch.setattr(p3, "method_stats", spy)
    work, res = tmp_path / "work", tmp_path / "results"
    t1 = p3.tune(1, runs, {"x": "1"}, work, res)
    prm = json.loads((t1 / "params.json").read_text(encoding="utf-8"))
    assert set(prm["stop_ii"]) == {"M1", "B0", "B1", "stop"} and not prm["stop_ii"]["stop"]
    assert len(pd.read_csv(t1 / "table.csv")) == 15 * (2 + 1 + 1)
    t2 = p3.tune(2, runs, {"x": "1"}, work, res, after=t1, methods=("M2", "B2", "B4"))
    assert len(pd.read_csv(t2 / "table.csv")) == 15 * (2 + 2 + 2 * 4)
    assert json.loads((t2 / "params.json").read_text(encoding="utf-8"))["m2_not_converged"] == []  # D3: đếm fit không hội tụ
    for train, score, pops in seen:  # tune: fit trên 2 fold, chấm fold validation khác
        assert len(train) == 2 and not train & score and pops <= {"S", "F+"}
    seen.clear()
    methods = ("M1", "M2", "B0", "B1", "B2", "B4")
    fin = p3.final([t1, t2], runs, {"x": "1"}, work, res, methods=methods)
    for train, score, pops in seen:  # final: fit trên 3 fold train, chấm fold hiệu chỉnh + fold test
        assert len(train) == 3 and len(score) == 2 and not train & score and pops <= {"S", "F+"}
    tab, prm = pd.read_csv(fin / "table.csv"), json.loads((fin / "params.json").read_text(encoding="utf-8"))
    assert (tab.section == "threshold").sum() == len(methods) * 5 * 5 * 4 * 2
    par = tab[tab.section == "parity"]
    assert len(par) == 25 and par.max_d_margin.max() <= 1e-6 and par.max_d_prob.max() <= 1e-6
    pred = pd.read_parquet(prm["outputs"] + "/predictions.parquet")
    assert not p3.LABELS & set(pred.columns)  # D13: file dự đoán không có cột nhãn
    n_rows = sum(len(p3.pick(runs, ((k + 1) % 5,), ("S",))) + len(p3.pick(runs, (k,), ("S", "F+", "F0"))) for k in range(5))
    assert len(pred) == len(methods) * 5 * n_rows
    preds, fold = p3.read_preds(prm["outputs"] + "/predictions.parquet"), {r["traj_id"]: r["fold"] for r in runs}
    poisoned = {key: {t: [math.nan] if fold[t] == key[2] else v for t, v in d.items()} for key, d in preds.items()}
    assert p3.tables(poisoned, runs) == p3.tables(preds, runs)  # thống kê fold test thành NaN: ngưỡng, điểm dừng (i) không đổi (D13)


def test_tune_block_default_call_equals_explicit_defaults(runs, two_configs):
    """Amendment 3, design §8 test 3 (U1): thêm pops và obj không đổi lời gọi cũ."""
    pair, ks = sorted(p3.splits().items())[0]
    strip = lambda out: {**out, "seconds": None, "rows": [{**r, "block_seconds": None} for r in out["rows"]]}
    for m in ("B0", "M1"):
        assert strip(p3.tune_block(m, runs, pair, ks)) == strip(p3.tune_block(m, runs, pair, ks, pops=("S", "F+"), obj=p3.objective))


def test_tune_block_passes_pops_to_fit_validation_and_scoring(runs, two_configs, monkeypatch):
    """Design §2.1: F⁰ phải có ở cả tập fit, tập validation và tập chấm; tripwire duyệt mọi quần thể trong pops."""
    orun = [{**r, "y": np.full(len(r["X"]), float(r["pop"] != "S"))} for r in runs]
    seen, real = {"val": set(), "fit": set(), "score": set()}, p3.method_stats

    def spy(method, cfgs, train, score, *a, **kw):
        seen["fit"] |= {r["pop"] for r in train}
        seen["score"] |= {r["pop"] for r in score}
        return real(method, cfgs, train, score, *a, **kw)

    def obj(val, stats, outer, agent=None):
        seen["val"] |= {r["pop"] for r in val}
        assert all(r["traj_id"] in stats for r in val)
        return 0.25

    monkeypatch.setattr(p3, "method_stats", spy)
    pair, ks = sorted(p3.splits().items())[0]
    out = p3.tune_block("M1", orun, pair, ks, pops=("S", "F+", "F0"), obj=obj)
    assert seen == {k: {"S", "F+", "F0"} for k in seen}
    assert set(out["failed_runs"]) == {"S", "F+", "F0"} and {r["objective"] for r in out["rows"]} == {0.25}
