### 5.2 The LLM prefix monitor

The LLM monitor reads the task statement and the trajectory prefix and returns one number. The system instruction defines a *decisive mistake* as a step that is wrong in a way that will make the final solution fail unless the agent later notices and repairs it, lists typical forms (misdiagnosing the root cause, editing the wrong file, writing broken code, ignoring a failing test, weakening tests, repeating a failing action, submitting without a working fix), and states that exploration and failed commands that the agent then handles are not decisive mistakes. It asks for one integer in [0, 100]: the probability, in percent, that a decisive mistake has already happened. The user message contains the task statement and every step $1, \dots, k$, each rendered as its kind and tool, the agent's thought, its action, and the observation with its exit code; long fields are clipped (task 4,000 characters; thought 600; action 800; observation 1,500). The full prompt is in Supplementary Section S4.

We call `deepseek-flash` (DeepSeek-V4.1-Flash) with temperature 0, thinking disabled and at most 8 output tokens, and parse the first integer in the reply as $p_k$ (capped at 100); when no integer can be parsed, the previous score is carried forward (0 at the first step). The monitor is stateless, so every calling policy, including the gated ones below, can be evaluated by replaying one pass that scores every step; and the message for step $k$ is a textual prefix of the message for step $k+1$, so a provider that caches prompts by prefix bills most of each call at the cache-hit rate. The prompt was written once and frozen before a pilot of 120 runs (§6.3); it was not tuned on evaluation data.

The detector **L** uses $s_k = p_k$ at every step. **L2** uses $s_k = \min(p_{k-1}, p_k)$ for $k \ge 2$ and $s_1 = p_1$, which requires two consecutive high scores after the first step.

### 5.3 Gated monitors and control gates

A gate calls the LLM only at some steps. With a 0/1 gate $o_k$, the gated statistic is $s_k = p_k$ if $o_k = 1$ and $s_k = -1$ otherwise, and an alarm needs an open step ($s_k \ge 0$); a fully open gate recovers L. We evaluate four gates on the same recorded scores:

- **M1 gate** $C_\gamma$: $o_k = 1$ if $W_k \ge \gamma$, for $\gamma \in \{0, 0.5, 1, 2, 4, 8\}$. The primary level $\gamma^* = 0.5$ was fixed by a cost rule on the pilot: the smallest $\gamma$ for which the gate is open at no more than 25% of the steps of the 60 successful pilot runs (open share 0.240).
- **Random gate**: $o_k = 1$ with probability $q$, independently at each step, averaged over 100 draws per seed. The primary $q = 0.24$ matches the open share of $C_{0.5}$ on the pilot; a grid of $q$ from 0.05 to 0.75 traces its cost–detection curve.
- **Periodic gate**: $o_k = 1$ at every fourth step.
- **Time gate**: $o_k = 1$ if $k \ge k_0$, with $k_0 = 34$ chosen by the same cost rule on the same pilot runs, and a grid of $k_0$ from 1 to 40.

The random and periodic gates use no information from the run, and the time gate uses only its length. Against them, the M1 gate separates the effect of querying fewer steps from that of choosing which steps to query. A single $k_0$ for all scaffolds treats a step of one scaffold like a step of another, although the scaffolds differ in run length (§7.2).

Because the gated statistic is just another statistic fixed before calibration, the guarantee of §4.5 applies to every gated monitor whose gate is fixed independently of the calibration and test runs. Our $\gamma^*$ and $k_0$ were chosen on pilot runs that are calibration or test runs in some splits, so for these two monitors the condition holds only approximately. The same rule applied to each split without the pilot selects $\gamma = 2$ (Supplementary Section S2.3); that check is not fully clean either, because the M1 statistics of runs in the training folds of a split come from models of other splits, which may have been trained on that split's test fold.

### 5.4 Variants defined after the main results

Three further variants were defined after the main results and before the analyses of §7 were run (§6.3). They test mechanisms; we do not propose them as monitors. **Lm** keeps $p_k$ and breaks ties by the running mean, $s_k = p_k + \bar p_k / 101$, with $\bar p_k$ the mean of $p_1, \dots, p_k$. **Lcs** is a CUSUM of the scores, $s_k = \max(0, s_{k-1} + p_k/100 - 0.5)$, with the drift fixed at 0.5 without tuning. The **M1k gate** opens when $W^{\mathrm{M1k}}_k \ge \gamma_K$, with $\gamma_K = 0.5$ from the same cost rule. We also report $C_{0.5}$+L2, the M1 gate with the two-step rule on open steps, and $C_2$.

### 5.5 Cost model

Each call is billed for its prompt and output tokens, with prompt tokens split into cache hits and misses. For a gated call at step $k$ whose previous call in the same run was at step $k'$, we count the prompt of step $k'$ as hits and the rest as misses (all misses for the first call). This is an approximation, not a bound: applied to every step of every run, it gives 7.21 USD, while the cache split reported by the provider gives 8.86 USD, an underestimate of about 19%. Calls stop at the first alarm. We price tokens at the provider's list prices on 2026-11-02 for `deepseek-flash` (per million tokens: cache hit 0.003 USD, miss 0.15 USD, output 0.6 USD off-peak; twice that at peak). The cheap detectors make no API calls.
