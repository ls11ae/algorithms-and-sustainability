---
title: Algorithms and Sustainability
subtitle: "Lecture 7: Public transit"
date: Tuesday, 8 December 2026
---

# Plan for today

1. Where we stopped: timetables
2. Connection Scan: earliest arrival in one pass
3. RAPTOR: rounds instead of a priority queue
4. More criteria, and faster: McRAPTOR, Trip-Based
5. Bike and train: the first and last mile
6. Block 2 in one slide

::: notes
Lecture 6 ended after "Which journey?" (its slide 22), so today starts with timetables as graphs and the Connection Scan Algorithm: slides 5–9 here are slides 23–27 of lecture 6.

Timing (66 planned minutes; at the pace of lectures 5 and 6, about 1.25 times as long, so about 83 minutes): 10:15 plan, recap, block (slides 2–4) · 10:21 timetables as graphs and Connection Scan (slides 5–9) · 10:41 journey planners in practice (slide 10) · 10:43 RAPTOR (slides 11–15) · 11:08 McRAPTOR, Trip-Based, even faster (slides 16–18) · 11:22 bike and train, ULTRA (slides 19–20) · 11:31 overview, block 2, projects, next steps (slides 21–24) · 11:38 end.

The two live demos (slides 8 and 14, about 4 minutes each) are not in this plan: show them only when on time. Checkpoints: Connection Scan done by 10:41 (otherwise skip slide 8); RAPTOR done by 11:08 (otherwise Trip-Based in one minute and slide 18 in one sentence). At 11:25 at the latest: go to slide 22 (Block 2 in one slide), then slide 24.
:::

# Where we stopped

![Schematic network: H-Bahn Campus Süd to Dortmund Universität, S1 Dortmund Hbf – Dortmund Universität – Bochum Hbf – Essen Hbf, RE Dortmund Hbf – Bochum Hbf – Essen Hbf; minimum change times 2, 5, 4 and 4 minutes](figures/transit-terms.svg){.nocap height="170px"}

- **Trip:** one run of one vehicle · **route:** trips with the same stop sequence · **connection:** one hop of a trip
- **Earliest arrival:** depart at $s$ not before $\tau$, arrive at $t$ as early as possible
- Campus Süd 7:50 → Essen Hbf: **8:39** with two changes, or **9:01** with one change

Today: the earliest arrival in one pass (**Connection Scan**), then both journeys at once (**RAPTOR**)

::: notes
About 3 minutes. Stop names real, network simplified, times invented. Recap of lecture 6, slides 20–22: stops, trips, routes, connections, transfers, journeys; GTFS; the three query types (earliest arrival, profile, several criteria). The example network is the same in the whole lecture. The two journeys: H-Bahn, S1 to Dortmund Hbf, RE to Essen (8:39, three trips) and H-Bahn plus the S1 westwards (9:01, two trips).
:::

# Block 2 · Route Planning {.section}

Week 9 · today: public transit, part 2

# Timetables as graphs

![Left: time-expanded graph with one node per departure and arrival event and waiting edges at each stop; right: the time-dependent edge from Dortmund Hbf to Bochum Hbf as a step function: arrival time over departure time](figures/transit-graphs.svg){.nocap height="370px"}

- **Time-expanded:** node per event; plain Dijkstra works, but the graph is huge
- **Time-dependent:** node per stop; edge cost depends on the arrival time; Dijkstra works if a later departure never arrives earlier (**FIFO**)

::: notes
About 4 minutes. Time-expanded: for one day of a country-wide timetable tens of millions of nodes; transfers need extra transfer nodes per stop (not shown). Time-dependent: edge = function "arrive at τ, reach the other end at f(τ)"; the step function in the figure is f for Dortmund Hbf → Bochum Hbf with RE trains at 8:09, 8:17 and 8:29 (invented). FIFO: f is non-decreasing, so waiting never helps, and Dijkstra with labels "earliest arrival time" stays correct. Transfers are modelled with route nodes and station nodes. Both models come back in today's tutorial.
:::

# Connection Scan Algorithm

[3 · Algorithms]{.step}

Preprocessing: sort all connections by **departure time**.

- Arrival time $d[v]$ per stop ($d[s]=\tau$, others $\infty$); flag "reached" per trip
- Scan connections $c$ in order: $c$ is **usable** if its trip is already reached, or $d[\text{from}(c)]+\text{change}\le\text{dep}(c)$
- If usable: mark the trip, $d[\text{to}(c)]\gets\min(d[\text{to}(c)],\,\text{arr}(c))$
- **Stop** as soon as $\text{dep}(c)\ge d[t]$

[Dibbelt, Pajor, Strasser, Wagner (2018)]{.source}

::: notes
About 3 minutes. No priority queue, no graph: one array of connections, one array of arrival times, one array of trip flags. At the source no change time is needed (we are already there). Footpaths: after improving d[v], also update the stops reachable on foot from v. Journey extraction: remember for each trip the connection where it was entered, and for each stop the connection that improved it.
:::

# Connection Scan, step by step

::: {.r-stack}
![The 13 connections of the example sorted by departure time; start at Campus Süd at 7:50](figures/csa-step-0.svg){.nocap height="530px"}

![Rows 1 to 3: the H-Bahn reaches Dortmund Universität at 8:00](figures/csa-step-1.svg){.fragment .nocap height="530px"}

![Rows 4 and 5: the S1 at 8:01 is too early; the S1 at 8:04 reaches Dortmund Hbf at 8:12](figures/csa-step-2.svg){.fragment .nocap height="530px"}

![Rows 6 to 8: the RE at 8:17 reaches Bochum Hbf at 8:27](figures/csa-step-3.svg){.fragment .nocap height="530px"}

![Rows 9 to 11: the S1 from Dortmund Universität at 8:21 is reached but does not improve Bochum](figures/csa-step-4.svg){.fragment .nocap height="530px"}

![Row 12: Essen Hbf at 8:39; row 13 leaves at 8:40, so the scan stops](figures/csa-step-5.svg){.fragment .nocap height="530px"}
:::

::: notes
About 6 minutes; five clicks. Green: usable; grey: not usable; orange frame: the connection just scanned; red: stop. Change times: Universität 2 min, Dortmund Hbf 5, Bochum Hbf 4. Row 4: S1 at 8:01 from Universität, but we arrive there at 8:00 and need 2 minutes. Rows 6–7: we are at Dortmund Hbf at 8:12 and need until 8:17. Rows 9–10: at Bochum 8:27 + 4 = 8:31 > 8:19, 8:20. Row 11: S1 c is reachable from Universität (8:02 ≤ 8:21), the trip is marked, but 8:40 does not improve Bochum (8:27). Row 12: RE b is already reached: Essen 8:39. Journey: H-Bahn 7:56–8:00, S1 8:04–8:12, RE 8:17–8:39.
:::

# Connection Scan, live

The same 13 connections: **Step** scans one, **▶ Run** all. Then: another departure time, another start (click two stops), or the **full timetable**.

<iframe class="demo wide" data-src="../static/transit-demo/index.html?ui=compact&amp;algo=csa" title="Interactive Connection Scan on the example: the connections in order of departure on the right, earliest arrival times on the map"></iframe>

![Connection Scan on the example, Campus Süd 7:50 to Essen Hbf: all 13 connections scanned, earliest arrival 8:39 (H-Bahn 7:56 to Dortmund Universität, S1 8:04 to Dortmund Hbf, RE 8:17 to Essen Hbf)](figures/transit-csa.png){.demo-print .wide .nocap}

::: notes
About 3 minutes; only when on time (checkpoint 10:41). The demo has exactly the 13 connections of the previous slide (same statuses: departs before 7:50, not reachable with the change time, board, stay on the trip, improves, stop). "full timetable" switches to the same network with all trips from 7:00 to 10:00 (H-Bahn every 10 minutes, S1 every 20, RE twice an hour; still invented times): from 7:50 the scan now sees 31 connections, the answer is the same. With the slider, e.g., 8:05: the H-Bahn at 8:06 is too late for the S1 at 8:04, and the earliest arrival in Essen becomes 9:01. Real data: tools/make_transit_demo.py converts a GTFS feed (e.g., the German local transport feed of gtfs.de, CC BY 4.0) for a box around Dortmund; the demo then colours all stations by their earliest arrival time while the scan runs.
:::

# Why CSA is correct, and fast

- Sorted by departure time = a **topological order** of the time-expanded graph: when $c$ is scanned, every connection that can lead to it was scanned before
- One linear pass over an array: no priority queue, cache-friendly
- **London** (4.85 million connections): 41 ms, with start and stop criterion 2.7 ms; **Germany** (46 million): 329 ms and 68 ms

[Start and stop criterion save a factor of 15 in London, but only 5 in Germany. Why?]{.ask}

[Dibbelt, Pajor, Strasser, Wagner (2018), Tables 1 and 2]{.source}

::: notes
About 3 minutes. Correctness: like Dijkstra on a DAG in topological order (lecture 4: dynamic programming over a DAG). Every connection departs after the arrival of its predecessor in the trip, and transfers need time ≥ 0, so a journey uses connections in increasing departure time. Start criterion: skip connections that depart before τ (binary search). Stop criterion: stop when dep(c) ≥ d[t]. Numbers: London 20,843 stops, 4,850,431 connections; Germany 252,374 stops, 46,218,148 connections; averages over 10,000 random queries (2017 hardware). Answer to the question: the start criterion skips everything before τ, the stop criterion everything after the arrival at t, so the scan covers the part of the timetable between departure and arrival. Journeys in London are short, across Germany they often take many hours, so much more of the timetable lies between τ and d[t]. The full scan grows with the number of connections (41 against 329 ms for 4.85 against 46.2 million).
:::

# Journey planners in practice

[1 · Question]{.step}

| planner | algorithm | where |
|---|---|---|
| OpenTripPlanner 2 | multi-criteria range RAPTOR | open source; many regions |
| R5 (r5r) | RAPTOR, McRAPTOR | open source; accessibility studies |
| MOTIS (Transitous) | RAPTOR, Trip-Based | open source; community-run, across borders |
| HAFAS (DB), EFA (VRR) | not published | proprietary |

[Your app lists several journeys for one query. How do they differ, and why?]{.ask}

::: notes
About 2 minutes. CSA answers one question very fast: the earliest arrival. Answer to the question: the journeys differ in departure time, number of changes, walking and price; the fastest is not the best for everyone (luggage, a bike, a wheelchair, a tight change). These are Pareto alternatives, and the next slides compute them: RAPTOR gives arrival time against number of trips, rRAPTOR all departures in a range (additional slide), McRAPTOR further criteria. Most open-source planners use RAPTOR. Sources: OpenTripPlanner documentation (OTP2 uses a multi-criteria range RAPTOR for transit, A* for walking and cycling); Pereira et al. (2021) for r5r; MOTIS (its routing core nigiri) implements RAPTOR and Trip-Based routing; Transitous (transitous.org) runs MOTIS on openly available, community-collected feeds. For HAFAS (Deutsche Bahn) and EFA (Mentz; the VRR journey planner runs at efa.vrr.de) there is no public description of the algorithms. Last year a project extended OpenTripPlanner with reachability analysis.
:::

# RAPTOR: rounds

[3 · Algorithms]{.step}

- **Round $k$:** earliest arrival at every stop with at most $k$ trips: $\tau_k(p)$
- Round $k$ only starts from stops that **improved** in round $k-1$ (**marked**)
- Each **route** (trips with the same stop sequence) is scanned at most **once per round**
- No graph, no priority queue: arrays of stops, routes and trips

[Delling, Pajor, Werneck (2015)]{.source}

::: notes
About 4 minutes. Rounds = number of trips = transfers + 1. After round k, τ_k(t) is the best arrival with at most k trips, so the rounds directly give the Pareto set over (arrival time, number of trips): keep τ_k(t) whenever it improves on τ_{k-1}(t). Usually few rounds are needed: journeys with more than about five trips are rarely useful.
:::

# Scanning a route

From the first marked stop on, at each stop: **get off** if the current trip improves the stop (then mark it), **get on** if $\tau_{k-1}$ plus change time catches an **earlier** trip.

::: {.r-stack}
![Round k scans a route with stops A to F and trips T1, T2, T3; stops B, D and E are marked (improved in round k − 1), the scan starts at B](figures/raptor-scan-0.svg){.nocap height="460px"}

![At B: 8:10 plus 2 minutes is 8:12, so get on T3 at 8:14](figures/raptor-scan-1.svg){.fragment .nocap height="460px"}

![At C: T3 arrives at 8:20, earlier than 8:38: new label, C is marked](figures/raptor-scan-2.svg){.fragment .nocap height="460px"}

![At D: 7:48 plus 2 minutes catches the earlier trip T2 at 7:54: switch from T3 to T2](figures/raptor-scan-3.svg){.fragment .nocap height="460px"}

![At E: 7:23 plus 2 minutes catches the earlier trip T1 at 7:31: switch from T2 to T1](figures/raptor-scan-4.svg){.fragment .nocap height="460px"}

![At F: T1 arrives at 7:35: new label, F is marked](figures/raptor-scan-5.svg){.fragment .nocap height="460px"}
:::

::: notes
About 7 minutes; five clicks. An abstract route, not the example network: stops A to F, trips T1 to T3 (every 30 minutes, invented times), change time 2 minutes everywhere. Row "round k − 1": arrival with at most k − 1 trips; bold and filled dots: marked, i.e. improved in round k − 1 (B, D, E). Row "round k": new labels of this round. Getting off compares with the best label so far (both rows: τ*(p)); getting on uses round k − 1 only. Frame by frame: start at B, the first marked stop (A did not change, so it cannot catch anything new); B: board T3 (8:14); C: T3 at 8:20 beats 8:38, new label, mark C; D: 7:50 catches T2 (7:54), earlier than T3 at D (8:24): switch; E: 7:25 catches T1 (7:31): switch; F: T1 at 7:35, new label, mark F. The current trip is always the earliest trip entered so far; trips of a route do not overtake each other, so switching only ever goes to earlier trips. Why start at the first marked stop and not where the route was boarded in the previous round: B was improved in round k − 1, possibly by another route; started at D, the scan would miss boarding T3 at B and the new label at C. After all routes: footpaths from the marked stops. Pruning: mark p only if the arrival is also earlier than τ*(t), the best arrival at the target.
:::

# RAPTOR, round by round

::: {.r-stack}
![Round 0: only Campus Süd at 7:50](figures/raptor-round-0.svg){.nocap height="470px"}

![Round 1: the H-Bahn reaches Universität at 8:00](figures/raptor-round-1.svg){.fragment .nocap height="470px"}

![Round 2: from Universität, the S1 eastwards reaches Dortmund Hbf at 8:12, the S1 at 8:21 westwards reaches Bochum at 8:40 and Essen at 9:01](figures/raptor-round-2.svg){.fragment .nocap height="470px"}

![Round 3: from Dortmund Hbf, the RE reaches Bochum at 8:27 and Essen at 8:39](figures/raptor-round-3.svg){.fragment .nocap height="470px"}
:::

[What does round 4 do?]{.ask}

::: notes
About 5 minutes; three clicks (the route scan itself was the previous slide, so go faster here). Round 1: route H-Bahn from Campus Süd: board 7:56, get off at Universität 8:00. Round 2: marked: Universität. S1 eastwards: board S1 b at 8:04 (8:00 + 2 min change), Dortmund Hbf 8:12. S1 westwards: S1 a at 8:01 is too early, board S1 c at 8:21: Bochum 8:40, Essen 9:01. Round 3: marked Dortmund Hbf, Bochum, Essen. RE from Dortmund Hbf: RE a (8:09) too early, RE b at 8:17: Bochum 8:27, Essen 8:39. Answer: round 4 starts from Bochum (8:27) but finds no improvement (the next S1 from Bochum arrives at 9:01); no stop is marked, RAPTOR stops. Result: Essen with 2 trips at 9:01, with 3 trips at 8:39: both Pareto-optimal, the two journeys from the start of the lecture.
:::

# RAPTOR, live

**Step** scans one route, round by round; at the end: the **Pareto set** of arrival time and number of trips. [Which routes does round 3 scan?]{.ask}

<iframe class="demo wide" data-src="../static/transit-demo/index.html?ui=compact&amp;algo=raptor" title="Interactive RAPTOR on the example: round by round, the scanned routes on the right, arrival times and numbers of trips on the map"></iframe>

![RAPTOR on the example, Campus Süd 7:50 to Essen Hbf: after round 3 the Pareto set is 9:01 with two trips and 8:39 with three trips](figures/transit-raptor.png){.demo-print .wide .nocap}

::: notes
About 3 minutes; only when on time. Round k scans every route that serves a stop improved in round k − 1, from the first such stop on; in the list, "board 8:32 at DO, then 8:21 at UNI" is the step "catch an earlier trip": a later stop of the route was reached in the previous round early enough for an earlier trip. Answer to the question: round 2 improved Dortmund Hbf (8:12), Bochum Hbf (8:40) and Essen Hbf (9:01), so round 3 scans every route that leaves one of them: the S1 towards Essen from Dortmund Hbf (it catches the 8:21 at Universität again, no improvement), the S1 towards Dortmund from Bochum Hbf (nothing new) and the RE from Dortmund Hbf (8:17: Bochum 8:27, Essen 8:39). Essen Hbf is the last stop of its routes, so no route starts there. Round 4 improves nothing, so RAPTOR stops. "full timetable" and the slider work as in the Connection Scan demo. With a GTFS feed (tools/make_transit_demo.py) the same code runs on a real network.
:::

# Why RAPTOR is fast, and correct

- After round $k$: $\tau_k(p)$ is the earliest arrival with at most $k$ trips (induction over $k$)
- Work per round: each route scanned once, each stop of it once
- Memory access in long arrays: cache-friendly, easy to parallelise over routes
- London: all Pareto-optimal journeys (arrival, transfers) **an order of magnitude faster** than earlier graph-based methods, fast enough for interactive use

[Delling, Pajor, Werneck (2015)]{.source}

[Why may the scan start at the first marked stop, and not at the first stop of the route?]{.ask}

::: notes
About 4 minutes. Induction: a best journey with k trips consists of a best journey with k−1 trips to some stop p, a change, and one trip from p; round k tries exactly these trips. Answer to the question: the stops before the first marked stop did not change in round k − 1, so from them the scan could only catch the trips they already caught in round k − 1: nothing new. It must not start later either, for example where the route was boarded in the last round: a marked stop may lie before that stop, like B on slide 12. Profiles (all departures in a range): rRAPTOR, additional material.
:::

# More criteria: McRAPTOR

- Per stop and round a **bag** of labels instead of one arrival time
- Criteria: arrival time, number of trips, plus e.g. walking time, fare zones, CO₂
- Route scan: a bag of active trips; merge into the stop bags with dominance checks
- Pareto sets grow fast: practice uses **restricted** Pareto sets (only journeys close to the best in each criterion)

[Delling, Pajor, Werneck (2015); Delling, Dibbelt, Pajor (2019)]{.source}

::: notes
About 4 minutes. Same idea as the bags of MC-Dijkstra in lecture 6, now per round. Restricted Pareto sets (Delling, Dibbelt, Pajor 2019): only keep journeys that are not much worse than the best one in any criterion, and compute them much faster. OpenTripPlanner 2 uses multi-criteria range RAPTOR with such restrictions (filters on slack in arrival time and transfers).
:::

# Trip-Based routing

- Preprocessing: **transfers** to the earliest catchable trip of each route; delete useless ones
- Query: breadth-first search over **trips**; level $k$ = reachable with $k$ trips

![Trips reached with one, two and three trips in the example: H-Bahn; S1 b and S1 c; RE b; the transfers to S1 a and RE a are too early](figures/tb-transfers.svg){.nocap height="300px"}

[Witt (2015)]{.source}

::: notes
About 5 minutes; when behind, only the two bullets (1 minute). The example: H-Bahn (level 1) → S1 b and S1 c (level 2) → RE b (level 3); arrivals at Essen 9:01 (level 2) and 8:39 (level 3): the same Pareto set as RAPTOR. Deleting transfers: U-turns (the next stop of the new trip is the previous stop of the current trip; dropped if changing at that previous stop was possible), and transfers that never lead to an earlier arrival anywhere. The queue holds trip segments (trip, first stop reached); each trip is processed from the earliest stop at which it was reached.
:::

# Even faster, and a warning

- **FLASH-TB** (arc flags + Trip-Based): below 1 ms per query on country-wide networks, with much less memory than comparable methods (Großmann et al. 2026)
- **T-REX:** under 10 ms for all of Europe, real-time updates in a few seconds (Sauer, Steil, Witt 2026)
- **Warning:** in 2023, an error was found in the transfer precomputation of Trip-Based: two faster variants answered some queries incorrectly

[Why is it useful to keep a simple algorithm like CSA around, even if it is slower?]{.ask}

::: notes
About 2 minutes. Großmann, Sauer, Schulz and Steil (SEA 2023) found the issue in the transfer precomputation used by TB-CST and their own Arc-Flag TB: TB-CST answered over 20 % of the queries incorrectly on some networks, Arc-Flag TB 1–6 %. FLASH-TB (Transportation Science 2026) reconciles the pruning rules and answers correctly. T-REX (ESA 2026): Europe with local and long-distance transit, a speed-up of 20 over Trip-Based and of 80 over algorithms without preprocessing, two minutes of precomputation. Answer to the question: a simple, obviously correct algorithm is the reference for testing (compare the answers on many random queries).
:::

# Bike and train

[1 · Question]{.step}

- Most trips start and end **off** the network: walking or cycling to the stop
- With a bike, many more stops are reachable: transfers between **all** nearby stop pairs
- Naive: all walking/cycling paths as footpaths: far too many

[Would you cycle 4 km to a faster train? How would a planner know?]{.ask}

::: notes
About 3 minutes. Sustainability link: bike + train can replace car trips that neither mode alone could replace. In 10 minutes by bike (about 3 km) a cyclist reaches many more stops than a pedestrian (about 800 m): about 14 times the area.
:::

# ULTRA: shortcuts for the first and last mile

- Preprocessing: find the walking/cycling **transfers** that some optimal journey actually needs, store them as shortcuts
- Query: RAPTOR, CSA or Trip-Based with these shortcuts, plus walking/cycling at start and end
- **McULTRA:** walking/cycling time as an extra criterion
- **Bike sharing:** an ULTRA extension (Sauer, Wagner, Zündorf 2020)

[Baum, Buchhold, Sauer, Wagner, Zündorf (2019); Potthoff, Sauer (2022); Sauer, Wagner, Zündorf (2020)]{.source}

::: notes
About 4 minutes. ULTRA = UnLimited TRAnsfers. Key insight: although walking between any two stops is allowed, only few such transfers are part of an optimal journey; the preprocessing finds them by running small searches in the combined network. Then any timetable algorithm works as with ordinary footpaths. Potthoff and Sauer (2022): three criteria (arrival, trips, walking or cycling time). Delays: Bez and Sauer (2024) make the shortcuts robust to delays (additional slide).
:::

# Overview

::: tablefit
| algorithm | idea | preprocessing | criteria |
|---|---|---|---|
| time-dependent Dijkstra | graph with time-dependent edges | none | arrival |
| CSA | scan connections by departure | sorting | arrival (profiles) |
| RAPTOR | rounds over routes | none | arrival, trips (Mc: more) |
| Trip-Based | breadth-first search over trips | transfers | arrival, trips |
| Transfer Patterns | precomputed transfer sequences | heavy | Pareto |
| ULTRA | shortcuts for walking/cycling | moderate | arrival, trips; McULTRA: + walking/cycling time |
:::

::: notes
About 2 minutes. Transfer patterns (Bast et al. 2010) were covered last year in detail; now one line (additional slide). The choice in practice: RAPTOR variants when flexibility (criteria, real-time changes) matters, preprocessing-based methods for the fastest answers on static timetables.
:::

# Block 2 in one slide

- **Roads:** Dijkstra, goal direction, contraction hierarchies
- **Several criteria:** Pareto sets, multi-criteria Dijkstra, CH for weighted sums
- **Timetables:** CSA, RAPTOR, Trip-Based; **bike and train:** ULTRA
- The same pattern everywhere: a simple exact algorithm, then preprocessing that exploits structure

[Which of these would you need for a planner for wheelchair users in Dortmund?]{.ask}

::: notes
About 2 minutes. Answer (open): accessibility criteria on the road and station network (lecture 6 and the guest lecture), timetables with step-free transfers (longer change times, only accessible stops), multi-criteria journeys (arrival time against walking distance or number of lifts). Good project topic.
:::

# Projects from this block

- **Bike and train:** journeys that combine cycling and public transport
- **Several criteria:** which criteria matter, for whom, and how to compute and show the trade-offs
- **Real timetables:** the algorithms of this block on open data, from the earliest arrival to robust journeys

::: notes
About 1 minute; only if the project assignment is still open. Directions, not fixed topics: the students choose the question, the data and the algorithmic core themselves; their own ideas are welcome.
:::

# Next steps

- **Today, 14:15, OH14 E02:** in-class exercise: timetables as graphs, Connection Scan and RAPTOR by hand
- **Tuesday, 15 December:** block 3, energy-efficient algorithms

::: notes
Teaser for block 3: data centres use about 1.5 % of the world's electricity. How fast should a processor run, when should it sleep, and when should it compute?
:::

# Additional material {.section}

For self-study and the tutorial

# Profiles: rRAPTOR

- Question: best journeys for **every** departure between 7:00 and 9:00
- Run RAPTOR once per departure time at $s$, **latest first**
- Do **not** reset the labels between runs: later departures can only arrive later, so their labels prune the earlier runs

[Delling, Pajor, Werneck (2015)]{.source}

::: notes
rRAPTOR (range RAPTOR). Self-pruning: a journey departing earlier that arrives later than one departing later is dominated. This is what "range" means in OpenTripPlanner's "multi-criteria range RAPTOR".
:::

# RAPTOR in pseudocode

::: bigcode
```
τ_0(s) ← τ_dep; mark s
for k = 1, 2, ...:
    Q ← routes serving marked stops, with their first marked stop
    unmark all stops
    for each (route r, stop p) in Q:
        trip ← none
        for each stop p_i of r from p on:
            if trip ≠ none and arr(trip, p_i) < min(τ*(p_i), τ*(t)):
                τ_k(p_i) ← τ*(p_i) ← arr(trip, p_i); mark p_i
            if τ_{k-1}(p_i) + change(p_i) ≤ dep(trip, p_i):
                trip ← earliest trip of r catchable at p_i
    relax footpaths from marked stops
    if no stop is marked: stop
```
:::

# Transfer patterns (from last year)

- Observation: even long journeys use few **sequences of transfer stops** ("patterns")
- Preprocessing: for pairs of stations, all patterns of optimal journeys (with hubs to keep it small)
- Query: time-dependent Dijkstra on the small graph of patterns

[Bast et al. (2010)]{.source}

# Delays

- Real timetables change: delays, cancellations, missed connections
- **Robust journeys:** minimise the **expected** arrival time, with fallback options (CSA variant: Dibbelt, Strasser, Wagner 2014)
- **Delay-robust ULTRA:** shortcuts that stay valid under delays (Bez and Sauer 2024)

# Check your understanding

1. Why may CSA stop once a connection departs at or after the current arrival time at $t$?
2. Why does RAPTOR give the Pareto set over arrival time and number of trips for free?
3. In round $k$, why is $\tau_{k-1}(p)$ used for getting on, but $\tau^*(p)$ for pruning?
4. Why can unlimited walking not simply be modelled as footpaths between all stops?

## Possible answers {.fragment .info}

1\. Later connections depart, so arrive, no earlier: they cannot improve $t$. 2. Round $k$ is exactly "at most $k$ trips". 3. Getting on must respect the trip budget $k-1$; pruning may use any better label. 4. Quadratically many pairs, mostly useless; ULTRA keeps only those some optimal journey needs.

# References (1)

::: refs
- Bast, H., Carlsson, E., Eigenwillig, A., Geisberger, R., Harrelson, C., Raychev, V., Viger, F. (2010). Fast routing in very large public transportation networks using transfer patterns. *ESA 2010*, LNCS 6346, 290–301.
- Baum, M., Buchhold, V., Sauer, J., Wagner, D., Zündorf, T. (2019). UnLimited TRAnsfers for multi-modal route planning: an efficient solution. *ESA 2019*, LIPIcs 144, 14.
- Bez, D., Sauer, J. (2024). Fast and delay-robust multimodal journey planning. *ALENEX 2024*, 105–117.
- Delling, D., Dibbelt, J., Pajor, T. (2019). Fast and exact public transit routing with restricted Pareto sets. *ALENEX 2019*.
- Delling, D., Pajor, T., Werneck, R. F. (2015). Round-based public transit routing. *Transportation Science* 49(3), 591–604.
- Dibbelt, J., Pajor, T., Strasser, B., Wagner, D. (2018). Connection scan algorithm. *ACM Journal of Experimental Algorithmics* 23, 1.7. <https://doi.org/10.1145/3274661>
- Dibbelt, J., Strasser, B., Wagner, D. (2014). Delay-robust journeys in timetable networks with minimum expected arrival time. *ATMOS 2014*.
:::

# References (2)

::: refs
- Großmann, E., Sauer, J., Schulz, C., Steil, P. (2023). Arc-flags meet Trip-Based public transit routing. *SEA 2023*, LIPIcs 265, 16.
- Großmann, E., Sauer, J., Schulz, C., Steil, P., Witt, S. (2026). FLASH-TB: integrating arc-flags and Trip-Based public transit routing. *Transportation Science* 60(2), 242–263.
- Pereira, R. H. M., Saraiva, M., Herszenhut, D., Braga, C. K. V., Conway, M. W. (2021). r5r: rapid realistic routing on multimodal transport networks with R5 in R. *Findings*.
- Potthoff, M., Sauer, J. (2022). Fast multimodal journey planning for three criteria. *ALENEX 2022*, 145–157.
- Sauer, J., Steil, P., Witt, S. (2026). T-REX: fast and dynamic journey planning for continental-scale public transit networks. *ESA 2026*, LIPIcs 388, 9.
- Sauer, J., Wagner, D., Zündorf, T. (2020). Faster multi-modal route planning with bike sharing using ULTRA. *SEA 2020*, LIPIcs 160, 16.
- Witt, S. (2015). Trip-Based public transit routing. *ESA 2015*, LNCS 9294, 1025–1036.
:::

# License and credits

::: refs
- Slides © 2026 Kevin Buchin, TU Dortmund University, licensed under **CC BY 4.0** (<https://creativecommons.org/licenses/by/4.0/>). Suggested attribution: "Kevin Buchin, Algorithms and Sustainability, TU Dortmund University, CC BY 4.0", with a link to the course page.
- Not covered by this license: the TU Dortmund logo and the Decker software and its themes (own licenses).
- Figures: own work, CC BY 4.0, made with `tools/make_transit_figures.py`; stop names real, network simplified, times invented.
- Made with Decker: <https://github.com/decker-edu/decker>
:::
