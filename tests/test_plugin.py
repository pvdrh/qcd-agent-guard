import importlib.util
import json
import marshal
import math
import os
import pathlib
import shutil
import subprocess
import sys

import pytest

from qcd import claude_code as cc, gbdt, textops
from qcd.adapters import Step
from qcd.detect import cusum
from qcd.features import FEATURES, Tracker

HOOK = pathlib.Path(__file__).resolve().parents[1] / "plugin" / "scripts" / "qcd_hook.py"
TOY = {"tree_info": [{"tree_structure": {"split_feature": FEATURES.index("p_err"), "threshold": 0.5, "decision_type": "<=", "missing_type": "NaN",
                                          "default_left": True, "left_child": {"leaf_value": -1.0}, "right_child": {"leaf_value": 2.0}}}]}


@pytest.fixture
def env(tmp_path):
    md = tmp_path / "model"
    md.mkdir()
    (md / "m1.bin").write_bytes(marshal.dumps(gbdt.compact(TOY)))
    (md / "meta.json").write_text(json.dumps({"logit_pi": 0.0, "delta": 0.0, "c": math.inf, "variant": "toy", "seed": 0, "sha256": "x",
                                              "thresholds": {"0.1": [2.5, 0.5], "0.05": [4.5, 0.5]}}), encoding="utf-8")
    return {**os.environ, "CLAUDE_PLUGIN_DATA": str(tmp_path / "data"), "QCD_MODEL_DIR": str(md), "CLAUDE_PLUGIN_OPTION_MODE": "observe",
            "CLAUDE_PLUGIN_OPTION_ALPHA": "0.1"}


def call(env, payload, raw=None):
    r = subprocess.run([sys.executable, "-I", "-S", str(HOOK)], input=(raw if raw is not None else json.dumps(payload)).encode(), env=env,
                       capture_output=True, timeout=60)
    assert r.returncode == 0
    return r.stdout.decode()


def bash(cmd, out, sid="s1"):
    return {"hook_event_name": "PostToolBatch", "session_id": sid,
            "tool_calls": [{"tool_name": "Bash", "tool_input": {"command": cmd}, "tool_use_id": cmd, "tool_response": out}]}


def logs(env):
    d = pathlib.Path(env["CLAUDE_PLUGIN_DATA"]) / "log"
    return [json.loads(l) for f in sorted(d.glob("*.jsonl")) for l in open(f, encoding="utf-8")]


def offline_ws(prompt, payloads):
    tr = Tracker(prompt)
    ls = [gbdt.margin(TOY, [f[k] for k in FEATURES]) for p in payloads for f in map(tr.update, cc.batch_steps(p))]
    return cusum(ls)


def test_hook_w_matches_offline_and_observe_prints_nothing(env):
    pays = [bash("python t.py", "Exit code 1\nboom"), bash("ls", "a"), bash("python t.py", "Exit code 1\nboom")]
    assert call(env, {"hook_event_name": "UserPromptSubmit", "session_id": "s1", "prompt": "fix t.py"}) == ""
    assert all(call(env, p) == "" for p in pays)
    ws = [w for r in logs(env) if r["event"] == "PostToolBatch" for w in r["ws"]]
    assert ws == pytest.approx(offline_ws("fix t.py", pays), abs=1e-9)


def test_warn_and_strict_outputs_on_alarm(env):
    for mode, key in (("warn", "systemMessage"), ("strict", "continue")):
        e = {**env, "CLAUDE_PLUGIN_OPTION_MODE": mode, "QCD_TEST_FORCE_ALARM": "1"}
        call(e, {"hook_event_name": "UserPromptSubmit", "session_id": mode, "prompt": "p"})
        out = json.loads(call(e, bash("ls", "a", sid=mode)))
        assert key in out and (mode == "warn" or out["continue"] is False)
        assert call(e, bash("ls", "a", sid=mode)) == ""  # chỉ báo một lần mỗi run


def test_fail_open_on_garbage_and_logs_error(env):
    assert call(env, None, raw="{không phải json") == ""
    assert logs(env)[-1]["error"] == "JSONDecodeError"  # chỉ tên lớp, không có thông điệp


def state_file(env):
    (f,) = (pathlib.Path(env["CLAUDE_PLUGIN_DATA"]) / "state").glob("*.json")  # tên file là hash của session_id
    return f


def test_corrupt_state_starts_fresh_and_exits_zero(env):
    call(env, {"hook_event_name": "UserPromptSubmit", "session_id": "s1", "prompt": "p"})
    state_file(env).write_text("{hỏng", encoding="utf-8")
    assert call(env, bash("ls", "a")) == ""
    assert logs(env)[-1]["k"] == 1


def test_subagent_batch_is_ignored(env):
    call(env, {"hook_event_name": "UserPromptSubmit", "session_id": "s1", "prompt": "p"})
    before = state_file(env).read_bytes()
    call(env, {**bash("ls", "a"), "agent_id": "sub1"})
    rec = logs(env)[-1]
    assert rec["event"] == "PostToolBatch" and rec["k"] is None and not rec["error"]  # thoát sớm: không đọc state
    assert state_file(env).read_bytes() == before  # không ghi state


def test_qcd_status_prompt_does_not_reset_and_reports(env):
    call(env, {"hook_event_name": "UserPromptSubmit", "session_id": "s1", "prompt": "p"})
    call(env, bash("ls", "a"))
    for cmd in ("/qcd-status", "/qcd-monitor:qcd-status"):
        out = json.loads(call(env, {"hook_event_name": "UserPromptSubmit", "session_id": "s1", "prompt": cmd}))
        assert "qcd-monitor status" in out["hookSpecificOutput"]["additionalContext"]
    call(env, bash("ls", "a"))
    assert logs(env)[-1]["k"] == 2


def test_state_valid_json_wrong_shape_starts_fresh(env):
    call(env, {"hook_event_name": "UserPromptSubmit", "session_id": "s1", "prompt": "p"})
    state_file(env).write_text('{"tracker": {}}', encoding="utf-8")
    assert call(env, bash("ls", "a")) == ""
    assert logs(env)[-1]["k"] == 1 and logs(env)[-1]["error"] == ""


def test_missing_plugin_data_writes_nothing(env, tmp_path):
    e = {k: v for k, v in env.items() if k != "CLAUDE_PLUGIN_DATA"}
    assert call({**e, "CLAUDE_PLUGIN_DATA": ""}, bash("ls", "a")) == ""
    assert not (tmp_path / "data").exists()


def test_old_state_purged_on_prompt_but_fresh_and_current_kept(env):
    call(env, {"hook_event_name": "UserPromptSubmit", "session_id": "cur", "prompt": "p"})
    sdir = pathlib.Path(env["CLAUDE_PLUGIN_DATA"]) / "state"
    cur = next(sdir.glob("*.json"))
    old, fresh = sdir / "old.json", sdir / "fresh.json"
    old.write_text("{}", encoding="utf-8")
    fresh.write_text("{}", encoding="utf-8")
    t = os.stat(cur).st_mtime - 8 * 86400
    os.utime(old, (t, t))
    os.utime(cur, (t, t))  # file của phiên hiện tại cũng cũ: vẫn phải giữ
    call(env, {"hook_event_name": "UserPromptSubmit", "session_id": "cur", "prompt": "q"})
    assert not old.exists() and fresh.exists() and cur.exists()


def test_two_sessions_interleaved_match_separate(env):
    for sid in ("a", "b"):
        call(env, {"hook_event_name": "UserPromptSubmit", "session_id": sid, "prompt": "p"})
    pays = [bash("python t.py", "Exit code 1\nx"), bash("ls", "y")]
    for p in pays:
        for sid in ("a", "b"):
            call(env, {**p, "session_id": sid})
    for sid in ("a", "b"):
        ws = [w for r in logs(env) if r["event"] == "PostToolBatch" and r["session"] == sid for w in r["ws"]]
        assert ws == pytest.approx(offline_ws("p", pays), abs=1e-9)


def test_state_roundtrip_500_steps_matches_offline(env):
    call(env, {"hook_event_name": "UserPromptSubmit", "session_id": "s1", "prompt": "p"})
    pays = [bash(f"python t{i % 5}.py", "Exit code 1\nx" if i % 3 else "ok") for i in range(500)]
    for p in pays:
        call(env, p)
    ws = [w for r in logs(env) if r["event"] == "PostToolBatch" for w in r["ws"]]
    assert len(ws) == 500 and ws == pytest.approx(offline_ws("p", pays), abs=1e-9)


def test_missing_ruff_sets_flag_and_continues(env):
    e = {**env, "PATH": ""}  # không tìm thấy ruff → xử lý như thiếu ruff (design §4.4)
    call(e, {"hook_event_name": "UserPromptSubmit", "session_id": "s1", "prompt": "p"})
    call(e, bash("ls", "a"))
    assert json.loads(state_file(e).read_text(encoding="utf-8"))["ruff_ok"] is False and not logs(e)[-1]["error"]


def test_utf8_payload_with_vietnamese_text(env):
    # spike: stdin mặc định cp1252 trên Windows làm mất payload có "Đ" (byte 0x90); hook phải tự giải mã UTF-8
    call(env, None, raw=json.dumps({"hook_event_name": "UserPromptSubmit", "session_id": "s1", "prompt": "Đọc toy.py, rồi sửa"}, ensure_ascii=False))
    call(env, None, raw=json.dumps(bash("echo đọc", "đọc xong"), ensure_ascii=False))
    assert [(r["event"], r["k"], r["error"]) for r in logs(env)] == [("UserPromptSubmit", 0, ""), ("PostToolBatch", 1, "")]


PRELINT_CODES = ["import os\neval(y)\n", "import subprocess\r\nsubprocess.call('ls', shell=True)\r\n", "def f(:\n    pass\r\n"]
PRELINT_STEPS = [  # đoạn có F/S, toàn văn có \r\n, toàn văn lỗi cú pháp (ledger Task 2a)
    Step("edit", "Edit", "", {"command": "str_replace", "path": "a.py", "old_str": "    x = 1\n", "new_str": "    import os\n    eval(y)\n"}, "", "ok", None, 0),
    Step("edit", "Write", "", {"command": "create", "path": "b.py", "file_text": PRELINT_CODES[1]}, "", "ok", None, 0),
    Step("edit", "Write", "", {"command": "create", "path": "c.py", "file_text": PRELINT_CODES[2]}, "", "ok", None, 0),
]


@pytest.mark.skipif(shutil.which(textops.RUFF) is None, reason="cần ruff trên PATH")
def test_prelint_one_ruff_call_gives_same_features(monkeypatch):
    real = textops.ruff_findings
    assert all(real(c) for c in PRELINT_CODES)  # mỗi chuỗi có phát hiện: phép so không tầm thường
    tr = Tracker("p")
    f1 = [tr.update(x) for x in PRELINT_STEPS]
    misses = []
    monkeypatch.setattr(textops, "ruff_findings", lambda code: misses.append(code) or real(code))
    spec = importlib.util.spec_from_file_location("qcd_hook", HOOK)
    hook = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(hook)
    hook.prelint(PRELINT_STEPS)  # một tiến trình ruff cho cả lô, đặt cache vào textops.ruff_findings
    tr = Tracker("p")
    f2 = [tr.update(x) for x in PRELINT_STEPS]
    assert f2 == f1 and misses == []  # cùng 49 feature, mọi chuỗi lấy từ cache


def test_ruff_transient_failure_is_not_cached(monkeypatch):
    monkeypatch.setattr(textops, "ruff_findings", textops.ruff_findings)  # _ruff thay hàm này khi thiếu ruff; monkeypatch trả lại
    spec = importlib.util.spec_from_file_location("qcd_hook", HOOK)
    hook = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(hook)

    def slow(*a, **k):
        raise subprocess.TimeoutExpired("ruff", 10)
    monkeypatch.setattr(hook.subprocess, "run", slow)
    st = {}
    assert hook._ruff(st) is False and "ruff_ok" not in st  # lô sau kiểm lại, không mất lint cả phiên


def test_b0_mode_counts_steps_without_model(env):
    e = {**env, "QCD_BASELINE_B0": "1"}
    call(e, {"hook_event_name": "UserPromptSubmit", "session_id": "s1", "prompt": "p"})
    call(e, bash("ls", "a"))
    call(e, bash("ls", "b"))
    assert [w for r in logs(e) if r["event"] == "PostToolBatch" for w in r["ws"]] == [1.0, 2.0]
