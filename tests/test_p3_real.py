"""p3.load() trên dữ liệu thật: số run và quần thể khớp run P1 (results/p1-pipeline/20261020-230601_seed0)."""
from collections import Counter

import pytest

from qcd import p3

pytestmark = pytest.mark.skipif(not p3.PROCESSED.is_dir(), reason="chưa có dữ liệu đã xử lý")


def test_load_matches_p1_counts():
    runs = p3.load()
    assert len(runs) == 2765 and Counter(r["pop"] for r in runs) == {"S": 1214, "F+": 1012, "F0": 539}
    assert sum(len(r["X"]) for r in runs) == 119225
    assert all(r["X"].shape[1] == len(p3.FEATURES) and len(r["b1"]) == len(r["X"]) == len(r["dubey"]) for r in runs)
