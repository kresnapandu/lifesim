"""Bot heuristik 'orang rata-rata yang hati-hati'. Dipakai untuk uji engine dan Monte Carlo pembanding
(bukan pengganti agent LLM)."""
from . import params as P
from . import finance as F
from . import market as M
from .careers import TRACK
from .persona import DEFAULT as DEFAULT_PERSONA
from .person import is_student
from .report import template
from .sim import job_monthly_gross, monthly_living_cost


def decide(st, pid):
    p = st["people"][pid]
    q = st.get("bot_persona", {}).get(pid) or DEFAULT_PERSONA
    eco = st["eco"]
    prices = eco["prices"]
    d = template(p)
    f = p["fin"]
    k, h, fin = d["karier"], d["hidup"], d["keuangan"]
    age = p["age"]
    certs = p["certs"]
    liquid = f["kas"] + f["deposito"] + f["units"]["rdpt"] * prices["rdpt"] + f["units"]["saham"] * prices["saham"] \
        + f["units"]["emas"] * prices["emas"]
    if is_student(p):
        d["waktu"] = {"kerja_utama": 55, "belajar_skill": 10, "bahasa_inggris": 10, "sampingan": 10, "jaringan": 10,
                      "istirahat_keluarga": 5, "lembur": 0}
        if p["status"] == "kuliah" and p["study"]["year"] >= 3:
            k["magang"] = True
        if p["major"] == "hukum" and p["status"] == "kuliah" and p["study"]["year"] >= p["study"]["total"]:
            k["studi_lanjut"] = "advokat"
        d["gaya_hidup"] = "hemat"
        fam = p["family"]       # selama kuliah/PPDS: jangan biarkan niat punya anak lama terus berlaku
        h["coba_anak"] = fam["married"] and len(fam["children"]) < q["target_anak"] and age >= q["umur_anak"]
        fin["alokasi_sisa"] = {"deposito": 60, "saham": 25, "emas": 15}
        fin["dana_darurat_bulan"] = 3
        return d
    d["waktu"] = {**q["waktu"], "lembur": q["lembur"]}
    if p["major"] in ("informatika", "dkv") and q is DEFAULT_PERSONA:
        d["waktu"].update({"sampingan": 10, "istirahat_keluarga": 5})
    # lamaran
    if p["status"] != "internsip":
        vis = M.visible_openings(p, st["openings"], limit=999)
        j = p["job"]
        fav = q.get("track_favorit")     # klon agent: utamakan jalur karier yang dulu dipilih agent
        if not j:
            home = [o for o in vis if p["major"] in TRACK[o["track"]].majors] or vis
            if fav and p.get("unemployed_years", 0) < 2:
                home = [o for o in vis if o["track"] in fav] or home
            if q["mobilitas"] == "lokal" and p.get("unemployed_years", 0) < 1:
                home = [o for o in home if o["city"] == p["city"]] or home
            by_sal = sorted(home, key=lambda o: -o["salary_hi"])[:2]
            rest = [o for o in home if o not in by_sal]
            easy = sorted(rest, key=lambda o: o["npc"] / o["slots"])[:3]
            k["lamar"] = [o["id"] for o in by_sal + easy]
        else:
            cur = job_monthly_gross(p, prices)
            better = [o for o in vis if o["salary_lo"] > cur * (1 + q["ambang_pindah_kerja"])
                      and (o["track"] in fav if fav else p["major"] in TRACK[o["track"]].majors)
                      and (q["mobilitas"] == "bebas" or o["city"] == p["city"])]
            better.sort(key=lambda o: -o["salary_lo"])
            k["lamar"] = [o["id"] for o in better[:q["jumlah_lamaran"]]]
    # sertifikasi / studi
    if p["major"] == "akuntansi" and "cpa" not in certs and p["pengalaman"] >= 2 and p["job"]:
        k["studi_lanjut"] = "cpa"
    if p["major"] == "hukum" and not p["flags"].get("upa") and p["job"]:
        k["studi_lanjut"] = "advokat"
    if p["major"] == "pendidikan":
        if "ppg" not in certs and (not p["job"] or p["job"]["track"] == "gr_honorer"):
            k["studi_lanjut"] = "ppg"
        elif not p["job"] or p["job"]["track"] in ("gr_honorer", "gr_swasta"):
            k["studi_lanjut"] = "seleksi_pppk"
    if q["kejar_spesialis"] and "dokter" in certs and "spesialis" not in certs and p["pengalaman"] >= 2 and age <= 33:
        k["studi_lanjut"] = "ppds_universitas" if liquid >= 150e6 * eco["cpi"] else "ppds_rs"
    # gaya hidup
    net = job_monthly_gross(p, prices) * 0.85 + p["flags"].get("last_self_income", 0)
    pt = p["family"]["partner"]
    if p["family"]["married"] and pt and pt["employed"]:
        net += pt["income"] * 0.9
    net -= F.monthly_installments(f)
    saved = (p["lifestyle"], p["family"]["married"], dict(p["spend"]), dict(p["housing"]))
    if p["family"]["partner"] and age >= 25:
        p["family"]["married"] = True           # antisipasi menikah
    d["gaya_hidup"] = "hemat"
    fam_size = p["family"]["married"] or p["family"]["children"]
    for ls in ("nyaman", "mewah", "sangat_mewah"):
        pr = P.PRESETS[ls]
        p["spend"].update({k: pr[k] for k in ("makan", "transport", "hiburan", "liburan")})
        if p["housing"]["hunian"] not in ("rumah_sendiri", "dengan_ortu"):
            p["housing"]["hunian"] = pr["keluarga"] if fam_size else pr["lajang"]
        if monthly_living_cost(p, eco["cpi"], prices) <= q["rasio_hidup"] * net:
            d["gaya_hidup"] = ls
    p["lifestyle"], p["family"]["married"], p["spend"], p["housing"] = saved
    # kalau tahun lalu tekor, hidup prihatin: makan minim, tanpa mudik/sedekah
    if p.get("last_spend_year") and p.get("last_income_year") is not None and \
            p["last_spend_year"] > 1.02 * p["last_income_year"] and d["gaya_hidup"] == "hemat":
        d["pengeluaran"] = {"makan": "minim", "mudik": False, "sedekah_persen": 0, "liburan": "tidak",
                            "transport": "umum", "hiburan": "hemat"}
    else:
        pr = P.PRESETS[d["gaya_hidup"]]
        d["pengeluaran"] = {**{k: pr[k] for k in ("makan", "transport", "hiburan", "liburan")}, "mudik": q["mudik"],
                            "sedekah_persen": q["sedekah"]}
    if d["gaya_hidup"] != "hemat" and p["job"] and not f["kendaraan"] and liquid > 3 * P.BIG_COSTS["motor"] * eco["cpi"]:
        fin.setdefault("beli", []).append({"jenis": "motor"})
    if not p["job"] and p["status"] == "menganggur":
        d["tempat_tinggal"] = {"kota": "kota_menengah", "hunian": "dengan_ortu"}
    fin["dana_darurat_bulan"] = q["dana_darurat"]
    fin["alokasi_sisa"] = dict(q["alokasi"])
    hist = eco.get("history") or []
    if q["jual_panik"] > 0 and hist and hist[-1]["returns"]["saham"] < -0.20 and f["units"]["saham"] > 0:
        fin["jual"] = {"saham": round(100 * q["jual_panik"])}
    # keluarga
    h["cari_pasangan"] = q["mau_menikah"] and age >= 23
    fam = p["family"]
    if q["mau_menikah"] and fam["partner"] and not fam["married"] and age >= q["umur_menikah"] \
            and liquid > 80e6 * eco["cpi"]:
        h["menikah"] = "sederhana" if liquid < 250e6 * eco["cpi"] else "menengah"
    h["coba_anak"] = fam["married"] and len(fam["children"]) < q["target_anak"] and age >= q["umur_anak"]
    if fam["parents_need"]:
        h["bantu_ortu_per_bulan"] = round(min(fam["parents_need"]["amount"], net * q["bantu_ortu_maks"]))
    if fam["pending_parent_bill"]:
        h["bayar_biaya_ortu"] = liquid > q["bayar_ortu_kali"] * fam["pending_parent_bill"]
    # rumah
    if q["beli_rumah"] and not f["rumah"] and age >= q["umur_rumah"] and p["job"] \
            and p["city"] in ("jakarta", "kota_menengah", "daerah"):
        tipe = q["tipe_rumah"]
        price = P.PROPERTY_TYPES[tipe]["price"][P.CITY_TIER[p["city"]]] * 1e6 * prices["rumah"]
        if liquid > (q["dp_persen"] + 10) / 100 * price:
            fin["beli"] = fin.get("beli", []) + [{"jenis": "rumah", "tipe": tipe, "kota": p["city"], "zona": "pinggiran",
                                                  "kondisi": "baru", "dp_persen": q["dp_persen"], "tenor": 20,
                                                  "dihuni": True}]
    if F.total_debt(f) > 0 and f["utang"]["kta"] + f["utang"]["cc"] > 0:
        fin["alokasi_sisa"] = {"pelunasan_utang": 50, "deposito": 50}
    d["jurnal"] = "(bot)"
    return d
