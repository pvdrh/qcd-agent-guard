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
