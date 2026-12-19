# Monte Carlo per player: 50 variasi keputusan × 200 dunia

Setiap klon agent (lihat `runs/mc_player/laporan.md`) dibuat 50 variasi. Keputusannya digeser sedikit: porsi saham ±10 poin, emas ±5, batas biaya hidup ±10%, pembagian waktu ±3–5 poin, lembur ±5, jumlah lamaran ±1, umur menikah dan punya anak ±2 tahun, jumlah anak ±1 (30%), beli rumah atau tidak (dibalik 10%), umur beli rumah ±2, bantuan ortu ±20%, dana darurat ±3 bulan, jual panik (20%), mau kerja di kota lain (dibalik 15%), dan pindah ke jalur karier lain (20%). Kedelapan variasi orang dijalankan bersama (pasar kerja bersama) di dunia 1000–1199.

Dengan begitu hoki dunia (ekonomi, PHK, jodoh, sakit) **dan** detail kecil keputusan dirata-ratakan. Yang tersisa adalah nilai gaya hidup dan strategi tiap agent. Angka adalah kekayaan bersih riil umur 40, dalam juta rupiah 2027.

## 1. Peringkat tanpa hoki (semua variasi × semua dunia)

| # | Player | Median | p10 | p90 | P(≥1 M) | Rentang strategi* | Klon persis (median) | Bot default jurusan |
|---|---|---|---|---|---|---|---|---|
| 1 | Andi (run2) | **3.265** | 2.038 | 5.441 | 100% | 3.120 – 4.221 | 3.163 | 3.565 |
| 2 | Eka (run2) | **2.811** | 1.523 | 4.660 | 98% | 2.651 – 3.286 | 2.898 | 2.443 |
| 3 | Eka (run1) | **2.485** | 1.190 | 4.601 | 94% | 2.312 – 3.019 | 2.442 | 2.443 |
| 4 | Fajar (run1) | **2.394** | 1.328 | 3.824 | 97% | 2.271 – 2.797 | 2.439 | 2.802 |
| 5 | Andi (run1) | **2.347** | 1.315 | 4.003 | 96% | 2.188 – 2.916 | 2.065 | 3.565 |
| 6 | Citra (run2) | **2.214** | 1.122 | 3.614 | 93% | 2.124 – 2.537 | 2.201 | 2.892 |
| 7 | Citra (run1) | **2.078** | 1.113 | 3.453 | 93% | 1.941 – 2.540 | 2.031 | 2.892 |
| 8 | Bunga (run2) | **2.055** | 1.016 | 4.009 | 90% | 1.959 – 2.954 | 2.000 | 3.126 |
| 9 | Gita (run2) | **2.014** | 1.180 | 3.083 | 95% | 1.874 – 2.267 | 2.031 | 2.356 |
| 10 | Fajar (run2) | **1.874** | 970 | 3.222 | 89% | 1.784 – 2.267 | 1.856 | 2.802 |
| 11 | Gita (run1) | **1.850** | 1.014 | 3.001 | 90% | 1.693 – 2.240 | 1.933 | 2.356 |
| 12 | Dimas (run1) | **1.679** | 788 | 3.010 | 83% | 1.650 – 2.025 | 1.582 | 2.564 |
| 13 | Dimas (run2) | **1.573** | 837 | 2.666 | 83% | 1.487 – 1.882 | 1.494 | 2.564 |
| 14 | Bunga (run1) | **1.530** | 740 | 3.387 | 78% | 1.449 – 2.186 | 1.512 | 3.126 |
| 15 | Hadi (run1) | **1.291** | 481 | 2.704 | 65% | 1.323 – 1.694 | 1.322 | 995 |
| 16 | Hadi (run2) | **1.152** | 514 | 2.004 | 60% | 1.066 – 1.384 | 1.158 | 995 |

\* Rata-rata kekayaan (di 200 dunia) variasi p10 vs p90: seberapa jauh geseran kecil keputusan bisa mengubah hasil. Rentang sempit = strategi stabil.

## 2. Geseran keputusan yang paling menaikkan/menurunkan kekayaan tiap player

Regresi rata-rata kekayaan tiap variasi (di semua dunia) pada tombol keputusannya, run1 dan run2 digabung (100 variasi per orang). Angka = perubahan kekayaan kalau tombol digeser sebesar variasi yang dicoba (1 simpangan baku). Hanya 3 pengaruh terbesar yang ditampilkan, dan hanya yang cukup jelas (|t| ≥ 2).

| Player | Menaikkan | Menurunkan | R² |
|---|---|---|---|
| Andi | Mau kerja di kota lain +214; Waktu kerja sampingan +177; Porsi saham di investasi +49 | Tetap di jalur karier agent −220; Batas biaya hidup (× penghasilan) −152; DP rumah (%) −45 | 0.92 |
| Bunga | Kejar spesialis (dokter) +232; Mau kerja di kota lain +208; Bantuan ke ortu (maks × gaji) +159 | Batas biaya hidup (× penghasilan) −223; Target jumlah anak −41; DP rumah (%) −26 | 0.92 |
| Citra | Porsi saham di investasi +60; Waktu kerja sampingan +50; Mau kerja di kota lain +39 | Batas biaya hidup (× penghasilan) −169; Target jumlah anak −62; Dana darurat (bulan) −60 | 0.81 |
| Dimas | Waktu kerja sampingan +63; Mau kerja di kota lain +31; Porsi saham di investasi +22 | Batas biaya hidup (× penghasilan) −172; Dana darurat (bulan) −38; Waktu istirahat/keluarga −26 | 0.84 |
| Eka | Mau kerja di kota lain +225; Porsi saham di investasi +110 | Waktu istirahat/keluarga −72; Tetap di jalur karier agent −59 | 0.57 |
| Fajar | Waktu kerja sampingan +94; Mau kerja di kota lain +92; Porsi saham di investasi +54 | Batas biaya hidup (× penghasilan) −133; Beli rumah −75; Target jumlah anak −54 | 0.90 |
| Gita | Waktu kerja sampingan +145; Mau kerja di kota lain +45; Porsi saham di investasi +43 | Batas biaya hidup (× penghasilan) −79; Target jumlah anak −48; Dana darurat (bulan) −47 | 0.72 |
| Hadi | Waktu kerja sampingan +84; Porsi saham di investasi +38 | Batas biaya hidup (× penghasilan) −256; Target jumlah anak −74 | 0.88 |

Arah tanda: "+" artinya menaikkan nilai tombol itu (misalnya porsi saham lebih besar, atau ya untuk pilihan ya/tidak) menaikkan kekayaan.

