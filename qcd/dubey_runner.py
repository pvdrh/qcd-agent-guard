"""Chạy TRONG venv Dubey (Python 3.13), chỉ dùng thư viện chuẩn + package của tác giả @ d756e2d.

python -I dubey_runner.py <request.json> <response.json>
request: {"repo", "fit": {id: [step]}, "score": {id: [step]}, "jobs": [{"config": {"channels", K, ...}, "seed"}], "channels": bool}
response: list theo jobs; mỗi phần tử {"runs": {id: {"stat", "channels"?} | {"error"}}} hoặc {"error"} khi fit của job lỗi.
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

    built = {}  # Episode dựng một lần cho mọi job (design P3 D7)

    def episode(part, k, extended):
        if (part, k, extended) not in built:
            built[(part, k, extended)] = episode_from_trace(req[part][k], k, extended=extended)
        return built[(part, k, extended)]

    # Ngoại lệ dự kiến (Phần B amendment 1 E2): ValueError (gồm LinAlgError, TraceSchemaError của tác giả) và ArithmeticError.
    # Ngoại lệ khác là lỗi code: để lan ra, cả lần gọi dừng.
    expected = (ValueError, ArithmeticError)
    out = []
    for job in req["jobs"]:
        cfg = dict(job["config"])
        channels = tuple(cfg.pop("channels"))
        extended = "x" in channels  # kênh x chỉ có khi dựng Episode mở rộng
        # sắp theo id: tác giả tách 85/15 theo vị trí trong list, nên thứ tự dict của caller không được đổi kết quả.
        # Dựng ngoài try: trace train hỏng là lỗi dữ liệu, không phải cấu hình lỗi.
        fit = [episode("fit", k, extended) for k in sorted(req["fit"])]
        try:  # lỗi khi fit = cấu hình lỗi (E2.4)
            mon = ChannelMaxESNMonitor(Standardizer().fit(fit), cusum=True, seed=job["seed"], channels=channels, **cfg)
            mon.fit(fit)
        except expected as e:
            out.append({"error": f"{type(e).__name__}: {e}"})
            continue
        runs = {}
        for k in req["score"]:
            try:  # lỗi khi chấm một episode = run lỗi (E2.1)
                ep = episode("score", k, extended)
                runs[k] = {"stat": [float(x) for x in mon.score_episode(ep)]}  # score_step từng bước = max qua kênh
                if req["channels"]:
                    runs[k]["channels"] = [[float(x) for x in sub.score_episode_components(ep)["fused"]] for sub in mon.subs]
            except expected as e:
                runs[k] = {"error": f"{type(e).__name__}: {e}"}
        out.append({"runs": runs})
    with open(resp_path, "w", encoding="utf-8") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main(*sys.argv[1:3])
