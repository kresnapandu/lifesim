# Laporan Tahunan — Bunga — Agustus 2029 (umur 20) — giliran 3/22

## Berita ekonomi
Tahun lalu (2028/2029): ekonomi melambat (PDB +4,5%), inflasi 6,8%, BI-Rate 8,50%. Pasar: IHSG -36%, emas +5%, Bitcoin -70%, harga rumah -1%; rupiah sekarang ±Rp27.424/USD. Pasar keuangan bergejolak; perusahaan menahan rekrutmen dan sebagian melakukan efisiensi. Anggaran infrastruktur pemerintah dipangkas; kontraktor mengurangi proyek dan pegawai.

## Keadaanmu
- Status: **Mahasiswa Kedokteran tahun ke-3**
- Jurusan: Kedokteran; IPK: 3.36; pengalaman kerja: 0.0 thn; sertifikat: -
- Tinggal di: Yogyakarta (kota kuliah), kos murah (non-AC, KM luar) (zona pinggiran); gaya hidup dasar: hemat
- Pola pengeluaran: makan hemat, transport umum, hiburan hemat, liburan tidak, mudik ya, ART tidak, asuransi swasta tidak, BPJS mandiri kelas 3, zakat/sedekah 1.0% penghasilan
- Keluarga: lajang
- Atribut (0–100): skill bidang 41, jaringan 12, bahasa Inggris 47, portofolio 1, kesehatan 91, stres 22, kebahagiaan 59

## Keuangan
- **Kekayaan bersih: Rp16,7 jt** (≈ Rp15,0 jt dalam rupiah 2027)
- Kas Rp8,4 jt · deposito/RD pasar uang Rp5,5 jt · SBN Rp0,0 jt · RD pendapatan tetap Rp0,0 jt · saham Rp1,6 jt · emas Rp1,2 jt · Bitcoin Rp0,0 jt
- Saldo JHT (BPJS, terkunci): Rp0,0 jt
- Tahun lalu: uang masuk Rp41,1 jt, pengeluaran rutin Rp34,0 jt
- Pengaturan sekarang: dana darurat 3 bulan pengeluaran; alokasi sisa uang: tunai 20%, deposito 50%, saham 20%, emas 10%

### Rincian pengeluaran tahun lalu
| Pos | Setahun | Per bulan |
|---|---|---|
| makan | Rp12,5 jt | Rp1,0 jt |
| sewa tempat tinggal | Rp7,4 jt | Rp0,6 jt |
| kebutuhan pribadi & gawai | Rp5,1 jt | Rp0,4 jt |
| transportasi (+pajak/servis kendaraan) | Rp3,4 jt | Rp0,3 jt |
| hiburan & nongkrong | Rp1,7 jt | Rp0,1 jt |
| mudik Lebaran | Rp1,7 jt | Rp0,1 jt |
| kondangan, arisan, sumbangan | Rp0,9 jt | Rp0,1 jt |
| listrik, air, gas, internet, pulsa | Rp0,8 jt | Rp0,1 jt |
| zakat & sedekah | Rp0,4 jt | Rp0,0 jt |

### Perkiraan biaya hidup per bulan tahun ini (kota, hunian & keluarga sekarang; termasuk rata-rata mudik/liburan)
- preset `hemat` (kos murah (non-AC, KM luar), makan hemat, transport umum, liburan tidak): Rp2,9 jt
- preset `nyaman` (kos AC + KM dalam, makan nyaman, transport ojol, liburan domestik): Rp6,7 jt
- preset `mewah` (sewa apartemen studio/1BR, makan mewah, transport ojol, liburan asia_tenggara): Rp15,9 jt
- preset `sangat_mewah` (sewa apartemen studio/1BR, makan sangat_mewah, transport ojol, liburan jauh): Rp26,3 jt
- **pilihanmu sekarang: Rp2,9 jt**

## Kabar teman seangkatan (obrolan grup alumni)
- Andi (Teknik Informatika): Mahasiswa Teknik Informatika tahun ke-3
- Citra (Akuntansi): Mahasiswa Akuntansi tahun ke-3
- Dimas (Teknik Sipil): Mahasiswa Teknik Sipil tahun ke-3
- Eka (Hukum): Mahasiswa Hukum tahun ke-3
- Fajar (Manajemen Bisnis): Mahasiswa Manajemen Bisnis tahun ke-3
- Gita (Desain Komunikasi Visual): Mahasiswa Desain Komunikasi Visual tahun ke-3
- Hadi (Pendidikan (Guru)): Mahasiswa Pendidikan (Guru) tahun ke-3

## Lowongan yang bisa kamu lamar (maks. 5, urutkan sesuai prioritas)
Kamu masih kuliah/studi. Fokus ke kuliah. Mahasiswa tahun ke-3+ bisa `magang: true`.

Catatan `keuangan`: `jual` = jual aset sekarang, misalnya `{"saham": 25}` (≤100 berarti persen kepemilikan) atau `{"emas": 100000000}` (>100 berarti nominal rupiah). Deposito dan SBN juga bisa dicairkan, misalnya `{"deposito": 100}` (semua deposito) atau `{"deposito": 50000000, "sbn": 100}`; hasilnya masuk kas lalu ikut dibagi lewat `alokasi_sisa`. `jual_rumah`/`refinance_kpr` memakai nomor properti/KPR seperti di bagian Keuangan (Properti #1 → 1).

## Format jawaban
Balas HANYA dengan satu blok JSON seperti ini (nilai sekarang sudah diisikan; ubah yang ingin kamu ubah):
```json
{
  "waktu": {
    "kerja_utama": 65,
    "belajar_skill": 5,
    "bahasa_inggris": 8,
    "sampingan": 7,
    "jaringan": 5,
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
      "tunai": 20,
      "deposito": 50,
      "sbn": 0,
      "rdpt": 0,
      "saham": 20,
      "emas": 10,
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