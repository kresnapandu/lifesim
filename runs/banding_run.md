# Perbandingan run agent: run1, run2, run3

Setiap run = 8 subagent Claude yang sama briefnya, di dunia (seed) yang berbeda. Kekayaan = kekayaan bersih riil umur 40 (2049) dalam rupiah 2027, dari run aslinya (parameter saat run itu dijalankan).

## 1. Dunianya

| Run | Seed | Tahun per rezim (22) | IHSG/thn | Emas/thn | Rumah/thn | Inflasi/thn | IHSG terburuk |
|---|---|---|---|---|---|---|---|
| run1 | 2027 | normal 14, tekanan 5, resesi 2, krisis 1 | -6,2% | +8,2% | +1,4% | 5,2% | 2029 (-57%) |
| run2 | 1030 | normal 15, tekanan 4, resesi 3 | +1,7% | +9,0% | +0,7% | 3,0% | 2027 (-36%) |
| run3 | 1045 | normal 11, tekanan 9, resesi 2 | +3,6% | +4,6% | +1,9% | 4,1% | 2028 (-36%) |

## 2. Kekayaan umur 40 per orang

| Nama | Jurusan | run1 | run2 | run3 | Rata-rata | Peringkat |
|---|---|---|---|---|---|---|
| Eka | Hukum | 5,39 M | 3,08 M | 892 jt | **3,12 M** | #1, #1, #5 |
| Andi | Teknik Informatika | 1,51 M | 3,08 M | 1,35 M | **1,98 M** | #3, #2, #2 |
| Citra | Akuntansi | 1,80 M | 1,70 M | 843 jt | **1,45 M** | #2, #3, #6 |
| Gita | Desain Komunikasi Visual | 1,22 M | 1,04 M | 1,53 M | **1,27 M** | #4, #4, #1 |
| Bunga | Kedokteran | 1,17 M | 888 jt | 806 jt | **955 jt** | #5, #7, #7 |
| Dimas | Teknik Sipil | 753 jt | 984 jt | 1,08 M | **940 jt** | #7, #5, #3 |
| Fajar | Manajemen Bisnis | 777 jt | 840 jt | 959 jt | **859 jt** | #6, #8, #4 |
| Hadi | Pendidikan (Guru) | 728 jt | 942 jt | 563 jt | **744 jt** | #8, #6, #8 |

## 3. Hasil nyata vs nilai strategi tanpa hoki

Nilai strategi = median kekayaan klon agent di run itu, 50 variasi keputusan × 200 dunia (`runs/mc_jitter`, parameter terbaru). Selisih positif = agent lebih beruntung (atau lebih jeli) di dunianya daripada nilai rata-rata gayanya. Hasil nyata memakai parameter saat run dijalankan, jadi selisihnya kasar.

| Nama | run1 nyata / strategi | run2 nyata / strategi | run3 nyata / strategi |
|---|---|---|---|
| Andi | 1,51 M / 2,33 M (-35%) | 3,08 M / 3,21 M (-4%) | 1,35 M / 2,45 M (-45%) |
| Bunga | 1,17 M / 1,64 M (-28%) | 888 jt / 1,96 M (-55%) | 806 jt / 1,73 M (-53%) |
| Citra | 1,80 M / 2,08 M (-13%) | 1,70 M / 2,21 M (-23%) | 843 jt / 2,79 M (-70%) |
| Dimas | 753 jt / 1,68 M (-55%) | 984 jt / 1,57 M (-37%) | 1,08 M / 1,49 M (-28%) |
| Eka | 5,39 M / 2,38 M (+126%) | 3,08 M / 2,81 M (+10%) | 892 jt / 1,52 M (-42%) |
| Fajar | 777 jt / 2,39 M (-68%) | 840 jt / 1,97 M (-57%) | 959 jt / 1,98 M (-52%) |
| Gita | 1,22 M / 1,85 M (-34%) | 1,04 M / 2,24 M (-53%) | 1,53 M / 2,37 M (-35%) |
| Hadi | 728 jt / 1,17 M (-38%) | 942 jt / 1,15 M (-18%) | 563 jt / 1,00 M (-44%) |

## 4. Jalan hidup

**Andi** (Teknik Informatika)

- run1: Senior Engineer — Software engineer startup/unicorn (Jakarta); menikah, 2 anak; punya rumah; jakarta; nganggur 1 thn; bahagia 97; **1,51 M**
- run2: Lead / Engineering Manager — Software engineer korporat/bank (Jakarta); tidak menikah; punya rumah; jakarta; nganggur 0 thn; bahagia 84; **3,08 M**
- run3: Ahli Pertama (IIIa) — PNS pranata komputer (Jakarta); tidak menikah, 2 anak; punya rumah; jakarta; nganggur 2 thn; bahagia 84; **1,35 M**

**Bunga** (Kedokteran)

- run1: Dokter Ahli Muda — Dokter umum PNS/PPPK puskesmas (Kota menengah); menikah, 2 anak; punya rumah; kota_menengah; nganggur 0 thn; bahagia 96; **1,17 M**
- run2: Dokter Ahli Muda — Dokter umum PNS/PPPK puskesmas (Kota menengah); menikah, 2 anak; punya rumah; kota_menengah; nganggur 0 thn; bahagia 90; **888 jt**
- run3: Dokter Ahli Muda — Dokter umum PNS/PPPK puskesmas (Kota menengah); menikah, 2 anak; punya rumah; kota_menengah; nganggur 0 thn; bahagia 89; **806 jt**

**Citra** (Akuntansi)

- run1: Manager — Auditor KAP Big 4 (Jakarta); menikah, 2 anak; punya rumah; jakarta; nganggur 0 thn; bahagia 94; **1,80 M**
- run2: Ahli Madya — PNS DJP/BPK (Jakarta); menikah, 2 anak; punya rumah; jakarta; nganggur 0 thn; bahagia 87; **1,70 M**
- run3: Ahli Madya — PNS DJP/BPK (Jakarta); menikah, 1 anak; punya rumah; jakarta; nganggur 1 thn; bahagia 90; **843 jt**

**Dimas** (Teknik Sipil)

- run1: Sales/Marketing Manager — Sales/marketing korporasi (Kota menengah); menikah, 2 anak; punya rumah; kota_menengah; nganggur 2 thn; bahagia 79; **753 jt**
- run2: Ahli Madya — PNS Kementerian PU (Kota menengah); menikah, 2 anak; punya rumah; kota_menengah; nganggur 0 thn; bahagia 89; **984 jt**
- run3: Ahli Madya — PNS Kementerian PU (Daerah/kabupaten); menikah, 2 anak; punya rumah; daerah; nganggur 0 thn; bahagia 88; **1,08 M**

**Eka** (Hukum)

- run1: Partner — Law firm top-tier (Jakarta); menikah, 2 anak; punya rumah; jakarta; nganggur 0 thn; bahagia 100; **5,39 M**
- run2: Legal Manager — Legal in-house perusahaan (Jakarta); menikah, 2 anak; punya rumah; jakarta; nganggur 0 thn; bahagia 90; **3,08 M**
- run3: Jaksa Madya — Jaksa (PNS) (Jakarta); menikah, 2 anak; punya rumah; jakarta; nganggur 1 thn; bahagia 89; **892 jt**

**Fajar** (Manajemen Bisnis)

- run1: Brand / Key Account Manager — Sales/marketing korporasi (Daerah/kabupaten); tidak menikah, 1 anak; punya rumah; daerah; nganggur 4 thn; bahagia 87; **777 jt**
- run2: Ahli Madya — PNS administrasi/analis (umum) (Kota menengah); menikah, 2 anak; punya rumah; kota_menengah; nganggur 0 thn; bahagia 87; **840 jt**
- run3: Ahli Madya — PNS administrasi/analis (umum) (Kota menengah); menikah, 2 anak; punya rumah; kota_menengah; nganggur 1 thn; bahagia 90; **959 jt**

**Gita** (Desain Komunikasi Visual)

- run1: Senior Product Designer — UI/UX designer produk digital (Jakarta); menikah, 2 anak; punya rumah; jakarta; nganggur 0 thn; bahagia 93; **1,22 M**
- run2: Senior / Art Director — Desainer agency/in-house (Kota menengah); tidak menikah, 2 anak; punya rumah; kota_menengah; nganggur 0 thn; bahagia 81; **1,04 M**
- run3: Senior Product Designer — UI/UX designer produk digital (Jakarta); menikah, 2 anak; punya rumah; jakarta; nganggur 0 thn; bahagia 88; **1,53 M**

**Hadi** (Pendidikan (Guru))

- run1: Guru Ahli Madya — Guru PNS (Kota menengah); menikah, 2 anak; punya rumah; kota_menengah; nganggur 0 thn; bahagia 98; **728 jt**
- run2: Guru Ahli Madya — Guru PNS (Kota menengah); menikah, 2 anak; punya rumah; kota_menengah; nganggur 0 thn; bahagia 87; **942 jt**
- run3: Guru Ahli Madya — Guru PNS (Jakarta); menikah, 2 anak; punya rumah; jakarta; nganggur 0 thn; bahagia 85; **563 jt**
