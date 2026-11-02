## Abstract

AI coding agents run for many steps without supervision, and a failing run often continues long after its decisive mistake. A monitor in the agent harness could flag such runs, but it must keep false alarms on successful runs under a stated bound.

We evaluate LLM prefix monitors under split-conformal calibration, which bounds the expected probability of any false alarm on a successful run by $\alpha$, per agent scaffold and marginally over the calibration draw. We also evaluate a two-tier variant in which a cheap CUSUM detector over 49 trajectory features decides when to query the LLM.

On 2,226 runs of four scaffolds from CodeTraceBench, with human-labelled onsets, the results at $\alpha = 0.1$ were:
- An LLM-only monitor (DeepSeek-V4.1-Flash) detected 0.327 of failed runs at or after the onset, against 0.276 for the cheap detector.
- The gated monitor detected 0.370. Its difference from the cheap detector was 0.094 [0.055, 0.133], Holm-adjusted $p < 0.001$.
- The gated monitor used 26% of the LLM-only calls on successful runs and 44% on failed runs.

At $\alpha = 0.05$, the LLM-only monitor detected fewer failed runs than the cheap detector (0.140 against 0.191), and the gated monitor did not differ significantly from it.

Post hoc analyses qualify these results:
- A cheap detector with an added step-index feature reached 0.329 and 0.220 without any LLM call.
- At $\alpha = 0.05$, a random gate with the same call budget reproduced most of the gated monitor's gain over the LLM-only monitor.

The analyses point to the saturating score scale. Some step scored 100 on 12% of successful runs. This places most calibrated thresholds at the ceiling, where alarms depend on random tie-breaking.

Every detector missed more than half of the failed runs. We release code, the prompt and all per-step scores.
