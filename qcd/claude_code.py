"""Bộ chuyển đổi Claude Code → Step (amendment 5 G2), dùng chung cho payload hook và transcript JSONL. Chỉ thư viện chuẩn.

Thiết kế: docs/2026-10-26-p5-design/design.md §4.4, §5.2.
"""
import json
import re

# Văn bản kết quả của call không chạy (G2). REJECTED gồm mọi loại; dùng cho is_prompt và data card.
REJECTED = re.compile(r"\A\s*(?:<tool_use_error>|\[Request interrupted by user|The user doesn't want to proceed|Permission to use \S+ has been denied"
                      r"|Permission for this tool use was denied)")
# Bị ngắt: lô của hook không có (spike) → bỏ ở cả hai đường
INTERRUPTED = re.compile(r"\A\s*(?:\[Request interrupted by user|The user doesn't want to proceed)")
# Bị chặn trước khi chạy (lỗi kiểm đầu vào, từ chối quyền): lô của hook có (spike) → giữ làm step lỗi (G2; user chọn 2026-10-27)
BLOCKED = re.compile(r"\A\s*(?:<tool_use_error>|Permission to use \S+ has been denied|Permission for this tool use was denied)")


def text_of(content):
    """content của tool_result / tool_response: chuỗi, hoặc mảng block → chuỗi; block không phải text → "[<type>]"."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(b.get("text", "") if isinstance(b, dict) and b.get("type") == "text"
                         else f"[{b.get('type', '?') if isinstance(b, dict) else '?'}]" for b in content)
    return "" if content is None else json.dumps(content, ensure_ascii=False, default=str)


def _content(rec):
    return (rec.get("message") or {}).get("content")


def is_prompt(rec):
    """Prompt thật: bản ghi user ở luồng chính, không meta, không chứa tool_result, không phải dòng báo hủy."""
    if rec.get("type") != "user" or rec.get("isSidechain") or rec.get("isMeta") or rec.get("isCompactSummary"):
        return False  # tóm tắt compaction là bản ghi user nhưng hook không có UserPromptSubmit (G2)
    c = _content(rec)
    if isinstance(c, str):
        return not REJECTED.search(c)
    return (isinstance(c, list) and bool(c) and not any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c)
            and not REJECTED.search(text_of(c)))  # spike: "[Request interrupted by user for tool use]" ở dạng list


def parse_transcript(lines):
    """Dòng JSONL của một session → list run {"prompt", "batches"}; lô = các tool_use cùng message.id (Claude Code ghi mỗi block một dòng).

    Bỏ bản ghi sidechain. Tool call trước prompt đầu tiên thuộc một run có prompt rỗng. Dòng hỏng → json.JSONDecodeError.
    """
    runs, calls = [], {}
    for line in lines:
        if not line.strip():
            continue
        rec = json.loads(line)
        if rec.get("isSidechain"):
            continue
        if is_prompt(rec):
            runs.append({"prompt": text_of(_content(rec)), "batches": [], "_ix": {}})
            continue
        c = _content(rec)
        if not isinstance(c, list):
            continue
        if not runs:
            runs.append({"prompt": "", "batches": [], "_ix": {}})
        run = runs[-1]
        for b in c:
            if not isinstance(b, dict):
                continue
            if rec.get("type") == "assistant" and b.get("type") == "tool_use":
                mid = (rec.get("message") or {}).get("id") or rec.get("uuid")
                if mid not in run["_ix"]:
                    run["_ix"][mid] = len(run["batches"])
                    run["batches"].append([])
                call = {"tool_name": b.get("name", ""), "tool_input": b.get("input") or {}, "tool_use_id": b.get("id"),
                        "text": None, "is_error": False, "interrupted": False}
                run["batches"][run["_ix"][mid]].append(call)
                calls[b.get("id")] = call
            elif rec.get("type") == "user" and b.get("type") == "tool_result" and b.get("tool_use_id") in calls:
                call = calls[b["tool_use_id"]]
                call["text"], call["is_error"] = text_of(b.get("content")), bool(b.get("is_error"))
                call["interrupted"] = bool(INTERRUPTED.search(call["text"]))
    for r in runs:
        del r["_ix"]
    return runs
