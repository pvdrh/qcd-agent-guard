"""P0, chẩn đoán SAU khi có G3/G4 (không thuộc pre-registration, không đổi kết luận đạt/không đạt).

Hỏi: G4 thấp vì output thật sự thiếu dòng tổng kết, hay vì TEST_CMD đếm cả lệnh không chạy test?
G3 bỏ sót bao nhiêu thao tác sửa .py nằm trong script (python heredoc, perl -i, patch...)? Bao nhiêu
thao tác "tái dựng được" chỉ cho một đoạn (str_replace, >>, diff) chứ không cho toàn văn file?
Không đọc nhãn (solved, τ). Dùng đúng chuỗi step của probe.py.

Chạy từ gốc repo:
  python -I -X utf8 docs/2026-10-20-p0-probe/scripts/diag_g3g4.py D:/paper_ai_data/codetracebench results/p0-probe/<run>/runs.csv [n_mỗi_nhóm]
  python -I -X utf8 docs/2026-10-20-p0-probe/scripts/diag_g3g4.py --selfcheck
"""
import collections, csv, datetime, importlib.util, json, os, pathlib, platform, random, re, sys

spec = importlib.util.spec_from_file_location("probe", os.path.join(os.path.dirname(os.path.abspath(__file__)), "probe.py"))
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)

EXIT = re.compile(r"<returncode>\s*-?\d+\s*</returncode>|exit code:?\s*-?\d+|exit_code", re.I)
RUN = re.compile(r"(^|[;&|(\"'`]\s*)(timeout\s+\d+\s+)?(\w+=\S*\s+)*((uv|poetry|pipenv)\s+run\s+)?(\S*/)?"
                 r"((python3?\s+-m\s+)?(pytest|py\.test|unittest|tox|nox)|(go|cargo|dotnet)\s+test|(npm|yarn|pnpm)\s+(run\s+)?test"
                 r"|make\s+(check|test)|jest|mocha|vitest|rspec|phpunit|ctest|mvn|\./gradlew|gradle)\b|python3?(\.\d+)?\s+-m\s+(pytest|unittest)\b", re.M)
# Dòng tổng kết rộng hơn TEST_SUM (vd. pytest "1 warning, 1 error in 0.51s", "2 xfailed in"): đo khoảng hụt của regex đã đăng ký
SUM_BROAD = re.compile(P.TEST_SUM.pattern + r"|\b\d+ (passed|failed|errors?|skipped|xfailed|xpassed|deselected|warnings?)\b[^\n]*\bin [\d.]+s"
                       r"|\bno tests ran\b|^(OK|FAILED \()", re.M)
HIDDEN = {  # sửa .py mà bash_edits không thấy (tìm trên lệnh gốc, kể cả thân heredoc)
    "python_script_write": re.compile(r"\bpython3?\b[^\n]*(<<|\s-c\s)[\s\S]*\.py[\s\S]*(open\([^)]*['\"][wa]\+?['\"]|write_text\()"),
    "perl_inplace": re.compile(r"\bperl\b[^\n]*\s-p?i[^\n]*\.py\b"),
    "patch_apply": re.compile(r"\b(patch\b[^\n]*<|git\s+apply\b)"),
    "cp_mv_to_py": re.compile(r"\b(cp|mv)\s+[^\n;&|]*\.py\b"),
}


def strip_heredoc(cmd):
    out, marker = [], None
    for line in cmd.split("\n"):
        if marker:
            marker = None if line.strip() == marker else marker
            continue
        out.append(line)
        m = P.HEREDOC_OPEN.search(line)
        marker = m.group(1) if m else None
    return "\n".join(out)


def test_kind(cmd):
    c = strip_heredoc(cmd)
    m = P.TEST_CMD.search(c)
    if not m:
        return "keyword_only_in_heredoc"  # vd. ghi file test có 'import unittest'
    if re.search(r"\b(pip3?|apt(-get)?|conda|npm|yarn|pnpm|uv)\s+(install|add|i)\b", c):
        return "install"
    if m.group(0).startswith("python"):
        return "ad_hoc_script"  # python <...test...>.py
    if re.search(r"--version|--help|--collect-only", c) or not RUN.search(c):
        return "inspect"  # vd. cat pytest.ini, grep -r unittest
    return "framework"


def bash_kinds(cmd):
    """Loại của từng thao tác ghi .py mà bash_edits đếm, cùng cách duyệt dòng."""
    out, marker = [], None
    for line in cmd.split("\n"):
        if marker:
            marker = None if line.strip() == marker else marker
            continue
        m = P.HEREDOC_OPEN.search(line)
        if m and re.search(r"\b(cat|tee)\b", line):
            out += ["append" if ">>" in x or "-a" in x else "full" for x, _ in re.findall(r"(>{1,2}\s*|\btee\s+(?:-a\s+)?)" + P.PYPATH, line)]
        elif re.search(r"\b(echo|printf)\b", line):
            out += ["append" if x == ">>" else "full" for x, _ in re.findall(r"(>{1,2})\s*" + P.PYPATH, line)]
        elif re.search(r"\bsed\b[^\n]*\s-i", line):
            out += ["sed"] * len(re.findall(P.PYPATH, line))
        elif re.search(r"\b(vim?|nano|emacs)\s+" + P.PYPATH, line):
            out += ["editor"] * len(re.findall(r"\b(?:vim?|nano|emacs)\s+" + P.PYPATH, line))
        elif re.match(r"\+\+\+ [ab]/\S+\.py", line):
            out.append("diff")
        out += ["python_open"] * len(re.findall(r"open\(\s*['\"]([^'\"]+\.py)['\"]\s*,\s*['\"][wa]", line))
        marker = m.group(1) if m else None
    return out


def tool_kind(s):
    m = re.search(r"str_replace_editor\s+(create|str_replace|insert)\b|\"command\":\s*\"(create|str_replace|insert)\"", s["cmd"] + "\n" + s["act"])
    k = m and (m.group(1) or m.group(2))
    return "full" if k == "create" else "fragment" if k else "llm_edit"  # OpenHands TB: sửa theo 'content' + khoảng dòng


def oh_exit_codes(files):
    """exit code của từng step OpenHands-TB, cùng bộ lọc với steps_openhands_events; -1/None = không có."""
    ev = {}
    for n in files:
        m = re.search(r"/events/(\d+)\.json$", n)
        if m and isinstance(P.loads(files[n]), dict):
            ev[int(m.group(1))] = P.loads(files[n])
    obs = {e.get("cause"): e for e in ev.values() if e.get("observation")}
    out = []
    for i in sorted(ev):
        e, kind = ev[i], ev[i].get("action")
        if e.get("source") != "agent" or kind in (None, "", "system", "message"):
            continue
        x = (obs.get(e.get("id")) or {}).get("extras") or {}
        out.append(x.get("exit_code", (x.get("metadata") or {}).get("exit_code")))
    return out


def selfcheck():
    assert strip_heredoc("cat > t.py << 'EOF'\nimport unittest\nEOF\nls") == "cat > t.py << 'EOF'\nls"
    assert test_kind("cat > t.py << 'EOF'\nimport unittest\nEOF") == "keyword_only_in_heredoc"
    assert test_kind("pip install pytest") == "install" and test_kind("cat pytest.ini") == "inspect"
    assert test_kind("pytest --version") == "inspect" and test_kind("python3 test_fix.py | head") == "ad_hoc_script"
    for c in ["cd /app && python -m pytest -q", "grep -n foo x.py; pytest tests/", "PYTHONPATH=. pytest -x 2>&1 | tail -5",
              "python -m unittest tests.test_a 2>&1 | tail -20", "bash -c 'pytest -q'", "cd /app && /usr/bin/python3 -m pytest tests/ -v",
              "./node_modules/.bin/jest --watchAll=false"]:
        assert test_kind(c) == "framework", c
    assert test_kind("cat /x/pytest.ini") == "inspect" and test_kind("ls -la /workspace/pytest-dev__pytest__5.4") == "inspect"
    assert SUM_BROAD.search("===== 1 warning, 1 error in 0.51s =====") and not P.TEST_SUM.search("===== 1 warning, 1 error in 0.51s =====")
    assert not SUM_BROAD.search("All tests passed!")
    assert bash_kinds("cat > a.py << 'EOF'\nx\nEOF\ncat >> b.py <<EOF\ny\nEOF\nsed -i 's/x/y/' c.py\necho 'x' >> d.py\n+++ b/e.py") == ["full", "append", "sed", "append", "diff"]
    for cmd in ["cat > a.py << 'EOF'\nprint(1) > b.py\nEOF\nsed -i 's/x/y/' c.py\necho 'x=1' >> d.py\nvim e.py", "python -c \"open('g.py','w').write(s)\""]:
        assert len(bash_kinds(cmd)) == len(P.bash_edits(cmd)), cmd
    assert [k for k, r in HIDDEN.items() if r.search("python3 - <<'EOF'\ns=open('a.py').read()\nopen('a.py','w').write(s)\nEOF")] == ["python_script_write"]
    assert not any(r.search("python3 - <<'EOF'\nprint(open('a.py').read())\nEOF") for r in HIDDEN.values())
    assert HIDDEN["perl_inplace"].search("perl -pi -e 's/a/b/' x.py") and HIDDEN["patch_apply"].search("git apply fix.diff")
    s = {"cmd": "", "act": 'x\n{"path": "/a.py", "command": "create", "file_text": "x"}'}
    assert tool_kind(s) == "full" and tool_kind({"cmd": "str_replace_editor str_replace /a.py --old_str x", "act": ""}) == "fragment"
    print("selfcheck ok")


def main(root, runs_csv, n_per_group):
    import pyarrow.parquet as pq
    man = pq.read_table(os.path.join(root, "bench_manifest.full.parquet")).to_pandas().set_index("traj_id")
    groups = collections.defaultdict(list)
    for x in csv.DictReader(open(runs_csv, encoding="utf-8")):
        if x["a1"] == "aligned":
            groups[(x["agent"], x["bench"])].append(x["traj_id"])
    rnd = random.Random(0)
    sample = {g: sorted(rnd.sample(sorted(v), min(n_per_group, len(v)))) for g, v in sorted(groups.items())}

    cache, read = {}, P.read_artifact

    def read_cached(path):  # giữ file của run vừa đọc để lấy exit code OpenHands-TB, không giải nén lần 2
        cache["f"] = read(path)
        return cache["f"]
    P.read_artifact = read_cached

    C = collections.defaultdict(collections.Counter)
    examples = collections.defaultdict(list)
    for (agent, bench), ids in sample.items():
        g = f"{agent}/{bench}"
        for tid in ids:
            steps, a1 = P.parse_run(man.loc[tid], root)
            assert a1 == "aligned", tid
            ec = oh_exit_codes(cache["f"]) if agent == "OpenHands" and bench == "TB" else None
            assert ec is None or len(ec) == len(steps), tid
            C[g]["runs"] += 1
            C[g]["steps"] += len(steps)
            for k, s in enumerate(steps):
                has_exit = ec[k] not in (None, -1) if ec is not None else bool(EXIT.search(s["obs"]))
                if s["cmd"].strip() and not s["cmd"].lstrip().startswith("str_replace_editor"):
                    C[g]["cmd_steps"] += 1
                    C[g]["cmd_steps:exit"] += has_exit
                if s["test"]:
                    t = test_kind(s["cmd"])
                    later = any(P.TEST_SUM.search(x["obs"]) for x in steps[k:k + 4])
                    broad = bool(SUM_BROAD.search(s["obs"]))
                    for key in (f"test:{t}", "test:all"):
                        C[g][key] += 1
                        C[g][key + ":summary"] += s["summary"]
                        C[g][key + ":summary_broad"] += broad
                        C[g][key + ":summary_within_next3"] += later
                        C[g][key + ":summary_broad_or_exit"] += broad or has_exit
                        C[g][key + ":exit"] += has_exit
                        C[g][key + ":obs_empty"] += not s["obs"].strip()
                    if not s["summary"] and len(examples[(g, t)]) < 4:
                        examples[(g, t)].append((s["cmd"][:200], s["obs"][-200:]))
                tool = not s["cmd"].strip() or s["cmd"].lstrip().startswith("str_replace_editor")
                kinds = [tool_kind(s)] * len(s["edits"]) if tool else bash_kinds(s["cmd"])
                if len(kinds) != len(s["edits"]):
                    C[g]["edits:kind_mismatch_steps"] += 1
                    continue
                for kd in kinds:
                    C[g]["edit:" + kd] += 1
                C[g]["edits"] += len(kinds)
                C[g]["steps_with_edit"] += bool(kinds)
                for h, rx in HIDDEN.items():
                    if not s["edits"] and s["cmd"] and rx.search(s["cmd"]):
                        C[g]["hidden_steps:" + h] += 1
                        if len(examples[(g, h)]) < 3:
                            examples[(g, h)].append((s["cmd"][:300], ""))
            print(g, C[g]["runs"], file=sys.stderr)

    rows = [{"group": g, "key": k, "count": v} for g in sorted(C) for k, v in sorted(C[g].items())]
    out = pathlib.Path("results", "p0-diag", datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + "_seed0")
    out.mkdir(parents=True)
    with open(out / "table.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["group", "key", "count"])
        w.writeheader()
        w.writerows(rows)
    params = {"runs_csv": runs_csv, "n_per_group": n_per_group, "sample_seed": 0, "population": "aligned runs (mọi step_count)",
              "post_hoc": True, "uses_labels": False, "sample_sizes": {f"{a}/{b}": len(v) for (a, b), v in sample.items()}}
    (out / "params.json").write_text(json.dumps(params, indent=2, ensure_ascii=False), encoding="utf-8")
    import pyarrow
    (out / "env.txt").write_text(f"{platform.platform()}\npython={sys.version}\npyarrow={pyarrow.__version__}\n", encoding="utf-8")
    with open(out / "examples.txt", "w", encoding="utf-8") as fh:
        for (g, t), xs in sorted(examples.items()):
            for c, o in xs:
                fh.write(f"## {g} | {t}\nCMD: {c!r}\nOBS_TAIL: {o!r}\n\n")
    print(out)


if __name__ == "__main__":
    if "--selfcheck" in sys.argv:
        selfcheck()
        sys.exit()
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 10**9)
