# Laporan Tahunan — Bunga — Agustus 2031 (umur 22) — giliran 5/22

## Berita ekonomi
Tahun lalu (2030/2031): ekonomi resesi (PDB -3,2%), inflasi 4,6%, BI-Rate 7,50%. Pasar: IHSG -20%, emas +6%, Bitcoin -49%, harga rumah +2%; rupiah sekarang ±Rp33.155/USD. Gelombang PHK besar terjadi di banyak sektor; lowongan kerja jauh berkurang. Anggaran infrastruktur pemerintah dipangkas; kontraktor mengurangi proyek dan pegawai.

## Keadaanmu
- Status: **Dokter muda (koas)**
- Jurusan: Kedokteran; IPK: 3.35; pengalaman kerja: 0.0 thn; sertifikat: -
- Tinggal di: Yogyakarta (kota kuliah), kos murah (non-AC, KM luar) (zona pinggiran); gaya hidup dasar: hemat
- Pola pengeluaran: makan hemat, transport umum, hiburan hemat, liburan tidak, mudik ya, ART tidak, asuransi swasta tidak, BPJS mandiri kelas 3, zakat/sedekah 1.0% penghasilan
- Keluarga: berpacaran dengan Yoga (tidak bekerja)
- **Perlu keputusan:** mau menikah tahun ini? isi `menikah` dengan sederhana/menengah/mewah (atau null)
- Atribut (0–100): skill bidang 57, jaringan 13, bahasa Inggris 52, portofolio 1, kesehatan 91, stres 30, kebahagiaan 61

## Keuangan
- **Kekayaan bersih: Rp32,4 jt** (≈ Rp25,8 jt dalam rupiah 2027)
- Kas Rp9,3 jt · deposito/RD pasar uang Rp11,5 jt · SBN Rp4,2 jt · RD pendapatan tetap Rp0,0 jt · saham Rp3,3 jt · emas Rp4,1 jt · Bitcoin Rp0,0 jt
- Saldo JHT (BPJS, terkunci): Rp0,0 jt
- Tahun lalu: uang masuk Rp45,5 jt, pengeluaran rutin Rp38,5 jt
- Pengaturan sekarang: dana darurat 3 bulan pengeluaran; alokasi sisa uang: tunai 15%, deposito 30%, sbn 25%, saham 15%, emas 15%

### Rincian pengeluaran tahun lalu
| Pos | Setahun | Per bulan |
|---|---|---|
| makan | Rp14,2 jt | Rp1,2 jt |
| sewa tempat tinggal | Rp8,4 jt | Rp0,7 jt |
| kebutuhan pribadi & gawai | Rp5,8 jt | Rp0,5 jt |
| transportasi (+pajak/servis kendaraan) | Rp3,9 jt | Rp0,3 jt |
| hiburan & nongkrong | Rp1,9 jt | Rp0,2 jt |
| mudik Lebaran | Rp1,9 jt | Rp0,2 jt |
| kondangan, arisan, sumbangan | Rp1,1 jt | Rp0,1 jt |
| listrik, air, gas, internet, pulsa | Rp0,9 jt | Rp0,1 jt |
| zakat & sedekah | Rp0,5 jt | Rp0,0 jt |

### Perkiraan biaya hidup per bulan tahun ini (kota, hunian & keluarga sekarang; termasuk rata-rata mudik/liburan)
- preset `hemat` (kos murah (non-AC, KM luar), makan hemat, transport umum, liburan tidak): Rp3,2 jt
- preset `nyaman` (kos AC + KM dalam, makan nyaman, transport ojol, liburan domestik): Rp7,5 jt
- preset `mewah` (sewa apartemen studio/1BR, makan mewah, transport ojol, liburan asia_tenggara): Rp17,8 jt
- preset `sangat_mewah` (sewa apartemen studio/1BR, makan sangat_mewah, transport ojol, liburan jauh): Rp29,4 jt
- **pilihanmu sekarang: Rp3,2 jt**

## Yang terjadi tahun lalu
- Bertemu pasangan: Yoga (saat itu tidak bekerja).
- Lulus S.Ked; mulai koas (pendidikan profesi dokter).

## Kabar teman seangkatan (obrolan grup alumni)
- Andi (Teknik Informatika): Menganggur / mencari kerja
- Citra (Akuntansi): Menganggur / mencari kerja
- Dimas (Teknik Sipil): Menganggur / mencari kerja
- Eka (Hukum): Menganggur / mencari kerja
- Fajar (Manajemen Bisnis): Menganggur / mencari kerja
- Gita (Desain Komunikasi Visual): Menganggur / mencari kerja
- Hadi (Pendidikan (Guru)): Menganggur / mencari kerja

## Lowongan yang bisa kamu lamar (maks. 5, urutkan sesuai prioritas)
Kamu masih kuliah/studi. Fokus ke kuliah. Mahasiswa tahun ke-3+ bisa `magang: true`.

Catatan `keuangan`: `jual` = jual aset sekarang, misalnya `{"saham": 25}` (≤100 berarti persen kepemilikan) atau `{"emas": 100000000}` (>100 berarti nominal rupiah). Deposito dan SBN juga bisa dicairkan, misalnya `{"deposito": 100}` (semua deposito) atau `{"deposito": 50000000, "sbn": 100}`; hasilnya masuk kas lalu ikut dibagi lewat `alokasi_sisa`. `jual_rumah`/`refinance_kpr` memakai nomor properti/KPR seperti di bagian Keuangan (Properti #1 → 1).

## Format jawaban
Balas HANYA dengan satu blok JSON seperti ini (nilai sekarang sudah diisikan; ubah yang ingin kamu ubah):
```json
{
  "waktu": {
    "kerja_utama": 67,
    "belajar_skill": 5,
    "bahasa_inggris": 6,
    "sampingan": 6,
    "jaringan": 6,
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
    "cari_kerja_otomatis": true,
    "internsip_lokasi": "jawa"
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
      "deposito": 30,
      "sbn": 25,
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
    "cari_pasangan": true,
    "menikah": null,
    "coba_anak": false,
    "sekolah_anak": "negeri",
    "bantu_ortu_per_bulan": 0,
    "bayar_biaya_ortu": false
  },
  "jurnal": ""
}
```