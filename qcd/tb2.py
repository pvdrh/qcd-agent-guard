"""Dữ liệu TB2 cho RQ4 (amendment 5 G1): tải hai đợt, checksum, cấu trúc và phân loại trial.

  python -I -X utf8 qcd/tb2.py download --stage sessions                    # đợt 1: không có file kết cục
  python -I -X utf8 qcd/tb2.py download --stage outcomes --freeze <commit>  # đợt 2: chỉ sau commit đóng băng (decisions.md)
Mỗi lần tải ghi results/p5-download/<ts>_seed0 (table.csv theo trial, params.json có started_at và sha256).
"""
import argparse
import json
import os
import pathlib
import re
import sys
from collections import Counter

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from qcd import claude_code, p3
from qcd.labels import fold

REPO, REVISION = "harborframework/terminal-bench-2-leaderboard", "572b2614be2c0cb2527e14f5b1e4026f1072e6c1"
JOB = "submissions/terminal-bench/2.0/ClaudeCode__GLM-4.7/2026-02-06__13-08-08"
ROOT = p3.ROOT / "data" / "raw" / "tb2" / REVISION[:7]  # data/raw là junction sang D:
PATTERNS = {"sessions": [f"{JOB}/*/agent/sessions/projects/*/*.jsonl", f"{JOB}/*/agent/sessions/projects/*/*/subagents/*.jsonl",
                         f"{JOB}/*/config.json", f"{JOB}/config.json"],
            "outcomes": [f"{JOB}/*/verifier/reward.txt", f"{JOB}/*/result.json", f"{JOB}/*/exception.txt", f"{JOB}/*/agent/claude-code.txt",
                         f"{JOB}/result.json"]}
OUTCOME_NAMES = ("reward.txt", "result.json", "exception.txt", "ctrf.json", "test-stdout.txt", "claude-code.txt")
EXTRA = ("plugin",)


def trial_dirs(root=ROOT):
    return sorted(p for p in (pathlib.Path(root) / JOB).iterdir() if p.is_dir())


def task_of(trial):
    return pathlib.Path(trial).name.rsplit("__", 1)[0]


def _first_ts(path):
    """timestamp (chuỗi ISO) của bản ghi đầu tiên có trường này, hoặc None. Dòng hỏng → ValueError."""
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.strip() and isinstance(ts := json.loads(line).get("timestamp"), str):
                return ts
    return None


def main_sessions(trial):
    """G1.3: mọi file session chính, sắp theo timestamp của bản ghi đầu tiên có timestamp; file không có timestamp xếp sau, theo tên."""
    xs = sorted((pathlib.Path(trial) / "agent" / "sessions" / "projects").glob("*/*.jsonl"))
    ts = {p: _first_ts(p) for p in xs}
    return sorted(xs, key=lambda p: (ts[p] is None, ts[p] or "", p.name))


def subagent_sessions(trial):
    return sorted((pathlib.Path(trial) / "agent" / "sessions" / "projects").glob("*/*/subagents/*.jsonl"))


def seen(batch):
    """Call của một lô mà hook thấy (G2, G6): có kết quả và không bị ngắt."""
    return [c for c in batch if c["text"] is not None and not c["interrupted"]]


def sub_batches(path):
    """Lô của một file subagent như hook thấy (G6); lô rỗng bị bỏ. Dòng hỏng → ValueError."""
    lines = [json.dumps({**json.loads(l), "isSidechain": False}) for l in open(path, encoding="utf-8").read().splitlines() if l.strip()]
    return [b for r in claude_code.parse_transcript(lines) for b in map(seen, r["batches"]) if b]


def join_runs(files_lines):
    """G2.9 (N4): run của các file chính theo thứ tự đã cho. tool_use_id đã có ở file trước bị bỏ (file resume có thể chép lại lịch sử);
    run mất hết lô vì quy tắc này cũng bị bỏ. Ở file thứ hai trở đi, run không có lô đứng trước run đầu tiên có tool_use_id mới cũng bị bỏ
    (prompt chép lại; New-1). → (runs, số tool_use bị bỏ)."""
    out, ids, dup = [], set(), 0
    for i, lines in enumerate(files_lines):
        runs, fresh = claude_code.parse_transcript(lines), i == 0
        for r in runs:
            keep = [[c for c in b if c["tool_use_id"] not in ids] for b in r["batches"]]
            dup += sum(len(b) - len(k) for b, k in zip(r["batches"], keep))
            keep = [k for k in keep if k]
            fresh = fresh or bool(keep)
            if keep or (not r["batches"] and fresh):
                out.append({**r, "batches": keep})
        ids |= {c["tool_use_id"] for r in runs for b in r["batches"] for c in b}
    return out, dup


def main_runs(trial):
    """Run của mọi file session chính, theo thứ tự của main_sessions (G1.3, G2.9). Dòng hỏng → ValueError."""
    return join_runs(open(m, encoding="utf-8").read().splitlines() for m in main_sessions(trial))


def _reject_kind(text):
    """Loại của call khớp REJECTED (G2), để data card đếm."""
    t = text.lstrip()
    return "validation" if t.startswith("<tool_use_error>") else "permission" if t.startswith("Permission") else "interrupted"


def structure(trial):
    """Số đếm cấu trúc của một trial, không đọc file kết cục (G1, G2; đợt 1). File subagent hỏng không làm hỏng session chính (I3)."""
    t = pathlib.Path(trial)
    out = {"trial": t.name, "task_name": task_of(t), "fold": fold(task_of(t)), "has_session": False, "parse_error": "", "sub_parse_error": "",
           "n_main_files": 0, "n_runs": 0, "n_batches": 0, "n_calls": 0, "n_dup_tool_use": 0, "n_rejected": 0, "n_validation": 0, "n_permission": 0,
           "n_interrupted": 0, "n_no_result": 0, "validation_tools": "{}", "errors_kept": "{}", "n_shell_err_noexit": 0, "shell_noexit_heads": "{}",
           "n_compact": 0,
           "n_sub_files": 0, "n_sub_batches": 0, "n_sub_calls": 0, "versions": "", "tools": "{}", "bytes": 0}
    subs = subagent_sessions(t)
    out["n_sub_files"] = len(subs)
    for p in subs:
        try:
            bs = sub_batches(p)
        except (ValueError, UnicodeDecodeError, MemoryError) as e:
            out["sub_parse_error"] = type(e).__name__  # bỏ riêng file này (G6); trial vẫn được đánh giá
            continue
        out["n_sub_batches"] += len(bs)
        out["n_sub_calls"] += sum(map(len, bs))
    try:
        ms = main_sessions(t)
        out["n_main_files"] = len(ms)
        if not ms:
            return out
        out["has_session"], out["bytes"] = True, sum(m.stat().st_size for m in ms)
        files = [open(m, encoding="utf-8").read().splitlines() for m in ms]
        lines = [l for ls in files for l in ls]
        runs, dup = join_runs(files)
        calls = [c for r in runs for b in r["batches"] for c in b]
        done = [c for c in calls if c["text"] is not None]
        rej = [c for c in done if claude_code.REJECTED.search(c["text"])]
        kind = Counter(_reject_kind(c["text"]) for c in rej)
        err = [c for c in done if c["is_error"] and not claude_code.REJECTED.search(c["text"])]  # lỗi giữ làm step mà văn bản không đánh dấu (I6)
        noexit = [c for c in err if c["tool_name"] in ("Bash", "PowerShell") and not re.match(r"Exit code -?\d+", c["text"])]
        out.update(n_runs=len(runs), n_batches=sum(bool(seen(b)) for r in runs for b in r["batches"]), n_calls=len(calls), n_dup_tool_use=dup,
                   n_rejected=len(rej),
                   n_validation=kind["validation"], n_permission=kind["permission"], n_interrupted=kind["interrupted"],
                   n_no_result=len(calls) - len(done),
                   validation_tools=json.dumps(dict(Counter(c["tool_name"] for c in rej if _reject_kind(c["text"]) == "validation")), sort_keys=True),
                   errors_kept=json.dumps(dict(Counter(c["tool_name"] for c in err)), sort_keys=True),
                   n_shell_err_noexit=len(noexit),  # N3: dòng đầu, chữ số → 0, chỉ số đếm
                   shell_noexit_heads=json.dumps(dict(Counter(re.sub(r"\d", "0", c["text"].split("\n", 1)[0].rstrip())[:80] for c in noexit)),
                                                 sort_keys=True, ensure_ascii=False),
                   n_compact=sum('"isCompactSummary":true' in l.replace(" ", "") for l in lines),
                   versions=";".join(sorted({v for l in lines if l.strip() and (v := json.loads(l).get("version"))})),
                   tools=json.dumps(dict(Counter(c["tool_name"] for c in calls)), sort_keys=True))
    except (ValueError, UnicodeDecodeError, MemoryError) as e:
        out["parse_error"] = type(e).__name__
    return out


AGENT_FAIL = {"AgentTimeoutError"}  # exception tính là thất bại của agent (G1)
EXC_LINE = re.compile(r"^([A-Za-z_][\w.]*)(?::|\(|$)", re.M)  # dòng "kiểu: thông điệp" (hoặc "Kiểu(…)") ở cột 0 của traceback


def exception_type(result_text, exception_text):
    """Tên lớp exception của trial (G1): exception_info.exception_type của result.json; thiếu thì lấy dòng kiểu cuối của exception.txt
    (Harbor ghi traceback.format_exc(), nên dòng kiểu cuối là exception được raise sau cùng). Không có exception → None."""
    try:
        e = (json.loads(result_text) if result_text else {}).get("exception_info") or {}
        if isinstance(e.get("exception_type"), str) and e["exception_type"]:
            return e["exception_type"].rsplit(".", 1)[-1]
    except (ValueError, AttributeError):
        pass
    if exception_text and exception_text.strip():
        m = EXC_LINE.findall(exception_text)
        return m[-1].rsplit(".", 1)[-1] if m else "unknown"
    return None


def classify(reward_text, exc_type):
    """G1 → (pop, lý do loại): S nếu reward = 1; F nếu reward = 0 và không exception hoặc exception là AgentTimeoutError; còn lại loại."""
    if reward_text is None:
        return None, "no_reward"
    try:
        r = float(reward_text.strip())
    except ValueError:
        return None, "reward_not_01"
    if r == 1:
        return "S", ""
    if r != 0:
        return None, "reward_not_01"
    if exc_type is not None and exc_type not in AGENT_FAIL:
        return None, "infra_exception"
    return "F", ""


def outcomes(trial):
    """Đọc file kết cục của một trial (chỉ gọi ở đợt 2, sau đóng băng)."""
    t = pathlib.Path(trial)
    rd = lambda p: (t / p).read_text(encoding="utf-8", errors="replace") if (t / p).exists() else None
    exc = exception_type(rd("result.json"), rd("exception.txt"))
    pop, why = classify(rd("verifier/reward.txt"), exc)
    return {"pop": pop or "", "excluded": why, "exception": (exc or "")[:80]}


def _checksums(root, stage):
    lines = [f"{p3.sha256(p)}  {p.relative_to(root).as_posix()}" for p in sorted(pathlib.Path(root).rglob("*"))
             if p.is_file() and ".cache" not in p.parts]
    path = p3.ROOT / "data" / f"tb2-{REVISION[:7]}.{stage}.sha256"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def download(stage, root=ROOT, freeze=None, results_root=p3.ROOT / "results"):
    from huggingface_hub import snapshot_download
    started, start, diff = p3._now(), p3._git_state(EXTRA), None
    if stage == "outcomes":
        if not freeze:
            raise SystemExit("đợt kết cục cần --freeze <commit đóng băng> (amendment 5 G8)")
        p3._git("merge-base", "--is-ancestor", freeze, "HEAD")  # lỗi nếu commit đóng băng không nằm trong lịch sử HEAD
        diff = p3._git("diff", "--stat", freeze, "HEAD", "--", "qcd", "plugin")  # G8 (M7): mọi sửa code sau đóng băng; mỗi dòng phải có mục tương ứng
    snapshot_download(REPO, repo_type="dataset", revision=REVISION, allow_patterns=PATTERNS[stage], local_dir=root)
    if stage == "sessions":
        leaked = [p for p in pathlib.Path(root).rglob("*") if p.name in OUTCOME_NAMES and ".cache" not in p.parts]
        if leaked:
            raise RuntimeError(f"đợt 1 có file kết cục: {leaked[:3]}")
    rows = [{**structure(t), **outcomes(t)} if stage == "outcomes" else structure(t) for t in trial_dirs(root)]
    ck = _checksums(root, stage)
    params = {"stage": stage, "repo": REPO, "revision": REVISION, "job": JOB, "patterns": PATTERNS[stage], "freeze": freeze,
              "freeze_diff_stat": diff, "checksums": str(ck), "checksums_sha256": p3.sha256(ck), "trials": len(rows)}
    return p3.write_run("p5-download", rows, params, started, results_root, extra=EXTRA, start=start)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Dữ liệu TB2 cho RQ4 (amendment 5 G1).")
    ap.add_argument("cmd", choices=("download",))
    ap.add_argument("--stage", choices=("sessions", "outcomes"), required=True)
    ap.add_argument("--freeze")
    a = ap.parse_args(argv)
    print(download(a.stage, freeze=a.freeze))


if __name__ == "__main__":
    main()
