## S3 Additional results

All numbers come from the evaluation run `cascade-eval/20261103-013308_seed0`.

### S3.1 False-alarm probability per scaffold

The false-alarm control held at the pooled level. For every detector and both levels, the task-weighted PFA on $S$ runs was at most $\alpha$. The run-level PFA of $C_{0.5}$ at $\alpha = 0.1$ was 0.1005 [0.082, 0.120]. This quantity weights tasks by their number of $S$ runs, so Proposition 1 does not bound it directly. Per scaffold, 6 of the 20 cells of the five detectors exceeded $\alpha = 0.1$ in point estimate:
- $C_{0.5}$ on OpenHands, 0.112 [0.085, 0.141], and on mini-SWE-agent, 0.102 [0.069, 0.138];
- L on mini-SWE-agent, 0.120 [0.084, 0.158];
- L2 on Terminus2, 0.108 [0.068, 0.153], and on mini-SWE-agent, 0.108 [0.072, 0.147];
- B0 on Terminus2, 0.118 [0.070, 0.169].

At $\alpha = 0.05$, 2 of 20 cells did: M1 on Terminus2, 0.056 [0.024, 0.093], and B0 on mini-SWE-agent, 0.067 [0.038, 0.098]. No interval lay entirely above $\alpha$.

### S3.2 Gate level

**Table S4.** Gate level $\gamma$, all scaffolds (descriptive). Calls are at $\alpha = 0.1$.

| $\gamma$ | Detection, $\alpha = 0.1$ | PFA (task-weighted), $\alpha = 0.1$ | Detection, $\alpha = 0.05$ | LLM calls / $S$ run | LLM calls / $F^{+}$ run | USD / $S$ run |
|---|---|---|---|---|---|---|
| 0 (L) | 0.327 | 0.095 | 0.140 | 29.4 | 42.0 | 0.0019 |
| 0.5 | 0.370 | 0.096 | 0.212 | 7.7 | 18.6 | 0.0010 |
| 1 | 0.368 | 0.095 | 0.222 | 6.6 | 17.1 | 0.0009 |
| 2 | 0.354 | 0.084 | 0.208 | 5.2 | 14.7 | 0.0007 |
| 4 | 0.340 | 0.075 | 0.208 | 3.6 | 11.8 | 0.0005 |
| 8 | 0.334 | 0.059 | 0.222 | 1.7 | 7.2 | 0.0003 |

### S3.3 Delay

**Table S5.** Detection within $d$ steps of the onset and delay $a - \tau$ on detected runs, all scaffolds, $\alpha = 0.1$.

| Detector | Within 3 steps | Within 10 steps | Delay median | Delay mean | Delay IQR |
|---|---|---|---|---|---|
| M1 | 0.014 | 0.088 | 15.0 | 23.6 | 17.4 |
| B0 | 0.017 | 0.035 | 29.5 | 35.2 | 24.5 |
| L | 0.080 | 0.157 | 11.6 | 17.6 | 18.2 |
| L2 | 0.083 | 0.174 | 11.5 | 19.6 | 19.6 |
| $C_{0.5}$ | 0.085 | 0.190 | 10.2 | 16.3 | 16.2 |

### S3.4 Scaffolds

**Scaffolds.** Table S6 gives detection and task-weighted PFA per scaffold. At $\alpha = 0.1$, $C_{0.5}$ had a higher point estimate of detection than M1 on all four scaffolds. The difference ranged from 0.039 on Terminus2 to 0.174 on OpenHands. L2 had higher point estimates than $C_{0.5}$ on Terminus2 (0.302 against 0.255) and on mini-SWE-agent (0.331 against 0.320). At $\alpha = 0.05$, $C_{0.5}$ was below M1 on Terminus2 (0.100 against 0.165) and on mini-SWE-agent (0.124 against 0.131).

SWE-agent has only 15 $F^{+}$ runs, so its rates move in steps of 1/15. In addition, at $\alpha = 0.05$ its calibration sets are too small for a finite threshold in 15 of the 25 seed–split pairs (§6.2). No per-scaffold tests were run.

**Table S6.** Detection / task-weighted PFA per scaffold (number of $F^{+}$ runs in parentheses).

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

The full scoring made 92,825 calls for 92,886 steps. The difference consists of 61 steps in 4 runs that the provider's content filter refused (§6.5). Another 352 responses (0.38% of steps) contained no parseable integer. The median latency per call was 0.793 s (90th percentile 1.166 s), measured with 200 concurrent requests.

Excluding the 4 runs with refused steps changed the detection rate of every detector in Table 4 of the main text by at most 0.0005.
This check removes only 3 of the 1,012 $F^{+}$ runs, so it can reveal little. One of them, a Terminus2 run refused at step 19 with $\tau = 24$, can reach a correct alarm only through a score carried forward from before the onset.

### S3.7 Matched false-alarm level

**Matched false-alarm level.** To compare detectors at the same realised PFA, we set an oracle threshold for each scaffold, seed and split on the $S$ runs of the test fold itself: the smallest threshold with task-weighted PFA at most $\beta$. This is the procedure of the earlier study. It is not deployable and has no confidence intervals, since the threshold would have to be reset in every bootstrap draw.

Results at $\beta = 0.1$ and $\beta = 0.05$ (Table S8):
- At matched PFA, every LLM-based detector had higher detection than M1 at both levels.
- Against M1k, all LLM-based detectors had higher detection except L at $\beta = 0.05$ (0.220 against 0.255).
- L detected 0.397 and 0.220, against 0.323 and 0.212 for M1. The reversal between L and M1 at the smaller level shrinks to a difference of 0.007 under oracle thresholds.

**Table S8.** Detection / task-weighted PFA at oracle thresholds (descriptive).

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

### S3.8 Steps after a correct alarm

**Steps after a correct alarm.** On $F^{+}$ runs we averaged $(T - a)/T$ over runs with a correct alarm ($a \ge \tau$), counting 0 for runs without one.
- If every run alarmed exactly at the onset, this share would be 0.559.
- At $\alpha = 0.1$ it was 0.122 for $C_{0.5}$, 0.103 for L, 0.115 for M1k and 0.104 for M1.
- At $\alpha = 0.05$ it was 0.068, 0.045, 0.070 and 0.069.
