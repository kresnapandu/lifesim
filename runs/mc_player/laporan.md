# Monte Carlo per player: klon kepribadian di 200 dunia

Setiap agent LLM dari run1, run2, run3 diubah jadi bot yang meniru keputusannya: porsi investasi, pembagian waktu, jalur karier yang dipilih, umur menikah dan punya anak, kapan dan rumah apa yang dibeli, bantuan ke orang tua, dan sikap saat pasar jatuh. Batas biaya hidup klon di-fit supaya rasio pengeluaran terhadap pendapatannya sama dengan agent aslinya. Klon lalu hidup di dunia ekonomi acak yang sama untuk semua (dunia 1000–1199), bersama bot default sebagai pembanding berpasangan.

Semua angka adalah kekayaan bersih riil di umur 40 (2049), dalam juta rupiah harga 2027.

**Batasan:** klon hanya meniru garis besar. Momen spesifik, seperti tawaran kerja mana yang diambil atau kapan resign, tidak ikut tertiru. Jadi angka klon adalah "orang dengan gaya hidup dan pilihan seperti dia", bukan agent itu sendiri.

## 1. Seberapa mirip klon dengan aslinya (dunia asli, aturan asli)

| Orang | Run1 asli | Klon run1 | Run2 asli | Klon run2 | Run3 asli | Klon run3 |
|---|---|---|---|---|---|---|
| Andi | 1.507 | 2.440 | 3.080 | 3.550 | 1.346 | 1.081 |
| Bunga | 1.171 | 1.385 | 888 | 2.928 | 806 | 1.134 |
| Citra | 1.802 | 2.233 | 1.702 | 3.072 | 843 | 812 |
| Dimas | 753 | 797 | 984 | 2.061 | 1.082 | 550 |
| Eka | 5.392 | 1.451 | 3.084 | 3.106 | 892 | 1.144 |
| Fajar | 777 | 1.927 | 840 | 2.438 | 959 | 1.192 |
| Gita | 1.221 | 1.658 | 1.045 | 1.529 | 1.530 | 3.011 |
| Hadi | 728 | 621 | 942 | 1.471 | 563 | 374 |

Selisih besar artinya hasil agent lebih banyak ditentukan momen spesifik daripada gaya umumnya.

## 2a. Sebaran kekayaan klon run1

| Orang | p10 | p25 | Median | p75 | p90 | P(≥1 M) | Dunia asli ada di persentil | Rata-rata tahun nganggur |
|---|---|---|---|---|---|---|---|---|
| Eka | 1.134 | 1.585 | **2.303** | 2.935 | 3.957 | 94% | p20 | 0.3 |
| Fajar | 1.248 | 1.656 | **2.297** | 3.062 | 3.607 | 97% | p34 | 0.3 |
| Andi | 1.245 | 1.641 | **2.048** | 2.795 | 3.542 | 94% | p66 | 0.4 |
| Citra | 1.145 | 1.528 | **2.009** | 2.642 | 3.170 | 94% | p58 | 0.6 |
| Gita | 994 | 1.400 | **1.775** | 2.428 | 2.901 | 90% | p43 | 0.1 |
| Dimas | 754 | 1.194 | **1.531** | 2.080 | 2.828 | 80% | p10 | 0.5 |
| Bunga | 711 | 1.062 | **1.520** | 2.235 | 3.095 | 78% | p44 | 0.0 |
| Hadi | 519 | 763 | **1.184** | 1.621 | 2.123 | 60% | p16 | 0.0 |

Kolom "dunia asli" menunjukkan seberapa beruntung dunia run itu untuk strategi tersebut. Catatan: dunia asli memakai aturan lama run itu, jadi perbandingannya sedikit kasar.

## 2b. Sebaran kekayaan klon run2

| Orang | p10 | p25 | Median | p75 | p90 | P(≥1 M) | Dunia asli ada di persentil | Rata-rata tahun nganggur |
|---|---|---|---|---|---|---|---|---|
| Andi | 2.148 | 2.514 | **3.163** | 4.001 | 4.981 | 100% | p58 | 0.2 |
| Eka | 1.474 | 2.042 | **2.775** | 3.513 | 4.512 | 98% | p60 | 0.2 |
| Citra | 999 | 1.499 | **2.099** | 2.841 | 3.522 | 90% | p80 | 0.7 |
| Gita | 1.314 | 1.631 | **2.032** | 2.538 | 3.220 | 97% | p20 | 0.1 |
| Fajar | 995 | 1.384 | **1.865** | 2.580 | 3.352 | 90% | p72 | 0.5 |
| Bunga | 944 | 1.348 | **1.811** | 2.467 | 3.398 | 86% | p84 | 0.0 |
| Dimas | 812 | 1.094 | **1.460** | 1.923 | 2.349 | 80% | p78 | 0.5 |
| Hadi | 493 | 724 | **1.150** | 1.530 | 1.929 | 60% | p73 | 0.0 |

Kolom "dunia asli" menunjukkan seberapa beruntung dunia run itu untuk strategi tersebut. Catatan: dunia asli memakai aturan lama run itu, jadi perbandingannya sedikit kasar.

## 2c. Sebaran kekayaan klon run3

| Orang | p10 | p25 | Median | p75 | p90 | P(≥1 M) | Dunia asli ada di persentil | Rata-rata tahun nganggur |
|---|---|---|---|---|---|---|---|---|
| Citra | 1.597 | 2.244 | **2.989** | 3.564 | 4.142 | 98% | p0 | 0.3 |
| Andi | 1.434 | 1.790 | **2.326** | 3.041 | 3.658 | 98% | p2 | 0.3 |
| Gita | 1.424 | 1.751 | **2.310** | 2.898 | 3.249 | 97% | p79 | 0.1 |
| Fajar | 1.024 | 1.323 | **1.832** | 2.351 | 3.290 | 90% | p17 | 0.5 |
| Bunga | 1.026 | 1.301 | **1.675** | 2.029 | 2.333 | 92% | p14 | 0.0 |
| Eka | 870 | 1.067 | **1.390** | 1.713 | 2.093 | 84% | p28 | 0.2 |
| Dimas | 636 | 974 | **1.351** | 1.751 | 2.128 | 74% | p6 | 0.4 |
| Hadi | 364 | 596 | **950** | 1.422 | 1.798 | 46% | p11 | 0.0 |

Kolom "dunia asli" menunjukkan seberapa beruntung dunia run itu untuk strategi tersebut. Catatan: dunia asli memakai aturan lama run itu, jadi perbandingannya sedikit kasar.

## 3. Strategi agent vs bot default di dunia yang sama

Selisih dihitung per dunia (klon − bot default sejurusan), jadi nasib ekonominya sama persis.

| Orang | Median selisih run1 | Klon run1 menang | Median selisih run2 | Klon run2 menang | Median selisih run3 | Klon run3 menang | Median bot default |
|---|---|---|---|---|---|---|---|
| Andi | -927 | 14% | -68 | 48% | -733 | 16% | 3.196 |
| Bunga | -1.229 | 10% | -1.210 | 18% | -1.436 | 11% | 3.035 |
| Citra | -578 | 26% | -480 | 30% | -39 | 48% | 2.763 |
| Dimas | -755 | 15% | -873 | 11% | -1.033 | 8% | 2.444 |
| Eka | -187 | 41% | +233 | 59% | -1.000 | 14% | 2.320 |
| Fajar | -305 | 35% | -798 | 22% | -831 | 17% | 2.627 |
| Gita | -350 | 25% | -104 | 44% | +16 | 51% | 2.201 |
| Hadi | +173 | 63% | +108 | 57% | -37 | 47% | 958 |

## 4. Nasib vs keputusan

Lebar nasib = jarak p10–p90 klon yang sama di dunia berbeda. Efek keputusan = jarak median klon tertinggi dan terendah antar-run (orang sejurusan, keputusan beda).

| Jurusan (orang) | Lebar nasib run1 | Lebar nasib run2 | Lebar nasib run3 | Efek keputusan antar-run |
|---|---|---|---|---|
| informatika (Andi) | 2.297 | 2.833 | 2.224 | 1.116 |
| kedokteran (Bunga) | 2.384 | 2.453 | 1.307 | 291 |
| akuntansi (Citra) | 2.025 | 2.522 | 2.545 | 980 |
| sipil (Dimas) | 2.074 | 1.536 | 1.492 | 180 |
| hukum (Eka) | 2.823 | 3.038 | 1.223 | 1.385 |
| manajemen (Fajar) | 2.360 | 2.358 | 2.266 | 466 |
| dkv (Gita) | 1.907 | 1.906 | 1.825 | 535 |
| pendidikan (Hadi) | 1.604 | 1.436 | 1.434 | 234 |

## 5. Seberapa sering tiap orang jadi yang terkaya

| Orang | Klon run1 | Klon run2 | Klon run3 |
|---|---|---|---|
| Andi | 13% | 44% | 24% |
| Bunga | 13% | 8% | 0% |
| Citra | 13% | 8% | 52% |
| Dimas | 4% | 1% | 1% |
| Eka | 26% | 30% | 0% |
| Fajar | 27% | 7% | 8% |
| Gita | 4% | 2% | 16% |
| Hadi | 0% | 0% | 0% |

## 6. Setelan klon

| Klon | Saham | Biaya hidup maks | Kerja+lembur | Sampingan | Lamaran/th | Kota | Jalur karier | Nikah/anak | Rumah | Bantu ortu |
|---|---|---|---|---|---|---|---|---|---|---|
| Andi run1 | 35% | 0.85 | 48 | 7 | 2 | lokal | it_korporat, it_startup | 27 th / 2 anak | subsidi umur 24, DP 1% | 0.11 |
| Bunga run1 | 32% | 0.85 | 59 | 0 | 0 | lokal | dr_pns, dr_umum, dr_spesialis | 26 th / 2 anak | kecil umur 25, DP 20% | 0.06 |
| Citra run1 | 30% | 0.75 | 58 | 0 | 1 | lokal | ak_big4, ak_pns | 24 th / 2 anak | subsidi umur 22, DP 1% | 0.06 |
| Dimas run1 | 35% | 0.75 | 55 | 2 | 0 | lokal | mj_korporat | 26 th / 2 anak | kecil umur 25, DP 30% | 0.16 |
| Eka run1 | 47% | 0.45 | 58 | 0 | 1 | lokal | hk_firma_top, hk_inhouse | 30 th / 2 anak | kecil umur 27, DP 30% | 0.09 |
| Fajar run1 | 30% | 0.90 | 33 | 11 | 2 | bebas | ak_industri, mj_korporat | 25 th / 1 anak | subsidi umur 24, DP 10% | 0.36 |
| Gita run1 | 35% | 0.85 | 49 | 10 | 1 | bebas | dkv_agency, dkv_uiux | 26 th / 2 anak | kecil umur 25, DP 20% | 0.16 |
| Hadi run1 | 38% | 0.80 | 55 | 6 | 0 | lokal | gr_pns, gr_pppk | 24 th / 2 anak | subsidi umur 23, DP 1% | 0.12 |
| Andi run2 | 38% | 0.65 | 44 | 11 | 2 | bebas | dkv_uiux, it_korporat, it_pns | tidak | subsidi umur 24, DP 1% | 0.11 |
| Bunga run2 | 26% | 0.75 | 55 | 1 | 0 | lokal | dr_pns, dr_umum, dr_spesialis | 30 th / 2 anak | kecil umur 28, DP 20% | 0.16 |
| Citra run2 | 24% | 0.65 | 58 | 1 | 0 | lokal | ak_pns | 24 th / 2 anak | subsidi umur 22, DP 1% | 0.12 |
| Dimas run2 | 28% | 0.90 | 55 | 2 | 0 | lokal | sp_pns | 26 th / 2 anak | subsidi umur 23, DP 10% | 0.16 |
| Eka run2 | 32% | 0.50 | 56 | 0 | 3 | bebas | hk_inhouse | 35 th / 2 anak | kecil umur 30, DP 50% | 0.11 |
| Fajar run2 | 26% | 0.80 | 51 | 3 | 0 | lokal | mj_korporat, pns_umum | 24 th / 2 anak | subsidi umur 23, DP 1% | 0.08 |
| Gita run2 | 24% | 0.75 | 43 | 14 | 2 | bebas | dkv_agency, dkv_uiux | 25 th / 2 anak | kecil umur 33, DP 100% | 0.14 |
| Hadi run2 | 23% | 0.85 | 54 | 8 | 0 | lokal | gr_pns, gr_pppk | 27 th / 2 anak | subsidi umur 26, DP 1% | 0.14 |
| Andi run3 | 25% | 0.80 | 41 | 14 | 2 | lokal | it_korporat, it_pns, it_startup, mj_korporat | 25 th / 2 anak | kecil umur 25, DP 30% | 0.07 |
| Bunga run3 | 20% | 0.80 | 59 | 3 | 0 | lokal | dr_pns, dr_umum | 26 th / 2 anak | subsidi umur 26, DP 1% | 0.23 |
| Citra run3 | 19% | 0.75 | 40 | 2 | 1 | bebas | ak_big4, ak_industri, ak_pns | 35 th / 1 anak | subsidi umur 27, DP 1% | 0.11 |
| Dimas run3 | 16% | 0.85 | 55 | 1 | 0 | lokal | sp_konsultan, sp_pns | 28 th / 2 anak | subsidi umur 23, DP 1% | 0.12 |
| Eka run3 | 14% | 0.85 | 43 | 2 | 1 | lokal | hk_firma_kecil, hk_jaksa | 29 th / 2 anak | subsidi umur 26, DP 1% | 0.09 |
| Fajar run3 | 30% | 0.90 | 44 | 6 | 1 | lokal | it_korporat, mj_korporat, pns_umum | 24 th / 2 anak | subsidi umur 24, DP 1% | 0.28 |
| Gita run3 | 22% | 0.65 | 40 | 13 | 2 | bebas | dkv_agency, dkv_uiux | 28 th / 2 anak | kecil umur 28, DP 25% | 0.12 |
| Hadi run3 | 27% | 0.80 | 54 | 4 | 0 | lokal | gr_pns, gr_swasta | 24 th / 2 anak | subsidi umur 24, DP 1% | 0.08 |
