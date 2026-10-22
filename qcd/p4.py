"""P4 phần train — biến thể M1 (ablation, thêm chỉ số bước k) và RQ3 leave-one-scaffold-out. Không tính metric nào.

Thiết kế: docs/2026-10-22-p4-design/design.md (quyết định #18) §4.2–§4.4; amendment 2 của Phần B.
  python -I -X utf8 qcd/p4.py ablate tune
  python -I -X utf8 qcd/p4.py ablate final --tune results/p4-ablate-tune/<run>
  python -I -X utf8 qcd/p4.py rq3
Dùng lại các khối của p3.py, nên biến thể và RQ3 đi qua đúng thủ tục tune, fit và hiệu chỉnh của M1.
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

from qcd import p3
from qcd.detect import outer_roles
from qcd.features import FEATURES, FEATURES_AEDIT, FEATURES_ATEST, FEATURES_P, FEATURES_R

DROP = {"A1": FEATURES_AEDIT + FEATURES_ATEST, "A2": FEATURES_P, "A3": FEATURES_R, "A1e": FEATURES_AEDIT, "A1t": FEATURES_ATEST, "M1k": ()}
VARIANTS = tuple(DROP)  # P4-D1


def variant_runs(runs, v):
    """Bản sao run với X của biến thể v (P4-D1): bỏ cột theo DROP[v], giữ thứ tự FEATURES; M1k thêm cột k = 1..T. Run gốc không đổi."""
    keep = [i for i, f in enumerate(FEATURES) if f not in DROP[v]]
    out = []
    for r in runs:
        X = r["X"][:, keep]
        if v == "M1k":
            X = np.column_stack([X, np.arange(1, len(X) + 1, dtype=float)])
        out.append({**r, "X": X})
    return out


def _cache(workdir, inputs, start):
    """D10 của P3: chỉ dùng cache khi cây sạch; khóa theo cây qcd/ và đầu vào."""
    return None if start[1] else pathlib.Path(workdir, "cache-" + p3._key(p3._git("rev-parse", "HEAD:qcd"), inputs))


def _cached(f, compute):
    if f is not None and f.exists():
        return json.loads(f.read_text(encoding="utf-8"))
    out = compute()
    if f is not None:
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(out), encoding="utf-8")
    return out


def ablate_tune(runs, inputs, workdir, results_root=p3.ROOT / "results", variants=VARIANTS):
    """T1 (§4.2): mỗi biến thể × cặp fold train qua p3.tune_block("M1", …), đổi nhãn hàng thành ID biến thể, chọn cấu hình theo outer."""
    started, start = p3._now(), p3._git_state()
    cache, rows, failed, seconds = _cache(workdir, inputs, start), [], {}, {}
    for v in variants:
        vr, t0, failed[v] = variant_runs(runs, v), time.perf_counter(), {"S": 0, "F+": 0}
        for pair, ks in sorted(p3.splits().items()):
            f = cache / f"{v}-{pair[0]}{pair[1]}.json" if cache else None
            out = _cached(f, lambda: p3.tune_block("M1", vr, pair, ks))
            rows += [{**r, "method": v} for r in out["rows"]]
            for pop, n in out["failed_runs"].items():
                failed[v][pop] += n
        seconds[v] = round(time.perf_counter() - t0, 1)
    params = {"variants": list(variants), "drop": {v: list(DROP[v]) for v in variants}, "configs": p3.configs("M1"),
              "selected": p3.select_all(rows), "failed_runs": failed, "seconds": seconds, "inputs_sha256": inputs,
              "cache": str(cache) if cache else None}
    return p3.write_run("p4-ablate-tune", rows, params, started, results_root, start=start)


def ablate_final(tune_run, runs, inputs, workdir, results_root=p3.ROOT / "results"):
    """T2 (§4.3): train lại mỗi biến thể × outer × 5 seed; chấm fold hiệu chỉnh + fold test; ngưỡng và điểm dừng (i) như P3 (P4-D2)."""
    import pandas as pd
    started, start = p3._now(), p3._git_state()
    prev = p3._prev(tune_run, inputs)
    if "variants" not in prev:
        raise SystemExit(f"{tune_run}: không phải run ablate tune")
    sha = {f"{tune_run}/{n}": p3.sha256(pathlib.Path(tune_run) / n) for n in ("params.json", "table.csv")}
    out_dir = p3._new_dir(workdir, "ablate-final-{}")
    preds, prows, rows, failed, cfgs = {}, [], [], defaultdict(int), p3.configs("M1")
    for v in prev["variants"]:
        vr = variant_runs(runs, v)
        for k in range(5):
            roles = outer_roles(k)
            cal, test = p3.pick(vr, (roles["cal"],), ("S",)), p3.pick(vr, (k,), ("S", "F+", "F0"))
            res = p3.method_stats("M1", [cfgs[prev["selected"][v][str(k)]]], p3.pick(vr, roles["train"]), cal + test, p3.SEEDS)
            for s in p3.SEEDS:
                out = res[(0, s)]
                for role, rs in (("cal S", cal), ("test S", [r for r in test if r["pop"] == "S"]),
                                 ("test F+", [r for r in test if r["pop"] == "F+"]), ("test F0", [r for r in test if r["pop"] == "F0"])):
                    failed[f"{v} {role}"] += p3.tripwire(v, role, {r["traj_id"]: out["stats"][r["traj_id"]] for r in rs})
                preds[(v, s, k)] = out["stats"]
                for role, rs in (("cal", cal), ("test", test)):
                    for r in rs:
                        st = out["stats"][r["traj_id"]]
                        prows.append({"method": v, "seed": s, "outer": k, "role": role, "traj_id": r["traj_id"], "failed": st is None,
                                      "stats": None if st is None else [float(x) for x in st],
                                      "margins": [float(x) for x in out["margins"][r["traj_id"]]]})
                rows += [{"section": "fit", "method": v, "outer": k, "seed": s, "param": p, "value": json.dumps(x, default=str)}
                         for p, x in out["fit"].items()]
    tab = p3.tables(preds, runs)
    pred_path = out_dir / "predictions.parquet"
    pd.DataFrame(prows).to_parquet(pred_path, index=False)
    if p3.tables(p3.read_preds(pred_path), runs) != tab:
        raise RuntimeError("tự kiểm D15: tính lại từ predictions.parquet không khớp kết quả trong bộ nhớ")
    th = [r for r in tab if r["section"] == "threshold"]
    trigger = [r for r in tab if r["section"] == "stop_i" and r["seed"] == 0 and r["status"] == "trigger"]
    params = {"tune_run": str(tune_run), "variants": prev["variants"],
              "selected": {v: {str(k): cfgs[prev["selected"][v][str(k)]] for k in range(5)} for v in prev["variants"]},
              "inputs_sha256": {**inputs, **sha}, "outputs": str(out_dir), "outputs_sha256": {"predictions.parquet": p3.sha256(pred_path)},
              "failed_runs": dict(failed), "h_inf": {w: sum(r["inf_reason"] == w for r in th) for w in ("few", "failed")},
              "h_zero": sum(r["h"] == 0 for r in th),
              "stop_i_trigger": [f"{r['method']} {r['scaffold']} alpha={r['alpha']}" for r in trigger]}
    return p3.write_run("p4-ablate-final", tab + rows, params, started, results_root, start=start)
