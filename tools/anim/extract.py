"""Collect the real simulation data behind the README animations -> tools/anim/data.js.

  python tools/anim/extract.py

Nothing is invented: every line, dot and number comes from run2, the economy engine, runs/mc_monthly (or
runs/mc_million once it is finished) and the what-if replay.
"""
import base64
import copy
import csv
import io
import json
import pickle
import sys
from datetime import date
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from engine import economy as E, params as P, sim, whatif as W          # noqa: E402
from engine.mc_million import PIDS, Recorder, month_labels              # noqa: E402

MONTHLY = ROOT / "runs" / "mc_monthly"
MILLION = ROOT / "runs" / "mc_million"
SHORT = {"Visual Communication Design": "Visual Comm. Design", "Education (Teacher)": "Education (Teacher)"}


def r(xs, k=1):
    return [round(float(x), k) for x in xs]


def race():
    """Median, p10 and p90 real wealth per month per major (Rp million, 2027 rupiah)."""
    src = MILLION if (MILLION / "major_ranking.csv").exists() else MONTHLY
    rows = {}
    for x in csv.DictReader(open(src / "monthly_wealth_by_major.csv", encoding="utf-8")):
        d = rows.setdefault(x["major"], {"major": SHORT.get(x["major"], x["major"]), "agent": x["agent"], "med": [],
                                         "lives": int(x["lives"])})
        d["med"].append(float(x["median_mn"]))
        d["p10"], d["p90"] = float(x["p10_mn"]), float(x["p90_mn"])
    out = sorted(rows.values(), key=lambda d: -d["med"][-1])
    return {"lives": out[0]["lives"], "series": out}


def year():
    """Andi, run2, August 2036 - July 2037: what the agent read, decided, and what then happened day by day."""
    daily = [x for x in csv.DictReader(open(ROOT / "runs/run2/daily_wealth.csv", encoding="utf-8")) if x["pid"] == "andi"]
    d36 = [x for x in daily if "2036-08-01" <= x["date"] < "2037-08-01"]
    st = json.load(open(ROOT / "runs/run2/state.json", encoding="utf-8"))
    hist = {h["year"]: h for h in st["people"]["andi"]["history"]}
    rooms = {}
    for y in (2027, 2033, 2036, 2042, 2048):                    # Andi's room: first card of each diorama frame
        im = Image.open(ROOT / f"docs/img/run2_{y}.png").convert("RGB").crop((31, 245, 531, 491))
        buf = io.BytesIO()
        im.save(buf, "PNG", optimize=True)
        rooms[y] = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    return {"days": [round(int(x["net_worth_real"]) / 1e6, 2) for x in d36], "rooms": rooms,
            "events": hist[2036]["events"],
            "yearly": [round(h["real_wealth_2027"] / 1e6, 1) for h in st["people"]["andi"]["history"]],
            "jobs": [h["job"] for h in st["people"]["andi"]["history"]]}


def worlds(seeds):
    out = []
    for s in seeds:
        eco = E.new_economy(s)
        reg, path = [], []
        for t in range(P.N_TURNS):
            y = E.draw_year(eco, t)
            reg.append(y["regime"])
            for i, day in enumerate(y["days"]):
                if day.day % 10 == 1 and day.day < 30:
                    path.append(round(y["path"]["stocks"][i] / (y["cpi_path"][i] / eco["cpi_start"]), 4))
            E.close_year(eco, y)
        out.append({"seed": s, "regime": reg, "stocks": path})
    return out


def lives(seeds):
    """Every life of one major (3 styles x 50 variants x 200 worlds), and one variant in all 200 worlds."""
    z = np.load(MONTHLY / "monthly.npz")
    a = z["andi"]
    one = a[50 * 200:51 * 200]                                  # style run2, variant 0
    keep = sorted(set(range(0, 264, 3)) | {263})
    return {"months": keep, "one": [r(x[keep], 0) for x in one], "one_final": r(one[:, -1], 1),
            "chosen": [s - 1000 for s in seeds], "all": r(a[:, -1], 0), "median": round(float(np.median(a[:, -1])), 1)}


def whatif():
    """Eka in run1: replay the recorded life, then cancel each big decision in turn while the luck stays the same."""
    run, pid = "runs/run1", "eka"
    ref = {x["label"]: x for x in csv.DictReader(open(ROOT / "runs/whatif/results.csv", encoding="utf-8"))
           if x["run"] == "run1" and x["pid"] == pid}
    total = sum(1 for _ in open(ROOT / "runs/whatif/results.csv", encoding="utf-8")) - 1
    rec = Recorder()
    saved, sim._NullWriter = sim._NullWriter, lambda: rec
    try:
        decs, snaps, _, _, tape = W.base_replay(run)
        base = list(rec.x[pid])
        alts = []
        for t, kind, label, fn in W.variants(decs, pid):
            if "cancel" not in label:
                continue
            ds = copy.deepcopy(decs)
            fn(ds)
            st = pickle.loads(snaps[t])
            rec = Recorder()
            sim.TAPE = {"mode": "play", "data": tape}
            while st["turn"] < P.N_TURNS:
                sim.step(st, copy.deepcopy(ds[st["turn"]]), None)
            sim.TAPE = None
            final = st["people"][pid]["history"][-1]["real_wealth_2027"] / 1e6
            assert abs(final - float(ref[label]["wealth_without_mn"])) < 0.2, (label, final, ref[label])
            alts.append({"t": t, "kind": kind, "label": label.split(" | ")[0], "y": r(rec.x[pid], 1),
                         "value": float(ref[label]["value_mn"])})
    finally:
        sim._NullWriter, sim.TAPE = saved, None
    return {"base": r(base, 1), "alts": alts, "total": total}


def main():
    import os
    os.chdir(ROOT)
    seeds = [1015, 1012, 1006]
    data = {"generated": date.today().isoformat(), "months": month_labels(), "race": race(), "year": year(),
            "worlds": worlds(seeds), "lives": lives(seeds), "whatif": whatif()}
    out = ROOT / "tools" / "anim" / "data.js"
    out.write_text("window.DATA = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(out, round(out.stat().st_size / 1e6, 2), "MB")
    print("race:", [(s["major"], s["med"][-1]) for s in data["race"]["series"]])
    print("one life:", [data["lives"]["one_final"][s - 1000] for s in seeds], "median all", data["lives"]["median"])
    print("what-if:", data["whatif"]["base"][-1], sorted((a["value"], a["label"]) for a in data["whatif"]["alts"])[-3:])
    y = data["year"]
    print("year:", len(y["days"]), y["days"][0], y["days"][-1], y["events"])


if __name__ == "__main__":
    main()
