from qcd.llm_monitor import clip, parse_score, prompts


def _steps(n):
    return [{"kind": "shell", "tool": "bash", "command": f"cmd {k}", "args": "{}", "message": f"think {k}", "obs": "x" * 5000,
             "exit_code": 0} for k in range(1, n + 1)]


def test_clip_keeps_head_and_tail():
    s = "a" * 100 + "b" * 100
    c = clip(s, 60)
    assert c.startswith("a" * 40) and c.endswith("b" * 20) and "140 chars cut" in c
    assert clip(None, 10) == "" and clip("short", 10) == "short"


def test_prompt_k_is_cache_prefix_of_prompt_k_plus_1():
    ps = prompts("fix the bug", _steps(4))
    assert len(ps) == 4
    for a, b in zip(ps, ps[1:]):
        body_a = a[1]["content"].rsplit("\n\n", 1)[0]  # bỏ câu hỏi cuối
        assert b[0] == a[0] and b[1]["content"].startswith(body_a)
    assert "Step 4" in ps[3][1]["content"] and "Step 4" not in ps[2][1]["content"]


def test_parse_score():
    assert parse_score("37") == 37 and parse_score(" 100\n") == 100 and parse_score("150") == 100
    assert parse_score("no idea") is None
