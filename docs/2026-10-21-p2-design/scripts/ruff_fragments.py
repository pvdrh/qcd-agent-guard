"""P2, probe không dùng nhãn: mã ruff nào tin được khi chạy trên một đoạn code thay vì cả file (design.md §2.4).

Với mỗi file .py toàn văn mà agent ghi ra (create / heredoc ghi đè), cắt tối đa 3 cửa sổ dòng liên tiếp; độ dài cửa sổ rút
từ phân phối số dòng new_str của các str_replace .py. Một lỗi c trên cửa sổ là "đúng" nếu file đầy đủ có lỗi c ở cùng dòng.
Mã c an toàn với đoạn ⇔ precision ≥ 0,9 hoặc có < 10 lỗi c trên cửa sổ. Chỉ đọc nội dung step và cột include, không đọc nhãn.

Chạy từ gốc repo:
  python -I -X utf8 docs/2026-10-21-p2-design/scripts/ruff_fragments.py data/processed/codetracebench-aa213b8
Ghi results/p2-ruff-fragments/YYYYMMDD-HHMMSS_seed0/ gồm params.json, table.csv, env.txt.
"""
import datetime, hashlib, json, os, pathlib, platform, random, subprocess, sys, textwrap
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))  # gốc repo (đáng tin)
import pandas as pd
from qcd.adapters import Step
from qcd.textops import RUFF_VERSION, edit_ops, ruff_findings

PRECISION_MIN, RARE = 0.9, 10
out_dir = sys.argv[1]
inc = pd.read_parquet(os.path.join(out_dir, "runs.parquet"), columns=["traj_id", "include"])
steps = pd.read_parquet(os.path.join(out_dir, "steps.parquet"), columns=["traj_id", "kind", "command", "args"])
steps = steps[steps.traj_id.isin(inc.traj_id[inc.include])]

whole, frag_lines = {}, []
for kind, command, args in zip(steps.kind, steps.command, steps.args):
    a = json.loads(args) if isinstance(args, str) and args else {}
    for op in edit_ops(Step(kind, "", command or "", a)):
        if not op.path.endswith(".py") or op.new is None:
            continue
        if op.mode == "whole" and op.new.strip():
            whole.setdefault(hashlib.sha256(op.new.encode("utf-8")).hexdigest(), op.new)
        elif op.mode == "fragment" and op.old is not None:  # str_replace
            frag_lines.append(max(1, len(op.new.split("\n"))))

rng, n_frag, tp, n_full, windows, files_used = random.Random(0), Counter(), Counter(), Counter(), 0, 0
for h in sorted(whole):
    lines = whole[h].split("\n")
    full = ruff_findings(whole[h])
    if full is None or len(lines) < 2:
        continue
    files_used += 1
    n_full.update(c for c, _ in full)
    full = set(full)
    for _ in range(3):
        n = min(rng.choice(frag_lines), len(lines) - 1)
        start = rng.randrange(0, len(lines) - n + 1)
        found = ruff_findings(textwrap.dedent("\n".join(lines[start:start + n]) + "\n"))
        if found is None:
            continue
        windows += 1
        for c, row in found:
            n_frag[c] += 1
            tp[c] += (c, start + row) in full

rows = [{"code": c, "n_fragment": n_frag[c], "tp": tp[c], "precision": round(tp[c] / n_frag[c], 4) if n_frag[c] else None,
         "n_full": n_full[c], "safe": bool(n_frag[c] < RARE or tp[c] / n_frag[c] >= PRECISION_MIN)}
        for c in sorted(set(n_frag) | set(n_full))]
res = pathlib.Path("results", "p2-ruff-fragments", datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "_seed0")
res.mkdir(parents=True)
pd.DataFrame(rows).to_csv(res / "table.csv", index=False)
git = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True, cwd=pathlib.Path(__file__).resolve().parents[3]).stdout.strip()
ruff_v = subprocess.run(["ruff", "--version"], capture_output=True, text=True).stdout.strip()
(res / "params.json").write_text(json.dumps({
    "processed": out_dir, "population": "runs.include", "seed": 0, "windows_per_file": 3, "precision_min": PRECISION_MIN, "rare_below": RARE,
    "unique_whole_py_files": len(whole), "files_used": files_used, "windows": windows, "str_replace_py_ops": len(frag_lines),
    "ruff": ruff_v, "ruff_pinned": RUFF_VERSION, "code_commit": git("rev-parse", "HEAD"),
    "code_dirty": bool(git("status", "--porcelain", "qcd", __file__)),
    "safe_codes": sorted(r["code"] for r in rows if r["safe"] and r["n_fragment"])}, indent=2, ensure_ascii=False), encoding="utf-8")
(res / "env.txt").write_text(f"{platform.platform()}\npython={sys.version}\npandas={pd.__version__}\n{ruff_v}\n", encoding="utf-8")
print(res)
