## 6 Experimental Setup

### 6.1 Data

We use the `full` split of CodeTraceBench \cite{li2026codetracer} from the Hugging Face repository `NJU-LINK/CodeTraceBench` at revision `aa213b8`; all 3,302 files were verified against the repository checksums.
Each of its 3,316 manifest rows is one run of an agent (a scaffold with a backbone model) on one task.
The four scaffolds are mini-SWE-agent and SWE-agent \cite{yang2024sweagent}, Terminus2 \cite{merrill2026terminalbench} and OpenHands \cite{wang2025openhands}.
Tasks come from SWE-bench-style repository-issue benchmarks \cite{jimenez2024swebench} (SWE) and Terminal-Bench-style command-line benchmarks \cite{merrill2026terminalbench} (TB).
The backbones are Claude Sonnet 4 (thinking), GPT-5, DeepSeek-V3.2 (with a few DeepSeek-Chat runs), Kimi K2 and Qwen3-Coder-480B; all SWE-agent runs use GPT-5.
In 394 of the 2,226 evaluated runs, the backbone comes from the same provider as the Tier 2 monitor (§9).

The inclusion filter, fixed in the earlier study [CITE: own earlier report — TBD], keeps runs with at least 5 steps, with $\tau \le T$ whenever $\tau$ exists, and aligned, i.e., whose reconstructed step count equals the manifest's `step_count`, which the step labels index.
Of the 3,316 rows, 2,939 are aligned; removing 106 Terminus2 runs with an undefined success flag, 32 duplicate trajectories and 36 runs in duplicate groups with conflicting labels leaves 2,765 runs: 1,214 in $S$, 1,012 in $F^{+}$ and 539 in $F^{0}$.
$F^{0}$ runs have no onset and are neither scored nor evaluated, so the evaluation set is the 2,226 $S$ and $F^{+}$ runs, with 92,886 steps (Table \ref{tab:data}).
$F^{+}$ runs are longer than $S$ runs, with a median of 34 versus 25 steps.

The onset $\tau$ is the first step labelled `incorrect` in any stage of the trajectory.
According to the CodeTracer authors, they assigned the step labels themselves, and 15% of the trajectories were annotated twice independently, with $\kappa = 0.73$ on the error-critical-step label \cite[p. 3]{li2026codetracer}.
This $\kappa$ does not refer to $\tau$, which is our operational definition; the error-critical step itself \cite[p. 14]{li2026codetracer} is not recorded in the manifest.

Table \ref{tab:data}. Included runs (distinct tasks in parentheses) by scope and population; the last column counts the steps of $S$ and $F^{+}$ runs, one LLM query each under full scoring. Counts computed from the processed run table.

| Scope | Task family | $S$ | $F^{+}$ | $F^{0}$ | Steps ($S \cup F^{+}$) |
|---|---|---|---|---|---|
| OpenHands | SWE, TB | 537 (362) | 373 (194) | 225 (166) | 39,217 |
| SWE-agent | SWE | 94 (94) | 15 (15) | 13 (13) | 3,865 |
| Terminus2 | TB | 306 (130) | 286 (134) | 216 (123) | 35,971 |
| mini-SWE-agent | SWE, TB | 277 (219) | 338 (179) | 85 (66) | 13,833 |
| SWE | — | 459 (335) | 90 (71) | 75 (67) | 16,002 |
| TB | — | 755 (167) | 922 (200) | 464 (169) | 76,884 |
| Total | — | 1,214 (502) | 1,012 (271) | 539 (236) | 92,886 |

### 6.2 Splits and calibration

Each task is assigned to a fold by $\mathrm{fold}(\text{task}) = \mathrm{SHA256}(\text{task name}) \bmod 5$, so all runs of a task share a fold.
In outer split $k$, fold $k$ is the test fold, fold $(k+1) \bmod 5$ the calibration fold, and the other three folds are the training folds.
Only M1 is trained (§5.1), so L and L2 use only the calibration fold.
Every run is a test run in exactly one split, and metrics pool the test predictions of the five splits.

Thresholds follow the split-conformal rule of §5.3, separately for each split, scaffold, seed and $\alpha \in \{0.05, 0.1\}$, with one $S$ run per task of the calibration fold drawn using the seed.
The tie-breaking variable $U$ is a hash of seed and run; it matters here because LLM scores are integers and $C_\gamma$ sets every closed step to $-1$.
The number of calibration tasks $n$ ranges from 15 to 81 across scaffolds and calibration folds (computed from the run table).
A finite threshold requires $n \ge 9$ at $\alpha = 0.1$, which every calibration set satisfies, and $n \ge 19$ at $\alpha = 0.05$, which fails for SWE-agent in three calibration folds (15–17 tasks); at that level no detector can alarm on the SWE-agent runs of the corresponding test folds.

We use five seeds (0–4).
A seed fixes the calibration draw, the variables $U$ and, for M1 and hence $C_\gamma$, the random elements of model training.
The LLM scores are produced once, so for L and L2 the seeds vary only the calibration draw and $U$.
The level $\alpha = 0.1$ is primary.

The test folds were already opened in the earlier study, when M1 and B0 were evaluated.
The LLM monitor was not trained on them, its prompt was fixed before the pilot, and the variants, the $\gamma$ grid, the rule for $\gamma^*$ and the test family were fixed in the study plan before full scoring.
Leakage through these design choices cannot be excluded (§9).

### 6.3 Compared detectors

- **M1**: $s_k = W_k$ (§5.1), with per-step statistics reused from the earlier study; the evaluation aborts unless its pooled detection rate and task-weighted PFA for M1 and B0 match the earlier evaluation to within $10^{-9}$.
- **B0**: the step counter $s_k = k$. Since $F^{+}$ runs are longer than $S$ runs, a detector that does not outperform B0 may only reflect run length. Baselines B1–B4 of the earlier study are not repeated. In that study none of them exceeded B0; the best was B4, with 0.237 at $\alpha = 0.1$ against 0.245 for B0.
- **L**: $s_k = p_k$, the Tier 2 score at every step (§5.2).
- **L2**: $s_k = \min(p_{k-1}, p_k)$ with $s_1 = p_1$, a sensitivity variant that requires two consecutive high scores.
- **$C_\gamma$**: $s_k = p_k$ if $W_k \ge \gamma$, else $s_k = -1$; alarms occur only at open steps (§5.3). The grid is $\gamma \in \{0, 0.5, 1, 2, 4, 8\}$. Since $W_k \ge 0$, $C_0$ coincides with L. The primary level is $\gamma^* = 0.5$, so $C_{\gamma^*}$ and $C_{0.5}$ denote the same detector.

After two independent reviews of a first draft, we added four descriptive comparators to the evaluation run. None of them is part of the test family:
- **M1k**: M1 with the step index $k$ as an additional feature, a sensitivity variant of the earlier study, with its per-step statistics reused from there. It is the strongest cheap detector we have.
- **Random gate**: the gate opens at each step independently with probability 0.24, the open share of $C_{0.5}$ on the pilot. The draw is fixed by seed, run and step.
- **Periodic gate**: the gate opens at every fourth step.
- **$C_{0.5}$+L2**: the M1 gate with the two-step rule applied to open steps, $s_k = \min(p_{k'}, p_k)$, where $k'$ is the previous open step.

The two control gates use no information from the run, so they show how much of the effect of the M1 gate comes from querying fewer steps.

The primary gate level $\gamma^*$ was fixed by a cost rule on a pilot of 120 runs, 15 per scaffold × population stratum ($S$, $F^{+}$), drawn with a fixed random state.
The rule takes the smallest $\gamma$ in the grid for which the gate is open at no more than 25% of the steps of the 60 $S$ pilot runs (1,852 steps), pooled over seeds, with $W_k$ from the M1 model of the split in which the run is a test run.
The open share was 1.000 at $\gamma = 0$ and 0.240 at $\gamma = 0.5$, giving $\gamma^* = 0.5$. The study plan described the share as an average over splits and seeds (0.225); the code pools steps (0.240). Both give the same $\gamma^*$.
The pilot runs are not independent of the evaluation, because each of them is a calibration or test run in some split. We therefore also report, as a descriptive check, the rule applied to each split $k$ on the $S$ runs of its three training folds, without the pilot, with $W_k$ taken from the split in which each run is a test run. This check gives $\gamma = 2$ in all five splits (§7.6).
The rule reads only the success flag and M1 statistics, never LLM scores, onsets or detection outcomes, and $\gamma^*$ was recorded before the evaluation run.
The pilot also checked the response format (10 of 4,419 responses had no parseable integer). We also inspected an in-sample detection check on the pilot for every $\gamma$ in the grid before applying the rule; the rule itself had been written into the study plan before the pilot finished and depends only on open shares, so this inspection could not change $\gamma^*$. No design element was changed after the pilot, and the pilot runs remain in the evaluation set.

### 6.4 Metrics

Outcomes, delay, cost and PFA are defined in §4.3–§4.4.
On $F^{+}$ we report the detection, premature and missed rates; the delay $a - \tau$ on detected runs, by median, mean and interquartile range; and the share of $F^{+}$ runs detected within $d \in \{3, 10\}$ steps after $\tau$.
On $S$ we report the run-level and task-weighted PFA and, as an auxiliary metric, the run-level PFA on $S$ runs with no step labelled `incorrect`.
LLM calls per run count the queried steps from step 1 up to and including the first alarm, or up to $T$ without one; for $C_\gamma$ only open steps count.
USD per run applies the cost model of §5.4 to the measured tokens at DeepSeek's off-peak and peak prices of 2026-11-02.
Calls and cost depend on $\alpha$, since queries stop at the alarm, and are reported separately for $S$ and $F^{+}$.

Every metric is computed per seed on the pooled test predictions and summarised as mean ± SD over the five seeds; a metric undefined in some seed is not averaged.
Metrics are reported pooled and per scaffold; cost is reported pooled only.

### 6.5 Statistical analysis

Confidence intervals are 95% percentile bootstrap intervals of the five-seed mean, resampling tasks with replacement, with 10,000 replicates.
Each replicate computes the metric per seed on the runs of the drawn tasks and averages over seeds.
All detectors share the same resampled tasks, so intervals are paired; if more than 5% of replicates are undefined in some seed, no interval is reported.

Detection rates are compared by a task-level sign-flip permutation test.
Let $f_r(\mathrm{X})$ be the share of seeds in which detector X detects $F^{+}$ run $r$.
For X against Y, $d_r = f_r(\mathrm{X}) - f_r(\mathrm{Y})$, and $D_t$ sums $d_r$ over the $F^{+}$ runs of task $t$.
The statistic is $\sum_t D_t$; under the null hypothesis each $D_t$ is symmetric about zero.
We draw 100,000 random sign vectors, shared by all contrasts, and compute the two-sided p-value $(1 + \#\{|T^*| \ge |T_{\mathrm{obs}}|\}) / 100{,}001$.
The effect size $\Delta$ is the mean of $d_r$ over $F^{+}$ runs, with a task-cluster bootstrap interval.

The family has five contrasts: L − M1, $C_{\gamma^*}$ − M1, L − B0, $C_{\gamma^*}$ − B0 and $C_{\gamma^*}$ − L.
Holm's procedure \cite{holm1979} is applied within the family at each level of $\alpha$; the family at $\alpha = 0.1$ is primary.
A difference is called significant when its Holm-adjusted p-value is below 0.05.
This is a deviation from the study plan, which specified one-sided alternatives for the four contrasts against M1 and B0. We changed to two-sided p-values for all five before the evaluation run, as the more conservative choice.
L2, other values of $\gamma$, PFA, delay and cost are descriptive.
All tests are conditional on the fold assignment and the trained M1 models.

### 6.6 Implementation and reproducibility

The code uses Python 3.10.0, LightGBM 4.6.0, scikit-learn 1.7.1, NumPy 1.26.4, pandas 2.3.1, PyArrow 21.0.0 and ruff 0.15.12; local computation ran on a laptop (Intel Core i5-8300H, 16 GB RAM, Windows 10).

Tier 2 queries the DeepSeek chat-completions API with model `deepseek-flash`, thinking mode disabled, temperature 0 and at most 8 output tokens.
The prompt (version v1, Appendix A) was fixed before the pilot.
The steps of a run are sent in order, each as a separate request whose prompt is a prefix of the next one (§5.2); runs are processed concurrently.
The score is the first integer in the response, capped at 100; a response without an integer counts as missing.
Every step of every $S$ and $F^{+}$ run was scored once, on 2 November 2026 between 16:59 and 17:50 UTC, which falls in the provider's off-peak window.
There were 92,825 requests for 92,886 steps, with 1.055 billion cache-hit, 37.6 million cache-miss and 95,324 output tokens.
At off-peak list prices this costs 8.86 USD, including the pilot.
A missing score is replaced by the previous step's score (0 at step 1).
The evaluation aborts if more than 0.5% of steps lack a score; 352 steps (0.38%) did.
The provider's content filter refused the prompts of 61 steps in 4 runs (HTTP 400, "Content Exists Risk").
Every later prompt of such a run contains the refused prefix, so the refused step and all later steps are not queried and carry the last score forward, as a deployed monitor would.
Refused steps are counted apart from the 0.5% limit; this rule was added to the study plan before the evaluation was run.
Section 7.5 reports a sensitivity analysis without these runs.
$C_\gamma$ is evaluated by replay, its calls being the recorded calls at open steps; this is exact only if the API returns the same score for the same prefix, which temperature 0 does not guarantee over time (§9).

Each evaluation run records its parameters, prices, library versions, SHA-256 digests of the score file and of the reused M1 and B0 predictions, the code commit and a flag for uncommitted changes.
All numbers in this paper come from runs with a clean working tree: the $\gamma^*$ selection run `cascade-gamma/20261103-000441_seed0` (commit `3830700`) and the evaluation run `cascade-eval/20261103-013308_seed0` (commit `7f8e54d`).
Two earlier evaluation runs, `cascade-eval/20261103-005244_seed0` (commit `c8f7694`) and `cascade-eval/20261103-010859_seed0` (commit `5dcb08f`), produced identical values in every row they share with it. The later runs only add descriptive rows: the threshold counts of §7.4 and the analyses of §7.6.
Code, prompt and per-step LLM scores are released at {{ARTIFACT_URL}}.
