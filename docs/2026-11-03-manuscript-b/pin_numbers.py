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
for name in ("main", "tests", "controls", "family", "oracle", "recal", "scaffold_gates", "late", "labels", "backbone"):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        T["TABLES"][name]()
    for line in buf.getvalue().splitlines():
        if not line.startswith("|") or line.startswith("|---") or "Detector |" in line or "Contrast |" in line or "Quantity |" in line or "Pair |" in line \
                or "Scaffold |" in line or "Backbone" in line and "runs |" in line:
            continue
        n += 1
        probe = line.lower() if name != "backbone" else line.split("|", 2)[2].lower()
        if probe not in ALL and not (name == "backbone" and "0.000 [0.000, 0.000]" in probe and probe.replace(" [0.000, 0.000]", "") in ALL):  # DeepSeek-Chat: CI suy biến in gọn
            bad.append(("table " + name, line))

# (B) số chủ chốt: (file, chuỗi trong bài, giá trị run, số chữ số, hệ số)
def m(t, meth, a, k, scope="all", section="metric"):
    return float(one(t, section=section, method=meth, scope=scope, alpha=a, metric=k)["mean"])


def calls(meth, a, pop):
    return float(one(E, section="cost", method=meth, scope="all", alpha=a, pop=pop)["calls_per_run"])


pins = [
    ("00-abstract", "2,226", 2226, 0),
    ("00-abstract", "(0.327 against 0.276, a result", (m(E, "L", 0.1, "detect"), m(E, "M1", 0.1, "detect")), 3),
    ("00-abstract", "(0.140 against 0.191)", (m(E, "L", 0.05, "detect"), m(E, "M1", 0.05, "detect")), 3),
    ("07-results", "−0.080 [−0.110, −0.051] at $\\alpha = 0.05$", float(one(P, section="test_post", method="L", ref="M1k", alpha=0.05)["mean"]), 3),
    ("00-abstract", "to 0.370", m(E, "C0.5", 0.1, "detect"), 3),
    ("00-abstract", "26% of the calls on successful runs", calls("C0.5", 0.1, "S") / calls("L", 0.1, "S"), "pct0"),
    ("01-introduction", "and 44% on failed runs", calls("C0.5", 0.1, "F+") / calls("L", 0.1, "F+"), "pct0"),
    ("00-abstract", "reproduced 84.5% of the step scores", float(one(R, section="retest", metric="R1_exact_agree")["mean"]), "pct1"),
    ("00-abstract", "100 on 12% of successful runs", float(one(E, section="profile", method="L", metric="max100_share_S")["mean"]), "pct0"),
    ("00-abstract", "only 58% of those above zero", float(one(X, section="retest_nonzero", metric="R1_exact_agree_nonzero")["mean"]), "pct0"),
    ("00-abstract", "yet a quarter fell in the last three steps", [m(P, d, 0.1, "near_end_share", section="timing") for d in ("L", "L2", "C0.5")], "quarter"),
    ("00-abstract", "missed more than half", min(float(r["mean"]) for _, r in P[(P.section == "metric") & (P.scope == "all") & (P.metric == "missed")].iterrows()), "half"),
    ("01-introduction", "detected 0.327 of the failed runs", m(E, "L", 0.1, "detect"), 3),
    ("01-introduction", "M1k (0.329 and 0.220)", (m(E, "M1k", 0.1, "detect"), m(E, "M1k", 0.05, "detect")), 3),
    ("01-introduction", "only 58% of those above zero", float(one(X, section="retest_nonzero", metric="R1_exact_agree_nonzero")["mean"]), "pct0"),
    ("07-results", "detected 0.240, against 0.243 for M1", (m(X, "L", 0.1, "detect_before_last3", section="late"), m(X, "M1", 0.1, "detect_before_last3", section="late")), 3),
    ("07-results", "0.287 for M1k (−0.047 [−0.081, −0.014])", m(X, "M1k", 0.1, "detect_before_last3", section="late"), 3),
    ("07-results", "7.5% of $F^{+}$ runs", float(one(X, section="late", metric="tau_in_last3_share")["mean"]), "pct1"),
    ("07-results", "(random gate − L = 0.015)", m(P, "Grand0.24", 0.1, "detect", section="frontier") if False else None, None),
    ("07-results", "accounted for 0.048 of the 0.072 gain", None, None),
    ("07-results", "0.5–3.3% of the successful runs and 2.8–7.4% of the failed runs", None, None),
    ("08-discussion", "disagreed on 42% of the steps", 1 - float(one(X, section="retest_nonzero", metric="R1_exact_agree_nonzero")["mean"]), "pct0"),
    ("08-discussion", "about 0.0009 USD", None, None),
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
    return True


fr = lambda q, a: float(one(P, section="frontier", method=f"Grand{q}", alpha=a)["detect"])
derived = {
    "(random gate − L = 0.015)": round(fr(0.24, 0.1) - m(E, "L", 0.1, "detect"), 3) == 0.015,
    "accounted for 0.048 of the 0.072 gain": round(fr(0.24, 0.05) - m(E, "L", 0.05, "detect"), 3) == 0.048
                                             and round(m(E, "C0.5", 0.05, "detect") - m(E, "L", 0.05, "detect"), 3) == 0.072,
    "0.5–3.3% of the successful runs and 2.8–7.4% of the failed runs": (
        lambda s, f_: (f"{min(s) * 100:.1f}", f"{max(s) * 100:.1f}", f"{min(f_) * 100:.1f}", f"{max(f_) * 100:.1f}") == ("0.5", "3.3", "2.8", "7.4"))(
        R[R.metric == "R4_outcome_flip_S"]["mean"].tolist(), R[R.metric == "R4_outcome_flip_F+"]["mean"].tolist()),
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
