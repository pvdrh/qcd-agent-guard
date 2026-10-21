"""Validate B4 (FSM cycle-rate) trên nebius/SWE-agent-trajectories, so với Table 40/41/25 của Cho et al. (A14, design.md §4.4).

Mỗi seed 0–4: rút 2.000 dòng, split 80/20, w = b4_warmup trên phần train.
- V1: chỉ cycle rate (có warm-up), ở các ngưỡng của Table 41 và Table 25.
- V2: monitor với θ = 0,778 và u_min ∈ {2..6} (Table 40).
Precision/recall/F1 mức run cho lớp thất bại (target = False), trên phần test và trên cả 2.000 dòng.

Chạy: python -I -X utf8 docs/2026-10-21-fsm-validation/fsm_validate.py D:\\paper_ai_data\\nebius-swe-agent\\68195a1
Ghi results/p2-fsm-validation/YYYYMMDD-HHMMSS_seed0/ gồm params.json, table.csv, env.txt.
"""
import datetime
import hashlib
import json
import os
import pathlib
import platform
import random
import re
import statistics
import subprocess
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))

from qcd.adapters import sweagent
from qcd.baselines import b4_stats, b4_symbol, b4_warmup

REPO, REVISION = "nebius/SWE-agent-trajectories", "68195a1450865274106246d0d0296a1d6807b88e"
FENCE = re.compile(r"^```[^\n]*\n(.*?)\n?^```", re.M | re.S)
N, TRAIN, SEEDS = 2000, 1600, range(5)
V1 = (0.750, 0.842, 0.885, 0.917, 0.957)
THETA, U_MIN = 0.778, range(2, 7)
# Theo Cho et al. (arXiv 2608.23670), research-notes.md §2: (precision, recall) của lớp thất bại
PAPER = {("V1", 0.750): (0.864, 0.852), ("V1", 0.842): (0.905, 0.653), ("V1", 0.885): (0.956, 0.451), ("V1", 0.917): (0.956, 0.389),
         ("V1", 0.957): (1.0, 0.113), ("V2", "paper"): (0.859, 0.955)}


def nebius_symbols(row):
    """Mỗi tin nhắn ai = 1 step; action = khối ``` cuối (như ThoughtActionParser của SWE-agent), ánh xạ qua adapter SWE-agent của P1."""
    acts = [{"action": (FENCE.findall(m["text"] or "") or [""])[-1]} for m in row["trajectory"] if m["role"] == "ai"]
    return [b4_symbol(s) for s in sweagent({"x.traj": json.dumps({"trajectory": acts})})[1]]


def cycle_max(symbols, w):
    """max_{k ≥ w} (1 − u_k/k); −1 nếu trace ngắn hơn w."""
    seen, best = set(), -1.0
    for k, x in enumerate(symbols, 1):
        seen.add(x)
        if k >= w:
            best = max(best, 1 - len(seen) / k)
    return best


def prf(alarm, fail):
    tp = sum(a and f for a, f in zip(alarm, fail))
    p = tp / sum(alarm) if any(alarm) else float("nan")
    r = tp / sum(fail)
    return p, r, 2 * p * r / (p + r) if p + r else 0.0


def main(data_dir, results_root="results"):
    import pyarrow
    import pyarrow.parquet as pq

    files = sorted(pathlib.Path(data_dir, "data").glob("train-*.parquet"))
    assert len(files) == 12, files
    counts = [pq.ParquetFile(f).metadata.num_rows for f in files]
    offsets = [sum(counts[:i]) for i in range(len(files))]
    samples = {s: random.Random(s).sample(range(sum(counts)), N) for s in SEEDS}
    need = sorted(set().union(*samples.values()))

    runs = {}  # chỉ số dòng toàn cục → (chuỗi ký hiệu, thất bại?)
    for f, off, n in zip(files, offsets, counts):
        idx = [i - off for i in need if off <= i < off + n]
        if idx:
            for i, row in zip(idx, pq.read_table(f, columns=["target", "trajectory"]).take(idx).to_pylist()):
                runs[off + i] = (nebius_symbols(row), not row["target"])

    tab, meta = [], {}
    for s, sample in samples.items():
        train, test = sample[:TRAIN], sample[TRAIN:]
        w = b4_warmup([len(runs[i][0]) for i in train])
        meta[s] = {"w": w, "fail_rate": round(sum(runs[i][1] for i in sample) / N, 4)}
        cyc = {i: cycle_max(runs[i][0], w) for i in sample}
        mon = {(i, u): max(b4_stats(runs[i][0], w, u), default=0.0) for i in sample for u in U_MIN}
        for split, ids in (("test", test), ("all", sample)):
            fail = [runs[i][1] for i in ids]
            rules = [("V1", t, [cyc[i] > t for i in ids]) for t in V1] + [("V2", u, [mon[i, u] > THETA for i in ids]) for u in U_MIN]
            for variant, param, alarm in rules + [("flag_all", "", [True] * len(ids))]:
                p, r, f1 = prf(alarm, fail)
                tab.append({"seed": s, "split": split, "variant": variant, "param": param, "n": len(ids), "n_fail": sum(fail),
                            "n_alarm": sum(alarm), "precision": round(p, 4), "recall": round(r, 4), "f1": round(f1, 4)})

    res = pathlib.Path(results_root, "p2-fsm-validation", datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "_seed0")
    res.mkdir(parents=True)
    cols = list(tab[0])
    with open(res / "table.csv", "w", encoding="utf-8", newline="") as fh:
        fh.write(",".join(cols) + "\n" + "".join(",".join(str(r[c]) for c in cols) + "\n" for r in tab))
    git = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True, cwd=pathlib.Path(__file__).resolve().parents[2]).stdout.strip()
    sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
    lens = [len(runs[i][0]) for i in need]
    (res / "params.json").write_text(json.dumps({
        "dataset": REPO, "revision": REVISION, "files_sha256": {f.name: sha(f) for f in files}, "rows_total": sum(counts),
        "n_sample": N, "n_train": TRAIN, "seeds": list(SEEDS), "sampling": "random.Random(seed).sample(range(rows_total), n); 1.600 đầu = train",
        "label": "thất bại = target False", "v1_thresholds": V1, "theta": THETA, "u_min": list(U_MIN), "per_seed": meta,
        "steps_per_run_median": statistics.median(lens), "paper_reference": {f"{k[0]}:{k[1]}": v for k, v in PAPER.items()},
        "code_commit": git("rev-parse", "HEAD"), "code_dirty": bool(git("status", "--porcelain", "qcd", "docs/2026-10-21-fsm-validation"))},
        indent=2, ensure_ascii=False), encoding="utf-8")
    (res / "env.txt").write_text(f"{platform.platform()}\n{platform.processor()}\ncpu_count={os.cpu_count()}\npython={sys.version}\n"
                                 f"pyarrow={pyarrow.__version__}\n", encoding="utf-8")
    return res


if __name__ == "__main__":
    print(main(sys.argv[1]))
