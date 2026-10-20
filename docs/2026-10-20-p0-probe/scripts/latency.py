"""P0 / A15: đo thời gian khởi động Python và thời gian ruff kiểm 1 file (spike, dùng xong bỏ).

Chạy từ gốc repo: python -I docs/2026-10-20-p0-probe/scripts/latency.py
Ghi kết quả vào results/p0-latency/YYYYMMDD-HHMMSS_seed0/ (params.json, table.csv, env.txt).
"""
import csv, datetime, json, os, pathlib, platform, subprocess, sys, time

N = 30
FILES = [pathlib.Path(sys.base_prefix, "Lib", "json", "decoder.py"), pathlib.Path(sys.base_prefix, "Lib", "argparse.py")]
CMDS = {"python -I -c pass": [sys.executable, "-I", "-c", "pass"]}
for f in FILES:
    CMDS[f"ruff E,F,S {f.name}"] = ["ruff", "check", "--no-cache", "--isolated", "--select", "E,F,S", "--output-format", "json", str(f)]


def q(xs, p):
    xs = sorted(xs)
    return xs[round(p * (len(xs) - 1))]


rows = []
for name, cmd in CMDS.items():
    subprocess.run(cmd, capture_output=True)  # warm-up
    ts = []
    for _ in range(N):
        t = time.perf_counter()
        subprocess.run(cmd, capture_output=True)
        ts.append((time.perf_counter() - t) * 1000)
    rows.append({"command": name, "n": N, "p50_ms": round(q(ts, 0.5), 1), "p95_ms": round(q(ts, 0.95), 1), "max_ms": round(max(ts), 1)})

out = pathlib.Path("results", "p0-latency", datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "_seed0")
out.mkdir(parents=True)
with open(out / "table.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
params = {"n_repeats": N, "warmup": 1, "files": {f.name: sum(1 for _ in open(f, encoding="utf-8")) for f in FILES}, "commands": CMDS}
(out / "params.json").write_text(json.dumps(params, indent=2, ensure_ascii=False), encoding="utf-8")
ruff_v = subprocess.run(["ruff", "--version"], capture_output=True, text=True).stdout.strip()
(out / "env.txt").write_text(f"{platform.platform()}\n{platform.processor()}\ncpu_count={os.cpu_count()}\npython={sys.version}\n{ruff_v}\n", encoding="utf-8")
print(out)
for r in rows:
    print(r)
