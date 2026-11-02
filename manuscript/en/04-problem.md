## 4 Problem Formulation

This section defines the data unit, change point, alarm rule, outcomes, and constraint shared by every detector in the paper.

### 4.1 Runs, steps, and online detection

A run $r$ is one attempt by an agent, i.e., a scaffold with a backbone model, at one task, recorded as one trajectory. Its steps are numbered $k = 1, \dots, T$, where a step is one agent action together with the observation returned by the environment. Each run belongs to one of four scaffolds: mini-SWE-agent and SWE-agent \cite{yang2024sweagent}, Terminus2 \cite{merrill2026terminalbench}, and OpenHands \cite{wang2025openhands}.

Detection is online. After step $k$ the detector emits a statistic $s_k = g(x, z_1, \dots, z_k)$, where $x$ is the task statement and $z_j$ is step $j$. The function $g$ may not use labels, the outcome, or metadata such as $T$. Evaluation replays recorded runs; we do not simulate stopping a run after an alarm.

The form of $g$ is otherwise unrestricted. It covers the tier-1 CUSUM statistic $s_k = W_k$, the LLM score $s_k = p_k$ (detector L), the two-step minimum $s_k = \min(p_{k-1}, p_k)$ (L2), and the gated statistic of the cascade, $s_k = p_k$ if $W_k \ge \gamma$ and $s_k = -1$ otherwise ($C_\gamma$). For the guarantee in §4.5, $g$ must be fixed independently of the calibration and test runs: the tier-1 model, the prompt, the LLM, and the gate level $\gamma$ may not be tuned on them.

### 4.2 Onset and populations

CodeTraceBench divides each trajectory into ordered stages and labels steps as `incorrect` or `unuseful` \cite{li2026codetracer}. The onset $\tau$ is the first step labelled `incorrect` across all stages; `unuseful` labels are ignored. This operational definition differs from CodeTracer's error-critical step, "the earliest decision that triggers the downstream cascade" \cite[p.~14]{li2026codetracer}, which the dataset does not record.

Each run belongs to one of three populations:

- $S$: the run solved its task;
- $F^+$: the run did not solve its task and has at least one step labelled `incorrect`;
- $F^0$: the run did not solve its task and has no step labelled `incorrect`.

Runs whose outcome is undetermined are excluded. A run in $S$ may contain `incorrect` steps; any alarm on it is still a false alarm, because the constraint protects runs that end in success. Runs in $F^0$ have no onset and are excluded from all metrics. Inclusion criteria and run counts are given in §6.

### 4.3 Alarm rule, outcomes, delay, and cost

Each run receives a tie-breaking variable $U \sim \mathrm{Unif}[0,1)$, generated deterministically from the seed and the run. The first alarm is
$$a = \min\{k : (s_k, U) > (h, u_h)\},$$
with pairs compared lexicographically, and $a = 0$ if no step qualifies. The threshold pair $(h, u_h)$ is set separately for each scaffold and each $\alpha \in \{0.05, 0.1\}$ on successful calibration runs (§5.3). If the calibration set has too few tasks for the chosen $\alpha$ ($n < 1/\alpha - 1$, §4.5), then $h = +\infty$ and the scaffold raises no alarm.

On a run in $F^+$, the first alarm yields exactly one outcome:

- detected: $a \ge \tau$;
- premature: $0 < a < \tau$;
- missed: $a = 0$.

The three rates sum to one; the detection rate is the share of $F^+$ runs that are detected. Premature alarms are reported separately and do not enter the false-alarm probability, which is measured on $S$ only.

On detected runs, the detection delay is $a - \tau$, reported by median and interquartile range. This is an empirical distribution over detected runs, not the expected delay of classical QCD (§2.1).

The cost on a run is the number of steps at which the LLM is called, up to the alarm or the end of the run, and its monetary equivalent (§5.4). L and L2 call at every such step, $C_\gamma$ only at steps with an open gate, and tier 1 alone never.

### 4.4 False-alarm probability

For each task $t$ with successful runs, let $n_t$ be the number of successful runs and $A_t$ the number of them with an alarm; let $m$ be the number of such tasks. The run-level PFA is $\sum_t A_t / \sum_t n_t$, and the task-weighted PFA is $\frac{1}{m}\sum_t A_t/n_t$.

The task-weighted PFA estimates the guaranteed quantity: the probability of an alarm on a successful run obtained by drawing a task not used for training or calibration and then one of its successful runs. The run-level PFA is reported without a guarantee; in it, tasks with many successful runs carry more weight. PFA pooled over scaffolds is descriptive only.

### 4.5 Objective and guarantee

The constraint is that, for each scaffold and each $\alpha$, the task-weighted PFA does not exceed $\alpha$. Under this constraint the objective is to maximise the detection rate on $F^+$. The primary endpoint is the detection rate pooled over scaffolds at $\alpha = 0.1$; results at $\alpha = 0.05$ are secondary. The endpoint does not penalise delay: any alarm between $\tau$ and $T$ counts as a detection. Delay and cost are reported as further axes of the trade-off.

**Guarantee.** Fix a scaffold, a level $\alpha \in (0,1)$, and a detector $g$ chosen independently of the calibration and test runs. Let the calibration set contain one successful run from each of $n$ tasks, with pairs $(M_i, U_i)$, $M_i = \max_k s_k$, for $i = 1, \dots, n$. Let $(M_{n+1}, U_{n+1})$ come from a successful run of a new task drawn in the same way, so that the $n+1$ pairs are exchangeable. Let $(h, u_h)$ be the $q$-th smallest calibration pair in lexicographic order, $q = \lceil (n+1)(1-\alpha) \rceil$, with $h = +\infty$ if $q > n$. Then the new run raises an alarm with probability
$$P(a_{n+1} > 0) \le 1 - \frac{q}{n+1} \le \alpha,$$
where the probability is over the calibration draw, the new run, and the tie-breaking variables.

It follows from two facts in §2.2: a run alarms if and only if $(M, U) > (h, u_h)$, and the rank of the new pair among $n+1$ almost surely distinct exchangeable pairs is uniform. Section 5.3 states it for the cascade with fixed $\gamma$.

The guarantee is per scaffold because scaffolds define steps differently, so the distribution of $M$ differs across them; calibrating within each group gives a guarantee within each group \cite[§4.1, Proposition~1]{angelopoulos2023}. It uses one calibration run per task because runs of the same task are clustered and not exchangeable with a run of a new task. It is marginal: it does not hold conditionally on a given calibration set \cite[§3.2]{angelopoulos2023}, nor for subgroups of tasks within a scaffold, whose PFA may deviate from $\alpha$.
