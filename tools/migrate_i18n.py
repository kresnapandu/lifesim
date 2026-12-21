"""Migrate lifesim data files from the original Indonesian keys/values/text to English (idempotent).

Usage:  python tools/migrate_i18n.py [--root .] [--dry-run]

What it does (see tools/i18n_glossary.json for every mapping):
  * runs/*/decisions/<year>/<pid>.json   keys + enum values (the free-text `journal` value is left byte-identical)
  * runs/*/state.json                    keys + enum values + engine-generated text (events, job labels, notes);
                                         journal entries are left untouched
  * runs/*/bot_compare.json              major keys
  * runs/mc_player/clones.json, runs/mc_jitter/variants.json, runs/mc*/config.json   persona keys/values, rules keys
  * CSVs                                 column names + categorical values (majors, cities, job labels, what-if labels)
  * runs/mc_monthly/monthly.npz          array key `gaya` -> `style`
  * runs/*/agents.txt                    comment lines
  * file/directory renames listed in the glossary (git mv when the file is tracked)
Running it again on migrated data changes nothing.
"""
import argparse
import csv
import glob
import io
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = json.load(open(os.path.join(ROOT, "tools", "i18n_glossary.json"), encoding="utf-8"))
K = G["keys"]
V = G["values"]

# ---------------------------------------------------------------------------------------------------------------------
# Old (Indonesian) display labels -> new labels.
TRACK_LABELS = {'Software engineer korporat/bank': 'Software engineer at a corporation/bank', 'Software engineer startup/unicorn': 'Software engineer at a startup/unicorn', 'IT BUMN': 'IT at a state-owned enterprise (BUMN)', 'Engineer remote untuk perusahaan luar negeri': 'Remote engineer for a foreign company', 'PNS pranata komputer': 'Civil servant (PNS), computer specialist', 'Dokter umum klinik/RS swasta': 'General practitioner at a private clinic/hospital', 'Dokter umum PNS/PPPK puskesmas': 'Civil-servant (PNS/PPPK) GP at a community health centre', 'Dokter spesialis': 'Specialist doctor', 'Auditor KAP Big 4': 'Big 4 audit firm (KAP) auditor', 'Akuntan/finance perusahaan swasta': 'Accountant/finance at a private company', 'Akuntan BUMN': 'Accountant at a state-owned enterprise (BUMN)', 'PNS DJP/BPK': 'Civil servant (PNS) at the tax office/audit board (DJP/BPK)', 'Kontraktor (BUMN Karya/swasta)': 'Contractor (state-owned or private)', 'Konsultan perencana/pengawas': 'Design/supervision consultant', 'Sipil tambang/migas': 'Civil engineer in mining/oil & gas', 'PNS Kementerian PU': 'Civil servant (PNS) at the Ministry of Public Works', 'Law firm kecil/menengah': 'Small/mid-size law firm', 'Law firm top-tier': 'Top-tier law firm', 'Legal in-house perusahaan': 'In-house corporate legal', 'Jaksa (PNS)': 'Prosecutor (civil servant)', 'Hakim': 'Judge', 'BUMN (management trainee)': 'State-owned enterprise (BUMN) management trainee', 'Sales/marketing korporasi': 'Corporate sales/marketing', 'Bisnis/ops startup': 'Startup business/operations', 'PNS administrasi/analis (umum)': 'Civil servant (PNS), administration/analyst (general)', 'Desainer agency/in-house': 'Agency/in-house designer', 'UI/UX designer produk digital': 'UI/UX designer for digital products', 'Guru honorer sekolah negeri': 'Honorary (contract) teacher at a public school', 'Guru PPPK': 'PPPK (government contract) teacher', 'Guru PNS': 'Civil-servant (PNS) teacher', 'Guru sekolah swasta yayasan': 'Teacher at a private foundation school'}
LEVELS_BY_TRACK = {'Software engineer korporat/bank': {'Junior Engineer': 'Junior Engineer', 'Mid Engineer': 'Mid Engineer', 'Senior Engineer': 'Senior Engineer', 'Lead / Engineering Manager': 'Lead / Engineering Manager', 'Head of Engineering': 'Head of Engineering'}, 'Software engineer startup/unicorn': {'Junior Engineer': 'Junior Engineer', 'Mid Engineer': 'Mid Engineer', 'Senior Engineer': 'Senior Engineer', 'Lead / Engineering Manager': 'Lead / Engineering Manager', 'VP Engineering': 'VP Engineering'}, 'IT BUMN': {'Staf IT': 'IT Staff', 'Senior IT': 'Senior IT', 'Manajer IT': 'IT Manager', 'VP IT': 'VP IT'}, 'Engineer remote untuk perusahaan luar negeri': {'Remote Engineer': 'Remote Engineer', 'Remote Senior/Staff': 'Remote Senior/Staff'}, 'PNS pranata komputer': {'Ahli Pertama (IIIa)': 'First Expert (IIIa)', 'Ahli Muda (IIIc)': 'Junior Expert (IIIc)', 'Ahli Madya (IVa)': 'Mid Expert (IVa)'}, 'Dokter umum klinik/RS swasta': {'Dokter Umum': 'General Practitioner', 'Dokter Umum Senior': 'Senior General Practitioner'}, 'Dokter umum PNS/PPPK puskesmas': {'Dokter Ahli Pertama': 'First Expert Doctor', 'Dokter Ahli Muda': 'Junior Expert Doctor'}, 'Dokter spesialis': {'Spesialis baru': 'New specialist', 'Spesialis mapan': 'Established specialist'}, 'Auditor KAP Big 4': {'Associate': 'Associate', 'Senior Associate': 'Senior Associate', 'Supervisor': 'Supervisor', 'Manager': 'Manager', 'Senior Manager': 'Senior Manager', 'Partner': 'Partner'}, 'Akuntan/finance perusahaan swasta': {'Staff Accountant': 'Staff Accountant', 'Senior Accountant': 'Senior Accountant', 'Finance Manager': 'Finance Manager', 'CFO / Financial Controller': 'CFO / Financial Controller'}, 'Akuntan BUMN': {'Staf Keuangan': 'Finance Staff', 'Senior Keuangan': 'Senior Finance Officer', 'Manajer Keuangan': 'Finance Manager', 'VP Keuangan': 'VP Finance'}, 'PNS DJP/BPK': {'Pemeriksa Ahli Pertama': 'First Expert Auditor', 'Ahli Muda': 'Junior Expert', 'Ahli Madya': 'Mid Expert'}, 'Kontraktor (BUMN Karya/swasta)': {'Site Engineer': 'Site Engineer', 'Supervisor Lapangan': 'Field Supervisor', 'Site Manager': 'Site Manager', 'Project Manager': 'Project Manager', 'Direktur Proyek': 'Project Director'}, 'Konsultan perencana/pengawas': {'Engineer Konsultan': 'Consulting Engineer', 'Senior Engineer': 'Senior Engineer', 'Team Leader': 'Team Leader'}, 'Sipil tambang/migas': {'Engineer Tambang': 'Mining Engineer', 'Senior Engineer': 'Senior Engineer', 'Superintendent': 'Superintendent'}, 'PNS Kementerian PU': {'Teknik Jalan & Jembatan Ahli Pertama': 'First Expert Roads & Bridges Engineer', 'Ahli Muda': 'Junior Expert', 'Ahli Madya': 'Mid Expert'}, 'Law firm kecil/menengah': {'Junior Associate': 'Junior Associate', 'Associate (advokat)': 'Associate (advocate)', 'Senior Associate': 'Senior Associate', 'Partner kecil': 'Small-firm Partner'}, 'Law firm top-tier': {'Junior Associate': 'Junior Associate', 'Mid Associate': 'Mid Associate', 'Senior Associate': 'Senior Associate', 'Partner': 'Partner'}, 'Legal in-house perusahaan': {'Legal Staff': 'Legal Staff', 'Legal Officer': 'Legal Officer', 'Legal Counsel': 'Legal Counsel', 'Legal Manager': 'Legal Manager', 'General Counsel': 'General Counsel'}, 'Jaksa (PNS)': {'Ajun Jaksa Madya': 'Junior Associate Prosecutor', 'Jaksa Pratama': 'First Prosecutor', 'Jaksa Madya': 'Mid Prosecutor'}, 'Hakim': {'Calon Hakim': 'Trainee Judge', 'Hakim Pratama': 'First Judge', 'Hakim Madya': 'Mid Judge'}, 'BUMN (management trainee)': {'Management Trainee / Staf': 'Management Trainee / Staff', 'Officer': 'Officer', 'Asisten Manajer': 'Assistant Manager', 'Manajer': 'Manager', 'Branch Manager / GM': 'Branch Manager / GM'}, 'Sales/marketing korporasi': {'Sales/Marketing Executive': 'Sales/Marketing Executive', 'Brand / Key Account Manager': 'Brand / Key Account Manager', 'Sales/Marketing Manager': 'Sales/Marketing Manager', 'Director / GM': 'Director / GM'}, 'Bisnis/ops startup': {'Associate': 'Associate', 'Senior Associate / Lead': 'Senior Associate / Lead', 'Manager': 'Manager', 'Head': 'Head'}, 'PNS administrasi/analis (umum)': {'Analis Ahli Pertama (IIIa)': 'First Expert Analyst (IIIa)', 'Ahli Muda': 'Junior Expert', 'Ahli Madya': 'Mid Expert'}, 'Desainer agency/in-house': {'Junior Designer': 'Junior Designer', 'Graphic Designer (+AI)': 'Graphic Designer (+AI)', 'Senior / Art Director': 'Senior / Art Director', 'Creative Director': 'Creative Director'}, 'UI/UX designer produk digital': {'UI/UX Designer': 'UI/UX Designer', 'Mid Product Designer': 'Mid Product Designer', 'Senior Product Designer': 'Senior Product Designer', 'Design Lead': 'Design Lead'}, 'Guru honorer sekolah negeri': {'Guru Honorer': 'Honorary Teacher'}, 'Guru PPPK': {'PPPK Gol. IX': 'PPPK Grade IX', 'PPPK Gol. IX (berkala)': 'PPPK Grade IX (periodic raise)'}, 'Guru PNS': {'Guru Ahli Pertama (IIIa)': 'First Expert Teacher (IIIa)', 'Guru Ahli Muda': 'Junior Expert Teacher', 'Guru Ahli Madya': 'Mid Expert Teacher'}, 'Guru sekolah swasta yayasan': {'Guru Yayasan': 'Foundation Teacher', 'Guru Senior / Wakasek': 'Senior Teacher / Vice Principal', 'Kepala Sekolah': 'Principal'}}
PRACTICE_LABELS = {'Kantor notaris': 'Notary office', 'Praktik dokter mandiri': "Independent doctor's practice", 'Freelance desain lokal': 'Local freelance design', 'Freelance klien luar negeri (USD)': 'Freelance for foreign clients (USD)', 'Freelance software': 'Freelance software', 'Bimbel/les privat mandiri': 'Independent tutoring/private lessons'}
CITY_LABELS = {'Jakarta': 'Jakarta', 'Kota menengah': 'Mid-sized city', 'Daerah/kabupaten': 'Regional town', 'Yogyakarta (kota kuliah)': 'Yogyakarta (university city)', 'Kota asal (tinggal dengan ortu)': 'Hometown (living with parents)'}
MAJOR_LABELS = {'Teknik Informatika': 'Computer Science', 'Kedokteran': 'Medicine', 'Akuntansi': 'Accounting', 'Teknik Sipil': 'Civil Engineering', 'Hukum': 'Law', 'Manajemen Bisnis': 'Business Management', 'Desain Komunikasi Visual': 'Visual Communication Design', 'Pendidikan (Guru)': 'Education (Teacher)'}
HOUSING_LABELS = {'tinggal bersama orang tua (kota asal)': 'living with parents (hometown)', 'kos murah (non-AC, KM luar)': 'basic boarding room (kos, no AC, shared bathroom)', 'kos AC + KM dalam': 'boarding room (kos) with AC + private bathroom', 'sewa apartemen studio/1BR': 'rented studio/1BR apartment', 'kontrakan rumah 2KT sederhana': 'simple rented 2-bedroom house', 'kontrak rumah 2KT layak': 'decent rented 2-bedroom house', 'kontrak rumah menengah 3KT': 'rented mid-size 3-bedroom house', 'rumah/apartemen milik sendiri': 'own house/apartment'}
PROPERTY_LABELS = {'rumah subsidi FLPP': 'subsidized FLPP house', 'rumah tapak kecil (LB ≤60 m²)': 'small landed house (floor area ≤60 m²)', 'rumah tapak menengah': 'mid-size landed house', 'apartemen studio': 'studio apartment', 'apartemen 2BR': '2BR apartment'}
POLICY_LABELS = {'OJK memperketat pinjol: bunga maks ±0,1%/hari, plafon 20% gaji': 'OJK tightens online lending (pinjol): interest capped at ±0.1%/day, limit 20% of salary', 'aturan pinjol standar: bunga ±0,2%/hari (±75%/thn), plafon 30% gaji': 'standard online lending (pinjol) rules: interest ±0.2%/day (±75%/yr), limit 30% of salary', 'OJK melonggarkan pinjol: bunga maks ±0,3%/hari, plafon 40% gaji': 'OJK loosens online lending (pinjol): interest capped at ±0.3%/day, limit 40% of salary'}
LEVEL_NAMES = {'Junior Engineer': 'Junior Engineer', 'Mid Engineer': 'Mid Engineer', 'Senior Engineer': 'Senior Engineer', 'Lead / Engineering Manager': 'Lead / Engineering Manager', 'Head of Engineering': 'Head of Engineering', 'VP Engineering': 'VP Engineering', 'Staf IT': 'IT Staff', 'Senior IT': 'Senior IT', 'Manajer IT': 'IT Manager', 'VP IT': 'VP IT', 'Remote Engineer': 'Remote Engineer', 'Remote Senior/Staff': 'Remote Senior/Staff', 'Ahli Pertama (IIIa)': 'First Expert (IIIa)', 'Ahli Muda (IIIc)': 'Junior Expert (IIIc)', 'Ahli Madya (IVa)': 'Mid Expert (IVa)', 'Dokter Umum': 'General Practitioner', 'Dokter Umum Senior': 'Senior General Practitioner', 'Dokter Ahli Pertama': 'First Expert Doctor', 'Dokter Ahli Muda': 'Junior Expert Doctor', 'Spesialis baru': 'New specialist', 'Spesialis mapan': 'Established specialist', 'Associate': 'Associate', 'Senior Associate': 'Senior Associate', 'Supervisor': 'Supervisor', 'Manager': 'Manager', 'Senior Manager': 'Senior Manager', 'Partner': 'Partner', 'Staff Accountant': 'Staff Accountant', 'Senior Accountant': 'Senior Accountant', 'Finance Manager': 'Finance Manager', 'CFO / Financial Controller': 'CFO / Financial Controller', 'Staf Keuangan': 'Finance Staff', 'Senior Keuangan': 'Senior Finance Officer', 'Manajer Keuangan': 'Finance Manager', 'VP Keuangan': 'VP Finance', 'Pemeriksa Ahli Pertama': 'First Expert Auditor', 'Ahli Muda': 'Junior Expert', 'Ahli Madya': 'Mid Expert', 'Site Engineer': 'Site Engineer', 'Supervisor Lapangan': 'Field Supervisor', 'Site Manager': 'Site Manager', 'Project Manager': 'Project Manager', 'Direktur Proyek': 'Project Director', 'Engineer Konsultan': 'Consulting Engineer', 'Team Leader': 'Team Leader', 'Engineer Tambang': 'Mining Engineer', 'Superintendent': 'Superintendent', 'Teknik Jalan & Jembatan Ahli Pertama': 'First Expert Roads & Bridges Engineer', 'Junior Associate': 'Junior Associate', 'Associate (advokat)': 'Associate (advocate)', 'Partner kecil': 'Small-firm Partner', 'Mid Associate': 'Mid Associate', 'Legal Staff': 'Legal Staff', 'Legal Officer': 'Legal Officer', 'Legal Counsel': 'Legal Counsel', 'Legal Manager': 'Legal Manager', 'General Counsel': 'General Counsel', 'Ajun Jaksa Madya': 'Junior Associate Prosecutor', 'Jaksa Pratama': 'First Prosecutor', 'Jaksa Madya': 'Mid Prosecutor', 'Calon Hakim': 'Trainee Judge', 'Hakim Pratama': 'First Judge', 'Hakim Madya': 'Mid Judge', 'Management Trainee / Staf': 'Management Trainee / Staff', 'Officer': 'Officer', 'Asisten Manajer': 'Assistant Manager', 'Manajer': 'Manager', 'Branch Manager / GM': 'Branch Manager / GM', 'Sales/Marketing Executive': 'Sales/Marketing Executive', 'Brand / Key Account Manager': 'Brand / Key Account Manager', 'Sales/Marketing Manager': 'Sales/Marketing Manager', 'Director / GM': 'Director / GM', 'Senior Associate / Lead': 'Senior Associate / Lead', 'Head': 'Head', 'Analis Ahli Pertama (IIIa)': 'First Expert Analyst (IIIa)', 'Junior Designer': 'Junior Designer', 'Graphic Designer (+AI)': 'Graphic Designer (+AI)', 'Senior / Art Director': 'Senior / Art Director', 'Creative Director': 'Creative Director', 'UI/UX Designer': 'UI/UX Designer', 'Mid Product Designer': 'Mid Product Designer', 'Senior Product Designer': 'Senior Product Designer', 'Design Lead': 'Design Lead', 'Guru Honorer': 'Honorary Teacher', 'PPPK Gol. IX': 'PPPK Grade IX', 'PPPK Gol. IX (berkala)': 'PPPK Grade IX (periodic raise)', 'Guru Ahli Pertama (IIIa)': 'First Expert Teacher (IIIa)', 'Guru Ahli Muda': 'Junior Expert Teacher', 'Guru Ahli Madya': 'Mid Expert Teacher', 'Guru Yayasan': 'Foundation Teacher', 'Guru Senior / Wakasek': 'Senior Teacher / Vice Principal', 'Kepala Sekolah': 'Principal'}


def vmap(domain, v):
    """Map an enum value through a glossary domain; unknown or already-English values pass through."""
    if isinstance(v, str):
        return V[domain].get(v, v)
    return v


def ren(d, over=None):
    """Rename dict keys (primary glossary meaning, or `over` overrides), keeping the key order."""
    if not isinstance(d, dict):
        return d
    over = over or {}
    return {over.get(k, K.get(k, k)): v for k, v in d.items()}


def keymap(d, m):
    return {m.get(k, k): v for k, v in d.items()} if isinstance(d, dict) else d


ASSET_KEYS = {"kas": "cash", "tunai": "cash", "deposito": "deposit", "sbn": "bonds", "rdpt": "fixed_income",
              "saham": "stocks", "emas": "gold", "rumah": "house", "apartemen": "apartment",
              "pelunasan_utang": "debt_repayment"}
ASSET_VALUE_KEYS = {"kas": "cash", "deposito": "deposit", "sbn": "bonds", "rdpt": "fixed_income", "saham": "stocks",
                    "emas": "gold", "rumah": "property", "kendaraan": "vehicles", "usaha": "business"}


# ---------------------------------------------------------------------------------------------------------------------
# Engine-generated text (events, notes, job labels)
def _num(s):
    """'1.234,5' (Indonesian) -> '1,234.5'."""
    neg = s.startswith("-")
    s = s.lstrip("-")
    a, b = (s.split(",", 1) + [None])[:2] if "," in s else (s, None)
    a = a.replace(".", "")
    return ("-" if neg else "") + f"{int(a):,}" + (f".{b}" if b is not None else "")


def money(text):
    text = re.sub(r"Rp(-?[\d.]+,\d+) jt", lambda m: f"Rp{_num(m.group(1))} mn", text)
    return re.sub(r"Rp(-?\d{1,3}(?:\.\d{3})*) jt", lambda m: f"Rp{_num(m.group(1))} mn", text)


def when(s):
    if s == "awal tahun":
        return "start of year"
    m = re.fullmatch(r"bulan ke-(\d+)", s)
    return f"month {m.group(1)}" if m else s


LEVEL_BY_TRACK = {TRACK_LABELS[t]: lv for t, lv in LEVELS_BY_TRACK.items()}
CITY_ALT = "|".join(re.escape(c) for c in sorted(CITY_LABELS, key=len, reverse=True))
PROP_ALT = "|".join(re.escape(c) for c in sorted(PROPERTY_LABELS, key=len, reverse=True))
WEDDING = V["wedding"]
REASONS = {"PHK": "laid off", "masuk PPDS": "entering PPDS", "pindah kerja": "changing jobs", "resign": "resigned",
           "burnout": "burnout", "ikut PPG penuh waktu": "full-time PPG", "kuliah S2": "master's studies",
           "kuliah MKN": "M.Kn studies", "membuka praktik/freelance penuh waktu": "opening a full-time practice/freelance",
           "fokus usaha": "focusing on the business"}
STUDY_KIND_UP = {"S2": "masters", "PPG": "teacher_cert", "MKN": "notary_masters", "PPDS": "residency"}
WHY = {"tidak punya properti siap huni di kota ini yang cukup untuk seluruh keluarga":
       "you have no property in this city that is ready to live in and big enough for the whole family",
       "tinggal dengan orang tua hanya bisa di kota asal (kota menengah) dan selama belum menikah":
       "living with parents is only possible in your hometown (mid-sized city) and while unmarried"}
AGG_LABELS = {"Menjual aset untuk menutup kekurangan kas": "Sold assets to cover cash shortfalls",
              "Memakai kartu kredit (bunga 21%/thn)": "Used credit card (interest 21%/yr)",
              "Terpaksa pinjol (bunga sesuai aturan OJK tahun itu)":
                  "Forced to borrow from an online lender (pinjol) (interest per that year's OJK rules)"}
FIXED_JOB = {"Dokter muda (koas)": "Junior doctor (clinical rotation, koas)", "Mahasiswa S2": "Master's student",
             "Peserta PPG": "Teacher certification (PPG) participant",
             "Mahasiswa M.Kn (kenotariatan)": "Master of Notary Law (M.Kn) student",
             "Residen PPDS (calon spesialis)": "Specialist resident (PPDS)", "Studi": "Studying",
             "Dokter internsip": "Intern doctor", "Menganggur / mencari kerja": "Unemployed / job hunting"}


def job_label_text(s):
    """Translate a job label (history `job`, CSV job column). Returns (text, ok)."""
    m = re.fullmatch(r"Mahasiswa (.+) tahun ke-(\d+)", s)
    if m and m.group(1) in MAJOR_LABELS:
        return f"{MAJOR_LABELS[m.group(1)]} student, year {m.group(2)}", True
    if s in FIXED_JOB:
        return FIXED_JOB[s], True
    if s in PRACTICE_LABELS:
        return PRACTICE_LABELS[s], True
    m = re.fullmatch(r"Wirausaha \((.+)\)", s)
    if m:
        return f"Self-employed ({vmap('business_field', m.group(1))})", True
    m = re.fullmatch(rf"(.+) — (.+) \(({CITY_ALT})\)", s)
    if m and m.group(2) in TRACK_LABELS:
        lv = LEVELS_BY_TRACK[m.group(2)].get(m.group(1), m.group(1))
        return f"{lv} — {TRACK_LABELS[m.group(2)]} ({CITY_LABELS[m.group(3)]})", True
    return s, False


def _all_old_job_labels():
    out = [f"Mahasiswa {m} tahun ke-{y}" for m in MAJOR_LABELS for y in range(1, 9)]
    out += list(FIXED_JOB) + list(PRACTICE_LABELS) + [f"Wirausaha ({b})" for b in V["business_field"]]
    for t, lvs in LEVELS_BY_TRACK.items():
        for lv in lvs:
            for c in CITY_LABELS:
                out.append(f"{lv} — {t} ({c})")
    return out


OLD_JOB_LABELS = _all_old_job_labels()
NEW_JOB_LABELS = {job_label_text(o)[0] for o in OLD_JOB_LABELS}
_TRUNC_CACHE = {}
AMBIGUOUS_JOBS = set()


def job_label_truncated(s, cap):
    """Translate a job label that may have been cut to `cap` characters; returns the new label cut to `cap`."""
    new, ok = job_label_text(s)
    if ok:
        return new[:cap]
    key = (s, cap)
    if key not in _TRUNC_CACHE:
        if any(n.startswith(s) for n in NEW_JOB_LABELS):        # already translated (possibly cut short)
            _TRUNC_CACHE[key] = s
        else:
            cands = sorted({job_label_text(o)[0][:cap] for o in OLD_JOB_LABELS if o[:cap] == s})
            if len(cands) == 1:
                _TRUNC_CACHE[key] = cands[0]
            elif cands:
                AMBIGUOUS_JOBS.add(s)
                _TRUNC_CACHE[key] = os.path.commonprefix(cands).rstrip(" (—")
            else:
                UNTRANSLATED[s] = UNTRANSLATED.get(s, 0) + 1
                _TRUNC_CACHE[key] = s
    return _TRUNC_CACHE[key]


def _ranks(s):
    return re.sub(r"(L\d{4}-\d+): peringkat (\d+) dari (\d+) pelamar untuk (\d+) kursi",
                  r"\1: ranked \2 of \3 applicants for \4 seats", s)


def _track_label(s):
    return TRACK_LABELS.get(s, s)


def _hl(s):
    return HOUSING_LABELS.get(s, V["dwelling"].get(s, s))


def _apart_why(s):
    m = re.fullmatch(r"Kamu pindah kerja ke (.+)", s)
    if m:
        return f"You moved for work to {CITY_LABELS.get(m[1], m[1])}"
    m = re.fullmatch(r"([A-Z][a-z]+) dimutasi/mendapat kerja di kota lain", s)
    if m:
        return f"{m[1]} was transferred / got a job in another city"
    return s


RP = r"(Rp-?[\d,]+(?:\.\d+)? mn)"
NAME = r"([A-Z][a-z]+)"


def _kpr_why(s):
    if s == "riwayat gagal bayar":
        return "history of default"
    if s == "tidak punya penghasilan tetap":
        return "no steady income"
    m = re.fullmatch(r"cicilan " + RP + r"/bln \(\+ cicilan lain " + RP + r"\) melebihi 35% penghasilan bersih rumah "
                     r"tangga \(" + RP + r"/bln\)", s)
    if m:
        return (f"installment {m[1]}/month (+ other installments {m[2]}) exceeds 35% of net household income "
                f"({m[3]}/month)")
    return s


def _masters(kind):
    return "master's" if kind == "S2" else "M.Kn"


EVENT_RULES = [
    (r"Anak ke-(\d+) lahir \((.+?)\); biaya persalinan " + RP + r"\.",
     lambda m: f"Child #{m[1]} born ({when(m[2])}); delivery cost {m[3]}."),
    (r"BERCERAI \((.+?)\); harta bersama dibagi dua\. Anak tetap ditanggung\.",
     lambda m: f"DIVORCED ({when(m[1])}); joint assets split in half. Children remain your responsibility."),
    (r"Belum bisa naik ke (.+): butuh sertifikat (.+)\.",
     lambda m: f"Cannot yet be promoted to {LEVEL_NAMES.get(m[1], m[1])}: requires certificate "
               f"{', '.join(vmap('cert', c) for c in m[2].split(', '))}."),
    (r"Belum lulus CPA \(butuh pengalaman >=2 thn dan persiapan\)\.",
     lambda m: "Did not pass the CPA yet (needs >=2 yrs of experience and preparation)."),
    (r"Berhenti dari pekerjaan \((.+)\)\.", lambda m: f"Left job ({REASONS.get(m[1], m[1])})."),
    (r"Bertemu pasangan: " + NAME + r" \(bekerja, penghasilan " + RP + r"/bln\)\.",
     lambda m: f"Met a partner: {m[1]} (employed, earning {m[2]}/month)."),
    (r"Bertemu pasangan: " + NAME + r" \((?:saat itu )?tidak bekerja\)\.",
     lambda m: f"Met a partner: {m[1]} (not working at the time)."),
    (r"DITERIMA KERJA \((.+?)\): (.+?) di (.+), (" + CITY_ALT + r"), gaji " + RP + r"/bln\.",
     lambda m: f"HIRED ({when(m[1])}): "
               f"{LEVEL_BY_TRACK.get(_track_label(m[3]), {}).get(m[2], LEVEL_NAMES.get(m[2], m[2]))} "
               f"at {_track_label(m[3])}, {CITY_LABELS[m[4]]}, salary {m[5]}/month."),
    (r"Disumpah menjadi ADVOKAT\.", lambda m: "Sworn in as an ADVOCATE."),
    (r"Diterima magang 3 bulan \(liburan semester\)\.", lambda m: "Accepted for a 3-month internship (semester break)."),
    (r"GAGAL BAYAR: utang menumpuk, akses kredit ditutup 5 tahun\.",
     lambda m: "DEFAULT: debts piled up, credit access closed for 5 years."),
    (r"Ikut PKPA dan mendaftar Ujian Profesi Advokat\.",
     lambda m: "Took the advocate training (PKPA) and registered for the Advocate Professional Exam (UPA)."),
    (r"Internsip selesai: resmi menjadi dokter \(STR\)\. Bisa melamar kerja/praktik/PPDS\.",
     lambda m: "Internship finished: officially a doctor (STR registration). You can apply for jobs/practice/PPDS."),
    (r"KENA PHK \((.+?)\) dari (.+); pesangon " + RP + r"\.",
     lambda m: f"LAID OFF ({when(m[1])}) from {_track_label(m[2])}; severance {m[3]}."),
    (r"LOLOS seleksi PPDS jalur (\w+)! Masa studi (\d+) tahun\.",
     lambda m: f"ACCEPTED into specialist residency (PPDS), {vmap('study_path', m[1])} track! Study length {m[2]} years."),
    (r"LOLOS seleksi PPPK guru! Mulai tahun depan sebagai guru PPPK\.( \(meninggalkan status honorer\))?",
     lambda m: "PASSED the PPPK teacher selection! Starting next year as a PPPK teacher."
               + (" (leaving honorary status)" if m[1] else "")),
    (r"LULUS S1 dengan IPK ([\d.]+)\. Untuk sementara pulang ke rumah orang tua\.",
     lambda m: f"GRADUATED with a bachelor's degree, GPA {m[1]}. Moving back to your parents' home for now."),
    (r"LULUS Ujian Profesi Advokat \(UPA\)\.", lambda m: "PASSED the Advocate Professional Exam (UPA)."),
    (r"LULUS sertifikasi CPA\.", lambda m: "PASSED the CPA certification."),
    (r"Lamaran awal tahun: (.*)", lambda m: "Start-of-year applications: " + _ranks(m[1])),
    (r"Pencarian kerja otomatis \(pertengahan tahun\): (.*)",
     lambda m: "Automatic job search (mid-year): " + _ranks(m[1])),
    (r"Lamaran magang tidak diterima\.", lambda m: "Internship application not accepted."),
    (r"Lolos seleksi PPG \(biaya ditanggung negara\), 1 tahun\.",
     lambda m: "Accepted into PPG (paid by the state), 1 year."),
    (r"Lolos seleksi PPG Dalam Jabatan \(biaya ditanggung negara\), 1 tahun sambil tetap mengajar\.",
     lambda m: "Accepted into in-service PPG (paid by the state), 1 year while still teaching."),
    (r"Lulus S\.Ked; mulai koas \(pendidikan profesi dokter\)\.",
     lambda m: "Graduated S.Ked (bachelor of medicine); started clinical rotation (koas)."),
    (r"Lulus profesi dokter; UKMPPD (lulus percobaan pertama|baru lulus setelah (\d+) bulan)\. Internsip 1 tahun di "
     r"(Jawa|luar Jawa), BBH " + RP + r"/bln\.",
     lambda m: "Graduated as a doctor; medical licensing exam (UKMPPD) "
               + ("passed on the first attempt" if m[2] is None else f"passed only after {m[2]} months")
               + f". 1-year internship {'in Java' if m[3] == 'Jawa' else 'outside Java'}, stipend (BBH) {m[4]}/month."),
    (r"MENIKAH dengan " + NAME + r" \(resepsi (\w+), total " + RP + r", bagianmu " + RP + r"\)\.",
     lambda m: f"MARRIED {m[1]} ({WEDDING.get(m[2], m[2])} reception, total {m[3]}, your share {m[4]})."),
    (r"MENIKAH dengan " + NAME + r" \(resepsi (\w+), " + RP + r"\)\.",
     lambda m: f"MARRIED {m[1]} ({WEDDING.get(m[2], m[2])} reception, {m[3]})."),
    (r"Membayar biaya pengobatan orang tua " + RP + r"\.", lambda m: f"Paid parents' medical bill of {m[1]}."),
    (r"Membeli (" + PROP_ALT + r") \((\w+), (\w+)\) di (" + CITY_ALT + r") seharga " + RP
     + r" \(DP (\d+)%, cicilan " + RP + r"/bln(, KPR syariah)?(?:; serah terima (\d{4}))?\)\.",
     lambda m: f"Bought a {PROPERTY_LABELS[m[1]]} ({vmap('condition', m[2])}, {vmap('zone', m[3])}) in "
               f"{CITY_LABELS[m[4]]} for {m[5]} (down payment {m[6]}%, installment {m[7]}/month"
               + (", sharia mortgage" if m[8] else "") + (f"; handover {m[9]}" if m[9] else "") + ")."),
    (r"Membeli (motor|mobil) seharga " + RP + r"( secara kredit)?\.",
     lambda m: f"Bought a {vmap('vehicle', m[1])} for {m[2]}{' on credit' if m[3] else ''}."),
    (r"Kredit (motor|mobil) ditolak\.", lambda m: f"Loan for {vmap('vehicle', m[1])} rejected."),
    (r"Memulai usaha (\w+) dengan modal " + RP + r" \((penuh waktu|sampingan)\)\.",
     lambda m: f"Started a business ({vmap('business_field', m[1])}) with capital {m[2]} "
               f"({'full-time' if m[3] == 'penuh waktu' else 'on the side'})."),
    (r"Menang undian/doorprize " + RP + r"!", lambda m: f"Won a lottery/door prize of {m[1]}!"),
    (r"Mendaftar seleksi PPPK guru\.", lambda m: "Registered for the PPPK teacher selection."),
    (r"Mendaftar ujian sertifikasi CPA\.", lambda m: "Registered for the CPA certification exam."),
    (r"Menerima warisan " + RP + r"\.", lambda m: f"Received an inheritance of {m[1]}."),
    (r"Menjual (\w+) senilai " + RP + r"\.", lambda m: f"Sold {ASSET_KEYS.get(m[1], m[1])} worth {m[2]}."),
    (r"Menjual (\w+) " + RP + r" untuk menutup kekurangan kas\.",
     lambda m: f"Sold {ASSET_KEYS.get(m[1], m[1])} {m[2]} to cover a cash shortfall."),
    (r"Memakai kartu kredit " + RP + r" \(bunga 21%/thn\)\.", lambda m: f"Used credit card {m[1]} (interest 21%/yr)."),
    (r"Terpaksa pinjol " + RP + r" \(bunga ~(\d+)%/thn\)\.",
     lambda m: f"Forced to borrow from an online lender (pinjol) {m[1]} (interest ~{m[2]}%/yr)."),
    (r"Kendaraan \((motor|mobil)\) dijual paksa\.",
     lambda m: f"Vehicle ({vmap('vehicle', m[1])}) sold under forced sale."),
    (r"NAIK JABATAN menjadi (.+)\.", lambda m: f"PROMOTED to {LEVEL_NAMES.get(m[1], m[1])}."),
    (r"Orang tua pensiun dan butuh bantuan rutin sekitar " + RP + r"/bln \(keputusan di laporan berikut\)\.",
     lambda m: f"Your parents retired and need regular support of about {m[1]}/month (decide in the next report)."),
    (r"Orang tua sakit; ada tagihan pengobatan " + RP + r" yang tidak ditanggung BPJS \(keputusan di laporan berikut\)\.",
     lambda m: f"A parent fell ill; there is a medical bill of {m[1]} not covered by BPJS (decide in the next report)."),
    (r"Pasanganmu \(" + NAME + r"\) kehilangan pekerjaan\.", lambda m: f"Your partner ({m[1]}) lost their job."),
    (NAME + r" kembali bekerja di kotamu; LDR selesai\.",
     lambda m: f"{m[1]} is working in your city again; the long-distance arrangement ends."),
    (r"Pindah ke properti milik sendiri #(\d+) di kota ini\.", lambda m: f"Moved into own property #{m[1]} in this city."),
    (r"Renovasi rumah #(\d+) " + RP + r" \(menambah nilai ±" + RP + r"\)\.",
     lambda m: f"Renovated house #{m[1]} for {m[2]} (adds about {m[3]} of value)."),
    (r"Rumah #(\d+) kebanjiran \((.+?)\); biaya perbaikan " + RP + r"\.",
     lambda m: f"House #{m[1]} was flooded ({when(m[2])}); repair cost {m[3]}."),
    (r"Rumah #(\d+) terjual; uang bersih setelah melunasi KPR " + RP + r"\.",
     lambda m: f"House #{m[1]} sold; net proceeds after paying off the mortgage {m[2]}."),
    (r"Rumah id (\S+) tidak ada\.", lambda m: f"House id {m[1]} does not exist."),
    (r"Rumah dijual paksa di bawah harga pasar\.", lambda m: "House sold under forced sale below market price."),
    (r"Sakit berat \((.+?)\); biaya total " + RP + r", ditanggung sendiri " + RP
     + r"( \(dibayar orang tua\))? \(sisanya BPJS\)\.",
     lambda m: f"Serious illness ({when(m[1])}); total cost {m[2]}, paid yourself {m[3]}"
               f"{' (paid by parents)' if m[4] else ''} (the rest by BPJS)."),
    (r"Saldo JHT " + RP + r" dicairkan\.", lambda m: f"JHT balance of {m[1]} withdrawn."),
    (r"Selesai PPG Dalam Jabatan; memperoleh sertifikat 'ppg' \(tunjangan profesi mulai berlaku\)\.",
     lambda m: "Completed in-service PPG; obtained certificate 'teacher_cert' (professional allowance now applies)."),
    (r"Selesai (S2|PPG|MKN|PPDS); memperoleh sertifikat/gelar '(\w+)'\.",
     lambda m: f"Finished {STUDY_KIND_UP[m[1]]}; obtained certificate/degree '{vmap('cert', m[2])}'."),
    (r"Semua lamaran awal tahun belum berhasil\.", lambda m: "None of the start-of-year applications succeeded."),
    (r"Tempat tinggal diganti otomatis ke (.+?): (.+)\.",
     lambda m: f"Dwelling automatically changed to {_hl(m[1])}: "
               + (WHY.get(m[2]) or re.sub(r"^(.+) terlalu sempit untuk (\d+) orang$",
                                          lambda k: f"{_hl(k[1])} is too small for {k[2]} people", m[2])) + "."),
    (r"Tertipu investasi bodong/penipuan online \((.+?)\); rugi " + RP + r"\.",
     lambda m: f"Scammed by a fake investment/online fraud ({when(m[1])}); lost {m[2]}."),
    (r"Tidak lolos seleksi PPDS \(jalur (\w+)\)\. Bisa mencoba lagi tahun depan\.",
     lambda m: f"Not accepted in the PPDS selection ({vmap('study_path', m[1])} track). You can try again next year."),
    (r"Tidak lolos seleksi PPG tahun ini\.", lambda m: "Not accepted in the PPG selection this year."),
    (r"Tidak lolos seleksi PPPK tahun ini\.", lambda m: "Did not pass the PPPK selection this year."),
    (r"Tidak lulus UPA tahun ini\.", lambda m: "Did not pass the UPA this year."),
    (r"USAHA (\w+) GAGAL & tutup \((.+?)\); modal hilang " + RP + r"\.",
     lambda m: f"BUSINESS {vmap('business_field', m[1])} FAILED and closed ({when(m[2])}); capital lost {m[3]}."),
    (r"BURNOUT \((.+?)\): tidak bisa bekerja (\d+) bulan\.( Kehilangan pekerjaan\.)?",
     lambda m: f"BURNOUT ({when(m[1])}): unable to work for {m[2]} months.{' Lost the job.' if m[3] else ''}"),
    (r"Klien utama luar negeri berhenti \((.+?)\); pendapatan freelance turun\.",
     lambda m: f"Main foreign client left ({when(m[1])}); freelance income drops."),
    (r"Usahamu mendapat momentum besar tahun ini \(pelanggan melonjak\)\.",
     lambda m: "Your business took off this year (customers surged)."),
    (r"Menutup usaha; aset usaha terjual " + RP + r"\.",
     lambda m: f"Closed the business; business assets sold for {m[1]}."),
    (r"Mulai (.+) penuh waktu\.", lambda m: f"Started full-time: {PRACTICE_LABELS.get(m[1], m[1])}."),
    (r"Mulai kuliah (S2|MKN) (\d+) tahun dengan beasiswa LPDP \(biaya \+ tunjangan hidup\)\.",
     lambda m: f"Started a {m[2]}-year {_masters(m[1])} degree with an LPDP scholarship (tuition + living allowance)."),
    (r"Mulai kuliah (S2|MKN) (\d+) tahun, biaya total " + RP + r"\.",
     lambda m: f"Started a {m[2]}-year {_masters(m[1])} degree, total cost {m[3]}."),
    (r"Pindah jurusan ke (.+); kuliah diulang dari tahun pertama \(biaya tambahan ditanggung sendiri\)\.",
     lambda m: f"Changed major to {MAJOR_LABELS.get(m[1], m[1])}; university restarts from year one "
               f"(extra cost paid yourself)."),
    (r"Biaya kuliah tahun ini dibayar sendiri \(tanggungan orang tua sudah habis\)\.",
     lambda m: "This year's tuition was paid yourself (parents' support has run out)."),
    (r"Belum lulus tepat waktu \(skripsi/tugas tertunda\); tambah 1 tahun\.",
     lambda m: "Did not graduate on time (thesis/coursework delayed); one more year."),
    (r"Mundur dari PPDS \(tekanan berat\)\.", lambda m: "Withdrew from PPDS (too much pressure)."),
    (r"Memenuhi syarat diangkat NOTARIS \(bisa membuka kantor notaris\)\.",
     lambda m: "Qualified to be appointed a NOTARY (can open a notary office)."),
    (r"Tidak menanggung biaya pengobatan orang tua \(ditanggung saudara/BPJS\); hubungan keluarga tegang\.",
     lambda m: "Did not cover parents' medical bill (paid by siblings/BPJS); family relations are strained."),
    (r"Mengambil KTA " + RP + r" \(bunga ~22%/thn\)\.",
     lambda m: f"Took a personal loan (KTA) of {m[1]} (interest ~22%/yr)."),
    (r"Refinancing/take over KPR rumah #(\d+): bunga tetap ([\d,]+)% selama (\d+) thn, biaya " + RP
     + r", cicilan baru " + RP + r"/bln\.",
     lambda m: f"Refinanced / took over the mortgage on house #{m[1]}: fixed rate {m[2].replace(',', '.')}% for "
               f"{m[3]} yrs, fee {m[4]}, new installment {m[5]}/month."),
    (r"Rumah subsidi FLPP #(\d+) tidak dihuni\. Aturan FLPP: wajib dihuni sendiri, tidak boleh disewakan; kalau kosong "
     r"12 bulan subsidi dicabut\.",
     lambda m: f"Subsidized FLPP house #{m[1]} is not occupied. FLPP rule: it must be owner-occupied and may not be "
               f"rented out; if empty for 12 months the subsidy is revoked."),
    (r"Subsidi FLPP rumah #(\d+) dicabut karena 12 bulan tidak dihuni: sisa KPR " + RP + r" kini berbunga komersial "
     r"mengambang \(BI-Rate \+ (\d+)%\)\. Rumah boleh disewakan\.",
     lambda m: f"FLPP subsidy on house #{m[1]} revoked after 12 months unoccupied: the remaining mortgage of {m[2]} "
               f"now carries a commercial floating rate (BI rate + {m[3]}%). The house may now be rented out."),
    (r"Properti #(\d+) \((" + PROP_ALT + r")\) siap huni/serah terima tahun depan\."
     r"( Proyeknya sempat mangkrak bertahun-tahun\.)?",
     lambda m: f"Property #{m[1]} ({PROPERTY_LABELS[m[2]]}) is ready / handed over next year."
               + (" The project was stalled for years." if m[3] else "")),
    (r"Developer properti #(\d+) bermasalah: proyek MANGKRAK, serah terima mundur ke (\d{4})\. "
     r"Cicilan KPR tetap jalan\.",
     lambda m: f"Developer of property #{m[1]} is in trouble: the project has STALLED, handover pushed back to "
               f"{m[2]}. Mortgage installments still run."),
    (r"(.+); kalian memilih LDR: " + NAME + r" tetap bekerja di kota lain \(biaya bolak-balik & tempat tinggal kedua, "
     r"stres naik\)\.",
     lambda m: f"{_apart_why(m[1])}; you chose a long-distance relationship: {m[2]} keeps working in another city "
               f"(commuting & second-home costs, more stress)."),
    (r"(.+); supaya tetap serumah, " + NAME + r" melepas pekerjaannya\.",
     lambda m: f"{_apart_why(m[1])}; to keep living together, {m[2]} gave up their job."),
    # decision errors
    (r"KPR ditolak bank: (.+)\.", lambda m: f"Mortgage (KPR) rejected by the bank: {_kpr_why(m[1])}."),
    (r"Properti: uang muka \+ biaya " + RP + r" tidak cukup \(dana likuid " + RP + r"\)\.",
     lambda m: f"Property: down payment + fees {m[1]} not affordable (liquid funds {m[2]})."),
    (r"Pernikahan \((\w+)\) ditunda: bagianmu " + RP + r" \(dari total " + RP + r"\), aset likuidmu hanya " + RP
     + r"\. Menabung dulu atau pilih resepsi lebih sederhana\.",
     lambda m: f"Wedding ({WEDDING.get(m[1], m[1])}) postponed: your share is {m[2]} (of a total {m[3]}), your liquid "
               f"assets are only {m[4]}. Save first or choose a simpler reception."),
    (r"Modal usaha harus antara Rp10 mn dan aset likuidmu \(" + RP + r"\)\.",
     lambda m: f"Business capital must be between Rp10 mn and your liquid assets ({m[1]})."),
    (r"Total poin waktu (\d+), bukan 100; dinormalisasi\.", lambda m: f"Time points total {m[1]}, not 100; normalized."),
    (r"Alokasi total (\d+)%, dinormalisasi ke 100%\.", lambda m: f"Allocation totals {m[1]}%, normalized to 100%."),
    (r"Lowongan (\S+) tidak ada/tidak bisa kamu lamar\.",
     lambda m: f"Opening {m[1]} does not exist / you cannot apply for it."),
    (r"Studi lanjut '(.*)' tidak dikenal\.", lambda m: f"Unknown further study '{m[1]}'."),
    (r"Kota '(.*)' tidak dikenal \(pilih jakarta/kota_menengah/daerah\)\.",
     lambda m: f"Unknown city '{m[1]}' (choose jakarta/mid_city/regional)."),
    (r"Hunian '(.*)' tidak dikenal \(pilih: .*\)\.",
     lambda m: f"Unknown dwelling '{m[1]}' (choose: {', '.join(V['dwelling'].values())})."),
    (r"Gaya hidup '(.*)' tidak dikenal\.", lambda m: f"Unknown lifestyle '{m[1]}'."),
    (r"pengeluaran\.(\w+) '(.*)' tidak dikenal \(pilih: (.*)\)\.",
     lambda m: f"spending.{K.get(m[1], m[1])} '{m[2]}' is unknown (choose: "
               f"{', '.join(V['food'].get(x, V['transport'].get(x, V['holiday'].get(x, x))) for x in m[3].split(', '))})."),
    (r"Instrumen tidak dikenal: (.*)\.", lambda m: f"Unknown instruments: {m[1]}."),
    (r"Refinancing: tidak ada KPR untuk rumah #(\S+)\.", lambda m: f"Refinancing: no mortgage for house #{m[1]}."),
    (r"Praktik (\w+) tidak sesuai jurusanmu\.",
     lambda m: f"Practice {vmap('practice', m[1])} does not match your major."),
    (r"Praktik (\w+) butuh sertifikat (\w+)\.",
     lambda m: f"Practice {vmap('practice', m[1])} requires certificate {vmap('cert', m[2])}."),
    (r"Jenis praktik '(.*)' tidak dikenal\.", lambda m: f"Unknown practice type '{m[1]}'."),
    (r"Bidang usaha '(.*)' tidak dikenal\.", lambda m: f"Unknown business field '{m[1]}'."),
    (r"Usaha (\w+) butuh sertifikat (\w+)\.",
     lambda m: f"Business {vmap('business_field', m[1])} requires certificate {vmap('cert', m[2])}."),
    (r"Pembelian '(.*)' tidak dikenal\.", lambda m: f"Unknown purchase '{vmap('purchase_kind', m[1])}'."),
]
FIXED_TEXT = {
    "Keputusan bukan objek JSON; semua dianggap tidak berubah.":
        "The decision is not a JSON object; everything is treated as unchanged.",
    "Masih kuliah/studi: lamaran kerja diabaikan (pakai `magang` untuk mahasiswa tahun ke-3+).":
        "Still studying: job applications ignored (use `internship` for 3rd-year+ students).",
    "Pindah jurusan hanya bisa di akhir tahun pertama kuliah S1.":
        "You can only change major at the end of the first year of a bachelor's degree.",
    "Zona harus pinggiran/pusat.": "Zone must be suburb/center.",
    "KTA ditolak: butuh pekerjaan tetap & riwayat kredit baik.":
        "Personal loan (KTA) rejected: requires a steady job & a good credit history.",
    "Refinancing ditolak: riwayat kredit buruk.": "Refinancing rejected: bad credit history.",
    "Renovasi: rumah_id/biaya tidak valid.": "Renovation: invalid house_id/cost.",
    "Rumah subsidi ditolak: penghasilan di atas batas FLPP atau sudah punya rumah.":
        "Subsidized house rejected: income above the FLPP limit or you already own a house.",
    "Rumah subsidi ditolak: FLPP wajib dihuni sendiri, jadi harus dibeli dengan `dihuni: true` di kota tempat "
    "tinggalmu sekarang.":
        "Subsidized house rejected: FLPP homes must be owner-occupied, so it must be bought with `occupy: true` in the "
        "city where you live now.",
    "Properti: tipe/kota/zona/kondisi tidak dikenal.": "Property: unknown type/city/zone/condition.",
    "Sedang kuliah/studi; studi lanjut belum bisa dimulai.": "Currently studying; further study cannot start yet.",
    "PKPA/UPA hanya untuk lulusan hukum.": "PKPA/UPA is only for law graduates.",
    "PKPA/UPA baru bisa setelah/menjelang lulus (tahun terakhir).":
        "PKPA/UPA is only possible after/close to graduating (final year).",
    "Ujian CPA ditujukan untuk lulusan akuntansi.": "The CPA exam is meant for accounting graduates.",
    "Seleksi PPPK guru butuh latar pendidikan/PPG.":
        "The PPPK teacher selection requires an education background/PPG.",
    "PPDS butuh status dokter (lulus internsip).":
        "Specialist residency (PPDS) requires doctor status (internship completed).",
    "PPG setelah lulus S1.": "PPG comes after the bachelor's degree.",
    "M.Kn butuh S1 hukum.": "M.Kn requires a law bachelor's degree.",
    "Usaha penuh belum bisa saat kuliah; pakai poin 'sampingan'.":
        "A full business is not possible while studying; use 'side_work' points.",
    "Notaris butuh M.Kn + magang 2 tahun + umur >=27 (sertifikat 'notaris').":
        "A notary needs an M.Kn + 2-year apprenticeship + age >=27 (certificate 'notary').",
    "Belum punya pasangan untuk menikah.": "You do not have a partner to marry yet.",
}

_COMPILED = [(re.compile(p), f) for p, f in EVENT_RULES]
UNTRANSLATED = {}
_ID_WORDS = re.compile(r"\b(dan|yang|tidak|dengan|tahun|bulan|jt|rumah|untuk|dari|seharga|kerja|lulus|Menjual)\b")


def event_text(s):
    """Translate one engine-generated event/note. Already-English text passes through unchanged."""
    if not isinstance(s, str):
        return s
    if s in FIXED_TEXT:
        return FIXED_TEXT[s]
    t = money(s)
    m = re.fullmatch(r"(.+) \((\d+)x sepanjang tahun\)\.", t)
    if m:
        lab = AGG_LABELS.get(m[1]) or re.sub(r"^Terpaksa pinjol \(bunga ~(\d+)%/thn\)$",
                                              r"Forced to borrow from an online lender (pinjol) (interest ~\1%/yr)", m[1])
        return f"{lab} ({m[2]}x during the year)."
    for rx, fn in _COMPILED:
        m = rx.fullmatch(t)
        if m:
            return fn(m)
    if _ID_WORDS.search(s):
        UNTRANSLATED[s] = UNTRANSLATED.get(s, 0) + 1
    return s


def job_text(s):
    new, ok = job_label_text(s)
    if not ok and s not in NEW_JOB_LABELS and not re.fullmatch(r".+ student, year \d+", s):
        UNTRANSLATED[s] = UNTRANSLATED.get(s, 0) + 1
    return new


# ---------------------------------------------------------------------------------------------------------------------
# JSON structures
def further_study(v):
    if isinstance(v, str) and v.startswith("pindah_jurusan:"):
        return "change_major:" + vmap("major", v.split(":", 1)[1])
    return vmap("further_study_option", v)


def property_type(v):
    return vmap("property_type", V["property_type_alias"].get(v, v)) if isinstance(v, str) else v


def m_buy(b):
    if not isinstance(b, dict):
        return b
    b = ren(b)
    if "kind" in b:
        b["kind"] = vmap("purchase_kind", b["kind"])
    if "type" in b:
        b["type"] = V["property_type"].get(b["type"], V["property_type_alias"].get(b["type"], b["type"]))
    if "city" in b:
        b["city"] = vmap("city", b["city"])
    if "zone" in b:
        b["zone"] = vmap("zone", b["zone"])
    if "condition" in b:
        b["condition"] = vmap("condition", b["condition"])
    return b


def m_decision(d):
    if not isinstance(d, dict):
        return d
    d = ren(d, {"menikah": "marry"})
    if isinstance(d.get("time"), dict):
        d["time"] = ren(d["time"])
    if isinstance(d.get("career"), dict):
        c = ren(d["career"])
        if "further_study" in c:
            c["further_study"] = further_study(c["further_study"])
        if "internship_location" in c:
            c["internship_location"] = vmap("internship_location", c["internship_location"])
        sb = c.get("start_business")
        if isinstance(sb, dict):
            sb = ren(sb)
            if "kind" in sb:
                sb["kind"] = vmap("start_business_kind", sb["kind"])
            if "field" in sb:
                sb["field"] = vmap("business_field", sb["field"])
            if "type" in sb:
                sb["type"] = vmap("practice", sb["type"])
            c["start_business"] = sb
        d["career"] = c
    if isinstance(d.get("residence"), dict):
        r = ren(d["residence"])
        for k, dom in (("city", "city"), ("dwelling", "dwelling"), ("zone", "zone")):
            if k in r:
                r[k] = vmap(dom, r[k])
        d["residence"] = r
    if "lifestyle" in d:
        d["lifestyle"] = vmap("lifestyle", d["lifestyle"])
    if isinstance(d.get("spending"), dict):
        s = ren(d["spending"])
        for k, dom in (("food", "food"), ("transport", "transport"), ("fun", "food"), ("holiday", "holiday")):
            if k in s:
                s[k] = vmap(dom, s[k])
        d["spending"] = s
    if isinstance(d.get("finance"), dict):
        f = ren(d["finance"])
        if isinstance(f.get("surplus_allocation"), dict):
            f["surplus_allocation"] = keymap(f["surplus_allocation"], ASSET_KEYS)
        if isinstance(f.get("sell"), dict):
            f["sell"] = keymap(f["sell"], ASSET_KEYS)
        if isinstance(f.get("buy"), list):
            f["buy"] = [m_buy(b) for b in f["buy"]]
        elif isinstance(f.get("buy"), dict):
            f["buy"] = m_buy(f["buy"])
        if isinstance(f.get("borrow"), dict):
            f["borrow"] = ren(f["borrow"])
        if isinstance(f.get("renovate"), dict):
            f["renovate"] = ren(f["renovate"])
        d["finance"] = f
    if isinstance(d.get("life"), dict):
        h = ren(d["life"], {"menikah": "marry"})
        if "marry" in h:
            h["marry"] = vmap("wedding", h["marry"])
        if "children_school" in h:
            h["children_school"] = vmap("school", h["children_school"])
        if "partner_job_elsewhere" in h:
            h["partner_job_elsewhere"] = vmap("partner_job_elsewhere", h["partner_job_elsewhere"])
        d["life"] = h
    return d


def m_persona(q):
    if not isinstance(q, dict):
        return q
    q = ren(q)
    if isinstance(q.get("name"), str):
        for a, b in V["persona_name_prefix"].items():
            if q["name"].startswith(a):
                q["name"] = b + q["name"][len(a):]
    if isinstance(q.get("allocation"), dict):
        q["allocation"] = keymap(q["allocation"], ASSET_KEYS)
    if isinstance(q.get("time"), dict):
        q["time"] = ren(q["time"])
    if "mobility" in q:
        q["mobility"] = vmap("mobility", q["mobility"])
    if "house_type" in q:
        q["house_type"] = property_type(q["house_type"])
    if isinstance(q.get("favorite_tracks"), list):
        q["favorite_tracks"] = [vmap("track", t) for t in q["favorite_tracks"]]
    return q


def m_rules(r):
    return ren(r) if isinstance(r, dict) else r


def m_house(h):
    h = ren(h, {"dihuni": "occupied"})
    h["type"] = property_type(h.get("type"))
    for k, dom in (("city", "city"), ("zone", "zone"), ("condition", "condition"), ("index", "property_index")):
        if k in h:
            h[k] = vmap(dom, h[k])
    return h


def m_fin(f):
    f = ren(f)
    for k in ("units", "cost_basis"):
        if isinstance(f.get(k), dict):
            f[k] = keymap(f[k], ASSET_KEYS)
    f["houses"] = [m_house(h) for h in f.get("houses", [])]
    f["vehicles"] = [dict(ren(v), kind=vmap("vehicle", ren(v).get("kind"))) for v in f.get("vehicles", [])]
    if isinstance(f.get("debt"), dict):
        u = ren(f["debt"])
        u["mortgage"] = [ren(k) for k in u.get("mortgage", [])]
        f["debt"] = u
    return f


def m_history(h):
    h = ren(h)
    h["status"] = vmap("status", h.get("status"))
    if isinstance(h.get("job"), str):
        h["job"] = job_text(h["job"])
    if isinstance(h.get("assets"), dict):
        h["assets"] = keymap(h["assets"], ASSET_VALUE_KEYS)
    if isinstance(h.get("attributes"), dict):
        h["attributes"] = ren(h["attributes"])
    if isinstance(h.get("family"), dict):
        h["family"] = ren(h["family"])
    if isinstance(h.get("events"), list):
        h["events"] = [event_text(e) for e in h["events"]]
    return h


def m_person(p):
    p = ren(p)
    for k, dom in (("major", "major"), ("status", "status"), ("lifestyle", "lifestyle"), ("city", "city")):
        if k in p:
            p[k] = vmap(dom, p[k])
    p["certs"] = [vmap("cert", c) for c in p.get("certs", [])]
    s = p.get("study")
    if isinstance(s, dict):
        s = ren(s)
        s["kind"] = vmap("study_kind", s.get("kind"))
        if "path" in s:
            s["path"] = vmap("study_path", s["path"])
        p["study"] = s
    if isinstance(p.get("job"), dict):
        j = dict(p["job"])
        j["track"] = vmap("track", j.get("track"))
        j["city"] = vmap("city", j.get("city"))
        p["job"] = j
    if isinstance(p.get("practice"), dict):
        p["practice"] = dict(p["practice"], kind=vmap("practice", p["practice"].get("kind")))
    if isinstance(p.get("business"), dict):
        b = ren(p["business"])
        b["field"] = vmap("business_field", b.get("field"))
        p["business"] = b
    if isinstance(p.get("spend"), dict):
        sp = ren(p["spend"])
        for k, dom in (("food", "food"), ("transport", "transport"), ("fun", "food"), ("holiday", "holiday")):
            if k in sp:
                sp[k] = vmap(dom, sp[k])
        p["spend"] = sp
    if isinstance(p.get("housing"), dict):
        hs = ren(p["housing"])
        if "dwelling" in hs:
            hs["dwelling"] = vmap("dwelling", hs["dwelling"])
        if "zone" in hs:
            hs["zone"] = vmap("zone", hs["zone"])
        p["housing"] = hs
    if isinstance(p.get("attr"), dict):
        p["attr"] = ren(p["attr"])
    if isinstance(p.get("fin"), dict):
        p["fin"] = m_fin(p["fin"])
    fam = p.get("family")
    if isinstance(fam, dict):
        fam = dict(fam)
        fam["school"] = vmap("school", fam.get("school"))
        if isinstance(fam.get("parents_need"), dict):
            fam["parents_need"] = dict(fam["parents_need"], type=vmap("parents_need_type", fam["parents_need"].get("type")))
        p["family"] = fam
    if isinstance(p.get("time"), dict):
        p["time"] = ren(p["time"])
    if isinstance(p.get("alloc"), dict):
        p["alloc"] = keymap(p["alloc"], ASSET_KEYS)
    if isinstance(p.get("flags"), dict):
        fl = ren(p["flags"])
        for k, dom in (("internship_location", "internship_location"), ("partner_job_elsewhere", "partner_job_elsewhere"),
                       ("prev_dwelling", "dwelling")):
            if k in fl:
                fl[k] = vmap(dom, fl[k])
        p["flags"] = fl
    for k in ("spend_detail", "last_spend_detail"):
        if isinstance(p.get(k), dict):
            p[k] = ren(p[k], {"sekolah_anak": "school"})
    for k in ("events", "decision_errors", "apply_notes"):
        if isinstance(p.get(k), list):
            p[k] = [event_text(e) for e in p[k]]
    p["history"] = [m_history(h) for h in p.get("history", [])]
    return p


def m_state(st):
    st = dict(st)
    if "rules" in st:
        st["rules"] = m_rules(st["rules"])
    eco = ren(st["eco"])
    for k in ("regime", "prev_regime"):
        if k in eco:
            eco[k] = vmap("regime", eco[k])
    if "online_loan_policy" in eco:
        eco["online_loan_policy"] = vmap("online_loan_policy", eco["online_loan_policy"])
    eco["prices"] = keymap(eco.get("prices", {}), ASSET_KEYS)
    hist = []
    for h in eco.get("history", []):
        h = ren(h)
        h["regime"] = vmap("regime", h.get("regime"))
        h["returns"] = keymap(h.get("returns", {}), ASSET_KEYS)
        hist.append(h)
    eco["history"] = hist
    st["eco"] = eco
    st["openings"] = [dict(o, track=vmap("track", o.get("track")), city=vmap("city", o.get("city")))
                      for o in st.get("openings", [])]
    st["people"] = {pid: m_person(p) for pid, p in st["people"].items()}
    if isinstance(st.get("bot_persona"), dict):
        st["bot_persona"] = {pid: m_persona(q) for pid, q in st["bot_persona"].items()}
    return st


# ---------------------------------------------------------------------------------------------------------------------
# CSV
WHATIF_MODE = {"batal": "cancel", "tunda": "delay", "batal (tidak menambah anak lagi)": "cancel (no more children)"}
WHATIF_RULES = [
    (r"melamar kerja \((\d+) lamaran\)", lambda m: f"applied for jobs ({m[1]} applications)"),
    (r"resign", lambda m: "resigned"),
    (r"studi lanjut \((.+)\)", lambda m: f"further study ({further_study(m[1])})"),
    (r"mulai usaha", lambda m: "started a business"),
    (r"tutup usaha", lambda m: "closed the business"),
    (r"beli \((.+)\)", lambda m: "bought (" + ", ".join(V["purchase_kind"].get(x, property_type(x))
                                                     for x in m[1].split(", ")) + ")"),
    (r"jual investasi \((.+)\)", lambda m: "sold investments (" + ", ".join(ASSET_KEYS.get(x, x)
                                                                         for x in m[1].split(", ")) + ")"),
    (r"ambil KTA", lambda m: "took a personal loan (KTA)"),
    (r"jual rumah", lambda m: "sold a house"),
    (r"refinance KPR", lambda m: "refinanced the mortgage"),
    (r"renovasi", lambda m: "renovated"),
    (r"menikah \(resepsi (\w+)\)", lambda m: f"married ({WEDDING.get(m[1], m[1])} reception)"),
    (r"mulai program anak", lambda m: "started trying for a child"),
    (r"menanggung biaya ortu", lambda m: "paid parents' medical bill"),
]


def whatif_label(s):
    m = re.fullmatch(r"(\d{4}): (.+) \| (.+)", s)
    if not m:
        return s
    yr, dec, mode = m.groups()
    for p, fn in WHATIF_RULES:
        mm = re.fullmatch(p, dec)
        if mm:
            dec = fn(mm)
            break
    return f"{yr}: {dec} | {WHATIF_MODE.get(mode, mode)}"


def rewrite_csv(path, colmap, values=None, dry=False):
    """Rename columns (duplicates allowed) and map values per (new) column name. Keeps line endings."""
    raw = open(path, "rb").read()
    nl = "\r\n" if b"\r\n" in raw[:4096] else "\n"
    rows = list(csv.reader(io.StringIO(raw.decode("utf-8"), newline="")))
    if not rows:
        return False
    head = [colmap.get(c, c) for c in rows[0]]
    values = values or {}
    idx = [(i, values[c]) for i, c in enumerate(head) if c in values]
    out = [head]
    for r in rows[1:]:
        r = list(r)
        for i, fn in idx:
            if i < len(r):
                r[i] = fn(r[i])
        out.append(r)
    buf = io.StringIO(newline="")
    csv.writer(buf, lineterminator=nl).writerows(out)
    new = buf.getvalue().encode("utf-8")
    if new != raw:
        if not dry:
            open(path, "wb").write(new)
        return True
    return False


def major_label_value(v):
    return MAJOR_LABELS.get(v, v)


# ---------------------------------------------------------------------------------------------------------------------
# files
def write_json(path, obj, original_text, dry):
    """Write JSON in the same layout style as the original file (indent detected)."""
    if original_text.lstrip().startswith("{\n") or "\n " in original_text[:200]:
        m = re.search(r"\n( +)\S", original_text)
        indent = len(m.group(1)) if m else 1
        txt = json.dumps(obj, ensure_ascii=False, indent=indent)
    else:
        txt = json.dumps(obj, ensure_ascii=False)
    if original_text.endswith("\n") and not txt.endswith("\n"):
        txt += "\n"
    if txt != original_text:
        if not dry:
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(txt)
        return True
    return False


def load_text(path):
    with open(path, encoding="utf-8", newline="") as fh:
        return fh.read()


def git_tracked(root, path):
    r = subprocess.run(["git", "ls-files", "--error-unmatch", os.path.relpath(path, root)], cwd=root,
                       capture_output=True, text=True)
    return r.returncode == 0


def move(root, old, new, dry, log):
    o, n = os.path.join(root, old), os.path.join(root, new)
    if not os.path.exists(o) or os.path.exists(n):
        return
    log.append(f"rename {old} -> {new}")
    if dry:
        return
    os.makedirs(os.path.dirname(n), exist_ok=True)
    if git_tracked(root, o):
        subprocess.run(["git", "mv", os.path.relpath(o, root), os.path.relpath(n, root)], cwd=root, check=True)
    else:
        os.rename(o, n)


AGENTS_TXT = [
    (r"^# generasi (\d+) \(mulai (\d{4})\)$", r"# generation \1 (from \2)"),
    (r"^# generasi (\d+) \(mulai (\d{4}); setelah koreksi gender & pasangan lawan jenis\)$",
     r"# generation \1 (from \2; after the gender & opposite-sex partner correction)"),
    (r"^# generasi (\d+) \((\d{4}–\d{4})\)(.*)$", r"# generation \1 (\2)\3"),
    (r"^# pengatur: id subagent per orang \((.+)\)$", r"# orchestrator: subagent id per person (\1)"),
    (r"^# (run\d+), seed (\d+) \(dunia median dari (\d+) dunia Monte Carlo\)\. Semua aturan baru berlaku sejak awal\.$",
     r"# \1, seed \2 (the median world of \3 Monte Carlo worlds). All new rules apply from the start."),
]


def main():
    ap = argparse.ArgumentParser(description="Migrate lifesim data from Indonesian to English keys/values (idempotent).")
    ap.add_argument("--root", default=ROOT)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    root, dry = os.path.abspath(a.root), a.dry_run
    log = []
    # 1. renames first, so later steps use the new names
    renames = [(o, n) for o, n in G["files"].items() if not o.startswith("<") and " " not in o]
    for o, n in sorted(renames, key=lambda t: t[0].endswith("/")):          # files before directories
        if o.endswith("/"):
            continue
        move(root, o, n, dry, log)
    for o, n in renames:
        if o.endswith("/"):
            od, nd = os.path.join(root, o), os.path.join(root, n)
            if os.path.isdir(od):
                for f in sorted(os.listdir(od)):
                    move(root, os.path.join(o, f), os.path.join(n, f), dry, log)
                if not dry and not os.listdir(od):
                    os.rmdir(od)
    for run in glob.glob(os.path.join(root, "runs", "*")):
        move(root, os.path.relpath(os.path.join(run, "kekayaan_harian.html"), root),
             os.path.relpath(os.path.join(run, "daily_wealth.html"), root), dry, log)
    # monthly npz written before the old CSV paths moved under the new directory
    npz_old = os.path.join(root, "runs", "mc_monthly", "bulanan.npz")
    npz = os.path.join(root, "runs", "mc_monthly", "monthly.npz")
    if os.path.exists(npz_old) and not os.path.exists(npz):
        move(root, os.path.relpath(npz_old, root), os.path.relpath(npz, root), dry, log)
    changed = 0
    # 2. decisions
    for path in glob.glob(os.path.join(root, "runs", "*", "decisions", "*", "*.json")):
        txt = load_text(path)
        try:
            obj = json.loads(txt)
        except ValueError:
            log.append(f"skip broken JSON {path}")
            continue
        changed += write_json(path, m_decision(obj), txt, dry)
    # 3. states
    for path in glob.glob(os.path.join(root, "runs", "*", "state.json")):
        txt = load_text(path)
        changed += write_json(path, m_state(json.loads(txt)), txt, dry)
    # 4. bot_compare.json
    for path in glob.glob(os.path.join(root, "runs", "*", "bot_compare.json")):
        txt = load_text(path)
        obj = json.loads(txt)
        if isinstance(obj.get("mc"), dict):
            obj["mc"] = {vmap("major", k): v for k, v in obj["mc"].items()}
        changed += write_json(path, obj, txt, dry)
    # 5. personas & configs
    p = os.path.join(root, "runs", "mc_player", "clones.json")
    if os.path.exists(p):
        txt = load_text(p)
        obj = {run: {pid: m_persona(q) for pid, q in cl.items()} for run, cl in json.loads(txt).items()}
        changed += write_json(p, obj, txt, dry)
    p = os.path.join(root, "runs", "mc_jitter", "variants.json")
    if os.path.exists(p):
        txt = load_text(p)
        obj = {run: [{pid: m_persona(q) for pid, q in v.items()} for v in vs] for run, vs in json.loads(txt).items()}
        changed += write_json(p, obj, txt, dry)
    for p in glob.glob(os.path.join(root, "runs", "mc*", "config.json")):
        txt = load_text(p)
        obj = json.loads(txt)
        if "rules" in obj:
            obj["rules"] = m_rules(obj["rules"])
        if isinstance(obj.get("runs"), dict):
            obj["runs"] = {r: dict(v, rules=m_rules(v.get("rules"))) for r, v in obj["runs"].items()}
        changed += write_json(p, obj, txt, dry)
    # 6. CSVs
    cc = G["csv_columns"]
    for p in glob.glob(os.path.join(root, "runs", "*", "daily_wealth.csv")):
        changed += rewrite_csv(p, cc["runs/run*/daily_wealth.csv"], dry=dry)
    p = os.path.join(root, "runs", "mc2", "results.csv")
    if os.path.exists(p):
        changed += rewrite_csv(p, cc["runs/mc2/results.csv"], {
            "major": lambda v: vmap("major", v), "city": lambda v: vmap("city", v),
            "job": lambda v: job_label_truncated(v, 60)}, dry)
    for p in (os.path.join(root, "runs", "mc_player", "results.csv"), os.path.join(root, "runs", "mc_jitter", "results.csv")):
        if os.path.exists(p):
            changed += rewrite_csv(p, cc["runs/mc_player/results.csv, runs/mc_jitter/results.csv"], {
                "major": lambda v: vmap("major", v), "job": lambda v: job_label_truncated(v, 70)}, dry)
    p = os.path.join(root, "runs", "whatif", "results.csv")
    if os.path.exists(p):
        changed += rewrite_csv(p, cc["runs/whatif/results.csv"], {
            "kind": lambda v: vmap("whatif_kind", v), "label": whatif_label}, dry)
    for name in ("monthly_wealth_by_major.csv", "monthly_wealth_by_style.csv", "major_ranking.csv"):
        p = os.path.join(root, "runs", "mc_monthly", name)
        if os.path.exists(p):
            changed += rewrite_csv(p, cc[f"runs/mc_monthly/{name}"], {"major": major_label_value}, dry)
    # 7. npz key
    if os.path.exists(npz):
        import numpy as np
        z = np.load(npz)
        if "gaya" in z.files:
            arrs = {("style" if k == "gaya" else k): z[k] for k in z.files}
            z.close()
            if not dry:
                np.savez_compressed(npz, **arrs)
            changed += 1
    # 8. agents.txt comments
    for p in glob.glob(os.path.join(root, "runs", "*", "agents.txt")):
        txt = load_text(p)
        lines = txt.split("\n")
        for i, ln in enumerate(lines):
            for rx, rep in AGENTS_TXT:
                ln = re.sub(rx, rep, ln.rstrip("\r")) + ("\r" if ln.endswith("\r") else "")
            lines[i] = ln
        new = "\n".join(lines)
        if new != txt:
            changed += 1
            if not dry:
                with open(p, "w", encoding="utf-8", newline="") as fh:
                    fh.write(new)
    for x in log:
        print(x)
    print(f"{changed} files changed{' (dry run)' if dry else ''}")
    if AMBIGUOUS_JOBS:
        print(f"{len(AMBIGUOUS_JOBS)} truncated job labels matched several old labels (common prefix used)")
    if UNTRANSLATED:
        print(f"{len(UNTRANSLATED)} text values left untranslated (old engine versions?):")
        for s, n in sorted(UNTRANSLATED.items(), key=lambda t: -t[1])[:40]:
            print(f"  {n:4d}  {s[:150]}")


if __name__ == "__main__":
    main()
