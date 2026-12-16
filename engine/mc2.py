"""Monte Carlo dua lapis: acak dunia (seed ekonomi) × acak keputusan (kepribadian bot).

Desain silang penuh: setiap set kepribadian k dipakai di semua dunia, sehingga pengaruh dunia dan keputusan
bisa dipisahkan (ANOVA dua arah per jurusan). Dunia pertama selalu seed run1 (2027) agar agent run1 bisa
dibandingkan dengan semua kepribadian di dunia yang sama persis.
"""
import csv
import json
import os
import statistics
from concurrent.futures import ProcessPoolExecutor

from . import params as P
from . import sim
from . import bot
from .persona import DEFAULT, KNOBS, KNOB_LABEL, sample

FIELDS = ["world", "persona", "pid", "major", "kekayaan_riil", "bahagia", "sehat", "tahun_nganggur", "menikah", "anak",
          "kota", "punya_rumah", "pekerjaan"] + list(KNOBS)


def personas_for(k):
    """Set kepribadian ke-k untuk 8 orang. k = -1 berarti bot default."""
    return {pid: (DEFAULT if k < 0 else sample(f"{k}-{pid}")) for pid, _, _ in P.PEOPLE}


def run_one(args):
    world, k, rules = args
    st = sim.new_state(world)
    if rules:
        st["rules"] = dict(rules)
    st["bot_persona"] = personas_for(k)
    while st["turn"] < P.N_TURNS:
        dec = {pid: bot.decide(st, pid) for pid in st["people"]}
        sim.step(st, dec, None)
    rows = []
    for pid, p in st["people"].items():
        h = p["history"][-1]
        q = st["bot_persona"][pid]
        rows.append({"world": world, "persona": k, "pid": pid, "major": p["major"],
                     "kekayaan_riil": round(h["kekayaan_riil_2027"] / 1e6, 1),
                     "bahagia": round(h["atribut"]["kebahagiaan"], 1), "sehat": round(h["atribut"]["kesehatan"], 1),
                     "tahun_nganggur": p["unemployed_years"], "menikah": int(h["keluarga"]["menikah"]),
                     "anak": h["keluarga"]["anak"], "kota": p["city"], "punya_rumah": int(bool(p["fin"]["rumah"])),
                     "pekerjaan": h["pekerjaan"].split(" · ")[0][:60],
                     **{kn: round(fn(q), 3) for kn, fn in KNOBS.items()}})
    return rows


def run(out_dir, worlds=60, personas=30, jobs=None, rules=None, base_world=2027):
    os.makedirs(out_dir, exist_ok=True)
    wl = [base_world] + [1000 + i for i in range(worlds - 1)]
    tasks = [(w, k, rules) for w in wl for k in list(range(personas)) + [-1]]
    path = os.path.join(out_dir, "results.csv")
    done = 0
    with open(path, "w", newline="", encoding="utf-8") as fh, ProcessPoolExecutor(max_workers=jobs) as ex:
        wr = csv.DictWriter(fh, fieldnames=FIELDS)
        wr.writeheader()
        for rows in ex.map(run_one, tasks, chunksize=4):
            wr.writerows(rows)
            done += 1
            if done % 100 == 0:
                print(f"  {done}/{len(tasks)} run", flush=True)
    with open(os.path.join(out_dir, "config.json"), "w", encoding="utf-8") as fh:
        json.dump({"worlds": wl, "personas": personas, "rules": rules}, fh)
    return path
