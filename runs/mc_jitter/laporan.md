# Monte Carlo per player: 50 variasi keputusan × 200 dunia

Setiap klon agent (lihat `runs/mc_player/laporan.md`) dibuat 50 variasi. Keputusannya digeser sedikit: porsi saham ±10 poin, emas ±5, batas biaya hidup ±10%, pembagian waktu ±3–5 poin, lembur ±5, jumlah lamaran ±1, umur menikah dan punya anak ±2 tahun, jumlah anak ±1 (30%), beli rumah atau tidak (dibalik 10%), umur beli rumah ±2, bantuan ortu ±20%, dana darurat ±3 bulan, jual panik (20%), mau kerja di kota lain (dibalik 15%), dan pindah ke jalur karier lain (20%). Kedelapan variasi orang dijalankan bersama (pasar kerja bersama) di dunia 1000–1199.

Dengan begitu hoki dunia (ekonomi, PHK, jodoh, sakit) **dan** detail kecil keputusan dirata-ratakan. Yang tersisa adalah nilai gaya hidup dan strategi tiap agent. Angka adalah kekayaan bersih riil umur 40, dalam juta rupiah 2027.

## 1. Peringkat tanpa hoki (semua variasi × semua dunia)

| # | Player | Median | p10 | p90 | P(≥1 M) | Rentang strategi* | Klon persis (median) | Bot default jurusan |
|---|---|---|---|---|---|---|---|---|
| 1 | Andi (run2) | **2.870** | 1.731 | 4.854 | 99% | 2.732 – 3.820 | 2.773 | 3.520 |
| 2 | Eka (run2) | **2.793** | 1.514 | 4.672 | 98% | 2.664 – 3.285 | 2.851 | 2.436 |
| 3 | Eka (run1) | **2.479** | 1.185 | 4.590 | 94% | 2.335 – 3.019 | 2.428 | 2.436 |
| 4 | Fajar (run1) | **2.375** | 1.318 | 3.813 | 97% | 2.263 – 2.780 | 2.396 | 2.792 |
| 5 | Andi (run1) | **2.334** | 1.309 | 3.991 | 96% | 2.175 – 2.907 | 2.042 | 3.520 |
| 6 | Citra (run2) | **2.200** | 1.115 | 3.593 | 93% | 2.114 – 2.524 | 2.179 | 2.881 |
| 7 | Citra (run1) | **2.066** | 1.102 | 3.439 | 93% | 1.925 – 2.527 | 2.021 | 2.881 |
| 8 | Bunga (run2) | **2.045** | 1.016 | 3.954 | 91% | 1.941 – 2.937 | 1.954 | 3.199 |
| 9 | Gita (run2) | **2.007** | 1.185 | 3.078 | 95% | 1.867 – 2.257 | 1.997 | 2.343 |
| 10 | Fajar (run2) | **1.857** | 958 | 3.200 | 89% | 1.769 – 2.253 | 1.832 | 2.792 |
| 11 | Gita (run1) | **1.816** | 991 | 2.985 | 90% | 1.665 – 2.210 | 1.939 | 2.343 |
| 12 | Dimas (run1) | **1.662** | 776 | 2.997 | 83% | 1.631 – 2.004 | 1.533 | 2.549 |
| 13 | Dimas (run2) | **1.556** | 830 | 2.653 | 83% | 1.470 – 1.868 | 1.480 | 2.549 |
| 14 | Bunga (run1) | **1.502** | 732 | 3.362 | 77% | 1.438 – 2.129 | 1.370 | 3.199 |
| 15 | Hadi (run1) | **1.283** | 469 | 2.695 | 65% | 1.308 – 1.679 | 1.318 | 985 |
| 16 | Hadi (run2) | **1.137** | 507 | 1.991 | 59% | 1.057 – 1.371 | 1.146 | 985 |

\* Rata-rata kekayaan (di 200 dunia) variasi p10 vs p90: seberapa jauh geseran kecil keputusan bisa mengubah hasil. Rentang sempit = strategi stabil.

## 2. Geseran keputusan yang paling menaikkan/menurunkan kekayaan tiap player

Regresi rata-rata kekayaan tiap variasi (di semua dunia) pada tombol keputusannya, run1 dan run2 digabung (100 variasi per orang). Angka = perubahan kekayaan kalau tombol digeser sebesar variasi yang dicoba (1 simpangan baku). Hanya 3 pengaruh terbesar yang ditampilkan, dan hanya yang cukup jelas (|t| ≥ 2).

| Player | Menaikkan | Menurunkan | R² |
|---|---|---|---|
| Andi | Mau kerja di kota lain +214; Waktu kerja sampingan +180; Porsi saham di investasi +48 | Tetap di jalur karier agent −221; Batas biaya hidup (× penghasilan) −64; Dana darurat (bulan) −42 | 0.88 |
| Bunga | Kejar spesialis (dokter) +230; Mau kerja di kota lain +200; Bantuan ke ortu (maks × gaji) +156 | Batas biaya hidup (× penghasilan) −229; Target jumlah anak −37; DP rumah (%) −28 | 0.92 |
| Citra | Porsi saham di investasi +61; Waktu kerja sampingan +50; Mau kerja di kota lain +38 | Batas biaya hidup (× penghasilan) −169; Target jumlah anak −62; Dana darurat (bulan) −60 | 0.81 |
| Dimas | Waktu kerja sampingan +63; Mau kerja di kota lain +31; Porsi saham di investasi +24 | Batas biaya hidup (× penghasilan) −169; Dana darurat (bulan) −38; Waktu istirahat/keluarga −25 | 0.84 |
| Eka | Mau kerja di kota lain +223; Porsi saham di investasi +113 | Waktu istirahat/keluarga −72; Tetap di jalur karier agent −60 | 0.57 |
| Fajar | Waktu kerja sampingan +97; Mau kerja di kota lain +91; Porsi saham di investasi +55 | Batas biaya hidup (× penghasilan) −132; Beli rumah −79; Target jumlah anak −54 | 0.90 |
| Gita | Waktu kerja sampingan +144; Porsi saham di investasi +44; Mau kerja di kota lain +41 | Batas biaya hidup (× penghasilan) −77; Dana darurat (bulan) −48; Target jumlah anak −48 | 0.73 |
| Hadi | Waktu kerja sampingan +85; Porsi saham di investasi +39 | Batas biaya hidup (× penghasilan) −261; Target jumlah anak −75 | 0.88 |

Arah tanda: "+" artinya menaikkan nilai tombol itu (misalnya porsi saham lebih besar, atau ya untuk pilihan ya/tidak) menaikkan kekayaan.

