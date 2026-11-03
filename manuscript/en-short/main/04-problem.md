## 4 Problem Formulation

### 4.1 Runs, steps, and online detection

A run $r$ is one attempt by an agent, i.e., a scaffold with a backbone model, at one task. Its steps $k = 1, \dots, T$ are agent actions together with the observations returned by the environment. Each run belongs to one of four scaffolds: mini-SWE-agent and SWE-agent \cite{yang2024sweagent}, Terminus2 \cite{merrill2026terminalbench}, and OpenHands \cite{wang2025openhands}. After step $k$ a detector emits a statistic $s_k = g(x, z_1, \dots, z_k)$, where $x$ is the task statement and $z_j$ is step $j$; $g$ may not use labels, the outcome, or metadata such as $T$. Evaluation replays recorded runs; we do not simulate stopping a run after an alarm. The statistic may be the tier-1 CUSUM statistic $s_k = W_k$, the LLM score $s_k = p_k$ (detector L), the two-step minimum $s_k = \min(p_{k-1}, p_k)$ (L2), or the gated statistic $s_k = p_k$ if $W_k \ge \gamma$ and $s_k = -1$ otherwise ($C_\gamma$). For the guarantee, $g$ must be fixed independently of the calibration and test runs: the tier-1 model, the prompt, the LLM, and $\gamma$ may not be tuned on them.

### 4.2 Onset and populations

CodeTraceBench labels steps as `incorrect` or `unuseful` \cite{li2026codetracer}. The onset $\tau$ is the first step labelled `incorrect`; `unuseful` labels are ignored. This operational definition differs from CodeTracer's error-critical step, "the earliest decision that triggers the downstream cascade" \cite[p.~14]{li2026codetracer}, which the dataset does not record. A run is in $S$ if it solved its task, in $F^+$ if it did not and has at least one `incorrect` step, and in $F^0$ if it did not and has none. A run in $S$ may contain `incorrect` steps; any alarm on it is still a false alarm. Runs in $F^0$ have no onset and are excluded from all metrics.

### 4.3 Alarm rule, outcomes, delay, and cost

Each run receives a tie-breaking variable $U \sim \mathrm{Unif}[0,1)$, generated deterministically from the seed and the run. The first alarm is $a = \min\{k : (s_k, U) > (h, u_h)\}$, with pairs compared lexicographically, and $a = 0$ if no step qualifies. The threshold pair $(h, u_h)$ is set per scaffold and per $\alpha \in \{0.05, 0.1\}$ on successful calibration runs (§5.3); if the calibration set has too few tasks ($n < 1/\alpha - 1$), then $h = +\infty$ and the scaffold raises no alarm. On a run in $F^+$, the first alarm is detected if $a \ge \tau$, premature if $0 < a < \tau$, and missed if $a = 0$. Premature alarms do not enter the false-alarm probability, which is measured on $S$ only. On detected runs, the delay is $a - \tau$, an empirical distribution over detected runs, not the expected delay of classical QCD. The cost on a run is the number of steps at which the LLM is called, up to the alarm or the end of the run, and its monetary equivalent (§5.4).

### 4.4 False-alarm probability

For each task $t$ with successful runs, let $n_t$ be the number of successful runs and $A_t$ the number of them with an alarm, over $m$ such tasks. The run-level PFA is $\sum_t A_t / \sum_t n_t$, and the task-weighted PFA is $\frac{1}{m}\sum_t A_t/n_t$. The task-weighted PFA estimates the guaranteed quantity: the probability of an alarm on a successful run of a task not used for training or calibration. The run-level PFA is reported without a guarantee, and PFA pooled over scaffolds is descriptive only.

### 4.5 Objective and guarantee

For each scaffold and each $\alpha$, the task-weighted PFA must not exceed $\alpha$; under this constraint the objective is to maximise the detection rate on $F^+$. The primary endpoint is the detection rate pooled over scaffolds at $\alpha = 0.1$; results at $\alpha = 0.05$ are secondary. The endpoint does not penalise delay: any alarm between $\tau$ and $T$ counts as a detection. Delay and cost are further axes of the trade-off.

**Guarantee.** Fix a scaffold, a level $\alpha \in (0,1)$, and a detector $g$ chosen independently of the calibration and test runs. Let the calibration set contain one successful run from each of $n$ tasks, with pairs $(M_i, U_i)$, $M_i = \max_k s_k$. Let $(M_{n+1}, U_{n+1})$ come from a successful run of a new task drawn in the same way, so that the $n+1$ pairs are exchangeable. Let $(h, u_h)$ be the $q$-th smallest calibration pair, $q = \lceil (n+1)(1-\alpha) \rceil$, with $h = +\infty$ if $q > n$. Then
$$P(a_{n+1} > 0) \le 1 - \frac{q}{n+1} \le \alpha,$$
over the calibration draw, the new run, and the tie-breaking variables. This follows from §2.2: a run alarms if and only if $(M, U) > (h, u_h)$, and the rank of the new pair among $n+1$ almost surely distinct exchangeable pairs is uniform. The guarantee is per scaffold, because scaffolds define steps differently; it uses one calibration run per task, because runs of the same task are clustered; and it is marginal, so it does not hold conditionally on a given calibration set \cite[§3.2]{angelopoulos2023} or for subgroups of tasks within a scaffold.
