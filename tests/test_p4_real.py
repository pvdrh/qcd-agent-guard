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


def test_replay_matches_p3_m1_statistics():
    """P4-D16 trên 3 run đầu (theo traj_id) mỗi scaffold: feature online + gbdt.py + CUSUM khớp thống kê M1 (seed 0, vai trò test) của P3.

    Chỉ đọc step, feature và thống kê đã ghi; không đọc nhãn.
    """
    import math
    import pathlib

    import pandas as pd

    from qcd import gbdt, p4_eval
    from qcd.features import steps_from_frame
    prm = json.loads((P3_FINAL / "params.json").read_text(encoding="utf-8"))
    out = pathlib.Path(prm["outputs"])
    info = pd.read_parquet(p3.PROCESSED / "runs.parquet", columns=["traj_id", "agent", "task", "fold", "include"])
    pick = info[info["include"]].sort_values("traj_id").groupby("agent").head(3).set_index("traj_id")
    ids = list(pick.index)
    steps = pd.read_parquet(p3.PROCESSED / "steps.parquet", filters=[("traj_id", "in", ids)]).sort_values(["traj_id", "k"])
    ref = {r.traj_id: r.stats for r in pd.read_parquet(out / "predictions.parquet", columns=["traj_id", "stats"],
                                                       filters=[("method", "==", "M1"), ("seed", "==", 0), ("role", "==", "test"),
                                                                ("traj_id", "in", ids)]).itertuples(index=False)}
    pis = p4_eval.fit_params(P3_FINAL)
    for tid, g in steps.groupby("traj_id"):
        r = pick.loc[tid]
        k, cfg = int(r.fold), prm["selected"]["M1"][str(r.fold)]
        res = p4_eval.replay(r.task or "", r.agent, steps_from_frame(g), gbdt.load(out / f"m1_outer{k}_seed0.json"),
                             math.log(pis[("M1", k, 0)] / (1 - pis[("M1", k, 0)])), cfg["delta"], cfg["c"])
        assert len(res) == len(ref[tid]) and max(abs(w - x) for (w, _, _), x in zip(res, ref[tid])) <= 1e-6, tid
    assert set(pick.agent) == set(p3.AGENTS)
