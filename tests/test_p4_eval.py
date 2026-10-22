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
