"""Spike P5: ghi payload của mọi hook vào ${CLAUDE_PLUGIN_DATA}/spike/events.jsonl; thử continue:false và systemMessage."""
import time

T0 = time.perf_counter()
import json
import os
import pathlib
import sys


def main():
    p = json.loads(sys.stdin.buffer.read().decode("utf-8"))  # stdin mặc định cp1252 trên Windows: hỏng/mất payload tiếng Việt
    d = pathlib.Path(os.environ["CLAUDE_PLUGIN_DATA"]) / "spike"
    d.mkdir(parents=True, exist_ok=True)
    ev, out = p.get("hook_event_name", "?"), {}
    if ev == "PostToolBatch":
        cmds = " ".join(str((c.get("tool_input") or {}).get("command", "")) for c in p.get("tool_calls") or [])
        if "QCD_SPIKE_STOP" in cmds:
            out = {"continue": False, "stopReason": "qcd-spike: thử continue:false"}
        elif "QCD_SPIKE_WARN" in cmds:
            out = {"systemMessage": "qcd-spike: thử systemMessage",
                   "hookSpecificOutput": {"hookEventName": "PostToolBatch", "additionalContext": "qcd-spike: thử additionalContext"}}
    with open(d / "events.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"t": time.time(), "ms_in_hook": (time.perf_counter() - T0) * 1000, "payload": p}, ensure_ascii=False) + "\n")
    if out:
        sys.stdout.write(json.dumps(out))


try:
    main()
except Exception as e:  # spike: không bao giờ chặn
    sys.stderr.write(repr(e))
sys.exit(0)
