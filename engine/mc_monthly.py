"""Average wealth per month per major, from all lives of the decision Monte Carlo (mc_jitter).

Uses exactly the same decision variants as runs/mc_jitter (variants.json) and worlds 1000-1199.
Each simulation records every person's real net worth (2027 rupiah) at the end of each month, then
all lives per major are averaged per month (3 agent styles x 50 variants x 200 worlds = 30,000 lives).

Usage:  python -m engine.mc_monthly --out runs/mc_monthly
        python -m engine.mc_monthly --csv-only --out runs/mc_monthly     (rebuild the CSVs from monthly.npz)
"""
import argparse
import csv
import json
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from . import params as P
from . import sim
from .mc_player import simulate

NAMES = {pid: name for pid, name, _ in P.PEOPLE}
MAJOR_NAME = {pid: P.MAJOR_LABEL[major] for pid, _, major in P.PEOPLE}
BIRTH_YEAR = 2009          # age 40 in 2049


class MonthEnd:
    """Stand-in for the daily_wealth writer: keeps each person's last real wealth of each month (does not touch RNG)."""
    def __init__(self):
        self.last = {}

    def writerow(self, row):
        self.last[(row[1], row[0][:7])] = row[3]


def simulate_monthly(args):
    rec = MonthEnd()
    orig = sim._NullWriter
    sim._NullWriter = lambda: rec         # step() uses _NullWriter() when run_dir is None
    try:
        rows = simulate(args)
    finally:
        sim._NullWriter = orig
    months = sorted({m for _, m in rec.last})
    series = {pid: [rec.last.get((pid, m), np.nan) / 1e6 for m in months] for pid in NAMES}
    final = {r["pid"]: r["real_wealth_mn"] for r in rows}
    return args[3], args[0], months, series, final


def run(out, jobs):
    os.makedirs(out, exist_ok=True)
    var = json.load(open("runs/mc_jitter/variants.json", encoding="utf-8"))
    worlds = json.load(open("runs/mc_jitter/config.json"))["worlds"]
    tasks = [(w, var[r][v], None, f"{r}:{v}") for r in var for v in range(len(var[r])) for w in worlds]
    n = len(tasks)
    print(f"{n} simulations", flush=True)
    data, months, style, check = None, None, [], []
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        for i, (tag, world, ms, series, final) in enumerate(ex.map(simulate_monthly, tasks, chunksize=8)):
            if data is None:
                months = ms
                data = {pid: np.full((n, len(ms)), np.nan, dtype=np.float32) for pid in NAMES}
            if ms != months:
                raise RuntimeError(f"different month calendar in {tag} world {world}")
            for pid in NAMES:
                data[pid][i] = series[pid]
                check.append(abs(series[pid][-1] - final[pid]))
            style.append(tag.split(":")[0])
            if (i + 1) % 500 == 0:
                print(f"  {i + 1}/{n}", flush=True)
    np.savez_compressed(os.path.join(out, "monthly.npz"), months=np.array(months), style=np.array(style),
                        **{pid: data[pid] for pid in NAMES})
    print(f"last month vs final mc result difference: max {max(check):.2f} mn", flush=True)
    return write_csv(out)


def write_csv(out):
    z = np.load(os.path.join(out, "monthly.npz"))
    months, style = list(z["months"]), np.array(z["style"])
    p1 = os.path.join(out, "monthly_wealth_by_major.csv")
    p2 = os.path.join(out, "monthly_wealth_by_style.csv")
    with open(p1, "w", newline="", encoding="utf-8") as f1, open(p2, "w", newline="", encoding="utf-8") as f2:
        w1, w2 = csv.writer(f1), csv.writer(f2)
        w1.writerow(["month", "year", "age", "major", "agent", "lives", "mean_mn", "median_mn",
                     "p10_mn", "p90_mn", "negative_percent"])
        w2.writerow(["month", "major", "agent", "style_run", "lives", "mean_mn", "median_mn"])
        for pid in NAMES:
            a = z[pid].astype(np.float64)
            q = np.nanpercentile(a, [10, 50, 90], axis=0)
            mean = np.nanmean(a, axis=0)
            neg = np.mean(a < 0, axis=0) * 100
            cnt = np.sum(~np.isnan(a), axis=0)
            for j, m in enumerate(months):
                yr = int(m[:4])
                w1.writerow([m, yr, yr - BIRTH_YEAR, MAJOR_NAME[pid], NAMES[pid], int(cnt[j]), round(mean[j], 1),
                             round(q[1][j], 1), round(q[0][j], 1), round(q[2][j], 1), round(neg[j], 1)])
            for g in sorted(set(style)):
                b = a[style == g]
                gm, gmed = np.nanmean(b, axis=0), np.nanmedian(b, axis=0)
                for j, m in enumerate(months):
                    w2.writerow([m, MAJOR_NAME[pid], NAMES[pid], g, int(np.sum(~np.isnan(b[:, j]))),
                                 round(gm[j], 1), round(gmed[j], 1)])
    return p1, p2


def main():
    ap = argparse.ArgumentParser(description="Monthly average wealth per major from the mc_jitter lives.")
    ap.add_argument("--out", default="runs/mc_monthly")
    ap.add_argument("--jobs", type=int, default=None)
    ap.add_argument("--csv-only", action="store_true", help="only rebuild the CSVs from monthly.npz")
    a = ap.parse_args()
    print("CSV:", write_csv(a.out) if a.csv_only else run(a.out, a.jobs))


if __name__ == "__main__":
    main()
