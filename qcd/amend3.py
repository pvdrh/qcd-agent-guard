"""Amendment 3 của Phần B — biến thể M1-out (X5) và các phân tích khám phá X1–X5 sau khi mở fold test.

Thiết kế: docs/2026-10-26-amendment-3/design.md (quyết định #24); định nghĩa: preregistration-part-b-amendment-3.md (F1–F6).
  python -I -X utf8 qcd/amend3.py tune
  python -I -X utf8 qcd/amend3.py final --tune results/p4-amend3-tune/<run>
  python -I -X utf8 qcd/amend3.py eval --p3-final results/p3-final/<run> --final results/p4-amend3-final/<run> [--e1 results/p4-eval/<run>]
`eval` chỉ in đường dẫn run, không in metric nào.
"""
import argparse
import json
import math
import os
import pathlib
import sys
import time
from collections import defaultdict

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from qcd import metrics, p3, p4, p4_eval
from qcd.detect import INF, first_alarm, insample_threshold, outer_roles, tie_u

OUT_ID = "M1out"
POPS = ("S", "F+", "F0")


def outcome_runs(runs):
    """F6.1–F6.2: bản sao run với y = 1 ở mọi step của run thất bại (F⁺, F⁰), 0 ở run S; tau = None. Run gốc không đổi."""
    return [{**r, "tau": None, "y": np.full(len(r["X"]), float(r["pop"] != "S"))} for r in runs]


def objective_out(val, stats, outer, agent=None):
    """F6.3: tỷ lệ run thất bại (F⁺ ∪ F⁰) có báo động, ngưỡng trong mẫu theo scaffold trên mọi run S; không đọc tau.

    Run lỗi (F1.5): S → M = +∞; F⁺ lỗi → không báo động; F⁰ lỗi → bị loại. Run của fold test hoặc hiệu chỉnh → ValueError (D13).
    """
    if any(r["fold"] in (outer, (outer + 1) % 5) for r in val):
        raise ValueError("hàm mục tiêu tune nhận run của fold test hoặc fold hiệu chỉnh (D13)")
    pairs = defaultdict(list)
    for r in val:
        if r["pop"] == "S":
            pairs[r["agent"]].append((p3.max_stat(stats[r["traj_id"]]), tie_u(0, r["traj_id"])))
    thr = {a: insample_threshold(p) for a, p in pairs.items()}
    bad = [r for r in val if r["pop"] != "S" and not (r["pop"] == "F0" and stats[r["traj_id"]] is None)]
    if not bad:
        return None
    hit = lambda r: (stats[r["traj_id"]] is not None
                     and first_alarm(stats[r["traj_id"]], tie_u(0, r["traj_id"]), thr.get(r["agent"], (INF, 1.0))) is not None)
    return sum(map(hit, bad)) / len(bad)


def ties(rows):
    """U3: số cấu hình có mục tiêu trung bình (làm tròn 9 chữ số như D1) bằng giá trị lớn nhất, theo outer."""
    acc = defaultdict(lambda: defaultdict(list))
    for r in rows:
        if r["objective"] is not None:
            acc[r["outer"]][r["config_id"]].append(r["objective"])
    out = {}
    for k, sc in sorted(acc.items()):
        means = [round(sum(v) / len(v), 9) for v in sc.values()]
        out[str(k)] = means.count(max(means))
    return out


def tune(runs, inputs, workdir, results_root=p3.ROOT / "results"):
    """T1 (design §2.2): M1-out × cặp fold train qua p3.tune_block("M1", …, pops=POPS, obj=objective_out); chọn cấu hình theo outer."""
    started, start = p3._now(), p3._git_state()
    cache, rows, failed, t0, orun = p4._cache(workdir, inputs, start), [], defaultdict(int), time.perf_counter(), outcome_runs(runs)
    for pair, ks in sorted(p3.splits().items()):
        f = cache / f"{OUT_ID}-{pair[0]}{pair[1]}.json" if cache else None
        out = p4._cached(f, lambda: p3.tune_block("M1", orun, pair, ks, pops=POPS, obj=objective_out))
        rows += [{**r, "method": OUT_ID} for r in out["rows"]]
        for pop, n in out["failed_runs"].items():
            failed[pop] += n
    params = {"method": OUT_ID, "pops": list(POPS), "configs": p3.configs("M1"), "selected": p3.select_all(rows), "ties": ties(rows),
              "failed_runs": dict(failed), "seconds": round(time.perf_counter() - t0, 1), "inputs_sha256": inputs,
              "cache": str(cache) if cache else None}
    return p3.write_run("p4-amend3-tune", rows, params, started, results_root, start=start)


def final(tune_run, runs, inputs, workdir, results_root=p3.ROOT / "results"):
    """T2 (design §2.2): train lại M1-out × outer × 5 seed trên S ∪ F⁺ ∪ F⁰; ngưỡng và điểm dừng (i) như P3 (F6.4)."""
    import pandas as pd
    started, start = p3._now(), p3._git_state()
    head = json.loads((pathlib.Path(tune_run) / "params.json").read_text(encoding="utf-8"))
    if head.get("method") != OUT_ID or "ties" not in head:  # kiểm loại run trước khi so đầu vào, để lỗi nói đúng nguyên nhân
        raise SystemExit(f"{tune_run}: không phải run tune của amendment 3")
    prev = p3._prev(tune_run, inputs)
    sha = {f"{tune_run}/{n}": p3.sha256(pathlib.Path(tune_run) / n) for n in ("params.json", "table.csv")}
    out_dir, cfgs, orun = p3._new_dir(workdir, "amend3-final-{}"), p3.configs("M1"), outcome_runs(runs)
    preds, prows, rows, failed = {}, [], [], defaultdict(int)
    for k in range(5):
        roles = outer_roles(k)
        cal, test = p3.pick(orun, (roles["cal"],), ("S",)), p3.pick(orun, (k,), POPS)
        res = p3.method_stats("M1", [cfgs[prev["selected"][OUT_ID][str(k)]]], p3.pick(orun, roles["train"], POPS), cal + test, p3.SEEDS)
        for s in p3.SEEDS:
            out = res[(0, s)]
            for role, rs in (("cal S", cal), *((f"test {p}", [r for r in test if r["pop"] == p]) for p in POPS)):
                failed[role] += p3.tripwire(OUT_ID, role, {r["traj_id"]: out["stats"][r["traj_id"]] for r in rs})
            preds[(OUT_ID, s, k)] = out["stats"]
            for role, rs in (("cal", cal), ("test", test)):
                for r in rs:
                    st = out["stats"][r["traj_id"]]
                    prows.append({"method": OUT_ID, "seed": s, "outer": k, "role": role, "traj_id": r["traj_id"], "failed": st is None,
                                  "stats": None if st is None else [float(x) for x in st],
                                  "margins": [float(x) for x in out["margins"][r["traj_id"]]]})
            rows += [{"section": "fit", "method": OUT_ID, "outer": k, "seed": s, "param": p, "value": json.dumps(x, default=str)}
                     for p, x in out["fit"].items()]
    tab = p3.tables(preds, runs)
    pred_path = out_dir / "predictions.parquet"
    pd.DataFrame(prows).to_parquet(pred_path, index=False)
    if p3.tables(p3.read_preds(pred_path), runs) != tab:
        raise RuntimeError("tự kiểm D15: tính lại từ predictions.parquet không khớp kết quả trong bộ nhớ")
    th = [r for r in tab if r["section"] == "threshold"]
    trigger = [r for r in tab if r["section"] == "stop_i" and r["seed"] == 0 and r["status"] == "trigger"]
    params = {"tune_run": str(tune_run), "method": OUT_ID, "methods": [OUT_ID],
              "selected": {OUT_ID: {str(k): cfgs[prev["selected"][OUT_ID][str(k)]] for k in range(5)}},
              "inputs_sha256": {**inputs, **sha}, "outputs": str(out_dir), "outputs_sha256": {"predictions.parquet": p3.sha256(pred_path)},
              "failed_runs": dict(failed), "h_inf": {w: sum(r["inf_reason"] == w for r in th) for w in ("few", "failed")},
              "h_zero": sum(r["h"] == 0 for r in th),
              "stop_i_trigger": [f"{r['method']} {r['scaffold']} alpha={r['alpha']}" for r in trigger]}
    return p3.write_run("p4-amend3-final", tab + rows, params, started, results_root, start=start)
