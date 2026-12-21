"""Replay a run with the current engine, using the agents' recorded decisions.

Usage: python tools/replay.py runs/run1 OUT_DIR
Seed and state["rules"] are taken from the original run. Prints original vs replayed final real wealth.
Note: agent decisions do not change even when earlier results differ (agents do not react again).
"""
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine import params as P, sim  # noqa: E402
from engine.__main__ import load_decisions  # noqa: E402


def main(src, out):
    orig = sim.load_state(src)
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(out)
    shutil.copytree(os.path.join(src, "decisions"), os.path.join(out, "decisions"))
    st = sim.new_state(orig["seed"])
    if orig.get("rules"):
        st["rules"] = dict(orig["rules"])
    while st["turn"] < P.N_TURNS:
        dec, _ = load_decisions(st, out, False)
        sim.step(st, dec, None)
    sim.save_state(st, out)
    rows = []
    for pid, p in st["people"].items():
        a = orig["people"][pid]["history"][-1]["real_wealth_2027"] / 1e6
        b = p["history"][-1]["real_wealth_2027"] / 1e6
        rows.append((pid, round(a), round(b)))
        print(f"{p['name']:6s} original {a:8,.0f}  replay {b:8,.0f}  ({b - a:+,.0f})")
    json.dump(rows, open(os.path.join(out, "comparison.json"), "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
