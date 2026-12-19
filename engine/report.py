"""Laporan tahunan (markdown) yang dibaca agent + template jawaban."""
import json

from . import params as P
from . import economy as E
from . import finance as F
from . import market as M
from .careers import TRACK, PRACTICE
from .person import is_student, BUSINESS_FIELDS, STUDY_OPTIONS
from . import living as LV
from .sim import jt, job_label, job_monthly_gross, monthly_living_cost


def _study_options(p):
    opts = []
    c = p["certs"]
    if is_student(p):
        if p["status"] == "kuliah" and p["study"]["year"] == 1 and p["study"]["kind"] == "s1":
            opts.append("`pindah_jurusan:<jurusan>` — pindah jurusan (ulang dari tahun 1, biaya tambahan sendiri)")
        if p["major"] == "hukum" and p["status"] == "kuliah" and p["study"]["year"] >= p["study"]["total"]:
            opts.append("`advokat` — PKPA + Ujian Profesi Advokat (±Rp7,5 jt)")
        return opts
    opts.append("`s2` — S2 penuh waktu 2 thn (Rp60–150 jt, atau beasiswa LPDP bila IPK & Inggris tinggi); berhenti kerja")
    if p["major"] == "hukum":
        if "advokat" not in c:
            opts.append("`advokat` — PKPA + UPA (bisa sambil kerja; jadi advokat setelah 2 thn pengalaman hukum)")
        opts.append("`mkn` — Magister Kenotariatan 2 thn (±Rp100 jt) → jalur notaris (umur ≥27 + 2 thn setelah lulus)")
    if p["major"] == "akuntansi" and "cpa" not in c:
        opts.append("`cpa` — ujian sertifikasi CPA (sambil kerja, butuh ≥2 thn pengalaman; syarat partner KAP)")
    if p["major"] == "pendidikan" or "ppg" in c:
        if "ppg" not in c:
            opts.append("`ppg` — Pendidikan Profesi Guru 1 thn (gratis bila lolos seleksi) → tunjangan profesi; "
                        "guru PNS/PPPK/swasta ikut PPG Dalam Jabatan tanpa berhenti kerja")
        if not (p["job"] and p["job"]["track"] in ("gr_pppk", "gr_pns")):
            opts.append("`seleksi_pppk` — ikut seleksi PPPK guru (hasil di akhir tahun)")
    if "dokter" in c and "spesialis" not in c:
        opts.append("`ppds_universitas` — PPDS jalur universitas (bayar ±Rp46 jt/thn, 4–6 thn, tanpa gaji)")
        opts.append("`ppds_rs` — PPDS jalur RS (digaji Rp5–10 jt/bln, kursi lebih sedikit)")
    return opts


def _practice_options(p):
    out = []
    for k, v in PRACTICE.items():
        if v.get("majors") and p["major"] not in v["majors"]:
            continue
        if all(c in p["certs"] for c in v["req"]) and (k != "notaris" or "notaris" in p["certs"]):
            out.append(f"`{{\"jenis\": \"praktik\", \"tipe\": \"{k}\"}}` — {v['label']}")
    return out


def _gossip(st, pid):
    lines = []
    for qid, q in st["people"].items():
        if qid == pid:
            continue
        bits = [job_label(q)]
        if q["family"]["married"]:
            bits.append("sudah menikah")
        if q["family"]["children"]:
            bits.append(f"{len(q['family']['children'])} anak")
        if q["fin"]["rumah"]:
            bits.append("sudah punya rumah")
        lines.append(f"- {q['name']} ({P.MAJOR_LABEL[q['major']]}): " + ", ".join(bits))
    return "\n".join(lines)


def render(st, pid):
    p = st["people"][pid]
    eco = st["eco"]
    turn = st["turn"]
    year = P.START_YEAR + turn
    prices = eco["prices"]
    f = p["fin"]
    nw, v = F.net_worth(f, prices)
    real = nw / (eco["cpi"] / eco["cpi_start"])
    a = p["attr"]
    L = []
    L.append(f"# Laporan Tahunan — {p['name']} — Agustus {year} (umur {p['age']}) — giliran {turn + 1}/{P.N_TURNS}")
    L.append("")
    L.append("## Berita ekonomi")
    L.append(E.news_text(eco))
    L.append("")
    L.append("## Keadaanmu")
    L.append(f"- Status: **{job_label(p)}**")
    if p["job"]:
        L.append(f"- Gaji kotor: {jt(job_monthly_gross(p, prices))}/bln; sudah {p['job']['years_in_level']} thn di level ini, "
                 f"{p['job']['years_in_job']} thn di tempat ini")
    if p["business"]:
        b = p["business"]
        L.append(f"- Usaha: {b['bidang']} ({'penuh waktu' if b['full'] else 'sampingan'}), umur {b['age']} thn, "
                 f"nilai buku {jt(f['usaha_nilai'])}")
    L.append(f"- Jurusan: {P.MAJOR_LABEL[p['major']]}; IPK: {p['ipk'] if p['ipk'] else '-'}; "
             f"pengalaman kerja: {p['pengalaman']:.1f} thn; sertifikat: {', '.join(p['certs']) or '-'}")
    hs = p["housing"]
    sp = p["spend"]
    L.append(f"- Tinggal di: {P.CITIES.get(p['city'], p['city'])}, {P.HOUSING_LABEL[hs['hunian']]} (zona {hs['zona']}); "
             f"gaya hidup dasar: {p['lifestyle']}")
    L.append(f"- Pola pengeluaran: makan {sp['makan']}, transport {LV.effective_transport(p)}"
             f"{' (pilihan ' + sp['transport'] + ', tapi belum punya kendaraannya)' if LV.effective_transport(p) != sp['transport'] else ''}, "
             f"hiburan {sp['hiburan']}, liburan {sp['liburan']}, mudik {'ya' if sp['mudik'] else 'tidak'}, "
             f"ART {'ya' if sp['art'] else 'tidak'}, asuransi swasta {'ya' if sp['asuransi_swasta'] else 'tidak'}, "
             f"BPJS mandiri kelas {sp['bpjs_kelas']}, zakat/sedekah {sp['sedekah_persen']:.1f}% penghasilan")
    fam = p["family"]
    fs = "lajang"
    if fam["partner"]:
        pt = fam["partner"]
        fs = (f"{'menikah dengan' if fam['married'] else 'berpacaran dengan'} {pt['name']} "
              f"({'bekerja, ' + jt(pt['income']) + '/bln' if pt['employed'] else 'tidak bekerja'}"
              f"{'; LDR, bekerja di kota lain' if pt.get('away') else ''})")
    if fam["children"]:
        fs += f"; anak: {', '.join(str(turn - b) + ' thn' for b in fam['children'])} (sekolah {fam['school']})"
    L.append(f"- Keluarga: {fs}")
    if fam["parents_need"]:
        L.append(f"- Orang tua butuh bantuan rutin ±{jt(fam['parents_need']['amount'])}/bln "
                 f"(kamu sekarang mengirim {jt(fam['parents_support'])}/bln)")
    if fam["pending_parent_bill"] > 0:
        L.append(f"- **Perlu keputusan:** tagihan pengobatan orang tua {jt(fam['pending_parent_bill'])} → isi `bayar_biaya_ortu`")
    if fam["partner"] and not fam["married"]:
        L.append("- **Perlu keputusan:** mau menikah tahun ini? isi `menikah` dengan sederhana/menengah/mewah (atau null)")
    if fam["married"] and fam["partner"] and fam["partner"]["employed"]:
        L.append("- `pasangan_luar_kota` (sekarang `" + p["flags"].get("pasangan_luar_kota", "serumah") + "`): berlaku kalau "
                 "kamu pindah kerja ke kota lain atau pasanganmu dimutasi. `serumah` = pasangan melepas pekerjaannya; "
                 "`ldr` = pasangan tetap bekerja, biaya bolak-balik ±Rp1,5 jt/bln (harga 2026) + 15% gajinya, "
                 "stres naik, kebahagiaan turun, risiko cerai sedikit naik.")
    L.append(f"- Atribut (0–100): skill bidang {a['skill_inti']:.0f}, jaringan {a['jaringan']:.0f}, bahasa Inggris "
             f"{a['bahasa_inggris']:.0f}, portofolio {a['portofolio']:.0f}, kesehatan {a['kesehatan']:.0f}, "
             f"stres {a['stres']:.0f}, kebahagiaan {a['kebahagiaan']:.0f}")
    L.append("")
    L.append("## Keuangan")
    L.append(f"- **Kekayaan bersih: {jt(nw)}** (≈ {jt(real)} dalam rupiah 2027)")
    L.append(f"- Kas {jt(v['kas'])} · deposito/RD pasar uang {jt(v['deposito'])} · SBN {jt(v['sbn'])} · "
             f"RD pendapatan tetap {jt(v['rdpt'])} · saham {jt(v['saham'])} · emas {jt(v['emas'])} · "
             f"Bitcoin {jt(v['btc'])}")
    if f["rumah"]:
        for h in f["rumah"]:
            kpr = next((k for k in f["utang"]["kpr"] if k.get("house_id") == h["id"]), None)
            if h.get("ready_turn", 0) > turn:
                use = f"belum serah terima (inden, siap {P.START_YEAR + h['ready_turn']})"
            else:
                use = "dihuni" if h["dihuni"] else "disewakan"
            kp = ""
            if kpr:
                fl = kpr.get("floating_from")
                kp = (f"; sisa KPR {jt(kpr['balance'])}, cicilan {jt(kpr['monthly'])}/bln, bunga "
                      f"{kpr['rate'] * 100:.2f}% ".replace(".", ",")
                      + ("(tetap)" if fl is None or fl > turn else "(mengambang)") + f", sisa {round(kpr['years_left'])} thn")
            L.append(f"- Properti #{h['id']}: {P.PROPERTY_TYPES[h['tipe']]['label']} ({h.get('kondisi', 'baru')}, zona "
                     f"{h.get('zona', 'pinggiran')}) di {P.CITIES[h['kota']]}, dibeli {jt(h['harga_beli'])}, nilai sekarang "
                     f"{jt(F.house_value(h, prices))} — {use}{kp}")
    if f["kendaraan"]:
        L.append("- Kendaraan: " + ", ".join(f"{k['jenis']} ({jt(k['nilai'])})" for k in f["kendaraan"]))
    if f["usaha_nilai"]:
        L.append(f"- Nilai usaha: {jt(f['usaha_nilai'])}")
    L.append(f"- Saldo JHT (BPJS, terkunci): {jt(v['jht'])}")
    debt = F.total_debt(f)
    if debt > 0:
        u = f["utang"]
        L.append(f"- Utang total {jt(debt)}: KPR {jt(sum(k['balance'] for k in u['kpr']))}, kendaraan "
                 f"{jt(sum(k['balance'] for k in u['kendaraan']))}, KTA {jt(u['kta'])}, kartu kredit {jt(u['cc'])}, "
                 f"pinjol {jt(u['pinjol'])}; cicilan tetap {jt(F.monthly_installments(f))}/bln")
    if f["gagal_bayar_sampai"] >= turn:
        L.append(f"- ⚠ Riwayat gagal bayar: tidak bisa mengambil kredit sampai {P.START_YEAR + f['gagal_bayar_sampai']}.")
    if p.get("last_income_year") is not None:
        L.append(f"- Tahun lalu: uang masuk {jt(p['last_income_year'])}, pengeluaran rutin {jt(p['last_spend_year'])}")
    L.append(f"- Pengaturan sekarang: dana darurat {p['emergency_months']:.0f} bulan pengeluaran; alokasi sisa uang: " +
             ", ".join(f"{k} {x:.0f}%" for k, x in p["alloc"].items() if x > 0))
    L.append("")
    sd = p.get("last_spend_detail")
    if sd:
        L.append("### Rincian pengeluaran tahun lalu")
        L.append("| Pos | Setahun | Per bulan |")
        L.append("|---|---|---|")
        lab = dict(LV.LABEL, liburan="liburan", sekolah_anak="sekolah anak", cicilan="cicilan KPR/kendaraan/KTA",
                   bantuan_ortu="kiriman ke orang tua", zakat_sedekah="zakat & sedekah", mudik_lebaran="mudik Lebaran")
        for k, v in sorted(sd.items(), key=lambda kv: -kv[1]):
            if v >= 1000:
                L.append(f"| {lab.get(k, k)} | {jt(v)} | {jt(v / 12)} |")
        L.append("")
    L.append("### Perkiraan biaya hidup per bulan tahun ini (kota, hunian & keluarga sekarang; termasuk rata-rata mudik/liburan)")
    saved = (dict(p["spend"]), dict(p["housing"]))
    for ls in ("hemat", "nyaman", "mewah", "sangat_mewah"):
        pr = P.PRESETS[ls]
        p["spend"].update({k: pr[k] for k in ("makan", "transport", "hiburan", "liburan")})
        if saved[1]["hunian"] not in ("rumah_sendiri", "dengan_ortu"):
            p["housing"]["hunian"] = pr["keluarga"] if (p["family"]["married"] or p["family"]["children"]) else pr["lajang"]
        L.append(f"- preset `{ls}` ({P.HOUSING_LABEL[p['housing']['hunian']]}, makan {pr['makan']}, transport "
                 f"{LV.effective_transport(p)}, liburan {pr['liburan']}): {jt(monthly_living_cost(p, eco['cpi'], prices))}")
    p["spend"], p["housing"] = saved
    L.append(f"- **pilihanmu sekarang: {jt(monthly_living_cost(p, eco['cpi'], prices))}**")
    L.append("")
    if p.get("events") or p.get("apply_notes") or p.get("decision_errors"):
        L.append("## Yang terjadi tahun lalu")
        for e in p.get("events", []):
            L.append(f"- {e}")
        for e in p.get("apply_notes", []):
            L.append(f"- {e}")
        for e in p.get("decision_errors", []):
            L.append(f"- ⚠ Keputusanmu tidak bisa dijalankan: {e}")
        L.append("")
    L.append("## Kabar teman seangkatan (obrolan grup alumni)")
    L.append(_gossip(st, pid))
    L.append("")
    # lowongan
    vis = M.visible_openings(p, st["openings"]) if not is_student(p) and p["status"] != "internsip" else []
    L.append("## Lowongan yang bisa kamu lamar (maks. 5, urutkan sesuai prioritas)")
    if is_student(p):
        L.append("Kamu masih kuliah/studi. Fokus ke kuliah. Mahasiswa tahun ke-3+ bisa `magang: true`.")
    elif p["status"] == "internsip":
        L.append("Kamu sedang internsip dokter 1 tahun.")
    elif not vis:
        L.append("Tidak ada lowongan yang cocok tahun ini.")
    else:
        L.append("| ID | Jalur | Posisi | Kota | Gaji/bln | Kursi | Pelamar lain |")
        L.append("|---|---|---|---|---|---|---|")
        for o in vis:
            t = TRACK[o["track"]]
            L.append(f"| {o['id']} | {t.label} | {t.levels[o['level']].name} | {P.CITIES[o['city']]} | "
                     f"{jt(o['salary_lo'])}–{jt(o['salary_hi'])} | {o['slots']} | ±{o['npc']} |")
        L.append("")
        L.append("Kalau belum dapat kerja, `cari_kerja_otomatis: true` akan melamar lowongan baru di pertengahan tahun "
                 "(juga berlaku kalau kamu kena PHK di tengah tahun). Yang sudah menikah atau menghuni rumah sendiri hanya "
                 "dilamarkan ke lowongan di kota tempat tinggalnya; lowongan bisa di level lebih rendah.")
    L.append("")
    so = _study_options(p)
    if so:
        L.append("## Opsi `studi_lanjut`")
        L.extend(f"- {x}" for x in so)
        L.append("")
    if not is_student(p):
        L.append("## Opsi usaha (`mulai_usaha`)")
        L.append("- Usaha bermodal: `{\"jenis\": \"usaha\", \"bidang\": <bidang>, \"modal\": <rupiah>, \"penuh_waktu\": true/false}`; "
                 f"bidang: {', '.join(BUSINESS_FIELDS)}")
        po = _practice_options(p)
        if po:
            L.append("- Praktik/freelance penuh waktu (tanpa modal besar): " + "; ".join(po))
        L.append("")
        L.extend(_housing_section(p, eco, prices))
    L.append("Catatan `keuangan`: `jual` = jual aset sekarang, misalnya `{\"saham\": 25}` (≤100 berarti persen kepemilikan) "
             "atau `{\"emas\": 100000000}` (>100 berarti nominal rupiah). Deposito dan SBN juga bisa dicairkan, misalnya `{\"deposito\": 100}` (semua deposito) atau `{\"deposito\": 50000000, \"sbn\": 100}`; hasilnya masuk kas lalu ikut dibagi lewat `alokasi_sisa`. `jual_rumah`/`refinance_kpr` memakai nomor properti/KPR "
             "seperti di bagian Keuangan (Properti #1 → 1).")
    L.append("")
    L.append("## Format jawaban")
    L.append("Balas HANYA dengan satu blok JSON seperti ini (nilai sekarang sudah diisikan; ubah yang ingin kamu ubah):")
    L.append("```json")
    L.append(json.dumps(template(p), ensure_ascii=False, indent=2))
    L.append("```")
    return "\n".join(L)


def _housing_section(p, eco, prices):
    from .sim import Year
    L = []
    cpi = eco["cpi"]
    L.append("## Tempat tinggal & properti")
    city = p["city"] if p["city"] in ("jakarta", "kota_menengah", "daerah") else "kota_menengah"
    ti = LV.tier(city)
    L.append(f"Sewa per bulan di {P.CITIES[city]} (zona pinggiran; zona pusat ±{P.RENT_PUSAT_MULT:.1f}× tapi tanpa "
             f"macet/biaya komuter tambahan): " + ", ".join(
                 f"`{k}` {jt(v[ti] * 1e6 * cpi)}" for k, v in P.HOUSING_RENT.items() if k not in ("rumah_sendiri", "dengan_ortu"))
             + ". `dengan_ortu` hanya di kota asal (kota menengah), selama belum menikah.")
    L.append("")
    L.append("Harga properti sekarang (`beli`: jenis rumah/apartemen, tipe, kota, zona, kondisi):")
    L.append("| Tipe | " + " | ".join(f"{c} {z}" for c in ("jakarta", "kota_menengah", "daerah") for z in ("pinggiran", "pusat")) + " |")
    L.append("|---|" + "---|" * 6)
    for tipe in P.PROPERTY_TYPES:
        cells = []
        for c in ("jakarta", "kota_menengah", "daerah"):
            for z in ("pinggiran", "pusat"):
                cells.append("-" if tipe == "rumah_subsidi" and z == "pusat" else
                             jt(Year.property_price(None, tipe, c, z, "baru", prices)))
        L.append(f"| `{tipe}` | " + " | ".join(cells) + " |")
    L.append("")
    L.append('Contoh: `"beli": [{"jenis": "rumah", "tipe": "rumah_kecil", "kota": "jakarta", "zona": "pinggiran", '
             '"kondisi": "baru", "dp_persen": 20, "tenor": 20, "dihuni": true, "syariah": false}]` (KPR otomatis untuk sisa '
             'harga setelah DP; `dp_persen: 100` = tunai). Properti yang dibeli dengan `dihuni: true` di kota tempat tinggalmu '
             'langsung kamu tempati (`hunian` otomatis jadi `rumah_sendiri`).')
    L.append(f"- Kondisi: `baru` (siap huni), `inden` (−{P.INDEN['discount'] * 100:.0f}%, serah terima 1–2 thn, ada risiko "
             f"developer mangkrak), `second` (−{P.SECOND_DISCOUNT * 100:.0f}%, plus renovasi awal "
             f"{P.SECOND_RENOVATION * 100:.0f}%). Biaya beli {P.BUY_FEES * 100:.0f}% (BPHTB, notaris), biaya jual "
             f"{P.SELL_FEES * 100:.0f}%.")
    L.append(f"- Punya rumah: perawatan + PBB ±{P.OWN_COST_PCT['rumah'] * 100:.1f}%/thn nilai rumah; apartemen "
             f"±{P.OWN_COST_PCT['apartemen'] * 100:.1f}%/thn + IPL. Rumah tapak bisa kebanjiran (risiko lebih tinggi di "
             f"pinggiran). Properti yang tidak dihuni otomatis disewakan (rumah ±{P.RENT_YIELD_BY['rumah'] * 100:.1f}%/thn, "
             f"apartemen ±{P.RENT_YIELD_BY['apartemen'] * 100:.1f}%/thn neto, sudah dikurangi masa kosong ±"
             f"{P.RENT_VACANCY['rumah'] * 100:.0f}%/{P.RENT_VACANCY['apartemen'] * 100:.0f}%).")
    L.append(f"- KPR konvensional: bunga tetap {P.KPR['fixed_rate'] * 100:.0f}% selama {P.KPR['fixed_years']} thn, lalu "
             f"mengambang (BI-Rate + {P.KPR['float_spread'] * 100:.0f}%, sekarang ±"
             f"{(eco.get('bi_rate', 0.06) + P.KPR['float_spread']) * 100:.1f}%). KPR syariah (`\"syariah\": true`): margin "
             f"tetap {P.KPR_SYARIAH['margin'] * 100:.1f}% sepanjang tenor. FLPP (`rumah_subsidi`): 5% tetap, DP 1%, "
             f"hanya gaji ≤{jt(P.FLPP['max_income_single'] * cpi)} (lajang) / "
             f"≤{jt(P.FLPP['max_income_married'] * cpi)} (menikah) & belum punya rumah; wajib dihuni sendiri (tidak boleh disewakan selama KPR FLPP berjalan; kosong 12 bulan = subsidi dicabut, bunga jadi mengambang komersial). DP min 10%, cicilan semua "
             f"utang maks 35% penghasilan bersih rumah tangga.")
    L.append(f"- `refinance_kpr: [id]` = take over ke bunga tetap baru (BI-Rate + {P.REFINANCE['fixed_spread'] * 100:.1f}% "
             f"selama {P.REFINANCE['fixed_years']} thn, biaya {P.REFINANCE['fee'] * 100:.0f}% sisa pokok). "
             f"`renovasi: {{\"rumah_id\": id, \"biaya\": rupiah}}` menambah nilai ±{P.RENOVATION_VALUE_ADD * 100:.0f}% "
             f"biayanya.")
    L.append(f"- Kendaraan: motor {jt(P.BIG_COSTS['motor'] * cpi)}, mobil {jt(P.BIG_COSTS['mobil'] * cpi)} "
             f"(`{{\"jenis\": \"motor\", \"kredit\": true}}`); pajak+servis+asuransi ±"
             f"{jt(P.VEHICLE_FIXED['motor'] * 1e6 * cpi)}/{jt(P.VEHICLE_FIXED['mobil'] * 1e6 * cpi)} per bulan.")
    L.append("")
    L.append("Pilihan `pengeluaran`: makan minim/hemat/nyaman/mewah/sangat_mewah (minim merusak kesehatan), "
             "transport jalan_kaki/umum/ojol/motor/mobil (motor/mobil harus punya kendaraannya), hiburan "
             "hemat/nyaman/mewah/sangat_mewah, liburan tidak/domestik/asia_tenggara/jauh, mudik true/false, art true/false, "
             "asuransi_swasta true/false, zakat true/false (2,5% gaji bruto bila ≥ nisab), bpjs_kelas 1/2/3 (dibayar sendiri kalau tidak kerja kantoran), "
             "sedekah_persen 0–30. Mengganti `gaya_hidup` mengatur ulang semua pos ke preset-nya.")
    L.append("")
    import re
    return [re.sub(r"(\d)\.(\d+)%", r"\1,\2%", x).replace("±1.6×", "±1,6×") for x in L]


def template(p):
    return {
        "waktu": {**{k: round(v) for k, v in p["time"].items()}, "lembur": round(p["lembur"])},
        "karier": {"lamar": [], "resign": False, "studi_lanjut": None, "magang": False, "mulai_usaha": None,
                   "tutup_usaha": False, "cari_kerja_otomatis": p["auto_search"],
                   **({"internsip_lokasi": p["flags"]["internsip_lokasi"]} if p["major"] == "kedokteran" else {})},
        "tempat_tinggal": {"kota": p["city"] if p["city"] in ("jakarta", "kota_menengah", "daerah") else None,
                           "hunian": p["housing"]["hunian"], "zona": p["housing"]["zona"]},
        "gaya_hidup": p["lifestyle"],
        "pengeluaran": {k: (round(v, 1) if isinstance(v, float) else v) for k, v in p["spend"].items()},
        "keuangan": {"dana_darurat_bulan": round(p["emergency_months"]),
                     "alokasi_sisa": {k: round(v) for k, v in p["alloc"].items()},
                     "jual": {}, "beli": [], "pinjam": {"kta": 0}, "jual_rumah": [], "refinance_kpr": [],
                     "renovasi": None},
        "hidup": {"cari_pasangan": p["flags"].get("cari_pasangan", False), "menikah": None,
                  "coba_anak": p["flags"].get("coba_anak", False), "sekolah_anak": p["family"]["school"],
                  "bantu_ortu_per_bulan": round(p["family"]["parents_support"]), "bayar_biaya_ortu": False,
                  "pasangan_luar_kota": p["flags"].get("pasangan_luar_kota", "serumah")},
        "jurnal": "",
    }
