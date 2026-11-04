"""Kiểm số của bản thảo định vị B với đúng hàng của run (plan sửa bản thảo B §4D). Chỉ đọc; in số sai hoặc không thấy.

Chạy từ gốc repo:  python -I -X utf8 docs/2026-11-03-manuscript-b/pin_numbers.py
(A) mọi hàng bảng do tables.py in ra phải có nguyên văn trong bài (không phân biệt hoa thường; bảng backbone chỉ so cột số);
(B) số ở tóm tắt, mở đầu, kết luận và các câu chủ chốt được ghim với hàng của run.
"""
import contextlib
import glob
import io
import math
import pathlib
import runpy

T = runpy.run_path("docs/2026-11-03-manuscript-b/tables.py", run_name="tables")
E, P, R, S = T["E"], T["P"], T["R"], T["S"]
X = __import__("pandas").read_csv(sorted(glob.glob("results/cascade-extra/*_seed0/table.csv"))[-1])
one = T["one"]
files = {f: pathlib.Path(f).read_text(encoding="utf-8") for f in glob.glob("manuscript/en-short/*/*.md")}
ALL = "\n".join(files.values()).lower()
bad, n = [], 0

# (A) bảng
for name in ("main", "tests", "controls", "family", "oracle", "recal", "scaffold_gates", "late", "labels", "backbone", "cellcal", "s_cellcal",
             "s_cellcal_delta", "s_cuts"):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        T["TABLES"][name]()
    for line in buf.getvalue().splitlines():
        if not line.startswith("|") or line.startswith("|---") or "Detector |" in line or "Contrast |" in line or "Quantity |" in line or "Pair |" in line \
                or "Scaffold |" in line or "Calibration |" in line or "Backbone" in line and "runs |" in line:
            continue
        n += 1
        probe = line.lower() if name != "backbone" else line.split("|", 2)[2].lower()
        if probe not in ALL and not (name == "backbone" and "0.000 [0.000, 0.000]" in probe and probe.replace(" [0.000, 0.000]", "") in ALL):  # DeepSeek-Chat: CI suy biến in gọn
            bad.append(("table " + name, line))

# (B) số chủ chốt: (file, chuỗi trong bài, giá trị run, số chữ số, hệ số)
def m(t, meth, a, k, scope="all", section="metric"):
    return float(one(t, section=section, method=meth, scope=scope, alpha=a, metric=k)["mean"])


V, cal_det, cut_det, ci, f3 = T["V"], T["cal_det"], T["cut_det"], T["ci"], T["f"]


def vrow(cal, meth, ref, a=0.1, scope="all"):
    return one(V, section="cellcal", calibration=cal, method=meth, ref=ref, scope=scope, alpha=a, metric="delta_detect")


def vd(cal, meth, ref):
    return float(vrow(cal, meth, ref)["mean"])


def vp(cal, meth, scope):
    return float(one(V, section="cellcal", calibration=cal, method=meth, scope=scope, alpha=0.1, metric="pfa_task")["mean"])


def inf_ok(cal, k, n_cells, nf):
    r = one(V, section="cellcal", calibration=cal, alpha=0.05, metric="inf_threshold_cells")
    return (int(r["mean"]), int(r["n_cells"]), int(r["fplus_runs_in_inf_cells"])) == (k, n_cells, nf)


CUTS = ("last1", "last3", "last5", "rel10", "rel20")
vpa = [float(one(V, section="cellcal", calibration="cell", method=m_, scope="all", alpha=0.1, metric="pfa_task")["mean"]) for m_ in ("M1k", "L", "C0.5")]


def shrink():
    full = vd("cell", "L", "M1k")
    r = [100 * (full - float(cut_det("cell", "L", 0.1, c, "M1k")["mean"])) / full for c in CUTS]
    return f"{min(r):.0f}", f"{max(r):.0f}"


def cut_range(cal, meth):
    v = [float(cut_det(cal, meth, 0.1, c, "M1k")["mean"]) for c in CUTS]
    return f3(min(v)), f3(max(v))


def calls(meth, a, pop):
    return float(one(E, section="cost", method=meth, scope="all", alpha=a, pop=pop)["calls_per_run"])


pins = [
    ("00-abstract", "2,226", 2226, 0),
    ("07-results", "−0.080 [−0.110, −0.051] at $\\alpha = 0.05$", float(one(P, section="test_post", method="L", ref="M1k", alpha=0.05)["mean"]), 3),
    ("00-abstract", "100 on 12% of successful runs", float(one(E, section="profile", method="L", metric="max100_share_S")["mean"]), "pct0"),
    ("00-abstract", "only 58% of the step scores above zero", float(one(X, section="retest_nonzero", metric="R1_exact_agree_nonzero")["mean"]), "pct0"),
    ("01-introduction", "yet a quarter of them fell in the last three steps", [m(P, d, 0.1, "near_end_share", section="timing") for d in ("L", "L2", "C0.5")], "quarter"),
    ("00-abstract", "missed more than half", min(float(r["mean"]) for _, r in P[(P.section == "metric") & (P.scope == "all") & (P.metric == "missed")].iterrows()), "half"),
    ("01-introduction", "only 58% of the step scores above zero", float(one(X, section="retest_nonzero", metric="R1_exact_agree_nonzero")["mean"]), "pct0"),
    ("07-results", "detected 0.240, against 0.243 for M1", (m(X, "L", 0.1, "detect_before_last3", section="late"), m(X, "M1", 0.1, "detect_before_last3", section="late")), 3),
    ("07-results", "0.287 for M1k (−0.047 [−0.081, −0.014])", m(X, "M1k", 0.1, "detect_before_last3", section="late"), 3),
    ("07-results", "7.5% of $F^{+}$ runs", float(one(X, section="late", metric="tau_in_last3_share")["mean"]), "pct1"),
    ("07-results", "(random gate − L = 0.015)", m(P, "Grand0.24", 0.1, "detect", section="frontier") if False else None, None),
    ("07-results", "accounted for 0.048 of the 0.072 gain", None, None),
    ("07-results", "0.5–3.3% of the successful runs and 2.8–7.4% of the failed runs", None, None),
    ("08-discussion", "disagreed on 42% of the steps", 1 - float(one(X, section="retest_nonzero", metric="R1_exact_agree_nonzero")["mean"]), "pct0"),
    ("08-discussion", "about 0.0009 USD", None, None),
    # hiệu chỉnh theo scaffold × họ task, mốc cắt (plans/2026-11-04-reviewer-analyses.md)
    ("00-abstract", "at $\\alpha = 0.05$ neither exceeded M1k under either calibration", None, None),
    ("00-abstract", "None of these excluded 0 when the calibration was also resampled.", None, None),
    ("01-introduction", "None of these differences excluded 0 when the calibration was also resampled.", None, None),
    ("10-conclusion", "None of these differences excluded 0 when the calibration was also resampled.", None, None),
    ("00-abstract", "to −0.047 [−0.081, −0.014]", [ci(cut_det("scaffold", "L", ref="M1k"))], "ci"),
    ("00-abstract", "to 0.072 [0.039, 0.103]", [ci(vrow("cell", "L", "M1k"))], "ci"),
    ("00-abstract", "no detectable difference at $\\alpha = 0.1$ and a deficit at $\\alpha = 0.05$", None, None),
    ("00-abstract", "kept a lead over M1k without late alarms only when calibrated per task family", None, None),
    ("01-introduction", "excluding alarms in the last three steps of a run put the LLM-only monitor below M1k, while calibrating per scaffold and task family put it above", None, None),
    ("01-introduction", "the gated monitor kept its lead without late alarms, and at $\\alpha = 0.05$ neither monitor exceeded M1k under either calibration", None, None),
    ("01-introduction", "with a quarter of the calls on successful runs", calls("C0.5", 0.1, "S") / calls("L", 0.1, "S"), "quarter"),
    ("01-introduction", "100 on 12% of the successful runs", float(one(E, section="profile", method="L", metric="max100_share_S")["mean"]), "pct0"),
    ("01-introduction", "every monitor missed more than half", min(float(r["mean"]) for _, r in P[(P.section == "metric") & (P.scope == "all") & (P.metric == "missed")].iterrows()), "half"),
    ("07-results", "closer (0.080–0.083", None, None),
    ("07-results", "fell from 0.167 to 0.070, and that of M1 from 0.169 to 0.067", (vp("scaffold", "M1k", "TB"), vp("cell", "M1k", "TB"), vp("scaffold", "M1", "TB"),
                                                                                  vp("cell", "M1", "TB")), 3),
    ("07-results", "by 0.072 [0.039, 0.103] and 0.102 [0.069, 0.134]", [ci(vrow("cell", "L", "M1k")), ci(vrow("cell", "C0.5", "M1k"))], "ci"),
    ("07-results", "only the lead of $C_{0.5}$, 0.054 [0.027, 0.081]", [ci(cut_det("cell", "C0.5", ref="M1k"))], "ci"),
    ("07-results", "(L: 0.025 [−0.002, 0.051])", [ci(cut_det("cell", "L", ref="M1k"))], "ci"),
    ("07-results", "on TB its PFA was 0.098, against 0.070 for M1k", (vp("cell", "C0.5", "TB"), vp("cell", "M1k", "TB")), 3),
    ("07-results", "L − M1k was −0.019 [−0.044, 0.006]", [ci(vrow("cell", "L", "M1k", a=0.05))], "ci"),
    ("07-results", "7 of the 30 cell–fold combinations", None, None),
    ("07-results", "L − M1k at $\\alpha = 0.1$ stayed between −0.047 and −0.030", None, None),
    ("07-results", "L − M1k at $\\alpha = 0.1$ ranged from 0.018 to 0.050, with an interval excluding 0 at one step, 10% and 20%", None, None),
    ("07-results", "$C_{0.5}$ − M1k stayed between 0.040 and 0.076 with intervals excluding 0", None, None),
    ("07-results", "L was below M1k at every cutoff, with intervals excluding 0 at four of the five", None, None),
    ("08-discussion", "M1k detected 0.202 and M1 0.189", (float(cal_det("cell", "M1k")["mean"]), float(cal_det("cell", "M1")["mean"])), 3),
    ("08-discussion", "a gap of 0.013 instead of 0.054", None, None),
    ("08-discussion", "Between 30% and 75% of the remaining lead", None, None),
    ("08-discussion", "at least 19 successful runs per group", None, None),
    ("03-s3-results", "7 of the 30 cell–fold combinations at $\\alpha = 0.05$", None, None),
    ("03-s3-results", "3 of 20 combinations (SWE-agent) with 7 $F^{+}$ runs", None, None),
]


def ok(v, d, text):
    if d == 0:
        return f"{v:,.0f}" in text
    if d == 3:
        vals = v if isinstance(v, tuple) else (v,)
        return all(f"{abs(x):.3f}" in text for x in vals)
    if d == "pct0":
        return f"{round(v * 100)}%" in text
    if d == "pct1":
        return f"{v * 100:.1f}%" in text
    if d == "quarter":
        vals = v if isinstance(v, list) else [v]
        return all(0.2 <= x < 0.3 for x in vals)
    if d == "half":
        return v > 0.5
    if d == "ci":
        return all(x in text for x in v)
    return True


fr = lambda q, a: float(one(P, section="frontier", method=f"Grand{q}", alpha=a)["detect"])
recal_null = all(float(r["lo"]) <= 0 <= float(r["hi"]) for r in [one(P[P.section == "recal"], method=m_, ref=ref, alpha=a_, metric="delta_detect")
                                                                for m_, ref in (("L", "M1"), ("L", "M1k"), ("C0.5", "M1k")) for a_ in (0.1, 0.05)])  # Table S9
tp = lambda meth, a: one(P, section="test_post", method=meth, ref="M1k", alpha=a)
no_lead_05 = all(float(r["lo"]) <= 0 for r in [vrow(cal, m_, "M1k", a=0.05) for cal in ("scaffold", "cell") for m_ in ("L", "C0.5")]
                 + [cut_det(cal, m_, 0.05, c, "M1k") for cal in ("scaffold", "cell") for m_ in ("L", "C0.5") for c in CUTS])  # 0,05: không bộ LLM nào hơn M1k
derived = {
    "(random gate − L = 0.015)": round(fr(0.24, 0.1) - m(E, "L", 0.1, "detect"), 3) == 0.015,
    "accounted for 0.048 of the 0.072 gain": round(fr(0.24, 0.05) - m(E, "L", 0.05, "detect"), 3) == 0.048
                                             and round(m(E, "C0.5", 0.05, "detect") - m(E, "L", 0.05, "detect"), 3) == 0.072,
    "0.5–3.3% of the successful runs and 2.8–7.4% of the failed runs": (
        lambda s, f_: (f"{min(s) * 100:.1f}", f"{max(s) * 100:.1f}", f"{min(f_) * 100:.1f}", f"{max(f_) * 100:.1f}") == ("0.5", "3.3", "2.8", "7.4"))(
        R[R.metric == "R4_outcome_flip_S"]["mean"].tolist(), R[R.metric == "R4_outcome_flip_F+"]["mean"].tolist()),
    "7 of the 30 cell–fold combinations": inf_ok("cell", 7, 30, 250),
    "7 of the 30 cell–fold combinations at $\\alpha = 0.05$": inf_ok("cell", 7, 30, 250),
    "3 of 20 combinations (SWE-agent) with 7 $F^{+}$ runs": inf_ok("scaffold", 3, 20, 7),
    "at $\\alpha = 0.05$ neither exceeded M1k under either calibration": no_lead_05,
    "None of these excluded 0 when the calibration was also resampled.": recal_null,
    "None of these differences excluded 0 when the calibration was also resampled.": recal_null,
    "no detectable difference at $\\alpha = 0.1$ and a deficit at $\\alpha = 0.05$": float(tp("L", 0.1)["lo"]) < 0 < float(tp("L", 0.1)["hi"]) and float(tp("L", 0.05)["hi"]) < 0,
    "kept a lead over M1k without late alarms only when calibrated per task family": float(cut_det("cell", "C0.5", ref="M1k")["lo"]) > 0
                                                                                    and float(cut_det("scaffold", "C0.5", ref="M1k")["lo"]) <= 0,
    "excluding alarms in the last three steps of a run put the LLM-only monitor below M1k, while calibrating per scaffold and task family put it above":
        float(cut_det("scaffold", "L", ref="M1k")["hi"]) < 0 and float(vrow("cell", "L", "M1k")["lo"]) > 0,
    "the gated monitor kept its lead without late alarms, and at $\\alpha = 0.05$ neither monitor exceeded M1k under either calibration":
        float(vrow("cell", "C0.5", "M1k")["lo"]) > 0 and float(cut_det("cell", "C0.5", ref="M1k")["lo"]) > 0 and no_lead_05,
    "shrank by 30–75%": shrink() == ("30", "75"),
    "Between 30% and 75% of the remaining lead": shrink() == ("30", "75"),
    "closer (0.080–0.083": (f3(min(vpa)), f3(max(vpa))) == ("0.080", "0.083"),
    "L − M1k at $\\alpha = 0.1$ stayed between −0.047 and −0.030": cut_range("scaffold", "L") == ("−0.047", "−0.030"),
    "L − M1k at $\\alpha = 0.1$ ranged from 0.018 to 0.050, with an interval excluding 0 at one step, 10% and 20%":
        cut_range("cell", "L") == ("0.018", "0.050") and [c for c in CUTS if float(cut_det("cell", "L", 0.1, c, "M1k")["lo"]) > 0] == ["last1", "rel10", "rel20"],
    "$C_{0.5}$ − M1k stayed between 0.040 and 0.076 with intervals excluding 0": cut_range("cell", "C0.5") == ("0.040", "0.076")
                                                                              and all(float(cut_det("cell", "C0.5", 0.1, c, "M1k")["lo"]) > 0 for c in CUTS),
    "L was below M1k at every cutoff, with intervals excluding 0 at four of the five": all(float(cut_det("cell", "L", 0.05, c, "M1k")["mean"]) < 0 for c in CUTS)
                                                                                       and sum(float(cut_det("cell", "L", 0.05, c, "M1k")["hi"]) < 0 for c in CUTS) == 4,
    "a gap of 0.013 instead of 0.054": (f3(float(cal_det("cell", "M1k")["mean"]) - float(cal_det("cell", "M1")["mean"])),
                                        f3(float(cal_det("scaffold", "M1k")["mean"]) - float(cal_det("scaffold", "M1")["mean"]))) == ("0.013", "0.054"),
    "at least 19 successful runs per group": math.ceil(round(20 * 0.95, 9)) <= 19 and math.ceil(round(19 * 0.95, 9)) > 18,  # n = 19 hữu hạn, n = 18 vô hạn
    "about 0.0009 USD": round(float(one(E, section="cost", method="L", scope="all", alpha=0.1, pop="S")["usd_per_run_offpeak"])
                              - float(one(E, section="cost", method="C0.5", scope="all", alpha=0.1, pop="S")["usd_per_run_offpeak"]), 4) == 0.0009,
}
for f, text, v, d in pins:
    n += 1
    body = next(t for k, t in files.items() if f in k)
    if text not in body:
        bad.append((f, "không thấy: " + text))
    elif text in derived:
        if not derived[text]:
            bad.append((f, "sai: " + text))
    elif not ok(v, d, text):
        bad.append((f, f"sai: {text} (run: {v})"))

print(f"kiểm {n} mục; sai hoặc không thấy: {len(bad)}")
for b in bad:
    print("  ", b)
