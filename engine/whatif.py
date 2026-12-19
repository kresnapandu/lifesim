"""Studi "bagaimana kalau": nilai tiap keputusan besar agent, satu per satu, di dunia yang sama.

Untuk setiap orang dan setiap tahun, keputusan besar yang benar-benar diambil (melamar kerja, resign, studi lanjut,
usaha, pindah kota, beli/jual properti, KTA, menikah, program anak, bayar biaya ortu) dibatalkan atau ditunda
setahun. Run lalu diputar ulang dari awal tahun itu sampai 2048 dengan engine sekarang, seed dan aturan run asli,
dan keputusan lain yang tercatat tidak diubah. Nilai keputusan = kekayaan riil umur 40 (putar ulang asli) dikurangi
kekayaan kalau keputusan itu tidak diambil.

Putar ulang dasar memakai undian engine seperti biasa (cerita asli) sambil merekam setiap undian per orang, per tahun,
per jenis kejadian (PHK, sakit, jodoh, anak, cerai, banjir, karier, ...). Skenario memakai ulang undian rekaman jenis
yang sama (sim.TAPE), jadi membatalkan satu keputusan tidak menggeser hoki yang lain: jodoh yang ditemui, PHK, sakit,
dan sebagainya tetap sama kecuali peluangnya memang berubah karena keputusan itu.
Batasan: keputusan tahun-tahun sesudahnya tidak bereaksi ulang (agent tidak tahu keputusannya dibatalkan), jadi
membatalkan pernikahan atau rumah berarti "tidak pernah", kecuali varian "tunda".

Pakai:  python -m engine.whatif [runs/run1 runs/run2 ...] --out runs/whatif
"""
import argparse
import copy
import csv
import glob
import json
import os
import pickle
import re
from concurrent.futures import ProcessPoolExecutor

from . import params as P, sim
from .__main__ import load_decisions

NAMES = {pid: name for pid, name, _ in P.PEOPLE}
_CACHE = {}


def base_replay(run_dir):
    """Putar ulang run dengan engine sekarang; simpan snapshot state di awal setiap tahun."""
    if run_dir in _CACHE:
        return _CACHE[run_dir]
    orig = sim.load_state(run_dir)
    st = sim.new_state(orig["seed"])
    if orig.get("rules"):
        st["rules"] = dict(orig["rules"])
    decs, snaps, errs = [], [], []
    acc = {pid: 0 for pid in st["people"]}
    tape = {}
    sim.TAPE = {"mode": "record", "data": tape}
    while st["turn"] < P.N_TURNS:
        d, _ = load_decisions(st, run_dir, False)
        decs.append(d)
        snaps.append(pickle.dumps(st))
        errs.append(dict(acc))
        sim.step(st, copy.deepcopy(d), None)
        for pid, p in st["people"].items():
            acc[pid] += len(p.get("decision_errors", []))
    sim.TAPE = None
    st["_err"] = acc
    _CACHE[run_dir] = (decs, snaps, st, errs, tape)
    return _CACHE[run_dir]


def outcome(st):
    out = {}
    for pid, p in st["people"].items():
        h = p["history"][-1]
        out[pid] = {"w": h["kekayaan_riil_2027"] / 1e6, "b": h["atribut"]["kebahagiaan"], "err": st["_err"][pid]}
    return out


def _g(d, *keys, default=None):
    for k in keys:
        if not isinstance(d, dict) or k not in d:
            return default
        d = d[k]
    return d


def _set(d, keys, val):
    for k in keys[:-1]:
        d = d.setdefault(k, {})
    d[keys[-1]] = val


def variants(decs, pid):
    """[(turn, jenis, label, fn(decs_copy))] untuk keputusan besar yang benar-benar diambil orang ini."""
    out = []
    n = len(decs)
    for t in range(n):
        d = decs[t].get(pid) or {}
        yr = P.START_YEAR + t

        def batal(keys, val, t=t):
            def f(ds):
                _set(ds[t][pid], keys, val)
            return f

        def tunda(keys, empty, t=t):
            def f(ds):
                v = copy.deepcopy(_g(ds[t][pid], *keys))
                _set(ds[t][pid], keys, copy.deepcopy(empty))
                if t + 1 < n and not _g(ds[t + 1].get(pid) or {}, *keys):
                    _set(ds[t + 1].setdefault(pid, {}), keys, v)
            return f

        if _g(d, "karier", "lamar"):
            out.append((t, "lamar", f"{yr}: melamar kerja ({len(d['karier']['lamar'])} lamaran) | batal",
                        batal(("karier", "lamar"), [])))
        if _g(d, "karier", "resign"):
            out.append((t, "resign", f"{yr}: resign | batal", batal(("karier", "resign"), False)))
        if _g(d, "karier", "studi_lanjut"):
            s = d["karier"]["studi_lanjut"]
            s = s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)
            out.append((t, "studi", f"{yr}: studi lanjut ({s}) | batal", batal(("karier", "studi_lanjut"), None)))
            out.append((t, "studi", f"{yr}: studi lanjut ({s}) | tunda", tunda(("karier", "studi_lanjut"), None)))
        if _g(d, "karier", "mulai_usaha"):
            out.append((t, "usaha", f"{yr}: mulai usaha | batal", batal(("karier", "mulai_usaha"), None)))
        if _g(d, "karier", "tutup_usaha"):
            out.append((t, "usaha", f"{yr}: tutup usaha | batal", batal(("karier", "tutup_usaha"), False)))
        # pindah kota tidak diuji: kota mengikuti pekerjaan, kolom kota hanya berlaku saat tidak bekerja (selalu 0)
        beli = _g(d, "keuangan", "beli")
        if beli:
            what = ", ".join(b.get("tipe") or b.get("jenis", "?") for b in beli if isinstance(b, dict))
            out.append((t, "beli", f"{yr}: beli ({what}) | batal", batal(("keuangan", "beli"), [])))
            out.append((t, "beli", f"{yr}: beli ({what}) | tunda", tunda(("keuangan", "beli"), [])))
        jual = _g(d, "keuangan", "jual")
        if jual:
            out.append((t, "jual", f"{yr}: jual investasi ({', '.join(jual)}) | batal", batal(("keuangan", "jual"), {})))
        if (_g(d, "keuangan", "pinjam", "kta") or 0) > 0:
            out.append((t, "kta", f"{yr}: ambil KTA | batal", batal(("keuangan", "pinjam", "kta"), 0)))
        if _g(d, "keuangan", "jual_rumah"):
            out.append((t, "jual_rumah", f"{yr}: jual rumah | batal", batal(("keuangan", "jual_rumah"), [])))
        if _g(d, "keuangan", "refinance_kpr"):
            out.append((t, "refinance", f"{yr}: refinance KPR | batal", batal(("keuangan", "refinance_kpr"), [])))
        if _g(d, "keuangan", "renovasi"):
            out.append((t, "renovasi", f"{yr}: renovasi | batal", batal(("keuangan", "renovasi"), None)))
        if _g(d, "hidup", "menikah"):
            out.append((t, "menikah", f"{yr}: menikah (resepsi {d['hidup']['menikah']}) | batal", batal(("hidup", "menikah"), None)))
            out.append((t, "menikah", f"{yr}: menikah (resepsi {d['hidup']['menikah']}) | tunda", tunda(("hidup", "menikah"), None)))
        prev_anak = _g(decs[t - 1].get(pid) or {}, "hidup", "coba_anak") if t else False
        if _g(d, "hidup", "coba_anak") and not prev_anak:
            def tanpa(ds, t=t):
                for u in range(t, n):
                    if ds[u].get(pid) and _g(ds[u][pid], "hidup", "coba_anak"):
                        ds[u][pid]["hidup"]["coba_anak"] = False
            out.append((t, "anak", f"{yr}: mulai program anak | tunda", batal(("hidup", "coba_anak"), False)))
            out.append((t, "anak", f"{yr}: mulai program anak | batal (tidak menambah anak lagi)", tanpa))
        if _g(d, "hidup", "bayar_biaya_ortu"):
            out.append((t, "ortu", f"{yr}: menanggung biaya ortu | batal", batal(("hidup", "bayar_biaya_ortu"), False)))
    return out


def run_variant(args):
    run_dir, pid, idx = args
    decs, snaps, _, errs, tape = base_replay(run_dir)
    t, kind, label, fn = variants(decs, pid)[idx]
    ds = copy.deepcopy(decs)
    fn(ds)
    st = pickle.loads(snaps[t])
    acc = dict(errs[t])
    sim.TAPE = {"mode": "play", "data": tape}
    try:
        while st["turn"] < P.N_TURNS:
            sim.step(st, copy.deepcopy(ds[st["turn"]]), None)
            for q, p in st["people"].items():
                acc[q] += len(p.get("decision_errors", []))
    finally:
        sim.TAPE = None
    st["_err"] = acc
    return run_dir, pid, t, kind, label, outcome(st)


def run_base(run_dir):
    st = base_replay(run_dir)[2]
    return run_dir, outcome(st)


def fmt(x, sign=False):
    s = f"{abs(x):,.0f}".replace(",", ".")
    return (("+" if x >= 0 else "−") + s) if sign else s


def report(out, runs, base, rows, official):
    L = ["# Bagaimana kalau: nilai tiap keputusan besar agent", "",
         "Setiap keputusan besar yang benar-benar diambil agent (melamar kerja, resign, studi lanjut, usaha, pindah "
         "kota, beli/jual properti, KTA, menikah, program anak, menanggung biaya ortu) dibatalkan atau ditunda "
         "setahun, lalu run diputar ulang sampai umur 40 di dunia yang sama (seed dan aturan run asli, engine sekarang). "
         "Keputusan lain yang tercatat tidak diubah.", "",
         "**Nilai keputusan** = kekayaan riil umur 40 kalau keputusan diambil seperti aslinya (putar ulang) − kalau "
         "keputusan itu dibatalkan (atau ditunda setahun), dalam juta rupiah 2027. Positif = keputusan asli menambah "
         "kekayaan; negatif = keputusan asli mengurangi kekayaan. Kolom bahagia = selisih skor kebahagiaan umur 40 "
         "dengan cara yang sama.", "",
         "**Batasan:** keputusan tahun-tahun berikutnya tidak bereaksi ulang. Membatalkan pernikahan atau rumah berarti "
         "\"tidak pernah\", kecuali varian \"tunda\"; keputusan lanjutan yang merujuk rumah yang tidak jadi dibeli "
         "ditolak engine (kolom err). Hoki tiap jenis kejadian dipakai ulang dari cerita asli, tapi undian dalam satu bagian yang sama (misalnya hasil lamaran kerja) "
         "masih bisa bergeser kalau jumlah undiannya berubah.", ""]
    L += ["## 0. Putar ulang dengan engine sekarang", "",
          "| Run | " + " | ".join(NAMES[p] for p, _, _ in P.PEOPLE) + " |", "|---|" + "---|" * len(P.PEOPLE)]
    for r in runs:
        name = os.path.basename(r)
        L.append(f"| {name} | " + " | ".join(
            f"{fmt(base[r][p]['w'])}" + ("" if abs(base[r][p]['w'] - official[r][p]) < 1 else f" ({fmt(official[r][p])})")
            for p, _, _ in P.PEOPLE) + " |")
    L += ["", "Angka dalam kurung = hasil resmi run (beda karena koreksi engine sesudah run itu dijalankan). "
          "Semua nilai keputusan di bawah dihitung terhadap putar ulang, bukan hasil resmi.", ""]

    # nilai per baris
    val = []
    for r, pid, t, kind, label, oc in rows:
        b = base[r]
        val.append({"run": os.path.basename(r), "pid": pid, "t": t, "kind": kind, "label": label,
                    "v": b[pid]["w"] - oc[pid]["w"], "hb": b[pid]["b"] - oc[pid]["b"],
                    "others": sum(b[q]["w"] - oc[q]["w"] for q in b if q != pid),
                    "err": oc[pid]["err"] - b[pid]["err"]})
    L += ["## 1. Keputusan paling menentukan, semua run", "",
          "| # | Run | Orang | Keputusan | Diuji dengan | Nilai | Bahagia | Efek ke 7 orang lain |", "|---|---|---|---|---|---|---|---|"]
    top = sorted(val, key=lambda x: -abs(x["v"]))[:25]
    for i, x in enumerate(top, 1):
        dec, mode = x["label"].split(" | ")
        L.append(f"| {i} | {x['run']} | {NAMES[x['pid']]} | {dec} | {mode} | **{fmt(x['v'], True)}** | "
                 f"{x['hb']:+.0f} | {fmt(x['others'], True)} |")
    L += ["", "Efek ke orang lain berasal dari pasar kerja bersama (lowongan yang diambil atau dilepas).", ""]

    # per jenis keputusan
    L += ["## 2. Rata-rata nilai per jenis keputusan", "",
          "| Keputusan | Diuji dengan | Jumlah | Median nilai | Menambah kekayaan | Median bahagia |", "|---|---|---|---|---|---|"]
    kinds = {}
    for x in val:
        dec, mode = x["label"].split(": ", 1)[1].split(" | ")
        kinds.setdefault(f"{dec.split(' (')[0]} | {mode.split(' (')[0]}", []).append(x)
    for k, xs in sorted(kinds.items(), key=lambda kv: -len(kv[1])):
        vs = sorted(x["v"] for x in xs)
        hs = sorted(x["hb"] for x in xs)
        L.append(f"| {k} | {len(xs)} | {fmt(vs[len(vs) // 2], True)} | {100 * sum(v > 1 for v in vs) / len(vs):.0f}% | "
                 f"{hs[len(hs) // 2]:+.1f} |")
    L.append("")

    # per run per orang
    for r in runs:
        name = os.path.basename(r)
        L += [f"## {name}: tiga keputusan terbaik dan terburuk tiap orang", "",
              "| Orang | Paling menguntungkan | Paling merugikan |", "|---|---|---|"]
        for pid, _, _ in P.PEOPLE:
            xs = [x for x in val if x["run"] == name and x["pid"] == pid]
            good = sorted([x for x in xs if x["v"] > 1], key=lambda x: -x["v"])[:3]
            bad = sorted([x for x in xs if x["v"] < -1], key=lambda x: x["v"])[:3]
            f = lambda ys: "<br>".join(f"{y['label'].replace(' | ', ' — diuji ')} **{fmt(y['v'], True)}**" + (f" (err +{y['err']})" if y["err"] > 0 else "")
                                       for y in ys) or "-"
            L.append(f"| {NAMES[pid]} | {f(good)} | {f(bad)} |")
        L.append("")
    path = os.path.join(out, "laporan.md")
    open(path, "w", encoding="utf-8").write("\n".join(L) + "\n")
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="*")
    ap.add_argument("--out", default="runs/whatif")
    ap.add_argument("--jobs", type=int, default=None)
    a = ap.parse_args()
    runs = a.runs or sorted((d for d in glob.glob("runs/run*") if re.fullmatch(r"run\d+", os.path.basename(d))),
                            key=lambda d: int(os.path.basename(d)[3:]))
    runs = [r for r in runs if sim.load_state(r)["turn"] >= P.N_TURNS]
    os.makedirs(a.out, exist_ok=True)
    official = {r: {pid: p["history"][-1]["kekayaan_riil_2027"] / 1e6 for pid, p in sim.load_state(r)["people"].items()}
                for r in runs}
    tasks = []
    for r in runs:
        decs = base_replay(r)[0]
        for pid in decs[0] or sim.load_state(r)["people"]:
            tasks += [(r, pid, i) for i in range(len(variants(decs, pid)))]
    _CACHE.clear()
    print(f"{len(runs)} run, {len(tasks)} skenario", flush=True)
    rows = []
    with ProcessPoolExecutor(max_workers=a.jobs) as ex:
        base = dict(ex.map(run_base, runs))
        for i, row in enumerate(ex.map(run_variant, tasks, chunksize=4), 1):
            rows.append(row)
            if i % 100 == 0:
                print(f"  {i}/{len(tasks)}", flush=True)
    with open(os.path.join(a.out, "results.csv"), "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["run", "pid", "tahun", "jenis", "label", "kekayaan_dasar", "kekayaan_tanpa", "nilai",
                     "bahagia_dasar", "bahagia_tanpa"])
        for r, pid, t, kind, label, oc in rows:
            b = base[r][pid]
            wr.writerow([os.path.basename(r), pid, P.START_YEAR + t, kind, label, round(b["w"], 1),
                         round(oc[pid]["w"], 1), round(b["w"] - oc[pid]["w"], 1), round(b["b"], 1), round(oc[pid]["b"], 1)])
    print("Laporan:", report(a.out, runs, base, rows, official))


if __name__ == "__main__":
    main()
