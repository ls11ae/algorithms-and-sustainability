"""Figures for "Algorithms and Sustainability", lecture 8: scheduling for energy (own work, CC BY 4.0).

Usage:  LATO_DIR=<folder with LatoLatin-*.ttf> python3 tools/make_scheduling_figures.py lectures/figures
Small constructed examples only (no data). Every number shown is computed and checked with assertions.

Writes:
  sched-spt-0..1.svg        exchange argument: three jobs in the given order and shortest first (sum of completion times)
  race-to-idle.svg          energy per unit of work against speed, with and without static power
  slots-0..3.svg            cheapest slots first: two jobs with windows, seven time slots with costs, greedy step by step
  blocks-partition-0..1.svg jobs that cannot be interrupted, two cheap "valleys": Partition
  deadline-jobs-0..1.svg    the four jobs of the YDS example; then the densest interval [2, 6]
"""
import itertools
import os
import re
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import font_manager

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
FD = os.environ.get("LATO_DIR", "")
if FD and os.path.exists(os.path.join(FD, "LatoLatin-Regular.ttf")):
    for f in ["LatoLatin-Regular.ttf", "LatoLatin-Bold.ttf", "LatoLatin-Italic.ttf"]:
        font_manager.fontManager.addfont(os.path.join(FD, f))
    FAMILY = "LatoLatin"
else:
    FAMILY = "DejaVu Sans"
plt.rcParams.update({"font.family": FAMILY, "font.size": 15, "svg.fonttype": "path", "savefig.transparent": False,
                     "svg.hashsalt": "aus-2627-scheduling", "mathtext.fontset": "custom",
                     "mathtext.it": f"{FAMILY}:italic", "mathtext.rm": FAMILY, "mathtext.bf": f"{FAMILY}:bold",
                     "mathtext.cal": f"{FAMILY}:italic", "mathtext.sf": FAMILY, "mathtext.tt": FAMILY})
if FAMILY != "LatoLatin":
    plt.rcParams["mathtext.fontset"] = "dejavusans"
INK, GREY, LIGHT = "#282a2e", "#8e908c", "#d9d9d6"
BLUE, ORANGE, RED, GREEN, PURPLE = "#0A97D9", "#E8700A", "#DD1367", "#3F7E44", "#6250d6"
PALEBLUE, PALEGREEN, PALERED = "#e7f4fb", "#e3efe4", "#fbe3ec"


def save(fig, name):
    path = os.path.join(out, name)
    fig.patch.set_facecolor("white")
    fig.savefig(path, bbox_inches="tight", pad_inches=0.06, metadata={"Date": None})
    plt.close(fig)
    num = re.compile(r"-?\d+\.\d+")
    short = lambda m: f"{float(m.group()):.2f}".rstrip("0").rstrip(".")
    with open(path, encoding="utf-8") as f:
        svg = f.read()
    svg = re.sub(r'(\sd=")([^"]*)(")', lambda m: m.group(1) + num.sub(short, m.group(2)) + m.group(3), svg)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)


# ---------------------------------------------------------------- 1) exchange argument: shortest first
JOBS = [("a", 3, BLUE), ("b", 1, ORANGE), ("c", 2, GREEN)]


def completions(order):
    t, res = 0, []
    for name, p, col in order:
        t += p
        res.append(t)
    return res


given = JOBS
spt = sorted(JOBS, key=lambda j: j[1])
assert completions(given) == [3, 4, 6] and sum(completions(given)) == 13
assert completions(spt) == [1, 3, 6] and sum(completions(spt)) == 10
assert min(sum(completions(list(o))) for o in itertools.permutations(JOBS)) == 10


def spt_frame(k):
    fig, ax = plt.subplots(figsize=(10.5, 3.3))
    ax.set_xlim(-2.6, 8.4)
    ax.set_ylim(-0.75, 2.55)
    ax.axis("off")
    rows = [(1.6, "given order", given), (0.4, "shortest first", spt)]
    for r, (y, label, order) in enumerate(rows):
        ax.text(-2.5, y, label, ha="left", va="center", fontsize=15, color=INK)
        if r == 1 and k == 0:
            ax.text(3, y, "?", ha="center", va="center", fontsize=26, color=GREY, fontweight="bold")
            continue
        t = 0
        for name, p, col in order:
            ax.add_patch(mpatches.FancyBboxPatch((t + 0.04, y - 0.3), p - 0.08, 0.6,
                                                 boxstyle="round,pad=0,rounding_size=0.08", fc=col, ec="none"))
            ax.text(t + p / 2, y, f"{name}  ({p})", ha="center", va="center", fontsize=15, color="white",
                    fontweight="bold")
            t += p
            ax.text(t, y + 0.44, str(t), ha="center", va="bottom", fontsize=13, color=INK)
        ax.text(6.55, y, r"$\Sigma\, C_j$ = " + str(sum(completions(order))), ha="left", va="center", fontsize=16,
                color=INK, fontweight="bold")
    # time axis
    ax.plot([0, 6], [-0.25, -0.25], color=GREY, lw=1)
    for t in range(7):
        ax.plot([t, t], [-0.25, -0.33], color=GREY, lw=1)
        ax.text(t, -0.42, str(t), ha="center", va="top", fontsize=12, color=GREY)
    ax.text(6.55, -0.25, "time", ha="left", va="center", fontsize=12, color=GREY)
    save(fig, f"sched-spt-{k}.svg")


for k in range(2):
    spt_frame(k)

# ---------------------------------------------------------------- 2) race to idle
ALPHA, BETA = 3, 0.5
s_star = (BETA / (ALPHA - 1)) ** (1 / ALPHA)
e = lambda s, b: s ** (ALPHA - 1) + b / s
assert abs(s_star - 0.25 ** (1 / 3)) < 1e-12
grid = np.linspace(0.05, 3, 100000)
assert abs(grid[np.argmin(e(grid, BETA))] - s_star) < 1e-3
fig, ax = plt.subplots(figsize=(8.6, 4.4))
s = np.linspace(0.15, 2.0, 400)
ax.plot(s, e(s, 0), color=BLUE, lw=2.2, label="only dynamic power ($\\beta = 0$)")
ax.plot(s, e(s, BETA), color=ORANGE, lw=2.2, label=f"with static power ($\\beta = {BETA}$)")
ax.plot([s_star], [e(s_star, BETA)], "o", ms=9, mfc=ORANGE, mec="white", mew=2, zorder=5)
ax.plot([s_star, s_star], [0, e(s_star, BETA)], color=ORANGE, lw=1.2, ls=(0, (4, 3)))
ax.annotate(f"best speed $s^* \\approx {s_star:.2f}$", xy=(s_star, e(s_star, BETA)), xytext=(0.95, 2.55),
            fontsize=14, color=INK, arrowprops=dict(arrowstyle="-", color=GREY, lw=1))
ax.text(1.42, 0.75, "without static power:\nslower is always better", ha="left", va="center", fontsize=13,
        color=INK)
ax.text(0.33, 3.55, "too slow: the static\npower adds up", ha="left", va="center", fontsize=13, color=INK)
ax.set_xlim(0, 2.05)
ax.set_ylim(0, 4.4)
ax.set_xlabel("speed $s$", fontsize=14, color=INK)
ax.set_ylabel("energy per unit of work", fontsize=14, color=INK)
for sp in ["top", "right"]:
    ax.spines[sp].set_visible(False)
for sp in ["left", "bottom"]:
    ax.spines[sp].set_color(GREY)
ax.tick_params(colors=GREY, labelsize=12)
ax.grid(color=LIGHT, lw=0.8)
ax.set_axisbelow(True)
ax.legend(loc="upper center", frameon=False, fontsize=13, ncol=2, bbox_to_anchor=(0.5, 1.13))
save(fig, "race-to-idle.svg")

# ---------------------------------------------------------------- 3) cheapest slots first (matroid greedy)
COST = {1: 2, 2: 1, 3: 3, 4: 5, 5: 8, 6: 4, 7: 6}
NEED = {"A": (1, 3, 1), "B": (3, 7, 2)}           # window [first slot, last slot], number of slots
UNITS = [j for j, (a, b, p) in NEED.items() for _ in range(p)]


def matchable(slots):
    """Can every slot in `slots` be given to a different unit of work whose window contains it?"""
    slots = sorted(slots)
    for perm in itertools.permutations(range(len(UNITS)), len(slots)):
        if all(NEED[UNITS[u]][0] <= t <= NEED[UNITS[u]][1] for t, u in zip(slots, perm)):
            return True
    return False


chosen, log = [], []
for t in sorted(COST, key=lambda t: (COST[t], t)):
    if len(chosen) == len(UNITS):
        break
    ok = matchable(chosen + [t])
    log.append((t, ok))
    if ok:
        chosen.append(t)
assert log[:4] == [(2, True), (1, False), (3, True), (6, True)] and sorted(chosen) == [2, 3, 6]
best = min(sum(COST[t] for t in S) for S in itertools.combinations(COST, len(UNITS)) if matchable(list(S)))
assert best == sum(COST[t] for t in chosen) == 8
# naive: every job takes its own cheapest slots (conflicts are possible in general; here: the same 8)

SLOT_TEXT = [
    "Two jobs, seven time slots with costs (price or grams of CO$_2$ per slot). Which slots?",
    "Cheapest first: slot 2 (cost 1). A can use it: take it.",
    "Slot 1 (cost 2): only A could use it, and A already has a slot: skip it.",
    "Slot 3 (cost 3) and slot 6 (cost 4) for B. Done: 1 + 3 + 4 = 8, the optimum.",
]


def slots_frame(k):
    fig, ax = plt.subplots(figsize=(10.8, 4.3))
    ax.set_xlim(-1.75, 8.1)
    ax.set_ylim(-1.15, 3.05)
    ax.axis("off")
    taken = {1: {2: "A"}, 2: {2: "A"}, 3: {2: "A", 3: "B", 6: "B"}}.get(k, {})
    rejected = {1} if k >= 2 else set()
    current = {1: [2], 2: [1], 3: [3, 6]}.get(k, [])
    ax.text(-1.7, 2.05, "cost", ha="left", va="center", fontsize=14, color=GREY)
    for t, c in COST.items():
        x = t - 0.5
        fc, ec, col = "white", INK, INK
        if t in taken:
            fc, ec = (PALEBLUE, BLUE) if taken[t] == "A" else (PALEGREEN, GREEN)
        if t in rejected:
            fc, ec, col = "#f2f2f2", GREY, GREY
        ax.add_patch(mpatches.FancyBboxPatch((x + 0.05, 1.55), 0.9, 1.0, boxstyle="round,pad=0,rounding_size=0.08",
                                             fc=fc, ec=ec, lw=3 if t in current else 1.4))
        ax.text(t, 2.05, str(c), ha="center", va="center", fontsize=22, color=col, fontweight="bold")
        ax.text(t, 2.78, f"slot {t}", ha="center", va="center", fontsize=11, color=GREY)
        if t in taken:
            ax.text(t, 1.68, taken[t], ha="center", va="center", fontsize=12, fontweight="bold",
                    color=BLUE if taken[t] == "A" else GREEN)
        if t in rejected:
            ax.plot([x + 0.2, x + 0.8], [1.7, 2.4], color=GREY, lw=2)
            ax.plot([x + 0.2, x + 0.8], [2.4, 1.7], color=GREY, lw=2)
    for row, (j, (a, b, p)) in enumerate(NEED.items()):
        y = 0.95 - row * 0.62
        col = BLUE if j == "A" else GREEN
        ax.add_patch(mpatches.FancyBboxPatch((a - 0.45, y - 0.2), b - a + 0.9, 0.4,
                                             boxstyle="round,pad=0,rounding_size=0.15", fc=col, ec="none", alpha=0.9))
        ax.text(-1.7, y, f"job {j}", ha="left", va="center", fontsize=14, color=INK)
        ax.text(b + 0.6, y, f"{p} slot" + ("s" if p > 1 else ""), ha="left", va="center", fontsize=14, color=INK)
    ax.text(-1.7, -0.75, SLOT_TEXT[k], ha="left", va="center", fontsize=14.5, color=INK)
    save(fig, f"slots-{k}.svg")


for k in range(4):
    slots_frame(k)

# ---------------------------------------------------------------- 4) blocks: two valleys = Partition
VALLEY = 5
SLOTCOST = [0] * VALLEY + [None] + [0] * VALLEY      # None: expensive slot (cost "infinite")
BLOCKS = [("p", 3, BLUE), ("q", 2, ORANGE), ("r", 4, GREEN), ("s", 1, PURPLE)]
assert sum(b[1] for b in BLOCKS) == 2 * VALLEY
parts = [S for k in range(len(BLOCKS) + 1) for S in itertools.combinations(BLOCKS, k)
         if sum(b[1] for b in S) == VALLEY]
assert {tuple(b[0] for b in S) for S in parts} == {("p", "q"), ("r", "s")}


def blocks_frame(k):
    fig, ax = plt.subplots(figsize=(10.8, 3.6))
    ax.set_xlim(-1.9, 11.4)
    ax.set_ylim(-1.35, 2.2)
    ax.axis("off")
    ax.text(-1.85, 1.5, "cost", ha="left", va="center", fontsize=14, color=GREY)
    for i, c in enumerate(SLOTCOST):
        x = i
        fc = PALEGREEN if c == 0 else PALERED
        ax.add_patch(mpatches.Rectangle((x + 0.03, 1.1), 0.94, 0.8, fc=fc, ec="white", lw=2))
        ax.text(x + 0.5, 1.5, "0" if c == 0 else "∞", ha="center", va="center", fontsize=17,
                color=GREEN if c == 0 else RED, fontweight="bold")
    if k == 0:
        ax.text(-1.85, 0.3, "jobs", ha="left", va="center", fontsize=14, color=GREY)
        x = 0
        for name, p, col in BLOCKS:
            ax.add_patch(mpatches.FancyBboxPatch((x + 0.05, 0.05), p - 0.1, 0.5,
                                                 boxstyle="round,pad=0,rounding_size=0.08", fc=col, ec="none"))
            ax.text(x + p / 2, 0.3, str(p), ha="center", va="center", fontsize=15, color="white", fontweight="bold")
            x += p + 0.4
        txt = "Jobs of length 3, 2, 4, 1 cannot be interrupted. Can all of them run at cost 0?"
    else:
        ax.text(-1.85, 0.3, "plan", ha="left", va="center", fontsize=14, color=GREY)
        place = {"p": 0, "q": 3, "r": 6, "s": 10}
        for name, p, col in BLOCKS:
            x = place[name]
            ax.add_patch(mpatches.FancyBboxPatch((x + 0.05, 0.05), p - 0.1, 0.5,
                                                 boxstyle="round,pad=0,rounding_size=0.08", fc=col, ec="none"))
            ax.text(x + p / 2, 0.3, str(p), ha="center", va="center", fontsize=15, color="white", fontweight="bold")
        txt = "Yes: 3 + 2 and 4 + 1. In general this is Partition: NP-hard."
    ax.text(-1.85, -0.85, txt, ha="left", va="center", fontsize=14.5, color=INK)
    save(fig, f"blocks-partition-{k}.svg")


for k in range(2):
    blocks_frame(k)

# ---------------------------------------------------------------- 5) can all deadlines be met? (the YDS instance)
DJOBS = [("J1", 0, 8, 4, BLUE), ("J2", 2, 6, 6, ORANGE), ("J3", 5, 10, 3, GREEN), ("J4", 9, 12, 2, PURPLE)]
EVENTS = sorted({r for _, r, d, w, c in DJOBS} | {d for _, r, d, w, c in DJOBS})
dens = {(a, b): sum(w for _, r, d, w, c in DJOBS if r >= a and d <= b) / (b - a)
        for a in EVENTS for b in EVENTS if b > a}
assert max(dens.values()) == 1.5 and max(dens, key=dens.get) == (2, 6)


def deadline_frame(k):
    fig, ax = plt.subplots(figsize=(10.6, 3.7))
    ax.set_xlim(-1.3, 13.2)
    ax.set_ylim(-1.0, 4.35)
    ax.axis("off")
    if k == 1:
        ax.add_patch(mpatches.Rectangle((2, -0.25), 4, 4.25, fc=PALERED, ec="none", zorder=0))
        ax.text(4, 4.15, "[2, 6]: work 6 in 4 time units, density 3/2", ha="center", va="center", fontsize=14,
                color=RED, fontweight="bold")
    for row, (name, r, d, w, col) in enumerate(DJOBS):
        y = 3.2 - row * 0.95
        ax.add_patch(mpatches.FancyBboxPatch((r + 0.04, y - 0.3), d - r - 0.08, 0.6,
                                             boxstyle="round,pad=0,rounding_size=0.12", fc="white", ec=col, lw=2.2,
                                             zorder=2))
        ax.text((r + d) / 2, y, f"work {w}", ha="center", va="center", fontsize=15, color=INK, zorder=3)
        ax.text(r - 0.2, y, name, ha="right", va="center", fontsize=15, color=col, fontweight="bold")
    ax.plot([0, 12], [-0.25, -0.25], color=GREY, lw=1)
    for t in range(0, 13, 2):
        ax.plot([t, t], [-0.25, -0.35], color=GREY, lw=1)
        ax.text(t, -0.45, str(t), ha="center", va="top", fontsize=12, color=GREY)
    ax.text(12.4, -0.25, "time", ha="left", va="center", fontsize=12, color=GREY)
    save(fig, f"deadline-jobs-{k}.svg")


for k in range(2):
    deadline_frame(k)

print("wrote sched-spt-0..1, race-to-idle, slots-0..3, blocks-partition-0..1, deadline-jobs-0..1;",
      f"s* = {s_star:.3f}, slots chosen {sorted(chosen)} cost {best}")
