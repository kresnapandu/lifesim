# Monte Carlo per player: klon kepribadian di 200 dunia

Setiap agent LLM dari run1 dan run2 diubah jadi bot yang meniru keputusannya: porsi investasi, pembagian waktu, jalur karier yang dipilih, umur menikah dan punya anak, kapan dan rumah apa yang dibeli, bantuan ke orang tua, dan sikap saat pasar jatuh. Batas biaya hidup klon di-fit supaya rasio pengeluaran terhadap pendapatannya sama dengan agent aslinya. Klon lalu hidup di dunia ekonomi acak yang sama untuk semua (dunia 1000–1199), bersama bot default sebagai pembanding berpasangan.

Semua angka adalah kekayaan bersih riil di umur 40 (2049), dalam juta rupiah harga 2027.

**Batasan:** klon hanya meniru garis besar. Momen spesifik, seperti tawaran kerja mana yang diambil atau kapan resign, tidak ikut tertiru. Jadi angka klon adalah "orang dengan gaya hidup dan pilihan seperti dia", bukan agent itu sendiri.

## 1. Seberapa mirip klon dengan aslinya (dunia asli, aturan asli)

| Orang | Run1 asli | Klon run1 | Run2 asli | Klon run2 |
|---|---|---|---|---|
| Andi | 1.507 | 2.432 | 3.080 | 3.493 |
| Bunga | 1.171 | 783 | 888 | 2.949 |
| Citra | 1.802 | 2.225 | 1.702 | 3.068 |
| Dimas | 753 | 789 | 984 | 2.057 |
| Eka | 5.392 | 1.445 | 3.084 | 3.106 |
| Fajar | 777 | 1.922 | 840 | 2.332 |
| Gita | 1.221 | 1.646 | 1.045 | 1.392 |
| Hadi | 728 | 613 | 942 | 1.471 |

Selisih besar artinya hasil agent lebih banyak ditentukan momen spesifik daripada gaya umumnya.

## 2a. Sebaran kekayaan klon run1

| Orang | p10 | p25 | Median | p75 | p90 | P(≥1 M) | Dunia asli ada di persentil | Rata-rata tahun nganggur |
|---|---|---|---|---|---|---|---|---|
| Eka | 1.190 | 1.738 | **2.428** | 3.341 | 4.341 | 93% | p16 | 0.3 |
| Fajar | 1.323 | 1.771 | **2.396** | 3.131 | 3.706 | 98% | p30 | 0.3 |
| Andi | 1.281 | 1.625 | **2.042** | 2.794 | 3.575 | 94% | p65 | 0.4 |
| Citra | 1.200 | 1.549 | **2.021** | 2.621 | 3.180 | 94% | p57 | 0.6 |
| Gita | 1.089 | 1.491 | **1.939** | 2.462 | 3.033 | 92% | p35 | 0.1 |
| Dimas | 763 | 1.174 | **1.533** | 2.121 | 2.886 | 82% | p11 | 0.5 |
| Bunga | 621 | 923 | **1.370** | 2.100 | 3.105 | 70% | p16 | 0.0 |
| Hadi | 543 | 855 | **1.318** | 1.943 | 2.908 | 70% | p13 | 0.0 |

Kolom "dunia asli" menunjukkan seberapa beruntung dunia run itu untuk strategi tersebut. Catatan: untuk run1, dunia asli memakai aturan lama run1, jadi perbandingannya sedikit kasar.

## 2b. Sebaran kekayaan klon run2

| Orang | p10 | p25 | Median | p75 | p90 | P(≥1 M) | Dunia asli ada di persentil | Rata-rata tahun nganggur |
|---|---|---|---|---|---|---|---|---|
| Eka | 1.484 | 2.128 | **2.851** | 3.539 | 4.503 | 98% | p60 | 0.2 |
| Andi | 1.769 | 2.301 | **2.773** | 3.515 | 4.402 | 100% | p74 | 0.2 |
| Citra | 997 | 1.508 | **2.179** | 2.883 | 3.568 | 90% | p81 | 0.7 |
| Gita | 1.175 | 1.571 | **1.997** | 2.561 | 3.067 | 96% | p18 | 0.1 |
| Bunga | 964 | 1.392 | **1.954** | 2.682 | 3.421 | 89% | p80 | 0.0 |
| Fajar | 958 | 1.338 | **1.832** | 2.441 | 3.362 | 86% | p72 | 0.5 |
| Dimas | 799 | 1.100 | **1.480** | 1.957 | 2.363 | 82% | p79 | 0.5 |
| Hadi | 495 | 763 | **1.146** | 1.577 | 1.954 | 60% | p70 | 0.0 |

Kolom "dunia asli" menunjukkan seberapa beruntung dunia run itu untuk strategi tersebut. Catatan: untuk run1, dunia asli memakai aturan lama run1, jadi perbandingannya sedikit kasar.

## 3. Strategi agent vs bot default di dunia yang sama

Selisih dihitung per dunia (klon − bot default sejurusan), jadi nasib ekonominya sama persis.

| Orang | Median selisih run1 | Klon run1 menang | Median selisih run2 | Klon run2 menang | Median bot default |
|---|---|---|---|---|---|
| Andi | -1.235 | 12% | -603 | 26% | 3.520 |
| Bunga | -1.629 | 8% | -1.067 | 16% | 3.199 |
| Citra | -734 | 24% | -588 | 28% | 2.881 |
| Dimas | -872 | 16% | -984 | 8% | 2.549 |
| Eka | +18 | 52% | +254 | 57% | 2.436 |
| Fajar | -461 | 30% | -947 | 20% | 2.792 |
| Gita | -376 | 23% | -297 | 32% | 2.343 |
| Hadi | +352 | 66% | +85 | 56% | 985 |

## 4. Nasib vs keputusan

Lebar nasib = jarak p10–p90 klon yang sama di dunia berbeda. Efek keputusan = beda median klon run1 dan run2 (orang sejurusan, keputusan beda).

| Jurusan (orang) | Lebar nasib run1 | Lebar nasib run2 | Efek keputusan run1 vs run2 |
|---|---|---|---|
| informatika (Andi) | 2.294 | 2.633 | 731 |
| kedokteran (Bunga) | 2.485 | 2.456 | 584 |
| akuntansi (Citra) | 1.980 | 2.571 | 157 |
| sipil (Dimas) | 2.123 | 1.564 | 53 |
| hukum (Eka) | 3.151 | 3.019 | 423 |
| manajemen (Fajar) | 2.383 | 2.404 | 564 |
| dkv (Gita) | 1.943 | 1.892 | 58 |
| pendidikan (Hadi) | 2.366 | 1.459 | 172 |

## 5. Seberapa sering tiap orang jadi yang terkaya

| Orang | Klon run1 | Klon run2 |
|---|---|---|
| Andi | 12% | 30% |
| Bunga | 8% | 12% |
| Citra | 10% | 10% |
| Dimas | 3% | 2% |
| Eka | 32% | 36% |
| Fajar | 22% | 8% |
| Gita | 6% | 3% |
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
| Andi run2 | 38% | 0.85 | 44 | 11 | 2 | bebas | dkv_uiux, it_korporat, it_pns | tidak | subsidi umur 24, DP 1% | 0.11 |
| Bunga run2 | 26% | 0.70 | 55 | 1 | 0 | lokal | dr_pns, dr_umum, dr_spesialis | 30 th / 2 anak | kecil umur 28, DP 20% | 0.16 |
| Citra run2 | 24% | 0.65 | 58 | 1 | 0 | lokal | ak_pns | 24 th / 2 anak | subsidi umur 22, DP 1% | 0.12 |
| Dimas run2 | 28% | 0.90 | 55 | 2 | 0 | lokal | sp_pns | 26 th / 2 anak | subsidi umur 23, DP 10% | 0.16 |
| Eka run2 | 32% | 0.50 | 56 | 0 | 3 | bebas | hk_inhouse | 35 th / 2 anak | kecil umur 30, DP 50% | 0.11 |
| Fajar run2 | 26% | 0.85 | 51 | 3 | 0 | lokal | mj_korporat, pns_umum | 24 th / 2 anak | subsidi umur 23, DP 1% | 0.08 |
| Gita run2 | 24% | 0.90 | 43 | 14 | 2 | bebas | dkv_agency, dkv_uiux | 25 th / 2 anak | kecil umur 33, DP 100% | 0.14 |
| Hadi run2 | 23% | 0.85 | 54 | 8 | 0 | lokal | gr_pns, gr_pppk | 27 th / 2 anak | subsidi umur 26, DP 1% | 0.14 |
