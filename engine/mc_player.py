"""Monte Carlo per player: klon kepribadian tiap agent LLM, lalu jalankan klonnya di banyak dunia.

1. extract(run_dir): baca keputusan & riwayat agent → setelan bot (persona) yang paling mirip.
2. fit rasio_hidup: grid di dunia asli supaya rasio pengeluaran/pendapatan klon ≈ agent.
3. validate: klon di dunia asli (aturan run asli) vs hasil agent sungguhan.
4. run: klon tiap run (RUNS) dan bot default di N dunia yang sama (berpasangan) → sebaran kekayaan per player.

Pakai:  python -m engine.mc_player --worlds 200 --out runs/mc_player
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

WORK = ("kerja", "menganggur", "usaha")
ASSETS = ("deposito", "sbn", "saham", "emas", "bitcoin")
LABEL2TRACK = {t.label: tid for tid, t in TRACK.items()}
RUNS = {"run1": "runs/run1", "run2": "runs/run2", "run3": "runs/run3"}


def _track_of(pekerjaan):
    if " — " not in pekerjaan:
        return None
    label = pekerjaan.split(" — ", 1)[1].rsplit(" (", 1)[0]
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
        q["nama"] = f"klon-{os.path.basename(run_dir)}-{pid}"
        # alokasi investasi
        acc = Counter()
        for y in work_years:
            a = decs[y].get("keuangan", {}).get("alokasi_sisa") or {}
            row = {"deposito": a.get("deposito", 0) + a.get("tunai", 0) + a.get("rdpt", 0), "sbn": a.get("sbn", 0),
                   "saham": a.get("saham", 0), "emas": a.get("emas", 0), "bitcoin": a.get("bitcoin", 0)}
            tot = sum(row.values())
            if tot > 0:
                for k in ASSETS:
                    acc[k] += row[k] / tot
        if acc:
            tot = sum(acc.values())
            q["alokasi"] = {k: round(100 * acc[k] / tot) for k in ASSETS}
        # waktu & lembur
        keys = list(DEFAULT["waktu"])
        ws = [decs[y].get("waktu") for y in work_years if decs[y].get("waktu")]
        if ws:
            w = {k: statistics.mean(x.get(k, 0) for x in ws) for k in keys}
            tot = sum(w.values()) or 1
            w = {k: round(v * 100 / tot) for k, v in w.items()}
            w["kerja_utama"] += 100 - sum(w.values())
            q["waktu"] = w
            q["lembur"] = round(statistics.mean(x.get("lembur", 0) for x in ws))
        # lamaran per tahun saat sudah bekerja
        lam = [len(decs[y].get("karier", {}).get("lamar") or []) for y in work_years
               if by_year.get(y - 1, {}).get("status") == "kerja"]
        q["jumlah_lamaran"] = max(0, min(3, round(statistics.mean(lam)))) if lam else 1
        # jual panik: tahun sesudah IHSG jatuh >20%
        sells = []
        for y in work_years:
            prev = [e for e in eco_hist if e["year"] == y - 1]
            if prev and prev[0]["returns"]["saham"] < -0.20:
                js = decs[y].get("keuangan", {}).get("jual") or {}
                sells.append(min(100, js.get("saham", 0)) / 100)
        q["jual_panik"] = round(statistics.mean(sells), 2) if sells else 0.0
        # kota, jalur karier
        cities, tracks = set(), Counter()
        for h in hist:
            if h["status"] in WORK and h["year"] > 2027:
                t = _track_of(h["pekerjaan"])
                if t:
                    tracks[t] += 1
                c = h["pekerjaan"].rsplit("(", 1)[-1].rstrip(")") if "(" in h["pekerjaan"] else None
                if c:
                    cities.add(c)
        q["mobilitas"] = "bebas" if len(cities) > 1 else "lokal"
        q["track_favorit"] = sorted(tracks)
        # keluarga
        married_age = next((h["age"] for h in hist if h["keluarga"]["menikah"]), None)
        child_age = next((h["age"] for h in hist if h["keluarga"]["anak"] > 0), None)
        q["mau_menikah"] = married_age is not None
        q["umur_menikah"] = married_age or 30
        q["target_anak"] = len(p["family"]["children"])
        q["umur_anak"] = child_age or 30
        # orang tua
        ratios = []
        for y in work_years:
            b = decs[y].get("hidup", {}).get("bantu_ortu_per_bulan") or 0
            g = by_year.get(y - 1, {}).get("gaji_bulanan") or 0
            if b and g:
                ratios.append(b / (0.85 * g))
        q["bantu_ortu_maks"] = round(min(0.5, max(ratios)), 2) if ratios else 0.05
        paid = any(decs[y].get("hidup", {}).get("bayar_biaya_ortu") for y in decs)
        q["bayar_ortu_kali"] = 1.0 if paid else 5.0
        # rumah: pembelian properti pertama
        q["beli_rumah"] = False
        for y in sorted(decs):
            buys = [b for b in decs[y].get("keuangan", {}).get("beli") or [] if b.get("jenis") in ("rumah", "apartemen")]
            if buys:
                b = buys[0]
                price = P.PROPERTY_TYPES.get(b.get("tipe"), P.PROPERTY_TYPES["rumah_kecil"])["price"][0]
                q.update(beli_rumah=True, umur_rumah=by_year.get(y - 1, {}).get("age", 28),
                         tipe_rumah=b.get("tipe") if str(b.get("tipe")).startswith("rumah_")
                         else ("rumah_menengah" if price >= 1000 else "rumah_kecil"),
                         dp_persen=int(b.get("dp_persen", 20)))
                break
        # lain-lain
        q["dana_darurat"] = round(_med([decs[y].get("keuangan", {}).get("dana_darurat_bulan") for y in work_years], 6))
        q["sedekah"] = _med([decs[y].get("pengeluaran", {}).get("sedekah_persen") for y in work_years], 2.5)
        mud = [decs[y].get("pengeluaran", {}).get("mudik") for y in work_years]
        q["mudik"] = sum(bool(m) for m in mud) * 2 >= len(mud) if mud else True
        q["kejar_spesialis"] = any(str(decs[y].get("karier", {}).get("studi_lanjut") or "").startswith("ppds")
                                   for y in decs)
        if q["kejar_spesialis"] and "dr_spesialis" not in q["track_favorit"]:
            q["track_favorit"].append("dr_spesialis")      # kalau lolos PPDS, jalur spesialis tetap terbuka
        # target rasio pengeluaran/pendapatan (untuk fit rasio_hidup)
        sr = [h["pengeluaran_tahun"] / h["pendapatan_tahun"] for h in hist
              if h["status"] == "kerja" and h["pendapatan_tahun"] > 0]
        q["_target_spend"] = round(_med(sr, 0.6), 3)
        q["_actual_wealth"] = round(hist[-1]["kekayaan_riil_2027"] / 1e6, 1)
        out[pid] = q
    return out


def _spend_ratio(p):
    sr = [h["pengeluaran_tahun"] / h["pendapatan_tahun"] for h in p["history"]
          if h["status"] == "kerja" and h["pendapatan_tahun"] > 0]
    return _med(sr, 0.0)


def simulate(args):
    world, personas, rules, tag = args
    st = sim.new_state(world)
    if rules:
        st["rules"] = dict(rules)
    if personas is None:        # bot default: pakai objek DEFAULT asli (bot mengecek identitasnya)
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
                     "kekayaan_riil": round(h["kekayaan_riil_2027"] / 1e6, 1),
                     "bahagia": round(h["atribut"]["kebahagiaan"], 1), "tahun_nganggur": p["unemployed_years"],
                     "menikah": int(h["keluarga"]["menikah"]), "anak": h["keluarga"]["anak"],
                     "punya_rumah": int(bool(p["fin"]["rumah"])), "spend_ratio": round(_spend_ratio(p), 3),
                     "pekerjaan": h["pekerjaan"][:70]})
    return rows


def fit_rasio(clones, world, rules, ex):
    """Grid rasio_hidup di dunia asli; pilih per orang yang rasio pengeluarannya paling dekat dengan agent."""
    grid = [round(0.30 + 0.05 * i, 2) for i in range(13)]      # 0.30 .. 0.90
    tasks = []
    for r in grid:
        ps = {pid: {**q, "rasio_hidup": r} for pid, q in clones.items()}
        tasks.append((world, ps, rules, f"grid{r}"))
    errs = {}
    for r, rows in zip(grid, ex.map(simulate, tasks)):
        for row in rows:
            errs.setdefault(row["pid"], []).append((abs(row["spend_ratio"] - clones[row["pid"]]["_target_spend"]), r))
    for pid, es in errs.items():
        # Kalau batas biaya hidup tidak mengikat di dunia asli, banyak nilai seri. Dulu yang pertama (0,30) dipilih,
        # sehingga klon jadi sangat hemat di dunia lain. Sekarang di antara yang seri (selisih ≤0,01 dari terbaik),
        # dipilih yang paling dekat dengan rasio pengeluaran asli agent.
        lo = min(e for e, _ in es)
        tied = [r for e, r in es if e <= lo + 0.01]
        clones[pid]["rasio_hidup"] = min(tied, key=lambda r: abs(r - clones[pid]["_target_spend"]))
    return clones


def main():
    ap = argparse.ArgumentParser()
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
            clones[run] = fit_rasio(c, st["seed"], st.get("rules"), ex)
            print(f"{run}: klon dibuat & rasio_hidup di-fit", flush=True)
        json.dump(clones, open(os.path.join(a.out, "klon.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        # validasi di dunia asli dengan aturan run asli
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
    print("selesai:", path)


if __name__ == "__main__":
    main()
