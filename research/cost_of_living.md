# Cost of Living & Property Costs in Indonesia — research data for the simulation (as of 16 Dec 2026)

Unit: rupiah per month unless stated otherwise. City tiers: **jakarta** (DKI + core Jabodetabek), **kota_menengah** (Bandung/Surabaya/Semarang/Yogyakarta), **daerah** (regencies/small cities).

Source labels:
- **[OFFICIAL]** = official: BPS, BI, PLN/ESDM, BPJS, BAZNAS, local governments/ministries (including when quoted by the media, as long as the figure comes from the agency).
- **[MEDIA]** = news media, property portals (Rumah123, Mamikos, etc.), consultants (Colliers/JLL), Numbeo (crowdsourced), bank/insurance sites.
- **[ESTIMATE]** = the author's calculation or derivation from sourced figures (the basis of the calculation is stated).
- **[NOT FOUND]** = no adequate source found.

Method note: most figures were read from search result summaries and crawled pages (Numbeo, Global Property Guide, Rumah123 Flash Report, Kompas, CNBC, Mamikos). The BI SHPR documents (PDF) and the BPS Susenas 2025 tables could not be crawled (BPS tables are JavaScript-based), so figures from those came from media quotations.

---

## 0. Macro benchmarks (for calibration)

| Indicator | Value | Year | Source | Label |
|---|---|---|---|---|
| Average household cost of living (consumption value), Jakarta | Rp14.88 mn/household/month | SBH 2022 (released Dec 2023) | https://www.cnnindonesia.com/ekonomi/20231212183921-532-1036348/survei-bps-biaya-hidup-di-jakarta-rp148-juta-tertinggi-di-ri | [OFFICIAL] |
| Ditto, Bekasi | Rp14.34 mn | SBH 2022 | https://www.jawapos.com/ekonomi/013476192/daftar-10-kota-dengan-biaya-hidup-tertinggi-di-indonesia-dki-jakarta-no-1-sampai-rp-149-juta-per-bulan | [OFFICIAL] |
| Ditto, Surabaya | Rp13.36 mn | SBH 2022 | https://ekonomi.bisnis.com/read/20231212/9/1723190/survei-bps-biaya-hidup-di-jakarta-paling-mahal-tembus-rp1488-juta | [OFFICIAL] |
| Ditto, Bogor | ±Rp10.73 mn | SBH 2022 | https://indonesiabaik.id/infografis/berapa-biaya-hidup-di-kota-sohib-ya | [OFFICIAL] |
| Ditto, lowest (Cilacap) | ±Rp5.37 mn | SBH 2022 | https://finance.detik.com/berita-ekonomi-bisnis/d-7085173/biaya-hidup-di-jakarta-tertinggi-cilacap-paling-rendah | [OFFICIAL] |
| Ditto, Bandung/Semarang/Yogyakarta | — | SBH 2022 | (not found in media quotations) | [NOT FOUND] |
| Jakarta components: housing+water+electricity+gas ≈ Rp3.2 mn; food+beverages+tobacco ≈ Rp2.8 mn per household | | SBH 2022 | https://www.cnbcindonesia.com/lifestyle/20251104092031-33-682007/survei-bps-ungkap-biaya-hidup-di-jakarta-hampir-rp15-juta-bulan | [OFFICIAL] via media |
| DKI Jakarta poverty line | Rp852,768/capita/month (food Rp591,933; non-food Rp260,835) | Mar 2025 | https://koran-jakarta.com/2025-07-25/garis-kemiskinan-jakarta-lebih-tinggi-dari-angka-nasional | [OFFICIAL] |
| National poverty line | Rp609,160/capita/month | Mar 2025 | https://www.bps.go.id/id/news/2025/07/25/731/tingkat-kemiskinan-kembali-menurun.html | [OFFICIAL] |
| Average Jakarta worker wage | Rp5.9 mn (Aug 2025); ±Rp5.74 mn (May 2026) | 2025–2026 | https://megapolitan.kompas.com/read/2026/10/30/09242941/bukan-sekadar-gaya-hidup-ekonom-ungkap-tekanan-finansial-pekerja-jakarta | [OFFICIAL] via media |
| Jakarta rent & house rental inflation (yoy) | 1.05% (Dec 2024); 0.47% (Nov 2025) | 2024–2025 | ditto | [OFFICIAL] via media |
| Share of income saved (BI Consumer Survey) | 15.4% | Sep 2026 | ditto | [OFFICIAL] via media |
| Estimated monthly cost excluding rent, 1 person (Numbeo) | Jakarta Rp8.92 mn; Surabaya Rp8.16 mn; Yogyakarta Rp7.83 mn; Bandung Rp7.65 mn | Dec 2026 | https://www.numbeo.com/cost-of-living/in/Jakarta?displayCurrency=IDR | [MEDIA] (crowdsourced, tends toward an expat style) |
| Ditto, family of 4 excluding rent | Jakarta Rp31.6 mn; Surabaya Rp29.2 mn; Yogyakarta Rp28.2 mn; Bandung Rp28.0 mn | Dec 2026 | https://www.numbeo.com/cost-of-living/in/Bandung?displayCurrency=IDR | [MEDIA] |
| Average net salary (Numbeo) | Jakarta Rp7.63 mn; Surabaya Rp4.47 mn; Bandung Rp4.44 mn | Dec 2026 | https://www.numbeo.com/cost-of-living/in/Surabaya?displayCurrency=IDR | [MEDIA] |

---

## 1. Rented housing

### 1a. Boarding rooms (kos)

| Item | Jakarta | Mid-sized city | Regional | Year | Source | Label |
|---|---|---|---|---|---|---|
| Cheap kos, no AC, shared bathroom | Rp800k (Joglo, West Jakarta); no AC Rp1.0 mn (Ancol); Mamikos has a "Kost 500K" category | Bandung Rp550k–1 mn (Rumah123 listings); Surabaya shared bathroom ±Rp700k | Solo Rp250–300k (shared bathroom); Purwokerto has Rp750k | 2025–2026 | https://mamikos.com/kost/kost-500k-jakarta-murah ; https://www.rumah123.com/sewa/jakarta-utara/poi/stasiun-ancol/kost/ ; https://www.rumah123.com/sewa/bandung/bulanan/kost/ ; https://mojok.co/terminal/kekurangan-kos-300-ribuan-di-solo/ | [MEDIA] (listings, not averages) |
| Kos with AC + private bathroom | Rp1.6 mn (Central Jakarta, AC); Rp2 mn (Mampang, 3×3 m, private bathroom); listings of Rp1.25–1.3 mn in West Jakarta | Bandung Rp1.5–1.9 mn (Mamikos-processed); Yogyakarta Rp765k–1.09 mn (listings); Surabaya private bathroom ≥Rp1 mn | Purwokerto average Rp1.2–1.7 mn; Solo Rp1.3–1.7 mn; Malang Rp600–900k (anecdotal) | 2025–2026 | https://megapolitan.kompas.com/read/2026/10/30/09242941/bukan-sekadar-gaya-hidup-ekonom-ungkap-tekanan-finansial-pekerja-jakarta ; https://mamikos.com/info/?p=323097 ; https://mamikos.com/info/biaya-hidup-di-solo-kst/ | [MEDIA] |
| Kos with private bathroom, yearly | Rp6 mn – >Rp15 mn/year | — | — | undated | https://mamikos.com/info/kisaran-harga-kost-di-jakarta-berbagai-tipe-kamar-mandi-dalam/ | [MEDIA] |
| Coliving (Rukita) shared bathroom + AC | Rp1.3–1.4 mn (Cengkareng, electricity not included) | — | — | 2026 | https://www.rukita.co/en/place/cemara-house-cengkareng | [MEDIA] |
| Greater Jakarta outskirts (average kos) | Bogor Rp1.6–1.8 mn; Tangerang Rp1.8–2 mn (lowest ±Rp1.3 mn) | — | — | 2026 | https://mamikos.com/info/biaya-hidup-di-bogor-kst/ ; https://mamikos.com/info/biaya-hidup-di-tangerang-kst/ | [MEDIA] |
| Kos price statistical series | — | — | — | — | GREAT Institute economist: no representative kos price data series exists yet (Kompas, 30 Oct 2026) | [NOT FOUND] |

### 1b. Apartment rentals

| Item | Value | Year | Source | Label |
|---|---|---|---|---|
| 1BR rent city center / outside center — Jakarta | Rp6.44 mn / Rp3.81 mn | Dec 2026 | https://www.numbeo.com/cost-of-living/in/Jakarta?displayCurrency=IDR | [MEDIA] |
| Ditto — Surabaya | Rp5.41 mn / Rp2.54 mn | Dec 2026 | https://www.numbeo.com/cost-of-living/in/Surabaya?displayCurrency=IDR | [MEDIA] |
| Ditto — Bandung | Rp4.45 mn / Rp3.07 mn | Dec 2026 | https://www.numbeo.com/cost-of-living/in/Bandung?displayCurrency=IDR | [MEDIA] |
| 3BR rent center / outside — Jakarta; Surabaya; Bandung | Rp18.5 mn / Rp8.73 mn; Rp14.6 mn / Rp5.50 mn; Rp6.83 mn / Rp4.88 mn | Dec 2026 | Numbeo (URL above) | [MEDIA] |
| Studio in outer Jakarta (Delta Cakung, Sunter Park View, Bassura) | Rp1.1–1.5 mn | undated (probably old) | https://jendela360.com/info/7-apartemen-studio-di-jakarta-dengan-harga-sewa-1-jutaan-per-bulan/ | [MEDIA] |
| Cheapest Citra Living studio (West Jakarta) | ±Rp2.6 mn | 2025–2026 | https://travelio.com/En/sewa-apartemen/apartemen-citra-living | [MEDIA] |
| Thamrin City studio (Cosmo Terrace) | Rp4.1–9.4 mn | undated | https://jendela360.com/sewa-apartemen-cosmo-terrace-jakarta-residence-thamrin-city/studio | [MEDIA] |
| Apartment rent CBD / non-CBD (per m²) | Rp470–480k/m²/month; Rp410–420k/m²/month | 2025 | https://www.globalpropertyguide.com/asia/indonesia (quoting Colliers) | [MEDIA] |
| Serviced apartment Jakarta | ±Rp457k/m²/month; occupancy 61% | Q3 2026 | https://realestateasia.com/indonesian/node/514608522 | [MEDIA] |
| Apartment rent growth | +0.9% yoy (H1 2025) | 2025 | https://www.metrotvnews.com/read/k8oCVlzQ-pasar-sewa-apartemen-positif-didukung-pertumbuhan-unit-baru | [MEDIA] |
| Studio rent in regencies/regional areas | — | — | — | [NOT FOUND] (the apartment market is almost nonexistent in regional areas) |

### 1c. House rentals (kontrakan)

| Item | Value | Year | Source | Label |
|---|---|---|---|---|
| 2BR house rental in Bekasi (listings) | Rp1.8 mn/month (near LRT Jatibening); Rp2.25 mn/month (Jaka Setia) | 2025 | https://www.rumah123.com/sewa/bekasi/poi/asmi-stansa/kost/ ; https://www.rumah123.com/sewa/bekasi/poi/stba-pertiwi/kost/ | [MEDIA] |
| House rent, central Bekasi (West/East Bekasi/Summarecon) | Rp45–70 mn/year (≈Rp3.75–5.8 mn/month) | undated | https://www.pinhome.id/info-area/perbandingan-biaya-sewa-rumah-di-depok-tangerang-dan-bekasi | [MEDIA] |
| House rent, outer Bekasi (Tambun, Cikarang, Babelan) | Rp6.6–30 mn/year (≈Rp0.55–2.5 mn/month) | undated | ditto | [MEDIA] |
| 2BR house rental in DKI Jakarta (average) | — | — | — | [NOT FOUND] |
| Yogyakarta 2BR (Maguwoharjo, Mlati) | Rp11–16 mn/year (≈Rp0.9–1.3 mn/month) | Aug–Sep 2026 | https://mojok.co/pojokan/kontrakan-jogja-mahal-tapi-nggak-bikin-stres/ | [MEDIA] |
| Yogyakarta: standard housing-estate house / village house | ±Rp30 mn/year / Rp8–16 mn/year | 2026 | ditto | [MEDIA] |
| Semarang (listings, number of bedrooms not stated) | Rp32–45 mn/year (Banyumanik, Ngaliyan) | 2025–2026 | https://www.rumah123.com/sewa/jawa-tengah/under-50-million/house/ | [MEDIA] |
| Payment custom | Regional areas (Yogya) usually pay a year in advance, some at least 2 years | 2026 | https://mojok.co/pojokan/kontrakan-jogja-mahal-tapi-nggak-bikin-stres/ | [MEDIA] |
| House rental in Bandung | — | — | — | [NOT FOUND] |

---

## 2. Food per person per month

| Item | Value | Year | Source | Label |
|---|---|---|---|---|
| Cooking at home, Jakarta | Rp1–1.5 mn/month | 2025–2026 | https://dealls.com/pengembangan-karir/biaya-hidup-di-jakarta | [MEDIA] |
| Warteg 3×/day, Jakarta | ±Rp1.35–1.4 mn (Rp15k/portion); Rp1.3–2 mn (Rp20–30k/portion) | 2025–2026 | https://pegadaian.co.id/artikel/inspirasi/biaya-hidup-di-jakarta | [MEDIA] |
| Example Jakarta kos worker (salary Rp7 mn) | food ±Rp1.5 mn/month | Oct 2026 | https://megapolitan.kompas.com/read/2026/10/30/09242941/bukan-sekadar-gaya-hidup-ekonom-ungkap-tekanan-finansial-pekerja-jakarta | [MEDIA] |
| Frugal Jakarta migrant (warteg rice and egg ±Rp15k) | ±Rp1.2 mn/month | 2025 | https://mojok.co/liputan/ragam/cara-bertahan-hidup-di-jakarta-modal-2-juta/ | [MEDIA] |
| Meal at a cheap restaurant (1 portion) | Jakarta Rp50k; Surabaya Rp30k; Bandung Rp25k | Dec 2026 | Numbeo (URL in section 0) | [MEDIA] |
| Meal for two at a mid-range restaurant (3 dishes) | Jakarta Rp315k; Bandung Rp250k; Surabaya Rp202.5k | Dec 2026 | Numbeo | [MEDIA] |
| Cappuccino | Jakarta ±Rp35k | Dec 2026 | Numbeo | [MEDIA] |
| Jakarta staples | rice 1 kg Rp16.8k; eggs 12 Rp34.5k; chicken fillet 1 kg Rp64.1k; milk 1 L Rp24k | Dec 2026 | Numbeo | [MEDIA] |
| DKI food poverty line | Rp591,933/capita/month (lower bound) | Mar 2025 | https://koran-jakarta.com/2025-07-25/garis-kemiskinan-jakarta-lebih-tinggi-dari-angka-nasional | [OFFICIAL] |
| Average food expenditure per capita (Susenas 2025) by province/urban-rural | table exists but contents unreadable | 2025 | https://www.bps.go.id/id/statistics-table/3/V1ZKMWVrSTNOek5ZZUZOcVZEZGFValJvV0hWalFUMDkjMw==/rata-rata-pengeluaran-per-kapita-sebulan-makanan-dan-bukan-makanan-di-daerah-perkotaan-dan-perdesaan-menurut-provinsi--rupiah-.html?year=2025 | [NOT FOUND] (figures) |
| "Lavish" pattern (frequent cafes/restaurants) per month | — | — | — | [NOT FOUND] (derived in the Proposals section) |
| Child : adult cost ratio | Modified OECD equivalence scale: first adult 1.0; additional adult 0.5; child <14 years 0.3 (for all consumption, not food specifically) | convention | https://www.oecd.org/els/soc/OECD-Note-EquivalenceScales.pdf | [ESTIMATE] (Indonesia-specific ratio [NOT FOUND]) |

---

## 3. Transport

| Item | Value | Year | Source | Label |
|---|---|---|---|---|
| TransJakarta | Rp3,500 flat; Rp2,000 at 05:00–07:00 | early 2026 | https://ekonomi.bisnis.com/read/20260106/98/1942136/lengkap-tarif-transjakarta-krl-mrt-hingga-lrt-awal-2026 | [OFFICIAL] via media |
| Planned TransJakarta fare increase | proposed Rp5,000; reported to rise in January 2027 | Nov 2025 / Sep 2026 | https://www.metrotvnews.com/read/kWDCmYyM-tarif-transjakarta-naik-januari-2027-mrt-lrt-menyusul | [MEDIA] |
| KRL Commuter Line | Rp3,000 for the first 25 km; not increased (Ministry of Transportation, Jun 2026) | 2026 | https://finance.detik.com/infrastruktur/d-8549190/tarif-krl-dipastikan-tidak-naik | [OFFICIAL] via media |
| MRT Jakarta | Rp4,000–14,000 | 2026 | https://ekonomi.bisnis.com/read/20260106/98/1942136/lengkap-tarif-transjakarta-krl-mrt-hingga-lrt-awal-2026 | [OFFICIAL] via media |
| LRT Jakarta / LRT Jabodebek | Rp5,000 / Rp5,000–20,000 | 2026 | ditto | [OFFICIAL] via media |
| Monthly public transport pass (Numbeo) | Jakarta Rp210k; Bandung Rp232k; Surabaya Rp300k | Dec 2026 | Numbeo | [MEDIA] |
| Ojol (ride-hailing motorbike) Jabodetabek (Zone II, KP 667/2022) | Rp2,650–2,750/km; minimum first 4 km Rp10,500–13,000 | 2022, still referenced in 2025 | https://ekonomi.bisnis.com/read/20250701/98/1889311/simulasi-tarif-ojol-jika-naik-8-15-cek-besarannya | [OFFICIAL] via media |
| Planned ojol fare increase | +8–15% per zone (Jun–Jul 2025; final status unconfirmed) | 2025 | https://ekonomi.bisnis.com/read/20250630/98/1889093/siap-siap-tarif-ojol-bakal-naik-8-15-kemenhub-sesuai-zona | [MEDIA] |
| Daily ojol cost per month | — | — | — | [NOT FOUND] (see Proposals) |
| Pertalite | Rp10,000/L (not rising through end of 2026) | Dec 2026 | https://www.viva.co.id/bisnis/1947615-cek-harga-bbm-pertamina-terbaru-1-desember-2026-pertamax-hingga-pertalite-masih-segini | [OFFICIAL] via media |
| Pertamax (Jabodetabek, Java-Bali) | Rp15,950/L (since 1 Aug 2026); Dec 2025 still Rp12,750 | Dec 2026 | https://katadata.co.id/berita/energi/6b0e2a3c4c161/cek-harga-bbm-nonsubsidi-dari-pertamax-hingga-pertamina-dex-per-1-desember-2026 ; https://www.cnbcindonesia.com/news/20251201093717-4-689882/daftar-harga-resmi-bbm-pertamina-dari-aceh-papua-berlaku-1-desember/amp | [OFFICIAL] via media |
| Motorbike: oil change | Rp50–200k each time (general workshops Rp75–180k) | Dec 2026 | https://moladin.com/news/ganti-oli-motor-berapa-harganya/ | [MEDIA] |
| 125cc motorbike: one year of servicing | Vario 125 ±Rp173.5k (first year); Supra X 125 ±Rp158.5k; Gear 125 labor ±Rp380k + oil | old/undated | https://kumparan.com/kumparanoto/biaya-servis-honda-vario-125-dan-150-selama-3-tahun-pemakaian-1ulSJ0iIScm | [MEDIA] |
| Motorbike: annual tax (PKB) | — | — | — | [NOT FOUND] |
| Car: sample budget (new car) | fuel Rp500k + toll Rp500k + parking Rp100k/month; tax ±Rp3.5 mn/year; insurance ±Rp4 mn/year → set aside ±Rp1.725 mn/month | 2025 | https://www.autofun.co.id/berita/3-persiapan-sebelum-beli-mobil-baru-milenial-wajib-tahu-kalau-nggak-mau-bangkrut-46529 | [MEDIA] |
| Car: all-risk insurance | Rp4–6 mn/year for a Rp250 mn car | 2025 | https://moladin.com/news/biaya-kepemilikan-mobil-kredit-cara-hitung-cicilan-asuransi-pajak-dan-tips-budgeting-aman/ | [MEDIA] |
| Car: periodic servicing | Rp300–600k/month (free service period); service savings Rp250–300k/month | 2025 | https://www.viva.co.id/otomotif/1877228-segini-biaya-pakai-honda-cr-v-sehari-hari-di-jakarta | [MEDIA] |
| Car: Jakarta parking (example) | ±Rp400k/month + rented parking space ±Rp250k/month | undated | https://mojok.co/terminal/beli-mobil-mahal-belum-lagi-hidden-cost-yang-lumayan/amp/ | [MEDIA] |

---

## 4. Utilities

| Item | Value | Year | Source | Label |
|---|---|---|---|---|
| Electricity R-1 450 VA subsidized | Rp415/kWh | Q4 2026 | https://www.metrotvnews.com/read/NA0CzpEz-daftar-lengkap-tarif-listrik-pln-akhir-oktober-2026-per-kwh | [OFFICIAL] via media |
| Electricity R-1 900 VA subsidized | Rp605/kWh | Q4 2026 | ditto | [OFFICIAL] via media |
| Electricity R-1 900 VA non-subsidized (RTM) | Rp1,352/kWh | Q4 2026 | ditto | [OFFICIAL] via media |
| Electricity R-1 1,300 VA and 2,200 VA | Rp1,444.70/kWh | Q4 2026 (unchanged since 2025) | ditto; https://ekonomi.bisnis.com/read/20250924/44/1914399/tok-tarif-listrik-oktober-desember-2025-tidak-naik | [OFFICIAL] via media |
| Electricity R-2 3,500–5,500 VA | Rp1,699.53/kWh | Q4 2026 | ditto | [OFFICIAL] via media |
| Typical electricity bill for a kos/house/apartment | — | — | — | [NOT FOUND] (calculated in Proposals) |
| Basic utilities for an 85 m² apartment (electricity, water, waste) | Jakarta Rp1.74 mn; Surabaya Rp1.35 mn; Bandung Rp760k | Dec 2026 | Numbeo | [MEDIA] |
| PAM Jaya water, simple household II | Rp4,000/m³ (0–10 m³); Rp7,500 (11–20); Rp9,500 (>20) | 2025 (Pergub 37/2024) | https://www.antaranews.com/berita/4621398/pam-jaya-perlu-tiru-layanan-kota-maju-agar-air-bisa-langsung-diminum ; https://www.bloombergtechnoz.com/detail-news/58818/tarif-air-pam-jaya-naik-mulai-januari-2025-ini-rinciannya/2 | [OFFICIAL] via media |
| PAM Jaya water, middle-class household I | Rp4,900 (0–10); Rp9,500 (11–20); Rp12,500 (>20) | 2025 | ditto | [OFFICIAL] via media |
| PAM Jaya water, middle-class household II / above middle I | Rp6,000/10,500/14,000; Rp6,825/12,500/17,500 | 2025 | ditto | [OFFICIAL] via media |
| PAM Jaya water, public housing/apartments (K III) | ±Rp21,500–21,550/m³ | 2025 | https://rm.id/baca-berita/megapolitan/252162/tarif-air-pam-jakarta-naik-71-persen-warga-rusun-protes-ngadu-ke-gubernur | [OFFICIAL] via media |
| PAM Jaya water, very simple household (Kartu Air Sehat) | Rp1,000/m³ | 2025 | https://www.cnbcindonesia.com/news/20250502131201-4-630428/pam-jaya-pasang-tarif-air-terjangkau-rp-1000-per-meter-kubik | [OFFICIAL] via media |
| Basic water needs standard | 10 m³/household/month (Ministry of Home Affairs) | 2025 | https://economy.okezone.com/read/2024/12/26/320/3098831/tarif-air-bersih-di-jakarta-naik-mulai-1-januari-2025?page=all | [OFFICIAL] via media |
| PDAM tariffs, mid-sized cities/regional | — | — | — | [NOT FOUND] |
| LPG 3 kg (base-level HET) | DKI Rp16,000/cylinder; South Tangerang Rp19,000; HET set by local governments; guaranteed not to rise in 2026 | 2026 | https://ekonomi.bisnis.com/read/20260417/44/1967483/bahlil-jamin-harga-lpg-3-kg-tak-naik | [OFFICIAL] via media |
| LPG Bright Gas 12 kg | Rp218,000/cylinder (Java, Aug 2026); outside Java Rp222–277k | 2026 | https://ekonomi.bisnis.com/read/20260815/44/1996598/pertamina-turunkan-harga-bright-gas-ini-rinciannya | [OFFICIAL] via media |
| Home internet | IndiHome 50 Mbps from Rp230k (package + OTT Rp345k); IndiHome 75 Mbps Rp270k; First Media 50 Mbps Rp229k (promo; normal Rp289k); Biznet 60 Mbps Rp175k, 100 Mbps Rp250k; MyRepublic 30/50 Mbps Rp260,850 | Dec 2025–Mar 2026 | https://teknologi.bisnis.com/read/20251204/101/1932755/perbandingan-tarif-langganan-internet-indihome-myrepublic-first-media-dan-biznet-home ; https://teknologi.bisnis.com/read/20260303/101/1957471/ada-internet-rakyat-biznet-pelanggan-pertimbangkan-kualitas-bukan-harga | [MEDIA] |
| Home internet, most users | WiFi ±Rp300k/month (APJII) | 2025 | https://katadata.co.id/digital/teknologi/6a350b4ba26a5/survei-apjii-mayoritas-warga-ri-bayar-internet-rp-100-ribu-dan-wifi-rp-300-ribu | [MEDIA] (association survey) |
| Broadband 60 Mbps+ (Numbeo) | Jakarta Rp332k; Bandung Rp327k; Surabaya Rp287k | Dec 2026 | Numbeo | [MEDIA] |
| Mobile data plan | 55.3% of users Rp50–100k/month; 32.5% < Rp50k (APJII 2026) | 2026 | https://teknologi.bisnis.com/read/20260615/101/1981016/mayoritas-pengguna-internet-seluler-ri-keluarkan-rp50000-rp100000-per-bulan | [MEDIA] |
| Phone credit spending per capita (BPS) | Rp15,285/month (urban Rp17,949; rural Rp11,372) | 2025 | https://teknologi.bisnis.com/read/20251120/101/1930282/belanja-pulsa-warga-pedesaan-dan-perkotaan-menurun-dalam-10-tahun-terakhir | [OFFICIAL] via media |
| Telecommunications spending per household | Rp220,216/month | 2025 | https://databoks.katadata.co.id/utilitas/statistik/6afbbadf5676e/rerata-pengeluaran-rumah-tangga-indonesia-untuk-telekomunikasi-pada-2025 | [OFFICIAL] via media |
| Mobile plan 10GB+ (Numbeo) | Jakarta Rp108k; Surabaya Rp111k; Bandung Rp91k | Dec 2026 | Numbeo | [MEDIA] |

---

## 5. Health

| Item | Value | Year | Source | Label |
|---|---|---|---|---|
| BPJS Kesehatan self-paying Class 1 | Rp150,000/person/month | through Dec 2026 (not yet raised) | https://finansial.bisnis.com/read/20261208/215/2027679/iuran-bpjs-kesehatan-terbaru-2026-untuk-mandiri-dan-pegawai | [OFFICIAL] via media |
| BPJS Kesehatan self-paying Class 2 | Rp100,000/person/month | through Dec 2026 | ditto | [OFFICIAL] via media |
| BPJS Kesehatan self-paying Class 3 | Rp35,000 paid by the participant (rate Rp42,000, subsidy Rp7,000) | through Dec 2026 | https://finansial.bisnis.com/read/20260308/215/1958656/6-fakta-iuran-bpjs-kesehatan-2026-tarif-kelas-iii-rp42000-per-orang | [OFFICIAL] via media |
| Note | KRIS replaces inpatient classes; the Minister of Health floated a contribution increase but there is no new Perpres as of Dec 2026 | 2025–2026 | https://www.metrotvnews.com/read/KvJCJBrw-benarkah-iuran-bpjs-kesehatan-bakal-naik-di-2026-ini-penjelasan-menkes | [MEDIA] |
| BPJS wage-earning workers | contributions based on a percentage of wages (breakdown by group in the source) | 2025 | https://finansial.bisnis.com/read/20250715/215/1893366/6-kelompok-peserta-bpjs-kesehatan-dan-besaran-iurannya-2025 | [OFFICIAL] via media |
| Private health insurance age 20–30 | Rp200–500k/month | 2026 | https://industry.co.id/read/152124/asuransi-kesehatan-terbaik-2026-perbandingan-bpjs-vs-swasta | [MEDIA] |
| Private health insurance age 31–40 | Rp400k–1 mn/month | 2026 | ditto | [MEDIA] |
| Illustration age 30, inpatient limit Rp300 mn/year, standard room | ±Rp368k/month | 2025 | https://www.babelinsight.id/cara-menghitung-premi-asuransi-kesehatan-non-bpjs | [MEDIA] |
| Average health premium (Great Eastern) | ±Rp940k (Apr 2024) → ±Rp1.09 mn (Apr 2025) | 2025 | https://www.greateasternlife.com/id/in/asuransi-individu/mengenal-asuransi/bagaimana-memulai-rencana/asuransi-kesehatan/harga-premi-asuransi-kesehatan.html | [MEDIA] |
| Industry premium increases | 30–100% in 2 years (some companies) | 2025 | https://finansial.bisnis.com/read/20250629/215/1888806/co-payment-diharap-redam-premi-asuransi-kesehatan-yang-melonjak-30-100-dalam-2-tahun | [MEDIA] |
| Co-payment (SEOJK 7/2025) | max Rp300k/outpatient claim; Rp3 mn/inpatient claim | 2025 | ditto | [OFFICIAL] via media |

---

## 6. Personal needs, household, baby, housekeeper (ART)

| Item | Value | Year | Source | Label |
|---|---|---|---|---|
| Men's haircut | Jakarta Rp67.5k; Bandung Rp55k; Surabaya Rp45k | Dec 2026 | Numbeo | [MEDIA] |
| Women's haircut (wash+cut) | Jakarta Rp215k; Surabaya Rp150k; Bandung Rp95k | Dec 2026 | Numbeo | [MEDIA] |
| Levi's 501 jeans / chain-store dress / Nike running shoes (Jakarta) | Rp1.05 mn / Rp502k / Rp1.59 mn | Dec 2026 | Numbeo | [MEDIA] |
| Cleaning service per hour | Jakarta Rp65k; Bandung Rp65k; Surabaya Rp62.5k | Dec 2026 | Numbeo | [MEDIA] |
| Per-capita spending on soap, clothing, personal items (Susenas) | publication exists ("Pengeluaran untuk Konsumsi Penduduk Indonesia Sept 2025" [Expenditure on Consumption of Indonesia's Population, Sept 2025]) but figures unreadable | 2025 | https://www.bps.go.id/id/publication/2026/05/29/057b21b35bc236c5ede9d160/pengeluaran-untuk-konsumsi-penduduk-indonesia-september-2025.html | [NOT FOUND] (figures) |
| Infant formula 0–6 months | Rp100–260k per 400 g; cheapest Rp53,100, most expensive Rp425,000 per 400 g | 2025 | https://www.popmama.com/baby/0-6-months/daftar-harga-susu-formula-dari-termurah-hingga-termahal-00-szlrt-7h0s29 | [MEDIA] |
| Full formula requirement | ±4,000 g/month (financial planner, 2021) → ±Rp1.35 mn/month at the prices of the time | 2021 | https://mojok.co/awam/tips-hemat-keluarga-baru-setelah-punya-bayi/ | [MEDIA] (old) |
| Disposable diapers | ±Rp1,700/piece; ±300 pieces/month at the start; ±Rp3.5 mn/year (≈Rp290k/month); another estimate ±Rp600k/month | 2025 | https://www.popmama.com/baby/0-6-months/perkiraan-biaya-popok-bayi-baru-lahir-hingga-usia-satu-tahun-00-szlrt-bf2d0s ; https://mojok.co/awam/tips-hemat-keluarga-baru-setelah-punya-bayi/ | [MEDIA] |
| Cloth diapers | ±Rp816k/year | 2025 | Popmama (ditto) | [MEDIA] |
| Housekeeper (ART) salary, Jabodetabek | average ±Rp2.5 mn/month (APPSI); outside Jabodetabek said to be higher when going through an agency | 2023 | https://www.cnbcindonesia.com/news/20230427111539-4-432670/gaji-art-di-jakarta-murah-meriah-kalah-sama-provinsi-ini | [MEDIA] (old) |
| Jakarta ART salary (Numbeo user comment) | ±Rp3.5 mn | undated | Numbeo Jakarta | [MEDIA] (anecdotal) |
| Babysitter (job listings) | Rp2.5–3.5 mn/month; agencies Rp2.5–5 mn | 2025–2026 | https://glints.com/id/opportunities/jobs/pengasuh-anak-balita-babysitter/d195e8da-f906-4fa4-a075-104966b747db | [MEDIA] |
| Lebaran stand-in (infal) | ART ±Rp250k/day; babysitter ±Rp300k/day | 2024 | https://www.haibunda.com/moms-life/20240325123556-76-332528/simak-bun-ini-tips-memilih-art-infal-dan-berapa-nominal-gaji-yang-layak | [MEDIA] |
| Newborn nanny/nurse Jabodetabek | Rp250–700k/day; Rp1.3–2.5 mn/week; Rp4–16 mn/30 days | Jan 2026 | https://www.cnbcindonesia.com/lifestyle/20260127100516-33-705579/mahalnya-punya-bayi-di-jakarta-jasa-nanny-newborn-rp16-juta-sebulan | [MEDIA] |
| Private full-day preschool per child | Jakarta Rp4.6 mn; Surabaya Rp5 mn; Bandung Rp1.65 mn | Dec 2026 | Numbeo | [MEDIA] |
| ART/babysitter salary in regional areas (figures) | — | — | — | [NOT FOUND] |

---

## 7. Entertainment, social, annual

| Item | Value | Year | Source | Label |
|---|---|---|---|---|
| Cinema ticket / Netflix premium / monthly gym (Jakarta) | Rp58.5k / Rp186k / Rp306k | Dec 2026 | Numbeo | [MEDIA] |
| Yogyakarta students: hanging out at cafes / recreation & entertainment | Rp153,241 / Rp149,019 per month | 2024 (SBHM UPN–BI) | https://www.detik.com/edu/perguruan-tinggi/d-7490208/survei-terbaru-mahasiswa-jogja-doyan-nongkrong-di-kafe-segini-per-bulannya | [MEDIA] |
| Middle-class lifestyle spending | 46% of respondents Rp500k–1.5 mn/month | 2025 | https://data.goodstats.id/statistic/berapa-besar-pengeluaran-gaya-hidup-publik-indonesia-XRWYd | [MEDIA] |
| Wedding gift envelope (kondangan) | commonly ±Rp50k and up (small poll); for a boss can be Rp1.5 mn; example budget ±Rp1 mn/event if 6 invitations | 2025 | https://www.hipwee.com/wedding/ragam-besaran-uang-buat-ngamplop-saat-kondangan-kalau-kamu-biasa-nyumbang-berapa/ ; https://mojok.co/liputan/catatan/dilema-isi-amplop-nikahan-fresh-graduate-di-jakarta/ ; https://momsmoney.kontan.co.id/news/berapa-uang-kado-pernikahan-yang-pantas-ini-standar-yang-paling-pas | [MEDIA] |
| Frequency of wedding invitations per year | — | — | — | [NOT FOUND] |
| Income zakat nisab | Rp7,640,144/month (Rp91.68 mn/year); rate 2.5% of gross income | 2026 (BAZNAS Chair Decree 15/2026) | https://baznas.go.id/assets/images/pustaka/pdf/Kajian_Nisab_Zakat_Pendapatan_dan_Jasa_2026.pdf ; https://www.metrotvnews.com/read/N4ECo24o-baznas-tetapkan-wajib-zakat-masyarakat-berpenghasilan-rp7640144-per-bulan | [OFFICIAL] |
| Zakat fitrah DKI | ±Rp55,000/person (single source, decree not verified) | 2026 | https://pojoksatu.id/tipstren/panduan-lengkap-cara-menghitung-zakat-fitrah-2026-sesuai-nisab-resmi-lengkap-niat-dan-doa-zakat | [MEDIA] |
| Average alms/charitable giving | — | — | — | [NOT FOUND] |
| Dedicated homecoming (mudik) fund | 79.6% of respondents set money aside, average Rp3.4 mn (KedaiKOPI) | Feb–Mar 2026 | https://rmol.id/nusantara/read/2026/03/12/700412/mayoritas-warga-tetap-mudik-meski-ekonomi-jadi-hambatan | [MEDIA] |
| Lebaran spending per family (Kadin assumption) | Rp4.125 mn (2026); Rp3.75 mn (2025) | 2025–2026 | https://ekonomi.bisnis.com/read/20260319/9/1961362/kadin-prediksi-perputaran-uang-lebaran-2026-tembus-rp148-triliun | [MEDIA] |
| Mudik trip cost per person (transport+food+lodging, excluding shopping in the hometown) | 87.6% of mudik travelers < Rp1 mn (Cyrus Network) | Apr 2026 | https://investortrust.id/national/100058/survei-cyrus-network-87-6-pemudik-habiskan-kurang-dari-rp-1-juta-untuk-mudik-lebaran | [MEDIA] |
| THR/gift hampers = largest Lebaran item, then travel costs, then new clothes | (ranking, no amounts) | Feb 2026 | https://data.goodstats.id/statistic/thr-dan-mudik-jadi-pengeluaran-terbesar-untuk-idulfitri-2026-iRxNN | [MEDIA] |
| THR amount for relatives | — | — | — | [NOT FOUND] |
| Domestic tourist spending per trip | Rp2.44 mn (2025); Rp2.31 mn (2024); shares: accommodation 21.4%, food 19.7%, transport 18.3% | 2025 | https://databoks.katadata.co.id/layanan-konsumen-kesehatan/statistik/6a02a5f97efa6/pengeluaran-wisatawan-domestik-ri-didominasi-kebutuhan-dasar-pada-2025 (BPS, Statistik Wisatawan Nusantara 2025 [Domestic Tourist Statistics 2025]) | [OFFICIAL] via media |
| Bangkok 4D3N (ticket Rp2.2 mn, lodging Rp1.2 mn, food Rp1 mn, transport Rp200k) | ±Rp5 mn/person | 2025 | https://momsmoney.kontan.co.id/news/budget-5-jutaan-bisa-liburan-ke-luar-negeri-ini-rekomendasinya-dari-klook | [MEDIA] |
| Thailand 3D2N by style | backpacker Rp3–4.5 mn; budget Rp4.5–6 mn; mid-range Rp6–8 mn; luxury > Rp10 mn | Apr 2025 | https://www.inews.id/travel/destinasi/biaya-liburan-ke-thailand-3-hari-2-malam-ini-estimasinya-dijamin-hemat/all | [MEDIA] |
| Singapore 3D2N | ±Rp5 mn (promo ticket ±Rp1 mn round trip) | 2025 | https://momsmoney.kontan.co.id/news/budget-5-jutaan-bisa-liburan-ke-luar-negeri-ini-rekomendasinya-dari-klook | [MEDIA] |
| Japan 1 week | Rp18–20 mn/person (including flight) | Mar 2025 | https://www.kitalulus.com/gaya-hidup/biaya-liburan-ke-jepang | [MEDIA] |
| Japan 5D4N from Jakarta | Rp9.6–18.2 mn/person (round-trip ticket Rp5–9 mn) | Oct 2026 | https://www.bca.co.id/id/informasi/lifestyle/2026/10/05/16/04/hendak-berlibur-ke-jepang-ini-kisaran-budget-yang-perlu-dipersiapkan | [MEDIA] |
| Average smartphone price in Indonesia (ASP, IDC) | USD 195 (2024); 2026 market predicted to fall by double digits with ASP rising | 2024–2026 | https://teknologi.bisnis.com/read/20260423/280/1968846/idc-prediksi-pasar-smartphone-indonesia-alami-penurunan-tahun-ini | [MEDIA] |
| Smartphone replacement cycle | global ±2.4 years; IDC: > 3 years | 2025–2026 | https://selular.id/2025/08/idc-pengiriman-iphone-dongkrak-pertumbuhan-pasar-smartphone-2025/ | [MEDIA] (Indonesia figure [NOT FOUND]) |
| Mainstream laptop price | ±USD 900 (≈Rp15 mn, Q1 2025, TrendForce); retail prices up 15–50% since late 2025 due to the memory crisis | 2025–2026 | https://inet.detik.com/consumer/d-8396950/peningkatan-harga-laptop-imbas-krisis-ram-diprediksi-tembus-40 ; https://inet.detik.com/consumer/d-8656704/harga-laptop-melonjak-penjualan-turun-tapi-cuan-melesat | [MEDIA] |
| Laptop replacement cycle | — | — | — | [NOT FOUND] |

---

## 8. Homeownership costs

| Item | Value | Year | Source | Label |
|---|---|---|---|---|
| Jakarta PBB-P2 (property tax) rate | 0.5% (food-production land 0.25%); NJOPTKP Rp60 mn per taxpayer (DKI Perda 1/2024) | 2025 | https://news.ddtc.co.id/berita/daerah/1809759/simak-detail-peraturan-pengurangan-dan-pemutihan-pbb-p2-di-jakarta | [OFFICIAL] via media |
| Jakarta PBB exemption | 100% for landed houses with NJOP ≤ Rp2 bn or public housing (rusun) with NJOP ≤ Rp650 mn (individual taxpayers, first home); second home 50% discount; third home onward full (Kepgub 281/2025) | 2025 | https://www.hukumonline.com/berita/a/warga-jakarta-bebas-bayar-pbb-p2--ini-syaratnya-lt686cc0eac7bf5?page=all ; https://megapolitan.kompas.com/read/2025/03/27/07014631/pramono-gratiskan-pbb-rumah-di-bawah-rp-2-miliar-tapi | [OFFICIAL] via media |
| Jakarta PBB 2026 | — | 2026 | (status of the Kepgub extension not found) | [NOT FOUND] |
| General property tax | 0.5% of assessed value | 2026 | https://www.globalpropertyguide.com/asia/indonesia | [MEDIA] |
| PBB elsewhere (rate & NJOPTKP per regency/city) | — | — | — | [NOT FOUND] |
| Home maintenance fund | 1–2% of home value/year (financial planner); other source 1–3% | 2025–2026 | https://infobanknews.com/punya-rumah-sendiri-segini-dana-perawatan-yang-wajib-disiapkan-tiap-tahun ; https://www.bloombergtechnoz.com/detail-news/101714/jangan-kaget-ada-7-biaya-tersembunyi-usai-beli-rumah/2 | [MEDIA] |
| Apartment IPL (service charge) | generally Rp7–20k/m²/month (OCBC); other source Rp10–50k/m² | Jul 2025 | https://www.ocbc.id/id/article/2025/07/18/segini-biaya-ipl-yang-wajib-kamu-bayar-jika-tinggal-di-apartemen | [MEDIA] |
| Apartment sinking fund | ±10–15% of IPL, or flat Rp100–200k/month | undated | https://www.pinhome.id/blog/sinking-fund-apartemen/ | [MEDIA] |
| Light / medium / heavy renovation–new build (contract price, including standard materials) | Rp1.5–2.5 mn/m² / Rp2.5–3.5 mn/m² / Rp3.5–5 mn/m² | Sep 2025 | https://www.brighton.co.id/about/articles-all/menghitung-biaya-renovasi-rumah | [MEDIA] |
| Renovation 1 → 2 floors (full contract) | Rp2.5–4 mn/m² | Apr 2026 | https://mamikos.com/info/cara-menghitung-biaya-renovasi-rumah-1-lantai-menjadi-2-lantai-gnr/ | [MEDIA] |
| Contract labor only | Rp1–2 mn/m² | 2025 | https://pegadaian.co.id/artikel/keuangan/estimasi-biaya-renovasi-rumah | [MEDIA] |
| Rental income tax / income tax on property sale (individual) | rent: final income tax 10% of gross (GPG calls it 10% "VAT", 20% for non-residents); sale: 5% of transfer value (GPG; the PP 34/2016 rate is now 2.5% — not verified in this session) | 2026 | https://www.globalpropertyguide.com/asia/indonesia | [MEDIA] (needs verification) |

---

## 9. Property prices 2025–2026

### 9a. Apartments

| Item | Value | Year | Source | Label |
|---|---|---|---|---|
| Average asking price of Jakarta apartments | ±Rp36 mn/m² (Q3 2026); Rp35.9 mn/m² (Q3 2025); Rp35.77 mn/m² (Q1 2025) | 2025–2026 | https://realestateasia.com/indonesian/node/514609955 ; https://realestateasia.com/residential/news/why-jakarta-submarkets-recorded-varied-apartment-price-movements-in-q3 | [MEDIA] (Colliers) |
| By Jakarta area (Q3 2025) | CBD Rp53.44 mn; South Jakarta Rp40.74 mn; West Jakarta Rp28.36 mn; North Jakarta Rp27.12 mn; East Jakarta Rp22.05 mn per m² | Q3 2025 | https://www.globalpropertyguide.com/asia/indonesia (quoting Colliers) | [MEDIA] |
| Jakarta lower-middle apartments | ±Rp20 mn/m² (JLL; example 36 m² ≈ Rp720 mn) | late 2025 | https://megapolitan.kompas.com/read/2026/10/30/09242941/bukan-sekadar-gaya-hidup-ekonom-ungkap-tekanan-finansial-pekerja-jakarta | [MEDIA] |
| Class segments | lower-middle ±Rp20 mn/m²; upper-middle Rp30–40 mn/m²; luxury Rp40–60 mn/m² | 2025 | https://ekonomi.bisnis.com/read/20250814/47/1902366/pasar-apartemen-masih-loyo-semester-i2025-meski-ada-ppn-dtp | [MEDIA] |
| 2BR Greater Jakarta outskirts (listings) | Summarecon Bekasi 42 m² Rp390–435 mn; Treepark BSD Rp650 mn; Pamulang 46 m² Rp799 mn; Cibubur Rp899 mn–1 bn; Cikarang 66 m² Rp900 mn | 2025–2026 | https://www.rumah123.com/jual/jawa-barat/2-kamar-tidur/apartemen/ ; https://www.rumah123.com/jual/tangerang-selatan/2-kamar-tidur/apartemen/ | [MEDIA] (asking prices) |
| Apartment purchase price per m² center / outside center (Numbeo) | Jakarta Rp51.7 mn / Rp27.1 mn; Surabaya Rp28.0 mn / Rp18.1 mn; Bandung Rp15.1 mn / Rp14.0 mn | Dec 2026 | Numbeo | [MEDIA] |
| Surabaya/Bandung apartment prices (consultants) | — | — | — | [NOT FOUND] |
| Subsidized rusun on Java (outside Jakarta's buffer cities) | cap Rp11–12.5 mn/m² (Central Java & DIY Rp12 mn/m²); Jabodetabek highest in Central Jakarta, unit max Rp652.5 mn | 2026 | https://industri.kontan.co.id/news/batas-harga-rusun-subsidi-2026-resmi-ditetapkan-cek-rinciannya ; https://katadata.co.id/amp/berita/industri/69f1c66fc2513/harga-rusun-subsidi-jakarta-dan-sekitarnya-resmi-diatur-tertinggi-rp-652-5-juta | [OFFICIAL] via media |
| New apartment supply in Jakarta | ±2,200 units (2025, −50% from 2024); stock ±233k units; Q1 2026 only 192 units (±10% of the ±2,000-unit 2026 target) | 2025–2026 | https://www.globalpropertyguide.com/asia/indonesia ; https://www.thejakartapost.com/business/2026/01/12/jakartas-apartment-supply-sees-steep-decline-in-2025 | [MEDIA] |
| Apartment purchases with a mortgage (KPR) | 47% (as of 7 Oct 2026) | 2026 | https://investortrust.id/business/118632/47-pembelian-apartemen-masih-andalkan-kpr | [MEDIA] |

### 9b. Landed houses — center vs outskirts (Rumah123 Flash Report, median asking price, August 2026)

| City | Median (all sizes) | yoy change | Notes by size | Source | Label |
|---|---|---|---|---|---|
| South Jakarta | Rp9.5 bn | 0.0% | Jagakarsa 151–250 m²: Rp2.9 bn; South Jakarta houses ≤60 m² median Rp1.1 bn (+29.4% yoy, July 2026 data) | https://www.rumah123.com/en/data-properti/flash-report-jakarta-selatan-august-2026/ ; https://www.industry.co.id/read/153485/harga-rumah-nasional-hanya-naik-11-pasar-properti-sekunder-makin-terbelah-pada-semester-i-2026 | [MEDIA] |
| East Jakarta | Rp2.7 bn | +1.9% | Duren Sawit >250 m²: Rp5.5 bn | https://www.rumah123.com/en/data-properti/flash-report-jakarta-timur-august-2026/ | [MEDIA] |
| Tangerang | Rp2.5 bn | 0.0% | Gading Serpong 91–150 m²: Rp2.5 bn | https://www.rumah123.com/en/data-properti/flash-report-tangerang-august-2026/ | [MEDIA] |
| Depok | Rp1.5 bn | +25.0% | Cinere >250 m²: Rp5.9 bn | https://www.rumah123.com/en/data-properti/flash-report-depok-august-2026/ | [MEDIA] |
| Bogor | Rp1.5 bn | +5.8% | Sentul City >250 m²: Rp7.475 bn | https://www.rumah123.com/en/data-properti/flash-report-bogor-august-2026/ | [MEDIA] |
| Bekasi | Rp1.3 bn (from Rp1.219 bn) | +6.6% | Harapan Indah 91–150 m²: Rp1.35 bn | https://www.rumah123.com/en/data-properti/flash-report-bekasi-august-2026/ | [MEDIA] |
| Bandung | Rp2.5 bn | +0.4% | Bandung Kota >250 m²: Rp6.95 bn | https://www.rumah123.com/en/data-properti/flash-report-bandung-august-2026/ | [MEDIA] |
| Semarang | Rp1.7 bn | +6.2% | Tembalang 91–150 m²: Rp1.4 bn | https://www.rumah123.com/en/data-properti/flash-report-semarang-august-2026/ | [MEDIA] |
| Yogyakarta | — | — | 61–90 m²: median Rp1.1 bn (+28.4%) | https://www.industry.co.id/read/153485/harga-rumah-nasional-hanya-naik-11-pasar-properti-sekunder-makin-terbelah-pada-semester-i-2026 | [MEDIA] |
| Surabaya, Bandung/Surabaya outskirts (Bandung Regency, Sidoarjo, Gresik) | — | — | — | — | [NOT FOUND] |

Note: the "all sizes" median is heavily influenced by the composition of listings (South Jakarta is dominated by large houses), so it cannot be used directly as the price of the same house.

| Other item | Value | Year | Source | Label |
|---|---|---|---|---|
| Houses ≤60 m² (new/listing): Bekasi vs Tangerang | Rp565 mn vs Rp850 mn; 61–90 m²: Rp935 mn vs Rp1.4 bn | 2025 | https://www.detik.com/properti/berita/d-8051084/harga-rumah-di-bekasi-lebih-murah-dari-tangerang-ini-lokasi-paling-dilirik | [MEDIA] |
| Second-hand houses ≤60 m²: Bogor / Bekasi / Depok | Rp500 mn / Rp575 mn / Rp600 mn | Aug 2025 | https://www.detik.com/properti/berita/d-8262598/3-wilayah-di-jabodetabek-yang-paling-diincar-pembeli-rumah-bekas | [MEDIA] |
| Land price per m² (Cushman & Wakefield) | Jakarta Rp15.97 mn; Tangerang Rp14.97 mn; Bekasi Rp10.88 mn; Bogor-Depok Rp8.80 mn | Q4 2024 | https://www.detik.com/properti/berita/d-7761094/tanah-di-jakarta-makin-mahal-nyaris-rp-16-juta-meter | [MEDIA] |
| FLPP subsidized house (price cap) | Java outside Jabodetabek & Sumatra Rp166 mn; Jabodetabek Rp185 mn; not raised in 2025; Kepmen PKP 1722/2026 reportedly does not raise the cap | 2025–2026 | https://ekonomi.bisnis.com/read/20250610/47/1883709/daftar-harga-rumah-subsidi-2025-lengkap-dengan-syarat-dan-tips-lolos-kpr ; https://blog.itera.ac.id/syarat-kpr-subsidi-dp-1-2026-dan-simulasi-cicilan-lengkap/ | [OFFICIAL] via media |
| FLPP: interest rate, tenor, income cap | 5% fixed (stays even if the BI rate rises); tenor extended up to 30 years (Mar 2026; one source says 40 years); Jabodetabek salary cap Rp12 mn (single) / Rp14 mn (married) | 2025–2026 | https://www.metrotvnews.com/play/kqYCdwOx-menteri-pkp-pastikan-bunga-kpr-subsidi-tetap-5-meski-bi-rate-naik ; https://ekonomi.bisnis.com/read/20250425/47/1872020/pemerintah-tetapkan-batasan-gaji-rp14-juta-sudah-bisa-beli-rumah-subsidi | [OFFICIAL] via media |
| FLPP realization | 278,868 units (2025, Rp34.64 tn); quota 2026 & 2027: 350k units | 2025–2026 | https://ekonomi.bisnis.com/read/20261203/47/2026541/kuota-kpr-flpp-2027-direncanakan-tetap-350000-unit | [OFFICIAL] via media |

### 9c. Second-hand vs new houses

| Item | Value | Year | Source | Label |
|---|---|---|---|---|
| Second-hand vs new house discount (national, %) | — | — | — | [NOT FOUND] |
| Example case | second-hand 420 m² Rp2.2 bn vs new 90 m² Rp2.1 bn in the same area | 2025–2026 | https://industri.kontan.co.id/news/makin-sulit-beli-rumah-baru-saatnya-lirik-rumah-seken | [MEDIA] (anecdotal) |
| Secondary house prices vs inflation | national RPI +0.9% yoy (Jul 2026) vs inflation 2.9%; below inflation for 16 consecutive months since Apr 2025 | 2026 | https://www.industry.co.id/read/154897/harga-rumah-sekunder-kalah-dari-inflasi-minat-pembeli-mulai-geser-ke-pusat-kota | [MEDIA] |
| Auction houses | 20–30% below market (unverified claim) | — | (Google document with no credibility) | [NOT FOUND] |

### 9d. Price growth, yield, vacancy

| Item | Value | Year | Source | Label |
|---|---|---|---|---|
| IHPR (BI, primary market) | +0.58% yoy, index 111.02 (Q3 2026); +0.69% (Q2 2026); +0.62% (Q1 2026); 2025: +1.07% (Q1), +0.90% (Q2), +0.84% (Q3), +0.83% (Q4) | 2025–2026 | https://www.bi.go.id/id/publikasi/ruang-media/news-release/Pages/sp_2824426.aspx ; https://www.globalpropertyguide.com/asia/indonesia | [OFFICIAL] |
| Primary house sales | −8.43% yoy (Q3 2026); −25.67% (Q1 2026) | 2026 | https://investortrust.id/business/121851/penjualan-rumah-primer-anjlok-8-43-semua-segmen-terkoreksi | [OFFICIAL] via media |
| Real house prices | down ±3.18% in real terms (Q1 2026); index 2018=100 → 110.6 (nominal +10.6% in 8 years, real ±−10%) | 2026 | https://www.globalpropertyguide.com/asia/indonesia | [MEDIA] |
| Jakarta apartment price growth | +0.3% (2025) vs +1.3% (2024); +0.8% yoy Q3 2025; projected +1–2% through 2027 | 2025–2026 | https://realestateasia.com/residential/news/apartment-prices-in-jakarta-increase-1-2-2027 | [MEDIA] (Colliers) |
| Jakarta apartment rental yield (Colliers) | ±4% (stable for 3 years); CBD 4.3%; East Jakarta 3.1% (2022) → 3.4% (2024) | 2024–2025 | https://www.globalpropertyguide.com/asia/indonesia | [MEDIA] |
| Gross apartment yield (GPG, asking-price basis) | national 8.22% (Q3 2026); Jakarta average 10.57% (range 4.80–12.02%); Surabaya 8.96%; Tangerang 8.60%; South Tangerang 7.59%; net ±1.5–2 points lower | 2025–2026 | https://www.globalpropertyguide.com/asia/indonesia/rental-yields | [MEDIA] |
| 1BR yield (GPG, Jun 2025) | Jakarta 5.42%; South Tangerang 6.74%; Surabaya 7.12%; Tangerang 4.80% | 2025 | https://www.globalpropertyguide.com/asia/indonesia/buying-guide | [MEDIA] |
| Landed house yield | — | — | — | [NOT FOUND] (derived in Proposals) |
| Jakarta serviced apartment occupancy | 55–65% (2025); 61% (Q3 2026) | 2025–2026 | https://realestateasia.com/indonesian/node/514608522 | [MEDIA] |
| Vacancy rate of strata apartments / house rentals | — | — | — | [NOT FOUND] |

---

## 10. Property risks

| Item | Value | Year | Source | Label |
|---|---|---|---|---|
| Latest stalled-project case | LRT City (Adhi Commuter Properti): ±2,400 consumers left hanging, refund demand letters, third PKPU lawsuit in H1 2026 | Jul 2026 | https://ekonomi.bisnis.com/read/20260727/47/1991381/lrt-city-mangkrak-konsumen-tuntut-refund-dan-layangkan-somasi ; https://afu.id/hukum-kriminal/apartemen-lrt-city-mangkrak-2400-konsumen-terjebak-ketidakpastian-serah-terima-unit | [MEDIA] |
| Older case | 45 Antasari (PT Prospek Duta Sukses): PKPU, ±210 buyers rejected the settlement; claim Rp164 bn | 2022 | https://finance.detik.com/properti/d-5909390/sengkarut-proyek-apartemen-45-antasari | [MEDIA] |
| Project delays | several projects targeted for Q4 2025 delayed; Q1 2026 only ±10% of target units completed (Colliers: "timeline slipping") | 2025–2026 | https://www.globalpropertyguide.com/asia/indonesia | [MEDIA] |
| Market behavior | consumers increasingly selective because of widespread stalled projects; ready-stock units outperform pre-sale (inden) | 2026 | https://ekonomi.bisnis.com/read/20260108/47/1942683/konsumen-makin-selektif-beli-apartemen-gegara-banyak-yang-mangkrak | [MEDIA] |
| National frequency of stalled projects/property PKPU, YLKI complaints | — | — | — | [NOT FOUND] |
| Flood-prone RW in Jakarta | 206 RW (BPBD DKI, mostly East & South Jakarta) | Dec 2026 | https://rmol.id/read/2026/12/13/731712/waspada-206-rw-di-jakarta-rawan-banjir-kiriman | [OFFICIAL] via media |
| Area inundated in one event | 119 RT; 2.63 km² of 661.5 km² (≈0.4% of Jakarta's area) | 20 Feb 2026 | https://rri.co.id/jakarta/regional/2198183/banjir-meluas-119-rt-di-jakarta-terendam | [OFFICIAL] via media |
| Flooded houses in Jabodetabek | 2022: ±45k houses, 223k people (BNPB); 2021: Bekasi = 77% of flooded houses across Jabodetabek | 2021–2022 | https://news.detik.com/berita/d-7807285/data-dan-fakta-banjir-jabodetabek ; https://perpustakaan.dpr.go.id/epaper/index/popup/id/20024 | [OFFICIAL] via media (old) |
| Jabodetabek flood losses March 2025 | ±Rp1.69 tn within a few days | 2025 | https://lestari.kompas.com/read/2025/03/28/090000486/hanya-beberapa-hari-banjir-jabodetabek-sebabkan-kerugian-rp-1-69-triliun | [MEDIA] |
| Repair cost per house | Bappenas assumption: Rp20 mn/unit (damaged + furniture), Rp5 mn (lightly damaged) | ±2020 (no clear date) | https://tirto.id/kerugian-akibat-banjir-jakarta-bisa-mencapai-144-220-miliar-cEtp | [OFFICIAL] via media (old, assumption) |
| Share of Jabodetabek houses in flood-prone zones | — | — | — | [NOT FOUND] |
| BI rate | rose from 4.75% to 5.75% (May–Jun 2026), then 6% (Nov 2026) | 2026 | https://finansial.bisnis.com/read/20261126/90/2024736/bi-rate-naik-ke-6-cicilan-kpr-ikut-naik-hitung-untung-rugi-pindah-ke-bank-lain | [OFFICIAL] via media |
| Average mortgage (KPR) rate (BI survey) | 7.42% (Q4 2025 & Q1 2026, before tightening) | 2026 | https://www.globalpropertyguide.com/asia/indonesia | [OFFICIAL] via media |
| Floating mortgage rate | BCA 11%; other banks up to 13.5% | Nov 2026 | https://finansial.bisnis.com/read/20261125/90/2024398/bunga-kpr-floating-november-2026-bca-11-bank-lain-hingga-135 | [MEDIA] |
| Mortgage takeover: costs | old bank penalty 1–7% of remaining principal (commonly 2–3%); new bank provision 1–3% (BCA/Mandiri ±1%); admin Rp0.5–1.5 mn; appraisal ±Rp1.5 mn (BCA); example remaining principal Rp600 mn, penalty 2.5% → total ±Rp31.1 mn | 2025–2026 | https://www.ocbc.id/id/article/2025/11/28/cara-take-over-kpr-ke-bank-lain-proses-biaya-dan-keuntungannya ; https://www.rumah123.com/refinancing/pindah-kpr/ ; https://www.industry.co.id/read/160480/masa-bunga-fixed-kpr-habis-cicilan-melonjak-take-over-atau-bertahan | [MEDIA] |
| Takeover promos | BCA 75% provision discount + admin waived (until 31 Dec 2026); BRI from 3% fixed for 1 year (ended Jul 2026) | 2026 | https://www.bca.co.id/id/individu/produk/pinjaman/kpr/kpr-takeover ; https://www.metrotvnews.com/read/N9nCyr78-bri-tawarkan-program-kpr-take-over-dengan-bunga-mulai-3-00-persen-dan-fasilitas-top-up | [MEDIA] |
| Sharia mortgage: margin | BSI KPR Sejahtera (subsidized) fixed margin 5% until paid off; BSI expo promo from 2.75% (Jul 2026); Muamalat margin | 2026 | https://keuangan.kontan.co.id/news/bsi-tawarkan-kpr-special-margin-275-di-danantara-housing-expo-2026 | [MEDIA]; regular non-subsidized sharia mortgage margin & Muamalat [NOT FOUND] |
| BSI sharia mortgage outstanding | Rp69.98 tn (Dec 2025, +23.14% yoy) | 2025 | https://keuangan.kontan.co.id/news/kpr-syariah-tetap-melaju-kencang-di-tengah-tren-suku-bunga-rendah | [MEDIA] |

---

## Proposed simulation parameters

All figures below are **[ESTIMATE]** in rupiah per month, 2026 prices, derived from the tables in sections 0–10. The basis of each derivation is given briefly in the last column. Conventions:
- **hemat** (frugal) = kos with shared bathroom / public transport / cooking at home; **nyaman** (comfortable) = AC kos or decent rented house / motorbike + occasional ojol; **mewah** (lavish) = apartment or mid-range house / car / frequent eating out.
- Figures are per **adult** unless stated "per household (RT)".
- The kota_menengah/daerah ratio to Jakarta is derived from Numbeo (cheap meal Rp25–30k vs Rp50k; costs excluding rent 0.86–0.92×) and SBH 2022 (Cilacap Rp5.37 mn vs Jakarta Rp14.88 mn ≈ 0.36× per household).

### A. Monthly items × city tier × lifestyle

| Item | jakarta hemat | jakarta nyaman | jakarta mewah | kota_menengah hemat | kota_menengah nyaman | kota_menengah mewah | daerah hemat | daerah nyaman | daerah mewah | Basis |
|---|---|---|---|---|---|---|---|---|---|---|
| Single housing (rent) | 900,000 (kos, shared bathroom) | 1,800,000 (AC kos, private bathroom) | 4,500,000 (studio) | 650,000 | 1,300,000 | 3,000,000 | 450,000 | 1,000,000 | 2,000,000 | Sec. 1a–1b: Jakarta kos Rp0.8–1 mn / Rp1.6–2 mn; Bandung Rp0.55–1 mn / Rp1.5–1.9 mn; Solo/Purwokerto; Numbeo 1BR outside center Jakarta Rp3.8 mn, center Rp6.4 mn; studios almost nonexistent in regional areas → replaced by a small furnished house |
| Family housing (rent, per household) | 2,000,000 (outer-area 2BR house rental) | 3,500,000 (decent 2BR house / outer-area 2BR) | 8,000,000 (mid-range 3BR house) | 1,200,000 | 2,000,000 | 4,000,000 | 800,000 | 1,200,000 | 2,500,000 | Bekasi 2BR Rp1.8–2.25 mn; central Bekasi Rp3.75–5.8 mn; Numbeo 3BR outside center Jakarta Rp8.7 mn, Bandung Rp4.9 mn; Yogya 2BR Rp0.9–1.3 mn, housing estate Rp2.5 mn, village Rp0.7–1.3 mn |
| Adult food | 1,400,000 | 2,500,000 | 5,000,000 | 1,100,000 | 1,900,000 | 3,500,000 | 850,000 | 1,400,000 | 2,500,000 | Sec. 2: warteg/home cooking Rp1.2–1.5 mn; lavish ≈ 2× comfortable (mid-range restaurant Rp315k/2 people); kota_menengah ≈ 0.75×, daerah ≈ 0.55× |
| Child food (multiplier × adult food) | 0.3 (age 0–1, excluding formula) / 0.5 (age 2–12) / 0.8 (age 13–17) | same | same | same | same | same | same | same | same | OECD scale (child 0.3 for all consumption); raised for school-age children's food. Indonesia-specific ratio [NOT FOUND] |
| Transport per adult | 400,000 (KRL/TJ + occasional ojol) | 750,000 (motorbike + ojol) | 3,500,000 (car, excluding installments) | 300,000 | 500,000 | 2,300,000 | 250,000 (motorbike) | 400,000 | 1,700,000 | Monthly pass Rp210–300k; TJ Rp3.5k, KRL Rp3k; motorbike ±650 km/month × Pertalite Rp10k ÷ 45 km/L ≈ Rp145k + service/tax ±Rp50–100k; car Rp1.725 mn (Autofun 2025) adjusted for Pertamax rising to Rp15,950 + Jakarta parking Rp400–650k |
| Daily ojol (alternative to transport) | 1,300,000 | 1,300,000 | 1,300,000 | 1,000,000 | 1,000,000 | 1,000,000 | 600,000 | 600,000 | 600,000 | 22 days × 2 trips × ±8 km × Rp2,700/km + app fees; Zone I is cheaper |
| Electricity (per household; single in kos: 0 if included, or 200,000 for AC kos) | 200,000 (900–1,300 VA, ±130 kWh) | 450,000 (2,200 VA, ±300 kWh) | 1,200,000 (3,500 VA+, ±700 kWh) | 170,000 | 380,000 | 1,000,000 | 120,000 | 300,000 | 800,000 | Same tariff nationally (Rp605 subsidized, Rp1,352–1,699.53 non-subsidized); differences between cities come from AC usage |
| Water (per household) | 70,000 | 140,000 | 300,000 | 50,000 | 100,000 | 200,000 | 30,000 | 60,000 | 120,000 | PAM Jaya simple II 15 m³ ≈ Rp77.5k; middle-class I 20 m³ ≈ Rp144k; apartment Rp21.5k/m³; regional PDAM [NOT FOUND] |
| Gas (per household) | 80,000 (LPG 3 kg ×4) | 220,000 (12 kg ×1) | 300,000 | 75,000 | 220,000 | 280,000 | 70,000 | 150,000 | 250,000 | HET 3 kg DKI Rp16k (retail higher); Bright Gas 12 kg Rp218k (Java) |
| Home internet (per household) | 0 (phone data) | 250,000 | 400,000 | 0 | 230,000 | 350,000 | 0 | 200,000 | 300,000 | 50–100 Mbps plans Rp175–345k; APJII majority Rp300k |
| Phone credit/data per person | 60,000 | 110,000 | 250,000 | 60,000 | 100,000 | 200,000 | 50,000 | 80,000 | 150,000 | APJII 2026: 55% Rp50–100k; Numbeo 10GB+ Rp91–111k |
| BPJS Kesehatan per person (self-paying) | 35,000 (Class 3) | 100,000 (Class 2) | 150,000 (Class 1) | same | same | same | same | same | same | National rates, not raised through Dec 2026 |
| Private health insurance per person | 0 | 0 | 450,000 (age 25–30) / 750,000 (age 31–40) | 0 | 0 | same | 0 | 0 | same | industry.co.id 2026: Rp200–500k (20–30), Rp400k–1 mn (31–40); premiums rise ±10–15%/year |
| Personal & household needs (soap, toiletries, haircuts, cleaning) per person | 200,000 | 400,000 | 1,000,000 | 160,000 | 320,000 | 800,000 | 120,000 | 250,000 | 600,000 | Susenas figures [NOT FOUND]; scaled from Numbeo haircut prices (Rp45–215k) |
| Clothing per person (monthly average) | 100,000 | 250,000 | 800,000 | 80,000 | 200,000 | 600,000 | 60,000 | 150,000 | 400,000 | Numbeo Jakarta: jeans Rp1.05 mn, dress Rp502k, shoes Rp1.59 mn; frugal ±Rp1.2 mn/year |
| Baby 0–2 years: formula | 300,000 (breast milk + supplement) | 900,000 | 2,000,000 | same | same | same | 250,000 | 700,000 | 1,500,000 | Rp100–260k/400 g; ±4 kg/month if fully formula-fed |
| Baby 0–2 years: diapers | 300,000 | 450,000 | 700,000 | 300,000 | 400,000 | 600,000 | 250,000 | 350,000 | 500,000 | Rp1,700/piece; ±Rp290–600k/month |
| Housekeeper (ART) (per household, if employed) | 2,800,000 | 3,200,000 | 4,000,000 | 2,000,000 | 2,500,000 | 3,200,000 | 1,300,000 | 1,700,000 | 2,200,000 | Jabodetabek average Rp2.5 mn (2023) + wage inflation; regional ART/babysitter [NOT FOUND] |
| Babysitter (per child) | 3,000,000 | 3,800,000 | 5,000,000 | 2,500,000 | 3,000,000 | 4,000,000 | 1,700,000 | 2,200,000 | 3,000,000 | Job listings Rp2.5–3.5 mn; agencies Rp2.5–5 mn; newborn nanny Rp4–16 mn (first 3 months, optional) |
| Entertainment/hanging out per person | 200,000 | 700,000 | 2,500,000 | 150,000 | 500,000 | 1,800,000 | 100,000 | 300,000 | 1,000,000 | Yogya students cafe + entertainment ±Rp300k; 46% of middle class Rp0.5–1.5 mn; cinema Rp58.5k, gym Rp306k |
| Wedding gifts (kondangan) (monthly average) | 85,000 (Rp100k × 10/year) | 250,000 (Rp250k × 12/year) | 940,000 (Rp750k × 15/year) | 70,000 | 200,000 | 750,000 | 60,000 | 170,000 | 600,000 | Envelope Rp50k–Rp1.5 mn; frequency [NOT FOUND], assumed 10–15 invitations/year |
| Income zakat | 2.5% of gross salary if ≥ Rp7,640,144/month | same | same | same | same | same | same | same | same | BAZNAS 2026 [OFFICIAL] |
| Alms/charitable giving (% of income) | 1% | 2% | 2.5% | same | same | same | same | same | same | [NOT FOUND], assumption |

### B. Annual items (rupiah per occurrence/year; divide by 12 for monthly)

| Item | hemat | nyaman | mewah | City multiplier (jakarta / kota_menengah / daerah) | Basis |
|---|---|---|---|---|---|
| Mudik & Lebaran per migrant family (tickets, gifts, THR for relatives, clothes) | 3,500,000 | 7,000,000 | 15,000,000 | 1.0 / 0.85 / 0.5 (native regional residents often do not travel far) | Average mudik fund Rp3.4 mn (KedaiKOPI 2026); Lebaran spending Rp4.125 mn/family (Kadin 2026); transport < Rp1 mn/person (87.6%) |
| Zakat fitrah per person | 50,000 | 55,000 | 55,000 | 1.0 / 0.9 / 0.85 | DKI ±Rp55k (not verified) |
| Domestic vacation per person per trip | 1,500,000 | 2,500,000 | 6,000,000 | 1.0 / 1.0 / 0.9 | BPS: Rp2.44 mn per trip (2025) |
| Domestic vacation frequency per year | 0–1 | 1 | 2 | — | assumption |
| Southeast Asia overseas vacation per person per trip | 4,500,000 | 7,000,000 | 15,000,000 | +Rp0.5–1 mn ticket from outside Jakarta | Bangkok 4D3N ±Rp5 mn; Thailand 3D2N Rp3–>10 mn |
| Japan vacation per person per trip | 15,000,000 | 20,000,000 | 35,000,000 | same | Rp18–20 mn/week (2025); 5D4N Rp9.6–18.2 mn (2026) |
| Overseas trip frequency per year | 0 | 0.5 | 1–2 | — | assumption |
| Phone replacement (price / cycle) | 2,500,000 / 3.5 yrs | 5,000,000 / 3 yrs | 18,000,000 / 2 yrs | same | ASP USD 195 (2024) + 2026 increase; cycle 2.4–3+ years |
| Laptop replacement (price / cycle) | 7,000,000 / 5 yrs | 13,000,000 / 4 yrs | 28,000,000 / 3 yrs | same | mainstream ±Rp15 mn (2025), prices up 15–50% in 2026; cycle [NOT FOUND] |
| Motorbike tax (PKB) | 250,000 | 300,000 | — | same | official figure [NOT FOUND]; assumes 110–125 cc motorbike |

### C. Property prices (2026, rupiah per unit; outskirts = Bodetabek / regencies around the city)

| Type | jakarta (center) | jakarta outskirts (Bodetabek) | kota_menengah center | kota_menengah outskirts | daerah | Basis |
|---|---|---|---|---|---|---|
| FLPP subsidized house (building area ±21–36 m²) | — (not available) | 185,000,000 | — | 166,000,000 | 166,000,000 | 2025 price cap, not raised in 2026 [OFFICIAL]; 5% fixed rate, 1% down payment, tenor ≤30 years |
| Small landed house (building area ≤60 m²) | 1,100,000,000 | 600,000,000 | 550,000,000 | 350,000,000 | 250,000,000 | South Jakarta ≤60 m² Rp1.1 bn; Bekasi Rp565 mn, Tangerang Rp850 mn, second-hand Bodetabek Rp500–600 mn; kota_menengah & daerah derived from land price differences (center:outskirts ≈1.5–1.8×) |
| Mid-sized landed house (building area 91–150 m²) | 3,000,000,000 | 1,400,000,000 | 1,800,000,000 | 1,100,000,000 | 800,000,000 | Jagakarsa 151–250 m² Rp2.9 bn; Harapan Indah 91–150 m² Rp1.35 bn; Gading Serpong Rp2.5 bn; Tembalang Rp1.4 bn |
| Studio apartment (±24 m²) | 600,000,000 (±Rp25 mn/m²) | 270,000,000 (±Rp11 mn/m²) | 380,000,000 (±Rp16 mn/m²) | 300,000,000 | — (thin market) | Colliers Jakarta Rp36 mn/m² average, East Jakarta Rp22 mn; JLL lower-middle Rp20 mn; Bekasi 2BR 42 m² Rp390–435 mn (≈Rp9–10 mn/m²); Numbeo Bandung Rp14–15 mn/m², Surabaya Rp18–28 mn/m² |
| 2BR apartment (±45 m²) | 1,100,000,000 | 500,000,000 | 720,000,000 | 550,000,000 | — | ditto; Bodetabek 2BR listings Rp390 mn–1 bn |
| Second-hand house (multiplier × equivalent new price) | 0.85 | 0.85 | 0.85 | 0.85 | 0.85 | National discount [NOT FOUND]; assumes 15% + budget renovation Rp1.5–2.5 mn/m² for 30–50% of the area |
| Center ÷ outskirts multiplier | houses 2.0; land 1.5–1.8; apartments 2.2 | — | 1.6 | — | — | East Jakarta Rp2.7 bn ÷ Bekasi Rp1.3 bn = 2.08; South Jakarta ≤60 m² Rp1.1 bn ÷ Bekasi Rp565 mn = 1.95; land Jakarta Rp15.97 mn ÷ Bodebek Rp8.8–10.9 mn = 1.47–1.81; Bandung/Surabaya [NOT FOUND] → 1.6 |

### D. Ownership costs, yields, and annual risk probabilities

| Parameter | Proposed value | Basis |
|---|---|---|
| Effective PBB on Jakarta landed house | 0% if NJOP ≤ Rp2 bn (first home); otherwise 0.5% × (NJOP − Rp60 mn); NJOP ≈ 60–80% of market price | DKI Perda 1/2024, Kepgub 281/2025; NJOP/market ratio is an assumption |
| Effective PBB on Jakarta apartment | 0% if NJOP ≤ Rp650 mn; otherwise 0.5% × NJOP | ditto |
| Effective PBB in kota_menengah / daerah | 0.1–0.2% × market price/year | max rate 0.5% (GPG); regional NJOPTKP & NJOP [NOT FOUND] |
| Landed house maintenance | 1.0% of building+house value/year (frugal 0.7%, lavish 1.5%) | financial planners 1–2% (other sources up to 3%) |
| Apartment interior maintenance | 0.5% of unit value/year (structure covered by IPL) | assumption |
| Apartment IPL | Rp12,000/m²/month (mid-range); Rp8,000 (lower-middle); Rp25,000 (upper) + sinking fund 12% of IPL | OCBC Rp7–20k/m²; Pinhome 10–15% |
| Renovation | Rp2,000,000/m² light; Rp3,000,000/m² medium; Rp4,500,000/m² heavy/rebuild | Brighton Sep 2025, Mamikos Apr 2026 |
| Nominal landed house price growth | +1.0%/year (Bodetabek +2–3%, core Jakarta +0.5%) | IHPR +0.58–0.9%; RPI +0.9%; Bekasi/Depok +2.3% (Jul 2026) |
| Nominal apartment price growth | +0.5%/year | Colliers +0.3% (2025), +0.8% yoy Q3 2025 |
| General inflation for comparison | 2.9%/year | national inflation Jul 2026 (Rumah123) |
| Gross apartment rental yield | 5.0% (central Jakarta 4.0%; outskirts 6.0%) | Colliers ±4%; GPG 1BR Jakarta 5.42%, South Tangerang 6.74%; GPG aggregate 8–10% considered too high (asking-price basis) |
| Gross landed house rental yield | 3.5% (outskirts 4.5%) | central Bekasi Rp45–70 mn/year ÷ median Rp1.3 bn = 3.5–5.4% |
| Net yield | gross − 1.75 points | GPG: net 1.5–2 points below gross |
| Rental vacancy | house rental 1 month/year (8%); apartment 2 months/year (17%); kos 10% | serviced apartment occupancy 55–65%; strata & house rentals [NOT FOUND] |
| Rental tax | 10% final on gross rent | GPG (needs verification) |
| Flood probability: house in a flood-prone zone (Jabodetabek) | 25%/year | 206 flood-prone RW in Jakarta; Bekasi 77% of flooded houses in 2021 |
| Flood probability: average Jabodetabek house | 4%/year; kota_menengah 2%; daerah 2% | ±45k flooded houses in 2022 versus millions of Jabodetabek houses; official percentage [NOT FOUND] |
| Cost per flood event | light Rp6 mn (probability 70%); severe Rp25 mn (30%) | Bappenas assumption Rp5 mn / Rp20 mn (±2020) + inflation |
| Pre-sale (inden) project: handover delay > 12 months | 25% per apartment project; 10% per landed house project | Colliers: 2026 completions only ±10% in Q1, many Q4 2025 projects delayed |
| Pre-sale (inden) project: stalled/failed handover (partial refund, PKPU) | 3%/apartment project (≈1%/year over a 3-year pre-sale); 1%/landed house project | LRT City case (2,400 consumers), 45 Antasari; national frequency [NOT FOUND] |
| Fund recovery if stalled | 40–60% after 3–5 years | assumption; protracted PKPU cases |
| Conventional mortgage (KPR) rate | promo fixed 6.5–7.5% for 2–3 years, then floating 11–13% | BI survey 7.42% (Q1 2026); BCA floating 11%, other banks 13.5% (Nov 2026) |
| FLPP subsidized KPR | 5% fixed, 1% down payment, tenor 20–30 years | [OFFICIAL] |
| Sharia mortgage (fixed margin) | 8–10%/year equivalent (non-subsidized); 5% for the subsidized scheme | BSI subsidized 5%; promo 2.75%; regular margin [NOT FOUND] → assumed above conventional fixed rate |
| Mortgage takeover cost | 2.5% of remaining principal (penalty) + 1% of new ceiling (provision) + Rp3 mn (admin, appraisal) | OCBC, Rumah123, BCA, industry.co.id |
| Sudden home repair fund (beyond maintenance) | 5%/year probability of an event costing Rp5–10 mn | Akurat: home emergency fund Rp5–10 mn; probability is an assumption |
