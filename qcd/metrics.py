"""Metric của P4 (design P4 §5: P4-D9–D11, D18, D19; amendment 2 của Phần B): hàm thuần, không đọc file.

Quy ước: mỗi phương pháp × seed × α cho hai mảng theo run, `a` (bước báo động đầu tiên, 0 = không báo) và `fail` (run lỗi).
Giá trị theo seed là mảng (seed × run); bootstrap theo cụm task dùng ma trận W (lần rút × task) đếm số lần mỗi task được rút.
"""
import math

import numpy as np

REPS, PERMS = 10_000, 100_000


def boot_counts(n, reps=None, seed=0):
    """W[b, t] = số lần task t được rút ở lần b (rút có hoàn lại n task), numpy.random.default_rng(seed) (P4-D10)."""
    reps = reps or REPS
    idx = np.random.default_rng(seed).integers(0, n, size=(reps, n))
    return np.bincount((idx + n * np.arange(reps)[:, None]).ravel(), minlength=reps * n).reshape(reps, n).astype(np.float64)


def _by_task(x, idx, n):
    return np.stack([np.bincount(idx, weights=v, minlength=n) for v in np.asarray(x, dtype=float)])


def ratio(num, den, idx, n, W):
    """Σnum / Σden ở từng seed (num, den: seed × run; idx: task của run) → (giá trị từng seed, lần rút × seed); mẫu số 0 → NaN."""
    tn, td = _by_task(num, idx, n), _by_task(den, idx, n)
    bn, bd = W @ tn.T, W @ td.T
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(td.sum(1) > 0, tn.sum(1) / td.sum(1), np.nan), np.where(bd > 0, bn / bd, np.nan)


def task_mean(num, den, idx, n, W):
    """Trung bình theo task của Σnum/Σden trong task (PFA theo trọng số task); mọi task trong danh sách phải có mẫu số > 0."""
    tn, td = _by_task(num, idx, n), _by_task(den, idx, n)
    if (td <= 0).any():
        raise ValueError("task không có run ở mẫu số (P4-D10: danh sách task theo quần thể)")
    p = tn / td
    return p.mean(1), (W @ p.T) / n


def wquantile(v, w, q):
    """Phân vị q (0–100) của mẫu mà v[i] lặp w[b, i] lần, nội suy tuyến tính như numpy.percentile mặc định → (hàng của w,); mẫu rỗng → NaN."""
    if not len(v):
        return np.full(len(w), np.nan)
    o = np.argsort(v, kind="stable")
    v, cw = np.asarray(v, dtype=float)[o], np.cumsum(w[:, o], axis=1)
    n = cw[:, -1]
    h = (n - 1) * q / 100
    lo = np.floor(h)
    i = np.minimum((cw <= lo[:, None]).sum(1), len(v) - 1)
    j = np.minimum((cw <= lo[:, None] + 1).sum(1), len(v) - 1)
    out = v[i] + (h - lo) * (v[j] - v[i])
    out[n == 0] = np.nan
    return out


def quantile(vals, masks, idx, W, q):
    """Phân vị q của vals trên run có mask, ở từng seed → (giá trị từng seed, lần rút × seed); seed không có run → NaN."""
    point, boot = [], []
    for v, m in zip(vals, masks):
        v, m = np.asarray(v, dtype=float), np.asarray(m, dtype=bool)
        point.append(float(np.percentile(v[m], q)) if m.any() else math.nan)
        boot.append(wquantile(v[m], W[:, idx[m]], q))
    return np.array(point), np.stack(boot, 1)


def iqr(vals, masks, idx, W):
    (p75, b75), (p25, b25) = quantile(vals, masks, idx, W, 75), quantile(vals, masks, idx, W, 25)
    return p75 - p25, b75 - b25


def summary(point, boot):
    """P4-D10: trung bình ± độ lệch chuẩn (ddof 1) qua seed, chỉ khi xác định ở mọi seed; CI percentile 95% của trung bình qua seed.

    Lần rút có seed không xác định bị bỏ; bỏ > 5% số lần rút → không báo CI.
    """
    point = np.asarray(point, dtype=float)
    ok = ~np.isnan(point)
    out = {"n_seeds_defined": int(ok.sum()), **{f"s{i}": None if math.isnan(x) else float(x) for i, x in enumerate(point)},
           "mean": None, "sd": None, "lo": None, "hi": None, "boot_dropped": None}
    if not ok.all():
        return out
    out.update(mean=float(point.mean()), sd=float(point.std(ddof=1)) if len(point) > 1 else None)
    if boot is not None:
        keep = ~np.isnan(boot).any(1)
        out["boot_dropped"] = int((~keep).sum())
        if out["boot_dropped"] <= 0.05 * len(boot):
            out["lo"], out["hi"] = (float(x) for x in np.percentile(boot[keep].mean(1), [2.5, 97.5]))
    return out


def clopper_pearson(x, n, level=0.95):
    """CI chính xác của tỷ lệ x/n; x = 0 → cận dưới 0, x = n → cận trên 1 (P4-D10)."""
    from scipy.stats import beta
    a = (1 - level) / 2
    return (0.0 if x == 0 else float(beta.ppf(a, x, n - x + 1)), 1.0 if x == n else float(beta.ppf(1 - a, x + 1, n - x)))


def sign_matrix(n_tasks, perms=None, seed=0):
    """Ma trận dấu ±1 (perms × task) cho kiểm định hoán vị đổi dấu, numpy.random.default_rng(seed), dùng chung mọi so sánh (P4-D11)."""
    perms = perms or PERMS
    return np.random.default_rng(seed).integers(0, 2, size=(perms, n_tasks), dtype=np.int8) * 2 - 1


def perm_test(D, E, chunk=10_000):
    """Phần B §6: thống kê Σ_t D_t; p hai phía = (1 + #{|T*| ≥ |T_obs|}) / (N + 1), so sau khi làm tròn 9 chữ số → (thống kê, p)."""
    D = np.asarray(D, dtype=float)
    obs, hits = round(abs(float(D.sum())), 9), 0
    for i in range(0, len(E), chunk):
        hits += int((np.round(np.abs(E[i:i + chunk].astype(np.float64) @ D), 9) >= obs).sum())
    return float(D.sum()), (1 + hits) / (len(E) + 1)


def holm(ps):
    """p hiệu chỉnh Holm, cùng thứ tự với đầu vào: p(i) = max_{j ≤ i} min(1, (m − j + 1) · p(j)) trên p sắp tăng dần."""
    out, run = [0.0] * len(ps), 0.0
    for j, i in enumerate(sorted(range(len(ps)), key=lambda i: ps[i])):
        run = max(run, min(1.0, (len(ps) - j) * ps[i]))
        out[i] = run
    return out


def expected_pfa(n, alpha):
    """P4-D18: 1 − r/(n+1) với r = ⌈(n+1)(1−α)⌉ (làm tròn 9 chữ số như detect.conformal_threshold); r > n (h = +∞) → 0."""
    r = math.ceil(round((n + 1) * (1 - alpha), 9))
    return 0.0 if r > n else 1 - r / (n + 1)


def oracle_threshold(pairs, tasks, failed, beta):
    """P4-D19: ngưỡng nhỏ nhất trong các cặp (M_i, U_i) của run S cộng (+∞, 1) mà PFA theo trọng số task ≤ β → (ngưỡng, PFA đạt).

    Run lỗi (failed[i]) luôn tính là có báo động (P4-D8) và không làm ứng viên.
    """
    if not tasks:
        raise ValueError("không có run S để đặt ngưỡng oracle")
    per = {t: tasks.count(t) for t in set(tasks)}
    alarmed = dict(per)  # ngưỡng thấp hơn mọi cặp: mọi run S đều báo động
    pfa = lambda: sum(alarmed[t] / per[t] for t in per) / len(per)
    for pair, t in sorted((p, t) for p, t, f in zip(pairs, tasks, failed) if not f):
        alarmed[t] -= 1  # ngưỡng = pair: run này (và mọi run có cặp nhỏ hơn) không còn báo động
        if pfa() <= beta:
            return tuple(pair), pfa()
    return (math.inf, 1.0), pfa()
