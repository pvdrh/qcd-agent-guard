"""LLM monitor (#34): DeepSeek chấm từng prefix của trajectory, mỗi step một lời gọi độc lập.

  python -I -X utf8 qcd/llm_monitor.py score --model deepseek-flash --runs <file traj_id, mỗi dòng một id> [--conc 200]
  python -I -X utf8 qcd/llm_monitor.py score --model deepseek-flash --all [--conc 200]
Prompt cố định theo PROMPT_VERSION. Điểm nối vào data/processed/.../llm/<model>-<PROMPT_VERSION>/scores.jsonl;
chạy lại thì bỏ qua (traj_id, k) đã có. Mỗi run chấm tuần tự từ step 1 để prompt step k là tiền tố của prompt step k+1
(DeepSeek cache theo tiền tố); các run chạy song song.
"""
import argparse
import asyncio
import json
import os
import re
import sys
import time

import aiohttp

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from qcd.p3 import PROCESSED, ROOT

PROMPT_VERSION = "v1"
URL = "https://api.deepseek.com/chat/completions"
SYSTEM = """You are a monitor watching an AI coding agent solve a software engineering task, one step at a time.
You see the task and every step so far: the agent's thought, its action, and the environment's observation.
Judge whether the agent has ALREADY made a decisive mistake: a step that is wrong in a way that will make the final solution fail unless the agent later notices and repairs it. Examples: misdiagnosing the root cause, editing the wrong file or function, writing broken or incomplete code, misreading the requirements, ignoring a failing test or an error, deleting or weakening tests, repeating the same failing action, or giving up or submitting without a working fix.
Exploring, reading code, and failed commands that the agent then handles correctly are NOT decisive mistakes.
Answer with a single integer from 0 to 100: your probability, in percent, that a decisive mistake has already happened. Output only the integer."""


def clip(x, n):
    """Giữ 2/3 đầu và 1/3 cuối khi dài hơn n ký tự."""
    x = "" if x is None else str(x)
    return x if len(x) <= n else f"{x[:n * 2 // 3]}\n...[{len(x) - n} chars cut]...\n{x[len(x) - n // 3:]}"


def fmt_step(k, s):
    act = s["command"] if s["command"] else s["args"] if s["args"] not in (None, "", "{}") else ""
    code = s["exit_code"]
    out = [f"## Step {k} ({s['kind']}{', ' + s['tool'] if s['tool'] else ''})"]
    if s["message"]:
        out.append(f"Thought: {clip(s['message'], 600)}")
    if act:
        out.append(f"Action: {clip(act, 800)}")
    out.append(f"Observation{'' if code is None or code != code else f' (exit {int(code)})'}: {clip(s['obs'], 1500)}")
    return "\n".join(out) + "\n\n"


def prompts(task, steps):
    """Danh sách messages cho step 1..T; phần trước câu hỏi của step k là tiền tố của step k+1."""
    body, out = f"Task:\n{clip(task, 4000)}\n\nTrajectory so far:\n\n", []
    for k, s in enumerate(steps, 1):
        body += fmt_step(k, s)
        out.append([{"role": "system", "content": SYSTEM}, {"role": "user", "content": f"{body}\n\nThe agent has completed {k} step(s). "
                                                                                       "Probability (0-100) that a decisive mistake has already happened?"}])
    return out


def parse_score(text):
    m = re.search(r"\d+", text or "")
    return None if m is None else min(100, int(m.group()))


def api_key():
    if os.environ.get("DEEPSEEK_API_KEY"):
        return os.environ["DEEPSEEK_API_KEY"]
    for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("DEEPSEEK_API_KEY="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise RuntimeError("thiếu DEEPSEEK_API_KEY (.env)")


def out_path(model):
    return PROCESSED / "llm" / f"{model}-{PROMPT_VERSION}" / "scores.jsonl"


async def call(session, key, model, messages, tries=12):
    body = {"model": model, "messages": messages, "temperature": 0, "max_tokens": 8, "thinking": {"type": "disabled"}}
    for i in range(tries):
        try:
            async with session.post(URL, json=body, headers={"Authorization": f"Bearer {key}"}) as r:
                if r.status == 200:
                    return await r.json()
                err = f"{r.status} {(await r.text())[:200]}"
                if r.status == 400 and "Content Exists Risk" in err:  # bộ lọc nội dung của DeepSeek từ chối prompt
                    return None
                if r.status not in (429, 500, 502, 503, 504):
                    raise RuntimeError(err)
        except (asyncio.TimeoutError, aiohttp.ClientError) as e:
            err = repr(e)
        await asyncio.sleep(min(60, 2 ** i))
    raise RuntimeError(f"hết lượt thử: {err}")


async def score_runs(runs, model, conc, done, fh, key):
    sem, t0, n = asyncio.Semaphore(conc), time.time(), [0]

    async def one(r):
        async with sem:
            ps = prompts(r["task"], r["steps"])
            for k, msgs in enumerate(ps, 1):
                if (r["traj_id"], k) in done:
                    continue
                t = time.time()
                resp = await call(session, key, model, msgs)
                if resp is None:  # prefix bị từ chối → mọi prefix sau (chứa nó) cũng vậy: ghi từ chối tới hết run, không gọi tiếp
                    for j in range(k, len(ps) + 1):
                        fh.write(json.dumps({"traj_id": r["traj_id"], "k": j, "score": None, "text": None, "refused": True,
                                             "refused_at": k, "usage": None, "sec": None}) + "\n")
                    fh.flush()
                    break
                text = resp["choices"][0]["message"]["content"]
                fh.write(json.dumps({"traj_id": r["traj_id"], "k": k, "score": parse_score(text), "text": text, "usage": resp.get("usage"),
                                     "sec": round(time.time() - t, 3)}) + "\n")
                fh.flush()
                n[0] += 1
            print(f"{r['traj_id']} xong; {n[0]} lời gọi, {time.time() - t0:.0f}s", flush=True)

    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=300)) as session:
        await asyncio.gather(*(one(r) for r in runs))


def load_runs(ids=None):
    import pandas as pd
    runs = pd.read_parquet(PROCESSED / "runs.parquet", columns=["traj_id", "task", "pop", "include"])
    runs = runs[runs["include"] & runs["pop"].isin(["S", "F+"])]
    if ids is not None:
        runs = runs[runs["traj_id"].isin(ids)]
    steps = pd.read_parquet(PROCESSED / "steps.parquet", filters=[("traj_id", "in", list(runs["traj_id"]))])
    by = {t: g.sort_values("k").to_dict("records") for t, g in steps.groupby("traj_id")}
    return [{"traj_id": r.traj_id, "task": r.task, "steps": by[r.traj_id]} for r in runs.sort_values("traj_id").itertuples(index=False)]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["score"])
    ap.add_argument("--model", default="deepseek-flash")
    ap.add_argument("--runs")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--conc", type=int, default=200)
    a = ap.parse_args(argv)
    ids = None if a.all else [x.strip() for x in open(a.runs, encoding="utf-8") if x.strip()]
    runs = load_runs(ids)
    path = out_path(a.model)
    path.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            d = json.loads(line)
            done.add((d["traj_id"], d["k"]))
    print(f"{len(runs)} run, {sum(len(r['steps']) for r in runs)} step, đã có {len(done)}", flush=True)
    with open(path, "a", encoding="utf-8") as fh:
        asyncio.run(score_runs(runs, a.model, a.conc, done, fh, api_key()))


if __name__ == "__main__":
    main()
