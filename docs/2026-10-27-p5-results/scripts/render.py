"""Sinh bang.md của báo cáo P5 (RQ4, amendment 5 G4–G6) từ hai run: p5-rq4 và rq4-latency.

Chạy từ gốc repo (chỉ đọc results/):
  python -I -X utf8 docs/2026-10-27-p5-results/scripts/render.py
Script viết sau khi đã thấy kết quả của hai run. Nó chỉ đọc lại số trong table.csv, params.json, env.txt: định dạng, làm tròn, sắp xếp,
đếm dòng `call`, và gom hai tên tool rác vào nhóm "khác". Phân vị của nhóm gom tính lại từ dòng `call` bằng nội suy tuyến tính (như
pandas `Series.quantile`, G6.5); mọi phân vị khác lấy nguyên từ section `time_ms`, và script dừng nếu cách tính lại không trùng section đó.
Không tính metric mới. Số mà run không có thì ghi "không có trong run".
"""
import csv
import json
import math
import pathlib
import re
from collections import defaultdict

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(__file__).resolve().parents[1] / "bang.md"
RQ4 = "results/p5-rq4/20261027-141314_seed0"
LAT = "results/rq4-latency/20261027-172338_seed0"
METHODS, ALPHAS, SEEDS = ("M1-6", "M1-DS", "B0"), ("0.1", "0.05"), ("0.0", "1.0", "2.0", "3.0", "4.0")
MODES, BUDGET_MS = ("observe", "warn", "strict", "B0"), 200
STD = re.compile(r"[A-Za-z_][A-Za-z0-9_-]*")  # tên tool hợp lệ; tên khác là văn bản do model sinh sai định dạng (data card TB2, đợt 1)
NA = "không có trong run"


def load(run):
    d = ROOT / run
    with open(d / "table.csv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    return rows, json.loads((d / "params.json").read_text(encoding="utf-8")), (d / "env.txt").read_text(encoding="utf-8").splitlines()


def num(x):
    return None if x in ("", None) else float(x)


def v(x, d=3):
    x = num(x) if isinstance(x, str) else x
    if x is None:
        return "—"
    return "+∞" if math.isinf(x) else f"{x:.{d}f}".replace(".", ",").replace("-", "−")


def a_(a):
    return a.replace(".", ",")


def sel(rows, sec, **kw):
    return [r for r in rows if r["section"] == sec and all(r[k] == val for k, val in kw.items())]


def one(rows, sec, **kw):
    x = sel(rows, sec, **kw)
    if len(x) != 1:
        raise SystemExit(f"{sec} {kw}: {len(x)} dòng, cần đúng 1")
    return x[0]


def uniq(vals, what):
    s = set(vals)
    if len(s) != 1:
        raise SystemExit(f"{what}: khác nhau giữa phương pháp/seed {sorted(s)}")
    return s.pop()


def table(header, body):
    return "\n".join(["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + ["| " + " | ".join(map(str, r)) + " |" for r in body]) + "\n"


def fmt(r):
    """trung bình ± sd [lo; hi] (metrics.summary)."""
    return v(r["mean"]) + (f" ± {v(r['sd'])}" if r["sd"] else "") + (f" [{v(r['lo'])}; {v(r['hi'])}]" if r["lo"] else "")


def provenance(R, P, E, L, PL, EL):
    env = lambda lines, k: next(l.split("=", 1)[1] for l in lines if l.startswith(k + "="))
    both = lambda f: [f(P, E), f(PL, EL)]
    rows = [
        ["Run", f"`{RQ4}`", f"`{LAT}`"],
        ["`code_commit` đầu / cuối", *both(lambda p, e: f"`{p['code_commit_start']}` / `{p['code_commit']}`")],
        ["`code_dirty` đầu / cuối", *both(lambda p, e: f"{str(p['code_dirty_start']).lower()} / {str(p['code_dirty']).lower()}")],
        ["`started_at` – `finished_at`", *both(lambda p, e: f"{p['started_at']} – {p['finished_at']}")],
        ["Máy (`env.txt`)", *both(lambda p, e: "; ".join(e[:3]))],
        ["Python (`env.txt`)", *both(lambda p, e: env(e, "python").split()[0])],
        ["lightgbm / numpy / pandas", *both(lambda p, e: " / ".join(p["versions"][k] for k in ("lightgbm", "numpy", "pandas")))],
        ["ruff", P["ruff"], PL["ruff"]],
        ["sha256 model seed 0 (`m1_s0.bin`)", "; ".join(f"{k} `{x['outputs_sha256']['m1_s0.bin']}`" for k, x in P["train"].items()), "—"],
        ["Đầu vào", f"đợt 1 `{P['sessions_run']}`; đợt 2 `{P['outcomes_run']}`; "
         + "; ".join(f"{k} `{x['run']}` (config_id {x['selected']['config_id']})" for k, x in P["train"].items()),
         f"đợt 1 `{PL['sessions_run']}`; train `{PL['train_run']}`; rq4 `{PL['rq4_run']}`"],
        ["Chế độ đo (`modes`) / `trials_per_task`", "—", f"{', '.join(PL['modes'])} (+ lượt B0: dòng `mode` = B0 trong table) / "
                                                         f"{str(PL['trials_per_task']).lower()}"],
        ["Lệnh hook (`cmd`)", "—", "`" + " ".join(PL["cmd"]) + "`"],
        ["Python của hook / ruff", "—", f"{PL['hook_python']} / {PL['ruff']}"],
        ["`selfcheck_max_abs_diff` / `nonzero_rc` / `hook_errors`", "—",
         f"{str(PL['selfcheck_max_abs_diff']).replace('.', ',')} / {PL['nonzero_rc']} / {PL['hook_errors']}" + (f" (lỗi: {PL['selfcheck_error']})" if "selfcheck_error" in PL else "")],
        ["% CPU đầu / cuối (`psutil`)", "—", f"{v(PL['cpu_percent_start'], 1)} / {v(PL['cpu_percent_end'], 1)}"],
        ["Ghi chú (`note`, nguyên văn)", "—", PL["note"]],
    ]
    return "## Bảng 0 — Nguồn gốc hai run\n\n" + table(["Mục", "p5-rq4", "rq4-latency"], rows)


def counts(R):
    c = {r["pop"]: r for r in sel(R, "count")}
    out = "## Bảng 1 — Đếm\n\nNguồn: section `count`, `expected` (n hiệu chỉnh, task S test), `oracle` (trial theo fold test), `failed`.\n\n"
    out += table(["Quần thể", "Trial", "Task"], [[p, int(num(c[p]["n_trials"])), int(num(c[p]["n_tasks"]))] for p in ("S", "F")])
    body, tot = [], [0, 0, 0]
    for j in "01234":
        n_cal, n_tt = uniq(((r["n_cal"], r["n_test_tasks"]) for r in sel(R, "expected", outer=j)), f"expected lượt {j}")
        n_s, n_t, n_f = uniq(((r["n_S"], r["n_tasks"], r["n_F"]) for r in sel(R, "oracle", outer=j)), f"oracle lượt {j}")
        assert n_tt == n_t, (j, n_tt, n_t)
        row = [int(num(x)) for x in (n_cal, n_tt, n_s, n_f)]
        tot = [a + b for a, b in zip(tot, row[1:])]
        body.append([j, *row])
    body.append(["tổng", "—", *tot])
    out += "\n" + table(["Lượt j", "n hiệu chỉnh (task có trial S ở 4 fold còn lại)", "Task có trial S ở fold test", "Trial S ở fold test",
                         "Trial F ở fold test"], body)
    out += "\nGiống nhau ở mọi phương pháp × α × seed (script kiểm). Trial lỗi khi tính thống kê (section `failed`, G4.1):\n\n"
    out += table(["Phương pháp", "Quần thể", "n ở seed 0–4"],
                 [[m, p, "; ".join(str(int(num(one(R, "failed", method=m, pop=p, seed=s)["n"]))) for s in SEEDS)] for m in METHODS for p in ("S", "F")])
    return out


def thresholds(R):
    th = sel(R, "threshold")
    n_inf = sum(math.isinf(num(r["h"])) for r in th)
    out = (f"## Bảng 2 — Ngưỡng theo lượt (h (u_h)), mọi phương pháp × α × seed\n\nNguồn: section `threshold`. Ô h = +∞: {n_inf}/{len(th)}."
           " n hiệu chỉnh của từng lượt ở Bảng 1.\n\n")
    for a in ALPHAS:
        cell = lambda r: f"+∞ ({r['inf_reason']})" if math.isinf(num(r["h"])) else f"{v(r['h'])} ({v(r['u_h'])})"
        out += f"### α = {a_(a)}\n\n" + table(["Phương pháp", "Seed", *(f"Lượt {j}" for j in range(5))],
                                              [[m, int(num(s)), *(cell(one(R, "threshold", method=m, alpha=a, seed=s, outer=j)) for j in "01234")]
                                               for m in METHODS for s in SEEDS]) + "\n"
    out += "### Ngưỡng đóng gói (mọi fold, seed 0; G4.5)\n\nNguồn: section `shipped`. Không dùng cho metric nào.\n\n"
    out += table(["Phương pháp", "α", "h", "u_h", "n hiệu chỉnh (task)", "inf_reason"],
                 [[m, a_(a), v(r["h"]), v(r["u_h"]), int(num(r["n_cal"])), r["inf_reason"] or "—"]
                  for m in METHODS for a in ALPHAS for r in [one(R, "shipped", method=m, alpha=a)]])
    return out


def metric_tab(R):
    names = {"pfa_task": "PFA theo trọng số task", "pfa_run": "PFA theo run", "alarm_F": "tỷ lệ báo động trên F"}
    body = []
    for a in ALPHAS:
        for m in METHODS:
            for k in names:
                r = one(R, "metric", method=m, alpha=a, metric=k)
                flag = ("có" if r["flag"] == "True" else "không") if k == "pfa_task" else "—"
                body.append([m, a_(a), f"{names[k]} (`{k}`)", fmt(r), *(v(r[f"s{i}"]) for i in range(5)), int(num(r["n_runs"])), flag])
    out = ("## Bảng 3 — Metric chính theo phương pháp × α (G5.1–G5.3)\n\nNguồn: section `metric`. Trung bình 5 seed ± sd (ddof 1) "
           "[CI 95% bootstrap theo cụm task]; s0 là seed của model đóng gói. Cờ: cận dưới CI của PFA theo trọng số task > α (E8).\n\n")
    out += table(["Phương pháp", "α", "Metric", "Trung bình ± sd [CI]", "s0 (đóng gói)", "s1", "s2", "s3", "s4", "Trial", "Cờ"], body)
    over = [(m, a, k, r) for a in ALPHAS for m in METHODS for k in ("pfa_task", "pfa_run")
            for r in [one(R, "metric", method=m, alpha=a, metric=k)] if round(num(r["mean"]), 3) > float(a)]
    out += "\nÔ có PFA điểm (trung bình 5 seed, 3 chữ số) > α, kèm CI:\n\n"
    out += "".join(f"- {m}, α = {a_(a)}, `{k}`: {fmt(r)}\n" for m, a, k, r in over) or "- không có\n"
    out += f"\nSố ô có cờ: {sum(r['flag'] == 'True' for r in sel(R, 'metric'))}/{len(sel(R, 'metric', metric='pfa_task'))} ô `pfa_task`.\n"
    return out


def expected(R):
    out = ("## Bảng 4 — Kỳ vọng tham chiếu e_j = 1 − r/(n+1) theo lượt (G5.3)\n\nNguồn: section `expected` và `expected_mean`. "
           "Giống nhau ở mọi phương pháp × seed (script kiểm).\n\n")
    body = []
    for a in ALPHAS:
        es = [uniq((r["mean"] for r in sel(R, "expected", alpha=a, outer=j)), f"e_{j}") for j in "01234"]
        em = uniq((r["mean"] for r in sel(R, "expected_mean", alpha=a)), "expected_mean")
        body.append([a_(a), *(v(e) for e in es), v(em)])
    return out + table(["α", *(f"e_{j}" for j in range(5)), "Trung bình có trọng số (task S test)"], body)


def oracle(R):
    out = ("## Bảng 5 — Tỷ lệ báo động trên F ở PFA khớp nhau (ngưỡng oracle trên trial S của fold test; G5.4 b; chỉ mô tả)\n\n"
           "Nguồn: section `oracle`, dòng `outer` = all. Ô: tỷ lệ báo động trên F gộp 5 fold (PFA thực đạt gộp theo task). "
           "Run chỉ ghi giá trị từng seed; cột trung bình 5 seed (G5.4 b) là trung bình cộng 5 giá trị đó, tính ở script này "
           "(xếp loại theo G9 chờ user).\n\n")
    body = []
    for b in ALPHAS:
        for m in METHODS:
            rs = [one(R, "oracle", method=m, alpha=b, seed=s, outer="all") for s in SEEDS]
            mean5 = lambda c: sum(num(r[c]) for r in rs) / len(rs)
            body.append([m, a_(b), *(f"{v(r['mean'])} ({v(r['pfa'])})" for r in rs), uniq((int(num(r["n_F"])) for r in rs), "n_F"),
                         f"{v(mean5('mean'))} ({v(mean5('pfa'))})"])
    out += table(["Phương pháp", "β", *(f"seed {i}" for i in range(5)), "Trial F", "Trung bình 5 seed"], body)
    out += "\nPFA oracle theo lượt (trên trial S của chính fold test), từng seed:\n\n"
    out += table(["Phương pháp", "β", "Lượt", "Trial S", "Task S", "Trial F", "PFA ở seed 0–4"],
                 [[m, a_(b), j, *(int(num(rs[0][c])) for c in ("n_S", "n_tasks", "n_F")), "; ".join(v(r["pfa"]) for r in rs)]
                  for b in ALPHAS for m in METHODS for j in "01234" for rs in [[one(R, "oracle", method=m, alpha=b, seed=s, outer=j) for s in SEEDS]]])
    return out


def position_tier(R):
    out = ("## Bảng 6 — Vị trí báo động đầu tiên a/T trên trial F có báo động (G5.4 a; chỉ mô tả)\n\n"
           "Nguồn: section `position`. Trung vị gộp 5 seed; n là số cặp (trial F, seed) có báo động.\n\n")
    out += table(["Phương pháp", "α", "Trung vị a/T", "n"],
                 [[m, a_(a), v(r["mean"]), int(num(r["n_runs"]))] for a in ALPHAS for m in METHODS for r in [one(R, "position", method=m, alpha=a)]])
    q1, q2 = uniq((r["q1"] for r in sel(R, "tier")), "q1"), uniq((r["q2"] for r in sel(R, "tier")), "q2")
    n = [uniq((r["n_runs"] for r in sel(R, "tier", tier=k)), f"n tầng {k}") for k in ("0.0", "1.0", "2.0")]
    hdr = [f"T ≤ {v(q1, 0)} ({int(num(n[0]))} trial)", f"{v(q1, 0)} < T ≤ {v(q2, 0)} ({int(num(n[1]))} trial)", f"T > {v(q2, 0)} ({int(num(n[2]))} trial)"]
    out += (f"\n## Bảng 7 — Tỷ lệ báo động trên F theo tam phân vị độ dài T (G5.4 c; chỉ mô tả)\n\nNguồn: section `tier`. q1 = {v(q1, 0)}, "
            f"q2 = {v(q2, 0)} (phân vị 33⅓ và 66⅔ của T trên mọi trial F). Ô: trung bình 5 seed.\n\n")
    out += table(["Phương pháp", "α", *hdr], [[m, a_(a), *(v(one(R, "tier", method=m, alpha=a, tier=k)["mean"]) for k in ("0.0", "1.0", "2.0"))]
                                               for a in ALPHAS for m in METHODS])
    return out


def test(R):
    r = one(R, "test")
    p, mde = num(r["p"]), v(r["mde"])
    out = ("## Bảng 8 — Kiểm định duy nhất (G5.5): hoán vị đổi dấu ở mức task, tỷ lệ báo động trên F, M1-6 − B0, α = 0,1\n\n"
           "Nguồn: section `test`. Δ = trung bình d_r trên trial F, d_r = f_r(M1-6) − f_r(B0), f_r là tỷ lệ seed có báo động; vì vậy chỉ có "
           f"một giá trị (`n_seeds_defined` = {int(num(r['n_seeds_defined']))}), không có sd. MDE = 2,802 × sd bootstrap của Δ (G5.6); "
           "MDE_design = 0,0166 × √(271/n_F) × 2,802, n_F là số task có trial F; ước lượng trước của amendment 5 G5.6: 0,09.\n\n")
    out += table(["So sánh", "Δ [CI 95%]", "Thống kê Σ_t D_t", "p hai phía", "MDE", "MDE_design", "Task có trial F", "boot_dropped"],
                 [[f"{r['method']} − {r['ref']}", f"{v(r['mean'])} [{v(r['lo'])}; {v(r['hi'])}]", v(r["stat"]), v(p, 5), mde, v(r["mde_design"]),
                   int(num(r["n_tasks"])), int(num(r["boot_dropped"]))]])
    sentence = (f"Trên TB2, dữ liệu không phân biệt được tỷ lệ báo động trên run thất bại giữa M1 và B0; với cỡ mẫu này, chỉ hiệu khoảng {mde} "
                "trở lên mới có khả năng được phát hiện." if p >= 0.05 else
                f"Trên TB2, tỷ lệ báo động trên run thất bại của M1-6 và B0 khác nhau có ý nghĩa thống kê (Δ = {v(r['mean'])} "
                f"[{v(r['lo'])}; {v(r['hi'])}]; p = {v(p, 5)}).")
    return out + f"\np {'≥' if p >= 0.05 else '<'} 0,05 → câu đọc ghi sẵn (amendment 5 G5.7, ⟨MDE⟩ = MDE theo sd bootstrap):\n\n> {sentence}\n"


def label(tools):
    if not tools:
        return "(UserPromptSubmit, không có tool)"
    return ";".join(sorted({n if STD.fullmatch(n) else "khác" for n in tools.split(";")}))


def show(lab):
    return lab if lab.startswith("(") else ";".join(x if x == "khác" else f"`{x}`" for x in lab.split(";"))


def latency(L):
    calls = sel(L, "call")
    vals = defaultdict(list)  # (mode, unit, tools) → ms; tool_call: mỗi tool call nhận thời gian của lô (G6.5), như p5.latency
    for r in calls:
        vals[(r["mode"], "invocation", r["tools"])].append(float(r["ms"]))
        if r["event"] == "PostToolBatch":
            vals[(r["mode"], "tool_call", r["tools"])] += [float(r["ms"])] * max(int(float(r["n_calls"])), 1)
    tm = sel(L, "time_ms")
    worst = 0.0
    for r in tm:  # tự kiểm: cách tính lại từ dòng call trùng section time_ms
        x = [y for (m, u, _), ys in vals.items() if (m, u) == (r["mode"], r["unit"]) for y in ys] if r["scope"] == "all" else \
            vals[(r["mode"], r["unit"], r["scope"][len("tool:"):])]
        if len(x) != int(num(r["n"])):
            raise SystemExit(f"time_ms {r['mode']} {r['unit']} {r['scope'][:40]}: n {len(x)} ≠ {r['n']}")
        worst = max(worst, abs(float(np.percentile(x, float(r["q"]))) - float(r["value"])))
    if worst > 1e-9:
        raise SystemExit(f"tính lại phân vị lệch time_ms: {worst}")
    tv = {(r["mode"], r["unit"], r["scope"], r["q"]): float(r["value"]) for r in tm}

    out = "## Bảng 9 — Độ trễ tính toán: số lần gọi hook được phát lại (G6.4)\n\nNguồn: dòng `call` của rq4-latency (đếm).\n\n"
    body = []
    for m in MODES:
        c = [r for r in calls if r["mode"] == m]
        ev = lambda e, s: sum(r["event"] == e and r["sub"] == s for r in c)
        body.append([m, ev("UserPromptSubmit", "False"), ev("PostToolBatch", "False"), ev("PostToolBatch", "True"), len(c),
                     sum(int(float(r["n_calls"])) for r in c if r["event"] == "PostToolBatch"), sum(float(r["rc"]) != 0 for r in c)])
    out += table(["Chế độ", "UserPromptSubmit", "PostToolBatch luồng chính", "PostToolBatch subagent", "Tổng lần gọi", "Tool call", "Mã thoát ≠ 0"], body)

    out += ("\n## Bảng 10 — Độ trễ tính toán gộp (ms), theo chế độ và đơn vị (G6.5)\n\nNguồn: section `time_ms`, scope all. Bấm giờ từ ngoài, "
            "từ lúc khởi chạy tới lúc tiến trình thoát. Đơn vị tool call: mỗi tool call nhận thời gian của lô chứa nó (bảo thủ). B0 chỉ để tham chiếu.\n\n")
    out += table(["Chế độ", "Đơn vị", "n", "p50", "p95", "p99"],
                 [[m, u, int(num(one(L, "time_ms", mode=m, unit=u, scope="all", q="50.0")["n"])), *(v(tv[(m, u, "all", q)], 1) for q in ("50.0", "95.0", "99.0"))]
                  for m in MODES for u in ("tool_call", "invocation")])

    b = sel(L, "budget")
    main = max(b, key=lambda r: float(r["p95_tool_call_ms"]))
    ok = all(r["pass"] == "True" for r in b)
    out += (f"\n## Bảng 11 — Ngân sách p95 ≤ {BUDGET_MS} ms mỗi tool call (Phần B §7; G6.5)\n\nNguồn: section `budget` (chỉ các chế độ đo trên mọi "
            "lần gọi; B0 không tính).\n\n")
    out += table(["Chế độ", "p95 mỗi tool call (ms)", "Đạt (≤ 200 ms)"], [[r["mode"], v(r["p95_tool_call_ms"], 1), "đạt" if r["pass"] == "True" else "không đạt"] for r in b])
    out += (f"\nSố chính (p95 lớn nhất qua các chế độ): {v(main['p95_tool_call_ms'], 1)} ms ({main['mode']}). "
            f"Kết luận theo G6.5: **{'đạt' if ok else 'không đạt'}**. Tham chiếu B0: p95 mỗi tool call {v(tv[('B0', 'tool_call', 'all', '95.0')], 1)} ms.\n")

    bad = sorted({n for r in calls for n in r["tools"].split(";") if n and not STD.fullmatch(n)}, key=len)
    desc = lambda n: f"`{n}`" if len(n) <= 40 else f"đoạn văn bản {len(n)} ký tự, kết thúc bằng `{n[n.rfind('<'):]}`"
    for u in ("tool_call", "invocation"):
        groups = defaultdict(list)
        for k in sorted({t for (m, uu, t) in vals if uu == u}):
            groups[label(k)].append(k)
        body = []
        for lab, keys in groups.items():
            n = uniq((sum(len(vals[(m, u, k)]) for k in keys) for m in MODES), f"n của {lab[:40]} qua các chế độ")
            q = {(m, qq): (tv[(m, u, "tool:" + keys[0], qq)] if len(keys) == 1 else float(np.percentile([y for k in keys for y in vals[(m, u, k)]], float(qq))))
                 for m in MODES for qq in ("50.0", "95.0", "99.0")}
            over = [m for m in MODES if q[(m, "95.0")] > BUDGET_MS]
            body.append((-n, lab, [show(lab) + (" †" if len(keys) > 1 else ""), n, *(v(q[(m, qq)], 1) for m in MODES for qq in ("50.0", "95.0", "99.0")),
                                   ", ".join(over) or "—"]))
        out += (f"\n## Bảng {12 if u == 'tool_call' else 13} — Độ trễ tính toán (ms) theo loại tool, đơn vị {u} (G6.5; so với 200 ms chỉ mô tả)\n\n"
                "Nguồn: section `time_ms`, scope `tool:<tập tên tool trong lô>`; sắp theo n giảm dần. n giống nhau ở mọi chế độ.\n\n")
        out += table(["Loại tool", "n", *(f"{m} p{qq}" for m in MODES for qq in (50, 95, 99)), "p95 > 200 ms ở chế độ"], [r for _, _, r in sorted(body)])
    out += (f"\n† khác: {len(bad)} tên tool không hợp lệ do model sinh sai định dạng ({'; '.join(desc(n) for n in bad)}); data card TB2 gọi là "
            "\"tên rác\". Phân vị của nhóm gom tính lại từ dòng `call` (nội suy tuyến tính). Mọi ô khác lấy nguyên từ `time_ms`.\n"
            f"\nTự kiểm của script: {len(tm)}/{len(tm)} giá trị của `time_ms` tính lại được từ dòng `call` (cùng n), sai lệch lớn nhất "
            f"{f'{worst:.1e}'.replace('.', ',')} ms.\n"
            "\nThời gian từng phần do hook tự ghi (`t_import_ms`, `t_load_ms`, `t_lint_ms`, `t_model_ms`, `t_feat_ms`, `t_score_ms`, `t_state_ms`, "
            f"`t_total_ms`; G6.4): {NA} (`table.csv` không có; log của hook không thuộc run, bản chép ở "
            "`D:\\paper_ai_data\\processed\\p5-latency-hook-logs\\20261027-172338_seed0\\`, kèm `SHA256SUMS`).\n")
    return out


def favourable(R):
    out = ["## Bảng 14 — Các ô mà B0 hoặc M1-DS có số thuận chiều hơn M1-6 (trình bày, không kiểm định)\n",
           "Quy ước (chọn sau khi thấy kết quả, chỉ để trình bày): so điểm ước lượng làm tròn 3 chữ số; thấp hơn là thuận chiều với "
           "`pfa_task`, `pfa_run`. Như báo cáo P4 §7, không xét tỷ lệ báo động trên F (Bảng 3, 5, 7), vì không có chiều thuận rõ ràng khi "
           "không có τ (G5.1, G5.7). Không xét: a/T (Bảng 6), ngưỡng, kỳ vọng tham chiếu, PFA đạt của oracle.\n"]
    for a in ALPHAS:
        for k in ("pfa_task", "pfa_run"):
            x = {m: round(num(one(R, "metric", method=m, alpha=a, metric=k)["mean"]), 3) for m in METHODS}
            hit = [m for m in ("M1-DS", "B0") if x[m] < x["M1-6"]]
            if hit:
                out.append(f"- Bảng 3, α = {a_(a)}, `{k}`: M1-6 {v(x['M1-6'])}; " + "; ".join(f"{m} {v(x[m])}" for m in hit))
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    R, P, E = load(RQ4)
    L, PL, EL = load(LAT)
    parts = [f"# P5 — Bảng số liệu RQ4\n\nSinh bằng `scripts/render.py` từ `{RQ4}` và `{LAT}` (`table.csv`, `params.json`, `env.txt`). "
             "Không sửa tay. Số thập phân dùng dấu phẩy.\n",
             provenance(R, P, E, L, PL, EL), counts(R), thresholds(R), metric_tab(R), expected(R), oracle(R), position_tier(R), test(R),
             latency(L), favourable(R)]
    OUT.write_text("\n".join(parts), encoding="utf-8")
    print(OUT)
