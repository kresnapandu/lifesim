# Riset Makroekonomi Indonesia untuk Simulasi Kehidupan (umur 18–40)

Disusun: 16 Desember 2026. Data terbaru yang ditemukan: sampai pertengahan Desember 2026.

## Legenda label

| Label | Arti |
|---|---|
| **[RESMI]** | Angka dari sumber primer (BPS, BI, OJK, Kemnaker, Pemprov, BPJS, DJP) atau lembaga internasional resmi (Bank Dunia/WDI). |
| **[MEDIA]** | Angka resmi yang dikutip media, karena halaman primernya tidak terbaca (situs BPS/BI berbasis JavaScript), atau angka dari media/riset swasta. |
| **[HITUNG]** | Saya hitung sendiri dari data pasar (Yahoo Finance, harga penutupan bulanan). Ini bukan angka resmi. |
| **[ESTIMASI]** | Perkiraan atau penilaian saya sendiri, dipakai untuk mengisi celah. |
| **[TIDAK KETEMU]** | Data tidak berhasil ditemukan atau diverifikasi. |

Catatan umum:
- Situs BPS dan BI dirender dengan JavaScript, jadi tabel statistiknya tidak bisa dibaca crawler. Karena itu, deret tahunan diambil dari **API Bank Dunia (WDI)**, yang bersumber dari BPS/BI, dan dari rilis pers yang dikutip media.
- Ada perbedaan definisi inflasi. **Inflasi WDI = rata-rata tahunan.** **Inflasi BPS = Desember ke Desember (yoy).** Keduanya tidak selalu sama.

---

## 1. Inflasi IHK

### 1a. Inflasi tahunan (rata-rata tahunan, WDI/Bank Dunia) [RESMI]
Sumber: API Bank Dunia FP.CPI.TOTL.ZG — https://api.worldbank.org/v2/country/IDN/indicator/FP.CPI.TOTL.ZG?format=json (salinan: https://fred.stlouisfed.org/data/FPCPITOTLZGIDN)

| Tahun | Inflasi (%) | Tahun | Inflasi (%) | Tahun | Inflasi (%) |
|---|---|---|---|---|---|
| 1997 | 6,23 | 2007 | 6,41 | 2017 | 3,81 |
| 1998 | 58,45 | 2008 | 10,23 | 2018 | 3,20 |
| 1999 | 20,48 | 2009 | 4,39 | 2019 | 3,03 |
| 2005 | 10,45 | 2010 | 5,13 | 2020 | 1,92 |
| 2006 | 13,11 | 2011 | 5,36 | 2021 | 1,56 |
|  |  | 2012 | 4,28 | 2022 | 4,21 |
|  |  | 2013 | 6,41 | 2023 | 3,67 |
|  |  | 2014 | 6,39 | 2024 | 2,18 |
|  |  | 2015 | 6,36 | 2025 | 1,91 |
|  |  | 2016 | 3,53 |  |  |

Statistik [HITUNG]:
- 2005–2025: rata-rata 5,12%, sd 3,03%, min 1,56% (2021), maks 13,11% (2006).
- 2015–2025 (rezim *inflation targeting* matang): rata-rata 3,22%, sd 1,37%.

### 1b. Inflasi Desember yoy (BPS)

| Periode | Inflasi yoy | Label | Sumber |
|---|---|---|---|
| Des 2023 | 2,61% | RESMI | https://www.bps.go.id/en/pressrelease/2025/01/02/2397/pasa-desember-2024-inflasi-year-on-year%E2%80%94y-o-y%E2%80%94adalah-sebesar-1-57-persen-.html |
| Des 2024 | 1,57% (terendah sejak 1958 menurut Databoks) | RESMI | URL yang sama; https://databoks.katadata.co.id/en/economics-macro/statistics/67766a6e46ed6/indonesias-inflation-at-157-at-the-end-of-2024-lowest-since-1958 |
| Des 2025 | 2,92% (IHK 109,92; inti 2,38%) | RESMI | https://www.bps.go.id/id/pressrelease/2026/01/05/2527/inflasi-year-on-year--y-on-y--pada-desember-2025-sebesar-2-92-persen.html |
| Okt 2026 | 3,23% | MEDIA | https://www.fortuneidn.com/news/inflasi-november-2026-sebesar-3-01-persen-00-6cmtl-bcrdf9 |
| **Nov 2026** | **3,01% yoy**, −0,04% mtm, ytd 2,36%; DKI Jakarta 2,26% | MEDIA (rilis BPS 1 Des 2026) | https://ekonomi.bisnis.com/read/20261201/9/2025817/bps-inflasi-tahunan-ri-301-november-2026 ; https://katadata.co.id/finansial/makro/6b0e571947a22/inflasi-tahunan-november-2026-naik-jadi-3-01-harga-pangan-jadi-pemicunya |
| Sasaran BI 2026–2027 | 2,5% ± 1% | MEDIA | https://www.kabarbursa.com/makro/inflasi-november-melandai-301-persen-pmi-manufaktur-menguat |

Inflasi Desember yoy BPS tahun per tahun untuk 2005–2022: **[TIDAK KETEMU]** dalam bentuk tabel yang bisa dibaca. Gunakan deret WDI di 1a.

---

## 2. Suku bunga: BI-Rate, deposito, SBN ritel

### 2a. BI-Rate akhir tahun

| Akhir tahun | BI-Rate / BI7DRR | Label | Sumber |
|---|---|---|---|
| 2005 | 12,75% (sejak 6 Des 2005) | MEDIA | https://finansial.bisnis.com/read/20150114/11/390588/apa-pengertian-fungsi-sejarah-bi-rate-simak-selengkapnya |
| 2006–2007 | — | TIDAK KETEMU | — |
| 2008 | 9,25% (dipangkas 4 Des 2008; puncak 9,50% Okt 2008) | MEDIA | URL Bisnis di atas |
| 2009–2012 | — (titik terendah BI Rate lama 5,75%, Feb 2012) | TIDAK KETEMU / MEDIA | URL Bisnis di atas |
| 2013 | 7,50% | MEDIA | URL Bisnis di atas |
| 2014 | 7,75% (naik 18 Nov 2014) | MEDIA | URL Bisnis di atas |
| 2015 | 7,50% | MEDIA | https://setkab.go.id/yakin-inflasi-terkendali-bi-rate-turun-jadi-750/ |
| 2016 | 4,75% (BI7DRR, berlaku sejak 19 Agt 2016) | MEDIA | https://databoks.katadata.co.id/en/monetary/statistics/3f6c0c7442973e3/in-2016-the-central-bank-cut-the-bi-rate-four-times |
| 2017 | 4,25% | MEDIA | https://pusatdata.kontan.co.id/makroekonomi/bi_rate |
| 2018 | 6,00% | MEDIA | idem |
| 2019 | 5,00% | MEDIA | idem |
| 2020 | 3,75% | MEDIA | idem |
| 2021 | 3,50% | MEDIA | idem |
| 2022 | 5,50% | MEDIA | idem |
| 2023 | 6,00% | MEDIA | idem |
| 2024 | 6,00% (sempat 6,25% Apr–Agt 2024) | MEDIA | idem |
| 2025 | 4,75% | MEDIA | idem |
| **2026 (per 18 Nov)** | **6,00%** | RESMI | https://www.bi.go.id/id/iru/highlight-news/Pages/BI-Rate-Naik-25-bps-menjadi-6%2C00-persen-Memperkuat-Stabilitas%2C-Mendorong-Pertumbuhan-Ekonomi.aspx |

Jalur 2026 [MEDIA, Kontan Pusat Data]: 4,75% (Jan–Apr) → 5,25% (20 Mei, +50 bps untuk menahan rupiah yang tembus 17.700/USD) → 5,50% (9 Jun) → 5,75% (18 Jun–Okt) → 6,00% (18 Nov). RDG 15–16 Des 2026: hasilnya **belum terbit** saat riset ini ditulis, dan pasar memperkirakan kenaikan 25–50 bps (https://ekonomi.bisnis.com/read/20261213/9/2029145/bi-rate-diperkirakan-kembali-naik-pada-rdg-desember-2026). Alasan kenaikan Mei: https://katadata.co.id/finansial/makro/6a0d629396234/bi-naikkan-suku-bunga-50-bps-jadi-5-25-di-tengah-jebloknya-rupiah

### 2b. Suku bunga deposito rata-rata (WDI, rata-rata tahunan) [RESMI]
Sumber: https://api.worldbank.org/v2/country/IDN/indicator/FR.INR.DPST?format=json (data asli IMF IFS/BI; tenor campuran, bukan khusus 12 bulan)

| Tahun | % | Tahun | % | Tahun | % |
|---|---|---|---|---|---|
| 1998 | 39,07 | 2012 | 5,95 | 2019 | 6,69 |
| 2005 | 8,08 | 2013 | 6,26 | 2020 | 5,50 |
| 2006 | 11,41 | 2014 | 8,75 | 2021 | 3,67 |
| 2007 | 7,98 | 2015 | 8,34 | 2022 | 3,21 |
| 2008 | 8,49 | 2016 | 7,17 | 2023 | 4,63 |
| 2009 | 9,28 | 2017 | 6,52 | 2024 | 5,43 |
| 2010–2011 | 7,02 / 6,93 | 2018 | 6,13 | 2025 | 5,41 |

[HITUNG] 2005–2025: rata-rata 6,80%, sd 1,92%. **Bunga riil deposito (deposito − inflasi WDI) rata-rata +1,68%, sd 2,02%**, minimum −2,37%.

Data deposito 2026:
| Item | Angka | Label | Sumber |
|---|---|---|---|
| Rata-rata deposito 12 bulan, Jan 2026 | 4,52% (1 bln 4,20%; 3 bln 4,66%; 6 bln 4,62%) | MEDIA (data BI) | https://finansial.bisnis.com/read/20260223/90/1954918/bunga-kredit-dan-simpanan-bank-susut-per-januari-2026-bi-ungkap-datanya |
| Bunga simpanan rata-rata per KBMI, Agt 2026 | KBMI 1–3: 4,13–4,43%; KBMI 4 (bank besar): 3,20% | MEDIA (data LPS) | https://finansial.bisnis.com/read/20260625/90/1983144/likuiditas-belum-merata-bank-menengah-masih-berebut-dana-deposito |
| Deposito 12 bln bank besar, Okt 2026 | Mandiri 2,5%, BCA 3,00% | MEDIA | https://finansial.bisnis.com/read/20261009/90/2010894/bunga-deposito-bank-tertinggi-oktober-2026-ada-yang-sentuh-3 |
| Bunga penjaminan LPS bank umum (mulai 1 Jul 2026) | 3,75% | MEDIA, belum diverifikasi di lps.go.id | https://www.industry.co.id/read/152894/bunga-deposito-juli-2026-perbandingan-bri-bni-mandiri-bca-mana-paling-untung |

### 2c. SBN ritel terbaru

| Seri | Kupon | Label | Sumber |
|---|---|---|---|
| ORI029 (awal 2026) | T3 5,45%; T6 5,80% (tetap) | MEDIA | https://www.ocbc.id/id/article/2026/01/26/ori029-2026-jadwal-cara-beli-dan-besaran-kupon-untuk-investor-pemula |
| SBR015 (Sep–Okt 2026) | T2 6,75%; T4 6,85% (mengambang dengan *floor*, BI-Rate + spread 100/110 bps); "tertinggi sejak 2020" | MEDIA | https://www.bareksa.com/berita/sbn/2026-09-25/kupon-sbn-sbr015-resmi-675-685-tertinggi-sejak-2020 ; https://market.bisnis.com/read/20260929/92/2008064/sbr015-resmi-meluncur-simak-perbedaan-imbal-hasil-ori-sr-sbr-dan-st |

---

## 3. Upah minimum

### 3a. UMP/UMK 2026 (berlaku 1 Jan 2026) dan 2027

| Wilayah | 2025 | **2026** | Naik | 2027 (sudah ditetapkan) | Label | Sumber |
|---|---|---|---|---|---|---|
| DKI Jakarta (UMP) | Rp5.396.761 | **Rp5.729.876** | +6,17% | **Rp6.136.941** (+7,1%, Kepgub 1270/2026) | RESMI via MEDIA | https://www.jawapos.com/jabodetabek/2512300138/buruh-demo-minta-ump-naik-pramono-ump-dki-paling-tinggi-se-indonesia ; https://katadata.co.id/berita/industri/6affd7c065718/upah-minimum-provinsi-dki-jakarta-2027-naik-7-1-jadi-rp-6-13-juta |
| Kota Bekasi (UMK) | Rp5.690.752 | **Rp5.999.443** | +5,4% | rekomendasi Rp6.480.058 | MEDIA | https://www.metrotvnews.com/read/N0BC1X9m-besaran-umk-bekasi-2026-kota-dan-kabupaten-nyaris-rp6-juta ; https://afu.id/ekonomi/kenaikan-umk-2027-yang-sudah-ditetapkan-bekasi-tertinggi-rp648-juta-ini-daftar-lengkapnya |
| Kota Bandung (UMK) | Rp4.482.914 | **Rp4.737.678** | +5,68% | Rp5.075.356 (+7,13%) | RESMI | https://jabarprov.go.id/en/berita/umk-kota-bandung-2026-ditetapkan-rp4-737-678-22616 ; https://www.metrotvnews.com/read/KRXCzeD3-umk-2027-jawa-barat-ditetapkan-kota-bekasi-paling-tinggi |
| Kota Surabaya (UMK) | Rp5.032.635 | **Rp5.288.796** | +5,09% | — | MEDIA | https://www.detik.com/jatim/bisnis/d-8277107/resmi-ini-besaran-umk-2026-se-jawa-timur |
| Kota Yogyakarta (UMK) | Rp2.655.042 (dihitung dari selisih) | **Rp2.827.593** | +6,5% | ±Rp3.015.487 | MEDIA | https://www.detik.com/jogja/bisnis/d-8275395/daftar-umk-se-diy-2026 ; https://databoks.katadata.co.id/datapublish/2026/11/25/umk-diy-2027-kota-yogyakarta-kantongi-nilai-tertinggi |
| Kab. Gunungkidul (pembanding kabupaten kecil) | Rp2.330.263 (dihitung dari selisih) | **Rp2.468.378** | +5,93% | ±Rp2.726.000 | MEDIA | URL detik Jogja di atas |
| UMP Jawa Barat | — | Rp2,31 juta | — | +29,44% (2027) | MEDIA | https://ekonomi.bisnis.com/read/20251224/12/1939485/tok-kdm-naikkan-ump-jabar-2026-jadi-rp231-juta |

### 3b. Rata-rata kenaikan UMP nasional

| Tahun | Kenaikan rata-rata | Label | Sumber |
|---|---|---|---|
| 2021 | ~0,57% | MEDIA | https://ekonomi.bisnis.com/read/20251216/9/1937216/upah-minimum-pernah-naik-7-ini-data-kenaikan-rata-rata-ump-sejak-pandemi-covid-19 |
| 2022 | ~1,1–1,4% | MEDIA | idem |
| 2023 | ~7,3–7,5% (rata-rata ~Rp2,92 juta) | MEDIA | idem; https://katadata.co.id/berita/industri/674d30d85cdc3/prabowo-naikkan-upah-minimum-6-5-bagaimana-tren-ump-dalam-10-tahun-terakhir |
| 2024 | ~3,6% | MEDIA | Katadata di atas |
| 2025 | 6,5% (rata-rata Rp3.315.761) | RESMI via MEDIA | idem |
| 2026 | 5,6–5,9% (rata-rata Rp3.503.220); rumus PP 49/2025 = inflasi + PE × α (α 0,5–0,9) | MEDIA | https://investortrust.id/macro/89730/sulawesi-tengah-jadi-provinsi-alami-kenaikan-ump-tertinggi-rerata-kenaikan-ump-5-6 |
| 2027 | Rata-rata nasional [TIDAK KETEMU]. DKI +7,1%, Banten +8,77%, Jabar +29,44%, Bali +42,15% | MEDIA | https://ekonomi.bisnis.com/read/20261124/12/2023969/daftar-ump-2027-di-indonesia-33-provinsi-sudah-umumkan |

[ESTIMASI] Rata-rata kenaikan UMP 2021–2026 sekitar **4,4%/tahun**, atau **~5,9%** jika 2021–2022 (masa pandemi) dikeluarkan.

Rata-rata upah buruh nasional: Rp3,39 juta/bulan (Sakernas, rilis BPS 5 Agt 2026) [MEDIA] https://www.bps.go.id/id/pressrelease/2026/08/05/2606/tingkat-pengangguran-terbuka--tpt--sebesar-4-65-persen---rata-rata-upah-buruh-sebesar-3-39-juta-rupiah-.html

---

## 4. Biaya hidup

### 4a. BPS Survei Biaya Hidup (SBH) 2022 (konsumsi rata-rata rumah tangga per bulan, rumah tangga 2–6 orang) [RESMI via MEDIA]
Sumber: https://ekonomi.bisnis.com/read/20231212/9/1723190/survei-bps-biaya-hidup-di-jakarta-paling-mahal-tembus-rp1488-juta ; https://www.cnnindonesia.com/ekonomi/20231212183921-532-1036348/survei-bps-biaya-hidup-di-jakarta-rp148-juta-tertinggi-di-ri

| Kota | SBH 2018 | SBH 2022 |
|---|---|---|
| DKI Jakarta | ~Rp13,45 juta | **Rp14.884.110** |
| Kota Bekasi | ~Rp13,67 juta | **Rp14.335.418** |
| Kota Surabaya | ~Rp11,96 juta | **Rp13.357.751** |
| Kota Depok | — | Rp12.353.767 |
| Makassar | — | Rp11.504.942 |
| Tangerang | — | Rp10.964.940 |
| Bandung, Yogyakarta | — | [TIDAK KETEMU] angka pastinya; Yogyakarta disebut "tertinggi kedua" pada rilis 2025 yang viral (https://www.detik.com/jogja/bisnis/d-8260703/viral-biaya-hidup-jogja-tertinggi-kedua-di-indonesia-bps-diy-buka-suara) |

Catatan: SBH mengukur **rata-rata konsumsi rumah tangga**, yang dipengaruhi rumah tangga kaya. Angka ini bukan "biaya minimum".

Data pembanding lain:
| Item | Angka | Label | Sumber |
|---|---|---|---|
| "Biaya hidup Jakarta" versi rilis BPS Des 2025 | Rp5.898.511/bulan (cakupan per kapita atau per RT tidak jelas) | MEDIA | https://www.metrotvnews.com/read/NgxCax8n-bps-biaya-hidup-di-jakarta-tertinggi-capai-rp58-juta-per-bulan |
| Pengeluaran per kapita DKI 2025 (Susenas) | Rp2.962.412/bulan | MEDIA (data BPS) | https://databoks.katadata.co.id/demografi/statistik/e5b26141744c322/pengeluaran-per-kapita-dki-jakarta |
| Garis kemiskinan nasional Mar 2026 | Rp669.235/kapita/bulan; Rp3.091.866/RT miskin (4,62 ART); kota Rp692.906/kapita | RESMI | https://www.bps.go.id/id/pressrelease/2026/08/05/2594/in-march-2026--the-percentage-of-the-poor-population-decreased-to-8-07--percent-.html |
| Tingkat kemiskinan Mar 2026 | 8,07% | RESMI | idem |
| Garis kemiskinan DKI Mar 2026 | Rp852,77 ribu/kapita | MEDIA | https://databoks.katadata.co.id/demografi/statistik/df1ae7344439593/garis-kemiskinan-dki-jakarta |
| Lajang Jakarta, hidup sederhana | ±Rp5,25 juta/bulan (kos Rp1–3 juta, transport umum Rp0,3–0,7 juta) | MEDIA (Pegadaian) | https://pegadaian.co.id/artikel/inspirasi/biaya-hidup-di-jakarta |

### 4b. Perkiraan biaya hidup untuk simulasi (harga 2026) [ESTIMASI]
Disusun dari angka-angka di atas. SBH 2022 disesuaikan inflasi kumulatif 2023–2026 (sekitar +10%).

| Profil | Jakarta | Kota menengah (Bandung/Surabaya pinggir/Yogya) | Dasar |
|---|---|---|---|
| Lajang hemat (kos, transport umum) | Rp4,5–5,5 juta | Rp2,8–3,5 juta | Pegadaian ±5,25 jt; garis kemiskinan kota ×4–5 |
| Lajang "nyaman" (kos AC/apartemen kecil, ojol) | Rp7–10 juta | Rp4–6 juta | Media merujuk "butuh gaji Rp10–12 jt" |
| Keluarga 2 anak, sederhana (kontrak/KPR kecil, sekolah negeri) | Rp10–13 juta | Rp6–8 juta | Di bawah rata-rata SBH; ≈3–4× garis kemiskinan RT |
| Keluarga 2 anak, kelas menengah (sekolah swasta, mobil) | Rp16–22 juta | Rp10–14 juta | SBH 2022 Jakarta Rp14,9 jt × ~1,1 inflasi, plus sekolah swasta |

---

## 5. Imbal hasil investasi historis

Metode [HITUNG]: harga penutupan bulanan dari Yahoo Finance. Imbal hasil tahunan dihitung dari penutupan Desember ke Desember. Emas IDR = emas futures COMEX (GC=F, USD/oz) × kurs IDR=X. Ini **bukan harga Antam**, yang mengandung premi. IHSG = **indeks harga saja (belum termasuk dividen)**. Data 2026 = YTD sampai ±15 Des 2026.
Sumber data: https://finance.yahoo.com/quote/%5EJKSE/history ; https://finance.yahoo.com/quote/GC%3DF/history ; https://finance.yahoo.com/quote/IDR%3DX/history ; https://finance.yahoo.com/quote/BTC-USD/history

### 5a. Tabel imbal hasil tahunan [HITUNG]

| Tahun | IHSG akhir thn | IHSG % | Emas USD % | USD/IDR akhir | Rupiah vs USD (+ = melemah) | Emas IDR % | BTC USD % | BTC IDR % |
|---|---|---|---|---|---|---|---|---|
| 2004 | 1.000 | — | — | 9.359 | — | — | — | — |
| 2005 | 1.163 | +16,2 | +18,2 | 9.804 | +4,8 | +23,8 | | |
| 2006 | 1.806 | +55,3 | +22,8 | 8.981 | −8,4 | +12,5 | | |
| 2007 | 2.746 | +52,1 | +31,4 | 9.460 | +5,3 | +38,5 | | |
| 2008 | 1.355 | **−50,6** | +5,8 | 11.160 | +18,0 | +24,9 | | |
| 2009 | 2.534 | +87,0 | +23,9 | 9.427 | −15,5 | +4,7 | | |
| 2010 | 3.704 | +46,1 | +29,8 | 8.886 | −5,7 | +22,3 | | |
| 2011 | 3.822 | +3,2 | +10,2 | 8.855 | −0,4 | +9,8 | | |
| 2012 | 4.317 | +12,9 | +7,0 | 9.612 | +8,6 | +16,1 | | |
| 2013 | 4.274 | −1,0 | −25,3 | 12.217 | +27,1 | −5,1 | | |
| 2014 | 5.227 | +22,3 | −5,3 | 12.420 | +1,7 | −3,8 | | |
| 2015 | 4.593 | −12,1 | −10,4 | 13.845 | +11,5 | −0,2 | +34,5 | +49,9 |
| 2016 | 5.297 | +15,3 | +8,5 | 13.518 | −2,4 | +5,9 | +123,8 | +118,5 |
| 2017 | 6.356 | +20,0 | +13,6 | 13.477 | −0,3 | +13,2 | +1.368,9 | +1.364,4 |
| 2018 | 6.194 | −2,5 | −2,1 | 14.553 | +8,0 | +5,7 | **−73,6** | −71,5 |
| 2019 | 6.300 | +1,7 | +14,7 | 13.919 | −4,4 | +9,7 | +92,2 | +83,8 |
| 2020 | 5.979 | −5,1 | +29,3 | 13.833 | −0,6 | +28,5 | +303,2 | +300,7 |
| 2021 | 6.581 | +10,1 | −3,5 | 14.285 | +3,3 | −0,4 | +59,7 | +64,9 |
| 2022 | 6.851 | +4,1 | −0,1 | 15.502 | +8,5 | +8,4 | **−64,3** | −61,2 |
| 2023 | 7.273 | +6,2 | +13,4 | 15.383 | −0,8 | +12,6 | +155,4 | +153,5 |
| 2024 | 7.080 | −2,7 | +28,2 | 16.086 | +4,6 | +34,1 | +121,1 | +131,1 |
| 2025 | 8.647 | +22,1 | +63,4 | 16.709 | +3,9 | +69,7 | −6,3 | −2,7 |
| **2026 YTD** | **5.171** | **−40,2** | −15,0 | **18.407** | **+10,2** | −6,4 | −47,8 | −42,5 |

### 5b. Ringkasan statistik [HITUNG]

| Instrumen | Periode | Rata-rata aritmetik | Std dev | Rata-rata geometrik (CAGR) | 3 tahun terburuk |
|---|---|---|---|---|---|
| IHSG (harga) | 2005–2025 | 14,3% | 28,4% | 10,8% | 2008 −50,6%; 2015 −12,1%; 2020 −5,1% |
| IHSG (harga) | 2010–2025 | 8,8% | 14,2% | 8,0% | — |
| IHSG (harga) | 2015–2025 | 5,2% | 10,8% | 4,7% | — |
| Emas IDR | 2005–2025 | 15,8% | 17,2% | 14,7% | 2013 −5,1%; 2014 −3,8%; 2021 −0,4% |
| Emas IDR | 2010–2025 | 14,2% | 18,4% | 13,0% | — |
| Emas USD | 2005–2025 | 13,0% | 18,8% | 11,5% | 2013 −25,3%; 2015 −10,4% |
| Pelemahan rupiah | 2005–2025 | +3,2%/thn | 9,1% | +2,8%/thn | menguat terbesar 2009 −15,5%; melemah terbesar 2013 +27,1% |
| Bitcoin IDR | 2015–2025 | 194% | 402% | 71% | 2018 −71,5%; 2022 −61,2%; 2025 −2,7% |
| Bitcoin USD | 2018–2025 | 73% | 125% | 25,6% | — |
| Deposito (WDI) | 2005–2025 | 6,8% | 1,9% | — | riil terburuk −2,4% |

Imbal hasil log [HITUNG]: IHSG μ=0,103, σ=0,264; emas IDR μ=0,137, σ=0,138; BTC IDR μ=0,537, σ=1,067.
Korelasi tahunan 2005–2025 [HITUNG]: IHSG–emas IDR **0,05**; IHSG–deposito 0,38; emas–deposito −0,10.

Drawdown IHSG (puncak ke lembah, bulanan) [HITUNG]:
| Episode | Puncak → lembah | Drawdown |
|---|---|---|
| GFC | Des 2007 (2.746) → Nov 2008 (1.242) | **−54,8%** |
| *Taper tantrum* | Mei 2013 → Agt 2013 | −17,2% |
| 2015 | Mar 2015 → Sep 2015 | −23,5% |
| COVID | Des 2019 → Mar 2020 (4.539) | −27,9% |
| **2026** | Des 2025 (8.647) → Okt 2026 (5.057) | **−41,5%** |

### 5c. Dividend yield IHSG
- Rata-rata historis dividend yield IHSG: **[TIDAK KETEMU]** dari sumber resmi (IDX/S&P).
- Proksi [MEDIA, non-resmi]: median dividend yield 35 emiten rutin pembagi dividen sebesar 2,9% (2009–2023); 2,6% (2009–13), 2,5% (2014–18), 3,5% (2019–23). Sumber: https://stockbit.com/post/16875857
- [ESTIMASI] Untuk simulasi, tambahkan **2,5–3%/tahun** ke imbal hasil harga IHSG agar menjadi *total return*.

### 5d. Reksa dana (indeks Infovesta)

| Item | Angka | Label | Sumber |
|---|---|---|---|
| Infovesta Money Market Fund Index 2024 | +4,63% (tertinggi antar-jenis reksa dana tahun itu) | MEDIA | https://market.bisnis.com/read/20250103/92/1828669/kinerja-reksa-dana-pasar-uang-kinclong-sepanjang-2024-intip-proyeksi-2025 |
| Infovesta 90 Money Market (benchmark) 2025 | +4,73% | MEDIA (factsheet) | https://kbvalbury.com/cfind/source/files/aperd/valbury-money-market/ffsrdvalburymoneymarketidesember2025-p1.pdf |
| Indeks reksa dana saham Infovesta 2025 | +20,84% | MEDIA | https://market.bisnis.com/read/20260120/7/1945680/performa-indeks-reksa-dana-saham-tancap-gas-ini-5-produk-paling-cuan |
| Deret Infovesta 2005–2025 (pasar uang, pendapatan tetap) | — | **TIDAK KETEMU** (data berbayar) | — |

### 5e. Properti residensial

| Item | Angka | Label | Sumber |
|---|---|---|---|
| IHPR BI (pasar primer) Q4 2024 | +1,39% yoy | RESMI via MEDIA | https://www.bi.go.id/id/edukasi/Documents/Infografis-Survei-Harga-properti-Residensial-di-Pasar-Primer-Triwulan-IV-2024.pdf |
| IHPR Q4 2025 | +0,83% yoy (dokumen Q1 2026 menyebut 1,12%, tidak konsisten) | RESMI via MEDIA | https://emitennews.com/news/harga-properti-residensial-triwulan-iv-2025-naik-083-persen |
| IHPR Q1 2026 | +0,62% yoy | MEDIA | https://ekonomi.bisnis.com/read/20260509/47/1972565/survei-harga-bi-properti-masih-naik-meski-pasar-perumahan-kian-lesu |
| **IHPR Q3 2026** | **+0,58% yoy** (indeks 111,02); penjualan rumah primer **−8,43% yoy** | RESMI via MEDIA | https://www.bi.go.id/id/publikasi/laporan/Documents/SHPR_Tw_III_2026.pdf ; https://www.industry.co.id/read/158965/harga-properti-residensial-kuartal-iii-2026-tumbuh-058-penjualan-rumah-masih-lesu |
| Median harga penawaran rumah tapak Bekasi, Agt 2026 | Rp1,3 miliar (+6,6% yoy) | MEDIA (Rumah123, harga penawaran) | https://www.rumah123.com/data-properti/harga-rumah-bekasi-agustus-2026/ |
| Median harga penawaran Bogor, Agt 2026 | Rp1,5 miliar (+5,8% yoy) | MEDIA (Rumah123) | https://www.rumah123.com/data-properti/flash-report-bogor-agustus-2026/ |
| Rumah bekas ≤60 m², 2025 | Bogor ~Rp500 jt; Bekasi ~Rp575 jt; Depok ~Rp600 jt; rata-rata Tangerang ~Rp2,8 M | MEDIA | https://www.detik.com/properti/berita/d-8051084/harga-rumah-di-bekasi-lebih-murah-dari-tangerang-ini-lokasi-paling-dilirik |
| Deret IHPR tahunan 2005–2023 | — | **TIDAK KETEMU** (PDF BI tidak terbaca) | — |

Catatan: IHPR BI tumbuh sekitar 1%/tahun (di bawah inflasi), sedangkan median penawaran listing naik ~6%/tahun. Selisihnya besar karena IHPR mengukur rumah baru proyek pengembang dan mengontrol kualitas. Harga penawaran listing cenderung bias ke atas.

---

## 6. Krisis, resesi, dan pertumbuhan PDB

### 6a. Pertumbuhan PDB riil (WDI) [RESMI]
Sumber: https://api.worldbank.org/v2/country/IDN/indicator/NY.GDP.MKTP.KD.ZG?format=json

| Tahun | % | Tahun | % | Tahun | % |
|---|---|---|---|---|---|
| 1997 | 4,70 | 2010 | 6,22 | 2018 | 5,17 |
| **1998** | **−13,13** | 2011 | 6,17 | 2019 | 5,02 |
| 1999 | 0,79 | 2012 | 6,03 | **2020** | **−2,07** |
| 2005 | 5,69 | 2013 | 5,56 | 2021 | 3,70 |
| 2006 | 5,50 | 2014 | 5,01 | 2022 | 5,31 |
| 2007 | 6,35 | 2015 | 4,88 | 2023 | 5,05 |
| 2008 | 6,01 | 2016 | 5,03 | 2024 | 5,03 |
| 2009 | 4,63 | 2017 | 5,07 | 2025 | 5,11 |

[HITUNG] 2010–2025: rata-rata 4,77%, sd 1,92% (tanpa 2020: ~5,3%, sd ~0,6%).
2026: Q2 5,29%, **Q3 5,47% yoy**, kumulatif Q1–Q3 5,45% [MEDIA, rilis BPS 5 Nov 2026] https://ekonomi.bisnis.com/read/20261105/9/2018647/breaking-pertumbuhan-ekonomi-kuartal-iii2026-capai-547

### 6b. Episode krisis

| Episode | PDB | Pasar saham | Rupiah | Inflasi | Tenaga kerja | Sumber |
|---|---|---|---|---|---|---|
| **Krismon 1997–98** | 1998: −13,13% [RESMI WDI] | IHSG 740,83 (Jul 1997) → 276 (Sep 1998), ≈ −63% [MEDIA] | ~2.400 → Rp16.650/USD (Jun 1998); rata-rata 1998 Rp10.014 [RESMI WDI] | 58,45% rata-rata (WDI); 77,6% yoy (Laporan Tahunan BI 1998, via media) | Pengangguran WDI (model ILO) naik dari 4,68% (1997) ke 6,36% (1999). Angka PHK resmi **[TIDAK KETEMU]** | https://katadata.co.id/finansial/bursa/689999490b0ee/masa-suram-ihsg-saat-krisis-moneter-1998-pernah-anjlok-19-4-ke-level-276 ; https://www.cnnindonesia.com/nasional/20240628131440-32-1115281/rupiah-melemah-dan-memori-krisis-1998 |
| **GFC 2008–09** | Tidak resesi: 6,01% (2008) → 4,63% (2009) [RESMI] | IHSG −50,6% (2008), drawdown −54,8% [HITUNG] | Melemah 18% (2008) [HITUNG] | 10,23% (2008) | Pengangguran tidak melonjak (WDI 7,2% → 6,1%) | WDI; Yahoo |
| **Taper tantrum 2013** | 5,56% | −17% intra-tahun | Melemah 27% [HITUNG] | 6,4% (Des yoy 8,4% karena kenaikan BBM, belum diverifikasi) | — | Yahoo |
| **2015** | 4,88% (terendah 2010–2019) | IHSG −12,1%; drawdown −23,5% [HITUNG] | Melemah 11,5% | 6,36% | — | WDI; Yahoo |
| **COVID 2020** | −2,07% [RESMI] | IHSG −5,1% setahun; drawdown −27,9% (Mar 2020) [HITUNG] | Relatif stabil (−0,6%) | 1,92% | TPT Agt 2020 **7,07%** (+1,84 pp); 29,12 juta penduduk usia kerja terdampak: 2,56 juta menganggur karena COVID, 1,77 juta sementara tidak bekerja, 24,03 juta jam kerja dikurangi [RESMI] | https://www.bps.go.id/en/pressrelease/2020/11/05/1673/-revisi-per-18-02-2021--august-2020-open-unemployment-rate-of-7-07-percent.html |
| **Gejolak 2026 (sedang berlangsung)** | Tetap tumbuh 5,47% (Q3) | IHSG −40% YTD, "terburuk di dunia", *net sell* asing; S1 2026 −34,74% [MEDIA] | Rekor terlemah Rp18.433 (3 Des 2026); −9,5% dalam setahun [MEDIA] | 3,01% | PHK Kemnaker 80.801 (Jan–Nov) | https://market.bisnis.com/read/20260701/7/1984665/empat-biang-kerok-ihsg-ambles-34-pada-semester-i2026 ; https://market.bisnis.com/read/20261212/7/2028995/ihsg-sepekan-melemah-4-tertekan-hawkish-the-fed |

Penyebab gejolak 2026 menurut analis [MEDIA]: risiko fiskal, kebijakan pemerintah, isu MSCI, arus modal asing keluar, The Fed hawkish (FFR naik ke 4–4,25% pada FOMC 8–9 Des 2026), harga minyak (konflik Timur Tengah).

### 6c. Frekuensi guncangan besar [ESTIMASI]
Periode 1997–2026 (30 tahun):
- **Kontraksi PDB tahunan**: 1998 dan 2020, yaitu 2 kali dalam 30 tahun, sekitar **6–7%/tahun**.
- **Krisis pasar/finansial berat** (drawdown IHSG >20% atau rupiah melemah >15%): 1997–98, 2008, 2013, 2015, 2020, 2026. Itu 6 kejadian dalam 30 tahun, sekitar **20%/tahun**.
- **Krisis yang menghantam lapangan kerja secara luas** (TPT naik >1 pp): 1998 dan 2020, sekitar **6–7%/tahun**.

---

## 7. Pengangguran dan PHK

### 7a. Tingkat Pengangguran Terbuka (TPT)

| Periode | TPT total | TPT lulusan D4/S1/S2/S3 | Label | Sumber |
|---|---|---|---|---|
| Agt 2020 | 7,07% | — | RESMI | URL BPS 2020 di atas |
| Feb 2024 | — | 5,25% | MEDIA | https://www.detik.com/edu/detikpedia/d-8268287/bps-7-46-juta-orang-indonesia-jadi-pengangguran-paling-banyak-dari-lulusan-ini |
| Feb 2025 | — | 6,23% | MEDIA | idem |
| **Agt 2025** | **4,85%** (7,46 juta orang) | **5,39%** (SMK 8,63%; SMA 6,88%; D1–D3 4,31%; SMP 3,80%; ≤SD 2,30%) | RESMI via MEDIA | https://www.bps.go.id/id/pressrelease/2025/11/05/2479 ; https://data.goodstats.id/statistic/tingkat-pengangguran-terbuka-ri-sentuh-485-per-agustus-2025-ePQ2u |
| Feb/Mei 2026 | 4,65% (rilis 5 Agt 2026) | — | RESMI | https://www.bps.go.id/id/pressrelease/2026/08/05/2606/tingkat-pengangguran-terbuka--tpt--sebesar-4-65-persen---rata-rata-upah-buruh-sebesar-3-39-juta-rupiah-.html |
| **Agt 2026** | **4,75%** (7,38 juta orang). BPS Jateng menyebut 4,65%, jadi ada inkonsistensi | TPT S1+ [TIDAK KETEMU]; jumlah penganggur D4–S3 **880,43 ribu** (11,93% dari total penganggur); SMK 8,20% | MEDIA | https://infopublik.id/kategori/nasional-ekonomi-bisnis/996078/bps-tingkat-pengangguran-terbuka-agustus-2026-turun-menjadi-475-persen ; https://www.cnbcindonesia.com/news/20261106084938-4-782835/880-ribu-sarjana-ri-masih-menganggur |

Deret panjang (model ILO, WDI) [RESMI]: 2005 7,95%; 2008 7,21%; 2010 5,61%; 2015 4,51%; 2019 3,59%; 2020 4,26%; 2025 3,24%. Sumber: https://api.worldbank.org/v2/country/IDN/indicator/SL.UEM.TOTL.ZS?format=json. Angka ini lebih rendah dari TPT BPS karena definisinya berbeda.

### 7b. PHK (Kemnaker, berbasis klaim JKP / Satu Data Ketenagakerjaan)

| Tahun | Jumlah PHK | Label | Sumber |
|---|---|---|---|
| 2023 | 64.855 | RESMI via MEDIA | https://www.cna.id/indonesia/meroket-2021-angka-phk-indonesia-tahun-2024-tembus-77965-orang-27296 |
| 2024 | 77.965 (DKI tertinggi, 17.085) | RESMI via MEDIA | idem; https://ekonomi.bisnis.com/read/20250220/44/1841360/ri-diterpa-badai-phk-77000-pekerja-jadi-korban-sepanjang-2024 |
| 2025 | 88.519 (Jan–Nov: 79.302) | MEDIA | https://ekonomi.bisnis.com/read/20260114/12/1944213/ri-masih-dilanda-badai-phk-berikut-tren-dalam-5-tahun-terakhir |
| **2026 Jan–Nov** | **80.801** (sementara; Jabar 16.764, Banten 10.197, Jateng 7.760, Jatim 7.054, DKI 6.226; puncak Juni 10.635) | MEDIA | https://katadata.co.id/berita/industri/6b16768dc27b7/gelombang-phk-tembus-80-ribu-orang-jawa-barat-terbanyak ; https://nasional.kontan.co.id/news/kemenaker-jumlah-phk-capai-80801-orang-di-2026 |

Catatan: data Kemnaker hanya mencakup PHK yang dilaporkan, sehingga jumlah sebenarnya jauh lebih besar. Pada 2020, 2,56 juta orang menganggur karena COVID, sekitar 30× angka laporan Kemnaker tahunan biasa.

---

## 8. Pajak dan potongan gaji

### 8a. PPh 21 (UU HPP No. 7/2021) [RESMI]
Sumber: https://pajak.go.id/id/siaran-pers/gaji-rp5-juta-kini-kena-pajak

| Penghasilan Kena Pajak (PKP) per tahun | Tarif |
|---|---|
| s.d. Rp60 juta | 5% |
| >Rp60 juta – Rp250 juta | 15% |
| >Rp250 juta – Rp500 juta | 25% |
| >Rp500 juta – Rp5 miliar | 30% |
| >Rp5 miliar | 35% |

PTKP (PMK 101/2016, masih berlaku untuk tahun pajak 2026) [RESMI]: TK/0 **Rp54 juta**. Tambahan untuk WP kawin dan per tanggungan (maks. 3) **[TIDAK KETEMU di sumber yang dibaca]**. Besarannya umum dikenal Rp4,5 juta per item, tetapi belum diverifikasi di riset ini.
- Biaya jabatan 5% dari bruto, maksimal Rp6 juta/tahun: **[TIDAK DIVERIFIKASI]** di riset ini.
- Pemotongan bulanan memakai Tarif Efektif Rata-rata (TER) sesuai PP 58/2023 [RESMI]: https://kadin.id/wp-content/uploads/PP-Nomor-58-Tahun-2023-PPh-TER-3.0_KADIN_compressed.pdf
- **Rencana 2027**: PTKP akan dinaikkan dan PPh 21 DTP diperluas untuk pekerja bergaji ≤Rp10 juta/bulan (sekitar 7,5 juta pekerja). Sudah disetujui prinsip oleh Presiden, **tetapi besarannya belum ditetapkan** [MEDIA] https://ekonomi.bisnis.com/read/20261201/259/2025810/menko-airlangga-ungkap-alasan-revisi-ptkp-2027

### 8b. BPJS (bagian karyawan)

| Program | Karyawan | Pemberi kerja | Batas upah | Label | Sumber |
|---|---|---|---|---|---|
| JHT | **2%** | 3,7% | tanpa batas | RESMI | https://www.bpjsketenagakerjaan.go.id/artikel/18913/artikel-berapa-besaran-iuran-jht,-jkk,-jkm,-jp-dan-jkp.bpjs |
| JP (pensiun) | **1%** | 2% | ±Rp10.547.000/bulan (2026) | RESMI (batas JP dari situs BPJSTK, dikutip ringkasan pencarian) | idem |
| JKK / JKM | 0% | 0,24–1,74% / 0,3% | — | RESMI | idem |
| BPJS Kesehatan | **1%** | 4% | Rp12 juta/bulan | MEDIA, belum diverifikasi di situs resmi | https://kantorku.id/blog/harga-bpjs-karyawan-per-bulan |

[ESTIMASI] Total potongan karyawan bergaji ≤Rp10,5 juta = **4% dari gaji**, ditambah PPh 21.

---

## 9. Kredit: KPR, KTA, kartu kredit, pinjol, harga rumah dan kendaraan

| Item | Angka | Label | Sumber |
|---|---|---|---|
| KPR fixed promo (BCA) | 4,05% fixed 3 thn; 5,25% fixed 5 thn | MEDIA | https://finansial.bisnis.com/read/20261125/90/2024398/bunga-kpr-floating-november-2026-bca-11-bank-lain-hingga-135 |
| **KPR floating (Nov 2026)** | BCA 11%; Danamon 12,5%; Mandiri 13%; BNI ±13,25%; CIMB 13,5% | MEDIA | idem |
| KPR subsidi FLPP | 5% tetap, tenor sampai 20 thn | MEDIA | idem |
| Rata-rata bunga kredit perbankan | 8,81% (Jun 2026); 8,9% (Sep 2026) | MEDIA (data BI/OJK) | https://finansial.bisnis.com/read/20261005/90/2009839/bunga-dana-naik-upaya-bank-tahan-bunga-kredit-kian-terjepit |
| Uang muka KPR | Aturan BI: LTV sampai **100% (DP 0%)** untuk semua jenis properti, diperpanjang sampai 31 Des 2027. Praktiknya bank tetap menilai kelayakan; DP umum [ESTIMASI] 10–20% | MEDIA | https://katadata.co.id/finansial/keuangan/6ad897b48bdff/bi-perpanjang-kpr-100-dan-dp-0-kendaraan-bermotor-sampai-desember-2027 ; https://www.bi.go.id/id/publikasi/peraturan/pages/padg_302025.aspx |
| Batas harga rumah tapak subsidi Jabodetabek | Rp185 juta (tidak naik sejak 2024) | MEDIA (BP Tapera) | https://databoks.katadata.co.id/properti/statistik/6a3cf21c04022/kisaran-harga-rumah-subsidi-bp-tapera |
| Batas penghasilan FLPP Jabodetabek | Rp12 juta (lajang), Rp14 juta (menikah) | MEDIA | https://ekonomi.bisnis.com/read/20250425/47/1872020/pemerintah-tetapkan-batasan-gaji-rp14-juta-sudah-bisa-beli-rumah-subsidi |
| Rusun subsidi Jakarta Pusat | maks Rp14,5 juta/m², ≈Rp652,5 juta untuk tipe 45 | MEDIA | https://katadata.co.id/amp/berita/industri/69f1c66fc2513/harga-rusun-subsidi-jakarta-dan-sekitarnya-resmi-diatur-tertinggi-rp-652-5-juta |
| Rumah tapak komersial pinggiran Jabodetabek | lihat 5e: rumah bekas kecil ±Rp500–600 juta (2025); median listing Bekasi Rp1,3 M (2026) | MEDIA | — |
| Harga apartemen menengah Jabodetabek | — | **TIDAK KETEMU** | — |
| Kenaikan harga rumah/tahun | IHPR BI ±0,6–1,4% (2024–2026); median listing Rumah123 +6%/thn | RESMI / MEDIA | lihat 5e |
| KTA bank | 0,88–1,07%/bulan flat (BCA); 0,99%/bulan (Mandiri). [HITUNG] setara ±20–24%/thn efektif | MEDIA | https://finansial.bisnis.com/read/20261013/90/2012068/cara-ajukan-kredit-tanpa-agunan-bca-2026-cek-syarat-bunga-dan-tabel-cicilan-hingga-rp100-juta |
| Kartu kredit | maks **1,75%/bulan** (≈21%/thn), berlaku sejak Jul 2021 | RESMI via MEDIA | https://www.bi.go.id/id/publikasi/ruang-media/cerita-bi/Pages/BI-Beri-Kelonggaran-Pengguna-Kartu-Kredit-Wajib-Tahu.aspx ; https://finansial.bisnis.com/read/20261209/90/2028000/bayar-minimum-kartu-kredit-apakah-aman-ini-risiko-dan-aturan-terbaru-bi-2026 |
| Pinjol konsumtif (batas OJK) | **Inkonsisten**: jalur penurunan 0,3%/hari (2024) → 0,2% (2025) → **0,1%/hari (2026)**, tetapi satu artikel Sep 2026 masih menyebut 0,3%/0,2%. Plafon pinjol maks 30% gaji (2026) | MEDIA | https://www.investortrust.id/news//mulai-2026-bunga-fintech-0-1 ; https://finansial.bisnis.com/read/20260112/563/1943510/tahun-ini-batas-maksimal-kredit-pinjol-diperketat-jadi-30-dari-gaji |
| Honda BeAT (OTR Jakarta, Okt 2026) | Rp19,4–20,8 juta | MEDIA | https://moladin.com/news/harga-honda-beat-oktober-2026/?show_all=1 |
| Toyota Avanza (OTR Jakarta, Nov 2026) | Rp244,2 juta (1.3 E MT) s.d. Rp282,1 juta (1.5 G CVT) | MEDIA (dealer resmi) | https://auto2000.co.id/dealer-toyota/jakarta-utara/auto2000virtualbranch/berita-dan-tips/harga-avanza-otr-per-wilayah |

[HITUNG] Bunga pinjol 0,1%/hari ≈ 36,5%/thn sederhana; 0,3%/hari ≈ 110%/thn.

---

## 10. Biaya besar dalam hidup

| Peristiwa | Angka | Label | Sumber |
|---|---|---|---|
| Pernikahan: anggaran ideal anak muda | 41% responden memilih Rp50–100 juta (Jakpat, Jun 2025, n=907) | MEDIA | https://databoks.katadata.co.id/en/demographics/statistics/689bf39a83b02/ideal-wedding-budget-according-to-indonesian-youth |
| Pernikahan: kelas menengah, gedung, 250 tamu | ±Rp191 juta (iPrice, tahun tidak jelas) | MEDIA | https://goodstats.id/infographic/seberapa-besar-biaya-pernikahan-di-indonesia-e0Kja |
| Pernikahan: survei Bridestory (urban, bias atas) | 39,9% Rp250–500 juta; 22,3% ≤Rp250 juta | MEDIA | https://www.popbela.com/relationship/married/budget-nikah-di-indonesia-2026-n3v01-00-fzpls-k2mq07 |
| Pernikahan minimal (KUA) | Rp0 di KUA pada jam kerja; Rp600 ribu di luar kantor. **[TIDAK DIVERIFIKASI]** di riset ini | — | — |
| Melahirkan normal, RS swasta kelas menengah (tanpa asuransi) | Rp5–15 juta (Halodoc, Jun 2026); Rp20–35 juta (Chubb, Jan 2026) | MEDIA | https://www.halodoc.com/artikel/intip-biaya-melahirkan-normal-di-rs-tanpa-bpjs ; https://www.chubb.com/id-id/articles/personal/biaya-lahiran-normal-di-rs-jangan-bingung-ini-rinciannya.html |
| Caesar | Rp15–45 juta (Halodoc); Rp11 juta s.d. >Rp50 juta (Alodokter) | MEDIA | idem; https://www.alodokter.com/cari-rumah-sakit/ginekologi/operasi-caesar/jakarta |
| Melahirkan dengan BPJS | ditanggung sesuai kelas | MEDIA | https://www.haibunda.com/kehamilan/20260224142541-49-387005/cara-agar-biaya-persalinan-ditanggung-dengan-bpjs-kesehatan/amp |
| Biaya pendidikan rata-rata per siswa/thn (Susenas 2023/24, negeri+swasta, termasuk uang saku & transport ±74%) | SD Rp4,56 juta; SMP Rp7,34 juta; SMA Rp10,19 juta | MEDIA (data BPS) | https://katadata.co.id/amp/infografik/68955a1b0672e/infografik-tren-kenaikan-biaya-pendidikan-di-indonesia/ ; https://www.bps.go.id/id/publication/2025/05/28/1d3b07ea55c4e8d8ce5d5859/statistik-penunjang-pendidikan-2024.htm |
| SD swasta Jakarta 2026/27 | uang pangkal Rp10,5–52,5 juta; SPP Rp1,1–1,2 juta/bulan (non-elit) | MEDIA | https://kumparan.com/kumparanmom/biaya-masuk-sd-swasta-jakarta-selatan-tahun-ajaran-2026-2027-262lFmvN5ia |
| SMP swasta Jakarta 2026/27 | uang pangkal Rp7,5–43 juta; SPP Rp1,3–4 juta/bulan; elit (Binus Simprug) uang pangkal Rp192 juta | MEDIA | https://www.popmama.com/big-kid/10-12-years-old/daftar-biaya-masuk-smp-di-jakarta-selatan-tahun-ajaran-2026-2027-00-bbqjr-87t30t |
| SMA swasta Jakarta | — | **TIDAK KETEMU** | — |
| Sekolah negeri | SPP gratis (wajib belajar); DKI juga punya 103 sekolah swasta gratis 2026/27 | MEDIA | https://katadata.co.id/lifestyle/edukasi/6b18ed055186d/daftar-103-sekolah-swasta-gratis-di-jakarta-20262027-lengkap-per-wilayah |
| Penyakit berat (tanpa BPJS) | Pasang ring jantung Rp80–150 juta; bypass Rp63–130 juta; kanker (total) Rp100–250 juta; kemoterapi Rp5–15 juta/siklus; stroke ±Rp250 juta | MEDIA (portal, bukan tarif resmi) | https://www.cermati.com/artikel/biaya-berobat-tanpa-bpjs ; https://www.halodoc.com/artikel/biaya-pasang-ring-jantung-estimasi-dan-bpjs-kesehatan |
| Motor / mobil | lihat bagian 9 (BeAT ±Rp19–21 juta; Avanza ±Rp244–282 juta) | MEDIA | — |
| Biaya kuliah/lulus perguruan tinggi | ada di sumber, angka tidak dibaca | — | https://goodstats.id/article/segini-total-biaya-yang-dikeluarkan-untuk-lulus-perguruan-tinggi-1Ugbt |

---

## 11. Kondisi ekonomi saat ini (titik awal simulasi, Des 2026)

| Indikator | Nilai | Label | Sumber |
|---|---|---|---|
| Pertumbuhan PDB | Q3 2026 5,47% yoy; kumulatif 5,45%. 2025: 5,11% (WDI) | MEDIA / RESMI | lihat 6a |
| Proyeksi PDB | Bank Dunia (Des 2026): 2026 5,3%; 2027 5,2%; 2028 5,3%. IMF (Jul 2026): 5,0% / 5,1%. OECD (Jun 2026): 4,7% / 5,0% | MEDIA | https://nasional.kontan.co.id/news/bank-dunia-ramal-pertumbuhan-ekonomi-indonesia-2026-capai-53 ; https://ekonomi.bisnis.com/read/20260711/9/1987314/proyeksi-ekonomi-ri-2026-3-lembaga-dunia-prediksi-target-pemerintah-tak-tercapai |
| Inflasi | 3,01% yoy (Nov 2026) | MEDIA | lihat 1b |
| BI-Rate | 6,00% (naik 125 bps dalam 2026); RDG Des belum diumumkan | RESMI | lihat 2a |
| Kurs | ±Rp18.400/USD (11 Des 2026); rekor terlemah Rp18.433 (3 Des); −9,5% setahun; cadangan devisa US$147,9 miliar (Nov) | MEDIA | https://market.bisnis.com/read/20261211/93/2028714/rupiah-dibuka-melemah-ke-rp18406-per-dolar-as-hari-ini-1112 ; https://pusatdata.kontan.co.id/news/kurs-rupiah-kembali-melemah-ke-atas-rp-18400-per-dolar-as-jumat-1112 |
| IHSG | 5.194 (11 Des 2026), ≈ −40% YTD | MEDIA / HITUNG | lihat 6b |
| Emas Antam 1 g | ±Rp2,49–2,55 juta (Des 2026); Rp2,415 juta (1 Des 2025) | MEDIA | https://investasi.kontan.co.id/news/harga-emas-antam-hari-ini-naik-rp-10000-jadi-rp-2550000-per-gram-senin-712 ; https://www.cnbcindonesia.com/research/20251201092438-128-689880/harga-emas-antam-hari-ini-tembus-rp2415000-gram |
| TPT | 4,75% (Agt 2026) | MEDIA | lihat 7a |
| PHK | 80.801 (Jan–Nov 2026), di atas 2025 pada periode yang sama | MEDIA | lihat 7b |
| Kelas menengah | 47,9 juta (2024) → 46,7 juta (2025), turun dari 57,3 juta (2019); konsumsi kelas menengah 2025 hanya +4,1%; konsumsi RT 2025 +4,98% | MEDIA (Mandiri Institute/Susenas) | https://ekonomi.bisnis.com/read/20260210/9/1951715/populasi-kelas-menengah-susut-bukti-ekonomi-ri-belum-berkualitas ; https://ekonomi.bisnis.com/read/20261210/9/2028405/jumlah-kelas-menengah-tinggal-148-terancam-kenaikan-bbm |
| Properti | Harga stagnan (+0,58%), penjualan −8,43% | RESMI via MEDIA | lihat 5e |
| Fiskal | Bank Dunia: defisit APBN 2,7% PDB pada 2027–2028 | MEDIA | https://ekonomi.bisnis.com/read/20261210/9/2028382/bank-dunia-ramal-defisit-apbn-ri-27-hingga-2028 |
| Kemiskinan | 8,07% (Mar 2026) | RESMI | lihat 4a |

Ringkasan narasi: ekonomi riil masih tumbuh sekitar 5%, tetapi pasar finansial sedang dalam krisis. Rupiah mencapai rekor terlemah, IHSG turun 40%, dan BI menaikkan suku bunga dengan agresif. Kelas menengah tertekan, PHK naik, dan pasar properti lesu. Untuk simulasi, tahun 2027 (giliran pertama) sebaiknya dimulai dalam **rezim "tekanan finansial"**: suku bunga tinggi, kurs lemah, dan risiko perlambatan di atas normal.

---

## Data yang tidak ditemukan / perlu verifikasi

1. Tabel inflasi BPS Desember-ke-Desember 2005–2022 (dipakai deret WDI rata-rata tahunan sebagai pengganti).
2. BI Rate akhir tahun 2006, 2007, 2009–2012.
3. Rata-rata resmi bunga deposito 12 bulan untuk akhir 2026 (yang ada hanya Jan 2026 dan data LPS per KBMI).
4. Deret indeks Infovesta (pasar uang, pendapatan tetap) 2005–2025; hanya ada titik 2024–2025.
5. Rata-rata historis dividend yield IHSG dari sumber resmi.
6. Deret IHPR BI 2005–2023.
7. Harga apartemen menengah Jabodetabek; harga median rumah tapak kecil pinggiran untuk 2026 (yang ada data 2025).
8. TPT lulusan universitas Agustus 2026 (yang ada hanya jumlah 880 ribu orang).
9. Rata-rata kenaikan UMP nasional 2027.
10. SBH 2022 untuk Kota Bandung dan Yogyakarta; cakupan angka "Rp5,9 juta" BPS 2025.
11. Biaya SMA swasta Jakarta; biaya pernikahan dari survei resmi BPS.
12. Angka PHK resmi krisis 1998.
13. Status batas bunga pinjol 2026 (0,1% atau 0,2–0,3%/hari) masih inkonsisten antarsumber.
14. Tambahan PTKP (K/0, tanggungan), biaya jabatan, PPh final bunga deposito 20%, batas upah BPJS Kesehatan Rp12 juta: belum diverifikasi ke situs resmi di riset ini.
15. Hasil RDG BI 15–16 Des 2026 (belum terbit).

---

## Usulan parameter simulasi [ESTIMASI, berdasarkan data di atas]

Satu giliran = 1 tahun. Semua imbal hasil dalam **nominal IDR**. Saya sarankan memakai **rezim ekonomi** (Markov) agar krisis bisa berkelompok dan berkorelasi lintas instrumen.

### A. Rezim ekonomi

| Rezim | Prob. masuk/tahun (dari Normal) | Durasi tipikal | PDB | Ciri |
|---|---|---|---|---|
| Normal | — | — | ~5,0% (sd 0,5) | baseline |
| Tekanan finansial (2008, 2013, 2015, 2026) | **0,13** | 1 thn (30% lanjut ke tahun ke-2) | 4–5% | IHSG −15 s.d. −50%, rupiah −10 s.d. −25%, BI Rate +100–200 bps, emas IDR naik |
| Resesi (2020) | **0,05** | 1 thn, pemulihan 1–2 thn | −2 s.d. −4% | TPT +2 pp, PHK ×3, IHSG −20 s.d. −30% |
| Krisis berat ala 1998 | **0,01** | 2 thn | −10 s.d. −15% | inflasi 30–60%, rupiah −70%, IHSG −60%, pengangguran naik, bank bermasalah |

Total probabilitas guncangan besar ≈ **19%/tahun**, sesuai frekuensi historis 6 kejadian dalam 30 tahun. Kondisi awal 2027 = **Tekanan finansial** (sesuai data Des 2026).

### B. Inflasi dan suku bunga

| Parameter | Nilai | Dasar |
|---|---|---|
| Inflasi dasar (Normal) | mean **3,0%**, sd **1,2%**, AR(1) ρ≈0,5, *floor* 0,5% | WDI 2015–2025 mean 3,2%, sd 1,4%; sasaran BI 2,5±1% |
| Inflasi saat tekanan finansial | +1,5 pp | pass-through kurs (2008: 10,2%; 2013–15: 6,4%) |
| Inflasi krisis berat | 20–60% | 1998: 58% |
| BI-Rate | inflasi + 2,5 pp (Normal); +1,5 pp ekstra saat tekanan; mulai 6,00% (2027) | 2017–2026: kisaran 3,5–6,25% |
| Bunga deposito 12 bln | BI-Rate − 1,0 pp (bank kecil), − 2,5 pp (bank besar); kena pajak bunga (diasumsikan 20%, belum diverifikasi) | Jan 2026 4,52% saat BI-Rate 4,75%; bank besar 2,5–3% |
| Bunga riil deposito | ≈ +1,5% sebelum pajak | WDI: +1,68% (sd 2,0%) |

### C. Instrumen investasi (nominal IDR per tahun, rezim Normal)

| Instrumen | Mean (aritm.) | Std dev | Kondisi krisis | Dasar |
|---|---|---|---|---|
| Tabungan biasa | 0,5–1% | 0 | sama | — |
| Deposito / RD pasar uang | BI-Rate − 1,5 pp (≈4,5%) | 0,7% | naik mengikuti BI-Rate | Infovesta MMF 4,63% (2024), 4,73% (2025) |
| SBN ritel (ORI/SBR) | **kupon 5,5–6,9%** (diunci saat beli) | 0 (dipegang sampai jatuh tempo) | kupon baru lebih tinggi | ORI029 5,45–5,8%; SBR015 6,75–6,85% |
| RD pendapatan tetap | 6,5% | 5% | −5 s.d. −10% (2013/2015/2018) | data Infovesta tidak ketemu, jadi ini estimasi |
| Saham (IHSG total return) | **10%** (harga ~7–8% + dividen 2,5–3%) | **22%** | −25 s.d. −50% (tekanan), −20 s.d. −30% (resesi), −60% (1998) | 2005–2025 geo 10,8% harga; 2015–2025 geo 4,7%; sd 28% (2005–25), 14% (2010–25) |
| Emas (IDR) | **8%** | **15%** | +10 s.d. +30% saat rupiah jatuh; korelasi ke IHSG ≈0 | 2005–2025 geo 14,7%, tetapi 2024–25 adalah anomali (+34%, +70%), jadi rata-rata ke depan diturunkan |
| Properti (rumah tapak, harga) | **4%** | 4% | 0 s.d. −5% riil, likuiditas rendah (penjualan −8%) | IHPR BI ~1%, listing +6%; pakai nilai tengah |
| Properti (sewa bersih) | +3–4%/thn dari nilai rumah | — | — | **[ESTIMASI murni, tidak ada data]** |
| Bitcoin (IDR) | **15%** | **70%** | −50 s.d. −75% (prob. ~25%/thn, tidak berkorelasi dengan rezim domestik) | 2015–2025: geo 71%, sd 400%; 2018–25 geo 25,6%; 3 tahun −60% s.d. −75% dari 11 tahun; YTD 2026 −42%. Dipakai nilai konservatif |
| Kurs USD/IDR | rupiah melemah **+3%/thn**, sd 9% | +10 s.d. +25% saat tekanan | 2005–2025 rata-rata +3,2%, sd 9,1% |

Korelasi yang disarankan: IHSG–emas IDR ≈ 0; IHSG–kurs (melemah) ≈ −0,5; emas IDR–kurs ≈ +0,5.
Distribusi: lognormal. Untuk saham dan BTC sebaiknya diberi *fat tail* (lompatan crash) melalui rezim.

### D. Pasar kerja dan pendapatan

| Parameter | Nilai | Dasar |
|---|---|---|
| Kenaikan UMP/UMK | inflasi + 2,5 pp (≈5,5–7%) | rata-rata 2023–2027 ~6% (DKI +6,17%, +7,1%) |
| Kenaikan gaji karyawan biasa | inflasi + 1–3 pp; promosi +15–30% (acak) | estimasi |
| Gaji awal pembanding (2027) | DKI UMP Rp6,14 juta; Bekasi ±Rp6,48 juta; Bandung Rp5,08 juta; Yogya ±Rp3,0 juta; kabupaten kecil ±Rp2,7 juta | lihat 3a |
| Peluang menganggur lulusan baru (tahun pertama) | 15–25% (tergantung jurusan) | TPT umur 15–24 jauh di atas rata-rata; TPT S1+ 5,4% (estimasi) |
| Prob. kehilangan kerja per tahun (Normal) | **3%** (S1), 5% (SMA/SMK) | TPT S1+ 5,39%, SMK 8,2–8,6% |
| Pengali prob. PHK | ×1,5 (tekanan finansial), ×3 (resesi), ×4 (krisis berat) | 2020: TPT +1,84 pp; 2,56 juta menganggur akibat COVID |
| Lama menganggur | 3–12 bulan | estimasi |

### E. Pajak dan potongan

- PPh 21: lapisan 5/15/25/30/35% dengan batas 60 jt/250 jt/500 jt/5 M. PTKP TK/0 Rp54 juta. Mulai 2027, PTKP **kemungkinan naik** (besaran belum ada). Bisa dimodelkan sebagai *event* kebijakan.
- BPJS karyawan: 2% JHT + 1% JP (JP maks. upah ±Rp10,55 juta) + 1% Kesehatan (maks. upah Rp12 juta).
- JHT bisa dicairkan saat PHK (aturan pencairan belum diverifikasi di riset ini).

### F. Kredit

| Produk | Bunga per tahun | Catatan |
|---|---|---|
| KPR komersial | fixed 4–6% selama 3–5 thn, lalu floating **11–13,5%** (≈ BI-Rate + 5–7 pp); tenor 15–20 thn; DP 0–20% | lihat bagian 9 |
| KPR subsidi FLPP | 5% tetap | rumah ≤Rp185 juta, gaji ≤Rp12–14 juta |
| Kredit motor/mobil | **[TIDAK KETEMU]**; estimasi 8–15% efektif | — |
| KTA | 20–24% efektif | — |
| Kartu kredit | 21% (1,75%/bulan) | — |
| Pinjol | 36–110%/thn (0,1–0,3%/hari); maks 30% gaji | inkonsisten, lihat bagian 9 |

### G. Biaya hidup dan biaya besar (harga 2026, naik dengan inflasi)

| Item | Nilai dasar | Sebaran |
|---|---|---|
| Lajang Jakarta (hemat/nyaman) | Rp5 juta / Rp8,5 juta per bulan | ±20% |
| Lajang kota menengah | Rp3,2 juta / Rp5 juta | ±20% |
| Keluarga 2 anak Jakarta (sederhana/menengah) | Rp11,5 juta / Rp19 juta | ±20% |
| Keluarga 2 anak kota menengah | Rp7 juta / Rp12 juta | ±20% |
| Pernikahan | sederhana Rp30–60 juta; menengah Rp100–200 juta; mewah Rp300 juta+ | pilihan agen |
| Melahirkan | dengan BPJS ≈ Rp0–2 juta; RS swasta normal Rp10–20 juta; caesar Rp20–45 juta | prob. caesar ≈ 30% (**[ESTIMASI]**, tidak dicari) |
| Sekolah per anak per tahun | negeri Rp4,5–10 juta (rata-rata Susenas, termasuk uang saku); swasta menengah: uang pangkal Rp10–40 juta + SPP Rp1–3 juta/bulan | per jenjang |
| Penyakit berat | Rp80–250 juta tanpa asuransi; dengan BPJS sebagian besar ditanggung | prob. per tahun **[TIDAK DICARI]**; usul 0,5%/thn di umur 30–40 |
| Motor | Rp20 juta | — |
| Mobil (MPV) | Rp245–285 juta | depresiasi ~10%/thn (**[ESTIMASI]**) |
| Rumah tapak pinggiran Jabodetabek | subsidi Rp185 juta; komersial kecil Rp500–700 juta; menengah Rp1,3 M | naik 4%/thn |
