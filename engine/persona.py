"""Kepribadian bot: 'tombol' keputusan yang bisa diacak untuk Monte Carlo dua lapis (dunia × keputusan).

DEFAULT mereproduksi persis bot lama 'orang rata-rata yang hati-hati'. sample() mengacak tombol dalam rentang
yang diambil dari perilaku 8 agent LLM di run1 (diperlebar sedikit supaya ada yang lebih boros/berani/penakut).
"""
import random

DEFAULT = {
    "nama": "default",
    "rasio_hidup": 0.65,            # biaya hidup maks sekian × penghasilan bersih (menentukan gaya hidup)
    "alokasi": {"deposito": 20, "sbn": 20, "saham": 40, "emas": 15, "bitcoin": 5},
    "jual_panik": 0.0,              # porsi saham dijual setelah IHSG jatuh >20% setahun
    "ambang_pindah_kerja": 0.20,    # melamar kerja lain kalau gaji awalnya > gaji sekarang × (1 + ambang)
    "jumlah_lamaran": 2,            # lamaran per tahun saat sudah bekerja
    "mobilitas": "bebas",           # bebas = lamar di kota mana pun; lokal = hanya kota sekarang (kecuali lama nganggur)
    "waktu": {"kerja_utama": 65, "belajar_skill": 10, "bahasa_inggris": 5, "sampingan": 5, "jaringan": 5,
              "istirahat_keluarga": 10},
    "lembur": 5,
    "mau_menikah": True,
    "umur_menikah": 25,
    "target_anak": 2,
    "umur_anak": 27,
    "bantu_ortu_maks": 0.15,        # bagian gaji bersih maks untuk orang tua
    "bayar_ortu_kali": 2.0,         # bayar tagihan medis ortu kalau dana likuid > kali × tagihan
    "beli_rumah": True,
    "umur_rumah": 28,
    "tipe_rumah": "rumah_kecil",
    "dp_persen": 20,
    "dana_darurat": 6,
    "sedekah": 2.5,
    "mudik": True,
    "kejar_spesialis": True,        # khusus dokter
}

# tombol numerik untuk analisis pengaruh (nama -> fungsi ambil nilai)
KNOBS = {
    "rasio_hidup": lambda q: q["rasio_hidup"],
    "porsi_saham": lambda q: q["alokasi"]["saham"] / sum(q["alokasi"].values()),
    "jual_panik": lambda q: q["jual_panik"],
    "ambang_pindah_kerja": lambda q: q["ambang_pindah_kerja"],
    "mobilitas_bebas": lambda q: 1.0 if q["mobilitas"] == "bebas" else 0.0,
    "jam_kerja": lambda q: q["waktu"]["kerja_utama"] + q["lembur"],
    "jam_sampingan": lambda q: q["waktu"]["sampingan"],
    "jam_keluarga": lambda q: q["waktu"]["istirahat_keluarga"],
    "menikah": lambda q: 1.0 if q["mau_menikah"] else 0.0,
    "target_anak": lambda q: q["target_anak"] if q["mau_menikah"] else 0,
    "bantu_ortu_maks": lambda q: q["bantu_ortu_maks"],
    "beli_rumah": lambda q: 1.0 if q["beli_rumah"] else 0.0,
    "rumah_menengah": lambda q: 1.0 if q["beli_rumah"] and q["tipe_rumah"] == "rumah_menengah" else 0.0,
    "dp_persen": lambda q: q["dp_persen"] if q["beli_rumah"] else 0,
    "dana_darurat": lambda q: q["dana_darurat"],
}

KNOB_LABEL = {
    "rasio_hidup": "Batas biaya hidup (× penghasilan)",
    "porsi_saham": "Porsi saham di investasi",
    "jual_panik": "Jual saham saat pasar jatuh",
    "ambang_pindah_kerja": "Ambang kenaikan gaji untuk pindah kerja",
    "mobilitas_bebas": "Mau kerja di kota lain",
    "jam_kerja": "Waktu kerja utama + lembur",
    "jam_sampingan": "Waktu kerja sampingan",
    "jam_keluarga": "Waktu istirahat/keluarga",
    "menikah": "Mau menikah",
    "target_anak": "Target jumlah anak",
    "bantu_ortu_maks": "Bantuan ke ortu (maks × gaji)",
    "beli_rumah": "Beli rumah",
    "rumah_menengah": "Rumah menengah (bukan kecil)",
    "dp_persen": "DP rumah (%)",
    "dana_darurat": "Dana darurat (bulan)",
}


def sample(seed):
    """Satu kepribadian acak, deterministik dari seed (string atau angka)."""
    r = random.Random(f"persona-{seed}")
    saham = r.uniform(10, 70)
    emas = r.uniform(0, 25)
    btc = 0.0 if r.random() < 0.8 else r.uniform(1, 10)
    rest = max(0.0, 100 - saham - emas - btc)
    dep_share = r.random()
    waktu = {"kerja_utama": r.uniform(50, 65), "belajar_skill": r.uniform(3, 15), "bahasa_inggris": r.uniform(2, 10),
             "sampingan": 0.0 if r.random() < 0.5 else r.uniform(3, 25), "jaringan": r.uniform(4, 20),
             "istirahat_keluarga": r.uniform(5, 30)}
    tot = sum(waktu.values())
    waktu = {k: round(v * 100 / tot) for k, v in waktu.items()}
    waktu["kerja_utama"] += 100 - sum(waktu.values())
    mau_menikah = r.random() < 0.85
    beli = r.random() < 0.85
    return {
        "nama": f"acak-{seed}",
        "rasio_hidup": round(r.uniform(0.40, 0.85), 3),
        "alokasi": {"deposito": round(rest * dep_share), "sbn": round(rest * (1 - dep_share)), "saham": round(saham),
                    "emas": round(emas), "bitcoin": round(btc)},
        "jual_panik": 0.0 if r.random() < 0.6 else round(r.uniform(0.2, 0.8), 2),
        "ambang_pindah_kerja": round(r.uniform(0.10, 0.60), 2),
        "jumlah_lamaran": r.choice([1, 2, 3]),
        "mobilitas": r.choice(["bebas", "lokal"]),
        "waktu": waktu,
        "lembur": r.choice([0, 0, 5, 10]),
        "mau_menikah": mau_menikah,
        "umur_menikah": r.randint(24, 32),
        "target_anak": r.choice([0, 1, 2, 2, 3]),
        "umur_anak": r.randint(26, 33),
        "bantu_ortu_maks": round(r.uniform(0.10, 0.35), 2),
        "bayar_ortu_kali": round(r.uniform(1.0, 3.0), 2),
        "beli_rumah": beli,
        "umur_rumah": r.randint(25, 36),
        "tipe_rumah": r.choice(["rumah_kecil", "rumah_kecil", "rumah_menengah"]),
        "dp_persen": r.choice([10, 20, 30, 50, 100]),
        "dana_darurat": r.choice([3, 6, 9, 12]),
        "sedekah": r.choice([0, 1, 1.5, 2.5]),
        "mudik": r.random() < 0.9,
        "kejar_spesialis": r.random() < 0.7,
    }
