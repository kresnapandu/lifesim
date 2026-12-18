# Monte Carlo dua lapis: dunia × keputusan

60 dunia (seed ekonomi; dunia pertama = seed 2027. sama dengan run1) × 30 kepribadian acak per orang = 14.400 jalan hidup, ditambah bot default di setiap dunia sebagai pembanding. Kepribadian ke-k dipakai di semua dunia (desain silang), sehingga pengaruh dunia dan keputusan bisa dipisahkan.

Semua kekayaan = kekayaan bersih riil umur 40, rupiah harga 2027.

## 1. Sebaran kekayaan per jurusan

| Jurusan | p10 | Median | p90 | Median bot default | Bahagia (median) | Nganggur ≥1 thn |
|---|---|---|---|---|---|---|
| Teknik Informatika | 1,53 M | **2,98 M** | 5,24 M | 3,45 M | 87 | 20% |
| Kedokteran | 1,38 M | **2,86 M** | 6,07 M | 3,21 M | 82 | 0% |
| Akuntansi | 1,53 M | **2,82 M** | 4,65 M | 2,96 M | 87 | 23% |
| Manajemen Bisnis | 1,41 M | **2,71 M** | 5,32 M | 3,00 M | 84 | 30% |
| Teknik Sipil | 1,36 M | **2,49 M** | 4,53 M | 2,68 M | 82 | 17% |
| Hukum | 1,27 M | **2,41 M** | 4,34 M | 2,52 M | 85 | 15% |
| Desain Komunikasi Visual | 1,01 M | **1,93 M** | 3,37 M | 2,24 M | 78 | 14% |
| Pendidikan (Guru) | 491 jt | **1,19 M** | 2,50 M | 964 jt | 76 | 0% |

## 2. Dari mana perbedaan kekayaan berasal?

Variasi total kekayaan (semua jurusan) dibagi menjadi:
- **Jurusan**: perbedaan rata-rata antarjurusan.
- **Dunia**: nasib ekonomi (krisis, IHSG, inflasi), sama untuk semua kepribadian di dunia itu.
- **Keputusan**: kepribadian, rata-rata di semua dunia.
- **Interaksi + hoki pribadi**: keputusan yang bagus di satu dunia tapi buruk di dunia lain, ditambah dadu pribadi (diterima kerja, PHK, sakit, jodoh) yang ikut bergeser karena keputusan berbeda.

| Sumber | Bagian variasi |
|---|---|
| Jurusan | **16%** |
| Dunia | **38%** |
| Keputusan | **12%** |
| Interaksi + hoki pribadi | 34% |

Per jurusan (tanpa komponen jurusan):

| Jurusan | Dunia | Keputusan | Interaksi + hoki | Rentang keputusan* |
|---|---|---|---|---|
| Teknik Informatika | 42% | 17% | 42% | 2,45 M – 4,08 M |
| Kedokteran | 39% | 22% | 39% | 2,33 M – 4,43 M |
| Akuntansi | 53% | 8% | 39% | 2,48 M – 3,66 M |
| Teknik Sipil | 54% | 8% | 38% | 2,34 M – 3,37 M |
| Hukum | 37% | 13% | 50% | 2,13 M – 3,43 M |
| Manajemen Bisnis | 48% | 13% | 39% | 2,29 M – 3,89 M |
| Desain Komunikasi Visual | 48% | 14% | 37% | 1,52 M – 2,72 M |
| Pendidikan (Guru) | 45% | 13% | 41% | 1,01 M – 1,73 M |

\* Kekayaan rata-rata (di semua dunia) kepribadian p10 vs p90: seberapa jauh keputusan saja bisa menggeser hasil.

## 3. Keputusan mana yang paling berpengaruh?

Regresi kekayaan dan kebahagiaan pada tombol kepribadian, setelah pengaruh jurusan dan dunia dikeluarkan. Angka = perubahan rata-rata kalau tombol digeser 1 simpangan baku (± sepertiga rentangnya).

| Tombol | Kekayaan | Kebahagiaan |
|---|---|---|
| Waktu kerja sampingan | +278 jt | -0.6 |
| Batas biaya hidup (× penghasilan) | −224 jt | +1.4 |
| Mau kerja di kota lain | +116 jt | +0.2 |
| Porsi saham di investasi | +98 jt | -0.1 |
| Beli rumah | −75 jt | +0.7 |
| Target jumlah anak | −70 jt | +2.1 |
| Rumah menengah (bukan kecil) | −63 jt | -0.6 |
| Waktu istirahat/keluarga | −49 jt | +2.5 |
| Jual saham saat pasar jatuh | −45 jt | +0.0 |
| Dana darurat (bulan) | −23 jt | +0.1 |
| Bantuan ke ortu (maks × gaji) | +23 jt | -0.1 |
| Ambang kenaikan gaji untuk pindah kerja | −18 jt | -0.4 |
| DP rumah (%) | +14 jt | +0.5 |
| Mau menikah | +14 jt | +1.7 |
| Waktu kerja utama + lembur | +8 jt | -1.6 |

Tombol-tombol ini menjelaskan 14% variasi kekayaan dan 42% variasi kebahagiaan di dalam pasangan jurusan × dunia yang sama. Sisanya hoki pribadi dan interaksi.

## 4. Agent run1 dibanding 30 kepribadian acak di dunia yang sama (seed 2027)

Persentil = berapa persen kepribadian acak sejurusan yang kalah dari agent.

| Nama | Jurusan | Agent | Median acak (dunia sama) | Persentil kekayaan | Bahagia agent | Persentil bahagia |
|---|---|---|---|---|---|---|
| Eka | Hukum | **5,39 M** | 1,69 M | p100 | 100 | p100 |
| Citra | Akuntansi | **1,80 M** | 2,41 M | p7 | 94 | p83 |
| Andi | Teknik Informatika | **1,51 M** | 2,43 M | p7 | 97 | p97 |
| Gita | Desain Komunikasi Visual | **1,22 M** | 1,65 M | p10 | 93 | p97 |
| Bunga | Kedokteran | **1,17 M** | 1,90 M | p3 | 96 | p100 |
| Fajar | Manajemen Bisnis | **777 jt** | 1,75 M | p0 | 87 | p83 |
| Dimas | Teknik Sipil | **753 jt** | 1,48 M | p7 | 79 | p63 |
| Hadi | Pendidikan (Guru) | **728 jt** | 1,66 M | p3 | 98 | p100 |
