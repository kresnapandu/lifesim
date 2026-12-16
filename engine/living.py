"""Biaya hidup per pos & tempat tinggal (v0.3).

Semua angka parameter dalam juta rupiah harga 2026 (lihat params.py); fungsi di sini mengembalikan rupiah nominal
tahun berjalan (dikali indeks harga konsumen `cpi`).
"""
from . import params as P

JT = 1e6
FOOD_LEVELS = tuple(P.FOOD)
FUN_LEVELS = ("hemat", "nyaman", "mewah", "sangat_mewah")
TRANSPORT_KINDS = tuple(P.TRANSPORT)
HOLIDAY_KINDS = tuple(P.HOLIDAY_PER_PERSON)
HOUSING_KINDS = tuple(P.HOUSING_RENT)
ZONES = ("pinggiran", "pusat")
YOGYA_MULT = 0.85          # Yogyakarta lebih murah dari kota menengah lain [DATA SBH: Yogya termasuk termurah di Jawa]


def default_spend(level="hemat"):
    pr = P.PRESETS[level]
    return {"makan": pr["makan"], "transport": pr["transport"], "hiburan": pr["hiburan"],
            "liburan": pr["liburan"], "mudik": True, "art": False, "asuransi_swasta": False,
            "bpjs_kelas": 3 if level == "hemat" else 2, "zakat": True, "sedekah_persen": 1.0}


def tier(city):
    return P.CITY_TIER.get(city, 1)


def cmult(city):
    return YOGYA_MULT if city == "yogyakarta" else 1.0


def household(p):
    fam = p["family"]
    turn = p["age"] - 18
    kids = [turn - b for b in fam["children"]]
    adults = 2 if fam["married"] else 1
    return adults, kids


def owned_home_in_city(p, size=1):
    """Properti milik sendiri yang siap huni di kota sekarang dan cukup untuk anggota keluarga (yang terbesar dulu)."""
    ok = [h for h in p["fin"]["rumah"] if h["kota"] == p["city"] and h.get("ready_turn", 0) <= p["age"] - 18
          and P.PROPERTY_TYPES[h["tipe"]]["cap"] >= size]
    return max(ok, key=lambda h: P.PROPERTY_TYPES[h["tipe"]]["cap"]) if ok else None


def resolve_housing(p, notes=None):
    """Pastikan pilihan tempat tinggal valid untuk kota & keluarga sekarang. Mengubah p['housing'] bila perlu."""
    hs = p.setdefault("housing", {"hunian": "kos_murah", "zona": "pinggiran"})
    adults, kids = household(p)
    size = adults + len(kids)
    kind = hs.get("hunian", "kos_murah")
    own = owned_home_in_city(p, size)
    why = None
    if own and kind != "rumah_sendiri" and not own.get("sewakan") and not own.get("moved_in_once"):
        own["moved_in_once"] = True
        if notes is not None:
            notes.append(f"Pindah ke properti milik sendiri #{own['id']} di kota ini.")
        hs["hunian"] = kind = "rumah_sendiri"
    if kind == "rumah_sendiri" and not own:
        why = "tidak punya properti siap huni di kota ini yang cukup untuk seluruh keluarga"
    elif kind == "dengan_ortu" and (p["city"] != "kota_menengah" or p["family"]["married"]):
        why = "tinggal dengan orang tua hanya bisa di kota asal (kota menengah) dan selama belum menikah"
    elif kind != "rumah_sendiri" and P.HOUSING_CAPACITY.get(kind, 1) < size:
        why = f"{P.HOUSING_LABEL.get(kind, kind)} terlalu sempit untuk {size} orang"
    if why:
        if own:
            new = "rumah_sendiri"
        else:
            new = next((k for k in ("kos_murah", "kos_ac", "kontrak_kecil", "kontrak_menengah", "kontrak_besar")
                        if P.HOUSING_CAPACITY[k] >= size), "kontrak_besar")   # keluarga sangat besar: berdesakan
        if notes is not None:
            notes.append(f"Tempat tinggal diganti otomatis ke {P.HOUSING_LABEL[new]}: {why}.")
        hs["hunian"] = kind = new
    # tandai rumah mana yang dihuni (lainnya disewakan / kosong menunggu siap)
    for h in p["fin"]["rumah"]:
        h["dihuni"] = bool(kind == "rumah_sendiri" and own is not None and h["id"] == own["id"])
    if kind == "rumah_sendiri" and own:
        hs["zona"] = own.get("zona", "pinggiran")
        own["moved_in_once"] = True
    p["with_parents"] = kind == "dengan_ortu"
    return kind


def _vehicle_owned(p, jenis):
    return any(k["jenis"] == jenis for k in p["fin"]["kendaraan"])


def effective_transport(p):
    t = p["spend"]["transport"]
    if t == "mobil" and not _vehicle_owned(p, "mobil"):
        t = "motor"
    if t == "motor" and not _vehicle_owned(p, "motor"):
        t = "ojol"
    return t


def commutes(p):
    """Apakah harus pulang-pergi ke kantor/kampus (bukan remote/menganggur)."""
    if p["status"] in ("kuliah", "koas", "studi", "internsip"):
        return True
    j = p["job"]
    return bool(j and not j.get("usd"))


def formal_bpjs(p):
    """BPJS Kesehatan dibayar lewat potongan gaji (pemberi kerja) atau ortu (mahasiswa)."""
    if p["status"] in ("kuliah", "koas"):
        return True
    j = p["job"]
    if j and not j.get("usd"):
        return True
    return p["status"] == "internsip"


def child_food_ratio(age):
    return next(r for lo, hi, r in P.CHILD_FOOD_RATIO if lo <= age <= hi)


def monthly_breakdown(p, cpi, house_value=None):
    """Biaya rutin bulanan per pos (rupiah nominal). Tidak termasuk cicilan, sekolah, bantuan ortu, mudik/liburan,
    zakat/sedekah (dipotong dari penghasilan)."""
    s = p["spend"]
    kind = p.get("housing", {}).get("hunian", "kos_murah")
    zona = p.get("housing", {}).get("zona", "pinggiran")
    city = p["city"]
    ti, cm = tier(city), cmult(city)
    adults, kids = household(p)
    size = adults + len(kids)
    lv = s["hiburan"]                       # tingkat konsumsi umum (rumah tangga)
    out = {}
    rent = P.HOUSING_RENT.get(kind, (0, 0, 0))[ti] * cm
    if zona == "pusat" and kind not in ("dengan_ortu", "rumah_sendiri"):
        rent *= P.RENT_PUSAT_MULT
    out["sewa"] = rent
    out["makan"] = P.FOOD[s["makan"]][ti] * cm * (adults + sum(child_food_ratio(k) for k in kids))
    if kind == "dengan_ortu":
        out["makan"] *= 0.4          # sebagian besar makan ditanggung ortu
    t = effective_transport(p)
    tr = P.TRANSPORT[t][ti] * cm * (1.0 if commutes(p) else 0.35)
    if zona == "pinggiran" and city in ("jakarta", "kota_menengah") and commutes(p) and kind != "dengan_ortu":
        tr *= P.COMMUTE_PINGGIRAN["transport_mult"]
    pt = p["family"]["partner"]
    if p["family"]["married"] and pt and pt.get("employed"):
        tr += P.TRANSPORT["umum"][ti]
    out["transport"] = tr + sum(P.VEHICLE_FIXED[k["jenis"]] for k in p["fin"]["kendaraan"])
    if kind in P.UTIL_KOS:
        util = P.UTIL_KOS[kind]
    else:
        util = P.UTIL_RT[lv][ti] * (P.UTIL_SINGLE_MULT if size == 1 else 1.0 + 0.1 * max(0, size - 3))
        util += P.INTERNET[lv][ti]
    out["listrik_air_internet"] = util * cm + P.DATA_PER_PERSON[lv] * (adults + sum(1 for k in kids if k >= 12))
    out["kebutuhan_pribadi"] = P.PERSONAL[lv][ti] * cm * (adults + 0.5 * len(kids)) + P.GADGET[lv] * adults
    out["hiburan"] = P.FUN[lv][ti] * cm * (adults + 0.5 * len(kids))
    out["sosial"] = P.SOCIAL[lv][ti]
    out["kesehatan"] = 0.0 if formal_bpjs(p) else P.BPJS_MANDIRI[int(s.get("bpjs_kelas", 3))] * size
    if s.get("asuransi_swasta"):
        out["kesehatan"] += P.PRIVATE_INSURANCE[0 if p["age"] <= 30 else 1] * adults + 0.3 * len(kids)
    out["keperluan_bayi"] = P.BABY_SUPPLIES[s["makan"]] * sum(1 for k in kids if k < 3)
    out["art"] = P.ART_SALARY[ti] if s.get("art") else 0.0
    res = {k: v * JT * cpi for k, v in out.items()}
    own = 0.0
    for h in p["fin"]["rumah"]:
        if h.get("dihuni"):
            idx = P.PROPERTY_TYPES.get(h["tipe"], {}).get("index", "rumah")
            val = house_value(h) if house_value else h.get("harga_beli", 0)
            own += val * P.OWN_COST_PCT[idx] / 12
            if idx == "apartemen":
                own += P.PROPERTY_TYPES[h["tipe"]]["m2"] * P.IPL_PER_M2[tier(h["kota"])] * JT * cpi
    res["perawatan_pbb_ipl"] = own
    return res


def annual_lumps(p, cpi):
    """Biaya tahunan sekali bayar: mudik (bulan Lebaran) & liburan (Juni/Juli)."""
    adults, kids = household(p)
    ti = tier(p["city"])
    s = p["spend"]
    mudik = 0.0
    if s.get("mudik", True) and p.get("housing", {}).get("hunian") != "dengan_ortu":
        mudik = P.MUDIK_FAMILY[s["hiburan"]] * P.MUDIK_CITY_MULT[ti] * (0.5 if adults == 1 and not kids else 1.0)
    hol = P.HOLIDAY_PER_PERSON[s["liburan"]] * (adults + 0.7 * len(kids))
    return mudik * JT * cpi, hol * JT * cpi


def zakat_sedekah(p, gross_monthly, net_income, cpi):
    """Zakat 2,5% bruto bila di atas nisab (kalau dipilih) + sedekah % penghasilan bersih."""
    z = 0.0
    s = p["spend"]
    if s.get("zakat") and gross_monthly >= P.ZAKAT["nisab_monthly"] * JT * cpi:
        z += P.ZAKAT["rate"] * gross_monthly
    return z + net_income * s.get("sedekah_persen", 0) / 100


def monthly_total(p, cpi, house_value=None, include_lumps=True):
    t = sum(monthly_breakdown(p, cpi, house_value).values())
    if include_lumps:
        m, h = annual_lumps(p, cpi)
        t += (m + h) / 12
    return t


LABEL = {"sewa": "sewa tempat tinggal", "makan": "makan", "transport": "transportasi (+pajak/servis kendaraan)",
         "listrik_air_internet": "listrik, air, gas, internet, pulsa", "kebutuhan_pribadi": "kebutuhan pribadi & gawai",
         "hiburan": "hiburan & nongkrong", "sosial": "kondangan, arisan, sumbangan",
         "kesehatan": "BPJS mandiri / asuransi", "keperluan_bayi": "susu & popok bayi", "art": "ART",
         "perawatan_pbb_ipl": "perawatan rumah, PBB, IPL"}


def comfort_happiness(p):
    """Sumbangan pola pengeluaran & tempat tinggal ke kebahagiaan tahunan."""
    s = p["spend"]
    kind = p.get("housing", {}).get("hunian", "kos_murah")
    hp = {"minim": -6, "hemat": -2, "nyaman": 2, "mewah": 3, "sangat_mewah": 4}[s["makan"]]
    hp += {"hemat": -1, "nyaman": 2, "mewah": 3, "sangat_mewah": 4}[s["hiburan"]]
    hp += {"tidak": -1, "domestik": 2, "asia_tenggara": 3, "jauh": 4}[s["liburan"]]
    hp += {"dengan_ortu": 0, "kos_murah": -2, "kos_ac": 0, "apartemen_sewa": 2, "kontrak_kecil": 0,
           "kontrak_menengah": 1, "kontrak_besar": 2, "rumah_sendiri": 4}.get(kind, 0)
    if not s.get("mudik", True):
        hp -= 2
    if s.get("art") and p["family"]["children"]:
        hp += 2
    hp += min(3.0, s.get("sedekah_persen", 0) * 0.3 + (1 if s.get("zakat") else 0))
    return hp


def comfort_stress(p):
    st = 0.0
    if p.get("housing", {}).get("zona") == "pinggiran" and p["city"] in ("jakarta", "kota_menengah") and commutes(p) \
            and p["housing"].get("hunian") != "dengan_ortu":
        st += P.COMMUTE_PINGGIRAN["stress"]
    if p["spend"].get("art") and p["family"]["children"]:
        st -= 4
    return st


def health_effect(p, crisis_months):
    dh = -3.0 if p["spend"]["makan"] == "minim" else 0.0
    dh -= 0.5 * min(12, crisis_months)
    return dh
