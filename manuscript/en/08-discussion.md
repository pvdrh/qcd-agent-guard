## 8 Discussion

### 8.1 Why gating changed detection: maxima of a saturating score

A detector calibrated by split conformal prediction on run maxima is limited by the upper tail of its statistic on successful runs. A single high value anywhere in a successful run raises that run's maximum, and with it the threshold. The LLM score is an integer from 0 to 100 that saturates. On 12.0% of the successful runs, some step scored 100. This share is above both levels of $\alpha$, so for L the calibrated threshold sat at the ceiling in 84 of 100 cells at $\alpha = 0.1$. At $\alpha = 0.05$ it sat at the ceiling in 85 cells and was infinite in the other 15. Under such a threshold, L alarms only on a run that reaches 100, and only when the run's tie-breaking variable exceeds $u_h$. Detection is then limited by the resolution of the scale rather than by how well the scores rank runs. This is consistent with the reversal between the two levels: at $\alpha = 0.05$ L detected fewer failed runs than M1.

Both the gate and the two-step rule remove isolated peaks on successful runs. The gate drops the LLM score at steps where the cheap detector is quiet, and L2 requires two consecutive high scores. Both lowered the number of ceiling thresholds at $\alpha = 0.1$ (51 for $C_{0.5}$ and 50 for L2, against 84 for L). Both also had higher point estimates of detection than L at both levels (Tables \ref{tab:main} and \ref{tab:profile}). Only $C_{0.5}$ − L was tested.

We read this as a hypothesis about mechanism, not a demonstrated cause. The threshold counts were added after the first evaluation run, and no experiment varied the score scale. One test would replace the integer score with a continuous one, for example from token probabilities, or average repeated queries. If the hypothesis holds, a continuous score would raise the detection of L at small $\alpha$ without a gate.

A practical consequence for LLM monitors concerns the score distribution on successful runs. Under calibrated false-alarm control, its upper tail determines power more directly than average separation does. The mean scores separated the populations clearly (9.13 on $S$ runs against 51.30 on $F^{+}$ runs after the onset), yet L detected only 0.140 of the failed runs at $\alpha = 0.05$. Reporting the share of successful runs that reach the top of the scale would make such monitors easier to compare.

### 8.2 Cost and latency in a harness

At $\alpha = 0.1$ the gated monitor made 7.7 LLM calls per successful run, at about 0.001 USD per run at off-peak prices. On failed runs it made 18.6 calls per run, at about 0.0023 USD. Scoring every step of all 2,226 runs once cost 8.86 USD.

Prefix caching accounts for most of the difference from a naive estimate. Of the prompt tokens, 96.6% were billed as cache hits. Billing the same tokens at the cache-miss price would have cost about 164 USD, 18.5 times the measured total. The saving depends on two properties of the design: stateless calls whose prompts extend one another (§5.2), and a provider that caches by prefix. With the gate, prompts extend one another less often, which is why the cost per successful run fell to 53% of L while calls fell to 26%.

The median latency was 0.79 s per call. This is measured under 200 concurrent requests and does not include agent time. Whether this is acceptable depends on the harness. A monitor that scores asynchronously would not block the agent, but its alarm would arrive at least one step later. We did not evaluate this variant.

### 8.3 What the guarantee does and does not cover

Proposition 1 bounds the expected probability of a false alarm on a new successful run. The bound is marginal over the calibration draw and holds per scaffold, for a run drawn the way calibration runs are drawn, i.e., one run per task. The task-weighted PFA estimates this quantity, and at the pooled level it stayed at or below $\alpha$ for every detector. Three gaps remain.

First, individual cells can exceed $\alpha$, as some per-scaffold point estimates did. The run-level PFA, which gives more weight to tasks with many successful runs, can also exceed $\alpha$: it was 0.1005 for $C_{0.5}$ at $\alpha = 0.1$.

Second, the guarantee says nothing about premature alarms on runs that will fail. $C_{0.5}$ alarmed before the labelled onset on 0.083 of the $F^{+}$ runs at $\alpha = 0.1$. Such an alarm still flags a run that will fail, but before the step that the annotators marked. Our metrics count it as a non-detection.

Third, the guarantee needs enough calibration tasks: a finite threshold requires at least $1/\alpha - 1$ tasks per scaffold. With 15–17 calibration tasks, SWE-agent could not alarm at $\alpha = 0.05$ in 15 of 25 seed–split pairs. The guarantee also assumes that the deployed model and prompt match those used in calibration. A provider-side model update breaks this assumption and requires rescoring the calibration runs.

### 8.4 Practical reading of the effect sizes

The gains are large relative to the cheap detectors but leave most failures undetected. At $\alpha = 0.1$, $C_{0.5}$ missed 0.548 of the $F^{+}$ runs, and at $\alpha = 0.05$ it missed 0.754. Detection also varied by scaffold at $\alpha = 0.1$: from 0.227 on SWE-agent (15 runs) and 0.255 on Terminus2 to 0.508 on OpenHands. At $\alpha = 0.05$ the difference between $C_{0.5}$ and M1 was not significant.

At these rates, an alarm is better suited to a low-cost action than to terminating the run. Examples are asking the agent to re-check its last step, requesting confirmation, or flagging the run for a human. Even then, a monitor tuned to one scaffold should be recalibrated before it is used on another.
