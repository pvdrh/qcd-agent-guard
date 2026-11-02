## 7 Results

All numbers in this section come from the evaluation run `cascade-eval/20261103-013308_seed0`. Sections 7.1–7.5 report the pre-specified detectors; §7.6 reports post hoc descriptive analyses. Values are means over five seeds with 95% task-cluster bootstrap intervals in brackets; standard deviations over seeds are given in the released tables.

### 7.1 RQ1: the LLM monitor under calibrated false-alarm control

Table \ref{tab:main} reports the main metrics at both levels of $\alpha$.

Table \ref{tab:main}. Main results, all scaffolds. Detection, premature and missed rates are shares of $F^{+}$ runs; PFA is measured on $S$ runs. LLM calls and USD (off-peak prices) are means per run up to the first alarm.

| $\alpha$ | Detector | Detection | Premature | Missed | PFA (task-weighted) | PFA (run-level) | LLM calls / $S$ run | LLM calls / $F^{+}$ run | USD / $S$ run |
|---|---|---|---|---|---|---|---|---|---|
| 0.1 | M1 | 0.276 [0.238, 0.312] | 0.066 | 0.658 | 0.072 [0.055, 0.089] | 0.089 | 0 | 0 | 0 |
| 0.1 | B0 | 0.245 [0.214, 0.277] | 0.067 | 0.688 | 0.085 [0.067, 0.105] | 0.087 | 0 | 0 | 0 |
| 0.1 | L | 0.327 [0.295, 0.360] | 0.071 | 0.602 | 0.095 [0.076, 0.115] | 0.086 | 29.4 | 42.0 | 0.0019 |
| 0.1 | L2 | 0.375 [0.337, 0.411] | 0.068 | 0.557 | 0.095 [0.075, 0.116] | 0.078 | 29.4 | 40.5 | 0.0019 |
| 0.1 | $C_{0.5}$ | 0.370 [0.335, 0.403] | 0.083 | 0.548 | 0.096 [0.077, 0.115] | 0.100 | 7.7 | 18.6 | 0.0010 |
| 0.05 | M1 | 0.191 [0.158, 0.225] | 0.030 | 0.778 | 0.035 [0.025, 0.046] | 0.043 | 0 | 0 | 0 |
| 0.05 | B0 | 0.171 [0.144, 0.198] | 0.030 | 0.799 | 0.047 [0.033, 0.062] | 0.045 | 0 | 0 | 0 |
| 0.05 | L | 0.140 [0.124, 0.156] | 0.025 | 0.835 | 0.037 [0.028, 0.046] | 0.034 | 30.2 | 49.3 | 0.0020 |
| 0.05 | L2 | 0.207 [0.181, 0.233] | 0.029 | 0.763 | 0.039 [0.027, 0.053] | 0.032 | 30.1 | 46.5 | 0.0019 |
| 0.05 | $C_{0.5}$ | 0.212 [0.187, 0.236] | 0.035 | 0.754 | 0.038 [0.027, 0.049] | 0.040 | 8.7 | 25.1 | 0.0011 |

At the primary level $\alpha = 0.1$, the LLM-only monitor L detected 0.327 of the $F^{+}$ runs, against 0.276 for M1 and 0.245 for B0. Both differences are significant after Holm adjustment (Table \ref{tab:tests}): L − M1 = 0.052 [0.013, 0.092], adjusted $p = 0.013$; L − B0 = 0.082 [0.042, 0.120], adjusted $p = 2.7 \times 10^{-4}$.

At $\alpha = 0.05$ the order between L and M1 is reversed. L detected 0.140 of the $F^{+}$ runs and M1 0.191 (L − M1 = −0.051 [−0.082, −0.021]). This family is secondary; its tests are reported for completeness. The variant L2, which requires two consecutive high scores, detected 0.375 at $\alpha = 0.1$ and 0.207 at $\alpha = 0.05$ (descriptive). Section 7.4 relates the reversal to the score scale.

Table \ref{tab:tests}. Paired differences in detection on $F^{+}$ runs. Task-level sign-flip permutation test, two-sided, 100,000 sign vectors; Holm adjustment within each level of $\alpha$. The family at $\alpha = 0.1$ is primary. A p-value of $1.0 \times 10^{-5}$ is the smallest attainable value, $1/100{,}001$.

| $\alpha$ | Contrast | $\Delta$ detection [95% CI] | p | Holm-adjusted p |
|---|---|---|---|---|
| 0.1 | L − M1 | 0.052 [0.013, 0.092] | 0.013 | 0.013 |
| 0.1 | $C_{0.5}$ − M1 | 0.094 [0.055, 0.133] | $1.0 \times 10^{-5}$ | $5.0 \times 10^{-5}$ |
| 0.1 | L − B0 | 0.082 [0.042, 0.120] | $9.0 \times 10^{-5}$ | $2.7 \times 10^{-4}$ |
| 0.1 | $C_{0.5}$ − B0 | 0.124 [0.084, 0.164] | $1.0 \times 10^{-5}$ | $5.0 \times 10^{-5}$ |
| 0.1 | $C_{0.5}$ − L | 0.042 [0.023, 0.062] | $1.2 \times 10^{-4}$ | $2.7 \times 10^{-4}$ |
| 0.05 | L − M1 | −0.051 [−0.082, −0.021] | 0.0012 | 0.0047 |
| 0.05 | $C_{0.5}$ − M1 | 0.021 [−0.013, 0.053] | 0.23 | 0.23 |
| 0.05 | L − B0 | −0.031 [−0.057, −0.006] | 0.019 | 0.039 |
| 0.05 | $C_{0.5}$ − B0 | 0.041 [0.012, 0.070] | 0.0084 | 0.025 |
| 0.05 | $C_{0.5}$ − L | 0.072 [0.057, 0.087] | $1.0 \times 10^{-5}$ | $5.0 \times 10^{-5}$ |

The false-alarm control held at the pooled level. For every detector and both levels, the task-weighted PFA on $S$ runs was at most $\alpha$. The run-level PFA of $C_{0.5}$ at $\alpha = 0.1$ was 0.1005 [0.082, 0.120]. This quantity weights tasks by their number of $S$ runs, so Proposition 1 does not bound it directly. Per scaffold, 6 of the 20 cells of the five detectors exceeded $\alpha = 0.1$ in point estimate:
- $C_{0.5}$ on OpenHands, 0.112 [0.085, 0.141], and on mini-SWE-agent, 0.102 [0.069, 0.138];
- L on mini-SWE-agent, 0.120 [0.084, 0.158];
- L2 on Terminus2, 0.108 [0.068, 0.153], and on mini-SWE-agent, 0.108 [0.072, 0.147];
- B0 on Terminus2, 0.118 [0.070, 0.169].

At $\alpha = 0.05$, 2 of 20 cells did: M1 on Terminus2, 0.056 [0.024, 0.093], and B0 on mini-SWE-agent, 0.067 [0.038, 0.098]. No interval lay entirely above $\alpha$.

The realised PFA also differed between detectors. At $\alpha = 0.1$ it was 0.072 for M1 and 0.095–0.096 for L, L2 and $C_{0.5}$, so part of a difference in detection may come from M1 spending less of its false-alarm budget. Section 7.6 compares detectors at matched PFA.

### 7.2 RQ2: the gated monitor

At $\alpha = 0.1$, the gated monitor $C_{0.5}$ detected 0.370 of the $F^{+}$ runs. Against M1 the difference was 0.094 [0.055, 0.133], with Holm-adjusted $p = 5.0 \times 10^{-5}$. Against L it was 0.042 [0.023, 0.062], with adjusted $p = 2.7 \times 10^{-4}$.

$C_{0.5}$ also queried the LLM less often than L. On successful runs it made 7.7 calls per run against 29.4 for L, that is 26% of L's calls. On $F^{+}$ runs it made 18.6 calls against 42.0 (44%). The cost per successful run fell less than the call count: 0.00099 USD against 0.00189 USD (53%). When the gate is closed between two calls, the cached prefix covers a smaller part of the next prompt, and the rest is billed at the cache-miss price (§5.4).

The gain over L came with more premature alarms. At $\alpha = 0.1$, $C_{0.5}$ alarmed before the onset on 0.083 of the $F^{+}$ runs, against 0.071 for L and 0.066 for M1.

At $\alpha = 0.05$, $C_{0.5}$ detected 0.212 of the $F^{+}$ runs. Its difference from M1 was 0.021 [−0.013, 0.053] (adjusted $p = 0.23$), and its difference from L was 0.072 [0.057, 0.087].

L2 reached a similar detection rate without a gate: 0.375 at $\alpha = 0.1$ and 0.207 at $\alpha = 0.05$. It needed 29.4 calls per successful run, against 7.7 for $C_{0.5}$. L2 is a sensitivity variant and is not part of the test family.

### 7.3 RQ3: gate level, delay and scaffolds

**Gate level.** Figure \ref{fig:gamma} and Table \ref{tab:gamma} show how detection, PFA and cost change with $\gamma$.

As $\gamma$ rises from 0.5 to 8 at $\alpha = 0.1$:
- LLM calls per successful run fall from 7.7 to 1.7;
- detection falls from 0.370 to 0.334;
- task-weighted PFA falls from 0.096 to 0.059.

Every $\gamma \ge 0.5$ had a point estimate of detection at or above 0.334, compared with 0.327 for L ($\gamma = 0$). At $\alpha = 0.05$, detection was between 0.208 and 0.222 for all $\gamma \ge 0.5$, compared with 0.140 for L. Only $\gamma^* = 0.5$ was tested.

Figure \ref{fig:gamma}. Detection rate on $F^{+}$ runs (mean over five seeds, 95% CI) against mean LLM calls per successful run, for $\gamma \in \{0, 0.5, 1, 2, 4, 8\}$, at $\alpha = 0.1$ (left) and $\alpha = 0.05$ (right). From left to right, the unlabelled points are $\gamma = 8, 4, 2, 1$. The square at zero calls is M1; the dashed line is B0. File: `figures/fig-gamma-curve.svg`.

Table \ref{tab:gamma}. Gate level $\gamma$, all scaffolds (descriptive). Calls are at $\alpha = 0.1$.

| $\gamma$ | Detection, $\alpha = 0.1$ | PFA (task-weighted), $\alpha = 0.1$ | Detection, $\alpha = 0.05$ | LLM calls / $S$ run | LLM calls / $F^{+}$ run | USD / $S$ run |
|---|---|---|---|---|---|---|
| 0 (L) | 0.327 | 0.095 | 0.140 | 29.4 | 42.0 | 0.0019 |
| 0.5 | 0.370 | 0.096 | 0.212 | 7.7 | 18.6 | 0.0010 |
| 1 | 0.368 | 0.095 | 0.222 | 6.6 | 17.1 | 0.0009 |
| 2 | 0.354 | 0.084 | 0.208 | 5.2 | 14.7 | 0.0007 |
| 4 | 0.340 | 0.075 | 0.208 | 3.6 | 11.8 | 0.0005 |
| 8 | 0.334 | 0.059 | 0.222 | 1.7 | 7.2 | 0.0003 |

**Delay.** The LLM-based detectors raised their alarms closer to the onset (Table \ref{tab:delay}). At $\alpha = 0.1$, the share of $F^{+}$ runs detected within three steps of $\tau$ was:
- 0.085 for $C_{0.5}$ and 0.080 for L;
- 0.014 for M1 and 0.017 for B0.

The median delay among detected runs was 10.2 steps for $C_{0.5}$ and 15.0 for M1. Delays are computed only on the runs each detector detects, so they are not paired across detectors.

Table \ref{tab:delay}. Detection within $d$ steps of the onset and delay $a - \tau$ on detected runs, all scaffolds, $\alpha = 0.1$.

| Detector | Within 3 steps | Within 10 steps | Delay median | Delay mean | Delay IQR |
|---|---|---|---|---|---|
| M1 | 0.014 | 0.088 | 15.0 | 23.6 | 17.4 |
| B0 | 0.017 | 0.035 | 29.5 | 35.2 | 24.5 |
| L | 0.080 | 0.157 | 11.6 | 17.6 | 18.2 |
| L2 | 0.083 | 0.174 | 11.5 | 19.6 | 19.6 |
| $C_{0.5}$ | 0.085 | 0.190 | 10.2 | 16.3 | 16.2 |

**Scaffolds.** Table \ref{tab:scaffold} gives detection and task-weighted PFA per scaffold. At $\alpha = 0.1$, $C_{0.5}$ had a higher point estimate of detection than M1 on all four scaffolds. The difference ranged from 0.039 on Terminus2 to 0.174 on OpenHands. L2 had higher point estimates than $C_{0.5}$ on Terminus2 (0.302 against 0.255) and on mini-SWE-agent (0.331 against 0.320). At $\alpha = 0.05$, $C_{0.5}$ was below M1 on Terminus2 (0.100 against 0.165) and on mini-SWE-agent (0.124 against 0.131).

SWE-agent has only 15 $F^{+}$ runs, so its rates move in steps of 1/15. In addition, at $\alpha = 0.05$ its calibration sets are too small for a finite threshold in 15 of the 25 seed–split pairs (§6.2). No per-scaffold tests were run.

Table \ref{tab:scaffold}. Detection / task-weighted PFA per scaffold (number of $F^{+}$ runs in parentheses).

| Scaffold | $\alpha$ | M1 | B0 | L | L2 | $C_{0.5}$ |
|---|---|---|---|---|---|---|
| OpenHands (373) | 0.1 | 0.334 / 0.093 | 0.335 / 0.090 | 0.408 / 0.093 | 0.480 / 0.095 | 0.508 / 0.112 |
| SWE-agent (15) | 0.1 | 0.067 / 0.066 | 0.133 / 0.074 | 0.120 / 0.064 | 0.120 / 0.038 | 0.227 / 0.087 |
| Terminus2 (286) | 0.1 | 0.215 / 0.071 | 0.224 / 0.118 | 0.251 / 0.095 | 0.302 / 0.108 | 0.255 / 0.096 |
| mini-SWE-agent (338) | 0.1 | 0.272 / 0.084 | 0.169 / 0.081 | 0.312 / 0.120 | 0.331 / 0.108 | 0.320 / 0.102 |
| OpenHands | 0.05 | 0.270 / 0.041 | 0.241 / 0.042 | 0.194 / 0.038 | 0.319 / 0.043 | 0.374 / 0.042 |
| SWE-agent | 0.05 | 0.067 / 0.038 | 0.200 / 0.021 | 0.067 / 0.021 | 0.080 / 0.011 | 0.267 / 0.038 |
| Terminus2 | 0.05 | 0.165 / 0.056 | 0.140 / 0.045 | 0.097 / 0.034 | 0.155 / 0.036 | 0.100 / 0.037 |
| mini-SWE-agent | 0.05 | 0.131 / 0.044 | 0.119 / 0.067 | 0.120 / 0.048 | 0.134 / 0.042 | 0.124 / 0.042 |

### 7.4 LLM scores and calibrated thresholds

Table \ref{tab:profile} describes the LLM scores and where the calibrated thresholds fell. These analyses are descriptive. The threshold counts were added to the evaluation after a first run whose metrics are identical.

The scores separate the populations on average. The mean score was:
- 9.13 on $S$ runs;
- 11.90 on $F^{+}$ runs before the onset;
- 51.30 on $F^{+}$ runs from the onset on.

The scale saturates, however. Some step scored 100 on 0.120 of the $S$ runs, on 0.602 of the $F^{+}$ runs, and before the onset on 0.105 of the $F^{+}$ runs.

Because 0.120 exceeds both levels of $\alpha$, the conformal threshold of L usually sat at the ceiling. Out of 100 threshold cells (5 seeds × 5 splits × 4 scaffolds):
- at $\alpha = 0.1$, 84 had $h = 100$;
- at $\alpha = 0.05$, 85 had $h = 100$ and the other 15 had $h = +\infty$.

With $h = 100$, a run alarms only if some open step scores 100 and its tie-breaking variable $U$ exceeds $u_h$.

The gate and the two-step rule both lowered the number of ceiling thresholds at $\alpha = 0.1$: 51 cells for $C_{0.5}$, 50 for L2, and 39 for $C_8$.

Table \ref{tab:profile}. LLM score profile (L) and threshold cells at the score ceiling (100 cells per detector and $\alpha$).

| Quantity | Value |
|---|---|
| Mean score, $S$ runs | 9.13 |
| Mean score, $F^{+}$ runs before $\tau$ | 11.90 |
| Mean score, $F^{+}$ runs from $\tau$ | 51.30 |
| Share of $S$ runs with a score of 100 | 0.120 |
| Share of $F^{+}$ runs with a score of 100 | 0.602 |
| Share of $F^{+}$ runs with a score of 100 before $\tau$ | 0.105 |
| Cells with $h = 100$, L ($\alpha = 0.1$ / $0.05$) | 84 / 85 |
| Cells with $h = 100$, L2 | 50 / 74 |
| Cells with $h = 100$, $C_{0.5}$ | 51 / 62 |
| Cells with $h = 100$, $C_8$ | 39 / 48 |
| Cells with $h = +\infty$, every detector ($\alpha = 0.05$, SWE-agent) | 15 |

### 7.5 Scoring facts and sensitivity

The full scoring made 92,825 calls for 92,886 steps. The difference consists of 61 steps in 4 runs that the provider's content filter refused (§6.6). Another 352 responses (0.38% of steps) contained no parseable integer. The median latency per call was 0.793 s (90th percentile 1.166 s), measured with 200 concurrent requests.

Excluding the 4 runs with refused steps changed the detection rate of every detector in Table \ref{tab:main} by at most 0.0005.
This check removes only 3 of the 1,012 $F^{+}$ runs, so it can reveal little. One of them, a Terminus2 run refused at step 19 with $\tau = 24$, can reach a correct alarm only through a score carried forward from before the onset.

### 7.6 Post hoc analyses

The analyses in this section were added after two independent reviews of a first draft. They are descriptive: none is tested, and the comparators were chosen after the main results were known.

**Control gates and the strongest cheap detector.** Table \ref{tab:controls} compares the M1 gate with gates that use no information from the run, and with M1k.
- **Random and periodic gates.** With about the same budget of calls on successful runs as $C_{0.5}$ (7.0 against 7.7 calls per run), the random gate detected 0.337 at $\alpha = 0.1$ and 0.194 at $\alpha = 0.05$, and the periodic gate 0.344 and 0.181.
  - At $\alpha = 0.05$, most of the difference between L (0.140) and $C_{0.5}$ (0.212) is therefore also obtained by querying a random quarter of the steps.
  - At $\alpha = 0.1$, the M1 gate exceeded the random gate mainly on OpenHands (0.508 against 0.411); on Terminus2 (0.255 against 0.267) and mini-SWE-agent (0.320 against 0.321) the two were close.
- **M1k.** The cheap detector M1k, which uses no LLM, detected 0.329 at $\alpha = 0.1$ and 0.220 at $\alpha = 0.05$, with task-weighted PFA 0.070 and 0.027. This is about the level of L at $\alpha = 0.1$, and above $C_{0.5}$ at $\alpha = 0.05$.
- **$C_{0.5}$+L2.** Combining the M1 gate with the two-step rule gave 0.376 and 0.243 with 7.7 calls per successful run. At $\alpha = 0.05$ this is the highest point estimate among the detectors we ran. It was chosen after seeing the results and needs independent confirmation.

Table \ref{tab:controls}. Post hoc comparators, all scaffolds (descriptive). Calls are at $\alpha = 0.1$.

| Detector | Detection, $\alpha = 0.1$ | PFA (task), $\alpha = 0.1$ | Detection, $\alpha = 0.05$ | PFA (task), $\alpha = 0.05$ | LLM calls / $S$ run | LLM calls / $F^{+}$ run |
|---|---|---|---|---|---|---|
| M1 | 0.276 [0.238, 0.312] | 0.072 | 0.191 [0.158, 0.225] | 0.035 | 0 | 0 |
| M1k | 0.329 [0.293, 0.366] | 0.070 | 0.220 [0.188, 0.253] | 0.027 | 0 | 0 |
| L | 0.327 [0.295, 0.360] | 0.095 | 0.140 [0.124, 0.156] | 0.037 | 29.4 | 42.0 |
| Random gate | 0.337 [0.306, 0.367] | 0.094 | 0.194 [0.172, 0.217] | 0.039 | 7.0 | 9.8 |
| Periodic gate | 0.344 [0.309, 0.378] | 0.090 | 0.181 [0.159, 0.204] | 0.038 | 7.0 | 9.9 |
| $C_{2}$ | 0.354 [0.320, 0.388] | 0.084 | 0.208 [0.182, 0.236] | 0.038 | 5.2 | 14.7 |
| $C_{0.5}$ | 0.370 [0.335, 0.403] | 0.096 | 0.212 [0.187, 0.236] | 0.038 | 7.7 | 18.6 |
| L2 | 0.375 [0.337, 0.411] | 0.095 | 0.207 [0.181, 0.233] | 0.039 | 29.4 | 40.5 |
| $C_{0.5}$+L2 | 0.376 [0.340, 0.412] | 0.100 | 0.243 [0.215, 0.271] | 0.039 | 7.7 | 17.9 |

**Matched false-alarm level.** To compare detectors at the same realised PFA, we set an oracle threshold for each scaffold, seed and split on the $S$ runs of the test fold itself: the smallest threshold with task-weighted PFA at most $\beta$. This is the procedure of the earlier study. It is not deployable and has no confidence intervals, since the threshold would have to be reset in every bootstrap draw.

Results at $\beta = 0.1$ and $\beta = 0.05$ (Table \ref{tab:oracle}):
- At matched PFA, every LLM-based detector had higher detection than M1 at both levels.
- Against M1k, all LLM-based detectors had higher detection except L at $\beta = 0.05$ (0.220 against 0.255).
- L detected 0.397 and 0.220, against 0.323 and 0.212 for M1. The reversal between L and M1 at the smaller level shrinks to a difference of 0.007 under oracle thresholds.

Table \ref{tab:oracle}. Detection / task-weighted PFA at oracle thresholds (descriptive).

| Detector | $\beta = 0.1$ | $\beta = 0.05$ |
|---|---|---|
| M1 | 0.323 / 0.075 | 0.212 / 0.029 |
| M1k | 0.381 / 0.074 | 0.255 / 0.028 |
| B0 | 0.275 / 0.082 | 0.202 / 0.038 |
| L | 0.397 / 0.084 | 0.220 / 0.036 |
| L2 | 0.430 / 0.084 | 0.306 / 0.036 |
| Random gate | 0.406 / 0.086 | 0.262 / 0.037 |
| $C_{0.5}$ | 0.412 / 0.080 | 0.300 / 0.034 |
| $C_{0.5}$+L2 | 0.403 / 0.079 | 0.309 / 0.034 |

**Score ceiling under each detector.** The share of successful runs whose statistic reaches 100 at some step was:
- 0.120 for L;
- 0.083 for $C_{0.5}$, 0.074 for the periodic gate and 0.070 for the random gate;
- 0.067 for L2;
- 0.051 for $C_{0.5}$+L2;
- 0.042 for $C_8$.

**Gate level selected without the pilot.** Applied to each split on the $S$ runs of its training folds (§6.3), the rule for $\gamma^*$ selected $\gamma = 2$ in all five splits, with open shares from 0.210 to 0.234. $C_2$ detected 0.354 at $\alpha = 0.1$ and 0.208 at $\alpha = 0.05$ (Table \ref{tab:controls}).

**Cost model against measured cache use.** For L with every step queried, the cost model of §5.4 gives 26.5 million cache-miss tokens and 7.21 USD. The provider reported 37.6 million cache-miss tokens and 8.86 USD for the same calls. The model therefore underestimates cost by about 19%, and the per-run costs in Tables \ref{tab:main} and \ref{tab:gamma} should be read as approximate.

**Steps after a correct alarm.** On $F^{+}$ runs we averaged $(T - a)/T$ over runs with a correct alarm ($a \ge \tau$), counting 0 for runs without one.
- If every run alarmed exactly at the onset, this share would be 0.559.
- At $\alpha = 0.1$ it was 0.122 for $C_{0.5}$, 0.103 for L, 0.115 for M1k and 0.104 for M1.
- At $\alpha = 0.05$ it was 0.068, 0.045, 0.070 and 0.069.
