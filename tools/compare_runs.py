"""Compare all finished agent runs (runs/run<N>) in one report.

Usage:  python tools/compare_runs.py [runs/run1 runs/run2 ...] [--out runs/run_comparison.md]
Without arguments: every runs/run<number> folder that has finished all 22 turns.

Contents: each run's world (regimes, IHSG, inflation), each person's result per run (real net worth, happiness,
final job, family, home), and, if available, the median of the clone Monte Carlo (runs/mc_jitter) as the
"strategy value without luck" to compare against the actual result.
"""
import argparse
import csv
import glob
import json
import math
import os
import re
import statistics
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from engine import params as P  # noqa: E402


def fmt(v):
    """million rupiah -> '1.23 bn' / '850 mn'"""
    if abs(v) >= 1000:
        return f"{v / 1000:,.2f} bn"
    return f"{v:,.0f} mn"


def load(run_dir):
    with open(os.path.join(run_dir, "state.json"), encoding="utf-8") as fh:
        return json.load(fh)


def world_line(name, st):
    h = st["eco"]["history"]
    reg = {}
    for y in h:
        reg[y["regime"]] = reg.get(y["regime"], 0) + 1
    cagr = lambda a: math.exp(sum(math.log(1 + y["returns"][a]) for y in h) / len(h)) - 1
    inf = math.exp(sum(math.log(1 + y["inflation"]) for y in h) / len(h)) - 1
    worst = min(h, key=lambda y: y["returns"]["stocks"])
    regs = ", ".join(f"{P.REGIME_LABEL[k]} {v}" for k, v in sorted(reg.items(), key=lambda t: -t[1]))
    return (f"| {name} | {st['seed']} | {regs} | {cagr('stocks') * 100:+.1f}% | {cagr('gold') * 100:+.1f}% | "
            f"{cagr('house') * 100:+.1f}% | {inf * 100:.1f}% | {worst['year']} ({worst['returns']['stocks'] * 100:+.0f}%) |")


def jitter_medians(path):
    """{(run, pid): median wealth} from runs/mc_jitter/results.csv (tag 'run1:v')."""
    out = {}
    if not os.path.exists(path):
        return out
    acc = {}
    with open(path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            run = r["tag"].split(":")[0]
            acc.setdefault((run, r["pid"]), []).append(float(r["real_wealth_mn"]))
    return {k: statistics.median(v) for k, v in acc.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="*")
    ap.add_argument("--out", default=os.path.join(ROOT, "runs", "run_comparison.md"))
    ap.add_argument("--jitter", default=os.path.join(ROOT, "runs", "mc_jitter", "results.csv"))
    a = ap.parse_args()
    runs = a.runs or sorted((d for d in glob.glob(os.path.join(ROOT, "runs", "run*"))
                             if re.fullmatch(r"run\d+", os.path.basename(d))),
                            key=lambda d: int(os.path.basename(d)[3:]))
    states = []
    for d in runs:
        st = load(d)
        if st["turn"] >= P.N_TURNS:
            states.append((os.path.basename(os.path.normpath(d)), st))
        else:
            print(f"skipping {d}: only at turn {st['turn']}/{P.N_TURNS}")
    if not states:
        sys.exit("No finished runs.")
    jit = jitter_medians(a.jitter)
    names = [n for n, _ in states]

    L = [f"# Comparison of agent runs: {', '.join(names)}", "",
         "Each run = 8 Claude subagents with the same brief, in a different world (seed). Wealth = real net worth at "
         "age 40 (2049) in 2027 rupiah, from the original run (parameters as they were when that run was played).", "",
         "## 1. The worlds", "",
         "| Run | Seed | Years per regime (22) | IHSG/yr | Gold/yr | Houses/yr | Inflation/yr | Worst IHSG year |",
         "|---|---|---|---|---|---|---|---|"]
    L += [world_line(n, st) for n, st in states] + [""]

    # ---- 2. results per person
    L += ["## 2. Wealth at age 40 per person", ""]
    head = "| Name | Major | " + " | ".join(names) + " | Mean | Rank |"
    L += [head, "|" + "---|" * (len(names) + 4)]
    rows = []
    for pid, nm, major in P.PEOPLE:
        ws = [st["people"][pid]["history"][-1]["real_wealth_2027"] / 1e6 for _, st in states]
        rk = []
        for _, st in states:
            allw = sorted((p["history"][-1]["real_wealth_2027"] for p in st["people"].values()), reverse=True)
            rk.append(allw.index(st["people"][pid]["history"][-1]["real_wealth_2027"]) + 1)
        rows.append((statistics.mean(ws), f"| {nm} | {P.MAJOR_LABEL[major]} | " + " | ".join(fmt(w) for w in ws)
                     + f" | **{fmt(statistics.mean(ws))}** | " + ", ".join(f"#{r}" for r in rk) + " |"))
    L += [r for _, r in sorted(rows, key=lambda t: -t[0])] + [""]

    # ---- 3. luck vs strategy
    if jit:
        L += ["## 3. Actual result vs strategy value without luck", "",
              "Strategy value = median wealth of the agent's clone in that run, 50 decision variants × 200 worlds "
              "(`runs/mc_jitter`, latest parameters). A positive difference = the agent was luckier (or sharper) in its "
              "world than the average value of its style. Actual results use the parameters from when the run was "
              "played, so the difference is rough.", "",
              "| Name | " + " | ".join(f"{n} actual / strategy" for n in names) + " |",
              "|" + "---|" * (len(names) + 1)]
        for pid, nm, _ in P.PEOPLE:
            cells = []
            for n, st in states:
                w = st["people"][pid]["history"][-1]["real_wealth_2027"] / 1e6
                m = jit.get((n, pid))
                cells.append(f"{fmt(w)} / {fmt(m)} ({w / m * 100 - 100:+.0f}%)" if m else f"{fmt(w)} / –")
            L.append(f"| {nm} | " + " | ".join(cells) + " |")
        L.append("")

    # ---- 4. life paths
    L += [f"## {4 if jit else 3}. Life paths", ""]
    for pid, nm, major in P.PEOPLE:
        L += [f"**{nm}** ({P.MAJOR_LABEL[major]})", ""]
        for n, st in states:
            p = st["people"][pid]
            h = p["history"][-1]
            fam = h["family"]
            kids = f"{fam['children']} {'child' if fam['children'] == 1 else 'children'}"
            fam_s = (f"married, {kids}" if fam["married"] else
                     (f"not married, {kids}" if fam["children"] else "not married"))
            home = "owns a home" if p["fin"]["houses"] else "no home"
            L.append(f"- {n}: {h['job']}; {fam_s}; {home}; {P.CITIES.get(p['city'], p['city'])}; unemployed "
                     f"{p['unemployed_years']} yrs; happiness {h['attributes']['happiness']:.0f}; "
                     f"**{fmt(h['real_wealth_2027'] / 1e6)}**")
        L.append("")
    with open(a.out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(L))
    print("Report: " + a.out)


if __name__ == "__main__":
    main()
