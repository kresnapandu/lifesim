"""Monte Carlo per player dengan keputusan yang diacak di sekitar gaya tiap agent.

Klon tiap agent (runs/mc_player/klon.json) dibuat N variasi: setiap keputusan digeser sedikit
(porsi saham ±10 poin, biaya hidup ±10%, umur menikah ±2 thn, kadang karier lain, ...).
Setiap variasi (8 orang sekaligus, pasar kerja bersama) dijalankan di W dunia yang sama.
Hasilnya kekayaan per player setelah hoki dunia DAN detail kecil keputusan dirata-ratakan.

Pakai:  python -m engine.mc_jitter --variants 50 --worlds 200 --out runs/mc_jitter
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

EXTRA = {"karier_favorit": "Tetap di jalur karier agent", "kejar_spesialis": "Kejar spesialis (dokter)"}
NAMES = {pid: name for pid, name, _ in P.PEOPLE}


def perturb(q, seed):
    """Satu variasi keputusan di sekitar klon q (deterministik dari seed)."""
    r = random.Random(f"jitter-{seed}")
    q = copy.deepcopy(q)
    a = q["alokasi"]
    saham = min(90, max(0, a["saham"] + r.uniform(-10, 10)))
    emas = min(40, max(0, a["emas"] + r.uniform(-5, 5)))
    rest_old = max(1e-9, a["deposito"] + a["sbn"] + a["bitcoin"])
    rest_new = max(0, 100 - saham - emas)
    q["alokasi"] = {"deposito": round(a["deposito"] / rest_old * rest_new), "sbn": round(a["sbn"] / rest_old * rest_new),
                    "saham": round(saham), "emas": round(emas), "bitcoin": round(a["bitcoin"] / rest_old * rest_new)}
    q["rasio_hidup"] = round(min(0.95, max(0.30, q["rasio_hidup"] * r.uniform(0.9, 1.1))), 3)
    w = dict(q["waktu"])
    for k, d in (("kerja_utama", 5), ("sampingan", 5), ("istirahat_keluarga", 5), ("belajar_skill", 3), ("jaringan", 3)):
        w[k] = max(0, w[k] + r.uniform(-d, d))
    tot = sum(w.values()) or 1
    w = {k: round(v * 100 / tot) for k, v in w.items()}
    w["kerja_utama"] += 100 - sum(w.values())
    q["waktu"] = w
    q["lembur"] = max(0, q["lembur"] + r.choice([-5, 0, 0, 5]))
    q["jumlah_lamaran"] = min(3, max(0, q["jumlah_lamaran"] + r.choice([-1, 0, 0, 1])))
    q["ambang_pindah_kerja"] = round(q["ambang_pindah_kerja"] * r.uniform(0.75, 1.25), 3)
    if r.random() < 0.15:
        q["mobilitas"] = "lokal" if q["mobilitas"] == "bebas" else "bebas"
    if r.random() < 0.2:
        q["track_favorit"] = []          # kadang memilih karier lain (semua jalur jurusannya)
    q["umur_menikah"] += r.randint(-2, 2)
    q["umur_anak"] = max(q["umur_menikah"], q["umur_anak"] + r.randint(-2, 2))
    if r.random() < 0.3:
        q["target_anak"] = max(0, q["target_anak"] + r.choice([-1, 1]))
    if r.random() < 0.1:
        q["beli_rumah"] = not q["beli_rumah"]
    q["umur_rumah"] += r.randint(-2, 2)
    q["bantu_ortu_maks"] = round(min(0.5, q["bantu_ortu_maks"] * r.uniform(0.8, 1.2)), 3)
    q["dana_darurat"] = max(1, q["dana_darurat"] + r.choice([-3, 0, 0, 3]))
    if r.random() < 0.2:
        q["jual_panik"] = round(r.uniform(0.2, 0.6), 2)
    if r.random() < 0.15:
        q["kejar_spesialis"] = not q["kejar_spesialis"]
    return q


def knob_values(q):
    v = {k: round(fn(q), 4) for k, fn in KNOBS.items()}
    v["karier_favorit"] = 1.0 if q.get("track_favorit") else 0.0
    v["kejar_spesialis"] = 1.0 if q.get("kejar_spesialis") else 0.0
    return v


def variants(clones, run, n):
    return [{pid: perturb(q, f"{run}-{v}-{pid}") for pid, q in clones[run].items()} for v in range(n)]


def run(out, n_var, n_worlds, jobs):
    os.makedirs(out, exist_ok=True)
    clones = json.load(open("runs/mc_player/klon.json", encoding="utf-8"))
    worlds = [1000 + i for i in range(n_worlds)]
    var = {r: variants(clones, r, n_var) for r in clones}
    json.dump(var, open(os.path.join(out, "variasi.json"), "w", encoding="utf-8"), ensure_ascii=False)
    tasks = [(w, var[r][v], None, f"{r}:{v}") for r in var for v in range(n_var) for w in worlds]
    path = os.path.join(out, "results.csv")
    done = set()
    if os.path.exists(path):           # lanjutkan kalau sempat terputus
        for row in csv.DictReader(open(path, encoding="utf-8")):
            done.add((row["tag"], int(row["world"])))
    tasks = [t for t in tasks if (t[3], t[0]) not in done]
    print(f"{len(tasks)} simulasi tersisa", flush=True)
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
    return f"{x:,.0f}".replace(",", ".")


def report(out):
    import numpy as np
    var = json.load(open(os.path.join(out, "variasi.json"), encoding="utf-8"))
    base = defaultdict(list)            # klon tanpa variasi, dari runs/mc_player
    for r in csv.DictReader(open("runs/mc_player/results.csv", encoding="utf-8")):
        if ":" not in r["tag"] and not r["tag"].startswith(("valid", "grid")):
            base[(r["tag"], r["pid"])].append(float(r["kekayaan_riil"]))
    W = defaultdict(lambda: defaultdict(dict))      # (run,pid) -> v -> world -> wealth
    for r in csv.DictReader(open(os.path.join(out, "results.csv"), encoding="utf-8")):
        run_, v = r["tag"].split(":")
        W[(run_, r["pid"])][int(v)][int(r["world"])] = float(r["kekayaan_riil"])
    pids = [pid for pid, _, _ in P.PEOPLE]
    runs = list(var)
    n_var = len(var[runs[0]])
    n_world = len(next(iter(W[(runs[0], pids[0])].values())))
    L = [f"# Monte Carlo per player: {n_var} variasi keputusan × {n_world} dunia", "",
         "Setiap klon agent (lihat `runs/mc_player/laporan.md`) dibuat "
         f"{n_var} variasi. Keputusannya digeser sedikit: porsi saham ±10 poin, emas ±5, batas biaya hidup ±10%, "
         "pembagian waktu ±3–5 poin, lembur ±5, jumlah lamaran ±1, umur menikah dan punya anak ±2 tahun, jumlah anak ±1 "
         "(30%), beli rumah atau tidak (dibalik 10%), umur beli rumah ±2, bantuan ortu ±20%, dana darurat ±3 bulan, "
         "jual panik (20%), mau kerja di kota lain (dibalik 15%), dan pindah ke jalur karier lain (20%). "
         "Kedelapan variasi orang dijalankan bersama (pasar kerja bersama) di dunia 1000–"
         f"{999 + n_world}.", "",
         "Dengan begitu hoki dunia (ekonomi, PHK, jodoh, sakit) **dan** detail kecil keputusan dirata-ratakan. "
         "Yang tersisa adalah nilai gaya hidup dan strategi tiap agent. Angka adalah kekayaan bersih riil umur 40, "
         "dalam juta rupiah 2027.", ""]
    # 1. peringkat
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
    L += ["## 1. Peringkat tanpa hoki (semua variasi × semua dunia)", "",
          "| # | Player | Median | p10 | p90 | P(≥1 M) | Rentang strategi* | Klon persis (median) | Bot default jurusan |",
          "|---|---|---|---|---|---|---|---|---|"]
    for i, k in enumerate(allrank, 1):
        s = stats[k]
        run_, pid = k
        dflt = statistics.median(base[("default", pid)]) if base[("default", pid)] else 0
        L.append(f"| {i} | {NAMES[pid]} ({run_}) | **{fmt(s['median'])}** | {fmt(s['p10'])} | {fmt(s['p90'])} | "
                 f"{100 * s['p1m']:.0f}% | {fmt(s['v10'])} – {fmt(s['v90'])} | {fmt(s['exact'])} | {fmt(dflt)} |")
    L += ["", f"\\* Rata-rata kekayaan (di {n_world} dunia) variasi p10 vs p90: seberapa jauh geseran kecil keputusan bisa "
          "mengubah hasil. Rentang sempit = strategi stabil.", ""]
    # 2. pengaruh tiap geseran per player (regresi rata-rata variasi pada tombol)
    keys = list(KNOBS) + list(EXTRA)
    label = {**KNOB_LABEL, **EXTRA}
    L += ["## 2. Geseran keputusan yang paling menaikkan/menurunkan kekayaan tiap player", "",
          f"Regresi rata-rata kekayaan tiap variasi (di semua dunia) pada tombol keputusannya, {', '.join(runs)} digabung "
          f"({len(runs) * n_var} variasi per orang, dengan penanda run). Angka = perubahan kekayaan kalau tombol digeser sebesar variasi "
          "yang dicoba (1 simpangan baku). Hanya 3 pengaruh terbesar yang ditampilkan, dan hanya yang cukup "
          "jelas (|t| ≥ 2).", "", "| Player | Menaikkan | Menurunkan | R² |", "|---|---|---|---|"]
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
            if keys[i:i + 1] == ["kejar_spesialis"] and P.PEOPLE[pids.index(pid)][2] != "kedokteran":
                continue
            if i < len(keys) and abs(beta[j] / se[j]) >= 2:
                eff.append((beta[j], label[keys[i]]))
        up = sorted([e for e in eff if e[0] > 0], reverse=True)[:3]
        dn = sorted([e for e in eff if e[0] < 0])[:3]
        f = lambda es: "; ".join(f"{n} {'+' if b > 0 else '−'}{fmt(abs(b))}" for b, n in es) or "-"
        L.append(f"| {NAMES[pid]} | {f(up)} | {f(dn)} | {r2:.2f} |")
    L += ["", "Arah tanda: \"+\" artinya menaikkan nilai tombol itu (misalnya porsi saham lebih besar, atau ya untuk "
          "pilihan ya/tidak) menaikkan kekayaan.", ""]
    path = os.path.join(out, "laporan.md")
    open(path, "w", encoding="utf-8").write("\n".join(L) + "\n")
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variants", type=int, default=50)
    ap.add_argument("--worlds", type=int, default=200)
    ap.add_argument("--out", default="runs/mc_jitter")
    ap.add_argument("--jobs", type=int, default=None)
    ap.add_argument("--report-only", action="store_true")
    a = ap.parse_args()
    if not a.report_only:
        run(a.out, a.variants, a.worlds, a.jobs)
    print("Laporan:", report(a.out))


if __name__ == "__main__":
    main()
