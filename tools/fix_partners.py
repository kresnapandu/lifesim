"""Satu kali: ganti nama pasangan NPC sesama jenis menjadi lawan jenis di sebuah run (state, laporan, keputusan,
ingatan, ringkasan). Pasangan hanya nama + penghasilan, jadi angka simulasi tidak berubah.

Pakai: python tools/fix_partners.py RUN_DIR
"""
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine import params as P  # noqa: E402

NAME_OF = {pid: name for pid, name, _ in P.PEOPLE}
PAT = re.compile(r"(Bertemu pasangan: |MENIKAH dengan |menikah dengan )([A-Z][a-z]+)")


def collect(st):
    """pid -> {nama lama: nama baru} untuk pasangan yang gendernya sama dengan agent."""
    out = {}
    for pid, p in st["people"].items():
        names = set()
        if p["family"].get("partner"):
            names.add(p["family"]["partner"]["name"])
        for h in p.get("history", []):
            for e in h.get("peristiwa", []):
                names.update(m.group(2) for m in PAT.finditer(e))
        m = {n: P.partner_name_for(pid, n) for n in names if n in P.PARTNER_GENDER}
        m = {a: b for a, b in m.items() if a != b}
        if m:
            out[pid] = m
    return out


def spouse_word_fix(text, pid):
    if P.GENDER[pid] == "P":
        return re.sub(r"\bistri", "suami", text)
    return re.sub(r"\bsuami", "istri", text)


def fix_text(text, pid, mp, own):
    def sub_all(t):
        for a, b in mp.items():
            t = re.sub(rf"\b{a}\b", b, t)
        return t
    if own:
        return spouse_word_fix(sub_all(text), pid)
    # file orang lain: hanya baris yang menyebut nama agent ini
    return "\n".join(sub_all(ln) if NAME_OF[pid] in ln else ln for ln in text.split("\n"))


def walk(obj, fn):
    if isinstance(obj, dict):
        return {k: walk(v, fn) for k, v in obj.items()}
    if isinstance(obj, list):
        return [walk(v, fn) for v in obj]
    if isinstance(obj, str):
        return fn(obj)
    return obj


def main(run):
    sp = os.path.join(run, "state.json")
    with open(sp, encoding="utf-8") as fh:
        st = json.load(fh)
    maps = collect(st)
    if not maps:
        print(f"{run}: tidak ada pasangan sesama jenis.")
        return
    for pid, mp in maps.items():
        print(f"{run}: {NAME_OF[pid]} ({P.GENDER_LABEL[P.GENDER[pid]]}) " +
              ", ".join(f"{a} -> {b}" for a, b in mp.items()))
    # state
    for pid, mp in maps.items():
        for qid in st["people"]:
            st["people"][qid] = walk(st["people"][qid], lambda t, q=qid: fix_text(t, pid, mp, q == pid))
    with open(sp, "w", encoding="utf-8") as fh:
        json.dump(st, fh, ensure_ascii=False)
    # file teks
    files = (glob.glob(os.path.join(run, "reports", "*", "*.md")) + glob.glob(os.path.join(run, "decisions", "*", "*.json"))
             + glob.glob(os.path.join(run, "memory", "*.md")) + glob.glob(os.path.join(run, "*.md")))
    n = 0
    for f in files:
        owner = os.path.basename(f).split(".")[0].replace("_brief", "")
        with open(f, encoding="utf-8") as fh:
            t0 = t = fh.read()
        for pid, mp in maps.items():
            t = fix_text(t, pid, mp, owner == pid)
        if t != t0:
            with open(f, "w", encoding="utf-8") as fh:
                fh.write(t)
            n += 1
    print(f"{run}: {n} file diperbarui.")


if __name__ == "__main__":
    for r in sys.argv[1:]:
        main(r)
