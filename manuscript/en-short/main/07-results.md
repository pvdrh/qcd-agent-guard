## 7 Results

Values are means over five seeds with 95% task-cluster bootstrap intervals in brackets. Each result carries the evidence level of §6.3: pre-specified (the main evaluation run), post hoc but fixed before the analysis was run (families P1 and P2 and the detectors of §5.3–§5.4), or descriptive. Supplementary Section S3 gives the tables omitted here and the source run of every number.

### 7.1 RQ1: the LLM monitor against cheap detectors

Table \ref{tab:main}. Main results, all scaffolds (main evaluation run). Detection, premature and missed rates are shares of $F^{+}$ runs; PFA is measured on $S$ runs. LLM calls and USD (off-peak prices, cost model of §5.5) are means per run up to the first alarm.

| $\alpha$ | Detector | Detection | Premature | Missed | PFA (task-weighted) | PFA (run-level) | LLM calls / $S$ run | LLM calls / $F^{+}$ run | USD / $S$ run |
|---|---|---|---|---|---|---|---|---|---|
| 0.1 | M1 | 0.276 [0.238, 0.312] | 0.066 | 0.658 | 0.072 [0.055, 0.089] | 0.089 | 0 | 0 | 0 |
| 0.1 | M1k | 0.329 [0.293, 0.366] | 0.063 | 0.607 | 0.070 [0.055, 0.086] | 0.095 | 0 | 0 | 0 |
| 0.1 | B0 | 0.245 [0.214, 0.277] | 0.067 | 0.688 | 0.085 [0.067, 0.105] | 0.087 | 0 | 0 | 0 |
| 0.1 | L | 0.327 [0.295, 0.360] | 0.071 | 0.602 | 0.095 [0.076, 0.115] | 0.086 | 29.4 | 42.0 | 0.0019 |
| 0.1 | L2 | 0.375 [0.337, 0.411] | 0.068 | 0.557 | 0.095 [0.075, 0.116] | 0.078 | 29.4 | 40.5 | 0.0019 |
| 0.1 | $C_{0.5}$ | 0.370 [0.335, 0.403] | 0.083 | 0.548 | 0.096 [0.077, 0.115] | 0.100 | 7.7 | 18.6 | 0.0010 |
| 0.05 | M1 | 0.191 [0.158, 0.225] | 0.030 | 0.778 | 0.035 [0.025, 0.046] | 0.043 | 0 | 0 | 0 |
| 0.05 | M1k | 0.220 [0.188, 0.253] | 0.039 | 0.741 | 0.027 [0.019, 0.036] | 0.041 | 0 | 0 | 0 |
| 0.05 | B0 | 0.171 [0.144, 0.198] | 0.030 | 0.799 | 0.047 [0.033, 0.062] | 0.045 | 0 | 0 | 0 |
| 0.05 | L | 0.140 [0.124, 0.156] | 0.025 | 0.835 | 0.037 [0.028, 0.046] | 0.034 | 30.2 | 49.3 | 0.0020 |
| 0.05 | L2 | 0.207 [0.181, 0.233] | 0.029 | 0.763 | 0.039 [0.027, 0.053] | 0.032 | 30.1 | 46.5 | 0.0019 |
| 0.05 | $C_{0.5}$ | 0.212 [0.187, 0.236] | 0.035 | 0.754 | 0.038 [0.027, 0.049] | 0.040 | 8.7 | 25.1 | 0.0011 |

Table \ref{tab:tests}. Paired differences in detection on $F^{+}$ runs: task-level sign-flip permutation test, two-sided, 100,000 sign vectors, Holm adjustment within each family and level of $\alpha$. Pre-specified: main evaluation run, with $\alpha = 0.1$ confirmatory. P1 and P2: post hoc families fixed before they were run (§6.3). Differences are computed before rounding.

| Contrast | Family | $\alpha = 0.1$: $\Delta$ [95% CI] | Holm p | $\alpha = 0.05$: $\Delta$ [95% CI] | Holm p |
|---|---|---|---|---|---|
| L − M1 | pre-specified | 0.052 [0.013, 0.092] | 0.013 | −0.051 [−0.082, −0.021] | 0.0047 |
| $C_{0.5}$ − M1 | pre-specified | 0.094 [0.055, 0.133] | $5.0 \times 10^{-5}$ | 0.021 [−0.013, 0.053] | 0.23 |
| L − B0 | pre-specified | 0.082 [0.042, 0.120] | $2.7 \times 10^{-4}$ | −0.031 [−0.057, −0.006] | 0.039 |
| $C_{0.5}$ − B0 | pre-specified | 0.124 [0.084, 0.164] | $5.0 \times 10^{-5}$ | 0.041 [0.012, 0.070] | 0.025 |
| $C_{0.5}$ − L | pre-specified | 0.042 [0.023, 0.062] | $2.7 \times 10^{-4}$ | 0.072 [0.057, 0.087] | $5.0 \times 10^{-5}$ |
| $C_{0.5}$ − M1k | P1 | 0.040 [0.001, 0.078] | 0.084 | −0.008 [−0.040, 0.022] | 0.62 |
| L − M1k | P1 | −0.002 [−0.040, 0.036] | 0.93 | −0.080 [−0.110, −0.051] | $4.0 \times 10^{-5}$ |
| $C_{0.5}$ − time gate | P1 | 0.067 [0.031, 0.102] | $9.6 \times 10^{-4}$ | 0.042 [0.021, 0.062] | $2.1 \times 10^{-4}$ |
| $C_{0.5}$ − random gate | P1 | 0.027 [0.006, 0.047] | 0.030 | 0.023 [0.010, 0.038] | 0.0024 |
| Lm − L | P2 | 0.054 [0.027, 0.080] | $7.0 \times 10^{-5}$ | 0.062 [0.034, 0.089] | $6.0 \times 10^{-5}$ |
| Lcs − L | P2 | 0.099 [0.068, 0.130] | $2.0 \times 10^{-5}$ | 0.092 [0.065, 0.119] | $2.0 \times 10^{-5}$ |

**Against the pre-specified comparators.** At the primary level $\alpha = 0.1$, the LLM-only monitor L detected 0.327 of the $F^{+}$ runs, against 0.276 for M1 and 0.245 for B0 (Table \ref{tab:main}); both differences were significant after Holm adjustment (Table \ref{tab:tests}). At $\alpha = 0.05$, in the secondary family, the order between L and M1 was reversed: L detected 0.140 and M1 0.191 (L − M1 = −0.051, Holm-adjusted $p = 0.0047$).

**Against a cheap detector with a clock.** M1k, which adds the step index to M1, detected 0.329 at $\alpha = 0.1$ and 0.220 at $\alpha = 0.05$ without any LLM call. In family P1, L − M1k was −0.002 [−0.040, 0.036] at $\alpha = 0.1$, with no detectable difference, and −0.080 [−0.110, −0.051] at $\alpha = 0.05$ (Holm-adjusted $p = 4.0 \times 10^{-5}$). The gated monitor $C_{0.5}$ exceeded M1k by 0.040 [0.001, 0.078] at $\alpha = 0.1$ (unadjusted $p = 0.042$, Holm-adjusted $p = 0.084$), so the pre-specified reading is that an advantage over M1k was not demonstrated (but see the calibration per task family below); at $\alpha = 0.05$ the difference was −0.008.

**Calibration variability.** The intervals above keep the calibrated thresholds fixed. A bootstrap that also resamples the calibration tasks within each fold and recalibrates in every draw, specified before it was run but with unchecked coverage at these levels (Supplementary Section S3.9), gave wider intervals. Under it, L − M1 at $\alpha = 0.1$ ([−0.027, 0.114]) contained 0, and so did the contrasts at $\alpha = 0.05$ with L below a cheap detector: L − M1 ([−0.082, 0.037]), L − B0 ([−0.057, 0.053]) and L − M1k ([−0.113, 0.009]). Hence, by the pre-specified rule, the advantage of L over M1 is sensitive to calibration variability; $C_{0.5}$ − M1 at $\alpha = 0.1$ ([0.030, 0.151]) did not contain 0.

**Different false-alarm levels.** The realised PFA differed between detectors: at $\alpha = 0.1$, 0.072 for M1 and 0.070 for M1k against 0.095–0.096 for L, L2 and $C_{0.5}$. Because thresholds are set per scaffold, false alarms also moved between task families (§7.5): the task-weighted PFA of M1k was 0.167 on Terminal-Bench (TB) tasks and 0.021 on SWE-bench-style (SWE) tasks, against 0.097 and 0.095 for L and 0.156 and 0.066 for $C_{0.5}$. Per-scaffold calibration does not control the PFA within a task family, so the comparison with M1k is partly a comparison between task families.

**Late alarms** (descriptive; this measure was defined after the timing of alarms had been seen). The LLM detectors alarmed within three steps of the onset more often than the cheap detectors: on 0.080 of the $F^{+}$ runs for L and 0.085 for $C_{0.5}$, against 0.014 for M1 and 0.028 for M1k at $\alpha = 0.1$ (Supplementary Table S5). Yet about a quarter of their correct alarms fell in the last three steps, against about an eighth for the cheap detectors (§7.5), while their false alarms on successful runs did so in 0.156–0.228 of cases, against 0.142–0.201 (per-scaffold calibration). The prompt lists "submitting without a working fix" among decisive mistakes and states the number of completed steps, which may invite alarms at the end of a run.

Figure \ref{fig:grid}. Robustness grid at $\alpha = 0.1$ (post hoc, descriptive; §7.1) for five of the seven pairs: difference in detection rate on $F^{+}$ runs, calibrated per scaffold (blue) or per scaffold and task family ("per family", orange), with all alarms or with alarms in the last three steps set aside by the credit-only or the symmetric rule. Dots: point estimates; thick bars: fixed-threshold 95% intervals; thin capped bars: recalibrating-bootstrap 95% intervals. All pairs, $\alpha = 0.05$ and other cutoffs: Supplementary Tables S20–S21. File: `../figures/fig-grid.svg`.

**Robustness grid** (post hoc, descriptive; reading rules fixed before it was run; Figure \ref{fig:grid}). Calibration per scaffold and task family targets a bound on the PFA within each family; it brought the realised PFA of M1k, L, L2 and $C_{0.5}$ closer (0.078–0.083 at $\alpha = 0.1$; M1 0.060, B0 0.092) and lowered that of M1k on TB from 0.167 to 0.070. The credit-only rule does not credit correct alarms in the last three steps but keeps thresholds and false alarms; the symmetric rule truncates every run, including calibration runs, after step $T - 3$ and recalibrates; both exclude the 7.5% of $F^{+}$ runs whose onset lies in the last three steps. No pair led or trailed in all six conditions with both intervals excluding 0. At $\alpha = 0.1$ under per-scaffold calibration, no LLM monitor led M1k with a recalibrated interval excluding 0, and setting aside end-of-run alarms turned the leads of L2 and $C_{0.5}$ into small deficits and put L below M1k (credit-only: −0.047 [−0.081, −0.014]; recalibrated [−0.104, 0.006]). Under per-family calibration, L, L2 and $C_{0.5}$ led M1k by 0.072 [0.039, 0.103], 0.159 [0.122, 0.196] and 0.102 [0.069, 0.134]; with recalibrated intervals L2 and $C_{0.5}$ still did, and under every counting rule only L2. These leads came from TB: on SWE tasks L2 detected 0.031 at a PFA of 0.075, against 0.091 at 0.086 for M1k. There M1k detected about as much as B0 (0.202 against 0.203), whereas per scaffold it exceeded B0 by 0.084. $C_{0.5}$ − M1 was positive in all six conditions, but per scaffold its recalibrated interval contained 0 with the credit-only rule (0.036 [0.004, 0.069]; recalibrated [−0.017, 0.078]) and both intervals did with the symmetric rule. Under per-family calibration $C_{0.5}$ had a higher PFA on TB than M1k (0.098 against 0.070), yet an in-sample oracle matching the PFA exactly within each cell put L, L2 and $C_{0.5}$ above M1k by 0.095, 0.153 and 0.098 at $\beta = 0.1$; per scaffold, the same oracle gave smaller leads at $\beta = 0.1$ (0.033–0.052) and mixed signs at $\beta = 0.05$ (Supplementary Section S3.7). At $\alpha = 0.05$, 7 of the 30 cell–fold combinations had fewer than 19 calibration tasks and an infinite threshold, so 250 $F^{+}$ runs (24.7%) could not be detected under per-family calibration. L was below M1k in all six conditions; only L2 led it with both intervals excluding 0, by 0.054 [0.025, 0.083] under per-family calibration with all alarms, a weak standard at this level because the recalibrating bootstrap shifts the intervals of the LLM detectors upwards (Supplementary Section S3.9).

### 7.2 RQ2: what the gate contributes

Figure \ref{fig:frontier}. Detection rate on $F^{+}$ runs (mean over five seeds) against mean LLM calls per successful run, at $\alpha = 0.1$ (left) and $\alpha = 0.05$ (right): the M1 gate over $\gamma \in \{8, 4, 2, 1, 0.5, 0\}$, the random gate over $q \in \{0.05, \dots, 0.75\}$ (band: 2.5–97.5% of 100 draws, not a confidence interval) and the time gate over $k_0 \in \{40, \dots, 1\}$ plus $k_0 = 34$ (large marker). All three reach L when fully open; the M1 gate has no grid point between $\gamma = 0.5$ and $\gamma = 0$. M1 and M1k use no LLM call; the hollow circle is the M1k gate (post hoc). The vertical axes do not start at zero. Bootstrap intervals for the marked detectors are in Tables \ref{tab:main} and \ref{tab:controls}. File: `../figures/fig-frontier.svg`.

Table \ref{tab:controls}. Control gates and variants, all scaffolds. For the random gate the interval is the 2.5–97.5% range over 100 draws; otherwise it is the 95% bootstrap interval. Calls are at $\alpha = 0.1$.

| Detector | Status | Detection, $\alpha = 0.1$ | Detection, $\alpha = 0.05$ | PFA (task), $\alpha = 0.1$ | LLM calls / $S$ run |
|---|---|---|---|---|---|
| $C_{0.5}$ | pre-specified | 0.370 [0.335, 0.403] | 0.212 [0.187, 0.236] | 0.096 | 7.7 |
| Random gate | post hoc | 0.343 [0.328, 0.360] | 0.188 [0.169, 0.207] | 0.091 | 7.1 |
| Periodic gate | descriptive | 0.344 [0.309, 0.378] | 0.181 [0.159, 0.204] | 0.090 | 7.0 |
| Time gate | post hoc | 0.302 [0.268, 0.337] | 0.170 [0.147, 0.193] | 0.088 | 5.1 |
| $C_{2}$ | descriptive | 0.354 [0.320, 0.388] | 0.208 [0.182, 0.236] | 0.084 | 5.2 |
| M1k gate | post hoc | 0.383 [0.346, 0.418] | 0.237 [0.208, 0.266] | 0.083 | 3.2 |
| $C_{0.5}$+L2 | descriptive | 0.376 [0.340, 0.412] | 0.243 [0.215, 0.271] | 0.100 | 7.7 |
| Lm | post hoc | 0.381 [0.339, 0.421] | 0.202 [0.169, 0.234] | 0.089 | 29.5 |
| Lcs | post hoc | 0.427 [0.385, 0.467] | 0.231 [0.200, 0.264] | 0.089 | 29.5 |

**Gate against no gate.** In the pre-specified family, $C_{0.5}$ exceeded L by 0.042 [0.023, 0.062] at $\alpha = 0.1$ and by 0.072 [0.057, 0.087] at $\alpha = 0.05$, and made 7.7 instead of 29.4 calls per successful run (26%) and 18.6 instead of 42.0 per failed run (44%). It also raised more premature alarms: 0.083 of the $F^{+}$ runs, against 0.071 for L.

**Fewer calls or better choice of steps.** By the pre-specified reading of family P1, the M1 gate was ahead of both control gates: $C_{0.5}$ − random gate was 0.027 (Holm-adjusted $p = 0.030$) and $C_{0.5}$ − time gate 0.067 ($9.6 \times 10^{-4}$) at $\alpha = 0.1$. The random gate, with 7.1 calls per successful run, separates the two effects of the gate. At $\alpha = 0.1$, querying fewer steps accounted for the smaller part of the gain over L (random gate − L = 0.015) and the choice of steps for the larger part (0.027). At $\alpha = 0.05$ the proportions reversed: fewer steps accounted for 0.048 of the 0.072 gain. These shares are differences of point estimates without intervals, and the family is exploratory. Along the random-gate curve, detection at $\alpha = 0.05$ fell as more steps were queried (Figure \ref{fig:frontier}; Supplementary Section S3.10).

**Heterogeneity across scaffolds** (descriptive; Supplementary Table S10). The M1 gate was ahead of the random gate with an interval excluding zero on OpenHands at both levels (0.086 [0.049, 0.123] at $\alpha = 0.1$) and on SWE-agent at $\alpha = 0.05$ (15 runs), but behind it on Terminus2 at both levels (−0.038 [−0.064, −0.012] at $\alpha = 0.1$) and on mini-SWE-agent at $\alpha = 0.05$; under the recalibrating bootstrap the pooled interval contained 0 at both levels. The time gate is a weaker control: on mini-SWE-agent its single $k_0 = 34$ is in effect a length rule (Supplementary Section S3.10). On Terminus2 the M1 gate opened more steps than the time gate yet detected less, −0.074 [−0.130, −0.018] at $\alpha = 0.1$, where the time gate also had the higher PFA, and −0.043 [−0.068, −0.018] at $\alpha = 0.05$ at nearly equal PFA, so late steps carried more information there than the steps chosen by M1.

**Variants chosen after the main results** (Table \ref{tab:controls}; post hoc or descriptive). The M1k gate, with 3.2 calls per successful run, and the M1 gate with the two-step rule ($C_{0.5}$+L2) detected more than $C_{0.5}$ at both levels; they need confirmation on new data.

**Cost.** Under the cost model, $C_{0.5}$ cost 0.0010 USD per successful run and L 0.0019 USD, a difference of about 0.0009 USD; the model underestimated the measured cost of L by about 19% (§5.5).

### 7.3 RQ3a: the resolution of the score scale

The mean LLM score was 9.13 on $S$ runs, 11.90 on $F^{+}$ runs before the onset and 51.30 from the onset on, but the scale saturates. Some step scored 100 on 0.120 of the $S$ runs, on 0.602 of the $F^{+}$ runs, and before the onset on 0.105 of the $F^{+}$ runs. Because 0.120 exceeds both levels of $\alpha$, the calibrated threshold of L sat at the ceiling in 84 of 100 threshold cells (one per seed, split and scaffold) at $\alpha = 0.1$ and in 85 at $\alpha = 0.05$, where the other 15 cells had $h = +\infty$. With $h = 100$, a run alarms only if some step scores 100 and its tie-breaking variable exceeds $u_h$, so the monitor ignores a random subset of its own maximal verdicts. Compared with L, the statistics that lowered the share of successful runs reaching 100 also had fewer ceiling cells at $\alpha = 0.1$: 51 for $C_{0.5}$, 50 for L2 and 39 for $C_8$.

In family P2, breaking ties by the running mean (Lm) raised detection over L by 0.054 at $\alpha = 0.1$ and 0.062 at $\alpha = 0.05$, and a CUSUM over the scores (Lcs) by 0.099 and 0.092 (all Holm-adjusted $p \le 7.0 \times 10^{-5}$; Table \ref{tab:tests}). By the pre-specified reading, this is consistent with a resolution limit of the max-of-score statistic. It does not prove one, because Lm and Lcs also add ranking information from the history of the run. Lcs had the highest detection at $\alpha = 0.1$ (0.427), but it was designed after the main results and evaluated on opened test folds, so we do not propose it as a detector.

### 7.4 RQ3b: stability of the scorer

Table \ref{tab:retest}. Second scoring session on 25% of the runs (561 runs; §6.4): agreement on the 23,463 steps scored in both sessions.

| Quantity | Value |
|---|---|
| Steps with identical scores (run-cluster CI) | 0.845 [0.827, 0.863] |
| Same, on steps scored above 0 in either session (8,717 steps) | 0.583 [0.544, 0.623] |
| Spearman correlation; share with $\lvert\Delta p\rvert \le 5$ | 0.892; 0.867 |
| Score higher / lower in the second session | 0.0772 / 0.0778 |
| $S$ runs reaching 100 (306 runs): first / second session | 0.105 / 0.147 |
| $S$ runs reaching 100 in one session only: first / second | 2 / 15 (exact McNemar $p = 0.0023$, post hoc) |

Table \ref{tab:retest-outcome}. Outcomes of the 561 rescored runs under the thresholds of the main run: share of runs whose outcome changed, and detection and run-level PFA in the first and second session (mean over five seeds).

| Detector | $\alpha$ | Outcome changed: $S$ | Outcome changed: $F^{+}$ | Detection, first / second | PFA (run-level), first / second |
|---|---|---|---|---|---|
| L | 0.1 | 0.030 | 0.065 | 0.309 / 0.315 | 0.070 / 0.084 |
| L | 0.05 | 0.012 | 0.028 | 0.140 / 0.145 | 0.024 / 0.032 |
| L2 | 0.1 | 0.033 | 0.050 | 0.372 / 0.370 | 0.072 / 0.073 |
| L2 | 0.05 | 0.007 | 0.035 | 0.209 / 0.205 | 0.027 / 0.027 |
| $C_{0.5}$ | 0.1 | 0.016 | 0.074 | 0.366 / 0.363 | 0.088 / 0.086 |
| $C_{0.5}$ | 0.05 | 0.005 | 0.042 | 0.221 / 0.217 | 0.027 / 0.027 |

The same prefix did not reliably receive the same score (Tables \ref{tab:retest} and \ref{tab:retest-outcome}). The two sessions agreed exactly on 0.845 of the steps, but most of this agreement came from steps that scored 0 in both sessions; on steps that scored above 0 in either session, agreement was 0.583. At the step level, changes were nearly symmetric. At the run level they were not: 15 successful runs reached a score of 100 only in the second session, against 2 only in the first. Noise within one session would make both directions equally likely, so the asymmetry is consistent with a difference between the sessions, whose cause the data cannot identify. The first session did not record the provider's `system_fingerprint` (Supplementary Section S3.14). Repeatability within one session was not measured, and the inference of a shift rests on 17 discordant runs and a post hoc test.

Under the thresholds of the main run, detection on the rescored runs changed by at most 0.006, and 0.5–3.3% of the successful runs and 2.8–7.4% of the failed runs changed outcome. The run-level PFA of L rose from 0.070 to 0.084 at $\alpha = 0.1$ and from 0.024 to 0.032 at $\alpha = 0.05$, still below $\alpha$; that of $C_{0.5}$ did not rise (0.088 to 0.086). For L, 6.5% of the failed runs changed outcome at $\alpha = 0.1$, more than several differences in §7.1–§7.2, and no interval in this paper includes this variability. Because the main evaluation calibrated and tested on one scoring pass, whose timing was not logged, a shift between sessions threatens the transfer of a calibration to deployment.

### 7.5 RQ4: where the monitors succeed and fail

These analyses are descriptive and use the thresholds of the main run.

**Task family.** On SWE tasks, each of M1, M1k, L and $C_{0.5}$ detected at most 0.10 of the failed runs at $\alpha = 0.1$, close to its false-alarm rate on successful runs: L detected 0.096 at a task-weighted PFA of 0.095, $C_{0.5}$ 0.100 at 0.066, and M1k 0.056 at 0.021 (Supplementary Table S12). All SWE runs used one backbone (GPT-5), so this holds for GPT-5 runs only. Since TB contributes 91% of the $F^{+}$ runs and 83% of the steps, the comparisons of §7.1–§7.2 are mostly comparisons on TB.

**Successful runs with repaired mistakes.** 411 of the 1,214 successful runs (33.9%) contain a step labelled `incorrect`. At $\alpha = 0.1$, the run-level PFA on these runs was 0.175 for $C_{0.5}$ and 0.136 for L, against 0.063 and 0.060 on the other successful runs; for M1 it was 0.130 against 0.067. These runs are longer, and even B0 alarmed more often on them. After stratifying by scaffold and quartile of run length, the difference remained for L (0.073 [0.038, 0.109]) and $C_{0.5}$ (0.108 [0.069, 0.149]), with intervals excluding zero at both levels, but shrank for M1 and M1k (0.028 [−0.017, 0.071] and 0.032 [−0.011, 0.076]); B0 kept 0.040 [0.003, 0.076], so the quartiles do not remove all of the length effect.

**Timing of correct alarms.** At $\alpha = 0.1$, the share of correct alarms in the last three steps of a run was 0.269 for L, 0.277 for L2 and 0.244 for $C_{0.5}$, against 0.118 for M1, 0.129 for M1k and 0.115 for B0.

**A qualitative sample.** A single coder read 30 runs of $C_{0.5}$ at $\alpha = 0.1$ and seed 0: 10 false alarms, 10 detections and 10 misses (Supplementary Section S3.15). Eight of the false alarms fell on runs with a mistake that the agent later repaired, and seven of the detections followed a mistake visible in the middle of the run. Six of the misses scored 0 at every step, mostly because the error was not visible in the text of the trajectory, and two scored 100 at an open step but lost the tie-break at the ceiling threshold. [Draft note: the authors must check the codes of the 30 runs before submission.]
