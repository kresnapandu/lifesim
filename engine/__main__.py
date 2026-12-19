"""CLI LifeSim.

  python -m engine new  RUN_DIR [--seed N]        buat run baru + laporan tahun pertama
  python -m engine step RUN_DIR [--bot-missing]   jalankan 1 tahun memakai RUN_DIR/decisions/<tahun>/<pid>.json
  python -m engine bot  RUN_DIR [--seed N]        jalankan 22 tahun penuh dengan bot heuristik (uji engine)
  python -m engine montecarlo [--seeds 30]        banyak run bot, ringkasan kekayaan riil per jurusan
  python -m engine summary RUN_DIR                ringkasan akhir + grafik kekayaan harian (HTML)
  python -m engine compare RUN_DIR [--seeds 60]   pembanding bot (seed sama + Monte Carlo) untuk grafik
  python -m engine mc2 [--worlds 60 --personas 30] Monte Carlo dua lapis: dunia × kepribadian bot acak
"""
import argparse
import json
import os
import statistics
import sys
import tempfile

from . import params as P
from . import sim
from . import report
from . import bot
from . import summary


def write_reports(st, run_dir):
    year = P.START_YEAR + st["turn"]
    d = os.path.join(run_dir, "reports", str(year))
    os.makedirs(d, exist_ok=True)
    os.makedirs(os.path.join(run_dir, "decisions", str(year)), exist_ok=True)
    for pid in st["people"]:
        with open(os.path.join(d, f"{pid}.md"), "w", encoding="utf-8") as fh:
            fh.write(report.render(st, pid))
    return d


def load_decisions(st, run_dir, bot_missing):
    year = P.START_YEAR + st["turn"]
    d = os.path.join(run_dir, "decisions", str(year))
    out, missing = {}, []
    for pid in st["people"]:
        path = os.path.join(d, f"{pid}.json")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as fh:
                txt = fh.read().strip()
            if txt.startswith("```"):
                txt = txt.strip("`").split("\n", 1)[1].rsplit("```", 1)[0] if "\n" in txt else txt
            try:
                out[pid] = json.loads(txt)
            except json.JSONDecodeError as e:
                out[pid] = {}
                print(f"  ! {pid}: JSON rusak ({e}); dianggap tidak berubah", file=sys.stderr)
        elif bot_missing:
            out[pid] = bot.decide(st, pid)
            missing.append(pid)
        else:
            out[pid] = {}
            missing.append(pid)
    return out, missing


def cmd_new(a):
    os.makedirs(a.run_dir, exist_ok=True)
    if os.path.exists(os.path.join(a.run_dir, "state.json")):
        sys.exit(f"{a.run_dir} sudah berisi run. Pakai folder lain.")
    st = sim.new_state(a.seed)
    sim.save_state(st, a.run_dir)
    d = write_reports(st, a.run_dir)
    print(f"Run baru seed={a.seed}. Laporan tahun {P.START_YEAR}: {d}")


def cmd_step(a):
    st = sim.load_state(a.run_dir)
    if st["turn"] >= P.N_TURNS:
        sys.exit("Simulasi sudah selesai (umur 40).")
    dec, missing = load_decisions(st, a.run_dir, a.bot_missing)
    if missing:
        print(f"  keputusan tidak ada untuk: {', '.join(missing)} ({'pakai bot' if a.bot_missing else 'tidak berubah'})")
    year = P.START_YEAR + st["turn"]
    sim.step(st, dec, a.run_dir)
    sim.save_state(st, a.run_dir)
    h = st["eco"]["history"][-1]
    print(f"Tahun {year}/{year + 1} selesai — rezim: {P.REGIME_LABEL[h['regime']]}, inflasi {h['inflation'] * 100:.1f}%, "
          f"IHSG {h['returns']['saham'] * 100:+.0f}%")
    for pid, p in st["people"].items():
        last = p["history"][-1]
        print(f"  {p['name']:6s} {last['kekayaan_riil_2027'] / 1e6:10,.1f} jt riil | {last['pekerjaan']}")
    if st["turn"] < P.N_TURNS:
        d = write_reports(st, a.run_dir)
        print(f"Laporan berikutnya: {d}")
    else:
        summary.write(a.run_dir)
        print("Simulasi selesai. Ringkasan: " + os.path.join(a.run_dir, "summary.md"))


def run_bot(run_dir, seed, write_csv=True, reports=False, rules=None):
    os.makedirs(run_dir, exist_ok=True)
    st = sim.new_state(seed)
    if rules:
        st["rules"] = dict(rules)
    while st["turn"] < P.N_TURNS:
        if reports:
            write_reports(st, run_dir)
        dec = {pid: bot.decide(st, pid) for pid in st["people"]}
        sim.step(st, dec, run_dir if write_csv else None)
    sim.save_state(st, run_dir)
    return st


def cmd_bot(a):
    st = run_bot(a.run_dir, a.seed, reports=a.reports)
    summary.write(a.run_dir)
    for pid, p in st["people"].items():
        last = p["history"][-1]
        print(f"{p['name']:6s} {P.MAJOR_LABEL[p['major']]:26s} {last['kekayaan_riil_2027'] / 1e6:10,.0f} jt riil | "
              f"{last['pekerjaan']} | bahagia {last['atribut']['kebahagiaan']:.0f}")


def cmd_mc(a):
    res = {}
    with tempfile.TemporaryDirectory() as tmp:
        for s in range(a.seeds):
            st = run_bot(tmp, 1000 + s, write_csv=False)
            for pid, p in st["people"].items():
                res.setdefault(p["major"], []).append(p["history"][-1]["kekayaan_riil_2027"] / 1e6)
    print(f"Kekayaan bersih riil umur 40 (juta Rp 2027), {a.seeds} seed, kebijakan bot:")
    print(f"{'Jurusan':26s} {'p10':>8s} {'median':>8s} {'p90':>8s} {'rata2':>8s}")
    for m, xs in sorted(res.items(), key=lambda kv: -statistics.median(kv[1])):
        xs.sort()
        q = lambda f: xs[min(len(xs) - 1, int(f * len(xs)))]
        print(f"{P.MAJOR_LABEL[m]:26s} {q(.1):8,.0f} {statistics.median(xs):8,.0f} {q(.9):8,.0f} {statistics.mean(xs):8,.0f}")


def cmd_compare(a):
    """Data pembanding untuk grafik: bot di seed yang sama (harian) + sebaran bot Monte Carlo per jurusan (tahunan)."""
    st = sim.load_state(a.run_dir)
    out = {"seed": st["seed"], "mc_seeds": a.seeds}
    with tempfile.TemporaryDirectory() as tmp:
        run_bot(tmp, st["seed"], write_csv=True, rules=st.get("rules"))
        daily = {}
        import csv
        with open(os.path.join(tmp, "daily_wealth.csv"), encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                daily.setdefault(r["pid"], []).append(round(int(r["net_worth_real"]) / 1e6, 1))
        out["bot_daily"] = daily
    per = {}                                   # major -> turn -> [nilai]
    with tempfile.TemporaryDirectory() as tmp:
        for s in range(a.seeds):
            if s % 10 == 0:
                print(f"  Monte Carlo seed {s + 1}/{a.seeds}", file=sys.stderr)
            bst = run_bot(tmp, 1000 + s, write_csv=False)
            for p in bst["people"].values():
                for h in p["history"]:
                    per.setdefault(p["major"], {}).setdefault(h["year"], []).append(h["kekayaan_riil_2027"] / 1e6)
    mc = {}
    for m, byyear in per.items():
        years = sorted(byyear)
        q = lambda xs, f: sorted(xs)[min(len(xs) - 1, int(f * len(xs)))]
        mc[m] = {"dates": [f"{y + 1}-07-31" for y in years],
                 "p10": [round(q(byyear[y], .1), 1) for y in years],
                 "p50": [round(statistics.median(byyear[y]), 1) for y in years],
                 "p90": [round(q(byyear[y], .9), 1) for y in years],
                 "final": sorted(round(v, 1) for v in byyear[years[-1]])}
    out["mc"] = mc
    with open(os.path.join(a.run_dir, "bot_compare.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh)
    summary.write(a.run_dir)
    print("Pembanding disimpan: " + os.path.join(a.run_dir, "bot_compare.json") + " dan grafik diperbarui.")


def cmd_mc2(a):
    from . import mc2, mc2_report
    rules = None
    if a.rules_from:
        rules = sim.load_state(a.rules_from).get("rules")
    if not a.report_only:
        print(f"Monte Carlo dua lapis: {a.worlds} dunia × ({a.personas} kepribadian + bot default)")
        mc2.run(a.out, a.worlds, a.personas, a.jobs, rules)
    print("Laporan: " + mc2_report.write(a.out, a.compare_run))


def main():
    ap = argparse.ArgumentParser(prog="engine")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("new"); s.add_argument("run_dir"); s.add_argument("--seed", type=int, default=42)
    s = sub.add_parser("step"); s.add_argument("run_dir"); s.add_argument("--bot-missing", action="store_true")
    s = sub.add_parser("bot"); s.add_argument("run_dir"); s.add_argument("--seed", type=int, default=42)
    s.add_argument("--reports", action="store_true")
    s = sub.add_parser("montecarlo"); s.add_argument("--seeds", type=int, default=30)
    s = sub.add_parser("summary"); s.add_argument("run_dir")
    s = sub.add_parser("mc2"); s.add_argument("--worlds", type=int, default=60)
    s.add_argument("--personas", type=int, default=30); s.add_argument("--jobs", type=int, default=None)
    s.add_argument("--out", default="runs/mc2"); s.add_argument("--rules-from", default="runs/run1")
    s.add_argument("--compare-run", default="runs/run1,runs/run2",
                   help="run agent yang dibandingkan, dipisah koma"); s.add_argument("--report-only", action="store_true")
    s = sub.add_parser("compare"); s.add_argument("run_dir"); s.add_argument("--seeds", type=int, default=60)
    a = ap.parse_args()
    {"new": cmd_new, "step": cmd_step, "bot": cmd_bot, "montecarlo": cmd_mc,
     "summary": lambda a: summary.write(a.run_dir), "compare": cmd_compare, "mc2": cmd_mc2}[a.cmd](a)


if __name__ == "__main__":
    main()
