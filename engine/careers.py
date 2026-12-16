"""Jalur karier per jurusan. Gaji = rentang gaji bulanan Jakarta, juta rupiah harga 2026.

Rentang gaji [DATA] dari research/karier_A.md & karier_B.md, kecuali yang ditandai [A] (asumsi).
min_years, promo, phk per level = [ASUMSI] (riset tidak menemukan data per tahun).
"""
from dataclasses import dataclass, field


@dataclass
class Level:
    name: str
    lo: float
    hi: float
    min_years: int = 2
    promo: float = 0.0
    phk: float = 0.03
    req: tuple = ()          # sertifikat wajib, mis. ("advokat",)


@dataclass
class Track:
    id: str
    label: str
    employer: str            # startup/korporat/bumn/pns/firma/rs/sekolah/remote
    majors: tuple            # jurusan "rumah" (skill penuh)
    levels: list
    open_to_all: bool = False        # entry level menerima jurusan lain (skill dihitung 50%)
    cities: tuple = ("jakarta", "kota_menengah", "daerah")
    city_mult: dict = None           # None -> params.SALARY_CITY_MULT
    npc_mu: float = 1.9              # kekuatan rata-rata pelamar NPC (dikalibrasi)
    npc_ratio: float = 6             # pelamar NPC per slot
    open_p: float = 0.8              # peluang ada lowongan per (level, kota) per tahun
    open_levels: tuple = (0, 1, 2)   # level yang membuka lowongan eksternal
    weights: dict = field(default_factory=dict)   # bobot tambahan: bahasa_inggris, portofolio, jaringan
    usd: bool = False                # gaji mengikuti kurs USD
    pns: bool = False                # kenaikan berkala pemerintah, tanpa PHK
    req_major: tuple = ()            # syarat jurusan (selain sertifikat)
    note: str = ""


L = Level
FLAT = {"jakarta": 1.0, "kota_menengah": 1.0, "daerah": 1.0}

TRACKS = [
    # ------------------------------------------------------------ INFORMATIKA
    Track("it_korporat", "Software engineer korporat/bank", "korporat", ("informatika",), [
        L("Junior Engineer", 6, 10, 2, .35, .03), L("Mid Engineer", 9, 18, 2, .25, .03),
        L("Senior Engineer", 15, 35, 3, .15, .03), L("Lead / Engineering Manager", 25, 50, 3, .08, .03),
        L("Head of Engineering", 60, 150, 99, 0, .05)], weights={"portofolio": 0.5}),
    Track("it_startup", "Software engineer startup/unicorn", "startup", ("informatika",), [
        L("Junior Engineer", 8, 14, 2, .35, .08), L("Mid Engineer", 13, 25, 2, .25, .08),
        L("Senior Engineer", 22, 50, 3, .15, .06), L("Lead / Engineering Manager", 35, 75, 3, .08, .06),
        L("VP Engineering", 90, 200, 99, 0, .10)], cities=("jakarta",), npc_mu=2.4, npc_ratio=10,
        weights={"portofolio": 0.8, "bahasa_inggris": 0.3}, note="unicorn x1,5-2,5 korporat [DATA]"),
    Track("it_bumn", "IT BUMN", "bumn", ("informatika",), [
        L("Staf IT", 6, 9, 3, .30, .01), L("Senior IT", 9, 16, 4, .20, .01),
        L("Manajer IT", 20, 35, 5, .08, .01), L("VP IT", 40, 70, 99, 0, .01)], npc_mu=2.2, npc_ratio=30,
        open_levels=(0,)),
    Track("it_remote", "Engineer remote untuk perusahaan luar negeri", "remote", ("informatika",), [
        L("Remote Engineer", 30, 55, 3, .20, .10), L("Remote Senior/Staff", 50, 80, 99, 0, .10)],
        cities=("jakarta", "kota_menengah", "daerah"), city_mult=FLAT, npc_mu=4.3, npc_ratio=25, open_p=0.35,
        open_levels=(0,), weights={"bahasa_inggris": 1.0, "portofolio": 0.6}, usd=True,
        note="syarat praktis: pengalaman >=5 thn, Inggris tinggi"),
    Track("it_pns", "PNS pranata komputer", "pns", ("informatika",), [
        L("Ahli Pertama (IIIa)", 6, 10, 4, .80, 0), L("Ahli Muda (IIIc)", 8, 13, 4, .70, 0),
        L("Ahli Madya (IVa)", 11, 17, 99, 0, 0)], city_mult=FLAT, pns=True, npc_mu=1.8, npc_ratio=16,
        open_levels=(0,), open_p=0.5),
    # ------------------------------------------------------------ KEDOKTERAN
    Track("dr_umum", "Dokter umum klinik/RS swasta", "rs", ("kedokteran",), [
        L("Dokter Umum", 6, 15, 5, .30, .05, ("dokter",)), L("Dokter Umum Senior", 10, 20, 99, 0, .04, ("dokter",))],
        city_mult={"jakarta": 1.0, "kota_menengah": 0.75, "daerah": 0.55}, npc_mu=1.6, npc_ratio=3,
        open_levels=(0, 1), req_major=("kedokteran",)),
    Track("dr_pns", "Dokter umum PNS/PPPK puskesmas", "pns", ("kedokteran",), [
        L("Dokter Ahli Pertama", 6, 12, 4, .80, 0, ("dokter",)), L("Dokter Ahli Muda", 9, 15, 99, 0, 0, ("dokter",))],
        city_mult={"jakarta": 1.0, "kota_menengah": 1.0, "daerah": 1.15}, pns=True, npc_mu=1.8, npc_ratio=8,
        open_levels=(0,), open_p=0.5, req_major=("kedokteran",)),
    Track("dr_spesialis", "Dokter spesialis", "rs", ("kedokteran",), [
        L("Spesialis baru", 20, 40, 5, .50, .01, ("dokter", "spesialis")),
        L("Spesialis mapan", 40, 100, 99, 0, .01, ("dokter", "spesialis"))],
        city_mult={"jakarta": 1.0, "kota_menengah": 0.95, "daerah": 1.1}, npc_mu=1.5, npc_ratio=1.5,
        open_levels=(0, 1), req_major=("kedokteran",), note="daerah 3T +Rp30 jt/bln (Perpres 81/2025) [DATA]"),
    # ------------------------------------------------------------ AKUNTANSI
    Track("ak_big4", "Auditor KAP Big 4", "korporat", ("akuntansi",), [
        L("Associate", 7, 12, 2, .40, .03), L("Senior Associate", 13, 25, 2, .30, .03),
        L("Supervisor", 20, 30, 2, .25, .03), L("Manager", 27, 40, 3, .15, .03),
        L("Senior Manager", 45, 60, 3, .08, .03), L("Partner", 80, 200, 99, 0, .01, ("cpa",))],
        cities=("jakarta", "kota_menengah"), npc_mu=2.3, npc_ratio=8, open_levels=(0, 1),
        req_major=("akuntansi", "manajemen"), note="Partner [A]; busy season >60 jam/minggu"),
    Track("ak_industri", "Akuntan/finance perusahaan swasta", "korporat", ("akuntansi",), [
        L("Staff Accountant", 5, 10, 2, .30, .04), L("Senior Accountant", 9, 20, 3, .20, .04),
        L("Finance Manager", 25, 60, 4, .10, .04), L("CFO / Financial Controller", 50, 170, 99, 0, .05)],
        open_levels=(0, 1, 2), open_to_all=True),
    Track("ak_bumn", "Akuntan BUMN", "bumn", ("akuntansi",), [
        L("Staf Keuangan", 6, 9, 3, .30, .02), L("Senior Keuangan", 9, 16, 4, .20, .02),
        L("Manajer Keuangan", 20, 35, 5, .08, .02), L("VP Keuangan", 40, 70, 99, 0, .02)],
        npc_mu=2.2, npc_ratio=30, open_levels=(0,)),
    Track("ak_pns", "PNS DJP/BPK", "pns", ("akuntansi",), [
        L("Pemeriksa Ahli Pertama", 8, 13, 4, .80, 0), L("Ahli Muda", 11, 17, 4, .70, 0),
        L("Ahli Madya", 15, 24, 99, 0, 0)], city_mult=FLAT, pns=True, npc_mu=1.9, npc_ratio=16,
        open_levels=(0,), open_p=0.5, req_major=("akuntansi", "manajemen", "hukum")),
    # ------------------------------------------------------------ TEKNIK SIPIL
    Track("sp_kontraktor", "Kontraktor (BUMN Karya/swasta)", "korporat", ("sipil",), [
        L("Site Engineer", 5.5, 8, 3, .30, .06), L("Supervisor Lapangan", 9, 15, 3, .20, .06),
        L("Site Manager", 15, 25, 4, .12, .05), L("Project Manager", 20, 50, 5, .06, .05),
        L("Direktur Proyek", 50, 100, 99, 0, .04)], city_mult={"jakarta": 1.0, "kota_menengah": 0.85, "daerah": 0.85},
        open_levels=(0, 1, 2), req_major=("sipil",), note="penempatan proyek; sensitif anggaran PU"),
    Track("sp_konsultan", "Konsultan perencana/pengawas", "korporat", ("sipil",), [
        L("Engineer Konsultan", 5, 7.5, 3, .25, .04), L("Senior Engineer", 8, 14, 4, .15, .04),
        L("Team Leader", 15, 30, 99, 0, .04)], open_levels=(0, 1), req_major=("sipil",)),
    Track("sp_tambang", "Sipil tambang/migas", "korporat", ("sipil",), [
        L("Engineer Tambang", 10, 16, 3, .25, .07), L("Senior Engineer", 16, 30, 4, .15, .07),
        L("Superintendent", 30, 60, 99, 0, .07)], cities=("daerah",), city_mult=FLAT, npc_mu=2.3, npc_ratio=10,
        open_levels=(0, 1), req_major=("sipil",), note="x1,5-2,5 kontraktor [DATA]; siklus komoditas"),
    Track("sp_pns", "PNS Kementerian PU", "pns", ("sipil",), [
        L("Teknik Jalan & Jembatan Ahli Pertama", 9, 12, 4, .80, 0), L("Ahli Muda", 11, 15, 4, .70, 0),
        L("Ahli Madya", 14, 20, 99, 0, 0)], city_mult=FLAT, pns=True, npc_mu=1.9, npc_ratio=16,
        open_levels=(0,), open_p=0.5, req_major=("sipil",)),
    # ------------------------------------------------------------ HUKUM
    Track("hk_firma_kecil", "Law firm kecil/menengah", "firma", ("hukum",), [
        L("Junior Associate", 3.5, 7, 2, .30, .06), L("Associate (advokat)", 8, 12, 3, .25, .05, ("advokat",)),
        L("Senior Associate", 20, 25, 5, .10, .05, ("advokat",)), L("Partner kecil", 30, 60, 99, 0, .03, ("advokat",))],
        npc_mu=1.6, npc_ratio=5, open_levels=(0, 1), req_major=("hukum",), note="Partner kecil [A]"),
    Track("hk_firma_top", "Law firm top-tier", "firma", ("hukum",), [
        L("Junior Associate", 12, 18, 2, .35, .05), L("Mid Associate", 20, 35, 3, .30, .05, ("advokat",)),
        L("Senior Associate", 45, 70, 4, .15, .05, ("advokat",)), L("Partner", 100, 200, 99, 0, .02, ("advokat",))],
        cities=("jakarta",), npc_mu=2.9, npc_ratio=20, open_levels=(0, 1), req_major=("hukum",),
        weights={"bahasa_inggris": 1.0}, note="Junior [A]; partner butuh jaringan>=60"),
    Track("hk_inhouse", "Legal in-house perusahaan", "korporat", ("hukum",), [
        L("Legal Staff", 6, 7.3, 3, .25, .05), L("Legal Officer", 10, 20, 3, .20, .05),
        L("Legal Counsel", 25, 55, 4, .15, .05), L("Legal Manager", 40, 75, 5, .08, .05),
        L("General Counsel", 140, 150, 99, 0, .04)], open_levels=(0, 1, 2), req_major=("hukum",),
        note="Legal Officer [A]"),
    Track("hk_jaksa", "Jaksa (PNS)", "pns", ("hukum",), [
        L("Ajun Jaksa Madya", 6, 9, 4, .90, 0), L("Jaksa Pratama", 9, 14, 4, .80, 0),
        L("Jaksa Madya", 14, 22, 99, 0, 0)], city_mult=FLAT, pns=True, npc_mu=2.0, npc_ratio=30,
        open_levels=(0,), open_p=0.5, req_major=("hukum",), note="level 2-3 [A]"),
    Track("hk_hakim", "Hakim", "pns", ("hukum",), [
        L("Calon Hakim", 6, 9, 3, .90, 0), L("Hakim Pratama", 46.7, 60, 6, .60, 0),
        L("Hakim Madya", 70, 110, 99, 0, 0)], city_mult=FLAT, pns=True, npc_mu=2.4, npc_ratio=60,
        open_levels=(0,), open_p=0.3, req_major=("hukum",), note="tunjangan PP 42/2025 [DATA]; durasi cakim [A]"),
    # ------------------------------------------------------------ MANAJEMEN
    Track("mj_bumn", "BUMN (management trainee)", "bumn", ("manajemen",), [
        L("Management Trainee / Staf", 5, 8, 2, .40, .01), L("Officer", 10, 15, 4, .25, .01),
        L("Asisten Manajer", 15, 22, 4, .18, .01), L("Manajer", 27, 30, 5, .12, .01),
        L("Branch Manager / GM", 68, 74, 99, 0, .01)], open_to_all=True, npc_mu=2.2, npc_ratio=30,
        open_levels=(0,), note="Asisten Manajer [A]"),
    Track("mj_korporat", "Sales/marketing korporasi", "korporat", ("manajemen",), [
        L("Sales/Marketing Executive", 4, 15, 2, .30, .06), L("Brand / Key Account Manager", 12, 35, 3, .20, .06),
        L("Sales/Marketing Manager", 25, 45, 4, .12, .06), L("Director / GM", 80, 160, 99, 0, .05)],
        open_to_all=True, open_levels=(0, 1, 2), note="Manager dinaikkan agar > KAM [A]"),
    Track("mj_startup", "Bisnis/ops startup", "startup", ("manajemen",), [
        L("Associate", 6, 12, 2, .35, .08), L("Senior Associate / Lead", 12, 25, 3, .20, .08),
        L("Manager", 25, 45, 4, .10, .08), L("Head", 50, 100, 99, 0, .10)],
        cities=("jakarta",), open_to_all=True, npc_mu=2.3, npc_ratio=10, open_levels=(0, 1), note="semua [A]"),
    Track("pns_umum", "PNS administrasi/analis (umum)", "pns", ("manajemen",), [
        L("Analis Ahli Pertama (IIIa)", 5, 8, 4, .90, 0), L("Ahli Muda", 7, 11, 4, .70, 0),
        L("Ahli Madya", 10, 15, 99, 0, 0)], city_mult=FLAT, pns=True, open_to_all=True, npc_mu=1.9,
        npc_ratio=16, open_levels=(0,), open_p=0.6, note="gapok 2,8-4,6 + tukin [DATA]"),
    # ------------------------------------------------------------ DKV
    Track("dkv_agency", "Desainer agency/in-house", "korporat", ("dkv",), [
        L("Junior Designer", 5, 6, 2, .30, .08), L("Graphic Designer (+AI)", 8, 11, 3, .20, .08),
        L("Senior / Art Director", 12, 20, 4, .12, .07), L("Creative Director", 25, 50, 99, 0, .06)],
        city_mult={"jakarta": 1.0, "kota_menengah": 0.75, "daerah": 0.65}, npc_mu=1.8, npc_ratio=8,
        open_levels=(0, 1, 2), weights={"portofolio": 1.2}, note="AD & CD [A]"),
    Track("dkv_uiux", "UI/UX designer produk digital", "startup", ("dkv", "informatika"), [
        L("UI/UX Designer", 5.4, 9.5, 2, .25, .08), L("Mid Product Designer", 8, 14, 3, .20, .08),
        L("Senior Product Designer", 12, 28, 3, .12, .06), L("Design Lead", 20, 40, 99, 0, .06)],
        cities=("jakarta", "kota_menengah"), npc_mu=2.1, npc_ratio=10, open_levels=(0, 1, 2),
        weights={"portofolio": 1.2, "bahasa_inggris": 0.3}, note="level 2-4: jalur IT x0,8 [A]"),
    # ------------------------------------------------------------ PENDIDIKAN
    Track("gr_honorer", "Guru honorer sekolah negeri", "sekolah", ("pendidikan",), [
        L("Guru Honorer", 1.0, 3.0, 99, 0, .05)], city_mult=FLAT, npc_mu=1.2, npc_ratio=2, open_p=1.0,
        open_levels=(0,), req_major=("pendidikan",), note="SD ~1,2; SMA ~2,7 [DATA]"),
    Track("gr_pppk", "Guru PPPK", "pns", ("pendidikan",), [
        L("PPPK Gol. IX", 3.2, 5.3, 4, .90, .02), L("PPPK Gol. IX (berkala)", 3.8, 6.0, 99, 0, .02)],
        city_mult=FLAT, pns=True, npc_mu=9, npc_ratio=1, open_p=0.0, open_levels=(), req_major=("pendidikan",),
        note="masuk lewat seleksi PPPK tahunan, bukan lowongan"),
    Track("gr_pns", "Guru PNS", "pns", ("pendidikan",), [
        L("Guru Ahli Pertama (IIIa)", 4, 7, 4, .90, 0), L("Guru Ahli Muda", 5, 8.5, 4, .70, 0),
        L("Guru Ahli Madya", 6.5, 11, 99, 0, 0)], city_mult=FLAT, pns=True, npc_mu=1.9, npc_ratio=16,
        open_levels=(0,), open_p=0.6, req_major=("pendidikan",),
        note="gapok+TPP daerah [A]; +TPG 1x gapok bila PPG"),
    Track("gr_swasta", "Guru sekolah swasta yayasan", "sekolah", ("pendidikan",), [
        L("Guru Yayasan", 2, 5, 4, .15, .05), L("Guru Senior / Wakasek", 4, 8, 5, .10, .05),
        L("Kepala Sekolah", 7, 15, 99, 0, .04)], npc_mu=1.6, npc_ratio=4, open_levels=(0, 1),
        req_major=("pendidikan",), note="semua [A]; swasta premium lebih tinggi"),
]

TRACK = {t.id: t for t in TRACKS}

# poin-poin khusus per jurusan
TPG_TRACKS = ("gr_pppk", "gr_pns", "gr_honorer", "gr_swasta")   # tunjangan profesi bila punya PPG
TPG_NON_ASN = 2.0       # juta/bln [DATA]
TPG_ASN_FRAC_GAPOK = 0.55   # TPG = 1x gapok; gapok ~55% dari total gaji di tabel [A]

# usaha profesi mandiri (status 'usaha' dengan jenis khusus)
PRACTICE = {
    "notaris": {"req": ("mkn",), "median": 25.0, "sigma": 0.8, "label": "Kantor notaris"},   # [A] tidak ada data
    "praktik_dokter": {"req": ("dokter",), "median": 8.0, "sigma": 0.5, "label": "Praktik dokter mandiri"},
    "freelance_dkv": {"req": (), "majors": ("dkv",), "median": 5.0, "sigma": 0.5, "label": "Freelance desain lokal", "p_zero_month": 0.20},
    "freelance_global": {"req": (), "majors": ("dkv", "informatika"), "median": 12.0, "sigma": 0.6, "label": "Freelance klien luar negeri (USD)", "usd": True,
                         "p_lose": 0.25},
    "freelance_it": {"req": (), "majors": ("informatika",), "median": 9.0, "sigma": 0.6, "label": "Freelance software"},
    "les_privat": {"req": (), "median": 4.0, "sigma": 0.4, "label": "Bimbel/les privat mandiri"},
}


def entry_exp_required(track: Track, level_idx: int) -> float:
    """Pengalaman minimal (tahun) untuk melamar level tertentu dari luar."""
    return 0.7 * sum(lv.min_years for lv in track.levels[:level_idx] if lv.min_years < 99)


def eligible(person, track: Track, level_idx: int) -> tuple:
    """(boleh_melamar, alasan_jika_tidak)."""
    lv = track.levels[level_idx]
    if track.req_major and person["major"] not in track.req_major:
        if not (track.id.startswith("gr_") and "ppg" in person["certs"]):
            return False, "jurusan tidak sesuai"
    if person["major"] not in track.majors and not track.open_to_all and not track.req_major:
        if level_idx > 0:
            return False, "lintas bidang hanya bisa level awal"
    for c in lv.req:
        if c not in person["certs"]:
            return False, f"butuh sertifikat {c}"
    if person["pengalaman"] + 0.01 < entry_exp_required(track, level_idx):
        return False, "pengalaman kurang"
    if track.id == "it_remote" and person["pengalaman"] < 4:
        return False, "pengalaman kurang"
    return True, ""
