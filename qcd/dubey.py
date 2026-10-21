"""B3 — Dubey (agent-trajectory-sentinel) chạy bằng code gốc trong venv Python 3.13 riêng (design.md §4.3).

Pipeline chính chỉ dựng dict step theo định dạng harness của tác giả; phần fit/chấm điểm chạy trong `dubey_runner.py`
qua file JSON, không import code của tác giả vào môi trường này.
"""
import json
import os
import subprocess
import tempfile

DUBEY_COMMIT = "d756e2d509f7e01967aee43b713112ef29eb89ba"
DUBEY_REPO = r"D:\paper_ai_data\ext\agent-trajectory-sentinel"
DUBEY_PY = r"D:\paper_ai_data\envs\dubey-d756e2d\Scripts\python.exe"
RUNNER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dubey_runner.py")
ACTION = {"think": "plan", "rejected": "plan", "finish": "synthesis"}  # kind còn lại → "tool_call"


def to_dubey_steps(task, steps, errs):
    """Step chuẩn → dict step của tác giả. errs: p_err từng step (None/NaN → không lỗi)."""
    out = []
    for s, e in zip(steps, errs):
        action, error = ACTION.get(s.kind, "tool_call"), bool(e == 1)  # bool(): errs có thể là mảng numpy
        call = s.command or (json.dumps(s.args, ensure_ascii=False, sort_keys=True) if s.args else "")
        text, events = s.message, []
        if action == "tool_call":  # harness của tác giả: lời agent + [name(args) -> result[:100]] cho mỗi tool call
            text = f"{s.message} [{s.kind}({call}) -> {s.obs[:100]}]" if s.message else f"[{s.kind}({call}) -> {s.obs[:100]}]"
            events = [{"name": s.kind, "args": s.args or {"command": s.command}, "result": s.obs, "is_error": error}]
        out.append({"text": text, "action": action, "error": error, "tool_events": events, "task": task,
                    "output_tokens": len(f"{s.message} {call}".split()),  # proxy: trace ngoài không có số token
                    "token_logprobs": [], "logprobs_available": False})
    return out


THREADS_1 = {"OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1"}  # tiến trình con chạy song song (D7)


def run_dubey_batch(fit, score, jobs, channels):
    """Fit ChannelMaxESNMonitor(cusum=True) trên `fit` (chỉ run S) cho từng job {"config", "seed"}, chấm `score` (design P3 D7).

    → list theo jobs: {"runs": {traj_id: {"stat", "channels"?} | {"error"}}}, hoặc {"error"} khi fit của job đó lỗi.
    """
    git = lambda *a: subprocess.run(["git", "-C", DUBEY_REPO, *a], capture_output=True, text=True).stdout.strip()
    if git("rev-parse", "HEAD") != DUBEY_COMMIT or git("status", "--porcelain"):
        raise RuntimeError(f"code Dubey ở {DUBEY_REPO} không đúng commit đã ghim {DUBEY_COMMIT} hoặc có thay đổi chưa commit")
    with tempfile.TemporaryDirectory(prefix="dubey-") as d:
        req, resp = os.path.join(d, "request.json"), os.path.join(d, "response.json")
        with open(req, "w", encoding="utf-8") as f:
            json.dump({"repo": DUBEY_REPO, "fit": fit, "score": score, "jobs": jobs, "channels": channels}, f, ensure_ascii=False)
        # -X utf8: stdio của tiến trình con là UTF-8 (mặc định cp1252 trên Windows dưới -I)
        r = subprocess.run([DUBEY_PY, "-I", "-X", "utf8", RUNNER, req, resp], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", env={**os.environ, **THREADS_1})
        if r.returncode:
            raise RuntimeError(f"dubey_runner thất bại (exit {r.returncode}):\n{r.stderr[-3000:]}")
        with open(resp, encoding="utf-8") as f:
            return json.load(f)


def run_dubey(fit, score, config, seed):
    """Một job, có kênh → {traj_id: {"stat": thống kê theo step (max qua kênh), "channels": CUSUM từng kênh} | {"error"}}.

    Fit lỗi → RuntimeError.
    """
    out = run_dubey_batch(fit, score, [{"config": config, "seed": seed}], True)[0]
    if "error" in out:
        raise RuntimeError(f"dubey_runner: fit lỗi: {out['error']}")
    return out["runs"]
