# Laporan Tahunan — Bunga — Agustus 2027 (umur 18) — giliran 1/22

## Berita ekonomi
Kondisi Desember 2026 (data nyata): IHSG turun ~40% sepanjang 2026, rupiah rekor terlemah ±Rp18.400/USD, BI-Rate dinaikkan ke 6%. PDB masih tumbuh ~5,4%, inflasi ~3%. PHK naik, kelas menengah tertekan, pasar properti lesu. Pasar kerja teknologi & konstruksi (BUMN Karya) sedang lesu.

## Keadaanmu
- Status: **Mahasiswa Kedokteran tahun ke-1**
- Jurusan: Kedokteran; IPK: -; pengalaman kerja: 0.0 thn; sertifikat: -
- Tinggal di: Yogyakarta (kota kuliah), kos murah (non-AC, KM luar) (zona pinggiran); gaya hidup dasar: hemat
- Pola pengeluaran: makan hemat, transport umum, hiburan hemat, liburan tidak, mudik ya, ART tidak, asuransi swasta tidak, BPJS mandiri kelas 3, zakat/sedekah 1.0% penghasilan
- Keluarga: lajang
- Atribut (0–100): skill bidang 20, jaringan 10, bahasa Inggris 40, portofolio 0, kesehatan 90, stres 20, kebahagiaan 60

## Keuangan
- **Kekayaan bersih: Rp10,0 jt** (≈ Rp10,0 jt dalam rupiah 2027)
- Kas Rp10,0 jt · deposito/RD pasar uang Rp0,0 jt · SBN Rp0,0 jt · RD pendapatan tetap Rp0,0 jt · saham Rp0,0 jt · emas Rp0,0 jt · Bitcoin Rp0,0 jt
- Saldo JHT (BPJS, terkunci): Rp0,0 jt
- Pengaturan sekarang: dana darurat 3 bulan pengeluaran; alokasi sisa uang: tunai 20%, deposito 50%, saham 20%, emas 10%

### Perkiraan biaya hidup per bulan tahun ini (kota, hunian & keluarga sekarang; termasuk rata-rata mudik/liburan)
- preset `hemat` (kos murah (non-AC, KM luar), makan hemat, transport umum, liburan tidak): Rp2,6 jt
- preset `nyaman` (kos AC + KM dalam, makan nyaman, transport ojol, liburan domestik): Rp6,0 jt
- preset `mewah` (sewa apartemen studio/1BR, makan mewah, transport ojol, liburan asia_tenggara): Rp14,2 jt
- preset `sangat_mewah` (sewa apartemen studio/1BR, makan sangat_mewah, transport ojol, liburan jauh): Rp23,5 jt
- **pilihanmu sekarang: Rp2,6 jt**

## Kabar teman seangkatan (obrolan grup alumni)
- Andi (Teknik Informatika): Mahasiswa Teknik Informatika tahun ke-1
- Citra (Akuntansi): Mahasiswa Akuntansi tahun ke-1
- Dimas (Teknik Sipil): Mahasiswa Teknik Sipil tahun ke-1
- Eka (Hukum): Mahasiswa Hukum tahun ke-1
- Fajar (Manajemen Bisnis): Mahasiswa Manajemen Bisnis tahun ke-1
- Gita (Desain Komunikasi Visual): Mahasiswa Desain Komunikasi Visual tahun ke-1
- Hadi (Pendidikan (Guru)): Mahasiswa Pendidikan (Guru) tahun ke-1

## Lowongan yang bisa kamu lamar (maks. 5, urutkan sesuai prioritas)
Kamu masih kuliah/studi. Fokus ke kuliah. Mahasiswa tahun ke-3+ bisa `magang: true`.

## Opsi `studi_lanjut`
- `pindah_jurusan:<jurusan>` — pindah jurusan (ulang dari tahun 1, biaya tambahan sendiri)

Catatan `keuangan`: `jual` = jual aset sekarang, misalnya `{"saham": 25}` (≤100 berarti persen kepemilikan) atau `{"emas": 100000000}` (>100 berarti nominal rupiah). Deposito dan SBN juga bisa dicairkan, misalnya `{"deposito": 100}` (semua deposito) atau `{"deposito": 50000000, "sbn": 100}`; hasilnya masuk kas lalu ikut dibagi lewat `alokasi_sisa`. `jual_rumah`/`refinance_kpr` memakai nomor properti/KPR seperti di bagian Keuangan (Properti #1 → 1).

## Format jawaban
Balas HANYA dengan satu blok JSON seperti ini (nilai sekarang sudah diisikan; ubah yang ingin kamu ubah):
```json
{
  "waktu": {
    "kerja_utama": 55,
    "belajar_skill": 10,
    "bahasa_inggris": 10,
    "sampingan": 5,
    "jaringan": 10,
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