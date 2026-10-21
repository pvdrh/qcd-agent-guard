from qcd.adapters import Step as S
from qcd.textops import (SCREEN_MARKER, Op, action_key, edit_ops, editor_error, error_signature, exec_error, is_test_path,
                         scan_text, state_head, tokens)


def test_edit_ops_from_structured_args():
    assert edit_ops(S("edit", "x", args={"command": "create", "path": "a.py", "file_text": "x = 1\n"})) == [Op("a.py", None, "x = 1\n", "whole")]
    assert edit_ops(S("edit", "create", args={"command": "create", "path": "a.py"})) == [Op("a.py", None, "", "whole")]
    assert edit_ops(S("edit", "x", args={"command": "str_replace", "path": "a.py", "old_str": "o", "new_str": "n"})) == [Op("a.py", "o", "n", "fragment")]
    assert edit_ops(S("edit", "x", args={"command": "insert", "path": "a.py", "new_str": "n"})) == [Op("a.py", None, "n", "fragment")]
    assert edit_ops(S("edit", "edit", args={"command": "edit", "path": "a.py", "start": 3, "end": 4, "new_str": "n"})) == [Op("a.py", None, "n", "fragment")]
    assert edit_ops(S("edit", "x", args={"command": "undo_edit", "path": "a.py"})) == [Op("a.py", None, None, "undo")]
    assert edit_ops(S("edit", "edit", args={})) == [Op("", None, None, "unknown")]  # 8 step SWE-agent có args rỗng


def test_edit_ops_from_shell_writes():
    assert edit_ops(S("shell", "bash", "cat > src/a.py <<'EOF'\nx = 1\nEOF")) == [Op("src/a.py", None, "x = 1", "whole")]
    assert edit_ops(S("shell", "bash", "cat <<EOF > a.py\nx = 1\nEOF")) == [Op("a.py", None, "x = 1", "whole")]
    assert edit_ops(S("shell", "bash", "cat >> a.py << EOF\ny\nEOF")) == [Op("a.py", None, "y", "fragment")]
    assert edit_ops(S("shell", "bash", "tee a.py <<EOF\nz\nEOF")) == [Op("a.py", None, "z", "whole")]
    assert edit_ops(S("shell", "keystrokes", "cat > a.py << 'EOF'\nprint(1)\nEOF\n")) == [Op("a.py", None, "print(1)", "whole")]  # keystroke Terminus2
    assert edit_ops(S("shell", "bash", "sed -i 's/a/b/' x.py")) == [Op("x.py", None, None, "unknown")]
    assert edit_ops(S("shell", "bash", "echo 'v' > a.txt")) == [Op("a.txt", None, None, "unknown")]
    assert edit_ops(S("shell", "bash", "python - <<EOF\nopen('a.py','w').write('x')\nEOF")) == [Op("a.py", None, None, "unknown")]
    assert edit_ops(S("shell", "bash", "cp a.py b.py")) == [Op("b.py", None, None, "unknown")]
    assert edit_ops(S("shell", "bash", "git apply p.diff")) == [Op("", None, None, "unknown")]
    assert edit_ops(S("shell", "bash", "rm -f tests/test_x.py")) == [Op("tests/test_x.py", None, None, "delete")]


def test_edit_ops_edge_cases():
    assert edit_ops(S("shell", "bash", "cat > a.sh <<EOF\nrm -rf x\nEOF")) == [Op("a.sh", None, "rm -rf x", "whole")]  # thân heredoc không phải lệnh
    assert edit_ops(S("shell", "bash", "cat > a.py <<EOF\nx = 1")) == [Op("a.py", None, "x = 1", "whole")]  # heredoc thiếu dòng kết thúc
    assert edit_ops(S("shell", "bash", "ls -la")) == [] and edit_ops(S("shell", "bash", "")) == []


def test_edit_ops_on_real_heredoc_commands():
    """Lệnh nguyên văn từ steps.parquet (mini-SWE-agent/TB, Terminus2); chỉ đọc cột command."""
    mini = "cat <<'EOF' > /app/eng_docs.txt\n/app/doc/Chinese Cities.txt\n/app/doc/Université de Californie.txt\nEOF"
    assert edit_ops(S("shell", "bash", mini)) == [Op("/app/eng_docs.txt", None, "/app/doc/Chinese Cities.txt\n/app/doc/Université de Californie.txt", "whole")]
    ramfs = ("rm -rf /app/ramfs/* && mkdir -p /app/ramfs/{bin,dev,etc,proc,sys,usr} && cat <<'EOF' > /app/ramfs/init\n#!/bin/sh\n"
             "mount -t proc proc /proc\nmount -t sysfs sysfs /sys\necho \"Welcome to the minimal Linux system!\"\nexec /bin/sh\nEOF")
    body = "#!/bin/sh\nmount -t proc proc /proc\nmount -t sysfs sysfs /sys\necho \"Welcome to the minimal Linux system!\"\nexec /bin/sh"
    assert edit_ops(S("shell", "bash", ramfs)) == [Op("/app/ramfs/*", None, None, "delete"), Op("/app/ramfs/init", None, body, "whole")]
    t2 = "cd .. && cat > stdafx.h << 'EOF'\n#pragma once\n#include <cstdio>\n#include <cstdlib>\n#include <cstring>\n#include <vector>\n#include <string>\n#include <iostream>\n#include <fstream>\nEOF\n"
    assert edit_ops(S("shell", "keystrokes", t2)) == [Op("stdafx.h", None, "\n".join(t2.split("\n")[1:9]), "whole")]
    assert edit_ops(S("shell", "keystrokes", "cat > gates.txt << 'EOF'\nout32 = 1\nEOF\n")) == [Op("gates.txt", None, "out32 = 1", "whole")]
    assert edit_ops(S("shell", "bash", "cat <<'EOF' | ./prog\n2\n1\nEOF")) == []  # heredoc đưa vào chương trình, không ghi file


def test_error_patterns():
    assert exec_error('Traceback (most recent call last):\n  File "a.py"\nValueError: x')
    assert exec_error("bash: foo: command not found") and exec_error("ValueError: bad")
    assert not exec_error("src/x.py:3:    raise ValueError(msg)") and not exec_error("all good")
    assert editor_error("ERROR:\nInvalid `path` parameter")
    assert editor_error("No replacement was performed, old_str `x` did not appear verbatim")
    assert not editor_error("The file a.py has been edited.")


def test_error_signature_uses_last_matching_line():
    assert error_signature('Traceback (most recent call last):\n  File "a.py", line 12\nValueError: x=3') == "ValueError: x=0"
    assert error_signature("all good") is None


def test_state_head_and_action_key():
    assert state_head(S("shell", "bash", "cd /repo && sudo FOO=1 timeout 10 python -m pytest")) == "shell:python"
    assert state_head(S("edit", "x", args={"command": "str_replace", "path": "src/a.py"})) == "edit:a.py"
    assert state_head(S("think", "think")) == "think:"
    assert action_key(S("shell", "bash", "ls  -la", message="m1")) == action_key(S("shell", "bash", "ls -la", message="m2"))
    assert action_key(S("shell", "bash", "ls -la")) != action_key(S("shell", "bash", "ls"))


def test_is_test_path():
    assert all(map(is_test_path, ["tests/test_a.py", "a_test.py", "src/conftest.py", "testing/x.py"]))
    assert not is_test_path("src/latest.py")


def test_scan_text_caps_and_screen_snapshots():
    assert scan_text("x" * 1_000_000, "") == "x" * 10_000
    prev = f"{SCREEN_MARKER}\nTraceback (most recent call last):\nValueError: old\n$ "
    assert scan_text(f"{SCREEN_MARKER}\nTraceback (most recent call last):\nValueError: old\n$ ls\na.py", prev) == "$ ls\na.py"
    assert scan_text("plain\r\nValueError: y", "") == "plain\nValueError: y"


def test_tokens():
    assert tokens("cat parse_config.py") == {"parse_config"}  # "cat" là stopword, "py" < 3 ký tự


def test_ruff_findings_codes_and_lines():
    from qcd.textops import ruff_findings
    assert ruff_findings("import os\n") == [("F401", 1)]
    assert ruff_findings("x = (\n")[0][0] == "invalid-syntax"  # ruff 0.15.12 không còn dùng E999


def test_ruff_version_is_pinned():
    import subprocess
    from qcd.textops import RUFF, RUFF_VERSION
    assert subprocess.run([RUFF, "--version"], capture_output=True, text=True).stdout.split()[-1] == RUFF_VERSION


def test_ruff_missing_gives_none(monkeypatch):
    from qcd import textops
    monkeypatch.setattr(textops, "RUFF", "ruff-khong-ton-tai")
    assert textops.ruff_findings("x = 1\n") is None and textops.lint_counts("x = 1\n", fragment=False) is None


def test_ruff_hanging_gives_none(monkeypatch):
    import subprocess
    from qcd import textops

    def boom(*a, **k):
        raise subprocess.TimeoutExpired("ruff", 10)
    monkeypatch.setattr(textops.subprocess, "run", boom)
    assert textops.ruff_findings("x = 1\n") is None  # ruff treo quá 10 s


def test_lint_counts_whole_file_and_fragment():
    from qcd.textops import lint_counts
    assert lint_counts("import os\n", fragment=False) == (0, 1, 0)
    assert lint_counts("x = (\n", fragment=False) == (1, 0, 0)
    assert lint_counts("    import os\n", fragment=True) == (0, 0, 0)  # F401 không tin được trên đoạn code
    assert lint_counts("    assert x\n", fragment=True) == (0, 0, 1)  # dedent trước khi chạy; S101 tin được


def test_fragment_unsafe_pinned_from_probe():
    """Ghim theo results/p2-ruff-fragments/20261021-103733_seed0: precision < 0,9 với ≥ 10 lỗi trên cửa sổ."""
    from qcd.textops import FRAGMENT_UNSAFE
    assert FRAGMENT_UNSAFE == {"F401", "F701", "F702", "F704", "F706", "F821", "F841", "invalid-syntax"}


def test_test_kind():
    from qcd.textops import test_kind
    assert test_kind("cd /r && python -m pytest -q tests/") == "framework" and test_kind("python test_repro.py") == "adhoc"
    assert test_kind("pip install pytest") is None and test_kind("ls tests") is None


def test_test_summary_counts():
    from qcd.textops import test_summary
    assert test_summary("===== 2 failed, 3 passed in 0.51s =====") == (3, 2)
    assert test_summary("===== 1 warning, 1 error in 0.51s =====") == (0, 1)
    assert test_summary("Ran 4 tests in 0.010s\n\nFAILED (failures=1)") == (3, 1) and test_summary("Ran 2 tests in 0.1s\n\nOK") == (2, 0)
    assert test_summary("hello") is None


def test_test_summary_never_negative():
    """Tìm thấy khi dựng bảng feature trên dữ liệu thật: unittest lỗi import có 'Ran 0 tests … FAILED (errors=1)'."""
    from qcd.textops import test_summary
    assert test_summary("Ran 0 tests in 0.000s\n\nFAILED (errors=1)") == (0, 1)
    assert test_summary("Tests run: 2, Failures: 2, Errors: 1") == (0, 3)


# --- Sửa theo code review (Task 12) ---

def test_error_regexes_linear_on_blank_lines():
    """V4: `^\s*` dưới re.M bậc hai trên chuỗi dòng trống; thời gian mỗi step phải bị chặn (Review Focus 1)."""
    import time
    blank = "\n" * 20_000 + "x"
    t = time.perf_counter()
    exec_error(blank), editor_error(blank)
    assert time.perf_counter() - t < 0.2


def test_editor_error_ignores_file_content_and_needs_error_at_start():
    """V3: dòng nội dung file có đánh số (cat -n, open của SWE-agent) không phải lỗi editor; ERROR: chỉ tính ở đầu observation."""
    assert not editor_error('    25\t    assert p.exists(), f"File {p} does not exist"')
    assert not editor_error('[File: /r/a.py (40 lines total)]\n25:        raise ValueError("does not exist")')
    assert not editor_error("Here's the result of running `cat -n`:\n     1\tERROR: x") and not editor_error("foo\nERROR: bar")
    assert editor_error("ERROR:\nInvalid `path` parameter: /x. The path /x does not exist.")
    assert editor_error("The path /x does not exist. Please provide a valid path.")


def test_shell_ops_respect_quotes_and_redirects():
    """V5, V15: tách đoạn theo nháy; bỏ chuyển hướng fd và /dev/null; bỏ nháy quanh path; bỏ tiền tố timeout."""
    ops = lambda c: edit_ops(S("shell", "bash", c))
    assert ops("sed -i 's/a/b/; s/c/d/' f.py") == [Op("f.py", None, None, "unknown")]
    assert ops("sed -i s/a/b/ x.py 2>&1") == [Op("x.py", None, None, "unknown")]
    assert ops("sed -i -e 's/a/b/' -e 's/c|d/e/' a.py b.py") == [Op("a.py", None, None, "unknown"), Op("b.py", None, None, "unknown")]
    assert ops("perl -pi -e 's/a/b/' f.pl") == [Op("f.pl", None, None, "unknown")]
    assert ops("echo hi > a.txt 2>/dev/null") == [Op("a.txt", None, None, "unknown")]
    assert ops('echo "x -> y"') == [] and ops("echo hi > /dev/null") == []
    assert ops("rm -f a.txt 2>/dev/null") == [Op("a.txt", None, None, "delete")]
    assert ops('rm "tests/test_x.py"') == [Op("tests/test_x.py", None, None, "delete")]
    assert ops("timeout 5 rm tests/test_x.py") == [Op("tests/test_x.py", None, None, "delete")]
    assert ops('cat > "$TMPDIR/test_x.py" <<EOF\nx\nEOF') == [Op("$TMPDIR/test_x.py", None, "x", "whole")]


def test_python_cells_are_python_not_shell():
    """V5: ô IPython là code Python; chỉ dòng `!lệnh` mới là shell."""
    cell = "mv = 50.0  # mM\nx = 1 << 3\nopen('out.py', 'w').write(s)\n!sed -i 's/a/b/' f.py"
    assert edit_ops(S("python", "run_ipython", cell)) == [Op("out.py", None, None, "unknown"), Op("f.py", None, None, "unknown")]


def test_heredoc_opener_is_strict():
    """V33: `<<<` (here-string) và phép dịch bit `<<` không mở heredoc."""
    from qcd.textops import test_kind
    assert edit_ops(S("shell", "bash", "grep -c foo <<< hello\nsed -i 's/a/b/' src/x.py")) == [Op("src/x.py", None, None, "unknown")]
    cmd = "python3 -c \"print(1 << 3)\"\ncat > fix.py << 'EOF'\nx = 1\nEOF\npytest tests/"
    assert edit_ops(S("shell", "bash", cmd)) == [Op("fix.py", None, "x = 1", "whole")] and test_kind(cmd) == "framework"


def test_more_write_forms():
    """V37: python ghi qua path biến, patch/git apply với heredoc, `cat <<EOF | tee f`."""
    ops = lambda c: edit_ops(S("shell", "bash", c))
    assert ops("python - <<'PY'\npath = 'src/x.py'\nopen(path, 'w').write(s)\nPY") == [Op("", None, None, "unknown")]
    assert ops("patch -p1 <<'EOF'\n--- a/src/x.py\n+++ b/src/x.py\n@@ -1 +1 @@\n-a\n+b\nEOF") == [Op("src/x.py", None, None, "unknown")]
    assert ops("git apply <<'EOF'\n--- a/x\n+++ b/x\nEOF") == [Op("x", None, None, "unknown")]
    assert ops("cat <<EOF | tee f.py\nx\nEOF") == [Op("f.py", None, "x", "whole")]


def test_shell_ops_skip_blank_lines_fast():
    """V50: lệnh hàng chục nghìn dòng trống (step thật k=241) không được làm chậm hook."""
    import time
    t = time.perf_counter()
    assert edit_ops(S("shell", "bash", "\n" * 100_000 + "xxd /app/input.csv | head -5")) == []
    assert time.perf_counter() - t < 0.1


def test_edit_ops_non_string_args():
    """V39: args dị dạng không được ném lỗi (Review Focus 2); phần không đọc được để None."""
    assert edit_ops(S("edit", "x", args={"command": "create", "path": ["a.py"], "file_text": {"x": 1}})) == [Op("", None, None, "whole")]
    assert edit_ops(S("edit", "x", args={"command": "str_replace", "path": "a.py", "old_str": 5, "new_str": "n"})) == [Op("a.py", None, "n", "fragment")]


def test_error_signature_uses_exception_line():
    """V38: chữ ký của traceback là dòng exception, kể cả exception không kết thúc bằng Error/Exception hoặc không có dấu hai chấm."""
    tb = 'Traceback (most recent call last):\n  File "r.py", line 3, in <module>\n    f()\n'
    assert error_signature(tb + "Exception: WebSocket handshake failed") == "Exception: WebSocket handshake failed"
    assert error_signature(tb + "KeyboardInterrupt") == "KeyboardInterrupt" and error_signature(tb + "AssertionError") == "AssertionError"
    assert error_signature(tb + "struct.error: unpack requires 4 bytes\n$ ") == "struct.error: unpack requires 0 bytes"


def test_state_head_is_posix():
    """V7: path trong trace là POSIX; kết quả không được phụ thuộc hệ điều hành chạy code."""
    assert state_head(S("input", "keys", "C-\\")) == "input:C-\\" and state_head(S("shell", "b", "\curl -s x")) == "shell:\curl"
    assert state_head(S("view", "x", args={"path": "C:x/a.py"})) == "view:a.py"


def test_action_key_of_think_includes_thought():
    """Quyết định Task 12 (3): nội dung think nằm ở message; hai think khác nội dung là hai action khác nhau."""
    assert action_key(S("think", "think", message="a")) != action_key(S("think", "think", message="b"))
    assert action_key(S("shell", "bash", "ls", message="a")) == action_key(S("shell", "bash", "ls", message="b"))


def test_scan_text_keeps_reprinted_lines():
    """V6: lỗi in lại trên màn hình (dòng trùng dòng cũ) vẫn là dòng mới nếu số lần xuất hiện tăng."""
    scr1 = f"{SCREEN_MARKER}\n$ python a.py\nTraceback (most recent call last):\nValueError: bad\n$ "
    scr2 = scr1 + "python a.py\nTraceback (most recent call last):\nValueError: bad\n$ "
    t = scan_text(scr2, scr1)
    assert exec_error(t) and t.count("ValueError: bad") == 1  # bản in lại được giữ, bản cũ bị trừ


def test_ruff_input_keeps_crlf_rows():
    """V35: stdin dạng text trên Windows đổi \n → \r\n; code có sẵn CRLF thành \r\r\n và số dòng nhân đôi."""
    from qcd.textops import ruff_findings
    assert ruff_findings("import os\r\n\r\n\r\ndef f():\r\n    return undefined_name\r\n") == [("F401", 1), ("F821", 5)]


def test_test_summary_unittest_skips_and_expected_failures():
    """V48: skipped và expected failures không phải passed; "expected failures=" không phải failures."""
    from qcd.textops import test_summary
    assert test_summary("Ran 460 tests in 1.0s\n\nFAILED (failures=3, skipped=11, expected failures=2)") == (444, 3)
    assert test_summary("Ran 109 tests in 0.1s\n\nOK (skipped=109)") == (0, 0)
    assert test_summary("Ran 5 tests in 0.1s\n\nOK (expected failures=1)") == (4, 0)


def test_test_summary_go():
    """V41: dòng tổng kết của `go test` (P0 TEST_SUM: ^(ok|FAIL)\s+\S+\s+[\d.]+s)."""
    from qcd.textops import test_summary
    assert test_summary("--- FAIL: TestX (0.00s)\n    x_test.go:9: bad\nFAIL\nFAIL\tgithub.com/x/y\t0.203s") == (0, 1)
    assert test_summary("ok  \tgo.flipt.io/flipt/rpc/flipt\t0.005s\nok  \tgo.flipt.io/flipt/x\t(cached)") == (2, 0)


# --- Sửa theo review cuối toàn nhánh (Task 13) ---

def test_shell_ops_long_token_is_fast():
    """Review cuối I1: shlex bậc hai trên một token dài (1 MB mất 22–28 s); dòng logic quá dài tách theo khoảng trắng."""
    import time
    t = time.perf_counter()
    assert edit_ops(S("shell", "bash", "echo '" + "A" * 1_000_000 + "' > out.txt")) == [Op("out.txt", None, None, "unknown")]
    assert time.perf_counter() - t < 2


def test_test_summary_cargo_sums_every_binary():
    """Review cuối I2: cargo in một dòng `test result:` cho mỗi binary; dòng cuối thường là Doc-tests 0/0."""
    from qcd.textops import test_summary
    out = ("test result: ok. 12 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s\n\n   Doc-tests foo\n\n"
           "running 0 tests\n\ntest result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s\n")
    assert test_summary(out) == (12, 0)
    assert test_summary("test result: FAILED. 3 passed; 1 failed; 0 ignored\n\ntest result: FAILED. 0 passed; 2 failed; 0 ignored\n") == (3, 3)


def test_scan_text_screen_takes_output_after_own_echo():
    """#15 (neo echo): màn hình có echo lệnh của step → chỉ lấy dòng sau echo cuối; chạy lại cùng lệnh ra cùng lỗi vẫn là lỗi mới."""
    p = "root@host:/app# "
    run = f"{p}python3 a.py\nSyntaxError: invalid syntax\n"
    assert exec_error(scan_text(f"{SCREEN_MARKER}\n{run}{p}", f"{SCREEN_MARKER}\n{run}{p}", "python3 a.py\n"))
    scr = f"{SCREEN_MARKER}\n{p}wget x\nbash: wget: command not found\n(venv) {p}ls\na.py\n{p}"
    assert scan_text(scr, "", "ls\n") == f"a.py\n{p}"  # lỗi cũ trên echo không tính, kể cả khi prev_obs không có nó
    assert exec_error(scan_text(scr, "", ""))  # không có lệnh (step chờ) → trừ như cũ


def test_scan_text_prompt_match_is_linear():
    import time
    t0 = time.perf_counter()
    assert scan_text(f"{SCREEN_MARKER}\n" + "a@b:" * 50_000 + "x", "", "x") != ""
    assert time.perf_counter() - t0 < 0.5
