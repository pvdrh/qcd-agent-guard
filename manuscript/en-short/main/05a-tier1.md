## 5 Method

### 5.1 Tier 1: a cheap change detector (M1)

Tier 1 is the detector M1 from our earlier study of the same data [CITE: own earlier report — TBD], reused unchanged: the features, the hyperparameter search, the 25 trained models (5 outer folds × 5 seeds) and their per-step statistics all come from that study. At step $k$, using only steps $1, \dots, k$, M1 updates 49 features, scores them with a gradient-boosted decision tree (GBDT) model, converts the score into an approximate per-step log-likelihood ratio (LLR) $\ell_k$, and updates a CUSUM statistic $W_k$. No LLM is called: the features come from text-parsing rules, windowed counters and the ruff linter \cite{ruff} (Table \ref{tab:m1-features}).

Table \ref{tab:m1-features}. Feature channels of M1.

| Channel | Features | Main signals |
|---|---|---|
| Code artifact: edits | 19 | File edits; ruff syntax and rule counts on new `.py` content; re-edits, reverts, test-file edits |
| Code artifact: tests | 8 | Test invocations and outcomes; a passing test that now fails |
| Process | 18 | Step kind; errors; repeated actions; cycle rate; action and observation length |
| Requirement adherence | 4 | Token overlap with the task description; touched paths that match task tokens |

No feature accumulates from the start of the run, and the step index $k$ is not a feature. Counters use windows of at most 20 steps or streaks ending at step $k$, distances to earlier events are capped at 50, and whole-run properties enter only as 0/1 flags. The reason is that $F^{+}$ runs are longer than $S$ runs (§6.1), so any quantity that grows with $k$ acts as a clock that separates the two populations without recognising a change. The cap of 50 exceeds the median run length, so on most runs the distance features still carry some temporal information. For mini-SWE-agent, the 12 features derived from edit content are left empty, because too few `.py` writes could be reconstructed (0.825, below the threshold of 0.90 fixed in the earlier study).

**Step model, LLR and CUSUM.** The training label of step $k$ is $y_k = 1$ if the run is in $F^{+}$ and $k \ge \tau$, and $y_k = 0$ otherwise. The GBDT is LightGBM 4.6.0 \cite{ke2017} with the binary objective. It returns a margin $m_k = \operatorname{logit} \rho_k$, where $\rho_k$ is the predicted probability that $y_k = 1$; with $\pi$ the share of positive training steps, the increment is $\ell_k = \operatorname{clip}(m_k - \operatorname{logit}\pi,\, -c,\, c)$. If $\rho_k$ were the exact posterior and $\pi$ the prior, Bayes' rule would make $m_k - \operatorname{logit}\pi$ the per-step LLR; here it is only an approximation, because $\rho_k$ is not separately calibrated and steps are not independent. The statistic is $W_0 = 0$, $W_k = \max(0, W_{k-1} + \ell_k - \delta)$ \cite{page1954}. Used alone, M1 has $s_k = W_k$; in the cascade, $W_k$ only opens the gate (§5.3).

**Tuning and run-time cost.** Hyperparameters, including $\delta$ and $c$, were chosen by inner cross-validation on the three training folds of each outer split (§6.2), so tuning never used the calibration or test fold; the objective was the detection rate at $\alpha = 0.1$ under an in-sample threshold. The search space and the selected values of $\delta$ and $c$ are given in Supplementary Section S2; the full selected configurations are in Appendix {{APPX_M1_CONFIG}}. Each trained model is exported to JSON and evaluated by a pure-Python module, so the detector can run inside a harness hook without LightGBM. In a replay of all 119,225 steps of the included runs on a laptop, the per-step compute time had a median of 1.06 ms and a 95th percentile of 21.88 ms [CITE: own earlier report — TBD].
