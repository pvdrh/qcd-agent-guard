"""Hàm thuần trên văn bản của step, dùng chung cho bộ tính feature offline và plugin (chỉ thư viện chuẩn).

Định nghĩa theo docs/2026-10-21-p2-design/design.md §2.1–2.2.
"""
import hashlib
import json
import os
import re
import subprocess
import textwrap
from collections import namedtuple

Op = namedtuple("Op", "path old new mode")  # mode: whole | fragment | unknown | undo | delete
SCREEN_MARKER = "Current Terminal Screen"  # Terminus2: observation là ảnh chụp toàn màn hình
TAIL = 10_000  # regex chỉ chạy trên 10.000 ký tự cuối của observation

EXEC_ERR = re.compile(r"Traceback \(most recent call last\)|^\s*[A-Za-z_][\w.]*(?:Error|Exception):|command not found"
                      r"|No such file or directory|Permission denied|^(?:[Ff]atal|[Ee]rror|ERROR):\s|Segmentation fault", re.M)
EDITOR_ERR = re.compile(r"^\s*ERROR:|No replacement was performed|did not appear verbatim|does not exist"
                        r"|Your proposed edit has introduced new syntax error", re.M)
HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1")
REDIRECT = re.compile(r"(>>?)\s*([^\s;&|<>]+)")
TEE = re.compile(r"\btee\s+(-a\s+)?([^\s;&|<>]+)")
PY_WRITE = re.compile(r"""open\(\s*['"]([^'"]+)['"]\s*,\s*['"][wa]b?\+?['"]|Path\(\s*['"]([^'"]+)['"]\s*\)\.write_(?:text|bytes)\(""")
PREFIX = re.compile(r"^\s*(?:cd\s+\S+\s*(?:&&|;)\s*|sudo\s+|timeout\s+\S+\s+|\w+=\S*\s+)+")
TEST_PATH = re.compile(r"(^|/)(tests?|testing)/|(^|/)test_[^/]*\.py$|_test\.py$|(^|/)conftest\.py$")
IDENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]{2,}")
STOPWORDS = frozenset("""
the and for are but not you all any can had her was one our out has have him his how its may new now old see two way who
did get got let put say she too use used using with this that from they will would there their what about which when make
like time just know take into your some could them than then look only come over think also back after work first well
even want because these give most should must been being were does done each other such here more very where while both
same need needs sure check file files line lines code run runs running test tests testing name value values data error
errors output input result results true false none null self def class return import elif else try except finally pass
raise lambda yield print len str int dict list set range assert async await global cat echo grep sed awk find head tail
less more sudo bash python python3 pip install mkdir chmod touch export source which sort uniq xargs git diff status log
apply tmp usr bin home dev root app src lib testbed workspace repo exit help note let's now okay please into using via
""".split())


def _args(step):
    return step.args if isinstance(step.args, dict) else {}


def _shell_segment_ops(seg):
    seg = re.sub(r"^\s*(?:sudo\s+|\w+=\S*\s+)*", "", seg)
    words = seg.split()
    if not words:
        return []
    w0 = words[0]
    if w0 in ("sed", "perl") and re.search(r"\s-\w*i", seg):
        return [Op(words[-1], None, None, "unknown")]
    if w0 in ("echo", "printf") and (m := REDIRECT.findall(seg)):
        return [Op(m[-1][1], None, None, "unknown")]
    if w0 in ("cp", "mv") and len(words) > 2:
        return [Op(words[-1], None, None, "unknown")]
    if w0 == "patch" or (w0 == "git" and len(words) > 1 and words[1] == "apply"):
        return [Op("", None, None, "unknown")]
    if w0 == "rm":
        return [Op(w, None, None, "delete") for w in words[1:] if not w.startswith("-")]
    return [Op(a or b, None, None, "unknown") for a, b in PY_WRITE.findall(seg)]


def _shell_ops(cmd):
    lines, ops, i = (cmd or "").replace("\r\n", "\n").split("\n"), [], 0
    while i < len(lines):
        line, m = lines[i], HEREDOC.search(lines[i])
        i += 1
        if not m:
            for seg in re.split(r"&&|\|\||;|\|", line):
                ops += _shell_segment_ops(seg)
            continue
        body = []
        while i < len(lines) and lines[i].strip() != m.group(2):  # heredoc thiếu dòng kết thúc → lấy tới hết lệnh
            body.append(lines[i])
            i += 1
        i += 1
        text = "\n".join(body)
        for seg in re.split(r"&&|\|\||;|\|", line):  # các lệnh khác nối trên dòng mở heredoc, vd. rm … && cat <<EOF > f
            hm = HEREDOC.search(seg)
            if not hm:
                ops += _shell_segment_ops(seg)
                continue
            head, tee = seg[:hm.start()], TEE.search(seg)
            red = REDIRECT.search(seg[hm.end():]) or REDIRECT.search(head)
            if re.search(r"\bcat\b", seg) and red:
                ops.append(Op(red.group(2), None, text, "fragment" if red.group(1) == ">>" else "whole"))
            elif tee:
                ops.append(Op(tee.group(2), None, text, "fragment" if tee.group(1) else "whole"))
            elif re.search(r"\bpython3?\b", head):
                ops += [Op(a or b, None, None, "unknown") for a, b in PY_WRITE.findall(text)]
    return ops


def edit_ops(step):
    """Các thao tác sửa file của một step (design.md §2.2); phần không biết để None."""
    if step.kind == "edit":
        a = _args(step)
        cmd, path = a.get("command", ""), a.get("path") or ""
        if cmd == "create":
            return [Op(path, None, a.get("file_text") or "", "whole")]
        if cmd == "str_replace":
            return [Op(path, a.get("old_str"), a.get("new_str"), "fragment")]
        if cmd in ("insert", "edit"):
            return [Op(path, None, a.get("new_str"), "fragment")]
        if cmd == "undo_edit":
            return [Op(path, None, None, "undo")]
        return [Op(path, None, None, "unknown")]
    if step.kind in ("shell", "python", "input"):
        return _shell_ops(step.command)
    return []


def exec_error(text):
    return bool(EXEC_ERR.search(text or ""))


def editor_error(text):
    return bool(EDITOR_ERR.search(text or ""))


def error_signature(text):
    """Dòng cuối cùng khớp mẫu lỗi (với traceback là dòng exception), chữ số → 0, ≤ 200 ký tự."""
    hits = [l.strip() for l in (text or "").split("\n") if EXEC_ERR.search(l) or EDITOR_ERR.search(l)]
    return re.sub(r"\d+", "0", hits[-1])[:200] if hits else None


def state_head(step):
    """Trạng thái trừu tượng: kind + chương trình chạy (shell/python/input) hoặc basename của path (edit/view)."""
    if step.kind in ("shell", "python", "input"):
        m = re.match(r"[^\s;&|()]+", PREFIX.sub("", (step.command or "").strip()))
        return f"{step.kind}:{os.path.basename(m.group(0)) if m else ''}"
    if step.kind in ("edit", "view"):
        path = _args(step).get("path") or ""
        if not path and len(words := (step.command or "").split()) > 1:  # SWE-agent: open a.py, search_dir foo
            path = words[1]
        return f"{step.kind}:{os.path.basename(str(path).rstrip('/'))}"
    return f"{step.kind}:"


def action_key(step):
    """Khóa action: kind + lệnh chuẩn hóa khoảng trắng + args (JSON sắp key); không gồm message."""
    s = "\x1f".join([step.kind, " ".join((step.command or "").split()), json.dumps(_args(step), sort_keys=True, ensure_ascii=False, default=str)])
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]


def is_test_path(path):
    return bool(TEST_PATH.search((path or "").replace("\\", "/")))


def scan_text(obs, prev_obs=""):
    """Phần observation để chạy regex: 10.000 ký tự cuối; ảnh chụp toàn màn hình chỉ giữ các dòng chưa có ở observation trước."""
    obs = (obs or "").replace("\r\n", "\n")
    if SCREEN_MARKER in obs and prev_obs:
        seen = set(prev_obs.replace("\r\n", "\n").split("\n"))
        obs = "\n".join(l for l in obs.split("\n") if l not in seen)
    return obs[-TAIL:]


def tokens(text):
    return {w for w in (t.lower() for t in IDENT.findall(text or "")) if w not in STOPWORDS}


TEST_CMD = re.compile(  # docs/2026-10-20-p0-probe/scripts/probe.py
    r"\b(pytest|py\.test|unittest|tox|nox|jest|mocha|vitest|rspec|phpunit|ctest)\b|\b(npm|yarn|pnpm)\s+(run\s+)?test\b"
    r"|\bgo\s+test\b|\bcargo\s+test\b|\bmvn\b[^\n]*\btest\b|\bgradlew?\b[^\n]*\btest\b|\bmake\s+(check|test)\b"
    r"|\bpython3?\s+\S*test\S*\.py\b|\bdotnet\s+test\b")
RUN = re.compile(  # docs/2026-10-20-p0-probe/scripts/diag_g3g4.py: lệnh thật sự chạy framework test
    r"(^|[;&|(\"'`]\s*)(timeout\s+\d+\s+)?(\w+=\S*\s+)*((uv|poetry|pipenv)\s+run\s+)?(\S*/)?"
    r"((python3?\s+-m\s+)?(pytest|py\.test|unittest|tox|nox)|(go|cargo|dotnet)\s+test|(npm|yarn|pnpm)\s+(run\s+)?test"
    r"|make\s+(check|test)|jest|mocha|vitest|rspec|phpunit|ctest|mvn|\./gradlew|gradle)\b|python3?(\.\d+)?\s+-m\s+(pytest|unittest)\b", re.M)
INSTALL = re.compile(r"\b(pip3?|apt(-get)?|conda|npm|yarn|pnpm|uv)\s+(install|add|i)\b")
PYTEST_SUM = re.compile(r"^.*\b\d+ (?:passed|failed|errors?|skipped|xfailed|xpassed|deselected|warnings?)\b.*\bin [\d.]+s\b.*$", re.M)


def _strip_heredoc(cmd):
    out, marker = [], None
    for line in (cmd or "").replace("\r\n", "\n").split("\n"):
        if marker:
            marker = None if line.strip() == marker else marker
            continue
        out.append(line)
        m = HEREDOC.search(line)
        marker = m.group(2) if m else None
    return "\n".join(out)


def test_kind(command):
    """"framework" | "adhoc" | None — phân loại như chẩn đoán P0 §4.1 (cài gói, chỉ xem, từ khóa trong heredoc → None)."""
    c = _strip_heredoc(command)
    m = TEST_CMD.search(c)
    if not m or INSTALL.search(c):
        return None
    if m.group(0).startswith("python"):
        return "adhoc"
    return None if re.search(r"--version|--help|--collect-only", c) or not RUN.search(c) else "framework"


def test_summary(text):
    """(số passed, số failed + error) từ dòng tổng kết test cuối cùng; None nếu không có dòng tổng kết."""
    n = lambda pat, s: sum(int(x) for x in re.findall(pat, s))
    if hits := PYTEST_SUM.findall(text or ""):
        s = hits[-1]
        return n(r"(\d+) passed", s), n(r"(\d+) failed", s) + n(r"(\d+) errors?\b", s)
    if m := list(re.finditer(r"^Ran (\d+) tests? in", text or "", re.M)):
        f = re.search(r"^FAILED \(([^)]*)\)", text[m[-1].end():], re.M)
        bad = n(r"(?:failures|errors)=(\d+)", f.group(1)) if f else 0
        return max(0, int(m[-1].group(1)) - bad), bad  # lỗi setUpModule/import: errors không nằm trong số Ran
    if m := re.findall(r"Tests:\s+(?:(\d+) failed, )?(?:\d+ skipped, )?(?:(\d+) passed, )?\d+ total", text or ""):
        return int(m[-1][1] or 0), int(m[-1][0] or 0)
    if m := re.findall(r"test result: (?:ok|FAILED)\. (\d+) passed; (\d+) failed", text or ""):
        return int(m[-1][0]), int(m[-1][1])
    if m := re.findall(r"Tests run: (\d+), Failures: (\d+), Errors: (\d+)", text or ""):
        run, f, e = map(int, m[-1])
        return max(0, run - f - e), f + e
    if re.search(r"\d+ (?:passing|failing)\b", text or ""):  # mocha
        return n(r"(\d+) passing\b", text), n(r"(\d+) failing\b", text)
    if re.search(r"\bno tests ran\b", text or ""):
        return 0, 0
    return None


RUFF, RUFF_VERSION = "ruff", "0.15.12"
# Mã ruff KHÔNG tin được khi chạy trên đoạn code: precision < 0,9 với ≥ 10 lỗi trên cửa sổ (design.md §2.4).
# Ghim từ probe không dùng nhãn results/p2-ruff-fragments/20261021-103733_seed0. Mã còn lại (kể cả mã hiếm) được đếm.
FRAGMENT_UNSAFE = frozenset({"F401", "F701", "F702", "F704", "F706", "F821", "F841", "invalid-syntax"})


def ruff_findings(code):
    """[(mã, dòng)] của ruff E9/F/S; None nếu không có ruff, ruff lỗi hoặc quá 10 s. --isolated: bỏ qua cấu hình của repo."""
    try:
        r = subprocess.run([RUFF, "check", "--isolated", "--no-cache", "--select", "E9,F,S", "--output-format", "json",
                            "--stdin-filename", "x.py", "-"], input=code, capture_output=True, text=True, encoding="utf-8", timeout=10)
        return [(d.get("code") or "", d["location"]["row"]) for d in json.loads(r.stdout)]
    except (OSError, subprocess.TimeoutExpired, ValueError, KeyError, TypeError):
        return None


def lint_counts(code, fragment):
    """(lỗi cú pháp, F, S). Đoạn code: dedent trước và bỏ mã trong FRAGMENT_UNSAFE. None nếu không chạy được ruff."""
    found = ruff_findings(textwrap.dedent(code) if fragment else code)
    if found is None:
        return None
    codes = [c for c, _ in found if not fragment or c not in FRAGMENT_UNSAFE]
    return (sum(c == "invalid-syntax" or c.startswith("E9") for c in codes), sum(c.startswith("F") for c in codes),
            sum(c.startswith("S") for c in codes))
