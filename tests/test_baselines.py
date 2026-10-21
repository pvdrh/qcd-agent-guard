import importlib.util
import random
from pathlib import Path

from qcd.adapters import Step as S
from qcd.baselines import b2_fit, b2_stats, b4_stats, b4_symbol, b4_warmup, stat_b0, stuck_asis_alarm, stuck_stats


def test_b0_counts_steps():
    assert stat_b0(4) == [1, 2, 3, 4]


def test_stuck_identical_action_and_observation():
    ls = [S("shell", "b", "ls", obs=f"out{i}", message=f"m{i}", exit_code=0) for i in range(4)]  # có exit code: output, message khác vẫn là giống
    assert stuck_stats(ls) == [0, 0, 0.75, 1.0] and stuck_asis_alarm(ls) == 4
    assert stuck_stats(ls[:2]) == [0, 0] and stuck_asis_alarm(ls[:2]) is None


def test_stuck_without_exit_code_compares_output():
    """Quyết định Task 12 (2): thiếu exit code (SWE-agent, Terminus2) thì so (lệnh, observation)."""
    waits = [S("shell", "keystrokes", "", obs=f"Downloading {i * 100} MB") for i in range(4)]
    assert stuck_asis_alarm(waits) is None
    assert stuck_asis_alarm([S("shell", "keystrokes", "", obs="$ ")] * 4) == 4


def test_stuck_repeated_action_with_error():
    """Quyết định Task 12 (1): như OpenHands @18365e0, lỗi editor không phải ErrorObservation; luật 2 chỉ tính rejected và SyntaxError IPython."""
    er = [S("edit", "x", args={"command": "str_replace", "path": "a.py", "old_str": "q", "new_str": "w"},
            obs="No replacement was performed") for _ in range(3)]
    assert stuck_stats(er)[2] == 0.75 and stuck_asis_alarm(er) is None  # chỉ luật 1 (3/4)
    assert stuck_asis_alarm([S("rejected", "x", obs="Invalid action")] * 3) == 3
    py = [S("python", "run_ipython", "x = 'a", obs="  Cell In[1], line 1\nSyntaxError: unterminated string literal (detected at line 1)")] * 3
    assert stuck_asis_alarm(py) == 3


def test_stuck_thinks_with_different_thoughts():
    """Quyết định Task 12 (3): think khác nội dung là action khác (bản gốc so thought)."""
    assert stuck_asis_alarm([S("think", "think", message=f"idea {i}", obs="Your thought has been logged.") for i in range(4)]) is None
    assert stuck_asis_alarm([S("think", "think", message="same", obs="Your thought has been logged.")] * 4) == 4


def test_stuck_alternating_pattern():
    ab = [S("shell", "b", c, obs=o) for c, o in [("a", "x"), ("b", "y")] * 3]
    s = stuck_stats(ab)
    assert s[4] == 5 / 6 and s[5] == 1.0 and stuck_asis_alarm(ab) == 6


def test_b2_fit_and_stats():
    assert b2_fit([0] * 9 + [1], [1, 0, 0], "mle") == (0.1, 1 / 3) and b2_fit([0] * 9 + [1], [1], 2) == (0.1, 0.2)
    assert b2_fit([0, 1], [1], 4)[1] == 0.95  # chặn trên 0,95
    s = b2_stats([1, None, 0], 0.1, 0.3)
    assert s[0] > 0 and s[1] == s[0] and s[2] < s[1]
    assert b2_stats([float("nan")], 0.1, 0.3) == [0.0]  # p_err thiếu đọc từ parquet là NaN, không phải None
    assert b2_fit([0, None, float("nan"), 1], [1, None], "mle") == (0.5, 0.95)  # V2: b2_fit bỏ giá trị thiếu như b2_stats


def test_b4_symbols():
    sym = {"edit": S("edit", "x", args={"command": "create", "path": "a.py"}), "search": S("shell", "b", "grep -rn foo ."),
           "navigate": S("shell", "b", "git diff"), "submit": S("finish", "finish"), "assistant": S("rejected", "x"),
           "execute": S("shell", "b", "python a.py")}
    assert {k: b4_symbol(st) for k, st in sym.items()} == {k: k for k in sym}
    assert b4_symbol(S("view", "search_dir", "search_dir foo")) == "search" and b4_symbol(S("view", "open", "open a.py")) == "navigate"
    assert b4_symbol(S("shell", "b", "cat > a.py <<EOF\nx\nEOF")) == "edit"
    assert b4_symbol(S("shell", "bash", "echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT")) == "submit"  # V44: lệnh submit của mini-SWE-agent


def test_b4_warmup_and_stats():
    assert b4_warmup([10, 20, 30]) == 2
    assert b4_stats(["execute"] * 6, 1, 2)[4] == 0.8  # L = 5 → 1 − 1/5
    assert b4_stats(["execute", "search", "edit"], 3, 2)[:2] == [0, 0]  # trước warm-up


def test_b4_matches_original_monitor_at_0778():
    """Ở ngưỡng 0,778: s_k > 0,778 ⇔ (cycle_k > 0,778 và u_k ≥ u_min) hoặc L_k ≥ 5 (design.md §4.4)."""
    rng = random.Random(0)
    for _ in range(500):
        syms, u_min = [rng.choice("abcdef") for _ in range(rng.randint(1, 60))], rng.randint(2, 6)
        s, seen, run = b4_stats(syms, 1, u_min), set(), 0
        for k, x in enumerate(syms, 1):
            seen.add(x)
            run = run + 1 if k > 1 and x == syms[k - 2] else 1
            assert (s[k - 1] > 0.778) == ((1 - len(seen) / k > 0.778 and len(seen) >= u_min) or run >= 5)


def _fsm_validate():
    path = Path(__file__).resolve().parents[1] / "docs" / "2026-10-21-fsm-validation" / "fsm_validate.py"
    spec = importlib.util.spec_from_file_location("fsm_validate", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_nebius_symbols_parses_last_code_block():
    """Dòng giả theo schema nebius: tin nhắn ai = 1 step, action = khối ``` cuối; system/user bỏ qua."""
    def ai(text):
        return {"cutoff_date": None, "mask": True, "role": "ai", "system_prompt": None, "text": text}
    fence = lambda a: f"```\n{a}\n```"
    traj = [{"cutoff_date": "01.01.2023", "mask": False, "role": "system", "system_prompt": "SETTING: ...", "text": None},
            {"cutoff_date": None, "mask": False, "role": "user", "system_prompt": None, "text": "ISSUE:\n" + fence("ls")},
            ai("Find it.\n\n" + fence("find_file x")), ai("Fix.\n\n" + fence("edit 1:2\n    return 1\nend_of_edit")),
            ai("Run.\n" + fence("python a.py")), ai("no command here"), ai(fence("ls") + "\nthen\n" + fence("grep -rn x .")),
            ai("Done.\n\n" + fence("submit"))]
    assert _fsm_validate().nebius_symbols({"trajectory": traj}) == ["search", "edit", "execute", "assistant", "search", "submit"]
