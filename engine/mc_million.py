"""One million lives per major: the decision Monte Carlo (mc_jitter) with far more variants and worlds.

3 agent styles x 167 decision variants x 2,000 worlds = 1,002,000 simulations. Every simulation contains all eight
people, so each major gets 1,002,000 lives. The first 50 variants and the first 200 worlds are exactly those of
runs/mc_jitter, so the earlier 30,000 lives are a subset. The headline number is the MEDIAN (robust to outliers).

Speed: wealth is valued only at month ends (Year._run_days_fast), and each world's market path and job openings are
drawn once and shared by all lives in that world. Results are identical to the slow path (--verify checks this).

Output: one .npz shard per world, so an interrupted run resumes where it stopped.

Usage:  python -m engine.mc_million --out runs/mc_million           (run or resume, then write the CSVs)
        python -m engine.mc_million --verify                        (fast path vs runs/mc_jitter + runs/mc_monthly)
        python -m engine.mc_million --csv-only --out runs/mc_million
"""
import argparse
import csv
import gc
import json
import os
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np

from . import economy as E
from . import market as M
from . import params as P
from . import sim
from .mc_jitter import variants
from .mc_monthly import BIRTH_YEAR, MAJOR_NAME, NAMES
from .mc_player import simulate

PIDS = list(NAMES)
FINAL = ("real_wealth_mn", "happiness", "unemployed_years", "married", "children", "owns_house")
_draw_year, _generate_openings = E.draw_year, M.generate_openings


class Recorder:
    """Writer for Year._run_days_fast: real wealth per person per month end (rounded to rupiah, as in mc_monthly)."""
    month_end_only = True

    def __init__(self):
        self.x = {pid: [] for pid in PIDS}

    def month_end(self, day, pid, real):
        self.x[pid].append(round(real) / 1e6)


class WorldCache:
    """The economy and the openings depend only on (world, turn), never on what people decide: draw them once."""
    def __init__(self):
        self.years, self.openings = {}, {}

    def draw_year(self, eco, turn):
        if turn not in self.years:
            self.years[turn] = (_draw_year(eco, turn), eco["tax_allowance_mult"])
        yr, eco["tax_allowance_mult"] = self.years[turn]
        return dict(yr)

    def generate_openings(self, eco, turn, round_no=1):
        k = (turn, round_no)
        if k not in self.openings:
            self.openings[k] = _generate_openings(eco, turn, round_no)
        return self.openings[k]


def run_world(world, tasks):
    """All lives of one world. tasks: [(tag, personas)]. Returns monthly (life, pid, month) and final (life, pid, field)."""
    cache, rec = WorldCache(), None
    saved = sim._NullWriter
    monthly, final = [], []
    try:
        E.draw_year, M.generate_openings = cache.draw_year, cache.generate_openings
        sim._NullWriter = lambda: rec
        for tag, personas in tasks:
            rec = Recorder()
            rows = simulate((world, personas, None, tag))
            monthly.append([rec.x[pid] for pid in PIDS])
            by = {r["pid"]: r for r in rows}
            final.append([[by[pid][k] for k in FINAL] for pid in PIDS])
    finally:
        E.draw_year, M.generate_openings, sim._NullWriter = _draw_year, _generate_openings, saved
    return np.array(monthly, dtype=np.float32), np.array(final, dtype=np.float32)


_TASKS = None


def _init(clones, n_var):
    global _TASKS
    gc.freeze()
    if os.name == "nt":                          # keep the computer usable during the long run
        import ctypes
        k = ctypes.windll.kernel32
        k.GetCurrentProcess.restype = ctypes.c_void_p
        k.SetPriorityClass(ctypes.c_void_p(k.GetCurrentProcess()), 0x4000)      # below normal
    gc.set_threshold(50000, 20, 20)       # the simulation makes few cycles; collecting less often is faster
    _TASKS = [(f"{r}:{v}", q) for r in clones for v, q in enumerate(variants(clones, r, n_var))]


def _shard(args):
    world, path = args
    monthly, final = run_world(world, _TASKS)
    tmp = path + ".tmp"
    with open(tmp, "wb") as fh:
        np.savez(fh, monthly=monthly, final=final)
    os.replace(tmp, path)
    return world


def month_labels():
    return [f"{P.START_YEAR + (P.TURN_START_MONTH - 1 + i) // 12}-{(P.TURN_START_MONTH - 1 + i) % 12 + 1:02d}"
            for i in range(12 * P.N_TURNS)]


def run(out, n_var, n_worlds, jobs):
    shards = os.path.join(out, "shards")
    os.makedirs(shards, exist_ok=True)
    clones = json.load(open("runs/mc_player/clones.json", encoding="utf-8"))
    cfg = {"styles": list(clones), "variants": n_var, "worlds": n_worlds, "first_world": 1000,
           "lives_per_major": len(clones) * n_var * n_worlds}
    cp = os.path.join(out, "config.json")
    if os.path.exists(cp) and json.load(open(cp)) != cfg:
        raise SystemExit(f"{cp} has other settings; use another --out")
    json.dump(cfg, open(cp, "w"))
    todo = [(w, os.path.join(shards, f"{w}.npz")) for w in range(1000, 1000 + n_worlds)]
    todo = [t for t in todo if not os.path.exists(t[1])]
    per = len(clones) * n_var
    print(f"{len(todo)} worlds left x {per} lives", flush=True)
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=jobs, initializer=_init, initargs=(clones, n_var)) as ex:
        for i, fu in enumerate(as_completed([ex.submit(_shard, t) for t in todo]), 1):
            fu.result()
            if i % 10 == 0 or i == len(todo):
                h = (time.time() - t0) / 3600
                print(f"  {i}/{len(todo)} worlds, {h:.2f} h, about {h / i * (len(todo) - i):.1f} h left", flush=True)


def write_csv(out):
    cfg = json.load(open(os.path.join(out, "config.json")))
    n_var, W = cfg["variants"], cfg["worlds"]
    styles, per, months = cfg["styles"], len(cfg["styles"]) * n_var, month_labels()
    n = per * W
    style = np.tile(np.repeat(np.arange(len(styles)), n_var), W)
    mm_path = os.path.join(out, "monthly.tmp.dat")         # (pid, life, month), read one person at a time
    mm = np.memmap(mm_path, dtype=np.float32, mode="w+", shape=(len(PIDS), n, len(months)))
    final = np.empty((n, len(PIDS), len(FINAL)), dtype=np.float32)
    for i in range(W):
        z = np.load(os.path.join(out, "shards", f"{cfg['first_world'] + i}.npz"))
        if z["monthly"].shape != (per, len(PIDS), len(months)):
            raise RuntimeError(f"unexpected shape in world {cfg['first_world'] + i}: {z['monthly'].shape}")
        mm[:, i * per:(i + 1) * per] = z["monthly"].transpose(1, 0, 2)
        final[i * per:(i + 1) * per] = z["final"]
    rank = []
    for k, pid in enumerate(PIDS):
        x = final[:, k, 0].astype(np.float64)
        q = np.percentile(x, [10, 25, 50, 75, 90])
        # 95% interval of the median by resampling whole worlds (lives in one world share the same luck)
        g, rng = x.reshape(W, per), np.random.default_rng(1)
        boot = [np.median(g[rng.integers(0, W, W)]) for _ in range(200)]
        lo, hi = np.percentile(boot, [2.5, 97.5])
        rank.append({"major": MAJOR_NAME[pid], "agent": NAMES[pid], "lives": n, "median_mn": round(q[2], 1),
                     "median_ci_low_mn": round(lo, 1), "median_ci_high_mn": round(hi, 1), "mean_mn": round(x.mean(), 1),
                     "p10_mn": round(q[0], 1), "p25_mn": round(q[1], 1), "p75_mn": round(q[3], 1),
                     "p90_mn": round(q[4], 1), "min_mn": round(x.min(), 1), "max_mn": round(x.max(), 1),
                     "chance_1bn_percent": round(100 * float(np.mean(x >= 1000)), 1),
                     "chance_negative_percent": round(100 * float(np.mean(x < 0)), 2),
                     "median_happiness": round(float(np.median(final[:, k, 1])), 1),
                     "ever_unemployed_percent": round(100 * float(np.mean(final[:, k, 2] > 0)), 1),
                     **{f"median_style_{s}_mn": round(float(np.median(x[style == j])), 1) for j, s in enumerate(styles)}})
    rank.sort(key=lambda r: -r["median_mn"])
    with open(os.path.join(out, "major_ranking.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["rank", *rank[0]])
        w.writeheader()
        w.writerows({"rank": i, **r} for i, r in enumerate(rank, 1))
    with open(os.path.join(out, "monthly_wealth_by_major.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["month", "year", "age", "major", "agent", "lives", "median_mn", "mean_mn", "p10_mn", "p90_mn",
                    "negative_percent"])
        for k, pid in enumerate(PIDS):
            a = np.array(mm[k])
            for j, m in enumerate(months):
                c = a[:, j].astype(np.float64)
                p10, med, p90 = np.percentile(c, [10, 50, 90])
                w.writerow([m, int(m[:4]), int(m[:4]) - BIRTH_YEAR, MAJOR_NAME[pid], NAMES[pid], n, round(med, 1),
                            round(c.mean(), 1), round(p10, 1), round(p90, 1), round(100 * float(np.mean(c < 0)), 2)])
    del mm
    os.remove(mm_path)
    for r in rank:
        print(f"  {r['major']:<28} median {r['median_mn']:>8} [{r['median_ci_low_mn']}-{r['median_ci_high_mn']}]"
              f"  mean {r['mean_mn']}")


def verify(n_var=4, worlds=(1000, 1007, 1123, 1199)):
    """The fast path must reproduce the stored slow results exactly."""
    clones = json.load(open("runs/mc_player/clones.json", encoding="utf-8"))
    _init(clones, n_var)
    ref = {(r["tag"], int(r["world"]), r["pid"]): r for r in
           csv.DictReader(open("runs/mc_jitter/results.csv", encoding="utf-8"))}
    z = np.load("runs/mc_monthly/monthly.npz")
    slow = {pid: z[pid] for pid in PIDS}
    assert list(z["months"]) == month_labels()
    bad = cells = 0
    t0 = time.time()
    for w in worlds:
        monthly, final = run_world(w, _TASKS)
        for i, (tag, _) in enumerate(_TASKS):
            s, v = tag.split(":")
            row = (list(clones).index(s) * 50 + int(v)) * 200 + (w - 1000)
            for k, pid in enumerate(PIDS):
                r = ref[(tag, w, pid)]
                bad += sum(np.float32(r[f]) != final[i, k, j] for j, f in enumerate(FINAL))
                bad += int(np.sum(slow[pid][row] != monthly[i, k]))
                cells += len(FINAL) + monthly.shape[2]
    m = len(worlds) * len(_TASKS)
    print(f"{m} simulations, {cells} numbers compared, {bad} differ; {(time.time() - t0) / m:.3f} s per simulation")
    return bad == 0


def main():
    ap = argparse.ArgumentParser(description="One million lives per major (median wealth).")
    ap.add_argument("--out", default="runs/mc_million")
    ap.add_argument("--variants", type=int, default=167)
    ap.add_argument("--worlds", type=int, default=2000)
    ap.add_argument("--jobs", type=int, default=None)
    ap.add_argument("--csv-only", action="store_true")
    ap.add_argument("--verify", action="store_true")
    a = ap.parse_args()
    if a.verify:
        raise SystemExit(0 if verify() else 1)
    if not a.csv_only:
        run(a.out, a.variants, a.worlds, a.jobs)
    write_csv(a.out)


if __name__ == "__main__":
    main()
