"""Bậc 2 sau review độc lập (#38, plans/2026-11-03-post-review-analyses.md): phân tích hậu nghiệm trên điểm LLM đã có, và test–retest.

  python -I -X utf8 qcd/cascade_post.py all      # mục 4A–4G → results/cascade-post
  python -I -X utf8 qcd/cascade_post.py retest   # mục 4H → results/cascade-retest
  python -I -X utf8 qcd/cascade_post.py qual     # mục 4I: in đoạn trajectory của 30 run mẫu (không ghi run)
Mọi biến thể, tham số, họ kiểm định chốt trong plan §4 trước khi chạy. Thống kê, fold, hiệu chỉnh như run chính
results/cascade-eval/20261103-013308_seed0; trước khi ghi số mới phải tái tạo đúng mọi detector của run đó (plan DoD 1).
"""
import math
import os
import sys
from collections import Counter

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from qcd.detect import cusum, tie_u

INF = float("inf")
BIG = np.iinfo(np.int64).max


# ---------- thống kê mới (plan §4A, §4B, §4D) ----------

def time_gate(p, k0):
    """Cổng thời gian Gt: điểm LLM ở bước k ≥ k0, ngược lại −1 (không gọi LLM)."""
    return [float(x) if k >= k0 else -1.0 for k, x in enumerate(p, 1)]


def lm(p):
    """Lm: p_k + m̄_k/101, m̄_k = trung bình p_1..p_k; giữ thứ tự theo p_k (số nguyên), phá hòa bằng m̄_k."""
    out, tot = [], 0.0
    for k, x in enumerate(p, 1):
        tot += x
        out.append(x + (tot / k) / 101)
    return out


def lcs(p, c=0.5):
    """Lcs: CUSUM của p_k/100 − c, c = 0,5 cố định (plan §4D)."""
    return cusum([x / 100 for x in p], delta=c)


def pick_k0(T, cap):
    """k0 nhỏ nhất để tỷ lệ step có k ≥ k0 (trên các run có độ dài T) không quá cap — cùng quy tắc với γ* (cascade.pick_gamma)."""
    total = sum(T)
    return next(k0 for k0 in range(1, max(T) + 2) if sum(max(0, t - k0 + 1) for t in T) <= cap * total)


def rand_u(seed, d, traj_id, T):
    """U theo bước của cổng ngẫu nhiên, lần rút d; d = 0 trùng cascade.rand_w của run chính."""
    key = seed if d == 0 else f"{seed}#{d}"
    return [tie_u(key, f"{traj_id}:{k}") for k in range(1, T + 1)]


# ---------- đánh giá vector hóa trên chuỗi nối (mọi run nối liền, run i bắt đầu ở starts[i], dài T[i] ≥ 1) ----------

def _steps(starts, T):
    run = np.repeat(np.arange(len(T)), T)
    return run, np.arange(int(np.sum(T))) - np.repeat(starts, T) + 1


def flat_alarm(s, starts, T, u, h, uh):
    """Như cascade.alarm cho từng run: bước đầu tiên có s ≥ 0 và (s, U) > (h, u_h); 0 nếu không báo."""
    run, k = _steps(starts, T)
    exc = (s >= 0) & ((s > h[run]) | ((s == h[run]) & (u[run] > uh[run])))
    first = np.minimum.reduceat(np.where(exc, k, BIG), starts)
    return np.where(first == BIG, 0, first)


def flat_calls(s, starts, T, a):
    """Như cascade.calls_tokens (số lời gọi): số bước mở (s ≥ 0) tới báo động a, hoặc tới hết run khi a = 0."""
    run, k = _steps(starts, T)
    lim = np.where(a > 0, a, T)
    return np.add.reduceat(((s >= 0) & (k <= lim[run])).astype(np.int64), starts)


def flat_prepost(s, starts, T, tau):
    """(pre⁺, post⁺, M): max s trên bước mở trước τ / từ τ (NaN khi không có bước mở), M = max s cả run (như p3.max_stat).

    Với ngưỡng cố định: sớm ⇔ (pre⁺, U) > ngưỡng; phát hiện ⇔ không sớm và (post⁺, U) > ngưỡng. Run S: τ = 1.
    """
    idx = np.empty(2 * len(T), np.int64)
    idx[0::2], idx[1::2] = starts, starts + tau - 1
    v = np.maximum.reduceat(s, idx)
    pre, post = v[0::2], v[1::2]
    return (np.where((tau > 1) & (pre >= 0), pre, np.nan), np.where(post >= 0, post, np.nan), np.maximum.reduceat(s, starts))


def exceed(x, u, h, uh):
    """(x, U) > (h, u_h) theo thứ tự từ điển; x = NaN (không có bước mở) → False. Hỗ trợ broadcast (lần rút × run)."""
    return ~np.isnan(x) & ((x > h) | ((x == h) & (u > uh)))


# ---------- ngưỡng ----------

def wthreshold(pairs, counts, alpha):
    """Ngưỡng conformal trên multiset: cặp thứ i (đã sắp tăng) lặp counts[b, i] lần → (h, u_h) theo từng hàng b.

    Như detect.conformal_threshold: cặp nhỏ thứ r = ⌈(n+1)(1−α)⌉ (làm tròn 9 chữ số), (+∞, 1) khi r > n.
    """
    H, U = np.array([p[0] for p in pairs], float), np.array([p[1] for p in pairs], float)
    n = counts.sum(1).astype(np.int64)
    r = np.array([math.ceil(round((x + 1) * (1 - alpha), 9)) for x in n])
    j = (np.cumsum(counts, 1) < r[:, None]).sum(1)
    ok = (r >= 1) & (r <= n)
    j = np.minimum(j, max(len(pairs) - 1, 0))
    return (np.where(ok, H[j] if len(pairs) else INF, INF), np.where(ok, U[j] if len(pairs) else 1.0, 1.0))


def exact_oracle(mplus, u, tasks, beta):
    """Ngưỡng oracle khớp PFA đúng β (plan §4C): trộn ngẫu nhiên hai ngưỡng kề nhau → (ngưỡng A, ngưỡng B, λ).

    Dùng ngưỡng B với xác suất λ, A với 1 − λ: PFA theo task (A) ≤ β < PFA(B) và (1 − λ)·PFA(A) + λ·PFA(B) = β.
    mplus: max s trên bước mở của mỗi run S (None khi không có bước mở: không bao giờ báo động, như cascade.alarm).
    """
    per = Counter(tasks)
    cand = sorted(((x, ui), t) for x, ui, t in zip(mplus, u, tasks) if x is not None)
    al = Counter(t for _, t in cand)
    pfa = lambda: sum(al[t] / per[t] for t in per) / len(per)
    prev, prev_pfa = (-INF, -INF), pfa()
    if prev_pfa <= beta:
        return prev, prev, 0.0
    for pair, t in cand:
        al[t] -= 1
        cur = pfa()
        if cur <= beta:
            return pair, prev, (beta - cur) / (prev_pfa - cur)
        prev, prev_pfa = pair, cur
    raise AssertionError("không tới được: bỏ hết ứng viên thì PFA = 0 ≤ β")
