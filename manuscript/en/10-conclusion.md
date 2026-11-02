## 10 Conclusion

We evaluated LLM prefix monitors for coding-agent runs under a calibration rule that bounds the probability of any false alarm on a successful run. We also evaluated a two-tier monitor in which a cheap change detector decides when to query the LLM. The bound holds for the whole cascade for any gate level fixed in advance.

On 2,226 runs from CodeTraceBench with human-labelled onsets, the results at $\alpha = 0.1$ were:
- The LLM-only monitor detected 0.327 of the failed runs after the onset, against 0.276 for the cheap detector.
- The gated monitor detected 0.370.
- On successful runs, the gated monitor used 26% of the LLM-only calls.

At $\alpha = 0.05$, the LLM-only monitor fell below the cheap detector, and the gain of the gated monitor over it was not significant.

The scores of the LLM saturate at the top of the scale on 12% of successful runs. Under calibration on run maxima, these peaks set most thresholds at the ceiling. Removing isolated peaks, by gating or by requiring two consecutive high scores, coincided with higher detection.

Three directions follow:
- continuous or repeated scores, to test the saturation hypothesis directly;
- combining the gate with the two-step rule;
- evaluating other monitors and datasets on the same calibrated footing, which the released per-step scores make possible.
