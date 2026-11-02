## 9 Threats to Validity

### 9.1 Internal validity

**Test folds opened before.**
- The test folds had been opened in the earlier study, where M1 and B0 were evaluated. The idea of escalating to an LLM arose after M1's weaknesses on these data were known.
- What was fixed before full scoring:
  - the prompt, the detectors, the $\gamma$ grid and the rule for $\gamma^*$;
  - the test family and the metrics.
- The rule for $\gamma^*$ reads only open shares on the pilot, but the pilot runs remain in the evaluation set. An in-sample detection check on the pilot was inspected before the rule was applied (§6.3).

**Replay.**
- $C_\gamma$ was evaluated by replaying the scores of a single pass that queried every step. This is exact only if the provider returns the same score for the same prefix.
- Temperature 0 does not guarantee this, and we did not measure repeat agreement.

**Missing and refused scores.**
- 352 steps (0.38%) had no parseable score, and 61 steps in 4 runs were refused by the content filter.
- In both cases the last score was carried forward. Excluding the 4 runs changed detection by at most 0.0005.

**Gate level.**
- $\gamma^*$ was selected on pilot runs that are also calibration or test runs in some splits, so Proposition 1's precondition holds only approximately for $C_{0.5}$.
- The same rule without the pilot selected $\gamma = 2$ in every split. We report $C_2$ next to $C_{0.5}$ (§7.6).

**Post hoc analysis.**
- The threshold counts of §7.4 and all analyses of §7.6 were added after the main results were known: control gates, M1k, $C_{0.5}$+L2, oracle thresholds and the selection check.
- They remain descriptive. The mechanism of §8.1 is a hypothesis.

### 9.2 Construct validity

**Onset.**
- The onset $\tau$ is our operational definition: the first step labelled `incorrect`.
- The agreement reported by the dataset authors ($\kappa = 0.73$) concerns a different label, the error-critical step, and only 15% of trajectories were double-annotated.
- Errors in $\tau$ move alarms between the detected and premature outcomes.

**Detection.**
- Detection counts only alarms at or after $\tau$. An alarm before $\tau$ on a run that fails is counted as premature, although a practitioner may still find it useful.
- A detector that alarms early on many failed runs is therefore penalised by our primary metric.

**False alarms.**
- A false alarm is any alarm on a successful run. Successful runs can contain mistakes that the agent later repairs.
- As an auxiliary check, the run-level PFA on successful runs with no step labelled `incorrect` was 0.063 for $C_{0.5}$ and 0.067 for M1 at $\alpha = 0.1$.

**Population.**
- The 539 failed runs without an onset ($F^{0}$) were neither scored nor evaluated.
- "Failed runs" in our metrics means $F^{+}$ only. Alarm rates on $F^{0}$ are unknown.

**Cost.**
- The per-run split into cache hits and misses follows the model of §5.4, not provider invoices.
- Against the measured split, the model underestimated the cost of L by about 19%. Measured cache hits were 96.6% of prompt tokens.
- Prices are the list prices of one date.

### 9.3 External validity

**Data.**
- We use one dataset with four scaffolds and two task families.
- SWE-agent contributes only 15 failed runs with an onset, and all of its runs use one backbone.

**Monitor.**
- We test one LLM, `deepseek-flash`, with one prompt written once.
- Other models, prompts or output scales may behave differently. In particular, §8.1 suggests that the output scale matters.

**Same provider.**
- In 394 of the 2,226 runs, the agent's backbone comes from the same provider as the monitor.
- We did not examine whether the monitor judges these runs differently.

**Contamination.**
- CodeTraceBench and its source trajectories are public, and so are the gold patches of the SWE-bench-style tasks.
- We cannot rule out that any of them were in the monitor's training data.

**Comparators.**
- No LLM monitor from prior work was run on the same data.
- The periodic gate is close in spirit to monitors that judge every few steps, but it is not a reimplementation of any of them.
- M1k, the strongest cheap detector, was not part of the test family.

**Drift.**
- The model behind the API can change without notice. We release the per-step scores so that the evaluation can be reproduced without new queries.

### 9.4 Conclusion validity

**Seeds.**
- The five seeds vary the calibration draw, the tie-breaking variables and M1's training.
- They do not vary the LLM, which was queried once per step. The intervals therefore do not reflect variation across repeated LLM queries.

**Tests.**
- The primary family has five contrasts at $\alpha = 0.1$, with Holm adjustment.
- The family at $\alpha = 0.05$ is secondary.
- Results per scaffold, for other values of $\gamma$, and for L2 are descriptive.
- All tests condition on the fold assignment and the trained M1 models.

**Intervals and dependence.**
- The bootstrap resamples tasks but keeps the calibrated thresholds fixed, so the intervals omit the variability of the calibration draw.
- The calibration fold of split $k$ is the test fold of split $k + 1$, so the pooled test outcomes are not independent across splits.

**Deviation from the plan.** The change from one-sided to two-sided alternatives (§6.5) deviates from the study plan, although it was made before the evaluation.
