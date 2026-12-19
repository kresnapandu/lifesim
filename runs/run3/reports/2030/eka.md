# Laporan Tahunan — Eka — Agustus 2030 (umur 21) — giliran 4/22

## Berita ekonomi
Tahun lalu (2029/2030): ekonomi tumbuh normal (PDB +5,1%), inflasi 7,1%, BI-Rate 9,00%. Pasar: IHSG -5%, emas +15%, Bitcoin -29%, harga rumah +3%; rupiah sekarang ±Rp29.866/USD.

## Keadaanmu
- Status: **Mahasiswa Hukum tahun ke-4**
- Jurusan: Hukum; IPK: 3.16; pengalaman kerja: 0.0 thn; sertifikat: -
- Tinggal di: Yogyakarta (kota kuliah), kos murah (non-AC, KM luar) (zona pinggiran); gaya hidup dasar: hemat
- Pola pengeluaran: makan hemat, transport umum, hiburan hemat, liburan tidak, mudik ya, ART tidak, asuransi swasta tidak, BPJS mandiri kelas 3, zakat/sedekah 1.0% penghasilan
- Keluarga: lajang
- Atribut (0–100): skill bidang 47, jaringan 22, bahasa Inggris 56, portofolio 0, kesehatan 89, stres 17, kebahagiaan 60

## Keuangan
- **Kekayaan bersih: Rp31,2 jt** (≈ Rp26,1 jt dalam rupiah 2027)
- Kas Rp9,3 jt · deposito/RD pasar uang Rp12,0 jt · SBN Rp2,2 jt · RD pendapatan tetap Rp0,0 jt · saham Rp3,2 jt · emas Rp4,6 jt · Bitcoin Rp0,0 jt
- Saldo JHT (BPJS, terkunci): Rp0,0 jt
- Tahun lalu: uang masuk Rp46,6 jt, pengeluaran rutin Rp36,4 jt
- Pengaturan sekarang: dana darurat 3 bulan pengeluaran; alokasi sisa uang: tunai 15%, deposito 35%, sbn 20%, saham 15%, emas 15%

### Rincian pengeluaran tahun lalu
| Pos | Setahun | Per bulan |
|---|---|---|
| makan | Rp13,4 jt | Rp1,1 jt |
| sewa tempat tinggal | Rp7,9 jt | Rp0,7 jt |
| kebutuhan pribadi & gawai | Rp5,5 jt | Rp0,5 jt |
| transportasi (+pajak/servis kendaraan) | Rp3,6 jt | Rp0,3 jt |
| hiburan & nongkrong | Rp1,8 jt | Rp0,2 jt |
| mudik Lebaran | Rp1,8 jt | Rp0,2 jt |
| kondangan, arisan, sumbangan | Rp1,0 jt | Rp0,1 jt |
| listrik, air, gas, internet, pulsa | Rp0,9 jt | Rp0,1 jt |
| zakat & sedekah | Rp0,5 jt | Rp0,0 jt |

### Perkiraan biaya hidup per bulan tahun ini (kota, hunian & keluarga sekarang; termasuk rata-rata mudik/liburan)
- preset `hemat` (kos murah (non-AC, KM luar), makan hemat, transport umum, liburan tidak): Rp3,1 jt
- preset `nyaman` (kos AC + KM dalam, makan nyaman, transport ojol, liburan domestik): Rp7,2 jt
- preset `mewah` (sewa apartemen studio/1BR, makan mewah, transport ojol, liburan asia_tenggara): Rp17,0 jt
- preset `sangat_mewah` (sewa apartemen studio/1BR, makan sangat_mewah, transport ojol, liburan jauh): Rp28,1 jt
- **pilihanmu sekarang: Rp3,1 jt**

## Yang terjadi tahun lalu
- Diterima magang 3 bulan (liburan semester).

## Kabar teman seangkatan (obrolan grup alumni)
- Andi (Teknik Informatika): Mahasiswa Teknik Informatika tahun ke-4
- Bunga (Kedokteran): Mahasiswa Kedokteran tahun ke-4
- Citra (Akuntansi): Mahasiswa Akuntansi tahun ke-4
- Dimas (Teknik Sipil): Mahasiswa Teknik Sipil tahun ke-4
- Fajar (Manajemen Bisnis): Mahasiswa Manajemen Bisnis tahun ke-4
- Gita (Desain Komunikasi Visual): Mahasiswa Desain Komunikasi Visual tahun ke-4
- Hadi (Pendidikan (Guru)): Mahasiswa Pendidikan (Guru) tahun ke-4

## Lowongan yang bisa kamu lamar (maks. 5, urutkan sesuai prioritas)
Kamu masih kuliah/studi. Fokus ke kuliah. Mahasiswa tahun ke-3+ bisa `magang: true`.

## Opsi `studi_lanjut`
- `advokat` — PKPA + Ujian Profesi Advokat (±Rp7,5 jt)

Catatan `keuangan`: `jual` = jual aset sekarang, misalnya `{"saham": 25}` (≤100 berarti persen kepemilikan) atau `{"emas": 100000000}` (>100 berarti nominal rupiah). Deposito dan SBN juga bisa dicairkan, misalnya `{"deposito": 100}` (semua deposito) atau `{"deposito": 50000000, "sbn": 100}`; hasilnya masuk kas lalu ikut dibagi lewat `alokasi_sisa`. `jual_rumah`/`refinance_kpr` memakai nomor properti/KPR seperti di bagian Keuangan (Properti #1 → 1).

## Format jawaban
Balas HANYA dengan satu blok JSON seperti ini (nilai sekarang sudah diisikan; ubah yang ingin kamu ubah):
```json
{
  "waktu": {
    "kerja_utama": 50,
    "belajar_skill": 12,
    "bahasa_inggris": 12,
    "sampingan": 3,
    "jaringan": 15,
    "istirahat_keluarga": 8,
    "lembur": 0
  },
  "karier": {
    "lamar": [],
    "resign": false,
    "studi_lanjut": null,
    "magang": false,
    "mulai_usaha": null,
    "tutup_usaha": false,
    "cari_kerja_otomatis": true
  },
  "tempat_tinggal": {
    "kota": null,
    "hunian": "kos_murah",
    "zona": "pinggiran"
  },
  "gaya_hidup": "hemat",
  "pengeluaran": {
    "makan": "hemat",
    "transport": "umum",
    "hiburan": "hemat",
    "liburan": "tidak",
    "mudik": true,
    "art": false,
    "asuransi_swasta": false,
    "bpjs_kelas": 3,
    "zakat": true,
    "sedekah_persen": 1.0
  },
  "keuangan": {
    "dana_darurat_bulan": 3,
    "alokasi_sisa": {
      "tunai": 15,
      "deposito": 35,
      "sbn": 20,
      "rdpt": 0,
      "saham": 15,
      "emas": 15,
      "bitcoin": 0,
      "pelunasan_utang": 0
    },
    "jual": {},
    "beli": [],
    "pinjam": {
      "kta": 0
    },
    "jual_rumah": [],
    "refinance_kpr": [],
    "renovasi": null
  },
  "hidup": {
    "cari_pasangan": false,
    "menikah": null,
    "coba_anak": false,
    "sekolah_anak": "negeri",
    "bantu_ortu_per_bulan": 0,
    "bayar_biaya_ortu": false
  },
  "jurnal": ""
}
```