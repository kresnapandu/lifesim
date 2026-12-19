"""Semua parameter simulasi. Angka uang dalam rupiah HARGA 2026 kecuali disebut lain.

Label: [DATA] = dari research/*.md, [ASUMSI] = rancangan sendiri. Lihat RULES.md.
"""

JT = 1_000_000

START_YEAR = 2027          # giliran pertama mulai 1 Agustus 2027, umur 18
N_TURNS = 22               # sampai Agustus 2049, umur 40
TURN_START_MONTH = 8

PEOPLE = [
    ("andi", "Andi", "informatika"),
    ("bunga", "Bunga", "kedokteran"),
    ("citra", "Citra", "akuntansi"),
    ("dimas", "Dimas", "sipil"),
    ("eka", "Eka", "hukum"),
    ("fajar", "Fajar", "manajemen"),
    ("gita", "Gita", "dkv"),
    ("hadi", "Hadi", "pendidikan"),
]
GENDER = {"andi": "L", "bunga": "P", "citra": "P", "dimas": "L", "eka": "P", "fajar": "L", "gita": "P", "hadi": "L"}
GENDER_LABEL = {"L": "laki-laki", "P": "perempuan"}
# Pasangan selalu NPC lawan jenis. Urutan sama dengan daftar lama supaya pemakaian angka acak tidak berubah:
# nama yang terpilih ditukar dengan pasangannya di kolom lain kalau gendernya sama dengan si agent.
PARTNER_NAMES = ["Rani", "Yoga", "Sari", "Bayu", "Dewi", "Rizky", "Nadia", "Arif", "Lestari", "Tomi"]
PARTNER_SWAP = {"Rani": "Yoga", "Yoga": "Rani", "Sari": "Bayu", "Bayu": "Sari", "Dewi": "Rizky", "Rizky": "Dewi",
                "Nadia": "Arif", "Arif": "Nadia", "Lestari": "Tomi", "Tomi": "Lestari"}
PARTNER_GENDER = {"Rani": "P", "Sari": "P", "Dewi": "P", "Nadia": "P", "Lestari": "P",
                  "Yoga": "L", "Bayu": "L", "Rizky": "L", "Arif": "L", "Tomi": "L"}


def partner_name_for(pid, name):
    """Nama pasangan NPC untuk agent `pid`: selalu lawan jenis."""
    return PARTNER_SWAP[name] if PARTNER_GENDER.get(name) == GENDER.get(pid) else name

MAJOR_LABEL = {
    "informatika": "Teknik Informatika", "kedokteran": "Kedokteran", "akuntansi": "Akuntansi",
    "sipil": "Teknik Sipil", "hukum": "Hukum", "manajemen": "Manajemen Bisnis",
    "dkv": "Desain Komunikasi Visual", "pendidikan": "Pendidikan (Guru)",
}

# ---------------------------------------------------------------- titik awal
START = {
    "tabungan": 10 * JT,                 # [ASUMSI]
    "uang_saku_bulanan": 2.5 * JT,       # [ASUMSI] dari ortu selama kuliah
    "atribut": {"skill_inti": 20, "jaringan": 10, "bahasa_inggris": 40, "portofolio": 0,
                "kesehatan": 90, "stres": 20, "kebahagiaan": 60},
}

# lama studi (giliran) sampai lulus S1 / tahap profesi; ortu bayar sampai durasi + 1 [ASUMSI]
STUDY_YEARS = {"kedokteran": 6}           # 4 preklinik+awal koas, 2 koas; lalu internsip 1 thn
DEFAULT_STUDY_YEARS = 4
# UKT per tahun (2 semester) — UGM 2026/27 golongan 4 [DATA]; Kedokteran gol. menengah [ASUMSI pilih golongan]
UKT_PER_YEAR = {
    "informatika": 2 * 6.15 * JT, "kedokteran": 2 * 14.0 * JT, "akuntansi": 2 * 4.6 * JT,
    "sipil": 2 * 6.15 * JT, "hukum": 2 * 4.6 * JT, "manajemen": 2 * 4.6 * JT,
    "dkv": 2 * 6.15 * JT, "pendidikan": 2 * 3.0 * JT,
}

# ---------------------------------------------------------------- ekonomi makro
REGIMES = ["normal", "tekanan", "resesi", "krisis"]
REGIME_LABEL = {"normal": "Normal", "tekanan": "Tekanan finansial", "resesi": "Resesi",
                "krisis": "Krisis berat"}
# peluang transisi tahunan [DATA frekuensi 6 guncangan / 30 thn -> 19%/thn]
REGIME_TRANSITION = {
    "normal":  {"normal": 0.81, "tekanan": 0.13, "resesi": 0.05, "krisis": 0.01},
    "tekanan": {"normal": 0.62, "tekanan": 0.30, "resesi": 0.07, "krisis": 0.01},
    "resesi":  {"normal": 0.75, "tekanan": 0.15, "resesi": 0.10, "krisis": 0.00},
    "krisis":  {"normal": 0.30, "tekanan": 0.30, "resesi": 0.10, "krisis": 0.30},
}
START_REGIME = "tekanan"     # [DATA] kondisi Des 2026
START_BI_RATE = 0.06         # [DATA]
START_INFLATION = 0.030      # [DATA] Nov 2026 3,01%

INFLATION = {"mean": 0.030, "sd": 0.012, "rho": 0.5, "floor": 0.005}   # [DATA->param]
INFLATION_REGIME_ADD = {"normal": 0.0, "tekanan": 0.015, "resesi": -0.005, "krisis": 0.30}
BI_SPREAD = {"normal": 0.025, "tekanan": 0.040, "resesi": 0.015, "krisis": 0.08}
GDP = {"normal": (0.050, 0.005), "tekanan": (0.045, 0.005), "resesi": (-0.03, 0.01),
       "krisis": (-0.12, 0.02)}

# imbal hasil tahunan aritmetik (mean, sd) per rezim, nominal IDR
ASSET_RETURNS = {
    # Koreksi 18 Des 2026: angka per rezim dipilih supaya RATA-RATA JANGKA PANJANG (bobot frekuensi rezim
    # ~72/21/6/1%) sama dengan tabel RULES §6.3: saham ~10%, emas ~8%, RDPT ~6%. Versi lama memakai angka
    # tabel sebagai rezim normal saja -> saham rata-rata -3,4%/thn (CAGR median), emas ~10,7%, RDPT ~4%.
    "saham":  {"normal": (0.16, 0.22), "tekanan": (-0.02, 0.18), "resesi": (-0.12, 0.22), "krisis": (-0.45, 0.20)},
    "emas":   {"normal": (0.045, 0.15), "tekanan": (0.18, 0.15), "resesi": (0.10, 0.15), "krisis": (0.50, 0.25)},
    "rdpt":   {"normal": (0.085, 0.05), "tekanan": (-0.01, 0.05), "resesi": (0.03, 0.05), "krisis": (-0.10, 0.08)},
    # Koreksi 19 Des 2026: pelemahan rupiah dikalibrasi ke sejarah 2000-2025 (+-2-3%/thn); versi lama normal +3%,
    # tekanan +15%, resesi +8% -> rata-rata 6,5%/thn (median CAGR 5,6%). Sekarang rata-rata 3,2%, median CAGR 2,4%.
    "usd":    {"normal": (0.0, 0.07), "tekanan": (0.10, 0.08), "resesi": (0.06, 0.08), "krisis": (0.70, 0.30)},
    # Koreksi 19 Des 2026: rumah/apartemen juga dikalibrasi ke rata-rata tabel (rumah 3%, apt 1%); versi lama
    # normal 3%/1%, tekanan 0,5%/−1,5% -> rata-rata 2,0% / 0,0% per tahun.
    "rumah":  {"normal": (0.04, 0.03), "tekanan": (0.015, 0.025), "resesi": (-0.02, 0.03), "krisis": (-0.08, 0.05)},
    "apartemen": {"normal": (0.02, 0.03), "tekanan": (-0.005, 0.03), "resesi": (-0.04, 0.04), "krisis": (-0.12, 0.06)},
}
# Bitcoin tidak terkait rezim domestik: tahun crash 25% [DATA 3 dari 11 thn]
BTC = {"p_crash": 0.25, "crash": (-0.60, 0.15), "normal": (0.40, 0.60)}
# korelasi harian antara (saham, emas, usd)  [DATA->param]
CORR = [[1.0, 0.0, -0.5], [0.0, 1.0, 0.5], [-0.5, 0.5, 1.0]]

RENT_YIELD = 0.035           # sewa bersih rumah investasi [ASUMSI]
DEPOSIT_SPREAD = 0.015       # deposito = BI - 1,5pp [DATA]
DEPOSIT_TAX = 0.20
SBN_SPREAD = -0.0025         # kupon SBN ritel ~ BI - 0,25pp [DATA ORI/SBR vs BI]
SBN_TAX = 0.10
SAVINGS_RATE = 0.0075
GOLD_SPREAD = 0.05           # selisih jual-beli emas
PROPERTY_TXN = 0.08          # biaya transaksi rumah

WAGE_REAL_GROWTH = 0.015     # indeks upah = inflasi + 1,5pp [ASUMSI]
USD_WAGE_GROWTH = 1.01       # gaji remote dalam USD naik 1%/thn [ASUMSI]
PTKP_2027_BUMP = (0.10, 0.25)   # [ASUMSI] event kebijakan

# ---------------------------------------------------------------- pajak & potongan [DATA]
PPH_BRACKETS = [(60 * JT, 0.05), (250 * JT, 0.15), (500 * JT, 0.25), (5000 * JT, 0.30), (float("inf"), 0.35)]
PTKP_BASE = 54 * JT
PTKP_KAWIN = 4.5 * JT
PTKP_TANGGUNGAN = 4.5 * JT
BIAYA_JABATAN = (0.05, 6 * JT)
BPJS = {"jht": 0.02, "jp": 0.01, "jp_cap": 10.5 * JT, "kes": 0.01, "kes_cap": 12 * JT}
JHT_EMPLOYER = 0.037          # ikut masuk saldo JHT
UMKM_TAX = (0.005, 500 * JT)  # 0,5% omzet, bebas s.d. 500 jt/thn

# ---------------------------------------------------------------- kredit [DATA]
KPR = {"fixed_rate": 0.07, "fixed_years": 3, "float_spread": 0.06, "tenor": 20, "min_dp": 0.10,
       "max_dti": 0.35}
FLPP = {"rate": 0.05, "max_price": 185 * JT, "max_income_single": 12 * JT, "max_income_married": 14 * JT,
        "tenor": 20}
CAR_LOAN = {"rate": 0.10, "tenor": 5, "min_dp": 0.20}
KTA = {"rate": 0.22, "limit_x_salary": 3}
CC = {"rate": 0.21, "limit_x_salary": 3, "min_limit": 5 * JT}
PINJOL = {"rate": 0.75, "limit_x_salary": 0.30, "min_limit": 3 * JT}
# Kebijakan pinjol berubah-ubah (koreksi 20 Des 2026). Data: SEOJK 19/2023 menurunkan batas manfaat ekonomi
# pinjol konsumtif bertahap (0,3%/hari 2024 -> 0,2% 2025 -> rencana 0,1% 2026); revisi OJK Des 2024 (SP-214):
# 0,3%/hari tenor <6 bln, 0,2%/hari tenor >6 bln. Total biaya tetap maks 100% pokok. Rezim & peluang pindah [ASUMSI].
PINJOL_POLICY = {
    "ketat":   {"rate": 0.365, "limit_x_salary": 0.20, "label": "OJK memperketat pinjol: bunga maks ±0,1%/hari, plafon 20% gaji"},
    "standar": {"rate": 0.75,  "limit_x_salary": 0.30, "label": "aturan pinjol standar: bunga ±0,2%/hari (±75%/thn), plafon 30% gaji"},
    "longgar": {"rate": 1.10,  "limit_x_salary": 0.40, "label": "OJK melonggarkan pinjol: bunga maks ±0,3%/hari, plafon 40% gaji"},
}
PINJOL_POLICY_START = "standar"
PINJOL_POLICY_MOVE = {"standar": {"ketat": 0.12, "longgar": 0.03}, "ketat": {"standar": 0.10}, "longgar": {"standar": 0.35}}
PINJOL_LOOSEN_BAD_YEAR = 3.0     # peluang dilonggarkan ×3 saat resesi/krisis (stimulus kredit) [ASUMSI]
FORCED_SALE_DISCOUNT = 0.15

# ---------------------------------------------------------------- biaya hidup per bulan [DATA->param]
CITIES = {"jakarta": "Jakarta", "kota_menengah": "Kota menengah", "daerah": "Daerah/kabupaten",
          "yogyakarta": "Yogyakarta (kota kuliah)", "kampung": "Kota asal (tinggal dengan ortu)"}
LIFESTYLE_COST = {
    #                        jakarta  menengah  daerah
    "hemat":               (5.0,    3.2,      2.5),
    "nyaman":              (8.5,    5.0,      3.8),
    "mewah":               (15.0,   9.0,      6.0),
    "sangat_mewah":        (30.0,   18.0,     12.0),   # [ASUMSI] untuk penghasilan sangat tinggi
}
FAMILY_MULT = {"lajang": 1.0, "menikah": 1.45, "anak": 0.35}   # per anak tambahan [ASUMSI dari profil keluarga]
LIFESTYLE_FAMILY = {"hemat": 11.5 / 5.0, "nyaman": 19.0 / 8.5, "mewah": 35.0 / 15.0}  # keluarga 2 anak / lajang
CITY_INDEX = {"jakarta": 0, "kota_menengah": 1, "daerah": 2, "yogyakarta": 1, "kampung": 1}
STUDENT_COST_YOGYA = {"hemat": 2.8, "nyaman": 4.0, "mewah": 6.5, "sangat_mewah": 10.0}   # [DATA lajang Yogya 2,8–3,5]
OWN_HOME_DISCOUNT = 0.20
LIVE_WITH_PARENTS_DISCOUNT = 0.50
SALARY_CITY_MULT = {"jakarta": 1.0, "kota_menengah": 0.7, "daerah": 0.6}

BIG_COSTS = {
    "nikah": {"sederhana": 45 * JT, "menengah": 150 * JT, "mewah": 350 * JT},
    "lahir_bpjs": (0, 2 * JT), "lahir_swasta": (10 * JT, 20 * JT), "caesar": (20 * JT, 45 * JT),
    "p_caesar": 0.30,
    "sekolah_negeri_per_tahun": 7 * JT, "sekolah_swasta_per_tahun": 30 * JT, "uang_pangkal_swasta": 25 * JT,
    "motor": 20 * JT, "mobil": 265 * JT, "depresiasi_kendaraan": 0.10,
}
HOUSE_PRICES = {   # harga tipikal (2026) per kota [DATA Jabodetabek, ASUMSI kota lain]
    "jakarta": {"subsidi": 185 * JT, "kecil": 600 * JT, "menengah": 1300 * JT},
    "kota_menengah": {"subsidi": 170 * JT, "kecil": 400 * JT, "menengah": 850 * JT},
    "daerah": {"subsidi": 160 * JT, "kecil": 280 * JT, "menengah": 550 * JT},
}

# ---------------------------------------------------------------- pendapatan sampingan
# rupiah per poin waktu per bulan (2026) di skill 50 [ASUMSI]: ≈ gaji level awal / 100 × 1,2 (premi freelance,
# pendapatan tidak tetap). 100 poin = waktu kerja penuh. Dikoreksi 16 Des 2026 (sebelumnya 2–3× terlalu tinggi).
SIDE_RATE = {"informatika": 110_000, "kedokteran": 0, "akuntansi": 70_000, "sipil": 80_000,
             "hukum": 60_000, "manajemen": 60_000, "dkv": 90_000, "pendidikan": 70_000}
SIDE_RATE_DOKTER_LICENSED = 250_000
STUDENT_PARTTIME_PER_POINT = 80_000      # kerja sambilan mahasiswa: 20 poin ~ Rp1,6 jt/bln
SERABUTAN_MONTHLY = 2 * JT               # kerja serabutan/ojol saat menganggur [ASUMSI]

# ---------------------------------------------------------------- peluang & kejadian [ASUMSI kecuali ditandai]
LAYOFF_REGIME_MULT = {"normal": 1.0, "tekanan": 1.5, "resesi": 3.0, "krisis": 4.0}
OPENINGS_REGIME_MULT = {"normal": 1.0, "tekanan": 0.8, "resesi": 0.6, "krisis": 0.4}
SEVERANCE_MONTHS = lambda years: min(9, 1 + int(years))
UKMPPD_PASS = 0.85
PPG_SELECT = 0.40
PPDS_ACCEPT = {"universitas": 0.12, "rs": 0.06}   # [ASUMSI]
PPDS_YEARS = (4, 6)
PPDS_COST_UNI = 46 * JT              # per tahun [DATA 20–26 jt/smt]
PPDS_STIPEND_RS = (5 * JT, 10 * JT)  # per bulan [DATA]
S2 = {"years": 2, "cost": (60 * JT, 150 * JT), "lpdp_p": 0.20, "lpdp_min_ipk": 3.4, "lpdp_min_eng": 70}
ADVOKAT = {"cost": 7.5 * JT, "upa_pass": 0.60, "magang_years": 2}   # PKPA 5,5 jt [DATA]+UPA [ASUMSI]
CPA = {"cost": 15 * JT, "pass": 0.35, "min_exp": 2}                  # [ASUMSI]
MKN = {"years": 2, "cost": 100 * JT, "magang_years": 2, "min_age": 27}
CPNS_TEST_COST = 0

PARTNER = {"p_meet": 0.25, "p_unemployed": 0.30, "income_median": 6 * JT, "income_sigma": 0.5}
# Pasangan kerja di luar kota (20 Des 2026) [ASUMSI]: pasangan bekerja dimutasi/dapat kerja di kota lain 2,5%/thn;
# agent pindah kota karena kerja juga memicu pilihan ini. "serumah" = pasangan melepas pekerjaannya, "ldr" = tetap
# bekerja dengan biaya bolak-balik (Rp1,5 jt/bln harga 2026 + 15% gaji pasangan untuk tempat tinggal kedua),
# stres +6, bahagia −4 per tahun, cerai +2 pp/thn. LDR berakhir 40%/thn (mutasi kembali / pindah kerja).
PARTNER_AWAY = {"p_mutasi": 0.025, "p_pulang": 0.40, "biaya_bulanan": 1.5 * JT, "porsi_gaji": 0.15,
                "stres": 6, "bahagia": -4, "cerai_tambah": 0.02}
P_DIVORCE = 0.02
P_CHILD = 0.70
PARENTS = {"min_age": 30, "p_need": 0.08, "monthly": (1 * JT, 3 * JT), "sick": (20 * JT, 150 * JT)}
INHERIT = {"min_age": 35, "p": 0.01, "amount": (50 * JT, 500 * JT)}
SICK = {"p_lt30": 0.003, "p_30": 0.005, "cost": (80 * JT, 250 * JT), "bpjs_share": (0.10, 0.30)}
SCAM = {"p": 0.02, "loss": (0.10, 0.50), "cap": (10 * JT, 150 * JT)}   # [ASUMSI]
LOTTERY = {"p": 0.002, "amount": (10 * JT, 100 * JT)}
AI_WAVE = {"p": 0.15, "pay_cut": 0.10, "junior_openings_cut": 0.20}

BUSINESS = {"survive": [0.50, 0.70, 0.85], "network_bonus": 0.10, "profit_mean": 0.25, "profit_sd": 0.60,
            "p_boom": 0.03, "boom_mult": 5, "fail_loss": (0.70, 1.00), "major_match_mult": 1.3}

# job-market scoring (dikalibrasi lewat bot)
WEDDING_OWN_SHARE = 0.5   # porsi biaya resepsi yang ditanggung sendiri (sisanya keluarga pasangan/amplop) [ASUMSI]

SCORE = {"noise": 0.5, "cross_field_skill": 0.5,
         "ptn_top": 0.5}   # memudar linear sampai 5 thn pengalaman; lulusan PTN top di atas rata-rata pelamar [ASUMSI, kalibrasi ke masa tunggu tracer study 3–6 bln]

# =====================================================================================
# BIAYA HIDUP PER POS (v0.3) — juta rupiah per bulan HARGA 2026, kolom: (jakarta, kota_menengah, daerah)
# Sumber: research/biaya_hidup.md ("Usulan parameter simulasi"), turunan [ESTIMASI] dari data 2025–2026.
# Jakarta "pinggiran" = Bodetabek.
# =====================================================================================
CITY_TIER = {"jakarta": 0, "kota_menengah": 1, "daerah": 2, "yogyakarta": 1}
LEVELS = ("hemat", "nyaman", "mewah", "sangat_mewah")

HOUSING_RENT = {   # sewa per bulan, zona pinggiran
    "dengan_ortu":      (0.0, 0.0, 0.0),
    "kos_murah":        (0.9, 0.65, 0.45),    # kos non-AC, KM luar [Mamikos/media 2026]
    "kos_ac":           (1.8, 1.3, 1.0),      # kos AC, KM dalam
    "apartemen_sewa":   (4.5, 3.0, 2.0),      # studio/1BR [Numbeo 1BR luar pusat Jkt 3,8 jt]
    "kontrak_kecil":    (2.0, 1.2, 0.8),      # kontrakan 2KT sederhana [Bekasi 1,8–2,25 jt]
    "kontrak_menengah": (3.5, 2.0, 1.2),      # rumah 2KT layak / 2BR pinggiran
    "kontrak_besar":    (8.0, 4.0, 2.5),      # rumah menengah 3KT [Numbeo 3BR luar pusat Jkt 8,7 jt]
    "rumah_sendiri":    (0.0, 0.0, 0.0),
}
HOUSING_LABEL = {
    "dengan_ortu": "tinggal bersama orang tua (kota asal)", "kos_murah": "kos murah (non-AC, KM luar)",
    "kos_ac": "kos AC + KM dalam", "apartemen_sewa": "sewa apartemen studio/1BR",
    "kontrak_kecil": "kontrakan rumah 2KT sederhana", "kontrak_menengah": "kontrak rumah 2KT layak",
    "kontrak_besar": "kontrak rumah menengah 3KT", "rumah_sendiri": "rumah/apartemen milik sendiri",
}
HOUSING_CAPACITY = {"dengan_ortu": 1, "kos_murah": 1, "kos_ac": 2, "apartemen_sewa": 2, "kontrak_kecil": 4,
                    "kontrak_menengah": 5, "kontrak_besar": 7, "rumah_sendiri": 99}
RENT_PUSAT_MULT = 1.6         # sewa tengah kota vs pinggiran [Bekasi pusat 3,75–5,8 vs pinggiran 1,8–2,25]
FOOD = {"minim": (0.9, 0.7, 0.55),            # di bawah ini kesehatan turun [garis kemiskinan DKI 0,85 jt/kapita]
        "hemat": (1.4, 1.1, 0.85), "nyaman": (2.5, 1.9, 1.4), "mewah": (5.0, 3.5, 2.5),
        "sangat_mewah": (9.0, 6.5, 4.5)}
CHILD_FOOD_RATIO = ((0, 1, 0.3), (2, 12, 0.5), (13, 99, 0.8))   # skala OECD, dinaikkan untuk usia sekolah
TRANSPORT = {"jalan_kaki": (0.05, 0.05, 0.05), "umum": (0.4, 0.3, 0.25), "ojol": (1.3, 1.0, 0.6),
             "motor": (0.3, 0.25, 0.2), "mobil": (2.6, 1.6, 1.1)}   # biaya pemakaian per dewasa yang komuter
VEHICLE_FIXED = {"motor": 0.1, "mobil": 0.9}          # pajak, servis, asuransi per bulan
UTIL_RT = {"hemat": (0.35, 0.3, 0.22), "nyaman": (0.81, 0.7, 0.51), "mewah": (1.8, 1.48, 1.17),
           "sangat_mewah": (3.0, 2.4, 1.8)}          # listrik+air+gas per rumah tangga (rumah/apartemen)
UTIL_KOS = {"kos_murah": 0.0, "kos_ac": 0.2, "dengan_ortu": 0.0}
UTIL_SINGLE_MULT = 0.6        # lajang di rumah/apartemen
INTERNET = {"hemat": (0, 0, 0), "nyaman": (0.25, 0.23, 0.2), "mewah": (0.4, 0.35, 0.3), "sangat_mewah": (0.6, 0.5, 0.4)}
DATA_PER_PERSON = {"hemat": 0.06, "nyaman": 0.11, "mewah": 0.25, "sangat_mewah": 0.4}
PERSONAL = {"hemat": (0.3, 0.24, 0.18), "nyaman": (0.65, 0.52, 0.4), "mewah": (1.8, 1.4, 1.0),
            "sangat_mewah": (4.0, 3.0, 2.2)}         # toiletries + pakaian per dewasa (anak 0,5×)
GADGET = {"hemat": 0.18, "nyaman": 0.41, "mewah": 1.5, "sangat_mewah": 2.5}   # HP+laptop diamortisasi, per dewasa
FUN = {"hemat": (0.2, 0.15, 0.1), "nyaman": (0.7, 0.5, 0.3), "mewah": (2.5, 1.8, 1.0),
       "sangat_mewah": (5.0, 3.5, 2.0)}             # per orang (anak 0,5×)
SOCIAL = {"hemat": (0.085, 0.07, 0.06), "nyaman": (0.25, 0.2, 0.17), "mewah": (0.94, 0.75, 0.6),
          "sangat_mewah": (1.5, 1.2, 1.0)}          # kondangan dll per rumah tangga
BPJS_MANDIRI = {1: 0.15, 2: 0.10, 3: 0.035}           # per orang [RESMI, belum naik s.d. Des 2026]
PRIVATE_INSURANCE = (0.45, 0.75)                     # per dewasa: umur <31, 31–40 [industry.co.id 2026]
BABY_SUPPLIES = {"minim": 0.4, "hemat": 0.6, "nyaman": 1.35, "mewah": 2.7, "sangat_mewah": 4.0}  # susu+popok <3 thn
ART_SALARY = (3.2, 2.5, 1.7)
ZAKAT = {"rate": 0.025, "nisab_monthly": 7.64}         # BAZNAS 2026, atas penghasilan bruto ≥ nisab
# tahunan
MUDIK_FAMILY = {"hemat": 3.5, "nyaman": 7.0, "mewah": 15.0, "sangat_mewah": 25.0}   # per keluarga perantau
MUDIK_CITY_MULT = (1.0, 0.85, 0.5)
HOLIDAY_PER_PERSON = {"tidak": 0.0, "domestik": 2.5, "asia_tenggara": 7.0, "jauh": 20.0}   # per orang per tahun

PRESETS = {
    "hemat":        {"makan": "hemat", "transport": "umum", "hiburan": "hemat", "liburan": "tidak",
                     "lajang": "kos_murah", "keluarga": "kontrak_kecil"},
    "nyaman":       {"makan": "nyaman", "transport": "motor", "hiburan": "nyaman", "liburan": "domestik",
                     "lajang": "kos_ac", "keluarga": "kontrak_menengah"},
    "mewah":        {"makan": "mewah", "transport": "mobil", "hiburan": "mewah", "liburan": "asia_tenggara",
                     "lajang": "apartemen_sewa", "keluarga": "kontrak_besar"},
    "sangat_mewah": {"makan": "sangat_mewah", "transport": "mobil", "hiburan": "sangat_mewah", "liburan": "jauh",
                     "lajang": "apartemen_sewa", "keluarga": "kontrak_besar"},
}

# =====================================================================================
# PROPERTI (v0.3) — harga 2026 zona pinggiran, juta rupiah; kolom (jakarta, kota_menengah, daerah)
# [research/biaya_hidup.md bag. C; Rumah123 Agt 2026, Colliers, JLL]
# =====================================================================================
PROPERTY_TYPES = {
    "rumah_subsidi":    {"cap": 4, "price": (185, 166, 166), "index": "rumah", "m2": 30, "label": "rumah subsidi FLPP"},
    "rumah_kecil":      {"cap": 5, "price": (600, 350, 250), "index": "rumah", "m2": 55, "label": "rumah tapak kecil (LB ≤60 m²)"},
    "rumah_menengah":   {"cap": 8, "price": (1400, 1100, 800), "index": "rumah", "m2": 120, "label": "rumah tapak menengah"},
    "apartemen_studio": {"cap": 2, "price": (270, 300, 270), "index": "apartemen", "m2": 24, "label": "apartemen studio"},
    "apartemen_2br":    {"cap": 4, "price": (500, 550, 500), "index": "apartemen", "m2": 45, "label": "apartemen 2BR"},
}
ZONE_MULT = {"pinggiran": (1.0, 1.0, 1.0), "pusat": (1.9, 1.6, 1.3)}       # Jaktim/Bekasi 2,08; Jaksel/Bekasi 1,95
ZONE_MULT_APT = {"pinggiran": (1.0, 1.0, 1.0), "pusat": (2.2, 1.3, 1.2)}
SECOND_DISCOUNT = 0.15        # [ASUMSI, data nasional tidak ketemu]
SECOND_RENOVATION = 0.06      # renovasi awal (% harga)
BUY_FEES = 0.05               # BPHTB 5% di atas NPOPTKP + notaris/provisi [perlu verifikasi]
SELL_FEES = 0.06              # PPh final 2,5% + komisi agen 2,5–3%
OWN_COST_PCT = {"rumah": 0.0115, "apartemen": 0.006}    # perawatan + PBB efektif per tahun
IPL_PER_M2 = (0.0135, 0.011, 0.009)   # juta/m2/bln termasuk sinking fund [OCBC Rp7–20 rb/m2]
RENT_YIELD_BY = {"rumah": 0.025, "apartemen": 0.035}    # yield NETO (kotor 3,5–4,5% / 5% − 1,75 poin, pajak 10%)
RENT_VACANCY = {"rumah": 0.08, "apartemen": 0.17}
COMMUTE_PINGGIRAN = {"transport_mult": 1.6, "stress": 5}
FLOOD = {"jakarta": {"pinggiran": 0.05, "pusat": 0.03}, "kota_menengah": {"pinggiran": 0.025, "pusat": 0.02},
         "daerah": {"pinggiran": 0.02, "pusat": 0.02},
         "cost": ((0.7, 6.0), (0.3, 25.0))}           # (peluang, juta rupiah 2026) ringan/berat [Bappenas + inflasi]
REFINANCE = {"fee": 0.035, "admin": 3.0, "fixed_spread": 0.01, "fixed_years": 3}   # penalti 2,5% + provisi 1% + 3 jt
RENOVATION_VALUE_ADD = 0.6
TYPE_ALIAS = {"subsidi": "rumah_subsidi", "kecil": "rumah_kecil", "menengah": "rumah_menengah",
              "studio": "apartemen_studio", "2br": "apartemen_2br"}
INDEN = {"discount": 0.10, "years": (1, 2), "p_late": {"rumah": 0.10, "apartemen": 0.25},
         "p_mangkrak": {"rumah": 0.01, "apartemen": 0.03}, "delay": (3, 5), "mangkrak_value_hit": 0.5}
KPR_SYARIAH = {"margin": 0.09}      # margin tetap seumur tenor, nonsubsidi 8–10% [ASUMSI dari riset]
