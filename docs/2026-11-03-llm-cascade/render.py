"""Sinh bảng (Markdown, số kiểu tiếng Anh) cho báo cáo và bản thảo từ table.csv của run cascade-eval.

Chạy từ gốc repo (chỉ đọc results/):
  python -I -X utf8 docs/2026-11-03-llm-cascade/render.py results/cascade-eval/<run> <file ra .md>
"""
import json
import pathlib
import sys

import pandas as pd

AGENTS = ["OpenHands", "SWE-agent", "Terminus2", "mini-SWE-agent"]


def main(run, out):
    t = pd.read_csv(pathlib.Path(run) / "table.csv")
    prm = json.loads((pathlib.Path(run) / "params.json").read_text(encoding="utf-8"))
    g = prm["gamma_star"]
    cs = f"C{g}"
    main_m = ["M1", "B0", "L", "L2", cs]
    grid = [f"C{x}" for x in prm["gammas"]]

    def get(sec, m, scope, alpha, metric, **kw):
        q = t[(t.section == sec) & (t.method == m) & (t.scope == scope) & (t.alpha == alpha) & (t.metric == metric)]
        for k, v in kw.items():
            q = q[q[k] == v]
        return None if q.empty else q.iloc[0]

    def ci(r, d=3):
        if r is None or pd.isna(r["mean"]):
            return "—"
        s = f"{r['mean']:.{d}f}"
        return s + (f" [{r['lo']:.{d}f}, {r['hi']:.{d}f}]" if not pd.isna(r.get("lo")) else "")

    def pt(r, d=3):
        return "—" if r is None or pd.isna(r["mean"]) else f"{r['mean']:.{d}f}"

    def cost(m, alpha, pop, col):
        q = t[(t.section == "cost") & (t.method == m) & (t.alpha == alpha) & (t["pop"] == pop)]
        return "0" if q.empty else f"{q.iloc[0][col]:.{1 if col == 'calls_per_run' else 4}f}"

    L = [f"<!-- sinh bằng docs/2026-11-03-llm-cascade/render.py từ {run} (commit {prm['code_commit']}, dirty {prm['code_dirty']}) -->\n"]
    for alpha in (0.1, 0.05):
        L.append(f"\n**Table: main results, all scaffolds, α = {alpha}.** Mean over 5 seeds [95% task-cluster bootstrap CI]. "
                 "Calls and USD per run are means over runs (USD at off-peak prices).\n")
        L.append("| Detector | Detection (F⁺) | Premature | Missed | PFA, task-weighted (S) | EDD median | LLM calls/run S | LLM calls/run F⁺ | USD/run S | USD/run F⁺ |")
        L.append("|---|---|---|---|---|---|---|---|---|---|")
        for m in main_m:
            L.append(f"| {m} | {ci(get('metric', m, 'all', alpha, 'detect'))} | {pt(get('metric', m, 'all', alpha, 'premature'))} | "
                     f"{pt(get('metric', m, 'all', alpha, 'missed'))} | {ci(get('metric', m, 'all', alpha, 'pfa_task'))} | "
                     f"{pt(get('metric', m, 'all', alpha, 'edd_median'), 1)} | {cost(m, alpha, 'S', 'calls_per_run')} | {cost(m, alpha, 'F+', 'calls_per_run')} | "
                     f"{cost(m, alpha, 'S', 'usd_per_run_offpeak')} | {cost(m, alpha, 'F+', 'usd_per_run_offpeak')} |")
    L.append("\n**Table: paired differences in detection (F⁺, all scaffolds).** Δ = mean over seeds [95% CI]; task-level sign-flip permutation, two-sided; Holm within each α.\n")
    L.append("| α | Contrast | Δ detection | p | p (Holm) |")
    L.append("|---|---|---|---|---|")
    for r in t[t.section == "test"].itertuples(index=False):
        L.append(f"| {r.alpha} | {r.method} − {r.ref} | {r.mean:.3f} [{r.lo:.3f}, {r.hi:.3f}] | {r.p:.5f} | {r.p_holm:.5f} |")
    for alpha in (0.1, 0.05):
        L.append(f"\n**Table: gate level γ, all scaffolds, α = {alpha}.**\n")
        L.append("| Detector | Detection | PFA, task-weighted | Premature | LLM calls/run S | LLM calls/run F⁺ | USD/run S | USD/run F⁺ |")
        L.append("|---|---|---|---|---|---|---|---|")
        for m in ["M1", *grid]:
            L.append(f"| {m} | {ci(get('metric', m, 'all', alpha, 'detect'))} | {ci(get('metric', m, 'all', alpha, 'pfa_task'))} | "
                     f"{pt(get('metric', m, 'all', alpha, 'premature'))} | {cost(m, alpha, 'S', 'calls_per_run')} | {cost(m, alpha, 'F+', 'calls_per_run')} | "
                     f"{cost(m, alpha, 'S', 'usd_per_run_offpeak')} | {cost(m, alpha, 'F+', 'usd_per_run_offpeak')} |")
    for alpha in (0.1, 0.05):
        L.append(f"\n**Table: per scaffold, α = {alpha}.** Detection / PFA task-weighted (mean over seeds).\n")
        L.append("| Scaffold | " + " | ".join(main_m) + " |")
        L.append("|---|" + "---|" * len(main_m))
        for a in AGENTS:
            L.append(f"| {a} | " + " | ".join(f"{pt(get('metric', m, a, alpha, 'detect'))} / {pt(get('metric', m, a, alpha, 'pfa_task'))}" for m in main_m) + " |")
    L.append("\n**Table: detection within d steps of the onset and delay, all scaffolds, α = 0.1.**\n")
    L.append("| Detector | Within 3 | Within 10 | EDD median | EDD mean | EDD IQR |")
    L.append("|---|---|---|---|---|---|")
    for m in main_m:
        L.append(f"| {m} | {pt(get('metric', m, 'all', 0.1, 'detect_within_3'))} | {pt(get('metric', m, 'all', 0.1, 'detect_within_10'))} | "
                 f"{pt(get('metric', m, 'all', 0.1, 'edd_median'), 1)} | {pt(get('metric', m, 'all', 0.1, 'edd_mean'), 1)} | {pt(get('metric', m, 'all', 0.1, 'edd_iqr'), 1)} |")
    L.append("\n**Table: LLM score profile (L, descriptive).**\n")
    L.append("| Quantity | Value |")
    L.append("|---|---|")
    for r in t[t.section == "profile"].itertuples(index=False):
        L.append(f"| {r.metric} | {r.mean:.3f} |")
    L.append(f"\nRun facts: n_runs {prm['n_runs']}; total steps {prm['total_steps']}; missing LLM scores {prm['missing_scores']}; "
             f"infinite thresholds {prm['thresholds_inf']}; γ* {g}; model {prm['model']}; prompt {prm['prompt']}.")
    pathlib.Path(out).write_text("\n".join(L) + "\n", encoding="utf-8")
    print("→", out)


if __name__ == "__main__":
    main(*sys.argv[1:])
