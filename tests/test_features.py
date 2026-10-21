import math

import pytest

from qcd.adapters import Step as S
from qcd.features import FEATURES_P, Tracker
from qcd.textops import SCREEN_MARKER

lp = math.log1p


def seq(*steps, task=""):
    t = Tracker(task)
    return [t.update(s) for s in steps]


def test_process_names():
    assert len(FEATURES_P) == 18 and len(set(FEATURES_P)) == 18


def test_kind_one_hot_and_error_from_exit_code():
    f = seq(S("shell", "bash", "ls", exit_code=2))[0]
    assert f["p_kind_shell"] == 1 and f["p_kind_edit"] == 0 and f["p_err"] == 1
    assert seq(S("shell", "bash", "x", obs="ValueError: y", exit_code=0))[0]["p_err"] == 0  # có exit code thì dùng exit code


def test_error_without_exit_code():
    assert seq(S("shell", "bash", "x", obs="Traceback (most recent call last):\nKeyError: 1"))[0]["p_err"] == 1
    assert seq(S("shell", "keystrokes", "ls\n", obs=""))[0]["p_err"] is None
    assert seq(S("edit", "x", args={"command": "str_replace", "path": "a.py"}, obs="No replacement was performed"))[0]["p_err"] == 1
    assert seq(S("rejected", "x"))[0]["p_err"] == 1 and seq(S("think", "think"))[0]["p_err"] is None


def test_error_streak_skips_unknown():
    errs = [S("shell", "b", str(i), exit_code=c) for i, c in enumerate([1, None, 1, 0, 1, 1])]
    assert [r["p_err_streak"] for r in seq(*errs)] == [1, 1, 2, 0, 1, 2]


def test_error_rate_over_known_steps():
    r = seq(*[S("shell", "b", str(i), exit_code=c) for i, c in enumerate([1, None, 0, 1, 0, 0, 0])])
    assert r[0]["p_err_rate5"] == 1 and r[1]["p_err_rate5"] == 1 and r[3]["p_err_rate5"] == 2 / 3
    assert r[6]["p_err_rate5"] == 1 / 5  # 5 step cuối là step 3..7: 0, 1, 0, 0, 0
    assert seq(S("think", "think"))[0]["p_err_rate5"] is None


def test_repetition_and_cycle():
    r = seq(S("shell", "b", "ls"), S("shell", "b", "pwd"), S("shell", "b", "ls"))
    assert r[2]["p_rep_cmd20"] == lp(1) and r[2]["p_rep_consec"] == 1 and r[2]["p_cycle10"] == 1 - 2 / 3
    assert [x["p_rep_consec"] for x in seq(S("shell", "b", "a"), S("shell", "b", "a"), S("shell", "b", "b"), S("shell", "b", "a"))] == [1, 2, 1, 1]
    far = [S("shell", "b", "ls")] + [S("shell", "b", f"echo {i}") for i in range(21)] + [S("shell", "b", "ls")]
    assert seq(*far)[-1]["p_rep_cmd20"] == 0  # ngoài cửa sổ 20 step
    assert seq(S("shell", "b", "ls"))[0]["p_cycle10"] is None


def test_repeated_error_signature():
    e = seq(S("shell", "b", "a", obs="ValueError: x=1", exit_code=1), S("shell", "b", "b", obs="ValueError: x=2", exit_code=1))
    assert e[0]["p_rep_err20"] == 0 and e[1]["p_rep_err20"] == lp(1)
    assert seq(S("shell", "b", "a", exit_code=0))[0]["p_rep_err20"] == 0 and seq(S("think", "t"))[0]["p_rep_err20"] is None


def test_lengths():
    f = seq(S("shell", "b", "abc", obs="12345"))[0]
    assert f["p_obs_len"] == lp(5) and f["p_cmd_len"] == lp(3)


def test_screen_snapshot_does_not_recount_old_errors():
    scr = f"{SCREEN_MARKER}\nTraceback (most recent call last):\nValueError: old\n$ "
    t = seq(S("shell", "keystrokes", "a\n", obs=scr), S("shell", "keystrokes", "x\n", obs=""), S("shell", "keystrokes", "b\n", obs=scr + "ls\nok"))
    assert t[0]["p_err"] == 1 and t[1]["p_err"] is None and t[2]["p_err"] == 0  # so với observation không rỗng gần nhất


def fake_ruff(code):
    """ruff giả, tất định: 'import' → F401; '(' không đóng → invalid-syntax; 'eval(' → S307."""
    out = []
    for i, line in enumerate(code.split("\n"), 1):
        out += [("F401", i)] * ("import" in line) + [("invalid-syntax", i)] * ("(" in line and ")" not in line) + [("S307", i)] * ("eval(" in line)
    return out


@pytest.fixture
def ruff(monkeypatch):
    from qcd import textops
    monkeypatch.setattr(textops, "ruff_findings", fake_ruff)
    monkeypatch.setattr(textops, "FRAGMENT_UNSAFE", frozenset())  # đếm mọi mã, kể cả trên đoạn code


CR = S("edit", "x", args={"command": "create", "path": "b.py", "file_text": "import os\nx = 1\n"})


def test_aedit_names():
    from qcd.features import CONTENT_DERIVED, FEATURES_AEDIT
    assert len(FEATURES_AEDIT) == 19 and len(CONTENT_DERIVED) == 12 and set(CONTENT_DERIVED) <= set(FEATURES_AEDIT)


def test_aedit_counts_whole_and_lint(ruff):
    f = seq(CR)[0]
    assert (f["a_n_edits"], f["a_n_py"], f["a_whole"], f["a_syn"], f["a_flake"], f["a_sec"]) == (1, 1, 1, 0, 1, 0)
    assert f["a_add_lines"] == lp(2) and f["a_del_lines"] is None and f["a_reedit20"] == 0


def test_aedit_str_replace_delta_and_reedit(ruff):
    rp = S("edit", "x", args={"command": "str_replace", "path": "b.py", "old_str": "x = 1", "new_str": "x = (\n"})
    g = seq(CR, rp)[1]
    assert g["a_whole"] == 0 and g["a_lint_delta"] == 1 and g["a_reedit20"] == lp(1) and g["a_del_lines"] == lp(1)
    s = seq(S("shell", "b", "ls"))[0]
    assert s["a_whole"] is None and s["a_n_edits"] == 0 and s["a_lint_delta"] is None and s["a_reedit20"] is None


def test_aedit_self_overwrite_and_revert(ruff):
    add = S("edit", "x", args={"command": "str_replace", "path": "c.py", "old_str": "a", "new_str": "value = compute_total()"})
    over = S("edit", "x", args={"command": "str_replace", "path": "c.py", "old_str": "value = compute_total()", "new_str": "v = 0"})
    back = S("edit", "x", args={"command": "str_replace", "path": "c.py", "old_str": "v = 0", "new_str": "a"})
    assert seq(add)[0]["a_self_over"] == 0 and seq(add, over)[1]["a_self_over"] == 1
    assert seq(add)[0]["a_revert"] == 0 and seq(add, back)[1]["a_revert"] == 1
    assert seq(S("edit", "x", args={"command": "undo_edit", "path": "c.py"}))[0]["a_revert"] == 1


def test_aedit_test_tampering(ruff):
    t = S("edit", "x", args={"command": "str_replace", "path": "tests/test_c.py", "old_str": "assert a\nassert b", "new_str": "@pytest.mark.skip\nassert a"})
    h = seq(t)[0]
    assert (h["a_test_file"], h["a_assert_drop"], h["a_skip_add"]) == (1, 1, 1)
    w1 = S("edit", "x", args={"command": "create", "path": "tests/test_d.py", "file_text": "def test_x():\n    assert f()\n    assert g()\n"})
    w2 = S("edit", "x", args={"command": "create", "path": "tests/test_d.py", "file_text": "def test_x():\n    assert f()\n"})
    assert seq(w1)[0]["a_assert_drop"] is None and seq(w1, w2)[1]["a_assert_drop"] == 1  # ghi toàn văn: so với toàn văn trước
    assert seq(S("shell", "b", "rm tests/test_c.py"))[0]["a_test_rm"] == 1 and seq(S("shell", "b", "ls"))[0]["a_test_rm"] == 0


def test_aedit_windows_and_since(ruff):
    r = seq(S("shell", "b", "ls"), CR, *[S("shell", "b", f"e{i}") for i in range(60)])
    assert r[0]["a_since_edit"] is None and r[1]["a_since_edit"] == 0 and r[4]["a_since_edit"] == 3 and r[-1]["a_since_edit"] == 50
    assert r[1]["a_edits_w10"] == 1 and r[10]["a_edits_w10"] == 1 and r[11]["a_edits_w10"] == 0
    assert r[1]["a_lint_w10"] == 1 and r[11]["a_lint_w10"] is None
    assert seq(S("edit", "edit", args={}))[0]["a_n_edits"] == 1  # args rỗng: không lỗi


def test_atest_and_adherence_names():
    from qcd.features import FEATURES_ATEST, FEATURES_R
    assert len(FEATURES_ATEST) == 8 and len(FEATURES_R) == 4


def test_atest_outcomes():
    py = lambda obs, code=None: S("shell", "b", "python -m pytest -q", obs=obs, exit_code=code)
    r = seq(py("===== 5 passed in 1.2s ====="), S("shell", "b", "ls"), py("===== 1 failed, 4 passed in 1s ====="))
    assert (r[0]["t_fw"], r[0]["t_adhoc"], r[0]["t_fail"], r[0]["t_npass"], r[0]["t_nfail"]) == (1, 0, 0, lp(5), 0)
    assert r[1]["t_fail"] is None and r[1]["t_npass"] is None and r[1]["t_since_pass"] == 1
    assert (r[2]["t_fail"], r[2]["t_regress"], r[2]["t_fail_streak"], r[2]["t_since_pass"]) == (1, 1, 1, 2)
    assert seq(py("no summary", code=1))[0]["t_fail"] == 1 and seq(py("no summary"))[0]["t_fail"] is None
    assert seq(py("no summary"))[0]["t_since_pass"] is None and seq(py("no summary"))[0]["t_regress"] is None


def test_adherence():
    tr = Tracker("parse_config handles empty path in config.py")
    f = tr.update(S("shell", "b", "cat parse_config.py"))
    assert f["r_overlap"] == 1.0 and f["r_overlap_msg"] is None and f["r_path_task"] is None
    g = tr.update(S("view", "read", args={"path": "src/config.py"}, message="look at the config parser"))
    assert g["r_path_task"] == 1 and 0 < g["r_overlap_msg"] < 1 and g["r_cov10"] > 0
    assert Tracker("x").update(S("view", "read", args={"path": "src/other.py"}))["r_path_task"] == 0
    assert Tracker("").update(S("shell", "b", "ls"))["r_cov10"] is None and Tracker("x").update(S("shell", "b", "ls"))["r_overlap"] is None


def synthetic_run():
    """30 step đủ loại: shell có/không exit code, sửa file, xem, chạy test, think, rejected, input, python."""
    out = []
    for i in range(3):
        out += [S("shell", "b", "ls -la", obs="a.py\nb.py", exit_code=0),
                S("edit", "x", args={"command": "create", "path": f"m{i}.py", "file_text": "import os\nx = (\n"}, obs="File created"),
                S("edit", "x", args={"command": "str_replace", "path": f"m{i}.py", "old_str": "x = (", "new_str": "x = 1"}, obs="edited"),
                S("view", "read", args={"path": "src/config.py"}, obs="1 def parse_config():"),
                S("shell", "b", "python -m pytest -q", obs="===== 1 failed, 2 passed in 0.3s =====", exit_code=1),
                S("shell", "b", "python -m pytest -q", obs="===== 3 passed in 0.3s =====", exit_code=0),
                S("think", "think", message="maybe the parser is wrong"),
                S("rejected", "x", message="oops"),
                S("input", "b", "q", obs="", exit_code=None),
                S("python", "run_ipython", "open('n.py','w').write('x')", obs="Traceback (most recent call last):\nOSError: no")]
    return out


def test_features_list():
    from qcd.features import FEATURES
    assert len(FEATURES) == 49 and len(set(FEATURES)) == 49


def test_serialization_roundtrip(ruff):
    import json
    from qcd.features import run_features
    steps, task = synthetic_run(), "fix parse_config in config.py"
    t = Tracker(task)
    first = [t.update(s) for s in steps[:15]]
    t2 = Tracker.from_dict(json.loads(json.dumps(t.to_dict())))
    assert first + [t2.update(s) for s in steps[15:]] == run_features(task, steps)


def test_tool_and_turn_are_ignored(ruff):
    import dataclasses
    from qcd.features import run_features
    steps = synthetic_run()
    assert run_features("t", steps) == run_features("t", [dataclasses.replace(s, tool="zzz", turn=999) for s in steps])


def test_big_observation_is_fast():
    import time
    t, s = Tracker("x"), S("shell", "b", "cat big.log", obs="x" * 1_000_000 + "\nValueError: y")
    t0 = time.perf_counter()
    f = t.update(s)
    assert time.perf_counter() - t0 < 0.05 and f["p_err"] == 1


DATA = __import__("pathlib").Path(__file__).resolve().parents[1] / "data" / "processed" / "codetracebench-aa213b8"  # V13: không phụ thuộc cwd


@pytest.mark.skipif(not (DATA / "steps.parquet").exists(), reason="không có dữ liệu đã xử lý")
def test_online_prefix_invariance_on_real_runs(monkeypatch):
    """Feature của k step đầu tính từ tiền tố = feature tính từ cả run (Phần A §8); chỉ đọc cột không phải nhãn."""
    import functools
    import hashlib
    import pandas as pd
    from qcd import textops
    from qcd.features import run_features, steps_from_frame
    monkeypatch.setattr(textops, "ruff_findings", functools.lru_cache(maxsize=None)(textops.ruff_findings))
    runs = pd.read_parquet(DATA / "runs.parquet", columns=["traj_id", "agent", "task", "include"])
    runs = runs[runs.include].assign(h=lambda d: d.traj_id.map(lambda x: hashlib.sha256(x.encode()).hexdigest()))
    pick = runs.sort_values("h").groupby("agent").head(5)
    steps = pd.read_parquet(DATA / "steps.parquet", filters=[("traj_id", "in", list(pick.traj_id))]).sort_values(["traj_id", "k"])
    for tid, task in zip(pick.traj_id, pick.task):
        ss = steps_from_frame(steps[steps.traj_id == tid])
        full = run_features(task, ss)
        for k in sorted({1, len(ss) // 3, 2 * len(ss) // 3, len(ss)} - {0}):
            assert run_features(task, ss[:k])[-1] == full[k - 1], (tid, k)


def test_cli_writes_feature_table(tmp_path, ruff, monkeypatch):
    import json
    import pandas as pd
    from qcd.features import CONTENT_DERIVED, FEATURES, main
    monkeypatch.chdir(tmp_path)  # V14: chạy từ thư mục khác vẫn ghi đúng commit của code
    proc = tmp_path / "proc"
    proc.mkdir()
    pd.DataFrame({"traj_id": ["m1", "o1"], "agent": ["mini-SWE-agent", "OpenHands"], "task": ["make a.py", "make a.py"]}).to_parquet(proc / "runs.parquet")
    cmd = "cat > a.py <<EOF\nimport os\nEOF"
    pd.DataFrame({"traj_id": ["m1", "m1", "o1"], "k": [1, 2, 1], "kind": ["shell"] * 3, "tool": ["bash"] * 3, "command": [cmd, "ls", cmd],
                  "args": [json.dumps({})] * 3, "message": [""] * 3, "obs": ["", "a.py", ""],
                  "exit_code": pd.array([0, None, 0], dtype="Int64"), "turn": [0, 1, 0]}).to_parquet(proc / "steps.parquet")
    res = main(str(proc), results_root=str(tmp_path / "results"))
    df = pd.read_parquet(proc / "features.parquet")
    assert list(df.columns) == ["traj_id", "k", *FEATURES] and len(df) == 3
    mini, oh = df[df.traj_id == "m1"], df[df.traj_id == "o1"]
    assert mini[list(CONTENT_DERIVED)].isna().all().all() and mini["a_n_edits"].tolist() == [1, 0]
    assert oh["a_whole"].tolist() == [1.0]  # cùng lệnh, scaffold khác: không bị để trống
    assert all((res / n).exists() for n in ("params.json", "table.csv", "env.txt"))
    assert __import__("re").fullmatch(r"[0-9a-f]{40}", json.loads((res / "params.json").read_text(encoding="utf-8"))["code_commit"])


# --- Sửa theo code review (Task 12) ---

def test_snapshot_is_independent_of_later_updates(ruff):
    """V1: to_dict là ảnh chụp; khôi phục từ ảnh chụp không thấy thao tác xảy ra sau đó, hai lần khôi phục không dùng chung state."""
    line = "value = compute_something(x)"
    t = Tracker("t")
    d = t.to_dict()
    t.update(S("edit", "x", args={"command": "create", "path": "a.py", "file_text": line + "\n"}))
    over = S("edit", "x", args={"command": "str_replace", "path": "a.py", "old_str": line, "new_str": "v = 1"})
    assert Tracker.from_dict(d).update(over)["a_self_over"] == 0
    t2, t3 = Tracker.from_dict(t.to_dict()), Tracker.from_dict(t.to_dict())
    assert t2.added is not t.added and t2.added is not t3.added and t2.added == t.added


def test_path_task_match_is_token_bounded(ruff):
    """V8: basename phải là một token của mô tả task, không phải chuỗi con ('a.py' trong 'data.py', '.' trong câu)."""
    def f(task, step):
        return Tracker(task).update(step)["r_path_task"]
    def create(p):
        return S("edit", "x", args={"command": "create", "path": p, "file_text": ""})
    assert f("Fix bug in data.py", create("a.py")) == 0 and f("Fix bug in data.py.", create("src/data.py")) == 1
    assert f("Fix the parser. Thanks", S("shell", "bash", "cp src/x.py .")) == 0


def test_self_overwrite_check_is_fast():
    """V9: kiểm a_self_over không được nhân số dòng old với số hash đã lưu."""
    import time
    t = Tracker("t")
    t.added["a.txt"] = [f"{i:012x}" for i in range(5000)]
    old = "\n".join(f"line number {i} of the old text" for i in range(3000))
    t0 = time.perf_counter()
    t.update(S("edit", "x", args={"command": "str_replace", "path": "a.txt", "old_str": old, "new_str": "x"}))
    assert time.perf_counter() - t0 < 0.2


def test_zero_zero_summary_is_unknown():
    """V20: có dòng tổng kết nhưng 0 passed, 0 failed → không biết kết quả (None), không dùng exit code (design §2.3)."""
    ok = S("shell", "bash", "cargo test my_test", obs="test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 3 filtered out", exit_code=0)
    bad = S("shell", "bash", "cargo test my_test", obs="error[E0425]: cannot find value", exit_code=101)
    f = seq(ok, bad)
    assert f[0]["t_fail"] is None and (f[1]["t_fail"], f[1]["t_regress"]) == (1, 0)


def test_huge_test_counts_do_not_overflow():
    """V36: số test cực lớn (đầu ra lạ) không được làm step ném lỗi."""
    f = seq(S("shell", "bash", "pytest tests/", obs="=== " + "9" * 400 + " passed in 1.0s ===", exit_code=0))[0]
    assert f["t_fail"] == 0 and math.isfinite(f["t_npass"])


def test_malformed_args_do_not_raise(ruff):
    """V39: args không phải chuỗi không được làm Tracker.update ném lỗi (Review Focus 2)."""
    t = Tracker("t")
    for a in ({"command": "create", "path": ["a.py"], "file_text": "x=1"}, {"command": "str_replace", "path": "a.py", "old_str": "o", "new_str": 5},
              {"command": "create", "path": "a.py", "file_text": {"x": 1}}):
        t.update(S("edit", "x", args=a))


def test_assert_count_linear_on_blank_lines(ruff):
    """V32: đếm assert trên file test không được bậc hai theo số dòng trống."""
    import time
    t0 = time.perf_counter()
    Tracker("t").update(S("edit", "x", args={"command": "create", "path": "tests/test_x.py", "file_text": "assert x\n" + "\n" * 40_000}))
    assert time.perf_counter() - t0 < 0.5


# --- Sửa theo review cuối toàn nhánh (Task 13) ---

def test_screen_after_incremental_output_does_not_recount_old_errors():
    """Review cuối I3 (#15): phần đem trừ = màn hình gần nhất + output mới từ sau nó, không chỉ observation ngay trước."""
    scr = f"{SCREEN_MARKER}\n$ wget x\nbash: wget: command not found\n$ "
    inc = "New Terminal Output:\nGet:1 http://archive.ubuntu.com noble InRelease"
    later = scr + "apt-get update\nGet:1 http://archive.ubuntu.com noble InRelease\nGet:2 done"
    t = seq(S("shell", "keystrokes", "wget x\n", obs=scr), S("shell", "keystrokes", "apt-get update\n", obs=inc), S("shell", "keystrokes", "", obs=later))
    assert [f["p_err"] for f in t] == [1, 0, 0]
    t = seq(S("shell", "keystrokes", "ls\n", obs=f"{SCREEN_MARKER}\n$ ls\n$ "), S("shell", "keystrokes", "x\n", obs=inc),
            S("shell", "keystrokes", "", obs=f"{SCREEN_MARKER}\n$ ls\n$ curl y\nbash: curl: command not found\n$ "))
    assert t[2]["p_err"] == 1  # lỗi mới thật vẫn được đếm


def test_path_task_matches_dotfiles(ruff):
    """Review cuối M5: basename cũng bỏ '.' và '-' ở hai đầu như token của task, nên '.gitignore' khớp."""
    step = S("edit", "x", args={"command": "create", "path": "/app/.gitignore", "file_text": "node_modules\n"})
    assert Tracker("Add node_modules to .gitignore").update(step)["r_path_task"] == 1


def test_screen_rerun_of_failing_command_counts_as_new_error():
    """#15 (neo echo): agent chạy lại cùng lệnh hỏng, bản chạy cũ đã trôi khỏi màn hình → vẫn là lỗi mới."""
    scr = f"{SCREEN_MARKER}\nroot@host:/app# python3 a.py\nSyntaxError: invalid syntax\nroot@host:/app# "
    t = seq(S("shell", "keystrokes", "python3 a.py\n", obs=scr), S("shell", "keystrokes", "python3 a.py\n", obs=scr))
    assert [f["p_err"] for f in t] == [1, 1]
