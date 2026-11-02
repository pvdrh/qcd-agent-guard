"""Amendment 7 của Phần B — learning curve của M1 (X6), khám phá, đăng ký sau khi mở fold test.

Định nghĩa: docs/2026-11-02-learning-curve/preregistration-part-b-amendment-7.md (L1–L5); plan: plans/2026-11-02-learning-curve.md.
  python -I -X utf8 qcd/amend7.py tune
  python -I -X utf8 qcd/amend7.py final --tune results/amend7-tune/<run>
  python -I -X utf8 qcd/amend7.py eval --final results/amend7-final/<run>
`eval` chỉ in đường dẫn run, không in metric nào.
"""
import argparse
import hashlib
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
from qcd.detect import outer_roles

FRACS = (0.25, 0.5, 0.75)  # L1.3; f = 1 là M1 của P3 (L3.1)
P3_FINAL = p3.ROOT / "results" / "p3-final" / "20261022-003359_seed0"
E1 = p3.ROOT / "results" / "p4-eval" / "20261022-201757_seed0"
TOL = 1e-9  # L3.1


def mid(f):
    return f"LC{round(f * 100)}"


def keep_tasks(runs, f, d):
    """L1.2–L1.3: mỗi fold, xếp task theo sha256("x6:{d}:{task}") rồi giữ ⌈f·n⌉ task đầu → tập task giữ lại."""
    by = defaultdict(set)
    for r in runs:
        if r["pop"] in ("S", "F+"):
            by[r["fold"]].add(r["task_name"])
    keep = set()
    for ts in by.values():
        ranked = sorted(ts, key=lambda t: hashlib.sha256(f"x6:{d}:{t}".encode()).hexdigest())
        keep.update(ranked[:math.ceil(round(f * len(ranked), 9))])
    return keep


def subset(runs, f, d):
    """L1.1, L1.5: run S ∪ F⁺ của task giữ lại; chỉ dùng cho tune và fit."""
    keep = keep_tasks(runs, f, d)
    return [r for r in runs if r["pop"] in ("S", "F+") and r["task_name"] in keep]


def max_diff(a, b):
    """L3.1: sai lệch tuyệt đối lớn nhất giữa hai {traj_id: list | None}; khác tập run, khác chỗ None, khác độ dài hay NaN một phía → inf."""
    if set(a) != set(b) or any((a[t] is None) != (b[t] is None) or (a[t] is not None and len(a[t]) != len(b[t])) for t in a):
        return math.inf
    pairs = [(u, v) for t in a if a[t] is not None for u, v in zip(a[t], b[t])]
    if any(math.isnan(u) != math.isnan(v) for u, v in pairs):
        return math.inf
    return max((abs(u - v) for u, v in pairs if not math.isnan(u)), default=0.0)


def _same(x, y):
    """L4.3: hai ô bằng nhau sau khi làm tròn 9 chữ số; None/NaN chỉ bằng None/NaN."""
    nx, ny = x is None or math.isnan(float(x)), y is None or math.isnan(float(y))
    return nx and ny or (not nx and not ny and round(float(x), 9) == round(float(y), 9))


def tune(runs, inputs, workdir, results_root=p3.ROOT / "results"):
    """L2: mỗi (f, d) tune M1 như P3 trên subset(runs, f, d); chọn cấu hình theo outer."""
    started, start = p3._now(), p3._git_state()
    cache, rows, selected, seconds, counts = p4._cache(workdir, inputs, start), [], {}, {}, {}
    for f in FRACS:
        for d in p3.SEEDS:
            key, sr, t0, block = f"{mid(f)}:{d}", subset(runs, f, d), time.perf_counter(), []
            for pair, ks in sorted(p3.splits().items()):
                c = cache / f"amend7-{mid(f)}-d{d}-{pair[0]}{pair[1]}.json" if cache else None
                block += p4._cached(c, lambda: p3.tune_block("M1", sr, pair, ks))["rows"]
            selected[key] = p3.select_all(block)["M1"]
            rows += [{**r, "method": mid(f), "draw": d} for r in block]
            counts[key] = {pop: sum(r["pop"] == pop for r in sr) for pop in ("S", "F+")}
            seconds[key] = round(time.perf_counter() - t0, 1)
    params = {"fracs": list(FRACS), "draws": list(p3.SEEDS), "configs": p3.configs("M1"), "selected": selected, "n_runs": counts,
              "seconds": seconds, "inputs_sha256": inputs, "cache": str(cache) if cache else None}
    return p3.write_run("amend7-tune", rows, params, started, results_root, start=start)


def final(tune_run, runs, inputs, workdir, results_root=p3.ROOT / "results", p3_final=P3_FINAL):
    """L3: LC100 (cấu hình P3) tự kiểm với M1 của P3 trước; rồi mỗi f × seed s × outer fit trên fold train của L(f, s)."""
    import pandas as pd
    started, start = p3._now(), p3._git_state()
    prev = p3._prev(tune_run, inputs)
    if prev.get("fracs") != list(FRACS):
        raise SystemExit(f"{tune_run}: không phải run tune của amendment 7")
    P = p4_eval._params(p3_final)
    ref_path = p4_eval.pred_path(p3_final, P)
    ref = p3.read_preds(ref_path)
    sha = {**{f"{tune_run}/{n}": p3.sha256(pathlib.Path(tune_run) / n) for n in ("params.json", "table.csv")},
           f"{p3_final}/predictions.parquet": p3.sha256(ref_path)}
    cfgs, out_dir = p3.configs("M1"), p3._new_dir(workdir, "amend7-final-{}")
    preds, prows, rows, failed, chosen, worst = {}, [], [], defaultdict(int), {}, 0.0
    for f in (1.0, *FRACS):  # LC100 trước: tự kiểm L3.1 dừng trước khi fit tỷ lệ khác
        m = mid(f)
        for s in p3.SEEDS:
            keep = None if f == 1.0 else keep_tasks(runs, f, s)
            for k in range(5):
                roles = outer_roles(k)
                cal, test = p3.pick(runs, (roles["cal"],), ("S",)), p3.pick(runs, (k,), ("S", "F+", "F0"))
                train = [r for r in p3.pick(runs, roles["train"]) if keep is None or r["task_name"] in keep]  # L1.5: cal, test đầy đủ
                cfg = P["selected"]["M1"][str(k)] if f == 1.0 else cfgs[prev["selected"][f"{m}:{s}"][str(k)]]
                out = p3.method_stats("M1", [cfg], train, cal + test, (s,))[(0, s)]
                if "error" in out:
                    raise RuntimeError(f"{m} outer {k} seed {s}: fit lỗi ({out['error']}); dừng, báo user (D3 của plan)")
                if f == 1.0:
                    worst = max(worst, max_diff(out["stats"], ref[("M1", s, k)]))
                    if worst > TOL:
                        raise RuntimeError(f"tự kiểm L3.1: LC100 lệch M1 của P3 ({worst}) ở outer {k} seed {s}; debug trước khi chạy tiếp")
                for role, rs in (("cal S", cal), *((f"test {p}", [r for r in test if r["pop"] == p]) for p in ("S", "F+", "F0"))):
                    failed[f"{m} {role}"] += p3.tripwire(m, role, {r["traj_id"]: out["stats"][r["traj_id"]] for r in rs})
                preds[(m, s, k)] = out["stats"]
                chosen[f"{m}:{s}:{k}"] = {"config": cfg, "n_S": sum(r["pop"] == "S" for r in train), "n_F+": sum(r["pop"] == "F+" for r in train)}
                for role, rs in (("cal", cal), ("test", test)):
                    for r in rs:
                        st = out["stats"][r["traj_id"]]
                        prows.append({"method": m, "seed": s, "outer": k, "role": role, "traj_id": r["traj_id"], "failed": st is None,
                                      "stats": None if st is None else [float(x) for x in st]})
                rows += [{"section": "fit", "method": m, "outer": k, "seed": s, "param": p, "value": json.dumps(x, default=str)}
                         for p, x in out["fit"].items()]
    tab = p3.tables(preds, runs)
    pred_path = out_dir / "predictions.parquet"
    pd.DataFrame(prows).to_parquet(pred_path, index=False)
    if p3.tables(p3.read_preds(pred_path), runs) != tab:
        raise RuntimeError("tự kiểm D15: tính lại từ predictions.parquet không khớp kết quả trong bộ nhớ")
    th = [r for r in tab if r["section"] == "threshold"]
    trigger = [r for r in tab if r["section"] == "stop_i" and r["seed"] == 0 and r["status"] == "trigger"]
    params = {"tune_run": str(tune_run), "p3_final": str(p3_final), "fracs": list(FRACS), "methods": [mid(f) for f in (1.0, *FRACS)],
              "chosen": chosen, "lc100_max_abs_diff": worst, "inputs_sha256": {**inputs, **sha}, "outputs": str(out_dir),
              "outputs_sha256": {"predictions.parquet": p3.sha256(pred_path)}, "failed_runs": dict(failed),
              "h_inf": {w: sum(r["inf_reason"] == w for r in th) for w in ("few", "failed")}, "h_zero": sum(r["h"] == 0 for r in th),
              "stop_i_trigger": [f"{r['method']} {r['scaffold']} alpha={r['alpha']}" for r in trigger]}
    return p3.write_run("amend7-final", tab + rows, params, started, results_root, start=start)


def regress(rows, e1):
    """L4.3: 4 hàng detect và pfa_task của LC100 trùng hàng `metric` của M1 ở E1 (mean, lo, hi, s0–s4, 9 chữ số) → danh sách lệch."""
    mine = [r for r in rows if r["method"] == "LC100" and r["metric"] in ("detect", "pfa_task")]
    if len(mine) != 4:
        return [f"cần 4 hàng LC100, có {len(mine)}"]
    bad = []
    for r in mine:
        hit = e1[(e1.section == "metric") & (e1.method == "M1") & (e1.scope == "all") & (e1.alpha == r["alpha"]) & (e1.metric == r["metric"])]
        if len(hit) != 1:
            bad.append(f"{r['alpha']} {r['metric']}: {len(hit)} hàng E1")
            continue
        bad += [f"{r['alpha']} {r['metric']} {col}" for col in ("mean", "lo", "hi", *(f"s{i}" for i in range(5)))
                if not _same(r[col], hit.iloc[0][col])]
    return bad


def evaluate(final_run, e1_run=E1, processed=p3.PROCESSED, results_root=p3.ROOT / "results"):
    """L4: tự kiểm ngưỡng; detect và pfa_task theo f; g, g₂ ghép cặp; hồi quy LC100 với E1. Không in metric nào."""
    import pandas as pd
    started, start = p3._now(), p3._git_state()
    _, runs = p4_eval.load_runs(processed)
    R, F = p4_eval.Runs(runs), p4_eval._params(final_run)
    if F.get("fracs") != list(FRACS):
        raise SystemExit(f"{final_run}: không phải run final của amendment 7")
    path = p4_eval.pred_path(final_run, F)
    preds, ms = p3.read_preds(path), F["methods"]
    TH, want = p4_eval.thresholds(preds, runs, ms), p4_eval.recorded_thresholds(final_run)
    bad = sum(TH.get(key) != v for key, v in want.items()) + len(set(TH) ^ set(want))
    if bad:
        raise RuntimeError(f"tự kiểm ngưỡng: {bad}/{len(want)} ô của {final_run} không tái lập được")
    OUT = {(m, alpha): [p4_eval.outcomes(R, runs, lambda r, s=s, m=m: preds[(m, s, r["fold"])][r["traj_id"]],
                                         lambda r, s=s, m=m, alpha=alpha: TH[(m, s, r["fold"], r["agent"], alpha)][0], s) for s in p3.SEEDS]
           for m in ms for alpha in p3.ALPHAS}
    cs, cf, rows = p4_eval.cell(R, R.pop == "S"), p4_eval.cell(R, R.pop == "F+"), []
    for alpha in p3.ALPHAS:
        for m in ms:
            rows += p4_eval.s_rows("x6", m, "all", alpha, OUT[(m, alpha)], R, cs, names=("pfa_task",))
            rows += p4_eval.f_rows("x6", m, "all", alpha, OUT[(m, alpha)], R, cf, names=("detect",))
        p = {m: np.mean([(a > 0) & (a >= R.tau) for a, _, _ in OUT[(m, alpha)]], axis=0)[cf["ix"]] for m in ms}
        for name, hi, lo in (("g", "LC100", "LC50"), ("g2", "LC50", "LC25")):  # L4.2, ghép cặp như X5
            d = p[hi] - p[lo]
            rows.append(p4_eval.row("x6", hi, "all", alpha, name, *metrics.ratio(d[None], np.ones((1, len(d))), cf["idx"], cf["n"], cf["W"]),
                                    c=cf, ref=lo))
    e1 = pd.read_csv(pathlib.Path(e1_run) / "table.csv", low_memory=False)
    reg = regress(rows, e1)
    if reg:
        raise RuntimeError(f"tự kiểm hồi quy L4.3: {len(reg)} giá trị LC100 không khớp M1 của E1, ví dụ {reg[0]}")
    params = {"inputs": {"final": str(final_run), "e1": str(e1_run)},
              "inputs_sha256": {"runs.parquet": p3.sha256(os.path.join(processed, "runs.parquet")), "predictions": p3.sha256(path),
                                "e1_table": p3.sha256(pathlib.Path(e1_run) / "table.csv")},
              "methods": ms, "selfcheck": {"thresholds_mismatch": 0, "regression_mismatch": 0}, "reps": metrics.REPS}
    return p3.write_run("amend7-eval", rows, params, started, results_root, start=start)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Amendment 7 (docs/2026-11-02-learning-curve/preregistration-part-b-amendment-7.md).")
    ap.add_argument("cmd", choices=("tune", "final", "eval"))
    ap.add_argument("--tune", help="run tune (bắt buộc với final)")
    ap.add_argument("--final", help="run final (bắt buộc với eval)")
    ap.add_argument("--processed", default=str(p3.PROCESSED))
    a = ap.parse_args(argv)
    if (a.cmd == "final") != bool(a.tune) or (a.cmd == "eval") != bool(a.final):
        ap.error("tune | final --tune <run> | eval --final <run>")
    if p3._git_state()[1]:
        raise SystemExit("qcd/ có thay đổi chưa commit: commit trước rồi mới chạy (CLAUDE.md §12)")
    if a.cmd == "eval":
        print(evaluate(a.final, processed=a.processed))
        return
    runs, inputs, work = p3.load(a.processed), p3.input_hashes(a.processed), pathlib.Path(a.processed, "p4")
    if a.cmd == "tune":
        print(tune(runs, inputs, work))
        return
    res = final(a.tune, runs, inputs, work)
    print(res)
    if json.loads((res / "params.json").read_text(encoding="utf-8"))["stop_i_trigger"]:
        raise SystemExit(p3.EXIT_STOP_I)  # L3.4: debug lỗi code như amendment 2 E2.4


if __name__ == "__main__":
    main()
