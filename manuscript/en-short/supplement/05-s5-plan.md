## S5 Pre-specified evaluation plan (translation)

The study plan of the main evaluation was written in Vietnamese and committed to the project's private repository on 3 November 2026 (commit `3830700`), before the evaluation run. The prompt (version v1, Section S4) had been committed with the scoring code before it (commit `c70d3c9`). This section translates the plan's research questions, its Section 4 ("Evaluation design, fixed before the full run"), its rule for a negative pilot and the last sentence of its pre-mortem. The amendment of commit `b6f238a`, made before the evaluation run, is marked in place. The other sections of the plan (status, deadline, acceptance criteria for internal deliverables, work steps, budget) concern project administration and are omitted. Square brackets mark our notes. In the plan's notation, $C_\gamma$ is the gated monitor, $W_k^{\mathrm{M1}}$ the M1 statistic at step $k$, "P3/P4" the earlier study, and "B0–B4" its cheap baselines.

**Research questions.**

- RQ1. How well does an LLM that reads the trajectory prefix (DeepSeek, not trained) detect the time of failure, under the same calibration procedure with a PFA guarantee as M1 and B0–B4?
- RQ2. What detection rate does the two-tier monitor (M1 opens the gate, the LLM confirms) reach, compared with LLM-only and M1, and with how many LLM calls?
- RQ3. The cost–detection curve over the gate level $\gamma$; detection delay; results by scaffold.

**Section 4: evaluation design (fixed before the full run).**

- Folds, outer roles (test $k$, calibration $(k+1) \bmod 5$), 5 seeds, one $S$ run per task in calibration, $\alpha \in \{0.05, 0.1\}$, thresholds per scaffold: as in P3/P4 (`qcd/detect.py`, `p3.calibrate`).
- M1 and B0: the statistics stored by the earlier study [its prediction file] (calibration and test roles).
- **L:** $s_k = p_k$ (LLM score 0–100). **L2** (sensitivity): $s_k = \min(p_{k-1}, p_k)$.
- **$C_\gamma$:** $s_k = p_k$ if $W_k^{\mathrm{M1}} \ge \gamma$, otherwise $-1$; $\gamma \in \{0, 0.5, 1, 2, 4, 8\}$ (fixed grid). Number of calls = number of steps with an open gate up to the alarm or the end of the run.
- **Main $\gamma$ ($\gamma^*$):** chosen on 120 pilot runs by a cost criterion, without looking at detection results: the smallest $\gamma$ for which the gate opens on at most 25% of the steps of the $S$ runs in the pilot (averaged over outer splits and seeds). $\gamma^*$ is recorded in the parameters before the evaluation is run.
- **Main test family ($\alpha = 0.1$; Holm):** $\Delta$ detection L − M1, $C_{\gamma^*}$ − M1, L − B0, $C_{\gamma^*}$ − B0 and $C_{\gamma^*}$ − L, all five with two-sided p-values. [Amended in commit `b6f238a`; the plan's note reads: "Corrected on 2026-11-03, before the full evaluation run: the first version stated one-sided tests for the first four comparisons, but the code `qcd/cascade.py` from commit `3830700` uses the two-sided `metrics.perm_test` as in P4; two-sided is kept because it is stricter."] Task-level sign-flip permutation test, as in P4 (`qcd/metrics.perm_test`). $\alpha = 0.05$ and the other values of $\gamma$: descriptive.
- Cost: USD at DeepSeek's price list of 2026-11-02 (off-peak and peak), with measured tokens; for $C_\gamma$, cache-miss tokens are estimated as the part of the prompt that is new since the previous call of the same run (a reasonable upper bound).

**Rule for a negative pilot (from Section 6).** If the pilot shows that the detection of L (in-sample threshold at a 10% false-positive rate on the pilot $S$ runs) is not clearly higher than that of M1 on the same runs, the full run still proceeds (a negative result is a result), but the focus of the paper shifts to why the LLM monitor is not sufficient.

**Pre-mortem (from Section 7, last sentence).** The second risk is changing the design after seeing the numbers; therefore every choice in Section 4 is fixed before the full scoring [step 3 of the plan].

The paper departs from this plan in the following ways, all reported in the main text: the comparisons with M1k, the control gates, Lm and Lcs and the rescoring were added after the main results were known (Section 6.3); calibration per scaffold and task family, the late-alarm measures and the robustness grid were added later still and are descriptive.
