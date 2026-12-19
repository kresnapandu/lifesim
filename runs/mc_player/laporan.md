# Monte Carlo per player: klon kepribadian di 200 dunia

Setiap agent LLM dari run1 dan run2 diubah jadi bot yang meniru keputusannya: porsi investasi, pembagian waktu, jalur karier yang dipilih, umur menikah dan punya anak, kapan dan rumah apa yang dibeli, bantuan ke orang tua, dan sikap saat pasar jatuh. Batas biaya hidup klon di-fit supaya rasio pengeluaran terhadap pendapatannya sama dengan agent aslinya. Klon lalu hidup di dunia ekonomi acak yang sama untuk semua (dunia 1000–1199), bersama bot default sebagai pembanding berpasangan.

Semua angka adalah kekayaan bersih riil di umur 40 (2049), dalam juta rupiah harga 2027.

**Batasan:** klon hanya meniru garis besar. Momen spesifik, seperti tawaran kerja mana yang diambil atau kapan resign, tidak ikut tertiru. Jadi angka klon adalah "orang dengan gaya hidup dan pilihan seperti dia", bukan agent itu sendiri.

## 1. Seberapa mirip klon dengan aslinya (dunia asli, aturan asli)

| Orang | Run1 asli | Klon run1 | Run2 asli | Klon run2 |
|---|---|---|---|---|
| Andi | 1.507 | 2.440 | 3.080 | 3.550 |
| Bunga | 1.171 | 777 | 888 | 2.928 |
| Citra | 1.802 | 2.233 | 1.702 | 3.072 |
| Dimas | 753 | 797 | 984 | 2.061 |
| Eka | 5.392 | 1.451 | 3.084 | 3.106 |
| Fajar | 777 | 1.927 | 840 | 2.336 |
| Gita | 1.221 | 1.658 | 1.045 | 1.361 |
| Hadi | 728 | 621 | 942 | 1.471 |

Selisih besar artinya hasil agent lebih banyak ditentukan momen spesifik daripada gaya umumnya.

## 2a. Sebaran kekayaan klon run1

| Orang | p10 | p25 | Median | p75 | p90 | P(≥1 M) | Dunia asli ada di persentil | Rata-rata tahun nganggur |
|---|---|---|---|---|---|---|---|---|
| Eka | 1.196 | 1.716 | **2.442** | 3.285 | 4.301 | 94% | p17 | 0.3 |
| Fajar | 1.323 | 1.791 | **2.439** | 3.142 | 3.723 | 98% | p30 | 0.3 |
| Andi | 1.286 | 1.636 | **2.065** | 2.810 | 3.636 | 94% | p64 | 0.4 |
| Citra | 1.212 | 1.561 | **2.031** | 2.647 | 3.170 | 94% | p56 | 0.6 |
| Gita | 1.102 | 1.496 | **1.933** | 2.547 | 3.126 | 92% | p38 | 0.1 |
| Dimas | 745 | 1.210 | **1.582** | 2.164 | 2.828 | 82% | p12 | 0.5 |
| Bunga | 731 | 996 | **1.512** | 2.191 | 3.165 | 74% | p12 | 0.0 |
| Hadi | 550 | 800 | **1.322** | 1.941 | 2.915 | 68% | p14 | 0.0 |

Kolom "dunia asli" menunjukkan seberapa beruntung dunia run itu untuk strategi tersebut. Catatan: untuk run1, dunia asli memakai aturan lama run1, jadi perbandingannya sedikit kasar.

## 2b. Sebaran kekayaan klon run2

| Orang | p10 | p25 | Median | p75 | p90 | P(≥1 M) | Dunia asli ada di persentil | Rata-rata tahun nganggur |
|---|---|---|---|---|---|---|---|---|
| Andi | 2.148 | 2.514 | **3.163** | 4.001 | 4.981 | 100% | p58 | 0.2 |
| Eka | 1.487 | 2.132 | **2.898** | 3.558 | 4.512 | 98% | p59 | 0.2 |
| Citra | 1.006 | 1.528 | **2.201** | 2.892 | 3.588 | 90% | p80 | 0.7 |
| Gita | 1.201 | 1.599 | **2.031** | 2.563 | 3.057 | 96% | p16 | 0.1 |
| Bunga | 972 | 1.387 | **2.000** | 2.709 | 3.508 | 88% | p79 | 0.0 |
| Fajar | 968 | 1.364 | **1.856** | 2.481 | 3.364 | 87% | p71 | 0.5 |
| Dimas | 802 | 1.135 | **1.494** | 1.965 | 2.365 | 82% | p78 | 0.5 |
| Hadi | 486 | 730 | **1.158** | 1.620 | 1.971 | 60% | p69 | 0.0 |

Kolom "dunia asli" menunjukkan seberapa beruntung dunia run itu untuk strategi tersebut. Catatan: untuk run1, dunia asli memakai aturan lama run1, jadi perbandingannya sedikit kasar.

## 3. Strategi agent vs bot default di dunia yang sama

Selisih dihitung per dunia (klon − bot default sejurusan), jadi nasib ekonominya sama persis.

| Orang | Median selisih run1 | Klon run1 menang | Median selisih run2 | Klon run2 menang | Median bot default |
|---|---|---|---|---|---|
| Andi | -935 | 15% | -142 | 46% | 3.287 |
| Bunga | -1.492 | 8% | -1.102 | 17% | 3.177 |
| Citra | -732 | 24% | -612 | 28% | 2.886 |
| Dimas | -862 | 13% | -1.000 | 10% | 2.482 |
| Eka | -150 | 46% | +180 | 56% | 2.471 |
| Fajar | -444 | 31% | -910 | 22% | 2.795 |
| Gita | -361 | 23% | -285 | 34% | 2.359 |
| Hadi | +329 | 67% | +80 | 55% | 1.013 |

## 4. Nasib vs keputusan

Lebar nasib = jarak p10–p90 klon yang sama di dunia berbeda. Efek keputusan = beda median klon run1 dan run2 (orang sejurusan, keputusan beda).

| Jurusan (orang) | Lebar nasib run1 | Lebar nasib run2 | Efek keputusan run1 vs run2 |
|---|---|---|---|
| informatika (Andi) | 2.350 | 2.833 | 1.099 |
| kedokteran (Bunga) | 2.434 | 2.536 | 488 |
| akuntansi (Citra) | 1.958 | 2.582 | 170 |
| sipil (Dimas) | 2.083 | 1.563 | 88 |
| hukum (Eka) | 3.105 | 3.025 | 456 |
| manajemen (Fajar) | 2.400 | 2.396 | 582 |
| dkv (Gita) | 2.024 | 1.856 | 98 |
| pendidikan (Hadi) | 2.365 | 1.485 | 164 |

## 5. Seberapa sering tiap orang jadi yang terkaya

| Orang | Klon run1 | Klon run2 |
|---|---|---|
| Andi | 12% | 44% |
| Bunga | 10% | 10% |
| Citra | 10% | 8% |
| Dimas | 3% | 2% |
| Eka | 30% | 29% |
| Fajar | 22% | 6% |
| Gita | 7% | 2% |
| Hadi | 6% | 0% |

## 6. Setelan klon

| Klon | Saham | Biaya hidup maks | Kerja+lembur | Sampingan | Lamaran/th | Kota | Jalur karier | Nikah/anak | Rumah | Bantu ortu |
|---|---|---|---|---|---|---|---|---|---|---|
| Andi run1 | 35% | 0.85 | 48 | 7 | 2 | lokal | it_korporat, it_startup | 27 th / 2 anak | subsidi umur 24, DP 1% | 0.11 |
| Bunga run1 | 32% | 0.90 | 59 | 0 | 0 | lokal | dr_pns, dr_umum, dr_spesialis | 26 th / 2 anak | kecil umur 25, DP 20% | 0.06 |
| Citra run1 | 30% | 0.75 | 58 | 0 | 1 | lokal | ak_big4, ak_pns | 24 th / 2 anak | subsidi umur 22, DP 1% | 0.06 |
| Dimas run1 | 35% | 0.75 | 55 | 2 | 0 | lokal | mj_korporat | 26 th / 2 anak | kecil umur 25, DP 30% | 0.16 |
| Eka run1 | 47% | 0.30 | 58 | 0 | 1 | lokal | hk_firma_top, hk_inhouse | 30 th / 2 anak | kecil umur 27, DP 30% | 0.09 |
| Fajar run1 | 30% | 0.90 | 33 | 11 | 2 | bebas | ak_industri, mj_korporat | 25 th / 1 anak | subsidi umur 24, DP 10% | 0.36 |
| Gita run1 | 35% | 0.85 | 49 | 10 | 1 | bebas | dkv_agency, dkv_uiux | 26 th / 2 anak | kecil umur 25, DP 20% | 0.16 |
| Hadi run1 | 38% | 0.30 | 55 | 6 | 0 | lokal | gr_pns, gr_pppk | 24 th / 2 anak | subsidi umur 23, DP 1% | 0.12 |
| Andi run2 | 38% | 0.65 | 44 | 11 | 2 | bebas | dkv_uiux, it_korporat, it_pns | tidak | subsidi umur 24, DP 1% | 0.11 |
| Bunga run2 | 26% | 0.70 | 55 | 1 | 0 | lokal | dr_pns, dr_umum, dr_spesialis | 30 th / 2 anak | kecil umur 28, DP 20% | 0.16 |
| Citra run2 | 24% | 0.65 | 58 | 1 | 0 | lokal | ak_pns | 24 th / 2 anak | subsidi umur 22, DP 1% | 0.12 |
| Dimas run2 | 28% | 0.90 | 55 | 2 | 0 | lokal | sp_pns | 26 th / 2 anak | subsidi umur 23, DP 10% | 0.16 |
| Eka run2 | 32% | 0.50 | 56 | 0 | 3 | bebas | hk_inhouse | 35 th / 2 anak | kecil umur 30, DP 50% | 0.11 |
| Fajar run2 | 26% | 0.85 | 51 | 3 | 0 | lokal | mj_korporat, pns_umum | 24 th / 2 anak | subsidi umur 23, DP 1% | 0.08 |
| Gita run2 | 24% | 0.90 | 43 | 14 | 2 | bebas | dkv_agency, dkv_uiux | 25 th / 2 anak | kecil umur 33, DP 100% | 0.14 |
| Hadi run2 | 23% | 0.85 | 54 | 8 | 0 | lokal | gr_pns, gr_pppk | 27 th / 2 anak | subsidi umur 26, DP 1% | 0.14 |
