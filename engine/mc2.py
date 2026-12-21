"""Two-layer Monte Carlo: random worlds (economic seed) × random decisions (bot personalities).

Full crossed design: every personality set k is used in every world, so the effects of world and decisions can be
separated (two-way ANOVA per major). The first world is always run1's seed (2027) so the run1 agents can be
compared with every personality in exactly the same world.
"""
import csv
import json
import os
import statistics
from concurrent.futures import ProcessPoolExecutor

from . import params as P
from . import sim
from . import bot
from .persona import DEFAULT, KNOBS, KNOB_LABEL, sample

# NOTE: "married" appears twice (outcome and knob), as in the original CSV layout; DictWriter writes the knob value.
FIELDS = ["world", "persona", "pid", "major", "real_wealth_mn", "happiness", "health", "unemployed_years", "married",
          "children", "city", "owns_house", "job"] + list(KNOBS)


def personas_for(k):
    """Personality set k for the 8 people. k = -1 means the default bot."""
    return {pid: (DEFAULT if k < 0 else sample(f"{k}-{pid}")) for pid, _, _ in P.PEOPLE}


def run_one(args):
    world, k, rules = args
    st = sim.new_state(world)
    if rules:
        st["rules"] = dict(rules)
    st["bot_persona"] = personas_for(k)
    while st["turn"] < P.N_TURNS:
        dec = {pid: bot.decide(st, pid) for pid in st["people"]}
        sim.step(st, dec, None)
    rows = []
    for pid, p in st["people"].items():
        h = p["history"][-1]
        q = st["bot_persona"][pid]
        rows.append({"world": world, "persona": k, "pid": pid, "major": p["major"],
                     "real_wealth_mn": round(h["real_wealth_2027"] / 1e6, 1),
                     "happiness": round(h["attributes"]["happiness"], 1), "health": round(h["attributes"]["health"], 1),
                     "unemployed_years": p["unemployed_years"], "married": int(h["family"]["married"]),
                     "children": h["family"]["children"], "city": p["city"], "owns_house": int(bool(p["fin"]["houses"])),
                     "job": h["job"].split(" · ")[0][:60],
                     **{kn: round(fn(q), 3) for kn, fn in KNOBS.items()}})
    return rows


def run(out_dir, worlds=60, personas=30, jobs=None, rules=None, base_world=2027):
    os.makedirs(out_dir, exist_ok=True)
    wl = [base_world] + [1000 + i for i in range(worlds - 1)]
    tasks = [(w, k, rules) for w in wl for k in list(range(personas)) + [-1]]
    path = os.path.join(out_dir, "results.csv")
    done = 0
    with open(path, "w", newline="", encoding="utf-8") as fh, ProcessPoolExecutor(max_workers=jobs) as ex:
        wr = csv.DictWriter(fh, fieldnames=FIELDS)
        wr.writeheader()
        for rows in ex.map(run_one, tasks, chunksize=4):
            wr.writerows(rows)
            done += 1
            if done % 100 == 0:
                print(f"  {done}/{len(tasks)} runs", flush=True)
    with open(os.path.join(out_dir, "config.json"), "w", encoding="utf-8") as fh:
        json.dump({"worlds": wl, "personas": personas, "rules": rules}, fh)
    return path
