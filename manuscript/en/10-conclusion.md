## 10 Conclusion

We evaluated LLM prefix monitors for coding-agent runs under a calibration rule that bounds the expected probability of any false alarm on a successful run. We also evaluated a two-tier monitor in which a cheap change detector decides when to query the LLM. The bound holds for the whole cascade for any gate level fixed in advance.

On 2,226 runs from CodeTraceBench with human-labelled onsets, at $\alpha = 0.1$:
- The LLM-only monitor detected 0.327 of the failed runs after the onset, against 0.276 for the cheap detector M1.
- The gated monitor detected 0.370.
- On successful runs, the gated monitor used 26% of the LLM-only calls.

At $\alpha = 0.05$, the LLM-only monitor detected fewer failed runs than M1. The gated monitor did not differ significantly from M1 at this level.

Post hoc analyses add three qualifications:
1. A cheap detector with a step-index feature matched the LLM-only monitor at $\alpha = 0.1$, without any LLM call.
2. A random gate with the same call budget reproduced most of the gated monitor's advantage over the LLM-only monitor at $\alpha = 0.05$.
3. The scores of the LLM reach the top of the scale on 12% of successful runs. Under calibration on run maxima, these peaks set most thresholds at the ceiling.

Every variant that queried fewer steps, or required two consecutive high scores, let fewer such peaks through and detected more failed runs at $\alpha = 0.05$ than the LLM-only monitor.

Three directions follow:
- **Continuous or repeated scores**, to test whether the scale, rather than the ranking, limits LLM monitors under calibrated control.
- **A confirmatory study** of the post hoc candidates: the M1 gate with the two-step rule, and M1k as the first tier.
- **Other monitors and datasets** evaluated on the same calibrated footing, which the released per-step scores make possible.
