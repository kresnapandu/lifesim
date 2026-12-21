"""Per-player Monte Carlo: clone each LLM agent's personality, then run the clone in many worlds.

1. extract(run_dir): read the agent's decisions & history → the closest bot settings (persona).
2. fit living_ratio: grid search in the original world so the clone's spending/income ratio ≈ the agent's.
3. validate: clone in the original world (original run rules) vs the real agent's result.
4. run: clones of each run (RUNS) and the default bot in the same N worlds (paired) → wealth spread per player.

Usage:  python -m engine.mc_player --worlds 200 --out runs/mc_player
"""
import argparse
import copy
import csv
import glob
import json
import os
import statistics
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

from . import params as P
from . import sim
from . import bot
from .careers import TRACK
from .persona import DEFAULT

WORK = ("employed", "unemployed", "self_employed")
ASSETS = ("deposit", "bonds", "stocks", "gold", "bitcoin")
LABEL2TRACK = {t.label: tid for tid, t in TRACK.items()}
RUNS = {"run1": "runs/run1", "run2": "runs/run2", "run3": "runs/run3"}


def _track_of(job):
    if " — " not in job:
        return None
    label = job.split(" — ", 1)[1].rsplit(" (", 1)[0]
    return LABEL2TRACK.get(label)


def _med(xs, default):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else default


def extract(run_dir):
    st = json.load(open(os.path.join(run_dir, "state.json"), encoding="utf-8"))
    eco_hist = st["eco"]["history"]
    out = {}
    for pid, p in st["people"].items():
        hist = p["history"]
        by_year = {h["year"]: h for h in hist}
        decs = {}
        for f in glob.glob(os.path.join(run_dir, "decisions", "*", f"{pid}.json")):
            y = int(os.path.basename(os.path.dirname(f)))
            try:
                decs[y] = json.load(open(f, encoding="utf-8"))
            except (OSError, ValueError):
                pass
        work_years = [y for y in sorted(decs) if by_year.get(y - 1, {}).get("status") in WORK]
        q = copy.deepcopy(DEFAULT)
        q["name"] = f"clone-{os.path.basename(run_dir)}-{pid}"
        # investment allocation
        acc = Counter()
        for y in work_years:
            a = decs[y].get("finance", {}).get("surplus_allocation") or {}
            row = {"deposit": a.get("deposit", 0) + a.get("cash", 0) + a.get("fixed_income", 0), "bonds": a.get("bonds", 0),
                   "stocks": a.get("stocks", 0), "gold": a.get("gold", 0), "bitcoin": a.get("bitcoin", 0)}
            tot = sum(row.values())
            if tot > 0:
                for k in ASSETS:
                    acc[k] += row[k] / tot
        if acc:
            tot = sum(acc.values())
            q["allocation"] = {k: round(100 * acc[k] / tot) for k in ASSETS}
        # time & overtime
        keys = list(DEFAULT["time"])
        ws = [decs[y].get("time") for y in work_years if decs[y].get("time")]
        if ws:
            w = {k: statistics.mean(x.get(k, 0) for x in ws) for k in keys}
            tot = sum(w.values()) or 1
            w = {k: round(v * 100 / tot) for k, v in w.items()}
            w["main_work"] += 100 - sum(w.values())
            q["time"] = w
            q["overtime"] = round(statistics.mean(x.get("overtime", 0) for x in ws))
        # applications per year while employed
        apps = [len(decs[y].get("career", {}).get("apply") or []) for y in work_years
                if by_year.get(y - 1, {}).get("status") == "employed"]
        q["applications_per_year"] = max(0, min(3, round(statistics.mean(apps)))) if apps else 1
        # panic selling: the year after the IHSG fell >20%
        sells = []
        for y in work_years:
            prev = [e for e in eco_hist if e["year"] == y - 1]
            if prev and prev[0]["returns"]["stocks"] < -0.20:
                js = decs[y].get("finance", {}).get("sell") or {}
                sells.append(min(100, js.get("stocks", 0)) / 100)
        q["panic_sell"] = round(statistics.mean(sells), 2) if sells else 0.0
        # cities, career tracks
        cities, tracks = set(), Counter()
        for h in hist:
            if h["status"] in WORK and h["year"] > 2027:
                t = _track_of(h["job"])
                if t:
                    tracks[t] += 1
                c = h["job"].rsplit("(", 1)[-1].rstrip(")") if "(" in h["job"] else None
                if c:
                    cities.add(c)
        q["mobility"] = "anywhere" if len(cities) > 1 else "local"
        q["favorite_tracks"] = sorted(tracks)
        # family
        married_age = next((h["age"] for h in hist if h["family"]["married"]), None)
        child_age = next((h["age"] for h in hist if h["family"]["children"] > 0), None)
        q["wants_marriage"] = married_age is not None
        q["marriage_age"] = married_age or 30
        q["target_children"] = len(p["family"]["children"])
        q["child_age"] = child_age or 30
        # parents
        ratios = []
        for y in work_years:
            b = decs[y].get("life", {}).get("parent_support_per_month") or 0
            g = by_year.get(y - 1, {}).get("monthly_salary") or 0
            if b and g:
                ratios.append(b / (0.85 * g))
        q["parent_support_max"] = round(min(0.5, max(ratios)), 2) if ratios else 0.05
        paid = any(decs[y].get("life", {}).get("pay_parent_bill") for y in decs)
        q["parent_bill_multiple"] = 1.0 if paid else 5.0
        # house: first property purchase
        q["buy_house"] = False
        for y in sorted(decs):
            buys = [b for b in decs[y].get("finance", {}).get("buy") or [] if b.get("kind") in ("house", "apartment")]
            if buys:
                b = buys[0]
                price = P.PROPERTY_TYPES.get(b.get("type"), P.PROPERTY_TYPES["house_small"])["price"][0]
                q.update(buy_house=True, house_age=by_year.get(y - 1, {}).get("age", 28),
                         house_type=b.get("type") if str(b.get("type")).startswith("house_")
                         else ("house_medium" if price >= 1000 else "house_small"),
                         down_payment_percent=int(b.get("down_payment_percent", 20)))
                break
        # other
        q["emergency_fund"] = round(_med([decs[y].get("finance", {}).get("emergency_fund_months") for y in work_years], 6))
        q["charity"] = _med([decs[y].get("spending", {}).get("charity_percent") for y in work_years], 2.5)
        hc = [decs[y].get("spending", {}).get("homecoming") for y in work_years]
        q["homecoming"] = sum(bool(m) for m in hc) * 2 >= len(hc) if hc else True
        q["pursue_specialist"] = any(str(decs[y].get("career", {}).get("further_study") or "").startswith("residency")
                                     for y in decs)
        if q["pursue_specialist"] and "dr_specialist" not in q["favorite_tracks"]:
            q["favorite_tracks"].append("dr_specialist")      # if accepted into PPDS, the specialist track stays open
        # target spending/income ratio (for fitting living_ratio)
        sr = [h["spending_year"] / h["income_year"] for h in hist
              if h["status"] == "employed" and h["income_year"] > 0]
        q["_target_spend"] = round(_med(sr, 0.6), 3)
        q["_actual_wealth"] = round(hist[-1]["real_wealth_2027"] / 1e6, 1)
        out[pid] = q
    return out


def _spend_ratio(p):
    sr = [h["spending_year"] / h["income_year"] for h in p["history"]
          if h["status"] == "employed" and h["income_year"] > 0]
    return _med(sr, 0.0)


def simulate(args):
    world, personas, rules, tag = args
    st = sim.new_state(world)
    if rules:
        st["rules"] = dict(rules)
    if personas is None:        # default bot: use the original DEFAULT object (the bot checks its identity)
        personas = {pid: DEFAULT for pid, _, _ in P.PEOPLE}
    else:
        personas = {pid: {k: v for k, v in q.items() if not k.startswith("_")} for pid, q in personas.items()}
    st["bot_persona"] = personas
    while st["turn"] < P.N_TURNS:
        sim.step(st, {pid: bot.decide(st, pid) for pid in st["people"]}, None)
    rows = []
    for pid, p in st["people"].items():
        h = p["history"][-1]
        rows.append({"tag": tag, "world": world, "pid": pid, "major": p["major"],
                     "real_wealth_mn": round(h["real_wealth_2027"] / 1e6, 1),
                     "happiness": round(h["attributes"]["happiness"], 1), "unemployed_years": p["unemployed_years"],
                     "married": int(h["family"]["married"]), "children": h["family"]["children"],
                     "owns_house": int(bool(p["fin"]["houses"])), "spend_ratio": round(_spend_ratio(p), 3),
                     "job": h["job"][:70]})
    return rows


def fit_living_ratio(clones, world, rules, ex):
    """Grid of living_ratio in the original world; per person pick the one whose spending ratio is closest to the agent's."""
    grid = [round(0.30 + 0.05 * i, 2) for i in range(13)]      # 0.30 .. 0.90
    tasks = []
    for r in grid:
        ps = {pid: {**q, "living_ratio": r} for pid, q in clones.items()}
        tasks.append((world, ps, rules, f"grid{r}"))
    errs = {}
    for r, rows in zip(grid, ex.map(simulate, tasks)):
        for row in rows:
            errs.setdefault(row["pid"], []).append((abs(row["spend_ratio"] - clones[row["pid"]]["_target_spend"]), r))
    for pid, es in errs.items():
        # If the living-cost cap does not bind in the original world, many values tie. The first (0.30) used to be
        # picked, making the clone very frugal in other worlds. Now, among the ties (within 0.01 of the best), the one
        # closest to the agent's actual spending ratio is chosen.
        lo = min(e for e, _ in es)
        tied = [r for e, r in es if e <= lo + 0.01]
        clones[pid]["living_ratio"] = min(tied, key=lambda r: abs(r - clones[pid]["_target_spend"]))
    return clones


def main():
    ap = argparse.ArgumentParser(description="Per-player Monte Carlo: clones of each agent in many worlds.")
    ap.add_argument("--worlds", type=int, default=200)
    ap.add_argument("--out", default="runs/mc_player")
    ap.add_argument("--jobs", type=int, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    clones, meta = {}, {}
    with ProcessPoolExecutor(max_workers=a.jobs) as ex:
        for run, d in RUNS.items():
            st = json.load(open(os.path.join(d, "state.json"), encoding="utf-8"))
            meta[run] = {"seed": st["seed"], "rules": st.get("rules")}
            c = extract(d)
            clones[run] = fit_living_ratio(c, st["seed"], st.get("rules"), ex)
            print(f"{run}: clones built & living_ratio fitted", flush=True)
        json.dump(clones, open(os.path.join(a.out, "clones.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        # validation in the original world with the original run rules
        val = list(ex.map(simulate, [(meta[r]["seed"], clones[r], meta[r]["rules"], f"valid-{r}") for r in RUNS]))
        worlds = [1000 + i for i in range(a.worlds)]
        tasks = [(w, ps, None, tag) for w in worlds
                 for tag, ps in [(r, clones[r]) for r in RUNS] + [("default", None)]]
        path = os.path.join(a.out, "results.csv")
        with open(path, "w", newline="", encoding="utf-8") as fh:
            wr = None
            for rows in val + [None]:
                if rows is None:
                    break
                wr = wr or csv.DictWriter(fh, fieldnames=list(rows[0]))
                if fh.tell() == 0:
                    wr.writeheader()
                wr.writerows(rows)
            for i, rows in enumerate(ex.map(simulate, tasks, chunksize=4), 1):
                wr.writerows(rows)
                if i % 100 == 0:
                    print(f"  {i}/{len(tasks)}", flush=True)
    json.dump({"worlds": worlds, "runs": meta}, open(os.path.join(a.out, "config.json"), "w"), indent=1)
    print("done:", path)


if __name__ == "__main__":
    main()
