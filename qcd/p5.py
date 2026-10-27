"""P5 — RQ4 (amendment 5): train M1-6/M1-DS, đánh giá PFA và báo động trên TB2, độ trễ plugin, phiên thật.

Thiết kế: docs/2026-10-26-p5-design/design.md; định nghĩa: preregistration-part-b-amendment-5.md (G1–G9).
  python -I -X utf8 qcd/p5.py train --variant M1-6 --sessions results/p5-download/<run đợt 1>
  python -I -X utf8 qcd/p5.py rq4 --sessions <run đợt 1> --outcomes <run đợt 2> --train M1-6=<run> --train M1-DS=<run>
  python -I -X utf8 qcd/p5.py latency --sessions <run đợt 1> --train <run M1-6> --rq4 <run RQ4> [--modes observe,warn,strict] [--b0] [--trials-per-task] [--note "..."]
  python -I -X utf8 qcd/p5.py real --log <thư mục log của plugin>
`rq4` chỉ in đường dẫn run, không in metric nào.
"""
import argparse
import json
import marshal
import math
import os
import pathlib
import subprocess
import sys
import time
from collections import defaultdict

if __name__ == "__main__":  # -I không thêm thư mục nào vào sys.path; thêm gốc repo (đáng tin) để import qcd
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from qcd import claude_code, gbdt, metrics, models, p3, tb2, textops
from qcd.baselines import stat_b0
from qcd.detect import INF, first_alarm, tie_u, tune_objective
from qcd.features import FEATURES, Tracker
from qcd.models import llr_stats

VARIANTS, EXTRA = ("M1-6", "M1-DS"), ("plugin",)
WORKDIR = p3.PROCESSED / "p5"


def objective_any(val, stats, outer, agent=None):
    """Mục tiêu Phần B §4 không có ràng buộc D13: CodeTraceBench ở đây không có fold test hay fold hiệu chỉnh (TB2 là tập test, G3)."""
    if not any(r["pop"] == "F+" for r in val):
        return None
    return tune_objective([p3.encode(r, stats[r["traj_id"]], 0) for r in val])


def _table(run):
    import pandas as pd
    return pd.read_csv(pathlib.Path(run) / "table.csv")


def train(variant, sessions_run, processed=p3.PROCESSED, workdir=WORKDIR, results_root=p3.ROOT / "results"):
    """G3: tune bằng CV 5 fold (tune_block với 4 fold train, chấm fold còn lại), fit cuối trên cả 5 fold, seed 0–4; tự kiểm margin_c."""
    import pandas as pd
    started, start = p3._now(), p3._git_state(EXTRA)
    excl = set(_table(sessions_run)["task_name"])
    model_of = dict(pd.read_parquet(os.path.join(processed, "runs.parquet"), columns=["traj_id", "model"]).itertuples(index=False))
    runs = [r for r in p3.load(processed) if r["pop"] in ("S", "F+") and r["task_name"] not in excl
            and (variant == "M1-6" or model_of[r["traj_id"]].startswith("DeepSeek/"))]
    rows, t0 = [], time.perf_counter()
    for v in range(5):
        rows += p3.tune_block("M1", runs, tuple(f for f in range(5) if f != v), [(v, v)], obj=objective_any)["rows"]
    scores = defaultdict(list)
    for r in rows:
        scores[r["config_id"]].append(r["objective"])
    cid = p3.select(scores)
    cfg = p3.configs("M1")[cid]
    X, y = np.concatenate([r["X"] for r in runs]), np.concatenate([r["y"] for r in runs])
    pi, out_dir, sha, worst = float(y.mean()), p3._new_dir(workdir, f"train-{variant}-{{}}"), {}, 0.0
    Xall = np.concatenate([r["X"] for r in p3.load(processed)])  # DoD 6: seed 0 (bản đóng gói) trên toàn bộ features.parquet
    for s in p3.SEEDS:
        b = models.m1_fit(X, y, cfg, s)
        js = b.dump_model()
        trees = gbdt.compact(js)
        Xp = Xall if s == 0 else Xall[:: max(1, len(Xall) // 5000)]  # seed 1–4: mẫu đều khoảng 5.000 dòng, để giữ thời gian chạy
        worst = max(worst, *(abs(gbdt.margin_c(trees, list(x)) - m) for x, m in zip(Xp, models.m1_margin(b, Xp))))
        for name, write in ((f"m1_s{s}.json", lambda p: p.write_text(json.dumps(js), encoding="utf-8")),
                            (f"m1_s{s}.bin", lambda p: p.write_bytes(marshal.dumps(trees)))):
            write(out_dir / name)
            sha[name] = p3.sha256(out_dir / name)
    if not worst <= p3.PARITY_TOL:
        raise RuntimeError(f"tự kiểm: margin_c lệch LightGBM {worst:.2e} > {p3.PARITY_TOL}")
    counts = {f"{a}/{p}": sum(r["agent"] == a and r["pop"] == p for r in runs) for a in p3.AGENTS for p in ("S", "F+")}
    params = {"variant": variant, "sessions_run": str(sessions_run), "excluded_tasks": len(excl), "counts": counts,
              "selected": {"config_id": cid, **cfg}, "pi": pi, "logit_pi": math.log(pi / (1 - pi)), "parity_max_abs_diff": worst,
              "inputs_sha256": p3.input_hashes(processed), "outputs": str(out_dir), "outputs_sha256": sha,
              "seconds": round(time.perf_counter() - t0, 1)}
    return p3.write_run("p5-train", rows, params, started, results_root, extra=EXTRA, start=start)


def trial_stats(segments, trees, logit_pi, delta, c):
    """G2: chuỗi W của trial = nối các đoạn, mỗi đoạn (một prompt) reset CUSUM; feature theo Tracker(prompt) của đoạn."""
    out = []
    for prompt, steps in segments:
        tr = Tracker(prompt)
        out += llr_stats([gbdt.margin_c(trees, [f[k] for k in FEATURES]) for f in map(tr.update, steps)], logit_pi, delta, c)
    return out


def b0_stats(segments):
    return [x for _, steps in segments for x in stat_b0(len(steps))]


def _alarm(stats, seed, tid, thr):
    return stats is None or first_alarm(stats, tie_u(seed, tid), thr) is not None  # D8: run lỗi = có báo động (S) — F lỗi xử lý ở caller


def rq4_rows(trials, stats, methods, alphas=p3.ALPHAS, seeds=p3.SEEDS):
    """G4–G5 trên các trial S/F: ngưỡng theo 5 lượt, metric (PFA, báo động trên F), kỳ vọng tham chiếu, ngưỡng đóng gói, oracle, tầng độ dài, kiểm định."""
    rows = []
    S = [t for t in trials if t["pop"] == "S"]
    F = [t for t in trials if t["pop"] == "F"]
    tasksS, tasksF = sorted({t["task_name"] for t in S}), sorted({t["task_name"] for t in F})
    iS, iF = (np.array([{n: i for i, n in enumerate(ts)}[t["task_name"]] for t in xs], dtype=np.int64) for ts, xs in ((tasksS, S), (tasksF, F)))
    WS, WF = metrics.boot_counts(len(tasksS)), metrics.boot_counts(len(tasksF))
    T = np.array([t["T"] for t in F])
    q1, q2 = np.percentile(T, [100 / 3, 200 / 3]) if len(T) else (0, 0)
    tier = np.where(T <= q1, 0, np.where(T <= q2, 1, 2))
    A = {}
    for m in methods:
        for alpha in alphas:
            aS, aF, pos = np.zeros((len(seeds), len(S))), np.zeros((len(seeds), len(F))), []
            for si, s in enumerate(seeds):
                st = stats[(m, s)]
                thr = {}
                for j in range(5):
                    cal = [t for t in S if t["fold"] != j]
                    thr[j], n, why = p3.calibrate(cal, st, s, alpha, j)
                    rows.append({"section": "threshold", "method": m, "alpha": alpha, "seed": s, "outer": j, "h": thr[j][0], "u_h": thr[j][1],
                                 "n_cal": n, "inf_reason": why})
                    rows.append({"section": "expected", "method": m, "alpha": alpha, "seed": s, "outer": j, "n_cal": n,
                                 "mean": 0.0 if thr[j][0] == INF else metrics.expected_pfa(n, alpha),  # G5.3: e_j = 0 khi h = +∞ (kể cả do run lỗi)
                                 "n_test_tasks": len({t["task_name"] for t in S if t["fold"] == j})})  # trọng số E8.2 (M4)
                aS[si] = [_alarm(st[t["traj_id"]], s, t["traj_id"], thr[t["fold"]]) for t in S]
                fa = [None if st[t["traj_id"]] is None else first_alarm(st[t["traj_id"]], tie_u(s, t["traj_id"]), thr[t["fold"]]) for t in F]  # F lỗi = không báo (D8)
                aF[si] = [x is not None for x in fa]
                pos += [x / t["T"] for x, t in zip(fa, F) if x is not None]
                if s == 0:
                    sh, n, why = p3.calibrate(S, st, 0, alpha, -1)
                    rows.append({"section": "shipped", "method": m, "alpha": alpha, "seed": 0, "h": sh[0], "u_h": sh[1], "n_cal": n, "inf_reason": why})
            A[(m, alpha)] = aF
            one = np.ones_like(aS)
            for name, (point, boot) in (("pfa_task", metrics.task_mean(aS, one, iS, len(tasksS), WS)), ("pfa_run", metrics.ratio(aS, one, iS, len(tasksS), WS)),
                                        ("alarm_F", metrics.ratio(aF, np.ones_like(aF), iF, len(tasksF), WF))):
                r_ = {"section": "metric", "method": m, "alpha": alpha, "metric": name, **metrics.summary(point, boot),
                      "n_runs": aS.shape[1] if name != "alarm_F" else aF.shape[1]}
                r_["flag"] = name == "pfa_task" and r_["lo"] is not None and r_["lo"] > alpha  # cách đọc E8 (G5)
                rows.append(r_)
            rows.append({"section": "position", "method": m, "alpha": alpha, "metric": "a_over_T_median",
                         "mean": float(np.median(pos)) if pos else None, "n_runs": len(pos)})  # gộp mọi seed, chỉ mô tả
            for k in range(3):
                mk = tier == k
                rows.append({"section": "tier", "method": m, "alpha": alpha, "tier": k, "mean": float(aF[:, mk].mean()) if mk.any() else None,
                             "n_runs": int(mk.sum()), "q1": float(q1), "q2": float(q2)})
            for si, s in enumerate(seeds):  # oracle: chỉ mô tả, không CI (như mục 7.4)
                st, alF, pw = stats[(m, s)], [], []
                for j in range(5):
                    Sj, Fj = [t for t in S if t["fold"] == j], [t for t in F if t["fold"] == j]
                    if not Sj:
                        continue
                    th, pfa = metrics.oracle_threshold([(p3.max_stat(st[t["traj_id"]]), tie_u(s, t["traj_id"])) for t in Sj],
                                                       [t["task_name"] for t in Sj], [st[t["traj_id"]] is None for t in Sj], alpha)
                    alF += [st[t["traj_id"]] is not None and first_alarm(st[t["traj_id"]], tie_u(s, t["traj_id"]), th) is not None for t in Fj]
                    pw.append((pfa, len({t["task_name"] for t in Sj})))
                    rows.append({"section": "oracle", "method": m, "alpha": alpha, "seed": s, "outer": j, "pfa": pfa, "n_S": len(Sj),
                                 "n_tasks": pw[-1][1], "n_F": len(Fj)})
                rows.append({"section": "oracle", "method": m, "alpha": alpha, "seed": s, "outer": "all", "mean": float(np.mean(alF)) if alF else None,
                             "pfa": sum(p * w for p, w in pw) / sum(w for _, w in pw) if pw else None, "n_F": len(alF)})  # PFA gộp theo task (M4)
    ex = [r for r in rows if r["section"] == "expected"]
    rows += [{"section": "expected_mean", "method": m, "alpha": a, "seed": s,  # G5.3: trung bình e_j qua 5 lượt, trọng số = số task test có run S
              "mean": (sum(r["mean"] * r["n_test_tasks"] for r in g) / w) if (w := sum(r["n_test_tasks"] for r in g)) else None}
             for m in methods for a in alphas for s in seeds
             for g in [[r for r in ex if (r["method"], r["alpha"], r["seed"]) == (m, a, s)]]]
    rows += [{"section": "failed", "method": m, "seed": s, "pop": pop, "n": sum(stats[(m, s)][t["traj_id"]] is None for t in xs)}  # G4.1
             for m in methods for s in seeds for pop, xs in (("S", S), ("F", F))]
    if ("M1-6", 0.1) in A and ("B0", 0.1) in A:  # G5: kiểm định duy nhất
        d = A[("M1-6", 0.1)].mean(0) - A[("B0", 0.1)].mean(0)
        D = np.zeros(len(tasksF))
        np.add.at(D, iF, d)
        stat, p = metrics.perm_test(D, metrics.sign_matrix(len(tasksF)))
        point, boot = metrics.ratio(d[None], np.ones((1, len(d))), iF, len(tasksF), WF)
        sd = float(np.nanstd(boot[:, 0], ddof=1))
        rows.append({"section": "test", "method": "M1-6", "ref": "B0", "alpha": 0.1, "metric": "delta_alarm_F", **metrics.summary(point, boot),
                     "stat": stat, "p": p, "mde": 2.802 * sd, "n_tasks": len(tasksF),
                     "mde_design": 0.0166 * math.sqrt(271 / len(tasksF)) * 2.802})  # G5.6
    return rows


def _segments(trial):
    """G2.9, G1.3: các file session chính theo thời gian (bỏ tool_use_id trùng, N4); mỗi file bắt đầu (các) đoạn mới, W reset ở đầu mỗi đoạn."""
    return claude_code.runs_steps(tb2.main_runs(trial)[0])


def _train(run):
    P = json.loads((pathlib.Path(run) / "params.json").read_text(encoding="utf-8"))
    out = pathlib.Path(P["outputs"])
    for n, h in P["outputs_sha256"].items():
        if p3.sha256(out / n) != h:
            raise RuntimeError(f"{out / n}: sha256 không khớp params.json")
    return P, {s: marshal.loads((out / f"m1_s{s}.bin").read_bytes()) for s in p3.SEEDS}


def rq4(sessions_run, outcomes_run, train_runs, root=tb2.ROOT, results_root=p3.ROOT / "results"):
    """B7: trial S/F theo G1 (bảng của run đợt 2), thống kê M1-6, M1-DS (5 seed) và B0, rồi rq4_rows. Chỉ in đường dẫn run."""
    if "M1-6" not in train_runs:
        raise SystemExit("rq4 cần --train M1-6=RUN (kiểm định G5 so M1-6 với B0)")
    started, start = p3._now(), p3._git_state(EXTRA)
    oc = _table(outcomes_run).set_index("trial")
    trials, stats, segs = [], defaultdict(dict), {}
    for t in tb2.trial_dirs(root):
        pop = oc.loc[t.name, "pop"] if t.name in oc.index else ""
        if pop not in ("S", "F") or not oc.loc[t.name, "has_session"] or isinstance(oc.loc[t.name, "parse_error"], str):
            continue  # parse_error rỗng đọc từ csv thành NaN; có chuỗi = không parse được (G1)
        segs[t.name] = _segments(t)
        n = sum(len(s) for _, s in segs[t.name])
        if n == 0:
            continue
        trials.append({"traj_id": t.name, "task_name": tb2.task_of(t), "fold": int(oc.loc[t.name, "fold"]), "pop": pop, "T": n})
    meta = {}
    for v, run in train_runs.items():
        P, trees = _train(run)
        meta[v] = {"run": str(run), "selected": P["selected"], "outputs_sha256": P["outputs_sha256"]}
        for s in p3.SEEDS:
            for t in trials:
                try:
                    stats[(v, s)][t["traj_id"]] = trial_stats(segs[t["traj_id"]], trees[s], P["logit_pi"], P["selected"]["delta"], P["selected"]["c"])
                except ValueError:
                    stats[(v, s)][t["traj_id"]] = None  # D8
    for s in p3.SEEDS:
        stats[("B0", s)] = {t["traj_id"]: b0_stats(segs[t["traj_id"]]) for t in trials}
    rows = rq4_rows(trials, stats, (*train_runs, "B0"))
    rows += [{"section": "count", "pop": p, "n_trials": sum(t["pop"] == p for t in trials), "n_tasks": len({t["task_name"] for t in trials if t["pop"] == p})}
             for p in ("S", "F")]
    params = {"sessions_run": str(sessions_run), "outcomes_run": str(outcomes_run), "train": meta, "ruff": _out([textops.RUFF, "--version"]),
              "inputs_sha256": {f"{r}/{n}": p3.sha256(pathlib.Path(r) / n) for r in (sessions_run, outcomes_run) for n in ("params.json", "table.csv")}}
    return p3.write_run("p5-rq4", rows, params, started, results_root, extra=EXTRA, start=start)


def _out(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout.strip()
    except Exception as e:
        return type(e).__name__


def _invocations(trial):
    """Payload hook theo thứ tự cho một trial (G6): run của mọi file chính theo thời gian (tb2.main_runs, bỏ tool_use_id trùng, N4), mỗi run một
    UserPromptSubmit rồi mỗi lô một PostToolBatch; sau đó lô của subagent (có agent_id). Chỉ gồm call mà hook thấy (tb2.seen: có kết quả,
    không bị ngắt); file subagent hỏng bị bỏ (I3)."""
    sid, out = trial.name, []
    for r in tb2.main_runs(trial)[0]:
        out.append({"hook_event_name": "UserPromptSubmit", "session_id": sid, "prompt": r["prompt"]})
        for b in filter(None, map(tb2.seen, r["batches"])):
            out.append({"hook_event_name": "PostToolBatch", "session_id": sid,  # đúng khóa của payload thật (spike): không có cờ lỗi
                        "tool_calls": [{"tool_name": c["tool_name"], "tool_input": c["tool_input"], "tool_use_id": c["tool_use_id"],
                                        "tool_response": c["text"]} for c in b]})
    for f in tb2.subagent_sessions(trial):
        try:
            bs = tb2.sub_batches(f)
        except (ValueError, UnicodeDecodeError, MemoryError):
            continue
        out += [{"hook_event_name": "PostToolBatch", "session_id": sid, "agent_id": f.stem, "tool_calls": [{"tool_name": c["tool_name"], "tool_use_id": c["tool_use_id"], "tool_input": c["tool_input"], "tool_response": c["text"]} for c in b]}
                for b in bs]
    return out


def latency(sessions_run, train_run, rq4_run, modes, trials_per_task=None, b0=False, root=tb2.ROOT, results_root=p3.ROOT / "results", note=""):
    """G6: phát lại mọi lần gọi hook qua đúng lệnh của hooks.json (một tiến trình mỗi lần), bấm giờ từ ngoài; tự kiểm W với rq4 offline.

    b0: thêm một lượt "B0" (QCD_BASELINE_B0=1, chế độ observe) để đo độ trễ của B0 cùng cách (design §5.5).
    """
    import psutil
    import tempfile
    if b0 and ('observe' not in modes or trials_per_task):
        raise SystemExit('--b0 cần chế độ observe và không dùng --trials-per-task')
    sys.path.insert(0, str(p3.ROOT / "plugin"))
    import export as plugin_export
    started, start = p3._now(), p3._git_state(EXTRA)
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="qcd-latency-"))
    dst = plugin_export.export(tmp / "mk", train_run, rq4_run)
    hook = json.loads((dst / "hooks" / "hooks.json").read_text(encoding="utf-8"))["hooks"]["PostToolBatch"][0]["hooks"][0]
    cmd = [hook["command"], *[a.replace("${CLAUDE_PLUGIN_ROOT}", str(dst)) for a in hook.get("args", [])]]
    tab = _table(sessions_run)
    ok = set(tab.loc[tab["has_session"] & tab["parse_error"].isna(), "trial"])  # G1.6 (I3): bỏ trial không có hoặc không đọc được session chính
    trials = [t for t in tb2.trial_dirs(root) if t.name in ok]
    if trials_per_task:
        trials = sorted({tb2.task_of(t): t for t in reversed(trials)}.values())  # trial đầu tiên (theo tên) của mỗi task
    rows, cpu0 = [], psutil.cpu_percent(interval=1)
    passes = [*modes, "B0"] if b0 else list(modes)
    for mode in passes:
        data = tmp / f"data-{mode}"
        env = {**{k: v for k, v in os.environ.items() if not k.startswith("QCD_")}, "CLAUDE_PLUGIN_DATA": str(data), "CLAUDE_PLUGIN_ROOT": str(dst), "CLAUDE_PLUGIN_OPTION_MODE": "observe" if mode == "B0" else mode,
               "CLAUDE_PLUGIN_OPTION_ALPHA": "0.1", **({"QCD_BASELINE_B0": "1"} if mode == "B0" else {})}
        for t in trials:
            for p in _invocations(t):
                t0 = time.perf_counter()
                r = subprocess.run(cmd, input=json.dumps(p).encode(), env=env, capture_output=True)
                ms = (time.perf_counter() - t0) * 1000
                rows.append({"section": "call", "mode": mode, "trial": t.name, "event": p["hook_event_name"], "sub": "agent_id" in p,
                             "n_calls": len(p.get("tool_calls", [])), "tools": ";".join(sorted({c["tool_name"] for c in p.get("tool_calls", [])})),
                             "ms": ms, "rc": r.returncode})
    cpu1 = psutil.cpu_percent(interval=1)
    logs = [json.loads(l) for mode in modes for f in sorted((tmp / f"data-{mode}" / "log").glob("*.jsonl")) for l in open(f, encoding="utf-8")]
    try:
        worst, err = _latency_selfcheck(logs, train_run, trials), None
    except Exception as e:  # không mất run độ trễ khi tự kiểm lỗi (ghi run rồi mới báo lỗi)
        worst, err = None, f"{type(e).__name__}: {e}"
    import pandas as pd
    c = pd.DataFrame([r for r in rows if r["section"] == "call"])
    per_call = c[c.event == "PostToolBatch"].loc[lambda d: d.index.repeat(d.n_calls.clip(lower=1))]  # mỗi tool call nhận thời gian của lô (bảo thủ)
    # p50/p95/p99: nội suy tuyến tính, mặc định của pandas Series.quantile (G6.5, M6)
    summ = [{"section": "time_ms", "mode": mode, "unit": unit, "scope": scope, "q": q, "value": float(x.ms.quantile(q / 100)), "n": len(x)}
            for mode in passes for unit, d in (("invocation", c), ("tool_call", per_call)) for scope, x in [("all", d[d["mode"] == mode])]
            + [(f"tool:{k}", g) for k, g in d[d["mode"] == mode].groupby("tools")] for q in (50, 95, 99)]
    summ += [{"section": "budget", "mode": m_, "p95_tool_call_ms": v, "pass": v <= 200} for m_, v in
             ((m_, float(per_call[per_call["mode"] == m_].ms.quantile(0.95))) for m_ in modes)]
    params = {"sessions_run": str(sessions_run), "train_run": str(train_run), "rq4_run": str(rq4_run), "modes": list(modes),
              "trials_per_task": trials_per_task, "cmd": cmd, "selfcheck_max_abs_diff": worst, **({"selfcheck_error": err} if err else {}), "cpu_percent_start": cpu0, "cpu_percent_end": cpu1,
              "note": note, "tmp": str(tmp), "ruff": _out([textops.RUFF, "--version"]), "hook_python": _out([cmd[0], "--version"]), "nonzero_rc": int((c.rc != 0).sum()), "hook_errors": sum(bool(l["error"]) for l in logs)}
    res = p3.write_run("rq4-latency", summ + rows, params, started, results_root, extra=EXTRA, start=start)
    if err:
        raise RuntimeError(f"{res}: {err}")
    return res


def _latency_selfcheck(logs, train_run, trials):
    """G6.4: W trong log hook (luồng chính, mode đầu) = trial_stats offline của M1 seed 0 trên đúng các trial đã phát lại: cùng độ dài, sai lệch ≤ 1e-6."""
    if not logs:
        raise RuntimeError("tự kiểm độ trễ: không có dòng log nào của hook")
    P, trees = _train(train_run)
    got = defaultdict(list)
    for l in logs:
        if l["event"] == "PostToolBatch" and l["mode"] == logs[0]["mode"]:
            got[l["session"]] += l["ws"]
    worst = 0.0
    for t in trials:
        want, have = trial_stats(_segments(t), trees[0], P["logit_pi"], P["selected"]["delta"], P["selected"]["c"]), got.get(t.name, [])
        worst = max(worst, abs(len(want) - len(have)), *(abs(a - b) for a, b in zip(want, have)))
    if worst > 1e-6:
        raise RuntimeError(f"tự kiểm độ trễ: W của hook lệch offline {worst:.2e}")
    return worst


def real(log_dir, results_root=p3.ROOT / "results"):
    """Phiên thật (G7, mô tả): thời gian bên trong hook theo sự kiện, từ log của plugin trên máy user."""
    import pandas as pd
    started, start = p3._now(), p3._git_state(EXTRA)
    L = pd.DataFrame([json.loads(l) for f in sorted(pathlib.Path(log_dir).glob("*.jsonl")) for l in open(f, encoding="utf-8")])
    n_force = int(L.force_alarm.eq(True).sum()) if "force_alarm" in L else 0
    if n_force:
        L = L[L.force_alarm.ne(True)]  # dòng thử báo động bắt buộc không phải phiên thật (M5)
    rows = [{"section": "time_ms", "event": ev, "part": part, "q": q, "value": float(g[part].quantile(q / 100)), "n": int(g[part].notna().sum())}
            for ev, g in L.groupby("event") for part in ("t_total_ms", "t_import_ms", "t_load_ms", "t_lint_ms", "t_model_ms", "t_feat_ms", "t_score_ms",
                                                         "t_state_ms")
            if part in g and g[part].notna().any() for q in (50, 95, 99)]
    params = {"log_dir": str(log_dir), "n_lines": len(L), "n_force_alarm_dropped": n_force, "modes": L["mode"].value_counts().to_dict() if "mode" in L else {}, "days": sorted({str(x)[:10] for x in L.ts}), "errors": int((L.error != "").sum())}
    return p3.write_run("p5-real-sessions", rows, params, started, results_root, extra=EXTRA, start=start)


def main(argv=None):
    ap = argparse.ArgumentParser(description="P5 — RQ4 (amendment 5).")
    ap.add_argument("cmd", choices=("train", "rq4", "latency", "real"))
    ap.add_argument("--variant", choices=VARIANTS)
    ap.add_argument("--sessions")
    ap.add_argument("--outcomes")
    ap.add_argument("--train", action="append", default=[], help="rq4: V=RUN (lặp); latency: RUN")
    ap.add_argument("--rq4")
    ap.add_argument("--modes", default="observe,warn,strict")
    ap.add_argument("--trials-per-task", action="store_true")
    ap.add_argument("--b0", action="store_true")
    ap.add_argument("--note", default="")
    ap.add_argument("--log")
    a = ap.parse_args(argv)
    if a.cmd == "train":
        print(train(a.variant, a.sessions))
    elif a.cmd == "rq4":
        vs = [x.split("=", 1)[0] for x in a.train]
        if len(set(vs)) != len(vs):
            raise SystemExit(f"--train lặp variant: {vs}")
        runs = dict(x.split("=", 1) for x in a.train)
        for v, r in runs.items():
            if v not in VARIANTS or json.loads((pathlib.Path(r) / "params.json").read_text(encoding="utf-8"))["variant"] != v:
                raise SystemExit(f"--train {v}={r}: V phải thuộc {VARIANTS} và khớp variant trong params.json của run")
        print(rq4(a.sessions, a.outcomes, runs))
    elif a.cmd == "latency":
        modes = a.modes.split(",")
        if len(a.train) != 1 or not a.rq4 or not set(modes) <= {"observe", "warn", "strict"}:
            raise SystemExit("latency cần đúng một --train RUN, --rq4, và --modes trong {observe, warn, strict}")
        print(latency(a.sessions, a.train[0], a.rq4, modes, a.trials_per_task, a.b0, note=a.note))
    else:
        print(real(a.log))


if __name__ == "__main__":
    main()
