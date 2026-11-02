## 1 Introduction

AI coding agents now run for tens to hundreds of steps on a single task: they read code, run commands, edit files, and run tests, mostly without a human watching each step. When such a run goes wrong, it usually does not stop. The agent keeps working on a wrong diagnosis or a broken edit, and the failure becomes visible only at the end, when hidden tests fail or a reviewer reads the patch. Every step after the decisive mistake costs tokens, wall-clock time, and sandbox time, and a long failed run is also harder for a human to debug.

An agent harness, the program that runs the agent loop and its tools, is the natural place to watch a run while it happens. A monitor at this layer sees every action and observation and can stop the run, ask for confirmation, or hand it to a human. Such a monitor has to satisfy two constraints that pull in opposite directions. It must fire on runs that have gone wrong, preferably soon after the mistake. And it must rarely fire on runs that will succeed, because each false alarm interrupts a productive run or a person. For a deployed monitor, the second constraint should be a stated bound, not an empirical hope.

Two families of monitors have been studied, and each covers only half of this requirement. Cheap trajectory detectors score each step from features such as error messages, edit patterns, and repeated actions, and can carry a calibrated threshold. In earlier work on the same data we built such a detector (M1: 49 features, a gradient-boosted step model, and CUSUM, with a split-conformal threshold per agent scaffold). It kept the false-alarm rate below its nominal level, but at α = 0.1 it detected only 0.276 of failed runs after the labelled onset, and its gain over a step-counting baseline (Δ = 0.030 [−0.003, 0.062], Holm-adjusted p = 0.090) was not significant. A learning curve showed that doubling its training data from 50% to 100% added only 0.008 [−0.005, 0.021] detection. The limiting factor appears to be what the features can see, not how much data the model gets. Language-model monitors, in contrast, read the actions and observations as text and can judge whether a step makes sense for the task. Recent studies show that such monitors can flag failing coding-agent runs \cite{zhao2026faap,liang2026stoploss}. In the works we surveyed, however, they were run with thresholds chosen on target false-positive rates or without a threshold rule, never under a finite-sample false-alarm guarantee. They are also costly to call at every step of every run.

This paper combines the two families under one guarantee. We call a cheap detector at every step and escalate to an LLM only when the detector is elevated. The final alarm threshold is calibrated on successful runs with split conformal prediction. Because the whole two-tier procedure is fixed before calibration, the probability that it raises any alarm on a new successful run is at most α, per scaffold and marginally over the calibration draw (Proposition 1). The same calibration applies unchanged to an LLM-only monitor, which lets us compare the three options, cheap only, LLM only, and gated, at the same nominal false-alarm level.

We evaluate on CodeTraceBench, whose onset labels were assigned by human annotators, with 2,226 runs from four agent scaffolds (OpenHands, SWE-agent, Terminus2, mini-SWE-agent) on SWE-bench-style and Terminal-Bench-style tasks. We ask:

- **RQ1.** How well does an LLM prefix monitor detect the onset of a decisive mistake when it is held to the same calibrated false-alarm control as cheap detectors?
- **RQ2.** How much of that detection does a two-tier monitor keep, and at what fraction of the LLM calls?
- **RQ3.** How do detection, delay, and cost change with the gate level, and across scaffolds?

At $\alpha = 0.1$:
- The LLM-only monitor detected 0.327 of failed runs at or after the onset, against 0.276 for M1.
- The gated monitor detected 0.370. It used 26% of the LLM-only calls on successful runs (7.7 calls, about 0.001 USD per run) and 44% on failed runs.
- All five pre-specified contrasts were significant after Holm adjustment.

At $\alpha = 0.05$, the LLM-only monitor detected fewer failed runs than M1, and the difference between the gated monitor and M1 was not significant.

Post hoc analyses qualify the picture:
- A cheap detector with an added step-index feature (M1k) detected 0.329 at $\alpha = 0.1$ and 0.220 at $\alpha = 0.05$ without any LLM call.
- At $\alpha = 0.05$, a random gate with the same call budget reproduced most of the gated monitor's gain over the LLM-only monitor.

The pattern is consistent with a limit set by the score scale. Some step scored 100 on 12% of successful runs. This places most calibrated thresholds at the ceiling, and any gate that queries fewer steps lets fewer such peaks through.

Every detector missed more than half of the failed runs.

This paper makes four contributions:

1. To our knowledge, the first evaluation of an LLM prefix monitor for coding-agent runs under a finite-sample false-alarm guarantee, on human-labelled onsets, with a descriptive analysis that links its power at small α to the saturating score scale.
2. A two-tier calibrated escalation monitor (cheap CUSUM gate → LLM judge) with a validity argument, an explicit token-level cost model, and control gates. The controls separate the effect of querying fewer steps from that of choosing which steps to query.
3. Evidence that a cheap feature-based detector saturates on this task (a flat learning curve), which motivates escalation rather than more training data.
4. Code, the frozen prompt, and the per-step LLM scores for all 2,226 runs, so that other monitors can be calibrated and compared on the same prefixes.

Section 2 gives background on change detection, conformal calibration, and LLM monitors. Section 3 reviews related work. Section 4 states the problem and Section 5 the method. Section 6 describes the experimental setup, Section 7 the results, Section 8 the discussion, and Section 9 the threats to validity. Section 10 concludes.
