import math
import os

import pytest

from qcd.adapters import Step as S
from qcd.dubey import DUBEY_PY, run_dubey, to_dubey_steps


def test_to_dubey_steps_mapping():
    obs = "a.py\n" * 50
    d = to_dubey_steps("fix bug", [S("shell", "b", "ls -la", message="look", obs=obs)], [0])[0]
    assert d["text"] == "look [shell(ls -la) -> " + obs[:100] + "]" and d["action"] == "tool_call"
    assert d["error"] is False and d["token_logprobs"] == [] and d["logprobs_available"] is False and d["task"] == "fix bug"
    assert d["tool_events"][0]["name"] == "shell" and d["tool_events"][0]["result"] == obs and d["output_tokens"] == 3
    acts = [x["action"] for x in to_dubey_steps("t", [S("think", "think"), S("rejected", "x"), S("finish", "f")], [None] * 3)]
    assert acts == ["plan", "plan", "synthesis"]
    e = to_dubey_steps("t", [S("edit", "x", args={"command": "create", "path": "a.py"}, obs="ERROR: x")], [1])[0]
    assert e["error"] is True and e["text"].startswith("[edit(") and e["tool_events"][0]["is_error"] is True


def _episodes(n, seed):
    import random
    rng = random.Random(seed)
    kinds = [("shell", "ls"), ("shell", "python a.py"), ("view", ""), ("edit", "")]
    out = {}
    for i in range(n):
        steps = [S(k, "x", c, args={"path": f"f{rng.randint(0, 3)}.py"} if not c else {}, message=f"step {j}", obs=f"out {rng.random():.3f}")
                 for j, (k, c) in enumerate(rng.choice(kinds) for _ in range(12))]
        out[f"ep{seed}_{i}"] = to_dubey_steps("task", steps, [rng.random() < 0.2 for _ in steps])
    return out


@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_run_dubey_original_code():
    cfg = {"channels": ["e", "m"], "K": 8, "reservoir_size": 128, "leak_rate": 0.3, "spectral_radius": 0.9, "cusum_k": 0.5}
    out = run_dubey(_episodes(8, 1), _episodes(2, 2), cfg, seed=0)
    assert len(out) == 2
    for o in out.values():
        assert len(o["stat"]) == 12 and all(map(math.isfinite, o["stat"])) and o["stat"][:3] == [0, 0, 0]
        assert len(o["channels"]) == 2 and all(abs(s - max(c[t] for c in o["channels"])) < 1e-9 for t, s in enumerate(o["stat"]))


@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_run_dubey_extended_channel_x_and_errors_surface():
    cfg = {"channels": ["e", "m", "x"], "K": 4, "reservoir_size": 64, "leak_rate": 0.3, "spectral_radius": 0.9, "cusum_k": 0.5}
    out = run_dubey(_episodes(8, 3), _episodes(1, 4), cfg, seed=1)
    assert all(len(o["channels"]) == 3 and len(o["stat"]) == 12 for o in out.values())
    with pytest.raises(RuntimeError, match="K must be >= 1"):  # lỗi trong venv phải hiện stderr, không chỉ exit code
        run_dubey(_episodes(8, 3), _episodes(1, 4), {**cfg, "K": 0}, seed=1)
    with pytest.raises(RuntimeError, match="kênh"):  # V24: stderr có ký tự ngoài ASCII vẫn đọc được
        run_dubey(_episodes(8, 3), _episodes(1, 4), {**cfg, "channels": ["kênh"]}, seed=1)


CFG = {"channels": ["e", "m"], "K": 4, "reservoir_size": 64, "leak_rate": 0.3, "spectral_radius": 0.9, "cusum_k": 0.5}
PINNED = "a18de8c"  # commit code mà Phần B ghim


@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_run_dubey_does_not_depend_on_fit_order():
    """V23: tác giả tách 85/15 theo vị trí trong list; thứ tự dict của caller không được đổi kết quả."""
    fit = _episodes(20, 1)
    assert run_dubey(fit, _episodes(2, 2), CFG, seed=0) == run_dubey(dict(reversed(fit.items())), _episodes(2, 2), CFG, seed=0)


@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_run_dubey_checks_pinned_commit(monkeypatch):
    """V22: code của tác giả phải đúng commit đã ghim và cây làm việc sạch."""
    from qcd import dubey
    monkeypatch.setattr(dubey, "DUBEY_COMMIT", "0" * 40)
    with pytest.raises(RuntimeError, match="commit"):
        run_dubey(_episodes(8, 3), _episodes(1, 4), CFG, seed=0)


def test_to_dubey_steps_gives_python_bools():
    """V25: errs dạng mảng numpy vẫn cho bool Python (json.dump được)."""
    import json
    import numpy as np
    d = to_dubey_steps("t", [S("shell", "b", "ls", obs="x")] * 3, np.array([0.0, 1.0, np.nan]))
    assert [x["error"] for x in d] == [False, True, False] and json.dumps(d)


@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_batch_equals_single_jobs():
    """Một lần gọi nhiều job (dùng chung Episode, monitor chạy nối tiếp) cho đúng số của từng job gọi riêng (design P3 D7)."""
    from qcd.dubey import run_dubey_batch
    fit, score = _episodes(20, 1), _episodes(3, 2)
    jobs = [{"config": CFG, "seed": 0}, {"config": {**CFG, "channels": ["e", "m", "x"], "K": 2}, "seed": 3}]
    for job, got in zip(jobs, run_dubey_batch(fit, score, jobs, True)):
        want = run_dubey(fit, score, job["config"], job["seed"])
        for k, w in want.items():
            g = got["runs"][k]
            assert max(abs(a - b) for a, b in zip(g["stat"], w["stat"])) <= 1e-12 and len(g["stat"]) == len(w["stat"])
            assert all(max(abs(a - b) for a, b in zip(gc, wc)) <= 1e-12 for gc, wc in zip(g["channels"], w["channels"]))


@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_batch_runner_matches_pinned_runner(tmp_path):
    """Runner theo lô cho cùng số với runner ở commit Phần B ghim (a18de8c), 1 job có kênh."""
    import json
    import subprocess
    from pathlib import Path
    from qcd.dubey import DUBEY_REPO, THREADS_1
    root = Path(__file__).resolve().parents[1]
    old = tmp_path / "old_runner.py"
    old.write_text(subprocess.run(["git", "show", f"{PINNED}:qcd/dubey_runner.py"], capture_output=True, text=True, encoding="utf-8",
                                  cwd=root, check=True).stdout, encoding="utf-8")
    fit, score = _episodes(20, 1), _episodes(3, 2)
    req, resp = tmp_path / "req.json", tmp_path / "resp.json"
    req.write_text(json.dumps({"repo": DUBEY_REPO, "fit": fit, "score": score, "config": CFG, "seed": 0}), encoding="utf-8")
    subprocess.run([DUBEY_PY, "-I", "-X", "utf8", str(old), str(req), str(resp)], check=True, capture_output=True,
                   env={**os.environ, **THREADS_1})
    want, got = json.loads(resp.read_text(encoding="utf-8")), run_dubey(fit, score, CFG, 0)
    assert sorted(got) == sorted(want)
    for k, w in want.items():
        assert len(got[k]["stat"]) == len(w["stat"]) and max(abs(a - b) for a, b in zip(got[k]["stat"], w["stat"])) <= 1e-12
        assert len(got[k]["channels"]) == len(w["channels"])
        assert all(len(g) == len(c) and max(abs(a - b) for a, b in zip(g, c)) <= 1e-12 for g, c in zip(got[k]["channels"], w["channels"]))


@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_batch_shares_episodes_between_same_extended_jobs():
    """Hai job cùng `extended` dùng chung Episode đã dựng (đúng như 30 job của tune); kết quả phải trùng từng job gọi riêng."""
    from qcd.dubey import run_dubey_batch
    fit, score = _episodes(20, 1), _episodes(3, 2)
    jobs = [{"config": CFG, "seed": 0}, {"config": {**CFG, "K": 2}, "seed": 1}]
    for job, got in zip(jobs, run_dubey_batch(fit, score, jobs, True)):
        for k, w in run_dubey(fit, score, job["config"], job["seed"]).items():
            assert got["runs"][k]["stat"] == w["stat"] and got["runs"][k]["channels"] == w["channels"]


@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_bad_fit_trace_fails_the_whole_call():
    """Trace train hỏng là lỗi dữ liệu, không phải cấu hình lỗi: cả lần gọi dừng (amendment 1 E2.1)."""
    from qcd.dubey import run_dubey_batch
    fit = _episodes(8, 1)
    fit["bad"] = [dict(s, latency_s=-1.0) for s in next(iter(fit.values()))]
    with pytest.raises(RuntimeError, match="TraceSchemaError"):
        run_dubey_batch(fit, _episodes(2, 2), [{"config": CFG, "seed": 0}], False)


@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_unexpected_exception_is_not_a_config_error():
    """Ngoại lệ ngoài ValueError/ArithmeticError (ví dụ TypeError do tham số lạ) là lỗi code: cả lần gọi dừng."""
    from qcd.dubey import run_dubey_batch
    with pytest.raises(RuntimeError, match="TypeError"):
        run_dubey_batch(_episodes(8, 1), _episodes(2, 2), [{"config": {**CFG, "bogus": 1}, "seed": 0}], False)


@pytest.mark.skipif(not os.path.exists(DUBEY_PY), reason="chưa dựng venv Dubey")
def test_fit_error_is_per_job_and_bad_episode_is_per_run():
    """Amendment 1 E2: fit lỗi chỉ hỏng job đó; episode hỏng chỉ hỏng run đó."""
    from qcd.dubey import run_dubey_batch
    score = _episodes(2, 2)
    score["bad"] = [dict(s, latency_s=-1.0) for s in next(iter(score.values()))]  # TraceSchemaError khi dựng Episode
    good, bad = run_dubey_batch(_episodes(8, 1), score, [{"config": CFG, "seed": 0}, {"config": {**CFG, "K": 0}, "seed": 0}], False)
    assert "K must be >= 1" in bad["error"] and "TraceSchemaError" in good["runs"]["bad"]["error"]
    assert all(len(v["stat"]) == 12 and "channels" not in v for k, v in good["runs"].items() if k != "bad")
