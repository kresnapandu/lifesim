# Monte Carlo per player: 50 variasi keputusan × 200 dunia

Setiap klon agent (lihat `runs/mc_player/laporan.md`) dibuat 50 variasi. Keputusannya digeser sedikit: porsi saham ±10 poin, emas ±5, batas biaya hidup ±10%, pembagian waktu ±3–5 poin, lembur ±5, jumlah lamaran ±1, umur menikah dan punya anak ±2 tahun, jumlah anak ±1 (30%), beli rumah atau tidak (dibalik 10%), umur beli rumah ±2, bantuan ortu ±20%, dana darurat ±3 bulan, jual panik (20%), mau kerja di kota lain (dibalik 15%), dan pindah ke jalur karier lain (20%). Kedelapan variasi orang dijalankan bersama (pasar kerja bersama) di dunia 1000–1199.

Dengan begitu hoki dunia (ekonomi, PHK, jodoh, sakit) **dan** detail kecil keputusan dirata-ratakan. Yang tersisa adalah nilai gaya hidup dan strategi tiap agent. Angka adalah kekayaan bersih riil umur 40, dalam juta rupiah 2027.

## 1. Peringkat tanpa hoki (semua variasi × semua dunia)

| # | Player | Median | p10 | p90 | P(≥1 M) | Rentang strategi* | Klon persis (median) | Bot default jurusan |
|---|---|---|---|---|---|---|---|---|
| 1 | Andi (run2) | **3.210** | 2.034 | 5.205 | 100% | 3.087 – 3.764 | 3.163 | 3.287 |
| 2 | Eka (run2) | **2.813** | 1.523 | 4.658 | 98% | 2.649 – 3.286 | 2.898 | 2.471 |
| 3 | Eka (run1) | **2.484** | 1.190 | 4.606 | 94% | 2.312 – 3.002 | 2.442 | 2.471 |
| 4 | Fajar (run1) | **2.394** | 1.328 | 3.824 | 97% | 2.271 – 2.797 | 2.439 | 2.795 |
| 5 | Andi (run1) | **2.332** | 1.310 | 3.944 | 96% | 2.175 – 2.872 | 2.065 | 3.287 |
| 6 | Citra (run2) | **2.213** | 1.117 | 3.616 | 93% | 2.123 – 2.537 | 2.201 | 2.886 |
| 7 | Citra (run1) | **2.078** | 1.113 | 3.453 | 93% | 1.941 – 2.540 | 2.031 | 2.886 |
| 8 | Bunga (run2) | **2.055** | 1.017 | 4.015 | 91% | 1.959 – 2.960 | 2.000 | 3.177 |
| 9 | Gita (run2) | **2.013** | 1.177 | 3.081 | 95% | 1.874 – 2.267 | 2.031 | 2.359 |
| 10 | Fajar (run2) | **1.875** | 969 | 3.222 | 89% | 1.784 – 2.267 | 1.856 | 2.795 |
| 11 | Gita (run1) | **1.851** | 1.014 | 3.002 | 90% | 1.693 – 2.240 | 1.933 | 2.359 |
| 12 | Dimas (run1) | **1.679** | 788 | 3.009 | 83% | 1.650 – 2.025 | 1.582 | 2.482 |
| 13 | Dimas (run2) | **1.573** | 837 | 2.666 | 83% | 1.487 – 1.882 | 1.494 | 2.482 |
| 14 | Bunga (run1) | **1.530** | 741 | 3.387 | 78% | 1.449 – 2.186 | 1.512 | 3.177 |
| 15 | Hadi (run1) | **1.291** | 481 | 2.704 | 65% | 1.323 – 1.694 | 1.322 | 1.013 |
| 16 | Hadi (run2) | **1.152** | 514 | 2.004 | 60% | 1.066 – 1.384 | 1.158 | 1.013 |

\* Rata-rata kekayaan (di 200 dunia) variasi p10 vs p90: seberapa jauh geseran kecil keputusan bisa mengubah hasil. Rentang sempit = strategi stabil.

## 2. Geseran keputusan yang paling menaikkan/menurunkan kekayaan tiap player

Regresi rata-rata kekayaan tiap variasi (di semua dunia) pada tombol keputusannya, run1 dan run2 digabung (100 variasi per orang). Angka = perubahan kekayaan kalau tombol digeser sebesar variasi yang dicoba (1 simpangan baku). Hanya 3 pengaruh terbesar yang ditampilkan, dan hanya yang cukup jelas (|t| ≥ 2).

| Player | Menaikkan | Menurunkan | R² |
|---|---|---|---|
| Andi | Mau kerja di kota lain +187; Waktu kerja sampingan +185; Porsi saham di investasi +51 | Batas biaya hidup (× penghasilan) −188; Target jumlah anak −69; Tetap di jalur karier agent −67 | 0.97 |
| Bunga | Kejar spesialis (dokter) +232; Mau kerja di kota lain +209; Bantuan ke ortu (maks × gaji) +159 | Batas biaya hidup (× penghasilan) −222; Target jumlah anak −41; DP rumah (%) −26 | 0.92 |
| Citra | Porsi saham di investasi +60; Waktu kerja sampingan +50; Mau kerja di kota lain +38 | Batas biaya hidup (× penghasilan) −169; Target jumlah anak −62; Dana darurat (bulan) −60 | 0.81 |
| Dimas | Waktu kerja sampingan +62; Mau kerja di kota lain +30; Porsi saham di investasi +22 | Batas biaya hidup (× penghasilan) −173; Dana darurat (bulan) −38; Waktu istirahat/keluarga −26 | 0.84 |
| Eka | Mau kerja di kota lain +227; Porsi saham di investasi +109 | Waktu istirahat/keluarga −71; Tetap di jalur karier agent −58 | 0.57 |
| Fajar | Waktu kerja sampingan +94; Mau kerja di kota lain +93; Porsi saham di investasi +54 | Batas biaya hidup (× penghasilan) −132; Beli rumah −76; Target jumlah anak −54 | 0.90 |
| Gita | Waktu kerja sampingan +144; Porsi saham di investasi +45; Mau kerja di kota lain +44 | Batas biaya hidup (× penghasilan) −79; Target jumlah anak −47; Dana darurat (bulan) −46 | 0.72 |
| Hadi | Waktu kerja sampingan +84; Porsi saham di investasi +38 | Batas biaya hidup (× penghasilan) −256; Target jumlah anak −74 | 0.88 |

Arah tanda: "+" artinya menaikkan nilai tombol itu (misalnya porsi saham lebih besar, atau ya untuk pilihan ya/tidak) menaikkan kekayaan.

