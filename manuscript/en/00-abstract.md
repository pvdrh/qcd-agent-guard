## Abstract

AI coding agents run for many steps without supervision. A failing run often continues long after its decisive mistake. A monitor in the agent harness could flag such runs, but it must keep false alarms on successful runs under a stated bound.

We study LLM prefix monitors under split-conformal calibration, which bounds the probability of any false alarm on a successful run by $\alpha$, per agent scaffold. We also propose a two-tier monitor. A cheap CUSUM detector over 49 trajectory features decides when to call an LLM judge, and the final threshold is calibrated over the whole cascade, so the bound holds for any gate level fixed in advance.

We evaluate on 2,226 runs of four scaffolds from CodeTraceBench, whose onsets were labelled by human annotators. At $\alpha = 0.1$:
- An LLM-only monitor (DeepSeek-V4.1-Flash) detected 0.327 of failed runs at or after the onset, against 0.276 for the cheap detector.
- The gated monitor detected 0.370; its difference from the cheap detector was 0.094 [0.055, 0.133], Holm-adjusted $p < 0.001$.
- The gated monitor used 7.7 LLM calls per successful run, 26% of the LLM-only calls, at about 0.001 USD per run.

At $\alpha = 0.05$, the LLM-only monitor detected fewer failed runs than the cheap detector, and the gain of the gated monitor was not significant. Descriptive analyses link this to the saturating score scale. Some step scores 100 on 12% of successful runs, which places most calibrated thresholds at the ceiling, and gating removes many of these isolated peaks.

Even the gated monitor missed 55% of failed runs at $\alpha = 0.1$. We release code, the prompt and all per-step scores.
