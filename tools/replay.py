"""Putar ulang sebuah run dengan engine sekarang, memakai keputusan agent yang sudah tercatat.

Pakai: python tools/replay.py runs/run1 OUT_DIR
Seed dan state["rules"] diambil dari run asli. Mencetak kekayaan riil akhir asli vs putar ulang.
Catatan: keputusan agent tidak berubah walaupun hasil tahun sebelumnya berbeda (agent tidak bereaksi ulang).
"""
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine import params as P, sim  # noqa: E402
from engine.__main__ import load_decisions  # noqa: E402


def main(src, out):
    orig = sim.load_state(src)
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(out)
    shutil.copytree(os.path.join(src, "decisions"), os.path.join(out, "decisions"))
    st = sim.new_state(orig["seed"])
    if orig.get("rules"):
        st["rules"] = dict(orig["rules"])
    while st["turn"] < P.N_TURNS:
        dec, _ = load_decisions(st, out, False)
        sim.step(st, dec, None)
    sim.save_state(st, out)
    rows = []
    for pid, p in st["people"].items():
        a = orig["people"][pid]["history"][-1]["kekayaan_riil_2027"] / 1e6
        b = p["history"][-1]["kekayaan_riil_2027"] / 1e6
        rows.append((pid, round(a), round(b)))
        print(f"{p['name']:6s} asli {a:8,.0f}  putar ulang {b:8,.0f}  ({b - a:+,.0f})")
    json.dump(rows, open(os.path.join(out, "banding.json"), "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
