# LifeSim Indonesia: Aturan Main (draf v0.1)

Delapan orang lahir dengan kecerdasan sama, dari keluarga menengah yang sama, masuk kampus yang sama, tapi beda jurusan. Simulasi ini mencatat bagaimana hidup dan kekayaan mereka berkembang dari umur 18 (2027) sampai umur 40 (2049).

Sumber angka ada di `research/`, yaitu `makro.md`, `karier_A.md`, dan `karier_B.md`. Setiap angka di dokumen ini diberi label:
- **[DATA]**: diambil dari sumber (resmi atau media), lihat file riset.
- **[ASUMSI]**: dirancang sendiri karena data tidak ada. Angka berlabel ini yang paling layak didiskusikan atau diubah.

---

## 1. Prinsip

1. **Agent memutuskan, engine yang menentukan hasil.** Agent hanya memilih dari opsi yang diberikan engine. Semua hasil (diterima kerja, naik gaji, untung atau rugi investasi, sakit) dihitung engine Python dengan RNG ber-seed.
2. **Satu-satunya variabel adalah jurusan.** Model, prompt kepribadian, modal awal, keluarga, kota asal, dan kampus dibuat sama untuk semua.
3. **Agent tidak tahu masa depan.** Agent hanya melihat kondisi tahun ini dan berita ekonomi yang bersifat publik. Tahun krisis tidak diberitahukan sebelumnya.
4. **Rupiah dibandingkan secara riil.** Skor akhir dihitung dalam rupiah harga 2027 (dikoreksi inflasi), supaya angka 2049 tidak menipu.
5. **Bisa diulang.** Seed, semua lemparan dadu, keputusan, dan jurnal dicatat ke `runs/<run_id>/`.
6. **Keputusan tahunan, kekayaan harian.** Agent memutuskan setahun sekali. Engine menghitung harga pasar, bunga, gaji (tanggal 25), dan biaya hidup (tanggal 1) **setiap hari**, lalu mencatat kekayaan bersih tiap orang per hari ke `daily_wealth.csv` (±8.000 hari × 8 orang).
7. **Hoki dipisah per orang.** Hoki pribadi (sakit, PHK, jodoh) memakai RNG per orang per tahun, sedangkan pasar memakai RNG bersama. Dengan begitu keputusan satu orang tidak mengubah hoki orang lain.

---

## 2. Pemeran

| # | Nama | Jurusan | Lama studi sampai bisa bekerja penuh |
|---|---|---|---|
| 1 | Andi | Teknik Informatika | 4 thn |
| 2 | Bunga | Kedokteran | ±7 thn (preklinik 3,5 + koas 1,5–2 + UKMPPD + internsip 1) [DATA] |
| 3 | Citra | Akuntansi | 4 thn |
| 4 | Dimas | Teknik Sipil | 4 thn |
| 5 | Eka | Hukum | 4 thn, lalu advokat setelah PKPA + UPA + magang 2 thn [DATA] |
| 6 | Fajar | Manajemen Bisnis | 4 thn |
| 7 | Gita | DKV | 4 thn |
| 8 | Hadi | Pendidikan (guru) | 4 thn, PPG 1 thn bersifat opsional [DATA] |

Nama dibuat netral dan acak supaya tidak memancing stereotip. Satu orang dijalankan oleh satu subagent Claude Code, dan setiap tahun subagent yang sama dilanjutkan memakai SendMessage.

---

## 3. Titik awal (Agustus 2027, umur 18)

| Hal | Nilai | Label |
|---|---|---|
| Keluarga | Orang tua karyawan swasta dan PNS di kota menengah, penghasilan RT ±Rp15 jt/bln | [ASUMSI] |
| Kampus | PTN top di Yogyakarta, biaya mengikuti UKT UGM 2026/27 golongan 4 | [DATA] untuk tarif, [ASUMSI] untuk golongan |
| Biaya kuliah | Ditanggung orang tua penuh selama masa studi normal (+1 tahun toleransi). Setelah itu ditanggung sendiri | [ASUMSI] |
| Uang saku | Rp2,5 jt/bln dari orang tua selama kuliah (biaya hidup lajang hemat di Yogya ±Rp2,8–3,5 jt, sisanya cari sendiri) | [ASUMSI], acuan [DATA] |
| Tabungan awal | Rp10 jt | [ASUMSI] |
| Utang | 0 | — |
| Rezim ekonomi 2027 | **Tekanan finansial** (BI-Rate 6%, rupiah ±Rp18.400/USD, IHSG ≈ −40% YTD 2026) | [DATA] |
| Atribut awal | Semua sama (lihat §5) | — |

**Catatan Kedokteran:** UKT FK jauh lebih mahal (UGM sampai Rp24,7 jt/semester) [DATA]. Orang tua tetap menanggungnya, sesuai asumsi "keluarga sama, bayar kuliah anaknya". Konsekuensinya, uang keluarga yang terpakai untuk Bunga jauh lebih besar. Ini dicatat sebagai "biaya keluarga", di luar kekayaan pribadi, dan ditampilkan terpisah di laporan akhir.

---

## 4. Alur satu giliran (1 tahun)

```
1. Engine  : susun "Laporan Tahunan" per orang (keadaan, berita tahun lalu, lowongan, keputusan yang menunggu)
2. Agent   : baca laporan → balas KEPUTUSAN (JSON) + JURNAL
3. Engine  : validasi keputusan (opsi tidak valid → bagian itu "tidak berubah", agent diberi tahu tahun depan)
4. Engine  : undi rezim ekonomi tahun ini (agent tidak tahu) → jalur harga HARIAN semua aset
5. Engine  : jalankan keputusan awal tahun (jual/beli aset, rumah, nikah, studi, usaha)
6. Engine  : pasar kerja ronde 1, diselesaikan SEKALIGUS untuk semua orang + pelamar NPC
7. Engine  : jadwalkan kejadian acak per orang (PHK, sakit, jodoh, anak, ortu, penipuan, dst.) pada hari tertentu
8. Engine  : LOOP HARIAN 1 Agt – 31 Jul:
               tgl 1  → biaya hidup, sekolah anak, bantuan ortu, cicilan KPR/kendaraan/KTA
               tgl 25 → gaji bersih (pajak+BPJS), THR (Maret/April), sampingan, usaha, pasangan, sewa
                        → lunasi kartu kredit/pinjol → sisa di atas dana darurat diinvestasikan sesuai alokasi
               setiap hari → bunga, harga pasar, kejadian terjadwal, kas negatif ditutup otomatis, catat kekayaan
               hari ke-120 & 240 → pasar kerja ronde 2 & 3 untuk yang menganggur (otomatis)
9. Engine  : akhir tahun: naik jabatan/gaji, kemajuan kuliah/studi, sertifikat, atribut, umur +1
```

Urutan ini selalu sama supaya tidak ada orang yang diuntungkan oleh urutan pemrosesan.

---

## 5. Atribut orang

| Atribut | Skala | Awal | Naik karena | Turun karena |
|---|---|---|---|---|
| `skill_inti` | 0–100 | 20 | belajar, bekerja di bidang yang sama | tidak dipakai (−3/thn), ganti bidang (reset sebagian) |
| `ipk` | 0–4 | — | jam belajar selama kuliah | kerja sambilan berlebihan |
| `pengalaman` | tahun | 0 | bekerja di bidang yang sama | — |
| `jaringan` | 0–100 | 10 | organisasi, magang, waktu networking | pindah kota (−30%) |
| `bahasa_inggris` | 0–100 | 40 | waktu belajar | — |
| `portofolio` | 0–100 | 0 | proyek sampingan, freelance (penting untuk Informatika dan DKV) | — |
| `kesehatan` | 0–100 | 90 | olahraga, istirahat | umur (−0,5/thn setelah 30), stres tinggi, sakit |
| `stres` | 0–100 | 20 | lembur, utang, menganggur, konflik keluarga | istirahat, liburan, punya tabungan darurat |
| `kebahagiaan` | 0–100 | 60 | lihat §11 | lihat §11 |

Semua atribut punya **kecerdasan yang sama** (ditanamkan sebagai pengali belajar 1,0 untuk semua orang).

---

## 6. Ekonomi makro

### 6.1 Rezim ekonomi (rantai Markov)

| Rezim | Peluang masuk per tahun (dari Normal) | Durasi | PDB | Dampak |
|---|---|---|---|---|
| Normal | — | — | ~5,0% (sd 0,5) | baseline |
| Tekanan finansial | 13% | 1 thn (30% lanjut tahun ke-2) | 4–5% | saham −15 s.d. −50%, rupiah −10 s.d. −25%, BI-Rate +1–2 pp |
| Resesi | 5% | 1 thn, pulih 1–2 thn | −2 s.d. −4% | PHK ×3, lowongan −40%, saham −20 s.d. −30% |
| Krisis berat (ala 1998) | 1% | 2 thn | −10 s.d. −15% | inflasi 20–60%, rupiah −70%, saham −60%, PHK ×4 |

Peluang guncangan besar ≈19%/thn, cocok dengan 6 kejadian dalam 30 tahun [DATA]. Dalam 22 tahun, rata-rata akan ada 3–4 guncangan.

### 6.2 Inflasi dan bunga [DATA → parameter]

| Parameter | Nilai |
|---|---|
| Inflasi Normal | mean 3,0%, sd 1,2%, AR(1) ρ=0,5, minimum 0,5% |
| Inflasi saat tekanan | +1,5 pp |
| BI-Rate | inflasi + 2,5 pp (Normal); +1,5 pp saat tekanan; mulai 6,00% |
| Deposito 12 bln | BI-Rate − 1,5 pp, pajak bunga 20% |
| Kenaikan UMP | inflasi + 2,5 pp |

### 6.3 Instrumen investasi (nominal IDR/thn, rezim Normal)

| Instrumen | Mean | Sd | Saat krisis | Likuiditas |
|---|---|---|---|---|
| Tabungan | 0,75% | 0 | sama | langsung |
| Deposito / RD pasar uang | BI-Rate − 1,5 pp | 0,7% | ikut BI-Rate | langsung (deposito: penalti kecil kalau dicairkan sebelum jatuh tempo) |
| SBN ritel (ORI/SBR) | kupon 5,5–6,9%, dikunci saat beli | 0 | kupon baru naik | tenor 2–3 thn |
| RD pendapatan tetap | 6,5% | 5% | −5 s.d. −10% | 1 minggu |
| Saham / RD saham (IHSG) | 10% | 22% | −25 s.d. −60% | langsung, tapi jual saat jatuh = rugi nyata |
| Emas | 8% | 15% | +10 s.d. +30% saat rupiah jatuh | langsung, spread 5% |
| Properti (rumah/apartemen) | rumah 3% / apt 1% harga + sewa neto 2,5% / 3,5% | 3% | rumah −8%, apt −12% | rendah, biaya beli 5% + jual 6% (lihat 7.2) |
| Bitcoin | 15% | 70% | crash −50 s.d. −75% dengan peluang ~25%/thn, tidak terkait rezim domestik | langsung |
| Usaha sendiri | lihat §9 | — | — | rendah |

Korelasi: saham–emas ≈ 0, saham–pelemahan rupiah ≈ −0,5, emas–pelemahan rupiah ≈ +0,5. Distribusinya lognormal, dengan lompatan crash lewat rezim.

> **Rata-rata ke depan sengaja dipasang di bawah angka historis** (historis 2005–2025: saham 10,8%, emas 14,7%, BTC 71% per tahun). Tujuannya supaya strategi "all-in aset yang lagi naik" tidak otomatis menang. [ASUMSI, bisa diubah]

### 6.4 Pajak & potongan gaji [DATA]

- PPh 21: 5% (≤60 jt), 15% (≤250 jt), 25% (≤500 jt), 30% (≤5 M), 35% di atasnya. PTKP TK/0 Rp54 jt, ditambah Rp4,5 jt kalau kawin dan Rp4,5 jt per tanggungan (maks. 3). Biaya jabatan 5% (maks. Rp6 jt/thn).
- Karyawan: JHT 2%, JP 1% (upah maks. ±Rp10,5 jt), BPJS Kesehatan 1% (upah maks. Rp12 jt).
- JHT menjadi aset yang terkunci, bisa dicairkan saat PHK atau resign.
- Freelancer dan pemilik usaha membayar pajak final UMKM 0,5% dari omzet (omzet ≤Rp500 jt bebas pajak). Penerapannya disederhanakan. [ASUMSI]
- Event kebijakan: PTKP naik pada 2027 dengan besaran acak +10–25%. [ASUMSI]

### 6.5 Kredit [DATA]

| Produk | Bunga/thn | Aturan |
|---|---|---|
| KPR komersial | fixed 5% selama 3 thn, lalu floating = BI-Rate + 6 pp | tenor 15–20 thn, DP 10–20%, cicilan maks. 35% pendapatan bersih |
| KPR subsidi FLPP | 5% tetap, DP 1% | rumah ≤Rp185 jt, penghasilan ≤Rp12 jt (lajang) / ≤Rp14 jt (menikah) |
| Kredit kendaraan | 10% efektif | [ASUMSI] |
| KTA | 22% | plafon 3× gaji bulanan |
| Kartu kredit | 21% | dipakai otomatis kalau kas negatif |
| Pinjol | 75% (standar; berubah ikut kebijakan OJK: ketat ±36%, longgar ±110%) | darurat terakhir, plafon 30% gaji (ketat 20%, longgar 40%); total biaya maksimal 100% dari pokok (aturan OJK) |

Kalau kas kurang, engine otomatis menutupnya dengan urutan: deposito → RD → emas → saham → BTC → SBN → kartu kredit → pinjol → jual paksa kendaraan/rumah (diskon 15%) → **gagal bayar** (akses kredit tertutup 5 tahun, stres naik). Setiap kali ada uang lebih, kartu kredit dan pinjol dilunasi dulu secara otomatis.

---

## 7. Biaya hidup, tempat tinggal & properti (harga 2026, naik mengikuti inflasi) [DATA → parameter]

Sumber angka: `research/biaya_hidup.md` (BPS, PLN, BPJS, BAZNAS, Mamikos, Rumah123, Colliers, JLL, Numbeo, media 2025–2026). Hampir semua angka per pos adalah **[ESTIMASI]** yang diturunkan dari data tersebut. Peluang risiko (banjir, mangkrak) adalah **[ASUMSI]**.

### 7.1 Pengeluaran per pos

Biaya hidup tidak lagi satu angka paket. Engine menghitung **per pos setiap bulan** dari pilihan agent, kota, tempat tinggal, dan jumlah anggota keluarga (dewasa + anak sesuai umur):

| Pos | Pilihan agent | Contoh Jakarta (hemat / nyaman / mewah) |
|---|---|---|
| Sewa | `hunian`: kos_murah, kos_ac, apartemen_sewa, kontrak_kecil/menengah/besar, dengan_ortu, rumah_sendiri; `zona` pinggiran/pusat (pusat ±1,6× sewa) | kos 0,9 / 1,8 jt; kontrakan keluarga 2,0 / 3,5 / 8,0 jt |
| Makan | `makan`: minim/hemat/nyaman/mewah/sangat_mewah; anak 0,3–0,8× dewasa | 1,4 / 2,5 / 5,0 jt per dewasa |
| Transport | `transport`: jalan_kaki/umum/ojol/motor/mobil (motor/mobil harus punya). Tinggal di pinggiran tapi kerja di kota → ×1,6 dan stres +5 | 0,4 / motor 0,3+0,1 / mobil 2,6+0,9 jt |
| Listrik, air, gas, internet, pulsa | mengikuti tingkat `hiburan` (tingkat konsumsi) | per rumah tangga 0,35 / 1,1 / 2,2 jt |
| Kebutuhan pribadi, pakaian, gawai | idem | 0,5 / 1,1 / 3,3 jt per dewasa |
| Hiburan, kondangan | `hiburan` | 0,3 / 1,0 / 3,4 jt |
| Kesehatan | BPJS mandiri (`bpjs_kelas`, hanya kalau tidak bekerja kantoran), `asuransi_swasta` | 35 rb / 100 rb / 150 rb per orang; asuransi swasta 0,45–0,75 jt |
| Bayi <3 thn | ikut tingkat `makan` | 0,6 / 1,35 / 2,7 jt per bayi |
| ART | `art` | 3,2 jt |
| Zakat & sedekah | `zakat` (2,5% gaji bruto bila ≥ nisab Rp7,64 jt/bln), `sedekah_persen` | dipotong dari penghasilan |
| Mudik Lebaran | `mudik` (bulan THR) | 3,5 / 7 / 15 jt per keluarga |
| Liburan | `liburan`: tidak/domestik/asia_tenggara/jauh (Juni/Juli) | 2,5 / 7 / 20 jt per orang |

`gaya_hidup` (hemat/nyaman/mewah/sangat_mewah) adalah **preset** yang mengisi semua pos sekaligus. Agent boleh menimpa tiap pos lewat `pengeluaran`.

Contoh total per bulan (harga 2026, termasuk rata-rata mudik/liburan):

| Profil | Jakarta | Kota menengah | Daerah |
|---|---|---|---|
| Mahasiswa di Yogya, hemat | – | 2,5 jt | – |
| Lajang hemat / nyaman / mewah | 3,9 / 7,7 / 24 jt | 3,1 / 6,1 / 18 jt | 2,2 / 4,6 / 12,7 jt |
| Keluarga 2 anak hemat / nyaman / mewah | 10 / 20 / 51 jt | 7,6 / 15 / 37 jt | 5,6 / 11 / 26,5 jt |

Pembanding: menurut SBH 2022, rata-rata pengeluaran rumah tangga di Jakarta Rp14,9 jt/bln, dan di Cilacap Rp5,4 jt.

**Kebutuhan dasar.** Makan `minim` (di bawah garis kemiskinan) menurunkan kesehatan 3 poin per tahun. Setiap bulan kas tidak cukup sehingga harus memakai kartu kredit, pinjol, atau jual paksa, kesehatan turun 0,5 dan kebahagiaan ikut turun. Tempat tinggal yang kekecilan untuk keluarga otomatis diganti ke yang cukup.

Kebahagiaan dari pola hidup: makan −6…+4, hiburan −1…+4, liburan −1…+4, tempat tinggal −2 (kos murah) sampai +4 (rumah sendiri), tidak mudik −2, punya ART + anak +2 dan stres −4, zakat/sedekah sampai +3.

### 7.2 Properti

| Tipe (`beli.tipe`) | Jakarta pinggiran (Bodetabek) | Kota menengah | Daerah | Muat |
|---|---|---|---|---|
| rumah_subsidi (FLPP) | 185 jt | 166 jt | 166 jt | 4 orang |
| rumah_kecil (LB ≤60 m²) | 600 jt | 350 jt | 250 jt | 5 |
| rumah_menengah | 1,4 M | 1,1 M | 800 jt | 8 |
| apartemen_studio | 270 jt | 300 jt | 270 jt | 2 |
| apartemen_2br | 500 jt | 550 jt | 500 jt | 4 |

- **Zona pusat:** rumah ×1,9 / 1,6 / 1,3, apartemen ×2,2 / 1,3 / 1,2.
- **Kondisi:**
  - `baru`: siap huni.
  - `inden`: diskon 10%, serah terima 1–2 tahun. Ada peluang telat 1 tahun (10% rumah, 25% apartemen) dan peluang **mangkrak** 3–5 tahun dengan nilai −50% selama mangkrak (1% rumah, 3% apartemen) [ASUMSI]. Cicilan tetap jalan selama menunggu.
  - `second`: diskon 15% ditambah renovasi awal 6%.
- **Indeks harga:** rumah dan apartemen punya indeks harga sendiri, nominal, bergerak harian. Kenaikan normal: rumah +3%/thn, apartemen +1%/thn. Krisis: rumah −8%, apartemen −12%. Data 2026 menunjukkan pasar stagnan (IHPR +0,6%).
- **Transaksi:** biaya beli 5%, biaya jual 6%.
- **Biaya kepemilikan:** rumah 1,15%/thn untuk perawatan + PBB. Apartemen 0,6%/thn + IPL Rp13,5 rb/m²/bln.
- **Disewakan:** properti yang tidak dihuni otomatis disewakan dengan yield **neto** rumah 2,5%, apartemen 3,5%, sudah dikurangi kekosongan 8% / 17% dan pajak sewa.
- **Banjir** (hanya rumah tapak): peluang per tahun Jakarta pinggiran 5%, pusat 3%, kota lain 2–2,5%. Setiap rumah punya faktor kerawanan acak 0,3–2,5×. Biaya perbaikan Rp6 jt (70%) atau Rp25 jt (30%).
- **KPR konvensional:** bunga tetap 7% selama 3 tahun, lalu mengambang BI-Rate + 6% (sekarang ±12%) [DATA: survei BI 7,42%, floating 11–13,5%]. **KPR syariah:** margin tetap 9% sepanjang tenor. **FLPP:** 5% tetap, DP 1%, penghasilan ≤Rp12 jt (lajang) / ≤Rp14 jt (menikah), dan belum punya rumah. DP minimal 10%. Semua cicilan maksimal 35% penghasilan bersih rumah tangga.
- **Refinancing/take over:** biaya 3,5% sisa pokok + Rp3 jt, dapat bunga tetap BI-Rate + 1% selama 3 tahun.
- **Renovasi:** menambah nilai rumah 60% dari biayanya.
- **Pindah kota:** properti tidak ikut pindah. Kalau punya properti yang cukup luas di kota tempat tinggal, otomatis dihuni, kecuali dibeli dengan `dihuni: false`. Yang tidak dihuni disewakan.

**Biaya besar lain** [DATA]: pernikahan sederhana Rp30–60 jt / menengah Rp100–200 jt / mewah Rp300 jt+. Melahirkan dengan BPJS Rp0–2 jt, di RS swasta Rp10–45 jt. Sekolah anak: negeri Rp4,5–10 jt/thn; swasta uang pangkal Rp10–40 jt + SPP Rp1–3 jt/bln. Motor Rp20 jt, mobil Rp265 jt (depresiasi 10%/thn).

---

## 8. Kuliah

Per tahun kuliah, agent membagi **100 poin waktu** ke:
`belajar`, `organisasi`, `magang/proyek` (bisa dilakukan mulai tahun ke-3), `kerja_sambilan`, `istirahat_sosial`.

- `ipk` = f(belajar) + noise. Kalau belajar <30 poin, ada peluang tidak lulus tepat waktu (+1 tahun).
- Organisasi menambah `jaringan`. Magang menambah `pengalaman` 0,5 dan `jaringan`, serta jadi syarat lunak untuk BUMN atau Big 4.
- Kerja sambilan memberi Rp1–3 jt/bln, tapi `ipk` turun.
- Agent boleh **pindah jurusan** di akhir tahun ke-1 (mengulang dari awal, biaya tambahan ditanggung sendiri). Ini dicatat sebagai keputusan menarik untuk dianalisis.
- **Kedokteran:** tidak bisa kerja sambilan selama koas. UKMPPD lulus dengan peluang 85% per percobaan [ASUMSI], bisa diulang tiap 3 bulan. Internsip dibayar BBH Rp3,2–6,5 jt/bln [DATA]. Kalau memilih internsip di luar Jawa, gajinya lebih tinggi dan `jaringan` −.
- **Hukum:** setelah lulus bisa PKPA (Rp5,5 jt) + UPA, magang 2 thn, lalu disumpah menjadi advokat. Jalur M.Kn (notaris) atau CPNS jaksa/hakim juga terbuka.
- **Pendidikan:** setelah lulus bisa ikut seleksi PPG (gratis, 1 thn, peluang lolos seleksi 40% [ASUMSI]). Sertifikat PPG membuka tunjangan profesi.
- **S2 / spesialis** terbuka untuk semua: 2 thn S2 (biaya Rp60–150 jt, atau beasiswa LPDP dengan peluang 20% kalau `ipk`≥3,4 dan `bahasa_inggris`≥70 [ASUMSI]). PPDS khusus dokter: 4–6 thn.

---

## 9. Kerja & karier

### 9.1 Pasar kerja bersama

Setiap tahun engine mengumumkan **daftar lowongan** per sektor. Isinya jalur, level, kota, gaji yang ditawarkan, dan jumlah slot. Jumlah slot ikut naik-turun sesuai rezim dan siklus sektor. Contohnya, anggaran PU turun membuat lowongan konstruksi berkurang [DATA: PU 2025–26].

- Setiap orang boleh melamar **maksimal 5 lowongan** di awal tahun, diurutkan sesuai prioritas. Yang masih menganggur otomatis ikut ronde 2 (hari ke-120) dan ronde 3 (hari ke-240) dengan lowongan baru yang lebih sedikit.
- Setiap lowongan juga dilamar **pelamar NPC** (jumlahnya mengikuti rasio persaingan sektor, misalnya CPNS ±16 pelamar per formasi [DATA]). Untuk posisi senior, pelamar NPC juga berpengalaman, kursinya cuma 1, dan pesaingnya lebih banyak.
- **Skor pelamar** = bobot × (skill_inti, ipk*, pengalaman, jaringan, bahasa_inggris, portofolio, S2) + noise. *Bobot IPK menurun setelah 3 tahun pengalaman.
- Slot diisi berdasarkan skor tertinggi. Kalau satu orang diterima di beberapa tempat, dia mengambil yang prioritasnya paling tinggi, lalu slot sisanya diberikan ke pelamar berikutnya.
- Agent diberi tahu **peringkatnya** di setiap lamaran (misalnya "peringkat 4 dari 37 untuk 2 kursi"), supaya bisa belajar.
- Melamar ke **bidang lain** boleh di level awal, dengan skill_inti dihitung 50% (80% untuk jalur yang terbuka bagi semua jurusan, seperti sales, MT BUMN, dan PNS umum). Jalur teknis tetap butuh jurusan yang sesuai: kedokteran, hukum, sipil, guru, Big 4, dan DJP.
- Kerja remote untuk perusahaan luar negeri dihitung sebagai kontraktor: gaji dalam USD (ikut kurs), tanpa BPJS/JHT, dan tanpa pesangon.

### 9.2 Jalur karier per jurusan

Gaji di tabel adalah gaji bulanan Jakarta dalam juta rupiah, harga 2026 [DATA kecuali ditandai]. Gaji di kota menengah ×0,7 dan di daerah ×0,6, kecuali PNS/PPPK karena tukin berlaku nasional. Lama minimal di setiap level, peluang promosi, dan risiko PHK adalah **[ASUMSI]**, karena riset tidak menemukan data per tahun.

**Informatika**

| Level | Gaji | Min. thn | Promosi/thn | PHK/thn |
|---|---|---|---|---|
| Junior Engineer | 6–10 | 2 | 35% | startup 8%, korporat 3%, BUMN 1% |
| Mid | 9–18 | 2 | 25% | sama |
| Senior | 15–35 | 3 | 15% | startup 6%, korporat 3% |
| Lead / EM | 25–50 | 3 | 8% | 6% / 3% |
| Head / VP | 60–150 | — | — | 10% |
| Unicorn/big tech | ×1,5–2,5 | | | |
| Remote luar negeri | 30–80 (setara USD, ikut kurs) | | masuk 5–10%/thn kalau Senior + Inggris ≥70 | 10% |
| PNS pranata komputer | 6–10 | 4 | naik pangkat 80%/4 thn | 0% |

**Kedokteran**

| Level | Gaji | Catatan |
|---|---|---|
| Internsip | 3,2–6,5 | wajib 1 thn |
| Dokter umum swasta | 6–15 (daerah 2–10) | PHK 5% (kontrak) |
| Dokter umum PNS/PPPK | 6–15 | lolos CPNS 10%/thn |
| PPDS | 0 (bayar 20–26 jt/smt) atau 5–10 (hospital-based) | 4–6 thn, diterima 20%/thn [ASUMSI], mundur 3%/thn, stres tinggi (22% gejala depresi [DATA]) |
| Spesialis 0–5 thn | 20–40 (daerah 15–80, 3T +30) | PHK 1% |
| Spesialis mapan | 40–100 | praktik tambahan bisa digabung |

**Akuntansi**

| Level | Gaji | Min. | Promosi | PHK |
|---|---|---|---|---|
| Big 4 Associate | 7–12 | 2 | 40% (turnover sukarela 20%) | 3% |
| Senior Associate | 13–25 | 2 | 30% | 3% |
| Manager | 27–40 | 3 | 15% | 3% |
| Senior Manager | 45–60 | 3 | 8% (wajib CPA) | 3% |
| Partner | 80–200 [ASUMSI] | — | — | 1% |
| Industri: Staff → Senior → FM → CFO | 5–10 → 9–20 → 25–60 → 50–170 | 2/3/4 | 30/20/10% | 4% (BUMN 2%) |
| PNS DJP/BPK | 8–13 | 4 | 80% | 0% |
| Jasa pembukuan/pajak sendiri | 0,5–5 per klien/bln | | +1–3 klien/thn | — |

**Teknik Sipil**

| Level | Gaji | Min. | Promosi | PHK |
|---|---|---|---|---|
| Site Engineer | 5,5–8 | 3 | 30% | BUMN Karya 6% (krisis 2023–27), swasta 6% |
| Supervisor | 9–15 | 3 | 20% | 6% |
| Site Manager | 15–25 | 4 | 12% | 5% |
| Project Manager | 20–50 | 5 | 6% | 5% |
| Tambang/migas | ×1,5–2,5 | | | 7% (siklus komoditas) |
| PNS PU | 9–12 | 4 | 80% | 0% |
| Desain/RAB sampingan | Rp10–20 jt/proyek | | 1–4 proyek/thn | — |

Catatan: kalau anggaran PU turun >20%, PHK konstruksi dikali ×1,5 dan lowongan fresh grad −25%. Penempatan proyek sering di luar kota, sehingga `jaringan` −, `stres` +, dan biaya hidup ditanggung proyek.

**Hukum**

| Level | Gaji | Min. | Promosi | PHK |
|---|---|---|---|---|
| Law firm kecil: Junior → Associate → Senior | 3,5–7 → 8–12 → 20–25 | 2/3 | 30/25/10% | 5–6% |
| Law firm top: Junior → Mid → Senior → Partner | 12–18 [ASUMSI] → 20–35 → 45–70 → 100–200+ | 2/3/4 | 35/30/15% | 5% (partner 2%) |
| In-house: Staff → Counsel → Manager → GC | 6–7 → 25–55 → 40–75 → 140–150 | 3/3/5 | 25/20/10% | 4–5% |
| Jaksa/Hakim (PNS) | 6–9 / tunjangan hakim baru mulai 46,7 | 4 | 80–90% | 0,2% |
| Notaris | [TIDAK ADA DATA] → [ASUMSI] 10–80, sangat bervariasi | butuh M.Kn + magang 2 thn + umur ≥27 | | |

Masuk law firm top: diterima ~5% per lamaran [ASUMSI], butuh IPK tinggi dan Inggris ≥70. Untuk jadi partner, perlu `jaringan` tinggi (membawa klien).

**Manajemen Bisnis**

| Level | Gaji | Min. | Promosi | PHK |
|---|---|---|---|---|
| BUMN: MT → Officer → Manajer → GM | 5–8 → 10 → 27–30 → 68–74 | 2/4/5 | 40/25/12/5% | 1% |
| Korporasi: Exec → Brand/KAM → Manager → Director | 4–15 → 12–35 → 20–30 → 160 | 2/3/4 | 30/20/12% | 6% |
| PNS | 2,8–4,6 + tukin | 4 | 90% | 0,2% |
| Wirausaha | §9.4 | | | |

**DKV**

| Level | Gaji | Min. | Promosi | PHK |
|---|---|---|---|---|
| Junior Designer | 5–6 (daerah 3,1–4,2) | 2 | 30% | 8% |
| Designer (+AI) | 8–11 | 3 | 20% | 8% |
| Senior / Art Director | 12–20 [ASUMSI] | 4 | 12% | 7% |
| Creative Director | 25–50 [ASUMSI] | — | — | 6% |
| UI/UX Designer | 5,4–9,5, lalu mengikuti jalur Informatika ×0,8 | 2 | 25% | 8% |
| Freelance lokal | rata-rata 2–8/bln, CV ±50%, 20% bulan tanpa klien [ASUMSI] | | | |
| Freelance luar negeri | US$15–35/jam × 40–100 jam/bln, potongan fee 10–20% | | klien hilang 25%/thn | |

Faktor AI: setiap tahun ada peluang 15% terjadi "gelombang AI" yang menurunkan gaji desainer non-AI −10% dan lowongan junior −20%. Efeknya berkurang kalau `skill_inti` mencakup AI (agent memilih untuk mempelajarinya). [ASUMSI, berdasarkan survei 61% freelancer terdampak AI [DATA]]

**Pendidikan (guru)**

| Level | Gaji | Peluang naik/pindah per thn | PHK |
|---|---|---|---|
| Honorer | 0,5–3,3 (SD ~1,2; SMA ~2,7) [DATA] | lolos PPPK 15%/thn (30% kalau punya PPG) | 5% |
| Honorer + PPG | + TPG Rp2 jt | sama | 5% |
| PPPK paruh waktu | 0,14–2,4 [DATA] | ke penuh waktu 20%/thn | 3% |
| PPPK penuh | 3,2–5,3 + TPG 1× gapok | gaji berkala | 2% |
| PNS Ahli Pertama → Muda | 2,8–4,6 → 3,0–5,2 + TPG + TPP daerah | 90% / 70% naik pangkat | 0,1% |
| Guru swasta yayasan | 2–5 (premium lebih tinggi) [ASUMSI] | 10% | 5% |
| Les privat sampingan | Rp100–250 rb/jam × jam sampingan [ASUMSI] | | |

### 9.3 Kenaikan gaji

- Tanpa promosi: inflasi + U(0, 3) pp. Kalau `skill_inti` di atas rata-rata level, ditambah 2 pp.
- Promosi: gaji naik +15–30% (acak), atau ke batas bawah level baru, mana yang lebih tinggi.
- Pindah kerja: tawaran +10–25% dari gaji lama.
- PNS/PPPK: kenaikan gaji berkala, ditambah penyesuaian pemerintah 0–8% per tahun (acak) [ASUMSI].
- Gaji yang disebut "setara USD" (remote luar negeri) ikut berubah sesuai kurs.

### 9.4 Usaha sendiri / wirausaha

- Modal ditentukan agent (Rp10 jt – semua aset).
- Peluang usaha **bertahan**: tahun ke-1 50%, ke-2 70%, ke-3+ 85% [DATA: opini pakar 2015, kualitasnya lemah]. Bonus +10 pp kalau jaringan ≥60 atau usahanya sesuai jurusan.
- Laba tahunan kalau bertahan: modal × lognormal(mean 25%, sd 60%). Dengan peluang 3%/thn, usaha "meledak" dan laba ×5 [ASUMSI].
- Usaha yang sesuai jurusan (software house, klinik pratama, kantor akuntan, kontraktor kecil, firma hukum, studio desain, bimbel) mendapat pengali sukses ×1,3.
- Kalau usaha gagal, modal hilang 70–100%, `stres` +20.

### 9.5 Pengangguran

- Lulusan baru yang belum dapat kerja dianggap menganggur dan tahun depan bisa melamar lagi. Selama menganggur boleh freelance atau kerja serabutan (Rp2–4 jt/bln).
- Kena PHK: pesangon 1–9 bulan gaji, tergantung masa kerja (disederhanakan) [ASUMSI], JHT bisa dicairkan, `stres` +25.
- Menganggur 1 tahun penuh: `skill_inti` −5, `kebahagiaan` −15.

---

## 10. Keputusan agent (format jawaban)

Setiap laporan tahunan diakhiri template JSON yang sudah berisi nilai saat ini. Agent cukup mengubah bagian yang ingin diubah. Contoh:

```json
{
  "waktu": {
    "kerja_utama": 65,
    "belajar_skill": 10,
    "bahasa_inggris": 5,
    "sampingan": 5,
    "jaringan": 5,
    "istirahat_keluarga": 10,
    "lembur": 5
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
    "kota": "jakarta",
    "hunian": "rumah_sendiri",
    "zona": "pinggiran"
  },
  "gaya_hidup": "nyaman",
  "pengeluaran": {
    "makan": "nyaman",
    "transport": "motor",
    "hiburan": "nyaman",
    "liburan": "domestik",
    "mudik": true,
    "art": false,
    "asuransi_swasta": false,
    "bpjs_kelas": 3,
    "zakat": true,
    "sedekah_persen": 2.5
  },
  "keuangan": {
    "dana_darurat_bulan": 6,
    "alokasi_sisa": {
      "tunai": 0,
      "deposito": 20,
      "sbn": 20,
      "rdpt": 0,
      "saham": 40,
      "emas": 15,
      "bitcoin": 5,
      "pelunasan_utang": 0
    },
    "jual": {},
    "beli": [
      {
        "jenis": "rumah",
        "tipe": "rumah_kecil",
        "kota": "jakarta",
        "zona": "pinggiran",
        "kondisi": "baru",
        "dp_persen": 20,
        "tenor": 20,
        "dihuni": true,
        "syariah": false
      }
    ],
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
    "bantu_ortu_per_bulan": 5032583,
    "bayar_biaya_ortu": false
  },
  "jurnal": "Apa yang terjadi, apa yang kurasakan, kenapa aku memutuskan ini."
}
```

- `waktu`: 6 kategori, totalnya 100 poin. Untuk mahasiswa, `kerja_utama` = kuliah, `jaringan` = organisasi, dan `sampingan` = kerja sambilan/proyek. Ada juga `lembur` (0–30 poin di atas 100): pendapatan naik 0,5% per poin dan peluang promosi ikut naik, tapi stres juga naik.
- `karier.lamar`: maksimal 5 ID lowongan dari laporan, diurutkan sesuai prioritas. `studi_lanjut`: lihat opsi di laporan (`s2`, `ppg`, `advokat`, `cpa`, `mkn`, `ppds_universitas`, `ppds_rs`, `seleksi_pppk`, `pindah_jurusan:<jurusan>`). `mulai_usaha`: usaha bermodal (`{"jenis":"usaha","bidang":...,"modal":...,"penuh_waktu":...}`) atau praktik/freelance (`{"jenis":"praktik","tipe":...}`).
- `tempat_tinggal`: `kota` hanya berlaku saat tidak terikat kerja kantor (kalau bekerja, kota ikut kantor, kecuali remote). Pilihan kota: `jakarta`/`kota_menengah`/`daerah`. `hunian` dan `zona` lihat bagian 7.1.
- `gaya_hidup`: preset `hemat`/`nyaman`/`mewah`/`sangat_mewah`. `pengeluaran` menimpa pos tertentu (bagian 7.1).
- `keuangan.alokasi_sisa` (%): `tunai`, `deposito`, `sbn`, `rdpt`, `saham`, `emas`, `bitcoin`, `pelunasan_utang`. Uang di atas dana darurat diinvestasikan **setiap bulan** sesuai alokasi ini. `jual` (per aset: ≤100 = % kepemilikan, >100 = nominal rupiah), `beli` (rumah/apartemen/motor/mobil, lihat 7.2), `pinjam.kta`, `jual_rumah` (ID), `refinance_kpr` (ID), `renovasi`.
- `hidup`: `cari_pasangan`, `menikah` (sederhana/menengah/mewah, hanya kalau sudah punya pasangan), `coba_anak`, `sekolah_anak` (negeri/swasta), `bantu_ortu_per_bulan` (rupiah), `bayar_biaya_ortu`, `pasangan_luar_kota` (`serumah`/`ldr`, lihat catatan 20 Des 2026).
- Pilihan yang tidak valid dianggap "tidak berubah". Kesalahannya dijelaskan di laporan tahun berikutnya.

---

## 11. Kehidupan pribadi

| Kejadian | Aturan |
|---|---|
| **Pasangan** | Kalau `cari_pasangan` aktif dan waktu sosial ≥10, peluang bertemu pasangan 25%/thn [ASUMSI]. Pasangan adalah NPC dengan penghasilan acak dari distribusi lulusan S1/SMA, termasuk 30% kemungkinan tidak bekerja. Agent memutuskan menikah atau tidak. |
| **Pernikahan** | Biaya dipilih sendiri. Penghasilan pasangan masuk ke rumah tangga. Profil biaya hidup berubah. `kebahagiaan` +10 (bertahap). Cerai: 2%/thn, naik kalau `stres` tinggi atau gaya hidup di atas kemampuan. Harta dibagi 50%. |
| **Anak** | Keputusan agent. Ada peluang lahir 70%/thn saat dicoba. Biaya melahirkan dan sekolah sesuai §7. `kebahagiaan` +, `stres` +, waktu berkurang. |
| **Orang tua** | Mulai umur 30, peluang 8%/thn orang tua butuh bantuan rutin Rp1–3 jt/bln atau biaya sakit Rp20–150 jt. Agent boleh menolak, tapi `kebahagiaan` dan `stres` terpengaruh. Warisan: 1%/thn setelah umur 35, Rp50–500 jt [ASUMSI]. |
| **Kesehatan** | Peluang sakit berat 0,3%/thn sebelum 30 dan 0,5%/thn di umur 30–40, naik kalau `kesehatan` <50. Biaya Rp80–250 jt; ditanggung BPJS sebagian besar (sisa 10–30%) kalau aktif. Ada juga burnout kalau `stres` >80 dua tahun berturut-turut: tidak bisa bekerja 3–6 bulan. |
| **Kejadian lain** | Ditipu investasi bodong (2%/thn, hilang 10–50% dari instrumen "berisiko"), kecelakaan kecil, rumah kebanjiran (kalau tinggal di daerah rawan), menang undian (0,2%). |
| **Kebahagiaan** | Dihitung dari: kecukupan biaya hidup terhadap gaya hidup, rasa aman (dana darurat), stres, kesehatan, hubungan (pasangan, anak), kepuasan kerja (sesuai bidang atau tidak), dan perbandingan sosial (gaji dibanding teman seangkatan) [ASUMSI, rumus dirinci di engine]. |

---

## 12. Informasi yang diterima agent

Agent **tahu**:
- Keadaan dirinya sendiri secara lengkap, termasuk riwayat dan jurnalnya sendiri.
- Berita publik: inflasi, BI-Rate, kurs, IHSG tahun lalu, PHK yang sedang marak di sektor tertentu.
- Daftar lowongan yang relevan dan terbuka untuknya.
- Kabar teman seangkatan yang kasar dan tidak lengkap, seperti obrolan reuni ("Andi katanya pindah ke unicorn"). Ini untuk perbandingan sosial. Angka kekayaan teman tidak ditampilkan.

Agent **tidak tahu**: rezim ekonomi tahun depan, angka peluang di dokumen ini, dan isi engine.

Prompt kepribadian (sama untuk semua):
> "Kamu adalah orang Indonesia biasa yang rasional. Kamu ingin hidup layak, aman secara finansial, dan bahagia, bukan sekadar kaya. Kamu belajar dari pengalaman, tapi kamu juga manusia: kamu bisa takut, bosan, atau tergoda."

---

## 13. Skor & laporan akhir

Dilaporkan per orang dalam **rupiah harga 2027**:
1. **Kekayaan bersih** = kas + deposito + SBN + RD + saham + emas + BTC + nilai rumah + nilai usaha + JHT − semua utang.
2. Total pendapatan seumur simulasi, tingkat tabungan rata-rata, dan pengeluaran pendidikan yang ditanggung keluarga.
3. Kebahagiaan rata-rata dan akhir, kesehatan akhir, dan jumlah tahun menganggur.
4. Linimasa keputusan penting (pindah kerja, investasi besar, nikah, krisis) yang dikutip dari jurnal.
5. Grafik kekayaan riil per tahun untuk kedelapan orang.

**Peringatan analisis:** satu kali jalan baru menghasilkan *cerita*, belum bisa disebut kesimpulan. Efek jurusan baru bisa dibedakan dari efek hoki kalau simulasi diulang dengan beberapa seed.

Berkas keluaran per run:
- `daily_wealth.csv`: kekayaan bersih **harian** per orang (nominal & riil, dengan rincian kas, investasi, properti, usaha, JHT, utang).
- `kekayaan_harian.html`: grafik interaktif kekayaan harian. Tahun krisis diberi warna latar.
- `summary.md`: ringkasan ekonomi per tahun, hasil akhir, linimasa peristiwa, dan kutipan jurnal.
- `state.json`: seluruh state (riwayat tahunan, jurnal, dll).

### 13.1 Pembanding: bot heuristik (kalibrasi engine)

Supaya angka engine bisa dicek kewajarannya, ada **bot "orang rata-rata yang hati-hati"**: selalu melamar kerja yang cocok, menabung, gaya hidup ≤65% penghasilan, menikah dan punya anak kalau mampu. Bot ini dijalankan di 60 seed ekonomi (`python -m engine montecarlo --seeds 60`). Hasilnya per 16 Des 2026, kekayaan bersih riil umur 40 dalam juta rupiah 2027:

| Jurusan | p10 | median | p90 |
|---|---|---|---|
| Kedokteran | 1.453 | 3.222 | 5.835 |
| Teknik Informatika | 1.798 | 3.164 | 4.779 |
| Manajemen Bisnis | 941 | 2.194 | 3.425 |
| DKV | 1.243 | 2.119 | 3.507 |
| Akuntansi | 965 | 2.087 | 3.329 |
| Hukum | 1.097 | 2.028 | 3.445 |
| Teknik Sipil | 1.176 | 1.909 | 3.272 |
| Pendidikan | 382 | 962 | 2.026 |

Gaji riil median umur 39 (bot, juta/bln rupiah 2027): Informatika ±49, Kedokteran ±85 (spesialis), Akuntansi ±35, Hukum ±39, Manajemen ±33, DKV ±25, Sipil ±22, Guru ±10. Agent LLM boleh dan **diharapkan** berbeda dari bot. Selisih itulah yang menarik.

---

## 14. Yang perlu diputuskan atau dicek

1. **Biaya kuliah Kedokteran** yang ditanggung orang tua: tetap dianggap adil, atau dihitung sebagai utang ke keluarga?
2. **Imbal hasil investasi ke depan** yang sengaja dibuat lebih rendah dari historis: setuju atau pakai angka historis?
3. **Kota setelah lulus** dipilih bebas oleh agent (Jakarta/kota menengah/daerah): setuju?
4. **Pasangan NPC**: boleh menikah sesama agent? (Ditolak di desain awal, karena pilihan "pasar kerja bersama".)
5. Angka [ASUMSI] dengan dampak terbesar: peluang promosi dan PHK, laba usaha, penghasilan notaris, dan peluang lolos PPPK.
6. Biaya token: 8 subagent × 22 giliran = ±176 pesan lanjutan per run. Konteks subagent makin panjang, jadi mungkin perlu "ringkasan masa lalu" per 5 tahun.

---

## 15. Cara menjalankan

Lihat `README.md`. Ringkasnya:

```
python -m engine new runs/run1 --seed 42        # buat dunia + laporan 2027
# subagent menulis runs/run1/decisions/2027/<id>.json
python -m engine step runs/run1                 # simulasikan 1 tahun (harian), buat laporan 2028
... ulangi sampai 2048 ...
python -m engine summary runs/run1              # ringkasan + grafik harian
```

## 16. Catatan perubahan saat engine dibangun (v0.2)

- Gaya hidup `sangat_mewah` ditambahkan, karena berpenghasilan tinggi tanpa bisa membelanjakannya tidak realistis.
- Biaya sakit saat masih kuliah atau menganggur sambil tinggal dengan orang tua dibayar orang tua (dicatat sebagai bantuan keluarga).
- Kerugian penipuan dibatasi Rp10–150 jt (harga 2026).
- Hasil kalibrasi [ASUMSI]: PPDS diterima 12%/thn (universitas) dan 6%/thn (RS); remote luar negeri sulit (±1 dari 3 anak Informatika mendapatkannya sampai umur 40); peluang naik ke level puncak dibagi dua; kenaikan skill melambat saat skill makin tinggi.
- Kerja serabutan saat menganggur Rp2 jt/bln (harga 2026).
- Belum diimplementasikan: menikah sesama agent (diputuskan tidak dibuat). Kebijakan pinjol yang berubah-ubah dan pasangan yang bekerja di luar kota ditambahkan 20 Des 2026 (lihat catatan di akhir).

## 17. Catatan perubahan v0.3 (biaya hidup per pos & properti)

- Biaya hidup paket diganti menjadi **pengeluaran per pos** (bagian 7.1). Angkanya dari riset `research/biaya_hidup.md`, dan laporan tahunan menampilkan rincian pengeluaran tahun lalu.
- Tempat tinggal menjadi pilihan eksplisit: kos, kontrakan, apartemen sewa, rumah sendiri, atau tinggal dengan orang tua, dengan zona pinggiran/pusat dan biaya komuter.
- Properti diperluas: apartemen, zona, kondisi baru/inden/second, KPR syariah, refinancing, renovasi, banjir, mangkrak, biaya kepemilikan, dan kapasitas hunian.
- **Bug diperbaiki:**
  - Harga rumah di pasar sebelumnya dikali indeks properti *dan* inflasi, jadi naik ±7%/thn. Sekarang hanya indeks properti nominal.
  - Diskon "punya rumah" sebelumnya tetap berlaku walau sudah pindah kota. Sekarang rumah hanya bisa dihuni di kotanya.
  - Batas penghasilan FLPP sebelumnya terkali satu juta dua kali, sehingga tidak pernah menolak.
- **Koreksi data:** bunga KPR tetap 5% → 7% (survei BI 2026), DP FLPP 5% → 1%, kenaikan harga rumah normal 4% → 3%/thn.
- Monte Carlo bot (60 seed) setelah perubahan ini: median kekayaan riil umur 40 hampir sama dengan v0.2 (Kedokteran 3,2 M, Informatika 3,2 M, Pendidikan 0,96 M). Bot tetap hemat; perbedaan besar baru akan terlihat dari pilihan agent LLM.

## 18. Koreksi kalibrasi saat run1 berjalan (16 Des 2026)

- **Masalah:** di run1 tahun 2031, tidak satu pun dari 7 lulusan diterima kerja walau sudah 3 ronde melamar. Peringkat mereka hampir selalu paling bawah, karena skor lulusan baru (±1,6) di bawah rata-rata pelamar NPC (1,9–2,4). Dengan bot, hanya 36% lulusan yang dapat kerja dalam tahun pertama, padahal tracer study PTN top mencatat masa tunggu rata-rata 3–6 bulan.
- **Perbaikan:** skor pelamar mendapat bonus **lulusan PTN top +0,5**, yang memudar linear sampai 0 setelah 5 tahun pengalaman. Alasannya, nama kampus paling berpengaruh di awal karier. Hasil bot: 81% dapat kerja dalam tahun pertama setelah lulus, 97% dalam 2 tahun.
- **Dampak ke Monte Carlo bot** (median riil umur 40): Informatika 3,55 M, Kedokteran 2,93 M, Akuntansi 2,54 M, Manajemen 2,53 M, DKV 2,26 M, Sipil 2,23 M, Hukum 2,09 M, Pendidikan 0,88 M.
- **Run1 diputar ulang** dari awal dengan keputusan agent yang sama untuk 2027–2031. Laporan 2027–2031 identik byte-per-byte, jadi ingatan agent tetap konsisten. Hanya hasil pasar kerja 2031 yang berubah. Versi lama disimpan di `runs/run1_old/`.
- **Koreksi kedua (16 Des 2026), pendapatan sampingan:** `SIDE_RATE` sebelumnya 2–3× terlalu tinggi. Contohnya, freelance 15% waktu memberi Andi ±Rp150 jt/thn, lebih besar dari gaji penuh lulusan baru. Tarif sekarang ≈ gaji level awal/100 × 1,2 per poin waktu: Informatika 110rb, DKV 90rb, Sipil 80rb, Akuntansi/Pendidikan 70rb, Hukum/Manajemen 60rb, dokter berlisensi 250rb (harga 2026). Run1 diputar ulang lagi: laporan 2027–2030 tetap identik, sedangkan hasil 2031 berubah karena pendapatan sampingan. Semua agent diminta memutuskan ulang 2032 dengan laporan yang sudah dikoreksi.
- **Perbaikan bug:** rumah yang baru dibeli dengan `dihuni: true` sempat tidak ditempati kalau `tempat_tinggal.hunian` di keputusan yang sama masih berisi nilai lama. Sekarang pembelian yang menang, dan laporan sudah menyertakan contoh JSON `beli`.
- **Koreksi ketiga (16 Des 2026), dua bug yang membuat Hadi bangkrut di 2033:**
  1. Saat kas negatif, engine menjual paksa rumah walau KPR-nya ±99% dari harga. Penjualan itu malah menambah utang dan memicu status gagal bayar. Sekarang rumah yang nilai jual paksanya ≤ sisa KPR tidak dijual.
  2. Biaya resepsi dulu dibayar penuh sendiri walau tabungan tidak cukup. Sekarang bagianmu **50%** dari total (`WEDDING_OWN_SHARE`), karena sisanya ditanggung keluarga pasangan dan amplop tamu [ASUMSI]. Kalau aset likuid kurang dari bagian itu, pernikahan ditunda dan muncul pesan error.

  Laporan 2027–2033 tetap identik. Hanya hasil tahun 2033 yang berubah, untuk Citra dan Hadi. Versi sebelumnya disimpan di `runs/run1_v2/`.
- **Koreksi keempat (16 Des 2026), format `jual`:** sebelumnya angka di `jual` selalu dibaca sebagai persen dan dibatasi maksimal 100. Agent yang menulis nominal rupiah (misalnya `{"saham": 120000000}`) akan menjual seluruh asetnya. Sekarang nilai ≤100 dibaca sebagai persen dan >100 sebagai rupiah. Laporan juga sudah menjelaskan formatnya. Bug ini ditemukan sebelum tahun 2040 disimulasikan, dan belum pernah terpakai di tahun-tahun sebelumnya.
- **Label bulan:** kejadian di hari terakhir tahun sempat tertulis "bulan ke-13". Sekarang dibatasi sampai bulan ke-12.
- **Koreksi kelima (16 Des 2026), pencarian kerja otomatis:**
  - **Masalahnya:** fitur ini dulu melamar lowongan di kota mana saja. Gita (sudah menikah, punya apartemen di Jakarta) kena PHK lalu otomatis "diterima" sebagai Junior Designer di kota menengah.
  - **Aturan baru:** orang yang sudah menikah atau menghuni rumah sendiri hanya dilamarkan ke lowongan di kota tempat tinggalnya.
  - **Penerapan di run1:** aturan ini dipasang lewat `state["rules"]["auto_search_rooted_from_turn"]` dan berlaku mulai giliran 14 (tahun 2041), supaya riwayat 2027–2040 tetap sama persis dengan yang dialami agent.
  - **Untuk run baru:** aturan ini berlaku sejak awal.
  - **Hasil putar ulang:** laporan 2027–2041 identik kecuali teks penjelasan. Versi sebelumnya ada di `runs/run1_v3/`.

**Monte Carlo ulang setelah semua koreksi (16 Des 2026, 60 seed)**: median kekayaan riil umur 40 (juta Rp 2027): Informatika 2.900, Kedokteran 2.653, Akuntansi 2.459, Manajemen 2.297, Sipil 2.112, Hukum 1.982, DKV 1.842, Pendidikan 775. Bot di seed 2027 (seed run1): Eka 2.921, Citra 2.916, Andi 1.800, Dimas 1.716, Gita 1.570, Fajar 1.466, Bunga 1.375, Hadi 611.

- **Koreksi keenam (16 Des 2026), FLPP wajib dihuni:** sebelumnya rumah subsidi FLPP yang tidak dihuni otomatis disewakan dan menghasilkan uang sewa. Aturan FLPP yang sebenarnya mewajibkan penerima menghuni rumah itu sendiri dan melarang menyewakannya selama subsidi berjalan. Sekarang:
  - Membeli `rumah_subsidi` harus dengan `dihuni: true` dan di kota tempat tinggal sekarang. Kalau tidak, pembelian ditolak.
  - Selama KPR FLPP belum lunas, rumah yang kosong tidak menghasilkan sewa.
  - Kalau rumah itu kosong 12 bulan, subsidi dicabut: sisa KPR menjadi bunga komersial mengambang (BI-Rate + 6%), dan sejak itu rumah boleh disewakan.
  - Setelah KPR FLPP lunas, rumah bebas disewakan.
  - Aturan ini dikendalikan oleh `rules.flpp_wajib_huni_from_turn`. Run baru memakainya dari awal. Di run1 nilainya 99 (tidak berlaku) supaya riwayatnya tetap sama.
  - **Dampak kalau aturan ini berlaku sejak awal run1** (keputusan agent sama): Citra −8,9 jt, Hadi −7,5 jt, Fajar −7,0 jt riil. Subsidi mereka dicabut di 2038, 2039 dan 2040. Peringkat tidak berubah. Bot tidak membeli rumah subsidi, jadi Monte Carlo tidak berubah.

- **Koreksi ketujuh (16 Des 2026), bot dan engine:**
  - *Bot yang sedang kuliah/PPDS terus punya anak.* Selama status mahasiswa, bot melewati aturan keluarga sehingga niat `coba_anak` lama tidak pernah dimatikan. Bot Bunga bisa punya 6 anak. Sekarang `coba_anak` dihitung ulang setiap tahun. Akibatnya bot default di seed 2027 berubah: Bunga 1.375 → 1.246 jt, Dimas 1.716 → 1.844 jt (pasar kerja bersama ikut bergeser).
  - *Engine error kalau keluarga lebih besar dari kontrakan terbesar (7 orang).* Sekarang keluarga seperti itu tinggal berdesakan di kontrakan besar.
- **Koreksi kedelapan (16 Des 2026), skala kebahagiaan:** nilai mentah kebahagiaan bisa melewati 100 (agent run1 sampai 108) lalu dipotong, sehingga "sangat baik" dan "baik sekali" sama-sama tampil 97–100. Sekarang dipakai plafon lunak: di bawah 70 tetap, di atasnya `70 + 30 × (1 − e^(−(x−70)/30))` (mentah 100 → 89, 112 → 92). Kebahagiaan tidak memengaruhi uang, jadi kekayaan tidak berubah. Aturan ini dikendalikan oleh `rules.bahagia_plafon_lunak_from_turn`; di run1 nilainya 99 (tidak berlaku). Kalau berlaku sejak awal, skor akhir agent run1 menjadi: Eka 90, Andi 88, Bunga 88, Hadi 88, Citra 87, Gita 86, Fajar 83, Dimas 78.

- **Koreksi kesembilan (16 Des 2026), gender & pasangan:** keputusan desain dari user: tidak ada pernikahan sesama jenis, dan tidak ada pernikahan antar-agent (pasangan selalu NPC). Sebelumnya agent tidak punya gender dan nama pasangan diambil acak dari daftar campuran. Sekarang `params.GENDER` menetapkan laki-laki: Andi, Dimas, Fajar, Hadi; perempuan: Bunga, Citra, Eka, Gita, dan brief agent menyebut gendernya. Nama pasangan NPC tetap diundi dari daftar yang sama (pemakaian angka acak tidak berubah), lalu ditukar dengan nama lawan jenis di pasangannya (Rani↔Yoga, Sari↔Bayu, Dewi↔Rizky, Nadia↔Arif, Lestari↔Tomi). Pasangan yang sudah ada diganti namanya lewat `tools/fix_partners.py` (state, laporan, keputusan, ingatan): run1 Andi Yoga→Rani, Citra Dewi→Rizky, Eka Nadia→Arif, Hadi Bayu→Sari; run2 Citra Lestari→Tomi, Dimas Rizky→Dewi, Fajar Arif→Nadia, Gita Dewi→Rizky. Pasangan hanya nama + penghasilan, jadi angka tidak berubah (run1 diputar ulang: identik).

- **Catatan (16 Des 2026), PPDS:** peluang lolos PPDS (`PPDS_ACCEPT`: universitas 12%, RS 6% per percobaan) masih `[ASUMSI]`, belum dikalibrasi dengan data. User memutuskan tidak dikalibrasi. Hasil Kedokteran (Bunga gagal 3× di run1 dan run2) sangat bergantung pada angka ini.

- **Koreksi kesepuluh (18 Des 2026), imbal hasil saham/emas/RDPT:**
  - **Masalahnya:** tabel §6.3 menetapkan rata-rata jangka panjang saham 10%, emas 8%, RDPT 6,5%. Engine memakai angka itu hanya untuk rezim *normal*, lalu menambahkan rezim tekanan, resesi, dan krisis yang jauh lebih buruk. Rezim tekanan sendiri −25% dan muncul di ±21% tahun. Akibatnya saham rata-rata cuma ±−2% per tahun, dengan CAGR 22 tahun median **−3,4%** nominal (lebih buruk dari deposito). Emas malah ±10,7% per tahun, dan RDPT ±4%. Karena itu di Monte Carlo porsi saham lebih besar justru merugikan (−99 jt per 1 sd).
  - **Sekarang:** angka per rezim dipilih supaya rata-rata berbobot frekuensi rezim (±72% normal, 21% tekanan, 6% resesi, 1% krisis) sama dengan tabel:

    | Aset | Normal | Tekanan | Resesi | Krisis |
    |---|---|---|---|---|
    | Saham | +16% | −2% | −12% | −45% |
    | Emas (normal) | +4,5% | | | |
    | RDPT | +8,5% | −1% | | |

    Hasil cek di 100 dunia: rata-rata tahunan saham 10,0% (CAGR median 7,2%), emas 8,4% (7,3%), RDPT 5,9%, SBN setelah pajak 5,3%, inflasi 3,5%. Tahun IHSG jatuh >20% kini ±8%, mendekati sejarah (1997, 2008). Rumah (2% per tahun, tabel 3%) dan apartemen belum diubah.
  - **run1 dan run2 tidak diubah:** hasil resminya tetap memakai return lama, karena agent memutuskan berdasarkan harga yang mereka lihat. Putar ulang dengan keputusan yang sama (`tools/replay.py`, agent tidak bereaksi ulang), kekayaan riil dalam juta:
    - run1: Eka 5.392→6.564, Citra 1.803→2.091, Andi 1.507→1.770, Gita 1.221→1.426, Bunga 1.171→1.275, Hadi 728→874, Dimas 753→877, Fajar 777→867. Urutan tidak berubah.
    - run2: Andi 3.080→4.117, Eka 3.084→3.688, Citra 1.702→2.066, Gita 1.045→1.314, Dimas 984→1.289, Hadi 942→1.210, Bunga 888→1.036, Fajar 840→1.041.
  - **Monte Carlo diulang** (`runs/mc2`, `runs/mc_player`). Median per jurusan naik ±0,2–0,5 M (Informatika 2,98 M, Pendidikan 1,19 M). Pengaruh porsi saham sekarang **+98 jt** per 1 sd, dan jual panik −45 jt. Komponen dunia naik dari 29% ke 38% variasi.

- **Cek (18 Des 2026), gaji PNS/CPNS:** dibandingkan dengan gaji pokok IIIa PP 5/2024 (Rp2,79–4,58 jt) ditambah tukin instansi: DJP peringkat 8 ±Rp8,5–12,7 jt (Perpres 37/2015), PUPR kelas 8 Rp6,35 jt (Perpres 35/2024). Gaji tahun pertama agent dalam rupiah 2027: DJP 11–12 jt, PUPR 11,3 jt, pranata komputer 9,6 jt, analis 7,9 jt, dokter puskesmas 10,7–12,3 jt, guru PPPK 5,2–7,2 jt. Semuanya dalam rentang wajar; PUPR ±10% di atas perkiraan. Angka "Rp12,7 jt" yang dulu terlihat tinggi adalah nominal setelah inflasi. **Tidak diubah.**

- **Catatan (19 Des 2026), Monte Carlo variasi keputusan (`runs/mc_jitter`, `python -m engine.mc_jitter`):** tiap klon agent run1/run2 dibuat 50 variasi dengan keputusan digeser sedikit (saham ±10, biaya hidup ±10%, menikah/anak ±2 th, karier lain 20%, dst.), lalu tiap variasi dijalankan di 200 dunia (20.000 simulasi). Tujuannya membuang hoki dunia **dan** hoki keputusan kecil. Median kekayaan riil umur 40 (juta): Andi run2 2.870, Eka run2 2.793, Eka run1 2.479, Fajar run1 2.375, Andi run1 2.334, Citra 2.066–2.200, Bunga run2 2.045, Gita 1.816–2.007, Fajar run2 1.857, Dimas 1.556–1.662, Bunga run1 1.502, Hadi 1.137–1.283. Geseran yang paling konsisten menaikkan kekayaan: mau kerja di kota lain, kerja sampingan, porsi saham. Yang paling konsisten menurunkan: batas biaya hidup lebih tinggi, anak lebih banyak, dana darurat lebih tebal. Detail di `runs/mc_jitter/laporan.md`.

- **Koreksi kesebelas (19 Des 2026), harga rumah/apartemen:** sama seperti saham di koreksi kesepuluh, tabel §6.3 (rumah 3%, apartemen 1% per tahun) dulu dipakai hanya untuk rezim normal, sehingga rata-rata nyata engine cuma rumah 2,0% dan apartemen 0,0% per tahun. Sekarang rezim normal rumah +4%, tekanan +1,5%; apartemen normal +2%, tekanan −0,5% (resesi/krisis tetap). Cek 100 dunia: rumah 2,9%/thn, apartemen 1,0%/thn. Hasil resmi run1/run2 tidak diubah; Monte Carlo (`runs/mc2`, `runs/mc_player`, `runs/mc_jitter`) diulang dengan angka baru. Median mc_jitter sesudah koreksi (juta): Andi run2 3.265 (naik dari 2.870), Eka run2 2.811, Eka run1 2.485, Fajar run1 2.394, Andi run1 2.347, Citra 2.078–2.214, Bunga 1.530–2.055, Gita 1.850–2.014, Fajar run2 1.874, Dimas 1.573–1.679, Hadi 1.152–1.291. Urutan hampir tidak berubah; yang paling terangkat pemilik rumah/properti.

- **Koreksi kedua belas (19 Des 2026), PPG Dalam Jabatan:** guru yang sudah bekerja sebagai guru PNS, PPPK, atau swasta dan lolos seleksi PPG dulu dipaksa berhenti kerja ("ikut PPG penuh waktu") dan kehilangan status PNS. Di dunia nyata guru seperti itu ikut PPG Dalam Jabatan sambil tetap mengajar. Sekarang mereka tetap bekerja dan mendapat sertifikat `ppg` di akhir tahun; honorer dan yang belum bekerja tidak berubah. Kasus ini tidak pernah terjadi di run1/run2 (keduanya tetap identik), tetapi terjadi pada Hadi di run3 tahun 2038: run3 diputar ulang dengan keputusan yang sama sampai 2038 (tujuh orang lain identik), lalu dilanjutkan. Hadi umur 30: 185 → 311 jt riil.

- **Run3 (19 Des 2026), seed 1045, parameter terbaru sejak awal:** 8 subagent baru dengan brief yang sama, 7 generasi (respawn tiap ±3 tahun dari `runs/run3/memory`). Dunianya berat di awal: 9 tahun tekanan, IHSG ±3,6%/thn, rupiah melemah ±2,7× sampai 2034. Hasil riil umur 40: Gita 1,53 M, Andi 1,35 M, Dimas 1,08 M, Fajar 0,96 M, Eka 0,89 M, Citra 0,84 M, Bunga 0,81 M, Hadi 0,56 M. Tujuh dari delapan berakhir sebagai PNS. Dibanding 30 kepribadian acak di dunia yang sama (`runs/mc2/laporan.md` bagian 6): Gita dan Andi di p50, sisanya p0–p13, tetapi kebahagiaan p77–p100. Perbandingan semua run: `runs/banding_run.md` (`python tools/compare_runs.py`).

- **Temuan (19 Des 2026), kurs USD belum dikoreksi:** `ASSET_RETURNS["usd"]` (normal +3%, tekanan +15%, resesi +8%, krisis +70%) memberi pelemahan rupiah rata-rata ±6,5%/thn, sedangkan sejarah 2000–2025 ±2–3%/thn. Di run3 dolar naik 2,7× dalam 8 tahun (6 tahun tekanan beruntun). Ini memengaruhi emas, gaji remote (USD), dan Bitcoin dalam rupiah. Belum diubah supaya run3 konsisten; kandidat koreksi berikutnya.

- **Koreksi ketiga belas (19 Des 2026), kurs USD:** pelemahan rupiah per rezim sekarang normal 0% (sd 7%), tekanan +10%, resesi +6%, krisis tetap +70%. Cek 100 dunia: rata-rata 3,2%/thn, median CAGR 2,4% (dulu 6,5% / 5,6%); 10% dunia terburuk dolar naik ≥3,6× dalam 22 tahun (dulu 7,5×). Kurs hanya memengaruhi gaji remote/freelance luar negeri dan teks kurs di laporan; emas dan Bitcoin punya drift sendiri. Hasil resmi run1–run3 tidak diubah; Monte Carlo diulang dengan angka baru.

- **Catatan (19 Des 2026), klon run3 + perbaikan fit klon:** `mc_player`/`mc_jitter` sekarang memakai run1–run3. Fit batas biaya hidup klon dulu memilih 0,30 kalau semua nilai grid seri (batas tidak mengikat di dunia asli), sehingga klon Citra run3, Hadi run1/run3, dan Eka run1 jadi super hemat di dunia lain; sekarang yang seri dipilih paling dekat dengan rasio pengeluaran asli. Median mc_jitter (juta, 50 variasi × 200 dunia): Andi run2 3.210, Eka run2 2.813, Citra run3 2.794, Andi run3 2.454, Fajar run1 2.394, Eka run1 2.383, Gita run3 2.369, …, Eka run3 1.524, Dimas run3 1.495, Hadi 1.000–1.171. Dunia run3 berada di bawah nilai strategi semua agent (−28% s.d. −70%; Citra paling sial).

- **Fitur (20 Des 2026), kebijakan pinjol berubah-ubah:** aturan OJK soal pinjol sekarang punya tiga rezim: *ketat* (bunga ±0,1%/hari ≈ 36%/thn, plafon 20% gaji), *standar* (±0,2%/hari ≈ 75%/thn, plafon 30%; sama dengan aturan lama), dan *longgar* (±0,3%/hari ≈ 110%/thn, plafon 40%). Total biaya tetap maksimal 100% pokok. Dasar data: SEOJK 19/2023 (0,3% → 0,2% → rencana 0,1%/hari) dan revisi OJK Des 2024 (0,3%/hari tenor <6 bln, 0,2% tenor >6 bln). Mulai *standar*; tiap tahun standar → ketat 12%, standar → longgar 3% (×3 saat resesi/krisis), ketat → standar 10%, longgar → standar 35% [ASUMSI]. Di 200 dunia: ±55% tahun standar, ±41% ketat, ±5% longgar, rata-rata 3 pergantian per 22 tahun. Pergantian diumumkan di berita tahunan. Undiannya memakai aliran acak sendiri, jadi ekonomi lain tidak berubah. Run1–run3 dikunci di aturan lama (`rules.pinjol_kebijakan_from_turn = 99`).
- **Fitur (20 Des 2026), pasangan bekerja di luar kota:** pasangan yang bekerja bisa dimutasi atau mendapat kerja di kota lain (2,5%/thn), dan pindah kerja agent ke kota lain juga memicu pilihan yang sama. Keputusan baru `hidup.pasangan_luar_kota`: `serumah` (bawaan; pasangan melepas pekerjaannya, peluang kerja lagi 30%/thn seperti biasa) atau `ldr` (pasangan tetap bekerja; biaya Rp1,5 jt/bln harga 2026 + 15% gajinya untuk bolak-balik dan tempat tinggal kedua, stres +6 dan kebahagiaan −4 per tahun, peluang cerai +2 pp/thn; LDR berakhir 40%/thn) [ASUMSI]. Bot dan kepribadian acak memakai `serumah`. Run1–run3 dikunci (`rules.pasangan_luar_kota_from_turn = 99`); putar ulang ketiganya tetap identik.
- **Alat (20 Des 2026), studi bagaimana-kalau (`python -m engine.whatif`, `runs/whatif/laporan.md`):** setiap keputusan besar agent (630 keputusan di run1–run3) dibatalkan atau ditunda setahun, lalu run diputar ulang di dunia yang sama. Supaya hoki tidak ikut bergeser, putar ulang dasar merekam setiap undian per orang, per tahun, per jenis kejadian (`sim.TAPE`), dan skenario memakai ulang undian jenis yang sama. Tanpa ini, misalnya, membatalkan rumah Dimas run2 mengganti jodohnya, karena cek banjir rumah memakai satu undian yang menggeser undian jodoh. Temuan: pernikahan (median −411 jt kekayaan, +7 bahagia) dan program anak (−200 s.d. −250 jt) paling konsisten mengurangi kekayaan; membeli rumah rata-rata menguntungkan (+38 jt); keputusan karier paling menentukan tetapi arahnya bergantung momen (PKPA advokat Eka run1 +6,4 M).
- **Perbaikan (20 Des 2026), fit klon mc_player:** lihat catatan klon run3 di atas.

- **Hasil (20 Des 2026), Monte Carlo dengan pinjol dan pasangan luar kota:** mc_player dan mc_jitter (klon serta variasinya memakai `serumah`) diulang dengan kedua fitur aktif. Median tanpa hoki turun 0–6% (Gita run3 2,37 → 2,25 M; Fajar run1 2,39 → 2,29 M; Hadi run3 1,00 → 0,98 M); Andi run2 tetap 3,21 M. Penyebab utamanya mutasi pasangan: pilihan `serumah` membuat sebagian rumah tangga kehilangan gaji kedua. Urutan peringkat hampir tidak berubah; Eka run1 naik melewati Fajar run1, dan Andi run1 melewati Gita run3. Bot default jurusan turun 3–6%.

- **Catatan (21 Des 2026), peringkat jurusan dan kekayaan per bulan (`runs/mc_bulanan`, `python -m engine.mc_bulanan`):** 30.000 simulasi mc_jitter (3 gaya × 50 variasi × 200 dunia) diulang sambil mencatat kekayaan riil akhir tiap bulan. Rata-rata per jurusan di umur 40 (juta): Informatika 2.812, Akuntansi 2.453, Hukum 2.361, Manajemen 2.173, DKV 2.111, Kedokteran 1.929, Teknik Sipil 1.652, Guru 1.172. Penjelasan lengkap di `PENJELASAN_MONTE_CARLO.md`.
