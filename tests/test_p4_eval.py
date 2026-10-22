"""P4 phần đánh giá trên dữ liệu tổng hợp (design P4 §9): mã hóa báo động, τ̂ của B3, ghép FaaP, tự kiểm, và E1 chạy trọn."""
import json
import math
import shutil

import numpy as np
import pandas as pd
import pytest

from qcd import metrics, p3, p4, p4_eval
from qcd.detect import first_alarm, tie_u
from test_p3 import _runs


def test_outcomes_encode_failed_runs_and_b1p():
    runs = [{"traj_id": "s", "pop": "S", "fold": 0}, {"traj_id": "f", "pop": "F+", "fold": 0}, {"traj_id": "x", "pop": "F+", "fold": 0}]
    R = p4_eval.Runs([{**r, "agent": "OpenHands", "bench": "TB", "task_name": "t", "tau": 1, "T": 3, "verified": False, "G": frozenset()}
                      for r in runs])
    stats = {"s": None, "f": None, "x": [0.0, 0.5, 2.0]}
    a, fail, _ = p4_eval.outcomes(R, R.runs, lambda r: stats[r["traj_id"]], lambda r: (1.0, 0.5), 0)
    assert fail.tolist() == [True, True, False] and a.tolist() == [0, 0, 3]
    assert p4_eval.outcomes(R, R.runs, lambda r: stats[r["traj_id"]], lambda r: None, 0)[0].tolist() == [0, 0, 3]  # B1′: s_k ≥ 1
    cs = p4_eval.cell(R, R.pop == "S")
    assert p4_eval.s_rows("m", "M", "all", 0.1, [(a, fail, a)] * 2, R, cs, names=("pfa_run",))[0]["mean"] == 1.0  # S lỗi = có báo động
    cf = p4_eval.cell(R, R.pop == "F+")
    row = p4_eval.f_rows("m", "M", "all", 0.1, [(a, fail, a)] * 2, R, cf, names=("missed",))[0]
    assert row["mean"] == 0.5  # F⁺ lỗi = bỏ lỡ


def test_b3_hat_uses_channel_at_max_and_lowest_index_on_tie():
    hat = p4_eval.b3_hat({"r": [[0.0, 1.0, 2.0, 0.0], [0.0, 0.0, 3.0, 1.0]], "t": [[0.0, 2.0], [0.0, 2.0]]})
    assert hat({"traj_id": "r"}, None, 3) == 3  # kênh 1 đạt max (3 > 2): τ̂ = 1 + bước 0 cuối trước báo động = 3
    assert hat({"traj_id": "t"}, None, 2) == 2 and p4_eval.b3_hat({"t": [[0.0, 2.0], [1.0, 2.0]]})({"traj_id": "t"}, None, 2) == 2


def test_faap_join_requires_exactly_one_candidate_with_same_length():
    df = pd.DataFrame([{"traj_id": "a", "bench": "TB", "task_name": "t1", "agent": "OpenHands", "model": "OpenAI/GPT-5", "step_count": 7},
                       {"traj_id": "b", "bench": "TB", "task_name": "t1", "agent": "OpenHands", "model": "OpenAI/GPT-5", "step_count": 8},
                       {"traj_id": "c", "bench": "TB", "task_name": "t2", "agent": "Terminus2", "model": "DeepSeek/DeepSeek-V3.2", "step_count": 5},
                       {"traj_id": "d", "bench": "TB", "task_name": "t2", "agent": "Terminus2", "model": "DeepSeek/DeepSeekChat", "step_count": 5},
                       {"traj_id": "e", "bench": "SWE", "task_name": "t3", "agent": "OpenHands", "model": "OpenAI/GPT-5", "step_count": 5}])
    recs = [{"case_id": "t1__openhands__gpt5", "m": 8, "t_err": 3, "t_commit": "x"},
            {"case_id": "t2__terminus2__deepseek-v3.2", "m": 5, "t_err": 2},  # trajectory trùng (DeepSeek-V3.2/Chat): 2 ứng viên → không ghép
            {"case_id": "t3__openhands__gpt5", "m": 5, "t_err": 1}]  # phần SWE không ghép
    j = p4_eval.faap_join(df, recs)
    assert list(j) == ["b"] and j["b"][0] == 3.0 and math.isnan(j["b"][1]) and math.isnan(j["b"][2])


AG_FAAP = {v: k for k, v in p4_eval.FAAP_AG.items()}


def _write_inputs(runs, d):
    """runs.parquet và nhãn FaaP tổng hợp cho E1; thêm một dòng không `include` để ghép FaaP thấy mọi dòng."""
    rng, rows, recs = np.random.default_rng(1), [], []
    for r in runs:
        T = len(r["X"])
        G = sorted({r["tau"], int(rng.integers(1, T + 1))}) if r["pop"] == "F+" else [int(rng.integers(1, T + 1))] if r["pop"] == "S" and rng.random() < 0.3 else []
        rows.append({"traj_id": r["traj_id"], "agent": r["agent"], "model": "OpenAI/GPT-5", "bench": "SWE" if r["agent"] == "SWE-agent" else "TB",
                     "task_name": r["task_name"], "fold": r["fold"], "pop": r["pop"], "tau": r["tau"], "incorrect_steps": G,
                     "verified": bool(rng.random() < 0.4), "step_count": T, "n_steps": T, "include": True})
        if r["pop"] != "S" and r["agent"] in AG_FAAP and rng.random() < 0.6:
            te = int(rng.integers(1, T + 1))
            recs.append({"case_id": f"{r['task_name']}__{AG_FAAP[r['agent']]}__gpt5", "m": T, "t_err": te, "t_commit": min(T, te + 2), "t_surface": te + 1})
    rows.append({**rows[0], "traj_id": "zz-excluded", "include": False, "n_steps": None})
    pd.DataFrame(rows).astype({"tau": "Int64", "n_steps": "Int64"}).to_parquet(d / "runs.parquet", index=False)
    (d / "faap.json").write_text(json.dumps(recs), encoding="utf-8")


@pytest.fixture(scope="module")
def e2e(tmp_path_factory):
    """P3 (không B3) → T1, T2 (biến thể A1, M1k) → T3 → E1, mọi bước với 2 cấu hình và số lần rút nhỏ."""
    d, runs = tmp_path_factory.mktemp("p4"), _runs()
    _write_inputs(runs, d)
    real = p3.configs
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(p3, "configs", lambda m: real(m)[:2])
        for mod, name, value in ((p4_eval, "P3_METHODS", ("M1", "B0", "B1", "M2", "B2", "B4")), (p4_eval, "RQ2", ("M1", "M2", "B0", "B1", "B2", "B4")),
                                 (p4_eval, "BASE", ("B0", "B1", "B2", "B4")), (p4_eval, "CUSUM", ("M1", "M2", "B2")), (p4_eval, "RQ1", ("A1", "A4")),
                                 (p4, "VARIANTS", ("A1", "M1k")), (p4_eval, "RQ3_N", (5, 10, 1000)), (p4_eval, "RQ3_DRAWS", 2), (p4_eval, "RQ3_USED", None),
                                 (metrics, "REPS", 200), (metrics, "PERMS", 1000)):
            mp.setattr(mod, name, value)
        work, res, inp = d / "work", d / "results", {"x": "1"}
        t1 = p3.tune(1, runs, inp, work, res)
        t2 = p3.tune(2, runs, inp, work, res, after=t1, methods=("M2", "B2", "B4"))
        fin = p3.final([t1, t2], runs, inp, work, res, methods=p4_eval.P3_METHODS)
        abl = p4.ablate_final(p4.ablate_tune(runs, inp, work, res, variants=p4.VARIANTS), runs, inp, work, res)
        rq3 = p4.rq3(runs, inp, work, res)
        ev = p4_eval.evaluate(fin, abl, rq3, processed=d, faap=d / "faap.json", results_root=res)
    return {"runs": runs, "fin": fin, "abl": abl, "rq3": rq3, "ev": ev, "d": d}


def test_e1_writes_every_section_without_per_run_rows(e2e):
    tab = pd.read_csv(e2e["ev"] / "table.csv")
    prm = json.loads((e2e["ev"] / "params.json").read_text(encoding="utf-8"))
    want = {"metric", "cp", "test", "pfa_expected", "sens1", "sens2", "sens5a", "sens5b", "sens6", "faap", "position", "f1", "rq3a", "rq3b", "rq3_n",
            "threshold_a4", "threshold_rq3", "threshold_oracle", "oracle", "selfcheck", "edd_paired"}
    assert set(tab.section) == want and "traj_id" not in tab.columns
    assert (tab[tab.section == "selfcheck"]["mean"] == 0).all() and all(v["mismatch"] == 0 for v in prm["selfcheck"].values())
    assert prm["rq3_feasible_n"]["OpenHands"]["used"] == [5, 10] and prm["rq3_feasible_n"]["OpenHands"]["skipped"] == [1000]
    assert isinstance(prm["a20_flag"], bool) and prm["faap"]["joined_include"] > 0
    m = tab[(tab.section == "metric") & tab.metric.isin(["detect", "premature", "missed"])]
    for _, g in m.groupby(["method", "scope", "alpha"]):  # ba kết cục cộng lại bằng 1 ở mọi seed
        for s in range(5):
            assert g[f"s{s}"].sum() == pytest.approx(1.0)
    b1p = tab[(tab.section == "metric") & (tab.method == "B1'") & (tab.metric == "pfa_run")]
    assert (b1p.sd == 0).all() and len(b1p) > 0  # P4-D4: B1′ không phụ thuộc seed


def test_e1_main_metric_matches_direct_computation(e2e):
    """Tỷ lệ phát hiện của M1 (seed 0, α = 0,1, gộp) tính lại trực tiếp từ dự đoán và ngưỡng đã ghi của P3."""
    tab = pd.read_csv(e2e["ev"] / "table.csv")
    preds = p3.read_preds(json.loads((e2e["fin"] / "params.json").read_text(encoding="utf-8"))["outputs"] + "/predictions.parquet")
    thr = p4_eval.recorded_thresholds(e2e["fin"])
    fplus = [r for r in e2e["runs"] if r["pop"] == "F+"]
    hits = [(first_alarm(preds[("M1", 0, r["fold"])][r["traj_id"]], tie_u(0, r["traj_id"]), thr[("M1", 0, r["fold"], r["agent"], 0.1)][0]) or 0) >= r["tau"]
            for r in fplus]
    got = tab[(tab.section == "metric") & (tab.method == "M1") & (tab.scope == "all") & (tab.alpha == 0.1) & (tab.metric == "detect")]
    assert got.s0.item() == pytest.approx(sum(hits) / len(fplus))


def test_e1_tests_follow_families_and_holm(e2e):
    t = pd.read_csv(e2e["ev"] / "table.csv")
    t = t[t.section == "test"]
    assert set(t.family) == {"RQ2 alpha=0.05", "RQ2 alpha=0.1", "RQ1 alpha=0.05", "RQ1 alpha=0.1"}
    assert (t.p_holm >= t.p - 1e-12).all() and (t.p > 0).all() and (t[t.ref == "A1"].scope == "G3").all()
    assert len(t[t.family == "RQ2 alpha=0.1"]) == 4 and len(t[t.family == "RQ1 alpha=0.1"]) == 2


def test_e1_stops_when_a_recorded_threshold_or_hash_differs(e2e, tmp_path):
    bad = tmp_path / "p3-final-copy"
    shutil.copytree(e2e["fin"], bad)
    tab = pd.read_csv(bad / "table.csv", dtype=str, keep_default_na=False)
    i = tab.index[tab.section == "threshold"][0]
    tab.loc[i, "u_h"] = repr(float(tab.loc[i, "u_h"]) + 1e-9)
    tab.to_csv(bad / "table.csv", index=False)
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(p4_eval, "P3_METHODS", ("M1", "B0", "B1", "M2", "B2", "B4"))
        mp.setattr(p4, "VARIANTS", ("A1", "M1k"))
        with pytest.raises(RuntimeError, match="tự kiểm"):
            p4_eval.evaluate(bad, e2e["abl"], e2e["rq3"], processed=e2e["d"], faap=e2e["d"] / "faap.json", results_root=tmp_path)
        prm = json.loads((e2e["abl"] / "params.json").read_text(encoding="utf-8"))
        prm["outputs_sha256"]["predictions.parquet"] = "0" * 64
        abl = tmp_path / "abl-copy"
        shutil.copytree(e2e["abl"], abl)
        (abl / "params.json").write_text(json.dumps(prm), encoding="utf-8")
        with pytest.raises(RuntimeError, match="sha256"):
            p4_eval.evaluate(e2e["fin"], abl, e2e["rq3"], processed=e2e["d"], faap=e2e["d"] / "faap.json", results_root=tmp_path)


def test_rq3_stops_when_feasible_n_differs_from_design(e2e, monkeypatch):
    """P4-D7: danh sách n khả thi đếm lại phải trùng danh sách của thiết kế; lệch → dừng."""
    _, runs = p4_eval.load_runs(e2e["d"])
    pr = p4.read_rq3(json.loads((e2e["rq3"] / "params.json").read_text(encoding="utf-8"))["outputs"] + "/predictions.parquet")
    monkeypatch.setattr(p4_eval, "RQ3_N", (5, 10, 1000))
    monkeypatch.setattr(p4_eval, "RQ3_DRAWS", 1)
    monkeypatch.setattr(p4_eval, "RQ3_USED", {t: [20] for t in p3.AGENTS})
    with pytest.raises(RuntimeError, match="n khả thi"):
        p4_eval.rq3_section(pr, runs, p4_eval.Runs(runs))


def test_main_requires_inputs_for_evaluate():
    with pytest.raises(SystemExit):
        p4_eval.main(["evaluate", "--p3-final", "x"])


def test_render_report_writes_main_tables_and_appendix(e2e, tmp_path):
    """Script sinh bảng (design P4 §4.7) chạy được trên output của E1; danh sách bảng cố định trong script."""
    import subprocess
    import sys
    script = p3.ROOT / "docs" / "2026-10-22-p4-design" / "scripts" / "render_report.py"
    subprocess.run([sys.executable, "-I", "-X", "utf8", str(script), str(tmp_path), str(e2e["ev"])], check=True, cwd=p3.ROOT, capture_output=True)
    main = (tmp_path / "bang-chinh.md").read_text(encoding="utf-8")
    assert all(f"## Bảng {i}" in main for i in (1, 2, 3, 4, 5, 6, 7)) and "## Bảng 8" not in main
    assert all(f"## {s}" in (tmp_path / "phu-luc.md").read_text(encoding="utf-8") for s in ("metric", "sens6", "faap", "f1"))


def test_e1_records_h_zero_extra_versions_and_last_step_counts(e2e):
    """Code review Task 9: P4-D15 (số ô h = 0 theo phương pháp), CLAUDE.md §3 (phiên bản scipy, psutil, ruff), P4-D9 (a = T kèm số đếm)."""
    prm = json.loads((e2e["ev"] / "params.json").read_text(encoding="utf-8"))
    assert set(prm["h_zero"]) == set(prm["h_inf"]) and "A4" in prm["h_zero"] and {"scipy", "psutil", "ruff"} <= set(prm["versions_extra"])
    tab = pd.read_csv(e2e["ev"] / "table.csv")
    r = lambda metric: tab[(tab.section == "metric") & (tab.method == "M1") & (tab.scope == "all") & (tab.alpha == 0.1) & (tab.metric == metric)].iloc[0]
    cnt, last, det = r("last_step_count"), r("last_step"), r("detect")
    for s in range(5):
        if not pd.isna(last[f"s{s}"]):
            assert cnt[f"s{s}"] == pytest.approx(last[f"s{s}"] * det[f"s{s}"] * det["n_runs"])


def test_warnings_only_for_a20(tmp_path):
    """P4-D14: cảnh báo A20 in ra sau khi E1 đã ghi xong run; không in giá trị metric (§4.1)."""
    for flag in (True, False):
        (tmp_path / "params.json").write_text(json.dumps({"a20_flag": flag, "a20_ratio": 0.6123}), encoding="utf-8")
        w = p4_eval.warnings(tmp_path)
        assert (len(w) == 1 and "A20" in w[0] and "612" not in w[0]) if flag else w == []


def test_extra_versions_lists_scipy_psutil_ruff():
    v = p4_eval.extra_versions()
    assert set(v) == {"scipy", "psutil", "ruff"} and all(v.values())


def test_render_report_shows_per_seed_values(e2e, tmp_path):
    """P4-D10, design §4.7: ô không xác định kèm giá trị từng seed; phụ lục có cột s0–s4."""
    import re
    import subprocess
    import sys
    script = p3.ROOT / "docs" / "2026-10-22-p4-design" / "scripts" / "render_report.py"
    subprocess.run([sys.executable, "-I", "-X", "utf8", str(script), str(tmp_path), str(e2e["ev"])], check=True, cwd=p3.ROOT, capture_output=True)
    main, app = ((tmp_path / f).read_text(encoding="utf-8") for f in ("bang-chinh.md", "phu-luc.md"))
    undefined = re.findall(r"không xác định \([^)]*\)", main + app)
    assert undefined and all(re.fullmatch(r"không xác định \(\d/5 seed: [^;]+(; [^;]+){4}\)", u) for u in undefined)
    assert "| s0 | s1 | s2 | s3 | s4 |" in app


def test_render_report_appendix_has_per_seed_rq3a_and_oracle(e2e, tmp_path):
    """Review vòng 3 báo cáo P4: P4-D10 cần giá trị từng seed; RQ3 (a) và PFA khớp nhau trước đây chỉ có ở bảng chính."""
    import subprocess
    import sys
    script = p3.ROOT / "docs" / "2026-10-22-p4-design" / "scripts" / "render_report.py"
    subprocess.run([sys.executable, "-I", "-X", "utf8", str(script), str(tmp_path), str(e2e["ev"])], check=True, cwd=p3.ROOT, capture_output=True)
    app = (tmp_path / "phu-luc.md").read_text(encoding="utf-8")
    for sec in ("rq3a", "oracle"):
        assert f"## {sec}\n" in app
        assert "| s0 | s1 | s2 | s3 | s4 |" in app.split(f"## {sec}\n", 1)[1].split("\n## ", 1)[0]


def _fake(seed):
    """Run tổng hợp cho phép đối chiếu thô (code review Task 9): mọi quần thể, G có thể rỗng, có run lỗi; báo động ngẫu nhiên."""
    rng, runs = np.random.default_rng(seed), []
    for t in range(40):
        for a in p3.AGENTS:
            for j in range(int(rng.integers(0, 3))):
                T, pop = int(rng.integers(5, 25)), str(rng.choice(["S", "S", "F+", "F0"]))
                tau = int(rng.integers(1, T + 1)) if pop == "F+" else None
                G = frozenset(int(x) for x in rng.integers(1, T + 1, size=int(rng.integers(0, 3)))) if pop != "F0" else frozenset()
                runs.append({"traj_id": f"t{t:03d}-{a}-{j}", "agent": a, "bench": "SWE" if a == "SWE-agent" else "TB", "task_name": f"task{t:02d}",
                             "fold": t % 5, "pop": pop, "tau": tau, "T": T, "verified": bool(rng.random() < 0.5), "G": G | ({tau} if tau else set())})
    runs.sort(key=lambda r: r["traj_id"])

    def out():
        O = []
        for _ in range(5):
            fail = rng.random(len(runs)) < 0.05
            a = np.array([int(rng.integers(1, r["T"] + 1)) if rng.random() < 0.6 else 0 for r in runs]) * ~fail
            O.append((a.astype(np.int64), fail, np.array([int(rng.integers(1, x + 1)) if x else 0 for x in a], dtype=np.int64)))
        return O
    return runs, p4_eval.Runs(runs), out


def _naive_f(runs, ix, a, th, metric):
    det = {i for i in ix if a[i] > 0 and a[i] >= runs[i]["tau"]}
    if metric in ("detect", "premature", "missed") or metric.startswith("detect_within_"):
        hit = {"detect": lambda i: i in det, "premature": lambda i: 0 < a[i] < runs[i]["tau"], "missed": lambda i: a[i] == 0}.get(
            metric, lambda i: i in det and a[i] - runs[i]["tau"] <= int(metric.rsplit("_", 1)[1]))
        return sum(map(hit, ix)) / len(ix)
    if metric == "last_step_count":
        return float(sum(a[i] == runs[i]["T"] for i in det))
    if not det:
        return math.nan
    if metric == "last_step":
        return sum(a[i] == runs[i]["T"] for i in det) / len(det)
    if metric == "loc_in_G":
        return sum(th[i] in runs[i]["G"] for i in det) / len(det)
    if metric.startswith("loc_within_"):
        return sum(abs(th[i] - runs[i]["tau"]) <= int(metric[-1]) for i in det) / len(det)
    v = [a[i] - runs[i]["tau"] if metric.startswith("edd") else runs[i]["T"] - a[i] for i in sorted(det)]
    return {"median": np.percentile(v, 50), "mean": np.mean(v), "iqr": np.percentile(v, 75) - np.percentile(v, 25)}[metric.rsplit("_", 1)[1]]


def _close(x, y):
    return (x is None and math.isnan(y)) or (x is not None and not math.isnan(y) and abs(x - y) < 1e-12)


def test_metric_rows_match_naive_computation(monkeypatch):
    """Đối chiếu thô (code review Task 9): mọi metric của s_rows, f_rows theo từng seed; lần rút bootstrap = lặp run theo W."""
    monkeypatch.setattr(metrics, "REPS", 50)
    runs, R, out = _fake(7)
    O = out()
    for scope in ("all", "SWE-agent", "verified", "G3"):
        sm = R.scope(scope)
        cs, cf = (p4_eval.cell(R, sm & (R.pop == p)) for p in ("S", "F+"))
        S, F = list(cs["ix"]), list(cf["ix"])
        rows = p4_eval.s_rows("m", "X", scope, 0.1, O, R, cs) + p4_eval.f_rows("m", "X", scope, 0.1, O, R, cf, loc=True)
        assert {"last_step_count", "loc_in_G", "pfa_s0"} <= {r["metric"] for r in rows}
        for row in rows:
            for s, (a, f, th) in enumerate(O):
                al = {i: a[i] > 0 or f[i] for i in S}
                s0, tasks = [i for i in S if not runs[i]["G"]], sorted({runs[i]["task_name"] for i in S})
                want = {"pfa_run": lambda: np.mean([al[i] for i in S]), "pfa_s0": lambda: np.mean([al[i] for i in s0]) if s0 else math.nan,
                        "pfa_task": lambda: np.mean([np.mean([al[i] for i in S if runs[i]["task_name"] == t]) for t in tasks])}.get(
                    row["metric"], lambda: _naive_f(runs, F, a, th, row["metric"]))()
                assert _close(row[f"s{s}"], float(want)), (scope, row["metric"], s)
    cf = p4_eval.cell(R, R.pop == "F+")
    a, tau = O[0][0][cf["ix"]], R.tau[cf["ix"]]
    det = (a > 0) & (a >= tau)
    b_det = metrics.ratio(det[None], np.ones((1, len(a))), cf["idx"], cf["n"], cf["W"])[1]
    b_med = metrics.quantile((a - tau)[None], det[None], cf["idx"], cf["W"], 50)[1]
    for b in (0, 17, 33):
        rep = [j for j in range(len(a)) for _ in range(int(cf["W"][b, cf["idx"][j]]))]
        e = [a[j] - tau[j] for j in rep if det[j]]
        assert _close(b_det[b, 0], np.mean([det[j] for j in rep])) and _close(b_med[b, 0], float(np.percentile(e, 50)) if e else math.nan)


def test_sections_match_naive_computation(monkeypatch):
    """Đối chiếu thô (code review Task 9): F⁰, EDD ghép cặp, F1 và hai trần, độ nhạy 5a/5b/9, kiểm định, độ tương phản 6."""
    for name, value in (("RQ2", ("M1", "B0")), ("RQ1", ()), ("BASE", ("B0",)), ("CUSUM", ("M1",))):
        monkeypatch.setattr(p4_eval, name, value)
    monkeypatch.setattr(p4, "VARIANTS", ())
    monkeypatch.setattr(metrics, "REPS", 50)
    monkeypatch.setattr(metrics, "PERMS", 500)
    runs, R, out = _fake(8)
    N, OUT = len(runs), {(m, al): out() for m in ("M1", "B0", p4_eval.B1P) for al in p3.ALPHAS}
    seeds = lambda r: enumerate(OUT[(r["method"], r["alpha"])])
    for r in p4_eval.main_section(R, OUT):
        ix = [i for i in range(N) if R.scope(r["scope"])[i]]
        if r["metric"] == "f0_alarm":
            for s, (a, f, _) in seeds(r):
                ok = [i for i in ix if runs[i]["pop"] == "F0" and not f[i]]
                assert _close(r[f"s{s}"], np.mean([a[i] > 0 for i in ok]) if ok else math.nan)
        elif r["section"] == "edd_paired":
            for s, ((am, _, _), (ab, _, _)) in enumerate(zip(OUT[("M1", r["alpha"])], OUT[(r["ref"], r["alpha"])])):
                both = [i for i in ix if runs[i]["pop"] == "F+" and min(am[i], ab[i]) > 0 and min(am[i], ab[i]) >= runs[i]["tau"]]
                assert _close(r[f"s{s}"], float(np.percentile([am[i] - ab[i] for i in both], 50)) if both else math.nan)
    V = [i for i in range(N) if runs[i]["verified"]]
    for r in p4_eval.f1_section(R, OUT):
        if r["metric"] != "f1":
            G = [runs[i]["G"] for i in V]
            want = np.mean([bool(g) for g in G]) if r["metric"] == "ceiling_nonempty" else np.mean([2 / (len(g) + 1) if g else 0.0 for g in G])
            assert _close(r["mean"], float(want))
            continue
        for s, (a, f, th) in seeds(r):
            vals = []
            for i in V:  # công thức README: F1 = 0 khi P hoặc G rỗng
                P, G = (set() if f[i] or a[i] == 0 else {int(th[i])}), runs[i]["G"]
                k = len(P & G)
                vals.append(0.0 if not (P and G and k) else 2 * (k / len(P)) * (k / len(G)) / (k / len(P) + k / len(G)))
            assert _close(r[f"s{s}"], float(np.mean(vals)))
    q1, q2 = np.quantile([x["T"] for x in runs if x["pop"] == "F+"], [1 / 3, 2 / 3])
    for r in p4_eval.length_position_section(R, OUT):
        sm, m = R.scope(r["scope"]), r["metric"]
        F, S = ([i for i in range(N) if sm[i] and runs[i]["pop"] == p] for p in ("F+", "S"))
        for s, (a, _, _) in seeds(r):
            dt = lambda i: 0 < a[i] and a[i] >= runs[i]["tau"]
            if r["section"] in ("sens5a", "sens5b"):
                lo, hi = {"detect_T_low": (-1, q1), "detect_T_mid": (q1, q2), "detect_T_high": (q2, math.inf)}.get(m, (-1, math.inf))
                b0 = OUT[("B0", r["alpha"])][s][0]
                sub = [i for i in F if lo < runs[i]["T"] <= hi and (r["section"] == "sens5b" or b0[i] == 0)]
                want = np.mean([dt(i) for i in sub]) if sub else math.nan
            elif "_bin" in m:
                pop, k = m.split("_bin")
                al = [i for i in (S if pop == "S" else F) if a[i] > 0]
                want = np.mean([(int(k) - 1) / 10 < a[i] / runs[i]["T"] <= int(k) / 10 for i in al]) if al else math.nan
            else:
                grp = [i for i in F if (runs[i]["tau"] == 1) == m.endswith("_tau1")]
                want = _naive_f(runs, grp, a, None, m[:m.rindex("_tau")]) if grp else math.nan
            assert _close(r[f"s{s}"], float(want)), (r["section"], m, s)
    tasks = sorted({x["task_name"] for x in runs if x["pop"] == "F+"})
    E, F = metrics.sign_matrix(len(tasks)), [i for i in range(N) if runs[i]["pop"] == "F+"]
    for r in p4_eval.perm_section(R, OUT):
        f = lambda m, i: np.mean([o[0][i] > 0 and o[0][i] >= runs[i]["tau"] for o in OUT[(m, r["alpha"])]])
        d = {i: f("M1", i) - f(r["ref"], i) for i in F}
        D = np.array([sum(d[i] for i in F if runs[i]["task_name"] == t) for t in tasks])
        hits = (np.round(np.abs(E.astype(float) @ D), 9) >= round(abs(D.sum()), 9)).sum()
        assert r["p"] == (1 + hits) / (len(E) + 1) and _close(r["mean"], float(np.mean(list(d.values())))) and r["p_holm"] == r["p"]
    pis = {(m, k, s): 0.1 + 0.05 * k + 0.01 * s for m in ("M1", "M2") for k in range(5) for s in range(5)}
    monkeypatch.setattr(p4_eval, "fit_params", lambda run, param="pi": pis)
    P = {"selected": {m: {str(k): {"c": [3, math.inf][k % 2]} for k in range(5)} for m in ("M1", "M2")}}
    rng = np.random.default_rng(9)
    margins = {(m, s, k): {x["traj_id"]: list(rng.normal(size=x["T"])) for x in runs if x["fold"] == k} for m in ("M1", "M2") for s in range(5)
               for k in range(5)}
    for r in p4_eval.contrast_section(P, None, margins, R):
        sm = R.scope(r["scope"])
        keep = [i for i in range(N) if sm[i] and runs[i]["pop"] == "F+" and runs[i]["tau"] >= 6 and runs[i]["T"] >= runs[i]["tau"] + 4]
        for s in range(5):
            vals = []
            for i in keep:  # ℓ_k đánh số từ 1: cửa sổ [τ, τ+4] trừ [τ−5, τ−1]
                x, k = runs[i], runs[i]["fold"]
                pi, c = pis[(r["method"], k, s)], P["selected"][r["method"]][str(k)]["c"]
                ell = {kk: max(min(mg - math.log(pi / (1 - pi)), c), -c) for kk, mg in enumerate(margins[(r["method"], s, k)][x["traj_id"]], 1)}
                vals.append(np.mean([ell[kk] for kk in range(x["tau"], x["tau"] + 5)]) - np.mean([ell[kk] for kk in range(x["tau"] - 5, x["tau"])]))
            assert _close(r[f"s{s}"], float(np.mean(vals)) if vals else math.nan)
