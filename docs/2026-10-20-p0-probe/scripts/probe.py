"""P0: kiểm A1 và đếm G1–G4 trên CodeTraceBench (spike, dùng xong bỏ).

CHỈ CHẠY SAU KHI pre-registration Phần A đã commit (plan v2, DoD-1).
Chạy từ gốc repo:
  python -I -X utf8 docs/2026-10-20-p0-probe/scripts/probe.py D:/paper_ai_data/codetracebench
  python -I -X utf8 docs/2026-10-20-p0-probe/scripts/probe.py --selfcheck
Ghi results/p0-probe/YYYYMMDD-HHMMSS_seed0/ gồm params.json, table.csv, runs.csv, env.txt.
"""
import csv, datetime, json, os, pathlib, platform, re, sys, tarfile
from collections import defaultdict

PYPATH = r"""['"]?([\w./~-]+\.py)['"]?"""
HEREDOC_OPEN = re.compile(r"<<-?\s*['\"]?(\w+)['\"]?")
TEST_CMD = re.compile(
    r"\b(pytest|py\.test|unittest|tox|nox|jest|mocha|vitest|rspec|phpunit|ctest)\b|\b(npm|yarn|pnpm)\s+(run\s+)?test\b"
    r"|\bgo\s+test\b|\bcargo\s+test\b|\bmvn\b[^\n]*\btest\b|\bgradlew?\b[^\n]*\btest\b|\bmake\s+(check|test)\b"
    r"|\bpython3?\s+\S*test\S*\.py\b|\bdotnet\s+test\b")
TEST_SUM = re.compile(
    r"\b\d+ (passed|failed)\b[^\n]*\bin [\d.]+s|=+ (no tests ran|\d+ (passed|failed|errors?|skipped))|^Ran \d+ tests? in"
    r"|test result: (ok|FAILED)|^(ok|FAIL)\s+\S+\s+[\d.]+s|^PASS$|^Tests:\s+\d+|\d+ passing\b|Tests run: \d+, Failures: \d+", re.M)


def bash_edits(cmd):
    """Các thao tác ghi file .py trong lệnh shell: [(path, tái_dựng_được)]. Bỏ qua dòng nằm trong thân heredoc."""
    out, marker = [], None
    for line in cmd.split("\n"):
        if marker:
            marker = None if line.strip() == marker else marker
            continue
        m = HEREDOC_OPEN.search(line)
        if m and re.search(r"\b(cat|tee)\b", line):
            out += [(p, True) for p in re.findall(r"(?:>{1,2}\s*|\btee\s+(?:-a\s+)?)" + PYPATH, line)]
        elif re.search(r"\b(echo|printf)\b", line):
            out += [(p, True) for p in re.findall(r">{1,2}\s*" + PYPATH, line)]
        elif re.search(r"\bsed\b[^\n]*\s-i", line):
            out += [(p, False) for p in re.findall(PYPATH, line)]
        elif re.search(r"\b(vim?|nano|emacs)\s+" + PYPATH, line):
            out += [(p, False) for p in re.findall(r"\b(?:vim?|nano|emacs)\s+" + PYPATH, line)]
        elif re.match(r"\+\+\+ [ab]/\S+\.py", line):
            out.append((line.split()[1][2:], True))
        out += [(p, False) for p in re.findall(r"open\(\s*['\"]([^'\"]+\.py)['\"]\s*,\s*['\"][wa]", line)]
        marker = m.group(1) if m else None
    return out


def step(cmd, obs, edits, ref=None, shell=True, act=None):
    return {"cmd": cmd, "act": cmd if act is None else act, "obs": obs, "edits": [e for e in edits if e[0].endswith(".py")], "ref": ref,
            "test": bool(shell and TEST_CMD.search(cmd)), "summary": bool(TEST_SUM.search(obs))}


def text(c):
    return c if isinstance(c, str) else "\n".join(x.get("text", "") for x in (c or []) if isinstance(x, dict))


def steps_mini(files):
    name = next((n for n in files if n.endswith("traj.json")), None)
    if name is None:
        raise LookupError("không có file traj.json")  # vd. agent-logs/ rỗng, chỉ còn bản ghi terminal
    raw = files[name].decode("utf-8", "replace")
    msgs, lines = json.loads(raw)["messages"], raw.split("\n")
    starts = [i for i in range(1, len(lines)) if lines[i].strip() == '"role": "assistant",' and lines[i - 1].strip() == "{"]
    out = []  # như parser của CodeTracer (miniswe/parser.py): chỉ message assistant có khối ```bash
    for i, m in enumerate(msgs):
        if m.get("role") == "assistant" and "```bash" in text(m.get("content")):
            cmd = "\n".join(re.findall(r"```bash\n(.*?)```", text(m.get("content")), re.S))
            obs = text(msgs[i + 1].get("content")) if i + 1 < len(msgs) else ""
            out.append(step(cmd, obs, bash_edits(cmd), act=text(m.get("content"))))
    for k, s in enumerate(out):
        s["ref"] = starts[k] if k < len(starts) else None  # số dòng (1-based) của '{' mở message assistant thứ k
    return out


def steps_sweagent(files):
    out = []
    for e in json.loads(files[next(n for n in files if n.endswith(".traj"))])["trajectory"]:
        a = e.get("action") or ""
        m = re.match(r"\s*str_replace_editor\s+(create|str_replace|insert)\s+(\S+)", a)
        if m:
            out.append(step(a, str(e.get("observation") or ""), [(m.group(2), True)], shell=False))
        elif a.lstrip().startswith("str_replace_editor"):
            out.append(step(a, str(e.get("observation") or ""), [], shell=False))
        else:
            out.append(step(a, str(e.get("observation") or ""), bash_edits(a)))
    return out


def steps_terminus2(files):
    eps = defaultdict(dict)
    for n in files:
        m = re.search(r"agent-logs/episode-(\d+)/(response|prompt)\.txt$", n)
        if m:
            eps[int(m.group(1))][m.group(2)] = files[n].decode("utf-8", "replace")
    out = []  # 1 step = 1 phần tử của "commands"; output terminal (prompt kế tiếp) dùng chung cho các lệnh của episode
    for k in sorted(eps):
        try:
            j_ = json.loads(eps[k].get("response", ""))
            cmds, thought = [c.get("keystrokes", "") for c in j_.get("commands", [])], f"{j_.get('analysis', '')}\n{j_.get('plan', '')}"
        except (ValueError, AttributeError):
            cmds = []  # response không phải JSON theo định dạng commands → không có step
        for j, cmd in enumerate(cmds):
            out.append(step(cmd, eps.get(k + 1, {}).get("prompt", ""), bash_edits(cmd), ref=(k, j), act=f"{thought}\n{cmd}"))
    return out


def loads(b):
    try:
        return json.loads(b)
    except ValueError:
        return None


def steps_openhands_events(files, only_run):
    ev = {}
    for n in files:
        m = re.search(r"/events/(\d+)\.json$", n)
        if m and isinstance(loads(files[n]), dict):  # bỏ file event rỗng/hỏng
            ev[int(m.group(1))] = loads(files[n])
    obs = {e.get("cause"): e for e in ev.values() if e.get("observation")}
    out = []
    for i in sorted(ev):
        e, kind = ev[i], ev[i].get("action")
        if e.get("source") != "agent" or kind in (None, "", "system", "message") or (only_run and kind != "run"):
            continue
        a, o = e.get("args") or {}, text(obs.get(e.get("id"), {}).get("content", ""))
        act = f"{e.get('message', '')}\n{json.dumps(a, ensure_ascii=False)}"
        if kind == "run":
            out.append(step(a.get("command", ""), o, bash_edits(a.get("command", "")), ref=i, act=act))
        elif kind == "edit":
            out.append(step("", o, [(a.get("path", ""), bool(a.get("file_text") or a.get("new_str") or a.get("content")))], ref=i, shell=False, act=act))
        elif kind == "run_ipython":
            out.append(step(a.get("code", ""), o, bash_edits(a.get("code", "")), ref=i, shell=False, act=act))
        else:
            out.append(step("", o, [], ref=i, shell=False, act=act))
    return out


def steps_openhands_llm(files):
    logs = [n for n in files if re.search(r"-\d{9,}\.\d+\.json$", n)]  # log mỗi lần gọi LLM: <model>-<unix_ts>.json
    last = json.loads(files[max(logs, key=lambda n: float(re.search(r"-(\d{9,}\.\d+)\.json$", n).group(1)))])
    msgs = last["messages"] + [last["response"]["choices"][0]["message"]]
    results = {m.get("tool_call_id"): text(m.get("content")) for m in msgs if m.get("role") == "tool"}
    out = []
    for m in msgs:
        for tc in m.get("tool_calls") or []:
            name, args = tc["function"]["name"], tc["function"].get("arguments") or "{}"
            try:
                a = json.loads(args)
            except ValueError:
                a = {}
            o = results.get(tc.get("id"), "")
            act = f"{text(m.get('content'))}\n{name}({args})"
            if name == "execute_bash":
                out.append(step(a.get("command", ""), o, bash_edits(a.get("command", "")), act=act))
            elif name == "str_replace_editor":
                ok = a.get("command") in ("create", "str_replace", "insert")
                out.append(step("", o, [(a.get("path", ""), bool(a.get("file_text") or a.get("new_str")))] if ok else [], shell=False, act=act))
            elif name == "execute_ipython_cell":
                out.append(step(a.get("code", ""), o, bash_edits(a.get("code", "")), shell=False, act=act))
            else:
                out.append(step("", o, [], shell=False, act=act))
            out[-1]["tool"] = name
    return out


def read_artifact(path):
    import pyarrow as pa
    keep = re.compile(r"(traj\.json|\.traj|/events/\d+\.json|episode-\d+/(response|prompt)\.txt|-\d{9,}\.\d+\.json)$")
    with pa.CompressedInputStream(pa.OSFile(str(path)), "zstd") as s, tarfile.open(fileobj=s, mode="r|") as tf:
        return {m.name: tf.extractfile(m).read() for m in tf if m.isfile() and keep.search(m.name)}


def selfcheck():
    e = bash_edits("cat > a.py << 'EOF'\nprint(1) > b.py\nEOF\nsed -i 's/x/y/' c.py\necho 'x=1' >> d.py\nvim e.py")
    assert e == [("a.py", True), ("c.py", False), ("d.py", True), ("e.py", False)], e
    assert bash_edits("python - <<'EOF'\nopen('f.py','w').write(s)\nEOF") == [], "thân heredoc phải bị bỏ qua"
    assert bash_edits("python -c \"open('g.py','w').write(s)\"") == [("g.py", False)]
    assert TEST_CMD.search("cd /app && python -m pytest -q tests/") and not TEST_CMD.search("pip install requests")
    for ok in ["==== 3 passed, 1 failed in 0.52s ====", "Ran 12 tests in 0.004s", "test result: ok. 4 passed", "2 passed in 0.10s"]:
        assert TEST_SUM.search(ok), ok
    assert not TEST_SUM.search("collecting ... \nKeyboardInterrupt")
    print("selfcheck ok")


MIN_STEPS, A1_MIN = 5, 0.70  # ngưỡng đã đăng ký trước ở Phần A


def parse_run(r, root):
    """(steps, trạng thái A1): aligned | count_mismatch | parse_error | no_artifact."""
    path = os.path.join(root, str(r.artifact_path))
    if str(r.artifact_path) in ("None", "nan", "") or not os.path.exists(path):
        return None, "no_artifact"
    try:
        files = read_artifact(path)
        if r.agent == "mini-SWE-agent":
            steps = steps_mini(files)
        elif r.agent == "SWE-agent":
            steps = steps_sweagent(files)
        elif r.agent == "Terminus2":
            steps = steps_terminus2(files)
        elif str(r.source_relpath).startswith("swe_raw"):
            steps = [s for s in steps_openhands_llm(files) if s.get("tool") != "finish"]
        else:
            steps = steps_openhands_events(files, only_run=False)
    except Exception:  # dữ liệu ngoài, không tin cậy: mọi lỗi đọc/parse đều tính là parse_error
        return None, "parse_error"
    return steps, "aligned" if len(steps) == r.step_count else "count_mismatch"


def main(root):
    import pyarrow.parquet as pq
    full = pq.read_table(os.path.join(root, "bench_manifest.full.parquet")).to_pandas()
    ver = set(pq.read_table(os.path.join(root, "bench_manifest.verified.parquet")).column("traj_id").to_pylist())
    runs = []
    for i, (_, r) in enumerate(full.iterrows()):
        inc = sorted(int(k) for s in r.incorrect_stages for k in s["incorrect_step_ids"])
        steps, a1 = parse_run(r, root)
        py = [e for s in steps or [] for e in s["edits"]]
        tests = [s for s in steps or [] if s["test"]]
        runs.append({"traj_id": r.traj_id, "agent": r.agent, "bench": "SWE" if str(r.source_relpath).startswith("swe_raw") else "TB",
                     "model": r.model, "task_name": r.task_name, "verified": r.traj_id in ver, "solved": bool(r.solved),
                     "step_count": int(r.step_count), "tau": inc[0] if inc else None, "a1": a1,
                     "n_rec": None if steps is None else len(steps), "py_edits": len(py), "py_edits_recon": sum(ok for _, ok in py),
                     "test_steps": len(tests), "test_steps_summary": sum(s["summary"] for s in tests)})
        if i % 500 == 0:
            print(f"{i}/{len(full)}", file=sys.stderr)

    rows = []
    def add(metric, scope, num, den, thr=None):
        val = num / den if den else None
        rows.append({"metric": metric, "scope": scope, "num": num, "den": den, "value": None if val is None else round(val, 4),
                     "threshold": thr, "pass": None if thr is None or val is None else val >= thr})

    long_ = [x for x in runs if x["step_count"] >= MIN_STEPS]
    for label, pop in [("manifest", long_), ("aligned", [x for x in long_ if x["a1"] == "aligned"])]:
        S = [x for x in pop if x["solved"]]
        add(f"G1 solved ({label})", "all", len(S), 1, 300)
        add(f"G1 failed_with_tau ({label})", "all", sum(1 for x in pop if not x["solved"] and x["tau"]), 1, 300)
        add(f"failed_without_tau ({label})", "all", sum(1 for x in pop if not x["solved"] and not x["tau"]), 1)
        add(f"solved_with_incorrect ({label})", "all", sum(1 for x in S if x["tau"]), 1)
        add(f"tau==1 among failed_with_tau ({label})", "all", sum(1 for x in pop if not x["solved"] and x["tau"] == 1), 1)
        add(f"tau>step_count ({label})", "all", sum(1 for x in pop if x["tau"] and x["tau"] > x["step_count"]), 1)
    agents = sorted({x["agent"] for x in runs})
    n_a1 = 0
    for a in agents:
        pop = [x for x in runs if x["agent"] == a]
        aligned = sum(x["a1"] == "aligned" for x in pop)
        add("A1 aligned", a, aligned, len(pop), A1_MIN)
        n_a1 += bool(pop) and aligned / len(pop) >= A1_MIN
        for st in ("no_artifact", "parse_error", "count_mismatch"):
            add(f"A1 {st}", a, sum(x["a1"] == st for x in pop), len(pop))
        for sv in (True, False):  # thiên lệch chọn mẫu: tỷ lệ aligned có khác nhau giữa solved và failed không
            ps = [x for x in pop if x["solved"] == sv]
            add(f"A1 aligned | solved={sv}", a, sum(x["a1"] == "aligned" for x in ps), len(ps))
        for b in ("SWE", "TB"):
            pb = [x for x in pop if x["bench"] == b]
            if pb:
                add("A1 aligned", f"{a}/{b}", sum(x["a1"] == "aligned" for x in pb), len(pb))
    al = [x for x in runs if x["a1"] == "aligned"]
    for b in ("SWE", "TB", "all"):
        pb = [x for x in al if b == "all" or x["bench"] == b]
        add("G2 runs_with_py_edit", b, sum(x["py_edits"] > 0 for x in pb), len(pb), 0.30)
    for a in agents + ["all"]:
        pa_ = [x for x in al if a == "all" or x["agent"] == a]
        add("G3 py_edits_reconstructable", a, sum(x["py_edits_recon"] for x in pa_), sum(x["py_edits"] for x in pa_), 0.90)
        add("G4 test_steps_with_summary", a, sum(x["test_steps_summary"] for x in pa_), sum(x["test_steps"] for x in pa_), 0.80)
    g1 = all(r_["pass"] for r_ in rows if r_["metric"].startswith("G1") and "(manifest)" in r_["metric"])
    add("GO/NO-GO: G1(manifest) and A1>=0.70 for >=2 agents", "all", int(g1 and n_a1 >= 2), 1, 1)

    out = pathlib.Path("results", "p0-probe", datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "_seed0")
    out.mkdir(parents=True)
    for name, data in (("runs.csv", runs), ("table.csv", rows)):
        with open(out / name, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(data[0]))
            w.writeheader()
            w.writerows(data)
    params = {"dataset": "NJU-LINK/CodeTraceBench", "revision": "aa213b84ffb6690fc37ca15766d6ca174ec36d4d", "split": "full",
              "min_steps": MIN_STEPS, "a1_min_aligned_fraction": A1_MIN, "sample_fraction": 1.0,
              "prereg": "docs/2026-10-20-p0-probe/preregistration-part-a.md"}
    (out / "params.json").write_text(json.dumps(params, indent=2), encoding="utf-8")
    import pyarrow
    (out / "env.txt").write_text(f"{platform.platform()}\npython={sys.version}\npyarrow={pyarrow.__version__}\n", encoding="utf-8")
    print(out)
    for r_ in rows:
        print(r_)


if __name__ == "__main__":
    if "--selfcheck" in sys.argv:
        selfcheck()
        sys.exit()
    main(sys.argv[1])
