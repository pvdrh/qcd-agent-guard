"""Spike P5: đọc events.jsonl → trả lời U2, U3, U6 và ghi fixture cho Task 6/8.

  python -I -X utf8 docs/2026-10-26-p5-design/spike/analyze.py <events.jsonl>
"""
import collections
import json
import pathlib
import sys

FIX = pathlib.Path(__file__).resolve().parents[3] / "tests" / "fixtures" / "claude_code"


def main(events):
    ev = [json.loads(l)["payload"] for l in open(events, encoding="utf-8")]
    print("số event:", dict(collections.Counter(p["hook_event_name"] for p in ev)))
    batch = [p for p in ev if p["hook_event_name"] == "PostToolBatch"]
    keys = collections.Counter(k for p in batch for c in p.get("tool_calls", []) for k in c)
    print("trường trong tool_calls:", dict(keys))
    print("kiểu tool_response:", dict(collections.Counter(type(c.get("tool_response")).__name__ for p in batch for c in p.get("tool_calls", []))))
    print("PostToolBatch có agent_id:", sum("agent_id" in p for p in batch), "/", len(batch))
    seen_batch = {c["tool_use_id"] for p in batch for c in p.get("tool_calls", [])}
    seen_post = {p["tool_use_id"] for p in ev if p["hook_event_name"] in ("PostToolUse", "PostToolUseFailure")}
    tpath = next(p["transcript_path"] for p in ev if p.get("transcript_path"))
    lines = open(tpath, encoding="utf-8").read().splitlines()
    uses, results = {}, {}
    for l in lines:
        r = json.loads(l)
        for b in (r.get("message") or {}).get("content") or []:
            if isinstance(b, dict) and b.get("type") == "tool_use":
                uses[b["id"]] = (b["name"], r.get("isSidechain"))
            if isinstance(b, dict) and b.get("type") == "tool_result":
                results[b["tool_use_id"]] = (bool(b.get("is_error")), str(b.get("content"))[:80])
    print("phiên bản:", sorted({json.loads(l).get("version") for l in lines} - {None}))
    print("tool_use | sidechain | trong Batch | trong PostToolUse* | is_error | đầu kết quả")
    for i, (name, side) in uses.items():
        print(name, side, i in seen_batch, i in seen_post, *results.get(i, (None, None)))
    FIX.mkdir(parents=True, exist_ok=True)
    main_sid = next(p["session_id"] for p in ev if p["hook_event_name"] == "UserPromptSubmit")
    with open(FIX / "spike_batches.jsonl", "w", encoding="utf-8") as f:
        for p in ev:
            if p["session_id"] == main_sid and p["hook_event_name"] in ("UserPromptSubmit", "PostToolBatch"):
                f.write(json.dumps(p, ensure_ascii=False) + "\n")
    with open(FIX / "spike_transcript.jsonl", "w", encoding="utf-8") as f:  # attachment chứa email, org, system prompt: chỉ giữ type
        for l in lines:
            r = json.loads(l)
            if r.get("type") == "attachment":
                r["attachment"] = {"type": (r.get("attachment") or {}).get("type")}
                r.pop("rendered", None)
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
