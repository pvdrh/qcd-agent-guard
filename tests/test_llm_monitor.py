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


def test_is_peak_matches_deepseek_windows():
    from datetime import datetime, timezone
    from qcd.llm_monitor import is_peak
    t = lambda d, h, m=0: datetime(2026, 11, d, h, m, tzinfo=timezone.utc)  # 2026-11-03 là thứ Ba, 2026-11-07 là thứ Bảy
    assert is_peak(t(3, 8)) and is_peak(t(3, 3, 59)) and is_peak(t(3, 1))
    assert not is_peak(t(3, 10)) and not is_peak(t(3, 4)) and not is_peak(t(3, 0, 59)) and not is_peak(t(7, 8))


def test_usd_offpeak_from_usage():
    from qcd.llm_monitor import usd
    u = {"prompt_cache_hit_tokens": 1_000_000, "prompt_cache_miss_tokens": 1_000_000, "completion_tokens": 1_000_000}
    assert abs(usd(u) - (0.003 + 0.15 + 0.6)) < 1e-12


def test_out_path_tag_keeps_default():
    from qcd.llm_monitor import out_path
    assert out_path("m").parent.name == "m-v1" and out_path("m", "retest").parent.name == "m-v1-retest"


def _fake_score(monkeypatch, tmp_path, budget, hard, n_runs=3, T=3):
    import asyncio
    import io
    import json as js
    from qcd import llm_monitor as lmon
    calls = []

    async def fake(session, key, model, messages, tries=12):
        calls.append(1)
        return {"choices": [{"message": {"content": "50"}}], "model": "x", "usage": {"prompt_cache_miss_tokens": 1_000_000 / 0.15}}  # 1 USD

    monkeypatch.setattr(lmon, "call", fake)
    monkeypatch.setattr(lmon, "is_peak", lambda t: False)
    runs = [{"traj_id": f"r{i}", "task": "t", "steps": _steps(T)} for i in range(n_runs)]
    fh = io.StringIO()
    spent = asyncio.run(lmon.score_runs(runs, "m", 1, set(), fh, "k", budget=budget, hard=hard))
    return [js.loads(x) for x in fh.getvalue().splitlines()], spent


def test_budget_stops_scheduling_new_runs(monkeypatch, tmp_path):
    lines, spent = _fake_score(monkeypatch, tmp_path, budget=2, hard=None)
    assert {d["traj_id"] for d in lines} == {"r0"} and len(lines) == 3 and abs(spent - 3) < 1e-9  # r0 chạy hết; r1, r2 không bắt đầu


def test_hard_cap_stops_mid_run(monkeypatch, tmp_path):
    lines, spent = _fake_score(monkeypatch, tmp_path, budget=None, hard=2)
    assert [(d["traj_id"], d["k"]) for d in lines] == [("r0", 1), ("r0", 2)] and lines[0]["model"] == "x"
