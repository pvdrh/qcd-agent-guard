"""Kích thước các tập train / validation / hiệu chỉnh / test của mọi kịch bản chia dữ liệu (báo cáo dữ liệu 2026-10-26).

Chỉ đọc runs.parquet của P1 (fold, scaffold, quần thể, τ, số step); không đọc feature, dự đoán, ngưỡng hay kết quả nào.
Vai trò fold lấy thẳng từ qcd/ (outer_roles, rq3_roles, halves), nên khớp code đã sinh các run P3/P4.
Kịch bản (cột scenario):
- folds: 5 fold, mọi quần thể;
- main: RQ1/RQ2 (M1, M2, B0–B4, biến thể ablation): train S ∪ F⁺ của 3 fold, hiệu chỉnh S của fold (k+1) mod 5, test fold k;
- main_inner: inner CV của main, fit trên 2 fold train, validation trên fold còn lại;
- stop_i: hai nửa (theo task) của run S trong fold hiệu chỉnh, dùng cho điểm dừng (i) ở P3;
- rq3, rq3_inner: leave-one-scaffold-out (cột target là scaffold đích);
- x5, x5_inner: M1-out của amendment 3: train và inner CV gồm cả F⁰, nhãn kết cục.
pos_steps: số step y = 1 theo nhãn của kịch bản (M1: step k ≥ τ của run F⁺; x5: mọi step của run F⁺ và F⁰).

Chạy từ gốc repo:
  python -I -X utf8 docs/2026-10-26-bao-cao-du-lieu/scripts/describe_splits.py data/processed/codetracebench-aa213b8
Ghi results/data-splits/YYYYMMDD-HHMMSS_seed0/ gồm params.json, table.csv, env.txt (CLAUDE.md §12).
"""
import hashlib
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
import pandas as pd

from qcd.detect import outer_roles
from qcd.p3 import AGENTS, ROOT, _git_state, _now, halves, write_run
from qcd.p4 import rq3_roles

POPS = ("S", "F+", "F0")
SF = ("S", "F+")


def count(x, pos="pos_m1", **key):
    """Một hàng cho mỗi (scaffold | all) × (quần thể có mặt | all): số run, task, step, step y = 1."""
    rows = []
    for a, g in [("all", x)] + [(a, x[x.agent == a]) for a in AGENTS]:
        for p in ("all",) + tuple(p for p in POPS if (x["pop"] == p).any()):
            h = g if p == "all" else g[g["pop"] == p]
            rows.append({**key, "scaffold": a, "pop": p, "runs": len(h), "tasks": h.task_name.nunique(),
                         "steps": int(h.n_steps.sum()), "pos_steps": int(h[pos].sum())})
    return rows


def describe(r):
    assert r.groupby("task_name").fold.nunique().max() == 1, "một task nằm ở hai fold"
    f = r[r["pop"] == "F+"]
    assert f.tau.notna().all() and (f.tau >= 1).all() and (f.tau <= f.n_steps).all(), "τ ngoài [1, T]"
    r = r.assign(pos_m1=(r.n_steps - r.tau.fillna(0) + 1).where(r["pop"] == "F+", 0).astype(int),
                 pos_out=r.n_steps.where(r["pop"] != "S", 0).astype(int))
    sel = lambda folds, pops, agents=AGENTS: r[r.fold.isin(folds) & r["pop"].isin(pops) & r.agent.isin(agents)]
    rows = []
    for k in range(5):
        rows += count(sel([k], POPS), scenario="folds", outer=k, role="fold")
    for k in range(5):
        ro = outer_roles(k)
        assert sorted(ro["train"] + [ro["cal"], k]) == list(range(5))
        rows += count(sel(ro["train"], SF), scenario="main", outer=k, role="train")
        rows += count(sel([ro["cal"]], ("S",)), scenario="main", outer=k, role="cal")
        rows += count(sel([k], POPS), scenario="main", outer=k, role="test")
        rows += count(sel(ro["train"], POPS), "pos_out", scenario="x5", outer=k, role="train")
        for v in ro["train"]:
            fit = [g for g in ro["train"] if g != v]
            for sc, pops, pos in (("main_inner", SF, "pos_m1"), ("x5_inner", POPS, "pos_out")):
                rows += count(sel(fit, pops), pos, scenario=sc, outer=k, split=f"val{v}", role="fit")
                rows += count(sel([v], pops), pos, scenario=sc, outer=k, split=f"val{v}", role="val")
        cal = sel([ro["cal"]], ("S",))
        first, second = halves(cal.to_dict("records"), ro["cal"])
        rows += count(cal[cal.task_name.isin(first)], scenario="stop_i", outer=k, role="cal_half")
        rows += count(cal[cal.task_name.isin(second)], scenario="stop_i", outer=k, role="measure_half")
        for t in AGENTS:
            q = rq3_roles(k, t)
            assert sorted(q["tune"] + q["cal"] + (k,)) == list(range(5))
            rows += count(sel(q["tune"], SF, q["src"]), scenario="rq3", outer=k, target=t, role="train")
            for a, b in (q["tune"], q["tune"][::-1]):
                rows += count(sel([a], SF, q["src"]), scenario="rq3_inner", outer=k, target=t, split=f"val{b}", role="fit")
                rows += count(sel([b], SF, q["src"]), scenario="rq3_inner", outer=k, target=t, split=f"val{b}", role="val")
            rows += count(sel(q["cal"], ("S",), q["src"]), scenario="rq3", outer=k, target=t, role="src_cal")
            rows += count(sel(q["cal"], ("S",), (t,)), scenario="rq3", outer=k, target=t, role="tgt_cal")
            rows += count(sel([k], POPS, (t,)), scenario="rq3", outer=k, target=t, role="test")
    tot = pd.DataFrame([x for x in rows if x["scenario"] == "folds" and x["scaffold"] == "all"]).groupby("pop")[["runs", "steps"]].sum()
    assert tot.loc["all", "runs"] == len(r) and tot.loc["all", "steps"] == r.n_steps.sum()
    return rows


def main(processed):
    started, start = _now(), _git_state((__file__,))
    path = pathlib.Path(processed, "runs.parquet")
    runs = pd.read_parquet(path, columns=["agent", "task_name", "fold", "pop", "tau", "n_steps", "include"])
    runs = runs[runs.include.astype(bool)]
    params = {"input": str(path), "input_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
              "report": "docs/2026-10-26-bao-cao-du-lieu", "n_runs": len(runs)}
    print(write_run("data-splits", describe(runs), params, started, ROOT / "results", extra=(__file__,), start=start))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
