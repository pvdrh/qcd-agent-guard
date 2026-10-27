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
