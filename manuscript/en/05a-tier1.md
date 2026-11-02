### 5.1 Tier 1: a cheap change detector (M1)

Tier 1 is the detector M1 from our earlier study of the same data [CITE: own earlier report — TBD].
We reuse it unchanged: the features, the hyperparameter search, the 25 trained models (5 outer folds × 5 seeds) and their per-step statistics all come from that study.

At step $k$, using only steps $1, \dots, k$, M1 updates 49 features, scores them with a gradient-boosted decision tree (GBDT) model, converts the score into an approximate per-step log-likelihood ratio (LLR) $\ell_k$, and updates a CUSUM statistic $W_k$.
No LLM is called: the features come from text-parsing rules, windowed counters and the ruff linter \cite{ruff}.

**Features.**
The 49 features fall into three channels (Table \ref{tab:m1-features}).

Table \ref{tab:m1-features}. Feature channels of M1.

| Channel | Group | Features | Main signals |
|---|---|---|---|
| Code artifact | A-edit | 19 | File edits, taken from editing-tool arguments and from shell commands such as heredocs or `sed -i`; ruff counts of syntax errors and of rule families F and S on new `.py` content; re-edits of the same file, reverts, edits to test files |
| Code artifact | A-test | 8 | Test invocations; outcome from the summary line of seven test frameworks, or from the exit code; a previously passing test that now fails |
| Process | — | 18 | Step kind; errors from exit codes or error patterns; repeated actions; cycle rate over the last 10 steps; action and observation length |
| Requirement adherence | — | 4 | Token overlap between the action, or the agent's message, and the task description; a touched path that matches a task token |

No feature accumulates from the start of the run.
Counters are restricted to windows of at most 20 steps or to streaks ending at step $k$, distances to earlier events are capped at 50, and whole-run properties enter only as 0/1 flags; the step index $k$ is not a feature.
The reason is that $F^{+}$ runs are longer than $S$ runs (§6.1), so any quantity that grows with $k$ acts as a clock that separates the two populations without recognising a change.
The cap of 50 exceeds the median run length, so on most runs the distance features still carry some temporal information.
Features that are undefined at a step are left missing, and LightGBM handles missing values natively.
For mini-SWE-agent, the share of `.py` writes whose new content could be reconstructed (0.825) fell below the threshold of 0.90 fixed in the earlier study.
The 12 features derived from edit content are therefore left empty for this scaffold, while features based on the presence of an edit are kept.

**Step model and LLR.**
The training label of step $k$ is $y_k = 1$ if the run is in $F^{+}$ and $k \ge \tau$, and $y_k = 0$ otherwise; $F^{0}$ runs have no $\tau$ and are not used.
The GBDT is LightGBM 4.6.0 \cite{ke2017} with the binary objective, no class weights and no early stopping.
For the feature vector $x_k$ it returns a margin $m_k = \operatorname{logit} \rho_k$, where $\rho_k$ is the predicted probability that $y_k = 1$.
Let $\pi$ be the share of positive steps in the training set of the same fit.
The increment is
$$\ell_k = \operatorname{clip}(m_k - \operatorname{logit}\pi,\, -c,\, c), \qquad \operatorname{clip}(x, -c, c) = \max(-c, \min(x, c)).$$
If $\rho_k$ were the exact posterior probability of $y_k = 1$ given $x_k$ and $\pi$ the prior, Bayes' rule would give $m_k - \operatorname{logit}\pi = \log f_1(x_k) / f_0(x_k)$, where $f_1$ and $f_0$ are the feature densities after and before the change.
This is the per-step LLR, the increment of the classical CUSUM (§2).
Here $\ell_k$ is only an approximation of it, because $\rho_k$ is not separately calibrated and the steps of a run are not independent.

**CUSUM.**
The statistic is $W_0 = 0$, $W_k = \max(0, W_{k-1} + \ell_k - \delta)$ \cite{page1954}.
The clip $c$ bounds the influence of a single step ($c = \infty$ means no clipping), and the drift $\delta$ is subtracted at every step, so $W_k$ grows only when $\ell_k > \delta$.
Used alone, M1 has $s_k = W_k$; in the cascade, $W_k$ only opens the gate (§5.3).

**Tuning.**
Hyperparameters were chosen by inner cross-validation on the three training folds of each outer split (§6.2).
Each training fold served once as the validation fold while models were fit on the other two, so tuning never used the calibration or test fold of the split.
The search evaluated the LightGBM default and 29 further configurations drawn with a fixed seed from a grid over: number of leaves $\in \{7, 15, 31, 63\}$, learning rate $\in \{0.03, 0.1\}$, number of trees $\in \{100, 300, 600\}$, minimum samples per leaf $\in \{20, 50, 100\}$, feature and bagging fractions $\in \{0.7, 1.0\}$, L2 penalty $\in \{0, 1, 10\}$, $\delta \in \{0, 0.5, 1\}$ and $c \in \{3, \infty\}$.
The objective was the detection rate on the $F^{+}$ runs of the validation fold under an in-sample threshold per scaffold: the $\lceil 0.9\,n \rceil$-th smallest pair $(\max_k W_k, U)$ over the $n$ $S$ runs of that scaffold in the fold.
This rate was averaged over the three inner folds, and ties went to the earlier configuration.
Tuning used $\alpha = 0.1$ only, and the selected configuration serves both levels of $\alpha$.
The selection set $\delta = 0$ in all five outer splits and $c = 3$ in two of them (Appendix {{APPX_M1_CONFIG}}).
The final model of each outer split was refit on all three training folds with each of the five seeds.

**Run-time cost.**
Each trained model is exported to JSON and evaluated by a pure-Python module, so that the detector can run inside a harness hook without LightGBM.
After each final fit, the margins of this module and of LightGBM were compared on every step of 50 test-fold runs; the largest absolute difference was 0 for all 25 models.
In a replay of all 119,225 steps of the included runs on a laptop, the per-step compute time of the feature update, the scoring and the CUSUM update had a median of 1.06 ms and a 95th percentile of 21.88 ms [CITE: own earlier report — TBD].
