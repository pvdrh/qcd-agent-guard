"""P5 — RQ4 (amendment 5): train M1-6/M1-DS, đánh giá PFA và báo động trên TB2, độ trễ plugin, phiên thật.

Thiết kế: docs/2026-10-26-p5-design/design.md; định nghĩa: preregistration-part-b-amendment-5.md (G1–G9).
  python -I -X utf8 qcd/p5.py train --variant M1-6 --sessions results/p5-download/<run đợt 1>
  python -I -X utf8 qcd/p5.py rq4 --sessions <run đợt 1> --outcomes <run đợt 2> --train M1-6=<run> --train M1-DS=<run>
  python -I -X utf8 qcd/p5.py latency --sessions <run đợt 1> --train <run M1-6> [--note "..."]
  python -I -X utf8 qcd/p5.py real --log <thư mục log của plugin>
`rq4` chỉ in đường dẫn run, không in metric nào.
"""
import argparse
import json
import marshal
import math
import os
import pathlib
import sys
import time
from collections import defaultdict

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from qcd import gbdt, models, p3
from qcd.detect import tune_objective

VARIANTS, EXTRA = ("M1-6", "M1-DS"), ("plugin",)
WORKDIR = p3.PROCESSED / "p5"


def objective_any(val, stats, outer, agent=None):
    """Mục tiêu Phần B §4 không có ràng buộc D13: CodeTraceBench ở đây không có fold test hay fold hiệu chỉnh (TB2 là tập test, G3)."""
    if not any(r["pop"] == "F+" for r in val):
        return None
    return tune_objective([p3.encode(r, stats[r["traj_id"]], 0) for r in val])


def _table(run):
    import pandas as pd
    return pd.read_csv(pathlib.Path(run) / "table.csv")


def train(variant, sessions_run, processed=p3.PROCESSED, workdir=WORKDIR, results_root=p3.ROOT / "results"):
    """G3: tune bằng CV 5 fold (tune_block với 4 fold train, chấm fold còn lại), fit cuối trên cả 5 fold, seed 0–4; tự kiểm margin_c."""
    import pandas as pd
    started, start = p3._now(), p3._git_state(EXTRA)
    excl = set(_table(sessions_run)["task_name"])
    model_of = dict(pd.read_parquet(os.path.join(processed, "runs.parquet"), columns=["traj_id", "model"]).itertuples(index=False))
    runs = [r for r in p3.load(processed) if r["pop"] in ("S", "F+") and r["task_name"] not in excl
            and (variant == "M1-6" or model_of[r["traj_id"]].startswith("DeepSeek/"))]
    rows, t0 = [], time.perf_counter()
    for v in range(5):
        rows += p3.tune_block("M1", runs, tuple(f for f in range(5) if f != v), [(v, v)], obj=objective_any)["rows"]
    scores = defaultdict(list)
    for r in rows:
        scores[r["config_id"]].append(r["objective"])
    cid = p3.select(scores)
    cfg = p3.configs("M1")[cid]
    X, y = np.concatenate([r["X"] for r in runs]), np.concatenate([r["y"] for r in runs])
    pi, out_dir, sha, worst = float(y.mean()), p3._new_dir(workdir, f"train-{variant}-{{}}"), {}, 0.0
    Xall = np.concatenate([r["X"] for r in p3.load(processed)])  # DoD 6: seed 0 (bản đóng gói) trên toàn bộ features.parquet
    for s in p3.SEEDS:
        b = models.m1_fit(X, y, cfg, s)
        js = b.dump_model()
        trees = gbdt.compact(js)
        Xp = Xall if s == 0 else Xall[:: max(1, len(Xall) // 5000)]  # seed 1–4: mẫu đều khoảng 5.000 dòng, để giữ thời gian chạy
        worst = max(worst, *(abs(gbdt.margin_c(trees, list(x)) - m) for x, m in zip(Xp, models.m1_margin(b, Xp))))
        for name, write in ((f"m1_s{s}.json", lambda p: p.write_text(json.dumps(js), encoding="utf-8")),
                            (f"m1_s{s}.bin", lambda p: p.write_bytes(marshal.dumps(trees)))):
            write(out_dir / name)
            sha[name] = p3.sha256(out_dir / name)
    if not worst <= p3.PARITY_TOL:
        raise RuntimeError(f"tự kiểm: margin_c lệch LightGBM {worst:.2e} > {p3.PARITY_TOL}")
    counts = {f"{a}/{p}": sum(r["agent"] == a and r["pop"] == p for r in runs) for a in p3.AGENTS for p in ("S", "F+")}
    params = {"variant": variant, "sessions_run": str(sessions_run), "excluded_tasks": len(excl), "counts": counts,
              "selected": {"config_id": cid, **cfg}, "pi": pi, "logit_pi": math.log(pi / (1 - pi)), "parity_max_abs_diff": worst,
              "inputs_sha256": p3.input_hashes(processed), "outputs": str(out_dir), "outputs_sha256": sha,
              "seconds": round(time.perf_counter() - t0, 1)}
    return p3.write_run("p5-train", rows, params, started, results_root, extra=EXTRA, start=start)


def main(argv=None):
    ap = argparse.ArgumentParser(description="P5 — RQ4 (amendment 5).")
    ap.add_argument("cmd", choices=("train",))
    ap.add_argument("--variant", choices=VARIANTS)
    ap.add_argument("--sessions")
    a = ap.parse_args(argv)
    print(train(a.variant, a.sessions))


if __name__ == "__main__":
    main()
