"""Laporan Monte Carlo dua lapis: pembagian pengaruh jurusan / dunia / keputusan, pengaruh tiap tombol,
dan posisi agent LLM di antara kepribadian acak."""
import csv
import json
import os
import statistics

import numpy as np

from . import params as P
from .persona import KNOBS, KNOB_LABEL


def _load(out_dir):
    with open(os.path.join(out_dir, "results.csv"), encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        for k in ("world", "persona", "tahun_nganggur", "menikah", "anak", "punya_rumah"):
            r[k] = int(float(r[k]))
        for k in ["kekayaan_riil", "bahagia", "sehat"] + list(KNOBS):
            r[k] = float(r[k])
    with open(os.path.join(out_dir, "config.json"), encoding="utf-8") as fh:
        cfg = json.load(fh)
    return rows, cfg


def _q(xs, f):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(f * len(xs)))]


def _pct(xs, v):
    return 100 * sum(1 for x in xs if x < v) / len(xs)


def _anova(Y):
    """Y[w, k] seimbang. Kembalikan (SS_dunia, SS_keputusan, SS_interaksi, SS_total)."""
    W, K = Y.shape
    gm = Y.mean()
    ssw = K * ((Y.mean(axis=1) - gm) ** 2).sum()
    ssk = W * ((Y.mean(axis=0) - gm) ** 2).sum()
    sst = ((Y - gm) ** 2).sum()
    return ssw, ssk, sst - ssw - ssk, sst


def fmt(v):
    return f"{v / 1000:,.2f} M".replace(",", "X").replace(".", ",").replace("X", ".") if abs(v) >= 1000 \
        else f"{v:,.0f} jt".replace(",", ".")


def write(out_dir, compare_run=None):
    rows, cfg = _load(out_dir)
    worlds, K = cfg["worlds"], cfg["personas"]
    W = len(worlds)
    widx = {w: i for i, w in enumerate(worlds)}
    acak = [r for r in rows if r["persona"] >= 0]
    default = [r for r in rows if r["persona"] < 0]
    majors = [m for _, _, m in P.PEOPLE]
    pid_of = {m: pid for pid, _, m in P.PEOPLE}
    L = ["# Monte Carlo dua lapis: dunia × keputusan", "",
         f"{W} dunia (seed ekonomi; dunia pertama = seed {worlds[0]}, sama dengan run1) × {K} kepribadian acak per orang "
         f"= {W * K * 8:,} jalan hidup".replace(",", ".") + ", ditambah bot default di setiap dunia sebagai pembanding. "
         "Kepribadian ke-k dipakai di semua dunia (desain silang), sehingga pengaruh dunia dan keputusan bisa dipisahkan.",
         "", "Semua kekayaan = kekayaan bersih riil umur 40, rupiah harga 2027.", ""]

    # ---- 1. sebaran per jurusan
    L += ["## 1. Sebaran kekayaan per jurusan", "",
          "| Jurusan | p10 | Median | p90 | Median bot default | Bahagia (median) | Nganggur ≥1 thn |",
          "|---|---|---|---|---|---|---|"]
    order = sorted(majors, key=lambda m: -statistics.median(r["kekayaan_riil"] for r in acak if r["major"] == m))
    for m in order:
        xs = [r["kekayaan_riil"] for r in acak if r["major"] == m]
        ds = [r["kekayaan_riil"] for r in default if r["major"] == m]
        hb = [r["bahagia"] for r in acak if r["major"] == m]
        ng = sum(1 for r in acak if r["major"] == m and r["tahun_nganggur"] >= 1) / len(xs)
        L.append(f"| {P.MAJOR_LABEL[m]} | {fmt(_q(xs, .1))} | **{fmt(statistics.median(xs))}** | {fmt(_q(xs, .9))} | "
                 f"{fmt(statistics.median(ds))} | {statistics.median(hb):.0f} | {ng * 100:.0f}% |")
    L.append("")

    # ---- 2. pembagian pengaruh
    L += ["## 2. Dari mana perbedaan kekayaan berasal?", "",
          "Variasi total kekayaan (semua jurusan) dibagi menjadi:",
          "- **Jurusan**: perbedaan rata-rata antarjurusan.",
          "- **Dunia**: nasib ekonomi (krisis, IHSG, inflasi), sama untuk semua kepribadian di dunia itu.",
          "- **Keputusan**: kepribadian, rata-rata di semua dunia.",
          "- **Interaksi + hoki pribadi**: keputusan yang bagus di satu dunia tapi buruk di dunia lain, ditambah dadu "
          "pribadi (diterima kerja, PHK, sakit, jodoh) yang ikut bergeser karena keputusan berbeda.", ""]
    Ys = {}
    for m in majors:
        Y = np.zeros((W, K))
        for r in acak:
            if r["major"] == m:
                Y[widx[r["world"]], r["persona"]] = r["kekayaan_riil"]
        Ys[m] = Y
    allY = np.stack([Ys[m] for m in majors])
    gm = allY.mean()
    ss_major = W * K * sum((Ys[m].mean() - gm) ** 2 for m in majors)
    parts = [_anova(Ys[m]) for m in majors]
    ssw, ssk, ssi = (sum(p[i] for p in parts) for i in range(3))
    sst = ss_major + ssw + ssk + ssi
    L += ["| Sumber | Bagian variasi |", "|---|---|",
          f"| Jurusan | **{ss_major / sst * 100:.0f}%** |", f"| Dunia | **{ssw / sst * 100:.0f}%** |",
          f"| Keputusan | **{ssk / sst * 100:.0f}%** |", f"| Interaksi + hoki pribadi | {ssi / sst * 100:.0f}% |", "",
          "Per jurusan (tanpa komponen jurusan):", "",
          "| Jurusan | Dunia | Keputusan | Interaksi + hoki | Rentang keputusan* |", "|---|---|---|---|---|"]
    for m, (a, b, c, t) in zip(majors, parts):
        col = Ys[m].mean(axis=0)
        L.append(f"| {P.MAJOR_LABEL[m]} | {a / t * 100:.0f}% | {b / t * 100:.0f}% | {c / t * 100:.0f}% | "
                 f"{fmt(_q(list(col), .1))} – {fmt(_q(list(col), .9))} |")
    L += ["", "\\* Kekayaan rata-rata (di semua dunia) kepribadian p10 vs p90: seberapa jauh keputusan saja bisa "
          "menggeser hasil.", ""]

    # ---- 3. pengaruh tombol
    def effects(target):
        cell = {}
        for r in acak:
            cell.setdefault((r["major"], r["world"]), []).append(r[target])
        mean = {k: sum(v) / len(v) for k, v in cell.items()}
        y = np.array([r[target] - mean[(r["major"], r["world"])] for r in acak])
        names = list(KNOBS)
        X = np.array([[r[n] for n in names] for r in acak])
        mu, sd = X.mean(axis=0), X.std(axis=0)
        sd[sd == 0] = 1
        Xs = np.column_stack([np.ones(len(y)), (X - mu) / sd])
        beta, *_ = np.linalg.lstsq(Xs, y, rcond=None)
        r2 = 1 - ((y - Xs @ beta) ** 2).sum() / ((y - y.mean()) ** 2).sum()
        return dict(zip(names, beta[1:])), r2

    ew, r2w = effects("kekayaan_riil")
    eh, r2h = effects("bahagia")
    L += ["## 3. Keputusan mana yang paling berpengaruh?", "",
          "Regresi kekayaan dan kebahagiaan pada tombol kepribadian, setelah pengaruh jurusan dan dunia dikeluarkan. "
          "Angka = perubahan rata-rata kalau tombol digeser 1 simpangan baku (± sepertiga rentangnya).", "",
          "| Tombol | Kekayaan | Kebahagiaan |", "|---|---|---|"]
    for n in sorted(ew, key=lambda n: -abs(ew[n])):
        L.append(f"| {KNOB_LABEL[n]} | {'+' if ew[n] >= 0 else '−'}{fmt(abs(ew[n]))} | {eh[n]:+.1f} |")
    L += ["", f"Tombol-tombol ini menjelaskan {r2w * 100:.0f}% variasi kekayaan dan {r2h * 100:.0f}% variasi "
          f"kebahagiaan di dalam pasangan jurusan × dunia yang sama. Sisanya hoki pribadi dan interaksi.", ""]

    # ---- 4. agent LLM dibanding kepribadian acak di dunia yang sama
    if isinstance(compare_run, str):
        compare_run = [c for c in compare_run.split(",") if c]
    sec = 4
    for run_dir in compare_run or []:
        sp = os.path.join(run_dir, "state.json")
        if not os.path.exists(sp):
            continue
        with open(sp, encoding="utf-8") as fh:
            st = json.load(fh)
        name = os.path.basename(os.path.normpath(run_dir))
        seed = st["seed"]
        if st["turn"] < P.N_TURNS:
            L += [f"## {sec}. Agent {name}: belum selesai (giliran {st['turn']}/{P.N_TURNS}), dilewati.", ""]
            sec += 1
            continue
        if seed not in widx:
            L += [f"## {sec}. Agent {name}: seed {seed} tidak termasuk dunia Monte Carlo ini, dilewati.", "",
                  f"Jalankan ulang `mc2` dengan `--worlds` lebih besar atau seed {seed} di daftar dunia.", ""]
            sec += 1
            continue
        same_rules = (st.get("rules") or {}) == (cfg.get("rules") or {})
        L += [f"## {sec}. Agent {name} dibanding {K} kepribadian acak di dunia yang sama (seed {seed})", "",
              "Persentil = berapa persen kepribadian acak sejurusan yang kalah dari agent. Kekayaan agent diambil "
              "dari run aslinya; kalau return aset sudah dikalibrasi ulang sesudah run itu (lihat RULES.md, koreksi "
              "kesepuluh), angka agent memakai return lama dan cenderung lebih rendah."]
        if not same_rules:
            L += ["", f"Catatan: aturan (`rules`) {name} berbeda dengan aturan Monte Carlo ini "
                  f"({st.get('rules')} vs {cfg.get('rules')}), jadi perbandingannya sedikit tidak setara."]
        L += ["", "| Nama | Jurusan | Agent | Median acak (dunia sama) | Persentil kekayaan | Bahagia agent | "
              "Persentil bahagia |", "|---|---|---|---|---|---|---|"]
        res = []
        for pid, p in st["people"].items():
            h = p["history"][-1]
            a, hb = h["kekayaan_riil_2027"] / 1e6, h["atribut"]["kebahagiaan"]
            same = [r for r in acak if r["pid"] == pid and r["world"] == seed]
            xs = [r["kekayaan_riil"] for r in same]
            res.append((a, f"| {p['name']} | {P.MAJOR_LABEL[p['major']]} | **{fmt(a)}** | "
                           f"{fmt(statistics.median(xs))} | p{_pct(xs, a):.0f} | {hb:.0f} | "
                           f"p{_pct([r['bahagia'] for r in same], hb):.0f} |"))
        L += [r for _, r in sorted(res, key=lambda t: -t[0])] + [""]
        sec += 1
    with open(os.path.join(out_dir, "laporan.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L))
    return os.path.join(out_dir, "laporan.md")
