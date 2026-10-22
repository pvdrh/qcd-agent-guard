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


def rq3_roles(k, t):
    """P4-D5: fold tune, fold hiệu chỉnh, fold test và 3 scaffold nguồn của (fold test k, scaffold đích t)."""
    return {"tune": ((k + 3) % 5, (k + 4) % 5), "cal": ((k + 1) % 5, (k + 2) % 5), "test": k, "src": tuple(a for a in p3.AGENTS if a != t)}


def allowed(rs, folds, agents, pops, what):
    """P4-D5: danh sách trắng theo fold, scaffold và quần thể; vi phạm → ValueError (guard của p3 chỉ là danh sách đen)."""
    bad = [r["traj_id"] for r in rs if r["fold"] not in folds or r["agent"] not in agents or r["pop"] not in pops]
    if bad:
        raise ValueError(f"RQ3 {what}: {len(bad)} run ngoài danh sách trắng (P4-D5), ví dụ {bad[0]}")
    return rs


def rq3_tune(runs, k, t):
    """P4-D6: inner CV 2 fold trên fold tune, chỉ run S ∪ F⁺ của scaffold nguồn → (hàng tune, config_id)."""
    ro = rq3_roles(k, t)
    src = allowed([r for r in runs if r["agent"] in ro["src"] and r["fold"] in ro["tune"] and r["pop"] in ("S", "F+")],
                  ro["tune"], ro["src"], ("S", "F+"), "tune")
    a, b = ro["tune"]
    rows = []
    for fit_fold, val_fold in ((a, b), (b, a)):
        rows += [{**r, "method": "M1", "target": t} for r in p3.tune_block("M1", src, (fit_fold,), [(k, val_fold)])["rows"]]
    by = defaultdict(list)
    for r in rows:
        by[r["config_id"]].append(r["objective"])
    return rows, p3.select(by)


def rq3(runs, inputs, workdir, results_root=p3.ROOT / "results", targets=p3.AGENTS):
    """T3 (§4.4): mỗi (k, t) tune, fit 5 seed trên fold tune của scaffold nguồn, chấm 3 vai trò; ngưỡng tính ở E1 (P4-D7)."""
    import pandas as pd
    started, start = p3._now(), p3._git_state()
    cache, cfgs, out_dir = _cache(workdir, inputs, start), p3.configs("M1"), p3._new_dir(workdir, "rq3-{}")
    rows, prows, selected, failed, seconds = [], [], {}, defaultdict(int), {}
    for k in range(5):
        for t in targets:
            t0, ro = time.perf_counter(), rq3_roles(k, t)
            f = cache / f"rq3-{k}-{t}.json" if cache else None
            tune_rows, cid = _cached(f, lambda: rq3_tune(runs, k, t))
            rows += [{"section": "tune", **r} for r in tune_rows]
            selected[f"{k}:{t}"] = cid
            fit = allowed([r for r in runs if r["agent"] in ro["src"] and r["fold"] in ro["tune"] and r["pop"] in ("S", "F+")],
                          ro["tune"], ro["src"], ("S", "F+"), "fit")
            parts = {"src_cal": allowed([r for r in runs if r["agent"] in ro["src"] and r["fold"] in ro["cal"] and r["pop"] == "S"],
                                        ro["cal"], ro["src"], ("S",), "src_cal"),
                     "tgt_cal": allowed([r for r in runs if r["agent"] == t and r["fold"] in ro["cal"] and r["pop"] == "S"],
                                        ro["cal"], (t,), ("S",), "tgt_cal"),
                     "test": [r for r in runs if r["agent"] == t and r["fold"] == k]}
            res = p3.method_stats("M1", [cfgs[cid]], fit, [r for rs in parts.values() for r in rs], p3.SEEDS)
            for s in p3.SEEDS:
                out = res[(0, s)]
                for role, rs in parts.items():
                    failed[f"{t} {role}"] += p3.tripwire("M1", f"rq3 {k} {t} {role}", {r["traj_id"]: out["stats"][r["traj_id"]] for r in rs})
                    for r in rs:
                        st = out["stats"][r["traj_id"]]
                        prows.append({"target": t, "seed": s, "outer": k, "role": role, "traj_id": r["traj_id"], "failed": st is None,
                                      "stats": None if st is None else [float(x) for x in st]})
                rows += [{"section": "fit", "target": t, "outer": k, "seed": s, "param": p, "value": json.dumps(x, default=str)}
                         for p, x in out["fit"].items()]
            seconds[f"{k}:{t}"] = round(time.perf_counter() - t0, 1)
    pred_path = out_dir / "predictions.parquet"
    pd.DataFrame(prows).to_parquet(pred_path, index=False)
    params = {"targets": list(targets), "configs": cfgs, "selected": selected, "selected_config": {key: cfgs[i] for key, i in selected.items()},
              "inputs_sha256": inputs, "outputs": str(out_dir), "outputs_sha256": {"predictions.parquet": p3.sha256(pred_path)},
              "failed_runs": dict(failed), "seconds": seconds, "cache": str(cache) if cache else None}
    return p3.write_run("p4-rq3", rows, params, started, results_root, start=start)


def read_rq3(path):
    """Dự đoán RQ3 → {(đích, seed, outer, vai trò): {traj_id: list | None}}. Không dùng p3.read_preds: một run S nguồn có ở 3 đích (§4.4)."""
    import pandas as pd
    out = defaultdict(dict)
    for r in pd.read_parquet(path, columns=["target", "seed", "outer", "role", "traj_id", "stats"]).itertuples(index=False):
        out[(r.target, int(r.seed), int(r.outer), r.role)][r.traj_id] = None if r.stats is None else [float(x) for x in r.stats]
    return dict(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="P4 phần train (design P4 §4.2–§4.4).")
    ap.add_argument("cmd", choices=("ablate", "rq3"))
    ap.add_argument("step", nargs="?", choices=("tune", "final"))
    ap.add_argument("--tune", help="run ablate tune (bắt buộc với ablate final)")
    ap.add_argument("--processed", default=str(p3.PROCESSED))
    a = ap.parse_args(argv)
    if (a.cmd == "ablate") != bool(a.step) or (a.step == "final") != bool(a.tune):
        ap.error("ablate tune | ablate final --tune <run> | rq3")
    if p3._git_state()[1]:
        raise SystemExit("qcd/ có thay đổi chưa commit: commit trước rồi mới chạy (CLAUDE.md §12)")
    runs, inputs, work = p3.load(a.processed), p3.input_hashes(a.processed), pathlib.Path(a.processed, "p4")
    if a.cmd == "rq3":
        print(rq3(runs, inputs, work))
    elif a.step == "tune":
        print(ablate_tune(runs, inputs, work))
    else:
        res = ablate_final(a.tune, runs, inputs, work)
        print(res)
        if json.loads((res / "params.json").read_text(encoding="utf-8"))["stop_i_trigger"]:
            raise SystemExit(p3.EXIT_STOP_I)  # P4-D2: debug lỗi code như amendment 1 E1.7


if __name__ == "__main__":
    main()
