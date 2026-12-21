# Peringkat kekayaan per jurusan: cara kerja dan hasilnya

Dokumen ini menjelaskan, dengan bahasa sederhana, bagaimana peringkat jurusan di lifesim dihitung: apa yang diacak, berapa kali, dan bagaimana membaca hasilnya. Angka-angkanya dari engine per 21 Desember 2026.

## 1. Pertanyaannya

Delapan orang dengan kecerdasan yang sama masuk PTN di Yogyakarta pada Agustus 2027, umur 18, dengan jurusan berbeda. Simulasi berjalan 22 tahun sampai Agustus 2049, umur 40. Yang diukur: **kekayaan bersih riil di umur 40**, dalam rupiah 2027 (sudah dikoreksi inflasi, jadi bisa dibandingkan dengan daya beli hari ini).

| Agent | Jurusan |
|---|---|
| Andi | Teknik Informatika |
| Bunga | Kedokteran |
| Citra | Akuntansi |
| Dimas | Teknik Sipil |
| Eka | Hukum |
| Fajar | Manajemen Bisnis |
| Gita | Desain Komunikasi Visual |
| Hadi | Pendidikan (Guru) |

Kekayaan di umur 40 ditentukan tiga hal:

1. **Jurusan**: jalur karier, gaji, lama studi.
2. **Keputusan**: kerja di mana, menabung berapa, investasi apa, menikah kapan, beli rumah atau tidak.
3. **Hoki**: kondisi ekonomi, PHK, jodoh, sakit, dan sebagainya.

Satu kali simulasi mencampur ketiganya, sehingga tidak bisa dipastikan apakah seseorang kaya karena jurusannya atau karena beruntung. Karena itu, keputusan dan hoki diacak ribuan kali lalu dirata-ratakan. Yang tersisa adalah perbedaan karena jurusan, ditambah cara main yang wajar untuk jurusan itu.

## 2. Tiga lapis pengacakan

### Lapis 1: gaya main dari tiga run agent

Lifesim sudah dimainkan tiga kali (run1, run2, run3). Tiap kali, delapan agent Claude dengan brief yang sama memutuskan sendiri hidupnya tahun demi tahun di dunia (seed) yang berbeda. Dari tiap run, keputusan setiap agent diringkas menjadi satu **klon**: bot yang meniru kebiasaannya. Yang ditiru:

- Porsi investasi: deposito, SBN, saham, emas, bitcoin.
- Pembagian waktu: kerja utama, sampingan, istirahat/keluarga, belajar skill, jaringan.
- Lembur dan jumlah lamaran kerja per tahun.
- Batas biaya hidup sebagai bagian dari penghasilan (dikalibrasi supaya rasio pengeluaran klon mendekati agent asli).
- Jalur karier yang disukai, mau atau tidak pindah kota, ambang kenaikan gaji untuk pindah kerja.
- Umur menikah, umur punya anak, target jumlah anak.
- Beli rumah atau tidak, dan di umur berapa.
- Bantuan ke orang tua dan dana darurat.
- Kebiasaan menjual saham saat panik.
- Untuk dokter: mengejar spesialis atau tidak.

Hasilnya, tiap jurusan punya **3 gaya main**.

### Lapis 2: keputusan diacak (50 variasi per gaya)

Tiap klon diubah menjadi 50 variasi dengan keputusan yang digeser sedikit, supaya hasil tidak bergantung pada satu angka keputusan yang kebetulan pas:

| Keputusan | Pergeseran |
|---|---|
| Porsi saham | ±10 poin persen (maks 90%) |
| Porsi emas | ±5 poin persen (maks 40%); sisanya dibagi ulang ke deposito, SBN, bitcoin dengan perbandingan lama |
| Batas biaya hidup | dikali 0,9–1,1 |
| Waktu kerja utama, sampingan, istirahat | masing-masing ±5 poin, lalu dinormalkan ke 100 |
| Waktu belajar skill dan jaringan | masing-masing ±3 poin |
| Lembur | −5, 0, atau +5 jam |
| Jumlah lamaran per tahun | −1, 0, atau +1 (0–3) |
| Ambang kenaikan gaji untuk pindah kerja | dikali 0,75–1,25 |
| Mau kerja di kota lain | dibalik dengan peluang 15% |
| Karier | 20% variasi melepas jalur favorit dan boleh melamar semua jalur jurusannya |
| Umur menikah | ±2 tahun |
| Umur punya anak | ±2 tahun (tidak sebelum menikah) |
| Target jumlah anak | ±1 dengan peluang 30% |
| Beli rumah | keputusan dibalik dengan peluang 10% |
| Umur beli rumah | ±2 tahun |
| Bantuan ke orang tua | dikali 0,8–1,2 (maks 50% penghasilan) |
| Dana darurat | −3, 0, atau +3 bulan (min 1) |
| Jual panik saat pasar jatuh | 20% variasi menjadi penjual panik |
| Kejar spesialis (dokter) | dibalik dengan peluang 15% |

Pergeseran ini deterministik dari namanya (misalnya variasi ke-7 Andi gaya run2 selalu sama), jadi bisa diulang persis.

### Lapis 3: dunia diacak (200 dunia)

Setiap variasi dijalankan di **200 dunia** yang sama (seed 1000 sampai 1199). Seed adalah angka awal pengacak: seed yang sama selalu menghasilkan cerita yang sama, seed lain menghasilkan cerita lain. Dalam satu dunia, delapan orang hidup bersama dan berebut lowongan yang sama.

**Yang diacak untuk ekonomi (sama untuk semua orang di dunia itu):**

- **Rezim ekonomi tiap tahun**: normal, tekanan, resesi, atau krisis. Mulai dari "tekanan" (kondisi Desember 2026). Contoh peluang dari normal: tetap normal 81%, tekanan 13%, resesi 5%, krisis 1%. Dalam jangka panjang kira-kira 72% normal, 21% tekanan, 6% resesi, 1% krisis.
- **Harga aset harian**, mengikuti rezimnya. Rata-rata per tahun saham +16% saat normal dan −45% saat krisis. Emas justru naik saat krisis (+50%). Rumah +4% saat normal, −8% saat krisis. Ada juga kurs dolar dan bitcoin (tahun crash 25%).
- **Inflasi dan suku bunga BI**: krisis menambah inflasi sekitar 30 poin.
- **Jumlah lowongan kerja**: saat krisis tinggal 40% dari normal.
- **Aturan pinjol OJK**: ketat (±36%/thn, plafon 20% gaji), standar (±75%/thn, 30% gaji), atau longgar (±110%/thn, 40% gaji). Bisa berganti tiap tahun.

**Yang diacak untuk tiap orang:**

- Lamaran kerja diterima atau tidak, juga seleksi PNS/PPPK, PPG, UKMPPD, dan PPDS.
- PHK: peluangnya tergantung jenis pekerjaan, dikali 1,5 saat tekanan, 3 saat resesi, 4 saat krisis.
- Burnout, sakit berat (0,3–0,5%/thn, biaya Rp80–250 jt sebagian ditanggung BPJS).
- Rumah kebanjiran (2–5%/thn, tergantung kota dan lokasi).
- Ketemu jodoh (25%/thn kalau mencari). Pasangan menganggur 30%, gaji pasangan median Rp6 jt.
- Program anak berhasil (70%/thn), cerai (2%/thn).
- Pasangan dimutasi ke kota lain (2,5%/thn).
- Orang tua butuh biaya, mulai umur 30 (8%/thn: bulanan Rp1–3 jt atau biaya sakit Rp20–150 jt).
- Warisan, mulai umur 35 (1%/thn, Rp50–500 jt).
- Kena tipu (2%/thn), menang undian (0,2%/thn).
- Usaha: klien hilang, atau meledak (3%).

### Total

**3 gaya × 50 variasi × 200 dunia = 30.000 hidup per jurusan** (240.000 hidup secara keseluruhan). Kekayaan umur 40 dari ke-30.000 hidup itu dirata-ratakan, lalu diurutkan.

Analoginya: delapan resep masakan, masing-masing dimasak 30.000 kali oleh koki dengan gaya yang sedikit berbeda di dapur yang kondisinya acak. Resep terbaik adalah yang rata-ratanya paling enak, bukan yang kebetulan sekali dimasak dengan bagus.

## 3. Hasil: peringkat jurusan

Juta rupiah 2027, kekayaan bersih riil umur 40. Sumber: `runs/mc_bulanan/peringkat_jurusan.csv`.

| # | Jurusan | Rata-rata | Median | p10 (hidup sial) | p90 (hidup beruntung) | Peluang ≥ 1 M | Pernah menganggur |
|---|---|---|---|---|---|---|---|
| 1 | Teknik Informatika | 2.812 | 2.607 | 1.488 | 4.392 | 98% | 24% |
| 2 | Akuntansi | 2.453 | 2.319 | 1.199 | 3.824 | 94% | 35% |
| 3 | Hukum | 2.361 | 2.083 | 1.047 | 4.011 | 91% | 21% |
| 4 | Manajemen Bisnis | 2.173 | 2.025 | 1.074 | 3.439 | 92% | 34% |
| 5 | Desain Komunikasi Visual | 2.111 | 2.022 | 1.142 | 3.158 | 94% | 12% |
| 6 | Kedokteran | 1.929 | 1.723 | 867 | 3.238 | 85% | 1% |
| 7 | Teknik Sipil | 1.652 | 1.539 | 775 | 2.659 | 81% | 31% |
| 8 | Pendidikan (Guru) | 1.172 | 1.084 | 428 | 1.998 | 55% | 1% |

**Cara membaca:**

- **Rata-rata**: jumlah kekayaan 30.000 hidup dibagi 30.000. Sedikit tertarik ke atas oleh hidup yang sangat beruntung.
- **Median**: hidup "tengah-tengah"; separuh hidup di atasnya, separuh di bawahnya.
- **p10**: 10% hidup paling sial berakhir di bawah angka ini.
- **p90**: hanya 10% hidup paling beruntung yang melewati angka ini.

**Rata-rata per gaya main:**

| Jurusan | Gaya run1 | Gaya run2 | Gaya run3 |
|---|---|---|---|
| Teknik Informatika | 2.464 | 3.439 | 2.534 |
| Akuntansi | 2.204 | 2.294 | 2.861 |
| Hukum | 2.556 | 2.944 | 1.581 |
| Manajemen Bisnis | 2.411 | 2.048 | 2.060 |
| Desain Komunikasi Visual | 1.845 | 2.180 | 2.307 |
| Kedokteran | 1.860 | 2.179 | 1.748 |
| Teknik Sipil | 1.772 | 1.644 | 1.540 |
| Pendidikan (Guru) | 1.260 | 1.199 | 1.058 |

Ketiga gaya dijalankan di 200 dunia yang sama, jadi selisih antar-kolom murni karena gaya main. Contohnya Hukum: gaya run3 (masuk kejaksaan sebagai PNS) rata-rata hampir 1,4 M lebih rendah daripada gaya run2 (legal in-house).

**Temuan utama:**

- **Teknik Informatika** unggul di semua ukuran. Hidup sialnya pun masih ±1,5 M.
- **Hukum** punya rentang paling lebar: bisa sangat tinggi (partner law firm), bisa jauh lebih rendah (jaksa PNS). Hasilnya sangat tergantung jalur yang dipilih.
- **Kedokteran** di bawah perkiraan banyak orang. Penyebabnya studi 6 tahun plus internsip, gaji dokter umum PNS, dan peluang lolos PPDS yang kecil (12% universitas, 6% RS). Jalur spesialis sengaja tidak dikalibrasi khusus.
- **Guru** jauh di bawah yang lain. Peluangnya mencapai 1 M hanya 55%, walaupun hampir tidak pernah menganggur.
- Profesi yang hampir tidak pernah menganggur (dokter dan guru PNS) bukan yang paling kaya. Keamanan kerja dibayar dengan gaji yang lebih rendah.

## 4. Kekayaan per bulan

File `runs/mc_bulanan/kekayaan_bulanan_jurusan.csv` berisi kekayaan bersih riil di akhir tiap bulan, Agustus 2027 sampai Juli 2049 (264 bulan), untuk tiap jurusan. Ke-30.000 hidup dirata-ratakan per bulan.

| Kolom | Arti |
|---|---|
| `bulan` | bulan (YYYY-MM) |
| `tahun` | tahun kalender |
| `umur` | perkiraan umur (tahun − 2009) |
| `jurusan`, `agent` | jurusan dan nama agentnya |
| `jumlah_hidup` | banyaknya hidup yang dirata-ratakan (30.000) |
| `rata_jt` | rata-rata kekayaan bersih riil, juta rupiah 2027 |
| `median_jt` | median |
| `p10_jt`, `p90_jt` | batas 10% hidup tersial dan 10% hidup paling beruntung |
| `persen_minus` | persen hidup yang kekayaannya negatif (utang lebih besar dari aset) bulan itu |

File `runs/mc_bulanan/kekayaan_bulanan_per_gaya.csv` sama, tapi dipisah per gaya main (`gaya_run` = run1/run2/run3, 10.000 hidup masing-masing), dengan kolom `rata_jt` dan `median_jt`.

Angka bulan terakhir bisa berbeda sampai sekitar 2 jt dari angka umur 40 di peringkat, karena peringkat diambil sesudah tutup buku tahunan, sedangkan angka bulanan diambil di hari terakhir bulan itu.

### Ringkasan perjalanannya

Rata-rata kekayaan riil (juta rupiah 2027) per jurusan di beberapa titik umur:

| Jurusan | 22 (Jul 2031) | 25 (Jul 2034) | 30 (Jul 2039) | 35 (Jul 2044) | 40 (Jul 2049) |
|---|---:|---:|---:|---:|---:|
| Informatika | 58 | 248 | 757 | 1.582 | 2.813 |
| Akuntansi | 57 | 202 | 626 | 1.415 | 2.453 |
| Hukum | 50 | 144 | 465 | 1.183 | 2.361 |
| Manajemen Bisnis | 57 | 183 | 602 | 1.237 | 2.173 |
| DKV | 57 | 217 | 618 | 1.207 | 2.111 |
| Kedokteran | 58 | 64 | 466 | 920 | 1.930 |
| Teknik Sipil | 57 | 185 | 547 | 1.050 | 1.652 |
| Guru | 58 | 108 | 369 | 762 | 1.172 |

Kapan rata-ratanya pertama kali menembus:

| Jurusan | 100 jt | 500 jt | 1 M |
|---|---|---|---|
| Informatika | Jun 2032 | Mei 2037 | Apr 2041 (umur 32) |
| Akuntansi | Okt 2032 | Mei 2038 | Mar 2042 (33) |
| Manajemen Bisnis | Nov 2032 | Agu 2038 | Des 2042 (33) |
| DKV | Jul 2032 | Apr 2038 | Jan 2043 (34) |
| Hukum | Mei 2033 | Jan 2040 | Jul 2043 (34) |
| Teknik Sipil | Nov 2032 | Jan 2039 | Feb 2044 (35) |
| Kedokteran | Jan 2035 | Mar 2040 | Feb 2045 (36) |
| Guru | Apr 2034 | Mei 2041 | Agu 2047 (38) |

Yang terlihat dari data bulanan:

- **Selama kuliah semuanya hampir sama** (±57 jt di umur 22, dari uang saku dan kerja sambilan). Hukum sedikit lebih rendah karena biaya kuliahnya.
- **Informatika memimpin sejak 2032** dan tidak pernah tersalip sampai umur 40.
- **Kedokteran paling lambat start.** Di umur 25 rata-ratanya baru 64 jt (masa koas dan internsip), lalu mengejar setelah praktik. Namun sampai umur 40 tetap di bawah lima jurusan lain.
- **Hukum adalah pelari akhir.** Di umur 30 masih urutan ke-7, lalu menyalip DKV dan Manajemen sesudah umur 35 dan finis di urutan ke-3. Kariernya (partner, in-house senior) baru membayar besar belakangan.
- **DKV cepat di awal, melambat di akhir.** Urutan ke-2 di umur 25, turun ke urutan ke-5 di umur 40.
- **Teknik Sipil disalip Hukum dan Kedokteran** di paruh kedua.
- **Kekayaan minus jarang terjadi.** Persentase tertinggi dalam satu bulan: Kedokteran 2,6% (Agustus 2042) dan Guru 0,7% (Juni 2035). Jurusan lain 0%.


## 5. Batasan

- **Bukan potensi maksimal jurusan.** Yang diacak hanya variasi di sekitar tiga gaya main agent Claude. Strategi yang jauh berbeda belum teruji, misalnya dokter yang sejak awal serius mengejar spesialis, atau guru yang sekaligus membuka bimbel besar. Jadi peringkat ini adalah "jurusan + cara main yang wajar".
- **Parameter adalah model.** Gaji, peluang kejadian, dan imbal hasil aset dikalibrasi dari data publik bila ada, sisanya asumsi (ditandai [ASUMSI] di `RULES.md`).
- **Semua orang hidup di dunia yang sama.** Mereka bersaing di pasar kerja yang sama, sehingga jurusan yang lowongannya sedikit ikut dipengaruhi pesaingnya.
- **Klon dari tiga gaya memilih tetap serumah** saat pasangan dimutasi (pasangan melepas pekerjaannya). Pilihan LDR belum dipakai klon.

## 6. Cara mengulang

```
python -m engine.mc_player --worlds 200      # klon tiap agent (runs/mc_player/klon.json)
python -m engine.mc_jitter                   # 50 variasi × 200 dunia, hasil akhir umur 40
python -m engine.mc_bulanan                  # simulasi yang sama, dengan rekam bulanan
```

Semua langkah deterministik: dengan engine dan klon yang sama, hasilnya identik sampai ke rupiahnya. `mc_bulanan` memakai variasi yang sama persis dengan `mc_jitter` (`runs/mc_jitter/variasi.json`), dan nilai akhirnya sudah dicek sama dengan hasil `mc_jitter`.
