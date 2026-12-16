# Biaya Hidup & Biaya Properti Indonesia — data riset untuk simulasi (per 16 Des 2026)

Satuan: rupiah per bulan kecuali disebut lain. Tingkat kota: **jakarta** (DKI + inti Jabodetabek), **kota_menengah** (Bandung/Surabaya/Semarang/Yogyakarta), **daerah** (kabupaten/kota kecil).

Label sumber:
- **[RESMI]** = BPS, BI, PLN/ESDM, BPJS, BAZNAS, Pemda/Kementerian (termasuk bila dikutip media, asal angkanya dari instansi).
- **[MEDIA]** = media berita, portal properti (Rumah123, Mamikos, dll.), konsultan (Colliers/JLL), Numbeo (crowdsourced), situs bank/asuransi.
- **[ESTIMASI]** = hitungan/turunan penulis dari angka bersumber (dasar hitungan disebut).
- **[TIDAK KETEMU]** = tidak ditemukan sumber yang layak.

Catatan metode: sebagian besar angka dibaca dari ringkasan hasil pencarian dan halaman yang di-crawl (Numbeo, Global Property Guide, Rumah123 Flash Report, Kompas, CNBC, Mamikos). Dokumen BI SHPR (PDF) dan tabel BPS Susenas 2025 tidak bisa di-crawl (tabel BPS berbasis JavaScript), jadi angka dari situ diambil dari kutipan media.

---

## 0. Patokan makro (untuk kalibrasi)

| Indikator | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| Biaya hidup (nilai konsumsi) rata-rata rumah tangga, Jakarta | Rp14,88 jt/RT/bln | SBH 2022 (rilis Des 2023) | https://www.cnnindonesia.com/ekonomi/20231212183921-532-1036348/survei-bps-biaya-hidup-di-jakarta-rp148-juta-tertinggi-di-ri | [RESMI] |
| Idem, Bekasi | Rp14,34 jt | SBH 2022 | https://www.jawapos.com/ekonomi/013476192/daftar-10-kota-dengan-biaya-hidup-tertinggi-di-indonesia-dki-jakarta-no-1-sampai-rp-149-juta-per-bulan | [RESMI] |
| Idem, Surabaya | Rp13,36 jt | SBH 2022 | https://ekonomi.bisnis.com/read/20231212/9/1723190/survei-bps-biaya-hidup-di-jakarta-paling-mahal-tembus-rp1488-juta | [RESMI] |
| Idem, Bogor | ±Rp10,73 jt | SBH 2022 | https://indonesiabaik.id/infografis/berapa-biaya-hidup-di-kota-sohib-ya | [RESMI] |
| Idem, terendah (Cilacap) | ±Rp5,37 jt | SBH 2022 | https://finance.detik.com/berita-ekonomi-bisnis/d-7085173/biaya-hidup-di-jakarta-tertinggi-cilacap-paling-rendah | [RESMI] |
| Idem, Bandung/Semarang/Yogyakarta | — | SBH 2022 | (tidak ditemukan di kutipan media) | [TIDAK KETEMU] |
| Komponen Jakarta: perumahan+air+listrik+gas ≈ Rp3,2 jt; makanan+minuman+tembakau ≈ Rp2,8 jt per RT | | SBH 2022 | https://www.cnbcindonesia.com/lifestyle/20251104092031-33-682007/survei-bps-ungkap-biaya-hidup-di-jakarta-hampir-rp15-juta-bulan | [RESMI] via media |
| Garis kemiskinan DKI Jakarta | Rp852.768/kapita/bln (makanan Rp591.933; non-makanan Rp260.835) | Mar 2025 | https://koran-jakarta.com/2025-07-25/garis-kemiskinan-jakarta-lebih-tinggi-dari-angka-nasional | [RESMI] |
| Garis kemiskinan nasional | Rp609.160/kapita/bln | Mar 2025 | https://www.bps.go.id/id/news/2025/07/25/731/tingkat-kemiskinan-kembali-menurun.html | [RESMI] |
| Rata-rata upah buruh Jakarta | Rp5,9 jt (Agu 2025); ±Rp5,74 jt (Mei 2026) | 2025–2026 | https://megapolitan.kompas.com/read/2026/10/30/09242941/bukan-sekadar-gaya-hidup-ekonom-ungkap-tekanan-finansial-pekerja-jakarta | [RESMI] via media |
| Inflasi sewa & kontrak rumah Jakarta (yoy) | 1,05% (Des 2024); 0,47% (Nov 2025) | 2024–2025 | idem | [RESMI] via media |
| Porsi pendapatan ditabung (Survei Konsumen BI) | 15,4% | Sep 2026 | idem | [RESMI] via media |
| Estimasi biaya bulanan tanpa sewa, 1 orang (Numbeo) | Jakarta Rp8,92 jt; Surabaya Rp8,16 jt; Yogyakarta Rp7,83 jt; Bandung Rp7,65 jt | Des 2026 | https://www.numbeo.com/cost-of-living/in/Jakarta?displayCurrency=IDR | [MEDIA] (crowdsourced, cenderung gaya ekspat) |
| Idem, keluarga 4 orang tanpa sewa | Jakarta Rp31,6 jt; Surabaya Rp29,2 jt; Yogyakarta Rp28,2 jt; Bandung Rp28,0 jt | Des 2026 | https://www.numbeo.com/cost-of-living/in/Bandung?displayCurrency=IDR | [MEDIA] |
| Gaji bersih rata-rata (Numbeo) | Jakarta Rp7,63 jt; Surabaya Rp4,47 jt; Bandung Rp4,44 jt | Des 2026 | https://www.numbeo.com/cost-of-living/in/Surabaya?displayCurrency=IDR | [MEDIA] |

---

## 1. Tempat tinggal sewa

### 1a. Kos

| Item | Jakarta | Kota menengah | Daerah | Tahun | Sumber | Label |
|---|---|---|---|---|---|---|
| Kos murah, non-AC, KM luar | Rp800 rb (Joglo, Jakbar); non-AC Rp1,0 jt (Ancol); Mamikos punya kategori "Kost 500K" | Bandung Rp550 rb–1 jt (listing Rumah123); Surabaya KM luar ±Rp700 rb | Solo Rp250–300 rb (KM luar); Purwokerto ada Rp750 rb | 2025–2026 | https://mamikos.com/kost/kost-500k-jakarta-murah ; https://www.rumah123.com/sewa/jakarta-utara/poi/stasiun-ancol/kost/ ; https://www.rumah123.com/sewa/bandung/bulanan/kost/ ; https://mojok.co/terminal/kekurangan-kos-300-ribuan-di-solo/ | [MEDIA] (listing, bukan rata-rata) |
| Kos AC + KM dalam | Rp1,6 jt (Jakpus, AC); Rp2 jt (Mampang, 3×3 m, KM dalam); listing Rp1,25–1,3 jt di Jakbar | Bandung Rp1,5–1,9 jt (olahan Mamikos); Yogyakarta Rp765 rb–1,09 jt (listing); Surabaya KM dalam ≥Rp1 jt | Purwokerto rata-rata Rp1,2–1,7 jt; Solo Rp1,3–1,7 jt; Malang Rp600–900 rb (anekdot) | 2025–2026 | https://megapolitan.kompas.com/read/2026/10/30/09242941/bukan-sekadar-gaya-hidup-ekonom-ungkap-tekanan-finansial-pekerja-jakarta ; https://mamikos.com/info/?p=323097 ; https://mamikos.com/info/biaya-hidup-di-solo-kst/ | [MEDIA] |
| Kos KM dalam, tahunan | Rp6 jt – >Rp15 jt/tahun | — | — | tanpa tanggal | https://mamikos.com/info/kisaran-harga-kost-di-jakarta-berbagai-tipe-kamar-mandi-dalam/ | [MEDIA] |
| Coliving (Rukita) KM luar + AC | Rp1,3–1,4 jt (Cengkareng, listrik tidak termasuk) | — | — | 2026 | https://www.rukita.co/en/place/cemara-house-cengkareng | [MEDIA] |
| Bodetabek (rata-rata kos) | Bogor Rp1,6–1,8 jt; Tangerang Rp1,8–2 jt (terendah ±Rp1,3 jt) | — | — | 2026 | https://mamikos.com/info/biaya-hidup-di-bogor-kst/ ; https://mamikos.com/info/biaya-hidup-di-tangerang-kst/ | [MEDIA] |
| Seri statistik harga kos | — | — | — | — | Ekonom GREAT Institute: belum ada seri data harga kos yang representatif (Kompas, 30 Okt 2026) | [TIDAK KETEMU] |

### 1b. Apartemen sewa

| Item | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| Sewa 1BR pusat kota / luar pusat — Jakarta | Rp6,44 jt / Rp3,81 jt | Des 2026 | https://www.numbeo.com/cost-of-living/in/Jakarta?displayCurrency=IDR | [MEDIA] |
| Idem — Surabaya | Rp5,41 jt / Rp2,54 jt | Des 2026 | https://www.numbeo.com/cost-of-living/in/Surabaya?displayCurrency=IDR | [MEDIA] |
| Idem — Bandung | Rp4,45 jt / Rp3,07 jt | Des 2026 | https://www.numbeo.com/cost-of-living/in/Bandung?displayCurrency=IDR | [MEDIA] |
| Sewa 3BR pusat / luar — Jakarta; Surabaya; Bandung | Rp18,5 jt / Rp8,73 jt; Rp14,6 jt / Rp5,50 jt; Rp6,83 jt / Rp4,88 jt | Des 2026 | Numbeo (URL di atas) | [MEDIA] |
| Studio Jakarta pinggiran (Delta Cakung, Sunter Park View, Bassura) | Rp1,1–1,5 jt | tanpa tanggal (kemungkinan lama) | https://jendela360.com/info/7-apartemen-studio-di-jakarta-dengan-harga-sewa-1-jutaan-per-bulan/ | [MEDIA] |
| Studio Citra Living (Jakbar) termurah | ±Rp2,6 jt | 2025–2026 | https://travelio.com/En/sewa-apartemen/apartemen-citra-living | [MEDIA] |
| Studio Thamrin City (Cosmo Terrace) | Rp4,1–9,4 jt | tanpa tanggal | https://jendela360.com/sewa-apartemen-cosmo-terrace-jakarta-residence-thamrin-city/studio | [MEDIA] |
| Sewa apartemen CBD / non-CBD (per m²) | Rp470–480 rb/m²/bln; Rp410–420 rb/m²/bln | 2025 | https://www.globalpropertyguide.com/asia/indonesia (mengutip Colliers) | [MEDIA] |
| Serviced apartment Jakarta | ±Rp457 rb/m²/bln; okupansi 61% | Q3 2026 | https://realestateasia.com/indonesian/node/514608522 | [MEDIA] |
| Pertumbuhan sewa apartemen | +0,9% yoy (H1 2025) | 2025 | https://www.metrotvnews.com/read/k8oCVlzQ-pasar-sewa-apartemen-positif-didukung-pertumbuhan-unit-baru | [MEDIA] |
| Sewa studio di kabupaten/daerah | — | — | — | [TIDAK KETEMU] (pasar apartemen nyaris tidak ada di daerah) |

### 1c. Kontrak rumah

| Item | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| Kontrakan 2KT Bekasi (listing) | Rp1,8 jt/bln (dekat LRT Jatibening); Rp2,25 jt/bln (Jaka Setia) | 2025 | https://www.rumah123.com/sewa/bekasi/poi/asmi-stansa/kost/ ; https://www.rumah123.com/sewa/bekasi/poi/stba-pertiwi/kost/ | [MEDIA] |
| Sewa rumah Bekasi pusat (Bekasi Barat/Timur/Summarecon) | Rp45–70 jt/tahun (≈Rp3,75–5,8 jt/bln) | tanpa tanggal | https://www.pinhome.id/info-area/perbandingan-biaya-sewa-rumah-di-depok-tangerang-dan-bekasi | [MEDIA] |
| Sewa rumah Bekasi pinggiran (Tambun, Cikarang, Babelan) | Rp6,6–30 jt/tahun (≈Rp0,55–2,5 jt/bln) | tanpa tanggal | idem | [MEDIA] |
| Kontrakan 2KT DKI Jakarta (rata-rata) | — | — | — | [TIDAK KETEMU] |
| Yogyakarta 2KT (Maguwoharjo, Mlati) | Rp11–16 jt/tahun (≈Rp0,9–1,3 jt/bln) | Agu–Sep 2026 | https://mojok.co/pojokan/kontrakan-jogja-mahal-tapi-nggak-bikin-stres/ | [MEDIA] |
| Yogyakarta: rumah perumahan standar / rumah di desa | ±Rp30 jt/tahun / Rp8–16 jt/tahun | 2026 | idem | [MEDIA] |
| Semarang (listing, jumlah KT tak disebut) | Rp32–45 jt/tahun (Banyumanik, Ngaliyan) | 2025–2026 | https://www.rumah123.com/sewa/jawa-tengah/under-50-million/house/ | [MEDIA] |
| Kebiasaan bayar | Daerah (Yogya) umumnya bayar setahun di muka, sebagian minimal 2 tahun | 2026 | https://mojok.co/pojokan/kontrakan-jogja-mahal-tapi-nggak-bikin-stres/ | [MEDIA] |
| Kontrak rumah Bandung | — | — | — | [TIDAK KETEMU] |

---

## 2. Makan per orang per bulan

| Item | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| Masak sendiri, Jakarta | Rp1–1,5 jt/bln | 2025–2026 | https://dealls.com/pengembangan-karir/biaya-hidup-di-jakarta | [MEDIA] |
| Warteg 3×/hari, Jakarta | ±Rp1,35–1,4 jt (Rp15 rb/porsi); Rp1,3–2 jt (Rp20–30 rb/porsi) | 2025–2026 | https://pegadaian.co.id/artikel/inspirasi/biaya-hidup-di-jakarta | [MEDIA] |
| Contoh pekerja kos Jakarta (gaji Rp7 jt) | makan ±Rp1,5 jt/bln | Okt 2026 | https://megapolitan.kompas.com/read/2026/10/30/09242941/bukan-sekadar-gaya-hidup-ekonom-ungkap-tekanan-finansial-pekerja-jakarta | [MEDIA] |
| Perantau hemat Jakarta (nasi telur warteg ±Rp15 rb) | ±Rp1,2 jt/bln | 2025 | https://mojok.co/liputan/ragam/cara-bertahan-hidup-di-jakarta-modal-2-juta/ | [MEDIA] |
| Makan di resto murah (1 porsi) | Jakarta Rp50 rb; Surabaya Rp30 rb; Bandung Rp25 rb | Des 2026 | Numbeo (URL bagian 0) | [MEDIA] |
| Makan berdua resto menengah (3 menu) | Jakarta Rp315 rb; Bandung Rp250 rb; Surabaya Rp202,5 rb | Des 2026 | Numbeo | [MEDIA] |
| Kopi cappuccino | Jakarta ±Rp35 rb | Des 2026 | Numbeo | [MEDIA] |
| Bahan pokok Jakarta | beras 1 kg Rp16,8 rb; telur 12 Rp34,5 rb; ayam fillet 1 kg Rp64,1 rb; susu 1 L Rp24 rb | Des 2026 | Numbeo | [MEDIA] |
| Garis kemiskinan makanan DKI | Rp591.933/kapita/bln (batas bawah) | Mar 2025 | https://koran-jakarta.com/2025-07-25/garis-kemiskinan-jakarta-lebih-tinggi-dari-angka-nasional | [RESMI] |
| Rata-rata pengeluaran makanan per kapita (Susenas 2025) per provinsi/kota-desa | tabel ada tapi isi tak terbaca | 2025 | https://www.bps.go.id/id/statistics-table/3/V1ZKMWVrSTNOek5ZZUZOcVZEZGFValJvV0hWalFUMDkjMw==/rata-rata-pengeluaran-per-kapita-sebulan-makanan-dan-bukan-makanan-di-daerah-perkotaan-dan-perdesaan-menurut-provinsi--rupiah-.html?year=2025 | [TIDAK KETEMU] (angka) |
| Pola "mewah" (sering kafe/resto) per bulan | — | — | — | [TIDAK KETEMU] (diturunkan di bagian Usulan) |
| Rasio biaya anak : dewasa | Skala ekuivalensi OECD termodifikasi: dewasa pertama 1,0; dewasa tambahan 0,5; anak <14 tahun 0,3 (untuk seluruh konsumsi, bukan khusus makanan) | konvensi | https://www.oecd.org/els/soc/OECD-Note-EquivalenceScales.pdf | [ESTIMASI] (rasio khusus Indonesia [TIDAK KETEMU]) |

---

## 3. Transport

| Item | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| TransJakarta | Rp3.500 flat; Rp2.000 pukul 05.00–07.00 | awal 2026 | https://ekonomi.bisnis.com/read/20260106/98/1942136/lengkap-tarif-transjakarta-krl-mrt-hingga-lrt-awal-2026 | [RESMI] via media |
| Rencana kenaikan TransJakarta | usulan Rp5.000; diberitakan naik Januari 2027 | Nov 2025 / Sep 2026 | https://www.metrotvnews.com/read/kWDCmYyM-tarif-transjakarta-naik-januari-2027-mrt-lrt-menyusul | [MEDIA] |
| KRL Commuter Line | Rp3.000 untuk 25 km pertama; tidak naik (Kemenhub, Jun 2026) | 2026 | https://finance.detik.com/infrastruktur/d-8549190/tarif-krl-dipastikan-tidak-naik | [RESMI] via media |
| MRT Jakarta | Rp4.000–14.000 | 2026 | https://ekonomi.bisnis.com/read/20260106/98/1942136/lengkap-tarif-transjakarta-krl-mrt-hingga-lrt-awal-2026 | [RESMI] via media |
| LRT Jakarta / LRT Jabodebek | Rp5.000 / Rp5.000–20.000 | 2026 | idem | [RESMI] via media |
| Kartu bulanan transport umum (Numbeo) | Jakarta Rp210 rb; Bandung Rp232 rb; Surabaya Rp300 rb | Des 2026 | Numbeo | [MEDIA] |
| Ojol Jabodetabek (Zona II, KP 667/2022) | Rp2.650–2.750/km; minimal 4 km pertama Rp10.500–13.000 | 2022, masih dirujuk 2025 | https://ekonomi.bisnis.com/read/20250701/98/1889311/simulasi-tarif-ojol-jika-naik-8-15-cek-besarannya | [RESMI] via media |
| Rencana kenaikan ojol | +8–15% per zona (Jun–Jul 2025; status final belum terkonfirmasi) | 2025 | https://ekonomi.bisnis.com/read/20250630/98/1889093/siap-siap-tarif-ojol-bakal-naik-8-15-kemenhub-sesuai-zona | [MEDIA] |
| Biaya ojol harian per bulan | — | — | — | [TIDAK KETEMU] (lihat Usulan) |
| Pertalite | Rp10.000/L (tidak naik s.d. akhir 2026) | Des 2026 | https://www.viva.co.id/bisnis/1947615-cek-harga-bbm-pertamina-terbaru-1-desember-2026-pertamax-hingga-pertalite-masih-segini | [RESMI] via media |
| Pertamax (Jabodetabek, Jawa-Bali) | Rp15.950/L (sejak 1 Agu 2026); Des 2025 masih Rp12.750 | Des 2026 | https://katadata.co.id/berita/energi/6b0e2a3c4c161/cek-harga-bbm-nonsubsidi-dari-pertamax-hingga-pertamina-dex-per-1-desember-2026 ; https://www.cnbcindonesia.com/news/20251201093717-4-689882/daftar-harga-resmi-bbm-pertamina-dari-aceh-papua-berlaku-1-desember/amp | [RESMI] via media |
| Motor: ganti oli | Rp50–200 rb per kali (bengkel umum Rp75–180 rb) | Des 2026 | https://moladin.com/news/ganti-oli-motor-berapa-harganya/ | [MEDIA] |
| Motor 125cc: servis setahun | Vario 125 ±Rp173,5 rb (tahun pertama); Supra X 125 ±Rp158,5 rb; Gear 125 jasa ±Rp380 rb + oli | lama/tanpa tanggal | https://kumparan.com/kumparanoto/biaya-servis-honda-vario-125-dan-150-selama-3-tahun-pemakaian-1ulSJ0iIScm | [MEDIA] |
| Motor: pajak tahunan (PKB) | — | — | — | [TIDAK KETEMU] |
| Mobil: contoh anggaran (mobil baru) | BBM Rp500 rb + tol Rp500 rb + parkir Rp100 rb/bln; pajak ±Rp3,5 jt/thn; asuransi ±Rp4 jt/thn → disisihkan ±Rp1,725 jt/bln | 2025 | https://www.autofun.co.id/berita/3-persiapan-sebelum-beli-mobil-baru-milenial-wajib-tahu-kalau-nggak-mau-bangkrut-46529 | [MEDIA] |
| Mobil: asuransi all risk | Rp4–6 jt/thn untuk mobil Rp250 jt | 2025 | https://moladin.com/news/biaya-kepemilikan-mobil-kredit-cara-hitung-cicilan-asuransi-pajak-dan-tips-budgeting-aman/ | [MEDIA] |
| Mobil: servis berkala | Rp300–600 rb/bln (masa servis gratis); tabungan servis Rp250–300 rb/bln | 2025 | https://www.viva.co.id/otomotif/1877228-segini-biaya-pakai-honda-cr-v-sehari-hari-di-jakarta | [MEDIA] |
| Mobil: parkir Jakarta (contoh) | ±Rp400 rb/bln + sewa lahan parkir ±Rp250 rb/bln | tanpa tanggal | https://mojok.co/terminal/beli-mobil-mahal-belum-lagi-hidden-cost-yang-lumayan/amp/ | [MEDIA] |

---

## 4. Utilitas

| Item | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| Listrik R-1 450 VA subsidi | Rp415/kWh | Q4 2026 | https://www.metrotvnews.com/read/NA0CzpEz-daftar-lengkap-tarif-listrik-pln-akhir-oktober-2026-per-kwh | [RESMI] via media |
| Listrik R-1 900 VA subsidi | Rp605/kWh | Q4 2026 | idem | [RESMI] via media |
| Listrik R-1 900 VA nonsubsidi (RTM) | Rp1.352/kWh | Q4 2026 | idem | [RESMI] via media |
| Listrik R-1 1.300 VA dan 2.200 VA | Rp1.444,70/kWh | Q4 2026 (tidak berubah sejak 2025) | idem; https://ekonomi.bisnis.com/read/20250924/44/1914399/tok-tarif-listrik-oktober-desember-2025-tidak-naik | [RESMI] via media |
| Listrik R-2 3.500–5.500 VA | Rp1.699,53/kWh | Q4 2026 | idem | [RESMI] via media |
| Tagihan listrik tipikal kos/rumah/apartemen | — | — | — | [TIDAK KETEMU] (dihitung di Usulan) |
| Utilitas dasar apartemen 85 m² (listrik, air, sampah) | Jakarta Rp1,74 jt; Surabaya Rp1,35 jt; Bandung Rp760 rb | Des 2026 | Numbeo | [MEDIA] |
| Air PAM Jaya, RT sederhana II | Rp4.000/m³ (0–10 m³); Rp7.500 (11–20); Rp9.500 (>20) | 2025 (Pergub 37/2024) | https://www.antaranews.com/berita/4621398/pam-jaya-perlu-tiru-layanan-kota-maju-agar-air-bisa-langsung-diminum ; https://www.bloombergtechnoz.com/detail-news/58818/tarif-air-pam-jaya-naik-mulai-januari-2025-ini-rinciannya/2 | [RESMI] via media |
| Air PAM Jaya, RT menengah I | Rp4.900 (0–10); Rp9.500 (11–20); Rp12.500 (>20) | 2025 | idem | [RESMI] via media |
| Air PAM Jaya, RT menengah II / di atas menengah I | Rp6.000/10.500/14.000; Rp6.825/12.500/17.500 | 2025 | idem | [RESMI] via media |
| Air PAM Jaya, rusun/apartemen (K III) | ±Rp21.500–21.550/m³ | 2025 | https://rm.id/baca-berita/megapolitan/252162/tarif-air-pam-jakarta-naik-71-persen-warga-rusun-protes-ngadu-ke-gubernur | [RESMI] via media |
| Air PAM Jaya, RT sangat sederhana (Kartu Air Sehat) | Rp1.000/m³ | 2025 | https://www.cnbcindonesia.com/news/20250502131201-4-630428/pam-jaya-pasang-tarif-air-terjangkau-rp-1000-per-meter-kubik | [RESMI] via media |
| Standar kebutuhan pokok air | 10 m³/KK/bln (Kemendagri) | 2025 | https://economy.okezone.com/read/2024/12/26/320/3098831/tarif-air-bersih-di-jakarta-naik-mulai-1-januari-2025?page=all | [RESMI] via media |
| Tarif PDAM kota menengah/daerah | — | — | — | [TIDAK KETEMU] |
| LPG 3 kg (HET pangkalan) | DKI Rp16.000/tabung; Tangsel Rp19.000; HET ditetapkan pemda; dijamin tidak naik 2026 | 2026 | https://ekonomi.bisnis.com/read/20260417/44/1967483/bahlil-jamin-harga-lpg-3-kg-tak-naik | [RESMI] via media |
| LPG Bright Gas 12 kg | Rp218.000/tabung (Jawa, Agu 2026); luar Jawa Rp222–277 rb | 2026 | https://ekonomi.bisnis.com/read/20260815/44/1996598/pertamina-turunkan-harga-bright-gas-ini-rinciannya | [RESMI] via media |
| Internet rumah | IndiHome 50 Mbps mulai Rp230 rb (paket + OTT Rp345 rb); IndiHome 75 Mbps Rp270 rb; First Media 50 Mbps Rp229 rb (promo; normal Rp289 rb); Biznet 60 Mbps Rp175 rb, 100 Mbps Rp250 rb; MyRepublic 30/50 Mbps Rp260.850 | Des 2025–Mar 2026 | https://teknologi.bisnis.com/read/20251204/101/1932755/perbandingan-tarif-langganan-internet-indihome-myrepublic-first-media-dan-biznet-home ; https://teknologi.bisnis.com/read/20260303/101/1957471/ada-internet-rakyat-biznet-pelanggan-pertimbangkan-kualitas-bukan-harga | [MEDIA] |
| Internet rumah, mayoritas pengguna | WiFi ±Rp300 rb/bln (APJII) | 2025 | https://katadata.co.id/digital/teknologi/6a350b4ba26a5/survei-apjii-mayoritas-warga-ri-bayar-internet-rp-100-ribu-dan-wifi-rp-300-ribu | [MEDIA] (survei asosiasi) |
| Broadband 60 Mbps+ (Numbeo) | Jakarta Rp332 rb; Bandung Rp327 rb; Surabaya Rp287 rb | Des 2026 | Numbeo | [MEDIA] |
| Paket data seluler | 55,3% pengguna Rp50–100 rb/bln; 32,5% < Rp50 rb (APJII 2026) | 2026 | https://teknologi.bisnis.com/read/20260615/101/1981016/mayoritas-pengguna-internet-seluler-ri-keluarkan-rp50000-rp100000-per-bulan | [MEDIA] |
| Pengeluaran pulsa per kapita (BPS) | Rp15.285/bln (kota Rp17.949; desa Rp11.372) | 2025 | https://teknologi.bisnis.com/read/20251120/101/1930282/belanja-pulsa-warga-pedesaan-dan-perkotaan-menurun-dalam-10-tahun-terakhir | [RESMI] via media |
| Pengeluaran telekomunikasi per rumah tangga | Rp220.216/bln | 2025 | https://databoks.katadata.co.id/utilitas/statistik/6afbbadf5676e/rerata-pengeluaran-rumah-tangga-indonesia-untuk-telekomunikasi-pada-2025 | [RESMI] via media |
| Paket HP 10GB+ (Numbeo) | Jakarta Rp108 rb; Surabaya Rp111 rb; Bandung Rp91 rb | Des 2026 | Numbeo | [MEDIA] |

---

## 5. Kesehatan

| Item | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| BPJS Kesehatan mandiri Kelas 1 | Rp150.000/orang/bln | s.d. Des 2026 (belum naik) | https://finansial.bisnis.com/read/20261208/215/2027679/iuran-bpjs-kesehatan-terbaru-2026-untuk-mandiri-dan-pegawai | [RESMI] via media |
| BPJS Kesehatan mandiri Kelas 2 | Rp100.000/orang/bln | s.d. Des 2026 | idem | [RESMI] via media |
| BPJS Kesehatan mandiri Kelas 3 | Rp35.000 dibayar peserta (tarif Rp42.000, subsidi Rp7.000) | s.d. Des 2026 | https://finansial.bisnis.com/read/20260308/215/1958656/6-fakta-iuran-bpjs-kesehatan-2026-tarif-kelas-iii-rp42000-per-orang | [RESMI] via media |
| Catatan | KRIS menggantikan kelas rawat inap; kenaikan iuran sempat diwacanakan Menkes namun belum ada Perpres baru per Des 2026 | 2025–2026 | https://www.metrotvnews.com/read/KvJCJBrw-benarkah-iuran-bpjs-kesehatan-bakal-naik-di-2026-ini-penjelasan-menkes | [MEDIA] |
| BPJS pekerja penerima upah | iuran berbasis persentase upah (rincian per kelompok di sumber) | 2025 | https://finansial.bisnis.com/read/20250715/215/1893366/6-kelompok-peserta-bpjs-kesehatan-dan-besaran-iurannya-2025 | [RESMI] via media |
| Asuransi kesehatan swasta usia 20–30 | Rp200–500 rb/bln | 2026 | https://industry.co.id/read/152124/asuransi-kesehatan-terbaik-2026-perbandingan-bpjs-vs-swasta | [MEDIA] |
| Asuransi kesehatan swasta usia 31–40 | Rp400 rb–1 jt/bln | 2026 | idem | [MEDIA] |
| Ilustrasi umur 30, rawat inap limit Rp300 jt/thn, kamar standar | ±Rp368 rb/bln | 2025 | https://www.babelinsight.id/cara-menghitung-premi-asuransi-kesehatan-non-bpjs | [MEDIA] |
| Rata-rata premi kesehatan (Great Eastern) | ±Rp940 rb (Apr 2024) → ±Rp1,09 jt (Apr 2025) | 2025 | https://www.greateasternlife.com/id/in/asuransi-individu/mengenal-asuransi/bagaimana-memulai-rencana/asuransi-kesehatan/harga-premi-asuransi-kesehatan.html | [MEDIA] |
| Kenaikan premi industri | 30–100% dalam 2 tahun (sebagian perusahaan) | 2025 | https://finansial.bisnis.com/read/20250629/215/1888806/co-payment-diharap-redam-premi-asuransi-kesehatan-yang-melonjak-30-100-dalam-2-tahun | [MEDIA] |
| Co-payment (SEOJK 7/2025) | maks Rp300 rb/klaim rawat jalan; Rp3 jt/klaim rawat inap | 2025 | idem | [RESMI] via media |

---

## 6. Kebutuhan pribadi, rumah tangga, bayi, ART

| Item | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| Potong rambut pria | Jakarta Rp67,5 rb; Bandung Rp55 rb; Surabaya Rp45 rb | Des 2026 | Numbeo | [MEDIA] |
| Potong rambut wanita (cuci+potong) | Jakarta Rp215 rb; Surabaya Rp150 rb; Bandung Rp95 rb | Des 2026 | Numbeo | [MEDIA] |
| Jeans Levi's 501 / dress chain store / sepatu lari Nike (Jakarta) | Rp1,05 jt / Rp502 rb / Rp1,59 jt | Des 2026 | Numbeo | [MEDIA] |
| Jasa bersih-bersih per jam | Jakarta Rp65 rb; Bandung Rp65 rb; Surabaya Rp62,5 rb | Des 2026 | Numbeo | [MEDIA] |
| Pengeluaran per kapita sabun, pakaian, barang pribadi (Susenas) | publikasi ada ("Pengeluaran untuk Konsumsi Penduduk Indonesia Sept 2025") tapi angka tak terbaca | 2025 | https://www.bps.go.id/id/publication/2026/05/29/057b21b35bc236c5ede9d160/pengeluaran-untuk-konsumsi-penduduk-indonesia-september-2025.html | [TIDAK KETEMU] (angka) |
| Susu formula 0–6 bulan | Rp100–260 rb per 400 g; termurah Rp53.100, termahal Rp425.000 per 400 g | 2025 | https://www.popmama.com/baby/0-6-months/daftar-harga-susu-formula-dari-termurah-hingga-termahal-00-szlrt-7h0s29 | [MEDIA] |
| Kebutuhan susu formula penuh | ±4.000 g/bln (perencana keuangan, 2021) → ±Rp1,35 jt/bln pada harga waktu itu | 2021 | https://mojok.co/awam/tips-hemat-keluarga-baru-setelah-punya-bayi/ | [MEDIA] (lama) |
| Popok sekali pakai | ±Rp1.700/lembar; ±300 lembar/bln di awal; ±Rp3,5 jt/tahun (≈Rp290 rb/bln); estimasi lain ±Rp600 rb/bln | 2025 | https://www.popmama.com/baby/0-6-months/perkiraan-biaya-popok-bayi-baru-lahir-hingga-usia-satu-tahun-00-szlrt-bf2d0s ; https://mojok.co/awam/tips-hemat-keluarga-baru-setelah-punya-bayi/ | [MEDIA] |
| Popok kain | ±Rp816 rb/tahun | 2025 | Popmama (idem) | [MEDIA] |
| Gaji ART Jabodetabek | rata-rata ±Rp2,5 jt/bln (APPSI); non-Jabodetabek disebut lebih tinggi bila lewat penyalur | 2023 | https://www.cnbcindonesia.com/news/20230427111539-4-432670/gaji-art-di-jakarta-murah-meriah-kalah-sama-provinsi-ini | [MEDIA] (lama) |
| Gaji ART Jakarta (komentar pengguna Numbeo) | ±Rp3,5 jt | tanpa tanggal | Numbeo Jakarta | [MEDIA] (anekdot) |
| Babysitter (lowongan) | Rp2,5–3,5 jt/bln; penyalur Rp2,5–5 jt | 2025–2026 | https://glints.com/id/opportunities/jobs/pengasuh-anak-balita-babysitter/d195e8da-f906-4fa4-a075-104966b747db | [MEDIA] |
| Infal Lebaran | ART ±Rp250 rb/hari; babysitter ±Rp300 rb/hari | 2024 | https://www.haibunda.com/moms-life/20240325123556-76-332528/simak-bun-ini-tips-memilih-art-infal-dan-berapa-nominal-gaji-yang-layak | [MEDIA] |
| Nanny/perawat newborn Jabodetabek | Rp250–700 rb/hari; Rp1,3–2,5 jt/minggu; Rp4–16 jt/30 hari | Jan 2026 | https://www.cnbcindonesia.com/lifestyle/20260127100516-33-705579/mahalnya-punya-bayi-di-jakarta-jasa-nanny-newborn-rp16-juta-sebulan | [MEDIA] |
| Preschool swasta full-day per anak | Jakarta Rp4,6 jt; Surabaya Rp5 jt; Bandung Rp1,65 jt | Des 2026 | Numbeo | [MEDIA] |
| Gaji ART/babysitter di daerah (angka) | — | — | — | [TIDAK KETEMU] |

---

## 7. Hiburan, sosial, tahunan

| Item | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| Tiket bioskop / Netflix premium / gym bulanan (Jakarta) | Rp58,5 rb / Rp186 rb / Rp306 rb | Des 2026 | Numbeo | [MEDIA] |
| Mahasiswa Yogyakarta: nongkrong kafe / rekreasi & hiburan | Rp153.241 / Rp149.019 per bulan | 2024 (SBHM UPN–BI) | https://www.detik.com/edu/perguruan-tinggi/d-7490208/survei-terbaru-mahasiswa-jogja-doyan-nongkrong-di-kafe-segini-per-bulannya | [MEDIA] |
| Pengeluaran gaya hidup kelas menengah | 46% responden Rp500 rb–1,5 jt/bln | 2025 | https://data.goodstats.id/statistic/berapa-besar-pengeluaran-gaya-hidup-publik-indonesia-XRWYd | [MEDIA] |
| Amplop kondangan | umum ±Rp50 rb ke atas (jajak kecil); untuk atasan bisa Rp1,5 jt; contoh anggaran ±Rp1 jt/acara bila 6 undangan | 2025 | https://www.hipwee.com/wedding/ragam-besaran-uang-buat-ngamplop-saat-kondangan-kalau-kamu-biasa-nyumbang-berapa/ ; https://mojok.co/liputan/catatan/dilema-isi-amplop-nikahan-fresh-graduate-di-jakarta/ ; https://momsmoney.kontan.co.id/news/berapa-uang-kado-pernikahan-yang-pantas-ini-standar-yang-paling-pas | [MEDIA] |
| Frekuensi kondangan per tahun | — | — | — | [TIDAK KETEMU] |
| Nisab zakat penghasilan | Rp7.640.144/bln (Rp91,68 jt/thn); tarif 2,5% penghasilan bruto | 2026 (Kep. Ketua BAZNAS 15/2026) | https://baznas.go.id/assets/images/pustaka/pdf/Kajian_Nisab_Zakat_Pendapatan_dan_Jasa_2026.pdf ; https://www.metrotvnews.com/read/N4ECo24o-baznas-tetapkan-wajib-zakat-masyarakat-berpenghasilan-rp7640144-per-bulan | [RESMI] |
| Zakat fitrah DKI | ±Rp55.000/jiwa (satu sumber, belum terverifikasi SK) | 2026 | https://pojoksatu.id/tipstren/panduan-lengkap-cara-menghitung-zakat-fitrah-2026-sesuai-nisab-resmi-lengkap-niat-dan-doa-zakat | [MEDIA] |
| Sedekah/infak rata-rata | — | — | — | [TIDAK KETEMU] |
| Dana khusus mudik | 79,6% responden menyisihkan, rata-rata Rp3,4 jt (KedaiKOPI) | Feb–Mar 2026 | https://rmol.id/nusantara/read/2026/03/12/700412/mayoritas-warga-tetap-mudik-meski-ekonomi-jadi-hambatan | [MEDIA] |
| Belanja Lebaran per keluarga (asumsi Kadin) | Rp4,125 jt (2026); Rp3,75 jt (2025) | 2025–2026 | https://ekonomi.bisnis.com/read/20260319/9/1961362/kadin-prediksi-perputaran-uang-lebaran-2026-tembus-rp148-triliun | [MEDIA] |
| Biaya perjalanan mudik per orang (transport+makan+inap, tanpa belanja di kampung) | 87,6% pemudik < Rp1 jt (Cyrus Network) | Apr 2026 | https://investortrust.id/national/100058/survei-cyrus-network-87-6-pemudik-habiskan-kurang-dari-rp-1-juta-untuk-mudik-lebaran | [MEDIA] |
| THR/parsel = pos Lebaran terbesar, lalu ongkos perjalanan, lalu baju baru | (urutan, tanpa nominal) | Feb 2026 | https://data.goodstats.id/statistic/thr-dan-mudik-jadi-pengeluaran-terbesar-untuk-idulfitri-2026-iRxNN | [MEDIA] |
| Nominal THR untuk saudara | — | — | — | [TIDAK KETEMU] |
| Pengeluaran wisatawan nusantara per perjalanan | Rp2,44 jt (2025); Rp2,31 jt (2024); porsi: akomodasi 21,4%, makan 19,7%, transport 18,3% | 2025 | https://databoks.katadata.co.id/layanan-konsumen-kesehatan/statistik/6a02a5f97efa6/pengeluaran-wisatawan-domestik-ri-didominasi-kebutuhan-dasar-pada-2025 (BPS, Statistik Wisatawan Nusantara 2025) | [RESMI] via media |
| Bangkok 4H3M (tiket Rp2,2 jt, inap Rp1,2 jt, makan Rp1 jt, transport Rp200 rb) | ±Rp5 jt/orang | 2025 | https://momsmoney.kontan.co.id/news/budget-5-jutaan-bisa-liburan-ke-luar-negeri-ini-rekomendasinya-dari-klook | [MEDIA] |
| Thailand 3H2M per gaya | backpacker Rp3–4,5 jt; budget Rp4,5–6 jt; menengah Rp6–8 jt; mewah > Rp10 jt | Apr 2025 | https://www.inews.id/travel/destinasi/biaya-liburan-ke-thailand-3-hari-2-malam-ini-estimasinya-dijamin-hemat/all | [MEDIA] |
| Singapura 3H2M | ±Rp5 jt (tiket promo ±Rp1 jt PP) | 2025 | https://momsmoney.kontan.co.id/news/budget-5-jutaan-bisa-liburan-ke-luar-negeri-ini-rekomendasinya-dari-klook | [MEDIA] |
| Jepang 1 minggu | Rp18–20 jt/orang (termasuk pesawat) | Mar 2025 | https://www.kitalulus.com/gaya-hidup/biaya-liburan-ke-jepang | [MEDIA] |
| Jepang 5H4M dari Jakarta | Rp9,6–18,2 jt/orang (tiket PP Rp5–9 jt) | Okt 2026 | https://www.bca.co.id/id/informasi/lifestyle/2026/10/05/16/04/hendak-berlibur-ke-jepang-ini-kisaran-budget-yang-perlu-dipersiapkan | [MEDIA] |
| Harga rata-rata smartphone Indonesia (ASP, IDC) | USD 195 (2024); pasar 2026 diprediksi turun dua digit dengan ASP naik | 2024–2026 | https://teknologi.bisnis.com/read/20260423/280/1968846/idc-prediksi-pasar-smartphone-indonesia-alami-penurunan-tahun-ini | [MEDIA] |
| Siklus ganti smartphone | global ±2,4 tahun; IDC: > 3 tahun | 2025–2026 | https://selular.id/2025/08/idc-pengiriman-iphone-dongkrak-pertumbuhan-pasar-smartphone-2025/ | [MEDIA] (angka Indonesia [TIDAK KETEMU]) |
| Harga laptop mainstream | ±USD 900 (≈Rp15 jt, Q1 2025, TrendForce); harga ritel naik 15–50% sejak akhir 2025 karena krisis memori | 2025–2026 | https://inet.detik.com/consumer/d-8396950/peningkatan-harga-laptop-imbas-krisis-ram-diprediksi-tembus-40 ; https://inet.detik.com/consumer/d-8656704/harga-laptop-melonjak-penjualan-turun-tapi-cuan-melesat | [MEDIA] |
| Siklus ganti laptop | — | — | — | [TIDAK KETEMU] |

---

## 8. Biaya kepemilikan rumah

| Item | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| Tarif PBB-P2 Jakarta | 0,5% (lahan produksi pangan 0,25%); NJOPTKP Rp60 jt per WP (Perda DKI 1/2024) | 2025 | https://news.ddtc.co.id/berita/daerah/1809759/simak-detail-peraturan-pengurangan-dan-pemutihan-pbb-p2-di-jakarta | [RESMI] via media |
| Pembebasan PBB Jakarta | 100% untuk rumah tapak NJOP ≤ Rp2 M atau rusun NJOP ≤ Rp650 jt (WP orang pribadi, rumah pertama); rumah kedua diskon 50%; rumah ketiga dst. penuh (Kepgub 281/2025) | 2025 | https://www.hukumonline.com/berita/a/warga-jakarta-bebas-bayar-pbb-p2--ini-syaratnya-lt686cc0eac7bf5?page=all ; https://megapolitan.kompas.com/read/2025/03/27/07014631/pramono-gratiskan-pbb-rumah-di-bawah-rp-2-miliar-tapi | [RESMI] via media |
| PBB Jakarta 2026 | — | 2026 | (status perpanjangan Kepgub tidak ditemukan) | [TIDAK KETEMU] |
| Pajak properti umum | 0,5% dari nilai taksiran | 2026 | https://www.globalpropertyguide.com/asia/indonesia | [MEDIA] |
| PBB daerah lain (tarif & NJOPTKP per kab/kota) | — | — | — | [TIDAK KETEMU] |
| Dana perawatan rumah | 1–2% nilai rumah/tahun (perencana keuangan); sumber lain 1–3% | 2025–2026 | https://infobanknews.com/punya-rumah-sendiri-segini-dana-perawatan-yang-wajib-disiapkan-tiap-tahun ; https://www.bloombergtechnoz.com/detail-news/101714/jangan-kaget-ada-7-biaya-tersembunyi-usai-beli-rumah/2 | [MEDIA] |
| IPL apartemen | umumnya Rp7–20 rb/m²/bln (OCBC); sumber lain Rp10–50 rb/m² | Jul 2025 | https://www.ocbc.id/id/article/2025/07/18/segini-biaya-ipl-yang-wajib-kamu-bayar-jika-tinggal-di-apartemen | [MEDIA] |
| Sinking fund apartemen | ±10–15% dari IPL, atau flat Rp100–200 rb/bln | tanpa tanggal | https://www.pinhome.id/blog/sinking-fund-apartemen/ | [MEDIA] |
| Renovasi ringan / sedang / berat-bangun baru (borongan, termasuk material standar) | Rp1,5–2,5 jt/m² / Rp2,5–3,5 jt/m² / Rp3,5–5 jt/m² | Sep 2025 | https://www.brighton.co.id/about/articles-all/menghitung-biaya-renovasi-rumah | [MEDIA] |
| Renovasi 1 → 2 lantai (borongan penuh) | Rp2,5–4 jt/m² | Apr 2026 | https://mamikos.com/info/cara-menghitung-biaya-renovasi-rumah-1-lantai-menjadi-2-lantai-gnr/ | [MEDIA] |
| Borongan jasa saja | Rp1–2 jt/m² | 2025 | https://pegadaian.co.id/artikel/keuangan/estimasi-biaya-renovasi-rumah | [MEDIA] |
| Pajak penghasilan sewa / PPh jual properti (individu) | sewa: PPh final 10% bruto (GPG menyebut 10% "VAT", 20% untuk non-residen); jual: 5% nilai pengalihan (GPG; tarif PP 34/2016 kini 2,5% — belum diverifikasi di sesi ini) | 2026 | https://www.globalpropertyguide.com/asia/indonesia | [MEDIA] (perlu verifikasi) |

---

## 9. Harga properti 2025–2026

### 9a. Apartemen

| Item | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| Harga penawaran rata-rata apartemen Jakarta | ±Rp36 jt/m² (Q3 2026); Rp35,9 jt/m² (Q3 2025); Rp35,77 jt/m² (Q1 2025) | 2025–2026 | https://realestateasia.com/indonesian/node/514609955 ; https://realestateasia.com/residential/news/why-jakarta-submarkets-recorded-varied-apartment-price-movements-in-q3 | [MEDIA] (Colliers) |
| Per wilayah Jakarta (Q3 2025) | CBD Rp53,44 jt; Jaksel Rp40,74 jt; Jakbar Rp28,36 jt; Jakut Rp27,12 jt; Jaktim Rp22,05 jt per m² | Q3 2025 | https://www.globalpropertyguide.com/asia/indonesia (mengutip Colliers) | [MEDIA] |
| Apartemen menengah-bawah Jakarta | ±Rp20 jt/m² (JLL; contoh 36 m² ≈ Rp720 jt) | akhir 2025 | https://megapolitan.kompas.com/read/2026/10/30/09242941/bukan-sekadar-gaya-hidup-ekonom-ungkap-tekanan-finansial-pekerja-jakarta | [MEDIA] |
| Segmen kelas | menengah-bawah ±Rp20 jt/m²; menengah-atas Rp30–40 jt/m²; mewah Rp40–60 jt/m² | 2025 | https://ekonomi.bisnis.com/read/20250814/47/1902366/pasar-apartemen-masih-loyo-semester-i2025-meski-ada-ppn-dtp | [MEDIA] |
| 2BR Bodetabek (listing) | Summarecon Bekasi 42 m² Rp390–435 jt; Treepark BSD Rp650 jt; Pamulang 46 m² Rp799 jt; Cibubur Rp899 jt–1 M; Cikarang 66 m² Rp900 jt | 2025–2026 | https://www.rumah123.com/jual/jawa-barat/2-kamar-tidur/apartemen/ ; https://www.rumah123.com/jual/tangerang-selatan/2-kamar-tidur/apartemen/ | [MEDIA] (harga iklan) |
| Harga beli apartemen per m² pusat / luar pusat (Numbeo) | Jakarta Rp51,7 jt / Rp27,1 jt; Surabaya Rp28,0 jt / Rp18,1 jt; Bandung Rp15,1 jt / Rp14,0 jt | Des 2026 | Numbeo | [MEDIA] |
| Harga apartemen Surabaya/Bandung (konsultan) | — | — | — | [TIDAK KETEMU] |
| Rusun subsidi Jawa (di luar penyangga Jakarta) | batas Rp11–12,5 jt/m² (Jateng & DIY Rp12 jt/m²); Jabodetabek tertinggi Jakpus, unit maks Rp652,5 jt | 2026 | https://industri.kontan.co.id/news/batas-harga-rusun-subsidi-2026-resmi-ditetapkan-cek-rinciannya ; https://katadata.co.id/amp/berita/industri/69f1c66fc2513/harga-rusun-subsidi-jakarta-dan-sekitarnya-resmi-diatur-tertinggi-rp-652-5-juta | [RESMI] via media |
| Pasokan apartemen baru Jakarta | ±2.200 unit (2025, −50% dari 2024); stok ±233 rb unit; Q1 2026 hanya 192 unit (±10% dari ±2.000 unit target 2026) | 2025–2026 | https://www.globalpropertyguide.com/asia/indonesia ; https://www.thejakartapost.com/business/2026/01/12/jakartas-apartment-supply-sees-steep-decline-in-2025 | [MEDIA] |
| Pembelian apartemen dengan KPR | 47% (per 7 Okt 2026) | 2026 | https://investortrust.id/business/118632/47-pembelian-apartemen-masih-andalkan-kpr | [MEDIA] |

### 9b. Rumah tapak — pusat vs pinggiran (Rumah123 Flash Report, median harga penawaran, Agustus 2026)

| Kota | Median (semua ukuran) | Perubahan yoy | Catatan per ukuran | Sumber | Label |
|---|---|---|---|---|---|
| Jakarta Selatan | Rp9,5 M | 0,0% | Jagakarsa 151–250 m²: Rp2,9 M; rumah ≤60 m² Jaksel median Rp1,1 M (+29,4% yoy, data Juli 2026) | https://www.rumah123.com/en/data-properti/flash-report-jakarta-selatan-august-2026/ ; https://www.industry.co.id/read/153485/harga-rumah-nasional-hanya-naik-11-pasar-properti-sekunder-makin-terbelah-pada-semester-i-2026 | [MEDIA] |
| Jakarta Timur | Rp2,7 M | +1,9% | Duren Sawit >250 m²: Rp5,5 M | https://www.rumah123.com/en/data-properti/flash-report-jakarta-timur-august-2026/ | [MEDIA] |
| Tangerang | Rp2,5 M | 0,0% | Gading Serpong 91–150 m²: Rp2,5 M | https://www.rumah123.com/en/data-properti/flash-report-tangerang-august-2026/ | [MEDIA] |
| Depok | Rp1,5 M | +25,0% | Cinere >250 m²: Rp5,9 M | https://www.rumah123.com/en/data-properti/flash-report-depok-august-2026/ | [MEDIA] |
| Bogor | Rp1,5 M | +5,8% | Sentul City >250 m²: Rp7,475 M | https://www.rumah123.com/en/data-properti/flash-report-bogor-august-2026/ | [MEDIA] |
| Bekasi | Rp1,3 M (dari Rp1,219 M) | +6,6% | Harapan Indah 91–150 m²: Rp1,35 M | https://www.rumah123.com/en/data-properti/flash-report-bekasi-august-2026/ | [MEDIA] |
| Bandung | Rp2,5 M | +0,4% | Bandung Kota >250 m²: Rp6,95 M | https://www.rumah123.com/en/data-properti/flash-report-bandung-august-2026/ | [MEDIA] |
| Semarang | Rp1,7 M | +6,2% | Tembalang 91–150 m²: Rp1,4 M | https://www.rumah123.com/en/data-properti/flash-report-semarang-august-2026/ | [MEDIA] |
| Yogyakarta | — | — | 61–90 m²: median Rp1,1 M (+28,4%) | https://www.industry.co.id/read/153485/harga-rumah-nasional-hanya-naik-11-pasar-properti-sekunder-makin-terbelah-pada-semester-i-2026 | [MEDIA] |
| Surabaya, pinggiran Bandung/Surabaya (Kab. Bandung, Sidoarjo, Gresik) | — | — | — | — | [TIDAK KETEMU] |

Catatan: median "semua ukuran" sangat dipengaruhi komposisi listing (Jaksel didominasi rumah besar), jadi tidak bisa langsung dipakai sebagai harga rumah yang sama.

| Item lain | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| Rumah ≤60 m² (baru/listing): Bekasi vs Tangerang | Rp565 jt vs Rp850 jt; 61–90 m²: Rp935 jt vs Rp1,4 M | 2025 | https://www.detik.com/properti/berita/d-8051084/harga-rumah-di-bekasi-lebih-murah-dari-tangerang-ini-lokasi-paling-dilirik | [MEDIA] |
| Rumah seken ≤60 m²: Bogor / Bekasi / Depok | Rp500 jt / Rp575 jt / Rp600 jt | Agu 2025 | https://www.detik.com/properti/berita/d-8262598/3-wilayah-di-jabodetabek-yang-paling-diincar-pembeli-rumah-bekas | [MEDIA] |
| Harga tanah per m² (Cushman & Wakefield) | Jakarta Rp15,97 jt; Tangerang Rp14,97 jt; Bekasi Rp10,88 jt; Bogor-Depok Rp8,80 jt | Q4 2024 | https://www.detik.com/properti/berita/d-7761094/tanah-di-jakarta-makin-mahal-nyaris-rp-16-juta-meter | [MEDIA] |
| Rumah subsidi FLPP (batas harga) | Jawa di luar Jabodetabek & Sumatra Rp166 jt; Jabodetabek Rp185 jt; tidak naik 2025; Kepmen PKP 1722/2026 disebut tidak menaikkan batas | 2025–2026 | https://ekonomi.bisnis.com/read/20250610/47/1883709/daftar-harga-rumah-subsidi-2025-lengkap-dengan-syarat-dan-tips-lolos-kpr ; https://blog.itera.ac.id/syarat-kpr-subsidi-dp-1-2026-dan-simulasi-cicilan-lengkap/ | [RESMI] via media |
| FLPP: bunga, tenor, batas penghasilan | bunga 5% fixed (tetap walau BI-Rate naik); tenor diperpanjang hingga 30 tahun (Mar 2026; satu sumber menyebut 40 tahun); batas gaji Jabodetabek Rp12 jt (lajang) / Rp14 jt (menikah) | 2025–2026 | https://www.metrotvnews.com/play/kqYCdwOx-menteri-pkp-pastikan-bunga-kpr-subsidi-tetap-5-meski-bi-rate-naik ; https://ekonomi.bisnis.com/read/20250425/47/1872020/pemerintah-tetapkan-batasan-gaji-rp14-juta-sudah-bisa-beli-rumah-subsidi | [RESMI] via media |
| Realisasi FLPP | 278.868 unit (2025, Rp34,64 T); kuota 2026 & 2027: 350 rb unit | 2025–2026 | https://ekonomi.bisnis.com/read/20261203/47/2026541/kuota-kpr-flpp-2027-direncanakan-tetap-350000-unit | [RESMI] via media |

### 9c. Rumah second vs baru

| Item | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| Diskon rumah second vs baru (nasional, %) | — | — | — | [TIDAK KETEMU] |
| Contoh kasus | seken 420 m² Rp2,2 M vs baru 90 m² Rp2,1 M di kawasan sama | 2025–2026 | https://industri.kontan.co.id/news/makin-sulit-beli-rumah-baru-saatnya-lirik-rumah-seken | [MEDIA] (anekdot) |
| Harga rumah sekunder vs inflasi | RPI nasional +0,9% yoy (Jul 2026) vs inflasi 2,9%; di bawah inflasi 16 bulan berturut-turut sejak Apr 2025 | 2026 | https://www.industry.co.id/read/154897/harga-rumah-sekunder-kalah-dari-inflasi-minat-pembeli-mulai-geser-ke-pusat-kota | [MEDIA] |
| Rumah lelang | 20–30% di bawah pasar (klaim tak terverifikasi) | — | (dokumen Google tanpa kredibilitas) | [TIDAK KETEMU] |

### 9d. Kenaikan harga, yield, kekosongan

| Item | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| IHPR (BI, pasar primer) | +0,58% yoy, indeks 111,02 (Q3 2026); +0,69% (Q2 2026); +0,62% (Q1 2026); 2025: +1,07% (Q1), +0,90% (Q2), +0,84% (Q3), +0,83% (Q4) | 2025–2026 | https://www.bi.go.id/id/publikasi/ruang-media/news-release/Pages/sp_2824426.aspx ; https://www.globalpropertyguide.com/asia/indonesia | [RESMI] |
| Penjualan rumah primer | −8,43% yoy (Q3 2026); −25,67% (Q1 2026) | 2026 | https://investortrust.id/business/121851/penjualan-rumah-primer-anjlok-8-43-semua-segmen-terkoreksi | [RESMI] via media |
| Harga riil rumah | turun ±3,18% riil (Q1 2026); indeks 2018=100 → 110,6 (nominal +10,6% dalam 8 tahun, riil ±−10%) | 2026 | https://www.globalpropertyguide.com/asia/indonesia | [MEDIA] |
| Kenaikan harga apartemen Jakarta | +0,3% (2025) vs +1,3% (2024); +0,8% yoy Q3 2025; proyeksi +1–2% s.d. 2027 | 2025–2026 | https://realestateasia.com/residential/news/apartment-prices-in-jakarta-increase-1-2-2027 | [MEDIA] (Colliers) |
| Yield sewa apartemen Jakarta (Colliers) | ±4% (stabil 3 tahun); CBD 4,3%; Jaktim 3,1% (2022) → 3,4% (2024) | 2024–2025 | https://www.globalpropertyguide.com/asia/indonesia | [MEDIA] |
| Yield kotor apartemen (GPG, basis harga iklan) | nasional 8,22% (Q3 2026); Jakarta rata-rata 10,57% (rentang 4,80–12,02%); Surabaya 8,96%; Tangerang 8,60%; Tangsel 7,59%; neto ±1,5–2 poin lebih rendah | 2025–2026 | https://www.globalpropertyguide.com/asia/indonesia/rental-yields | [MEDIA] |
| Yield 1BR (GPG, Jun 2025) | Jakarta 5,42%; Tangsel 6,74%; Surabaya 7,12%; Tangerang 4,80% | 2025 | https://www.globalpropertyguide.com/asia/indonesia/buying-guide | [MEDIA] |
| Yield rumah tapak | — | — | — | [TIDAK KETEMU] (diturunkan di Usulan) |
| Okupansi serviced apartment Jakarta | 55–65% (2025); 61% (Q3 2026) | 2025–2026 | https://realestateasia.com/indonesian/node/514608522 | [MEDIA] |
| Tingkat kekosongan apartemen strata / kontrakan rumah | — | — | — | [TIDAK KETEMU] |

---

## 10. Risiko properti

| Item | Nilai | Tahun | Sumber | Label |
|---|---|---|---|---|
| Kasus mangkrak terbaru | LRT City (Adhi Commuter Properti): ±2.400 konsumen terkatung, somasi refund, gugatan PKPU ketiga di H1 2026 | Jul 2026 | https://ekonomi.bisnis.com/read/20260727/47/1991381/lrt-city-mangkrak-konsumen-tuntut-refund-dan-layangkan-somasi ; https://afu.id/hukum-kriminal/apartemen-lrt-city-mangkrak-2400-konsumen-terjebak-ketidakpastian-serah-terima-unit | [MEDIA] |
| Kasus lama | 45 Antasari (PT Prospek Duta Sukses): PKPU, ±210 pembeli menolak perdamaian; tuntutan Rp164 M | 2022 | https://finance.detik.com/properti/d-5909390/sengkarut-proyek-apartemen-45-antasari | [MEDIA] |
| Keterlambatan proyek | beberapa proyek target Q4 2025 tertunda; Q1 2026 hanya ±10% unit target terselesaikan (Colliers: "timeline slipping") | 2025–2026 | https://www.globalpropertyguide.com/asia/indonesia | [MEDIA] |
| Perilaku pasar | konsumen makin selektif karena maraknya proyek mangkrak; unit ready-stock mengungguli inden | 2026 | https://ekonomi.bisnis.com/read/20260108/47/1942683/konsumen-makin-selektif-beli-apartemen-gegara-banyak-yang-mangkrak | [MEDIA] |
| Frekuensi nasional proyek mangkrak/PKPU properti, pengaduan YLKI | — | — | — | [TIDAK KETEMU] |
| RW rawan banjir Jakarta | 206 RW (BPBD DKI, mayoritas Jaktim & Jaksel) | Des 2026 | https://rmol.id/read/2026/12/13/731712/waspada-206-rw-di-jakarta-rawan-banjir-kiriman | [RESMI] via media |
| Luas tergenang satu kejadian | 119 RT; 2,63 km² dari 661,5 km² (≈0,4% luas Jakarta) | 20 Feb 2026 | https://rri.co.id/jakarta/regional/2198183/banjir-meluas-119-rt-di-jakarta-terendam | [RESMI] via media |
| Rumah terendam banjir Jabodetabek | 2022: ±45 rb rumah, 223 rb orang (BNPB); 2021: Bekasi = 77% rumah terendam se-Jabodetabek | 2021–2022 | https://news.detik.com/berita/d-7807285/data-dan-fakta-banjir-jabodetabek ; https://perpustakaan.dpr.go.id/epaper/index/popup/id/20024 | [RESMI] via media (lama) |
| Kerugian banjir Jabodetabek Maret 2025 | ±Rp1,69 T dalam beberapa hari | 2025 | https://lestari.kompas.com/read/2025/03/28/090000486/hanya-beberapa-hari-banjir-jabodetabek-sebabkan-kerugian-rp-1-69-triliun | [MEDIA] |
| Biaya perbaikan per rumah | asumsi Bappenas: Rp20 jt/unit (rusak + perabot), Rp5 jt (rusak ringan) | ±2020 (tanpa tanggal jelas) | https://tirto.id/kerugian-akibat-banjir-jakarta-bisa-mencapai-144-220-miliar-cEtp | [RESMI] via media (lama, asumsi) |
| Persentase rumah Jabodetabek di zona rawan banjir | — | — | — | [TIDAK KETEMU] |
| BI-Rate | naik dari 4,75% ke 5,75% (Mei–Jun 2026), lalu 6% (Nov 2026) | 2026 | https://finansial.bisnis.com/read/20261126/90/2024736/bi-rate-naik-ke-6-cicilan-kpr-ikut-naik-hitung-untung-rugi-pindah-ke-bank-lain | [RESMI] via media |
| Bunga KPR rata-rata (survei BI) | 7,42% (Q4 2025 & Q1 2026, sebelum pengetatan) | 2026 | https://www.globalpropertyguide.com/asia/indonesia | [RESMI] via media |
| Bunga KPR floating | BCA 11%; bank lain hingga 13,5% | Nov 2026 | https://finansial.bisnis.com/read/20261125/90/2024398/bunga-kpr-floating-november-2026-bca-11-bank-lain-hingga-135 | [MEDIA] |
| Take over KPR: biaya | penalti bank lama 1–7% sisa pokok (umumnya 2–3%); provisi bank baru 1–3% (BCA/Mandiri ±1%); admin Rp0,5–1,5 jt; appraisal ±Rp1,5 jt (BCA); contoh sisa pokok Rp600 jt, penalti 2,5% → total ±Rp31,1 jt | 2025–2026 | https://www.ocbc.id/id/article/2025/11/28/cara-take-over-kpr-ke-bank-lain-proses-biaya-dan-keuntungannya ; https://www.rumah123.com/refinancing/pindah-kpr/ ; https://www.industry.co.id/read/160480/masa-bunga-fixed-kpr-habis-cicilan-melonjak-take-over-atau-bertahan | [MEDIA] |
| Promo take over | BCA diskon provisi 75% + bebas admin (s.d. 31 Des 2026); BRI mulai 3% fixed 1 tahun (berakhir Jul 2026) | 2026 | https://www.bca.co.id/id/individu/produk/pinjaman/kpr/kpr-takeover ; https://www.metrotvnews.com/read/N9nCyr78-bri-tawarkan-program-kpr-take-over-dengan-bunga-mulai-3-00-persen-dan-fasilitas-top-up | [MEDIA] |
| KPR syariah: margin | BSI KPR Sejahtera (subsidi) margin tetap 5% s.d. lunas; promo BSI expo mulai 2,75% (Jul 2026); margin Muamalat | 2026 | https://keuangan.kontan.co.id/news/bsi-tawarkan-kpr-special-margin-275-di-danantara-housing-expo-2026 | [MEDIA]; margin KPR syariah nonsubsidi reguler & Muamalat [TIDAK KETEMU] |
| Outstanding KPR syariah BSI | Rp69,98 T (Des 2025, +23,14% yoy) | 2025 | https://keuangan.kontan.co.id/news/kpr-syariah-tetap-melaju-kencang-di-tengah-tren-suku-bunga-rendah | [MEDIA] |

---

## Usulan parameter simulasi

Semua angka di bawah adalah **[ESTIMASI]** dalam rupiah per bulan, harga 2026, diturunkan dari tabel bagian 0–10. Dasar turunan ditulis singkat di kolom terakhir. Konvensi:
- **hemat** = kos KM luar / transport umum / masak sendiri; **nyaman** = kos AC atau kontrakan layak / motor + ojol sesekali; **mewah** = apartemen atau rumah menengah / mobil / sering makan di luar.
- Angka per **orang dewasa** kecuali disebut "per rumah tangga (RT)".
- Rasio kota_menengah/daerah terhadap Jakarta diturunkan dari Numbeo (makan murah Rp25–30 rb vs Rp50 rb; biaya tanpa sewa 0,86–0,92×) dan SBH 2022 (Cilacap Rp5,37 jt vs Jakarta Rp14,88 jt ≈ 0,36× per RT).

### A. Pos bulanan × tingkat kota × gaya hidup

| Pos | jakarta hemat | jakarta nyaman | jakarta mewah | kota_menengah hemat | kota_menengah nyaman | kota_menengah mewah | daerah hemat | daerah nyaman | daerah mewah | Dasar |
|---|---|---|---|---|---|---|---|---|---|---|
| Hunian lajang (sewa) | 900.000 (kos KM luar) | 1.800.000 (kos AC KM dalam) | 4.500.000 (studio) | 650.000 | 1.300.000 | 3.000.000 | 450.000 | 1.000.000 | 2.000.000 | Bag. 1a–1b: kos Jakarta Rp0,8–1 jt / Rp1,6–2 jt; Bandung Rp0,55–1 jt / Rp1,5–1,9 jt; Solo/Purwokerto; Numbeo 1BR luar pusat Jkt Rp3,8 jt, pusat Rp6,4 jt; daerah studio hampir tak ada → diganti rumah kecil berperabot |
| Hunian keluarga (sewa, per RT) | 2.000.000 (kontrakan 2KT pinggiran) | 3.500.000 (rumah 2KT layak / 2BR pinggiran) | 8.000.000 (rumah menengah 3KT) | 1.200.000 | 2.000.000 | 4.000.000 | 800.000 | 1.200.000 | 2.500.000 | Bekasi 2KT Rp1,8–2,25 jt; Bekasi pusat Rp3,75–5,8 jt; Numbeo 3BR luar pusat Jkt Rp8,7 jt, Bandung Rp4,9 jt; Yogya 2KT Rp0,9–1,3 jt, perumahan Rp2,5 jt, desa Rp0,7–1,3 jt |
| Makan dewasa | 1.400.000 | 2.500.000 | 5.000.000 | 1.100.000 | 1.900.000 | 3.500.000 | 850.000 | 1.400.000 | 2.500.000 | Bag. 2: warteg/masak Rp1,2–1,5 jt; mewah ≈ 2× nyaman (resto menengah Rp315 rb/2 orang); kota_menengah ≈ 0,75×, daerah ≈ 0,55× |
| Makan anak (pengali × makan dewasa) | 0,3 (0–1 thn, di luar susu) / 0,5 (2–12 thn) / 0,8 (13–17 thn) | sama | sama | sama | sama | sama | sama | sama | sama | Skala OECD (anak 0,3 untuk seluruh konsumsi); dinaikkan untuk makanan anak usia sekolah. Rasio khusus Indonesia [TIDAK KETEMU] |
| Transport per dewasa | 400.000 (KRL/TJ + ojol sesekali) | 750.000 (motor + ojol) | 3.500.000 (mobil, tanpa cicilan) | 300.000 | 500.000 | 2.300.000 | 250.000 (motor) | 400.000 | 1.700.000 | Kartu bulanan Rp210–300 rb; TJ Rp3,5 rb, KRL Rp3 rb; motor ±650 km/bln × Pertalite Rp10 rb ÷ 45 km/L ≈ Rp145 rb + servis/pajak ±Rp50–100 rb; mobil Rp1,725 jt (Autofun 2025) dikoreksi Pertamax naik ke Rp15.950 + parkir Jakarta Rp400–650 rb |
| Ojol harian (opsi pengganti transport) | 1.300.000 | 1.300.000 | 1.300.000 | 1.000.000 | 1.000.000 | 1.000.000 | 600.000 | 600.000 | 600.000 | 22 hari × 2 trip × ±8 km × Rp2.700/km + biaya aplikasi; zona I lebih murah |
| Listrik (per RT; lajang kos: 0 bila termasuk, atau 200.000 kos AC) | 200.000 (900–1.300 VA, ±130 kWh) | 450.000 (2.200 VA, ±300 kWh) | 1.200.000 (3.500 VA+, ±700 kWh) | 170.000 | 380.000 | 1.000.000 | 120.000 | 300.000 | 800.000 | Tarif sama nasional (Rp605 subsidi, Rp1.352–1.699,53 nonsubsidi); beda kota dari pemakaian AC |
| Air (per RT) | 70.000 | 140.000 | 300.000 | 50.000 | 100.000 | 200.000 | 30.000 | 60.000 | 120.000 | PAM Jaya sederhana II 15 m³ ≈ Rp77,5 rb; menengah I 20 m³ ≈ Rp144 rb; apartemen Rp21,5 rb/m³; PDAM daerah [TIDAK KETEMU] |
| Gas (per RT) | 80.000 (LPG 3 kg ×4) | 220.000 (12 kg ×1) | 300.000 | 75.000 | 220.000 | 280.000 | 70.000 | 150.000 | 250.000 | HET 3 kg DKI Rp16 rb (eceran lebih tinggi); Bright Gas 12 kg Rp218 rb (Jawa) |
| Internet rumah (per RT) | 0 (kuota HP) | 250.000 | 400.000 | 0 | 230.000 | 350.000 | 0 | 200.000 | 300.000 | Paket 50–100 Mbps Rp175–345 rb; APJII mayoritas Rp300 rb |
| Pulsa/data per orang | 60.000 | 110.000 | 250.000 | 60.000 | 100.000 | 200.000 | 50.000 | 80.000 | 150.000 | APJII 2026: 55% Rp50–100 rb; Numbeo 10GB+ Rp91–111 rb |
| BPJS Kesehatan per orang (mandiri) | 35.000 (K3) | 100.000 (K2) | 150.000 (K1) | sama | sama | sama | sama | sama | sama | Tarif nasional, belum naik s.d. Des 2026 |
| Asuransi kesehatan swasta per orang | 0 | 0 | 450.000 (25–30 thn) / 750.000 (31–40 thn) | 0 | 0 | sama | 0 | 0 | sama | industry.co.id 2026: Rp200–500 rb (20–30), Rp400 rb–1 jt (31–40); premi naik ±10–15%/thn |
| Kebutuhan pribadi & RT (sabun, toiletries, potong rambut, kebersihan) per orang | 200.000 | 400.000 | 1.000.000 | 160.000 | 320.000 | 800.000 | 120.000 | 250.000 | 600.000 | Angka Susenas [TIDAK KETEMU]; diskalakan dari harga potong rambut Numbeo (Rp45–215 rb) |
| Pakaian per orang (rata-rata bulanan) | 100.000 | 250.000 | 800.000 | 80.000 | 200.000 | 600.000 | 60.000 | 150.000 | 400.000 | Numbeo Jakarta: jeans Rp1,05 jt, dress Rp502 rb, sepatu Rp1,59 jt; hemat ±Rp1,2 jt/thn |
| Bayi 0–2 thn: susu formula | 300.000 (ASI + tambahan) | 900.000 | 2.000.000 | sama | sama | sama | 250.000 | 700.000 | 1.500.000 | Rp100–260 rb/400 g; ±4 kg/bln jika formula penuh |
| Bayi 0–2 thn: popok | 300.000 | 450.000 | 700.000 | 300.000 | 400.000 | 600.000 | 250.000 | 350.000 | 500.000 | Rp1.700/lembar; ±Rp290–600 rb/bln |
| ART (per RT, bila dipakai) | 2.800.000 | 3.200.000 | 4.000.000 | 2.000.000 | 2.500.000 | 3.200.000 | 1.300.000 | 1.700.000 | 2.200.000 | Jabodetabek rata-rata Rp2,5 jt (2023) + inflasi upah; ART/babysitter daerah [TIDAK KETEMU] |
| Babysitter (per anak) | 3.000.000 | 3.800.000 | 5.000.000 | 2.500.000 | 3.000.000 | 4.000.000 | 1.700.000 | 2.200.000 | 3.000.000 | Lowongan Rp2,5–3,5 jt; penyalur Rp2,5–5 jt; nanny newborn Rp4–16 jt (3 bulan pertama, opsional) |
| Hiburan/nongkrong per orang | 200.000 | 700.000 | 2.500.000 | 150.000 | 500.000 | 1.800.000 | 100.000 | 300.000 | 1.000.000 | Mahasiswa Yogya kafe + hiburan ±Rp300 rb; 46% kelas menengah Rp0,5–1,5 jt; bioskop Rp58,5 rb, gym Rp306 rb |
| Kondangan (rata-rata bulanan) | 85.000 (Rp100 rb × 10/thn) | 250.000 (Rp250 rb × 12/thn) | 940.000 (Rp750 rb × 15/thn) | 70.000 | 200.000 | 750.000 | 60.000 | 170.000 | 600.000 | Amplop Rp50 rb–Rp1,5 jt; frekuensi [TIDAK KETEMU], diasumsikan 10–15 undangan/thn |
| Zakat penghasilan | 2,5% gaji bruto jika ≥ Rp7.640.144/bln | sama | sama | sama | sama | sama | sama | sama | sama | BAZNAS 2026 [RESMI] |
| Sedekah/infak (% penghasilan) | 1% | 2% | 2,5% | sama | sama | sama | sama | sama | sama | [TIDAK KETEMU], asumsi |

### B. Pos tahunan (rupiah per kejadian/tahun; bagi 12 untuk bulanan)

| Pos | hemat | nyaman | mewah | Pengali kota (jakarta / kota_menengah / daerah) | Dasar |
|---|---|---|---|---|---|
| Mudik & Lebaran per keluarga perantau (tiket, oleh-oleh, THR saudara, baju) | 3.500.000 | 7.000.000 | 15.000.000 | 1,0 / 0,85 / 0,5 (penduduk asli daerah sering tidak mudik jauh) | Dana mudik rata-rata Rp3,4 jt (KedaiKOPI 2026); belanja Lebaran Rp4,125 jt/keluarga (Kadin 2026); transport < Rp1 jt/orang (87,6%) |
| Zakat fitrah per jiwa | 50.000 | 55.000 | 55.000 | 1,0 / 0,9 / 0,85 | DKI ±Rp55 rb (belum terverifikasi) |
| Liburan domestik per orang per trip | 1.500.000 | 2.500.000 | 6.000.000 | 1,0 / 1,0 / 0,9 | BPS: Rp2,44 jt per perjalanan (2025) |
| Frekuensi liburan domestik per tahun | 0–1 | 1 | 2 | — | asumsi |
| Liburan LN Asia Tenggara per orang per trip | 4.500.000 | 7.000.000 | 15.000.000 | +Rp0,5–1 jt tiket dari luar Jakarta | Bangkok 4H3M ±Rp5 jt; Thailand 3H2M Rp3–>10 jt |
| Liburan Jepang per orang per trip | 15.000.000 | 20.000.000 | 35.000.000 | sama | Rp18–20 jt/minggu (2025); 5H4M Rp9,6–18,2 jt (2026) |
| Frekuensi LN per tahun | 0 | 0,5 | 1–2 | — | asumsi |
| Ganti HP (harga / siklus) | 2.500.000 / 3,5 thn | 5.000.000 / 3 thn | 18.000.000 / 2 thn | sama | ASP USD 195 (2024) + kenaikan 2026; siklus 2,4–3+ thn |
| Ganti laptop (harga / siklus) | 7.000.000 / 5 thn | 13.000.000 / 4 thn | 28.000.000 / 3 thn | sama | mainstream ±Rp15 jt (2025), harga naik 15–50% di 2026; siklus [TIDAK KETEMU] |
| Pajak motor (PKB) | 250.000 | 300.000 | — | sama | [TIDAK KETEMU] angka resmi; asumsi motor 110–125 cc |

### C. Harga properti (2026, rupiah per unit; pinggiran = Bodetabek / kab. sekitar kota)

| Tipe | jakarta (pusat) | jakarta pinggiran (Bodetabek) | kota_menengah pusat | kota_menengah pinggiran | daerah | Dasar |
|---|---|---|---|---|---|---|
| Rumah subsidi FLPP (LB ±21–36 m²) | — (tak tersedia) | 185.000.000 | — | 166.000.000 | 166.000.000 | Batas harga 2025, tidak naik 2026 [RESMI]; bunga 5% fixed, DP 1%, tenor ≤30 thn |
| Rumah tapak kecil (LB ≤60 m²) | 1.100.000.000 | 600.000.000 | 550.000.000 | 350.000.000 | 250.000.000 | Jaksel ≤60 m² Rp1,1 M; Bekasi Rp565 jt, Tangerang Rp850 jt, seken Bodetabek Rp500–600 jt; kota_menengah & daerah turunan dari selisih tanah (pusat:pinggiran ≈1,5–1,8×) |
| Rumah tapak menengah (LB 91–150 m²) | 3.000.000.000 | 1.400.000.000 | 1.800.000.000 | 1.100.000.000 | 800.000.000 | Jagakarsa 151–250 m² Rp2,9 M; Harapan Indah 91–150 m² Rp1,35 M; Gading Serpong Rp2,5 M; Tembalang Rp1,4 M |
| Apartemen studio (±24 m²) | 600.000.000 (±Rp25 jt/m²) | 270.000.000 (±Rp11 jt/m²) | 380.000.000 (±Rp16 jt/m²) | 300.000.000 | — (pasar tipis) | Colliers Jkt Rp36 jt/m² rata-rata, Jaktim Rp22 jt; JLL menengah-bawah Rp20 jt; Bekasi 2BR 42 m² Rp390–435 jt (≈Rp9–10 jt/m²); Numbeo Bandung Rp14–15 jt/m², Surabaya Rp18–28 jt/m² |
| Apartemen 2BR (±45 m²) | 1.100.000.000 | 500.000.000 | 720.000.000 | 550.000.000 | — | idem; listing 2BR Bodetabek Rp390 jt–1 M |
| Rumah second (pengali × harga baru setara) | 0,85 | 0,85 | 0,85 | 0,85 | 0,85 | Diskon nasional [TIDAK KETEMU]; asumsi 15% + siapkan renovasi Rp1,5–2,5 jt/m² untuk 30–50% luas |
| Pengali pusat ÷ pinggiran | rumah 2,0; tanah 1,5–1,8; apartemen 2,2 | — | 1,6 | — | — | Jaktim Rp2,7 M ÷ Bekasi Rp1,3 M = 2,08; Jaksel ≤60 m² Rp1,1 M ÷ Bekasi Rp565 jt = 1,95; tanah Jkt Rp15,97 jt ÷ Bodebek Rp8,8–10,9 jt = 1,47–1,81; Bandung/Surabaya [TIDAK KETEMU] → 1,6 |

### D. Biaya kepemilikan, yield, dan peluang risiko per tahun

| Parameter | Nilai usulan | Dasar |
|---|---|---|
| PBB efektif rumah tapak Jakarta | 0% jika NJOP ≤ Rp2 M (rumah pertama); selain itu 0,5% × (NJOP − Rp60 jt); NJOP ≈ 60–80% harga pasar | Perda DKI 1/2024, Kepgub 281/2025; rasio NJOP/pasar asumsi |
| PBB efektif apartemen Jakarta | 0% jika NJOP ≤ Rp650 jt; selain itu 0,5% × NJOP | idem |
| PBB efektif kota_menengah / daerah | 0,1–0,2% × harga pasar/thn | tarif maks 0,5% (GPG); NJOPTKP & NJOP daerah [TIDAK KETEMU] |
| Perawatan rumah tapak | 1,0% nilai bangunan+rumah/thn (hemat 0,7%, mewah 1,5%) | perencana keuangan 1–2% (sumber lain hingga 3%) |
| Perawatan interior apartemen | 0,5% nilai unit/thn (struktur ditanggung IPL) | asumsi |
| IPL apartemen | Rp12.000/m²/bln (menengah); Rp8.000 (menengah-bawah); Rp25.000 (atas) + sinking fund 12% IPL | OCBC Rp7–20 rb/m²; Pinhome 10–15% |
| Renovasi | Rp2.000.000/m² ringan; Rp3.000.000/m² sedang; Rp4.500.000/m² berat/bangun ulang | Brighton Sep 2025, Mamikos Apr 2026 |
| Kenaikan harga nominal rumah tapak | +1,0%/thn (Bodetabek +2–3%, Jakarta inti +0,5%) | IHPR +0,58–0,9%; RPI +0,9%; Bekasi/Depok +2,3% (Jul 2026) |
| Kenaikan harga nominal apartemen | +0,5%/thn | Colliers +0,3% (2025), +0,8% yoy Q3 2025 |
| Inflasi umum pembanding | 2,9%/thn | inflasi nasional Jul 2026 (Rumah123) |
| Yield sewa kotor apartemen | 5,0% (pusat Jakarta 4,0%; pinggiran 6,0%) | Colliers ±4%; GPG 1BR Jkt 5,42%, Tangsel 6,74%; GPG agregat 8–10% dianggap terlalu tinggi (basis harga iklan) |
| Yield sewa kotor rumah tapak | 3,5% (pinggiran 4,5%) | Bekasi pusat Rp45–70 jt/thn ÷ median Rp1,3 M = 3,5–5,4% |
| Yield neto | kotor − 1,75 poin | GPG: neto 1,5–2 poin di bawah kotor |
| Kekosongan sewa | kontrakan rumah 1 bln/thn (8%); apartemen 2 bln/thn (17%); kos 10% | Serviced apt okupansi 55–65%; strata & kontrakan [TIDAK KETEMU] |
| Pajak sewa | 10% final dari sewa bruto | GPG (perlu verifikasi) |
| Peluang banjir: rumah di zona rawan (Jabodetabek) | 25%/thn | 206 RW rawan Jakarta; Bekasi 77% rumah terendam 2021 |
| Peluang banjir: rumah rata-rata Jabodetabek | 4%/thn; kota_menengah 2%; daerah 2% | ±45 rb rumah terendam 2022 dibanding jutaan rumah Jabodetabek; persentase resmi [TIDAK KETEMU] |
| Biaya per kejadian banjir | ringan Rp6 jt (peluang 70%); berat Rp25 jt (30%) | asumsi Bappenas Rp5 jt / Rp20 jt (±2020) + inflasi |
| Proyek inden: telat serah terima > 12 bln | 25% per proyek apartemen; 10% per proyek rumah tapak | Colliers: penyelesaian 2026 baru ±10% di Q1, banyak proyek Q4 2025 tertunda |
| Proyek inden: mangkrak/gagal serah (refund sebagian, PKPU) | 3%/proyek apartemen (≈1%/thn selama 3 thn inden); 1%/proyek rumah tapak | kasus LRT City (2.400 konsumen), 45 Antasari; frekuensi nasional [TIDAK KETEMU] |
| Pemulihan dana bila mangkrak | 40–60% setelah 3–5 tahun | asumsi; kasus PKPU berlarut |
| Bunga KPR konvensional | fixed promo 6,5–7,5% selama 2–3 thn, lalu floating 11–13% | survei BI 7,42% (Q1 2026); floating BCA 11%, bank lain 13,5% (Nov 2026) |
| KPR subsidi FLPP | 5% fixed, DP 1%, tenor 20–30 thn | [RESMI] |
| KPR syariah (margin tetap) | 8–10%/thn setara (nonsubsidi); 5% untuk skema subsidi | BSI subsidi 5%; promo 2,75%; margin reguler [TIDAK KETEMU] → asumsi di atas bunga fixed konvensional |
| Biaya take over KPR | 2,5% sisa pokok (penalti) + 1% plafon baru (provisi) + Rp3 jt (admin, appraisal) | OCBC, Rumah123, BCA, industry.co.id |
| Dana mendadak perbaikan rumah (selain perawatan) | 5%/thn peluang kejadian Rp5–10 jt | Akurat: dana darurat rumah Rp5–10 jt; peluang asumsi |
