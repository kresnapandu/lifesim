# Riset Karier B: Hukum, Manajemen Bisnis, DKV, Pendidikan (Guru)

Disusun 2026-12-16 untuk engine simulasi kehidupan (umur 18–40, 1 giliran = 1 tahun).

**Legenda tanda:**
- **resmi** = regulasi atau data pemerintah/BPS/BKN/Kemnaker, atau dokumen resmi kampus/organisasi profesi.
- **estimasi** = survei rekruter, media, agregator gaji (Payscale/Indeed/LokerID), iklan lowongan, atau hitungan turunan.
- **anekdot** = cerita perorangan (liputan Mojok dan sejenisnya). Reddit (r/indonesia, r/finansial) **tidak bisa diakses** dari mesin ini (HTTP 403), jadi tidak ada kutipan Reddit.
- **asumsi model** = angka usulan untuk simulasi yang tidak diambil langsung dari sumber. Dipakai hanya di tabel "Usulan parameter simulasi".

Semua gaji dalam Rupiah per bulan, bruto, kecuali disebut lain.

---

## 0. Data lintas jurusan (konteks makro)

| Indikator | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Tingkat pengangguran terbuka nasional | 4,85% (7,46 juta orang) | Agu 2025 | resmi | https://www.bps.go.id/id/pressrelease/2025/11/05/2479 ; https://ekonomi.bisnis.com/read/20251105/12/1926326/tingkat-pengangguran-terbuka-tpt-naik-agustus-2025-sentuh-485 |
| TPT lulusan D-IV/S1/S2/S3 | 5,39% | Agu 2025 | resmi (dikutip media) | https://www.detik.com/edu/detikpedia/d-8268287/bps-7-46-juta-orang-indonesia-jadi-pengangguran-paling-banyak-dari-lulusan-ini |
| Pengangguran berpendidikan D-IV/S1 ke atas | 880,43 ribu orang (11,93% dari penganggur); Agu 2025: 12,12% | Agu 2026 | resmi (dikutip media) | https://www.cnbcindonesia.com/news/20261106084938-4-782835/880-ribu-sarjana-ri-masih-menganggur |
| PHK tercatat Kemnaker (peserta JKP) | 88.519 orang (naik 13,54% dari 77.965 pada 2024); Jabar 18.815, Jateng 14.700, Banten 10.376, DKI 6.311 | 2025 | resmi (catatan: hanya yang terklasifikasi JKP, jadi kurang dari angka sebenarnya) | https://ekonomi.bisnis.com/read/20260114/12/1944177/pekerja-korban-phk-melonjak-di-2025-tembus-88519-orang |
| Median gaji lulusan baru S1, tracer study | ITB Rp8,3 jt; UI Rp7,5 jt (FEB UI Rp9 jt); UGM Rp6 jt (42,98% alumni UGM di rentang Rp5–10 jt) | tracer 2025 | resmi kampus (dikutip media) | https://www.kompas.com/edu/read/2024/11/30/154948971/berapa-gaji-dan-tunjangan-guru-pns-pppk-dan-honorer-2025 (artikel terkait di halaman yang sama) ; https://www.metrotvnews.com/read/KRXCQyz2-sering-cetak-lulusan-dengan-karier-mentereng-yuk-intip-gaji-lulusan-ugm |
| Masa tunggu kerja pertama UGM (S1 & sarjana terapan) | rata-rata 3 bulan; 91,61% dapat kerja <6 bulan | tracer 2025 | resmi kampus | https://alumni.ugm.ac.id/wp-content/uploads/sites/293/2026/02/Laporan-Tahunan-Tracer-Study-2025-1.pdf |
| Kesesuaian bidang kerja UGM | 65,51% sangat sesuai/sesuai | tracer 2024 | resmi kampus | https://dbsmb.sv.ugm.ac.id/wp-content/uploads/sites/67/2026/04/Laporan-Tracer-Studi-2024.pdf |
| Masa tunggu kerja pertama UNY (kampus LPTK/kependidikan) | rata-rata ±9,1 bulan | tracer 2024 | resmi kampus | https://dka.uny.ac.id/sites/dka.uny.ac.id/files/Laporan%20Tracer%20Study%202024.pdf |
| Paparan AI generatif, Indonesia | ±3–4% pekerjaan di kategori paparan tertinggi; pekerja administrasi (clerical): 93,9% terpapar, 67,5% di kelompok tertinggi; paparan usia 15–24: 26,1% vs dewasa 21,1% | 2025 | resmi (ILO, blog; angka clerical perlu dicek ke paper) | https://www.ilo.org/resource/article/navigating-generative-ai%E2%80%99s-transformations-asean-labour-markets ; https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure |
| Seleksi CPNS | 3,96 juta pelamar untuk 250.407 formasi, ±15,8 pelamar per formasi; Kemenkumham ±63 per formasi | 2024 | resmi (BKN, dikutip media); rasio = hitungan estimasi | https://finance.detik.com/cpns/d-7529635/pelamar-cpns-2024-capai-3-2-juta-ini-instansi-yang-ramai-dan-sepi-peminat ; https://bkn.go.id/unggahan/2024/10/SIARAN-PERS-Nomor-010-RILIS-BKN-X-2024-16-Oktober-2024.pdf |
| Gaji pokok PNS gol. IIIa (S1) | Rp2.785.700 – Rp4.575.200 (PP 5/2024, masih dipakai 2025) | 2024–2025 | resmi | https://www.kompas.com/edu/read/2024/11/30/154948971/berapa-gaji-dan-tunjangan-guru-pns-pppk-dan-honorer-2025 |
| Gaji pokok PPPK gol. IX (S1) | mulai Rp3.203.600 (MK 0 th), Perpres 11/2024 | 2025 | resmi | https://nasional.kontan.co.id/news/15-juta-guru-asn-daerah-peroleh-tpg-1x-gaji-pokok-berapa-gaji-guru-pppk-2025-1 |
| BUMN (perbankan), rekrutmen bersama | Staf/MT Rp5–8 jt; staf senior ±Rp10 jt; manajer Rp27–30 jt; branch manager Rp68–74 jt | 2025 | estimasi | https://www.bloombergtechnoz.com/detail-news/65177/kisaran-gaji-fresh-graduate-di-rekrutmen-bersama-bumn-2025 |
| Kelangsungan usaha baru | ±50% bertahan tahun ke-1, ±30% tahun ke-2, ±10% lebih lama | 2015 (opini pakar, bukan survei nasional) | estimasi | https://ekonomi.bisnis.com/read/20150609/87/441741/ini-strategi-umkm-melewati-3-tahun-pertama-bisnis |
| Kriteria UMKM (PP 7/2021) | Mikro: omzet ≤Rp2 M/tahun, modal ≤Rp1 M; Kecil: omzet Rp2–15 M, modal Rp1–5 M; Menengah: omzet Rp15–50 M, modal Rp5–10 M | 2021 (berlaku) | resmi | https://peraturan.bpk.go.id/Home/Details/161837/pp-no-7-tahun-2021 |
| Rata-rata pendapatan bersih UMKM mikro per bulan | tidak ditemukan | – | – | – |

---

## 1. HUKUM

### 1.1 Biaya pendidikan dan sertifikasi

| Item | Angka | Durasi | Tahun | Tanda | Sumber |
|---|---|---|---|---|---|
| UKT S1 Hukum UGM | Rp0 / 2,3 jt / 4,6 jt / 6,9 jt / 9,2 jt per semester; IPI Rp0–20 jt | 8 semester | 2025 | resmi (dikutip media) | https://www.kompas.tv/info-publik/619328/berapa-biaya-kuliah-hukum-ini-perbandingan-ui-ugm-unpad-unpar-upi-sthb-dan-trisakti |
| UKT S1 Hukum Unpad | UKT Rp7 jt/semester; IPI Rp50 jt (jalur mandiri) | 8 semester | 2025 | resmi (dikutip media) | sama |
| IPI Hukum UI (jalur mandiri) | gol. 1–2 Rp0; 3–4 Rp25 jt; 5–8 Rp35 jt; 9–11 Rp48 jt. Rentang UKT golongan 1–11 tidak ditemukan; UKT maksimum ±Rp14 jt (2026) | 8 semester | 2025/2026 | estimasi | sama ; https://www.gebrak.id/2026/03/update-ukt-universitas-indonesia-2026.html |
| PTS menengah (Hukum) | tidak ditemukan (angka Trisakti/Unpar di artikel Kompas TV tidak terbaca) | – | – | – | – |
| **Total S1 PTN (hitungan)** | UGM: Rp0–73,6 jt (8×UKT) + IPI 0–20 jt | ±4 tahun | 2025 | estimasi (hitungan) | turunan dari baris UGM |
| PKPA (Pendidikan Khusus Profesi Advokat), contoh FH UGM–PERADI | Rp5 jt (online) / Rp5,5 jt (hybrid) + pendaftaran Rp250 rb | ±2–3 bulan | 2025 (angkatan XIV–XIX) | resmi penyelenggara | https://law.ugm.ac.id/en/pkpa-angkatan-xiv-fakultas-hukum-ugm-berkolaborasi-dengan-peradi-rba/ |
| Ujian Profesi Advokat (UPA) PERADI: biaya | tidak ditemukan | – | – | – | – |
| UPA: peserta | 3.080 peserta di 39 kota (14 Des 2024); gelombang II 6 Des 2025 | 2024–2025 | resmi (dikutip media) | https://rm.id/baca-berita/nasional/247446/diikuti-3080-peserta-ujian-profesi-advokat-peradi-banjir-peminat ; https://www.jawapos.com/berita-daerah/2512060229/upa-peradi-2025-wilayah-yogyakarta-digelar-di-fakultas-hukum-ugm |
| UPA: tingkat kelulusan | 2024–2025 tidak ditemukan. Historis: ±30–32% (era 2014), ±8–9% pada ujian pertama | historis | estimasi | https://www.hukumonline.com/berita/a/hanya-3044-yang-lulus-ujian-advokat-hol14505/ ; https://www.metrotvnews.com/read/NP6CLv7Y-3643-calon-advokat-jalani-ujian-profesi |
| Magang advokat | minimal 2 tahun terus-menerus di kantor advokat; usia minimal 25 tahun (UU 18/2003 Pasal 3) | 2 tahun | berlaku | resmi | UU 18/2003 tentang Advokat, Pasal 3 ayat (1) huruf d & g (teks UU; URL resmi tidak dibuka dalam riset ini) |
| Notaris: syarat | S1 Hukum + Magister Kenotariatan (M.Kn); magang/bekerja di kantor notaris ≥24 bulan berturut-turut; usia ≥27 tahun (UU 2/2014 Pasal 3); syarat INI: ujian pra-ALB, Magang Bersama 4×, 18 poin, lalu Ujian Kode Etik Notaris | M.Kn ±2 th + magang 2 th | berlaku | resmi | https://peraturan.go.id/files/uu2-2014pjl.pdf ; https://www.hukumonline.com/berita/a/mau-jadi-notaris-begini-syarat-dan-tahapannya-lt66697bb231918 |
| Biaya M.Kn UGM | UKT ±Rp12 jt/semester (domestik) | 4 semester | 2026 | resmi (leaflet) | https://law.ugm.ac.id/wp-content/uploads/sites/9/2026/04/Leaflet-Program-Studi-MKn-UGM-2026.pdf |
| Biaya M.Kn UI | tidak ditemukan | – | – | – | – |
| Penghasilan notaris | tidak ditemukan | – | – | – | – |
| Jalur hakim | CPNS analis perkara/calon hakim (gol. IIIa) → pendidikan calon hakim; detail durasi tidak ditemukan | – | – | – | – |
| Jalur jaksa | CPNS → Pendidikan dan Pelatihan Pembentukan Jaksa → Ajun Jaksa Madya (gol. IIIa); durasi PPPJ tidak ditemukan | – | – | – | – |

### 1.2 Masa tunggu dan kesesuaian bidang

| Indikator | Angka | Tanda | Sumber |
|---|---|---|---|
| Masa tunggu khusus lulusan Hukum | tidak ditemukan (pakai proksi UGM ±3 bulan semua prodi) | – | lihat bagian 0 |
| % lulusan Hukum bekerja sesuai bidang | tidak ditemukan (proksi UGM 65,51% semua prodi) | – | lihat bagian 0 |
| Persaingan | Hukumonline (2025) menyebut "tingginya tingkat persaingan khususnya lulusan muda" sebagai tantangan utama profesi hukum | estimasi | https://www.hukumonline.com/berita/a/meneropong-bursa-gaji-profesional-hukum-di-tahun-ular-kayu-lt67c5aed7f0d2e |

### 1.3 Gaji per tahap dan jenis pemberi kerja

| Pemberi kerja / level | Gaji per bulan | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Law firm kecil, Jakarta: junior associate (lulusan baru–2 th) | Rp3,5–4 jt (Jakarta Timur); Rp4,5–6,8 jt (1–3 th, Jakarta Barat) | 2025 | estimasi (iklan lowongan) | https://kitalulus.com/lowongan/detail/junior-associate-k7l1 ; https://glints.com/id/opportunities/jobs/junior-associate/0fdd1672-b63c-49c8-9a46-754152790b38 |
| Law firm kecil–menengah, Jakarta: associate 1–3 th | Rp5,5–6,5 jt; Rp8–10 jt; Rp8–12 jt (imigrasi) | 2025 | estimasi (iklan) | https://dealls.com/en/loker/associate-1~luna-law-partnership ; https://glints.com/id/opportunities/jobs/associate-lawyer/b477248e-2d73-4b28-b587-ee98adbeed4e ; https://id.jobstreet.com/id/expiredjob/88204971 |
| Law firm, associate ≥5 th | Rp20–25 jt + bonus per perkara | 2025–2026 | estimasi (1 iklan) | https://glints.com/id/en/opportunities/jobs/associate-lawyer/86b06715-3aea-4097-9af2-dc4b671cf1e2 |
| Law firm top-tier Jakarta: mid-level associate | Rp20–35 jt | 2026 | estimasi (situs komersial, sumber data tidak jelas) | https://legalalphabet.com/blog/legal-salary-guide-indonesia-2026 |
| Law firm top-tier Jakarta: senior associate | Rp45–70 jt | 2026 | estimasi | sama |
| Law firm internasional: middle associate / senior associate | Rp70 jt / Rp110 jt | 2025 | estimasi (Michael Page Salary Guide 2025 via Hukumonline) | https://www.hukumonline.com/berita/a/meneropong-bursa-gaji-profesional-hukum-di-tahun-ular-kayu-lt67c5aed7f0d2e |
| Partner top-tier | Rp100–200 jt+ plus bagi hasil | 2026 | estimasi | https://legalalphabet.com/blog/legal-salary-guide-indonesia-2026 |
| In-house: legal staff (perusahaan pembiayaan/yayasan) | Rp5,9–7,3 jt | 2025–2026 | estimasi (Jobstreet per perusahaan) | https://id.jobstreet.com/companies/clipan-finance-indonesia-168555608057657/salaries/legal-staff ; https://id.jobstreet.com/companies/yayasan-kehati-168553995113689/salaries/legal-staff |
| In-house: Legal & Compliance Manager | Rp40 jt | 2025 | estimasi (Michael Page) | https://www.hukumonline.com/berita/a/meneropong-bursa-gaji-profesional-hukum-di-tahun-ular-kayu-lt67c5aed7f0d2e |
| In-house: Senior Legal Counsel | Rp55 jt | 2025 | estimasi (Michael Page) | sama |
| In-house: Head of Legal & Compliance / Head of Corsec | Rp75 jt | 2025 | estimasi (Michael Page) | sama |
| In-house: General Counsel / Legal Director | Rp140 jt / Rp150 jt (2026: direktur legal hingga ±Rp190 jt) | 2025–2026 | estimasi (Michael Page) | sama ; https://www.michaelpage.co.id/recruitment-expertise/market-insights/highest-paying-jobs-indonesia (diblokir anti-bot, angka via ringkasan pencarian) |
| In-house bank besar | Rp25–65 jt tergantung senioritas; bonus 1–3 bulan gaji | 2026 | estimasi | https://legalalphabet.com/blog/legal-salary-guide-indonesia-2026 |
| Regulator (BI/OJK), legal officer mid-level | Rp15–30 jt | 2026 | estimasi | sama |
| Jaksa (Ajun Jaksa Madya, IIIa) | gapok Rp2,79–4,58 jt + tukin Rp3,13 jt (kelas 5) atau Rp4,60 jt (kelas 8), sumber berbeda | 2024–2025 | resmi (gapok) / estimasi (tukin) | https://www.rctiplus.com/news/detail/ekonomi/5424741/segini-kisaran-gaji-dan-tunjangan-pns-kejaksaan ; https://www.ocbc.id/id/article/2024/11/26/gaji-pns-kejaksaan |
| Hakim (gol. IIIa, MK 0–1 th) | gapok Rp2.785.700 (PP 44/2024) + tunjangan jabatan hakim. PP 42/2025 menaikkan tunjangan menjadi ±Rp46,7–110,5 jt per bulan (kenaikan terbesar untuk hakim junior, hingga 280%), berlaku 2026 | 2025–2026 | resmi (dikutip media) | https://www.cnnindonesia.com/edukasi/20250415121305-561-1218925/berapa-gaji-hakim-di-indonesia-simak-rincian-dan-tunjangannya ; https://kabar24.bisnis.com/read/20260211/16/1951997/gaji-hakim-naik-280-persen-ini-besarannya-di-setiap-jabatan ; https://perpustakaan.dpr.go.id/epaper/index/popup/id/20357 |
| Notaris | tidak ditemukan | – | – | – |
| Jakarta vs daerah | Surabaya ±20–30% di bawah Jakarta (mid-level Rp12–25 jt); Bandung/Medan dll. ±30–40% di bawah (mid-level Rp10–20 jt) | 2026 | estimasi | https://legalalphabet.com/blog/legal-salary-guide-indonesia-2026 |
| Advokat mandiri / usaha sendiri | tidak ditemukan | – | – | – |

### 1.4 Jalur karier

| Jalur | Level (urutan) | Perkiraan waktu | Tanda | Sumber |
|---|---|---|---|---|
| Law firm | Intern/paralegal → Junior Associate (PKPA+UPA, magang 2 th) → Associate → Middle Associate → Senior Associate → Counsel → Partner | Lama per level tidak ditemukan. Pindah firma (lateral) paling menguntungkan di tahun ke-3 sampai ke-7, dengan kenaikan 15–30% | estimasi | https://legalalphabet.com/blog/legal-salary-guide-indonesia-2026 ; Michael Page via Hukumonline |
| In-house | Legal Staff/Officer → Legal Counsel → Senior Legal Counsel → Legal Manager → Head of Legal → General Counsel/Legal Director | tidak ditemukan | estimasi | Michael Page via Hukumonline |
| Jaksa | CPNS → PPPJ → Ajun Jaksa Madya (IIIa) → Ajun Jaksa (IIIb) → Jaksa Pratama (IIIc) → Jaksa Muda (IIId) → dst. | kenaikan pangkat PNS reguler ±4 tahun (aturan umum PNS; tidak diverifikasi khusus jaksa) | resmi (struktur) / tidak ditemukan (durasi) | https://economy.okezone.com/read/2025/06/14/622/3146606/segini-rincian-gaji-dan-tunjangan-jaksa-semua-golongan |
| Hakim | CPNS calon hakim → hakim pratama → hakim tingkat pertama → hakim tinggi → ketua pengadilan | tidak ditemukan | – | – |
| Notaris | S1 → M.Kn → magang ≥24 bulan → UKEN/INI → pengangkatan (usia ≥27) | minimal ±4 tahun setelah S1 | resmi | lihat 1.1 |

### 1.5 Risiko

| Risiko | Temuan | Tanda | Sumber |
|---|---|---|---|
| PHK | PHK nasional 2025: 88.519 (JKP). Data khusus sektor hukum tidak ditemukan | resmi / – | lihat bagian 0 |
| AI generatif | Pekerjaan administrasi (clerical) paling terpapar (93,9% terpapar di Indonesia). Paralegal dan riset dokumen termasuk tugas rutin yang terpapar; data khusus profesi hukum Indonesia tidak ditemukan | resmi (ILO) | https://www.ilo.org/resource/article/navigating-generative-ai%E2%80%99s-transformations-asean-labour-markets |
| Persaingan / oversupply | Persaingan lulusan muda ketat. Ada kritik terhadap "pabrik advokat" (banyak organisasi advokat, banyak PKPA) | estimasi | https://www.hukumonline.com/berita/a/meneropong-bursa-gaji-profesional-hukum-di-tahun-ular-kayu-lt67c5aed7f0d2e ; https://www.hukumonline.com/tag/berita/ujian-profesi-advokat |
| Beban kerja (jam kerja law firm) | tidak ditemukan | – | – |

### 1.6 Usaha sampingan

| Jenis | Pendapatan | Tanda | Sumber |
|---|---|---|---|
| Konsultasi hukum online (mis. Justika), pembuatan kontrak/legal drafting lepas, pengajar PKPA/bimbel hukum | tidak ditemukan | – | – |

### 1.7 Kondisi pasar kerja 2025–2026

| Temuan | Tahun | Tanda | Sumber |
|---|---|---|---|
| Michael Page: rekrutmen 2025 "terukur" dengan sentimen "optimisme hati-hati" di bawah pemerintahan baru | 2025 | estimasi | https://www.hukumonline.com/berita/a/meneropong-bursa-gaji-profesional-hukum-di-tahun-ular-kayu-lt67c5aed7f0d2e |
| Spesialisasi (teknologi, IP, energi, transaksi lintas negara) dibayar 20–40% di atas generalis | 2026 | estimasi | https://legalalphabet.com/blog/legal-salary-guide-indonesia-2026 |
| Kenaikan tunjangan hakim lewat PP 42/2025 (berlaku 2026) membuat jalur hakim jauh lebih menarik secara finansial | 2025–2026 | resmi | https://kabar24.bisnis.com/read/20260211/16/1951997/gaji-hakim-naik-280-persen-ini-besarannya-di-setiap-jabatan |

### 1.8 Usulan parameter simulasi: HUKUM

> Rentang gaji diturunkan dari sumber di atas (estimasi). Peluang promosi dan risiko PHK per tahun adalah **asumsi model**, karena tidak ada sumber yang memberi angka per tahun. Angka PHK Kemnaker (88.519 orang pada 2025) terlalu kecil dibanding jumlah pekerja formal untuk dipakai langsung, dan juga tidak mencakup semua PHK.

| Jalur | Level | Gaji bulanan (Jakarta) | Lama min. sebelum naik | Peluang promosi/th | Risiko PHK/th | Syarat masuk |
|---|---|---|---|---|---|---|
| Law firm kecil | Junior Associate | 3,5–7 jt | 2 th | 30% | 6% | S1 Hukum; PKPA (±Rp5,5 jt) disarankan |
| Law firm kecil | Associate (advokat) | 8–12 jt | 3 th | 25% | 5% | Lulus UPA, magang 2 th, usia ≥25, disumpah |
| Law firm kecil | Senior Associate / Partner kecil | 20–25 jt | – | 10% | 5% | ≥5 th pengalaman |
| Law firm top-tier | Junior Associate | tidak ditemukan (asumsi 12–18 jt) | 2 th | 35% | 5% | S1 PTN top + IPK tinggi + bahasa Inggris; peluang diterima asumsi 5% |
| Law firm top-tier | Mid Associate | 20–35 jt (firma internasional ±70 jt) | 3 th | 30% | 5% | Advokat |
| Law firm top-tier | Senior Associate | 45–70 jt (firma internasional ±110 jt) | 4 th | 15% | 5% | – |
| Law firm top-tier | Partner | 100–200 jt+ | – | – | 2% | Membawa klien (book of business) |
| In-house | Legal Staff | 6–7,3 jt | 3 th | 25% | 5% | S1 Hukum |
| In-house | Legal Counsel / Senior LC | 25–55 jt | 3 th | 20% | 5% | 5–8 th pengalaman |
| In-house | Legal Manager / Head | 40–75 jt | 5 th | 10% | 5% | – |
| In-house | General Counsel | 140–150 jt | – | – | 4% | – |
| Jaksa (PNS) | Ajun Jaksa Madya (IIIa) | ±6–9 jt (gapok + tukin) | 4 th | 90% (kenaikan pangkat reguler) | 0,2% | CPNS (±15–60 pelamar per formasi), PPPJ |
| Hakim (PNS) | Hakim junior | tidak ditemukan secara pasti (tunjangan baru mulai ±46,7 jt, berlaku 2026) | 4 th | 80% | 0,2% | CPNS calon hakim + pendidikan |
| Notaris | Notaris mandiri | tidak ditemukan | – | – | – | S1 + M.Kn (UKT UGM ±Rp12 jt/semester), magang 24 bulan, UKEN, usia ≥27 |

Faktor daerah: dikali 0,7–0,8 untuk Surabaya, 0,6–0,7 untuk kota lain (sumber: LegalAlphabet 2026, estimasi). Gaji PNS tidak dikoreksi per daerah.

---

## 2. MANAJEMEN BISNIS

### 2.1 Biaya kuliah

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| BINUS Management (PTS menengah-atas) | ±Rp20,3 jt/semester (BBS ±Rp23,1 jt) + lab Rp1,86 jt + peralatan Rp9,9 jt + DP3 Rp40 jt | 2025/2026 | estimasi (media mengutip tabel resmi, ada angka yang tidak konsisten) | https://www.idntimes.com/life/education/biaya-kuliah-binus-tahun-akademik-2025-2026-00-hprr8-n0fdbd |
| Total BINUS (hitungan) | ±8×20,3 jt + 40 jt + 11,8 jt ≈ Rp214 jt | 2025 | estimasi (hitungan) | turunan |
| UKT Manajemen FEB UI/UGM | tidak ditemukan | – | – | – |
| Prasetiya Mulya / Trisakti | tidak ditemukan | – | – | – |
| Uang pangkal PTS secara umum | ±Rp25–150 jt | 2026 | estimasi | https://binus.ac.id/bandung/2026/09/perbandingan-biaya-kuliah-pts-vs-ptn-apakah-ptn-selalu-lebih-murah/ |
| Durasi | 4 tahun (8 semester) | – | resmi (standar S1) | – |

### 2.2 Masa tunggu dan kesesuaian bidang

| Indikator | Angka | Tanda | Sumber |
|---|---|---|---|
| Median gaji pertama lulusan FEB UI | Rp9 jt | resmi kampus (tracer 2025, dikutip media) | https://www.kompas.com/edu/read/2024/11/30/154948971/berapa-gaji-dan-tunjangan-guru-pns-pppk-dan-honorer-2025 (artikel terkait) |
| Masa tunggu khusus Manajemen | tidak ditemukan (proksi UGM 3 bulan) | – | – |
| % sesuai bidang | tidak ditemukan | – | – |

### 2.3 Gaji per tahap dan jenis pemberi kerja

| Pemberi kerja / level | Gaji per bulan | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| BUMN bank: Management Trainee | Rp5–8 jt (BRI Rp5,4–7,5 jt; Mandiri Rp5,3–6 jt) | 2024–2025 | estimasi | https://www.bloombergtechnoz.com/detail-news/65177/kisaran-gaji-fresh-graduate-di-rekrutmen-bersama-bumn-2025 ; https://kantorku.id/blog/gaji-banker/ ; https://finance.detik.com/bumn/d-7999769/lowongan-kerja-bank-mandiri-bni-hari-ini-cek-posisi-gajinya |
| BUMN non-bank (Telkom): MT | Rp7–8 jt | 2025 | estimasi | https://www.cnnindonesia.com/ekonomi/20250220115455-537-1200437/segini-besaran-gaji-pegawai-bumn-di-berbagai-posisi |
| BUMN bank: staf senior / manajer / branch manager | ±Rp10 jt / Rp27–30 jt / Rp68–74 jt | 2025 | estimasi | https://www.bloombergtechnoz.com/detail-news/65177/kisaran-gaji-fresh-graduate-di-rekrutmen-bersama-bumn-2025 |
| Korporasi: Sales Executive / Brand Manager / Account Manager | Rp10–15 jt / Rp18–35 jt / Rp20–35 jt (gaji pokok bruto, persentil bawah–tengah–atas) | tahun tidak tercantum (dokumen salary guide rekruter, kemungkinan sebelum 2021) | estimasi (sudah lama) | https://www.scribd.com/document/478852284/indonesia-salary-pdf |
| Korporasi: Brand Manager (Payscale) | rata-rata Rp150 jt/tahun (±Rp12,5 jt/bulan), rentang sangat lebar | 2025 | estimasi | https://payscale.com/research/ID/Job=Brand_Manager/Salary |
| Korporasi: Key Account Manager | rata-rata Rp236 jt/tahun (±Rp20 jt/bulan) | 2026 | estimasi | https://www.payscale.com/research/ID/Job=Key_Account_Manager/Salary |
| Korporasi: Sales & Marketing Manager | rata-rata Rp244 jt/tahun (±Rp20 jt/bulan), gaji pokok Rp150–325 jt/tahun | 2026 | estimasi | https://www.payscale.com/research/ID/Job=Sales_and_Marketing_Manager/Salary |
| MNC: Channel Director (level direktur sales) | ±Rp160 jt | 2026 | estimasi (Michael Page) | https://www.michaelpage.co.id/advice/market-insights/market-updates/highest-paying-jobs-indonesia |
| Konsultan Big 4: entry-level (KPMG) / manajer (PwC) | Rp5–7 jt / Rp27–30 jt | 2025–2026 | estimasi | https://www.kompas.com/edu/read/2024/11/30/154948971/berapa-gaji-dan-tunjangan-guru-pns-pppk-dan-honorer-2025 (artikel terkait) |
| Sales (Jobstreet by SEEK, peran sales) | Rp4–5,6 jt | 2025–2026 | estimasi | https://id.jobstreet.com/companies/jobstreet-by-seek-168557853049300/salaries/sales |
| PNS (S1, IIIa) | gapok Rp2,79–4,58 jt + tukin instansi (bervariasi) | 2025 | resmi (gapok) | lihat bagian 0 |
| Startup | tidak ditemukan | – | – | – |
| UMKM (pegawai) | tidak ditemukan. PP 36/2021 membolehkan usaha mikro dan kecil membayar di bawah UMP | – | resmi (aturan) | https://news.ddtc.co.id/berita/nasional/28040/usaha-mikro-kecil-boleh-bayar-upah-lebih-rendah-dari-ump |
| Jakarta vs daerah | tidak ditemukan khusus Manajemen | – | – | – |

### 2.4 Jalur karier

| Jalur | Level | Waktu naik | Tanda | Sumber |
|---|---|---|---|---|
| MT BUMN/korporasi | MT (±1 th program) → Officer/Staf → Asisten Manajer → Manajer → Branch Manager/GM | Durasi per level tidak ditemukan | estimasi (struktur) | Bloomberg Technoz 2025 |
| Sales | Sales Executive → Senior/Key Account → Area/Regional Sales Manager → National Sales Manager → Sales Director | tidak ditemukan | estimasi | Payscale, Scribd |
| Marketing | Marketing Executive → Assistant Brand Manager → Brand Manager → Marketing Manager → Head/Director | tidak ditemukan | estimasi | – |
| Wirausaha | Usaha mikro (omzet ≤Rp2 M/th) → kecil (Rp2–15 M) → menengah (Rp15–50 M) | Kelangsungan hidup: ±50% bertahan tahun ke-1, ±30% tahun ke-2, ±10% lebih lama | estimasi (2015) / resmi (kriteria) | https://ekonomi.bisnis.com/read/20150609/87/441741/ini-strategi-umkm-melewati-3-tahun-pertama-bisnis ; PP 7/2021 |
| Modal usaha umum | tidak ditemukan | – | – | – |
| Pendapatan bersih UMKM | tidak ditemukan | – | – | – |

### 2.5 Risiko

| Risiko | Temuan | Tanda | Sumber |
|---|---|---|---|
| PHK | 88.519 PHK (JKP) pada 2025, tertinggi sejak 2022. Padat di Jabar, Jateng, Banten (sektor manufaktur) | resmi | lihat bagian 0 |
| AI generatif | Peran administrasi dan back-office paling terpapar (clerical 93,9%) | resmi (ILO) | lihat bagian 0 |
| Oversupply | Lulusan sarjana menyumbang 12,12% penganggur (Agu 2025). Data khusus Manajemen tidak ditemukan | resmi | lihat bagian 0 |
| Kegagalan usaha | ±50% gagal di tahun pertama (opini pakar 2015). ILO 2020: 39,24% UMKM berhenti usaha (periode pandemi) | estimasi | https://ukmindonesia.id/baca-deskripsi-posts/waspada-inilah-3-penyebab-umkm-gagal-dan-gulung-tikar-bisnismu-termasuk |
| Beban kerja / target sales | tidak ditemukan | – | – |

### 2.6 Usaha sampingan
Reseller/dropship, toko online, dan konsultan bisnis UMKM umum disebut, tetapi **angka pendapatan tidak ditemukan**.

### 2.7 Kondisi pasar kerja 2025–2026

| Temuan | Tahun | Tanda | Sumber |
|---|---|---|---|
| Survei Robert Walters 2025: hingga 40% profesional Indonesia berharap naik gaji >10%; retensi talenta jadi tantangan | 2025 | estimasi | https://swa.co.id/read/455345/survei-gaji-robert-walters-2025-harapan-gaji-tinggi-dan-tantangan-retensi-talenta-di-indonesia |
| Porsi pekerja formal meningkat (BPS Agu 2025) | 2025 | resmi | https://ekonomi.bisnis.com/read/20251105/9/1926364/porsi-pekerja-formal-meningkat |
| Program MagangHub pemerintah (±46.000 peserta batch pertama) masuk kategori "bekerja" | 2025–2026 | resmi (dikutip media) | https://www.cnbcindonesia.com/news/20261106084938-4-782835/880-ribu-sarjana-ri-masih-menganggur |

### 2.8 Usulan parameter simulasi: MANAJEMEN

> Peluang promosi dan risiko PHK adalah **asumsi model**. Gaji level menengah ke atas memakai Payscale atau salary guide lama, jadi keyakinannya rendah.

| Jalur | Level | Gaji bulanan (Jakarta) | Lama min. | Promosi/th | PHK/th | Syarat masuk |
|---|---|---|---|---|---|---|
| BUMN | MT / Staf | 5–8 jt | 2 th | 40% | 1% | S1, IPK ≥3,0, lolos Rekrutmen Bersama BUMN (rasio tidak ditemukan; asumsi diterima 3%) |
| BUMN | Staf senior / Officer | ±10 jt | 4 th | 25% | 1% | – |
| BUMN | Manajer | 27–30 jt | 5 th | 12% | 1% | – |
| BUMN | Branch Manager / GM | 68–74 jt | – | 5% | 1% | – |
| Korporasi/MNC | Sales/Marketing Executive | 4–15 jt | 2 th | 30% | 6% | S1 |
| Korporasi/MNC | Brand/Key Account Manager | 12–35 jt | 3 th | 20% | 6% | 4–6 th pengalaman |
| Korporasi/MNC | Sales/Marketing Manager | ±20–30 jt | 4 th | 12% | 6% | – |
| Korporasi/MNC | Director/GM | ±160 jt (Channel Director MNC) | – | – | 5% | – |
| PNS | IIIa | gapok 2,8–4,6 jt + tukin | 4 th | 90% (pangkat) | 0,2% | CPNS (±15,8 pelamar per formasi) |
| Wirausaha | Usaha mikro | tidak ditemukan (asumsi: laba acak, bisa negatif) | – | naik ke "kecil" bila omzet >Rp2 M/th | tutup: 50% th-1, lalu ±30–40%/th (dari 50→30→10%) | Modal tidak ditemukan |

---

## 3. DKV (DESAIN KOMUNIKASI VISUAL)

### 3.1 Biaya kuliah

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| ITB (FSRD, termasuk DKV): UKT SNBT | contoh gol. 3 Rp8 jt; gol. 5 Rp20 jt per semester (rincian 2025 belum final saat artikel terbit) | 2025 | estimasi | https://mamikos.com/info/rincian-ukt-iuran-pengembangan-itb-jalur-mandiri-snbp-dan-snbt-mhs/?halaman=all |
| ITB (2024) | UKT Rp0–12,5 jt per semester untuk sebagian golongan | 2024 | estimasi | https://kabar24.bisnis.com/read/20240129/79/1736494/segini-biaya-kuliah-di-itb-per-semester-mahal |
| BINUS (umum) | mulai ±Rp21 jt/semester; khusus DKV tidak ditemukan | 2025 | estimasi | https://www.kompas.com/edu/copy/2025/09/01/120802871/twitter.com |
| Telkom University / Trisakti DKV | tidak ditemukan | – | – | – |
| Biaya alat (laptop, software, kamera) | tidak ditemukan | – | – | – |
| Durasi | 4 tahun | – | resmi (standar S1) | – |

### 3.2 Masa tunggu dan kesesuaian bidang

| Indikator | Angka | Tanda | Sumber |
|---|---|---|---|
| Median gaji lulusan Desain Produk ITB / Seni Rupa ITB | Rp5 jt / Rp4,85 jt (terendah di ITB; gaji terkecil Rp400 rb untuk alumnus Seni Rupa yang masih magang) | resmi kampus (tracer 2025, dikutip media) | https://www.kompas.com/edu/read/2024/11/30/154948971/berapa-gaji-dan-tunjangan-guru-pns-pppk-dan-honorer-2025 (artikel terkait) |
| Masa tunggu khusus DKV | tidak ditemukan | – | – |
| % sesuai bidang | tidak ditemukan | – | – |

### 3.3 Gaji per jenis pemberi kerja

| Pemberi kerja / level | Gaji per bulan | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Desainer grafis, rata-rata nasional | Rp3,6 jt (rentang Rp3,1–4,2 jt; 143 lowongan) | 2025–2026 | estimasi | https://www.loker.id/gaji/desain-arsitektur/grafis |
| Desainer grafis, rata-rata nasional (Indeed) | Rp3.798.695 (162 laporan; Jakarta Rp6,06 jt, Bekasi Rp6,59 jt, sampel sangat kecil) | 2026 | estimasi | https://id.indeed.com/salaries/desainer-grafis-Salaries |
| Junior graphic designer (Payscale) | ±Rp3,3 jt | 2025 | estimasi | https://www.payscale.com/research/ID/Job=Junior_Graphic_Designer/Salary |
| Jakarta Pusat | rata-rata Rp5,1 jt | 2025–2026 | estimasi | https://www.loker.id/gaji/desain-arsitektur/grafis/jakarta-pusat |
| Jakarta, desainer yang dituntut menguasai AI generatif | contoh iklan Rp8–11 jt | 2025–2026 | estimasi (1 iklan) | ringkasan pencarian Jobstreet (lihat 3.7) |
| UI/UX designer | nasional Rp5,37 jt; Jakarta Rp7,07 jt (n=4); iklan Jakarta Rp6–9,5 jt | 2025–2026 | estimasi | https://id.indeed.com/career/user-interface-designer/salaries |
| Graphic designer Jakarta (entry → senior) | Rp68,8 jt → Rp122 jt per tahun (±Rp5,7 → 10,2 jt/bulan), kemungkinan terlalu tinggi | 2025–2026 | estimasi | https://uiuxjobsboard.com/salary/graphic-designer/jakarta |
| Agency vs in-house, terpisah | tidak ditemukan | – | – | – |
| Art Director / Creative Director | tidak ditemukan (satu iklan "Art Direction" Rp7,5–8,5 jt, peran tidak jelas) | – | – | – |
| Freelance lokal: tarif logo | mahasiswa/UMKM rintisan Rp150–300 rb; skala menengah Rp500 rb–1 jt; korporasi mulai ±Rp2 jt sampai puluhan juta | 2025 | anekdot (wawancara Mojok) | https://mojok.co/liputan/harian/jasa-desain-logo-di-desa-gratisan-padahal-di-jakarta-sumber-cuan/ |
| Freelance lokal: tarif per jam | rata-rata Rp122.500/jam | 2025 | estimasi | https://www.payscale.com/research/ID/Job=Freelance_Graphic_Designer/Salary |
| Klien luar negeri (Upwork) | rata-rata platform global ±US$25/jam (umumnya US$15–35). Contoh profil Indonesia: US$20, 30, 50/jam (tarif yang diminta, bukan pendapatan) | 2025 | estimasi | https://www.upwork.com/hire/graphic-designers/cost/ ; https://www.upwork.com/hire/graphic-designers/id/ |
| Fiverr / Dribbble | tidak ditemukan | – | – | – |
| Ketidakstabilan penghasilan | Global: 61% desainer freelance menyebut AI memengaruhi pendapatan mereka (2024; 45% pada 2023). Data Indonesia tidak ditemukan. Anekdot: pembayaran baru masuk 3 bulan setelah pekerjaan selesai; desainer harus "multi job untuk bertahan hidup" | 2024 / anekdot | estimasi (99designs, global) / anekdot | https://www.designboom.com/design/99designs-survey-freelance-designers-ai-artificial-intelligence-10-24-2024/ ; https://mojok.co/liputan/menjadi-desainer-grafis-akar-rumput-waktu-itu-fana-revisi-abadi/ |
| PNS / BUMN untuk DKV | tidak ditemukan | – | – | – |

### 3.4 Jalur karier

| Jalur | Level | Waktu | Tanda | Sumber |
|---|---|---|---|---|
| In-house / agency | Junior Designer → Graphic Designer → Senior Designer → Art Director → Creative Director | tidak ditemukan | estimasi (struktur industri umum) | – |
| Digital product | UI/UX Designer → Senior → Lead → Design Manager | tidak ditemukan | – | – |
| Freelance | Lokal (UMKM) → klien korporasi → klien luar negeri | – | – | – |

### 3.5 Risiko

| Risiko | Temuan | Tanda | Sumber |
|---|---|---|---|
| AI generatif | Peran bergeser dari operator software menjadi kurator dan pengarah kreatif. Pekerjaan kecil (logo UMKM) yang biasa jadi pintu masuk desainer muda ikut tertekan. Keahlian teknis makin murah (laporan Nov 2026). Klaim bahwa WEF memperkirakan profesi ini "lenyap" tidak terverifikasi | estimasi | https://binus.ac.id/bandung/dkv/2025/12/12/desainer-grafis-vs-ai-apakah-lulusan-dkv-masih-relevan-di-tahun-2026/ ; https://journalarta.com/news/2026/11/09/ai-pekerja-kreatif-nilai-keahlian-teknis/?all=1 ; https://www.fortuneidn.com/tech/gempuran-ai-di-industri-kreatif-bentuk-standar-baru-talenta-desain-00-4vfn9-kdj0nk |
| Penurunan lowongan yang terukur | tidak ditemukan | – | – |
| Status kontrak / gaji rendah | Banyak desainer berstatus kontrak dengan gaji dirasa kurang | anekdot | https://mojok.co/liputan/menjadi-desainer-grafis-akar-rumput-waktu-itu-fana-revisi-abadi/ |
| Perlindungan hukum freelance | Lemah; jam kerja dan pendapatan tidak pasti | estimasi (jurnal UGM) | https://journal.ugm.ac.id/v3/ARJUNA/article/download/15576/5065 |

### 3.6 Usaha sampingan

| Jenis | Pendapatan | Tanda | Sumber |
|---|---|---|---|
| Jasa logo | Rp150 rb–1 jt per proyek (UMKM); ≥Rp2 jt (korporasi) | anekdot | Mojok (lihat 3.3) |
| Lomba desain logo (HUT daerah, instansi) | hadiah "bisa puluhan juta" | anekdot | Mojok (lihat 3.3) |
| Microstock / jual aset desain | tidak ditemukan | – | https://journal.isi.ac.id/index.php/dkv/article/download/15454/4330 (kualitatif) |

### 3.7 Kondisi pasar 2025–2026

| Temuan | Tahun | Tanda | Sumber |
|---|---|---|---|
| Ekonomi kreatif 2024 bernilai Rp1.611,2 T; PDB industri kreatif tumbuh 6,57% | 2024 | resmi (Kemenparekraf, dikutip media) | https://gizmologi.id/news/ai-ubah-cara-kerja-industri-kreatif/ |
| Iklan lowongan mulai mensyaratkan penguasaan AI generatif | 2025–2026 | estimasi | https://binus.ac.id/bandung/dkv/2025/12/12/desainer-grafis-vs-ai-apakah-lulusan-dkv-masih-relevan-di-tahun-2026/ |
| ±50% Gen Z memakai AI dalam pekerjaan kreatif | 2025 | estimasi | https://gizmologi.id/news/ai-ubah-cara-kerja-industri-kreatif/ |

### 3.8 Usulan parameter simulasi: DKV

> Gaji level senior, Art Director, dan Creative Director **tidak ditemukan**. Angka di baris itu adalah asumsi model dan ditandai. Volatilitas pendapatan freelance juga asumsi model.

| Jalur | Level | Gaji bulanan | Lama min. | Promosi/th | PHK/th | Syarat masuk |
|---|---|---|---|---|---|---|
| In-house/agency (daerah) | Junior Designer | 3,1–4,2 jt | 2 th | 30% | 8% | Portofolio; S1/D3 DKV tidak wajib |
| In-house/agency (Jakarta) | Junior/Graphic Designer | 5–6 jt | 2 th | 30% | 8% | Portofolio |
| In-house/agency (Jakarta) | Designer menengah (+ AI) | 8–11 jt | 3 th | 20% | 8% | Menguasai AI generatif |
| In-house/agency | Senior / Art Director | asumsi model 12–20 jt (tidak ditemukan) | 4 th | 12% | 7% | – |
| In-house/agency | Creative Director | asumsi model 25–50 jt (tidak ditemukan) | – | – | 6% | – |
| Digital product | UI/UX Designer | 5,4–9,5 jt | 2 th | 25% | 8% | Portofolio UX |
| Freelance lokal | – | proyek Rp150 rb–2 jt+; asumsi model: rata-rata 2–8 jt, koefisien variasi ±50%, peluang bulan tanpa klien 20% | – | – | – | Portofolio, jaringan |
| Freelance luar negeri | – | US$15–35/jam × jam terisi; asumsi model: 40–100 jam/bulan, volatilitas tinggi, potongan fee platform | – | – | asumsi: klien hilang 25%/th | Bahasa Inggris, profil Upwork, portofolio |

---

## 4. PENDIDIKAN (GURU)

### 4.1 Biaya kuliah dan PPG

| Item | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| UKT S1 kependidikan PTN (UPI, UNJ, UNY) | tidak ditemukan | – | – | – |
| PTS kependidikan | tidak ditemukan | – | – | – |
| PPG Calon Guru (dulu PPG Prajabatan): durasi | 2 semester (1 tahun) di LPTK | 2025 | resmi | https://www.detik.com/bali/berita/d-8166892/berapa-biaya-ppg-calon-guru-2025 |
| PPG Calon Guru: biaya | Rp8,5 jt/semester (Rp17 jt total), **ditanggung pemerintah** bagi peserta yang lolos seleksi; peserta hanya membayar pendaftaran Rp200 rb. Biaya hidup tidak ditanggung | 2025 | resmi (Pengumuman Ditjen GTKPG 0984/B/GT.00.08/2025) | sama |
| PPG: seleksi | administrasi → tes substantif → wawancara (berurutan, gugur di tahap mana pun berarti berhenti). Lulusan S1 non-kependidikan ikut matrikulasi. Tingkat kelulusan seleksi tidak ditemukan | 2025 | resmi | sama |
| PPG wajib untuk sertifikasi? | Ya. Tunjangan profesi (Rp2 jt untuk non-ASN) hanya diberikan kepada guru bersertifikat PPG. Lulusan PPG juga punya prioritas di seleksi PPPK guru (urutan: eks THK-II → non-ASN → lulusan PPG → guru swasta) | 2025 | resmi (dikutip media) | https://www.kompas.com/edu/read/2024/11/30/154948971/berapa-gaji-dan-tunjangan-guru-pns-pppk-dan-honorer-2025 ; https://www.antaranews.com/berita/4388238/simak-ini-alur-tahapan-seleksi-pppk-2024 |

### 4.2 Masa tunggu dan kesesuaian bidang

| Indikator | Angka | Tanda | Sumber |
|---|---|---|---|
| Masa tunggu UNY (kampus kependidikan) | ±9,1 bulan | resmi kampus (tracer 2024) | https://dka.uny.ac.id/sites/dka.uny.ac.id/files/Laporan%20Tracer%20Study%202024.pdf |
| UNJ | "daya serap alumni masih rendah"; baru 75% alumni mengisi tracer study. Angka masa tunggu tidak ditemukan | resmi kampus | https://ppid.unj.ac.id/wp-content/uploads/2024/10/677557_Laporan-Capaian-Kinerja-UNJ-Triwulan-II-Tahun-2024.pdf |
| UPI | tidak ditemukan | – | – |
| % lulusan kependidikan yang jadi guru | tidak ditemukan | – | – |
| Jumlah guru honorer | 56% dari 3,7 juta guru adalah honorer (IDEAS 2024); 466.397 honorer di sekolah negeri (Nov 2025) | estimasi / resmi | https://ekonomi.republika.co.id/berita/sni7sy370/segini-ratarata-gaji-guru-honorer-di-indonesia ; https://katadata.co.id/analisisdata/6a2f4c96cb92d/nasib-guru-honorer-di-tengah-tipisnya-anggaran-daerah |

### 4.3 Gaji per status

| Status | Gaji per bulan | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| Honorer (dibiayai BOS), rata-rata nasional | SD Rp1,2 jt; SMP Rp1,9 jt; SMA Rp2,7 jt; SMK Rp3,3 jt; MI Rp780 rb; MTs Rp785 rb; MA Rp984 rb | 2024 | estimasi (kajian IDEAS) | https://ekonomi.republika.co.id/berita/sni7sy370/segini-ratarata-gaji-guru-honorer-di-indonesia |
| Honorer, sebaran | 74,3% di bawah Rp2 jt; 20,5% di bawah Rp500 rb; 220 kab/kota menggaji honorer di bawah Rp1 jt | 2024 | estimasi (survei IDEAS–Dompet Dhuafa) | https://www.inews.id/news/nasional/miris-survei-ideas-ungkap-74-persen-guru-honorer-dibayar-di-bawah-rp2-juta-per-bulan/1 ; https://ekonomi.republika.co.id/berita/sni7jf370/ideas-guru-honorer-di-220-kabupatenkota-masih-bergaji-di-bawah-rp-1-juta |
| Honorer di sekolah swasta Jakarta | Rp300–400 rb (sebagian); kisaran Rp300 rb–2 jt | 2025 | estimasi (temuan JPPI) | https://www.jawapos.com/pendidikan/2512300391/gaji-guru-honorer-jakarta-cuma-rp-300-ribu-jppi-kalah-sama-sopir-mbg-capai-rp-3-juta |
| Tunjangan profesi guru non-ASN (bersertifikat PPG) | Rp2 jt/bulan, di luar gaji | 2025 | resmi (pengumuman Presiden/Mendikdasmen) | https://www.kompas.com/edu/read/2024/11/30/154948971/berapa-gaji-dan-tunjangan-guru-pns-pppk-dan-honorer-2025 |
| PPPK paruh waktu | contoh Rp139 rb (Dompu); Rp1,07 jt (Purworejo, padahal UMK Rp2,40 jt) | 2026 | estimasi (PGRI di RDP DPR) | https://kabar24.bisnis.com/read/20260202/15/1949293/miris-guru-pppk-paruh-waktu-ada-yang-bergaji-rp139000 |
| PPPK penuh waktu, gol. IX (S1) | gapok mulai Rp3.203.600 (MK 0); tertinggi gol. IX ±Rp5,26 jt (batas atas tidak diverifikasi) + tunjangan melekat | 2025 | resmi (Perpres 11/2024) | https://nasional.kontan.co.id/news/15-juta-guru-asn-daerah-peroleh-tpg-1x-gaji-pokok-berapa-gaji-guru-pppk-2025-1 |
| PNS guru IIIa | gapok Rp2.785.700–4.575.200 (PP 5/2024) + tunjangan keluarga/jabatan + TPP daerah (bervariasi) | 2025 | resmi | https://www.kompas.com/edu/read/2024/11/30/154948971/berapa-gaji-dan-tunjangan-guru-pns-pppk-dan-honorer-2025 |
| PNS guru IIId (contoh karier menengah) | gapok Rp3.154.400–5.180.700 | 2025 | resmi | sama |
| TPG guru ASN (PNS dan PPPK) bersertifikat | 1× gaji pokok per bulan, cair per triwulan; 2025: Rp66,92 T untuk 1.522.727 guru ASN daerah | 2025 | resmi (Kemenkeu) | https://nasional.kontan.co.id/news/15-juta-guru-asn-daerah-peroleh-tpg-1x-gaji-pokok-berapa-gaji-guru-pppk-2025-1 |
| Contoh total PPPK gol. IX + TPG | ±Rp6,4 jt (3,2 jt × 2), belum termasuk tunjangan lain | 2025 | estimasi (hitungan) | turunan |
| Guru tetap yayasan (swasta), rata-rata nasional | tidak ditemukan | – | – | – |
| Swasta premium / internasional | tidak ditemukan (ada daftar sekolah swasta yang menggaji di atas UMR, tanpa angka yang terverifikasi) | – | – | https://www.gebrak.id/?p=3269 |
| Jakarta: skema KKI (Kontrak Kerja Individu) DKI | disebut meningkatkan penghasilan honorer; angka tidak ditemukan | 2024 | estimasi | https://ekonomi.republika.co.id/berita/sni7sy370/segini-ratarata-gaji-guru-honorer-di-indonesia |

### 4.4 Peluang lolos ASN guru

| Indikator | Angka | Tahun | Tanda | Sumber |
|---|---|---|---|---|
| PPPK 2024 (semua jabatan) | 1.006.153 formasi; 1.357.205 pelamar memenuhi syarat; 676.482 lulus tahap 1 (±50% dari yang memenuhi syarat). 680.723 tidak lulus dialihkan ke PPPK paruh waktu | 2024–2025 | resmi (Kepala BKN, dikutip media) | https://m.jpnn.com/news/kepala-bkn-ungkap-data-terbaru-seleksi-cpns-dan-pppk-2024 |
| Pendaftar PPPK guru (snapshot Okt 2024) | 233.669 mendaftar; 68.525 submit; 19.579 memenuhi syarat (data sementara) | 2024 | resmi (BKN, dikutip media) | https://www.detik.com/edu/detikpedia/d-7588783/update-jumlah-pendaftar-pppk-2024-pelamar-pppk-guru-sudah-berapa-orang |
| Rasio kelulusan khusus PPPK guru | tidak ditemukan | – | – | – |
| CPNS guru | Kemenag membuka CPNS guru "tahun depan" (2027). Rasio tidak ditemukan; proksi CPNS umum 2024: ±15,8 pelamar per formasi | 2024–2026 | resmi / estimasi | https://finance.detik.com/cpns/d-7529635/pelamar-cpns-2024-capai-3-2-juta-ini-instansi-yang-ramai-dan-sepi-peminat |
| Honorer yang belum masuk skema PPPK | 237.000 (Kemendikdasmen) s.d. 700.000 (IDEAS/PGRI) | 2026 | estimasi | https://kabar24.bisnis.com/read/20260202/15/1949293/miris-guru-pppk-paruh-waktu-ada-yang-bergaji-rp139000 |

### 4.5 Jalur karier

| Jalur | Level | Waktu | Tanda | Sumber |
|---|---|---|---|---|
| Honorer → ASN | Honorer → (PPG) → PPPK paruh waktu/penuh waktu → (CPNS) | Tergantung formasi. Lulusan PPG menempati prioritas ke-3 | resmi | Antara (lihat 4.1) |
| PNS guru (jabatan fungsional) | Guru Ahli Pertama (IIIa–IIIb) → Ahli Muda (IIIc–IIId) → Ahli Madya (IVa–IVc) → Ahli Utama (IVd–IVe); bisa jadi kepala sekolah/pengawas | Durasi per jenjang tidak ditemukan dari sumber 2024–2026 | resmi (struktur) / tidak ditemukan (durasi) | – |
| Swasta | Guru honorer yayasan → Guru Tetap Yayasan → wakasek/kepsek | tidak ditemukan | – | – |

### 4.6 Risiko

| Risiko | Temuan | Tanda | Sumber |
|---|---|---|---|
| Penghasilan sangat rendah sebagai honorer | 74,3% honorer di bawah Rp2 jt | estimasi | IDEAS 2024 |
| PPPK paruh waktu tidak layak | bisa di bawah UMK, bahkan Rp139 rb | estimasi | PGRI 2026 |
| PHK / kontrak PPPK tidak diperpanjang | tidak ditemukan | – | – |
| AI | tidak ditemukan data khusus guru | – | – |
| Oversupply | Masa tunggu lulusan kependidikan (UNY ±9,1 bulan) lebih lama dari rata-rata UGM (3 bulan) | resmi kampus | lihat 4.2 |

### 4.7 Usaha sampingan

| Jenis | Pendapatan | Tanda | Sumber |
|---|---|---|---|
| Les privat / bimbel | tidak ditemukan | – | – |

### 4.8 Kondisi 2025–2026

| Temuan | Tahun | Tanda | Sumber |
|---|---|---|---|
| Mulai Maret 2025, TPG ditransfer langsung dari kas negara ke rekening guru | 2025 | resmi | https://nasional.kontan.co.id/news/15-juta-guru-asn-daerah-peroleh-tpg-1x-gaji-pokok-berapa-gaji-guru-pppk-2025-1 |
| Penataan non-ASN: honorer yang tidak lulus PPPK dialihkan ke PPPK paruh waktu | 2025 | resmi | JPNN (lihat 4.4) |
| Anggaran pendidikan 2026 Rp757,8 T | 2026 | resmi (dikutip media) | https://kabar24.bisnis.com/read/20260202/15/1949293/miris-guru-pppk-paruh-waktu-ada-yang-bergaji-rp139000 |
| JPPI mendesak upah minimum guru swasta setara UMK | 2025–2026 | estimasi | https://mojok.co/uncategorized/hari-guru-nasional-2026-jppi-desak-gaji-layak-guru-swasta/ |

### 4.9 Usulan parameter simulasi: GURU

> Peluang lolos PPPK/CPNS dan promosi adalah **asumsi model** yang dikalibrasi kasar. Kelulusan tahap 1 PPPK 2024 sekitar 50% dari pelamar yang memenuhi syarat, tetapi pelamar itu didominasi honorer dengan prioritas. Untuk lulusan baru tanpa masa honorer, peluangnya diasumsikan lebih kecil.

| Jalur | Level | Gaji bulanan | Lama min. | Peluang naik/pindah per th | PHK/th | Syarat masuk |
|---|---|---|---|---|---|---|
| Honorer sekolah negeri/madrasah | Honorer | 0,5–3,3 jt (SD ~1,2; SMA ~2,7; madrasah <1) | – | lolos PPPK: asumsi 15%/th (30% bila sudah lulus PPG) | 5% (asumsi) | S1 kependidikan |
| Honorer bersertifikat | Honorer + PPG | gaji honorer + TPG Rp2 jt | – | sama | 5% | Lulus PPG (1 th, biaya ditanggung negara, seleksi 3 tahap) |
| PPPK paruh waktu | PPPK PW | 0,14–2,4 jt (sangat bervariasi per daerah) | 1 th | ke PPPK penuh: asumsi 20%/th | 3% | Ikut seleksi PPPK, tidak lulus formasi penuh |
| PPPK penuh waktu | Gol. IX | 3,2–5,3 jt + TPG 1× gapok bila bersertifikat | 4 th | kenaikan gaji berkala (pasti) | 2% (asumsi, kontrak tidak diperpanjang) | Lulus PPPK |
| PNS | Guru Ahli Pertama (IIIa) | 2,8–4,6 jt + TPG 1× gapok + TPP daerah | 4 th | 90% naik pangkat | 0,1% | Lulus CPNS (±15,8 pelamar per formasi, umum) |
| PNS | Ahli Muda (IIIc–IIId) | 3,0–5,2 jt + TPG | 4 th | 70% | 0,1% | PAK/angka kredit |
| Swasta yayasan | Guru Tetap Yayasan | tidak ditemukan (asumsi model 2–5 jt; swasta premium lebih tinggi) | – | 10% | 5% | S1 + seleksi yayasan |

---

## 5. Daftar data yang TIDAK ditemukan (ringkas)

- **Hukum:** biaya UPA PERADI; tingkat kelulusan UPA 2024–2025; UKT golongan Hukum UI; biaya PTS Hukum; masa tunggu dan kesesuaian bidang khusus Hukum; penghasilan notaris; biaya M.Kn UI; durasi pendidikan calon hakim dan PPPJ jaksa; tunjangan hakim IIIa per golongan (PP 42/2025); pendapatan advokat mandiri; jam kerja law firm.
- **Manajemen:** UKT Manajemen PTN; biaya Prasetiya Mulya dan Trisakti; gaji startup; gaji di UMKM; data salary guide sales/marketing 2025 dari Michael Page atau Robert Walters (halaman diblokir anti-bot); waktu naik per level; modal usaha umum; pendapatan bersih UMKM; survival rate UMKM resmi terbaru (yang ada hanya opini 2015).
- **DKV:** UKT/biaya DKV per kampus; masa tunggu DKV; gaji Art Director dan Creative Director; agency vs in-house terpisah; Fiverr dan Dribbble; data Indonesia tentang ketidakstabilan penghasilan freelance; angka penurunan lowongan akibat AI. Halaman gaji Jobstreet tidak bisa diambil (403 / konten JS kosong).
- **Guru:** UKT kependidikan UPI/UNJ; tracer UPI dan UNJ; tingkat kelulusan seleksi PPG; rasio kelulusan khusus PPPK guru dan CPNS guru; gaji guru tetap yayasan dan swasta premium; durasi kenaikan jenjang jabatan fungsional dari sumber 2024–2026; pendapatan les privat.
- **Umum:** kutipan Reddit (r/indonesia, r/finansial) tidak bisa diakses (HTTP 403). Anekdot diambil dari liputan Mojok.
