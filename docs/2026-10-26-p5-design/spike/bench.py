"""Spike P5: độ trễ trọn đường gọi hook theo loại step, dạng exec và dạng shell (Git Bash), 100 lần mỗi ô.

  python -I -X utf8 docs/2026-10-26-p5-design/spike/bench.py <model.json của P3> <thư mục tạm>
In bảng p50/p95 (ms). Số này chỉ dùng cho quyết định spike, không trích vào bài.
"""
import json
import marshal
import pathlib
import statistics
import subprocess
import sys
import time

GITBASH = "C:/Program Files/Git/bin/bash.exe"  # "bash" trên PATH của Python là WSL bash.exe
REPO = pathlib.Path(__file__).resolve().parents[3]
HOOK = r'''
import time; T0 = time.perf_counter()
import json, marshal, sys
sys.path.insert(0, {repo!r})
from qcd.adapters import Step
from qcd.features import FEATURES, Tracker
from qcd import gbdt
kind, state_path, model_path, fmt = sys.argv[1:5]
model = marshal.load(open(model_path, "rb")) if fmt == "marshal" else json.load(open(model_path, encoding="utf-8"))
tr = Tracker.from_dict(json.load(open(state_path, encoding="utf-8")))
step = {{"edit": Step("edit", "Edit", "", {{"command": "str_replace", "path": "src/m.py", "old_str": "x = 1\n", "new_str": "x = 2\nimport os\n"}}, "", "ok", None, 0),
         "shell": Step("shell", "Bash", "pytest -q", {{}}, "", "1 failed, 3 passed", 1, 0),
         "view": Step("view", "Read", "Read", {{"command": "view", "path": "src/m.py"}}, "", "1\tx = 1\n", None, 0)}}[kind]
f = tr.update(step)
gbdt.margin(model, [f[k] for k in FEATURES])
json.dump(tr.to_dict(), open(state_path + ".out", "w", encoding="utf-8"))
'''


def long_state(path):
    """State tổng hợp của một run dài: 300 step trên 20 file."""
    sys.path.insert(0, str(REPO))
    from qcd.adapters import Step
    from qcd.features import Tracker
    tr = Tracker("Fix the parser so that tests pass")
    for i in range(300):
        p = f"src/f{i % 20}.py"
        tr.update(Step("edit", "Edit", "", {"command": "str_replace", "path": p, "old_str": f"a = {i}\n", "new_str": f"a = {i + 1}\nb = {i}\n"}, "", "ok", None, 0)
                  if i % 3 == 0 else Step("shell", "Bash", f"python -m pytest tests/test_{i % 7}.py", {}, "", "ok", 0, 0))
    path.write_text(json.dumps(tr.to_dict()), encoding="utf-8")


def main(model_json, tmp):
    tmp = pathlib.Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    (tmp / "hook.py").write_text(HOOK.format(repo=str(REPO)), encoding="utf-8")
    t = time.perf_counter()
    model = json.load(open(model_json, encoding="utf-8"))
    print(f"json.load model: {(time.perf_counter() - t) * 1000:.1f} ms")
    marshal.dump(model, open(tmp / "model.marshal", "wb"))
    long_state(tmp / "state.json")
    forms = {"exec": lambda a: [sys.executable, "-I", str(tmp / "hook.py"), *a],
             "bash": lambda a: [GITBASH, "-c", " ".join(f'"{x}"' for x in [sys.executable.replace("\\", "/"), "-I", str(tmp / "hook.py").replace("\\", "/"), *a])]}
    print("form | kind | model | p50 ms | p95 ms")
    for form, cmd in forms.items():
        for kind in ("edit", "shell", "view"):
            for fmt, mp in (("json", model_json), ("marshal", str(tmp / "model.marshal"))):
                xs = []
                for _ in range(100):
                    t = time.perf_counter()
                    subprocess.run(cmd([kind, str(tmp / "state.json"), mp, fmt]), check=True, capture_output=True)
                    xs.append((time.perf_counter() - t) * 1000)
                q = statistics.quantiles(xs, n=20)
                print(f"{form} | {kind} | {fmt} | {statistics.median(xs):.1f} | {q[18]:.1f}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
