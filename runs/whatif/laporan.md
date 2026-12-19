# Bagaimana kalau: nilai tiap keputusan besar agent

Setiap keputusan besar yang benar-benar diambil agent (melamar kerja, resign, studi lanjut, usaha, pindah kota, beli/jual properti, KTA, menikah, program anak, menanggung biaya ortu) dibatalkan atau ditunda setahun, lalu run diputar ulang sampai umur 40 di dunia yang sama (seed dan aturan run asli, engine sekarang). Keputusan lain yang tercatat tidak diubah.

**Nilai keputusan** = kekayaan riil umur 40 kalau keputusan diambil seperti aslinya (putar ulang) − kalau keputusan itu dibatalkan (atau ditunda setahun), dalam juta rupiah 2027. Positif = keputusan asli menambah kekayaan; negatif = keputusan asli mengurangi kekayaan. Kolom bahagia = selisih skor kebahagiaan umur 40 dengan cara yang sama.

**Batasan:** keputusan tahun-tahun berikutnya tidak bereaksi ulang. Membatalkan pernikahan atau rumah berarti "tidak pernah", kecuali varian "tunda"; keputusan lanjutan yang merujuk rumah yang tidak jadi dibeli ditolak engine (kolom err). Hoki tiap jenis kejadian dipakai ulang dari cerita asli, tapi undian dalam satu bagian yang sama (misalnya hasil lamaran kerja) masih bisa bergeser kalau jumlah undiannya berubah.

## 0. Putar ulang dengan engine sekarang

| Run | Andi | Bunga | Citra | Dimas | Eka | Fajar | Gita | Hadi |
|---|---|---|---|---|---|---|---|---|
| run1 | 1.767 (1.507) | 1.276 (1.171) | 2.119 (1.803) | 887 (753) | 6.594 (5.392) | 873 (777) | 1.438 (1.221) | 897 (728) |
| run2 | 4.113 (3.080) | 1.017 (888) | 2.055 (1.702) | 1.286 (984) | 3.653 (3.084) | 1.024 (840) | 1.310 (1.045) | 1.198 (942) |
| run3 | 1.291 (1.346) | 806 | 843 | 1.082 | 892 | 959 | 1.530 | 563 |

Angka dalam kurung = hasil resmi run (beda karena koreksi engine sesudah run itu dijalankan). Semua nilai keputusan di bawah dihitung terhadap putar ulang, bukan hasil resmi.

## 1. Keputusan paling menentukan, semua run

| # | Run | Orang | Keputusan | Diuji dengan | Nilai | Bahagia | Efek ke 7 orang lain |
|---|---|---|---|---|---|---|---|
| 1 | run1 | Eka | 2031: studi lanjut (advokat) | batal | **+6.352** | +17 | +241 |
| 2 | run1 | Eka | 2034: melamar kerja (5 lamaran) | batal | **+5.102** | +15 | +0 |
| 3 | run2 | Citra | 2031: melamar kerja (5 lamaran) | batal | **+3.131** | +83 | +1.547 |
| 4 | run2 | Dimas | 2031: melamar kerja (5 lamaran) | batal | **+1.515** | +46 | +0 |
| 5 | run1 | Bunga | 2041: studi lanjut (ppds_universitas) | tunda | **+1.478** | +59 | +0 |
| 6 | run2 | Dimas | 2035: menikah (resepsi sederhana) | batal | **−1.477** | +6 | +0 |
| 7 | run2 | Eka | 2044: melamar kerja (1 lamaran) | batal | **+1.396** | +1 | +0 |
| 8 | run3 | Dimas | 2032: melamar kerja (5 lamaran) | batal | **+1.245** | +32 | −7 |
| 9 | run1 | Andi | 2036: menikah (resepsi sederhana) | batal | **−1.220** | +11 | +0 |
| 10 | run3 | Andi | 2034: menikah (resepsi sederhana) | batal | **−1.144** | +2 | +0 |
| 11 | run1 | Citra | 2036: melamar kerja (3 lamaran) | batal | **+1.027** | -1 | +709 |
| 12 | run1 | Fajar | 2032: melamar kerja (5 lamaran) | batal | **+950** | +29 | +468 |
| 13 | run2 | Andi | 2044: melamar kerja (3 lamaran) | batal | **+933** | +1 | +1.396 |
| 14 | run2 | Fajar | 2033: menikah (resepsi sederhana) | batal | **−930** | +3 | +0 |
| 15 | run2 | Hadi | 2031: studi lanjut (ppg) | batal | **+923** | +8 | +0 |
| 16 | run2 | Hadi | 2031: studi lanjut (ppg) | tunda | **+923** | +8 | +0 |
| 17 | run3 | Hadi | 2034: melamar kerja (1 lamaran) | batal | **+891** | +39 | +0 |
| 18 | run2 | Gita | 2034: menikah (resepsi sederhana) | batal | **−882** | +7 | +0 |
| 19 | run1 | Citra | 2035: mulai program anak | batal (tidak menambah anak lagi) | **−850** | +8 | +0 |
| 20 | run1 | Citra | 2031: melamar kerja (5 lamaran) | batal | **−819** | +0 | −180 |
| 21 | run1 | Andi | 2039: melamar kerja (3 lamaran) | batal | **+799** | +23 | +0 |
| 22 | run1 | Dimas | 2033: melamar kerja (5 lamaran) | batal | **+755** | +50 | +0 |
| 23 | run2 | Dimas | 2036: mulai program anak | batal (tidak menambah anak lagi) | **−752** | +3 | +0 |
| 24 | run2 | Fajar | 2037: melamar kerja (2 lamaran) | batal | **−745** | +10 | +499 |
| 25 | run3 | Eka | 2033: melamar kerja (5 lamaran) | batal | **−733** | -0 | −169 |

Efek ke orang lain berasal dari pasar kerja bersama (lowongan yang diambil atau dilepas).

## 2. Rata-rata nilai per jenis keputusan

| Keputusan | Diuji dengan | Jumlah | Median nilai | Menambah kekayaan | Median bahagia |
|---|---|---|---|---|---|
| melamar kerja | batal | 206 | +0 | 29% | +0.0 |
| jual investasi | batal | 91 | −1 | 37% | +0.0 |
| beli | batal | 46 | +38 | 61% | +0.4 |
| beli | tunda | 46 | +11 | 59% | +0.0 |
| mulai program anak | tunda | 46 | −201 | 0% | +1.5 |
| mulai program anak | batal | 46 | −253 | 0% | +3.7 |
| studi lanjut | batal | 28 | +0 | 21% | +0.0 |
| studi lanjut | tunda | 28 | +0 | 36% | +0.0 |
| menikah | batal | 25 | −411 | 12% | +7.3 |
| menikah | tunda | 25 | +7 | 56% | +0.0 |
| jual rumah | batal | 12 | −1 | 42% | +0.0 |
| menanggung biaya ortu | batal | 5 | −63 | 0% | +0.2 |
| mulai usaha | batal | 2 | +0 | 0% | +0.0 |
| renovasi | batal | 2 | −16 | 0% | +0.0 |

## run1: tiga keputusan terbaik dan terburuk tiap orang

| Orang | Paling menguntungkan | Paling merugikan |
|---|---|---|
| Andi | 2039: melamar kerja (3 lamaran) — diuji batal **+799** (err +11)<br>2044: melamar kerja (5 lamaran) — diuji batal **+619**<br>2047: melamar kerja (2 lamaran) — diuji batal **+137** | 2036: menikah (resepsi sederhana) — diuji batal **−1.220**<br>2038: mulai program anak — diuji batal (tidak menambah anak lagi) **−465**<br>2038: mulai program anak — diuji tunda **−341** |
| Bunga | 2041: studi lanjut (ppds_universitas) — diuji tunda **+1.478** (err +7)<br>2036: melamar kerja (1 lamaran) — diuji batal **+693** (err +7)<br>2035: menikah (resepsi sederhana) — diuji batal **+130** | 2037: mulai program anak — diuji batal (tidak menambah anak lagi) **−440**<br>2037: mulai program anak — diuji tunda **−295**<br>2042: mulai program anak — diuji tunda **−146** |
| Citra | 2036: melamar kerja (3 lamaran) — diuji batal **+1.027**<br>2032: beli (rumah_subsidi) — diuji batal **+91** (err +5)<br>2033: menikah (resepsi sederhana) — diuji tunda **+50** | 2035: mulai program anak — diuji batal (tidak menambah anak lagi) **−850**<br>2031: melamar kerja (5 lamaran) — diuji batal **−819**<br>2035: mulai program anak — diuji tunda **−477** |
| Dimas | 2033: melamar kerja (5 lamaran) — diuji batal **+755** (err +20)<br>2043: melamar kerja (5 lamaran) — diuji batal **+199**<br>2035: beli (rumah_kecil) — diuji batal **+94** (err +14) | 2037: mulai program anak — diuji batal (tidak menambah anak lagi) **−377**<br>2037: mulai program anak — diuji tunda **−225**<br>2035: menikah (resepsi menengah) — diuji batal **−186** |
| Eka | 2031: studi lanjut (advokat) — diuji batal **+6.352** (err +8)<br>2034: melamar kerja (5 lamaran) — diuji batal **+5.102** (err +16)<br>2040: beli (apartemen_2br) — diuji batal **+176** (err +7) | 2039: menikah (resepsi menengah) — diuji batal **−555**<br>2040: mulai program anak — diuji batal (tidak menambah anak lagi) **−370**<br>2045: mulai program anak — diuji tunda **−160** |
| Fajar | 2032: melamar kerja (5 lamaran) — diuji batal **+950** (err +16)<br>2040: melamar kerja (5 lamaran) — diuji batal **+713** (err +3)<br>2043: melamar kerja (1 lamaran) — diuji batal **+599** (err +1) | 2034: menikah (resepsi sederhana) — diuji batal **−497**<br>2036: mulai program anak — diuji tunda **−231**<br>2036: mulai program anak — diuji batal (tidak menambah anak lagi) **−231** |
| Gita | 2042: melamar kerja (2 lamaran) — diuji batal **+414**<br>2032: melamar kerja (2 lamaran) — diuji batal **+211** (err +7)<br>2035: beli (apartemen_2br) — diuji batal **+150** (err +13) | 2035: menikah (resepsi sederhana) — diuji batal **−709**<br>2036: mulai program anak — diuji batal (tidak menambah anak lagi) **−447**<br>2036: mulai program anak — diuji tunda **−308** |
| Hadi | 2036: melamar kerja (2 lamaran) — diuji batal **+709**<br>2031: studi lanjut (ppg) — diuji batal **+630**<br>2031: studi lanjut (ppg) — diuji tunda **+630** | 2035: mulai program anak — diuji batal (tidak menambah anak lagi) **−518**<br>2038: mulai program anak — diuji batal (tidak menambah anak lagi) **−227**<br>2033: menikah (resepsi sederhana) — diuji batal **−73** |

## run2: tiga keputusan terbaik dan terburuk tiap orang

| Orang | Paling menguntungkan | Paling merugikan |
|---|---|---|
| Andi | 2044: melamar kerja (3 lamaran) — diuji batal **+933**<br>2038: melamar kerja (3 lamaran) — diuji batal **+525**<br>2032: melamar kerja (4 lamaran) — diuji batal **+287** | 2034: beli (rumah_subsidi) — diuji batal **−244** (err +14)<br>2031: melamar kerja (5 lamaran) — diuji batal **−41** (err +3)<br>2040: jual investasi (saham) — diuji batal **−33** |
| Bunga | 2038: melamar kerja (2 lamaran) — diuji batal **+181**<br>2039: menikah (resepsi sederhana) — diuji tunda **+41** | 2040: mulai program anak — diuji batal (tidak menambah anak lagi) **−338**<br>2034: melamar kerja (4 lamaran) — diuji batal **−291** (err +1)<br>2040: mulai program anak — diuji tunda **−216** |
| Citra | 2031: melamar kerja (5 lamaran) — diuji batal **+3.131** (err +27)<br>2032: beli (rumah_subsidi) — diuji batal **+84** (err +8)<br>2045: jual investasi (saham) — diuji batal **+14** | 2035: mulai program anak — diuji batal (tidak menambah anak lagi) **−699**<br>2035: mulai program anak — diuji tunda **−399**<br>2037: mulai program anak — diuji tunda **−307** |
| Dimas | 2031: melamar kerja (5 lamaran) — diuji batal **+1.515** (err +19)<br>2032: beli (motor) — diuji batal **+312**<br>2032: beli (motor) — diuji tunda **+312** | 2035: menikah (resepsi sederhana) — diuji batal **−1.477**<br>2036: mulai program anak — diuji batal (tidak menambah anak lagi) **−752**<br>2036: mulai program anak — diuji tunda **−464** |
| Eka | 2044: melamar kerja (1 lamaran) — diuji batal **+1.396**<br>2033: melamar kerja (5 lamaran) — diuji batal **+158**<br>2031: melamar kerja (5 lamaran) — diuji batal **+156** | 2044: menikah (resepsi menengah) — diuji batal **−274**<br>2044: mulai program anak — diuji batal (tidak menambah anak lagi) **−253**<br>2040: beli (apartemen_2br) — diuji batal **−248** (err +5) |
| Fajar | 2035: beli (motor) — diuji batal **+180**<br>2033: beli (rumah_subsidi) — diuji batal **+71** (err +8)<br>2033: menikah (resepsi sederhana) — diuji tunda **+61** | 2033: menikah (resepsi sederhana) — diuji batal **−930**<br>2037: melamar kerja (2 lamaran) — diuji batal **−745**<br>2034: mulai program anak — diuji batal (tidak menambah anak lagi) **−565** |
| Gita | 2037: melamar kerja (4 lamaran) — diuji batal **+499** (err +5)<br>2031: melamar kerja (5 lamaran) — diuji batal **+454** (err +12)<br>2042: melamar kerja (2 lamaran) — diuji batal **+404** (err +5) | 2034: menikah (resepsi sederhana) — diuji batal **−882**<br>2035: mulai program anak — diuji batal (tidak menambah anak lagi) **−286**<br>2040: mulai program anak — diuji batal (tidak menambah anak lagi) **−98** |
| Hadi | 2031: studi lanjut (ppg) — diuji batal **+923** (err +5)<br>2031: studi lanjut (ppg) — diuji tunda **+923** (err +5)<br>2032: melamar kerja (5 lamaran) — diuji batal **+504** (err +20) | 2036: menikah (resepsi sederhana) — diuji batal **−514**<br>2037: mulai program anak — diuji batal (tidak menambah anak lagi) **−448**<br>2037: mulai program anak — diuji tunda **−261** |

## run3: tiga keputusan terbaik dan terburuk tiap orang

| Orang | Paling menguntungkan | Paling merugikan |
|---|---|---|
| Andi | 2041: melamar kerja (2 lamaran) — diuji batal **+305**<br>2043: melamar kerja (2 lamaran) — diuji batal **+175**<br>2034: melamar kerja (3 lamaran) — diuji batal **+97** | 2034: menikah (resepsi sederhana) — diuji batal **−1.144**<br>2035: mulai program anak — diuji batal (tidak menambah anak lagi) **−596**<br>2035: mulai program anak — diuji tunda **−331** |
| Bunga | 2036: melamar kerja (1 lamaran) — diuji batal **+688** (err +8)<br>2035: beli (motor) — diuji batal **+151**<br>2035: beli (motor) — diuji tunda **+151** | 2034: melamar kerja (4 lamaran) — diuji batal **−509** (err +7)<br>2037: mulai program anak — diuji batal (tidak menambah anak lagi) **−508**<br>2035: menikah (resepsi sederhana) — diuji batal **−303** |
| Citra | 2037: beli (rumah_subsidi) — diuji batal **+65** (err +11)<br>2035: melamar kerja (5 lamaran) — diuji batal **+33**<br>2045: jual investasi (saham) — diuji batal **+28** | 2036: melamar kerja (4 lamaran) — diuji batal **−608** (err +12)<br>2044: menikah (resepsi sederhana) — diuji batal **−381**<br>2044: menikah (resepsi sederhana) — diuji tunda **−236** |
| Dimas | 2032: melamar kerja (5 lamaran) — diuji batal **+1.245** (err +11)<br>2045: jual investasi (saham) — diuji batal **+57**<br>2043: beli (rumah_kecil) — diuji batal **+26** (err +6) | 2037: menikah (resepsi sederhana) — diuji batal **−667**<br>2038: mulai program anak — diuji batal (tidak menambah anak lagi) **−527**<br>2038: mulai program anak — diuji tunda **−295** |
| Eka | 2035: melamar kerja (5 lamaran) — diuji batal **+670**<br>2036: beli (rumah_subsidi) — diuji batal **+200** (err +13)<br>2034: melamar kerja (5 lamaran) — diuji batal **+19** | 2033: melamar kerja (5 lamaran) — diuji batal **−733**<br>2039: mulai program anak — diuji batal (tidak menambah anak lagi) **−364**<br>2038: menikah (resepsi sederhana) — diuji batal **−325** |
| Fajar | 2033: menikah (resepsi sederhana) — diuji tunda **+164** (err +11)<br>2035: beli (rumah_subsidi) — diuji batal **+80** (err +10)<br>2045: jual investasi (saham, deposito) — diuji batal **+41** | 2036: mulai program anak — diuji batal (tidak menambah anak lagi) **−451**<br>2040: mulai program anak — diuji tunda **−199**<br>2040: mulai program anak — diuji batal (tidak menambah anak lagi) **−199** |
| Gita | 2045: melamar kerja (2 lamaran) — diuji batal **+384**<br>2037: melamar kerja (4 lamaran) — diuji batal **+131**<br>2041: melamar kerja (1 lamaran) — diuji batal **+75** | 2037: menikah (resepsi sederhana) — diuji batal **−411**<br>2038: mulai program anak — diuji batal (tidak menambah anak lagi) **−297**<br>2042: mulai program anak — diuji tunda **−135** |
| Hadi | 2034: melamar kerja (1 lamaran) — diuji batal **+891** (err +9)<br>2038: studi lanjut (ppg) — diuji batal **+467** (err +5)<br>2034: beli (rumah_subsidi) — diuji batal **+182** (err +16) | 2033: menikah (resepsi sederhana) — diuji batal **−612**<br>2035: mulai program anak — diuji batal (tidak menambah anak lagi) **−527**<br>2035: mulai program anak — diuji tunda **−283** |

