"""Chạy TRONG venv Dubey (Python 3.13), chỉ dùng thư viện chuẩn + package của tác giả @ d756e2d.

python -I dubey_runner.py <request.json> <response.json>
request: {"repo", "fit": {id: [step]}, "score": {id: [step]}, "config": {"channels", K, ...}, "seed"}
"""
import json
import sys


def main(req_path, resp_path):
    with open(req_path, encoding="utf-8") as f:
        req = json.load(f)
    sys.path.insert(0, req["repo"])
    from derail.common import Standardizer
    from derail.monitor.esn import ChannelMaxESNMonitor
    from derail.telemetry.adapter import episode_from_trace

    cfg = dict(req["config"])
    channels = tuple(cfg.pop("channels"))
    extended = "x" in channels  # kênh x chỉ có khi dựng Episode mở rộng
    # sắp theo id: tác giả tách 85/15 theo vị trí trong list, nên thứ tự dict của caller không được đổi kết quả
    fit = [episode_from_trace(v, k, extended=extended) for k, v in sorted(req["fit"].items())]
    mon = ChannelMaxESNMonitor(Standardizer().fit(fit), cusum=True, seed=req["seed"], channels=channels, **cfg)
    mon.fit(fit)
    out = {}
    for k, v in req["score"].items():
        ep = episode_from_trace(v, k, extended=extended)
        out[k] = {"stat": [float(x) for x in mon.score_episode(ep)],  # score_step từng bước = max qua kênh
                  "channels": [[float(x) for x in sub.score_episode_components(ep)["fused"]] for sub in mon.subs]}
    with open(resp_path, "w", encoding="utf-8") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main(*sys.argv[1:3])
