# Laporan Tahunan — Bunga — Agustus 2032 (umur 23) — giliran 6/22

## Berita ekonomi
Tahun lalu (2031/2032): ekonomi tumbuh normal (PDB +4,7%), inflasi 5,5%, BI-Rate 8,50%. Pasar: IHSG -8%, emas +40%, Bitcoin -41%, harga rumah -2%; rupiah sekarang ±Rp38.895/USD. Pasar keuangan bergejolak; perusahaan menahan rekrutmen dan sebagian melakukan efisiensi.

## Keadaanmu
- Status: **Dokter muda (koas)**
- Jurusan: Kedokteran; IPK: 3.39; pengalaman kerja: 0.0 thn; sertifikat: -
- Tinggal di: Yogyakarta (kota kuliah), kos murah (non-AC, KM luar) (zona pinggiran); gaya hidup dasar: hemat
- Pola pengeluaran: makan hemat, transport umum, hiburan hemat, liburan tidak, mudik ya, ART tidak, asuransi swasta tidak, BPJS mandiri kelas 3, zakat/sedekah 1.0% penghasilan
- Keluarga: berpacaran dengan Yoga (tidak bekerja)
- **Perlu keputusan:** mau menikah tahun ini? isi `menikah` dengan sederhana/menengah/mewah (atau null)
- Atribut (0–100): skill bidang 63, jaringan 15, bahasa Inggris 53, portofolio 1, kesehatan 91, stres 33, kebahagiaan 59

## Keuangan
- **Kekayaan bersih: Rp34,4 jt** (≈ Rp26,0 jt dalam rupiah 2027)
- Kas Rp8,2 jt · deposito/RD pasar uang Rp12,5 jt · SBN Rp4,5 jt · RD pendapatan tetap Rp0,0 jt · saham Rp3,2 jt · emas Rp6,0 jt · Bitcoin Rp0,0 jt
- Saldo JHT (BPJS, terkunci): Rp0,0 jt
- Tahun lalu: uang masuk Rp39,9 jt, pengeluaran rutin Rp40,3 jt
- Pengaturan sekarang: dana darurat 3 bulan pengeluaran; alokasi sisa uang: tunai 15%, deposito 30%, sbn 25%, saham 15%, emas 15%

### Rincian pengeluaran tahun lalu
| Pos | Setahun | Per bulan |
|---|---|---|
| makan | Rp14,9 jt | Rp1,2 jt |
| sewa tempat tinggal | Rp8,8 jt | Rp0,7 jt |
| kebutuhan pribadi & gawai | Rp6,1 jt | Rp0,5 jt |
| transportasi (+pajak/servis kendaraan) | Rp4,1 jt | Rp0,3 jt |
| hiburan & nongkrong | Rp2,0 jt | Rp0,2 jt |
| mudik Lebaran | Rp2,0 jt | Rp0,2 jt |
| kondangan, arisan, sumbangan | Rp1,1 jt | Rp0,1 jt |
| listrik, air, gas, internet, pulsa | Rp1,0 jt | Rp0,1 jt |
| zakat & sedekah | Rp0,4 jt | Rp0,0 jt |

### Perkiraan biaya hidup per bulan tahun ini (kota, hunian & keluarga sekarang; termasuk rata-rata mudik/liburan)
- preset `hemat` (kos murah (non-AC, KM luar), makan hemat, transport umum, liburan tidak): Rp3,4 jt
- preset `nyaman` (kos AC + KM dalam, makan nyaman, transport ojol, liburan domestik): Rp7,9 jt
- preset `mewah` (sewa apartemen studio/1BR, makan mewah, transport ojol, liburan asia_tenggara): Rp18,8 jt
- preset `sangat_mewah` (sewa apartemen studio/1BR, makan sangat_mewah, transport ojol, liburan jauh): Rp31,1 jt
- **pilihanmu sekarang: Rp3,4 jt**

## Kabar teman seangkatan (obrolan grup alumni)
- Andi (Teknik Informatika): Menganggur / mencari kerja
- Citra (Akuntansi): Menganggur / mencari kerja
- Dimas (Teknik Sipil): Engineer Konsultan — Konsultan perencana/pengawas (Daerah/kabupaten)
- Eka (Hukum): Menganggur / mencari kerja
- Fajar (Manajemen Bisnis): Menganggur / mencari kerja
- Gita (Desain Komunikasi Visual): Junior Designer — Desainer agency/in-house (Daerah/kabupaten)
- Hadi (Pendidikan (Guru)): Guru Yayasan — Guru sekolah swasta yayasan (Jakarta)

## Lowongan yang bisa kamu lamar (maks. 5, urutkan sesuai prioritas)
Kamu masih kuliah/studi. Fokus ke kuliah. Mahasiswa tahun ke-3+ bisa `magang: true`.

Catatan `keuangan`: `jual` = jual aset sekarang, misalnya `{"saham": 25}` (≤100 berarti persen kepemilikan) atau `{"emas": 100000000}` (>100 berarti nominal rupiah). Deposito dan SBN juga bisa dicairkan, misalnya `{"deposito": 100}` (semua deposito) atau `{"deposito": 50000000, "sbn": 100}`; hasilnya masuk kas lalu ikut dibagi lewat `alokasi_sisa`. `jual_rumah`/`refinance_kpr` memakai nomor properti/KPR seperti di bagian Keuangan (Properti #1 → 1).

## Format jawaban
Balas HANYA dengan satu blok JSON seperti ini (nilai sekarang sudah diisikan; ubah yang ingin kamu ubah):
```json
{
  "waktu": {
    "kerja_utama": 70,
    "belajar_skill": 4,
    "bahasa_inggris": 4,
    "sampingan": 4,
    "jaringan": 6,
    "istirahat_keluarga": 12,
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