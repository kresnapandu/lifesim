# Riset Karier A: Teknik Informatika, Kedokteran, Akuntansi, Teknik Sipil

Disusun 2026-12-16 untuk engine simulasi kehidupan (umur 18–40, 1 giliran = 1 tahun).

**Legenda tanda:**
- **resmi** = regulasi, data pemerintah/BPS/Kemenkes/Kemenkeu, atau dokumen resmi kampus/organisasi profesi (termasuk yang dikutip media bila angka berasal dari dokumen resmi).
- **estimasi** = survei rekruter, agregator gaji (Levels.fyi, NodeFlair, Jobstreet, Payscale, Wageindicator), artikel portal karier (Dealls, Glints, KantorKu), iklan lowongan, liputan media, atau **hitungan turunan saya** (ditandai "hitungan").
- **anekdot** = cerita perorangan di forum. Reddit (r/indonesia, r/finansial) **tidak bisa diakses** dari mesin ini (HTTP 403 lewat crawler, dan domain reddit.com diblokir untuk WebSearch), jadi anekdot diambil dari forum dokter Alomedika.
- **asumsi model** = angka usulan untuk simulasi, bukan dari sumber. Hanya dipakai di tabel "Usulan parameter simulasi".

Semua gaji dalam Rupiah per bulan, bruto, kecuali disebut lain. "jt" = juta.

**Peringatan kualitas data:** Michael Page, Robert Walters, dan Kelly Services tidak menerbitkan tabel 2025/2026 yang bisa dibaca bebas untuk keempat bidang ini (hanya laporan PDF bergerbang formulir). Angka Michael Page yang bisa diakses hanya edisi 2020. Banyak angka gaji per level berasal dari portal karier (Dealls, KantorKu, Glints) yang metodologinya tidak dijelaskan, jadi semuanya ditandai **estimasi**.

---

## 0. Data lintas jurusan (konteks makro)

| Indikator | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Rata-rata upah buruh nasional | Rp3,33 jt (naik 1,94% dari Rp3,27 jt) | Agu 2025 | resmi | https://www.bps.go.id/id/pressrelease/2025/11/05/2479 ; https://ekonomi.bisnis.com/read/20251105/12/1926390/bps-rata-rata-upah-buruh-rp333-juta-per-agustus-2025 |
| Rata-rata upah buruh lulusan D-IV/S1/S2/S3 | Rp4,80 jt (laki-laki Rp5,68 jt, perempuan Rp4,03 jt) | Agu 2025 | resmi (dikutip media) | https://data.goodstats.id/statistic/rata-rata-upah-buruh-menurut-tingkat-pendidikan-per-agustus-2025-ML0Zn ; https://wartaekonomi.co.id/read589369/rata-rata-rp480-juta-per-bulan-buruh-berpendidikan-tinggi-dapat-gaji-lebih-besar-dua-kali-lipat-ketimbang-lulusan-sd |
| UMP DKI Jakarta | 2025: Rp5.396.761; 2026: Rp5.729.876 (+6,17%), tertinggi dari 38 provinsi | 2026 | resmi | https://ekonomi.bisnis.com/read/20251224/12/1939424/sah-ump-dki-jakarta-2026-naik-617-tembus-rp572-juta |
| Gaji pokok PNS (PP 5/2024) | IIIa Rp2.785.700–4.575.200; IIIb Rp2.903.600–4.768.800; IIId Rp3.154.400–5.180.700; IVa Rp3.287.800–5.399.900 | berlaku 2024–2026 | resmi | https://katadata.co.id/berita/nasional/daftar-gaji-pns-2024-berdasar-pp-nomor-5-ini-besaran-tiap-golongan/65b9b8cfa279e ; https://luk.tsipil.ugm.ac.id/atur/PP5-2024GajiPNS.pdf |
| Status kenaikan gaji pokok PNS | belum naik sejak 2024 (per Juli 2026) | 2026 | estimasi (liputan media) | https://www.cnbcindonesia.com/news/20260722211057-4-753072/2-tahun-gaji-pns-tak-naik-bagaimana-pada-2027 |
| Median gaji lulusan S1 (tracer 2025, lulusan 2024) | ITB Rp8,3 jt; UI Rp7,5 jt; UGM Rp6 jt | 2025 | resmi kampus (dikutip media) | https://kumparan.com/kumparannews/segini-gaji-lulusan-ui-itb-dan-ugm-di-tracer-study-2025-27W9WZk7aTe |
| Kerja sesuai bidang (tracer 2025) | UGM 83,7%; UI 77,7%; ITB 69% | 2025 | resmi kampus (dikutip media) | https://kumparan.com/kumparannews/segini-gaji-lulusan-ui-itb-dan-ugm-di-tracer-study-2025-27W9WZk7aTe |
| Masa tunggu kerja pertama | UI: 64% dapat kerja 1–3 bln (S1 & vokasi, N=2.511); UGM: rata-rata 2,9 bln, rumpun kesehatan 1,9 bln; 91,61% <6 bln | 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf ; https://www.babelinsight.id/data-terbaru-91-61-lulusan-s1-d4-ugm-cepat-dapat-kerja-di-tahun-2026 ; https://alumni.ugm.ac.id/wp-content/uploads/sites/293/2026/02/Laporan-Tahunan-Tracer-Study-2025-1.pdf |
| Median gaji lulusan UI per fakultas (S1 & vokasi) | FK Rp10 jt (n=3, tidak representatif); FT Rp8 jt; FEB Rp9 jt; Fasilkom Rp9 jt; seluruh UI Rp7,5 jt | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Median masa tunggu lulusan UI per fakultas | FT 3 bln; FEB 1 bln; Fasilkom 2 bln (2023: FT 2, FEB 1, Fasilkom 1) | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Lulusan UI dengan pekerjaan "sangat erat" dengan bidang studi | FT 31,9%; FEB 47,9%; Fasilkom 57,5%; seluruh UI 36,4% (ditambah "erat" UI: 20,1%) | tracer 2025 | resmi kampus (dibaca dari grafik PDF) | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Gaji fresh graduate BUMN | Pertamina 7–9 jt; Telkom 6–8 jt; PLN 6–8,5 jt; Mandiri/BNI 5–7 jt; WIKA 5,5–7,5 jt; PNS IIIa (kementerian) 4–6 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| Gaji fresh graduate swasta | Gojek/Tokopedia 6–8,5 jt; Shopee/Grab 6–9 jt; Unilever/P&G 7–10 jt; Astra 5,5–8 jt; PwC 6–8,5 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| Kurs rupiah (untuk konversi USD) | ±Rp17.938/USD (15 Okt 2026) | 2026 | estimasi (media) | https://economy.okezone.com/read/2026/10/18/320/3248629/segini-kisaran-gaji-kerja-remote-luar-negeri?page=all |

---

## 1. TEKNIK INFORMATIKA / ILMU KOMPUTER

### 1.1 Biaya kuliah (S1, 8 semester / 4 tahun)

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| UGM Ilmu Komputer, UKT SNBP/SNBT per semester | Kel.1–2: Rp0; Kel.3 Rp2,5 jt; Kel.4 Rp5 jt; Kel.5 Rp7,5 jt; Kel.6 Rp10 jt (BKT Rp14,667 jt) | TA 2026/2027 | resmi (tabel UGM dikutip media) | https://kabar24.bisnis.com/read/20260609/15/1979471/rincian-biaya-masuk-kuliah-ptn-2026-ugm-ui-dan-itb |
| ITB (STEI), UKT SNBP/SNBT per semester | UKT-1 Rp0,5 jt; UKT-2 Rp1 jt; UKT-3 Rp4,5 jt; UKT-4 Rp6,5 jt; UKT-5 Rp8,5 jt; UKT-6 Rp10,5 jt; UKT-7 Rp12,5 jt | 2026 | resmi (dikutip media) | https://kabar24.bisnis.com/read/20260609/15/1979471/rincian-biaya-masuk-kuliah-ptn-2026-ugm-ui-dan-itb |
| ITB, IPI (uang pangkal) jalur Seleksi Mandiri | IPI-1 Rp55 jt; IPI-2 Rp65 jt; IPI-3 Rp75 jt; IPI-4 Rp85 jt. Kelas internasional Informatika: UKT Rp29 jt/sem + IPI Rp50 jt | 2026 | resmi (dikutip media) | https://kabar24.bisnis.com/read/20260609/15/1979471/rincian-biaya-masuk-kuliah-ptn-2026-ugm-ui-dan-itb |
| UI Ilmu Komputer, UKT SIMAK (mandiri) | UKT 3 Rp2 jt s.d. UKT 9 Rp14,6 jt per semester; IPI kel.3 Rp60,8 jt, kel.4 Rp80 jt | 2025 | resmi (dikutip media) | https://pojoksatu.id/edugov/hasil-simak-ui-2025-diumumkan-ini-rincian-biaya-kuliah-ukt-dan-ipi-seluruh-jurusan |
| PTS menengah: BINUS @Malang Computer Science | biaya kuliah Rp128,8 jt + DP3 Rp18 jt = total Rp146,8 jt (tidak jelas apakah total seluruh studi; perlu konfirmasi ke BINUS). Halaman BINUS memblokir crawler, angka dari cuplikan hasil pencarian | TA 2025/2026 | resmi kampus (belum terverifikasi penuh) | https://binus.ac.id/malang/?p=13008 |
| **Total biaya kuliah sampai lulus (tanpa biaya hidup)** | PTN jalur nasional: Rp0–100 jt (UKT×8). PTN mandiri: UI ±Rp77–197 jt; ITB ±Rp59–185 jt. PTS menengah: ±Rp150 jt | 2025–2026 | estimasi (hitungan dari baris di atas) | lihat baris di atas |
| Durasi | 4 tahun (8 semester) normal | – | resmi (struktur S1) | – |

### 1.2 Masa tunggu dan kesesuaian bidang

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Median masa tunggu Fasilkom UI | 2 bulan (2023: 1; 2024: 2) | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Masa tunggu lulusan Teknik Komputer ITS | 2,62 bulan; 67,31% bergaji Rp5–10 jt (65 responden) | tracer 2024 | resmi kampus | https://www.its.ac.id/komputer/wp-content/uploads/sites/28/2025/08/laporan-tracer-study-dtkomp-2024.pdf |
| Fasilkom UI: pekerjaan "sangat erat" dengan bidang | 57,5% | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Persentase bekerja sesuai bidang, khusus Informatika ITB/UGM | tidak ditemukan | – | – | – |

### 1.3 Gaji per tahap

**Gaji awal dari tracer study (paling kuat):**

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Median gaji lulusan Fasilkom UI | Rp9 jt; 50,6% ≥Rp9 jt; 32,7% Rp7–9 jt; 14,4% Rp5–7 jt | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Median gaji Teknik Informatika ITB | Rp11,04 jt; median bonus tahunan Rp20 jt (44 responden). Media menyebut responden "angkatan 2018", jadi kemungkinan sudah 1–3 tahun bekerja | tracer 2025 | resmi kampus (dikutip media) | https://inikata.co.id/daftar-gaji-lulusan-itb-angkatan-2018-prodi-ini-tertinggi-dan-paling-banyak-dicari-2026 |
| Median gaji S2 Fasilkom UI | Rp13 jt | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Fresh grad Teknik Informatika (umum, nasional) | Rp6–8,5 jt; Ilmu Komputer Rp6–9 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |

**Gaji per level (pasar):**

| Level (perkiraan pengalaman) | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Junior (0–2 th) | median Rp7,5 jt (NodeFlair) | 2025 | estimasi | https://www.binar.co.id/blog/gaji-developer-di-indonesia |
| Mid (±3 th) | median Rp9 jt (NodeFlair) | 2025 | estimasi | https://www.binar.co.id/blog/gaji-developer-di-indonesia |
| Senior (±5 th) | median Rp12,5 jt; persentil 90 Rp24 jt (NodeFlair) | 2025 | estimasi | https://www.binar.co.id/blog/gaji-developer-di-indonesia |
| Lead (±8–10 th) | median Rp12,5 jt; persentil 90 Rp25 jt (NodeFlair; median lead = senior kemungkinan salah salin) | 2025 | estimasi | https://www.binar.co.id/blog/gaji-developer-di-indonesia |
| Software Engineer, semua level | Jobstreet: tipikal Rp8,5 jt; NodeFlair (Agu 2026): median Rp9 jt, rentang Rp4,25–20 jt | 2026 | estimasi | https://www.binar.co.id/blog/gaji-developer-di-indonesia |
| Junior / Mid / Senior / Lead / EM | Rp5–8 jt / 8–15 jt / 15–30+ jt / 20–35 jt / 25–50 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-programmer |
| Head of Engineering / VP Engineering (15+ th) | ±Rp120 jt / ±Rp150 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-programmer |
| Total kompensasi (gaji + bonus + saham), Indonesia | median Rp19,5 jt/bln (Rp234,1 jt/th); P25 Rp145,8 jt/th (±12,2 jt/bln); P75 Rp361,4 jt/th (±30,1 jt/bln); P90 Rp517,2 jt/th (±43,1 jt/bln); 289 data | Des 2026 | estimasi (data kiriman pengguna, condong ke perusahaan besar) | https://www.levels.fyi/t/software-engineer/locations/indonesia |

**Per jenis pemberi kerja:**

| Pemberi kerja | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Unicorn/big tech (median total kompensasi/tahun) | Grab Rp670,8 jt (±55,9 jt/bln); ByteDance Rp406,7 jt; Gojek Tech Rp336,4 jt; Tokopedia Rp291,9 jt; Traveloka Rp291,5 jt | Des 2026 | estimasi | https://www.levels.fyi/t/software-engineer/locations/indonesia |
| Startup/tech, fresh grad | Gojek/Tokopedia Rp6–8,5 jt; Shopee/Grab Rp6–9 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| BUMN, fresh grad | Telkom Rp6–8 jt; PLN Rp6–8,5 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| PNS (S1, gol. IIIa) | gaji pokok Rp2,79–4,58 jt + tunjangan kinerja (tergantung instansi); portal karier memperkirakan total Rp4–6 jt untuk fresh grad kementerian | 2024–2026 | resmi (gaji pokok) / estimasi (total) | https://katadata.co.id/berita/nasional/daftar-gaji-pns-2024-berdasar-pp-nomor-5-ini-besaran-tiap-golongan/65b9b8cfa279e ; https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| UMKM / perusahaan kecil di daerah | tidak ditemukan data khusus; lihat Yogyakarta/Makassar di baris Jakarta vs daerah | – | – | – |
| Freelance lokal | pemula Rp3–5 jt/bln; berpengalaman Rp10–50+ jt/bln; kontrak Rp10–20+ jt; part-time junior Rp3–6 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-programmer |
| Freelance/remote luar negeri | tarif profil Upwork pengembang software USD10–100/jam (±Rp179 rb–1,79 jt/jam); ML engineer USD50–200/jam | 2026 | estimasi | https://economy.okezone.com/read/2026/10/18/320/3248629/segini-kisaran-gaji-kerja-remote-luar-negeri?page=all |
| Remote penuh waktu untuk perusahaan asing | rata-rata USD50.146/th (±Rp75 jt/bln pada kurs Rp17.938); senior USD69.110/th. Data swalapor kandidat platform Arc, bukan representatif | 2026 | estimasi | https://arc.dev/remote-developer-salary/indonesia |

**Jakarta vs daerah:**

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Rentang gaji programmer per kota | Jakarta Rp8–35 jt; Bandung Rp7–25 jt; Surabaya Rp6–20 jt; Semarang Rp5–10 jt; Yogyakarta Rp4–8 jt; Medan Rp4,5–10 jt; Makassar Rp4–9 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-programmer |
| Median total kompensasi per kota (Levels.fyi) | Tangerang Rp215,8 jt/th; Jakarta Rp177,0 jt/th; Bandung Rp137,6 jt/th | Des 2026 | estimasi | https://www.levels.fyi/t/software-engineer/locations/indonesia |

### 1.4 Jalur karier khas

| Jalur | Urutan level | Waktu naik level | Tanda | Sumber |
|---|---|---|---|---|
| Individual contributor | Intern → Junior → Mid → Senior → Staff/Principal | Junior ±0–2 th, mid ±2–5 th, senior ±5+ th (dari label pengalaman di sumber gaji) | estimasi | https://dealls.com/pengembangan-karir/gaji-programmer ; https://www.binar.co.id/blog/gaji-developer-di-indonesia |
| Manajemen | Senior → Lead → Engineering Manager → Head of Eng → VP Eng | data waktu tempuh resmi tidak ditemukan | – | – |
| Remote ke luar negeri | biasanya senior + bahasa Inggris; pajak tetap wajib di Indonesia (PPh 24 untuk kredit pajak luar negeri) | 2026 | estimasi | https://economy.okezone.com/read/2026/10/18/320/3248629/segini-kisaran-gaji-kerja-remote-luar-negeri?page=all |

### 1.5 Risiko

| Risiko | Data | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| PHK teknologi 2025 | ±1.000 karyawan startup/teknologi di Indonesia di-PHK Jan–Mei 2025 (global >90 ribu); eFishery disebut memecat ±98% dari 1.500 karyawan | 2025 | estimasi (data RationalFX via media) | https://katadata.co.id/amp/digital/startup/6830297de1567/90-ribu-karyawan-startup-dan-perusahaan-teknologi-di-phk-sejak-awal-2025/ |
| PHK Tokopedia/TikTok Shop | ±420 karyawan dalam 2 bulan sejak Juli 2025; bisnis e-commerce ByteDance Indonesia ±5.000 orang, setengah dari tahun sebelumnya | 2025 | estimasi (media) | https://teknologi.bisnis.com/read/20250825/266/1905404/idea-sebut-phk-tiktok-tokopedia-imbas-penyesuaian-dan-perubahan-model-operasi |
| Daftar perusahaan PHK | 72 perusahaan melakukan PHK sampai April 2025 (lintas sektor) | 2025 | estimasi (media) | https://teknologi.bisnis.com/read/20250420/266/1870333/daftar-72-perusahaan-yang-melakukan-phk-sepanjang-2025 |
| Laju PHK tahunan per pekerja IT | tidak ditemukan | – | – | – |
| Paparan AI | laporan Anthropic yang dikutip media: programmer komputer adalah profesi dengan paparan AI tertinggi (74,5% tugas) | 2026 | estimasi (media) | https://www.cnbcindonesia.com/tech/20260317142501-37-719828/10-pekerjaan-ini-paling-gampang-diganti-ai-harus-siap-ganti-profesi/amp |
| AI dan lowongan junior (global) | Stanford AI Index 2026: lapangan kerja developer usia 22–25 turun hampir 20% dari puncak 2024 (data AS). Data khusus Indonesia tidak ditemukan | 2026 | estimasi | https://resources.rework.com/id/news/ai-jobs-skills/stanford-ai-index-2026-workforce-restructure-chro |
| Jam kerja / burnout | tidak ditemukan data survei Indonesia | – | – | – |

### 1.6 Usaha sampingan / usaha sendiri

| Bentuk | Perkiraan pendapatan | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Freelance proyek lokal | pemula Rp3–5 jt/bln; berpengalaman Rp10–50+ jt/bln | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-programmer |
| Freelance internasional (Upwork) | USD10–100/jam (tarif profil, bukan jaminan pendapatan) | 2026 | estimasi | https://economy.okezone.com/read/2026/10/18/320/3248629/segini-kisaran-gaji-kerja-remote-luar-negeri?page=all |
| Software house/startup sendiri | tidak ditemukan data pendapatan | – | – | – |

### 1.7 Kondisi pasar kerja 2025–2026

- Pendanaan startup mengetat sejak 2022 dan startup dituntut mengejar profit; PHK berlanjut di 2025 (Tokopedia/TikTok, eFishery). **estimasi (media)**, https://katadata.co.id/amp/digital/startup/6830297de1567/90-ribu-karyawan-startup-dan-perusahaan-teknologi-di-phk-sejak-awal-2025/ ; https://teknologi.bisnis.com/read/20260707/84/1986164/nasib-unicorn-tokopedia-bukalapak-cs-dahulu-dipuji-kini-berubah-drastis
- Lowongan junior masih ada di Jobstreet/Indeed/Glints, tetapi banyak lowongan meminta 1–3 tahun pengalaman (pengamatan halaman lowongan, 2026). **estimasi**.
- Lulusan Fasilkom UI tetap cepat terserap (median masa tunggu 2 bulan) dan bergaji di atas rata-rata UI (2025). **resmi kampus**, https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf
- Data agregat lowongan IT nasional 2025–2026 (naik/turun) **tidak ditemukan**.
- Kesimpulan: pasar **terbelah**. Lulusan kampus top masih cepat dapat kerja, sedangkan lapisan junior di startup lebih sempit daripada 2021–2022. Ini interpretasi, bukan data.

### 1.8 Usulan parameter simulasi — Informatika

Rentang gaji diambil dari baris berlabel di atas. Lama minimal, peluang promosi, dan risiko PHK adalah **asumsi model**.

| Level | Gaji bulanan Jakarta (Rp jt) | Gaji bulanan daerah (Rp jt) | Lama minimal sebelum naik (th) | Peluang promosi per tahun (setelah lama minimal) | Risiko PHK per tahun |
|---|---|---|---|---|---|
| Junior Engineer | 6–10 | 4–7 | 2 | 35% | startup 8%, korporat/MNC 3%, BUMN 1%, PNS 0% |
| Mid Engineer | 9–18 | 6–12 | 2 | 25% | startup 8%, korporat 3%, BUMN 1%, PNS 0% |
| Senior Engineer | 15–35 | 10–20 | 3 | 15% | startup 6%, korporat 3%, BUMN 1%, PNS 0% |
| Lead / Engineering Manager | 25–50 | 15–30 | 3 | 8% | startup 6%, korporat 3% |
| Head / VP Engineering | 60–150 | jarang ada | – | – | startup 10% (posisi rawan saat restrukturisasi) |
| Unicorn/big tech (pengali) | ×1,5–2,5 dari angka korporat pada level sama (dasar: median Levels.fyi Grab/Gojek/Tokopedia vs median nasional) | – | – | – | – |
| Remote luar negeri | 30–80 | sama (lokasi bebas) | – | peluang masuk 5–10%/th bila senior dan bahasa Inggris baik | 10% (kontrak mudah diputus) |
| PNS (pranata komputer, gol. IIIa→IIIb→IIIc…) | 6–10 total (gaji pokok + tukin; estimasi) | 5–8 | 4 per golongan | 80% naik pangkat reguler tiap 4 th | 0% |
| Freelance | 3–50 (variasi besar) | 3–30 | – | – | pendapatan acak, tidak ada PHK |

Syarat masuk tiap jalur (asumsi model, disarikan dari sumber di atas):
- **Startup/unicorn:** lulus S1 (kampus top menaikkan peluang), tes coding; peluang lolos lebih kecil saat pasar lesu (2023–2026).
- **Korporat/MNC/bank:** S1, IPK cukup, sering lewat program MT/IT Development Program.
- **BUMN:** S1, lulus Rekrutmen Bersama BUMN, usia biasanya ≤25–27 untuk fresh grad.
- **PNS:** lulus CPNS (SKD + SKB); formasi terbatas tiap tahun.
- **Remote luar negeri:** minimal level senior, portofolio, bahasa Inggris.
- **Freelance/usaha sendiri:** tidak ada syarat formal; perlu jaringan klien.

---

## 2. KEDOKTERAN (DOKTER UMUM DAN JALUR SPESIALIS)

### 2.1 Tahapan, durasi, dan biaya

**Durasi per tahap:**

| Tahap | Durasi | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Preklinik (S.Ked) | 3,5–4 tahun | 2025–2026 | estimasi (portal karier) | https://dealls.com/pengembangan-karir/kuliah-kedokteran-berapa-tahun |
| Koas (kepaniteraan klinik, profesi) | 1,5–2 tahun; bisa molor bila mengulang stase | 2025–2026 | estimasi | https://dealls.com/pengembangan-karir/kuliah-kedokteran-berapa-tahun |
| UKMPPD | ±0,5 tahun persiapan/menunggu; ujian ulang biasanya tiap ±3 bulan bila gagal; ±1.000 lulusan FK belum bisa praktik karena belum lulus uji kompetensi | 2025–2026 | estimasi / resmi (pernyataan Menkes via media) | https://dealls.com/pengembangan-karir/kuliah-kedokteran-berapa-tahun ; https://industri.kontan.co.id/news/terancam-kekurangan-dokter-menkes-ungkap-1000-lulusan-fk-belum-bisa-praktik |
| Retaker lama | Kemdiktisaintek memberi diskresi bebas biaya bagi retaker dengan studi profesi >5 tahun, boleh ikut UKMPPD sampai Des 2025 | Jun 2025 | resmi | https://kemdiktisaintek.go.id/news/article/komitmen-kemdiktisaintek-bagi-lulusan-pendidikan-kedokteran-yang-berkualitas-solusi-yang-adil-akuntabel-dan-berbasis-regulasi |
| Internsip | 1 tahun | 2025–2026 | resmi/estimasi | https://dealls.com/pengembangan-karir/kuliah-kedokteran-berapa-tahun |
| **Total SMA → dokter umum berwenang praktik mandiri** | 7,5 tahun skenario lancar; realitas 7–8 tahun | 2025–2026 | estimasi | https://dealls.com/pengembangan-karir/kuliah-kedokteran-berapa-tahun |
| PPDS (spesialis) | Penyakit Dalam/Anak ±4–5 th; Bedah umum/Ortopedi ±5–6 th; Bedah saraf/Jantung ≥6 th. Total SMA → spesialis ±12–14 th | 2025–2026 | estimasi | https://dealls.com/pengembangan-karir/kuliah-kedokteran-berapa-tahun |

**Biaya pendidikan dokter umum:**

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| UGM Kedokteran, UKT SNBP/SNBT per semester | Kel.1–2 Rp0; Kel.3 Rp6,175 jt; Kel.4 Rp12,35 jt; Kel.5 Rp18,525 jt; Kel.6 Rp24,7 jt (BKT Rp35,145 jt) | TA 2026/2027 | resmi (tabel UGM dikutip media) | https://kabar24.bisnis.com/read/20260609/15/1979471/rincian-biaya-masuk-kuliah-ptn-2026-ugm-ui-dan-itb |
| UGM Kedokteran jalur mandiri | IPI Rp50 jt; UKT "unggul tanpa subsidi" Rp30 jt/sem (IPI dan UKT bisa disubsidi 25–100%) | 2025 | resmi (dikutip media) | https://www.idntimes.com/life/education/biaya-kuliah-jalur-mandiri-ugm-2025-c1c2-01-wdyz2-q4g1kf |
| UI Pendidikan Dokter, UKT (SIMAK) | UKT 3 Rp2 jt s.d. UKT 11 Rp20 jt per semester | 2025 | resmi (dikutip media) | https://pojoksatu.id/edugov/hasil-simak-ui-2025-diumumkan-ini-rincian-biaya-kuliah-ukt-dan-ipi-seluruh-jurusan |
| UI Pendidikan Dokter, IPI (SIMAK) | kel.3 Rp122,87 jt; kel.4 Rp161,67 jt | 2025 | resmi (dikutip media) | https://pojoksatu.id/edugov/hasil-simak-ui-2025-diumumkan-ini-rincian-biaya-kuliah-ukt-dan-ipi-seluruh-jurusan |
| PTS: FK Trisakti, uang pangkal (SPP sekali bayar) | Peringkat I Rp300 jt; II Rp325 jt; III Rp350 jt | TA 2025/2026 | estimasi (situs pihak ketiga, perlu cek kampus) | https://harga.web.id/biaya-kuliah-fakultas-kedokteran-universitas-trisakti-usakti-t-a-20162017.info |
| PTS umum | uang pangkal kedokteran PTS ternama Rp150–500 jt; SPP Rp10–20 jt/semester | 2025 | estimasi (media keuangan) | https://www.cermati.com/artikel/biaya-sekolah-dokter |
| Biaya koas | di sebagian kampus masuk UKT; di kampus lain biaya terpisah Rp20–50 jt/tahun | 2025–2026 | estimasi | https://dealls.com/pengembangan-karir/biaya-kuliah-kedokteran |
| Biaya pendaftaran UKMPPD | tidak ditemukan | – | – | – |
| **Total sampai dokter (tanpa biaya hidup)** | PTN jalur nasional: Rp0 s.d. ±Rp300 jt (UKT tertinggi UGM ×12 semester preklinik+profesi, bila UKT profesi sama; UKT profesi tidak ditemukan terpisah). PTN mandiri UI: ±Rp123–162 jt IPI + UKT s.d. Rp240 jt. PTS: ±Rp300–600 jt | 2025–2026 | estimasi (hitungan) | baris di atas |

**Internsip:**

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Bantuan Biaya Hidup (BBH) internsip per bulan | DTPK Rp6.499.575; Maluku/NTT/Papua Rp3.999.574; Kalimantan/Sulawesi Rp3.727.034; Sumatera & NTB (non-ibu kota) Rp3.498.800; ibu kota provinsi Sumatera/NTB Rp3.241.200; Jawa & Bali Rp3.241.200 | berlaku sejak 2023 | resmi | https://kemkes.go.id/id/kemenkes-evaluasi-besaran-bantuan-biaya-hidup-dokter-internsip |
| Perbaikan internsip 2026 | BBH Rp3–6,5 jt; jam kerja maks 40 jam/minggu; BPJS Kesehatan & Ketenagakerjaan; tunjangan pemda dan jasa layanan RS masih berbeda antar daerah | Mei 2026 | resmi (pernyataan Kemenkes via media) | https://rri.co.id/kesehatan/2398514/menkes-ubah-aturan-kerja-dokter-internship ; https://kemkes.go.id/eng/tata-kelola-internsip-dokter-diperbaiki-perkuat-perlindungan-dan-kesejahteraan-peserta |

**PPDS (spesialis):**

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| PPDS berbasis universitas, contoh Unpad | Bedah: BPP Rp26 jt/semester + IPI Rp30 jt; Ilmu Kesehatan Anak: BPP Rp21 jt/semester + IPI Rp25 jt (tahun akademik tidak disebut) | ±2024–2025 | estimasi (media) | https://www.idntimes.com/life/education/biaya-ppds-di-unpad-00-hprr8-qqw73k |
| PPDS berbasis universitas, total biaya bedah 5–6 th | ±Rp290–340 jt (BPP Rp26 jt × 10–12 semester + IPI) di luar biaya hidup | – | estimasi (hitungan) | baris di atas |
| PPDS berbasis RS (hospital-based), angkatan 2024 | tidak bayar uang kuliah; status pegawai RS; BBH Rp5 jt (LPDP) → junior Rp7,5 jt, senior Rp10 jt per bulan | 2024–2025 | resmi | https://www.kemkes.go.id/id/ppds-jalur-hospital-based-resmi-dibuka-kuliah-gratis-hingga-bantuan-biaya-hidup-perbulan ; https://health.detik.com/berita-detikhealth/d-8082044/menkes-pastikan-calon-dokter-spesialis-hospital-based-digaji-segini-besarannya |
| Kontribusi peserta hospital-based | Rp2 jt/semester (bedah), Rp1,5 jt/semester (non-bedah) | Sep 2026 | estimasi (media) | https://disway.id/read/965799/disway.id |
| Kapasitas hospital-based | angkatan 1: 52 peserta/semester di 6 RS; kemudian 25 prodi baru dibuka (prioritas dokter daerah 3T) | 2024–2026 | resmi | https://www.kemkes.go.id/id/ppds-jalur-hospital-based-resmi-dibuka-kuliah-gratis-hingga-bantuan-biaya-hidup-perbulan ; https://www.kemkes.go.id/id/pemerintah-buka-25-prodi-dokter-spesialis-hospital-based-prioritas-untuk-dokter-di-daerah-3t |
| Produksi dan kekurangan spesialis | produksi ±2.700 spesialis/tahun; kebutuhan 2025 81.118 vs tersedia 53.407 (kurang 27.711); 59% spesialis di Jawa | 2025 | resmi | https://www.kemkes.go.id/id/indonesia-butuh-percepatan-dokter-spesialis-untuk-pemerataan-layanan-kesehatan ; https://kms.kemkes.go.id/contents/1753773521691-FinalBlueprintPengelolaanSumberDayaManusiaKesehatanSDMKcompressed.pdf |
| Asal peserta PPDS | 67% dari Jawa-Bali; Kalimantan 2%; Indonesia Timur 1% | 2024 | resmi | https://www.kemkes.go.id/id/ppds-jalur-hospital-based-resmi-dibuka-kuliah-gratis-hingga-bantuan-biaya-hidup-perbulan |
| Rasio lolos seleksi PPDS | tidak ditemukan | – | – | – |

### 2.2 Masa tunggu dan kesesuaian bidang

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Median masa tunggu lulusan profesi FK UI | 1 bulan (2023: 2; 2024: 1); 80,2% lulusan profesi UI dapat kerja 1–3 bulan | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Masa tunggu rumpun kesehatan UGM | rata-rata 1,9 bulan | tracer 2025 | resmi kampus (dikutip media) | https://www.babelinsight.id/data-terbaru-91-61-lulusan-s1-d4-ugm-cepat-dapat-kerja-di-tahun-2026 |
| Kesesuaian bidang | praktis ~100% (profesi berlisensi); data "sangat erat" FK UI tingkat S1: 100% (n=3) | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Kekurangan vs kelebihan dokter umum | Kemenkes: 171.310 dokter umum vs kebutuhan 205.219 (kurang 33.909) pada 2025; ±12.000 lulusan/th dari 117 FK; proyeksi kurang 93.200 pada 2032. IDI memperingatkan "pengangguran intelektual dokter" 5–10 th ke depan; pemerintah hanya mengangkat 10–18% lulusan FK (tahun pernyataan IDI tidak jelas) | 2025–2026 | resmi (Kemenkes) / estimasi (IDI via media) | https://kms.kemkes.go.id/contents/1753773521691-FinalBlueprintPengelolaanSumberDayaManusiaKesehatanSDMKcompressed.pdf ; https://ekonomi.bisnis.com/read/20260608/12/1979301/menkes-ri-masih-kekurangan-93200-dokter-umum ; https://www.rctiplus.com/news/detail/berita-utama/5383695/ketum-idi-prediksi-5-10-tahun-mendatang-terjadi-pengangguran-intelektual-dokter |

### 2.3 Pendapatan per tahap

| Tahap / pemberi kerja | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Koas | tidak digaji (masih mahasiswa) | – | estimasi | https://dealls.com/pengembangan-karir/kuliah-kedokteran-berapa-tahun |
| Internsip | BBH Rp3,24–6,5 jt (lihat 2.1) | 2023–2026 | resmi | https://kemkes.go.id/id/kemenkes-evaluasi-besaran-bantuan-biaya-hidup-dokter-internsip |
| Dokter baru lulusan profesi FK UI (median) | Rp6.345.000; distribusi: <3 jt 8%; 3–5 jt 22,7%; 5–7 jt 21,3%; 7–9 jt 14,7%; ≥9 jt 33,3% (n=75); hanya 73,3% bergaji ≥1,2× UMR | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Dokter umum, rata-rata nasional | Rp7,25–11,25 jt | ±2025 | estimasi (media) | https://www.metrotvnews.com/read/KdZCAEZO-berapa-gaji-dokter-umum-di-indonesia-ini-daftar-lengkapnya |
| Dokter umum, survei internal IDI | >25% dokter umum berpenghasilan <Rp3 jt (tahun survei tidak disebut) | tidak jelas | estimasi | https://www.metrotvnews.com/read/k8oCQmDM-kisaran-gaji-dokter-di-indonesia-dokter-umum-berapa |
| Dokter klinik FKTP swasta (tawaran) | Rp10 jt flat, Senin–Sabtu 10 jam/hari, 50–60 pasien/shift + insentif tindakan | Mei 2025 | anekdot | https://alomedika.com/komunitas/topic/gaji-dokter-di-klinik-faskes-pertama |
| Dokter klinik di Jawa Tengah | "rerata Rp2–3 jutaan"; ada yang Rp150 rb per jaga 24 jam flat | 2025 | anekdot | https://alomedika.com/komunitas/topic/gaji-dokter-di-klinik-faskes-pertama |
| Dokter IGD RS swasta tipe C (kabupaten di Jawa) | uang duduk Rp120 rb (siang) / Rp160 rb (malam) per jaga + Rp20 rb/pasien; 10–13 jaga/bulan (≈Rp1,5–2,5 jt + fee pasien; hitungan) | Des 2024 | anekdot | https://alomedika.com/komunitas/topic/beban-kerja-dan-gaji-dokter-igd |
| Dokter umum RS swasta Jakarta | Rp4,5–10 jt, RS bonafide mendekati Rp16 jt (periode 2016–2020) | 2016–2020 | anekdot (data lama) | https://alomedika.com/komunitas/topic/gaji-dokter-di-klinik-faskes-pertama |
| Dokter PNS | gaji pokok PNS per golongan (lihat bagian 0) + tunjangan + jasa pelayanan; besaran tukin/jaspel berbeda per instansi dan daerah. Total resmi untuk dokter puskesmas **tidak ditemukan** | 2025 | resmi (komponen) | https://katadata.co.id/berita/nasional/daftar-gaji-pns-2024-berdasar-pp-nomor-5-ini-besaran-tiap-golongan/65b9b8cfa279e ; https://ppid.kemkes.go.id/wp-content/uploads/2025/10/KMK-No.-HK.01.07-MENKES-899-2025-ttg-Nama-Jabatan-Kelas-Jabatan-dan-Besaran-Tunjangan-Kinerja-Pegaw.pdf |
| Usulan IDI (belum berlaku) | minimum take-home: dokter umum puskesmas Rp34,83 jt; dokter umum RS Rp30,83 jt; spesialis Rp110,94 jt (basis 160 jam/bulan); +50% untuk daerah 3T; Kemenkes: "belum ada pembahasan khusus" | Agu 2026 | resmi (usulan organisasi profesi, bukan aturan) | https://health.detik.com/berita-detikhealth/d-8641457/kemenkes-respons-usulan-idi-gaji-minimum-dokter-rp-30-110-juta-begini-katanya |
| Spesialis, median lulusan S2 & Spesialis FK UI | Rp25 jt | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Spesialis di RS swasta (per spesialisasi) | bedah (saraf/ortopedi) Rp50–100 jt; jantung Rp40–80 jt; kulit (klinik kecantikan) Rp30–60 jt; anak Rp20–40 jt; penyakit dalam Rp20–40 jt | 2025 | estimasi (media data) | https://goodstats.id/article/besar-gaji-dokter-spesialis-di-indonesia-KjFVg |
| Spesialis di RS swasta (umum) | Rp15–40 jt | ±2025 | estimasi | https://glints.com/id/lowongan/gaji-dokter/ |
| Ketimpangan spesialis antar daerah | tunjangan spesialis di Kab. Bone ±Rp3 jt vs Mahakam Ulu ±Rp80 jt/bulan; ada dokter Jakarta berpenghasilan "miliaran sebulan" | Jun 2026 | resmi (pernyataan Menkes di DPR) | https://tirto.id/menkes-ungkap-gaji-dokter-di-ri-ada-yang-miliaran-sebulan-hyEf |
| Tunjangan khusus spesialis di daerah tertinggal/perbatasan/kepulauan (Perpres 81/2025) | Rp30.012.000 per bulan (spesialis/subspesialis, termasuk dokter gigi spesialis) | 2025 | resmi | https://www.kemkes.go.id/id/pemerintah-pusat-berikan-tunjangan-khusus-untuk-dokter-spesialis-di-daerah-tertinggal ; https://peraturan.go.id/files/perpres-no-81-tahun-2025.pdf |
| Gaji per pemberi kerja startup/unicorn/BUMN/MNC untuk dokter | tidak ditemukan (dokter perusahaan/BUMN tidak terpisah datanya) | – | – | – |

### 2.4 Jalur karier khas

| Jalur | Urutan | Catatan | Tanda | Sumber |
|---|---|---|---|---|
| Dokter umum swasta | internsip → dokter jaga IGD/klinik → dokter tetap/penanggung jawab klinik | tarif per jaga/pasien, sangat beragam antar daerah | anekdot | https://alomedika.com/komunitas/topic/beban-kerja-dan-gaji-dokter-igd |
| Dokter PNS/PPPK | internsip → CPNS/PPPK di puskesmas/RSUD → naik pangkat reguler | pemerintah hanya mengangkat 10–18% lulusan FK (pernyataan IDI) | estimasi | https://www.rctiplus.com/news/detail/berita-utama/5383695/ketum-idi-prediksi-5-10-tahun-mendatang-terjadi-pengangguran-intelektual-dokter |
| Spesialis | dokter umum (biasanya 1–3 th kerja dulu, tidak ditemukan data resmi) → PPDS 4–6 th → spesialis RS → praktik di beberapa RS | jalur hospital-based memprioritaskan putra daerah dan mengikat kerja di RS asal | resmi | https://www.kemkes.go.id/id/ppds-jalur-hospital-based-resmi-dibuka-kuliah-gratis-hingga-bantuan-biaya-hidup-perbulan |
| Praktik pribadi | dokter umum/spesialis membuka praktik sore/malam | tarif konsultasi klinik swasta dokter umum ±Rp50–150 rb/sesi (estimasi Halodoc); jumlah pasien per hari tidak ditemukan | estimasi | https://www.halodoc.com/artikel/estimasi-biaya-dokter-spesialis-jangan-kaget |

### 2.5 Risiko

| Risiko | Data | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Gagal UKMPPD / tertahan | ±1.000 lulusan FK belum bisa praktik; retaker bisa tertahan bertahun-tahun | 2025–2026 | resmi (Menkes via media) | https://industri.kontan.co.id/news/terancam-kekurangan-dokter-menkes-ungkap-1000-lulusan-fk-belum-bisa-praktik |
| Kesehatan jiwa PPDS | skrining Kemenkes (Maret 2024, 12.121 PPDS, PHQ-9): 22,4% gejala depresi (16,3% ringan, 4% sedang, 1,5% sedang-berat, 0,6% berat); 3,3% (399 orang) ingin mengakhiri hidup/melukai diri; prodi tertinggi Penyakit Mulut 53,1%, Anak ±41% | 2024 | resmi | https://health.detik.com/berita-detikhealth/d-7294279/kemenkes-ri-3-3-persen-calon-dokter-spesialis-depresi-hingga-ingin-bunuh-diri ; https://www.merahputih.com/post/read/survei-kemenkes-temukan-22-4-calon-dokter-spesialis-alami-depresi |
| Jam kerja PPDS | UGM membatasi <80 jam/minggu | 2024 | resmi kampus (via media) | https://jogja.antaranews.com/berita/680205/fkkmk-ugm-memastikan-perhatikan-kesehatan-mental-calon-dokter-spesialis |
| Jam kerja dokter umum | jaga 24 jam 8×/bulan di puskesmas rawat inap; 10–13 jaga/bulan di RS tipe C | 2024 | anekdot | https://alomedika.com/komunitas/topic/beban-kerja-dan-gaji-dokter-igd |
| PHK | data PHK dokter tidak ditemukan; risiko utama adalah pendapatan rendah/kontrak tidak diperpanjang | – | – | – |
| Pajak spesialis | 5.496 spesialis anak (IDAI) keberatan atas PMK 168/2023; beban pajak bisa 5–30% dari pendapatan riil | Mar 2025 | estimasi (media) | https://goodstats.id/article/besar-gaji-dokter-spesialis-di-indonesia-KjFVg |
| Dampak AI | data khusus Indonesia tidak ditemukan | – | – | – |

### 2.6 Usaha sampingan / usaha sendiri

| Bentuk | Perkiraan | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Praktik malam di rumah | disarankan sesama dokter sebagai tambahan; pendapatan tidak ditemukan | 2025 | anekdot | https://alomedika.com/komunitas/topic/gaji-dokter-di-klinik-faskes-pertama |
| Telemedisin (Halodoc dll.) | harga konsultasi bagi pasien mulai ±Rp25–49 rb (dokter umum); bagi hasil untuk dokter tidak ditemukan | 2025–2026 | estimasi | https://www.halodoc.com/artikel/ini-rekomendasi-dokter-umum-di-halodoc-yang-bisa-dihubungi ; https://www.halodoc.com/pages/dokter-pilihan/ |
| Klinik estetika (spesialis kulit) | Rp30–60 jt/bulan (sebagai pendapatan spesialis kulit) | 2025 | estimasi | https://goodstats.id/article/besar-gaji-dokter-spesialis-di-indonesia-KjFVg |
| Membuka klinik pratama sendiri | tidak ditemukan | – | – | – |

### 2.7 Kondisi pasar kerja 2025–2026

- Secara agregat **kekurangan dokter** (umum dan spesialis), terutama di luar Jawa (resmi, Kemenkes 2025–2026; sumber di 2.2 dan 2.1).
- Namun pendapatan dokter umum di Jawa bisa sangat rendah (anekdot Rp2–3 jt di Jateng) dan distribusi tidak merata; IDI memperingatkan potensi pengangguran karena banyak FK baru (estimasi).
- Kebijakan baru menaikkan peluang spesialis: PPDS hospital-based gratis + BBH, tunjangan khusus Rp30 jt di daerah tertinggal (resmi, 2024–2025).

### 2.8 Usulan parameter simulasi — Kedokteran

Rentang gaji dari sumber berlabel di atas. Lama minimal, peluang, risiko = **asumsi model**.

| Level / tahap | Pendapatan bulanan Jakarta (Rp jt) | Daerah (Rp jt) | Lama minimal (th) | Peluang lanjut per tahun | Risiko kehilangan kerja per tahun |
|---|---|---|---|---|---|
| Mahasiswa preklinik | biaya: UKT 0–25 jt/semester (PTN), PTS 10–20 jt/semester + pangkal 150–500 jt | – | 3,5 | 92% lulus tepat waktu | 3% drop out/pindah jurusan per tahun |
| Koas | biaya (UKT/koas 20–50 jt/th) | – | 1,5 | 90% selesai tepat waktu | – |
| Peserta UKMPPD | 0 | 0 | 0,25 per percobaan | 85% lulus per percobaan (pengulangan tiap 3 bln, maks ±4×/tahun) | – |
| Internsip | 3,2–3,5 (Jawa) | 3,5–6,5 (luar Jawa/DTPK) | 1 | 100% selesai | – |
| Dokter umum swasta (klinik/IGD) | 6–15 | 2–10 | – | 20%/th peluang diterima PPDS bila mendaftar (tidak ada data rasio resmi) | 5% (kontrak tidak diperpanjang) |
| Dokter umum PNS/PPPK | 6–12 (gaji pokok + tunjangan + jaspel, estimasi) | 6–15 (insentif daerah) | 4 per golongan | 10%/th peluang lolos CPNS bila melamar | 0% |
| Residen PPDS university-based | 0 (bayar BPP 20–26 jt/semester) | 0 | 4–6 | 85% lulus tepat waktu | 3% mundur/tahun; risiko gejala depresi 22% (resmi) |
| Residen PPDS hospital-based | 5–10 (BBH) | 5–10 | 4–6 | 85% | 3% mundur/tahun; wajib kerja di RS asal |
| Spesialis baru (0–5 th) | 20–40 | 15–80 (tunjangan daerah sangat beragam; 3T +30 jt) | 5 | – | 1% |
| Spesialis mapan (5–15 th) | 40–100 (bedah/jantung atas; anak/penyakit dalam bawah) | 30–100 | – | – | 1% |

Syarat masuk tiap jalur (asumsi model, berdasarkan sumber di atas):
- **FK PTN:** nilai sangat tinggi (SNBP/SNBT) atau jalur mandiri dengan IPI Rp50–162 jt.
- **FK PTS:** kemampuan bayar uang pangkal Rp150–500 jt.
- **Praktik mandiri sebagai dokter umum:** lulus UKMPPD + selesai internsip + STR/SIP.
- **PPDS university-based:** STR, biasanya pengalaman kerja dulu, lolos seleksi kompetitif, mampu bayar BPP.
- **PPDS hospital-based:** prioritas putra daerah kekurangan spesialis; ikatan kerja di RS penyelenggara.
- **Tunjangan khusus Rp30 jt:** spesialis yang bersedia ditempatkan di daerah tertinggal/perbatasan/kepulauan.

---

## 3. AKUNTANSI

### 3.1 Biaya kuliah (S1, 8 semester)

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| UGM Akuntansi, UKT SNBP/SNBT per semester | Kel.1–2 Rp0; Kel.3 Rp2,3 jt; Kel.4 Rp4,6 jt; Kel.5 Rp6,9 jt; Kel.6 Rp9,2 jt (BKT Rp14,667 jt) | TA 2026/2027 | resmi (tabel UGM dikutip media) | https://kabar24.bisnis.com/read/20260609/15/1979471/rincian-biaya-masuk-kuliah-ptn-2026-ugm-ui-dan-itb |
| UGM jalur mandiri, IPI rumpun soshum | Rp20 jt | 2025 | resmi (dikutip media) | https://www.idntimes.com/life/education/biaya-kuliah-jalur-mandiri-ugm-2025-c1c2-01-wdyz2-q4g1kf |
| UI Akuntansi, UKT SIMAK | UKT 3 Rp2 jt s.d. UKT 10 Rp14,6 jt per semester; IPI kel.3 Rp30 jt, kel.4 Rp40 jt | 2025 | resmi (dikutip media) | https://pojoksatu.id/edugov/hasil-simak-ui-2025-diumumkan-ini-rincian-biaya-kuliah-ukt-dan-ipi-seluruh-jurusan |
| PTS menengah (Trisakti Akuntansi) | Rp17–21,5 jt (komponen tidak jelas) | 2022/2023 | estimasi (data lama) | https://www.quipper.com/id/blog/quipper-campus/campus-entrance/n-biaya-kuliah-trisakti/ |
| PTS menengah 2025 untuk Akuntansi | tidak ditemukan angka terverifikasi | – | – | – |
| **Total sampai lulus (tanpa biaya hidup)** | PTN nasional Rp0–74 jt (UGM); PTN mandiri UI ±Rp46–157 jt | 2025–2026 | estimasi (hitungan) | baris di atas |
| Sertifikasi CPA Indonesia (IAPI) | biaya pendaftaran/ujian tidak konsisten antar sumber: pendaftaran Rp300–350 rb; per mata ujian Rp100 rb (dasar) s.d. Rp500–600 rb (profesional); keanggotaan Rp1 jt. Biaya resmi tidak ditemukan | ±2025 | estimasi (blog) | https://dealls.com/pengembangan-karir/biaya-sertifikasi-cpa ; https://www.cake.me/resources/career-development/cpa-adalah |
| Biaya ujian CA (IAI) per modul | tidak ditemukan | – | – | https://web.iaiglobal.or.id/assets/files/katalog/Katalog_IAI_2025.pdf |

### 3.2 Masa tunggu dan kesesuaian bidang

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Median masa tunggu FEB UI (S1) | 1 bulan (stabil 2023–2025) | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| FEB UI "sangat erat" dengan bidang | 47,9% | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Median gaji FEB UI (S1) | Rp9 jt; 52,2% ≥Rp9 jt; 30,2% Rp7–9 jt | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Median gaji lulusan profesi FEB UI (PPAk) | Rp26,09 jt (n=8, tidak representatif) | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Data khusus prodi Akuntansi (bukan fakultas) | tidak ditemukan | – | – | – |

### 3.3 Gaji per tahap

| Tahap / pemberi kerja | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Fresh grad Akuntansi (umum) | Rp4,5–6 jt (tabel jurusan); Rp5–7 jt (artikel gaji akuntan) | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-fresh-graduate ; https://dealls.com/pengembangan-karir/gaji-akuntan |
| Akuntan junior (1–3 th) | Rp6–10 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-akuntan |
| Akuntan senior (4–7 th) | Rp9–20 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-akuntan |
| Manajer/direktur keuangan (>7 th) | Rp20–50+ jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-akuntan |
| Big 4: associate (fresh grad) | Deloitte Rp8–12 jt; EY Rp7,5–11 jt; KPMG Rp7–10 jt; PwC Rp7–11 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-akuntan |
| Big 4: senior associate (2–3 th) | Deloitte Rp15–25 jt; EY Rp14–23 jt; KPMG Rp13–22 jt; PwC Rp13,5–22,5 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-akuntan |
| Big 4: entry-level KPMG / manajer akuntansi PwC | Rp5–7 jt / Rp27–30 jt | Mei 2025 | estimasi (media) | https://economy.okezone.com/read/2025/05/17/320/3138818/mengintip-kisaran-gaji-di-perusahaan-big-4?page=all |
| KAP non-Big 4: junior auditor / senior auditor | Rp5–8 jt / Rp11–22+ jt | 2026 | estimasi | https://kantorku.id/blog/gaji-auditor |
| Senior manager auditor | rata-rata Rp640 jt/tahun (±Rp53 jt/bln) | 2025 | estimasi (Payscale, sampel kecil) | https://payscale.com/research/ID/Job=Senior_Manager_Auditor/Salary |
| Partner KAP | tidak ditemukan | – | – | – |
| Korporasi/MNC: Finance Manager / Head of Finance (min–median–maks) | Rp25–40–60 jt / Rp70–95–120 jt | 2020 (data lama, Michael Page) | estimasi | https://www.michaelpage.co.id/sites/michaelpage.co.id/files/16777_mp_id_salary_benchmark_2020_all_web.pdf |
| Korporasi: Finance Director | ±Rp170 jt | 2022 (Michael Page) | estimasi | https://www.michaelpage.co.id/advice/market-insights/market-updates/top-10-highest-paying-jobs-indonesia-2022 |
| Spesialisasi | financial accountant Rp5–15 jt; management accountant Rp5,5–17 jt; tax accountant Rp6–20 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-akuntan |
| BUMN, fresh grad (bank/energi) | Mandiri/BNI Rp5–7 jt; BRI Rp4,8–6,5 jt; Pertamina Rp7–9 jt; BI Rp8–11 jt; OJK Rp8–10 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| PNS DJP (pajak) | gaji pokok + tukin; tukin terendah Rp5.361.800 (pelaksana peringkat 4), peringkat 5 Rp7.171.875, peringkat 6 Rp7.673.375; tertinggi ±Rp117 jt (pejabat tertinggi). Formula tukin DJP direvisi lewat PMK 39/2026 | 2024–2026 | resmi (Perpres/PMK, dikutip media) | https://ekonomi.bisnis.com/read/20241219/259/1825553/ppn-naik-12-gaji-dan-tunjangan-pegawai-pajak-tertinggi-rp117-juta ; https://news.ddtc.co.id/berita/nasional/1819855/purbaya-revisi-formula-tukin-pegawai-djp |
| Startup/unicorn (finance) | tidak ditemukan khusus akuntan; fresh grad umum Gojek/Tokopedia Rp6–8,5 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| UMKM | tidak ditemukan | – | – | – |
| Jakarta vs daerah (akuntan) | Jakarta Rp6–18 jt; Surabaya Rp5–15 jt; Bandung Rp4,5–14 jt; Medan Rp4,5–12 jt; Semarang Rp4–11 jt; Yogyakarta Rp3,8–9 jt; Balikpapan Rp4,8–14 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-akuntan |

### 3.4 Jalur karier khas

| Jalur | Urutan dan waktu | Tanda | Sumber |
|---|---|---|---|
| KAP | Intern/junior associate 2–3 th → senior associate 2–3 th → manager 3–4 th → senior manager → partner (biasanya >15 th di KAP) | estimasi | https://glints.com/id/lowongan/jenjang-karier-kap/ |
| KAP, struktur | intern → associate → senior auditor → supervisor → manager → partner | estimasi (laporan magang) | https://kc.umn.ac.id/id/eprint/38725/3/BAB_II.pdf |
| Akuntan publik (CPA berizin) | jumlah akuntan publik 1.713 orang (IAPI, angka sering dikutip) vs DDTC: 7.226 per 1 Mei 2025 (definisi berbeda); Kemenkeu memperkirakan butuh 20.000–30.000 akuntan publik baru dalam 5 th; mayoritas >50 th dan di Jakarta | estimasi (media mengutip IAPI/Kemenkeu) | https://infobanknews.com/indonesia-kekurangan-akuntan-publik-anak-muda-tidak-berminat/ ; https://news.ddtc.co.id/berita/nasional/1810609/webinar-perdana-kadin-iapi-waspadai-akuntan-publik-yang-tak-terdaftar |
| Syarat izin akuntan publik | rincian syarat (USAP/CPA, pengalaman audit, izin Kemenkeu) tidak terverifikasi dari sumber yang terbaca | – | – |
| Regulasi baru | PP 43/2025 tentang pelaporan keuangan, dinilai Kemenkeu membuka peluang profesi akuntan | resmi (dikutip media) | https://www.fortuneidn.com/business/kemenkeu-harap-pp-43-2025-hapus-praktik-rekayasa-laporan-keuangan-00-ccw2k-kv9pc6 |
| Industri | staff accountant → senior → supervisor → manager → financial controller → CFO | estimasi | https://dealls.com/pengembangan-karir/gaji-akuntan |
| Pajak | PNS DJP (pelaksana → fungsional/struktural) atau konsultan pajak swasta | resmi/estimasi | sumber di 3.3 |

### 3.5 Risiko

| Risiko | Data | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Beban kerja Big 4 | sering >60 jam/minggu saat musim audit | 2025 | estimasi (media) | https://economy.okezone.com/read/2025/05/17/320/3138818/mengintip-kisaran-gaji-di-perusahaan-big-4?page=all |
| Dampak AI | AI mengambil alih baca faktur, klasifikasi transaksi, rekonsiliasi; auditor bisa menguji seluruh populasi data; tugas dasar junior paling terdampak. Angka kuantitatif untuk Indonesia tidak ditemukan | 2025–2026 | estimasi (artikel kampus/industri) | https://binus.ac.id/bekasi/accounting-technology/2026/10/24/bagaimana-artificial-intelligence-mengubah-pekerjaan-akuntan/ ; https://www.unite.ai/id/ai-impact-accounting-labor-shortage-productivity/ |
| PHK akuntan | data tidak ditemukan | – | – | – |

### 3.6 Usaha sampingan / usaha sendiri

| Bentuk | Perkiraan tarif | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Jasa pembukuan UMKM | mikro Rp0,5–1,5 jt/bulan per klien; kecil Rp1,5–5 jt/bulan; contoh paket Rp750 rb/bulan (≤50 transaksi) | ±2025 | estimasi (situs penyedia) | https://www.jurnal.id/id/blog/harga-jasa-pembukuan/ ; https://ukmindonesia.id/baca-deskripsi-posts/jasa-penyusunan-laporan-keuangan-dan-laporan-pajak |
| Jasa SPT Tahunan | orang pribadi Rp0,3–2,5 jt per SPT; badan Rp1–3 jt/bulan atau Rp3,5–5 jt/tahun | ±2025 | estimasi | https://www.jurnal.id/id/blog/jasa-konsultan-pajak-layanan-tarif-dan-tips-memilihnya/ |
| Konsultan pajak (paket bisnis) | mulai Rp2 jt/bulan; paket Rp4–6,5 jt/bulan untuk UMKM s.d. PKP | ±2025 | estimasi | https://izin.co.id/perpajakan/ |
| Catatan regulasi | PPh final UMKM 0,5% diperpanjang sampai 2029 (pernyataan pemerintah Sep 2025), mengurangi kewajiban pembukuan sebagian UMKM | 2025 | resmi (pernyataan, dikutip) | https://www.jurnal.id/id/blog/harga-jasa-pembukuan/ |

### 3.7 Kondisi pasar kerja 2025–2026

- Lulusan FEB UI terserap sangat cepat (median 1 bulan, 2023–2025). **resmi kampus**.
- Kekurangan akuntan publik tersertifikasi dan regenerasi lambat (mayoritas >50 th); minat anak muda rendah. **estimasi (media mengutip IAPI/Kemenkeu)**.
- Data jumlah lowongan akuntansi 2025–2026 **tidak ditemukan**.

### 3.8 Usulan parameter simulasi — Akuntansi

Rentang gaji dari sumber berlabel di atas (Jakarta). Daerah ≈ 0,6–0,8× Jakarta (dari rentang per kota Dealls 2026). Lama minimal, peluang, risiko = **asumsi model**.

| Level | Gaji Jakarta (Rp jt) | Gaji daerah (Rp jt) | Lama minimal (th) | Peluang promosi per tahun | Risiko PHK per tahun |
|---|---|---|---|---|---|
| KAP Associate (Big 4) | 7–12 | 5–8 (KAP lokal) | 2 | 40% (banyak yang keluar sendiri; turnover sukarela 20%/th) | 3% |
| KAP Senior Associate | 13–25 | 11–18 | 2 | 30% | 3% |
| KAP Supervisor/Asisten Manager | 20–30 (interpolasi, tidak ada sumber) | 15–22 | 2 | 25% | 3% |
| KAP Manager | 27–40 | 20–30 | 3 | 15% | 3% |
| KAP Senior Manager | 45–60 | 35–45 | 3 | 8% (ke partner; syarat CPA) | 3% |
| KAP Partner | tidak ditemukan; usulan 80–200 | 50–100 | – | – | 1% |
| Industri: Staff Accountant | 5–10 | 4–7 | 2 | 30% | 4% (korporat), 2% (BUMN) |
| Industri: Senior Accountant/Supervisor | 9–20 | 7–14 | 3 | 20% | 4% |
| Industri: Finance Manager | 25–60 | 18–35 | 4 | 10% | 4% |
| Industri: Financial Controller/CFO | 50–170 | 35–80 | – | – | 5% |
| PNS DJP/BPK (gol. IIIa → IIIb …) | gaji pokok 2,8–4,6 + tukin ≥5,4 → total ±8–13 (estimasi) | sama (tukin nasional) | 4 per golongan | 80% naik pangkat reguler tiap 4 th | 0% |
| Usaha jasa pembukuan/pajak sendiri | 0,5–5 per klien per bulan | sama | – | tambah 1–3 klien/tahun | risiko pendapatan, bukan PHK |

Syarat masuk tiap jalur (asumsi model, berdasar sumber di atas):
- **Big 4:** S1 Akuntansi, IPK tinggi, tes masuk; kampus top meningkatkan peluang.
- **Partner KAP / akuntan publik berizin:** sertifikasi CPA (IAPI) + pengalaman audit panjang (Glints: >15 th di KAP).
- **BUMN:** Rekrutmen Bersama BUMN.
- **PNS DJP/BPK:** CPNS (umumnya lewat PKN STAN untuk DJP, atau formasi S1).
- **Konsultan pajak:** sertifikasi konsultan pajak (brevet/USKP) — biaya tidak diteliti.

---

## 4. TEKNIK SIPIL

### 4.1 Biaya kuliah (S1, 8 semester)

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| UGM Teknik Sipil, UKT SNBP/SNBT per semester | Kel.1–2 Rp0; Kel.3 Rp3,075 jt; Kel.4 Rp6,15 jt; Kel.5 Rp9,225 jt; Kel.6 Rp12,3 jt (BKT Rp19,908 jt) | TA 2026/2027 | resmi (tabel UGM dikutip media) | https://kabar24.bisnis.com/read/20260609/15/1979471/rincian-biaya-masuk-kuliah-ptn-2026-ugm-ui-dan-itb |
| UGM jalur mandiri, IPI saintek | Rp30 jt | 2025 | resmi (dikutip media) | https://www.idntimes.com/life/education/biaya-kuliah-jalur-mandiri-ugm-2025-c1c2-01-wdyz2-q4g1kf |
| ITB FTSL, UKT SNBP/SNBT | Rp0,5 jt s.d. Rp12,5 jt per semester; IPI mandiri Rp55–85 jt | 2026 | resmi (dikutip media) | https://kabar24.bisnis.com/read/20260609/15/1979471/rincian-biaya-masuk-kuliah-ptn-2026-ugm-ui-dan-itb |
| UI Teknik Sipil, UKT SIMAK | UKT 3 Rp2 jt s.d. UKT 11 Rp19,9 jt per semester; IPI kel.3 Rp45 jt, kel.4 Rp60 jt | 2025 | resmi (dikutip media) | https://pojoksatu.id/edugov/hasil-simak-ui-2025-diumumkan-ini-rincian-biaya-kuliah-ukt-dan-ipi-seluruh-jurusan |
| PTS menengah: Untar Teknik Sipil | Rp25 jt (kolom tak berlabel, diduga uang pangkal) dan total tabel Rp145,1 jt | 2022/2023 | estimasi (data lama, kolom tidak jelas) | https://www.quipper.com/id/blog/quipper-campus/campus-entrance/n-biaya-kuliah-untar/ |
| PTS menengah: Trisakti Teknik Sipil | Rp20–26 jt (komponen tidak jelas) | 2022/2023 | estimasi (data lama) | https://www.quipper.com/id/blog/quipper-campus/campus-entrance/n-biaya-kuliah-trisakti/ |
| **Total sampai lulus (tanpa biaya hidup)** | PTN nasional Rp0–98 jt (UGM); PTN mandiri UI ±Rp61–219 jt; PTS menengah ±Rp150 jt (data lama) | 2025–2026 | estimasi (hitungan) | baris di atas |
| Sertifikat SKK Ahli Muda | LSP ITS menyediakan skema Ahli Muda (manajemen konstruksi, jembatan, K3) untuk fresh graduate; biaya tidak ditemukan | 2025 | resmi (dokumen LSP) | https://www.its.ac.id/lsp/wp-content/uploads/sites/107/2025/01/62.-Ahli-Muda-Bidang-Keahlian-Manajemen-Konstruksi-Freshgraduate.pdf |
| Syarat pengalaman SKK Madya/Utama; IPM/IPU PII | tidak ditemukan dalam sumber yang terbaca | – | – | – |

### 4.2 Masa tunggu dan kesesuaian bidang

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Median masa tunggu FT UI (gabungan semua teknik) | 3 bulan (2023: 2; 2024: 3) | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| FT UI "sangat erat" dengan bidang | 31,9% | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Masa tunggu rata-rata ITS (semua S1/D4) | 2,41 bulan | tracer 2024 | resmi kampus (dikutip media) | https://www.metrotvnews.com/read/NG9CzB1n-studi-gaji-lulusan-s1-its-rata-rata-di-atas-umr |
| Data khusus prodi Teknik Sipil (masa tunggu, kesesuaian) | tidak ditemukan | – | – | – |

### 4.3 Gaji per tahap

| Tahap / pemberi kerja | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Median gaji lulusan FT UI (semua teknik) | Rp8 jt; 45,5% ≥Rp9 jt | tracer 2025 | resmi kampus | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Median gaji Teknik Sipil ITB | Rp8,175 jt; median bonus tahunan Rp19 jt (50 responden); responden disebut "angkatan 2018" | tracer 2025 | resmi kampus (dikutip media) | https://inikata.co.id/daftar-gaji-lulusan-itb-angkatan-2018-prodi-ini-tertinggi-dan-paling-banyak-dicari-2026 |
| Fresh grad Teknik Sipil (umum) | Rp5–7,5 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| BUMN Karya fresh grad (WIKA) | Rp5,5–7,5 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| Lowongan site/staf sipil swasta | contoh Rp4,5–5 jt; Rp3,5–4,5 jt (staf); site engineer Batam Rp7–10 jt; Malang Rp4–6 jt | 2025–2026 | estimasi (iklan lowongan) | https://glints.com/id/opportunities/jobs/teknik-sipil/1b9a01ad-f0c1-491b-a18e-e319369e7763 ; https://glints.com/id/opportunities/jobs/staff-teknik-sipil/1d55a322-ef82-4b26-b730-cd5e3a60e545 |
| Kontraktor: entry (staf/junior) | Rp5–8 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-kontraktor |
| Kontraktor: mid (supervisor/koordinator) | Rp9–15 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-kontraktor |
| Kontraktor: senior (manager/director) | Rp20–50+ jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-kontraktor |
| Per sektor | infrastruktur Rp6–12 jt; perumahan Rp5–10 jt; jalan Rp6–11 jt; tambang Rp10–25 jt; Freeport Rp15–35+ jt; migas Rp12–30 jt; pelabuhan Rp8–18 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-kontraktor |
| Manajer konstruksi | sebagian besar Rp5,72–24,76 jt; gaji awal ±Rp5,7–14,9 jt | 2026 | estimasi (Wageindicator) | https://wageindicator.org/id-id/bekerja-di-indonesia/pekerjaan-dan-gaji/indonesia-manajer-konstruksi |
| Project manager konstruksi (iklan) | umumnya Rp8–15 jt (Jakarta, Tangsel, Batam); construction manager RS di Jakpus Rp10–20 jt | 2025–2026 | estimasi (iklan) | https://www.loker.id/konstruksi-dan-bangunan/manajemen-proyek/konstruksi-manager-rs-abdi-waluyo-jakarta-pusat.html |
| Konsultan perencana/pengawas | tidak ditemukan terpisah | – | – | – |
| PNS Kementerian PU | gaji pokok IIIa Rp2,79–4,58 jt + tukin (Perpres 35/2024): kelas jabatan 8 Rp6.349.000, kelas 9 Rp7.474.000. Sejak 2025 tukin PU diatur Perpres 32/2025 (tabel tidak terbaca) | 2024–2025 | resmi (dikutip media) | https://www.jawapos.com/nasional/014441583/jokowi-naikkan-tukin-kementerian-pupr-segini-besarannya ; https://nubisub.github.io/remun-notifier/File/Salinan%20Perpres%20Nomor%2032%20Tahun%202025.pdf |
| Jakarta vs daerah (kontraktor) | Jakarta Rp7,5–15 jt; Balikpapan Rp8–16 jt; Batam Rp7–14 jt; Surabaya Rp6–12 jt; Makassar Rp5,5–11 jt; Bandung Rp5,5–10 jt; Medan/Semarang/Palembang Rp5–9,5 jt | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-kontraktor |
| Startup/unicorn | tidak relevan / tidak ditemukan | – | – | – |

### 4.4 Jalur karier khas

| Jalur | Urutan | Tanda | Sumber |
|---|---|---|---|
| Kontraktor (BUMN Karya/swasta) | site engineer/staf teknik → supervisor/koordinator → site manager → project manager → manajer divisi | estimasi | https://dealls.com/pengembangan-karir/gaji-kontraktor |
| Konsultan | engineer perencana → senior engineer → team leader → principal; data gaji tidak ditemukan | – | – |
| PNS Kementerian PU | CPNS IIIa → fungsional (misal teknik jalan/jembatan) → naik kelas jabatan | resmi (struktur tukin) | https://www.jawapos.com/nasional/014441583/jokowi-naikkan-tukin-kementerian-pupr-segini-besarannya |
| Sertifikasi | SKK jenjang Ahli Muda (jenjang 7) → Madya (8) → Utama (9); perpanjangan SKK butuh poin PKB 100/150/200 | resmi | https://lisensijakon.pu.go.id/panduan/03_SE.LPJK.2025_Perubahan%20atas%20SE%2001%20thn%202025%20tentang%20Pedoman%20Pemberian%20Rekomendasi%20Lisensi%20LSP.pdf ; https://sibikon-dpuprpera.kaltimprov.go.id/download-materi-acara/materi-konsep-kebijakan-pkb |
| Penempatan proyek di daerah | lazim di kontraktor (proyek jalan/bendungan di luar kota); data frekuensi tidak ditemukan | – | – |
| Waktu naik level | data resmi tidak ditemukan | – | – |

### 4.5 Risiko

| Risiko | Data | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| PHK BUMN Karya | Waskita memangkas 500 pegawai tetap sampai Q3 2023; utang bank MRA Rp25,05 T direstrukturisasi | 2023 | resmi (laporan emiten via media) | https://market.bisnis.com/read/20231221/192/1726148/waskita-karya-wskt-phk-500-pegawai-hingga-kuartal-iii2023-akan-berlanjut |
| Krisis keuangan BUMN Karya | utang Waskita Rp45,84 T dan rugi ±Rp3 T (2024); merger WSKT–WIKA ditunda ke 2027; restrukturisasi ADHI–PTPP selesai; Nindya Karya–Brantas Abipraya digabung | 2024–Nov 2026 | estimasi (media) | https://katadata.co.id/amp/finansial/korporasi/6b0823d3f11ac/beban-bumn-karya-belum-tuntas-merger-wskt-wika-mundur-ke-2027 ; https://market.bisnis.com/read/20250807/192/1900008/terjepit-arus-kas-negatif-bumn-karya-menanti-penyelamatan-danantara |
| Kontrak baru turun | WIKA 2024 ±Rp20 T (turun >31%); ADHI 2024 turun 46,85%; WIKA H1 2025 Rp4,3 T (turun 58%); PTPP 2025 Rp24,95 T (dari Rp27,09 T) | 2024–2025 | resmi (laporan emiten via media) | https://market.bisnis.com/read/20250215/192/1839834/wijaya-karya-blak-blakan-kontrak-baru-wika-susut-rp84-triliun ; https://market.bisnis.com/read/20260120/192/1945600/ptpp-raih-kontrak-baru-rp2495-triliun-pada-2025-ini-5-proyek-terbesarnya ; https://finance.detik.com/bursa-dan-valas/d-8037654/wika-kantongi-kontrak-baru-rp-4-33-t |
| Ketergantungan APBN | rata-rata ±50% kontrak BUMN Karya berasal dari proyek APBN | 2025 | estimasi (analis via media) | https://market.bisnis.com/read/20250205/192/1837191/jurus-adhi-karya-adhi-hadapi-pemangkasan-anggaran-infrastruktur-prabowo |
| Dampak AI | data tidak ditemukan; pekerjaan lapangan diperkirakan paparannya lebih rendah daripada IT/akuntansi (interpretasi, bukan data) | – | – | – |
| Jam kerja/burnout proyek | data tidak ditemukan | – | – | – |

### 4.6 Usaha sampingan / usaha sendiri

| Bentuk | Perkiraan tarif | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Jasa desain bangunan (gambar, umumnya dikerjakan arsitek, sering juga oleh sarjana sipil) | Rp150–800 rb/m² (contoh rumah 90 m² × Rp150 rb = Rp13,5 jt); pendatang baru Rp350–700 rb/m² (narasumber Gapensi) | 2021–2023 (data lama) | estimasi | https://www.idntimes.com/life/diy/berapa-biaya-arsitek-c1c2-01-5p5zc-mdh8sb ; https://www.detik.com/properti/berita/d-6803062/biaya-jasa-arsitek-saat-mau-renovasi-rumah |
| Persentase dari nilai bangunan (pedoman IAI) | contoh 8% untuk bangunan Rp200 jt (= Rp16 jt), persentase turun seiring nilai proyek naik | ±2022 | estimasi | https://www.idntimes.com/life/diy/berapa-biaya-arsitek-c1c2-01-5p5zc-mdh8sb |
| Kontraktor renovasi kecil | gaji pekerja di sektor renovasi Rp5–9 jt (bukan laba usaha); laba usaha kontraktor kecil tidak ditemukan | 2026 | estimasi | https://dealls.com/pengembangan-karir/gaji-kontraktor |
| Jasa RAB/PBG terpisah | tidak ditemukan | – | – | – |

### 4.7 Kondisi pasar kerja 2025–2026

- **2025 lesu:** anggaran PU dipangkas (sempat disebut dipotong Rp81 T dari pagu Rp110,95 T; realisasi pagu sekitar Rp84–86 T), kontrak baru BUMN Karya turun. **estimasi (media)**, https://ekonomi.bisnis.com/read/20240902/45/1796285/anggaran-infrastruktur-2025-susut-wamen-tiko-ungkap-dampak-ke-penyehatan-bumn-karya ; https://ekonomi.bisnis.com/read/20250929/45/1915497/menilik-kinerja-bumn-karya-di-tengah-minimnya-proyek-infrastruktur
- **2026 pulih sebagian:** pagu awal PU Rp118,5 T (+38,27% dari Rp85,7 T di 2025), lalu dipangkas Rp12,71 T; per Okt 2026 sekitar Rp106,18 T; realisasi s.d. Mei 2026 Rp33,49 T (31,39%). **resmi (dikutip media)**, https://ekonomi.bisnis.com/read/20260204/45/1950077/kementerian-pu-dapat-anggaran-rp1185-triliun-sepanjang-tahun-ini-ini-daftar-proyeknya ; https://www.inews.id/news/nasional/anggaran-kementerian-pu-2026-dipangkas-rp1271-triliun-proyek-infrastruktur-terdampak
- **2027:** pagu PU Rp114,59 T. **resmi (dikutip media)**, https://www.rctiplus.com/news/detail/terkini/5465089/anggaran-kementerian-pu-naik-jadi-rp114-59-triliun-di-2027--ini-rincian-proyeknya
- Data jumlah lowongan insinyur sipil 2025–2026 **tidak ditemukan**.

### 4.8 Usulan parameter simulasi — Teknik Sipil

Rentang gaji dari sumber berlabel di atas. Lama minimal, peluang, risiko = **asumsi model**. Risiko PHK BUMN Karya dinaikkan untuk 2023–2027 karena krisis keuangan dan merger.

| Level | Gaji Jakarta (Rp jt) | Gaji daerah/proyek (Rp jt) | Lama minimal (th) | Peluang promosi per tahun | Risiko PHK per tahun |
|---|---|---|---|---|---|
| Site Engineer / Staf Teknik | 5,5–8 | 4,5–7 (+tunjangan proyek luar Jawa, tidak ada data) | 3 | 30% | BUMN Karya 2023–2027: 6%; swasta 6%; konsultan 4% |
| Supervisor / Koordinator Lapangan | 9–15 | 7–12 | 3 | 20% | BUMN Karya 6%; swasta 6% |
| Site Manager | 15–25 | 12–20 | 4 | 12% | 5% |
| Project Manager | 20–50 | 15–35 | 5 | 6% | 5% |
| Manajer Divisi / Direktur | 50+ (tidak ada data pasti) | – | – | – | 4% |
| Sektor tambang/migas (pengali) | ×1,5–2,5 dari kontraktor umum pada level sama (dasar: rentang Dealls tambang Rp10–25 jt vs infrastruktur Rp6–12 jt) | – | – | – | 7% (siklus komoditas) |
| PNS Kementerian PU (IIIa → IIIb …) | gaji pokok 2,8–4,6 + tukin 6,3–7,5 → total ±9–12 (estimasi) | sama | 4 per golongan | 80% naik pangkat reguler tiap 4 th | 0% |
| Usaha desain/RAB sampingan | 0–10 per bulan (proyek rumah tinggal Rp10–20 jt per proyek, data lama) | sama | – | 1–4 proyek/tahun | risiko pendapatan |

Pengaruh kondisi makro yang disarankan (asumsi model): bila anggaran PU turun >20% dari tahun sebelumnya, naikkan risiko PHK kontraktor ×1,5 dan turunkan peluang diterima kerja fresh grad 25%.

Syarat masuk tiap jalur (asumsi model, berdasar sumber di atas):
- **BUMN Karya:** S1 Sipil, Rekrutmen Bersama BUMN, bersedia ditempatkan di proyek seluruh Indonesia.
- **Kontraktor swasta / konsultan:** S1 Sipil; SKK Ahli Muda membantu sejak fresh graduate; level Madya/Utama untuk posisi kunci tender.
- **PNS PU:** lulus CPNS formasi teknik sipil.
- **Usaha desain/kontraktor kecil:** jaringan klien; untuk tender pemerintah perlu badan usaha dan SKK tenaga ahli.

---

## 5. Daftar data yang tidak ditemukan (ringkas)

- Tabel gaji 2025/2026 Michael Page, Robert Walters, Kelly Services untuk keempat bidang (laporan bergerbang formulir; hanya Michael Page 2020/2022 terbaca).
- Reddit r/indonesia dan r/finansial: tidak bisa diakses (403/diblokir). Anekdot hanya dari forum Alomedika (dokter).
- Masa tunggu dan kesesuaian bidang per prodi (Informatika, Akuntansi, Sipil) di ITB/UGM/UI; yang tersedia hanya per fakultas (UI) atau per prodi lain (Teknik Komputer ITS).
- Laju PHK tahunan per profesi (IT, akuntan, sipil, dokter).
- Biaya pendaftaran UKMPPD, UKT tahap profesi kedokteran terpisah, rasio kelulusan UKMPPD dan seleksi PPDS.
- Total take-home dokter PNS puskesmas (komponen tukin/jaspel berbeda per daerah).
- Gaji partner KAP; biaya resmi CPA (IAPI) dan CA (IAI).
- Gaji konsultan teknik sipil; syarat pengalaman SKK Madya/Utama; data jam kerja proyek.
- Laba usaha sendiri (software house, klinik pratama, kontraktor kecil).
- Data lowongan agregat nasional 2025–2026 per bidang.
