"""Bandingkan semua run agent yang sudah selesai (runs/run<N>) dalam satu laporan.

Pakai:  python tools/compare_runs.py [runs/run1 runs/run2 ...] [--out runs/banding_run.md]
Tanpa argumen: semua folder runs/run<angka> yang sudah 22 giliran.

Isi: dunia tiap run (rezim, IHSG, inflasi), hasil tiap orang per run (kekayaan riil, bahagia, pekerjaan
akhir, keluarga, rumah), dan, kalau ada, median Monte Carlo klon (runs/mc_jitter) sebagai "nilai strategi
tanpa hoki" pembanding hasil nyata.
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
    """juta rupiah -> '1,23 M' / '850 jt'"""
    if abs(v) >= 1000:
        return f"{v / 1000:,.2f} M".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{v:,.0f} jt".replace(",", ".")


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
    worst = min(h, key=lambda y: y["returns"]["saham"])
    regs = ", ".join(f"{k} {v}" for k, v in sorted(reg.items(), key=lambda t: -t[1]))
    return (f"| {name} | {st['seed']} | {regs} | {cagr('saham') * 100:+.1f}% | {cagr('emas') * 100:+.1f}% | "
            f"{cagr('rumah') * 100:+.1f}% | {inf * 100:.1f}% | {worst['year']} ({worst['returns']['saham'] * 100:+.0f}%) |").replace(".", ",")


def jitter_medians(path):
    """{(run, pid): median kekayaan} dari runs/mc_jitter/results.csv (tag 'run1:v')."""
    out = {}
    if not os.path.exists(path):
        return out
    acc = {}
    with open(path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            run = r["tag"].split(":")[0]
            acc.setdefault((run, r["pid"]), []).append(float(r["kekayaan_riil"]))
    return {k: statistics.median(v) for k, v in acc.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="*")
    ap.add_argument("--out", default=os.path.join(ROOT, "runs", "banding_run.md"))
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
            print(f"lewati {d}: baru giliran {st['turn']}/{P.N_TURNS}")
    if not states:
        sys.exit("Tidak ada run yang selesai.")
    jit = jitter_medians(a.jitter)
    names = [n for n, _ in states]

    L = [f"# Perbandingan run agent: {', '.join(names)}", "",
         "Setiap run = 8 subagent Claude yang sama briefnya, di dunia (seed) yang berbeda. Kekayaan = kekayaan bersih "
         "riil umur 40 (2049) dalam rupiah 2027, dari run aslinya (parameter saat run itu dijalankan).", "",
         "## 1. Dunianya", "",
         "| Run | Seed | Tahun per rezim (22) | IHSG/thn | Emas/thn | Rumah/thn | Inflasi/thn | IHSG terburuk |",
         "|---|---|---|---|---|---|---|---|"]
    L += [world_line(n, st) for n, st in states] + [""]

    # ---- 2. hasil per orang
    L += ["## 2. Kekayaan umur 40 per orang", ""]
    head = "| Nama | Jurusan | " + " | ".join(names) + " | Rata-rata | Peringkat |"
    L += [head, "|" + "---|" * (len(names) + 4)]
    rows = []
    for pid, nm, major in P.PEOPLE:
        ws = [st["people"][pid]["history"][-1]["kekayaan_riil_2027"] / 1e6 for _, st in states]
        rk = []
        for _, st in states:
            allw = sorted((p["history"][-1]["kekayaan_riil_2027"] for p in st["people"].values()), reverse=True)
            rk.append(allw.index(st["people"][pid]["history"][-1]["kekayaan_riil_2027"]) + 1)
        rows.append((statistics.mean(ws), f"| {nm} | {P.MAJOR_LABEL[major]} | " + " | ".join(fmt(w) for w in ws)
                     + f" | **{fmt(statistics.mean(ws))}** | " + ", ".join(f"#{r}" for r in rk) + " |"))
    L += [r for _, r in sorted(rows, key=lambda t: -t[0])] + [""]

    # ---- 3. hoki vs strategi
    if jit:
        L += ["## 3. Hasil nyata vs nilai strategi tanpa hoki", "",
              "Nilai strategi = median kekayaan klon agent di run itu, 50 variasi keputusan × 200 dunia "
              "(`runs/mc_jitter`, parameter terbaru). Selisih positif = agent lebih beruntung (atau lebih jeli) di "
              "dunianya daripada nilai rata-rata gayanya. Hasil nyata memakai parameter saat run dijalankan, jadi "
              "selisihnya kasar.", "",
              "| Nama | " + " | ".join(f"{n} nyata / strategi" for n in names) + " |",
              "|" + "---|" * (len(names) + 1)]
        for pid, nm, _ in P.PEOPLE:
            cells = []
            for n, st in states:
                w = st["people"][pid]["history"][-1]["kekayaan_riil_2027"] / 1e6
                m = jit.get((n, pid))
                cells.append(f"{fmt(w)} / {fmt(m)} ({w / m * 100 - 100:+.0f}%)" if m else f"{fmt(w)} / –")
            L.append(f"| {nm} | " + " | ".join(cells) + " |")
        L.append("")

    # ---- 4. jalan hidup
    L += [f"## {4 if jit else 3}. Jalan hidup", ""]
    for pid, nm, major in P.PEOPLE:
        L += [f"**{nm}** ({P.MAJOR_LABEL[major]})", ""]
        for n, st in states:
            p = st["people"][pid]
            h = p["history"][-1]
            fam = h["keluarga"]
            kel = (f"menikah, {fam['anak']} anak" if fam["menikah"] else
                   (f"tidak menikah, {fam['anak']} anak" if fam["anak"] else "tidak menikah"))
            rumah = "punya rumah" if p["fin"]["rumah"] else "tidak punya rumah"
            L.append(f"- {n}: {h['pekerjaan']}; {kel}; {rumah}; {p['city']}; nganggur {p['unemployed_years']} thn; "
                     f"bahagia {h['atribut']['kebahagiaan']:.0f}; **{fmt(h['kekayaan_riil_2027'] / 1e6)}**")
        L.append("")
    with open(a.out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(L))
    print("Laporan: " + a.out)


if __name__ == "__main__":
    main()
