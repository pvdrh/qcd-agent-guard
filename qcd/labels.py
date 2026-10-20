"""Nhãn, quần thể, fold và bộ lọc theo pre-registration Phần A (§1, §3–§6).

Bảng run ở đây là bảng NHÃN; feature không được lấy cột nào từ bảng này (Phần A §8).
"""
import hashlib

import pandas as pd

MIN_STEPS = 5  # Phần A §5


def fold(task_name):
    """Phần A §6: int(sha256(task_name, UTF-8)) mod 5; mọi run cùng task chung fold."""
    return int(hashlib.sha256(task_name.encode("utf-8")).hexdigest(), 16) % 5


def incorrect_steps(stages):
    return sorted({int(k) for s in stages for k in s["incorrect_step_ids"]})


def tau(stages):
    """Phần A §3: bước `incorrect` đầu tiên trên mọi stage; nhãn `unuseful` không tính."""
    ks = incorrect_steps(stages)
    return ks[0] if ks else None


def population(solved, t):
    """Phần A §4: S = solved; F+ = thất bại có τ; F0 = thất bại không có τ. solved không rõ (null) → None (amendment 1)."""
    if pd.isna(solved):
        return None
    return "S" if solved else ("F0" if pd.isna(t) else "F+")


def bench(source_relpath):
    """Phần A §1: SWE nếu source_relpath bắt đầu bằng swe_raw/, còn lại (kể cả thiếu) là TB."""
    return "SWE" if isinstance(source_relpath, str) and source_relpath.startswith("swe_raw/") else "TB"


def include(step_count, status, t, pop):
    """Phần A §5: ≥ 5 step, aligned, τ ≤ step_count; amendment 1: phải thuộc một quần thể (solved đã biết)."""
    return not pd.isna(pop) and step_count >= MIN_STEPS and status == "aligned" and bool(pd.isna(t) or t <= step_count)


def run_table(manifest, verified):
    rows = []
    for r in manifest.itertuples(index=False):
        t, solved = tau(r.incorrect_stages), None if pd.isna(r.solved) else bool(r.solved)
        rows.append({"traj_id": r.traj_id, "agent": r.agent, "bench": bench(r.source_relpath), "model": r.model, "task_name": r.task_name,
                     "fold": fold(r.task_name), "verified": r.traj_id in verified, "solved": solved, "step_count": int(r.step_count),
                     "tau": t, "incorrect_steps": incorrect_steps(r.incorrect_stages), "pop": population(solved, t),
                     "artifact_path": r.artifact_path if isinstance(r.artifact_path, str) else None})
    t = pd.DataFrame(rows)
    t["tau"] = pd.Series([r["tau"] for r in rows], index=t.index, dtype=object)  # giữ int/None, không để pandas đổi sang float/NaN
    return t
