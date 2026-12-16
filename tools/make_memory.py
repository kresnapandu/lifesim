"""Buat file ingatan agent (brief + jurnal sendiri) untuk me-respawn subagent yang konteksnya penuh.

Pakai: python tools/make_memory.py RUN_DIR
Hasil: RUN_DIR/memory/<id>.md, berisi brief awal, keadaan sekarang, catatan teknis, dan semua jurnal agent itu.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine import params as P  # noqa: E402

TECH = """Catatan teknis yang pernah dijelaskan pengatur:
- Beli properti: `dp_persen` (1 untuk FLPP); KPR otomatis untuk sisa harga; `dihuni: true` berarti properti itu langsung kamu tempati.
- `jual`: angka ≤100 berarti persen kepemilikan, >100 berarti nominal rupiah. `jual_rumah` memakai nomor properti (Properti #1 → 1).
- `cari_pasangan` hanya berarti mencari pasangan baru kalau belum punya.
- Catatan "Bertemu pasangan" mencatat status pasangan saat kalian bertemu; status sekarang ada di baris "Keluarga"."""


def main(run):
    run = os.path.abspath(run)
    with open(os.path.join(run, "state.json"), encoding="utf-8") as fh:
        st = json.load(fh)
    with open(os.path.join(os.path.dirname(__file__), "..", "AGENT_BRIEF.md"), encoding="utf-8") as fh:
        brief = fh.read().split("\n---\n", 1)[1].strip()
    year = P.START_YEAR + st["turn"]
    os.makedirs(os.path.join(run, "memory"), exist_ok=True)
    for pid, name, major in P.PEOPLE:
        p = st["people"][pid]
        age = p["age"]
        b = (brief.replace("{NAMA}", name).replace("{GENDER}", P.GENDER_LABEL[P.GENDER[pid]]).replace("{ID}", pid).replace("{JURUSAN}", P.MAJOR_LABEL[major])
             .replace("{RUN}", run))
        L = [b, "", "---", "", f"## Kamu sekarang (Agustus {year})",
             f"Waktu sudah berjalan. Paragraf pertama di atas menceritakan awal hidupmu (umur 18, tahun "
             f"{P.START_YEAR}). Kamu sekarang berumur {age} dan sudah hidup {st['turn']} tahun dalam simulasi ini. "
             "Di bawah ini **ingatanmu**: jurnal yang kamu tulis sendiri setiap tahun. Bacalah sebagai kenanganmu, "
             "lalu lanjutkan hidupmu dengan konsisten (kepribadian, hubungan, janji, dan pelajaran yang sudah kamu petik).",
             "", TECH, "", f"## Ingatanmu (jurnal {P.START_YEAR}–{year - 1})", ""]
        for j in p.get("journal", []):
            L.append(f"**{j['year']} (umur {j['age']}):** {j['text'].strip()}")
            L.append("")
        with open(os.path.join(run, "memory", f"{pid}.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(L))
    print(f"Ingatan Agustus {year} ditulis ke {os.path.join(run, 'memory')}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "runs/run1")
