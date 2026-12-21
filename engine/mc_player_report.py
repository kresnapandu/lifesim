"""Per-player Monte Carlo report (output of engine/mc_player.py).  Usage: python -m engine.mc_player_report runs/mc_player"""
import csv
import json
import os
import statistics
import sys
from collections import defaultdict

from . import params as P

NAMES = {pid: name for pid, name, _ in P.PEOPLE}
MAJOR = {pid: major for pid, _, major in P.PEOPLE}


def pct(xs, q):
    xs = sorted(xs)
    i = (len(xs) - 1) * q
    lo, hi = int(i), min(int(i) + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


def rank_pct(xs, v):
    return 100 * sum(x < v for x in xs) / len(xs)


def fmt(x):
    return f"{x:,.0f}"


def main(out):
    rows = list(csv.DictReader(open(os.path.join(out, "results.csv"), encoding="utf-8")))
    clones = json.load(open(os.path.join(out, "clones.json"), encoding="utf-8"))
    cfg = json.load(open(os.path.join(out, "config.json"), encoding="utf-8"))
    W = defaultdict(dict)       # (tag, pid) -> world -> wealth
    R = defaultdict(list)
    for r in rows:
        W[(r["tag"], r["pid"])][int(r["world"])] = float(r["real_wealth_mn"])
        R[(r["tag"], r["pid"])].append(r)
    pids = [pid for pid, _, _ in P.PEOPLE]
    worlds = cfg["worlds"]
    runs = list(cfg["runs"])
    L = [f"# Per-player Monte Carlo: personality clones in {len(worlds)} worlds", "",
         f"Each LLM agent from {', '.join(runs)} is turned into a bot that imitates its decisions: investment mix, time "
         "split, the career tracks it chose, age at marriage and at having children, when and what home it bought, "
         "support for its parents, and how it reacted when markets fell. The clone's living-cost cap is fitted so that "
         "its spending-to-income ratio matches the original agent. The clones then live in the same random economic "
         "worlds as everyone else (worlds 1000–" + str(worlds[-1]) + "), together with the default bot as a paired "
         "comparison.", "",
         "All figures are real net worth at age 40 (2049), in millions of 2027 rupiah.", "",
         "**Limitation:** a clone only imitates the broad strokes. Specific moments, such as which job offer was "
         "taken or when the agent resigned, are not copied. So a clone's figure means \"a person with that lifestyle "
         "and those choices\", not the agent itself.", ""]

    # 1. validation
    L += ["## 1. How close the clone is to the original (original world, original rules)", "",
          "| Person | " + " | ".join(f"{r.capitalize()} original | Clone {r}" for r in runs) + " |",
          "|---|" + "---|---|" * len(runs)]
    for pid in pids:
        cells = []
        for run in runs:
            seed = cfg["runs"][run]["seed"]
            v = W[(f"valid-{run}", pid)].get(seed)
            cells += [fmt(clones[run][pid]["_actual_wealth"]), fmt(v) if v is not None else "-"]
        L.append(f"| {NAMES[pid]} | " + " | ".join(cells) + " |")
    L += ["", "A large gap means the agent's result was driven more by specific moments than by its general style.", ""]

    # 2. spread per player
    for i, run in enumerate(runs):
        L += [f"## 2{'abcdefgh'[i]}. Wealth spread of the {run} clones", "",
              "| Person | p10 | p25 | Median | p75 | p90 | P(≥1 bn) | Original world is at percentile | "
              "Mean years unemployed |",
              "|---|---|---|---|---|---|---|---|---|"]
        seed = cfg["runs"][run]["seed"]
        order = sorted(pids, key=lambda pid: -statistics.median(W[(run, pid)].values()))
        for pid in order:
            xs = list(W[(run, pid)].values())
            own = W[(f"valid-{run}", pid)].get(seed)
            ung = statistics.mean(int(r["unemployed_years"]) for r in R[(run, pid)])
            L.append(f"| {NAMES[pid]} | {fmt(pct(xs, .1))} | {fmt(pct(xs, .25))} | **{fmt(pct(xs, .5))}** | "
                     f"{fmt(pct(xs, .75))} | {fmt(pct(xs, .9))} | {100 * sum(x >= 1000 for x in xs) / len(xs):.0f}% | "
                     f"p{rank_pct(xs, own):.0f} | {ung:.1f} |")
        note = ("Note: the original world uses that run's old rules, so the comparison is somewhat rough."
                if cfg["runs"][run].get("rules") else "")
        L += ["", "The \"original world\" column shows how lucky that run's world was for this strategy. " + note, ""]

    # 3. strategy vs default bot (paired)
    L += ["## 3. Agent strategy vs default bot in the same world", "",
          "The difference is computed per world (clone − default bot of the same major), so the economic fate is "
          "exactly the same.", "",
          "| Person | " + " | ".join(f"Median difference {r} | Clone {r} wins" for r in runs) + " | Default bot median |",
          "|---|" + "---|---|" * len(runs) + "---|"]
    for pid in pids:
        cells = []
        for run in runs:
            d = [W[(run, pid)][w] - W[("default", pid)][w] for w in worlds]
            cells += [f"{'+' if statistics.median(d) >= 0 else ''}{fmt(statistics.median(d))}",
                      f"{100 * sum(x > 0 for x in d) / len(d):.0f}%"]
        L.append(f"| {NAMES[pid]} | " + " | ".join(cells) + f" | {fmt(statistics.median(W[('default', pid)].values()))} |")
    L.append("")

    # 4. fate vs decisions
    L += ["## 4. Fate vs decisions", "",
          "Width of fate = p10–p90 distance of the same clone across different worlds. Decision effect = distance "
          "between the highest and lowest clone median across runs (same major, different decisions).", "",
          "| Major (person) | " + " | ".join(f"Width of fate {r}" for r in runs) + " | Decision effect across runs |",
          "|---|" + "---|" * (len(runs) + 1)]
    for pid in pids:
        xs = [list(W[(r, pid)].values()) for r in runs]
        meds = [statistics.median(x) for x in xs]
        L.append(f"| {P.MAJOR_LABEL[MAJOR[pid]]} ({NAMES[pid]}) | " + " | ".join(fmt(pct(x, .9) - pct(x, .1)) for x in xs) +
                 f" | {fmt(max(meds) - min(meds))} |")
    L.append("")

    # 5. who is richest
    L += ["## 5. How often each person ends up the richest", "",
          "| Person | " + " | ".join(f"Clone {r}" for r in runs) + " |", "|---|" + "---|" * len(runs)]
    wins = {run: defaultdict(int) for run in runs}
    for run in runs:
        for w in worlds:
            top = max(pids, key=lambda pid: W[(run, pid)][w])
            wins[run][top] += 1
    for pid in pids:
        L.append(f"| {NAMES[pid]} | " + " | ".join(f"{100 * wins[r][pid] / len(worlds):.0f}%" for r in runs) + " |")
    L.append("")

    # 6. clone settings
    L += ["## 6. Clone settings", "", "| Clone | Stocks | Max living cost | Work+overtime | Side work | Applications/yr | "
          "Mobility | Career tracks | Marriage/children | Home | Parent support |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for run in runs:
        for pid in pids:
            q = clones[run][pid]
            mar = f"age {q['marriage_age']} / {q['target_children']} children" if q["wants_marriage"] else "no"
            hm = (f"{q['house_type'].replace('house_', '')} at age {q['house_age']}, down payment "
                  f"{q['down_payment_percent']}%") if q["buy_house"] else "no"
            L.append(f"| {NAMES[pid]} {run} | {q['allocation']['stocks']}% | {q['living_ratio']:.2f} | "
                     f"{q['time']['main_work'] + q['overtime']} | {q['time']['side_work']} | {q['applications_per_year']} | "
                     f"{q['mobility']} | {', '.join(q['favorite_tracks'])} | {mar} | {hm} | {q['parent_support_max']:.2f} |")
    path = os.path.join(out, "report.md")
    open(path, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(path)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "runs/mc_player")
