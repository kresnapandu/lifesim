"""State orang, validasi keputusan, dan pembaruan atribut tahunan."""
import copy
import math

from . import params as P
from . import living as L
from .careers import TRACK
from .finance import new_finance

TIME_KEYS = ("kerja_utama", "belajar_skill", "bahasa_inggris", "sampingan", "jaringan", "istirahat_keluarga")
ALLOC_KEYS = ("tunai", "deposito", "sbn", "rdpt", "saham", "emas", "bitcoin", "pelunasan_utang")
STUDY_OPTIONS = ("s2", "ppg", "advokat", "cpa", "mkn", "ppds_universitas", "ppds_rs", "seleksi_pppk")
LIFESTYLES = ("hemat", "nyaman", "mewah", "sangat_mewah")
WORK_CITIES = ("jakarta", "kota_menengah", "daerah")

BUSINESS_FIELDS = {
    "software_house": {"major": "informatika"},
    "klinik_pratama": {"major": "kedokteran", "req": "dokter"},
    "jasa_akuntansi_pajak": {"major": "akuntansi"},
    "kontraktor_kecil": {"major": "sipil"},
    "firma_hukum": {"major": "hukum", "req": "advokat"},
    "studio_desain": {"major": "dkv"},
    "bimbel": {"major": "pendidikan"},
    "dagang_ritel": {"major": "manajemen"},
    "kuliner": {"major": "manajemen"},
    "toko_online": {"major": "manajemen"},
}

DEFAULT_TIME_STUDENT = {"kerja_utama": 55, "belajar_skill": 10, "bahasa_inggris": 10, "sampingan": 5,
                        "jaringan": 10, "istirahat_keluarga": 10}
DEFAULT_TIME_WORK = {"kerja_utama": 65, "belajar_skill": 10, "bahasa_inggris": 5, "sampingan": 0,
                     "jaringan": 5, "istirahat_keluarga": 15}


def new_person(pid, name, major):
    study_years = P.STUDY_YEARS.get(major, P.DEFAULT_STUDY_YEARS)
    return {
        "id": pid, "name": name, "major": major, "age": 18,
        "status": "kuliah",
        "study": {"kind": "s1", "year": 1, "total": study_years, "funded_left": study_years + 1,
                  "delayed": False},
        "job": None, "practice": None, "business": None,
        "city": "yogyakarta", "with_parents": False, "lifestyle": "hemat",
        "spend": L.default_spend("hemat"), "housing": {"hunian": "kos_murah", "zona": "pinggiran"},
        "ipk": None, "ipk_hist": [], "pengalaman": 0.0, "law_exp": 0.0, "certs": [],
        "attr": copy.deepcopy(P.START["atribut"]),
        "fin": new_finance(P.START["tabungan"]),
        "family": {"partner": None, "married": False, "children": [], "school": "negeri",
                   "parents_need": None, "parents_support": 0.0, "pending_parent_bill": 0.0},
        "time": dict(DEFAULT_TIME_STUDENT), "lembur": 0,
        "alloc": {"tunai": 20, "deposito": 50, "sbn": 0, "rdpt": 0, "saham": 20, "emas": 10, "bitcoin": 0,
                  "pelunasan_utang": 0},
        "emergency_months": 3,
        "auto_search": True,
        "flags": {"upa": False, "mkn_done_turn": None, "stress_high_years": 0, "burnout_until_day": -1,
                  "search_rounds_failed": 0, "magang": False, "internsip_lokasi": "jawa"},
        "family_paid_education": 0.0,
        "unemployed_years": 0,
        "events": [],              # peristiwa giliran ini (untuk laporan berikutnya)
        "decision_errors": [],
        "history": [],
        "journal": [],
        "income_year": 0.0, "spend_year": 0.0, "months_worked": 0.0,
        "next_house_id": 1,
    }


def is_student(p):
    return p["status"] in ("kuliah", "koas", "studi")


def household_size_label(p):
    fam = p["family"]
    if fam["married"]:
        return f"menikah, {len(fam['children'])} anak"
    return "lajang"


# ---------------------------------------------------------------- validasi keputusan
def _num(x, default, lo=None, hi=None):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return default
    if lo is not None:
        v = max(lo, v)
    if hi is not None:
        v = min(hi, v)
    return v


def normalize_decision(p, d, visible_ids, errors):
    """Ubah JSON agent jadi keputusan bersih. Kesalahan dicatat; bagian tidak valid = tidak berubah."""
    out = {}
    if not isinstance(d, dict):
        errors.append("Keputusan bukan objek JSON; semua dianggap tidak berubah.")
        d = {}
    # waktu
    w = d.get("waktu") or {}
    t = {k: _num(w.get(k), p["time"].get(k, 0), 0, 100) for k in TIME_KEYS}
    tot = sum(t.values())
    if tot <= 0:
        t, tot = dict(p["time"]), 100
    if abs(tot - 100) > 1:
        errors.append(f"Total poin waktu {tot:.0f}, bukan 100; dinormalisasi.")
    out["time"] = {k: v * 100 / tot for k, v in t.items()}
    out["lembur"] = _num(w.get("lembur"), p["lembur"], 0, 30)

    k = d.get("karier") or {}
    lamar = k.get("lamar") or []
    if not isinstance(lamar, list):
        lamar = [lamar]
    if lamar and is_student(p):
        errors.append("Masih kuliah/studi: lamaran kerja diabaikan (pakai `magang` untuk mahasiswa tahun ke-3+).")
        lamar = []
    clean = []
    for x in lamar[:5]:
        if x in visible_ids:
            clean.append(x)
        else:
            errors.append(f"Lowongan {x} tidak ada/tidak bisa kamu lamar.")
    out["lamar"] = clean
    out["resign"] = bool(k.get("resign", False))
    st = k.get("studi_lanjut")
    if isinstance(st, str) and st.startswith("pindah_jurusan:"):
        maj = st.split(":", 1)[1]
        if maj in P.MAJOR_LABEL and p["status"] == "kuliah" and p["study"]["year"] == 1 and p["study"]["kind"] == "s1":
            out["pindah_jurusan"] = maj
        else:
            errors.append("Pindah jurusan hanya bisa di akhir tahun pertama kuliah S1.")
        st = None
    if st not in (None, "", *STUDY_OPTIONS):
        errors.append(f"Studi lanjut '{st}' tidak dikenal.")
        st = None
    out["studi"] = st or None
    out["magang"] = bool(k.get("magang", False))
    out["tutup_usaha"] = bool(k.get("tutup_usaha", False))
    out["usaha"] = k.get("mulai_usaha") if isinstance(k.get("mulai_usaha"), dict) else None
    loc = k.get("internsip_lokasi")
    if loc in ("jawa", "luar_jawa"):
        p["flags"]["internsip_lokasi"] = loc
    if "cari_kerja_otomatis" in k:
        p["auto_search"] = bool(k["cari_kerja_otomatis"])

    tt = d.get("tempat_tinggal") or {}
    city = tt.get("kota")
    out["city"] = city if city in WORK_CITIES else None
    if city and city not in WORK_CITIES:
        errors.append(f"Kota '{city}' tidak dikenal (pilih jakarta/kota_menengah/daerah).")
    hs = {}
    hun = tt.get("hunian")
    if tt.get("dengan_ortu") is True and not hun:
        hun = "dengan_ortu"
    if hun:
        if hun in L.HOUSING_KINDS:
            hs["hunian"] = hun
        else:
            errors.append(f"Hunian '{hun}' tidak dikenal (pilih: {', '.join(L.HOUSING_KINDS)}).")
    if tt.get("zona"):
        if tt["zona"] in L.ZONES:
            hs["zona"] = tt["zona"]
        else:
            errors.append("Zona harus pinggiran/pusat.")
    out["housing"] = hs

    gh = d.get("gaya_hidup")
    out["lifestyle"] = gh if gh in LIFESTYLES else p["lifestyle"]
    if gh and gh not in LIFESTYLES:
        errors.append(f"Gaya hidup '{gh}' tidak dikenal.")
    spend = dict(p.get("spend") or L.default_spend(out["lifestyle"]))
    if out["lifestyle"] != p["lifestyle"]:
        pr = P.PRESETS[out["lifestyle"]]
        for kk in ("makan", "transport", "hiburan", "liburan"):
            spend[kk] = pr[kk]
        if not hs.get("hunian"):
            cur = p.get("housing", {}).get("hunian")
            if cur not in ("rumah_sendiri", "dengan_ortu"):
                married = p["family"]["married"] or bool(p["family"]["children"])
                hs["hunian"] = pr["keluarga"] if married else pr["lajang"]
    pg = d.get("pengeluaran") or {}
    if isinstance(pg, dict):
        choices = {"makan": L.FOOD_LEVELS, "transport": L.TRANSPORT_KINDS, "hiburan": L.FUN_LEVELS,
                   "liburan": L.HOLIDAY_KINDS}
        for kk, opts in choices.items():
            v = pg.get(kk)
            if v is None:
                continue
            if v in opts:
                spend[kk] = v
            else:
                errors.append(f"pengeluaran.{kk} '{v}' tidak dikenal (pilih: {', '.join(opts)}).")
        for kk in ("mudik", "art", "asuransi_swasta", "zakat"):
            if kk in pg:
                spend[kk] = bool(pg[kk])
        if "bpjs_kelas" in pg:
            spend["bpjs_kelas"] = int(_num(pg["bpjs_kelas"], 3, 1, 3))
        if "sedekah_persen" in pg:
            spend["sedekah_persen"] = _num(pg["sedekah_persen"], 0, 0, 30)
    out["spend"] = spend

    f = d.get("keuangan") or {}
    out["emergency_months"] = _num(f.get("dana_darurat_bulan"), p["emergency_months"], 0, 60)
    a = f.get("alokasi_sisa")
    if isinstance(a, dict):
        alloc = {kk: _num(a.get(kk), 0, 0, 100) for kk in ALLOC_KEYS}
        s = sum(alloc.values())
        unknown = [kk for kk in a if kk not in ALLOC_KEYS]
        if unknown:
            errors.append(f"Instrumen tidak dikenal: {unknown}.")
        if s <= 0:
            out["alloc"] = dict(p["alloc"])
        else:
            if abs(s - 100) > 1:
                errors.append(f"Alokasi total {s:.0f}%, dinormalisasi ke 100%.")
            out["alloc"] = {kk: v * 100 / s for kk, v in alloc.items()}
    else:
        out["alloc"] = dict(p["alloc"])
    jual = f.get("jual") or {}
    # nilai ≤100 = persen kepemilikan; >100 = nominal rupiah
    out["jual"] = {kk: _num(v, 0, 0, 1e15) for kk, v in jual.items()
                   if kk in ("deposito", "sbn", "rdpt", "saham", "emas", "bitcoin")} if isinstance(jual, dict) else {}
    beli = f.get("beli") or []
    if isinstance(beli, dict):
        beli = [beli]
    out["beli"] = [b for b in beli if isinstance(b, dict)][:3]
    pj = f.get("pinjam") or {}
    out["kta"] = _num(pj.get("kta") if isinstance(pj, dict) else 0, 0, 0)
    jr = f.get("jual_rumah") or []
    out["jual_rumah"] = jr if isinstance(jr, list) else [jr]
    rf = f.get("refinance_kpr") or []
    out["refinance"] = rf if isinstance(rf, list) else [rf]
    rv = f.get("renovasi")
    out["renovasi"] = rv if isinstance(rv, dict) and rv.get("rumah_id") is not None else None

    h = d.get("hidup") or {}
    out["cari_pasangan"] = bool(h.get("cari_pasangan", False))
    m = h.get("menikah")
    out["menikah"] = m if m in P.BIG_COSTS["nikah"] else None
    out["coba_anak"] = bool(h.get("coba_anak", False))
    plk = h.get("pasangan_luar_kota")
    out["pasangan_luar_kota"] = plk if plk in ("serumah", "ldr") else p["flags"].get("pasangan_luar_kota", "serumah")
    sk = h.get("sekolah_anak")
    if sk in ("negeri", "swasta"):
        p["family"]["school"] = sk
    out["bantu_ortu"] = _num(h.get("bantu_ortu_per_bulan"), p["family"]["parents_support"], 0)
    out["bayar_biaya_ortu"] = bool(h.get("bayar_biaya_ortu", False))
    out["jurnal"] = str(d.get("jurnal", ""))[:1500]
    return out


# ---------------------------------------------------------------- atribut tahunan
def clip(x, lo=0.0, hi=100.0):
    return max(lo, min(hi, x))


def expected_skill(level):
    return 50 + 9 * level


def update_attributes(p, ctx):
    """ctx: dict hasil tahun berjalan (employed_months, field_match, debt_stress, dll)."""
    a, t = p["attr"], p["time"]
    student = ctx["was_student"]
    working = ctx["months_worked"] > 0
    field = ctx["field_match"]
    # skill inti
    gain = (0.20 if student else (0.08 if field else 0.03)) * t["kerja_utama"] + 0.25 * t["belajar_skill"]
    if p["major"] in ("informatika", "dkv", "sipil", "akuntansi") and not student:
        gain += 0.05 * t["sampingan"]
    gain *= max(0.0, 1 - a["skill_inti"] / 100)   # makin ahli makin lambat naik
    if not student and not working and t["belajar_skill"] < 10:
        gain -= 3
    if ctx.get("ppds"):
        gain += 6
    a["skill_inti"] = clip(a["skill_inti"] + gain)
    # jaringan
    a["jaringan"] = clip(a["jaringan"] + 0.45 * t["jaringan"] + (2 if working else 0) - 1.5
                         - (a["jaringan"] * 0.3 if ctx.get("moved_city") else 0))
    a["bahasa_inggris"] = clip(a["bahasa_inggris"] + 0.6 * t["bahasa_inggris"] * (1 - a["bahasa_inggris"] / 120))
    port_gain = 0.3 * t["sampingan"] + (0.06 * t["kerja_utama"] if p["major"] in ("dkv", "informatika") and working else 0)
    if student and p["major"] in ("dkv", "informatika"):
        port_gain += 0.05 * t["kerja_utama"]
    a["portofolio"] = clip(a["portofolio"] + port_gain * (1 - a["portofolio"] / 100) - 1.5)
    # stres
    load = t["kerja_utama"] + 2 * p["lembur"] + 0.5 * t["sampingan"]
    target = 20 + 0.45 * (load - 60) - 0.6 * (t["istirahat_keluarga"] - 10)
    target += ctx.get("job_stress", 0) + ctx.get("money_stress", 0) + ctx.get("event_stress", 0) + ctx.get("comfort_stress", 0)
    if ctx.get("unemployed_months", 0) >= 6:
        target += 15
    a["stres"] = clip(0.5 * a["stres"] + 0.5 * clip(target))
    # kesehatan
    dh = 0.15 * (t["istirahat_keluarga"] - 10) - max(0.0, a["stres"] - 55) * 0.25 - (0.5 if p["age"] >= 30 else 0)
    dh -= ctx.get("sick_hit", 0)
    dh += ctx.get("comfort_health", 0)
    a["kesehatan"] = clip(a["kesehatan"] + dh + (1.5 if a["kesehatan"] < 70 and a["stres"] < 50 else 0))
    # kebahagiaan
    fam = p["family"]
    hp = 50.0
    hp += ctx.get("comfort_happy", 0)
    hp += 6 if fam["married"] else (2 if fam["partner"] else 0)
    hp += 4 * min(2, len(fam["children"]))
    hp += 6 if field and working else 0
    hp -= 15 if ctx.get("unemployed_months", 0) >= 6 else 0
    hp -= 0.35 * (a["stres"] - 40)
    hp += 0.2 * (a["kesehatan"] - 75)
    hp += 5 if ctx.get("emergency_ok") else -5
    hp -= 15 if ctx.get("defaulted") else 0
    hp += ctx.get("event_happy", 0)
    hp += ctx.get("social_rank_bonus", 0)
    if p["with_parents"] and p["age"] >= 25:
        hp -= 5
    if ctx.get("soft_happy"):
        hp = soft_ceiling(hp)
    a["kebahagiaan"] = clip(0.5 * a["kebahagiaan"] + 0.5 * clip(hp))


def soft_ceiling(x, knee=70.0, room=30.0):
    """Di bawah `knee` tetap; di atasnya makin sulit naik dan tidak pernah mencapai 100 (mentah 100 -> 89, 112 -> 92)."""
    return x if x <= knee else knee + room * (1 - math.exp(-(x - knee) / room))


def job_stress(p):
    j = p["job"]
    if p["status"] == "koas":
        return 12
    if p["status"] == "studi" and p["study"]["kind"] == "ppds":
        return 20
    if not j:
        return 0
    t = TRACK[j["track"]]
    s = {"startup": 6, "firma": 8, "rs": 8, "korporat": 4, "bumn": 2, "pns": 0, "remote": 3, "sekolah": 2}[t.employer]
    if t.id == "ak_big4" and j["level"] <= 2:
        s += 8
    if t.id == "hk_firma_top":
        s += 8
    if t.id.startswith("sp_kontraktor"):
        s += 4
    return s
