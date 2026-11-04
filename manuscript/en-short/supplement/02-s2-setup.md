## S2 Additional setup details

### S2.1 Cheap detectors (M1, M1k)

**Table S2.** Feature channels of M1.

| Channel | Group | Features | Main signals |
|---|---|---|---|
| Code artifact | A-edit | 19 | File edits, taken from editing-tool arguments and from shell commands such as heredocs or `sed -i`; ruff counts of syntax errors and of rule families F and S on new `.py` content; re-edits of the same file, reverts, edits to test files |
| Code artifact | A-test | 8 | Test invocations; outcome from the summary line of seven test frameworks, or from the exit code; a previously passing test that now fails |
| Process | — | 18 | Step kind; errors from exit codes or error patterns; repeated actions; cycle rate over the last 10 steps; action and observation length |
| Requirement adherence | — | 4 | Token overlap between the action, or the agent's message, and the task description; a touched path that matches a task token |

No feature accumulates from the start of the run.
Counters are restricted to windows of at most 20 steps or to streaks ending at step $k$, distances to earlier events are capped at 50, and properties of the run so far (since its first step, up to step $k$) enter only as 0/1 flags; the step index $k$ is not a feature.
The reason is that $F^{+}$ runs are longer than $S$ runs (§6.1), so any quantity that grows with $k$ acts as a clock that separates the two populations without recognising a change.
The cap of 50 exceeds the median run length, so on most runs the distance features still carry some temporal information.
Features that are undefined at a step are left missing, and LightGBM handles missing values natively.
For mini-SWE-agent, the share of `.py` writes whose new content could be reconstructed (0.825) fell below the threshold of 0.90 fixed in the earlier study.
The 12 features derived from edit content are therefore left empty for this scaffold, while features based on the presence of an edit are kept.

**Tuning.**
Hyperparameters were chosen by inner cross-validation on the three training folds of each outer split (§6.2).
Each training fold served once as the validation fold while models were fit on the other two, so tuning never used the calibration or test fold of the split.
The search evaluated the LightGBM default and 29 further configurations drawn with a fixed seed from a grid over: number of leaves $\in \{7, 15, 31, 63\}$, learning rate $\in \{0.03, 0.1\}$, number of trees $\in \{100, 300, 600\}$, minimum samples per leaf $\in \{20, 50, 100\}$, feature and bagging fractions $\in \{0.7, 1.0\}$, L2 penalty $\in \{0, 1, 10\}$, $\delta \in \{0, 0.5, 1\}$ and $c \in \{3, \infty\}$.
The objective was the detection rate on the $F^{+}$ runs of the validation fold under an in-sample threshold per scaffold: the $\lceil 0.9\,n \rceil$-th smallest pair $(\max_k W_k, U)$ over the $n$ $S$ runs of that scaffold in the fold.
This rate was averaged over the three inner folds, and ties went to the earlier configuration.
Tuning used $\alpha = 0.1$ only, and the selected configuration serves both levels of $\alpha$.
The selection set $\delta = 0$ in all five outer splits and $c = 3$ in two of them (Appendix {{APPX_M1_CONFIG}}).
The final model of each outer split was refit on all three training folds with each of the five seeds.

**M1k.** M1k adds the step index $k$ as a 50th feature and is otherwise identical to M1, including the tuning procedure; it was a sensitivity variant of the earlier study, whose 25 trained models and per-step statistics we reuse. It is the strongest cheap detector of that study, which is why it serves as the main cheap comparator; this choice favours the cheap side of the comparison.

**Run-time cost.**
Each trained model is exported to JSON and evaluated by a pure-Python module, so that the detector can run inside a harness hook without LightGBM.
After each final fit, the margins of this module and of LightGBM were compared on every step of 50 test-fold runs; the largest absolute difference was 0 for all 25 models.
In a replay of all 119,225 steps of the included runs on a laptop, the per-step compute time of the feature update, the scoring and the CUSUM update had a median of 1.06 ms and a 95th percentile of 21.88 ms [CITE: own earlier report — TBD].

### S2.2 Data

We use the `full` split of CodeTraceBench \cite{li2026codetracer} from the Hugging Face repository `NJU-LINK/CodeTraceBench` at revision `aa213b8`; all 3,302 files were verified against the repository checksums.
Each of its 3,316 manifest rows is one run of an agent (a scaffold with a backbone model) on one task.
The four scaffolds are mini-SWE-agent and SWE-agent \cite{yang2024sweagent}, Terminus2 \cite{merrill2026terminalbench} and OpenHands \cite{wang2025openhands}.
Tasks come from SWE-bench-style repository-issue benchmarks \cite{jimenez2024swebench} (SWE) and Terminal-Bench-style command-line benchmarks \cite{merrill2026terminalbench} (TB).
The backbones are Claude Sonnet 4 (thinking), GPT-5, DeepSeek-V3.2 (with a few DeepSeek-Chat runs), Kimi K2 and Qwen3-Coder-480B; every SWE run, including every SWE-agent run, uses GPT-5.
In 394 of the 2,226 evaluated runs, the backbone comes from the same provider as the LLM monitor; all of them are TB runs.

The inclusion filter, fixed in the earlier study [CITE: own earlier report — TBD], keeps runs with at least 5 steps, with $\tau \le T$ whenever $\tau$ exists, and aligned, i.e., whose reconstructed step count equals the manifest's `step_count`, which the step labels index.
Of the 3,316 rows, 2,939 are aligned; removing 106 Terminus2 runs with an undefined success flag, 32 duplicate trajectories and 36 runs in duplicate groups with conflicting labels leaves 2,765 runs: 1,214 in $S$, 1,012 in $F^{+}$ and 539 in $F^{0}$.
$F^{0}$ runs have no onset and are neither scored nor evaluated, so the evaluation set is the 2,226 $S$ and $F^{+}$ runs, with 92,886 steps (Table S3).
$F^{+}$ runs are longer than $S$ runs, with a median of 34 versus 25 steps.

The onset $\tau$ is the first step labelled `incorrect` in any stage of the trajectory.
According to the CodeTracer authors, they assigned the step labels themselves, and 15% of the trajectories were annotated twice independently, with $\kappa = 0.73$ on the error-critical-step label \cite[p. 3]{li2026codetracer}.
This $\kappa$ does not refer to $\tau$, which is our operational definition; the error-critical step itself \cite[p. 14]{li2026codetracer} is not recorded in the manifest.


**Table S3.** Included runs (distinct tasks in parentheses) by scope and population; the last column counts the steps of $S$ and $F^{+}$ runs, one LLM query each under full scoring. Counts computed from the processed run table.

| Scope | Task family | $S$ | $F^{+}$ | $F^{0}$ | Steps ($S \cup F^{+}$) |
|---|---|---|---|---|---|
| OpenHands | SWE, TB | 537 (362) | 373 (194) | 225 (166) | 39,217 |
| SWE-agent | SWE | 94 (94) | 15 (15) | 13 (13) | 3,865 |
| Terminus2 | TB | 306 (130) | 286 (134) | 216 (123) | 35,971 |
| mini-SWE-agent | SWE, TB | 277 (219) | 338 (179) | 85 (66) | 13,833 |
| SWE | — | 459 (335) | 90 (71) | 75 (67) | 16,002 |
| TB | — | 755 (167) | 922 (200) | 464 (169) | 76,884 |
| Total | — | 1,214 (502) | 1,012 (271) | 539 (236) | 92,886 |

### S2.3 Pilot and selection of the gate level

The primary gate level $\gamma^*$ was fixed by a cost rule on a pilot of 120 runs, 15 per scaffold × population stratum ($S$, $F^{+}$), drawn with a fixed random state.
The rule takes the smallest $\gamma$ in the grid for which the gate is open at no more than 25% of the steps of the 60 $S$ pilot runs (1,852 steps), pooled over seeds, with $W_k$ from the M1 model of the split in which the run is a test run.
The open share was 1.000 at $\gamma = 0$ and 0.240 at $\gamma = 0.5$, giving $\gamma^* = 0.5$. The study plan described the share as an average over splits and seeds, while the code pools steps; both give the same $\gamma^*$.
The pilot runs are not independent of the evaluation, because each of them is a calibration or test run in some split. We therefore also report, as a descriptive check, the rule applied to each split $k$ on the $S$ runs of its three training folds, without the pilot, with $W_k$ taken from the split in which each run is a test run. This check gives $\gamma = 2$ in all five splits. It is not fully clean either: $W_k$ of a run in the training folds of split $k$ comes from the model of another split, which may have been trained on the test fold of split $k$.
The rule reads only the success flag and M1 statistics, never LLM scores, onsets or detection outcomes, and $\gamma^*$ was recorded before the evaluation run.
The pilot also checked the response format: 10 of its 4,419 responses had no parseable integer (counted in the score file). We also inspected an in-sample detection check on the pilot for every $\gamma$ in the grid before applying the rule; the rule itself had been written into the study plan before the pilot finished and depends only on open shares, so this inspection could not change $\gamma^*$. No design element was changed after the pilot, and the pilot runs remain in the evaluation set.

### S2.4 Metrics, intervals and implementation

On $F^{+}$ we report the detection, premature and missed rates; the delay $a - \tau$ on detected runs, by median, mean and interquartile range; and the share of $F^{+}$ runs detected within $d \in \{3, 10\}$ steps after $\tau$.
On $S$ we report the run-level and task-weighted PFA and, as an auxiliary metric, the run-level PFA on $S$ runs with no step labelled `incorrect`.
LLM calls per run count the queried steps from step 1 up to and including the first alarm, or up to $T$ without one; for $C_\gamma$ only open steps count.
USD per run applies the cost model of §5.5 to the measured tokens at DeepSeek's off-peak and peak prices of 2026-11-02.
Calls and cost depend on $\alpha$, since queries stop at the alarm, and are reported separately for $S$ and $F^{+}$.

Every metric is computed per seed on the pooled test predictions and summarised as mean ± SD over the five seeds; a metric undefined in some seed is not averaged.
Metrics are reported pooled and per scaffold; cost is reported pooled only.

Confidence intervals are 95% percentile bootstrap intervals of the five-seed mean, resampling tasks with replacement, with 10,000 replicates.
Each replicate computes the metric per seed on the runs of the drawn tasks and averages over seeds.
All detectors share the same resampled tasks, so intervals are paired; if more than 5% of replicates are undefined in some seed, no interval is reported.

The code uses Python 3.10.0, LightGBM 4.6.0, scikit-learn 1.7.1, NumPy 1.26.4, pandas 2.3.1, PyArrow 21.0.0 and ruff 0.15.12; local computation ran on a laptop (Intel Core i5-8300H, Windows 10).

The LLM monitor queries the DeepSeek chat-completions API with model `deepseek-flash`, thinking mode disabled, temperature 0 and at most 8 output tokens.
The prompt (version v1, Section S4) was fixed before the pilot.
The steps of a run are sent in order, each as a separate request whose prompt is a prefix of the next one (§5.2); runs are processed concurrently.
The score is the first integer in the response, capped at 100; a response without an integer counts as missing.
Every step of every $S$ and $F^{+}$ run was scored once, on 2 November 2026; costs are computed at off-peak prices, and the exact time window of the scoring was not logged.
The API returned 92,825 responses for 92,886 steps, with 1.055 billion cache-hit, 37.6 million cache-miss and 95,324 output tokens.
At off-peak list prices this costs 8.86 USD, including the pilot.
A missing score is replaced by the previous step's score (0 at step 1).
The evaluation aborts if more than 0.5% of steps lack a score; 352 steps (0.38%) did.
The provider's content filter refused one prompt in each of 4 runs (HTTP 400, "Content Exists Risk").
Every later prompt of such a run contains the refused prefix, so the 57 later steps of these runs were not sent; the refused step and all later steps (61 in total) carry the last score forward, as a deployed monitor would.
In the cost and call counts, these 61 steps are counted as LLM calls, and the measured latency includes waiting time before retries; both effects are small and were not corrected, because correcting them would change the recorded evaluation.
Refused steps are counted apart from the 0.5% limit; this rule was added to the study plan before the evaluation was run.
Section S3.6 reports a sensitivity analysis without these runs.
$C_\gamma$ is evaluated by replay, its calls being the recorded calls at open steps; this is exact only if the API returns the same score for the same prefix, which temperature 0 does not guarantee over time (§9).

The study plan of the main evaluation, including the test family and the rule for $\gamma^*$, was committed to the project's private repository before the evaluation run (commit `3830700`; the change to two-sided p-values in commit `b6f238a`), and the plan of the post hoc analyses before they were run (commit `e1f15ba`). The plans were not publicly registered, so their dates cannot be verified independently; we therefore call the main evaluation pre-specified rather than pre-registered. Section S5 translates the plan's evaluation design. Each run records its parameters, prices, library versions, SHA-256 digests of the score files and of the reused M1, M1k and B0 predictions, the code commit and a flag for uncommitted changes. All numbers in this paper come from runs with a clean working tree:
- the $\gamma^*$ selection run `cascade-gamma/20261103-000441_seed0` (commit `3830700`);
- the main evaluation run `cascade-eval/20261103-013308_seed0` (commit `7f8e54d`);
- the post hoc run `cascade-post/20261103-162445_seed0` (commit `91ac794`);
- the rescoring run `cascade-retest/20261103-185306_seed0` and the supplementary run `cascade-supp/20261103-185251_seed0` (commit `6fbc11f`);
- the supplementary run `cascade-extra/20261103-195545_seed0` (commit `269af9e`);
- the runs `cascade-rev/20261104-094545_seed0` (commit `e040d60`) and `cascade-revx/20261104-095756_seed0` (commit `1d3b2df`), added after the main results were known;
- the robustness-grid run `cascade-grid/20261104-154601_seed0` (commit `2e84d95`), whose plan and reading rules were committed before it was run (commit `3a4d9da`).

Two earlier evaluation runs, `cascade-eval/20261103-005244_seed0` (commit `c8f7694`) and `cascade-eval/20261103-010859_seed0` (commit `5dcb08f`), produced identical values in every row they share with the main evaluation run; the later run only adds descriptive rows. An earlier rescoring run, `cascade-retest/20261103-175059_seed0` (commit `91ac794`), produced the same values in all of its rows; the later run adds rows. Before writing new numbers, the post hoc run reproduced the detection, premature, missed and PFA values of every detector of the main evaluation run exactly, and each supplementary run checks one quantity against an earlier run.
The prompt is given in Section S4. The code and the per-step LLM scores of both sessions are not publicly released; they are available from the corresponding author on reasonable request.

### S2.5 Post hoc analyses

These procedures were fixed in a plan written after the main results were known and before they were run.

- **Random gate.** At each step the gate opens if a uniform variable, generated deterministically from the seed, the draw and the step, falls below $q$. Results average 100 draws per seed; draw 0 reproduces the single random gate of the main evaluation run. The grid of $q$ is 0.05, 0.1, 0.15, 0.2, 0.24, 0.3, 0.4, 0.5 and 0.75.
- **Time gate.** The gate opens at steps $k \ge k_0$. The shared $k_0 = 34$ is the smallest value for which the gate is open at no more than 25% of the steps of the 60 successful pilot runs (open share 0.242). The grid of $k_0$ is 1, 2, 3, 5, 8, 12, 16, 20, 25, 30 and 40.
- **M1k gate.** The gate opens when the M1k statistic is at least $\gamma_K$; the same pilot rule gives $\gamma_K = 0.5$ (open share 0.171).
- **Lm and Lcs.** Lm adds the running mean of the scores divided by 101, so it keeps the order of $p_k$ and only breaks ties. Lcs is a CUSUM of $p_k/100 - 0.5$; the drift 0.5 was fixed without tuning.
- **Families.** P1 contains $C_{0.5}$ − M1k, L − M1k, $C_{0.5}$ − time gate and $C_{0.5}$ − random gate (averaged over draws); P2 contains Lm − L and Lcs − L. Each family uses the sign-flip test of §6.3 with Holm adjustment within the family and level of $\alpha$. The reading rules are stated in §6.3 of the main text.
- **Recalibrating bootstrap.** In each of 2,000 draws, the tasks of every calibration fold are resampled with replacement; the per-task choice of one successful run follows the seed, as in the main evaluation, and each threshold is recomputed as a weighted order statistic. Because every fold is the calibration fold of one split and the test fold of another, the same resampled tasks enter both roles. A check with all counts equal to 1 reproduces the point estimates exactly.
- **Exact oracle.** In each scaffold, seed and split, the oracle mixes the two adjacent thresholds at random, so that the task-weighted PFA of the cell equals $\beta$ exactly; a run alarms only through an open step, as in the alarm rule.
- **Rescoring.** The sample is 25% of the runs in each scaffold × population stratum, shuffled with a fixed seed and interleaved; it was scored in this order with the configuration of the main pass, under a spending cap.
- **Late alarms and agreement on non-zero steps.** A correct alarm counts as before the last three steps if $a \le T - 3$. Agreement on non-zero steps uses the steps scored in both sessions that scored above 0 in at least one of them, with a run-cluster bootstrap interval (2,000 draws).
- **Calibration per scaffold and task family** (descriptive, added after the main results were known). The calibration runs of each scaffold, with the same per-task draw as in the main evaluation, are split by task family, giving six cells (OpenHands and mini-SWE-agent have both families; SWE-agent only SWE, Terminus2 only TB). Each cell has its own threshold, computed as in §4.5; a test run receives the threshold of its cell. A cell with $n$ calibration tasks has an infinite threshold when $\lceil (n+1)(1-\alpha) \rceil > n$, that is, when $n < 19$ at $\alpha = 0.05$.
- **Other late-alarm cutoffs** (descriptive, added after the main results were known; the per-family cutoffs after the per-family result had been seen). A correct alarm counts if $a \le T - c$, with $c \in \{1, 3, 5\}$ or $c = \lceil fT \rceil$ with $f \in \{0.1, 0.2\}$, under both calibrations.
