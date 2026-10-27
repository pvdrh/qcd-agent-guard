import fnmatch
import json

from qcd import tb2


def test_session_patterns_never_match_outcome_files():
    base = f"{tb2.JOB}/t__abc"
    outcome = [f"{base}/verifier/reward.txt", f"{base}/result.json", f"{base}/exception.txt", f"{base}/agent/claude-code.txt",
               f"{tb2.JOB}/result.json"]
    never = outcome + [f"{base}/verifier/ctrf.json", f"{base}/verifier/test-stdout.txt"]
    assert not any(fnmatch.fnmatch(p, pat) for p in never for pat in tb2.PATTERNS["sessions"])
    assert all(any(fnmatch.fnmatch(p, pat) for pat in tb2.PATTERNS["outcomes"]) for p in outcome)  # claude-code.txt có sự kiện result cuối (I2)


def test_session_patterns_match_main_and_subagent_sessions():
    base = f"{tb2.JOB}/t__abc/agent/sessions/projects/-app"
    for p in (f"{base}/u1.jsonl", f"{base}/u1/subagents/agent-1.jsonl"):
        assert any(fnmatch.fnmatch(p, pat) for pat in tb2.PATTERNS["sessions"])


def _write(path, recs):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join((r if isinstance(r, str) else json.dumps(r)) + "\n" for r in recs), encoding="utf-8")


def _use(i, name, mid):
    return {"type": "assistant", "message": {"id": mid, "content": [{"type": "tool_use", "id": i, "name": name, "input": {}}]}}


def _res(i, text, err=True):
    return {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": i, "content": text, "is_error": err}]}}


def test_main_sessions_sorted_by_first_timestamp_then_name(tmp_path):
    s = tmp_path / "t__x/agent/sessions/projects/-app"
    _write(s / "a.jsonl", [{"type": "user", "timestamp": "2026-02-06T14:00:00Z", "message": {"content": "p2"}}])
    _write(s / "b.jsonl", [{"type": "summary"}, {"type": "user", "timestamp": "2026-02-06T13:00:00Z", "message": {"content": "p1"}}])
    _write(s / "c.jsonl", [{"type": "user", "message": {"content": "p3"}}])
    assert [p.name for p in tb2.main_sessions(tmp_path / "t__x")] == ["b.jsonl", "a.jsonl", "c.jsonl"]


def test_structure_counts_without_outcomes(tmp_path):
    t = tmp_path / "adaptive-rejection-sampler__QNJBynP"
    s = t / "agent/sessions/projects/-app"
    _write(s / "u1.jsonl", [
        {"type": "user", "timestamp": "2026-02-06T13:10:00Z", "version": "2.1.0", "message": {"content": "task"}},
        _use("a", "Bash", "m1"), _res("a", "<tool_use_error>x</tool_use_error>"),  # bị chặn: giữ làm step lỗi
        _use("b", "Bash", "m2"), _res("b", "Permission for this tool use was denied."),  # bị từ chối quyền: giữ
        _use("c", "Bash", "m3"), _res("c", "The user doesn't want to proceed with this tool use."),  # bị ngắt: bỏ
        _use("d", "Bash", "m4"), _res("d", "Command timed out after 2m"),  # lỗi shell không có dòng Exit code
        _use("e", "Edit", "m5"), _res("e", "Edit failed"),  # lỗi giữ lại mà văn bản không đánh dấu
        '{"type": "user", "isCompactSummary": true, "message": {"content": "This session is being continued..."}}',
        _use("f", "Read", "m6")])  # không có kết quả
    _write(s / "u2.jsonl", [{"type": "user", "timestamp": "2026-02-06T13:20:00Z", "message": {"content": "again"}},
                            _use("g", "Bash", "m7"), _res("g", "ok", err=False)])
    _write(s / "u1/subagents/agent-1.jsonl", [{**_use("z", "Glob", "q"), "isSidechain": True}, {**_res("z", "x.py", err=False), "isSidechain": True}])
    _write(s / "u1/subagents/agent-2.jsonl", ["{hỏng"])
    st = tb2.structure(t)
    assert (st["task_name"], st["parse_error"], st["sub_parse_error"], st["has_session"]) == ("adaptive-rejection-sampler", "", "JSONDecodeError", True)
    assert (st["n_main_files"], st["n_runs"], st["n_batches"], st["n_calls"], st["n_no_result"], st["n_compact"]) == (2, 2, 5, 7, 1, 1)
    assert (st["n_rejected"], st["n_validation"], st["n_permission"], st["n_interrupted"]) == (3, 1, 1, 1)
    assert json.loads(st["validation_tools"]) == {"Bash": 1} and json.loads(st["errors_kept"]) == {"Bash": 1, "Edit": 1}
    assert st["n_shell_err_noexit"] == 1 and json.loads(st["shell_noexit_heads"]) == {"Command timed out after 0m": 1}  # chữ số → 0 (N3)
    assert (st["n_sub_files"], st["n_sub_batches"], st["n_sub_calls"], st["n_dup_tool_use"]) == (2, 1, 1, 0)
    assert st["versions"] == "2.1.0"


def test_main_runs_keep_first_tool_use_id_across_files(tmp_path):
    # N4, New-1: file resume chép lại lịch sử (kể cả prompt không có tool call); tool_use_id đã có ở file trước bị bỏ, run mất hết lô vì vậy
    # cũng bị bỏ, và run không có lô đứng trước run đầu tiên có tool_use_id mới của file sau cũng bị bỏ
    s = tmp_path / "t__x/agent/sessions/projects/-app"
    first = [{"type": "user", "timestamp": "2026-02-06T13:00:00Z", "message": {"content": "hi"}}, {"type": "user", "message": {"content": "p1"}},
             _use("a", "Bash", "m1"), _res("a", "ok", err=False)]
    _write(s / "u1.jsonl", first)
    _write(s / "u2.jsonl", [*first, {"type": "user", "message": {"content": "p2"}}, _use("b", "Bash", "m2"), _res("b", "ok", err=False)])
    runs, dup = tb2.main_runs(tmp_path / "t__x")
    assert dup == 1 and [(r["prompt"], [c["tool_use_id"] for b in r["batches"] for c in b]) for r in runs] == [("hi", []), ("p1", ["a"]), ("p2", ["b"])]
    st = tb2.structure(tmp_path / "t__x")
    assert (st["n_dup_tool_use"], st["n_runs"]) == (1, 3)


def test_exception_type_from_result_json_then_traceback():
    # Harbor ghi exception.txt bằng traceback.format_exc(); AgentTimeoutError raise "from" asyncio.TimeoutError
    tb = ("Traceback (most recent call last):\n  File \"x.py\", line 1, in run\n    await f()\nasyncio.exceptions.TimeoutError\n\n"
          "The above exception was the direct cause of the following exception:\n\nTraceback (most recent call last):\n"
          "  File \"t.py\", line 9, in _run_agent_phase\n    raise AgentTimeoutError(\n"
          "harbor.trial.errors.AgentTimeoutError: Agent execution timed out after 900.0 seconds\n")
    assert tb2.exception_type(None, tb) == "AgentTimeoutError"
    assert tb2.exception_type('{"exception_info": {"exception_type": "AgentTimeoutError"}}', "garbage") == "AgentTimeoutError"
    assert tb2.exception_type('{"exception_info": null}', None) is None
    assert tb2.exception_type(None, "  \n") is None
    assert tb2.exception_type(None, "no type line here") == "unknown"
    assert tb2.exception_type(None, "AgentTimeoutError('Agent execution timed out')") == "AgentTimeoutError"  # dạng repr (M8)


def test_classify_rules_g1():
    assert tb2.classify("1", None) == ("S", "")
    assert tb2.classify("1.0\n", "AgentTimeoutError") == ("S", "")
    assert tb2.classify("0", None) == ("F", "")
    assert tb2.classify("0", "AgentTimeoutError") == ("F", "")
    assert tb2.classify("0", "VerifierTimeoutError") == (None, "infra_exception")
    assert tb2.classify(None, None) == (None, "no_reward")
    assert tb2.classify("0.5", None) == (None, "reward_not_01")
