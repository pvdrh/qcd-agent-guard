"""Baseline B0, B1/B1′, B2, B4 (design.md §4.0–4.4): mỗi baseline trả thống kê theo step cho lõi detector chung."""
import math

from qcd.detect import cusum
from qcd.textops import PREFIX, TAIL, action_key, edit_ops, state_head


def stat_b0(n_steps):
    """B0: s_k = k (đối chứng độ dài run)."""
    return list(range(1, n_steps + 1))


# OpenHands StuckDetector @ 18365e0: 3 thông báo SyntaxError của IPython ở luật 2
SYNTAX_MSGS = ("SyntaxError: unterminated string literal (detected at line", "SyntaxError: invalid syntax. Perhaps you forgot a comma?",
               "SyntaxError: incomplete input")


def _stuck_err(step):
    """Lớp observation lỗi của luật 2 như ErrorObservation của OpenHands: "E" cho rejected, hoặc thông báo SyntaxError IPython.

    Lỗi editor KHÔNG tính: ở bản gốc chúng là FileEditObservation/FileReadObservation (quyết định Task 12, (1)).
    """
    if step.kind == "rejected":
        return "E"
    if step.kind == "python":
        lines = [l for l in (step.obs or "")[-TAIL:].split("\n") if l.strip() and not l.startswith("[Jupyter")]
        return next((m for m in SYNTAX_MSGS if lines and m in lines[-1]), None)
    return None


def stuck_stats(steps):
    """B1: s_k = max(r1/4, r2/3, r4/6), r = độ dài phần đuôi thỏa luật 1, 2, 4 (r4 = 0 nếu < 3); s_k = 0 khi k < 3."""
    acts = [action_key(s) for s in steps]  # so (kind, command, args); message chỉ so ở think
    # shell có exit code: so (lệnh, exit code), bỏ qua output như _eq_no_pid; thiếu exit code thì so cả output (quyết định Task 12, (2))
    obs = [(s.command, s.exit_code) if s.kind in ("shell", "input") and s.exit_code is not None else s.obs for s in steps]
    errs = [_stuck_err(s) for s in steps]
    out, r1, r2, r4 = [], 0, 0, 0
    for k in range(len(steps)):
        same = k > 0 and acts[k] == acts[k - 1]
        r1 = r1 + 1 if same and obs[k] == obs[k - 1] else 1
        r2 = (r2 + 1 if same and errs[k] == errs[k - 1] else 1) if errs[k] else 0
        r4 = r4 + 1 if k >= 2 and acts[k] == acts[k - 2] and obs[k] == obs[k - 2] else 2  # k < 2: không đọc tới
        out.append(0.0 if k < 2 else max(r1 / 4, r2 / 3, (r4 if r4 >= 3 else 0) / 6))
    return out


def stuck_asis_alarm(steps):
    """B1′: step đầu tiên (đánh số từ 1) có luật kích hoạt, tức stuck_stats ≥ 1."""
    return next((k for k, s in enumerate(stuck_stats(steps), 1) if s >= 1), None)


def _missing(x):
    return x is None or math.isnan(x)


def b2_fit(err_pre, err_post, rule):
    """p0 = tỷ lệ lỗi trước thay đổi; p1 = MLE sau thay đổi ("mle") hoặc rule·p0; p1 chặn trên 0,95. Bỏ p_err thiếu (None/NaN)."""
    pre, post = [x for x in err_pre if not _missing(x)], [x for x in err_post if not _missing(x)]
    p0 = sum(pre) / len(pre)
    return p0, min(0.95, sum(post) / len(post) if rule == "mle" else rule * p0)


def b2_stats(errs, p0, p1):
    """B2: CUSUM Bernoulli (Page 1954) trên p_err; p_err thiếu (None/NaN) cho gia số 0."""
    a, b = math.log(p1 / p0), math.log((1 - p1) / (1 - p0))
    return cusum([0.0 if _missing(x) else a if x else b for x in errs])


SEARCH = {"grep", "rg", "find", "ag", "ack"}
NAVIGATE = {"cat", "head", "tail", "less", "nl", "ls", "tree", "pwd"}
GIT_NAVIGATE = {"diff", "status", "log", "show"}


def b4_symbol(step):
    """Ký hiệu activity của B4: edit | search | navigate | submit | assistant | execute (design.md §4.4)."""
    if step.kind == "edit" or edit_ops(step):
        return "edit"
    if step.kind == "finish":
        return "submit"
    if step.kind == "view":
        return "search" if step.tool.startswith("search_") or step.tool == "find_file" else "navigate"
    if step.kind in ("think", "rejected", "other"):
        return "assistant"
    prog, words = state_head(step).split(":", 1)[1], PREFIX.sub("", step.command or "").split()
    if prog == "submit" or "COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT" in (step.command or ""):  # lệnh submit của mini-SWE-agent
        return "submit"
    if prog in SEARCH:
        return "search"
    if prog in NAVIGATE or (prog == "git" and words[1:2] and words[1] in GIT_NAVIGATE):
        return "navigate"
    return "execute"


def b4_warmup(train_lengths):
    """w = ⌈0,1 × độ dài trung bình của các trace train⌉ (số học nguyên, không lỗi làm tròn)."""
    return -(-sum(train_lengths) // (10 * len(train_lengths)))


def b4_stats(symbols, w, u_min):
    """B4: s_k = 1[k ≥ w] · max(cycle_k · 1[u_k ≥ u_min], 1 − 1/L_k), cycle_k = 1 − u_k/k."""
    out, seen, run = [], set(), 0
    for k, x in enumerate(symbols, 1):
        seen.add(x)
        run = run + 1 if k > 1 and x == symbols[k - 2] else 1
        u = len(seen)
        out.append(max((1 - u / k) * (u >= u_min), 1 - 1 / run) if k >= w else 0.0)
    return out
