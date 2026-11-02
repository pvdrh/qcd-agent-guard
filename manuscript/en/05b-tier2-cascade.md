### 5.2 Tier 2: an LLM prefix monitor

The second tier is a large language model that reads the task statement and the trajectory prefix and returns a single number. After step k, the monitor receives a system instruction and one user message. The system instruction defines a *decisive mistake* as a step that is wrong in a way that will make the final solution fail unless the agent later notices and repairs it, lists typical forms (misdiagnosing the root cause, editing the wrong file or function, writing broken or incomplete code, misreading the requirements, ignoring a failing test or an error, deleting or weakening tests, repeating a failing action, giving up or submitting without a working fix), and states that exploration and failed commands that the agent then handles are not decisive mistakes. It asks for one integer in [0, 100]: the probability, in percent, that a decisive mistake has already happened. The full text is given in Appendix A.

The user message contains the task statement and every step 1, …, k, followed by the question. Each step is rendered as its kind and tool, the agent's thought, its action, and the observation with the exit code when one exists. Long fields are clipped to a fixed budget (task 4,000 characters; thought 600; action 800; observation 1,500), keeping the first two thirds and the last third of the budget and marking the number of characters removed. We call the model with temperature 0, thinking disabled, and at most 8 output tokens, and parse the first integer in the reply as p_k (values above 100 are clipped to 100). When no integer can be parsed, the previous score is carried forward (0 at the first step).

Two design choices keep the monitor cheap. First, the monitor is stateless: each call sees the prefix, not the monitor's own earlier answers, so the score at step k does not depend on which earlier steps were scored. This lets us simulate any calling policy, including the gated policy below, from one pass that scores every step. Second, the message for step k is a textual prefix of the message for step k+1 up to the trailing question. Providers that cache prompts by prefix, as the DeepSeek API does, then bill most of each call at the cache-hit rate.

We use `deepseek-flash` (DeepSeek-V4.1-Flash) through the provider's API. We did not tune the prompt on evaluation data. The prompt was written once and frozen before a pilot of 120 runs (Section 6.3). The pilot checked the output format and the cost, and an in-sample detection check on it was also inspected (Section 6.3).

### 5.3 Calibrated escalation

The cascade calls the LLM only when the cheap detector is elevated. With tier-1 statistic W_k and gate level γ, the cascade statistic is

  s_k = p_k if W_k ≥ γ, and s_k = −1 otherwise,

and an alarm is raised at the first step k with an open gate (s_k ≥ 0) and (s_k, U) > (h, u_h). Because W_k is a CUSUM, the gate tends to stay open for several consecutive steps once evidence accumulates, which also keeps the prompt cache warm. γ = 0 opens the gate at every step and recovers the LLM-only monitor L.

The threshold (h, u_h) is set by split conformal calibration on successful runs, exactly as for tier-1 detectors: for each scaffold, one successful run per task is drawn from the calibration fold, each run i contributes the pair (M_i, U_i) with M_i = max_k s_k(i), and (h, u_h) is the q-th smallest pair with q = ⌈(n+1)(1−α)⌉ (h = +∞ when q > n).

**Proposition 1 (false-alarm control of the cascade).** Fix α, γ, the tier-1 model, and the tier-2 model and prompt, all independently of the calibration and test runs. Suppose the calibration runs and a new successful run of the same scaffold are exchangeable, and the tie-breaking variables U are i.i.d. uniform and independent of the runs. Then the probability that the cascade raises any alarm on the new successful run is at most α.

*Proof sketch.* Let M* = max_k s_k on the new run. By exchangeability and the a.s. distinct pairs, the rank of (M*, U*) among the n + 1 pairs is uniform, so P[(M*, U*) > (h, u_h)] ≤ 1 − q/(n+1) ≤ α. An alarm requires some open step with (s_k, U*) > (h, u_h), which implies (M*, U*) > (h, u_h). Restricting alarms to open steps can only remove alarms. ∎

Four remarks bound the scope of this guarantee.
- It requires γ to be fixed independently of the calibration and test runs. Our $\gamma^*$ was chosen on pilot runs that serve as calibration or test runs in some splits. A rule that avoids them selects a different level (§6.3, §7.6).
- It is marginal over the draw of the calibration set, not conditional on it, and it holds per scaffold.
- It needs the same model and prompt at calibration and at deployment; a provider-side model update breaks exchangeability and requires recalibration.
- It says nothing about detection power, which we measure empirically.

### 5.4 Cost model

Each LLM call at step k is billed for its prompt tokens P_k and its output tokens O_k. Prompt tokens are split into cache hits and misses. For the gated policy we estimate, for a call at step k whose previous call in the same run was at step k′, P_{k′} hit tokens and P_k − P_{k′} miss tokens (all tokens are misses for the first call of a run). This is an approximation, not a bound. Applied to every step of every run, it gives 7.21 USD, while the cache split reported by the provider for the same calls gives 8.86 USD, so it underestimates the cost by about 19% (§7.6). Calls stop at the first alarm. We price tokens with the provider's list prices on 2026-11-02 for `deepseek-flash` (per million tokens: cache hit 0.003 USD, miss 0.15 USD, output 0.6 USD off-peak; twice that at peak) and report USD per run for both tiers. Tier 1 costs no API calls; its CPU latency is reported separately.
