"""P4 trên dữ liệu thật, không tính metric nào: hồi quy của m1_fit (design P4 P4-D1)."""
import hashlib
import json

import pytest

from qcd import p3

pytestmark = pytest.mark.skipif(not p3.PROCESSED.is_dir(), reason="chưa có dữ liệu đã xử lý")
P3_FINAL = p3.ROOT / "results" / "p3-final" / "20261022-003359_seed0"


@pytest.fixture(scope="module")
def runs():
    return p3.load()


def test_m1_refit_reproduces_p3_model(runs):
    """Fit lại M1 outer 0 seed 0 (chỉ fold train) phải cho đúng model P3 đã ghi: sửa tên cột của m1_fit không đổi đường M1."""
    prm = json.loads((P3_FINAL / "params.json").read_text(encoding="utf-8"))
    train = p3.pick(runs, p3.outer_roles(0)["train"])
    model = p3.method_stats("M1", [prm["selected"]["M1"]["0"]], train, train[:1])[(0, 0)]["model"]
    sha = hashlib.sha256(json.dumps(model.dump_model()).encode("utf-8")).hexdigest()
    assert sha == prm["outputs_sha256"]["m1_outer0_seed0.json"]
