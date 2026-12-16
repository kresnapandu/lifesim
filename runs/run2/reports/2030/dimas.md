# Laporan Tahunan — Dimas — Agustus 2030 (umur 21) — giliran 4/22

## Berita ekonomi
Tahun lalu (2029/2030): ekonomi resesi (PDB -0,8%), inflasi 1,6%, BI-Rate 5,00%. Pasar: IHSG -31%, emas +7%, Bitcoin +118%, harga rumah -3%; rupiah sekarang ±Rp26.058/USD. Gelombang PHK besar terjadi di banyak sektor; lowongan kerja jauh berkurang.

## Keadaanmu
- Status: **Mahasiswa Teknik Sipil tahun ke-4**
- Jurusan: Teknik Sipil; IPK: 3.26; pengalaman kerja: 0.0 thn; sertifikat: -
- Tinggal di: Yogyakarta (kota kuliah), kos murah (non-AC, KM luar) (zona pinggiran); gaya hidup dasar: hemat
- Pola pengeluaran: makan hemat, transport umum, hiburan hemat, liburan tidak, mudik ya, ART tidak, asuransi swasta tidak, BPJS mandiri kelas 3, zakat/sedekah 1.0% penghasilan
- Keluarga: lajang
- Atribut (0–100): skill bidang 48, jaringan 21, bahasa Inggris 51, portofolio 0, kesehatan 90, stres 16, kebahagiaan 61

## Keuangan
- **Kekayaan bersih: Rp30,8 jt** (≈ Rp28,1 jt dalam rupiah 2027)
- Kas Rp8,4 jt · deposito/RD pasar uang Rp10,2 jt · SBN Rp2,0 jt · RD pendapatan tetap Rp0,0 jt · saham Rp5,7 jt · emas Rp4,5 jt · Bitcoin Rp0,0 jt
- Saldo JHT (BPJS, terkunci): Rp0,0 jt
- Tahun lalu: uang masuk Rp46,4 jt, pengeluaran rutin Rp34,3 jt
- Pengaturan sekarang: dana darurat 3 bulan pengeluaran; alokasi sisa uang: tunai 10%, deposito 30%, sbn 15%, saham 30%, emas 15%

### Rincian pengeluaran tahun lalu
| Pos | Setahun | Per bulan |
|---|---|---|
| makan | Rp12,6 jt | Rp1,1 jt |
| sewa tempat tinggal | Rp7,5 jt | Rp0,6 jt |
| kebutuhan pribadi & gawai | Rp5,2 jt | Rp0,4 jt |
| transportasi (+pajak/servis kendaraan) | Rp3,4 jt | Rp0,3 jt |
| hiburan & nongkrong | Rp1,7 jt | Rp0,1 jt |
| mudik Lebaran | Rp1,7 jt | Rp0,1 jt |
| kondangan, arisan, sumbangan | Rp0,9 jt | Rp0,1 jt |
| listrik, air, gas, internet, pulsa | Rp0,8 jt | Rp0,1 jt |
| zakat & sedekah | Rp0,5 jt | Rp0,0 jt |

### Perkiraan biaya hidup per bulan tahun ini (kota, hunian & keluarga sekarang; termasuk rata-rata mudik/liburan)
- preset `hemat` (kos murah (non-AC, KM luar), makan hemat, transport umum, liburan tidak): Rp2,8 jt
- preset `nyaman` (kos AC + KM dalam, makan nyaman, transport ojol, liburan domestik): Rp6,6 jt
- preset `mewah` (sewa apartemen studio/1BR, makan mewah, transport ojol, liburan asia_tenggara): Rp15,6 jt
- preset `sangat_mewah` (sewa apartemen studio/1BR, makan sangat_mewah, transport ojol, liburan jauh): Rp25,8 jt
- **pilihanmu sekarang: Rp2,8 jt**

## Yang terjadi tahun lalu
- Diterima magang 3 bulan (liburan semester).

## Kabar teman seangkatan (obrolan grup alumni)
- Andi (Teknik Informatika): Mahasiswa Teknik Informatika tahun ke-4
- Bunga (Kedokteran): Mahasiswa Kedokteran tahun ke-4
- Citra (Akuntansi): Mahasiswa Akuntansi tahun ke-4
- Eka (Hukum): Mahasiswa Hukum tahun ke-4
- Fajar (Manajemen Bisnis): Mahasiswa Manajemen Bisnis tahun ke-4
- Gita (Desain Komunikasi Visual): Mahasiswa Desain Komunikasi Visual tahun ke-4
- Hadi (Pendidikan (Guru)): Mahasiswa Pendidikan (Guru) tahun ke-4

## Lowongan yang bisa kamu lamar (maks. 5, urutkan sesuai prioritas)
Kamu masih kuliah/studi. Fokus ke kuliah. Mahasiswa tahun ke-3+ bisa `magang: true`.

Catatan `keuangan`: `jual` = jual aset sekarang, misalnya `{"saham": 25}` (≤100 berarti persen kepemilikan) atau `{"emas": 100000000}` (>100 berarti nominal rupiah). `jual_rumah`/`refinance_kpr` memakai nomor properti/KPR seperti di bagian Keuangan (Properti #1 → 1).

## Format jawaban
Balas HANYA dengan satu blok JSON seperti ini (nilai sekarang sudah diisikan; ubah yang ingin kamu ubah):
```json
{
  "waktu": {
    "kerja_utama": 45,
    "belajar_skill": 15,
    "bahasa_inggris": 10,
    "sampingan": 5,
    "jaringan": 15,
    "istirahat_keluarga": 10,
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
      "tunai": 10,
      "deposito": 30,
      "sbn": 15,
      "rdpt": 0,
      "saham": 30,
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