from qcd import p5


def test_objective_any_has_no_fold_guard_and_needs_failures():
    S = {"traj_id": "s", "agent": "OpenHands", "fold": 0, "pop": "S", "tau": None}
    F = {"traj_id": "f", "agent": "OpenHands", "fold": 1, "pop": "F+", "tau": 2}
    assert p5.objective_any([S], {"s": [0.0, 1.0]}, outer=0) is None
    assert p5.objective_any([S, F], {"s": [0.0, 1.0], "f": [0.0, 5.0, 6.0]}, outer=0) == 1.0
