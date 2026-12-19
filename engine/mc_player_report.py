"""Laporan Monte Carlo per player (hasil engine/mc_player.py).  Pakai: python -m engine.mc_player_report runs/mc_player"""
import csv
import json
import os
import statistics
import sys
from collections import defaultdict

from . import params as P

NAMES = {pid: name for pid, name, _ in P.PEOPLE}
MAJOR = {pid: major for pid, _, major in P.PEOPLE}


def pct(xs, q):
    xs = sorted(xs)
    i = (len(xs) - 1) * q
    lo, hi = int(i), min(int(i) + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


def rank_pct(xs, v):
    return 100 * sum(x < v for x in xs) / len(xs)


def fmt(x):
    return f"{x:,.0f}".replace(",", ".")


def main(out):
    rows = list(csv.DictReader(open(os.path.join(out, "results.csv"), encoding="utf-8")))
    clones = json.load(open(os.path.join(out, "klon.json"), encoding="utf-8"))
    cfg = json.load(open(os.path.join(out, "config.json"), encoding="utf-8"))
    W = defaultdict(dict)       # (tag, pid) -> world -> wealth
    R = defaultdict(list)
    for r in rows:
        W[(r["tag"], r["pid"])][int(r["world"])] = float(r["kekayaan_riil"])
        R[(r["tag"], r["pid"])].append(r)
    pids = [pid for pid, _, _ in P.PEOPLE]
    worlds = cfg["worlds"]
    runs = list(cfg["runs"])
    L = [f"# Monte Carlo per player: klon kepribadian di {len(worlds)} dunia", "",
         f"Setiap agent LLM dari {', '.join(runs)} diubah jadi bot yang meniru keputusannya: porsi investasi, pembagian "
         "waktu, jalur karier yang dipilih, umur menikah dan punya anak, kapan dan rumah apa yang dibeli, bantuan ke "
         "orang tua, dan sikap saat pasar jatuh. Batas biaya hidup klon di-fit supaya rasio pengeluaran terhadap "
         "pendapatannya sama dengan agent aslinya. Klon lalu hidup di dunia ekonomi acak yang sama untuk semua "
         "(dunia 1000–" + str(worlds[-1]) + "), bersama bot default sebagai pembanding berpasangan.", "",
         "Semua angka adalah kekayaan bersih riil di umur 40 (2049), dalam juta rupiah harga 2027.", "",
         "**Batasan:** klon hanya meniru garis besar. Momen spesifik, seperti tawaran kerja mana yang diambil atau "
         "kapan resign, tidak ikut tertiru. Jadi angka klon adalah \"orang dengan gaya hidup dan pilihan seperti dia\", "
         "bukan agent itu sendiri.", ""]

    # 1. validasi
    L += ["## 1. Seberapa mirip klon dengan aslinya (dunia asli, aturan asli)", "",
          "| Orang | " + " | ".join(f"{r.capitalize()} asli | Klon {r}" for r in runs) + " |",
          "|---|" + "---|---|" * len(runs)]
    for pid in pids:
        cells = []
        for run in runs:
            seed = cfg["runs"][run]["seed"]
            v = W[(f"valid-{run}", pid)].get(seed)
            cells += [fmt(clones[run][pid]["_actual_wealth"]), fmt(v) if v is not None else "-"]
        L.append(f"| {NAMES[pid]} | " + " | ".join(cells) + " |")
    L += ["", "Selisih besar artinya hasil agent lebih banyak ditentukan momen spesifik daripada gaya umumnya.", ""]

    # 2. sebaran per player
    for i, run in enumerate(runs):
        L += [f"## 2{'abcdefgh'[i]}. Sebaran kekayaan klon {run}", "",
              "| Orang | p10 | p25 | Median | p75 | p90 | P(≥1 M) | Dunia asli ada di persentil | Rata-rata tahun nganggur |",
              "|---|---|---|---|---|---|---|---|---|"]
        seed = cfg["runs"][run]["seed"]
        order = sorted(pids, key=lambda pid: -statistics.median(W[(run, pid)].values()))
        for pid in order:
            xs = list(W[(run, pid)].values())
            own = W[(f"valid-{run}", pid)].get(seed)
            ung = statistics.mean(int(r["tahun_nganggur"]) for r in R[(run, pid)])
            L.append(f"| {NAMES[pid]} | {fmt(pct(xs, .1))} | {fmt(pct(xs, .25))} | **{fmt(pct(xs, .5))}** | "
                     f"{fmt(pct(xs, .75))} | {fmt(pct(xs, .9))} | {100 * sum(x >= 1000 for x in xs) / len(xs):.0f}% | "
                     f"p{rank_pct(xs, own):.0f} | {ung:.1f} |")
        note = ("Catatan: dunia asli memakai aturan lama run itu, jadi perbandingannya sedikit kasar."
                if cfg["runs"][run].get("rules") else "")
        L += ["", "Kolom \"dunia asli\" menunjukkan seberapa beruntung dunia run itu untuk strategi tersebut. " + note, ""]

    # 3. strategi vs bot default (berpasangan)
    L += ["## 3. Strategi agent vs bot default di dunia yang sama", "",
          "Selisih dihitung per dunia (klon − bot default sejurusan), jadi nasib ekonominya sama persis.", "",
          "| Orang | " + " | ".join(f"Median selisih {r} | Klon {r} menang" for r in runs) + " | Median bot default |",
          "|---|" + "---|---|" * len(runs) + "---|"]
    for pid in pids:
        cells = []
        for run in runs:
            d = [W[(run, pid)][w] - W[("default", pid)][w] for w in worlds]
            cells += [f"{'+' if statistics.median(d) >= 0 else ''}{fmt(statistics.median(d))}",
                      f"{100 * sum(x > 0 for x in d) / len(d):.0f}%"]
        L.append(f"| {NAMES[pid]} | " + " | ".join(cells) + f" | {fmt(statistics.median(W[('default', pid)].values()))} |")
    L.append("")

    # 4. nasib vs keputusan
    L += ["## 4. Nasib vs keputusan", "",
          "Lebar nasib = jarak p10–p90 klon yang sama di dunia berbeda. Efek keputusan = jarak median klon tertinggi "
          "dan terendah antar-run (orang sejurusan, keputusan beda).", "",
          "| Jurusan (orang) | " + " | ".join(f"Lebar nasib {r}" for r in runs) + " | Efek keputusan antar-run |",
          "|---|" + "---|" * (len(runs) + 1)]
    for pid in pids:
        xs = [list(W[(r, pid)].values()) for r in runs]
        meds = [statistics.median(x) for x in xs]
        L.append(f"| {MAJOR[pid]} ({NAMES[pid]}) | " + " | ".join(fmt(pct(x, .9) - pct(x, .1)) for x in xs) +
                 f" | {fmt(max(meds) - min(meds))} |")
    L.append("")

    # 5. siapa paling kaya
    L += ["## 5. Seberapa sering tiap orang jadi yang terkaya", "",
          "| Orang | " + " | ".join(f"Klon {r}" for r in runs) + " |", "|---|" + "---|" * len(runs)]
    wins = {run: defaultdict(int) for run in runs}
    for run in runs:
        for w in worlds:
            top = max(pids, key=lambda pid: W[(run, pid)][w])
            wins[run][top] += 1
    for pid in pids:
        L.append(f"| {NAMES[pid]} | " + " | ".join(f"{100 * wins[r][pid] / len(worlds):.0f}%" for r in runs) + " |")
    L.append("")

    # 6. setelan klon
    L += ["## 6. Setelan klon", "", "| Klon | Saham | Biaya hidup maks | Kerja+lembur | Sampingan | Lamaran/th | "
          "Kota | Jalur karier | Nikah/anak | Rumah | Bantu ortu |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for run in runs:
        for pid in pids:
            q = clones[run][pid]
            nik = f"{q['umur_menikah']} th / {q['target_anak']} anak" if q["mau_menikah"] else "tidak"
            rm = f"{q['tipe_rumah'].replace('rumah_', '')} umur {q['umur_rumah']}, DP {q['dp_persen']}%" if q["beli_rumah"] else "tidak"
            L.append(f"| {NAMES[pid]} {run} | {q['alokasi']['saham']}% | {q['rasio_hidup']:.2f} | "
                     f"{q['waktu']['kerja_utama'] + q['lembur']} | {q['waktu']['sampingan']} | {q['jumlah_lamaran']} | "
                     f"{q['mobilitas']} | {', '.join(q['track_favorit'])} | {nik} | {rm} | {q['bantu_ortu_maks']:.2f} |")
    path = os.path.join(out, "laporan.md")
    open(path, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(path)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "runs/mc_player")
