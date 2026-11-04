"""In các bảng của bản thảo en-short (định vị B, plans/2026-11-03-manuscript-b.md) từ table.csv của bốn run; không ghi file.

Chạy từ gốc repo:  python -I -X utf8 docs/2026-11-03-manuscript-b/tables.py [tên bảng ...]
Số in theo kiểu tiếng Anh (dấu chấm), 3 chữ số, CI 95% trong ngoặc vuông, dấu trừ "−".
"""
import math
import sys

import pandas as pd

EVAL = "results/cascade-eval/20261103-013308_seed0"
POST = "results/cascade-post/20261103-162445_seed0"
RETEST = "results/cascade-retest/20261103-185306_seed0"
SUPP = "results/cascade-supp/20261103-185251_seed0"
E, P, R, S = (pd.read_csv(f"{d}/table.csv") for d in (EVAL, POST, RETEST, SUPP))
AL = (0.1, 0.05)
NAME = {"C0.5": "$C_{0.5}$", "C2": "$C_{2}$", "C0.5L2": "$C_{0.5}$+L2", "Gper4": "Periodic gate", "Gt": "Time gate", "Grand_bar": "Random gate",
        "CK": "M1k gate", "Lm": "Lm", "Lcs": "Lcs"}
nm = lambda m: NAME.get(m, m)


def f(v, d=3):
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return "–"
    s = f"{v:.{d}f}"
    return s.replace("-", "−") if v < 0 and float(s) != 0 else s.lstrip("-")


def ci(row, d=3):
    return f"{f(row['mean'], d)} [{f(row['lo'], d)}, {f(row['hi'], d)}]"


def fp(p):
    if p < 0.001:
        e = math.floor(math.log10(p))
        return f"${p / 10 ** e:.1f} \\times 10^{{{e}}}$"
    return f"{p:#.2g}"


def one(t, **kw):
    m = t
    for k, v in kw.items():
        m = m[(m[k] - v).abs() < 1e-12] if isinstance(v, float) else m[m[k] == v]
    assert len(m) == 1, (kw, len(m))
    return m.iloc[0]


def metric(t, m, a, k, scope="all", section="metric"):
    return one(t, section=section, method=m, scope=scope, alpha=a, metric=k)


def calls_eval(m, a, pop):
    return one(E, section="cost", method=m, scope="all", alpha=a, pop=pop)


def main_table():
    print("| $\\alpha$ | Detector | Detection | Premature | Missed | PFA (task-weighted) | PFA (run-level) | LLM calls / $S$ run | LLM calls / $F^{+}$ run | USD / $S$ run |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for a in AL:
        for m in ("M1", "M1k", "B0", "L", "L2", "C0.5"):
            g = lambda k: metric(E, m, a, k)
            llm = m not in ("M1", "M1k", "B0")
            cs, cf = (calls_eval(m, a, p) if llm else None for p in ("S", "F+"))
            print(f"| {a} | {nm(m)} | {ci(g('detect'))} | {f(g('premature')['mean'])} | {f(g('missed')['mean'])} | {ci(g('pfa_task'))} | "
                  f"{f(g('pfa_run')['mean'])} | {f(cs['calls_per_run'], 1) if llm else 0} | {f(cf['calls_per_run'], 1) if llm else 0} | "
                  f"{f(cs['usd_per_run_offpeak'], 4) if llm else 0} |")


def tests_table():
    print("| Contrast | Family | $\\alpha = 0.1$: $\\Delta$ [95% CI] | Holm p | $\\alpha = 0.05$: $\\Delta$ [95% CI] | Holm p |")
    print("|---|---|---|---|---|---|")
    pre = [("L", "M1"), ("C0.5", "M1"), ("L", "B0"), ("C0.5", "B0"), ("C0.5", "L")]
    for m, ref in pre:
        r = [one(E, section="test", method=m, ref=ref, alpha=a) for a in AL]
        print(f"| {nm(m)} − {nm(ref)} | pre-specified | {ci(r[0])} | {fp(r[0]['p_holm'])} | {ci(r[1])} | {fp(r[1]['p_holm'])} |")
    for fam, pairs in (("P1", [("C0.5", "M1k"), ("L", "M1k"), ("C0.5", "Gt"), ("C0.5", "Grand_bar")]), ("P2", [("Lm", "L"), ("Lcs", "L")])):
        for m, ref in pairs:
            r = [one(P, section="test_post", method=m, ref=ref, alpha=a) for a in AL]
            print(f"| {nm(m)} − {nm(ref)} | {fam} | {ci(r[0])} | {fp(r[0]['p_holm'])} | {ci(r[1])} | {fp(r[1]['p_holm'])} |")


def controls_table():
    """Cổng đối chứng và biến thể hậu nghiệm: phát hiện (CI; Grand̄: khoảng 2,5–97,5% qua 100 lần rút), PFA theo task, lời gọi / run S ở α = 0,1."""
    print("| Detector | Status | Detection, $\\alpha = 0.1$ | Detection, $\\alpha = 0.05$ | PFA (task), $\\alpha = 0.1$ | LLM calls / $S$ run, $\\alpha = 0.1$ |")
    print("|---|---|---|---|---|---|")
    rows = []
    for m, st in (("C0.5", "pre-specified"), ("Gper4", "descriptive"), ("C2", "descriptive"), ("C0.5L2", "descriptive")):
        d = [ci(metric(E, m, a, "detect")) for a in AL]
        rows.append((m, st, d, f(metric(E, m, 0.1, "pfa_task")["mean"]), f(calls_eval(m, 0.1, "S")["calls_per_run"], 1)))
    for m in ("Gt", "CK", "Lm", "Lcs"):
        d = [ci(metric(P, m, a, "detect")) for a in AL]
        rows.append((m, "post hoc", d, f(metric(P, m, 0.1, "pfa_task")["mean"]), f(one(P, section="calls", method=m, alpha=0.1, metric="calls_S")["mean"], 1)))
    g = [one(P, section="frontier", method="Grand0.24", alpha=a) for a in AL]
    rows.insert(1, ("Grand_bar", "post hoc", [f"{f(x['detect'])} [{f(x['detect_draw_lo'])}, {f(x['detect_draw_hi'])}]" for x in g], f(g[0]["pfa_task"]),
                    f(g[0]["calls_S"], 1)))
    for m, st, d, pfa, c in rows:
        print(f"| {nm(m)} | {st} | {d[0]} | {d[1]} | {pfa} | {c} |")


def retest_table():
    g = lambda k, **kw: one(R, section="retest", metric=k, **kw)
    print("R1", ci(g("R1_exact_agree")), "R2 within5", f(g("R2_within5")["mean"]), "spearman", f(g("R2_spearman")["mean"]),
          "mean|d|", f(g("R2_mean_abs_diff")["mean"], 2), "up/down", f(g("R2_up_share")["mean"], 4), f(g("R2_down_share")["mean"], 4))
    print("R3 kappa", f(g("R3_kappa_100")["mean"]), "share100", f(g("R3_share100_orig")["mean"]), f(g("R3_share100_retest")["mean"]),
          "max100 S", f(g("R3_max100_share_S_orig")["mean"]), f(g("R3_max100_share_S_retest")["mean"]),
          "only", int(g("R3_max100_S_orig_only")["mean"]), int(g("R3_max100_S_retest_only")["mean"]), "McNemar", f(g("R3_max100_S_mcnemar_p")["mean"], 4),
          "nS", int(g("R3_max100_S_mcnemar_p")["n_runs"]), "steps", int(g("R1_exact_agree")["n_steps"]), "runs", int(g("R1_exact_agree")["n_runs"]))
    print("| Detector | $\\alpha$ | Outcome changed: $S$ | Outcome changed: $F^{+}$ | Detection, first / second | PFA (run-level), first / second |")
    print("|---|---|---|---|---|---|")
    for m in ("L", "L2", "C0.5"):
        for a in AL:
            h = lambda k: f(g(k, method=m, alpha=a)["mean"])
            print(f"| {nm(m)} | {a} | {h('R4_outcome_flip_S')} | {h('R4_outcome_flip_F+')} | {h('R5_detect_orig')} / {h('R5_detect_retest')} | "
                  f"{h('R5_pfa_run_orig')} / {h('R5_pfa_run_retest')} |")


def family_table():
    """RQ4: theo họ task (mô tả, ngưỡng của run chính)."""
    print("| Detector | SWE: detection | SWE: PFA (task) | TB: detection | TB: PFA (task) |")
    print("|---|---|---|---|---|")
    for a in AL:
        for m in ("M1", "M1k", "L", "C0.5"):
            v = [metric(P, m, a, k, scope=sc, section="subgroup") for sc in ("SWE", "TB") for k in ("detect", "pfa_task")]
            print(f"| {nm(m)} ($\\alpha$ = {a}) | " + " | ".join(ci(x) for x in v) + " |")


# ---------- bảng của tài liệu bổ sung ----------

def _extra():
    import glob
    runs = sorted(glob.glob("results/cascade-extra/*_seed0/table.csv"))
    return pd.read_csv(runs[-1]), runs[-1]


def s_pfa_cells():
    """S3.1: ô (detector × scaffold) có PFA theo task > α (ước lượng điểm) và PFA kỳ vọng 1 − q/(n+1)."""
    m = P[(P.section == "metric") & (P.scope != "all") & (P.metric == "pfa_task")]
    for a in AL:
        x = m[(m.alpha == a) & (m["mean"] > a)]
        print(a, "; ".join(f"{nm(r.method)} on {r.scope} {f(r['mean'])} [{f(r.lo)}, {f(r.hi)}]" for _, r in x.iterrows()))
        e = P[(P.section == "pfa_expected") & (P.alpha == a)]
        print("   expected:", ", ".join(f"{r.scope} {f(r['mean'])}" for _, r in e.iterrows()))


def s_oracle():
    print("| Detector | $\\beta = 0.1$: detection / pooled PFA | $\\beta = 0.05$: detection / pooled PFA |")
    print("|---|---|---|")
    o = P[P.section == "oracle_exact"]
    for m in ("M1", "M1k", "B0", "L", "L2", "C0.5", "Gt", "Lm", "Lcs"):
        v = [one(o, method=m, alpha=b) for b in AL]
        print(f"| {nm(m)} | " + " | ".join(f"{f(x['detect'])} / {f(x['pfa_task'])}" for x in v) + " |")
    print()
    print("| Pair | $\\beta$ | Pooled PFA of the LLM detector | LLM detector | Cheap detector (interpolated) | Difference |")
    print("|---|---|---|---|---|---|")
    for b in (0.05, 0.1):
        for m, ref in (("L", "M1"), ("L", "M1k"), ("C0.5", "M1"), ("C0.5", "M1k")):
            x = one(S, section="oracle_matched", method=m, ref=ref, alpha=b)
            print(f"| {nm(m)} − {ref} | {b} | {f(x['target_pfa'])} | {f(x['detect_method'])} | {f(x['mean'])} | {f(x['delta'])} |")


def s_recal():
    print("| Quantity | $\\alpha = 0.1$: estimate | recalibrated CI | $\\alpha = 0.05$: estimate | recalibrated CI |")
    print("|---|---|---|---|---|")
    r = P[P.section == "recal"]
    for m in ("M1", "M1k", "B0", "L", "L2", "C0.5", "Gt", "Lm", "Lcs", "Grand_bar"):
        v = [one(r, method=m, alpha=a, metric="detect") for a in AL]
        print(f"| Detection, {nm(m)} | " + " | ".join(f"{f(x['mean'])} | [{f(x['lo'])}, {f(x['hi'])}]" for x in v) + " |")
    for m, ref in (("L", "M1"), ("C0.5", "M1"), ("L", "B0"), ("C0.5", "B0"), ("C0.5", "L"), ("C0.5", "M1k"), ("L", "M1k"), ("C0.5", "Gt"),
                   ("C0.5", "Grand_bar"), ("Lm", "L"), ("Lcs", "L")):
        v = [one(r, method=m, ref=ref, alpha=a, metric="delta_detect") for a in AL]
        print(f"| {nm(m)} − {nm(ref)} | " + " | ".join(f"{f(x['mean'])} | [{f(x['lo'])}, {f(x['hi'])}]" for x in v) + " |")
    sh = S[(S.section == "recal_shift") & (S.metric == "detect")]
    print("shift of CI centre (detect):", {a: {r.method: f(r['mean']) for _, r in sh[sh.alpha == a].iterrows()} for a in AL})


def s_scaffold_gates():
    print("| Scaffold | $\\alpha$ | $C_{0.5}$ − M1k | $C_{0.5}$ − random gate | $C_{0.5}$ − time gate |")
    print("|---|---|---|---|---|")
    for ag in ("OpenHands", "SWE-agent", "Terminus2", "mini-SWE-agent"):
        for a in AL:
            v = [one(P, section="p1_scaffold", method="C0.5", ref=ref, scope=ag, alpha=a) for ref in ("M1k", "Grand_bar", "Gt")]
            print(f"| {ag} | {a} | " + " | ".join(ci(x) for x in v) + " |")
    print()
    print("| Scaffold | Open steps of $S$ runs: M1 gate / time gate | $k_0$ by the pilot rule per scaffold | Cells with $h = -1$ (time gate), $\\alpha = 0.1$ / 0.05 | Time-gate alarms at step 34, $\\alpha = 0.1$ / 0.05 |")
    print("|---|---|---|---|---|")
    g = lambda k, ag, a=None: one(S, section="gt_scaffold", metric=k, scope=ag, **({} if a is None else {"alpha": a}))
    for ag in ("OpenHands", "SWE-agent", "Terminus2", "mini-SWE-agent"):
        print(f"| {ag} | {g('open_share_S_C0.5', ag)['mean']:.3f} / {g('open_share_S_Gt', ag)['mean']:.3f} | {int(g('k0_scaffold_pilot', ag)['mean'])} | "
              f"{int(g('h_neg1_cells', ag, 0.1)['mean'])} / {int(g('h_neg1_cells', ag, 0.05)['mean'])} | "
              f"{f(g('alarm_at_k0_share', ag, 0.1)['mean'])} / {f(g('alarm_at_k0_share', ag, 0.05)['mean'])} |")


def s_late():
    X, path = _extra()
    print("source", path)
    print("| Detector | $\\alpha = 0.1$: all correct alarms | before the last three steps | $\\alpha = 0.05$: all correct alarms | before the last three steps | Correct alarms in the last three steps, $\\alpha = 0.1$ |")
    print("|---|---|---|---|---|---|")
    for m in ("M1", "M1k", "B0", "L", "L2", "C0.5"):
        a1, a5 = (ci(metric(E, m, a, "detect")) for a in AL)
        b1, b5 = (ci(one(X, section="late", method=m, alpha=a, metric="detect_before_last3")) for a in AL)
        ne = one(P, section="timing", method=m, alpha=0.1, metric="near_end_share")
        print(f"| {nm(m)} | {a1} | {b1} | {a5} | {b5} | {ci(ne)} |")
    for m, ref in (("L", "M1"), ("C0.5", "M1"), ("L", "M1k"), ("C0.5", "M1k")):
        print(f"Δ {m}−{ref}:", "; ".join(f"{a}: {ci(one(X, section='late', method=m, ref=ref, alpha=a, metric='delta_detect_before_last3'))}" for a in AL))
    print("tau in last 3:", f(one(X, section="late", metric="tau_in_last3_share")["mean"]))
    nz = one(X, section="retest_nonzero", metric="R1_exact_agree_nonzero")
    print("R1 nonzero:", ci(nz), int(nz["n_steps"]), int(nz["n_runs"]))


def s_labels():
    print("| Detector | $\\alpha$ | Run-level PFA: with / without `incorrect` | Difference | Stratified difference [95% CI] |")
    print("|---|---|---|---|---|")
    lab = P[(P.section == "labels") & (P.metric == "pfa_run")]
    for m in ("M1", "M1k", "B0", "L", "C0.5"):
        for a in AL:
            w, o = (one(lab, method=m, alpha=a, scope=sc)["mean"] for sc in ("S_with_incorrect", "S_no_incorrect"))
            raw = one(S, section="labels_strat", method=m, alpha=a, metric="diff_raw")
            st = one(S, section="labels_strat", method=m, alpha=a, metric="diff_strat")
            print(f"| {nm(m)} | {a} | {f(w)} / {f(o)} | {f(raw['mean'])} | {ci(st)} |")
    lt = S[S.section == "labels_T"]
    print("median T:", {r.scope + " " + r.metric[9:]: r["mean"] for _, r in lt.iterrows()})


def s_backbone():
    print("| Backbone (TB runs) | $S$ / $F^{+}$ runs | L: detection | L: PFA (task) | M1k: detection | M1k: PFA (task) |")
    print("|---|---|---|---|---|---|")
    for mdl in ("Anthropic/Claude-Sonnet-4-20250514-Thinking", "DeepSeek/DeepSeek-V3.2", "DeepSeek/DeepSeekChat", "Moonshot/Kimi-K2-250905", "OpenAI/GPT-5",
                "Qwen/Qwen3-Coder-480B-A35B-Instruct"):
        sc = f"TB&model:{mdl}"
        n = [int(one(S, section="composition", scope=f"model:{mdl}", metric=f"n_{p}_TB")["mean"]) for p in ("S", "F+")]
        cells = []
        for m in ("L", "M1k"):
            for k in ("detect", "pfa_task"):
                x = S[(S.section == "subgroup") & (S.method == m) & (S.scope == sc) & ((S.alpha - 0.1).abs() < 1e-12) & (S.metric == k)]
                cells.append("–" if len(x) != 1 else (ci(x.iloc[0]) if not pd.isna(x.iloc[0]["lo"]) else f(x.iloc[0]["mean"])))
        print(f"| {mdl.split('/')[1]} | {n[0]} / {n[1]} | " + " | ".join(cells) + " |")


# ---------- hiệu chỉnh theo scaffold × họ task, mốc cắt báo động muộn (plans/2026-11-04-reviewer-analyses.md) ----------

REV = "results/cascade-rev/20261104-094545_seed0"
REVX = "results/cascade-revx/20261104-095756_seed0"
V, VX = pd.read_csv(f"{REV}/table.csv"), pd.read_csv(f"{REVX}/table.csv")
PAIRS4 = (("L", "M1"), ("C0.5", "M1"), ("L", "M1k"), ("C0.5", "M1k"))
CUTN = {"last1": "last step", "last3": "last 3 steps", "last5": "last 5 steps", "rel10": "last 10%", "rel20": "last 20%"}
CALN = {"scaffold": "Per scaffold", "cell": "Per scaffold and family"}


def cal_det(cal, m, a=0.1, scope="all"):
    return one(V, section="cellcal", calibration=cal, method=m, scope=scope, alpha=a, metric="detect")


def cut_det(cal, m, a=0.1, cut="last3", ref=None):
    t = V[V.section == "late_cut"] if cal == "scaffold" else VX[VX.scope == "all"]
    k = "detect_before_end" if ref is None else "delta_detect_before_end"
    return one(t, method=m, alpha=a, cut=cut, metric=k) if ref is None else one(t, method=m, ref=ref, alpha=a, cut=cut, metric=k)


def cellcal_table():
    print("| Detector | Per scaffold: all correct alarms (PFA) | before the last three steps | Per scaffold and family: all correct alarms (PFA) | before the last three steps |")
    print("|---|---|---|---|---|")
    for m in ("M1", "M1k", "L", "C0.5"):
        cells = []
        for cal in ("scaffold", "cell"):
            pfa = one(V, section="cellcal", calibration=cal, method=m, scope="all", alpha=0.1, metric="pfa_task")
            cells += [f"{f(cal_det(cal, m)['mean'])} ({f(pfa['mean'])})", f(cut_det(cal, m)["mean"])]
        print(f"| {nm(m)} | " + " | ".join(cells) + " |")
    for m, ref in (("L", "M1k"), ("C0.5", "M1k")):
        cells = []
        for cal in ("scaffold", "cell"):
            cells += [ci(one(V, section="cellcal", calibration=cal, method=m, ref=ref, scope="all", alpha=0.1, metric="delta_detect")), ci(cut_det(cal, m, ref=ref))]
        print(f"| {nm(m)} − {ref} | " + " | ".join(cells) + " |")


def s_cellcal():
    print("| Detector | $\\alpha$ | All: per scaffold | All: per scaffold and family | TB: per scaffold | TB: per scaffold and family | SWE: per scaffold | SWE: per scaffold and family |")
    print("|---|---|---|---|---|---|---|---|")
    for a in AL:
        for m in ("M1", "M1k", "B0", "L", "L2", "C0.5"):
            cells = []
            for scope in ("all", "TB", "SWE"):
                for cal in ("scaffold", "cell"):
                    pfa = one(V, section="cellcal", calibration=cal, method=m, scope=scope, alpha=a, metric="pfa_task")
                    cells.append(f"{f(cal_det(cal, m, a, scope)['mean'])} / {f(pfa['mean'])}")
            print(f"| {nm(m)} | {a} | " + " | ".join(cells) + " |")


def s_cellcal_delta():
    print("| Contrast | $\\alpha$ | Scope | Per scaffold | Per scaffold and family |")
    print("|---|---|---|---|---|")
    for a in AL:
        for m, ref in PAIRS4:
            for scope in ("all", "TB", "SWE"):
                g = lambda cal: ci(one(V, section="cellcal", calibration=cal, method=m, ref=ref, scope=scope, alpha=a, metric="delta_detect"))
                print(f"| {nm(m)} − {ref} | {a} | {scope} | {g('scaffold')} | {g('cell')} |")
    for cal in ("scaffold", "cell"):
        for a in AL:
            r = one(V, section="cellcal", calibration=cal, alpha=a, metric="inf_threshold_cells")
            print(f"infinite: {cal} {a}: {int(r['mean'])}/{int(r['n_cells'])} cell–folds, {int(r['fplus_runs_in_inf_cells'])} F+ runs")


def s_cuts():
    print("| Calibration | Excluded window | $\\alpha$ | Onsets in window | " + " | ".join(f"{nm(m)} − {ref}" for m, ref in PAIRS4) + " |")
    print("|---|---|---|---|---|---|---|---|")
    for cal in ("scaffold", "cell"):
        t = V[V.section == "late_cut"] if cal == "scaffold" else VX[VX.scope == "all"]
        for cut in CUTN:
            share = f(one(t, cut=cut, metric="tau_in_cut_share")["mean"])
            for a in AL:
                print(f"| {CALN[cal]} | {CUTN[cut]} | {a} | {share} | " + " | ".join(ci(cut_det(cal, m, a, cut, ref)) for m, ref in PAIRS4) + " |")


GRID = "results/cascade-grid/20261104-154601_seed0"  # plans/2026-11-04-robustness-grid.md
G = pd.read_csv(f"{GRID}/table.csv")
PAIRS7 = (("L", "M1"), ("L2", "M1"), ("C0.5", "M1"), ("L", "M1k"), ("L2", "M1k"), ("C0.5", "M1k"), ("B0", "M1k"))
COUNTN = {"all": "all alarms", "credit": "credit-only", "sym": "symmetric"}


def gd(m, ref, a, cal, cnt, cut="last3"):
    return G[(G.section == "grid") & (G.method == m) & (G.ref == ref) & (G.alpha == a) & (G.calibration == cal) & (G["count"] == cnt)
             & ((G.cut == cut) if cnt != "all" else G.cut.isna()) & (G.metric == "delta_detect")].pipe(lambda x: (x.iloc[0] if len(x) == 1 else None))


def gci(r):
    return f"{f(r['mean'])} [{f(r['lo'])}, {f(r['hi'])}] / [{f(r['rlo'])}, {f(r['rhi'])}]"


def s_grid():
    print("| $\\alpha$ | Pair | Calibration | All alarms | Credit-only | Symmetric |")
    print("|---|---|---|---|---|---|")
    for a in AL:
        for m, ref in PAIRS7:
            for cal in ("scaffold", "cell"):
                print(f"| {a} | {nm(m)} − {ref} | {CALN[cal]} | " + " | ".join(gci(gd(m, ref, a, cal, c)) for c in COUNTN) + " |")


def s_grid_cuts():
    both = lambda r: (r["lo"] > 0 and r["rlo"] > 0) or (r["hi"] < 0 and r["rhi"] < 0)
    print("| $\\alpha$ | Pair | Calibration | Rule | " + " | ".join(CUTN.values()) + " |")
    print("|---|---|---|---|" + "---|" * len(CUTN))
    for a in AL:
        for m, ref in PAIRS7:
            for cal in ("scaffold", "cell"):
                for c in ("credit", "sym"):
                    rs = [gd(m, ref, a, cal, c, cut) for cut in CUTN]
                    print(f"| {a} | {nm(m)} − {ref} | {CALN[cal]} | {COUNTN[c]} | " + " | ".join(f(r["mean"]) + ("*" if both(r) else "") for r in rs) + " |")


def s_fa_end():
    print("| $\\alpha$ | Calibration | Detector | " + " | ".join(CUTN.values()) + " |")
    print("|---|---|---|" + "---|" * len(CUTN))
    fa = G[G.section == "fa_end"]
    for a in AL:
        for cal in ("scaffold", "cell"):
            for m in ("M1", "M1k", "B0", "L", "L2", "C0.5"):
                print(f"| {a} | {CALN[cal]} | {nm(m)} | " + " | ".join(f(one(fa, calibration=cal, method=m, alpha=a, cut=c)["mean"]) for c in CUTN) + " |")


def s_oracle_cell():
    M6 = ("M1", "M1k", "B0", "L", "L2", "C0.5")
    print("| $\\beta$ | " + " | ".join(nm(m) for m in M6) + " |")
    print("|---|" + "---|" * len(M6))
    oc = G[G.section == "oracle_cell"]
    for b in (0.01, 0.02, 0.05, 0.1, 0.15, 0.2):
        print(f"| {b} | " + " | ".join(f(one(oc, method=m, alpha=b)["detect"]) for m in M6) + " |")


TABLES = {"main": main_table, "tests": tests_table, "controls": controls_table, "retest": retest_table, "family": family_table, "pfa_cells": s_pfa_cells,
          "oracle": s_oracle, "recal": s_recal, "scaffold_gates": s_scaffold_gates, "late": s_late, "labels": s_labels, "backbone": s_backbone,
          "cellcal": cellcal_table, "s_cellcal": s_cellcal, "s_cellcal_delta": s_cellcal_delta, "s_cuts": s_cuts,
          "s_grid": s_grid, "s_grid_cuts": s_grid_cuts, "s_fa_end": s_fa_end, "s_oracle_cell": s_oracle_cell}

if __name__ == "__main__":
    for w in sys.argv[1:] or ["main", "tests", "controls", "retest", "family"]:
        print(f"\n## {w}")
        TABLES[w]()
