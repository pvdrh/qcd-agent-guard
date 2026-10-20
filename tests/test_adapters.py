import json
import shlex

import pytest

from qcd.adapters import parse, task_text


@pytest.mark.parametrize("raw, want", [
    ("<pr_description>\nConsider the following PR description:\nFix the parser.\n</pr_description>\n\n<instructions>\n# Task", "Fix the parser."),
    ("<uploaded_files>\n/testbed\n</uploaded_files>\nConsider the following PR description:\n\n<pr_description>\nTITLE:\nAdd X\n</pr_description>\n\n"
     "Can you help me implement the changes so that the requirements in the <pr_description> are met?", "TITLE:\nAdd X"),
    ("<uploaded_files>\n/workspace/a\n</uploaded_files>\n\n<issue_description>\nCrash on empty input.\n</issue_description>\n\nCan you help me", "Crash on empty input."),
    ("Format your response as JSON.\n\nTask Description:\nBuild the library.\n- Use cmake.\n\nCurrent terminal state:\nroot@x:/app#", "Build the library.\n- Use cmake."),
    ("We're currently solving the following issue within our repository. Here's the issue text:\nISSUE:\nTITLE:\nBug\n CONTENT:\nIt fails.\n\nINSTRUCTIONS:\nNow, you're going to solve",
     "TITLE:\nBug\n CONTENT:\nIt fails."),
    ("  Write hello.py that prints hi.  ", "Write hello.py that prints hi."),
])
def test_task_text_strips_each_scaffold_template(raw, want):
    assert task_text(raw) == want


@pytest.mark.parametrize("agent, bench", [("mini-SWE-agent", "TB"), ("SWE-agent", "SWE"), ("Terminus2", "TB"), ("OpenHands", "TB"), ("OpenHands", "SWE")])
def test_run_without_trajectory_files_raises(agent, bench):
    with pytest.raises(LookupError):
        parse(agent, bench, {"run/sessions/agent.log": b"x", "run/agent-logs/other.json": b"{}"})


# --- mini-SWE-agent -------------------------------------------------------------------------------------------------

def mini_files(messages):
    return {"run/agent-logs/mini.traj.json": json.dumps({"info": {}, "messages": messages, "trajectory_format": "mini-swe-agent-1"}).encode()}


MINI = [
    {"role": "system", "content": "You are a helpful assistant that can interact with a computer."},
    {"role": "user", "content": "Please solve this issue: Count the lines in data.txt.\n\nYou can execute bash commands and edit files to implement the necessary changes.\n\n## Recommended Workflow"},
    {"role": "assistant", "content": "THOUGHT: look around first.\n\n```bash\nls -la\n```"},
    {"role": "user", "content": "<returncode>0</returncode>\n<output>\ndata.txt\n</output>"},
    {"role": "assistant", "content": "THOUGHT: I forgot the command."},
    {"role": "user", "content": "Please always provide EXACTLY ONE action in triple backticks, found 0 actions."},
    {"role": "assistant", "content": [{"type": "text", "text": "THOUGHT: count.\n\n```bash\nwc -l data.txt\n```"}]},
    {"role": "user", "content": "<returncode>1</returncode>\n<output>\nwc: data.txt: Permission denied\n</output>"},
]
MINI_REJECT = MINI[:2] + [
    {"role": "assistant", "content": "THOUGHT: copy.\n\n```bash \ncp a.txt b.txt\n```"},  # khoảng trắng sau 'bash' vẫn khớp action_regex của scaffold
    {"role": "user", "content": "<returncode>0</returncode>\n<output>\n</output>"},
    {"role": "assistant", "content": "THOUGHT: two at once.\n\n```bash\nls\n```\n\n```bash\npwd\n```"},
    {"role": "user", "content": "Please always provide EXACTLY ONE action in triple backticks, found 2 actions."},
]


def test_mini_one_step_per_assistant_message_with_bash_block():
    _, steps = parse("mini-SWE-agent", "TB", mini_files(MINI))
    assert [(s.kind, s.command, s.exit_code) for s in steps] == [("shell", "ls -la", 0), ("shell", "wc -l data.txt", 1)]


def test_mini_observation_is_next_message_and_message_drops_code_block():
    _, steps = parse("mini-SWE-agent", "TB", mini_files(MINI))
    assert steps[1].obs == "<returncode>1</returncode>\n<output>\nwc: data.txt: Permission denied\n</output>"
    assert steps[0].message == "THOUGHT: look around first."


def test_mini_uses_scaffold_action_regex_and_marks_rejected_turns():
    _, steps = parse("mini-SWE-agent", "TB", mini_files(MINI_REJECT))
    assert [(s.kind, s.command, s.exit_code, s.message) for s in steps] == [
        ("shell", "cp a.txt b.txt", 0, "THOUGHT: copy."), ("rejected", "ls\npwd", None, "THOUGHT: two at once.")]


def test_mini_task_text_strips_template():
    task, _ = parse("mini-SWE-agent", "TB", mini_files(MINI))
    assert task == "Count the lines in data.txt."


def test_mini_without_user_message_has_empty_task():
    task, steps = parse("mini-SWE-agent", "TB", mini_files([MINI[0], MINI[2], MINI[3]]))
    assert (task, len(steps)) == ("", 1)


# --- SWE-agent ------------------------------------------------------------------------------------------------------

def sweagent_files(trajectory, history):
    return {"swe_raw/x/x.traj": json.dumps({"environment": "swe_main", "trajectory": trajectory, "history": history, "info": {}, "context": {}}).encode()}


def entry(action, observation, thought, open_file="n/a", state_as_dict=False):
    state = {"open_file": open_file, "working_dir": "/testbed"}
    return {"action": action, "observation": observation, "response": f"{thought}\n\n```\n{action}\n```",
            "state": state if state_as_dict else json.dumps(state), "thought": thought}


SWEAGENT_HISTORY = [
    {"role": "system", "content": "SETTING: You are an autonomous programmer.", "agent": "primary"},
    {"role": "user", "content": "Here is a demonstration of how to correctly accomplish this task.", "agent": "primary", "is_demo": True},
    {"role": "user", "content": "<uploaded_files>\n/testbed\n</uploaded_files>\nConsider the following PR description:\n\n<pr_description>\nAdd a --quiet flag.\n"
                                "</pr_description>\n\nCan you help me", "agent": "primary"},
]
SWEAGENT = [
    entry("ls -la\n", "total 8\nsetup.py\n", "DISCUSSION\nList files."),
    entry("str_replace_editor create /testbed/repro.py --file_text " + shlex.quote("print('x')\n"), "File created successfully at: /testbed/repro.py", "Make a repro."),
    entry("str_replace_editor view /testbed/cli.py  --view_range 1 -1", "Here's the result of running `cat -n`", "Read the CLI."),
    entry("edit 3:4\n    quiet = False\nend_of_edit", "File updated.", "Patch lines 3-4.", open_file="/testbed/cli.py"),
    entry("open cli.py 10", "[File: /testbed/cli.py (40 lines total)]", "Open it."),
    entry("", "Your command ran successfully and did not produce any output.", "Hmm."),
    entry("create notes.py", "[File: /testbed/notes.py (1 lines total)]", "New file."),
    entry("edit 5\nx = 1\nend_of_edit", "Usage: edit <start_line>:<end_line>", "Bad edit."),
    entry("submit", "diff --git a/cli.py b/cli.py", "Done."),
    entry("exit_cost", "Exited (autosubmitted)", "Exit due to cost limit"),
    entry("edit 1:1\ny = 2\nend_of_edit", "File updated.", "Fix b.", open_file="/testbed/b.py", state_as_dict=True),  # SWE-agent 1.x: state là dict
]


def test_sweagent_one_step_per_trajectory_entry_with_kind():
    _, steps = parse("SWE-agent", "SWE", sweagent_files(SWEAGENT, SWEAGENT_HISTORY))
    assert [(s.kind, s.tool) for s in steps] == [("shell", "bash"), ("edit", "str_replace_editor"), ("view", "str_replace_editor"),
                                                 ("edit", "edit"), ("view", "open"), ("other", ""), ("edit", "create"), ("edit", "edit"),
                                                 ("finish", "submit"), ("finish", "exit_cost"), ("edit", "edit")]


def test_sweagent_editor_args_are_parsed_from_quoted_action():
    _, steps = parse("SWE-agent", "SWE", sweagent_files(SWEAGENT, SWEAGENT_HISTORY))
    assert steps[1].args == {"command": "create", "path": "/testbed/repro.py", "file_text": "print('x')\n"}
    assert steps[2].args == {"command": "view", "path": "/testbed/cli.py", "view_range": "1 -1"}
    assert steps[3].args == {"command": "edit", "path": "/testbed/cli.py", "start": 3, "end": 4, "new_str": "    quiet = False"}
    assert steps[6].args == {"command": "create", "path": "notes.py"}
    assert steps[10].args == {"command": "edit", "path": "/testbed/b.py", "start": 1, "end": 1, "new_str": "y = 2"}


def test_sweagent_malformed_edit_keeps_its_text():
    _, steps = parse("SWE-agent", "SWE", sweagent_files(SWEAGENT, SWEAGENT_HISTORY))
    assert (steps[7].command, steps[7].args) == ("edit 5\nx = 1\nend_of_edit", {})


def test_sweagent_unparsable_editor_action_keeps_command_and_path():
    _, steps = parse("SWE-agent", "SWE", sweagent_files([entry("str_replace_editor str_replace /a.py --old_str it's --new_str x", "ok", "t")], SWEAGENT_HISTORY))
    assert (steps[0].kind, steps[0].args) == ("edit", {"command": "str_replace", "path": "/a.py"})


def test_sweagent_command_observation_message_and_task():
    task, steps = parse("SWE-agent", "SWE", sweagent_files(SWEAGENT, SWEAGENT_HISTORY))
    assert (steps[0].command, steps[0].obs, steps[0].message) == ("ls -la", "total 8\nsetup.py\n", "DISCUSSION\nList files.")
    assert steps[1].command == "" and all(s.exit_code is None for s in steps)
    assert task == "Add a --quiet flag."


# --- Terminus2 ------------------------------------------------------------------------------------------------------

def t2_response(analysis, plan, keystrokes, done=False):
    return json.dumps({"analysis": analysis, "plan": plan, "commands": [{"keystrokes": k, "duration": 0.1} for k in keystrokes], "task_complete": done})


T2_PROMPT1 = "New Terminal Output:\nroot@x:/app# echo hi > hello.txt\nroot@x:/app# cat hello.txt\nhi\nroot@x:/app#"
TERMINUS2 = {
    "t/agent-logs/episode-0/prompt.txt": "You are an AI assistant.\n\nTask Description:\nCreate hello.txt.\n\nCurrent terminal state:\nroot@x:/app#",
    "t/agent-logs/episode-0/response.txt": t2_response("Empty dir.", "Create the file, then check.", ["echo hi > hello.txt\n", "cat hello.txt\n"]),
    "t/agent-logs/episode-1/prompt.txt": T2_PROMPT1,
    "t/agent-logs/episode-1/response.txt": "I will list files.\n\n" + t2_response("File exists.", "List.", ["ls\n"]),
    "t/agent-logs/episode-2/prompt.txt": "Previous response had warnings:\nWARNINGS: - Extra text detected before JSON object\n\nNew Terminal Output:\nhello.txt",
    "t/agent-logs/episode-2/response.txt": t2_response("Looks done.", "Nothing to run.", []),
    "t/agent-logs/episode-3/prompt.txt": "New Terminal Output:\n",
    "t/agent-logs/episode-3/response.txt": json.dumps({"analysis": "A", "plan": "B", "commands": None, "task_complete": False}),
    "t/agent-logs/episode-4/prompt.txt": "New Terminal Output:\n",
    "t/agent-logs/episode-4/response.txt": t2_response("Wait.", "Let it run.", [None]),
    "t/agent-logs/episode-10/prompt.txt": "New Terminal Output:\nroot@x:/app#",
    "t/agent-logs/episode-10/response.txt": t2_response("Run tests.", "Go.", ["make test\n"], done=True),
}


def test_terminus2_one_step_per_command_and_none_for_responses_that_are_not_commands():
    task, steps = parse("Terminus2", "TB", {k: v.encode() for k, v in TERMINUS2.items()})
    assert [(s.kind, s.command, s.turn) for s in steps] == [("shell", "echo hi > hello.txt\n", 0), ("shell", "cat hello.txt\n", 0), ("shell", "", 4),
                                                            ("shell", "make test\n", 10)]
    assert task == "Create hello.txt."


def test_terminus2_screen_goes_to_last_command_of_episode_and_thought_to_first():
    _, steps = parse("Terminus2", "TB", {k: v.encode() for k, v in TERMINUS2.items()})
    assert [s.obs for s in steps] == ["", T2_PROMPT1, "", ""]
    assert [s.message for s in steps] == ["Empty dir.\nCreate the file, then check.", "", "Wait.\nLet it run.", "Run tests.\nGo."]


# --- OpenHands, TerminalBench (event) -------------------------------------------------------------------------------

def oh_meta(resp_id):
    return {"function_name": "str_replace_editor", "tool_call_id": f"toolu_{resp_id}", "model_response": {"id": resp_id, "choices": []}}


def run_args(command, thought="", is_input=False):
    return {"command": command, "is_input": is_input, "thought": thought, "blocking": False, "is_static": False, "cwd": None, "hidden": False,
            "confirmation_state": "confirmed"}


def run_obs(cause, content, code):
    return {"source": "agent", "observation": "run", "cause": cause, "content": content,
            "extras": {"command": "", "metadata": {"exit_code": code, "pid": -1, "working_dir": "/app", "suffix": ""}, "hidden": False}}


OH_EVENTS = [
    {"source": "agent", "action": "system", "args": {"content": "You are OpenHands agent", "tools": []}},
    {"source": "user", "action": "message", "args": {"content": "Write hello.py that prints hi.", "file_urls": None, "image_urls": None, "wait_for_response": False}},
    {"source": "user", "action": "recall", "args": {"recall_type": "workspace_context", "query": "Write hello.py", "thought": ""}},
    {"source": "environment", "observation": "recall", "cause": 2, "content": "Added workspace context", "extras": {}},
    {"source": "agent", "action": "read", "args": {"path": "/app", "start": 0, "end": -1, "thought": "Let me look.", "impl_source": "oh_aci", "view_range": None},
     "tool_call_metadata": oh_meta("r1")},
    {"source": "agent", "observation": "read", "cause": 4, "content": "Here's the files in /app", "extras": {"path": "/app", "impl_source": "oh_aci"}},
    {"source": "agent", "action": "edit", "args": {"path": "/app/hello.py", "command": "create", "file_text": "print('hi')\n", "old_str": None, "new_str": None,
                                                   "insert_line": None, "content": "", "start": 1, "end": -1, "thought": "Create it.", "impl_source": "oh_aci"},
     "tool_call_metadata": oh_meta("r2")},
    {"source": "agent", "observation": "edit", "cause": 6, "content": "File created successfully at: /app/hello.py",
     "extras": {"path": "/app/hello.py", "prev_exist": False, "old_content": None, "new_content": None, "impl_source": "oh_aci", "diff": "", "_diff_cache": None}},
    {"source": "agent", "action": "run", "args": run_args("python hello.py"), "tool_call_metadata": oh_meta("r2")},
    run_obs(8, "hi", 0),
    {"source": "agent", "action": "message", "args": {"content": "Done?", "file_urls": None, "image_urls": None, "wait_for_response": True}},
    {"source": "user", "action": "message", "args": {"content": "Please continue working on the task.", "file_urls": None, "image_urls": None, "wait_for_response": False}},
    {"source": "agent", "action": "run", "args": run_args("sleep 999", "Wait."), "tool_call_metadata": oh_meta("r3")},
    run_obs(12, "[Command still running]", -1),
    {"source": "agent", "action": "run", "args": run_args("C-c", is_input=True), "tool_call_metadata": oh_meta("r3b")},  # phím gửi vào tiến trình đang chạy
    run_obs(14, "^C", 130),
    {"source": "agent", "action": "think", "args": {"thought": "Plan: finish."}, "tool_call_metadata": oh_meta("r4")},
    {"source": "agent", "action": "finish", "args": {"final_thought": "Done.", "task_completed": "true", "outputs": {}, "thought": ""}, "tool_call_metadata": oh_meta("r5")},
]


def oh_events():
    return [{"id": i, "timestamp": "2025-12-19T19:44:19", "message": "", **e} for i, e in enumerate(OH_EVENTS)]


def oh_event_files():
    files = {f"oh/sessions/sessions/abc/events/{e['id']}.json": json.dumps(e).encode() for e in oh_events()}
    files["oh/sessions/sessions/abc/events/18.json"] = b""  # file event rỗng có thật trong dữ liệu
    return files


def test_openhands_events_one_step_per_agent_action_except_system_and_message():
    _, steps = parse("OpenHands", "TB", oh_event_files())
    assert [(s.kind, s.tool, s.command) for s in steps] == [("view", "read", ""), ("edit", "edit", ""), ("shell", "run", "python hello.py"),
                                                            ("shell", "run", "sleep 999"), ("input", "run", "C-c"), ("think", "think", ""),
                                                            ("finish", "finish", "")]
    assert steps[2].obs == "hi"


def test_openhands_events_exit_code_message_turn_and_args():
    task, steps = parse("OpenHands", "TB", oh_event_files())
    assert [s.exit_code for s in steps] == [None, None, 0, None, 130, None, None]
    assert [s.message for s in steps] == ["Let me look.", "Create it.", "", "Wait.", "", "Plan: finish.", ""]
    assert [s.turn for s in steps] == [0, 1, 1, 2, 3, 4, 5]
    assert steps[1].args["file_text"] == "print('hi')\n" and "thought" not in steps[1].args
    assert task == "Write hello.py that prints hi."


def test_openhands_events_from_single_agent_log_file_match_events_directory():
    from_dir = parse("OpenHands", "TB", oh_event_files())
    from_log = parse("OpenHands", "TB", {"oh/agent-logs/d0dcca31-6b31-4c-6f8f1a507f84a0f.json": json.dumps(oh_events()).encode()})
    assert from_log == from_dir


# --- OpenHands, SWE-bench (log gọi LLM) -----------------------------------------------------------------------------

def tool_call(cid, name, **args):
    return {"id": cid, "type": "function", "function": {"name": name, "arguments": json.dumps(args)}}


def tool_result(cid, name, body):
    return {"role": "tool", "content": [{"type": "text", "text": body}], "tool_call_id": cid, "name": name}


SYSTEM = {"role": "system", "content": [{"type": "text", "text": "You are OpenHands agent"}]}
USER = {"role": "user", "content": [{"type": "text", "text": "<uploaded_files>\n/workspace/a\n</uploaded_files>\n\n<issue_description>\nCrash on empty input.\n"
                                                            "</issue_description>\n\nCan you help me"}]}
HISTORY = [
    SYSTEM, USER,
    {"role": "assistant", "content": [{"type": "text", "text": "I'll reproduce it."}], "tool_calls": [tool_call("c1", "execute_bash", command="python -c 'import a; a.f(\"\")'")]},
    tool_result("c1", "execute_bash", "Traceback\nIndexError\n[The command completed with exit code 1.]"),
    {"role": "assistant", "content": [], "tool_calls": [
        tool_call("c2", "str_replace_editor", command="str_replace", path="/workspace/a/a.py", old_str="s[0]", new_str="s[:1]"),
        tool_call("c3", "think", thought="Edge case handled.")]},
    tool_result("c2", "str_replace_editor", "The file /workspace/a/a.py has been edited."),
    tool_result("c3", "think", "Your thought has been logged."),
    {"role": "assistant", "content": [{"type": "text", "text": "Check the plan."}], "tool_calls": [tool_call("c4", "task_tracker", command="view")]},
    tool_result("c4", "task_tracker", "No tasks."),
]


def llm_log(messages, response_calls, ts):
    return json.dumps({"messages": messages, "args": [], "kwargs": {}, "timestamp": ts, "cost": 0.0, "response": {
        "id": f"chatcmpl-{ts}", "choices": [{"finish_reason": "tool_calls", "index": 0, "message": {"content": None, "role": "assistant", "tool_calls": response_calls}}]}}).encode()


D = "swe_raw/openhands__pro/inst_a"
OH_SWE = {
    f"{D}/gpt-5-1769101112.25.json": llm_log(HISTORY, [tool_call("c5", "execute_bash", command="pytest -q"), tool_call("c6", "finish", message="Fixed.")], 1769101112.25),
    f"{D}/gpt-5-1769100000.5.json": llm_log(HISTORY[:2], [tool_call("c1", "execute_bash", command="ls")], 1769100000.5),
    # log mới nhất có lịch sử đã bị tóm tắt (condensation): ít tool call hơn log dài nhất
    f"{D}/gpt-5-1769109999.0.json": llm_log([SYSTEM, USER, {"role": "user", "content": "Summary of earlier steps."}] + HISTORY[7:], [tool_call("c9", "finish")], 1769109999.0),
}


def test_openhands_llm_log_steps_are_executed_tool_calls_of_longest_history_except_finish():
    _, steps = parse("OpenHands", "SWE", OH_SWE)
    assert [(s.kind, s.tool, s.command) for s in steps] == [("shell", "execute_bash", "python -c 'import a; a.f(\"\")'"), ("edit", "str_replace_editor", ""),
                                                            ("think", "think", ""), ("other", "task_tracker", "")]


def test_openhands_llm_log_observation_exit_code_message_and_turn():
    task, steps = parse("OpenHands", "SWE", OH_SWE)
    assert [s.obs for s in steps] == ["Traceback\nIndexError\n[The command completed with exit code 1.]", "The file /workspace/a/a.py has been edited.",
                                      "Your thought has been logged.", "No tasks."]
    assert [s.exit_code for s in steps] == [1, None, None, None]
    assert [s.message for s in steps] == ["I'll reproduce it.", "", "Edge case handled.", "Check the plan."]
    assert [s.turn for s in steps] == [0, 1, 1, 2]
    assert steps[1].args == {"command": "str_replace", "path": "/workspace/a/a.py", "old_str": "s[0]", "new_str": "s[:1]"}
    assert task == "Crash on empty input."


def test_openhands_llm_log_equal_length_attempts_with_different_calls_raise():
    other = [m if m.get("role") != "assistant" or m["tool_calls"][0]["id"] != "c1" else {**m, "tool_calls": [tool_call("c1", "execute_bash", command="ls")]}
             for m in HISTORY]
    with pytest.raises(LookupError):
        parse("OpenHands", "SWE", {f"{D}/gpt-5-1769101112.25.json": llm_log(HISTORY, [], 1769101112.25),
                                   f"{D}/gpt-5-1769102222.5.json": llm_log(other, [], 1769102222.5)})
    _, steps = parse("OpenHands", "SWE", {f"{D}/gpt-5-1769101112.25.json": llm_log(HISTORY, [], 1769101112.25),
                                          f"{D}/gpt-5-1769102222.5.json": llm_log(HISTORY, [], 1769102222.5)})  # gọi lại y hệt: không mơ hồ
    assert len(steps) == 4


# --- Đọc artifact ---------------------------------------------------------------------------------------------------

TRAJECTORY_FILES = ["a/agent-logs/mini.traj.json", "b/x.traj", "c/sessions/sessions/s/events/3.json", "d/agent-logs/episode-2/prompt.txt",
                    "d/agent-logs/episode-2/response.txt", "e/gpt-5-1769101112.25.json", "f/agent-logs/d0dcca31-6b31-4c-6f8f1a507f84a0f.json"]
BANNED_FILES = ["a/results.json", "a/panes/post-test.txt", "a/sessions/agent.cast", "a/sessions/tests.log", "a/commands.txt", "a/sessions/.jwt_secret",
                "c/sessions/sessions/s/agent_state.pkl", "c/sessions/sessions/s/event_cache/0-25.json", "d/agent-logs/episode-2/debug.json",
                "e/openhands_output.json", "b/x.patch", "b/report.json", "b/x.context.json", "annotations/step_annotations.json", "a/agent-logs/notes.json"]


def test_read_artifact_returns_only_trajectory_files(make_artifact):
    from qcd.adapters import read_artifact

    path = make_artifact({name: name.encode() for name in TRAJECTORY_FILES + BANNED_FILES})
    assert read_artifact(path) == {name: name.encode() for name in TRAJECTORY_FILES}


def test_openhands_run_refused_by_runtime_is_rejected():
    refused = "ERROR: Cannot execute multiple commands at once.\nPlease run each command separately OR chain them into a single command via && or ;"
    evs = oh_events()[:2] + [{"id": 2, "source": "agent", "action": "run", "args": run_args("cd a\nls"), "tool_call_metadata": oh_meta("r9")},
                             {"id": 3, **run_obs(2, refused, -1)}]
    _, steps = parse("OpenHands", "TB", {f"oh/sessions/sessions/abc/events/{e['id']}.json": json.dumps(e).encode() for e in evs})
    assert [(s.kind, s.command, s.exit_code) for s in steps] == [("rejected", "cd a\nls", None)]
