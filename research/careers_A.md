# Career Research A: Computer Science, Medicine, Accounting, Civil Engineering

Compiled 2026-12-16 for the life simulation engine (ages 18–40, 1 turn = 1 year).

**Label legend:**
- **official** = regulations, government/BPS/Ministry of Health/Ministry of Finance data, or official documents from universities/professional organizations (including those quoted by media when the figures come from an official document).
- **estimate** = recruiter surveys, salary aggregators (Levels.fyi, NodeFlair, Jobstreet, Payscale, Wageindicator), career portal articles (Dealls, Glints, KantorKu), job postings, media coverage, or **my own derived calculations** (marked "calculation"). 
- **anecdote** = individual accounts on forums. Reddit (r/indonesia, r/finansial) **cannot be accessed** from this machine (HTTP 403 via the crawler, and the reddit.com domain is blocked for WebSearch), so anecdotes are taken from the Alomedika doctors' forum.
- **model assumption** = figures proposed for the simulation, not from a source. Used only in the "Proposed simulation parameters" tables.

All salaries are in Rupiah per month, gross, unless stated otherwise. "mn" = million.

**Data quality warning:** Michael Page, Robert Walters, and Kelly Services do not publish freely readable 2025/2026 tables for these four fields (only PDF reports gated behind a form). The only Michael Page figures that could be accessed are from the 2020 edition. Many per-level salary figures come from career portals (Dealls, KantorKu, Glints) whose methodology is not explained, so all of them are labelled **estimate**.

---

## 0. Cross-major data (macro context)

| Indicator | Figure | Year | Label | Source |
|---|---|---|---|---|
| National average worker wage | Rp3.33 mn (up 1.94% from Rp3.27 mn) | Aug 2025 | official | https://www.bps.go.id/id/pressrelease/2025/11/05/2479 ; https://ekonomi.bisnis.com/read/20251105/12/1926390/bps-rata-rata-upah-buruh-rp333-juta-per-agustus-2025 |
| Average worker wage, D-IV/S1/S2/S3 graduates | Rp4.80 mn (men Rp5.68 mn, women Rp4.03 mn) | Aug 2025 | official (quoted by media) | https://data.goodstats.id/statistic/rata-rata-upah-buruh-menurut-tingkat-pendidikan-per-agustus-2025-ML0Zn ; https://wartaekonomi.co.id/read589369/rata-rata-rp480-juta-per-bulan-buruh-berpendidikan-tinggi-dapat-gaji-lebih-besar-dua-kali-lipat-ketimbang-lulusan-sd |
| DKI Jakarta provincial minimum wage (UMP) | 2025: Rp5,396,761; 2026: Rp5,729,876 (+6.17%), highest of 38 provinces | 2026 | official | https://ekonomi.bisnis.com/read/20251224/12/1939424/sah-ump-dki-jakarta-2026-naik-617-tembus-rp572-juta |
| Civil servant (PNS) base salary (PP 5/2024) | IIIa Rp2,785,700–4,575,200; IIIb Rp2,903,600–4,768,800; IIId Rp3,154,400–5,180,700; IVa Rp3,287,800–5,399,900 | in force 2024–2026 | official | https://katadata.co.id/berita/nasional/daftar-gaji-pns-2024-berdasar-pp-nomor-5-ini-besaran-tiap-golongan/65b9b8cfa279e ; https://luk.tsipil.ugm.ac.id/atur/PP5-2024GajiPNS.pdf |
| Status of civil servant (PNS) base salary increase | no increase since 2024 (as of July 2026) | 2026 | estimate (media coverage) | https://www.cnbcindonesia.com/news/20260722211057-4-753072/2-tahun-gaji-pns-tak-naik-bagaimana-pada-2027 |
| Median salary of bachelor's graduates (2025 tracer study, class of 2024) | ITB Rp8.3 mn; UI Rp7.5 mn; UGM Rp6 mn | 2025 | official, university (quoted by media) | https://kumparan.com/kumparannews/segini-gaji-lulusan-ui-itb-dan-ugm-di-tracer-study-2025-27W9WZk7aTe |
| Working in own field (2025 tracer study) | UGM 83.7%; UI 77.7%; ITB 69% | 2025 | official, university (quoted by media) | https://kumparan.com/kumparannews/segini-gaji-lulusan-ui-itb-dan-ugm-di-tracer-study-2025-27W9WZk7aTe |
| Wait time for first job | UI: 64% found a job within 1–3 mo (bachelor's & vocational, N=2,511); UGM: average 2.9 mo, health cluster 1.9 mo; 91.61% <6 mo | 2025 | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf ; https://www.babelinsight.id/data-terbaru-91-61-lulusan-s1-d4-ugm-cepat-dapat-kerja-di-tahun-2026 ; https://alumni.ugm.ac.id/wp-content/uploads/sites/293/2026/02/Laporan-Tahunan-Tracer-Study-2025-1.pdf |
| Median salary of UI graduates by faculty (bachelor's & vocational) | FK (Medicine) Rp10 mn (n=3, not representative); FT (Engineering) Rp8 mn; FEB (Economics and Business) Rp9 mn; Fasilkom (Computer Science) Rp9 mn; UI overall Rp7.5 mn | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Median wait time of UI graduates by faculty | FT 3 mo; FEB 1 mo; Fasilkom 2 mo (2023: FT 2, FEB 1, Fasilkom 1) | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| UI graduates whose job is "very closely" related to their field of study | FT 31.9%; FEB 47.9%; Fasilkom 57.5%; UI overall 36.4% (plus UI "closely" related: 20.1%) | 2025 tracer study | official, university (read from PDF chart) | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| State-owned enterprise (BUMN) fresh graduate salary | Pertamina 7–9 mn; Telkom 6–8 mn; PLN 6–8.5 mn; Mandiri/BNI 5–7 mn; WIKA 5.5–7.5 mn; civil servant (PNS) IIIa (ministry) 4–6 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| Private-sector fresh graduate salary | Gojek/Tokopedia 6–8.5 mn; Shopee/Grab 6–9 mn; Unilever/P&G 7–10 mn; Astra 5.5–8 mn; PwC 6–8.5 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| Rupiah exchange rate (for USD conversion) | ±Rp17,938/USD (15 Oct 2026) | 2026 | estimate (media) | https://economy.okezone.com/read/2026/10/18/320/3248629/segini-kisaran-gaji-kerja-remote-luar-negeri?page=all |

---

## 1. COMPUTER SCIENCE / INFORMATICS ENGINEERING

### 1.1 Tuition (bachelor's, 8 semesters / 4 years)

| Item | Figure | Year | Label | Source |
|---|---|---|---|---|
| UGM Computer Science, UKT (tuition) SNBP/SNBT per semester | Group 1–2: Rp0; Group 3 Rp2.5 mn; Group 4 Rp5 mn; Group 5 Rp7.5 mn; Group 6 Rp10 mn (BKT Rp14.667 mn) | academic year 2026/2027 | official (UGM table quoted by media) | https://kabar24.bisnis.com/read/20260609/15/1979471/rincian-biaya-masuk-kuliah-ptn-2026-ugm-ui-dan-itb |
| ITB (STEI), UKT SNBP/SNBT per semester | UKT-1 Rp0.5 mn; UKT-2 Rp1 mn; UKT-3 Rp4.5 mn; UKT-4 Rp6.5 mn; UKT-5 Rp8.5 mn; UKT-6 Rp10.5 mn; UKT-7 Rp12.5 mn | 2026 | official (quoted by media) | https://kabar24.bisnis.com/read/20260609/15/1979471/rincian-biaya-masuk-kuliah-ptn-2026-ugm-ui-dan-itb |
| ITB, IPI (entrance fee) via the Independent Selection (Seleksi Mandiri) route | IPI-1 Rp55 mn; IPI-2 Rp65 mn; IPI-3 Rp75 mn; IPI-4 Rp85 mn. International-class Informatics: UKT Rp29 mn/sem + IPI Rp50 mn | 2026 | official (quoted by media) | https://kabar24.bisnis.com/read/20260609/15/1979471/rincian-biaya-masuk-kuliah-ptn-2026-ugm-ui-dan-itb |
| UI Computer Science, UKT SIMAK (independent) | UKT 3 Rp2 mn up to UKT 9 Rp14.6 mn per semester; IPI group 3 Rp60.8 mn, group 4 Rp80 mn | 2025 | official (quoted by media) | https://pojoksatu.id/edugov/hasil-simak-ui-2025-diumumkan-ini-rincian-biaya-kuliah-ukt-dan-ipi-seluruh-jurusan |
| Mid-range private university (PTS): BINUS @Malang Computer Science | tuition Rp128.8 mn + DP3 Rp18 mn = total Rp146.8 mn (unclear whether this is the total for the whole degree; needs confirmation with BINUS). The BINUS page blocks crawlers; figure taken from a search-result snippet | academic year 2025/2026 | official, university (not fully verified) | https://binus.ac.id/malang/?p=13008 |
| **Total tuition through graduation (excluding living costs)** | PTN national route: Rp0–100 mn (UKT×8). PTN independent: UI ±Rp77–197 mn; ITB ±Rp59–185 mn. Mid-range PTS: ±Rp150 mn | 2025–2026 | estimate (calculation from the rows above) | see rows above |
| Duration | 4 years (8 semesters) normal | – | official (bachelor's degree structure) | – |

### 1.2 Wait time and field match

| Item | Figure | Year | Label | Source |
|---|---|---|---|---|
| Median wait time, Fasilkom UI | 2 months (2023: 1; 2024: 2) | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Wait time of ITS Computer Engineering graduates | 2.62 months; 67.31% earn Rp5–10 mn (65 respondents) | 2024 tracer study | official, university | https://www.its.ac.id/komputer/wp-content/uploads/sites/28/2025/08/laporan-tracer-study-dtkomp-2024.pdf |
| Fasilkom UI: job "very closely" related to field | 57.5% | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Percentage working in their field, Informatics ITB/UGM specifically | not found | – | – | – |

### 1.3 Salary by stage

**Starting salary from tracer studies (strongest):**

| Item | Figure | Year | Label | Source |
|---|---|---|---|---|
| Median salary of Fasilkom UI graduates | Rp9 mn; 50.6% ≥Rp9 mn; 32.7% Rp7–9 mn; 14.4% Rp5–7 mn | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Median salary, Informatics Engineering ITB | Rp11.04 mn; median annual bonus Rp20 mn (44 respondents). Media describe the respondents as "class of 2018", so they have probably already worked 1–3 years | 2025 tracer study | official, university (quoted by media) | https://inikata.co.id/daftar-gaji-lulusan-itb-angkatan-2018-prodi-ini-tertinggi-dan-paling-banyak-dicari-2026 |
| Median salary of master's graduates, Fasilkom UI | Rp13 mn | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Fresh grad Informatics Engineering (general, national) | Rp6–8.5 mn; Computer Science Rp6–9 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |

**Salary by level (market):**

| Level (approximate experience) | Figure | Year | Label | Source |
|---|---|---|---|---|
| Junior (0–2 yr) | median Rp7.5 mn (NodeFlair) | 2025 | estimate | https://www.binar.co.id/blog/gaji-developer-di-indonesia |
| Mid (±3 yr) | median Rp9 mn (NodeFlair) | 2025 | estimate | https://www.binar.co.id/blog/gaji-developer-di-indonesia |
| Senior (±5 yr) | median Rp12.5 mn; 90th percentile Rp24 mn (NodeFlair) | 2025 | estimate | https://www.binar.co.id/blog/gaji-developer-di-indonesia |
| Lead (±8–10 yr) | median Rp12.5 mn; 90th percentile Rp25 mn (NodeFlair; lead median = senior, probably a copy error) | 2025 | estimate | https://www.binar.co.id/blog/gaji-developer-di-indonesia |
| Software Engineer, all levels | Jobstreet: typical Rp8.5 mn; NodeFlair (Aug 2026): median Rp9 mn, range Rp4.25–20 mn | 2026 | estimate | https://www.binar.co.id/blog/gaji-developer-di-indonesia |
| Junior / Mid / Senior / Lead / EM | Rp5–8 mn / 8–15 mn / 15–30+ mn / 20–35 mn / 25–50 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-programmer |
| Head of Engineering / VP Engineering (15+ yr) | ±Rp120 mn / ±Rp150 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-programmer |
| Total compensation (salary + bonus + stock), Indonesia | median Rp19.5 mn/mo (Rp234.1 mn/yr); P25 Rp145.8 mn/yr (±12.2 mn/mo); P75 Rp361.4 mn/yr (±30.1 mn/mo); P90 Rp517.2 mn/yr (±43.1 mn/mo); 289 data points | Dec 2026 | estimate (user-submitted data, skewed toward large companies) | https://www.levels.fyi/t/software-engineer/locations/indonesia |

**By type of employer:**

| Employer | Figure | Year | Label | Source |
|---|---|---|---|---|
| Unicorn/big tech (median total compensation/year) | Grab Rp670.8 mn (±55.9 mn/mo); ByteDance Rp406.7 mn; Gojek Tech Rp336.4 mn; Tokopedia Rp291.9 mn; Traveloka Rp291.5 mn | Dec 2026 | estimate | https://www.levels.fyi/t/software-engineer/locations/indonesia |
| Startup/tech, fresh grad | Gojek/Tokopedia Rp6–8.5 mn; Shopee/Grab Rp6–9 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| State-owned enterprise (BUMN), fresh grad | Telkom Rp6–8 mn; PLN Rp6–8.5 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| Civil servant (PNS) (bachelor's, grade IIIa) | base salary Rp2.79–4.58 mn + performance allowance (depends on agency); career portals estimate a total of Rp4–6 mn for ministry fresh grads | 2024–2026 | official (base salary) / estimate (total) | https://katadata.co.id/berita/nasional/daftar-gaji-pns-2024-berdasar-pp-nomor-5-ini-besaran-tiap-golongan/65b9b8cfa279e ; https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| SMEs / small companies in the regions | no specific data found; see Yogyakarta/Makassar in the Jakarta vs regions rows | – | – | – |
| Local freelance | beginners Rp3–5 mn/mo; experienced Rp10–50+ mn/mo; contract Rp10–20+ mn; junior part-time Rp3–6 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-programmer |
| Overseas freelance/remote | Upwork profile rates for software developers USD10–100/hour (±Rp179k–1.79 mn/hour); ML engineer USD50–200/hour | 2026 | estimate | https://economy.okezone.com/read/2026/10/18/320/3248629/segini-kisaran-gaji-kerja-remote-luar-negeri?page=all |
| Full-time remote for foreign companies | average USD50,146/yr (±Rp75 mn/mo at Rp17,938); senior USD69,110/yr. Self-reported data from candidates on the Arc platform, not representative | 2026 | estimate | https://arc.dev/remote-developer-salary/indonesia |

**Jakarta vs regions:**

| Item | Figure | Year | Label | Source |
|---|---|---|---|---|
| Programmer salary range by city | Jakarta Rp8–35 mn; Bandung Rp7–25 mn; Surabaya Rp6–20 mn; Semarang Rp5–10 mn; Yogyakarta Rp4–8 mn; Medan Rp4.5–10 mn; Makassar Rp4–9 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-programmer |
| Median total compensation by city (Levels.fyi) | Tangerang Rp215.8 mn/yr; Jakarta Rp177.0 mn/yr; Bandung Rp137.6 mn/yr | Dec 2026 | estimate | https://www.levels.fyi/t/software-engineer/locations/indonesia |

### 1.4 Typical career paths

| Path | Level sequence | Time to move up | Label | Source |
|---|---|---|---|---|
| Individual contributor | Intern → Junior → Mid → Senior → Staff/Principal | Junior ±0–2 yr, mid ±2–5 yr, senior ±5+ yr (from the experience labels in the salary sources) | estimate | https://dealls.com/pengembangan-karir/gaji-programmer ; https://www.binar.co.id/blog/gaji-developer-di-indonesia |
| Management | Senior → Lead → Engineering Manager → Head of Eng → VP Eng | official time-to-promotion data not found | – | – |
| Remote work for overseas employers | usually senior + English; tax still owed in Indonesia (PPh 24 for foreign tax credit) | 2026 | estimate | https://economy.okezone.com/read/2026/10/18/320/3248629/segini-kisaran-gaji-kerja-remote-luar-negeri?page=all |

### 1.5 Risks

| Risk | Data | Year | Label | Source |
|---|---|---|---|---|
| Tech layoffs 2025 | ±1,000 startup/tech employees in Indonesia laid off Jan–May 2025 (global >90 thousand); eFishery reportedly cut ±98% of 1,500 employees | 2025 | estimate (RationalFX data via media) | https://katadata.co.id/amp/digital/startup/6830297de1567/90-ribu-karyawan-startup-dan-perusahaan-teknologi-di-phk-sejak-awal-2025/ |
| Tokopedia/TikTok Shop layoffs | ±420 employees within 2 months since July 2025; ByteDance's Indonesian e-commerce business ±5,000 people, half the previous year | 2025 | estimate (media) | https://teknologi.bisnis.com/read/20250825/266/1905404/idea-sebut-phk-tiktok-tokopedia-imbas-penyesuaian-dan-perubahan-model-operasi |
| List of companies with layoffs | 72 companies carried out layoffs through April 2025 (cross-sector) | 2025 | estimate (media) | https://teknologi.bisnis.com/read/20250420/266/1870333/daftar-72-perusahaan-yang-melakukan-phk-sepanjang-2025 |
| Annual layoff rate per IT worker | not found | – | – | – |
| AI exposure | an Anthropic report quoted by media: computer programmer is the occupation with the highest AI exposure (74.5% of tasks) | 2026 | estimate (media) | https://www.cnbcindonesia.com/tech/20260317142501-37-719828/10-pekerjaan-ini-paling-gampang-diganti-ai-harus-siap-ganti-profesi/amp |
| AI and junior openings (global) | Stanford AI Index 2026: developer employment for ages 22–25 down nearly 20% from the 2024 peak (US data). No Indonesia-specific data found | 2026 | estimate | https://resources.rework.com/id/news/ai-jobs-skills/stanford-ai-index-2026-workforce-restructure-chro |
| Working hours / burnout | no Indonesian survey data found | – | – | – |

### 1.6 Side income / self-employment

| Form | Estimated income | Year | Label | Source |
|---|---|---|---|---|
| Local project freelance | beginners Rp3–5 mn/mo; experienced Rp10–50+ mn/mo | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-programmer |
| International freelance (Upwork) | USD10–100/hour (profile rates, not guaranteed income) | 2026 | estimate | https://economy.okezone.com/read/2026/10/18/320/3248629/segini-kisaran-gaji-kerja-remote-luar-negeri?page=all |
| Own software house/startup | no income data found | – | – | – |

### 1.7 Job market conditions 2025–2026

- Startup funding has tightened since 2022 and startups are pushed to chase profit; layoffs continued in 2025 (Tokopedia/TikTok, eFishery). **estimate (media)**, https://katadata.co.id/amp/digital/startup/6830297de1567/90-ribu-karyawan-startup-dan-perusahaan-teknologi-di-phk-sejak-awal-2025/ ; https://teknologi.bisnis.com/read/20260707/84/1986164/nasib-unicorn-tokopedia-bukalapak-cs-dahulu-dipuji-kini-berubah-drastis
- Junior openings still exist on Jobstreet/Indeed/Glints, but many postings ask for 1–3 years of experience (observation of job-posting pages, 2026). **estimate**.
- Fasilkom UI graduates are still absorbed quickly (median wait time 2 months) and earn above the UI average (2025). **official, university**, https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf
- Aggregate national IT job-posting data for 2025–2026 (rising/falling) **not found**.
- Conclusion: the market is **split**. Graduates of top universities still find jobs quickly, while the junior layer at startups is narrower than in 2021–2022. This is interpretation, not data.

### 1.8 Proposed simulation parameters: Computer Science

Salary ranges are taken from the labelled rows above. Minimum time in role, promotion probability, and layoff risk are **model assumptions**.

| Level | Monthly salary Jakarta (Rp mn) | Monthly salary regions (Rp mn) | Minimum time before promotion (yr) | Promotion probability per year (after minimum time) | Layoff risk per year |
|---|---|---|---|---|---|
| Junior Engineer | 6–10 | 4–7 | 2 | 35% | startup 8%, corporate/MNC 3%, BUMN 1%, civil servant (PNS) 0% |
| Mid Engineer | 9–18 | 6–12 | 2 | 25% | startup 8%, corporate 3%, BUMN 1%, PNS 0% |
| Senior Engineer | 15–35 | 10–20 | 3 | 15% | startup 6%, corporate 3%, BUMN 1%, PNS 0% |
| Lead / Engineering Manager | 25–50 | 15–30 | 3 | 8% | startup 6%, corporate 3% |
| Head / VP Engineering | 60–150 | rare | – | – | startup 10% (vulnerable position during restructuring) |
| Unicorn/big tech (multiplier) | ×1.5–2.5 of the corporate figure at the same level (basis: Levels.fyi median for Grab/Gojek/Tokopedia vs national median) | – | – | – | – |
| Overseas remote | 30–80 | same (location-independent) | – | chance of getting in 5–10%/yr if senior and good English | 10% (contracts are easily terminated) |
| Civil servant, PNS (computer officer, grade IIIa→IIIb→IIIc…) | 6–10 total (base salary + performance allowance; estimate) | 5–8 | 4 per grade | 80% regular promotion every 4 yr | 0% |
| Freelance | 3–50 (wide variation) | 3–30 | – | – | random income, no layoffs |

Entry requirements for each path (model assumption, distilled from the sources above):
- **Startup/unicorn:** bachelor's degree (a top university raises the odds), coding test; the chance of passing is lower when the market is weak (2023–2026).
- **Corporate/MNC/bank:** bachelor's degree, adequate GPA, often via a management trainee (MT)/IT Development Program.
- **BUMN:** bachelor's degree, pass the BUMN Joint Recruitment (Rekrutmen Bersama BUMN), age usually ≤25–27 for fresh grads.
- **Civil servant (PNS):** pass civil-service hiring (CPNS) (SKD + SKB); limited openings each year.
- **Overseas remote:** senior level at minimum, portfolio, English.
- **Freelance/self-employment:** no formal requirements; needs a client network.

---

## 2. MEDICINE (GENERAL PRACTITIONER AND SPECIALIST PATH)

### 2.1 Stages, duration, and cost

**Duration by stage:**

| Stage | Duration | Year | Label | Source |
|---|---|---|---|---|
| Preclinical (S.Ked) | 3.5–4 years | 2025–2026 | estimate (career portal) | https://dealls.com/pengembangan-karir/kuliah-kedokteran-berapa-tahun |
| Clinical rotation (koas) (clinical clerkship, professional stage) | 1.5–2 years; can run over if rotations are repeated | 2025–2026 | estimate | https://dealls.com/pengembangan-karir/kuliah-kedokteran-berapa-tahun |
| National medical competency exam (UKMPPD) | ±0.5 year of preparation/waiting; resits are usually every ±3 months after a failure; ±1,000 medical-school graduates cannot yet practise because they have not passed the competency exam | 2025–2026 | estimate / official (Minister of Health statement via media) | https://dealls.com/pengembangan-karir/kuliah-kedokteran-berapa-tahun ; https://industri.kontan.co.id/news/terancam-kekurangan-dokter-menkes-ungkap-1000-lulusan-fk-belum-bisa-praktik |
| Long-time retakers | The Ministry of Higher Education (Kemdiktisaintek) granted a fee-free discretion for retakers whose professional study exceeds 5 years, allowed to sit the UKMPPD until Dec 2025 | Jun 2025 | official | https://kemdiktisaintek.go.id/news/article/komitmen-kemdiktisaintek-bagi-lulusan-pendidikan-kedokteran-yang-berkualitas-solusi-yang-adil-akuntabel-dan-berbasis-regulasi |
| Internship (internsip) | 1 year | 2025–2026 | official/estimate | https://dealls.com/pengembangan-karir/kuliah-kedokteran-berapa-tahun |
| **Total from high school → general practitioner authorized to practise independently** | 7.5 years in the smooth scenario; reality 7–8 years | 2025–2026 | estimate | https://dealls.com/pengembangan-karir/kuliah-kedokteran-berapa-tahun |
| Specialist residency (PPDS) | Internal Medicine/Paediatrics ±4–5 yr; General Surgery/Orthopaedics ±5–6 yr; Neurosurgery/Cardiology ≥6 yr. Total from high school → specialist ±12–14 yr | 2025–2026 | estimate | https://dealls.com/pengembangan-karir/kuliah-kedokteran-berapa-tahun |

**Cost of general-practitioner education:**

| Item | Figure | Year | Label | Source |
|---|---|---|---|---|
| UGM Medicine, UKT SNBP/SNBT per semester | Group 1–2 Rp0; Group 3 Rp6.175 mn; Group 4 Rp12.35 mn; Group 5 Rp18.525 mn; Group 6 Rp24.7 mn (BKT Rp35.145 mn) | academic year 2026/2027 | official (UGM table quoted by media) | https://kabar24.bisnis.com/read/20260609/15/1979471/rincian-biaya-masuk-kuliah-ptn-2026-ugm-ui-dan-itb |
| UGM Medicine independent route | IPI Rp50 mn; UKT "superior without subsidy" Rp30 mn/sem (IPI and UKT can be subsidized 25–100%) | 2025 | official (quoted by media) | https://www.idntimes.com/life/education/biaya-kuliah-jalur-mandiri-ugm-2025-c1c2-01-wdyz2-q4g1kf |
| UI Medical Education, UKT (SIMAK) | UKT 3 Rp2 mn up to UKT 11 Rp20 mn per semester | 2025 | official (quoted by media) | https://pojoksatu.id/edugov/hasil-simak-ui-2025-diumumkan-ini-rincian-biaya-kuliah-ukt-dan-ipi-seluruh-jurusan |
| UI Medical Education, IPI (SIMAK) | group 3 Rp122.87 mn; group 4 Rp161.67 mn | 2025 | official (quoted by media) | https://pojoksatu.id/edugov/hasil-simak-ui-2025-diumumkan-ini-rincian-biaya-kuliah-ukt-dan-ipi-seluruh-jurusan |
| PTS: FK Trisakti, entrance fee (one-time SPP payment) | Rank I Rp300 mn; II Rp325 mn; III Rp350 mn | academic year 2025/2026 | estimate (third-party site, check with the university) | https://harga.web.id/biaya-kuliah-fakultas-kedokteran-universitas-trisakti-usakti-t-a-20162017.info |
| PTS in general | entrance fee for medicine at well-known PTS Rp150–500 mn; SPP Rp10–20 mn/semester | 2025 | estimate (financial media) | https://www.cermati.com/artikel/biaya-sekolah-dokter |
| Clinical rotation (koas) fees | at some universities included in UKT; at others a separate Rp20–50 mn/year | 2025–2026 | estimate | https://dealls.com/pengembangan-karir/biaya-kuliah-kedokteran |
| UKMPPD registration fee | not found | – | – | – |
| **Total through to doctor (excluding living costs)** | PTN national route: Rp0 up to ±Rp300 mn (UGM's highest UKT ×12 semesters of preclinical+professional, if the professional-stage UKT is the same; the professional-stage UKT was not found separately). PTN independent UI: ±Rp123–162 mn IPI + UKT up to Rp240 mn. PTS: ±Rp300–600 mn | 2025–2026 | estimate (calculation) | rows above |

**Internship (internsip):**

| Item | Figure | Year | Label | Source |
|---|---|---|---|---|
| Internship living-cost allowance (BBH) per month | Remote/border/island areas (DTPK) Rp6,499,575; Maluku/NTT/Papua Rp3,999,574; Kalimantan/Sulawesi Rp3,727,034; Sumatra & NTB (non-capital) Rp3,498,800; Sumatra/NTB provincial capitals Rp3,241,200; Java & Bali Rp3,241,200 | in force since 2023 | official | https://kemkes.go.id/id/kemenkes-evaluasi-besaran-bantuan-biaya-hidup-dokter-internsip |
| 2026 internship improvements | BBH Rp3–6.5 mn; max 40 working hours/week; BPJS Health & BPJS Employment; local-government allowances and hospital service fees still differ between regions | May 2026 | official (Ministry of Health statement via media) | https://rri.co.id/kesehatan/2398514/menkes-ubah-aturan-kerja-dokter-internship ; https://kemkes.go.id/eng/tata-kelola-internsip-dokter-diperbaiki-perkuat-perlindungan-dan-kesejahteraan-peserta |

**Specialist residency (PPDS):**

| Item | Figure | Year | Label | Source |
|---|---|---|---|---|
| University-based PPDS, example Unpad | Surgery: BPP Rp26 mn/semester + IPI Rp30 mn; Child Health: BPP Rp21 mn/semester + IPI Rp25 mn (academic year not stated) | ±2024–2025 | estimate (media) | https://www.idntimes.com/life/education/biaya-ppds-di-unpad-00-hprr8-qqw73k |
| University-based PPDS, total cost for 5–6 yr surgery | ±Rp290–340 mn (BPP Rp26 mn × 10–12 semesters + IPI) excluding living costs | – | estimate (calculation) | rows above |
| Hospital-based PPDS, 2024 cohort | no tuition; hospital-employee status; BBH Rp5 mn (LPDP) → junior Rp7.5 mn, senior Rp10 mn per month | 2024–2025 | official | https://www.kemkes.go.id/id/ppds-jalur-hospital-based-resmi-dibuka-kuliah-gratis-hingga-bantuan-biaya-hidup-perbulan ; https://health.detik.com/berita-detikhealth/d-8082044/menkes-pastikan-calon-dokter-spesialis-hospital-based-digaji-segini-besarannya |
| Hospital-based participant contribution | Rp2 mn/semester (surgical), Rp1.5 mn/semester (non-surgical) | Sep 2026 | estimate (media) | https://disway.id/read/965799/disway.id |
| Hospital-based capacity | cohort 1: 52 participants/semester at 6 hospitals; then 25 new programs opened (priority for doctors from 3T regions) | 2024–2026 | official | https://www.kemkes.go.id/id/ppds-jalur-hospital-based-resmi-dibuka-kuliah-gratis-hingga-bantuan-biaya-hidup-perbulan ; https://www.kemkes.go.id/id/pemerintah-buka-25-prodi-dokter-spesialis-hospital-based-prioritas-untuk-dokter-di-daerah-3t |
| Specialist output and shortage | output ±2,700 specialists/year; 2025 need 81,118 vs available 53,407 (short 27,711); 59% of specialists in Java | 2025 | official | https://www.kemkes.go.id/id/indonesia-butuh-percepatan-dokter-spesialis-untuk-pemerataan-layanan-kesehatan ; https://kms.kemkes.go.id/contents/1753773521691-FinalBlueprintPengelolaanSumberDayaManusiaKesehatanSDMKcompressed.pdf |
| Origin of PPDS participants | 67% from Java-Bali; Kalimantan 2%; Eastern Indonesia 1% | 2024 | official | https://www.kemkes.go.id/id/ppds-jalur-hospital-based-resmi-dibuka-kuliah-gratis-hingga-bantuan-biaya-hidup-perbulan |
| PPDS selection pass ratio | not found | – | – | – |

### 2.2 Wait time and field match

| Item | Figure | Year | Label | Source |
|---|---|---|---|---|
| Median wait time of FK UI professional-programme graduates | 1 month (2023: 2; 2024: 1); 80.2% of UI professional graduates got a job within 1–3 months | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Wait time, UGM health cluster | average 1.9 months | 2025 tracer study | official, university (quoted by media) | https://www.babelinsight.id/data-terbaru-91-61-lulusan-s1-d4-ugm-cepat-dapat-kerja-di-tahun-2026 |
| Field match | practically ~100% (licensed profession); "very closely" data for FK UI at bachelor's level: 100% (n=3) | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| General-practitioner shortage vs surplus | Ministry of Health: 171,310 general practitioners vs need of 205,219 (short 33,909) in 2025; ±12,000 graduates/yr from 117 medical schools; projected shortage of 93,200 by 2032. IDI (Indonesian Medical Association) warns of "intellectual unemployment of doctors" 5–10 yr ahead; the government only hires 10–18% of medical-school graduates (year of the IDI statement unclear) | 2025–2026 | official (Ministry of Health) / estimate (IDI via media) | https://kms.kemkes.go.id/contents/1753773521691-FinalBlueprintPengelolaanSumberDayaManusiaKesehatanSDMKcompressed.pdf ; https://ekonomi.bisnis.com/read/20260608/12/1979301/menkes-ri-masih-kekurangan-93200-dokter-umum ; https://www.rctiplus.com/news/detail/berita-utama/5383695/ketum-idi-prediksi-5-10-tahun-mendatang-terjadi-pengangguran-intelektual-dokter |

### 2.3 Income by stage

| Stage / employer | Figure | Year | Label | Source |
|---|---|---|---|---|
| Clinical rotation (koas) | unpaid (still a student) | – | estimate | https://dealls.com/pengembangan-karir/kuliah-kedokteran-berapa-tahun |
| Internship | BBH Rp3.24–6.5 mn (see 2.1) | 2023–2026 | official | https://kemkes.go.id/id/kemenkes-evaluasi-besaran-bantuan-biaya-hidup-dokter-internsip |
| Newly qualified doctor, FK UI professional-programme graduate (median) | Rp6,345,000; distribution: <3 mn 8%; 3–5 mn 22.7%; 5–7 mn 21.3%; 7–9 mn 14.7%; ≥9 mn 33.3% (n=75); only 73.3% earn ≥1.2× the minimum wage (UMR) | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| General practitioner, national average | Rp7.25–11.25 mn | ±2025 | estimate (media) | https://www.metrotvnews.com/read/KdZCAEZO-berapa-gaji-dokter-umum-di-indonesia-ini-daftar-lengkapnya |
| General practitioner, IDI internal survey | >25% of general practitioners earn <Rp3 mn (survey year not stated) | unclear | estimate | https://www.metrotvnews.com/read/k8oCQmDM-kisaran-gaji-dokter-di-indonesia-dokter-umum-berapa |
| Doctor at a private primary-care clinic (FKTP) (offer) | Rp10 mn flat, Monday–Saturday 10 hours/day, 50–60 patients/shift + procedure incentives | May 2025 | anecdote | https://alomedika.com/komunitas/topic/gaji-dokter-di-klinik-faskes-pertama |
| Clinic doctor in Central Java | "average Rp2–3 million"; some get Rp150k per 24-hour shift, flat | 2025 | anecdote | https://alomedika.com/komunitas/topic/gaji-dokter-di-klinik-faskes-pertama |
| ER doctor at a type C private hospital (district in Java) | sitting fee Rp120k (day) / Rp160k (night) per shift + Rp20k/patient; 10–13 shifts/month (≈Rp1.5–2.5 mn + patient fees; calculation) | Dec 2024 | anecdote | https://alomedika.com/komunitas/topic/beban-kerja-dan-gaji-dokter-igd |
| General practitioner at a Jakarta private hospital | Rp4.5–10 mn, reputable hospitals approaching Rp16 mn (period 2016–2020) | 2016–2020 | anecdote (old data) | https://alomedika.com/komunitas/topic/gaji-dokter-di-klinik-faskes-pertama |
| Civil servant (PNS) doctor | civil servant (PNS) base salary by grade (see section 0) + allowances + service fees; performance allowance/service fee amounts differ by agency and region. The official total for community health centre (puskesmas) doctors was **not found** | 2025 | official (components) | https://katadata.co.id/berita/nasional/daftar-gaji-pns-2024-berdasar-pp-nomor-5-ini-besaran-tiap-golongan/65b9b8cfa279e ; https://ppid.kemkes.go.id/wp-content/uploads/2025/10/KMK-No.-HK.01.07-MENKES-899-2025-ttg-Nama-Jabatan-Kelas-Jabatan-dan-Besaran-Tunjangan-Kinerja-Pegaw.pdf |
| IDI proposal (not in force) | minimum take-home pay: puskesmas general practitioner Rp34.83 mn; hospital general practitioner Rp30.83 mn; specialist Rp110.94 mn (basis 160 hours/month); +50% for 3T regions; Ministry of Health: "no specific discussion yet" | Aug 2026 | official (professional-organization proposal, not a regulation) | https://health.detik.com/berita-detikhealth/d-8641457/kemenkes-respons-usulan-idi-gaji-minimum-dokter-rp-30-110-juta-begini-katanya |
| Specialist, median of Master's & Specialist graduates of FK UI | Rp25 mn | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Specialist at a private hospital (by specialty) | surgery (neuro/orthopaedic) Rp50–100 mn; cardiology Rp40–80 mn; dermatology (beauty clinic) Rp30–60 mn; paediatrics Rp20–40 mn; internal medicine Rp20–40 mn | 2025 | estimate (media data) | https://goodstats.id/article/besar-gaji-dokter-spesialis-di-indonesia-KjFVg |
| Specialist at a private hospital (general) | Rp15–40 mn | ±2025 | estimate | https://glints.com/id/lowongan/gaji-dokter/ |
| Specialist inequality between regions | specialist allowance in Bone Regency ±Rp3 mn vs Mahakam Ulu ±Rp80 mn/month; some Jakarta doctors earn "billions a month" | Jun 2026 | official (Minister of Health statement in parliament) | https://tirto.id/menkes-ungkap-gaji-dokter-di-ri-ada-yang-miliaran-sebulan-hyEf |
| Special allowance for specialists in underdeveloped/border/island regions (Presidential Regulation 81/2025) | Rp30,012,000 per month (specialist/sub-specialist, including specialist dentists) | 2025 | official | https://www.kemkes.go.id/id/pemerintah-pusat-berikan-tunjangan-khusus-untuk-dokter-spesialis-di-daerah-tertinggal ; https://peraturan.go.id/files/perpres-no-81-tahun-2025.pdf |
| Salary by employer type (startup/unicorn/BUMN/MNC) for doctors | not found (company/BUMN doctors have no separate data) | – | – | – |

### 2.4 Typical career paths

| Path | Sequence | Notes | Label | Source |
|---|---|---|---|---|
| Private general practitioner | internship → on-duty ER/clinic doctor → permanent doctor/clinic person in charge | rates per shift/patient, vary widely between regions | anecdote | https://alomedika.com/komunitas/topic/beban-kerja-dan-gaji-dokter-igd |
| Civil servant (PNS)/government contract employee (PPPK) doctor | internship → CPNS/PPPK at a puskesmas/regional hospital (RSUD) → regular promotion | the government only hires 10–18% of medical-school graduates (IDI statement) | estimate | https://www.rctiplus.com/news/detail/berita-utama/5383695/ketum-idi-prediksi-5-10-tahun-mendatang-terjadi-pengangguran-intelektual-dokter |
| Specialist | general practitioner (usually 1–3 yr of work first, no official data found) → PPDS 4–6 yr → hospital specialist → practice at several hospitals | the hospital-based route prioritizes local sons and daughters and binds them to work at their home hospital | official | https://www.kemkes.go.id/id/ppds-jalur-hospital-based-resmi-dibuka-kuliah-gratis-hingga-bantuan-biaya-hidup-perbulan |
| Private practice | general practitioner/specialist opens an afternoon/evening practice | consultation fee at a private clinic for a general practitioner ±Rp50–150k/session (Halodoc estimate); number of patients per day not found | estimate | https://www.halodoc.com/artikel/estimasi-biaya-dokter-spesialis-jangan-kaget |

### 2.5 Risks

| Risk | Data | Year | Label | Source |
|---|---|---|---|---|
| Failing the UKMPPD / being held back | ±1,000 medical-school graduates cannot yet practise; retakers can be held back for years | 2025–2026 | official (Minister of Health via media) | https://industri.kontan.co.id/news/terancam-kekurangan-dokter-menkes-ungkap-1000-lulusan-fk-belum-bisa-praktik |
| Mental health of PPDS | Ministry of Health screening (March 2024, 12,121 PPDS residents, PHQ-9): 22.4% depressive symptoms (16.3% mild, 4% moderate, 1.5% moderately severe, 0.6% severe); 3.3% (399 people) wanted to end their lives/self-harm; highest programs Oral Diseases 53.1%, Paediatrics ±41% | 2024 | official | https://health.detik.com/berita-detikhealth/d-7294279/kemenkes-ri-3-3-persen-calon-dokter-spesialis-depresi-hingga-ingin-bunuh-diri ; https://www.merahputih.com/post/read/survei-kemenkes-temukan-22-4-calon-dokter-spesialis-alami-depresi |
| PPDS working hours | UGM caps at <80 hours/week | 2024 | official, university (via media) | https://jogja.antaranews.com/berita/680205/fkkmk-ugm-memastikan-perhatikan-kesehatan-mental-calon-dokter-spesialis |
| General practitioner working hours | 24-hour shifts 8×/month at inpatient puskesmas; 10–13 shifts/month at type C hospitals | 2024 | anecdote | https://alomedika.com/komunitas/topic/beban-kerja-dan-gaji-dokter-igd |
| Layoffs | no data on doctor layoffs found; the main risk is low income/contracts not renewed | – | – | – |
| Specialist tax | 5,496 paediatric specialists (IDAI) objected to PMK 168/2023; the tax burden can be 5–30% of actual income | Mar 2025 | estimate (media) | https://goodstats.id/article/besar-gaji-dokter-spesialis-di-indonesia-KjFVg |
| AI impact | no Indonesia-specific data found | – | – | – |

### 2.6 Side income / self-employment

| Form | Estimate | Year | Label | Source |
|---|---|---|---|---|
| Evening practice at home | suggested by fellow doctors as a supplement; income not found | 2025 | anecdote | https://alomedika.com/komunitas/topic/gaji-dokter-di-klinik-faskes-pertama |
| Telemedicine (Halodoc etc.) | consultation price for patients from ±Rp25–49k (general practitioner); revenue share for doctors not found | 2025–2026 | estimate | https://www.halodoc.com/artikel/ini-rekomendasi-dokter-umum-di-halodoc-yang-bisa-dihubungi ; https://www.halodoc.com/pages/dokter-pilihan/ |
| Aesthetic clinic (dermatology specialist) | Rp30–60 mn/month (as a dermatology specialist's income) | 2025 | estimate | https://goodstats.id/article/besar-gaji-dokter-spesialis-di-indonesia-KjFVg |
| Opening own primary clinic (klinik pratama) | not found | – | – | – |

### 2.7 Job market conditions 2025–2026

- In aggregate there is a **doctor shortage** (general practitioners and specialists), especially outside Java (official, Ministry of Health 2025–2026; sources in 2.2 and 2.1).
- However, general practitioner income in Java can be very low (anecdote of Rp2–3 mn in Central Java) and distribution is uneven; IDI warns of potential unemployment because of the many new medical schools (estimate).
- New policies raise specialist prospects: free hospital-based PPDS + BBH, special allowance of Rp30 mn in underdeveloped regions (official, 2024–2025).

### 2.8 Proposed simulation parameters: Medicine

Salary ranges from the labelled sources above. Minimum time, probability, risk = **model assumptions**.

| Level / stage | Monthly income Jakarta (Rp mn) | Regions (Rp mn) | Minimum time (yr) | Probability of advancing per year | Risk of losing work per year |
|---|---|---|---|---|---|
| Preclinical student | cost: UKT 0–25 mn/semester (PTN), PTS 10–20 mn/semester + entrance fee 150–500 mn | – | 3.5 | 92% graduate on time | 3% drop out/change major per year |
| Clinical rotation (koas) | cost (UKT/koas 20–50 mn/yr) | – | 1.5 | 90% finish on time | – |
| UKMPPD candidate | 0 | 0 | 0.25 per attempt | 85% pass per attempt (resit every 3 months, max ±4×/year) | – |
| Internship | 3.2–3.5 (Java) | 3.5–6.5 (outside Java/DTPK) | 1 | 100% complete | – |
| Private general practitioner (clinic/ER) | 6–15 | 2–10 | – | 20%/yr chance of being accepted into PPDS if applying (no official ratio data) | 5% (contract not renewed) |
| Civil servant (PNS)/PPPK general practitioner | 6–12 (base salary + allowances + service fees, estimate) | 6–15 (regional incentives) | 4 per grade | 10%/yr chance of passing CPNS if applying | 0% |
| University-based PPDS resident | 0 (pays BPP 20–26 mn/semester) | 0 | 4–6 | 85% graduate on time | 3% withdraw/year; depressive-symptom risk 22% (official) |
| Hospital-based PPDS resident | 5–10 (BBH) | 5–10 | 4–6 | 85% | 3% withdraw/year; mandatory work at home hospital |
| New specialist (0–5 yr) | 20–40 | 15–80 (regional allowances vary widely; 3T +30 mn) | 5 | – | 1% |
| Established specialist (5–15 yr) | 40–100 (surgery/cardiology at top; paediatrics/internal medicine at bottom) | 30–100 | – | – | 1% |

Entry requirements for each path (model assumption, based on the sources above):
- **PTN medical school:** very high scores (SNBP/SNBT) or the independent route with IPI of Rp50–162 mn.
- **PTS medical school:** ability to pay an entrance fee of Rp150–500 mn.
- **Independent practice as a general practitioner:** pass the UKMPPD + complete the internship + STR/SIP (registration certificate/practice licence).
- **University-based PPDS:** STR, usually work experience first, pass a competitive selection, able to pay BPP.
- **Hospital-based PPDS:** priority for local sons and daughters from regions short of specialists; work obligation at the host hospital.
- **Special allowance of Rp30 mn:** specialists willing to be posted to underdeveloped/border/island regions.

---

## 3. ACCOUNTING

### 3.1 Tuition (bachelor's, 8 semesters)

| Item | Figure | Year | Label | Source |
|---|---|---|---|---|
| UGM Accounting, UKT SNBP/SNBT per semester | Group 1–2 Rp0; Group 3 Rp2.3 mn; Group 4 Rp4.6 mn; Group 5 Rp6.9 mn; Group 6 Rp9.2 mn (BKT Rp14.667 mn) | academic year 2026/2027 | official (UGM table quoted by media) | https://kabar24.bisnis.com/read/20260609/15/1979471/rincian-biaya-masuk-kuliah-ptn-2026-ugm-ui-dan-itb |
| UGM independent route, IPI for social sciences and humanities cluster | Rp20 mn | 2025 | official (quoted by media) | https://www.idntimes.com/life/education/biaya-kuliah-jalur-mandiri-ugm-2025-c1c2-01-wdyz2-q4g1kf |
| UI Accounting, UKT SIMAK | UKT 3 Rp2 mn up to UKT 10 Rp14.6 mn per semester; IPI group 3 Rp30 mn, group 4 Rp40 mn | 2025 | official (quoted by media) | https://pojoksatu.id/edugov/hasil-simak-ui-2025-diumumkan-ini-rincian-biaya-kuliah-ukt-dan-ipi-seluruh-jurusan |
| Mid-range PTS (Trisakti Accounting) | Rp17–21.5 mn (components unclear) | 2022/2023 | estimate (old data) | https://www.quipper.com/id/blog/quipper-campus/campus-entrance/n-biaya-kuliah-trisakti/ |
| Mid-range PTS 2025 for Accounting | no verified figure found | – | – | – |
| **Total through graduation (excluding living costs)** | PTN national Rp0–74 mn (UGM); PTN independent UI ±Rp46–157 mn | 2025–2026 | estimate (calculation) | rows above |
| Indonesian CPA certification (IAPI) | registration/exam fees are inconsistent across sources: registration Rp300–350k; per exam subject Rp100k (basic) up to Rp500–600k (professional); membership Rp1 mn. Official fees not found | ±2025 | estimate (blog) | https://dealls.com/pengembangan-karir/biaya-sertifikasi-cpa ; https://www.cake.me/resources/career-development/cpa-adalah |
| CA exam fee (IAI) per module | not found | – | – | https://web.iaiglobal.or.id/assets/files/katalog/Katalog_IAI_2025.pdf |

### 3.2 Wait time and field match

| Item | Figure | Year | Label | Source |
|---|---|---|---|---|
| Median wait time, FEB UI (bachelor's) | 1 month (stable 2023–2025) | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| FEB UI "very closely" related to field | 47.9% | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Median salary, FEB UI (bachelor's) | Rp9 mn; 52.2% ≥Rp9 mn; 30.2% Rp7–9 mn | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Median salary of FEB UI professional-programme graduates (PPAk) | Rp26.09 mn (n=8, not representative) | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Data specific to the Accounting study programme (not the faculty) | not found | – | – | – |

### 3.3 Salary by stage

| Stage / employer | Figure | Year | Label | Source |
|---|---|---|---|---|
| Fresh grad Accounting (general) | Rp4.5–6 mn (major table); Rp5–7 mn (accountant salary article) | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-fresh-graduate ; https://dealls.com/pengembangan-karir/gaji-akuntan |
| Junior accountant (1–3 yr) | Rp6–10 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-akuntan |
| Senior accountant (4–7 yr) | Rp9–20 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-akuntan |
| Finance manager/director (>7 yr) | Rp20–50+ mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-akuntan |
| Big 4: associate (fresh grad) | Deloitte Rp8–12 mn; EY Rp7.5–11 mn; KPMG Rp7–10 mn; PwC Rp7–11 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-akuntan |
| Big 4: senior associate (2–3 yr) | Deloitte Rp15–25 mn; EY Rp14–23 mn; KPMG Rp13–22 mn; PwC Rp13.5–22.5 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-akuntan |
| Big 4: entry-level KPMG / PwC accounting manager | Rp5–7 mn / Rp27–30 mn | May 2025 | estimate (media) | https://economy.okezone.com/read/2025/05/17/320/3138818/mengintip-kisaran-gaji-di-perusahaan-big-4?page=all |
| Non-Big 4 public accounting firm (KAP): junior auditor / senior auditor | Rp5–8 mn / Rp11–22+ mn | 2026 | estimate | https://kantorku.id/blog/gaji-auditor |
| Senior audit manager | average Rp640 mn/year (±Rp53 mn/mo) | 2025 | estimate (Payscale, small sample) | https://payscale.com/research/ID/Job=Senior_Manager_Auditor/Salary |
| KAP partner | not found | – | – | – |
| Corporate/MNC: Finance Manager / Head of Finance (min–median–max) | Rp25–40–60 mn / Rp70–95–120 mn | 2020 (old data, Michael Page) | estimate | https://www.michaelpage.co.id/sites/michaelpage.co.id/files/16777_mp_id_salary_benchmark_2020_all_web.pdf |
| Corporate: Finance Director | ±Rp170 mn | 2022 (Michael Page) | estimate | https://www.michaelpage.co.id/advice/market-insights/market-updates/top-10-highest-paying-jobs-indonesia-2022 |
| Specializations | financial accountant Rp5–15 mn; management accountant Rp5.5–17 mn; tax accountant Rp6–20 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-akuntan |
| BUMN, fresh grad (bank/energy) | Mandiri/BNI Rp5–7 mn; BRI Rp4.8–6.5 mn; Pertamina Rp7–9 mn; BI Rp8–11 mn; OJK Rp8–10 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| Civil servant (PNS) at the Directorate General of Taxes (DJP) | base salary + performance allowance (tukin); lowest tukin Rp5,361,800 (executive grade 4), grade 5 Rp7,171,875, grade 6 Rp7,673,375; highest ±Rp117 mn (top official). The DJP tukin formula was revised through PMK 39/2026 | 2024–2026 | official (Presidential Regulation/PMK, quoted by media) | https://ekonomi.bisnis.com/read/20241219/259/1825553/ppn-naik-12-gaji-dan-tunjangan-pegawai-pajak-tertinggi-rp117-juta ; https://news.ddtc.co.id/berita/nasional/1819855/purbaya-revisi-formula-tukin-pegawai-djp |
| Startup/unicorn (finance) | nothing specific to accountants found; general fresh grad at Gojek/Tokopedia Rp6–8.5 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| SMEs | not found | – | – | – |
| Jakarta vs regions (accountant) | Jakarta Rp6–18 mn; Surabaya Rp5–15 mn; Bandung Rp4.5–14 mn; Medan Rp4.5–12 mn; Semarang Rp4–11 mn; Yogyakarta Rp3.8–9 mn; Balikpapan Rp4.8–14 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-akuntan |

### 3.4 Typical career paths

| Path | Sequence and timing | Label | Source |
|---|---|---|---|
| KAP (public accounting firm) | Intern/junior associate 2–3 yr → senior associate 2–3 yr → manager 3–4 yr → senior manager → partner (usually >15 yr at a KAP) | estimate | https://glints.com/id/lowongan/jenjang-karier-kap/ |
| KAP, structure | intern → associate → senior auditor → supervisor → manager → partner | estimate (internship report) | https://kc.umn.ac.id/id/eprint/38725/3/BAB_II.pdf |
| Public accountant (licensed CPA) | number of public accountants 1,713 (IAPI, figure often quoted) vs DDTC: 7,226 as of 1 May 2025 (different definition); the Ministry of Finance estimates 20,000–30,000 new public accountants are needed within 5 yr; the majority are >50 yr old and in Jakarta | estimate (media quoting IAPI/Ministry of Finance) | https://infobanknews.com/indonesia-kekurangan-akuntan-publik-anak-muda-tidak-berminat/ ; https://news.ddtc.co.id/berita/nasional/1810609/webinar-perdana-kadin-iapi-waspadai-akuntan-publik-yang-tak-terdaftar |
| Requirements for a public accountant licence | details of the requirements (USAP/CPA, audit experience, Ministry of Finance licence) not verified from readable sources | – | – |
| New regulation | PP 43/2025 on financial reporting, which the Ministry of Finance considers opens opportunities for the accounting profession | official (quoted by media) | https://www.fortuneidn.com/business/kemenkeu-harap-pp-43-2025-hapus-praktik-rekayasa-laporan-keuangan-00-ccw2k-kv9pc6 |
| Industry | staff accountant → senior → supervisor → manager → financial controller → CFO | estimate | https://dealls.com/pengembangan-karir/gaji-akuntan |
| Tax | civil servant (PNS) at the DJP (executive → functional/structural) or private tax consultant | official/estimate | sources in 3.3 |

### 3.5 Risks

| Risk | Data | Year | Label | Source |
|---|---|---|---|---|
| Big 4 workload | often >60 hours/week during audit season | 2025 | estimate (media) | https://economy.okezone.com/read/2025/05/17/320/3138818/mengintip-kisaran-gaji-di-perusahaan-big-4?page=all |
| AI impact | AI takes over reading invoices, classifying transactions, reconciliation; auditors can test the entire data population; basic junior tasks are most affected. No quantitative figures for Indonesia found | 2025–2026 | estimate (university/industry articles) | https://binus.ac.id/bekasi/accounting-technology/2026/10/24/bagaimana-artificial-intelligence-mengubah-pekerjaan-akuntan/ ; https://www.unite.ai/id/ai-impact-accounting-labor-shortage-productivity/ |
| Accountant layoffs | data not found | – | – | – |

### 3.6 Side income / self-employment

| Form | Estimated rate | Year | Label | Source |
|---|---|---|---|---|
| Bookkeeping services for SMEs | micro Rp0.5–1.5 mn/month per client; small Rp1.5–5 mn/month; example package Rp750k/month (≤50 transactions) | ±2025 | estimate (provider sites) | https://www.jurnal.id/id/blog/harga-jasa-pembukuan/ ; https://ukmindonesia.id/baca-deskripsi-posts/jasa-penyusunan-laporan-keuangan-dan-laporan-pajak |
| Annual tax return (SPT Tahunan) service | individuals Rp0.3–2.5 mn per SPT; companies Rp1–3 mn/month or Rp3.5–5 mn/year | ±2025 | estimate | https://www.jurnal.id/id/blog/jasa-konsultan-pajak-layanan-tarif-dan-tips-memilihnya/ |
| Tax consultant (business package) | from Rp2 mn/month; packages Rp4–6.5 mn/month for SMEs up to VAT-registered businesses (PKP) | ±2025 | estimate | https://izin.co.id/perpajakan/ |
| Regulatory note | the 0.5% final income tax (PPh final) for SMEs extended to 2029 (government statement Sep 2025), reducing bookkeeping obligations for some SMEs | 2025 | official (statement, quoted) | https://www.jurnal.id/id/blog/harga-jasa-pembukuan/ |

### 3.7 Job market conditions 2025–2026

- FEB UI graduates are absorbed very quickly (median 1 month, 2023–2025). **official, university**.
- Shortage of certified public accountants and slow generational renewal (majority >50 yr old); low interest among young people. **estimate (media quoting IAPI/Ministry of Finance)**.
- Data on the number of accounting job openings for 2025–2026 **not found**.

### 3.8 Proposed simulation parameters: Accounting

Salary ranges from the labelled sources above (Jakarta). Regions ≈ 0.6–0.8× Jakarta (from Dealls' 2026 per-city ranges). Minimum time, probability, risk = **model assumptions**.

| Level | Salary Jakarta (Rp mn) | Salary regions (Rp mn) | Minimum time (yr) | Promotion probability per year | Layoff risk per year |
|---|---|---|---|---|---|
| KAP Associate (Big 4) | 7–12 | 5–8 (local KAP) | 2 | 40% (many leave voluntarily; voluntary turnover 20%/yr) | 3% |
| KAP Senior Associate | 13–25 | 11–18 | 2 | 30% | 3% |
| KAP Supervisor/Assistant Manager | 20–30 (interpolated, no source) | 15–22 | 2 | 25% | 3% |
| KAP Manager | 27–40 | 20–30 | 3 | 15% | 3% |
| KAP Senior Manager | 45–60 | 35–45 | 3 | 8% (to partner; CPA required) | 3% |
| KAP Partner | not found; proposed 80–200 | 50–100 | – | – | 1% |
| Industry: Staff Accountant | 5–10 | 4–7 | 2 | 30% | 4% (corporate), 2% (BUMN) |
| Industry: Senior Accountant/Supervisor | 9–20 | 7–14 | 3 | 20% | 4% |
| Industry: Finance Manager | 25–60 | 18–35 | 4 | 10% | 4% |
| Industry: Financial Controller/CFO | 50–170 | 35–80 | – | – | 5% |
| Civil servant (PNS) at DJP/BPK (grade IIIa → IIIb …) | base salary 2.8–4.6 + tukin ≥5.4 → total ±8–13 (estimate) | same (national tukin) | 4 per grade | 80% regular promotion every 4 yr | 0% |
| Own bookkeeping/tax service business | 0.5–5 per client per month | same | – | add 1–3 clients/year | income risk, not layoffs |

Entry requirements for each path (model assumption, based on the sources above):
- **Big 4:** bachelor's in Accounting, high GPA, entrance test; a top university improves the odds.
- **KAP partner / licensed public accountant:** CPA certification (IAPI) + long audit experience (Glints: >15 yr at a KAP).
- **BUMN:** BUMN Joint Recruitment (Rekrutmen Bersama BUMN).
- **PNS at DJP/BPK:** CPNS (generally via PKN STAN for DJP, or bachelor's-degree openings).
- **Tax consultant:** tax consultant certification (brevet/USKP); cost not researched.

---

## 4. CIVIL ENGINEERING

### 4.1 Tuition (bachelor's, 8 semesters)

| Item | Figure | Year | Label | Source |
|---|---|---|---|---|
| UGM Civil Engineering, UKT SNBP/SNBT per semester | Group 1–2 Rp0; Group 3 Rp3.075 mn; Group 4 Rp6.15 mn; Group 5 Rp9.225 mn; Group 6 Rp12.3 mn (BKT Rp19.908 mn) | academic year 2026/2027 | official (UGM table quoted by media) | https://kabar24.bisnis.com/read/20260609/15/1979471/rincian-biaya-masuk-kuliah-ptn-2026-ugm-ui-dan-itb |
| UGM independent route, IPI for science and technology cluster | Rp30 mn | 2025 | official (quoted by media) | https://www.idntimes.com/life/education/biaya-kuliah-jalur-mandiri-ugm-2025-c1c2-01-wdyz2-q4g1kf |
| ITB FTSL, UKT SNBP/SNBT | Rp0.5 mn up to Rp12.5 mn per semester; independent IPI Rp55–85 mn | 2026 | official (quoted by media) | https://kabar24.bisnis.com/read/20260609/15/1979471/rincian-biaya-masuk-kuliah-ptn-2026-ugm-ui-dan-itb |
| UI Civil Engineering, UKT SIMAK | UKT 3 Rp2 mn up to UKT 11 Rp19.9 mn per semester; IPI group 3 Rp45 mn, group 4 Rp60 mn | 2025 | official (quoted by media) | https://pojoksatu.id/edugov/hasil-simak-ui-2025-diumumkan-ini-rincian-biaya-kuliah-ukt-dan-ipi-seluruh-jurusan |
| Mid-range PTS: Untar Civil Engineering | Rp25 mn (unlabelled column, presumed entrance fee) and table total Rp145.1 mn | 2022/2023 | estimate (old data, column unclear) | https://www.quipper.com/id/blog/quipper-campus/campus-entrance/n-biaya-kuliah-untar/ |
| Mid-range PTS: Trisakti Civil Engineering | Rp20–26 mn (components unclear) | 2022/2023 | estimate (old data) | https://www.quipper.com/id/blog/quipper-campus/campus-entrance/n-biaya-kuliah-trisakti/ |
| **Total through graduation (excluding living costs)** | PTN national Rp0–98 mn (UGM); PTN independent UI ±Rp61–219 mn; mid-range PTS ±Rp150 mn (old data) | 2025–2026 | estimate (calculation) | rows above |
| SKK Ahli Muda certificate (junior expert competency certificate) | LSP ITS offers the Ahli Muda scheme (construction management, bridges, occupational health and safety) for fresh graduates; cost not found | 2025 | official (LSP document) | https://www.its.ac.id/lsp/wp-content/uploads/sites/107/2025/01/62.-Ahli-Muda-Bidang-Keahlian-Manajemen-Konstruksi-Freshgraduate.pdf |
| Experience requirements for SKK Madya/Utama; IPM/IPU PII | not found in readable sources | – | – | – |

### 4.2 Wait time and field match

| Item | Figure | Year | Label | Source |
|---|---|---|---|---|
| Median wait time, FT UI (all engineering combined) | 3 months (2023: 2; 2024: 3) | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| FT UI "very closely" related to field | 31.9% | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Average wait time, ITS (all bachelor's/D4) | 2.41 months | 2024 tracer study | official, university (quoted by media) | https://www.metrotvnews.com/read/NG9CzB1n-studi-gaji-lulusan-s1-its-rata-rata-di-atas-umr |
| Data specific to the Civil Engineering study programme (wait time, match) | not found | – | – | – |

### 4.3 Salary by stage

| Stage / employer | Figure | Year | Label | Source |
|---|---|---|---|---|
| Median salary of FT UI graduates (all engineering) | Rp8 mn; 45.5% ≥Rp9 mn | 2025 tracer study | official, university | https://alumni.ui.ac.id/wp-content/uploads/sites/36/2026/05/16.-Hasil-TS-UI-2025.pdf |
| Median salary, Civil Engineering ITB | Rp8.175 mn; median annual bonus Rp19 mn (50 respondents); respondents described as "class of 2018" | 2025 tracer study | official, university (quoted by media) | https://inikata.co.id/daftar-gaji-lulusan-itb-angkatan-2018-prodi-ini-tertinggi-dan-paling-banyak-dicari-2026 |
| Fresh grad Civil Engineering (general) | Rp5–7.5 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| BUMN Karya (state construction company) fresh grad (WIKA) | Rp5.5–7.5 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-fresh-graduate |
| Private-sector site/civil staff openings | examples Rp4.5–5 mn; Rp3.5–4.5 mn (staff); site engineer Batam Rp7–10 mn; Malang Rp4–6 mn | 2025–2026 | estimate (job postings) | https://glints.com/id/opportunities/jobs/teknik-sipil/1b9a01ad-f0c1-491b-a18e-e319369e7763 ; https://glints.com/id/opportunities/jobs/staff-teknik-sipil/1d55a322-ef82-4b26-b730-cd5e3a60e545 |
| Contractor: entry (staff/junior) | Rp5–8 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-kontraktor |
| Contractor: mid (supervisor/coordinator) | Rp9–15 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-kontraktor |
| Contractor: senior (manager/director) | Rp20–50+ mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-kontraktor |
| By sector | infrastructure Rp6–12 mn; housing Rp5–10 mn; roads Rp6–11 mn; mining Rp10–25 mn; Freeport Rp15–35+ mn; oil and gas Rp12–30 mn; ports Rp8–18 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-kontraktor |
| Construction manager | mostly Rp5.72–24.76 mn; starting salary ±Rp5.7–14.9 mn | 2026 | estimate (Wageindicator) | https://wageindicator.org/id-id/bekerja-di-indonesia/pekerjaan-dan-gaji/indonesia-manajer-konstruksi |
| Construction project manager (postings) | generally Rp8–15 mn (Jakarta, South Tangerang, Batam); hospital construction manager in Central Jakarta Rp10–20 mn | 2025–2026 | estimate (postings) | https://www.loker.id/konstruksi-dan-bangunan/manajemen-proyek/konstruksi-manager-rs-abdi-waluyo-jakarta-pusat.html |
| Design/supervision consultant | not found separately | – | – | – |
| Civil servant (PNS) at the Ministry of Public Works (PU) | grade IIIa base salary Rp2.79–4.58 mn + tukin (Presidential Regulation 35/2024): position class 8 Rp6,349,000, class 9 Rp7,474,000. Since 2025 the PU tukin has been governed by Presidential Regulation 32/2025 (table unreadable) | 2024–2025 | official (quoted by media) | https://www.jawapos.com/nasional/014441583/jokowi-naikkan-tukin-kementerian-pupr-segini-besarannya ; https://nubisub.github.io/remun-notifier/File/Salinan%20Perpres%20Nomor%2032%20Tahun%202025.pdf |
| Jakarta vs regions (contractor) | Jakarta Rp7.5–15 mn; Balikpapan Rp8–16 mn; Batam Rp7–14 mn; Surabaya Rp6–12 mn; Makassar Rp5.5–11 mn; Bandung Rp5.5–10 mn; Medan/Semarang/Palembang Rp5–9.5 mn | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-kontraktor |
| Startup/unicorn | not relevant / not found | – | – | – |

### 4.4 Typical career paths

| Path | Sequence | Label | Source |
|---|---|---|---|
| Contractor (BUMN Karya/private) | site engineer/technical staff → supervisor/coordinator → site manager → project manager → division manager | estimate | https://dealls.com/pengembangan-karir/gaji-kontraktor |
| Consultant | design engineer → senior engineer → team leader → principal; salary data not found | – | – |
| Civil servant (PNS) at the Ministry of Public Works (PU) | CPNS IIIa → functional (e.g. road/bridge engineering) → move up position classes | official (tukin structure) | https://www.jawapos.com/nasional/014441583/jokowi-naikkan-tukin-kementerian-pupr-segini-besarannya |
| Certification | SKK levels Ahli Muda (level 7) → Madya (8) → Utama (9); SKK renewal requires continuing professional development (PKB) points 100/150/200 | official | https://lisensijakon.pu.go.id/panduan/03_SE.LPJK.2025_Perubahan%20atas%20SE%2001%20thn%202025%20tentang%20Pedoman%20Pemberian%20Rekomendasi%20Lisensi%20LSP.pdf ; https://sibikon-dpuprpera.kaltimprov.go.id/download-materi-acara/materi-konsep-kebijakan-pkb |
| Project postings in the regions | common at contractors (road/dam projects outside the city); frequency data not found | – | – |
| Time to move up a level | official data not found | – | – |

### 4.5 Risks

| Risk | Data | Year | Label | Source |
|---|---|---|---|---|
| BUMN Karya layoffs | Waskita cut 500 permanent employees through Q3 2023; MRA bank debt of Rp25.05 tn restructured | 2023 | official (issuer report via media) | https://market.bisnis.com/read/20231221/192/1726148/waskita-karya-wskt-phk-500-pegawai-hingga-kuartal-iii2023-akan-berlanjut |
| BUMN Karya financial crisis | Waskita debt of Rp45.84 tn and loss of ±Rp3 tn (2024); WSKT–WIKA merger postponed to 2027; ADHI–PTPP restructuring completed; Nindya Karya–Brantas Abipraya merged | 2024–Nov 2026 | estimate (media) | https://katadata.co.id/amp/finansial/korporasi/6b0823d3f11ac/beban-bumn-karya-belum-tuntas-merger-wskt-wika-mundur-ke-2027 ; https://market.bisnis.com/read/20250807/192/1900008/terjepit-arus-kas-negatif-bumn-karya-menanti-penyelamatan-danantara |
| New contracts down | WIKA 2024 ±Rp20 tn (down >31%); ADHI 2024 down 46.85%; WIKA H1 2025 Rp4.3 tn (down 58%); PTPP 2025 Rp24.95 tn (from Rp27.09 tn) | 2024–2025 | official (issuer report via media) | https://market.bisnis.com/read/20250215/192/1839834/wijaya-karya-blak-blakan-kontrak-baru-wika-susut-rp84-triliun ; https://market.bisnis.com/read/20260120/192/1945600/ptpp-raih-kontrak-baru-rp2495-triliun-pada-2025-ini-5-proyek-terbesarnya ; https://finance.detik.com/bursa-dan-valas/d-8037654/wika-kantongi-kontrak-baru-rp-4-33-t |
| Dependence on the state budget (APBN) | on average ±50% of BUMN Karya contracts come from APBN projects | 2025 | estimate (analysts via media) | https://market.bisnis.com/read/20250205/192/1837191/jurus-adhi-karya-adhi-hadapi-pemangkasan-anggaran-infrastruktur-prabowo |
| AI impact | data not found; field work is expected to have lower exposure than IT/accounting (interpretation, not data) | – | – | – |
| Project working hours/burnout | data not found | – | – | – |

### 4.6 Side income / self-employment

| Form | Estimated rate | Year | Label | Source |
|---|---|---|---|---|
| Building design services (drawings, usually done by architects, often also by civil engineering graduates) | Rp150–800k/m² (example: 90 m² house × Rp150k = Rp13.5 mn); newcomers Rp350–700k/m² (Gapensi source) | 2021–2023 (old data) | estimate | https://www.idntimes.com/life/diy/berapa-biaya-arsitek-c1c2-01-5p5zc-mdh8sb ; https://www.detik.com/properti/berita/d-6803062/biaya-jasa-arsitek-saat-mau-renovasi-rumah |
| Percentage of building value (IAI guideline) | example 8% for a Rp200 mn building (= Rp16 mn), the percentage falls as project value rises | ±2022 | estimate | https://www.idntimes.com/life/diy/berapa-biaya-arsitek-c1c2-01-5p5zc-mdh8sb |
| Small renovation contractor | wages of workers in the renovation sector Rp5–9 mn (not business profit); business profit of small contractors not found | 2026 | estimate | https://dealls.com/pengembangan-karir/gaji-kontraktor |
| Separate bill-of-quantities (RAB)/building approval (PBG) services | not found | – | – | – |

### 4.7 Job market conditions 2025–2026

- **2025 was weak:** the PU budget was cut (once reported as a cut of Rp81 tn from a ceiling of Rp110.95 tn; the realized ceiling was about Rp84–86 tn), new BUMN Karya contracts fell. **estimate (media)**, https://ekonomi.bisnis.com/read/20240902/45/1796285/anggaran-infrastruktur-2025-susut-wamen-tiko-ungkap-dampak-ke-penyehatan-bumn-karya ; https://ekonomi.bisnis.com/read/20250929/45/1915497/menilik-kinerja-bumn-karya-di-tengah-minimnya-proyek-infrastruktur
- **2026 partial recovery:** initial PU ceiling Rp118.5 tn (+38.27% from Rp85.7 tn in 2025), then cut by Rp12.71 tn; as of Oct 2026 about Rp106.18 tn; realization through May 2026 Rp33.49 tn (31.39%). **official (quoted by media)**, https://ekonomi.bisnis.com/read/20260204/45/1950077/kementerian-pu-dapat-anggaran-rp1185-triliun-sepanjang-tahun-ini-ini-daftar-proyeknya ; https://www.inews.id/news/nasional/anggaran-kementerian-pu-2026-dipangkas-rp1271-triliun-proyek-infrastruktur-terdampak
- **2027:** PU ceiling Rp114.59 tn. **official (quoted by media)**, https://www.rctiplus.com/news/detail/terkini/5465089/anggaran-kementerian-pu-naik-jadi-rp114-59-triliun-di-2027--ini-rincian-proyeknya
- Data on the number of civil engineer job openings for 2025–2026 **not found**.

### 4.8 Proposed simulation parameters: Civil Engineering

Salary ranges from the labelled sources above. Minimum time, probability, risk = **model assumptions**. BUMN Karya layoff risk is raised for 2023–2027 because of the financial crisis and mergers.

| Level | Salary Jakarta (Rp mn) | Salary regions/projects (Rp mn) | Minimum time (yr) | Promotion probability per year | Layoff risk per year |
|---|---|---|---|---|---|
| Site Engineer / Technical Staff | 5.5–8 | 4.5–7 (+ project allowance outside Java, no data) | 3 | 30% | BUMN Karya 2023–2027: 6%; private 6%; consultant 4% |
| Supervisor / Field Coordinator | 9–15 | 7–12 | 3 | 20% | BUMN Karya 6%; private 6% |
| Site Manager | 15–25 | 12–20 | 4 | 12% | 5% |
| Project Manager | 20–50 | 15–35 | 5 | 6% | 5% |
| Division Manager / Director | 50+ (no firm data) | – | – | – | 4% |
| Mining/oil and gas sector (multiplier) | ×1.5–2.5 of general contractors at the same level (basis: Dealls mining range Rp10–25 mn vs infrastructure Rp6–12 mn) | – | – | – | 7% (commodity cycle) |
| Civil servant (PNS) at the Ministry of Public Works (IIIa → IIIb …) | base salary 2.8–4.6 + tukin 6.3–7.5 → total ±9–12 (estimate) | same | 4 per grade | 80% regular promotion every 4 yr | 0% |
| Side design/bill-of-quantities (RAB) business | 0–10 per month (house projects Rp10–20 mn per project, old data) | same | – | 1–4 projects/year | income risk |

Suggested macro-condition effect (model assumption): if the PU budget falls >20% from the previous year, raise contractor layoff risk ×1.5 and cut the chance of fresh grads getting hired by 25%.

Entry requirements for each path (model assumption, based on the sources above):
- **BUMN Karya:** bachelor's in Civil Engineering, BUMN Joint Recruitment (Rekrutmen Bersama BUMN), willing to be posted to projects across Indonesia.
- **Private contractor / consultant:** bachelor's in Civil Engineering; the SKK Ahli Muda helps from fresh-graduate stage; Madya/Utama level for key tender positions.
- **PU civil servant (PNS):** pass the CPNS for civil engineering openings.
- **Own design/small contractor business:** client network; for government tenders needs a business entity and SKK-certified experts.

---

## 5. List of data not found (summary)

- 2025/2026 salary tables from Michael Page, Robert Walters, Kelly Services for the four fields (reports gated behind a form; only Michael Page 2020/2022 readable).
- Reddit r/indonesia and r/finansial: cannot be accessed (403/blocked). Anecdotes only from the Alomedika forum (doctors).
- Wait time and field match per study programme (Computer Science, Accounting, Civil Engineering) at ITB/UGM/UI; only available per faculty (UI) or for another programme (Computer Engineering ITS).
- Annual layoff rate per profession (IT, accountant, civil engineer, doctor).
- UKMPPD registration fee, separate UKT for the medical professional stage, UKMPPD pass ratio and PPDS selection ratio.
- Total take-home pay of civil servant (PNS) puskesmas doctors (tukin/service-fee components differ by region).
- KAP partner salary; official CPA (IAPI) and CA (IAI) fees.
- Civil engineering consultant salary; experience requirements for SKK Madya/Utama; project working-hours data.
- Profit from self-employment (software house, primary clinic, small contractor).
- National aggregate job-posting data for 2025–2026 per field.
