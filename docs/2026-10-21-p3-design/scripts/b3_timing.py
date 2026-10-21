"""Đo thời gian và RAM của B3 trên một khối tune thật, trước khi chạy tune đợt 2 (design P3 §8; plan P3 Task 7).

python -I -X utf8 docs/2026-10-21-p3-design/scripts/b3_timing.py
Không tính metric nào: chỉ đo run_dubey_batch trên cặp fold train có 2 fold validation, với 3 cấu hình (nhỏ, mặc định, lớn).
"""
import pathlib
import sys
import threading
import time

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))  # -I không thêm thư mục nào vào sys.path

import psutil  # noqa: E402

from qcd import p3  # noqa: E402
from qcd.dubey import run_dubey_batch  # noqa: E402

SMALL = {"channels": ["e", "m"], "K": 4, "reservoir_size": 64, "leak_rate": 0.3, "spectral_radius": 0.9, "cusum_k": 0.5}
DEFAULT = dict(p3.B3_DEFAULT, channels=list(p3.B3_DEFAULT["channels"]))
LARGE = {"channels": ["e", "m", "x"], "K": 8, "reservoir_size": 256, "leak_rate": 0.3, "spectral_radius": 0.9, "cusum_k": 0.5}


def _peak(stop, out):
    me = psutil.Process()
    while not stop.is_set():
        for c in me.children(recursive=True):
            try:
                out[0] = max(out[0], c.memory_info().rss)
            except psutil.Error:
                pass
        time.sleep(0.5)


def main():
    started = p3._now()
    runs = p3.load()
    pair, ks = max(sorted(p3.splits().items()), key=lambda kv: len(kv[1]))
    fit = {r["traj_id"]: r["dubey"] for r in p3.pick(runs, pair) if r["pop"] == "S"}
    score = {r["traj_id"]: r["dubey"] for v in sorted({v for _, v in ks}) for r in p3.pick(runs, (v,))}
    rows = []
    for case, jobs in (("small", [SMALL]), ("default", [DEFAULT]), ("large", [LARGE]), ("batch3", [SMALL, DEFAULT, LARGE])):
        stop, peak = threading.Event(), [0]
        th = threading.Thread(target=_peak, args=(stop, peak))
        th.start()
        t0 = time.perf_counter()
        res = run_dubey_batch(fit, score, [{"config": c, "seed": 0} for c in jobs], False)
        sec = time.perf_counter() - t0
        stop.set()
        th.join()
        rows.append({"case": case, "jobs": len(jobs), "seconds": round(sec, 1), "peak_child_rss_mb": peak[0] // 2**20,
                     "fit_errors": sum("error" in j for j in res)})
    per_job = rows[-1]["seconds"] / 3  # lô 3 job: chi phí trung bình mỗi job, gồm phần dựng Episode chia đều (ước rộng tay)
    cpu_h = len(p3.splits()) * 30 * per_job / 3600  # 10 khối × 30 cấu hình
    ram_gb = (4 * max(r["peak_child_rss_mb"] for r in rows) + psutil.Process().memory_info().rss // 2**20) / 1024
    rows += [{"case": "estimate_tune2_b3_cpu_hours", "jobs": 300, "seconds": round(cpu_h, 2)},
             {"case": "estimate_wall_hours_4_workers", "jobs": 300, "seconds": round(cpu_h / 4, 2)},
             {"case": "estimate_ram_gb_4_workers", "jobs": None, "seconds": round(ram_gb, 1)}]
    params = {"pair": list(pair), "splits": [list(x) for x in ks], "fit_runs": len(fit), "score_runs": len(score),
              "score_steps": sum(len(v) for v in score.values()), "configs": {"small": SMALL, "default": DEFAULT, "large": LARGE},
              "stop_if": {"cpu_hours_gt": 24, "ram_gb_gt": 12}}
    print(p3.write_run("p3-b3-timing", rows, params, started, ROOT / "results", extra=(__file__,)))  # code_dirty kiểm cả script này


if __name__ == "__main__":
    main()
