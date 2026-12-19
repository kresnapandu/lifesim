# Monte Carlo per player: 50 variasi keputusan × 200 dunia

Setiap klon agent (lihat `runs/mc_player/laporan.md`) dibuat 50 variasi. Keputusannya digeser sedikit: porsi saham ±10 poin, emas ±5, batas biaya hidup ±10%, pembagian waktu ±3–5 poin, lembur ±5, jumlah lamaran ±1, umur menikah dan punya anak ±2 tahun, jumlah anak ±1 (30%), beli rumah atau tidak (dibalik 10%), umur beli rumah ±2, bantuan ortu ±20%, dana darurat ±3 bulan, jual panik (20%), mau kerja di kota lain (dibalik 15%), dan pindah ke jalur karier lain (20%). Kedelapan variasi orang dijalankan bersama (pasar kerja bersama) di dunia 1000–1199.

Dengan begitu hoki dunia (ekonomi, PHK, jodoh, sakit) **dan** detail kecil keputusan dirata-ratakan. Yang tersisa adalah nilai gaya hidup dan strategi tiap agent. Angka adalah kekayaan bersih riil umur 40, dalam juta rupiah 2027.

## 1. Peringkat tanpa hoki (semua variasi × semua dunia)

| # | Player | Median | p10 | p90 | P(≥1 M) | Rentang strategi* | Klon persis (median) | Bot default jurusan |
|---|---|---|---|---|---|---|---|---|
| 1 | Andi (run2) | **3.210** | 2.034 | 5.203 | 100% | 3.087 – 3.764 | 3.163 | 3.196 |
| 2 | Eka (run2) | **2.764** | 1.481 | 4.619 | 98% | 2.622 – 3.245 | 2.775 | 2.320 |
| 3 | Citra (run3) | **2.761** | 1.562 | 4.223 | 98% | 2.386 – 3.185 | 2.989 | 2.763 |
| 4 | Andi (run3) | **2.391** | 1.450 | 3.807 | 99% | 2.286 – 2.789 | 2.326 | 3.196 |
| 5 | Eka (run1) | **2.335** | 1.132 | 4.216 | 93% | 2.157 – 2.783 | 2.303 | 2.320 |
| 6 | Fajar (run1) | **2.288** | 1.276 | 3.714 | 96% | 2.193 – 2.672 | 2.297 | 2.627 |
| 7 | Andi (run1) | **2.282** | 1.295 | 3.876 | 96% | 2.136 – 2.784 | 2.048 | 3.196 |
| 8 | Gita (run3) | **2.245** | 1.340 | 3.302 | 97% | 2.081 – 2.542 | 2.310 | 2.201 |
| 9 | Citra (run2) | **2.162** | 1.081 | 3.570 | 92% | 2.092 – 2.491 | 2.099 | 2.763 |
| 10 | Gita (run2) | **2.095** | 1.238 | 3.217 | 96% | 1.950 – 2.369 | 2.032 | 2.201 |
| 11 | Citra (run1) | **2.045** | 1.089 | 3.417 | 93% | 1.895 – 2.492 | 2.009 | 2.763 |
| 12 | Bunga (run2) | **1.916** | 969 | 3.785 | 89% | 1.837 – 2.778 | 1.811 | 3.035 |
| 13 | Fajar (run3) | **1.915** | 1.033 | 3.271 | 91% | 1.852 – 2.255 | 1.832 | 2.627 |
| 14 | Fajar (run2) | **1.889** | 988 | 3.315 | 90% | 1.838 – 2.290 | 1.865 | 2.627 |
| 15 | Gita (run1) | **1.741** | 946 | 2.847 | 88% | 1.626 – 2.105 | 1.775 | 2.201 |
| 16 | Bunga (run3) | **1.682** | 893 | 2.661 | 86% | 1.368 – 2.177 | 1.675 | 3.035 |
| 17 | Dimas (run1) | **1.632** | 752 | 2.939 | 82% | 1.591 – 1.973 | 1.531 | 2.444 |
| 18 | Bunga (run1) | **1.588** | 772 | 3.371 | 81% | 1.483 – 2.139 | 1.520 | 3.035 |
| 19 | Dimas (run2) | **1.536** | 819 | 2.624 | 82% | 1.451 – 1.829 | 1.460 | 2.444 |
| 20 | Eka (run3) | **1.494** | 868 | 2.386 | 83% | 1.353 – 1.885 | 1.390 | 2.320 |
| 21 | Dimas (run3) | **1.465** | 758 | 2.428 | 78% | 1.370 – 1.786 | 1.351 | 2.444 |
| 22 | Hadi (run1) | **1.146** | 460 | 2.161 | 59% | 1.119 – 1.394 | 1.184 | 958 |
| 23 | Hadi (run2) | **1.125** | 503 | 1.951 | 59% | 1.045 – 1.353 | 1.150 | 958 |
| 24 | Hadi (run3) | **975** | 338 | 1.859 | 48% | 887 – 1.208 | 950 | 958 |

\* Rata-rata kekayaan (di 200 dunia) variasi p10 vs p90: seberapa jauh geseran kecil keputusan bisa mengubah hasil. Rentang sempit = strategi stabil.

## 2. Geseran keputusan yang paling menaikkan/menurunkan kekayaan tiap player

Regresi rata-rata kekayaan tiap variasi (di semua dunia) pada tombol keputusannya, run1, run2, run3 digabung (150 variasi per orang, dengan penanda run). Angka = perubahan kekayaan kalau tombol digeser sebesar variasi yang dicoba (1 simpangan baku). Hanya 3 pengaruh terbesar yang ditampilkan, dan hanya yang cukup jelas (|t| ≥ 2).

| Player | Menaikkan | Menurunkan | R² |
|---|---|---|---|
| Andi | Waktu kerja sampingan +221; Mau kerja di kota lain +170; Porsi saham di investasi +66 | Batas biaya hidup (× penghasilan) −156; Target jumlah anak −70; Beli rumah −67 | 0.97 |
| Bunga | Waktu kerja sampingan +201; Kejar spesialis (dokter) +165; Mau kerja di kota lain +164 | Batas biaya hidup (× penghasilan) −94; Target jumlah anak −54; Tetap di jalur karier agent −37 | 0.78 |
| Citra | Porsi saham di investasi +82; Mau kerja di kota lain +57 | Batas biaya hidup (× penghasilan) −133; Target jumlah anak −93; Waktu istirahat/keluarga −62 | 0.76 |
| Dimas | Waktu kerja sampingan +51; Porsi saham di investasi +50; Mau kerja di kota lain +20 | Batas biaya hidup (× penghasilan) −150; Dana darurat (bulan) −39; Target jumlah anak −39 | 0.78 |
| Eka | Porsi saham di investasi +162; Mau kerja di kota lain +139 | Batas biaya hidup (× penghasilan) −280; Tetap di jalur karier agent −91; Ambang kenaikan gaji untuk pindah kerja −45 | 0.91 |
| Fajar | Mau kerja di kota lain +96; Waktu kerja sampingan +72; Porsi saham di investasi +51 | Batas biaya hidup (× penghasilan) −156; Dana darurat (bulan) −62; Target jumlah anak −51 | 0.86 |
| Gita | Waktu kerja sampingan +133; Porsi saham di investasi +65; Mau kerja di kota lain +42 | Batas biaya hidup (× penghasilan) −124; Dana darurat (bulan) −37; Waktu istirahat/keluarga −34 | 0.88 |
| Hadi | Waktu kerja sampingan +87; Porsi saham di investasi +39 | Target jumlah anak −70; Batas biaya hidup (× penghasilan) −48; Dana darurat (bulan) −20 | 0.88 |

Arah tanda: "+" artinya menaikkan nilai tombol itu (misalnya porsi saham lebih besar, atau ya untuk pilihan ya/tidak) menaikkan kekayaan.

