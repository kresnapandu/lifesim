# Monte Carlo dua lapis: dunia × keputusan

60 dunia (seed ekonomi; dunia pertama = seed 2027. sama dengan run1) × 30 kepribadian acak per orang = 14.400 jalan hidup, ditambah bot default di setiap dunia sebagai pembanding. Kepribadian ke-k dipakai di semua dunia (desain silang), sehingga pengaruh dunia dan keputusan bisa dipisahkan.

Semua kekayaan = kekayaan bersih riil umur 40, rupiah harga 2027.

## 1. Sebaran kekayaan per jurusan

| Jurusan | p10 | Median | p90 | Median bot default | Bahagia (median) | Nganggur ≥1 thn |
|---|---|---|---|---|---|---|
| Teknik Informatika | 1,26 M | **2,52 M** | 4,31 M | 2,96 M | 87 | 20% |
| Kedokteran | 1,16 M | **2,36 M** | 5,23 M | 2,62 M | 82 | 0% |
| Akuntansi | 1,28 M | **2,31 M** | 3,77 M | 2,48 M | 88 | 23% |
| Manajemen Bisnis | 1,14 M | **2,18 M** | 3,95 M | 2,43 M | 84 | 30% |
| Teknik Sipil | 1,16 M | **2,01 M** | 3,23 M | 2,09 M | 82 | 17% |
| Hukum | 1,10 M | **2,00 M** | 3,43 M | 2,10 M | 85 | 15% |
| Desain Komunikasi Visual | 832 jt | **1,56 M** | 2,60 M | 1,74 M | 77 | 14% |
| Pendidikan (Guru) | 404 jt | **974 jt** | 1,91 M | 782 jt | 76 | 0% |

## 2. Dari mana perbedaan kekayaan berasal?

Variasi total kekayaan (semua jurusan) dibagi menjadi:
- **Jurusan**: perbedaan rata-rata antarjurusan.
- **Dunia**: nasib ekonomi (krisis, IHSG, inflasi), sama untuk semua kepribadian di dunia itu.
- **Keputusan**: kepribadian, rata-rata di semua dunia.
- **Interaksi + hoki pribadi**: keputusan yang bagus di satu dunia tapi buruk di dunia lain, ditambah dadu pribadi (diterima kerja, PHK, sakit, jodoh) yang ikut bergeser karena keputusan berbeda.

| Sumber | Bagian variasi |
|---|---|
| Jurusan | **20%** |
| Dunia | **29%** |
| Keputusan | **15%** |
| Interaksi + hoki pribadi | 36% |

Per jurusan (tanpa komponen jurusan):

| Jurusan | Dunia | Keputusan | Interaksi + hoki | Rentang keputusan* |
|---|---|---|---|---|
| Teknik Informatika | 35% | 22% | 43% | 1,91 M – 3,65 M |
| Kedokteran | 31% | 27% | 42% | 1,70 M – 3,99 M |
| Akuntansi | 42% | 15% | 43% | 1,99 M – 3,07 M |
| Teknik Sipil | 41% | 9% | 50% | 1,80 M – 2,56 M |
| Hukum | 30% | 14% | 56% | 1,83 M – 2,76 M |
| Manajemen Bisnis | 41% | 13% | 46% | 1,91 M – 3,12 M |
| Desain Komunikasi Visual | 39% | 17% | 44% | 1,33 M – 2,04 M |
| Pendidikan (Guru) | 38% | 16% | 46% | 787 jt – 1,45 M |

\* Kekayaan rata-rata (di semua dunia) kepribadian p10 vs p90: seberapa jauh keputusan saja bisa menggeser hasil.

## 3. Keputusan mana yang paling berpengaruh?

Regresi kekayaan dan kebahagiaan pada tombol kepribadian, setelah pengaruh jurusan dan dunia dikeluarkan. Angka = perubahan rata-rata kalau tombol digeser 1 simpangan baku (± sepertiga rentangnya).

| Tombol | Kekayaan | Kebahagiaan |
|---|---|---|
| Waktu kerja sampingan | +202 jt | -0.6 |
| Batas biaya hidup (× penghasilan) | −186 jt | +1.4 |
| Mau kerja di kota lain | +113 jt | +0.2 |
| Porsi saham di investasi | −99 jt | -0.1 |
| Target jumlah anak | −65 jt | +2.1 |
| Beli rumah | −58 jt | +0.7 |
| Rumah menengah (bukan kecil) | −44 jt | -0.6 |
| Waktu istirahat/keluarga | −41 jt | +2.5 |
| DP rumah (%) | +29 jt | +0.5 |
| Ambang kenaikan gaji untuk pindah kerja | −22 jt | -0.4 |
| Bantuan ke ortu (maks × gaji) | +18 jt | -0.1 |
| Jual saham saat pasar jatuh | −10 jt | +0.1 |
| Mau menikah | +9 jt | +1.7 |
| Waktu kerja utama + lembur | −1 jt | -1.6 |
| Dana darurat (bulan) | −1 jt | +0.1 |

Tombol-tombol ini menjelaskan 14% variasi kekayaan dan 41% variasi kebahagiaan di dalam pasangan jurusan × dunia yang sama. Sisanya hoki pribadi dan interaksi.

## 4. Agent run1 dibanding 30 kepribadian acak di dunia yang sama (seed 2027)

Persentil = berapa persen kepribadian acak sejurusan yang kalah dari agent.

| Nama | Jurusan | Agent | Median acak (dunia sama) | Persentil kekayaan | Bahagia agent | Persentil bahagia |
|---|---|---|---|---|---|---|
| Eka | Hukum | **5,39 M** | 1,46 M | p100 | 100 | p100 |
| Citra | Akuntansi | **1,80 M** | 2,08 M | p33 | 94 | p83 |
| Andi | Teknik Informatika | **1,51 M** | 2,08 M | p20 | 97 | p97 |
| Gita | Desain Komunikasi Visual | **1,22 M** | 1,32 M | p43 | 93 | p97 |
| Bunga | Kedokteran | **1,17 M** | 1,62 M | p17 | 96 | p100 |
| Fajar | Manajemen Bisnis | **777 jt** | 1,21 M | p3 | 87 | p83 |
| Dimas | Teknik Sipil | **753 jt** | 1,29 M | p10 | 79 | p63 |
| Hadi | Pendidikan (Guru) | **728 jt** | 1,29 M | p10 | 98 | p100 |
