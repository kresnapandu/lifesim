# Monte Carlo dua lapis: dunia × keputusan

60 dunia (seed ekonomi; dunia pertama = seed 2027. sama dengan run1) × 30 kepribadian acak per orang = 14.400 jalan hidup, ditambah bot default di setiap dunia sebagai pembanding. Kepribadian ke-k dipakai di semua dunia (desain silang), sehingga pengaruh dunia dan keputusan bisa dipisahkan.

Semua kekayaan = kekayaan bersih riil umur 40, rupiah harga 2027.

## 1. Sebaran kekayaan per jurusan

| Jurusan | p10 | Median | p90 | Median bot default | Bahagia (median) | Nganggur ≥1 thn |
|---|---|---|---|---|---|---|
| Kedokteran | 1,39 M | **2,89 M** | 6,05 M | 3,32 M | 82 | 0% |
| Akuntansi | 1,55 M | **2,82 M** | 4,66 M | 3,00 M | 87 | 23% |
| Teknik Informatika | 1,48 M | **2,76 M** | 4,91 M | 3,32 M | 86 | 20% |
| Manajemen Bisnis | 1,41 M | **2,75 M** | 5,26 M | 2,94 M | 84 | 30% |
| Teknik Sipil | 1,39 M | **2,50 M** | 4,55 M | 2,52 M | 83 | 17% |
| Hukum | 1,28 M | **2,43 M** | 4,36 M | 2,53 M | 84 | 15% |
| Desain Komunikasi Visual | 1,02 M | **1,95 M** | 3,42 M | 2,24 M | 77 | 14% |
| Pendidikan (Guru) | 494 jt | **1,21 M** | 2,52 M | 961 jt | 76 | 0% |

## 2. Dari mana perbedaan kekayaan berasal?

Variasi total kekayaan (semua jurusan) dibagi menjadi:
- **Jurusan**: perbedaan rata-rata antarjurusan.
- **Dunia**: nasib ekonomi (krisis, IHSG, inflasi), sama untuk semua kepribadian di dunia itu.
- **Keputusan**: kepribadian, rata-rata di semua dunia.
- **Interaksi + hoki pribadi**: keputusan yang bagus di satu dunia tapi buruk di dunia lain, ditambah dadu pribadi (diterima kerja, PHK, sakit, jodoh) yang ikut bergeser karena keputusan berbeda.

| Sumber | Bagian variasi |
|---|---|
| Jurusan | **16%** |
| Dunia | **39%** |
| Keputusan | **12%** |
| Interaksi + hoki pribadi | 34% |

Per jurusan (tanpa komponen jurusan):

| Jurusan | Dunia | Keputusan | Interaksi + hoki | Rentang keputusan* |
|---|---|---|---|---|
| Teknik Informatika | 48% | 15% | 37% | 2,35 M – 3,75 M |
| Kedokteran | 38% | 22% | 40% | 2,33 M – 4,42 M |
| Akuntansi | 53% | 8% | 40% | 2,48 M – 3,59 M |
| Teknik Sipil | 55% | 8% | 37% | 2,35 M – 3,37 M |
| Hukum | 37% | 13% | 50% | 2,17 M – 3,43 M |
| Manajemen Bisnis | 48% | 13% | 40% | 2,33 M – 3,83 M |
| Desain Komunikasi Visual | 49% | 14% | 37% | 1,59 M – 2,77 M |
| Pendidikan (Guru) | 45% | 13% | 41% | 1,05 M – 1,72 M |

\* Kekayaan rata-rata (di semua dunia) kepribadian p10 vs p90: seberapa jauh keputusan saja bisa menggeser hasil.

## 3. Keputusan mana yang paling berpengaruh?

Regresi kekayaan dan kebahagiaan pada tombol kepribadian, setelah pengaruh jurusan dan dunia dikeluarkan. Angka = perubahan rata-rata kalau tombol digeser 1 simpangan baku (± sepertiga rentangnya).

| Tombol | Kekayaan | Kebahagiaan |
|---|---|---|
| Waktu kerja sampingan | +278 jt | -0.6 |
| Batas biaya hidup (× penghasilan) | −213 jt | +1.5 |
| Mau kerja di kota lain | +100 jt | +0.2 |
| Porsi saham di investasi | +97 jt | -0.0 |
| Target jumlah anak | −77 jt | +2.1 |
| Beli rumah | −71 jt | +0.6 |
| Rumah menengah (bukan kecil) | −49 jt | -0.7 |
| Waktu istirahat/keluarga | −40 jt | +2.5 |
| Jual saham saat pasar jatuh | −38 jt | +0.1 |
| Bantuan ke ortu (maks × gaji) | +27 jt | -0.0 |
| Dana darurat (bulan) | −27 jt | +0.1 |
| Ambang kenaikan gaji untuk pindah kerja | −20 jt | -0.4 |
| Mau menikah | +19 jt | +1.7 |
| Waktu kerja utama + lembur | +11 jt | -1.6 |
| DP rumah (%) | +11 jt | +0.6 |

Tombol-tombol ini menjelaskan 14% variasi kekayaan dan 42% variasi kebahagiaan di dalam pasangan jurusan × dunia yang sama. Sisanya hoki pribadi dan interaksi.

## 4. Agent run1 dibanding 30 kepribadian acak di dunia yang sama (seed 2027)

Persentil = berapa persen kepribadian acak sejurusan yang kalah dari agent. Kekayaan agent diambil dari run aslinya; kalau return aset sudah dikalibrasi ulang sesudah run itu (lihat RULES.md, koreksi kesepuluh), angka agent memakai return lama dan cenderung lebih rendah.

| Nama | Jurusan | Agent | Median acak (dunia sama) | Persentil kekayaan | Bahagia agent | Persentil bahagia |
|---|---|---|---|---|---|---|
| Eka | Hukum | **5,39 M** | 1,77 M | p100 | 100 | p100 |
| Citra | Akuntansi | **1,80 M** | 2,46 M | p7 | 94 | p87 |
| Andi | Teknik Informatika | **1,51 M** | 2,40 M | p10 | 97 | p97 |
| Gita | Desain Komunikasi Visual | **1,22 M** | 1,72 M | p10 | 93 | p97 |
| Bunga | Kedokteran | **1,17 M** | 1,91 M | p3 | 96 | p100 |
| Fajar | Manajemen Bisnis | **777 jt** | 1,75 M | p0 | 87 | p80 |
| Dimas | Teknik Sipil | **753 jt** | 1,50 M | p7 | 79 | p67 |
| Hadi | Pendidikan (Guru) | **728 jt** | 1,67 M | p3 | 98 | p100 |

## 5. Agent run2 dibanding 30 kepribadian acak di dunia yang sama (seed 1030)

Persentil = berapa persen kepribadian acak sejurusan yang kalah dari agent. Kekayaan agent diambil dari run aslinya; kalau return aset sudah dikalibrasi ulang sesudah run itu (lihat RULES.md, koreksi kesepuluh), angka agent memakai return lama dan cenderung lebih rendah.

Catatan: aturan (`rules`) run2 berbeda dengan aturan Monte Carlo ini (None vs {'auto_search_rooted_from_turn': 14, 'flpp_wajib_huni_from_turn': 99, 'bahagia_plafon_lunak_from_turn': 99}), jadi perbandingannya sedikit tidak setara.

| Nama | Jurusan | Agent | Median acak (dunia sama) | Persentil kekayaan | Bahagia agent | Persentil bahagia |
|---|---|---|---|---|---|---|
| Eka | Hukum | **3,08 M** | 2,74 M | p60 | 90 | p73 |
| Andi | Teknik Informatika | **3,08 M** | 2,90 M | p60 | 84 | p37 |
| Citra | Akuntansi | **1,70 M** | 3,69 M | p0 | 87 | p37 |
| Gita | Desain Komunikasi Visual | **1,04 M** | 2,12 M | p7 | 81 | p93 |
| Dimas | Teknik Sipil | **984 jt** | 3,80 M | p0 | 89 | p80 |
| Hadi | Pendidikan (Guru) | **942 jt** | 1,15 M | p20 | 87 | p97 |
| Bunga | Kedokteran | **888 jt** | 4,53 M | p0 | 90 | p53 |
| Fajar | Manajemen Bisnis | **840 jt** | 2,67 M | p0 | 87 | p90 |

## 6. Agent run3 dibanding 30 kepribadian acak di dunia yang sama (seed 1045)

Persentil = berapa persen kepribadian acak sejurusan yang kalah dari agent. Kekayaan agent diambil dari run aslinya; kalau return aset sudah dikalibrasi ulang sesudah run itu (lihat RULES.md, koreksi kesepuluh), angka agent memakai return lama dan cenderung lebih rendah.

Catatan: aturan (`rules`) run3 berbeda dengan aturan Monte Carlo ini (None vs {'auto_search_rooted_from_turn': 14, 'flpp_wajib_huni_from_turn': 99, 'bahagia_plafon_lunak_from_turn': 99}), jadi perbandingannya sedikit tidak setara.

| Nama | Jurusan | Agent | Median acak (dunia sama) | Persentil kekayaan | Bahagia agent | Persentil bahagia |
|---|---|---|---|---|---|---|
| Gita | Desain Komunikasi Visual | **1,53 M** | 1,54 M | p50 | 88 | p77 |
| Andi | Teknik Informatika | **1,35 M** | 1,29 M | p53 | 84 | p100 |
| Dimas | Teknik Sipil | **1,08 M** | 2,46 M | p3 | 88 | p80 |
| Fajar | Manajemen Bisnis | **959 jt** | 1,45 M | p7 | 90 | p90 |
| Eka | Hukum | **892 jt** | 1,71 M | p13 | 89 | p80 |
| Citra | Akuntansi | **843 jt** | 1,44 M | p7 | 90 | p83 |
| Bunga | Kedokteran | **806 jt** | 1,72 M | p0 | 89 | p93 |
| Hadi | Pendidikan (Guru) | **563 jt** | 934 jt | p3 | 85 | p80 |
