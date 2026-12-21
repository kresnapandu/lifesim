"""Per-player Monte Carlo with decisions randomized around each agent's style.

Each agent's clone (runs/mc_player/clones.json) gets N variants: every decision is nudged a little
(stock share ±10 points, living cost ±10%, marriage age ±2 yrs, sometimes another career, ...).
Each variant (all 8 people at once, shared job market) runs in the same W worlds.
The result is wealth per player after averaging out both world luck AND small decision details.

Usage:  python -m engine.mc_jitter --variants 50 --worlds 200 --out runs/mc_jitter
        python -m engine.mc_jitter --report-only --out runs/mc_jitter
"""
import argparse
import copy
import csv
import json
import os
import random
import statistics
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor

from . import params as P
from .mc_player import simulate
from .persona import KNOBS, KNOB_LABEL

EXTRA = {"favorite_career": "Stay on the agent's career track", "pursue_specialist": "Pursue specialist (doctor)"}
NAMES = {pid: name for pid, name, _ in P.PEOPLE}


def perturb(q, seed):
    """One decision variant around clone q (deterministic from the seed)."""
    r = random.Random(f"jitter-{seed}")
    q = copy.deepcopy(q)
    a = q["allocation"]
    stocks = min(90, max(0, a["stocks"] + r.uniform(-10, 10)))
    gold = min(40, max(0, a["gold"] + r.uniform(-5, 5)))
    rest_old = max(1e-9, a["deposit"] + a["bonds"] + a["bitcoin"])
    rest_new = max(0, 100 - stocks - gold)
    q["allocation"] = {"deposit": round(a["deposit"] / rest_old * rest_new), "bonds": round(a["bonds"] / rest_old * rest_new),
                       "stocks": round(stocks), "gold": round(gold), "bitcoin": round(a["bitcoin"] / rest_old * rest_new)}
    q["living_ratio"] = round(min(0.95, max(0.30, q["living_ratio"] * r.uniform(0.9, 1.1))), 3)
    w = dict(q["time"])
    for k, d in (("main_work", 5), ("side_work", 5), ("rest_family", 5), ("skill_study", 3), ("networking", 3)):
        w[k] = max(0, w[k] + r.uniform(-d, d))
    tot = sum(w.values()) or 1
    w = {k: round(v * 100 / tot) for k, v in w.items()}
    w["main_work"] += 100 - sum(w.values())
    q["time"] = w
    q["overtime"] = max(0, q["overtime"] + r.choice([-5, 0, 0, 5]))
    q["applications_per_year"] = min(3, max(0, q["applications_per_year"] + r.choice([-1, 0, 0, 1])))
    q["job_switch_threshold"] = round(q["job_switch_threshold"] * r.uniform(0.75, 1.25), 3)
    if r.random() < 0.15:
        q["mobility"] = "local" if q["mobility"] == "anywhere" else "anywhere"
    if r.random() < 0.2:
        q["favorite_tracks"] = []          # sometimes pick another career (all tracks of the major)
    q["marriage_age"] += r.randint(-2, 2)
    q["child_age"] = max(q["marriage_age"], q["child_age"] + r.randint(-2, 2))
    if r.random() < 0.3:
        q["target_children"] = max(0, q["target_children"] + r.choice([-1, 1]))
    if r.random() < 0.1:
        q["buy_house"] = not q["buy_house"]
    q["house_age"] += r.randint(-2, 2)
    q["parent_support_max"] = round(min(0.5, q["parent_support_max"] * r.uniform(0.8, 1.2)), 3)
    q["emergency_fund"] = max(1, q["emergency_fund"] + r.choice([-3, 0, 0, 3]))
    if r.random() < 0.2:
        q["panic_sell"] = round(r.uniform(0.2, 0.6), 2)
    if r.random() < 0.15:
        q["pursue_specialist"] = not q["pursue_specialist"]
    return q


def knob_values(q):
    v = {k: round(fn(q), 4) for k, fn in KNOBS.items()}
    v["favorite_career"] = 1.0 if q.get("favorite_tracks") else 0.0
    v["pursue_specialist"] = 1.0 if q.get("pursue_specialist") else 0.0
    return v


def variants(clones, run, n):
    return [{pid: perturb(q, f"{run}-{v}-{pid}") for pid, q in clones[run].items()} for v in range(n)]


def run(out, n_var, n_worlds, jobs):
    os.makedirs(out, exist_ok=True)
    clones = json.load(open("runs/mc_player/clones.json", encoding="utf-8"))
    worlds = [1000 + i for i in range(n_worlds)]
    var = {r: variants(clones, r, n_var) for r in clones}
    json.dump(var, open(os.path.join(out, "variants.json"), "w", encoding="utf-8"), ensure_ascii=False)
    tasks = [(w, var[r][v], None, f"{r}:{v}") for r in var for v in range(n_var) for w in worlds]
    path = os.path.join(out, "results.csv")
    done = set()
    if os.path.exists(path):           # resume if interrupted
        for row in csv.DictReader(open(path, encoding="utf-8")):
            done.add((row["tag"], int(row["world"])))
    tasks = [t for t in tasks if (t[3], t[0]) not in done]
    print(f"{len(tasks)} simulations left", flush=True)
    new = not done
    with open(path, "a", newline="", encoding="utf-8") as fh, ProcessPoolExecutor(max_workers=jobs) as ex:
        wr = None
        for i, rows in enumerate(ex.map(simulate, tasks, chunksize=8), 1):
            if wr is None:
                wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
                if new:
                    wr.writeheader()
            wr.writerows(rows)
            if i % 500 == 0:
                fh.flush()
                print(f"  {i}/{len(tasks)}", flush=True)
    json.dump({"variants": n_var, "worlds": worlds}, open(os.path.join(out, "config.json"), "w"))


def pct(xs, q):
    xs = sorted(xs)
    i = (len(xs) - 1) * q
    lo, hi = int(i), min(int(i) + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


def fmt(x):
    return f"{x:,.0f}"


def report(out):
    import numpy as np
    var = json.load(open(os.path.join(out, "variants.json"), encoding="utf-8"))
    base = defaultdict(list)            # clones without variation, from runs/mc_player
    for r in csv.DictReader(open("runs/mc_player/results.csv", encoding="utf-8")):
        if ":" not in r["tag"] and not r["tag"].startswith(("valid", "grid")):
            base[(r["tag"], r["pid"])].append(float(r["real_wealth_mn"]))
    W = defaultdict(lambda: defaultdict(dict))      # (run,pid) -> v -> world -> wealth
    for r in csv.DictReader(open(os.path.join(out, "results.csv"), encoding="utf-8")):
        run_, v = r["tag"].split(":")
        W[(run_, r["pid"])][int(v)][int(r["world"])] = float(r["real_wealth_mn"])
    pids = [pid for pid, _, _ in P.PEOPLE]
    runs = list(var)
    n_var = len(var[runs[0]])
    n_world = len(next(iter(W[(runs[0], pids[0])].values())))
    L = [f"# Per-player Monte Carlo: {n_var} decision variants × {n_world} worlds", "",
         "Each agent clone (see `runs/mc_player/report.md`) gets "
         f"{n_var} variants. Its decisions are nudged a little: stock share ±10 points, gold ±5, living-cost cap ±10%, "
         "time split ±3–5 points, overtime ±5, number of applications ±1, age at marriage and first child ±2 years, "
         "number of children ±1 (30%), buy a house or not (flipped 10%), age at house purchase ±2, support to parents "
         "±20%, emergency fund ±3 months, panic selling (20%), willing to work in another city (flipped 15%), and "
         "switching to another career track (20%). "
         "The eight people's variants run together (shared job market) in worlds 1000–"
         f"{999 + n_world}.", "",
         "This averages out both world luck (economy, layoffs, partners, illness) **and** small decision details. "
         "What remains is the value of each agent's lifestyle and strategy. Numbers are real net worth at age 40, "
         "in million 2027 rupiah.", ""]
    # 1. ranking
    stats = {}
    for run_ in runs:
        for pid in pids:
            vs = W[(run_, pid)]
            allx = [x for d in vs.values() for x in d.values()]
            means = [statistics.mean(d.values()) for d in vs.values()]
            stats[(run_, pid)] = {"median": statistics.median(allx), "p10": pct(allx, .1), "p90": pct(allx, .9),
                                  "mean": statistics.mean(allx), "v10": pct(means, .1), "v90": pct(means, .9),
                                  "exact": statistics.median(base[(run_, pid)]) if base[(run_, pid)] else None,
                                  "p1m": sum(x >= 1000 for x in allx) / len(allx)}
    allrank = sorted(stats, key=lambda k: -stats[k]["median"])
    L += ["## 1. Ranking without luck (all variants × all worlds)", "",
          "| # | Player | Median | p10 | p90 | P(≥1 bn) | Strategy range* | Exact clone (median) | Default bot, same major |",
          "|---|---|---|---|---|---|---|---|---|"]
    for i, k in enumerate(allrank, 1):
        s = stats[k]
        run_, pid = k
        dflt = statistics.median(base[("default", pid)]) if base[("default", pid)] else 0
        L.append(f"| {i} | {NAMES[pid]} ({run_}) | **{fmt(s['median'])}** | {fmt(s['p10'])} | {fmt(s['p90'])} | "
                 f"{100 * s['p1m']:.0f}% | {fmt(s['v10'])} – {fmt(s['v90'])} | {fmt(s['exact'])} | {fmt(dflt)} |")
    L += ["", f"\\* Average wealth (over {n_world} worlds) of the p10 vs p90 variant: how far small decision nudges can "
          "move the result. A narrow range = a stable strategy.", ""]
    # 2. effect of each nudge per player (regression of variant means on the knobs)
    keys = list(KNOBS) + list(EXTRA)
    label = {**KNOB_LABEL, **EXTRA}
    L += ["## 2. Decision nudges that raise/lower each player's wealth the most", "",
          f"Regression of each variant's average wealth (over all worlds) on its decision knobs, {', '.join(runs)} pooled "
          f"({len(runs) * n_var} variants per person, with a run indicator). Number = change in wealth when the knob moves "
          "by the tried variation (1 standard deviation). Only the 3 largest effects are shown, and only clear ones "
          "(|t| ≥ 2).", "", "| Player | Raises | Lowers | R² |", "|---|---|---|---|"]
    for pid in pids:
        X, y = [], []
        for run_ in runs:
            for v, d in W[(run_, pid)].items():
                kv = knob_values(var[run_][v][pid])
                X.append([kv[k] for k in keys] + [1.0 if run_ == r else 0.0 for r in runs[1:]])
                y.append(statistics.mean(d.values()))
        X, y = np.array(X), np.array(y)
        sd = X.std(axis=0)
        use = [i for i in range(X.shape[1]) if sd[i] > 1e-9]
        Z = (X[:, use] - X[:, use].mean(axis=0)) / sd[use]
        Z = np.column_stack([Z, np.ones(len(y))])
        beta, *_ = np.linalg.lstsq(Z, y, rcond=None)
        resid = y - Z @ beta
        dof = max(1, len(y) - Z.shape[1])
        s2 = resid @ resid / dof
        cov = s2 * np.linalg.pinv(Z.T @ Z)
        se = np.sqrt(np.maximum(np.diag(cov), 1e-12))
        r2 = 1 - resid @ resid / max(1e-9, ((y - y.mean()) ** 2).sum())
        eff = []
        for j, i in enumerate(use):
            if keys[i:i + 1] == ["pursue_specialist"] and P.PEOPLE[pids.index(pid)][2] != "medicine":
                continue
            if i < len(keys) and abs(beta[j] / se[j]) >= 2:
                eff.append((beta[j], label[keys[i]]))
        up = sorted([e for e in eff if e[0] > 0], reverse=True)[:3]
        dn = sorted([e for e in eff if e[0] < 0])[:3]
        f = lambda es: "; ".join(f"{n} {'+' if b > 0 else '−'}{fmt(abs(b))}" for b, n in es) or "-"
        L.append(f"| {NAMES[pid]} | {f(up)} | {f(dn)} | {r2:.2f} |")
    L += ["", "Sign: \"+\" means raising that knob (for example a larger stock share, or yes for a yes/no "
          "choice) raises wealth.", ""]
    path = os.path.join(out, "report.md")
    open(path, "w", encoding="utf-8").write("\n".join(L) + "\n")
    return path


def main():
    ap = argparse.ArgumentParser(description="Per-player Monte Carlo with decision variants around each clone.")
    ap.add_argument("--variants", type=int, default=50)
    ap.add_argument("--worlds", type=int, default=200)
    ap.add_argument("--out", default="runs/mc_jitter")
    ap.add_argument("--jobs", type=int, default=None)
    ap.add_argument("--report-only", action="store_true")
    a = ap.parse_args()
    if not a.report_only:
        run(a.out, a.variants, a.worlds, a.jobs)
    print("Report:", report(a.out))


if __name__ == "__main__":
    main()
