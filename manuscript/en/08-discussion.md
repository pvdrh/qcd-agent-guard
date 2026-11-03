## 8 Discussion

### 8.1 What limits an LLM monitor under calibrated control

A detector calibrated by split conformal prediction on run maxima depends on the upper tail of its statistic on successful runs. One high value anywhere in a successful run raises that run's maximum, and with it the threshold.

The LLM score is an integer from 0 to 100 that saturates. On 12.0% of the successful runs, some step scored 100. This share exceeds both levels of $\alpha$. Consequently, for L the calibrated threshold sat at the ceiling:
- in 84 of 100 cells at $\alpha = 0.1$;
- in 85 cells at $\alpha = 0.05$, with the other 15 infinite.

Under such a threshold, a run that reaches 100 alarms only when its tie-breaking variable exceeds $u_h$. The decision among these runs is randomised. A deployed monitor calibrated this way would ignore a random subset of its own "100%" verdicts.

We hypothesise that this resolution limit, rather than the ranking of runs, is what held L below M1 at $\alpha = 0.05$. Three observations are consistent with the hypothesis.
1. Every variant that lowered the share of successful runs reaching 100 also raised detection at $\alpha = 0.05$ relative to L (§7.6). This includes variants that use no information from the run:
   - the random gate (share 0.070, detection 0.194);
   - the periodic gate (0.074; 0.181);
   - L2 (0.067; 0.207);
   - $C_{0.5}$ (0.083; 0.212).
2. Under oracle thresholds, the gap between L and M1 at the smaller level almost vanished (0.220 against 0.212).
3. The mean scores separate the populations clearly (9.13 on $S$ runs against 51.30 on $F^{+}$ runs after the onset), yet L detected 0.140 at $\alpha = 0.05$.

The observations do not rule out a second explanation: the model may be confident that some successful runs have failed, and no change of scale would fix such errors in ranking. A continuous score, for example the expected value of the first output token's distribution, would separate the two explanations. We have not run it.

The practical point holds under either explanation. Under calibrated false-alarm control, the share of successful runs that reach the top of the scale is a property of an LLM monitor to report alongside average separation.

### 8.2 What the gate contributes

The M1 gate has two effects, and the control gates of §7.6 separate them.

First, it reduces the number of queries. Any gate that opens on about a quarter of the steps does this. Fewer queried steps also mean fewer chances for an isolated peak on a successful run, and at $\alpha = 0.05$ this effect alone accounts for most of the difference between L and $C_{0.5}$.

Second, the M1 gate chooses which steps to query. With a similar call budget on successful runs, $C_{0.5}$ exceeded the random gate:
- by 0.033 at $\alpha = 0.1$ (0.370 against 0.337);
- by 0.017 at $\alpha = 0.05$ (0.212 against 0.194).

At $\alpha = 0.1$ this difference came mostly from OpenHands, and it was not tested. On failed runs, the M1 gate queried more often than the random gate (18.6 against 9.8 calls per run at $\alpha = 0.1$). This is expected if it opens where evidence of failure accumulates.

The strongest cheap detector in our data, M1k, is a natural candidate for the first tier, and so is the two-step rule on open steps ($C_{0.5}$+L2, which had the highest point estimate at $\alpha = 0.05$). Both were identified after the main results and require confirmation on new data.

### 8.3 Cost and latency in a harness

At $\alpha = 0.1$, the gated monitor made 7.7 LLM calls per successful run and 18.6 per failed run. Under the cost model, this costs about 0.001 and 0.0023 USD per run at off-peak prices. The model underestimated the measured cost of L by about 19%, so these figures are approximate. Scoring every step of all 2,226 runs once cost 8.86 USD as measured.

Prefix caching explains most of the difference from a naive estimate:
- 96.6% of the prompt tokens were billed as cache hits;
- billing the same tokens at the cache-miss price would have cost about 164 USD, 18.5 times the measured total.

The saving depends on two conditions: stateless calls whose prompts extend one another (§5.2), and a provider that caches by prefix.

The median latency was 0.79 s per call. It was measured under 200 concurrent requests, includes retry waits, and excludes agent time. A monitor that scores asynchronously would not block the agent, but its alarm would arrive at least one step later. We did not evaluate this variant.

### 8.4 What the guarantee does and does not cover

Proposition 1 bounds the expected probability of a false alarm on a new successful run. The bound is marginal over the calibration draw and holds per scaffold, for a run drawn the way calibration runs are drawn, one per task. The task-weighted PFA estimates this quantity, and at the pooled level it stayed at or below $\alpha$ for every detector. Four gaps remain.

1. **Selection of the gate level.**
   - The proposition assumes a gate level fixed independently of the calibration and test runs. Our $\gamma^*$ was chosen on pilot runs that also serve as calibration or test runs.
   - The same rule applied without them selected $\gamma = 2$. $C_2$ had detection 0.354 and 0.208, between L and $C_{0.5}$ at $\alpha = 0.1$.
2. **Individual cells.** Single cells can exceed $\alpha$: 6 of 20 per-scaffold cells did at $\alpha = 0.1$, all with intervals covering $\alpha$. The run-level PFA can also exceed $\alpha$; it was 0.1005 for $C_{0.5}$.
3. **Premature alarms.** The guarantee says nothing about alarms before the onset on runs that will fail. $C_{0.5}$ raised such alarms on 0.083 of the $F^{+}$ runs at $\alpha = 0.1$.
4. **Enough calibration tasks, and an unchanged model.**
   - A finite threshold needs at least $1/\alpha - 1$ calibration tasks per scaffold. SWE-agent, with 15–17, could not alarm at $\alpha = 0.05$ in 15 of 25 seed–split pairs.
   - A provider-side model update breaks exchangeability and requires rescoring the calibration runs.

### 8.5 Practical reading of the effect sizes

All detectors leave most failures undetected:
- At $\alpha = 0.1$, $C_{0.5}$ missed 0.548 of the $F^{+}$ runs; at $\alpha = 0.05$ it missed 0.754.
- Averaged over all $F^{+}$ runs, with 0 for runs without a correct alarm, the share of steps that remained after a correct alarm was 0.122 at $\alpha = 0.1$, against 0.559 if every run had alarmed exactly at the onset.
- Detection varied by scaffold at $\alpha = 0.1$: from 0.227 on SWE-agent (15 runs) and 0.255 on Terminus2 to 0.508 on OpenHands.

At these rates, an alarm suits a low-cost action better than termination. Examples are a prompt to re-check the last step, a confirmation request, or flagging the run for a human. A monitor calibrated on one scaffold should be recalibrated before use on another.
