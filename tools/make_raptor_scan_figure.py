"""Figure for "Algorithms and Sustainability", lecture 7: RAPTOR scans one route in round k (own work, CC BY 4.0).

Usage:  python3 tools/make_raptor_scan_figure.py lectures/figures
An abstract route A-F with three trips T1-T3 and invented times (not the example network of the lecture).
Writes raptor-scan-0..5.svg: the scan from the first marked stop, stop by stop (get off, then get on), and
checks every step with assertions. Font as in make_transit_figures.py (LATO_DIR).
"""
import os
import re
import sys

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
    FAMILY = "sans-serif"
plt.rcParams.update({"font.family": FAMILY, "font.size": 15, "svg.fonttype": "path", "savefig.transparent": False,
                     "svg.hashsalt": "aus-2627-raptor-scan", "mathtext.fontset": "custom",
                     "mathtext.it": f"{FAMILY}:italic", "mathtext.rm": FAMILY, "mathtext.bf": f"{FAMILY}:bold"})
INK, GREY, LIGHT = "#282a2e", "#8e908c", "#d9d9d6"
BLUE, ORANGE, GREEN = "#0A97D9", "#E8700A", "#3F7E44"
PALEBLUE, PALEGREEN = "#e7f4fb", "#e3efe4"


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


T = lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1])
hm = lambda t: "∞" if t is None else f"{t // 60}:{t % 60:02d}"

STOPS = "ABCDEF"
TRIPS = {"T1": ["7:10", "7:14", "7:20", "7:24", "7:31", "7:35"],
         "T2": ["7:40", "7:44", "7:50", "7:54", "8:01", "8:05"],
         "T3": ["8:10", "8:14", "8:20", "8:24", "8:31", "8:35"]}
CHANGE = 2
PREV = {"A": None, "B": T("8:10"), "C": T("8:38"), "D": T("7:48"), "E": T("7:23"), "F": None}   # tau_{k-1}
MARKED = {"B", "D", "E"}                                                                      # improved in round k-1

# ---------------------------------------------------------------- the scan (RAPTOR, slide 12), recorded step by step
first = min(i for i, p in enumerate(STOPS) if p in MARKED)
cur, new, steps, rides = None, {}, [], []        # rides: (trip, from stop index, to stop index)
for i in range(first, len(STOPS)):
    p = STOPS[i]
    best = min(x for x in (PREV[p], new.get(p)) if x is not None) if (PREV[p] is not None or p in new) else None
    off = None
    if cur is not None:
        arr = T(TRIPS[cur][i])
        if best is None or arr < best:
            new[p] = arr
            off = ("improve", arr)
        else:
            off = ("no", arr)
    on = None
    if PREV[p] is not None:
        ready = PREV[p] + CHANGE
        cands = [t for t in TRIPS if T(TRIPS[t][i]) >= ready]
        if cands:
            e = min(cands, key=lambda t: T(TRIPS[t][i]))
            if cur is None or T(TRIPS[e][i]) < T(TRIPS[cur][i]):
                on = ("board", e, ready)
                if cur is not None:
                    rides[-1] = (rides[-1][0], rides[-1][1], i)
                rides.append((e, i, i))
                cur = e
            else:
                on = ("keep", cur, ready)
        else:
            on = ("none", cur, ready)
    if cur is not None and rides and rides[-1][0] == cur:
        rides[-1] = (cur, rides[-1][1], i)
    steps.append((i, off, on, dict(new), list(rides), cur))

assert [s[0] for s in steps] == [1, 2, 3, 4, 5]
assert steps[0][2] == ("board", "T3", T("8:12"))
assert steps[1][1] == ("improve", T("8:20")) and steps[1][2][0] == "none"
assert steps[2][1] == ("no", T("8:24")) and steps[2][2] == ("board", "T2", T("7:50"))
assert steps[3][1] == ("no", T("8:01")) and steps[3][2] == ("board", "T1", T("7:25"))
assert steps[4][1] == ("improve", T("7:35"))
assert new == {"C": T("8:20"), "F": T("7:35")}

TEXT = [
    "Round k scans the route from its first marked stop, B (A did not change in round k − 1). Current trip: none.",
    "B: get off: no trip yet. Get on: 8:10 + 2 min = 8:12, the earliest trip from there is T3 (8:14).",
    "C: get off: T3 arrives at 8:20, earlier than 8:38: new label, mark C. Get on: 8:38 + 2 = 8:40, no trip.",
    "D: get off: T3 at 8:24, but 7:48 is better. Get on: 7:48 + 2 = 7:50 catches T2 (7:54), earlier: switch.",
    "E: get off: T2 at 8:01, but 7:23 is better. Get on: 7:23 + 2 = 7:25 catches T1 (7:31), earlier: switch.",
    "F: get off: T1 arrives at 7:35: new label, mark F. Round k + 1 scans the routes through C and F.",
]

X0, DX = 0.0, 1.55
xs = [X0 + DX * i for i in range(len(STOPS))]
Y_HEAD, Y_TRIP = 6.15, {"T1": 5.45, "T2": 4.85, "T3": 4.25}
Y_ROUTE, Y_PREV, Y_NEW, Y_TEXT = 3.35, 2.55, 1.9, 0.95
LEFT = -2.35


def frame(idx):
    fig, ax = plt.subplots(figsize=(12.2, 4.9))
    ax.set_xlim(LEFT - 0.1, xs[-1] + 0.95)
    ax.set_ylim(0.55, 6.6)
    ax.axis("off")
    state = steps[idx - 1] if idx > 0 else None
    cur_i = state[0] if state else None
    # current stop: orange frame over the whole column
    if cur_i is not None:
        ax.add_patch(mpatches.FancyBboxPatch((xs[cur_i] - 0.62, Y_NEW - 0.36), 1.24, Y_HEAD - Y_NEW + 0.72,
                                             boxstyle="round,pad=0.02,rounding_size=0.12", fc="none", ec=ORANGE,
                                             lw=2.6, zorder=6))
    # rides of the current scan: earlier rides pale, the active one blue
    if state:
        rides = state[4]
        for r, (trip, a, b) in enumerate(rides):
            active = r == len(rides) - 1
            ax.add_patch(mpatches.FancyBboxPatch((xs[a] - 0.5, Y_TRIP[trip] - 0.24), xs[b] - xs[a] + 1.0, 0.48,
                                                 boxstyle="round,pad=0.02,rounding_size=0.18",
                                                 fc=BLUE if active else PALEBLUE, ec="none", zorder=1))
        for r in range(1, len(rides)):   # switches: arrow from the old trip to the new one
            (t0, _, b0), (t1, a1, _) = rides[r - 1], rides[r]
            ax.annotate("", xy=(xs[a1] + 0.56, Y_TRIP[t1]), xytext=(xs[b0] + 0.56, Y_TRIP[t0]),
                        arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4, mutation_scale=13), zorder=7)
    # header and timetable
    ax.text(LEFT, Y_HEAD, "stop", ha="left", va="center", color=GREY, fontsize=14)
    for x, p in zip(xs, STOPS):
        ax.text(x, Y_HEAD, p, ha="center", va="center", fontsize=17, fontweight="bold", color=INK)
    for trip, y in Y_TRIP.items():
        ax.text(LEFT, y, "trip " + trip, ha="left", va="center", color=INK, fontsize=15)
        active_cells = set()
        if state:
            t_, a_, b_ = state[4][-1]
            if t_ == trip:
                active_cells = set(range(a_, b_ + 1))
        for i, (x, t) in enumerate(zip(xs, TRIPS[trip])):
            ax.text(x, y, t, ha="center", va="center", fontsize=15, zorder=3,
                    color="white" if i in active_cells else INK, fontweight="bold" if i in active_cells else "normal")
    # the route with marked stops
    ax.plot([xs[0], xs[-1]], [Y_ROUTE, Y_ROUTE], color=INK, lw=2.2, zorder=2, solid_capstyle="round")
    newly = set(state[3]) if state else set()
    for x, p in zip(xs, STOPS):
        if p in newly:
            fc, ec = GREEN, GREEN
        elif p in MARKED:
            fc, ec = INK, INK
        else:
            fc, ec = "white", INK
        ax.plot(x, Y_ROUTE, "o", ms=13, mfc=fc, mec=ec, mew=2, zorder=4)
    ax.text(LEFT, Y_ROUTE + 0.13, "route", ha="left", va="center", color=GREY, fontsize=14)
    ax.plot(LEFT + 0.08, Y_ROUTE - 0.27, "o", ms=7, mfc=INK, mec=INK, zorder=4)
    ax.text(LEFT + 0.22, Y_ROUTE - 0.27, "marked", ha="left", va="center", color=GREY, fontsize=11)
    # labels
    ax.text(LEFT, Y_PREV, r"round $k-1$", ha="left", va="center", color=INK, fontsize=15)
    ax.text(LEFT, Y_NEW, r"round $k$", ha="left", va="center", color=INK, fontsize=15)
    for x, p in zip(xs, STOPS):
        ax.text(x, Y_PREV, hm(PREV[p]), ha="center", va="center", fontsize=15,
                color=INK, fontweight="bold" if p in MARKED else "normal")
        v = state[3].get(p) if state else None
        ax.text(x, Y_NEW, hm(v) if v is not None else "–", ha="center", va="center", fontsize=15,
                color=GREEN if v is not None else GREY, fontweight="bold" if v is not None else "normal")
    ax.text(LEFT, Y_TEXT, TEXT[idx], ha="left", va="center", fontsize=14.5, color=INK)
    save(fig, f"raptor-scan-{idx}.svg")


for k in range(6):
    frame(k)
print("wrote raptor-scan-0..5.svg; new labels:", {p: hm(t) for p, t in new.items()})
