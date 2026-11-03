## S3 Additional results

Sources: the main evaluation run `cascade-eval/20261103-013308_seed0` (S3.1–S3.6 and S3.8, unless stated otherwise), the post hoc runs `cascade-post/20261103-162445_seed0`, `cascade-supp/20261103-185251_seed0` and `cascade-extra/20261103-195545_seed0`, and the rescoring run `cascade-retest/20261103-185306_seed0`. Differences are computed before rounding.

### S3.1 False-alarm probability per scaffold

The pooled task-weighted PFA on $S$ runs was at most $\alpha$ for every detector and both levels. The run-level PFA of $C_{0.5}$ at $\alpha = 0.1$ was 0.1005 [0.082, 0.120]; it weights tasks by their number of $S$ runs, so the guarantee does not bound it directly. Under the guarantee, the expected PFA of a cell is $1 - q/(n+1)$; averaged over the cells of a scaffold it was 0.093 (OpenHands), 0.069 (SWE-agent), 0.081 (Terminus2) and 0.089 (mini-SWE-agent) at $\alpha = 0.1$, and 0.044, 0.017, 0.038 and 0.040 at $\alpha = 0.05$ (post hoc run).

Per scaffold, these cells exceeded $\alpha = 0.1$ in point estimate (post hoc run, all detectors):
- OpenHands: M1k 0.102 [0.077, 0.129], $C_{0.5}$ 0.112 [0.085, 0.141], $C_1$ 0.106, $C_{0.5}$+L2 0.108, M1k gate 0.108;
- SWE-agent: $C_{0.5}$+L2 0.117 [0.062, 0.181];
- Terminus2: B0 0.118 [0.070, 0.169], L2 0.108, random gate (single draw) 0.101, periodic gate 0.105, $C_{0.5}$+L2 0.103, time gate 0.114 [0.075, 0.158], Lcs 0.103;
- mini-SWE-agent: L 0.120 [0.084, 0.158], L2 0.108, $C_{0.5}$ 0.102, $C_1$ 0.110, $C_2$ 0.101, random gate (single draw) 0.100, $C_{0.5}$+L2 0.101, Lm 0.108.

At $\alpha = 0.05$: $C_1$ on SWE-agent 0.053 and on mini-SWE-agent 0.054; $C_{0.5}$+L2 on SWE-agent 0.070 [0.028, 0.121]; M1 on Terminus2 0.056 [0.024, 0.093]; M1k on Terminus2 0.054 [0.023, 0.092]; B0 on mini-SWE-agent 0.067 [0.038, 0.098]. Every interval covered $\alpha$, except that the expected value 0.017 of SWE-agent at $\alpha = 0.05$ lies outside the interval of $C_{0.5}$+L2 there.

### S3.2 Gate level

**Table S4.** Gate level $\gamma$ of the M1 gate, all scaffolds (descriptive). Calls are at $\alpha = 0.1$.

| $\gamma$ | Detection, $\alpha = 0.1$ | PFA (task-weighted), $\alpha = 0.1$ | Detection, $\alpha = 0.05$ | LLM calls / $S$ run | LLM calls / $F^{+}$ run | USD / $S$ run |
|---|---|---|---|---|---|---|
| 0 (L) | 0.327 | 0.095 | 0.140 | 29.4 | 42.0 | 0.0019 |
| 0.5 | 0.370 | 0.096 | 0.212 | 7.7 | 18.6 | 0.0010 |
| 1 | 0.368 | 0.095 | 0.222 | 6.6 | 17.1 | 0.0009 |
| 2 | 0.354 | 0.084 | 0.208 | 5.2 | 14.7 | 0.0007 |
| 4 | 0.340 | 0.075 | 0.208 | 3.6 | 11.8 | 0.0005 |
| 8 | 0.334 | 0.059 | 0.222 | 1.7 | 7.2 | 0.0003 |

### S3.3 Delay

**Table S5.** Detection within $d$ steps of the onset and delay $a - \tau$ on detected runs, all scaffolds, $\alpha = 0.1$. Delays are computed only on the runs each detector detects, so they are not paired.

| Detector | Within 3 steps | Within 10 steps | Delay median | Delay mean | Delay IQR |
|---|---|---|---|---|---|
| M1 | 0.014 | 0.088 | 15.0 | 23.6 | 17.4 |
| M1k | 0.028 | 0.113 | 16.4 | 26.4 | 23.4 |
| B0 | 0.017 | 0.035 | 29.5 | 35.2 | 24.5 |
| L | 0.080 | 0.157 | 11.6 | 17.6 | 18.2 |
| L2 | 0.083 | 0.174 | 11.5 | 19.6 | 19.6 |
| $C_{0.5}$ | 0.085 | 0.190 | 10.2 | 16.3 | 16.2 |

### S3.4 Scaffolds

**Table S6.** Detection / task-weighted PFA per scaffold (number of $F^{+}$ runs in parentheses).

| Scaffold | $\alpha$ | M1 | M1k | B0 | L | L2 | $C_{0.5}$ |
|---|---|---|---|---|---|---|---|
| OpenHands (373) | 0.1 | 0.334 / 0.093 | 0.412 / 0.102 | 0.335 / 0.090 | 0.408 / 0.093 | 0.480 / 0.095 | 0.508 / 0.112 |
| SWE-agent (15) | 0.1 | 0.067 / 0.066 | 0.200 / 0.038 | 0.133 / 0.074 | 0.120 / 0.064 | 0.120 / 0.038 | 0.227 / 0.087 |
| Terminus2 (286) | 0.1 | 0.215 / 0.071 | 0.238 / 0.082 | 0.224 / 0.118 | 0.251 / 0.095 | 0.302 / 0.108 | 0.255 / 0.096 |
| mini-SWE-agent (338) | 0.1 | 0.272 / 0.084 | 0.321 / 0.083 | 0.169 / 0.081 | 0.312 / 0.120 | 0.331 / 0.108 | 0.320 / 0.102 |
| OpenHands | 0.05 | 0.270 / 0.041 | 0.303 / 0.036 | 0.241 / 0.042 | 0.194 / 0.038 | 0.319 / 0.043 | 0.374 / 0.042 |
| SWE-agent | 0.05 | 0.067 / 0.038 | 0.053 / 0.000 | 0.200 / 0.021 | 0.067 / 0.021 | 0.080 / 0.011 | 0.267 / 0.038 |
| Terminus2 | 0.05 | 0.165 / 0.056 | 0.174 / 0.054 | 0.140 / 0.045 | 0.097 / 0.034 | 0.155 / 0.036 | 0.100 / 0.037 |
| mini-SWE-agent | 0.05 | 0.131 / 0.044 | 0.175 / 0.038 | 0.119 / 0.067 | 0.120 / 0.048 | 0.134 / 0.042 | 0.124 / 0.042 |

Across all detectors evaluated, including the post hoc ones, the smallest missed rate was 0.513 (Lcs at $\alpha = 0.1$, post hoc run), so every monitor missed more than half of the $F^{+}$ runs. SWE-agent has only 15 $F^{+}$ runs, so its rates move in steps of 1/15, and at $\alpha = 0.05$ its calibration sets are too small for a finite threshold in 15 of the 25 seed–split pairs.

### S3.5 LLM score profile

**Table S7.** LLM score profile (L) and threshold cells at the score ceiling (100 cells per detector and $\alpha$).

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

### S3.6 Scoring facts

The API returned 92,825 responses for 92,886 steps: one prompt in each of 4 runs was refused by the content filter, and the 57 later steps of those runs were not sent (Section S2.4). Another 352 responses (0.38% of steps) contained no parseable integer. The median latency per call was 0.793 s (90th percentile 1.166 s); the recorded latency includes waiting time before retries, and the client ran with its default concurrency of 200, which was not recorded per run. Excluding the 4 runs with refused steps changed the detection rate of every detector in Table 3 of the main text by at most 0.0006; this check removes only 3 of the 1,012 $F^{+}$ runs, so it can reveal little.

### S3.7 Matched false-alarm level

To compare detectors at the same realised PFA, an oracle threshold was set on the $S$ runs of the test fold itself in each scaffold, seed and split. Mixing the two adjacent thresholds at random makes the task-weighted PFA of every cell exactly $\beta$. The oracle is in-sample, not deployable, and has no confidence intervals. Pooled over scaffolds, the PFA is not exactly $\beta$, because cells weight tasks per scaffold and the pooled figure weights the 502 distinct tasks; it was higher for the LLM detectors. The second part of Table S8 therefore interpolates the detection of each cheap detector linearly along its oracle curve ($\beta = 0.01, \dots, 0.20$) to the pooled PFA of the LLM detector.

**Table S8.** Oracle thresholds that match the PFA within each cell (post hoc run; descriptive), and interpolation to the pooled PFA (supplementary run).

| Detector | $\beta = 0.1$: detection / pooled PFA | $\beta = 0.05$: detection / pooled PFA |
|---|---|---|
| M1 | 0.340 / 0.082 | 0.249 / 0.039 |
| M1k | 0.389 / 0.082 | 0.280 / 0.039 |
| B0 | 0.279 / 0.090 | 0.210 / 0.048 |
| L | 0.422 / 0.095 | 0.244 / 0.047 |
| L2 | 0.441 / 0.096 | 0.335 / 0.047 |
| $C_{0.5}$ | 0.428 / 0.089 | 0.316 / 0.044 |
| Time gate | 0.330 / 0.094 | 0.276 / 0.050 |
| Lm | 0.461 / 0.093 | 0.339 / 0.044 |
| Lcs | 0.467 / 0.099 | 0.381 / 0.049 |

| Pair | $\beta$ | Pooled PFA of the LLM detector | LLM detector | Cheap detector (interpolated) | Difference |
|---|---|---|---|---|---|
| L − M1 | 0.05 | 0.047 | 0.244 | 0.269 | −0.025 |
| L − M1k | 0.05 | 0.047 | 0.244 | 0.309 | −0.065 |
| $C_{0.5}$ − M1 | 0.05 | 0.044 | 0.316 | 0.261 | 0.055 |
| $C_{0.5}$ − M1k | 0.05 | 0.044 | 0.316 | 0.298 | 0.018 |
| L − M1 | 0.1 | 0.095 | 0.422 | 0.358 | 0.064 |
| L − M1k | 0.1 | 0.095 | 0.422 | 0.407 | 0.015 |
| $C_{0.5}$ − M1 | 0.1 | 0.089 | 0.428 | 0.350 | 0.078 |
| $C_{0.5}$ − M1k | 0.1 | 0.089 | 0.428 | 0.398 | 0.030 |

The oracle still breaks ties by $U$, so it does not remove the ceiling effect of §7.3.

### S3.8 Steps after a correct alarm

On $F^{+}$ runs we averaged $(T - a)/T$ over runs with a correct alarm ($a \ge \tau$), counting 0 for runs without one. If every run alarmed exactly at the onset, this share would be 0.559. At $\alpha = 0.1$ it was 0.122 for $C_{0.5}$, 0.103 for L, 0.115 for M1k and 0.104 for M1; at $\alpha = 0.05$ it was 0.068, 0.045, 0.070 and 0.069.

### S3.9 Recalibrating bootstrap

The standard intervals keep the calibrated thresholds fixed. The recalibrating bootstrap (Section S2.5) resamples the calibration tasks within each fold, recomputes every threshold and re-evaluates every detector in each of 2,000 draws. Its coverage at these levels of $\alpha$ is not established. With about $\alpha(n+1)$ calibration pairs above the threshold, between about 1 and 8 here, the threshold is an extreme order statistic. Resampling with replacement repeats pairs, which plausibly lowers the upper order statistics and shifts the detection intervals upwards. At $\alpha = 0.05$ the centre of the detection interval lay above the point estimate by 0.036–0.049 for L, L2, $C_{0.5}$, Lm and Lcs (0.026 for the time gate, 0.033 for the random gate), but only by 0.011–0.014 for M1, M1k and B0. Some point estimates lie outside their intervals, for example the task-weighted PFA of L at $\alpha = 0.05$ (0.0365 against [0.0376, 0.0682]) and of the random gate (0.0410 against [0.0413, 0.0631]); detection estimates lie close to the lower end, for example L at $\alpha = 0.05$ (0.140 against [0.134, 0.233]). We report these intervals because the plan specified them, as a rough indication of calibration variability, not as calibrated intervals.

**Table S9.** Recalibrating bootstrap (post hoc run): point estimates and 95% percentile intervals over 2,000 draws.

| Quantity | $\alpha = 0.1$: estimate | recalibrated CI | $\alpha = 0.05$: estimate | recalibrated CI |
|---|---|---|---|---|
| Detection, M1 | 0.276 | [0.242, 0.341] | 0.191 | [0.156, 0.253] |
| Detection, M1k | 0.329 | [0.287, 0.386] | 0.220 | [0.181, 0.288] |
| Detection, B0 | 0.245 | [0.213, 0.291] | 0.171 | [0.143, 0.221] |
| Detection, L | 0.327 | [0.271, 0.397] | 0.140 | [0.134, 0.233] |
| Detection, L2 | 0.375 | [0.319, 0.435] | 0.207 | [0.183, 0.304] |
| Detection, $C_{0.5}$ | 0.370 | [0.323, 0.440] | 0.212 | [0.194, 0.305] |
| Detection, time gate | 0.302 | [0.253, 0.343] | 0.170 | [0.147, 0.245] |
| Detection, Lm | 0.381 | [0.323, 0.450] | 0.202 | [0.187, 0.313] |
| Detection, Lcs | 0.427 | [0.347, 0.478] | 0.231 | [0.203, 0.342] |
| Detection, random gate | 0.343 | [0.304, 0.395] | 0.188 | [0.176, 0.266] |
| L − M1 | 0.052 | [−0.027, 0.114] | −0.051 | [−0.082, 0.037] |
| $C_{0.5}$ − M1 | 0.094 | [0.030, 0.151] | 0.021 | [−0.016, 0.109] |
| L − B0 | 0.082 | [0.016, 0.154] | −0.031 | [−0.057, 0.053] |
| $C_{0.5}$ − B0 | 0.124 | [0.066, 0.192] | 0.041 | [0.007, 0.127] |
| $C_{0.5}$ − L | 0.042 | [0.005, 0.085] | 0.072 | [0.034, 0.110] |
| $C_{0.5}$ − M1k | 0.040 | [−0.017, 0.105] | −0.008 | [−0.045, 0.080] |
| L − M1k | −0.002 | [−0.069, 0.068] | −0.080 | [−0.113, 0.009] |
| $C_{0.5}$ − time gate | 0.067 | [0.024, 0.141] | 0.042 | [−0.006, 0.113] |
| $C_{0.5}$ − random gate | 0.027 | [−0.005, 0.068] | 0.023 | [−0.011, 0.071] |
| Lm − L | 0.054 | [0.005, 0.097] | 0.062 | [0.020, 0.120] |
| Lcs − L | 0.099 | [0.017, 0.134] | 0.092 | [0.032, 0.156] |

### S3.10 Gates by scaffold

**Table S10.** Differences in detection by scaffold (post hoc run; descriptive, 95% task-cluster intervals with fixed thresholds), and the opening of the two gates on $S$ runs (supplementary run).

| Scaffold | $\alpha$ | $C_{0.5}$ − M1k | $C_{0.5}$ − random gate | $C_{0.5}$ − time gate |
|---|---|---|---|---|
| OpenHands | 0.1 | 0.096 [0.039, 0.155] | 0.086 [0.049, 0.123] | 0.114 [0.060, 0.168] |
| OpenHands | 0.05 | 0.071 [0.020, 0.122] | 0.100 [0.069, 0.130] | 0.124 [0.086, 0.161] |
| SWE-agent | 0.1 | 0.027 [−0.147, 0.213] | 0.061 [−0.067, 0.205] | −0.093 [−0.347, 0.160] |
| SWE-agent | 0.05 | 0.213 [0.053, 0.400] | 0.169 [0.014, 0.347] | 0.067 [−0.133, 0.280] |
| Terminus2 | 0.1 | 0.016 [−0.045, 0.077] | −0.038 [−0.064, −0.012] | −0.074 [−0.130, −0.018] |
| Terminus2 | 0.05 | −0.074 [−0.130, −0.019] | −0.035 [−0.047, −0.024] | −0.043 [−0.068, −0.018] |
| mini-SWE-agent | 0.1 | −0.001 [−0.064, 0.065] | 0.014 [−0.019, 0.048] | 0.142 [0.080, 0.202] |
| mini-SWE-agent | 0.05 | −0.050 [−0.096, −0.005] | −0.018 [−0.034, −0.002] | 0.021 [−0.010, 0.052] |

| Scaffold | Open steps of $S$ runs: M1 gate / time gate | $k_0$ by the pilot rule per scaffold | Cells with $h = -1$ (time gate), $\alpha = 0.1$ / 0.05 | Time-gate alarms at step 34, $\alpha = 0.1$ / 0.05 |
|---|---|---|---|---|
| OpenHands | 0.229 / 0.162 | 25 | 0 / 0 | 0.250 / 0.229 |
| SWE-agent | 0.177 / 0.186 | 29 | 0 / 0 | 0.158 / 0.000 |
| Terminus2 | 0.410 / 0.349 | 72 | 0 / 0 | 0.301 / 0.255 |
| mini-SWE-agent | 0.370 / 0.045 | 13 | 9 / 3 | 0.860 / 0.759 |

The median length of successful mini-SWE-agent runs is 16 steps, and only 8.7% of them reach step 34. The $k_0$ per scaffold is descriptive; the time gate was evaluated only with the shared $k_0 = 34$. Along the random-gate curve, detection at $\alpha = 0.05$ fell from 0.201 at $q = 0.1$ (3.0 calls per successful run) to 0.148 at $q = 0.75$ (22.6 calls), and at $\alpha = 0.1$ it lay between 0.288 and 0.349; over the 100 draws at $q = 0.24$, the 2.5–97.5% range of detection was [0.328, 0.360] at $\alpha = 0.1$ and [0.169, 0.207] at $\alpha = 0.05$.

### S3.11 Late alarms

**Table S11.** Detection counting all correct alarms (main evaluation run) and only correct alarms before the last three steps of the run (supplementary run `cascade-extra/20261103-195545_seed0`), and the share of correct alarms that fall in the last three steps (post hoc run).

| Detector | $\alpha = 0.1$: all correct alarms | before the last three steps | $\alpha = 0.05$: all correct alarms | before the last three steps | Correct alarms in the last three steps, $\alpha = 0.1$ |
|---|---|---|---|---|---|
| M1 | 0.276 [0.238, 0.312] | 0.243 [0.208, 0.278] | 0.191 [0.158, 0.225] | 0.173 [0.141, 0.205] | 0.118 [0.087, 0.152] |
| M1k | 0.329 [0.293, 0.366] | 0.287 [0.251, 0.323] | 0.220 [0.188, 0.253] | 0.190 [0.158, 0.222] | 0.129 [0.099, 0.161] |
| B0 | 0.245 [0.214, 0.277] | 0.217 [0.187, 0.248] | 0.171 [0.144, 0.198] | 0.150 [0.124, 0.175] | 0.115 [0.083, 0.151] |
| L | 0.327 [0.295, 0.360] | 0.240 [0.210, 0.269] | 0.140 [0.124, 0.156] | 0.104 [0.090, 0.119] | 0.269 [0.218, 0.321] |
| L2 | 0.375 [0.337, 0.411] | 0.271 [0.238, 0.304] | 0.207 [0.181, 0.233] | 0.152 [0.129, 0.176] | 0.277 [0.226, 0.329] |
| $C_{0.5}$ | 0.370 [0.335, 0.403] | 0.279 [0.249, 0.310] | 0.212 [0.187, 0.236] | 0.158 [0.136, 0.182] | 0.244 [0.200, 0.289] |

Differences in detection before the last three steps (95% task-cluster intervals; no test): L − M1 −0.004 [−0.036, 0.030] at $\alpha = 0.1$ and −0.068 [−0.096, −0.041] at $\alpha = 0.05$; $C_{0.5}$ − M1 0.036 [0.004, 0.069] and −0.014 [−0.043, 0.014]; L − M1k −0.047 [−0.081, −0.014] and −0.086 [−0.112, −0.060]; $C_{0.5}$ − M1k −0.008 [−0.041, 0.026] and −0.032 [−0.058, −0.006]. In 7.5% of the $F^{+}$ runs the onset lies within the last three steps, so these runs can only be detected there.

### S3.12 Task family and backbone

**Table S12.** Detection and task-weighted PFA by task family (post hoc run; thresholds of the main run; descriptive). All SWE runs use GPT-5.

| Detector | SWE: detection | SWE: PFA (task) | TB: detection | TB: PFA (task) |
|---|---|---|---|---|
| M1 ($\alpha$ = 0.1) | 0.033 [0.000, 0.074] | 0.023 [0.011, 0.038] | 0.299 [0.260, 0.341] | 0.169 [0.131, 0.209] |
| M1k ($\alpha$ = 0.1) | 0.056 [0.012, 0.104] | 0.021 [0.010, 0.034] | 0.356 [0.316, 0.396] | 0.167 [0.132, 0.203] |
| L ($\alpha$ = 0.1) | 0.096 [0.047, 0.151] | 0.095 [0.070, 0.121] | 0.350 [0.316, 0.383] | 0.097 [0.070, 0.127] |
| $C_{0.5}$ ($\alpha$ = 0.1) | 0.100 [0.052, 0.155] | 0.066 [0.046, 0.088] | 0.396 [0.360, 0.431] | 0.156 [0.120, 0.193] |
| M1 ($\alpha$ = 0.05) | 0.020 [0.000, 0.050] | 0.017 [0.006, 0.029] | 0.208 [0.172, 0.246] | 0.071 [0.049, 0.095] |
| M1k ($\alpha$ = 0.05) | 0.018 [0.000, 0.041] | 0.003 [0.000, 0.007] | 0.240 [0.204, 0.277] | 0.074 [0.052, 0.100] |
| L ($\alpha$ = 0.05) | 0.036 [0.011, 0.069] | 0.035 [0.024, 0.046] | 0.150 [0.133, 0.167] | 0.041 [0.027, 0.057] |
| $C_{0.5}$ ($\alpha$ = 0.05) | 0.060 [0.022, 0.105] | 0.026 [0.015, 0.039] | 0.226 [0.201, 0.252] | 0.061 [0.041, 0.083] |

**Table S13.** By backbone, TB runs only, $\alpha = 0.1$ (supplementary run; descriptive). DeepSeek-Chat has only 4 $S$ runs.

| Backbone (TB runs) | $S$ / $F^{+}$ runs | L: detection | L: PFA (task) | M1k: detection | M1k: PFA (task) |
|---|---|---|---|---|---|
| Claude Sonnet 4 (thinking) | 174 / 187 | 0.340 [0.283, 0.395] | 0.094 [0.050, 0.144] | 0.296 [0.231, 0.362] | 0.162 [0.107, 0.222] |
| DeepSeek-V3.2 | 192 / 169 | 0.335 [0.279, 0.389] | 0.048 [0.023, 0.076] | 0.360 [0.300, 0.421] | 0.180 [0.127, 0.236] |
| DeepSeek-Chat | 4 / 29 | 0.441 [0.317, 0.572] | 0.000 | 0.379 [0.214, 0.552] | 0.050 [0.000, 0.150] |
| Kimi K2 | 148 / 259 | 0.378 [0.329, 0.429] | 0.080 [0.042, 0.125] | 0.394 [0.334, 0.455] | 0.184 [0.119, 0.256] |
| GPT-5 | 118 / 74 | 0.238 [0.162, 0.318] | 0.113 [0.064, 0.169] | 0.227 [0.136, 0.325] | 0.043 [0.016, 0.077] |
| Qwen3-Coder-480B | 119 / 204 | 0.364 [0.308, 0.419] | 0.102 [0.055, 0.155] | 0.404 [0.337, 0.471] | 0.142 [0.080, 0.211] |

### S3.13 Successful runs with a labelled mistake

**Table S14.** Run-level PFA on $S$ runs with and without a step labelled `incorrect` (post hoc run), and the difference stratified by scaffold × quartile of run length within the scaffold, weighted by the number of runs with a labelled mistake per stratum (supplementary run; 95% task-cluster intervals).

| Detector | $\alpha$ | Run-level PFA: with / without `incorrect` | Difference | Stratified difference [95% CI] |
|---|---|---|---|---|
| M1 | 0.1 | 0.130 / 0.067 | 0.062 | 0.028 [−0.017, 0.071] |
| M1 | 0.05 | 0.062 / 0.034 | 0.028 | −0.005 [−0.043, 0.031] |
| M1k | 0.1 | 0.138 / 0.072 | 0.066 | 0.032 [−0.011, 0.076] |
| M1k | 0.05 | 0.058 / 0.033 | 0.025 | −0.001 [−0.034, 0.032] |
| B0 | 0.1 | 0.129 / 0.066 | 0.063 | 0.040 [0.003, 0.076] |
| B0 | 0.05 | 0.079 / 0.027 | 0.052 | 0.034 [0.000, 0.067] |
| L | 0.1 | 0.136 / 0.060 | 0.076 | 0.073 [0.038, 0.109] |
| L | 0.05 | 0.052 / 0.025 | 0.027 | 0.024 [0.008, 0.041] |
| $C_{0.5}$ | 0.1 | 0.175 / 0.063 | 0.112 | 0.108 [0.069, 0.149] |
| $C_{0.5}$ | 0.05 | 0.070 / 0.024 | 0.046 | 0.042 [0.021, 0.065] |

The median length of $S$ runs with and without a labelled mistake was 32 and 29 steps on OpenHands, 28 and 33 on SWE-agent, 38 and 26 on Terminus2, and 17 and 15 on mini-SWE-agent.

### S3.14 Rescoring

**Table S15.** Second scoring session (rescoring run; agreement on the 23,463 steps scored in both sessions, 561 runs) and outcomes under the thresholds of the main run (mean over five seeds). Agreement on steps scored above 0 in either session comes from the supplementary run.

| Quantity | Value |
|---|---|
| Steps with identical scores (run-cluster 95% CI) | 0.845 [0.827, 0.863] |
| Same, on steps scored above 0 in either session (8,717 steps, 407 runs) | 0.583 [0.544, 0.623] |
| Share with $\lvert\Delta p\rvert \le 5$; Spearman correlation; mean $\lvert\Delta p\rvert$ | 0.867; 0.892; 4.85 |
| Cohen's $\kappa$ of the indicator $p = 100$; share of steps with $p = 100$ (first / second) | 0.827; 0.153 / 0.155 |
| Share of steps with $p = 0$ (first / second); distinct score values (first / second) | 0.659 / 0.660; 44 / 46 |
| Score higher / lower in the second session | 0.0772 / 0.0778 |
| $S$ runs reaching 100 (306 runs): first / second session | 0.105 / 0.147 |
| $S$ runs reaching 100 in one session only: first / second | 2 / 15 (exact McNemar $p = 0.0023$, post hoc) |

| Detector | $\alpha$ | Outcome changed: all | $S$ | $F^{+}$ | Detection, first / second | PFA (run-level), first / second |
|---|---|---|---|---|---|---|
| L | 0.1 | 0.046 | 0.030 | 0.065 | 0.309 / 0.315 | 0.070 / 0.084 |
| L | 0.05 | 0.019 | 0.012 | 0.028 | 0.140 / 0.145 | 0.024 / 0.032 |
| L2 | 0.1 | 0.041 | 0.033 | 0.050 | 0.372 / 0.370 | 0.072 / 0.073 |
| L2 | 0.05 | 0.019 | 0.007 | 0.035 | 0.209 / 0.205 | 0.027 / 0.027 |
| $C_{0.5}$ | 0.1 | 0.042 | 0.016 | 0.074 | 0.366 / 0.363 | 0.088 / 0.086 |
| $C_{0.5}$ | 0.05 | 0.022 | 0.005 | 0.042 | 0.221 / 0.217 | 0.027 / 0.027 |

The second session returned model `deepseek-flash` with a single `system_fingerprint`; the first session did not record it, so the snapshots cannot be compared.

### S3.15 Qualitative sample

A single coder read 30 runs of $C_{0.5}$ at $\alpha = 0.1$ and seed 0, drawn at random: 10 false alarms, 10 detections and 10 misses, with the two steps before the alarm (or before $\tau$ for misses). Eight of the 10 false alarms fell on runs with a mistake that the agent later repaired: four where the repaired step is labelled `incorrect`, and four by the coder's judgement (two of these have `incorrect` labels at other steps). Seven of the 10 detections followed a mistake that was visible in the middle of the run, and two came at the last or second-to-last step. Six of the 10 misses had a score of 0 at every step, mostly because the error was not visible in the text; two had a score of 100 at an open step but did not alarm because of the ceiling threshold and tie-breaking. [Draft note: the coding was done by the AI assistant used in the analysis, without a second coder (`docs/2026-11-03-post-review/qualitative.md`); the authors must check it before submission.]
