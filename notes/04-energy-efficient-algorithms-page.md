---
title: "Chapter 4: Energy-Efficient Algorithms"
subtitle: "Algorithms and Sustainability · Lecture Notes · Winter 2026/27"
author: Kevin Buchin
affiliation: TU Dortmund University
copyright: "CC BY 4.0 ·"
date: "version of 14 December 2026"
---

Computing needs electricity, and the share of data centres in the world's electricity use is growing fast. Algorithms can help in two ways: by using less energy for the same work, and by using energy when it is clean. This chapter accompanies Lecture 8 (15 December), the lecture of the course on energy-efficient computing. It asks three questions, each with one algorithmic idea: *how fast* should a processor run, *when* should a device *sleep*, and *when* should flexible work be *done*? All three build on the basics of scheduling, which come first.

After working through Sections 4.1 to 4.6, you should be able to

- explain why energy is a resource of computation, and distinguish energy-aware from carbon-aware computing;
- describe scheduling problems in the three-field notation and prove simple scheduling rules optimal with exchange arguments;
- decide with interval densities whether jobs with release times and deadlines can be scheduled, and explain why earliest deadline first is optimal with preemption;
- run the YDS algorithm, explain why it minimizes the energy, and decide when running slower stops saving energy;
- define the competitive ratio, prove that the break-even strategy for ski rental is $(2 - 1/B)$-competitive and that no deterministic strategy is better, and apply this to switching devices off;
- schedule flexible jobs on time slots with different costs with a greedy algorithm, and explain why the problem becomes NP-hard without interruptions;
- analyze the reservation price for buying when prices arrive online, and explain what predictions add to online algorithms.

# 4.1 Energy as a computational resource

## Data centres and electricity

In 2024, data centres used about 415 TWh of electricity, about 1.5 % of the world's electricity consumption, and their use has grown by about 12 % per year since 2017. The International Energy Agency expects about 945 TWh in 2030, with artificial intelligence as the most important driver, and about 1,200 TWh in 2035 in its base case, with a range from 700 to 1,700 TWh across its scenarios [IEA 2025]. Two goals of the 2030 Agenda are directly concerned [United Nations 2015]:

- [7]{.sdg .s7} **Energy.** Target 7.3 asks to double the global rate of improvement in energy efficiency by 2030.
- [13]{.sdg .s13} **Climate.** Much of the world's electricity still comes from fossil fuels, so every kilowatt hour has a carbon footprint, and it depends on where and when the electricity is used.

Algorithms can pull two levers. **Energy-aware** computing uses less energy for the same work: it decides how fast to compute and when to sleep. **Carbon-aware** computing uses energy when and where it causes few emissions: it decides when, and where, to compute, guided by the *carbon intensity* of the electricity, in grams of CO₂ per kWh, or by its price. Carbon-aware computing may even use more energy, at a better time.

## Energy as a resource

The classical resources of algorithms are time and space. Around 2000, energy became a third one: processors could not get faster without overheating, a point that Intel reached in 2004, the "thermal wall" [Pruhs 2019]. Is there a theory of energy like the theory of running time? If every operation costs the same energy, energy is proportional to time, and there is nothing new. Physics gives a lower bound only for erasing information: erasing one bit costs at least $kT \ln 2$ [Landauer 1961]. But every computation can be made reversible [Bennett 1973], so in principle, no problem needs a positive amount of energy, and there are no energy classes like the time classes of complexity theory. Instead, the algorithmic questions are about *models of devices* and how to run them: at which speed, and when to switch them off. Which needs less energy, insertion sort or merge sort? With constant energy per operation, merge sort, like for the running time; on real hardware, memory accesses, caches, and the speed of the processor matter as well.

## A model for processors

A processor that runs at speed $s$ draws the power $P(s) = s^\alpha + \beta$. The *dynamic* power $s^\alpha$ grows quickly with the speed, with $\alpha \approx 3$: when the frequency is lowered, the voltage can be lowered as well, and the power falls roughly with the cube of the frequency. The *static* power $\beta$ is paid as long as the device is on. A job with the work $p$ takes the time $p/s$ at speed $s$ and uses the energy
$$E = \left(s^\alpha + \beta\right) \frac{p}{s} = p\, s^{\alpha - 1} + \beta \frac{p}{s}.$$
Without static power and with $\alpha = 3$, half speed needs a quarter of the energy, but takes twice as long. Modern processors change their speed (*dynamic voltage and frequency scaling*, DVFS), have several sleep states, and combine fast and efficient cores. For most of Section 4.3, $\beta = 0$; at its end, static power comes back.

# 4.2 Scheduling basics

## Jobs, machines, and objectives

::: definition
**Definition 4.1 (scheduling).** A *job* $j$ has a processing time $p_j$ and possibly a release time $r_j$, from which on it may run, a deadline $d_j$, and a weight $w_j$. A *schedule* assigns the jobs to times on the machines, at most one job per machine at a time. With *preemption*, a job may be interrupted and resumed later. In a schedule, job $j$ has the completion time $C_j$ and the lateness $L_j = C_j - d_j$.
:::

In the three-field notation of Graham et al. (1979), a problem is written as *machines* | *job characteristics* | *objective*. The machines are one machine (1), identical parallel machines (P), machines with different speeds (Q), or unrelated machines (R). The job characteristics list, for instance, release times ($r_j$) and preemption (pmtn). Common objectives are the makespan $C_{\max} = \max_j C_j$, the weighted sum of completion times $\sum w_j C_j$, and the maximum lateness $L_{\max} = \max_j L_j$. So $1 \mid\mid \sum C_j$ asks for an order of jobs on one machine with the smallest sum of completion times, and $1 \mid r_j, \text{pmtn} \mid L_{\max}$ for a preemptive schedule with release times and the smallest maximum lateness. The energy problem of Section 4.3 does not fit the classical notation exactly; in its spirit, it could be written as $1 \mid r_j, d_j, \text{pmtn} \mid E$ for one processor whose speed can change.

## Exchange arguments

::: theorem
**Theorem 4.1.** For $1 \mid\mid \sum C_j$, running the jobs in the order of their processing times, shortest first, is optimal.

*Proof.* Take an order in which a job $i$ runs directly before a job $j$ with $p_i > p_j$, and let $t$ be the time at which $i$ starts. Swapping $i$ and $j$ does not change the completion times of the other jobs. Before the swap, $C_i + C_j = (t + p_i) + (t + p_i + p_j)$; after it, the two jobs complete at $t + p_j$ and $t + p_j + p_i$. So the sum decreases by $p_i - p_j > 0$. Hence an optimal order, which exists since there are finitely many orders, has no such pair: it is sorted by processing time. [∎]{.qed}
:::

::: example
**Example 4.1.** Three jobs $a$, $b$, $c$ with processing times 3, 1, and 2 complete at 3, 4, and 6 in this order, with the sum 13. Shortest first, in the order $b$, $c$, $a$, they complete at 1, 3, and 6, with the sum 10 (Figure 4.1).
:::

![Figure 4.1: Example 4.1: the jobs in the given order and shortest first.](../lectures/figures/sched-spt-1.svg){width="62%"}

With weights, the same kind of exchange shows that the jobs should be sorted by $p_j / w_j$, smallest first [Smith 1956]: swapping two adjacent jobs changes $w_i C_i + w_j C_j$ by an amount that depends only on these two jobs. Working out this amount is a good exercise.

## Deadlines

For $1 \mid\mid L_{\max}$, sorting the jobs by deadline (*earliest due date*, EDD) is optimal [Jackson 1955], again by an exchange argument: if a job with a later deadline runs directly before one with an earlier deadline, swapping them does not increase the maximum lateness. With release times, the problem $1 \mid r_j \mid L_{\max}$ becomes strongly NP-hard [Lenstra et al. 1977]: sometimes the machine should wait for a job that has not been released yet, and deciding when to wait is hard. With preemption, waiting is never needed. *Earliest deadline first* (EDF) runs, at every moment, the available job with the earliest deadline, and interrupts it when a job with an earlier deadline is released. EDF is optimal for $1 \mid r_j, \text{pmtn} \mid L_{\max}$ [Horn 1974].

::: example
**Example 4.2.** Job A is released at time 0, takes 4 hours, and has the deadline 10; job B is released at time 1, takes 1 hour, and has the deadline 2. Without preemption, starting A at time 0 makes B late, since B then finishes at 5. Waiting until B is released and done works here: A then finishes at 6. With preemption, EDF runs A in $[0, 1]$, B in $[1, 2]$, and A again in $[2, 5]$.
:::

## Can all deadlines be met?

::: definition
**Definition 4.2 (density).** For an interval $[a, b]$, let $J(a, b)$ be the set of jobs that have to run inside it, those with $a \leq r_j$ and $d_j \leq b$. The *density* of $[a, b]$ is
$$\delta(a, b) = \frac{1}{b - a} \sum_{j \in J(a, b)} p_j.$$
:::

::: theorem
**Theorem 4.2.** On one machine with preemption, all deadlines can be met if and only if no interval has a density greater than 1. In this case, EDF meets all deadlines.

*Proof.* If an interval has a density greater than 1, its jobs cannot be done inside it. Conversely, suppose that EDF misses a deadline, and let $j$ be a job that is not finished at its deadline $b = d_j$. Let $a$ be the last time before $b$ at which the machine is idle or runs a job with a deadline later than $b$; if there is no such time, let $a$ be the earliest release time. From $a$ to $b$, EDF never idles and only runs jobs with deadlines of at most $b$. Each of these jobs, and $j$ as well, was released at $a$ or later: otherwise it would have been available just before $a$, and EDF would have run it there. So the machine works on jobs of $J(a, b)$ during the whole interval, and $j \in J(a, b)$ still has work left at $b$. The jobs in $J(a, b)$ have more than $b - a$ units of work, and the density of $[a, b]$ is greater than 1. [∎]{.qed}
:::

::: example
**Example 4.3.** Four jobs, written as (release time, deadline, processing time): J1 (0, 8, 4), J2 (2, 6, 6), J3 (5, 10, 3), and J4 (9, 12, 2). The interval $[2, 6]$ contains J2 with 6 units of work in 4 units of time (Figure 4.2): its density is $3/2$, so the deadlines cannot all be met. A processor that can run faster needs at least speed $3/2$, and with this constant speed, EDF meets all deadlines, since every density is at most $3/2$. But does it need this speed all the time?
:::

![Figure 4.2: Example 4.3: the windows of the four jobs; the interval [2, 6] has density 3/2.](../lectures/figures/deadline-jobs-1.svg){width="62%"}

# 4.3 How fast? Speed scaling

## The problem

A processor can run at any speed $s \geq 0$ and then draws the power $s^\alpha$, for some $\alpha > 1$. Each job $j$ has a release time $r_j$, a deadline $d_j$, and the work $p_j$; at speed $s$, it takes the time $p_j / s$. Preemption is allowed. A schedule chooses, for every time $t$, a speed $s(t)$ and the job that runs. It is *feasible* if every job gets its work done within its window $[r_j, d_j]$, and its energy is $\int s(t)^\alpha \, dt$. The task is to find a feasible schedule with minimum energy [Yao et al. 1995].

## The YDS algorithm

The algorithm of Yao, Demers, and Shenker (1995), called YDS after its authors, repeats three steps until no job is left:

1. Find an interval $[a, b]$ with maximum density $\delta$.
2. Run the jobs of $J(a, b)$ in $[a, b]$ at speed $\delta$, by EDF.
3. Remove these jobs, and remove the interval $[a, b]$ from the time axis: release times and deadlines inside $[a, b]$ move to $a$, and later times move $b - a$ earlier.

Instead of compressing the time axis, one can also block $[a, b]$ and count only the time that is not blocked yet when computing densities. Candidate intervals start at a release time and end at a deadline, so a round checks $O(n^2)$ intervals. Sorting the jobs by deadline once and sweeping the end of the interval for every start computes the work of all candidates in $O(n^2)$ time; with at most $n$ rounds, YDS takes $O(n^3)$ time.

::: example
**Example 4.4.** We run YDS on the jobs of Example 4.3 (Figure 4.3). In round 1, the interval $[2, 6]$ has density $3/2$; for comparison, $[0, 8]$ has $10/8$, $[0, 10]$ has $13/10$, and $[0, 12]$ has $15/12$. So J2 runs at speed $3/2$ in $[2, 6]$. In round 2, the interval $[0, 10]$, without the blocked $[2, 6]$, contains J1 and J3 with 7 units of work in 6 units of free time: density $7/6$, while J1 alone has $4/4 = 1$ in $[0, 8]$. EDF runs J1 in $[0, 2]$ and from 6 to about 7.43, and J3 from there until 10. In round 3, J4 runs at speed 1 in $[10, 12]$. For $\alpha = 3$, the energy is
$$4 \cdot \left(\tfrac{3}{2}\right)^3 + 6 \cdot \left(\tfrac{7}{6}\right)^3 + 2 \cdot 1^3 = 13.5 + 9.53 + 2 = \tfrac{901}{36} \approx 25.0.$$
Running at the maximum density $3/2$ whenever it works, the processor does the 15 units of work with the energy $15 \cdot (3/2)^2 = 33.75$, so YDS saves about a quarter. The average speed $15/12$ for the whole time would need even less energy, but it misses the deadline of J2.
:::

![Figure 4.3: Example 4.4: the speeds chosen by YDS: 3/2 in [2, 6], 7/6 for J1 and J3, and 1 for J4.](../lectures/figures/yds-step-3.svg){width="60%"}

## Why YDS is optimal

::: theorem
**Lemma 4.3 (convexity).** Doing the work $W$ within a time interval of length $L$ needs at least the energy $L \cdot (W/L)^\alpha$, and exactly this energy at the constant speed $W/L$.

*Proof.* The function $x \mapsto x^\alpha$ is convex and increasing for $x \geq 0$. By Jensen's inequality, $\frac{1}{L} \int s(t)^\alpha \, dt \geq \left(\frac{1}{L} \int s(t) \, dt\right)^\alpha \geq (W/L)^\alpha$ for every speed function that does at least the work $W$ in the interval. [∎]{.qed}
:::

::: theorem
**Theorem 4.4 [Yao et al. 1995].** YDS computes a feasible schedule with minimum energy.

*Proof idea.* In every round, the jobs of the densest interval fit at speed $\delta$: by Theorem 4.2, scaled by $\delta$, since no part of the interval is denser. Now let $[a, b]$ be the interval of the first round. Every feasible schedule must do the work of $J(a, b)$ within $[a, b]$, so by Lemma 4.3, it spends at least $(b - a)\, \delta^\alpha$ there, exactly as much as YDS. One shows further that some optimal schedule runs only the jobs of $J(a, b)$ during $[a, b]$, at the constant speed $\delta$: work of other jobs inside $[a, b]$ would raise the speed there above $\delta$, while it can be done outside at a speed of at most $\delta$, and lower speeds are cheaper. Then the rest of the instance, with $[a, b]$ removed, is a smaller instance of the same problem, and induction over the rounds finishes the proof. The details are in Yao et al. (1995). [∎]{.qed}
:::

**Online.** In practice, jobs arrive over time, and a schedule must be chosen without knowing the future jobs. The online algorithm AVR runs, at every time $t$, at the sum of the densities $p_j / (d_j - r_j)$ of all jobs whose windows contain $t$, and shares the speed among them. It needs at most $2^{\alpha - 1} \alpha^\alpha$ times the optimal energy, 108 for $\alpha = 3$ [Yao et al. 1995]. This worst case is far from typical, but peaks are expensive with a convex power function. In Example 4.4, the densities of J1, J2, and J3 add up to the speed 2.6 in $[5, 6]$, and AVR needs the energy 47.33 against 25.03 for YDS, about 1.89 times as much (Figure 4.4). The live demo on the course page runs both algorithms and lets you drag the windows of the jobs.

![Figure 4.4: The demo for Example 4.4: YDS (filled) and the online algorithm AVR (dashed); energy 25.03 against 47.33.](../lectures/figures/energy-yds.png){width="90%"}

## Slower is not always better

With static power, the energy per unit of work at speed $s$ is $e(s) = s^{\alpha - 1} + \beta / s$. Its derivative $(\alpha - 1) s^{\alpha - 2} - \beta / s^2$ vanishes at
$$s^* = \left(\frac{\beta}{\alpha - 1}\right)^{1/\alpha},$$
and below $s^*$, running slower costs more energy, since the static power is paid for longer. If YDS asks for a speed below $s^*$, it is better to run at $s^*$ and to sleep in the time gained, provided that sleeping costs nothing: *race to idle*. For $\alpha = 3$ and $\beta = 0.5$, $s^* = 0.25^{1/3} \approx 0.63$ (Figure 4.5). Should a phone compute fast and then sleep, or slowly all the time? It depends on its static power, and on how deep and how cheaply it can sleep. Waking up usually does cost energy, and when to sleep is the question of Section 4.4.

![Figure 4.5: Energy per unit of work against speed, without static power and with β = 0.5; with static power, the best speed is s* ≈ 0.63.](../lectures/figures/race-to-idle.svg){width="55%"}

**Other objectives.** Without deadlines, a natural goal is to minimize the total flow time, the sum of the times from the release of each job to its completion, plus the energy. Pruhs (2019) listed this problem as open and guessed that it can be solved in polynomial time. Antoniadis et al. (2026) showed that it is NP-hard, already without weights; for a given order of completion, it can be solved in polynomial time.

# 4.4 When to sleep? Online algorithms

## Ski rental

You go skiing for the first time, for a number of days that you do not know in advance. Renting skis costs 50 € per day, buying them 500 €. Every morning, you decide whether to rent once more or to buy. If you knew the number of days $n$, you would buy if $n \geq 10$ and rent otherwise, and pay $\min(50n, 500)$ €. Without knowing $n$, every strategy can turn out badly: buying at once costs 500 € even if you ski only once, and renting forever costs $50n$ €, arbitrarily more than 500 €. The same structure appears whenever a one-time cost competes with a running cost: switching a device off, buying a season ticket, keeping a server running.

::: definition
**Definition 4.3 (competitive ratio).** An *online algorithm* makes its decisions as the input arrives, without knowing the rest of the input, and cannot undo them. An online algorithm $A$ for a minimization problem is *$c$-competitive* if
$$\text{cost}_A(I) \leq c \cdot \text{OPT}(I)$$
for every input $I$, where $\text{OPT}(I)$ is the cost of an optimal *offline* solution, which knows the whole input in advance.
:::

The ratio compares with the optimum for the same input, not with an absolute bound, since some inputs are expensive for everyone: it measures the price of not knowing the future. Some texts allow an additive constant, $\text{cost}_A(I) \leq c \cdot \text{OPT}(I) + b$. For ski rental, this would make buying at once 1-competitive, since $500 \leq \text{OPT}(I) + 450$ for every input, which says nothing. Here, the definition has no additive constant. Buying at once is 10-competitive: it pays 500 €, and the optimum pays at least 50 €, for a single day of skiing.

## Rent, then buy

::: theorem
**Theorem 4.5.** Let renting cost 1 per day and buying cost $B$, for an integer $B \geq 1$. The *break-even* strategy, which rents on days 1 to $B - 1$ and buys on day $B$, is $(2 - 1/B)$-competitive. No deterministic online strategy has a smaller competitive ratio.

*Proof.* If you ski for $n < B$ days, the break-even strategy pays $n$, which is optimal. If $n \geq B$, it pays $B - 1 + B = 2B - 1$, against $\text{OPT} = B$: the ratio is $2 - 1/B$. For the lower bound, note that a deterministic strategy is determined by the day $k$ on which it buys, $k = \infty$ if it never buys. The adversary ends the season on day $k$, right after the purchase. The strategy then pays $k - 1 + B$, and $\text{OPT} = \min(k, B)$. For $k \leq B$, the ratio is $(k - 1 + B)/k = 1 + (B - 1)/k \geq 2 - 1/B$; for $k > B$, it is $(k - 1 + B)/B \geq 2$. A strategy that never buys pays $n$ against $B$ for long seasons and is not competitive at all. [∎]{.qed}
:::

::: example
**Example 4.5.** For 50 € per day and 500 €, $B = 10$. The break-even strategy rents for 9 days and buys on day 10. Its worst case is a season of exactly 10 days: 950 € against 500 €, a ratio of $1.9 = 2 - 1/10$ (Figure 4.6).
:::

![Figure 4.6: Example 4.5: the cost of the break-even strategy and of the optimum, against the number of days.](../lectures/figures/ski-rental.svg){width="55%"}

**Randomization.** A randomized strategy buys on a random day. Against an adversary that fixes the length of the season in advance, without seeing the random choices, buying on day $i \in \{1, \ldots, B\}$ with probability proportional to $(1 - 1/B)^{B - i}$, later days being more likely, has the expected competitive ratio $1/(1 - (1 - 1/B)^B)$: about 1.54 for $B = 10$, tending to $e/(e - 1) \approx 1.58$ as $B$ grows, and for large $B$, no randomized strategy is better [Karlin et al. 1994]. Rent-or-buy problems were first analyzed in this way by Karlin et al. (1988).

## Power-down

An idle device can stay on and pay its idle power $P$, or it can go to sleep and pay the energy $\beta$ to wake up when the next job arrives. The length of the idle period is not known in advance. Staying on is renting, and going to sleep is buying. The break-even strategy sleeps after the time $\beta / P$, when the energy spent idling equals the wake-up energy. On an idle period of length $x$, it pays $Px$ if $x < \beta / P$, and $2\beta$ otherwise, against $\min(Px, \beta)$ for the optimum: it is 2-competitive, and as in Theorem 4.5, no deterministic strategy is better. A randomized strategy achieves $e/(e - 1)$ again [Karlin et al. 1994].

Real devices make this decision all the time. For every sleep state of a processor core, Linux knows its *target residency*: how long the core must stay in the state, including the time to enter it, to save more energy than in a shallower state, a break-even time. The idle governor predicts how long the core will be idle and picks the deepest state whose target residency fits [Linux kernel documentation]. SSDs switch to low-power states after timeouts, and so do displays and network chips. With several sleep states, deeper states save more power but cost more to wake up from; following the lower envelope of the states gives constant competitive ratios [Irani et al. 2003].

::: example
**Example 4.6.** The power-down demo simulates 60 random idle periods, 30 % of them long, with the wake-up energy $\beta = 10$ J (Figure 4.7). Compared with the offline optimum, never sleeping uses 3.29 times the energy, sleeping at once 2.02 times, the break-even strategy 1.50 times, and the randomized strategy 1.58 times. On these inputs, break-even stays far below its worst case of 2, and the randomized strategy, with its better worst case, is not better on average. An adversary that makes every idle period just longer than the break-even time drives break-even to 2.00 and the randomized strategy to 1.58.
:::

![Figure 4.7: The power-down demo on 60 random idle periods: energy of each strategy against the offline optimum. The idle periods are random, not measured.](../lectures/figures/energy-power.png){width="90%"}

## Many servers

A data centre can switch servers on and off according to the load, called *right-sizing*. Let $x_t$ be the number of servers on at time $t$. Running them costs the energy $F_t(x_t)$ for the load at time $t$, a convex function of $x_t$, and switching costs $\beta \, |x_t - x_{t-1}|$. The loads arrive online, and this is *online convex optimization with switching costs*. Lin et al. (2013) gave a 3-competitive algorithm, lazy capacity provisioning, and Bansal et al. (2015) a 2-competitive one; they also showed that no deterministic algorithm is better than 1.86-competitive.

With $d$ types of servers, $x_t$ is a vector in $\mathbb{R}^d$. Chasing convex functions in dimension $d$ reduces to *chasing convex bodies* in dimension $d + 1$: in every step, a convex set arrives, and the algorithm must move to a point of it, paying the distance moved. Friedman and Linial (1993) conjectured that this problem admits an algorithm whose competitive ratio depends only on $d$, and Pruhs (2019) still listed it as an open problem. Bubeck et al. proved the conjecture with the ratio $2^{O(d)}$ (arXiv, November 2018; STOC 2019); soon after, Argue et al. (2019) and Sellke (2019) improved the ratio to $O(\min(d, \sqrt{d \log T}))$ and to $d$, with the Steiner point of a convex body. A geometric idea solves an energy problem.

## Several machines

One of the oldest analyses of an online algorithm concerns scheduling [Graham 1966]. Jobs arrive one by one and must be assigned at once to one of $m$ identical machines; the goal is to minimize the makespan. *List scheduling* assigns every job to a machine with the least load.

::: theorem
**Theorem 4.6 [Graham 1966].** List scheduling is $(2 - 1/m)$-competitive.

*Proof.* Let $P$ be the total processing time, and let job $\ell$ finish last, at the makespan $C$. When $\ell$ was assigned, the least loaded machine had a load of at most $(P - p_\ell)/m$, the average of the other jobs. So $C \leq (P - p_\ell)/m + p_\ell = P/m + (1 - 1/m)\, p_\ell$. The optimum is at least $P/m$, since some machine has at least the average load, and at least $p_\ell$. Hence $C \leq \text{OPT} + (1 - 1/m)\, \text{OPT} = (2 - 1/m)\, \text{OPT}$. [∎]{.qed}
:::

# 4.5 When to compute? Flexible jobs and varying costs

## The model

Google delays flexible batch jobs by up to a day to hours with cleaner electricity: day-ahead forecasts of the carbon intensity limit the capacity available for flexible jobs in each hour and cluster [Radovanović et al. 2021]. Wiesner et al. (2021) estimate how much such shifting in time can save in Germany, Great Britain, France, and California. A simple model of the problem: time is divided into *slots* $1, \ldots, T$, slot $t$ has the cost $c_t$ (a price, or grams of CO₂), and job $j$ needs $p_j$ slots within its window $[r_j, d_j]$. The model assumes that the costs do not depend on our decisions. This fails when many flexible loads shift to the same hours: then these hours are no longer cheap or clean, and the grid gets new peaks.

## With interruptions: cheapest slots first

If jobs may be interrupted, every job needs a set of $p_j$ slots in its window, and different jobs need different slots. Call a set $S$ of slots *feasible* if its slots can be assigned to units of work such that every slot gets its own unit, of a job whose window contains the slot. The greedy algorithm considers the slots in the order of their costs, cheapest first, and adds a slot to $S$ if $S$ remains feasible, until all $\sum_j p_j$ units of work have a slot.

::: example
**Example 4.7.** Seven slots cost 2, 1, 3, 5, 8, 4, and 6. Job A needs one slot in slots 1 to 3, and job B two slots in slots 3 to 7 (Figure 4.8). The greedy algorithm takes slot 2 (cost 1), which A can use. Slot 1 (cost 2) could only be used by A, which already has a slot, so it is skipped. Slot 3 (cost 3) goes to B, and so does slot 6 (cost 4). The total cost is $1 + 3 + 4 = 8$, the optimum.
:::

![Figure 4.8: Example 4.7: the slots taken by the greedy algorithm; slot 1 is skipped.](../lectures/figures/slots-3.svg){width="62%"}

::: theorem
**Theorem 4.7.** If all jobs can be scheduled, the greedy algorithm finds a feasible set of $\sum_j p_j$ slots with minimum total cost.

*Proof.* The feasible sets of slots are the independent sets of a *transversal matroid*: subsets of feasible sets are feasible, and if $S$ and $S'$ are feasible and $|S| < |S'|$, some slot of $S' \setminus S$ can be added to $S$, by an augmenting path in the bipartite graph of slots and units of work. The sets of $\sum_j p_j$ slots that we look for are the largest feasible sets, the bases of this matroid. For every matroid and all costs, the greedy algorithm that takes the elements in the order of their costs, as long as the set stays independent, finds a cheapest basis [Edmonds 1971]. [∎]{.qed}
:::

Whether a set of slots is feasible can be tested with EDF on the chosen slots, as in Theorem 4.2, or with a bipartite matching; the whole problem is also a minimum-cost flow from jobs to slots. Assigning every job its own cheapest slots would not work, since two jobs may want the same slot.

## Without interruptions

If every job must run in consecutive slots, one job is easy: trying every position of its window takes $O(T)$ time with a running sum. Several jobs make the problem hard, even when the costs change only a few times, as for time-of-use tariffs, where a day consists of a few periods with fixed prices [Fang et al. 2016; Chen et al. 2021].

::: theorem
**Theorem 4.8.** Scheduling jobs without interruption on one machine at minimum cost is NP-hard, even if the costs take only the values 0 and 1 and change only twice, provided that the costs are given as periods of constant cost. Moreover, no polynomial-time algorithm approximates the minimum cost within any factor, unless P = NP.

*Proof.* We reduce from Partition: given positive integers $a_1, \ldots, a_n$ with the sum $2B$, can they be split into two halves with the sum $B$ each? Create jobs of the lengths $a_1, \ldots, a_n$, all with the window $[0, 2B + 1]$, and let the costs be 0 in $[0, B]$ and $[B + 1, 2B + 1]$ and 1 in between. If the numbers can be split, the jobs of the two halves fill the two cheap periods exactly, at cost 0. Conversely, in a schedule with cost 0, no job runs in $[B, B + 1]$, so every job lies in one of the two periods, and each period holds jobs with a total length of at most $B$; since the total is $2B$, both hold exactly $B$. An approximation algorithm with any factor must find a schedule of cost 0 whenever one exists, and would decide Partition. [∎]{.qed}
:::

If all slots are listed one by one, the number of slots in this reduction is not polynomial in the size of the numbers. The same idea with many cheap periods and 3-Partition, which is NP-hard even for small numbers, shows that the problem stays NP-hard then. With a single valley of cheap slots, a "sunny day", the problem can be solved in polynomial time, while more valleys make it hard [Chen and Zhang 2019]. This is the difference between charging an electric car, which can pause, and running a machine that must not stop. For instances of practical size, dynamic programming over time for a few jobs, or integer programming, works well.

::: example
**Example 4.8.** Eleven slots form two valleys of five free slots each, separated by a forbidden slot, and four jobs have the lengths 3, 2, 4, and 1 (Figure 4.9). They can all run at cost 0: 3 and 2 in one valley, 4 and 1 in the other.
:::

![Figure 4.9: Example 4.8: two valleys of five free slots; the jobs 3 and 2 fill one, the jobs 4 and 1 the other.](../lectures/figures/blocks-partition-1.svg){width="62%"}

## Without a forecast: the reservation price

So far, the costs were known in advance. Now suppose that a job needs a single slot before a deadline, and the prices arrive one by one, each between known bounds $L$ and $U$ with $0 < L \leq U$. A price must be accepted or rejected when it arrives, and the last price must be accepted if none was before. The *reservation price* strategy accepts the first price of at most $\sqrt{LU}$.

::: theorem
**Theorem 4.9 [El-Yaniv et al. 2001].** The reservation price strategy is $\sqrt{U/L}$-competitive, and no deterministic online strategy is better.

*Proof.* If some price is at most $\sqrt{LU}$, the strategy accepts the first such price and pays at most $\sqrt{LU}$, and the optimum pays at least $L$: the ratio is at most $\sqrt{LU}/L = \sqrt{U/L}$. Otherwise, all prices are above $\sqrt{LU}$: the optimum pays more than $\sqrt{LU}$, the strategy pays the last price, at most $U$, and the ratio is less than $U/\sqrt{LU} = \sqrt{U/L}$. For the lower bound, consider a deterministic strategy and prices that fall slowly from $U$. If the strategy accepts a price $x$, the next price is $L$, and the ratio is $x/L$. If it waits for prices below some $x$, the prices stay just above $x$ until the deadline, where the last price is $U$, and the ratio is about $U/x$. Since $\max(x/L, U/x) \geq \sqrt{U/L}$ for every $x$, no strategy is better. [∎]{.qed}
:::

For example, with prices between 4 and 36 ct/kWh, the reservation price is $\sqrt{4 \cdot 36} = 12$ ct/kWh, with the guarantee $\sqrt{36/4} = 3$. Like ski rental, this is a decision between waiting and acting now without knowing the future. Lechowicz et al. (2023) extend it to jobs that need $k$ slots and pay for every start and stop, the *online pause and resume* problem, with carbon-aware load shifting as an application; double thresholds are optimal among deterministic algorithms there. The guarantee depends on $L > 0$. On sunny and windy days, wholesale electricity prices in Germany can be zero or negative, and then $\sqrt{U/L}$ says nothing: forecasts and predictions are needed.

# 4.6 Outlook

## Predictions

Online algorithms assume nothing about the future, and forecasts of prices, loads, and idle times are often quite good. *Learning-augmented* algorithms use a prediction but stay safe: they should be close to optimal if the prediction is good (*consistency*) and still bounded if it is bad (*robustness*). For ski rental with a predicted number of days, Purohit et al. (2018) choose a trust parameter $\lambda \in (0, 1]$: if the prediction says at least $B$ days, buy on day $\lceil \lambda B \rceil$, otherwise on day $\lceil B / \lambda \rceil$. This strategy is $(1 + \lambda)$-consistent and $(1 + 1/\lambda)$-robust: full trust ($\lambda$ close to 0) gives almost the optimum for good predictions, and $\lambda = 1$ is the break-even strategy. Speed scaling [Bamas et al. 2020] and power management with several sleep states [Antoniadis et al. 2021] have such algorithms as well.

## A critical look

Shifting computation in time and space is not as effective in practice as in simple models: with real constraints on capacity, latency, and the length of jobs, the carbon savings of shifting cloud workloads are limited and far from ideal, and simple policies achieve most of them [Sukprasert et al. 2024]. More fundamentally, efficiency lowers the cost of every task and can increase the total use, the *rebound effect* (or Jevons paradox). An algorithm that needs less energy per task reduces emissions only if we do not simply compute more.

| question | model | algorithm | guarantee |
|---|---|---|---|
| How fast? | deadlines, power $s^\alpha$ | YDS (densest interval first) | optimal |
| When to sleep? | idle periods, wake-up energy | break-even | $< 2$; randomized $\approx 1.58$ |
| When to compute? | slot costs, windows | cheapest slots first | optimal |
| | without interruption | | NP-hard |
| | prices arrive online | reservation price | $\sqrt{U/L}$ |

: Table 4.1: The three questions of this chapter.

**The chapter in one paragraph.** Energy-efficient algorithms decide how fast to compute, when to sleep, and when to compute. The tools come from scheduling, exchange arguments and interval densities, and from online algorithms, competitive analysis and adversaries. The same questions arise for processors, data centres, electric cars, and farms: is the load interruptible (easy) or not (hard)? Are the costs known (offline) or not (online), and is there a forecast?

# 4.7 Check your understanding

1. Give two jobs for which running at the constant average speed misses a deadline.

    <details>
    <summary>Answer</summary>
    A with the window $[0, 1]$ and work 2, and B with the window $[0, 4]$ and work 2. The average speed is $4/4 = 1$, but A needs speed 2 in $[0, 1]$. YDS runs A at speed 2 in $[0, 1]$ and B at speed $2/3$ in $[1, 4]$.
    </details>

2. Prove that sorting by deadline is optimal for $1 \mid\mid L_{\max}$.

    <details>
    <summary>Answer</summary>
    Let job $i$ run directly before job $j$, with $d_i > d_j$, and let both together end at time $T$. Before the swap, the larger of the two latenesses is at least $L_j = T - d_j$, since $j$ ends at $T$. After the swap, $i$ ends at $T$ with lateness $T - d_i < T - d_j$, and $j$ ends earlier than before. So the maximum lateness of the two does not increase, and the other jobs are not affected. Repeated swaps turn every optimal order into the order by deadline without increasing $L_{\max}$.
    </details>

3. In Example 4.4, why is the interval $[0, 12]$ not chosen in the first round, although it contains all the work?

    <details>
    <summary>Answer</summary>
    Its density is $15/12 = 1.25$, less than $3/2$ for $[2, 6]$. Running everything at 1.25 would miss the deadline of J2, which needs 6 units of work between 2 and 6. YDS takes the densest interval first because it constrains the speed the most.
    </details>

4. For $\alpha = 3$ and static power $\beta = 2$, which speed minimizes the energy per unit of work? Should a job with work 1 and a window of length 2 run at speed 1/2?

    <details>
    <summary>Answer</summary>
    $s^* = (\beta / (\alpha - 1))^{1/3} = 1$. At speed 1/2, the energy is $1 \cdot (1/2)^2 + 2/(1/2) = 4.25$; at speed 1, it is $1 + 2 = 3$, plus the cost of sleeping in the remaining time. If sleeping is cheap, run at speed 1 and sleep.
    </details>

5. Why is buying on day 10 the best deterministic strategy for renting skis at 50 € per day or buying them for 500 €?

    <details>
    <summary>Answer</summary>
    The adversary stops skiing right after you buy. Buying on day $k \leq 10$ gives the ratio $(50(k - 1) + 500)/(50k) = 1 + 9/k \geq 1.9$, and buying on day $k \geq 10$ gives $(50(k - 1) + 500)/500 \geq 1.9$. Only $k = 10$ achieves 1.9.
    </details>

6. Why is the competitive ratio defined without an additive constant in this chapter?

    <details>
    <summary>Answer</summary>
    With an additive constant, ski rental becomes trivial: buying at once pays 500, which is at most $\text{OPT} + 450$ for every input, so it would be 1-competitive. In problems where the optimum is bounded, an additive constant can hide all the difficulty.
    </details>

7. A Wi-Fi chip draws 0.5 W when idle and needs 2 J to wake up from sleep. When should it go to sleep, and what does this guarantee?

    <details>
    <summary>Answer</summary>
    After $\beta / P = 2 / 0.5 = 4$ seconds of idling. On every idle period, it then uses at most twice the energy of the best decision in hindsight: at most $2 + 2 = 4$ J for periods longer than 4 seconds, against 2 J.
    </details>

8. A job needs two of four slots with the costs 5, 1, 4, and 2. Which slots should it use, with and without interruption?

    <details>
    <summary>Answer</summary>
    With interruption, the two cheapest slots, 2 and 4, with cost 3. Without interruption, it needs two consecutive slots: 1 and 2 cost 6, 2 and 3 cost 5, and 3 and 4 cost 6, so slots 2 and 3, with cost 5.
    </details>

9. Why does the greedy algorithm of Theorem 4.7 fail when jobs must not be interrupted?

    <details>
    <summary>Answer</summary>
    Without interruption, a job needs a block of consecutive slots, and cheap slots need not be adjacent: in Question 8, the two cheapest slots, 2 and 4, do not form a block. The choice of one block also restricts the blocks of the other jobs. The problem is NP-hard (Theorem 4.8), so no greedy rule is always optimal, unless P = NP.
    </details>

10. With prices between 4 and 36 ct/kWh, which reservation price should you choose, and what does it guarantee? What happens if prices can be negative?

    <details>
    <summary>Answer</summary>
    $\sqrt{4 \cdot 36} = 12$ ct/kWh, with the guarantee $\sqrt{36/4} = 3$. If prices can be zero or negative, the lower bound $L$ is not positive, the ratio to the optimum is not meaningful, and no threshold gives a guarantee of this kind; forecasts or predictions are needed.
    </details>

11. Does a more efficient algorithm always reduce emissions?

    <details>
    <summary>Answer</summary>
    No. It reduces the energy per task, but cheaper computing can increase the amount of computing (the rebound effect), and shifting to clean hours helps only as long as not everybody shifts to the same hours. The total effect depends on how much we compute and when.
    </details>

# References

::: refs
- Antoniadis, A., Coester, C., Eliáš, M., Polak, A., Simon, B. (2021). Learning-augmented dynamic power management with multiple states via new ski rental bounds. *Advances in Neural Information Processing Systems (NeurIPS 2021)*.
- Antoniadis, A., Graafsma, D., Hoeksma, R., Vlasiou, M. (2026). Refining the complexity landscape of speed scaling: hardness and algorithms. *Symposium on Theoretical Aspects of Computer Science (STACS 2026)*, LIPIcs.
- Argue, C. J., Gupta, A., Guruganesh, G., Tang, Z. (2019). Chasing convex bodies with linear competitive ratio. arXiv:1905.11877.
- Bamas, E., Maggiori, A., Rohwedder, L., Svensson, O. (2020). Learning augmented energy minimization via speed scaling. *Advances in Neural Information Processing Systems (NeurIPS 2020)*.
- Bansal, N., Gupta, A., Krishnaswamy, R., Pruhs, K., Schewior, K., Stein, C. (2015). A 2-competitive algorithm for online convex optimization with switching costs. *Approximation, Randomization, and Combinatorial Optimization (APPROX 2015)*, 96–109.
- Bennett, C. H. (1973). Logical reversibility of computation. *IBM Journal of Research and Development* 17(6), 525–532.
- Bubeck, S., Lee, Y. T., Li, Y., Sellke, M. (2019). Competitively chasing convex bodies. *ACM Symposium on Theory of Computing (STOC 2019)*.
- Chen, B., Zhang, X. (2019). Scheduling with time-of-use costs. *European Journal of Operational Research* 274(3), 900–908.
- Chen, L., Megow, N., Rischke, R., Stougie, L., Verschae, J. (2021). Optimal algorithms for scheduling under time-of-use tariffs. *Annals of Operations Research* 304, 85–107.
- Edmonds, J. (1971). Matroids and the greedy algorithm. *Mathematical Programming* 1, 127–136.
- El-Yaniv, R., Fiat, A., Karp, R. M., Turpin, G. (2001). Optimal search and one-way trading online algorithms. *Algorithmica* 30(1), 101–139.
- Fang, K., Uhan, N. A., Zhao, F., Sutherland, J. W. (2016). Scheduling on a single machine under time-of-use electricity tariffs. *Annals of Operations Research* 238(1), 199–227.
- Friedman, J., Linial, N. (1993). On convex body chasing. *Discrete & Computational Geometry* 9, 293–321.
- Graham, R. L. (1966). Bounds for certain multiprocessing anomalies. *Bell System Technical Journal* 45(9), 1563–1581.
- Graham, R. L., Lawler, E. L., Lenstra, J. K., Rinnooy Kan, A. H. G. (1979). Optimization and approximation in deterministic sequencing and scheduling: a survey. *Annals of Discrete Mathematics* 5, 287–326.
- Horn, W. A. (1974). Some simple scheduling algorithms. *Naval Research Logistics Quarterly* 21(1), 177–185.
- IEA (2025). *Energy and AI*. International Energy Agency, Paris.
- Irani, S., Shukla, S., Gupta, R. (2003). Online strategies for dynamic power management in systems with multiple power-saving states. *ACM Transactions on Embedded Computing Systems* 2(3), 325–346.
- Jackson, J. R. (1955). Scheduling a production line to minimize maximum tardiness. Research Report 43, Management Science Research Project, UCLA.
- Karlin, A. R., Manasse, M. S., McGeoch, L. A., Owicki, S. (1994). Competitive randomized algorithms for nonuniform problems. *Algorithmica* 11(6), 542–571.
- Karlin, A. R., Manasse, M. S., Rudolph, L., Sleator, D. D. (1988). Competitive snoopy caching. *Algorithmica* 3, 79–119.
- Landauer, R. (1961). Irreversibility and heat generation in the computing process. *IBM Journal of Research and Development* 5(3), 183–191.
- Lechowicz, A., Christianson, N., Zuo, J., Bashir, N., Hajiesmaili, M., Wierman, A., Shenoy, P. (2023). The online pause and resume problem. *Proceedings of the ACM on Measurement and Analysis of Computing Systems* 7(3), 45.
- Lenstra, J. K., Rinnooy Kan, A. H. G., Brucker, P. (1977). Complexity of machine scheduling problems. *Annals of Discrete Mathematics* 1, 343–362.
- Lin, M., Wierman, A., Andrew, L. L. H., Thereska, E. (2013). Dynamic right-sizing for power-proportional data centers. *IEEE/ACM Transactions on Networking* 21(5), 1378–1391.
- Linux kernel documentation. CPU idle time management. <https://docs.kernel.org/admin-guide/pm/cpuidle.html>
- Pruhs, K. (2019). Green computing algorithmics. In *Computing and Software Science*, LNCS 10000, 161–183.
- Purohit, M., Svitkina, Z., Kumar, R. (2018). Improving online algorithms via ML predictions. *Advances in Neural Information Processing Systems (NeurIPS 2018)*.
- Radovanović, A., et al. (2021). Carbon-aware computing for datacenters. arXiv:2106.11750.
- Sellke, M. (2019). Chasing convex bodies optimally. arXiv:1905.11968.
- Smith, W. E. (1956). Various optimizers for single-stage production. *Naval Research Logistics Quarterly* 3(1–2), 59–66.
- Sukprasert, T., Souza, A., Bashir, N., Irwin, D., Shenoy, P. (2024). On the limitations of carbon-aware temporal and spatial workload shifting in the cloud. *European Conference on Computer Systems (EuroSys 2024)*.
- United Nations (2015). *Transforming our world: the 2030 Agenda for Sustainable Development*. Resolution A/RES/70/1.
- Wiesner, P., Behnke, I., Scheinert, D., Gontarska, K., Thamsen, L. (2021). Let's wait awhile: how temporal workload shifting can reduce carbon emissions in the cloud. *ACM/IFIP Middleware Conference (Middleware 2021)*.
- Yao, F., Demers, A., Shenker, S. (1995). A scheduling model for reduced CPU energy. *IEEE Symposium on Foundations of Computer Science (FOCS 1995)*, 374–382.
:::

# License

These notes are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Suggested attribution: "Kevin Buchin, Algorithms and Sustainability, Lecture Notes, TU Dortmund University, CC BY 4.0". All figures, including the images of the demos, are own work under CC BY 4.0. The examples are constructed, and the idle periods of the power-down simulation are random, not measured. The numbers on data centres are taken from the IEA report *Energy and AI* (2025). The colors of the Sustainable Development Goals are used for orientation only; these notes are not endorsed by the United Nations. Not covered by the license: the TU Dortmund logo and the Decker software and its themes.
