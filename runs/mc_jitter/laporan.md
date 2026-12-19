# Monte Carlo per player: 50 variasi keputusan × 200 dunia

Setiap klon agent (lihat `runs/mc_player/laporan.md`) dibuat 50 variasi. Keputusannya digeser sedikit: porsi saham ±10 poin, emas ±5, batas biaya hidup ±10%, pembagian waktu ±3–5 poin, lembur ±5, jumlah lamaran ±1, umur menikah dan punya anak ±2 tahun, jumlah anak ±1 (30%), beli rumah atau tidak (dibalik 10%), umur beli rumah ±2, bantuan ortu ±20%, dana darurat ±3 bulan, jual panik (20%), mau kerja di kota lain (dibalik 15%), dan pindah ke jalur karier lain (20%). Kedelapan variasi orang dijalankan bersama (pasar kerja bersama) di dunia 1000–1199.

Dengan begitu hoki dunia (ekonomi, PHK, jodoh, sakit) **dan** detail kecil keputusan dirata-ratakan. Yang tersisa adalah nilai gaya hidup dan strategi tiap agent. Angka adalah kekayaan bersih riil umur 40, dalam juta rupiah 2027.

## 1. Peringkat tanpa hoki (semua variasi × semua dunia)

| # | Player | Median | p10 | p90 | P(≥1 M) | Rentang strategi* | Klon persis (median) | Bot default jurusan |
|---|---|---|---|---|---|---|---|---|
| 1 | Andi (run2) | **3.210** | 2.034 | 5.203 | 100% | 3.087 – 3.764 | 3.163 | 3.287 |
| 2 | Eka (run2) | **2.813** | 1.523 | 4.658 | 98% | 2.649 – 3.286 | 2.898 | 2.471 |
| 3 | Citra (run3) | **2.794** | 1.581 | 4.244 | 98% | 2.407 – 3.206 | 3.001 | 2.886 |
| 4 | Andi (run3) | **2.454** | 1.461 | 3.881 | 99% | 2.316 – 2.848 | 2.375 | 3.287 |
| 5 | Fajar (run1) | **2.394** | 1.328 | 3.824 | 97% | 2.271 – 2.798 | 2.439 | 2.795 |
| 6 | Eka (run1) | **2.383** | 1.158 | 4.293 | 94% | 2.214 – 2.851 | 2.382 | 2.471 |
| 7 | Gita (run3) | **2.369** | 1.410 | 3.513 | 98% | 2.198 – 2.682 | 2.434 | 2.359 |
| 8 | Andi (run1) | **2.332** | 1.310 | 3.944 | 96% | 2.175 – 2.872 | 2.065 | 3.287 |
| 9 | Gita (run2) | **2.236** | 1.312 | 3.386 | 97% | 2.081 – 2.498 | 2.154 | 2.359 |
| 10 | Citra (run2) | **2.213** | 1.117 | 3.616 | 93% | 2.123 – 2.537 | 2.201 | 2.886 |
| 11 | Citra (run1) | **2.078** | 1.113 | 3.453 | 93% | 1.941 – 2.540 | 2.031 | 2.886 |
| 12 | Fajar (run3) | **1.978** | 1.062 | 3.371 | 92% | 1.907 – 2.348 | 1.857 | 2.795 |
| 13 | Fajar (run2) | **1.973** | 1.029 | 3.415 | 91% | 1.892 – 2.372 | 1.958 | 2.795 |
| 14 | Bunga (run2) | **1.959** | 992 | 3.863 | 90% | 1.882 – 2.907 | 1.838 | 3.177 |
| 15 | Gita (run1) | **1.851** | 1.015 | 3.002 | 90% | 1.693 – 2.240 | 1.933 | 2.359 |
| 16 | Bunga (run3) | **1.728** | 916 | 2.721 | 87% | 1.399 – 2.219 | 1.713 | 3.177 |
| 17 | Dimas (run1) | **1.679** | 788 | 3.009 | 83% | 1.650 – 2.025 | 1.582 | 2.482 |
| 18 | Bunga (run1) | **1.638** | 796 | 3.493 | 82% | 1.529 – 2.244 | 1.648 | 3.177 |
| 19 | Dimas (run2) | **1.573** | 837 | 2.666 | 83% | 1.487 – 1.882 | 1.494 | 2.482 |
| 20 | Eka (run3) | **1.524** | 892 | 2.433 | 84% | 1.371 – 1.947 | 1.416 | 2.471 |
| 21 | Dimas (run3) | **1.495** | 776 | 2.483 | 80% | 1.401 – 1.822 | 1.365 | 2.482 |
| 22 | Hadi (run1) | **1.171** | 477 | 2.192 | 60% | 1.131 – 1.422 | 1.205 | 1.013 |
| 23 | Hadi (run2) | **1.152** | 514 | 2.004 | 60% | 1.066 – 1.384 | 1.158 | 1.013 |
| 24 | Hadi (run3) | **1.000** | 349 | 1.921 | 50% | 917 – 1.242 | 970 | 1.013 |

\* Rata-rata kekayaan (di 200 dunia) variasi p10 vs p90: seberapa jauh geseran kecil keputusan bisa mengubah hasil. Rentang sempit = strategi stabil.

## 2. Geseran keputusan yang paling menaikkan/menurunkan kekayaan tiap player

Regresi rata-rata kekayaan tiap variasi (di semua dunia) pada tombol keputusannya, run1, run2, run3 digabung (150 variasi per orang, dengan penanda run). Angka = perubahan kekayaan kalau tombol digeser sebesar variasi yang dicoba (1 simpangan baku). Hanya 3 pengaruh terbesar yang ditampilkan, dan hanya yang cukup jelas (|t| ≥ 2).

| Player | Menaikkan | Menurunkan | R² |
|---|---|---|---|
| Andi | Waktu kerja sampingan +222; Mau kerja di kota lain +189; Porsi saham di investasi +66 | Batas biaya hidup (× penghasilan) −159; Target jumlah anak −69; Beli rumah −69 | 0.96 |
| Bunga | Waktu kerja sampingan +203; Mau kerja di kota lain +182; Kejar spesialis (dokter) +180 | Batas biaya hidup (× penghasilan) −100; Target jumlah anak −52; Tetap di jalur karier agent −42 | 0.78 |
| Citra | Porsi saham di investasi +81; Mau kerja di kota lain +66 | Batas biaya hidup (× penghasilan) −136; Target jumlah anak −97; Waktu istirahat/keluarga −60 | 0.75 |
| Dimas | Porsi saham di investasi +53; Waktu kerja sampingan +49; Mau kerja di kota lain +25 | Batas biaya hidup (× penghasilan) −154; Dana darurat (bulan) −40; Target jumlah anak −39 | 0.79 |
| Eka | Porsi saham di investasi +170; Mau kerja di kota lain +159 | Batas biaya hidup (× penghasilan) −290; Tetap di jalur karier agent −89; Ambang kenaikan gaji untuk pindah kerja −47 | 0.91 |
| Fajar | Mau kerja di kota lain +111; Waktu kerja sampingan +70; Porsi saham di investasi +52 | Batas biaya hidup (× penghasilan) −163; Dana darurat (bulan) −60; Target jumlah anak −52 | 0.86 |
| Gita | Waktu kerja sampingan +138; Mau kerja di kota lain +62; Porsi saham di investasi +61 | Batas biaya hidup (× penghasilan) −141; Dana darurat (bulan) −38; Waktu istirahat/keluarga −33 | 0.88 |
| Hadi | Waktu kerja sampingan +87; Porsi saham di investasi +40 | Target jumlah anak −71; Batas biaya hidup (× penghasilan) −49; Dana darurat (bulan) −20 | 0.88 |

Arah tanda: "+" artinya menaikkan nilai tombol itu (misalnya porsi saham lebih besar, atau ya untuk pilihan ya/tidak) menaikkan kekayaan.

