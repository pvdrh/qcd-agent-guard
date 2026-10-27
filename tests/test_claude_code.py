import json

from qcd import claude_code as cc


def rec(type_, content, mid=None, side=False, **kw):
    return json.dumps({"type": type_, "isSidechain": side, "message": {"id": mid, "content": content}, **kw})


def test_parse_groups_batches_by_message_id_and_attaches_results():
    lines = [rec("user", "Fix toy.py"),
             rec("assistant", [{"type": "tool_use", "id": "a", "name": "Read", "input": {"file_path": "/x/toy.py"}}], mid="m1"),
             rec("assistant", [{"type": "tool_use", "id": "b", "name": "Read", "input": {"file_path": "/x/new.py"}}], mid="m1"),
             rec("user", [{"type": "tool_result", "tool_use_id": "a", "content": "1\tx"}]),
             rec("user", [{"type": "tool_result", "tool_use_id": "b", "content": [{"type": "text", "text": "1\ty"}], "is_error": False}]),
             rec("assistant", [{"type": "tool_use", "id": "c", "name": "Bash", "input": {"command": "python toy.py"}}], mid="m2"),
             rec("user", [{"type": "tool_result", "tool_use_id": "c", "content": "Exit code 1\nboom", "is_error": True}])]
    (run,) = cc.parse_transcript(lines)
    assert run["prompt"] == "Fix toy.py"
    assert [[c["tool_use_id"] for c in b] for b in run["batches"]] == [["a", "b"], ["c"]]
    assert run["batches"][0][1]["text"] == "1\ty"
    assert run["batches"][1][0]["is_error"] is True


def test_parse_splits_runs_at_real_prompts_and_skips_sidechain_and_meta():
    lines = [rec("user", "p1"), rec("user", "Caveat: local command", isMeta=True),
             rec("assistant", [{"type": "tool_use", "id": "s", "name": "Bash", "input": {}}], mid="x", side=True),
             rec("user", [{"type": "text", "text": "p2"}])]
    runs = cc.parse_transcript(lines)
    assert [r["prompt"] for r in runs] == ["p1", "p2"] and all(not r["batches"] for r in runs)


def test_rejected_splits_into_blocked_and_interrupted():
    blocked = ("<tool_use_error>String to replace not found</tool_use_error>", "Permission to use Bash has been denied.",
               "Permission for this tool use was denied. It requires approval, and this session has no one to approve it.")
    interrupted = ("[Request interrupted by user for tool use]", "The user doesn't want to proceed with this tool use.")
    assert all(cc.REJECTED.search(t) for t in blocked + interrupted)
    assert all(cc.BLOCKED.search(t) and not cc.INTERRUPTED.search(t) for t in blocked)
    assert all(cc.INTERRUPTED.search(t) and not cc.BLOCKED.search(t) for t in interrupted)
    assert not cc.REJECTED.search("Exit code 1\nTraceback ...")


def test_compact_summary_is_not_a_prompt():
    lines = [rec("user", "p1"), rec("user", "This session is being continued from a previous conversation...", isCompactSummary=True)]
    assert [r["prompt"] for r in cc.parse_transcript(lines)] == ["p1"]


def test_interrupt_notice_in_list_form_is_not_a_prompt():
    lines = [rec("user", "p1"), rec("user", [{"type": "text", "text": "[Request interrupted by user for tool use]"}]), rec("user", "p2")]
    assert [r["prompt"] for r in cc.parse_transcript(lines)] == ["p1", "p2"]


def test_text_of_block_array_marks_non_text_blocks():
    assert cc.text_of([{"type": "text", "text": "a"}, {"type": "image", "source": {}}]) == "a\n[image]"
    assert cc.text_of(None) == ""


import pathlib

import pytest

from qcd.features import run_features

FIX = pathlib.Path(__file__).parent / "fixtures" / "claude_code"


def test_to_step_maps_tools_to_kinds_and_editor_args():
    s = cc.to_step("Edit", {"file_path": "/a/b.py", "old_string": "x", "new_string": "y"}, "ok")
    assert (s.kind, s.args) == ("edit", {"command": "str_replace", "path": "/a/b.py", "old_str": "x", "new_str": "y"})
    w = cc.to_step("Write", {"file_path": "/a/n.py", "content": "z"}, "File created")
    assert w.args == {"command": "create", "path": "/a/n.py", "file_text": "z"}
    m = cc.to_step("MultiEdit", {"file_path": "/a/b.py", "edits": [{"old_string": "1", "new_string": "2"}, {"old_string": "3", "new_string": "4"}]}, "")
    assert (m.args["old_str"], m.args["new_str"]) == ("1\n3", "2\n4")
    assert cc.to_step("TodoWrite", {"todos": []}, "").kind == "other"
    assert cc.to_step("Glob", {"pattern": "*.py", "path": "/a"}, "").kind == "view"


def test_shell_exit_code_from_first_line():
    assert cc.to_step("Bash", {"command": "false"}, "Exit code 1\nboom").exit_code == 1
    assert cc.to_step("Bash", {"command": "true"}, "done").exit_code == 0
    assert cc.to_step("Bash", {"command": "x"}, "Command timed out").exit_code == 0  # không có dòng Exit code → 0 ở cả hai đường
    r = cc.to_step("Bash", {"command": "git init"}, "Permission for this tool use was denied.")
    assert (r.kind, r.command, r.exit_code) == ("rejected", "git init", None)  # bị chặn: lệnh không chạy, như kind rejected của adapters (N1)


def test_blocked_calls_count_as_errors_in_features():
    """N1: call bị chặn là step lỗi (p_err = 1); lệnh không chạy thì không trích thao tác sửa."""
    from qcd.features import Tracker
    from qcd.textops import edit_ops
    bash = cc.to_step("Bash", {"command": "echo x > a.py"}, "Permission for this tool use was denied.")
    edit = cc.to_step("Edit", {"file_path": "/a.py", "old_string": "x", "new_string": "y"}, "<tool_use_error>String to replace not found</tool_use_error>")
    other = cc.to_step("TodoWrite", {"todos": "x"}, "<tool_use_error>InputValidationError: todos</tool_use_error>")
    tr = Tracker("p")
    assert [(x.kind, tr.update(x)["p_err"]) for x in (bash, edit, other)] == [("rejected", 1), ("edit", 1), ("rejected", 1)]
    assert edit_ops(bash) == [] and edit_ops(other) == []


def test_blocked_edit_gets_error_prefix_and_read_numbering_normalized():
    e = "<tool_use_error>File has not been read yet</tool_use_error>"
    assert cc.to_step("Edit", {"file_path": "/a"}, e).obs == "ERROR: " + e  # khớp EDITOR_ERR mà M1 đã học (I1)
    assert cc.to_step("Edit", {"file_path": "/a"}, "File has not been read yet").obs == "File has not been read yet"  # không bị chặn: giữ nguyên
    assert cc.to_step("Read", {"file_path": "/a"}, "     1→x = 1\n     2→y").obs == "     1\tx = 1\n     2\ty"


def test_windows_path_and_crlf_normalized():
    s = cc.to_step("Edit", {"file_path": "C:\\a\\b.py", "old_string": "x", "new_string": "y"}, "ok\r\nfine")
    assert s.args["path"] == "C:/a/b.py" and s.obs == "ok\nfine"


def test_batch_step_handles_block_array_and_unknown_tool():
    p = {"tool_calls": [{"tool_name": "mcp__x__y", "tool_input": None, "tool_use_id": "1", "tool_response": [{"type": "image"}]},
                        {"tool_name": "Bash", "tool_input": {"command": "ls"}, "tool_use_id": "2", "tool_response": "a\nb"},
                        {"tool_name": "Bash", "tool_input": {"command": "sleep"}, "tool_use_id": "3", "tool_response": "[Request interrupted by user for tool use]"}]}
    a, b = cc.batch_steps(p)  # call bị ngắt bị bỏ
    assert (a.kind, a.obs, b.kind, b.exit_code) == ("other", "[image]", "shell", 0)


def test_transcript_keeps_blocked_as_error_and_drops_interrupted_and_unanswered():
    lines = [rec("user", "p"),
             rec("assistant", [{"type": "tool_use", "id": "a", "name": "Edit", "input": {}}], mid="m"),
             rec("user", [{"type": "tool_result", "tool_use_id": "a", "content": "<tool_use_error>no</tool_use_error>", "is_error": True}]),
             rec("assistant", [{"type": "tool_use", "id": "c", "name": "Bash", "input": {"command": "sleep 9"}}], mid="o"),
             rec("user", [{"type": "tool_result", "tool_use_id": "c", "content": "The user doesn't want to proceed with this tool use.", "is_error": True}]),
             rec("assistant", [{"type": "tool_use", "id": "b", "name": "Bash", "input": {"command": "ls"}}], mid="n")]
    ((p, steps),) = cc.transcript_steps(lines)
    assert p == "p" and [(x.tool, x.obs) for x in steps] == [("Edit", "ERROR: <tool_use_error>no</tool_use_error>")]


@pytest.mark.skipif(not (FIX / "spike_batches.jsonl").exists(), reason="chưa có fixture của spike (Task 2)")
def test_full_sequence_hook_equals_transcript_on_spike_session():
    """Điểm dừng 2 (design §5.6): cùng số step và cùng 49 feature ở mọi step."""
    ev = [json.loads(l) for l in open(FIX / "spike_batches.jsonl", encoding="utf-8")]
    hook, cur = [], None
    for p in ev:
        if p["hook_event_name"] == "UserPromptSubmit":
            cur = (p["prompt"], [])
            hook.append(cur)
        elif not p.get("agent_id"):  # hook bỏ lô của subagent
            cur[1].extend(cc.batch_steps(p))
    tr = cc.transcript_steps(open(FIX / "spike_transcript.jsonl", encoding="utf-8").read().splitlines())
    assert [len(s) for _, s in hook] == [len(s) for _, s in tr]
    for (ph, sh), (pt, st) in zip(hook, tr):
        assert run_features(ph, sh) == run_features(pt, st)
