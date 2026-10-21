"""P3 — tune bằng inner CV, train lại, hiệu chỉnh conformal và hai điểm dừng.

Thiết kế: docs/2026-10-21-p3-design/design.md (quyết định #16); Phần B và amendment 1 của Phần B.
  python -I -X utf8 qcd/p3.py tune 1 [--workers 4]
  python -I -X utf8 qcd/p3.py tune 2 --after results/p3-tune/<run đợt 1> [--workers 4]
  python -I -X utf8 qcd/p3.py final --tune results/p3-tune/<run đợt 1> results/p3-tune/<run đợt 2> [--workers 4]
Fold test chỉ được chấm và ghi vào predictions.parquet cho P4; P3 không tính metric nào trên fold test (D13).
"""
import argparse
import datetime
import hashlib
import itertools
import json
import math
import os
import pathlib
import platform
import random
import subprocess
import sys
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from qcd import gbdt
from qcd.baselines import b2_fit, b2_stats, b4_stats, b4_symbol, b4_warmup, stat_b0, stuck_stats
from qcd.detect import INF, conformal_threshold, first_alarm, one_run_per_task, outer_roles, tie_u, tune_objective
from qcd.dubey import run_dubey_batch, to_dubey_steps
from qcd.features import FEATURES, steps_from_frame
from qcd.models import SCORER_KEYS, llr_stats, m1_fit, m1_margin, m2_fit, m2_margin

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed" / "codetracebench-aa213b8"
FEATURE_RUN = "results/p2-features/20261021-155710_seed0"
AGENTS = ("OpenHands", "SWE-agent", "Terminus2", "mini-SWE-agent")
STAGES = {1: ("M1", "B0", "B1"), 2: ("M2", "B2", "B4", "B3")}
METHODS = STAGES[1] + STAGES[2]
DETERMINISTIC = ("B0", "B1", "B2", "B4")
SEEDS, ALPHAS, PARITY_RUNS, PARITY_TOL = range(5), (0.05, 0.1), 50, 1e-6
LABELS = {"pop", "tau", "solved", "incorrect_steps", "y"}

M1_GRID = {"num_leaves": (7, 15, 31, 63), "learning_rate": (0.03, 0.1), "n_estimators": (100, 300, 600),
           "min_child_samples": (20, 50, 100), "feature_fraction": (0.7, 1.0), "bagging_fraction": (0.7, 1.0),
           "lambda_l2": (0, 1, 10), "delta": (0, 0.5, 1), "c": (3, INF)}
M1_DEFAULT = {"num_leaves": 31, "learning_rate": 0.1, "n_estimators": 100, "min_child_samples": 20, "feature_fraction": 1.0,
              "bagging_fraction": 1.0, "lambda_l2": 0, "delta": 0, "c": INF}
B3_GRID = {"channels": (("e", "m"), ("e", "m", "x")), "K": (4, 8), "reservoir_size": (64, 128, 256), "leak_rate": (0.1, 0.3, 0.5),
           "spectral_radius": (0.8, 0.9, 0.99), "cusum_k": (0.25, 0.5, 1.0)}
B3_DEFAULT = {"channels": ("e", "m"), "K": 8, "reservoir_size": 128, "leak_rate": 0.3, "spectral_radius": 0.9, "cusum_k": 0.5}


class FitError(Exception):
    """Fit cả một cấu hình thất bại (Phần B amendment 1 E2.4)."""


def product(grid):
    return [dict(zip(grid, v)) for v in itertools.product(*grid.values())]


def configs(method):
    """Danh sách cấu hình có thứ tự (chỉ số = config_id), D1: M1, B3 = mặc định + 29 rút bằng Random(0); còn lại chạy hết lưới."""
    if method in ("M1", "B3"):
        grid, default = (M1_GRID, M1_DEFAULT) if method == "M1" else (B3_GRID, B3_DEFAULT)
        return [default] + random.Random(0).sample([g for g in product(grid) if g != default], 29)
    if method == "M2":
        return product({"C": (0.01, 0.1, 1, 10), "delta": (0, 0.5, 1), "c": (3, INF)})
    if method == "B2":
        return product({"rule": ("mle", 1.25, 1.5, 2, 3, 4), "scope": ("pooled", "scaffold")})
    if method == "B4":
        return product({"u_min": (2, 3, 4, 5, 6)})
    return [{}]  # B0, B1: không có tham số


def splits():
    """15 split inner → {cặp fold train: [(outer k, fold validation v)]} (§4.1); fit theo cặp dùng chung cho các split."""
    out = defaultdict(list)
    for k in range(5):
        train = outer_roles(k)["train"]
        for v in train:
            out[tuple(f for f in train if f != v)].append((k, v))
    return dict(out)


def pick(runs, folds, pops=("S", "F+")):
    return [r for r in runs if r["fold"] in folds and r["pop"] in pops]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def input_hashes(processed):
    return {n: sha256(os.path.join(processed, n)) for n in ("runs.parquet", "steps.parquet", "features.parquet")}


def load(processed=PROCESSED):
    """Run `include` (sắp theo traj_id) → list dict; kiểm sha256 của features.parquet với run feature đã ghim (§3.3)."""
    import pandas as pd
    feats_path = os.path.join(processed, "features.parquet")
    want = json.loads((ROOT / FEATURE_RUN / "params.json").read_text(encoding="utf-8"))["outputs_sha256"]["features.parquet"]
    if sha256(feats_path) != want:
        raise RuntimeError(f"features.parquet không khớp sha256 ghi trong {FEATURE_RUN}")
    runs = pd.read_parquet(os.path.join(processed, "runs.parquet"),
                           columns=["traj_id", "agent", "task_name", "fold", "pop", "tau", "task", "n_steps", "include"])
    runs = runs[runs["include"]].sort_values("traj_id")
    ids = sorted(runs["traj_id"])
    feats = pd.read_parquet(feats_path)
    feats = feats[feats["traj_id"].isin(set(ids))].sort_values(["traj_id", "k"])
    steps = pd.read_parquet(os.path.join(processed, "steps.parquet"), filters=[("traj_id", "in", ids)]).sort_values(["traj_id", "k"])
    fx, sx = dict(iter(feats.groupby("traj_id", sort=False))), dict(iter(steps.groupby("traj_id", sort=False)))
    out = []
    for r in runs.itertuples(index=False):
        f, st = fx[r.traj_id], steps_from_frame(sx[r.traj_id])
        T = len(f)
        if T != r.n_steps or len(st) != T or list(f["k"]) != list(range(1, T + 1)):
            raise RuntimeError(f"{r.traj_id}: số step của feature/step/bảng run không khớp")
        tau = int(r.tau) if r.pop == "F+" else None
        perr = f["p_err"].tolist()
        out.append({"traj_id": r.traj_id, "agent": r.agent, "task_name": r.task_name, "fold": int(r.fold), "pop": r.pop, "tau": tau,
                    "X": f[list(FEATURES)].to_numpy(dtype=float),
                    "y": None if r.pop == "F0" else (np.arange(1, T + 1) >= (tau or T + 1)).astype(float),
                    "perr": perr, "b1": stuck_stats(st), "b4sym": [b4_symbol(s) for s in st],
                    "dubey": to_dubey_steps(r.task or "", st, perr)})
    return out


def _split(values, runs):
    out, i = {}, 0
    for r in runs:
        out[r["traj_id"]] = values[i:i + len(r["X"])]
        i += len(r["X"])
    return out


def _llr(margins, logit_pi, cfg):
    """Thống kê M1/M2 từng run; NaN trong CUSUM → run lỗi (None), D8."""
    out = {}
    for tid, m in margins.items():
        try:
            out[tid] = llr_stats(m, logit_pi, cfg["delta"], cfg["c"])
        except ValueError:
            out[tid] = None
    return out


def b2_params(train, rule, scope):
    """D6: (p0, p1) cho từng scaffold, ước gộp hoặc theo scaffold trên step S ∪ F⁺ của tập train."""
    def fit(rs):
        pre, post = [], []
        for r in rs:
            for k, e in enumerate(r["perr"], 1):
                (post if r["tau"] is not None and k >= r["tau"] else pre).append(e)
        try:
            p0, p1 = b2_fit(pre, post, rule)
        except ZeroDivisionError as e:
            raise FitError(f"B2 {rule}/{scope}: không có step có p_err để ước p0/p1") from e
        if not (0 < p0 < 1 and 0 < p1 < 1):
            raise FitError(f"B2 {rule}/{scope}: p0 = {p0}, p1 = {p1} nằm ngoài (0, 1)")
        return p0, p1
    if scope == "pooled":
        return dict.fromkeys(AGENTS, fit(train))
    return {a: fit([r for r in train if r["agent"] == a]) for a in AGENTS}


def method_stats(method, cfgs, train, score, seeds=(0,), channels=False):
    """Fit mọi (cấu hình, seed) trên `train` (run S ∪ F⁺; B3 chỉ lấy run S), chấm `score`.

    → {(i, seed): {"stats": {traj_id: list | None}, "fit": {...}, ...}} hoặc {(i, seed): {"error": str}} khi fit lỗi (D14).
    None trong "stats" = phương pháp lỗi trên run đó (D8).
    """
    out = {}
    if method in ("M1", "M2"):
        X, y = np.concatenate([r["X"] for r in train]), np.concatenate([r["y"] for r in train])
        pi = float(y.mean())
        Xs, fits = np.concatenate([r["X"] for r in score]), {}
        for i, cfg in enumerate(cfgs):
            for s in seeds:
                if method == "M1":
                    key = (tuple(cfg[k] for k in SCORER_KEYS), s)
                    if key not in fits:
                        b = m1_fit(X, y, cfg, s)
                        fits[key] = (b, _split(m1_margin(b, Xs), score), {"pi": pi})
                else:
                    key = cfg["C"]  # LR tất định: seed không đổi model
                    if key not in fits:
                        model, ok = m2_fit(X, y, cfg["C"])
                        fits[key] = (model, _split(m2_margin(model, Xs), score),
                                     {"pi": pi, "converged": ok, "width": int(model[-1].coef_.shape[1])})
                model, margins, info = fits[key]
                out[(i, s)] = {"stats": _llr(margins, math.log(pi / (1 - pi)), cfg), "margins": margins, "fit": info, "model": model}
        return out
    if method in ("B0", "B1"):
        st = {r["traj_id"]: (stat_b0(len(r["X"])) if method == "B0" else r["b1"]) for r in score}
        return {(0, s): {"stats": st, "fit": {}} for s in seeds}
    if method == "B2":
        for i, cfg in enumerate(cfgs):
            try:
                p = b2_params(train, cfg["rule"], cfg["scope"])
                res = {"stats": {r["traj_id"]: b2_stats(r["perr"], *p[r["agent"]]) for r in score}, "fit": {"p0_p1": p}}
            except FitError as e:
                res = {"error": str(e)}
            out.update({(i, s): res for s in seeds})
        return out
    if method == "B4":
        w = b4_warmup([len(r["X"]) for r in train])
        for i, cfg in enumerate(cfgs):
            u = cfg["u_min"]  # tune: một số; final: {scaffold: u_min}
            res = {"stats": {r["traj_id"]: b4_stats(r["b4sym"], w, u if isinstance(u, int) else u[r["agent"]]) for r in score},
                   "fit": {"w": w, "u_min": u}}
            out.update({(i, s): res for s in seeds})
        return out
    if method == "B3":
        keys = [(i, s) for i in range(len(cfgs)) for s in seeds]
        res = run_dubey_batch({r["traj_id"]: r["dubey"] for r in train if r["pop"] == "S"}, {r["traj_id"]: r["dubey"] for r in score},
                              [{"config": cfgs[i], "seed": s} for i, s in keys], channels)
        for key, job in zip(keys, res):
            if "error" in job:
                out[key] = {"error": job["error"]}
                continue
            runs = job["runs"]
            bad = {t for t, v in runs.items() if "error" in v or any(map(math.isnan, v["stat"]))}
            out[key] = {"stats": {t: None if t in bad else v["stat"] for t, v in runs.items()}, "fit": {},
                        "channels": {t: None if t in bad else v["channels"] for t, v in runs.items()} if channels else None}
        return out
    raise ValueError(f"phương pháp không có: {method}")
