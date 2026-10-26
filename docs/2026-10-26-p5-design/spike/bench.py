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
PRELINT = r'''
import os, tempfile, textwrap, subprocess, shutil
from qcd import textops
def prelint(step):
    codes = []
    for o in textops.edit_ops(step):
        if o.path.endswith(".py") and o.new is not None and o.mode in ("whole", "fragment"):
            codes.append(textwrap.dedent(o.new) if o.mode == "fragment" else o.new)
            if o.old is not None:
                codes.append(textwrap.dedent(o.old))
    codes = list(dict.fromkeys(codes))
    if not codes:
        return
    d = tempfile.mkdtemp()
    try:
        paths = []
        for i, c in enumerate(codes):
            p = os.path.join(d, f"f{i}.py")
            with open(p, "wb") as fh:
                fh.write(c.encode("utf-8"))
            paths.append(p)
        r = subprocess.run([textops.RUFF, "check", "--isolated", "--no-cache", "--select", "E9,F,S", "--output-format", "json", *paths],
                           capture_output=True, timeout=10)
        key = lambda p: os.path.normcase(os.path.abspath(p))
        by = {key(p): [] for p in paths}
        for x in json.loads(r.stdout):
            by[key(x["filename"])].append((x.get("code") or "", x["location"]["row"]))
        cache = {c: by[key(p)] for c, p in zip(codes, paths)}
    finally:
        shutil.rmtree(d, ignore_errors=True)
    orig = textops.ruff_findings
    textops.ruff_findings = lambda code: cache[code] if code in cache else orig(code)
'''
REPO = pathlib.Path(__file__).resolve().parents[3]
HOOK = r'''
import time; T0 = time.perf_counter()
import json, marshal, sys
sys.path.insert(0, {repo!r})
from qcd.adapters import Step
from qcd.features import FEATURES, Tracker
from qcd import gbdt
kind, state_path, model_path, fmt = sys.argv[1:5]
import math
def margin_c(trees, x):
    xs, s = [math.nan if v is None else float(v) for v in x], 0.0
    for i, F, TH, MS, DL, L, R, LV in trees:
        while i >= 0:
            v, mt = xs[F[i]], MS[i]
            if math.isnan(v) and mt != 2: v = 0.0
            left = DL[i] if (mt == 1 and abs(v) <= 1e-35) or (mt == 2 and math.isnan(v)) else v <= TH[i]
            i = L[i] if left else R[i]
        s += LV[~i]
    return s
model = marshal.load(open(model_path, "rb")) if fmt in ("marshal", "compact", "compact1") else json.load(open(model_path, encoding="utf-8"))
tr = Tracker.from_dict(json.load(open(state_path, encoding="utf-8")))
step = {{"edit": Step("edit", "Edit", "", {{"command": "str_replace", "path": "src/m.py", "old_str": "x = 1\n", "new_str": "x = 2\nimport os\n"}}, "", "ok", None, 0),
         "shell": Step("shell", "Bash", "pytest -q", {{}}, "", "1 failed, 3 passed", 1, 0),
         "view": Step("view", "Read", "Read", {{"command": "view", "path": "src/m.py"}}, "", "1\tx = 1\n", None, 0)}}[kind]
#PRELINT#
if fmt == "compact1":
    prelint(step)
f = tr.update(step)
(margin_c if fmt in ("compact", "compact1") else gbdt.margin)(model, [f[k] for k in FEATURES])
json.dump(tr.to_dict(), open(state_path + ".out", "w", encoding="utf-8"))
'''


def compact(model):
    out = []
    for t in model["tree_info"]:
        F, TH, MS, DL, L, R, LV = [], [], [], [], [], [], []
        def walk(n):
            if "leaf_value" in n:
                LV.append(float(n["leaf_value"])); return ~(len(LV) - 1)
            i = len(F); F.append(n["split_feature"]); TH.append(float(n["threshold"])); MS.append({"None": 0, "Zero": 1, "NaN": 2}[n["missing_type"]])
            DL.append(bool(n["default_left"])); L.append(0); R.append(0)
            L[i] = walk(n["left_child"]); R[i] = walk(n["right_child"]); return i
        root = walk(t["tree_structure"])
        out.append((root, tuple(F), tuple(TH), tuple(MS), tuple(DL), tuple(L), tuple(R), tuple(LV)))
    return tuple(out)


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


def parity(tmp):
    """Không tính giờ: 49 feature của step edit khi dùng ruff_findings gốc và khi dùng prelint có trùng nhau không."""
    from qcd.adapters import Step
    from qcd.features import Tracker
    from qcd import textops
    step = Step("edit", "Edit", "", {"command": "str_replace", "path": "src/m.py", "old_str": "x = 1\n", "new_str": "x = 2\nimport os\n"}, "", "ok", None, 0)
    st = json.load(open(tmp / "state.json", encoding="utf-8"))
    f1 = Tracker.from_dict(st).update(step)
    ns = {"json": json}
    exec(PRELINT, ns)
    orig = textops.ruff_findings
    ns["prelint"](step)
    f2 = Tracker.from_dict(st).update(step)
    textops.ruff_findings = orig
    print(f"parity f1 == f2: {f1 == f2} ({len(f1)} feature)")


def main(model_json, tmp):
    tmp = pathlib.Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    (tmp / "hook.py").write_text(HOOK.format(repo=str(REPO)).replace("#PRELINT#", PRELINT), encoding="utf-8")
    t = time.perf_counter()
    model = json.load(open(model_json, encoding="utf-8"))
    print(f"json.load model: {(time.perf_counter() - t) * 1000:.1f} ms")
    marshal.dump(model, open(tmp / "model.marshal", "wb"))
    marshal.dump(compact(model), open(tmp / "model.compact", "wb"))
    long_state(tmp / "state.json")
    new = sys.argv[3:] == ["new"]  # chỉ đo các dòng của phương án tối ưu
    forms = {"exec": lambda a: [sys.executable, "-I", str(tmp / "hook.py"), *a],
             "exec-S": lambda a: [sys.executable, "-I", "-S", str(tmp / "hook.py"), *a],
             "bash": lambda a: [GITBASH, "-c", " ".join(f'"{x}"' for x in [sys.executable.replace("\\", "/"), "-I", str(tmp / "hook.py").replace("\\", "/"), *a])]}
    if new:
        parity(tmp)
    print("form | kind | model | p50 ms | p95 ms")
    for form, cmd in forms.items():
        if form not in (("exec", "exec-S") if new else ("exec", "bash")):
            continue
        for kind in ("edit", "shell", "view"):
            for fmt, mp in ((("compact", str(tmp / "model.compact")), ("compact1", str(tmp / "model.compact"))) if new else
                            (("json", model_json), ("marshal", str(tmp / "model.marshal")), ("compact", str(tmp / "model.compact")))):
                xs = []
                for _ in range(100):
                    t = time.perf_counter()
                    subprocess.run(cmd([kind, str(tmp / "state.json"), mp, fmt]), check=True, capture_output=True)
                    xs.append((time.perf_counter() - t) * 1000)
                q = statistics.quantiles(xs, n=20)
                print(f"{form} | {kind} | {fmt} | {statistics.median(xs):.1f} | {q[18]:.1f}")


if __name__ == "__main__":
    main(*sys.argv[1:3])  # thêm đối số thứ ba `new` để chỉ đo phương án tối ưu
