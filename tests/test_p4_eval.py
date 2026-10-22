"""P4 phần đánh giá trên dữ liệu tổng hợp (design P4 §9): mã hóa báo động, τ̂ của B3, ghép FaaP, tự kiểm, và E1 chạy trọn."""
import json
import math
import shutil

import numpy as np
import pandas as pd
import pytest

from qcd import metrics, p3, p4, p4_eval
from qcd.detect import first_alarm, tie_u
from test_p3 import _runs


def test_outcomes_encode_failed_runs_and_b1p():
    runs = [{"traj_id": "s", "pop": "S", "fold": 0}, {"traj_id": "f", "pop": "F+", "fold": 0}, {"traj_id": "x", "pop": "F+", "fold": 0}]
    R = p4_eval.Runs([{**r, "agent": "OpenHands", "bench": "TB", "task_name": "t", "tau": 1, "T": 3, "verified": False, "G": frozenset()}
                      for r in runs])
    stats = {"s": None, "f": None, "x": [0.0, 0.5, 2.0]}
    a, fail, _ = p4_eval.outcomes(R, R.runs, lambda r: stats[r["traj_id"]], lambda r: (1.0, 0.5), 0)
    assert fail.tolist() == [True, True, False] and a.tolist() == [0, 0, 3]
    assert p4_eval.outcomes(R, R.runs, lambda r: stats[r["traj_id"]], lambda r: None, 0)[0].tolist() == [0, 0, 3]  # B1′: s_k ≥ 1
    cs = p4_eval.cell(R, R.pop == "S")
    assert p4_eval.s_rows("m", "M", "all", 0.1, [(a, fail, a)] * 2, R, cs, names=("pfa_run",))[0]["mean"] == 1.0  # S lỗi = có báo động
    cf = p4_eval.cell(R, R.pop == "F+")
    row = p4_eval.f_rows("m", "M", "all", 0.1, [(a, fail, a)] * 2, R, cf, names=("missed",))[0]
    assert row["mean"] == 0.5  # F⁺ lỗi = bỏ lỡ


def test_b3_hat_uses_channel_at_max_and_lowest_index_on_tie():
    hat = p4_eval.b3_hat({"r": [[0.0, 1.0, 2.0, 0.0], [0.0, 0.0, 3.0, 1.0]], "t": [[0.0, 2.0], [0.0, 2.0]]})
    assert hat({"traj_id": "r"}, None, 3) == 3  # kênh 1 đạt max (3 > 2): τ̂ = 1 + bước 0 cuối trước báo động = 3
    assert hat({"traj_id": "t"}, None, 2) == 2 and p4_eval.b3_hat({"t": [[0.0, 2.0], [1.0, 2.0]]})({"traj_id": "t"}, None, 2) == 2
