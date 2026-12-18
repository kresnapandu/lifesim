# Monte Carlo per player: klon kepribadian di 200 dunia

Setiap agent LLM dari run1 dan run2 diubah jadi bot yang meniru keputusannya: porsi investasi, pembagian waktu, jalur karier yang dipilih, umur menikah dan punya anak, kapan dan rumah apa yang dibeli, bantuan ke orang tua, dan sikap saat pasar jatuh. Batas biaya hidup klon di-fit supaya rasio pengeluaran terhadap pendapatannya sama dengan agent aslinya. Klon lalu hidup di dunia ekonomi acak yang sama untuk semua (dunia 1000–1199), bersama bot default sebagai pembanding berpasangan.

Semua angka adalah kekayaan bersih riil di umur 40 (2049), dalam juta rupiah harga 2027.

**Batasan:** klon hanya meniru garis besar. Momen spesifik, seperti tawaran kerja mana yang diambil atau kapan resign, tidak ikut tertiru. Jadi angka klon adalah "orang dengan gaya hidup dan pilihan seperti dia", bukan agent itu sendiri.

## 1. Seberapa mirip klon dengan aslinya (dunia asli, aturan asli)

| Orang | Run1 asli | Klon run1 | Run2 asli | Klon run2 |
|---|---|---|---|---|
| Andi | 1.507 | 1.964 | 3.080 | 2.271 |
| Bunga | 1.171 | 665 | 888 | 2.538 |
| Citra | 1.802 | 1.875 | 1.702 | 2.508 |
| Dimas | 753 | 625 | 984 | 1.440 |
| Eka | 5.392 | 1.202 | 3.084 | 2.369 |
| Fajar | 777 | 1.660 | 840 | 1.816 |
| Gita | 1.221 | 1.385 | 1.045 | 1.096 |
| Hadi | 728 | 496 | 942 | 1.212 |

Selisih besar artinya hasil agent lebih banyak ditentukan momen spesifik daripada gaya umumnya.

## 2a. Sebaran kekayaan klon run1

| Orang | p10 | p25 | Median | p75 | p90 | P(≥1 M) | Dunia asli ada di persentil | Rata-rata tahun nganggur |
|---|---|---|---|---|---|---|---|---|
| Fajar | 1.177 | 1.568 | **2.136** | 2.647 | 3.018 | 96% | p29 | 0.3 |
| Eka | 956 | 1.417 | **1.930** | 2.736 | 3.390 | 89% | p17 | 0.3 |
| Citra | 1.021 | 1.350 | **1.746** | 2.223 | 2.570 | 90% | p61 | 0.6 |
| Andi | 1.075 | 1.382 | **1.742** | 2.126 | 2.723 | 92% | p66 | 0.4 |
| Gita | 984 | 1.302 | **1.664** | 2.082 | 2.401 | 90% | p32 | 0.1 |
| Dimas | 619 | 976 | **1.297** | 1.739 | 2.225 | 72% | p10 | 0.5 |
| Bunga | 591 | 898 | **1.247** | 1.926 | 2.880 | 66% | p12 | 0.0 |
| Hadi | 404 | 736 | **1.089** | 1.536 | 2.188 | 58% | p15 | 0.0 |

Kolom "dunia asli" menunjukkan seberapa beruntung dunia run itu untuk strategi tersebut. Catatan: untuk run1, dunia asli memakai aturan lama run1, jadi perbandingannya sedikit kasar.

## 2b. Sebaran kekayaan klon run2

| Orang | p10 | p25 | Median | p75 | p90 | P(≥1 M) | Dunia asli ada di persentil | Rata-rata tahun nganggur |
|---|---|---|---|---|---|---|---|---|
| Eka | 1.313 | 1.873 | **2.415** | 3.193 | 3.799 | 96% | p46 | 0.2 |
| Andi | 1.446 | 1.826 | **2.196** | 2.551 | 3.136 | 100% | p54 | 0.2 |
| Citra | 904 | 1.370 | **1.917** | 2.458 | 3.088 | 88% | p76 | 0.7 |
| Gita | 1.073 | 1.378 | **1.754** | 2.121 | 2.639 | 93% | p11 | 0.1 |
| Bunga | 897 | 1.242 | **1.707** | 2.401 | 3.217 | 86% | p78 | 0.0 |
| Fajar | 868 | 1.168 | **1.616** | 2.180 | 2.729 | 82% | p60 | 0.5 |
| Dimas | 728 | 998 | **1.256** | 1.653 | 1.986 | 75% | p64 | 0.5 |
| Hadi | 476 | 707 | **1.032** | 1.341 | 1.741 | 53% | p64 | 0.0 |

Kolom "dunia asli" menunjukkan seberapa beruntung dunia run itu untuk strategi tersebut. Catatan: untuk run1, dunia asli memakai aturan lama run1, jadi perbandingannya sedikit kasar.

## 3. Strategi agent vs bot default di dunia yang sama

Selisih dihitung per dunia (klon − bot default sejurusan), jadi nasib ekonominya sama persis.

| Orang | Median selisih run1 | Klon run1 menang | Median selisih run2 | Klon run2 menang | Median bot default |
|---|---|---|---|---|---|
| Andi | -1.078 | 12% | -716 | 21% | 2.969 |
| Bunga | -1.245 | 9% | -764 | 18% | 2.718 |
| Citra | -580 | 25% | -384 | 34% | 2.423 |
| Dimas | -726 | 15% | -690 | 10% | 2.056 |
| Eka | -140 | 45% | +260 | 60% | 2.067 |
| Fajar | -250 | 34% | -740 | 23% | 2.408 |
| Gita | -294 | 27% | -181 | 37% | 1.962 |
| Hadi | +281 | 66% | +99 | 58% | 871 |

## 4. Nasib vs keputusan

Lebar nasib = jarak p10–p90 klon yang sama di dunia berbeda. Efek keputusan = beda median klon run1 dan run2 (orang sejurusan, keputusan beda).

| Jurusan (orang) | Lebar nasib run1 | Lebar nasib run2 | Efek keputusan run1 vs run2 |
|---|---|---|---|
| informatika (Andi) | 1.648 | 1.689 | 454 |
| kedokteran (Bunga) | 2.289 | 2.320 | 461 |
| akuntansi (Citra) | 1.549 | 2.184 | 171 |
| sipil (Dimas) | 1.606 | 1.258 | 41 |
| hukum (Eka) | 2.434 | 2.486 | 484 |
| manajemen (Fajar) | 1.841 | 1.861 | 519 |
| dkv (Gita) | 1.417 | 1.566 | 90 |
| pendidikan (Hadi) | 1.784 | 1.266 | 58 |

## 5. Seberapa sering tiap orang jadi yang terkaya

| Orang | Klon run1 | Klon run2 |
|---|---|---|
| Andi | 12% | 14% |
| Bunga | 10% | 17% |
| Citra | 12% | 14% |
| Dimas | 4% | 2% |
| Eka | 27% | 39% |
| Fajar | 26% | 8% |
| Gita | 6% | 4% |
| Hadi | 3% | 0% |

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
| Andi run2 | 38% | 0.85 | 44 | 11 | 2 | bebas | dkv_uiux, it_korporat, it_pns | tidak | subsidi umur 24, DP 1% | 0.11 |
| Bunga run2 | 26% | 0.70 | 55 | 1 | 0 | lokal | dr_pns, dr_umum, dr_spesialis | 30 th / 2 anak | kecil umur 28, DP 20% | 0.16 |
| Citra run2 | 24% | 0.65 | 58 | 1 | 0 | lokal | ak_pns | 24 th / 2 anak | subsidi umur 22, DP 1% | 0.12 |
| Dimas run2 | 28% | 0.90 | 55 | 2 | 0 | lokal | sp_pns | 26 th / 2 anak | subsidi umur 23, DP 10% | 0.16 |
| Eka run2 | 32% | 0.50 | 56 | 0 | 3 | bebas | hk_inhouse | 35 th / 2 anak | kecil umur 30, DP 50% | 0.11 |
| Fajar run2 | 26% | 0.85 | 51 | 3 | 0 | lokal | mj_korporat, pns_umum | 24 th / 2 anak | subsidi umur 23, DP 1% | 0.08 |
| Gita run2 | 24% | 0.90 | 43 | 14 | 2 | bebas | dkv_agency, dkv_uiux | 25 th / 2 anak | kecil umur 33, DP 100% | 0.14 |
| Hadi run2 | 23% | 0.85 | 54 | 8 | 0 | lokal | gr_pns, gr_pppk | 27 th / 2 anak | subsidi umur 26, DP 1% | 0.14 |
