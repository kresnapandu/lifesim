"""Kekayaan rata-rata per bulan per jurusan, dari semua hidup Monte Carlo keputusan (mc_jitter).

Memakai variasi keputusan yang sama persis dengan runs/mc_jitter (variasi.json) dan dunia 1000-1199.
Setiap simulasi merekam kekayaan bersih riil (rupiah 2027) tiap orang di akhir tiap bulan, lalu
semua hidup per jurusan dirata-ratakan per bulan (3 gaya agent x 50 variasi x 200 dunia = 30.000 hidup).

Pakai:  python -m engine.mc_bulanan --out runs/mc_bulanan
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
JURUSAN = {"andi": "Teknik Informatika", "bunga": "Kedokteran", "citra": "Akuntansi", "dimas": "Teknik Sipil",
           "eka": "Hukum", "fajar": "Manajemen Bisnis", "gita": "Desain Komunikasi Visual", "hadi": "Pendidikan (Guru)"}
TAHUN_LAHIR = 2009          # umur 40 di 2049


class MonthEnd:
    """Pengganti penulis daily_wealth: simpan kekayaan riil terakhir tiap orang tiap bulan (tanpa menyentuh RNG)."""
    def __init__(self):
        self.last = {}

    def writerow(self, row):
        self.last[(row[1], row[0][:7])] = row[3]


def simulate_monthly(args):
    rec = MonthEnd()
    orig = sim._NullWriter
    sim._NullWriter = lambda: rec         # step() memakai _NullWriter() saat run_dir None
    try:
        rows = simulate(args)
    finally:
        sim._NullWriter = orig
    months = sorted({m for _, m in rec.last})
    series = {pid: [rec.last.get((pid, m), np.nan) / 1e6 for m in months] for pid in NAMES}
    final = {r["pid"]: r["kekayaan_riil"] for r in rows}
    return args[3], args[0], months, series, final


def run(out, jobs):
    os.makedirs(out, exist_ok=True)
    var = json.load(open("runs/mc_jitter/variasi.json", encoding="utf-8"))
    worlds = json.load(open("runs/mc_jitter/config.json"))["worlds"]
    tasks = [(w, var[r][v], None, f"{r}:{v}") for r in var for v in range(len(var[r])) for w in worlds]
    n = len(tasks)
    print(f"{n} simulasi", flush=True)
    data, months, gaya, check = None, None, [], []
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        for i, (tag, world, ms, series, final) in enumerate(ex.map(simulate_monthly, tasks, chunksize=8)):
            if data is None:
                months = ms
                data = {pid: np.full((n, len(ms)), np.nan, dtype=np.float32) for pid in NAMES}
            if ms != months:
                raise RuntimeError(f"kalender bulan berbeda di {tag} dunia {world}")
            for pid in NAMES:
                data[pid][i] = series[pid]
                check.append(abs(series[pid][-1] - final[pid]))
            gaya.append(tag.split(":")[0])
            if (i + 1) % 500 == 0:
                print(f"  {i + 1}/{n}", flush=True)
    np.savez_compressed(os.path.join(out, "bulanan.npz"), months=np.array(months), gaya=np.array(gaya),
                        **{pid: data[pid] for pid in NAMES})
    print(f"selisih bulan terakhir vs hasil akhir mc: maks {max(check):.2f} jt", flush=True)
    return write_csv(out)


def write_csv(out):
    z = np.load(os.path.join(out, "bulanan.npz"))
    months, gaya = list(z["months"]), np.array(z["gaya"])
    p1 = os.path.join(out, "kekayaan_bulanan_jurusan.csv")
    p2 = os.path.join(out, "kekayaan_bulanan_per_gaya.csv")
    with open(p1, "w", newline="", encoding="utf-8") as f1, open(p2, "w", newline="", encoding="utf-8") as f2:
        w1, w2 = csv.writer(f1), csv.writer(f2)
        w1.writerow(["bulan", "tahun", "umur", "jurusan", "agent", "jumlah_hidup", "rata_jt", "median_jt",
                     "p10_jt", "p90_jt", "persen_minus"])
        w2.writerow(["bulan", "jurusan", "agent", "gaya_run", "jumlah_hidup", "rata_jt", "median_jt"])
        for pid in NAMES:
            a = z[pid].astype(np.float64)
            q = np.nanpercentile(a, [10, 50, 90], axis=0)
            mean = np.nanmean(a, axis=0)
            neg = np.mean(a < 0, axis=0) * 100
            cnt = np.sum(~np.isnan(a), axis=0)
            for j, m in enumerate(months):
                yr = int(m[:4])
                w1.writerow([m, yr, yr - TAHUN_LAHIR, JURUSAN[pid], NAMES[pid], int(cnt[j]), round(mean[j], 1),
                             round(q[1][j], 1), round(q[0][j], 1), round(q[2][j], 1), round(neg[j], 1)])
            for g in sorted(set(gaya)):
                b = a[gaya == g]
                gm, gmed = np.nanmean(b, axis=0), np.nanmedian(b, axis=0)
                for j, m in enumerate(months):
                    w2.writerow([m, JURUSAN[pid], NAMES[pid], g, int(np.sum(~np.isnan(b[:, j]))),
                                 round(gm[j], 1), round(gmed[j], 1)])
    return p1, p2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="runs/mc_bulanan")
    ap.add_argument("--jobs", type=int, default=None)
    ap.add_argument("--csv-only", action="store_true")
    a = ap.parse_args()
    print("CSV:", write_csv(a.out) if a.csv_only else run(a.out, a.jobs))


if __name__ == "__main__":
    main()
