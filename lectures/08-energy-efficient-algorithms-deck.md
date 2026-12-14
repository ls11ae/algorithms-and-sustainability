---
title: Algorithms and Sustainability
subtitle: "Lecture 8: Energy-efficient algorithms: how fast, when to sleep, when to compute"
date: Tuesday, 15 December 2026
---

# Plan for today

1. Energy as a computational resource
2. Scheduling: the basics
3. How fast? Speed scaling with YDS
4. When to sleep? Online algorithms and ski rental
5. When to compute? Cheap slots, hard blocks, good prices
6. Outlook: predictions, and a critical look

::: notes
Block 3 has only this one lecture this year (8 December went to public transit, part 2), so today covers the whole block: three questions (how fast, when to sleep, when to compute) with one algorithmic idea each, and the scheduling basics they need. Many questions to the audience are marked in orange; they are part of the timing below.

Timing (60 planned minutes; lecture 7 needed 68.5 minutes up to its slide 22, about 1.1 times its plan; at 1.25 times the plan, about 75 minutes): 10:15 plan, block (slides 2–3) · 10:16 energy as a resource (slides 4–7) · 10:25 scheduling basics (slides 8–11) · 10:38 how fast: YDS (slides 12–16) · 10:53 when to sleep: online algorithms (slides 17–24) · 11:15 when to compute (slides 25–28) · 11:25 outlook, today in one slide, next steps (slides 29–31) · 11:30 end, 15 minutes buffer.

Checkpoints: YDS starts by 10:40 (otherwise slide 11 in two minutes); the online part starts by 10:55; ski rental and power-down are done by 11:25 at the latest. If time runs short, drop in this order: (1) slide 24 (many servers) in one sentence, (2) the randomised ski rental (only the number), (3) slide 27 (blocks) in one sentence, (4) slide 28 (reservation price) moves to the tutorial.
:::

# Block 3 · Energy-Efficient Computing {.section}

Today: the whole block in one lecture

# Quiz: data centres and electricity

[1 · Question]{.step}

Data centres run the cloud, streaming, and AI.

[What share of the world's electricity did data centres use in 2024?]{.ask}

::: quiz
- [ ] about 0.15 %
    - Ten times more: about 415 TWh.
- [x] about 1.5 %
    - About 415 TWh in 2024, according to the International Energy Agency.
- [ ] about 5 %
    - Less: about 1.5 %, but growing fast.
- [ ] about 15 %
    - Much less: about 1.5 %, but growing fast.
:::

::: notes
About 2 minutes; show of hands or phones. Answer on the next slide.
:::

# Two levers

- Data centres used **about 415 TWh** in 2024, about 1.5 % of the world's electricity
- **About 945 TWh** expected for 2030, driven mainly by AI
- **Less energy:** how fast to compute, when to sleep
- **Cleaner energy:** *when* to compute, while the sun shines and the wind blows

[Energy-aware or carbon-aware: what is the difference?]{.ask}

[IEA (2025), Energy and AI]{.source}

::: notes
About 2 minutes. IEA (2025): data centres used about 415 TWh in 2024 (around 1.5 % of global electricity consumption), growing by about 12 % per year since 2017; the base case expects about 945 TWh in 2030 and about 1,200 TWh in 2035 (700 to 1,700 TWh across the scenarios). AI is the most important driver. Check before the lecture: according to trade press, the IEA announced on 10 December 2026 that it will revise these projections.

Answer to the question: energy-aware means using less energy; carbon-aware means using energy when it causes few emissions (low carbon intensity, g CO₂ per kWh), which can even mean using more energy at a better time. Today: the first two questions are about less energy, the third about cleaner energy.
:::

# Energy as a computational resource

- Time and space are the classical resources; energy became the scarce one around 2000
- **Big-O for energy?** Constant energy per operation: energy = time, nothing new
- **Landauer (1961):** only erasing information must cost energy, but every computation can be made reversible (Fredkin gate)
- So: no energy classes like TIME$(n^2)$; instead, **models of the hardware**

[Insertion sort or merge sort: which one needs less energy?]{.ask}

[Pruhs (2019), Green computing algorithmics]{.source}

::: notes
About 2 minutes. Pruhs (2019): time became the dominant resource around 1970, energy around 2000 (Intel's "thermal wall" in 2004: chips could not get faster without overheating). Landauer's principle: erasing one bit costs at least kT ln 2; reversible gates (Fredkin gate: controlled swap, universal) lose no information, and every computation can be made reversible (with some overhead), so there is no lower bound on the energy of a problem. Therefore the theory of energy looks different from the theory of time and space: it is about models of devices and how to run them.

Answer to the question: "it depends", which is the point. With constant energy per operation, merge sort (energy proportional to time); with real hardware, memory accesses, cache misses and the speed of the processor matter. Today: the speed and the sleep states of processors.
:::

# A model for processors

- Speed $s$, power $P(s) = s^\alpha + \beta$: **dynamic** power $s^\alpha$ with $\alpha\approx3$, **static** power $\beta$
- Work $w$ at speed $s$: time $w/s$, dynamic energy $w\,s^{\alpha-1}$
- Processors can change speed (DVFS), sleep, and come in fast and efficient cores

[Half speed: how much dynamic energy? (lecture 1)]{.ask}

::: notes
About 1.5 minutes. Recap of the warm-up quiz of lecture 1: with α = 3, half speed gives a quarter of the dynamic energy, but the job takes twice as long. "Cube-root rule": dynamic power grows roughly with the cube of the frequency (frequency and voltage go down together). Static power is paid as long as the device is on; the only way to save it is to switch off. Fast and efficient cores: ARM big.LITTLE, performance and efficiency cores in Apple and Intel processors. For the first part of today β = 0; slide 16 brings β back.
:::

# Scheduling: jobs, machines, objectives

[2 · Scheduling]{.step}

- Job $j$: release time $r_j$, processing time $p_j$, deadline $d_j$, weight $w_j$
- Machines: one (1), identical (P), different speeds (Q), unrelated (R); **preemption** allowed or not
- Objectives: makespan $C_{\max}$, $\sum w_j C_j$, maximum lateness $L_{\max}$, energy
- Notation $\alpha \mid \beta \mid \gamma$: $\;1\,||\sum C_j$, $\;1 \mid r_j, \mathit{pmtn} \mid L_{\max}$, $\;P\,||\,C_{\max}$

[Batch jobs with release times and deadlines on one speed-scalable processor, minimum energy: how would you write it?]{.ask}

[Graham, Lawler, Lenstra, Rinnooy Kan (1979)]{.source}

::: notes
About 2.5 minutes. The three fields: machine environment | job characteristics | objective. C_j is the completion time of job j, L_j = C_j − d_j its lateness. Answer: something like 1 | r_j, d_j, pmtn | E (energy); speed scaling is not part of the classical notation, but the spirit is the same. Purpose of this part: the vocabulary and two proof ideas (exchange arguments, interval densities) that the rest of today needs; useful for any project that schedules flexible loads.
:::

# Shortest first: an exchange argument

::: {.r-stack}
![Three jobs a, b, c with processing times 3, 1, 2 in the given order: completion times 3, 4, 6, sum 13](figures/sched-spt-0.svg){.nocap height="250px"}

![The same jobs, shortest first: b, c, a with completion times 1, 3, 6, sum 10](figures/sched-spt-1.svg){.fragment .nocap height="250px"}
:::

- $1\,||\sum C_j$: **shortest processing time first** is optimal
- Proof: if a longer job runs right before a shorter one, swapping them lowers $\sum C_j$ by the difference
- With weights: order by $p_j/w_j$ (Smith 1956)

[Which order minimises the sum of completion times?]{.ask}

::: notes
About 2.5 minutes. Ask before the click. Swap argument: jobs i and j adjacent, i first, p_i > p_j; all other completion times stay the same, C_i + C_j goes from (t + p_i) + (t + p_i + p_j) to (t + p_j) + (t + p_j + p_i), a decrease by p_i − p_j > 0. So an optimal schedule has no such pair: it is sorted. Weighted (Smith's ratio rule): the swap changes the sum by w_j p_i − w_i p_j, so sort by p_j/w_j. The same technique proves the next slide.
:::

# Deadlines: earliest deadline first

- $1\,||\,L_{\max}$: order by deadline, **EDD** (Jackson 1955), again by exchange
- With release times and **without** preemption: strongly NP-hard
- With **preemption**: always run the available job with the earliest deadline, **EDF**: optimal (Horn 1974)

[Job A: from time 0, 4 hours, deadline 10. Job B: from time 1, 1 hour, deadline 2. What goes wrong without preemption?]{.ask}

[Lenstra, Rinnooy Kan, Brucker (1977)]{.source}

::: notes
About 2.5 minutes. Answer: without preemption, starting A at 0 makes B late (finished at 5 instead of 2); waiting until B is done means doing nothing in [0, 1] and finishing A at 6, which is fine here, but in general deciding when to wait is what makes 1 | r_j | L_max NP-hard (reduction from 3-Partition). With preemption: A in [0, 1], B in [1, 2], A in [2, 5]: both on time. Exchange argument for EDD: if a job with a later deadline runs right before one with an earlier deadline, swapping does not increase the maximum lateness.
:::

# Can all deadlines be met?

::: {.r-stack}
![Four jobs: J1 from 0 to 8 with work 4, J2 from 2 to 6 with work 6, J3 from 5 to 10 with work 3, J4 from 9 to 12 with work 2](figures/deadline-jobs-0.svg){.nocap height="330px"}

![The interval [2, 6] contains J2 with work 6 in 4 time units: density 3/2](figures/deadline-jobs-1.svg){.fragment .nocap height="330px"}
:::

- With preemption, EDF meets all deadlines if and only if no interval $[a,b]$ contains more work than fits: **density** $= \frac{\text{work of the jobs inside } [a,b]}{b-a} \le 1$

[Speed 1: can these four jobs meet their deadlines? Which speed would they need?]{.ask}

::: notes
About 2.5 minutes. "Inside" means r_j ≥ a and d_j ≤ b: these jobs have to be done in [a, b]. The condition is necessary (obvious) and sufficient (EDF never idles while work is waiting, and if EDF misses a deadline, there is an interval whose work exceeds its length: a Hall-type argument). Answer: no; [2, 6] contains J2 with work 6 in 4 time units (density 3/2). With a processor that can run faster, the smallest constant speed that meets all deadlines is the maximum density, here 3/2. But do we need that speed all the time? Next: YDS.
:::

# Speed scaling: the YDS algorithm

[3 · How fast?]{.step}

Meet all deadlines with minimum energy, power $s^\alpha$. Repeat:

1. Find the interval $[a,b]$ with **maximum density**
2. Run its jobs at exactly this speed, by EDF
3. Block the interval, remove its jobs, and continue with the rest

[Yao, Demers, Shenker (1995)]{.source}

::: notes
About 2 minutes. After blocking, the free time inside an interval counts only the time that is not blocked yet (the original paper removes the interval and compresses the time axis, which is the same). Running time: candidate intervals start at a release time and end at a deadline, O(n²) per round, n rounds: O(n³) naively; faster implementations exist.
:::

# YDS, step by step

::: {.r-stack}
![Four jobs: J1 from 0 to 8 with work 4, J2 from 2 to 6 with work 6, J3 from 5 to 10 with work 3, J4 from 9 to 12 with work 2](figures/yds-step-0.svg){.nocap height="450px"}

![Round 1: interval [2, 6] has density 6/4 = 3/2; J2 runs at speed 3/2](figures/yds-step-1.svg){.fragment .nocap height="450px"}

![Round 2: interval [0, 10] without the blocked [2, 6]: work 4 + 3 = 7 in 6 time units, speed 7/6 for J1 and J3](figures/yds-step-2.svg){.fragment .nocap height="450px"}

![Round 3: J4 in the remaining free time [10, 12] at speed 1](figures/yds-step-3.svg){.fragment .nocap height="450px"}
:::

::: notes
About 4 minutes; three clicks. Before the second click, ask: "Which interval is the densest now?" Round 1: [2, 6] with J2: 6/4 = 1.5; [0, 8] with J1, J2: 10/8 = 1.25; [0, 10] with J1–J3: 13/10 = 1.3; [0, 12]: 15/12 = 1.25. Round 2 (free time outside [2, 6]): [0, 10] contains J1 and J3: 7 units of work in 2 + 4 = 6 free time units: 7/6 ≈ 1.17; [0, 8]: J1 alone 4/4 = 1. EDF: J1 (deadline 8) in [0, 2] and [6, 7.43], J3 in [7.43, 10]. Round 3: J4 in [10, 12]: 2/2 = 1. Energy with α = 3: 13.5 + 9.53 + 2 = 901/36 ≈ 25.0.
:::

# YDS, live

**Step**: one round of YDS; **drag** the ends of a job; **online: AVR** runs every job at its own density. [Why does AVR need more energy?]{.ask}

<iframe class="demo wide" data-src="../static/energy-demo/index.html?ui=compact&amp;modes=0&amp;mode=yds&amp;k=0" title="Interactive YDS: rounds of the algorithm on four jobs, with draggable release times and deadlines, and the online AVR speed profile for comparison"></iframe>

![YDS on the four jobs: speed 3/2 for J2 in [2, 6], 7/6 for J1 and J3, 1 for J4; energy with power s³: YDS 25.03, the online AVR (dashed) 47.33](figures/energy-yds.png){.demo-print .wide .nocap}

::: notes
About 2 minutes; skip if late (slide 13 shows the same rounds). Answer: AVR adds up the densities of overlapping jobs (here up to 2.6 in [5, 6]), and with a convex power function peaks are expensive: energy 47.33 against 25.03 (×1.89). Yao, Demers and Shenker (1995) showed that AVR is at most 2^(α−1) α^α times optimal (108 for α = 3); this worst case is far from typical. Dragging: release times and deadlines snap to whole time units.
:::

# Why YDS is optimal

- **Convexity:** a fixed amount of work in a fixed time is cheapest at constant speed
- The densest interval needs **at least** its density on average, in every schedule
- So run exactly at that speed there; the rest is a smaller instance of the same problem
- Saving here: **25.0** instead of 33.75 for everything at the top speed 3/2

[Why not run at the average speed 15/12 all the time?]{.ask}

::: notes
About 2 minutes. Answer: J2 needs 6 units of work between 2 and 6, so the speed there must average at least 1.5; constant speed 1.25 misses J2's deadline (it would use 15 · 1.25² ≈ 23.4 energy units, less than YDS, but it is not feasible). Top speed: 15 units of work at speed 1.5 cost 15 · 1.5² = 33.75 (feasible with EDF, idle in between); YDS saves about 26 %. The full proof shows that in an optimal schedule the speed in the densest interval is constant and equal to the density, and that no job outside the interval runs inside it.
:::

# Slower is not always better

![Energy per unit of work against speed: without static power it falls towards speed 0; with static power 0.5 it has a minimum at speed 0.63](figures/race-to-idle.svg){.nocap height="360px"}

- Energy per unit of work: $s^{\alpha-1} + \beta/s$, smallest at $s^* = \left(\frac{\beta}{\alpha-1}\right)^{1/\alpha}$
- If YDS says "slower than $s^*$": run at $s^*$ and sleep: **race to idle**

[Phone: fast and then sleep, or slowly all the time?]{.ask}

::: notes
About 2 minutes. With α = 3 and β = 0.5: s* = 0.25^(1/3) ≈ 0.63. Answer: it depends on the static power and on how deep the phone can sleep; with high static power, race to idle wins. Research news: without deadlines, minimising total flow time plus energy on one speed-scalable processor was open since at least 2015 (Pruhs 2019 listed it as a top open problem and guessed that it is polynomial); Antoniadis, Graafsma, Hoeksma and Vlasiou (STACS 2026) showed that it is NP-hard, already for unit weights and arbitrary sizes; with a given completion order it becomes polynomial.
:::

# Online algorithms {.section}

[4 · When to sleep?]{.step}

Deciding without knowing the future

# Ski rental

- You go skiing for the first time, for an unknown number of days
- Renting skis costs **50 € per day**, buying them **500 €**
- Every morning you decide: rent once more, or buy

[What do you do? And what if you knew the number of days?]{.ask}

::: notes
About 2.5 minutes. Collect strategies: buy at once, always rent, rent for a while and then buy. With the number of days known: buy if it is at least 10, otherwise rent. The difficulty is the unknown future: online algorithms make decisions as the input arrives, without knowing what comes next, and cannot undo them. The same structure appears whenever a one-time cost competes with a running cost: switching a device off, buying a season ticket, keeping a server running.
:::

# Competitive ratio

- **Online** algorithm $A$: decides as the input arrives
- $A$ is **$c$-competitive** if $\text{cost}_A(I) \le c \cdot \text{OPT}(I)$ for **every** input $I$
- $\text{OPT}$: the best decision that knows the whole input in advance

[Buying on the first day: which ratio?]{.ask}

::: quiz
- [ ] 2
    - Ski only one day: 500 € against 50 €.
- [ ] 5
    - Ski only one day: 500 € against 50 €.
- [x] 10
    - Ski only one day: 500 € against 50 €.
- [ ] unbounded
    - That is always renting: skiing $n$ days costs $50n$ against at most 500.
:::

::: notes
About 2.5 minutes. Why compare with OPT and not with an absolute bound? An absolute bound says nothing on inputs that are expensive for everyone; the ratio measures the price of not knowing the future. No additive constant here: with cost_A ≤ c · OPT + b, buying at once would satisfy 500 ≤ OPT + 450 and be "1-competitive". Always renting: n days cost 50n against min(50n, 500), unbounded ratio. Regret (an additive measure) is the other common yardstick in online learning.
:::

# Rent, then buy

::: columns-1-1
::: col
![Cost of renting for 50 euro per day and buying on day 10 (500 euro) against the optimum, which knows the number of days: worst case 950 against 500 from 10 days on](figures/ski-rental.svg){.nocap height="430px"}
:::

::: col
- **Break-even:** rent until the rent paid would reach the price, then buy: rent 9 days, buy on day 10
- Worst case: ski exactly 10 days: $950$ against $500$
- Ratio $1.9 = 2 - \frac{1}{10}$; for any price: less than **2**
:::
:::

::: notes
About 2.5 minutes. If you ski d < 10 days, you pay exactly the optimum 50d. From day 10 on, you pay 450 + 500 = 950 against OPT = 500. For a price of B days of rent the ratio is 2 − 1/B, below 2 for every price. Next: can anyone do better?
:::

# Nobody does better

- **The adversary** stops skiing right after you buy
- Buy on day $k$: you pay $50(k-1) + 500$, the optimum $\min(50k, 500)$: ratio at least $1.9$ for every $k$
- **Randomised:** buy on a random day (later days more likely): $\approx 1.54$ here, $\frac{e}{e-1} \approx 1.58$ for large prices

[What does the adversary do?]{.ask}

[Karlin, Manasse, Rudolph, Sleator (1988); Karlin, Manasse, McGeoch, Owicki (1994)]{.source}

::: notes
About 3.5 minutes. Ask the question before showing the first line. Lower bound for deterministic strategies: a deterministic strategy is "buy on day k" for some k (or never). The adversary skis exactly k days. For k ≤ 10: (50k + 450)/(50k) = 1 + 9/k ≥ 1.9; for k ≥ 10: (50(k − 1) + 500)/500 ≥ 1.9. So break-even is optimal among deterministic strategies. Randomised: against an adversary who fixes the number of days in advance (oblivious), buying on day i with probability proportional to (1 − 1/B)^(B−i) gives expected ratio 1/(1 − (1 − 1/B)^B): 1/(1 − 0.9^10) ≈ 1.54 for B = 10, tending to e/(e − 1) ≈ 1.58. Skip the derivation; the point is that randomisation helps against a worst case.
:::

# Power-down is ski rental

- Idle device: stay **on** (pay idle power, "rent") or **sleep** (pay the wake-up energy, "buy")
- Break-even: sleep once the idle energy equals the wake-up energy: at most **2 ×** optimal
- **Processor cores:** for each sleep state, Linux knows its "target residency", the break-even time, and predicts the idle time
- **SSDs:** sleep after a timeout

[Which devices around you do this?]{.ask}

[Linux kernel documentation, CPU idle time management]{.source}

::: notes
About 3 minutes. Linux cpuidle: the target residency of a state is "the minimum time the hardware must spend in the given state, including the time needed to enter it, in order to save more energy than it would save by entering one of the shallower idle states". The governor (menu or TEO) predicts how long the core will be idle and picks the deepest state whose target residency fits: power-down with several states and predictions, many times per second. SSDs (NVMe): the Linux driver sends the drive to a lower-power state after a timeout that grows with the drive's entry and exit latencies; in 2016 this saved nearly 1 W on a laptop; in 2017 the deepest state got a timeout of at least 6 s because vendors were "nervous"; in 2021 shorter timeouts were proposed because the old ones wasted power. The old example, hard disks spinning down, is rare today, but the problem is everywhere. Answers from the audience: phone and laptop displays, Wi-Fi, servers, cars with start-stop systems.
:::

# Power-down, simulated

60 random idle periods, waking up costs β = 10 J: **▶ Run**, then the slider or the **adversary**. [Which strategy would you build into a laptop?]{.ask}

<iframe class="demo wide" data-src="../static/energy-demo/index.html?ui=compact&amp;modes=0&amp;mode=power" title="Interactive simulation of power-down strategies: idle periods one by one, total energy of each strategy against the offline optimum"></iframe>

![Power-down on 60 random idle periods (30 % long): offline optimum 298 J, never sleep ×3.29, sleep at once ×2.02, sleep after β ×1.50, randomised ×1.58](figures/energy-power.png){.demo-print .wide .nocap}

::: notes
About 2 minutes. The idle periods are random (exponential, mean 3 s for short and 40 s for long ones, fixed seed), not measured. Points: (1) on typical inputs break-even is far better than its guarantee 2; (2) the randomised strategy (sleep after a random time with density e^(x/β)/(β(e−1)) on [0, β]) has the better worst case e/(e−1) ≈ 1.58 but is not better on these inputs; (3) adversary: every period lasts just over β: break-even pays 2β instead of β (×2.00), randomised ×1.58. Predictions (slide 29) try to get the best of both.
:::

# Many servers

- Data centre: number of servers on, $x_t$; switching costs $|x_t - x_{t-1}|$, energy $F_t(x_t)$ for the load
- **Online convex optimisation:** 2-competitive for one type of server
- Several types: **convex body chasing**, a conjecture from 1993, still open in Pruhs's survey; proved by Bubeck, Lee, Li, Sellke (STOC 2019); ratio $O(d)$ with the Steiner point

[Lin, Wierman, Andrew, Thereska (2013); Bansal et al. (2015); Friedman, Linial (1993); Argue et al., Sellke (2019)]{.source}

::: notes
About 1.5 minutes; first to go if late (one sentence: "the same idea for a whole data centre leads to online convex optimisation"). Right-sizing: with x_t servers handling load L_t at the most efficient speed, F_t(x) = x((L_t/x)^α + β) is convex. Lin et al.: 3-competitive (lazy capacity provisioning); Bansal et al. (APPROX 2015): 2-competitive, and no algorithm better than 1.86. Several server types: x_t lives in R^d; chasing convex functions in dimension d reduces to chasing convex bodies in dimension d + 1. Friedman and Linial (1993) conjectured an f(d)-competitive algorithm; Pruhs (2019) still listed it as the top open problem; Bubeck, Lee, Li, Sellke (arXiv November 2018, STOC 2019) proved it with ratio 2^O(d); Argue, Gupta, Guruganesh, Tang and Sellke (both 2019) got O(min(d, √(d log T))) and d with the Steiner point of a convex body. A nice example of a geometric idea solving an energy problem.
:::

# When to compute?

[5 · When to compute?]{.step}

- Google delays flexible batch jobs, within 24 hours, to hours with cleaner electricity, using day-ahead forecasts
- How much can shifting in time save? (Wiesner et al. 2021)
- **Model:** time slots with costs $c_t$ (price, or grams of CO₂), jobs with windows $[r_j, d_j]$ and $p_j$ slots each

[What could go wrong if every data centre shifts to the same hours?]{.ask}

[Radovanović et al. (2021); Wiesner et al. (2021)]{.source}

::: notes
About 1.5 minutes. Google's carbon-intelligent computing system (Radovanović et al.) limits the hourly capacity for flexible jobs per cluster using day-ahead forecasts of carbon intensity ("virtual capacity curves"). Wiesner et al. (Middleware 2021) analyse the potential of temporal shifting in Germany, Great Britain, France and California. Answer: if everybody shifts to the same hours, those hours are no longer clean or cheap (the price or the marginal emissions change), and the grid gets new peaks. The model is the same for a farm, a heat pump, or an electric car: flexible loads with windows.
:::

# Cheapest slots first

::: {.r-stack}
![Two jobs: A needs one slot in slots 1 to 3, B needs two slots in slots 3 to 7; slot costs 2, 1, 3, 5, 8, 4, 6](figures/slots-0.svg){.nocap height="375px"}

![Cheapest first: slot 2 with cost 1, A can use it](figures/slots-1.svg){.fragment .nocap height="375px"}

![Slot 1 with cost 2: only A could use it, and A already has a slot: skip it](figures/slots-2.svg){.fragment .nocap height="375px"}

![Slots 3 and 6 with costs 3 and 4 for B: total cost 8, the optimum](figures/slots-3.svg){.fragment .nocap height="375px"}
:::

- Greedy: take slots by cost, **if all jobs can still meet their deadlines** (the test of slide 11); optimal

[Which slots would you take?]{.ask}

::: notes
About 2.5 minutes; ask before the clicks. Preemption is allowed (a job may use any of its slots). Why optimal: the sets of slots that can be used without making a job miss its deadline form a matroid (a transversal matroid: slots matched to units of work), and for a matroid the greedy algorithm finds a cheapest basis (Edmonds 1971); details in the additional material. The feasibility test is EDF on the chosen slots. Naive "every job takes its own cheapest slots" can conflict when two jobs want the same slot. Equivalent: a min-cost flow from jobs to slots.
:::

# Jobs that cannot be interrupted

::: {.r-stack}
![Eleven slots: two valleys of five slots with cost 0, separated by one slot with infinite cost; jobs of length 3, 2, 4, 1](figures/blocks-partition-0.svg){.nocap height="300px"}

![Solution: 3 and 2 in the first valley, 4 and 1 in the second](figures/blocks-partition-1.svg){.fragment .nocap height="300px"}
:::

- One job: try every window, $O(T)$
- Several jobs: NP-hard, even with two prices; one valley of cheap slots: polynomial

[Chen, Zhang (2019); Chen et al. (2021); Fang et al. (2016)]{.source}

[Can all jobs run at cost 0?]{.ask}

::: notes
About 2 minutes. Reduction from Partition: numbers a_1, …, a_n with sum 2B become jobs of these lengths; two valleys of B free slots, separated by an expensive slot; cost 0 is possible iff the numbers split into two halves with equal sum. So scheduling without interruption under time-varying prices is NP-hard, even with only two prices (0 and ∞), and not approximable within a constant factor (Fang et al. 2016; Chen et al. 2021). Chen and Zhang (2019): with at most one valley of cheap slots (one sunny day) polynomial, with more valleys hard. With interruptions (previous slide) it is easy: the difference between charging a car and running a machine that must not stop. For larger instances in practice: dynamic programming over time for few jobs, or integer programming.
:::

# Without a forecast: a reservation price

- One slot needed before a deadline; prices arrive one by one, between $L$ and $U$
- Take the first price at most $\sqrt{LU}$ (or the last slot): ratio $\sqrt{U/L}$, best possible
- Proof: taken early: $\le \sqrt{LU}$ against $\ge L$; never taken: OPT $> \sqrt{LU}$, we pay $\le U$

[Prices between 4 and 36 ct/kWh: which threshold, which guarantee?]{.ask}

[El-Yaniv, Fiat, Karp, Turpin (2001)]{.source}

::: notes
About 2 minutes; moves to the tutorial if late. Answer: √(4 · 36) = 12 ct/kWh, ratio √(36/4) = 3. Both cases give ratio at most √(U/L): √(LU)/L = U/√(LU) = √(U/L). No deterministic algorithm is better (El-Yaniv et al. 2001): the adversary drops the price to L right after you accept, or keeps it just above your threshold and ends with U. Like ski rental: wait or act now, without knowing the future. Extensions: k slots and switching costs, "pause and resume" (Lechowicz et al. 2023), with carbon-aware load shifting as application; additional material. If prices can be 0 or negative, L ≤ 0 and the guarantee breaks down: forecasts and predictions are needed.
:::

# Outlook: predictions, and a critical look

[6 · Outlook]{.step}

- **With predictions:** use a forecast, but stay safe: close to optimal if it is good (**consistent**), bounded if it is bad (**robust**)
- Ski rental, speed scaling, and power-down with sleep states all have such algorithms
- **But:** in practice, shifting saves much less than ideal (Sukprasert et al. 2024), and efficiency can raise use (**rebound**)

[Does a more efficient algorithm always reduce emissions?]{.ask}

[Purohit, Svitkina, Kumar (2018); Bamas et al. (2020); Antoniadis et al. (2021)]{.source}

::: notes
About 2 minutes. Algorithms with predictions: active research area since about 2018. Ski rental with a predicted number of days (Purohit et al., NeurIPS 2018): with trust λ in (0, 1), buy early (day ⌈λB⌉) if the prediction says at least B days, late (day ⌈B/λ⌉) otherwise: (1 + λ)-consistent and (1 + 1/λ)-robust. Speed scaling (Bamas, Maggiori, Rohwedder, Svensson, NeurIPS 2020); power management with several sleep states (Antoniadis, Coester, Eliáš, Polak, Simon, NeurIPS 2021). Critical look: Sukprasert et al. (EuroSys 2024): with real constraints the carbon savings of temporal and spatial shifting are "currently limited and far from ideal", and simple policies get most of them. Rebound (Jevons): cheaper computing invites more computing. Answer to the question: no; it saves energy per task, the total depends on how much we compute.
:::

# Today in one slide

| question | model | algorithm | guarantee |
|---|---|---|---|
| How fast? | deadlines, power $s^\alpha$ | YDS (densest interval first) | optimal |
| When to sleep? | idle times, wake-up cost | break-even | $< 2$, randomised $1.58$ |
| When to compute? | slot costs, windows | cheapest slots first | optimal |
| | without interruption | | NP-hard |
| | prices arrive online | reservation price | $\sqrt{U/L}$ |

::: notes
About 1 minute. The scheduling basics (exchange arguments, EDF, densities) carry all three questions. Useful for projects that schedule flexible loads: is the load interruptible (easy) or not (hard)? Are the prices known (offline) or not (online), and is there a forecast?
:::

# Next steps

- **Today, 14:15, OH14 E02:** exercises on scheduling, YDS, ski rental and cheap slots, and your projects
- **22 December to 6 January:** no lectures or tutorials
- **Tuesday, 12 January:** block 4, algorithmic fairness

::: notes
Closing sentence: energy-efficient algorithms decide how fast, when to sleep and when to compute; the tools come from scheduling and online algorithms, and the same questions arise for processors, data centres, cars and farms.
:::

# Additional material {.section}

For self-study and the tutorial

# Why the greedy is optimal: matroids

- Units of work, each with a window; a set of slots is **independent** if its slots can be given to different units in their windows
- These sets form a **matroid** (a transversal matroid): subsets of independent sets are independent, and a smaller independent set can always be extended from a larger one
- For a matroid, "cheapest element first, if still independent" finds a cheapest basis (Edmonds 1971)
- Independence test: EDF on the chosen slots

# Scheduling on several machines (from last year)

- $m$ identical machines; jobs arrive one by one; minimise the makespan
- **Greedy** (least loaded machine): $\left(2-\tfrac1m\right)$-competitive
- Proof idea: the last job starts by $(\text{total} - p_{\text{last}})/m$; add $p_{\text{last}}$; compare with OPT $\ge$ total$/m$ and OPT $\ge p_{\text{last}}$

[Graham (1966)]{.source}

# Several sleep states, pause and resume

- **Several sleep states:** deeper states save more but cost more to wake up; the lower envelope of the states gives constant competitive ratios (Irani, Shukla, Gupta 2003), with predictions Antoniadis et al. (2021)
- **Pause and resume:** a job needs $k$ of $T$ slots, prices arrive online, every start and stop costs; double thresholds are optimal among deterministic algorithms (Lechowicz et al. 2023)

# Check your understanding

1. Give two jobs for which constant average speed misses a deadline.
2. Why is "buy on day 10" the best deterministic strategy for rent 50 € and price 500 €?
3. A job needs two of the slots with costs 5, 1, 4, 2. Which ones, with and without interruption?
4. Reservation price and guarantee for prices between 4 and 36 ct/kWh?

## Possible answers {.fragment .info}

1\. A: $[0,1]$, work 2; B: $[0,4]$, work 2: average speed 1, but A needs 2. 2. The adversary stops right after you buy: day 10 gives 1.9, every other day more. 3. Slots 2 and 4 (cost 3); without interruption slots 2 and 3 (cost 5). 4. $\sqrt{4\cdot36}=12$ ct/kWh, ratio $\sqrt{36/4}=3$.

# References (1)

::: refs
- Antoniadis, A., Coester, C., Eliáš, M., Polak, A., Simon, B. (2021). Learning-augmented dynamic power management with multiple states via new ski rental bounds. *NeurIPS 2021*.
- Antoniadis, A., Graafsma, D., Hoeksma, R., Vlasiou, M. (2026). Refining the complexity landscape of speed scaling: hardness and algorithms. *STACS 2026*, LIPIcs.
- Argue, C. J., Gupta, A., Guruganesh, G., Tang, Z. (2019). Chasing convex bodies with linear competitive ratio. arXiv:1905.11877.
- Bamas, E., Maggiori, A., Rohwedder, L., Svensson, O. (2020). Learning augmented energy minimization via speed scaling. *NeurIPS 2020*.
- Bansal, N., Gupta, A., Krishnaswamy, R., Pruhs, K., Schewior, K., Stein, C. (2015). A 2-competitive algorithm for online convex optimization with switching costs. *APPROX 2015*, 96–109.
- Bubeck, S., Lee, Y. T., Li, Y., Sellke, M. (2019). Competitively chasing convex bodies. *STOC 2019*.
- Chen, B., Zhang, X. (2019). Scheduling with time-of-use costs. *European Journal of Operational Research* 274(3), 900–908.
- Chen, L., Megow, N., Rischke, R., Stougie, L., Verschae, J. (2021). Optimal algorithms for scheduling under time-of-use tariffs. *Annals of Operations Research* 304, 85–107.
- Edmonds, J. (1971). Matroids and the greedy algorithm. *Mathematical Programming* 1, 127–136.
- El-Yaniv, R., Fiat, A., Karp, R. M., Turpin, G. (2001). Optimal search and one-way trading online algorithms. *Algorithmica* 30(1), 101–139.
- Fang, K., Uhan, N. A., Zhao, F., Sutherland, J. W. (2016). Scheduling on a single machine under time-of-use electricity tariffs. *Annals of Operations Research* 238(1), 199–227.
:::

# References (2)

::: refs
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
- Lechowicz, A., Christianson, N., Zuo, J., Bashir, N., Hajiesmaili, M., Wierman, A., Shenoy, P. (2023). The online pause and resume problem. *Proc. ACM Meas. Anal. Comput. Syst.* 7(3), 45.
:::

# References (3)

::: refs
- Lenstra, J. K., Rinnooy Kan, A. H. G., Brucker, P. (1977). Complexity of machine scheduling problems. *Annals of Discrete Mathematics* 1, 343–362.
- Lin, M., Wierman, A., Andrew, L. L. H., Thereska, E. (2013). Dynamic right-sizing for power-proportional data centers. *IEEE/ACM Transactions on Networking* 21(5), 1378–1391.
- Linux kernel documentation. CPU idle time management. <https://docs.kernel.org/admin-guide/pm/cpuidle.html>
- Pruhs, K. (2019). Green computing algorithmics. In *Computing and Software Science*, LNCS 10000, 161–183.
- Purohit, M., Svitkina, Z., Kumar, R. (2018). Improving online algorithms via ML predictions. *NeurIPS 2018*.
- Radovanović, A., et al. (2021). Carbon-aware computing for datacenters. arXiv:2106.11750.
- Sellke, M. (2019). Chasing convex bodies optimally. arXiv:1905.11968.
- Smith, W. E. (1956). Various optimizers for single-stage production. *Naval Research Logistics Quarterly* 3(1–2), 59–66.
- Sukprasert, T., Souza, A., Bashir, N., Irwin, D., Shenoy, P. (2024). On the limitations of carbon-aware temporal and spatial workload shifting in the cloud. *EuroSys 2024*.
- Wiesner, P., Behnke, I., Scheinert, D., Gontarska, K., Thamsen, L. (2021). Let's wait awhile: how temporal workload shifting can reduce carbon emissions in the cloud. *Middleware 2021*.
- Yao, F., Demers, A., Shenker, S. (1995). A scheduling model for reduced CPU energy. *FOCS 1995*, 374–382.
:::

# License and credits

::: refs
- Slides © 2026 Kevin Buchin, TU Dortmund University, licensed under **CC BY 4.0** (<https://creativecommons.org/licenses/by/4.0/>). Suggested attribution: "Kevin Buchin, Algorithms and Sustainability, TU Dortmund University, CC BY 4.0", with a link to the course page.
- Not covered by this license: the TU Dortmund logo and the Decker software and its themes (own licenses).
- Figures: own work, CC BY 4.0, made with `tools/make_energy_figures.py` and `tools/make_scheduling_figures.py`; demo images with `tools/demo_shots.mjs`.
- Made with Decker: <https://github.com/decker-edu/decker>
:::
