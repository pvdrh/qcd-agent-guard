"""P1: CodeTraceBench → dữ liệu đã xử lý (runs.parquet: nhãn + trạng thái; steps.parquet: Step chuẩn, không có cột nhãn).

Chạy từ gốc repo (dữ liệu ngoài nên dùng -I):
  python -I -X utf8 qcd/build.py data/raw/codetracebench data/processed/codetracebench-aa213b8 results/p0-probe/20261020-171655_seed0/runs.csv
Kiểm checksum đầu vào trước, rồi ghi dữ liệu vào thư mục thứ 2 và kết quả vào results/p1-pipeline/YYYYMMDD-HHMMSS_seed0/.
"""
import hashlib
import json
import os
import sys
from dataclasses import asdict, fields

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from qcd import adapters, download, labels

STEP_COLUMNS = ["traj_id", "k"] + [f.name for f in fields(adapters.Step)]
STATUSES = ("aligned", "count_mismatch", "parse_error", "no_artifact")


def parse_run(agent, bench, step_count, artifact_path, root):
    """(task, steps, trạng thái A1, digest nội dung trajectory). Trạng thái: aligned | count_mismatch | parse_error | no_artifact.

    Không đọc được thì task, steps, digest = None. Digest chỉ phụ thuộc nội dung các file trajectory (không phụ thuộc tên).
    """
    path = os.path.join(root, artifact_path) if isinstance(artifact_path, str) else None
    if path is None or not os.path.exists(path):
        return None, None, "no_artifact", None
    try:
        files = adapters.read_artifact(path)
        task, steps = adapters.parse(agent, bench, files)
    except Exception:  # dữ liệu ngoài, không tin cậy: mọi lỗi đọc/parse, kể cả không có file trajectory, đều là parse_error
        return None, None, "parse_error", None
    digest = hashlib.sha256("".join(sorted(hashlib.sha256(b).hexdigest() for b in files.values())).encode()).hexdigest()
    return task, steps, "aligned" if len(steps) == step_count else "count_mismatch", digest


def step_rows(traj_id, steps):
    """Mỗi Step thành 1 dòng, k = step_id 1-based (Phần A §2); args lưu dạng JSON."""
    return [{"traj_id": traj_id, "k": k, **asdict(s), "args": json.dumps(s.args, ensure_ascii=False)} for k, s in enumerate(steps, 1)]


def dedup(runs):
    """Amendment 1: trong các run đạt bộ lọc, trajectory giống hệt nhau chỉ giữ 1 run (ưu tiên verified, rồi traj_id nhỏ nhất);
    nhóm có τ hoặc quần thể khác nhau bị bỏ cả nhóm. Trả về unique | kept | duplicate | conflict (None nếu không đạt bộ lọc)."""
    import pandas as pd

    dup = pd.Series([None] * len(runs), index=runs.index, dtype=object)
    for _, g in runs[runs.include].groupby("digest"):
        if len(g) == 1:
            dup[g.index] = "unique"
        elif g.tau.nunique(dropna=False) > 1 or g["pop"].nunique(dropna=False) > 1:
            dup[g.index] = "conflict"
        else:
            dup[g.index] = "duplicate"
            dup[g.sort_values(["verified", "traj_id"], ascending=[False, True]).index[0]] = "kept"
    return dup


def build(root, out):
    """Đọc manifest + artifact dưới `root`, ghi `out`/runs.parquet và `out`/steps.parquet; trả về bảng run."""
    import pandas as pd
    import pyarrow.parquet as pq

    man = pq.read_table(os.path.join(root, "bench_manifest.full.parquet")).to_pandas()
    verified = set(pq.read_table(os.path.join(root, "bench_manifest.verified.parquet")).column("traj_id").to_pylist())
    runs, extra, steps = labels.run_table(man, verified), [], []
    for r in runs.itertuples(index=False):
        task, st, status, digest = parse_run(r.agent, r.bench, r.step_count, r.artifact_path, root)
        extra.append({"status": status, "n_steps": None if st is None else len(st), "task": task, "digest": digest})
        steps += step_rows(r.traj_id, st or [])
    runs = pd.concat([runs, pd.DataFrame(extra, dtype=object)], axis=1)
    runs["include"] = [labels.include(n, s, t, p) for n, s, t, p in zip(runs.step_count, runs.status, runs.tau, runs["pop"])]
    runs["dup"] = dedup(runs)
    runs["include"] = runs.include & runs.dup.isin(["unique", "kept"])
    runs = runs.astype({"tau": "Int64", "n_steps": "Int64"})  # số nguyên có giá trị thiếu
    steps = pd.DataFrame(steps, columns=STEP_COLUMNS).astype({"exit_code": "Int64"})
    os.makedirs(out, exist_ok=True)
    runs.to_parquet(os.path.join(out, "runs.parquet"), index=False)
    steps.to_parquet(os.path.join(out, "steps.parquet"), index=False)
    return runs


def summary(runs, p0_runs_csv):
    """Bảng đếm theo scaffold/benchmark, số run bị loại theo amendment 1, và số run lệch so với P0."""
    rows = []

    def add(metric, scope, value):
        rows.append({"metric": metric, "scope": scope, "value": int(value)})

    for scope, g in [("all", runs)] + [(f"{a}/{b}", x) for (a, b), x in runs.groupby(["agent", "bench"])]:
        add("runs", scope, len(g))
        for st in STATUSES:
            add(f"status:{st}", scope, (g.status == st).sum())
        add("excluded:solved_null", scope, g["pop"].isna().sum())
        for d in ("duplicate", "conflict"):
            add(f"excluded:{d}", scope, (g.dup == d).sum())
        inc = g[g.include.astype(bool)]
        add("include", scope, len(inc))
        for p in ("S", "F+", "F0"):
            add(f"include:{p}", scope, (inc["pop"] == p).sum())
    j = compare_p0(runs, p0_runs_csv)
    add("diff_vs_p0:status", "all", j.status_diff.sum())
    add("diff_vs_p0:n_steps", "all", j.n_steps_diff.sum())
    return rows


def compare_p0(runs, p0_runs_csv):
    """Ghép với runs.csv của P0: cờ lệch trạng thái A1 và lệch số step tái dựng cho từng run."""
    import pandas as pd

    j = runs.set_index("traj_id").join(pd.read_csv(p0_runs_csv).set_index("traj_id")[["a1", "n_rec"]])
    j["status_diff"] = j.status != j.a1
    j["n_steps_diff"] = pd.to_numeric(j.n_steps).fillna(-1) != j.n_rec.fillna(-1)
    return j


def main(root, out, p0_runs_csv):
    import datetime
    import pathlib
    import platform
    import subprocess

    import pandas as pd
    import pyarrow

    bad = download.verify(root, download.CHECKSUMS)
    if bad:
        raise SystemExit(f"{len(bad)} file không khớp checksum đã ghim (vd. {bad[:3]}); chạy qcd/download.py trước")
    runs = build(root, out)
    res = pathlib.Path("results", "p1-pipeline", datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "_seed0")
    res.mkdir(parents=True)
    pd.DataFrame(summary(runs, p0_runs_csv)).to_csv(res / "table.csv", index=False)
    j = compare_p0(runs, p0_runs_csv)
    j[j.status_diff | j.n_steps_diff][["agent", "bench", "step_count", "status", "a1", "n_steps", "n_rec"]].to_csv(res / "diffs_vs_p0.csv")
    git = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True).stdout.strip()
    params = {"dataset": download.REPO_ID, "revision": download.REVISION, "inputs_verified": len(download.read_checksums(download.CHECKSUMS)),
              "root": str(root), "out": str(out), "p0_runs": str(p0_runs_csv),
              "code_commit": git("rev-parse", "HEAD"), "code_dirty": bool(git("status", "--porcelain", "qcd")),
              "outputs_sha256": {n: hashlib.sha256(open(os.path.join(out, n), "rb").read()).hexdigest() for n in ("runs.parquet", "steps.parquet")},
              "prereg": ["docs/2026-10-20-p0-probe/preregistration-part-a.md", "docs/2026-10-20-p1-data-pipeline/preregistration-part-a-amendment-1.md"]}
    (res / "params.json").write_text(json.dumps(params, indent=2, ensure_ascii=False), encoding="utf-8")
    (res / "env.txt").write_text(f"{platform.platform()}\n{platform.processor()}\ncpu_count={os.cpu_count()}\npython={sys.version}\n"
                                 f"pandas={pd.__version__}\npyarrow={pyarrow.__version__}\n", encoding="utf-8")
    print(res)


if __name__ == "__main__":
    main(*sys.argv[1:4])
