# Outline — English manuscript (journal version, direction #34)

Working title: **Calibrated Escalation: Gating LLM Monitors with a Cheap Change Detector for Early Failure Detection in Coding-Agent Trajectories**

Target: SE journal (TOSEM / EMSE / JSS class). Length 9–11k words + appendix. Impersonal academic style ("we" allowed in English), no promotional words, every number traceable to a run under `results/`.

## Notation (use exactly)
- Run (trajectory) r with steps k = 1..T. Step = one agent action + its observation.
- Population: S = successful runs; F⁺ = failed runs with a human-labelled onset; F⁰ = failed runs without onset (excluded from metrics).
- Onset τ = first step labelled incorrect by CodeTraceBench annotators (human labels; 2604.11641).
- Detector emits statistic s_k after step k; first alarm a = min{k : (s_k, U) > (h, u_h)} (lexicographic, U ~ Unif[0,1) per run for tie-breaking); a = 0 means no alarm.
- Outcomes on F⁺: detected (a ≥ τ), premature (0 < a < τ), missed (a = 0). On S: any alarm is a false alarm.
- PFA = probability of any alarm on a successful run; guarantee: P(alarm on a new S run) ≤ α, marginal over calibration draw, per scaffold (split conformal on max_k s_k over calibration S runs, one run per task).
- Tier 1: M1 statistic W_k (CUSUM of a GBDT log-likelihood ratio over 49 cheap features; existing method).
- Tier 2: LLM score p_k ∈ {0,…,100}: DeepSeek (deepseek-flash, non-thinking, T = 0) reads the task and the full prefix of steps 1..k and returns its probability (%) that a decisive mistake has already happened.
- Detectors: **L** (s_k = p_k), **L2** (s_k = min(p_{k−1}, p_k)), **C_γ** (s_k = p_k if W_k ≥ γ else −1; the LLM is called only when the gate is open), γ* = 0.5 fixed by a cost rule on a pilot before evaluation.
- α ∈ {0.05, 0.1}; α = 0.1 is the primary level.

## Sections
1. **Introduction** — problem (agents run long, fail silently, harness needs an online alarm with bounded false alarms); gap (LLM monitors evaluated without calibrated false-alarm control; cheap detectors saturate); approach (two tiers + conformal); contributions C1–C4; summary of results (numbers filled from run).
2. **Background** — quickest change detection and CUSUM; split conformal prediction and its finite-sample marginal guarantee; LLM-as-judge/monitor.
3. **Related work** — (a) failure analysis/attribution of agent trajectories (Who&When, TRAIL, AgentDebug, CodeTracer/CodeTraceBench); (b) online failure prediction and early termination (Failure-as-a-Process, AgentForesight, EarlyEval, Fail-Fast, StopLoss, PrefixGuard, CURA, Dubey); (c) monitor cascades / escalation (CURA overseer, Hua et al., LivePlan, Doomed-from-the-start); (d) process reward models for SWE agents (SWE-PRM). Criteria table: online?, coding?, false-alarm guarantee?, LLM?, cost reported?
4. **Problem formulation** — online onset detection; objectives (detection at controlled PFA, delay, cost); why marginal per-scaffold guarantee.
5. **Method** — 5.1 Tier 1 (M1 summary, cite earlier design); 5.2 Tier 2 LLM monitor (prompt, prefix construction, truncation, caching); 5.3 Cascade and calibration; Proposition (PFA ≤ α for any fixed γ, proof sketch via exchangeability; alarms restricted to open steps only make it more conservative); 5.4 Cost model (cache hit/miss, DeepSeek prices 2026-11-02).
6. **Experimental setup** — data (CodeTraceBench: 2,765 included runs; S 1,214 / F⁺ 1,012 / F⁰ 539; 4 scaffolds; SWE-bench- and Terminal-Bench-style tasks), outer 5-fold by task hash, roles (test k, calibration k+1, train rest), 5 seeds; baselines M1 and B0 (step counter) re-used from prior runs with self-check; metrics; tests (task-level sign-flip permutation, two-sided, Holm within family; family = 5 contrasts at α = 0.1); pilot and γ* rule; threats of reusing an opened test fold.
7. **Results** — RQ1 (L, L2 vs M1/B0), RQ2 (C_γ* vs L, M1), RQ3 (γ curve: calls/run vs detection; delay; per scaffold); tables generated from `results/cascade-eval/<ts>`.
8. **Discussion** — why gating helps (AND of weakly dependent signals lowers the conformal threshold), what LLM scores look like (bimodal), cost/latency in a harness, when not to use.
9. **Threats to validity** — label noise, test fold opened earlier, single LLM family, prompt fixed once, model drift/API, marginal (not conditional) guarantee, scaffold imbalance (SWE-agent small).
10. **Conclusion**.
Appendix: prompt text; full per-scaffold tables; γ grid; learning curve of M1 (X6) as motivation.

## Contributions (draft; adjust to results)
- C1. First evaluation of an LLM prefix monitor for decisive-error onset in coding-agent runs under a finite-sample false-alarm guarantee, on human-labelled onsets (2,226 runs, 4 scaffolds).
- C2. A two-tier calibrated escalation monitor with a validity argument and an explicit cost model.
- C3. Evidence that cheap trajectory features saturate (learning curve flat) — the bottleneck is signal, not data — motivating escalation.
- C4. Code, prompts, and per-step LLM scores released.
