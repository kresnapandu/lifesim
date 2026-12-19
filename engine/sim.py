"""Orkestrator satu giliran (1 tahun) dengan simulasi kekayaan harian untuk semua orang serentak."""
import csv
import json
import math
import os
import random

from . import params as P
from . import economy as E
from . import finance as F
from . import market as M
from . import living as L
from .careers import TRACK, PRACTICE, TPG_TRACKS, TPG_NON_ASN, TPG_ASN_FRAC_GAPOK, eligible
from .person import (new_person, normalize_decision, update_attributes, job_stress, is_student,
                     expected_skill, BUSINESS_FIELDS, DEFAULT_TIME_WORK)

DAILY_FIELDS = ["date", "pid", "net_worth", "net_worth_real", "kas_deposito", "investasi", "properti",
                "usaha", "jht", "utang"]


# ======================================================================= state
# Rekaman undian untuk studi bagaimana-kalau (lihat Sim.srng). None = mode normal.
TAPE = None
_METHODS = ("random", "randrange", "randint", "uniform", "gauss", "choice")


class _Rec:
    """Meneruskan undian ke aliran asli sambil mencatat (metode, argumen, hasil)."""
    def __init__(self, rng, log):
        self._rng, self._log = rng, log

    def __getattr__(self, name):
        if name not in _METHODS:
            raise AttributeError(name)
        fn = getattr(self._rng, name)

        def call(*a):
            v = fn(*a)
            self._log.append((name, a, v))
            return v
        return call


class _Play:
    """Memakai ulang undian rekaman selama metode & argumennya sama; selain itu memakai aliran cadangan."""
    def __init__(self, log, fallback):
        self._log, self._i, self._fb = log, 0, fallback

    def __getattr__(self, name):
        if name not in _METHODS:
            raise AttributeError(name)

        def call(*a):
            if self._i < len(self._log):
                m, args, v = self._log[self._i]
                if m == name and args == a:
                    self._i += 1
                    return v
            return getattr(self._fb, name)(*a)
        return call


def new_state(seed):
    st = {"seed": seed, "turn": 0, "eco": E.new_economy(seed),
          "people": {pid: new_person(pid, name, major) for pid, name, major in P.PEOPLE}}
    st["openings"] = M.generate_openings(st["eco"], 0)
    return st


def save_state(st, run_dir):
    with open(os.path.join(run_dir, "state.json"), "w", encoding="utf-8") as fh:
        json.dump(st, fh, ensure_ascii=False)


def load_state(run_dir):
    with open(os.path.join(run_dir, "state.json"), encoding="utf-8") as fh:
        return json.load(fh)


def jt(x):
    return f"Rp{x / 1e6:,.1f} jt".replace(",", "#").replace(".", ",").replace("#", ".")


# ======================================================================= biaya & pendapatan
def monthly_living_cost(p, cpi, prices=None, include_lumps=True):
    """Total biaya hidup rutin per bulan (semua pos + rata-rata mudik/liburan), rupiah nominal."""
    hv = (lambda h: F.house_value(h, prices)) if prices else None
    return L.monthly_total(p, cpi, hv, include_lumps)


def school_cost_annual(p, turn, cpi):
    total = 0.0
    for birth in p["family"]["children"]:
        age = turn - birth
        if 6 <= age <= 17:
            if p["family"]["school"] == "swasta":
                total += P.BIG_COSTS["sekolah_swasta_per_tahun"]
                if age in (6, 12, 15):
                    total += P.BIG_COSTS["uang_pangkal_swasta"]
            else:
                total += P.BIG_COSTS["sekolah_negeri_per_tahun"]
    return total * cpi


def job_label(p):
    j = p["job"]
    if p["status"] == "kuliah":
        s = p["study"]
        return f"Mahasiswa {P.MAJOR_LABEL[p['major']]} tahun ke-{s['year']}"
    if p["status"] == "koas":
        return "Dokter muda (koas)"
    if p["status"] == "studi":
        return {"s2": "Mahasiswa S2", "ppg": "Peserta PPG", "mkn": "Mahasiswa M.Kn (kenotariatan)",
                "ppds": "Residen PPDS (calon spesialis)"}.get(p["study"]["kind"], "Studi")
    if p["status"] == "internsip":
        return "Dokter internsip"
    if p["status"] == "usaha":
        if p["practice"]:
            return PRACTICE[p["practice"]["kind"]]["label"]
        if p["business"]:
            return f"Wirausaha ({p['business']['bidang']})"
    if j:
        t = TRACK[j["track"]]
        return f"{t.levels[j['level']].name} — {t.label} ({P.CITIES.get(j['city'], j['city'])})"
    return "Menganggur / mencari kerja"


def job_monthly_gross(p, prices):
    j = p["job"]
    if not j:
        return 0.0
    if j.get("usd"):
        return j["salary_usd"] * prices["usd"]
    g = j["salary"]
    if j["track"] in TPG_TRACKS and "ppg" in p["certs"]:
        if TRACK[j["track"]].pns:
            g += j["salary"] * TPG_ASN_FRAC_GAPOK
        else:
            g += TPG_NON_ASN * 1e6
    return g


def field_match(p):
    j = p["job"]
    if p["status"] == "usaha":
        return True
    if j and j["track"] in TRACK:
        return p["major"] in TRACK[j["track"]].majors
    return p["status"] in ("internsip",)


# ======================================================================= langkah tahunan
class Year:
    """Konteks satu giliran untuk semua orang."""

    def __init__(self, st, decisions):
        self.st = st
        self.turn = st["turn"]
        self.eco = st["eco"]
        self.people = st["people"]
        self.yr = E.draw_year(self.eco, self.turn)
        if self.turn < (st.get("rules") or {}).get("pinjol_kebijakan_from_turn", 0):
            self.yr["pinjol"] = P.PINJOL_POLICY_START      # run lama: aturan pinjol tetap
        F.PINJOL_NOW["policy"] = self.yr.get("pinjol", P.PINJOL_POLICY_START)
        self.decisions_raw = decisions
        self.nd = {}
        self.ctx = {pid: {"events": [], "event_stress": 0, "event_happy": 0, "sick_hit": 0, "months_worked": 0.0,
                          "unemployed_months": 0.0, "was_student": is_student(p), "moved_city": False,
                          "schedule": [], "apply_notes": []} for pid, p in self.people.items()}
        self.rng = {pid: random.Random(f"{st['seed']}-life-{pid}-{self.turn}") for pid in self.people}
        self._seed = st["seed"]
        self._srng = {}

    def srng(self, pid, kind):
        """Aliran angka acak untuk satu jenis kejadian/bagian. Normalnya ini aliran bersama per orang per tahun.
        Studi bagaimana-kalau (engine/whatif.py) memasang TAPE: putar ulang dasar merekam setiap undian per jenis,
        lalu skenario memakai ulang undian jenis yang sama, sehingga mengubah satu keputusan tidak menggeser hoki lain."""
        if TAPE is None:
            return self.rng[pid]
        key = (pid, self.turn, kind)
        if TAPE["mode"] == "record":
            return _Rec(self.rng[pid], TAPE["data"].setdefault(key, []))
        if (pid, kind) not in self._srng:
            self._srng[(pid, kind)] = _Play(TAPE["data"].get(key, []),
                                            random.Random(f"{self._seed}-tape-{pid}-{self.turn}-{kind}"))
        return self._srng[(pid, kind)]

    AGG = (("Menjual ", "Menjual aset untuk menutup kekurangan kas"),
           ("Memakai kartu kredit", "Memakai kartu kredit (bunga 21%/thn)"),
           ("Terpaksa pinjol", "Terpaksa pinjol (bunga sesuai aturan OJK tahun itu)"))

    def log(self, pid, msg):
        # pesan berulang (jual aset darurat, kartu kredit, pinjol) diringkas per tahun
        for prefix, label in self.AGG:
            if msg.startswith(prefix) and "untuk menutup" in msg or (msg.startswith(prefix) and prefix != "Menjual "):
                agg = self.ctx[pid].setdefault("agg", {})
                agg[label] = agg.get(label, 0) + 1
                return
        self.ctx[pid]["events"].append(msg)

    # ------------------------------------------------------------------ 1. keputusan awal tahun
    def apply_decisions(self):
        visible = {pid: {o["id"] for o in M.visible_openings(p, self.st["openings"], limit=999)}
                   for pid, p in self.people.items()}
        prices = self.yr["start_prices"]
        for pid, p in self.people.items():
            errs = []
            d = normalize_decision(p, self.decisions_raw.get(pid, {}), visible[pid], errs)
            self.nd[pid] = d
            p["decision_errors"] = errs
            p["time"], p["lembur"] = d["time"], d["lembur"]
            p["lifestyle"], p["alloc"], p["emergency_months"] = d["lifestyle"], d["alloc"], d["emergency_months"]
            p["spend"] = d["spend"]
            if d["jurnal"]:
                p["journal"].append({"year": self.yr["year"], "age": p["age"], "text": d["jurnal"]})
            self._apply_finance(pid, p, d, prices)
            self._apply_career(pid, p, d)
            self._apply_life(pid, p, d)

    def _apply_finance(self, pid, p, d, prices):
        f = p["fin"]
        for asset, val in d["jual"].items():
            a = "btc" if asset == "bitcoin" else asset
            if a == "deposito":
                held = f["deposito"]
            elif a == "sbn":
                held = sum(s["amount"] for s in f["sbn"])
            else:
                held = f["units"][a] * prices[a]
            amt = held * val / 100 if val <= 100 else min(val, held)   # ≤100 = persen, >100 = rupiah
            got = F.sell(f, a, amt, prices)
            if got:
                self.log(pid, f"Menjual {asset} senilai {jt(got)}.")
        for hid in d["jual_rumah"]:
            h = next((x for x in f["rumah"] if x["id"] == hid), None)
            if not h:
                p["decision_errors"].append(f"Rumah id {hid} tidak ada.")
                continue
            val = F.house_value(h, prices) * (1 - P.SELL_FEES)
            for k in list(f["utang"]["kpr"]):
                if k.get("house_id") == hid:
                    val -= k["balance"]
                    f["utang"]["kpr"].remove(k)
            f["rumah"].remove(h)
            f["kas"] += val
            self.log(pid, f"Rumah #{hid} terjual; uang bersih setelah melunasi KPR {jt(val)}.")
        for b in d["beli"]:
            self._buy_big(pid, p, b, prices)
        for hid in d["refinance"]:
            self._refinance(pid, p, hid)
        if d["renovasi"]:
            self._renovate(pid, p, d["renovasi"], prices)
        if d["kta"] > 0:
            gross = job_monthly_gross(p, prices)
            if not p["job"] or f["gagal_bayar_sampai"] >= self.turn:
                p["decision_errors"].append("KTA ditolak: butuh pekerjaan tetap & riwayat kredit baik.")
            else:
                amt = min(d["kta"], P.KTA["limit_x_salary"] * gross)
                f["utang"]["kta"] += amt
                f["kas"] += amt
                p["flags"]["kta_monthly"] = p["flags"].get("kta_monthly", 0) + amt / 36
                self.log(pid, f"Mengambil KTA {jt(amt)} (bunga ~22%/thn).")

    def _refinance(self, pid, p, hid):
        f = p["fin"]
        k = next((x for x in f["utang"]["kpr"] if x.get("house_id") == hid), None)
        if not k:
            p["decision_errors"].append(f"Refinancing: tidak ada KPR untuk rumah #{hid}.")
            return
        if f["gagal_bayar_sampai"] >= self.turn:
            p["decision_errors"].append("Refinancing ditolak: riwayat kredit buruk.")
            return
        fee = k["balance"] * P.REFINANCE["fee"] + P.REFINANCE["admin"] * 1e6 * self.eco["cpi"]
        f["kas"] -= fee
        k["rate"] = self.yr["bi_rate"] + P.REFINANCE["fixed_spread"]
        k["floating_from"] = self.turn + P.REFINANCE["fixed_years"]
        k["monthly"] = F.annuity(k["balance"], k["rate"], max(1, k["years_left"]))
        self.log(pid, f"Refinancing/take over KPR rumah #{hid}: bunga tetap {k['rate'] * 100:.2f}% ".replace(".", ",") + f"selama "
                      f"{P.REFINANCE['fixed_years']} thn, biaya {jt(fee)}, cicilan baru {jt(k['monthly'])}/bln.")

    def _renovate(self, pid, p, r, prices):
        f = p["fin"]
        h = next((x for x in f["rumah"] if x["id"] == r.get("rumah_id")), None)
        cost = float(r.get("biaya") or 0)
        if not h or cost <= 0:
            p["decision_errors"].append("Renovasi: rumah_id/biaya tidak valid.")
            return
        f["kas"] -= cost
        h["units"] += cost * P.RENOVATION_VALUE_ADD / prices[h.get("index", "rumah")]
        self.ctx[pid]["event_happy"] += 3 if h.get("dihuni") else 0
        self.log(pid, f"Renovasi rumah #{h['id']} {jt(cost)} (menambah nilai ±{jt(cost * P.RENOVATION_VALUE_ADD)}).")
        F.cover_shortfall(f, prices, max(job_monthly_gross(p, prices), 3e6), self.turn, lambda m: self.log(pid, m))

    def _household_net_income(self, p, prices):
        gross = job_monthly_gross(p, prices)
        net, _, _ = F.net_salary_monthly(gross, p["family"]["married"], len(p["family"]["children"]),
                                         self.eco["ptkp_mult"])
        if p["practice"] or p["business"]:
            net += p["flags"].get("last_self_income", 0)
        pt = p["family"]["partner"]
        if p["family"]["married"] and pt and pt["employed"]:
            net += pt["income"] * 0.9
        return net

    # ---------------------------------------------------------------- properti
    def property_price(self, tipe, kota, zona, kondisi, prices):
        """Harga pasar properti sekarang (nominal). Indeks harga properti sudah nominal (tidak dikali CPI lagi)."""
        t = P.PROPERTY_TYPES[tipe]
        ti = L.tier(kota)
        zm = (P.ZONE_MULT_APT if t["index"] == "apartemen" else P.ZONE_MULT)[zona][ti]
        if tipe == "rumah_subsidi":
            zm = 1.0
        price = t["price"][ti] * 1e6 * zm * prices[t["index"]]
        if kondisi == "second":
            price *= 1 - P.SECOND_DISCOUNT
        elif kondisi == "inden":
            price *= 1 - P.INDEN["discount"]
        return price

    def _buy_big(self, pid, p, b, prices):
        f = p["fin"]
        cpi = self.eco["cpi"]
        jenis = b.get("jenis")
        if jenis in ("rumah", "apartemen"):
            tipe = P.TYPE_ALIAS.get(b.get("tipe", "rumah_kecil"), b.get("tipe", "rumah_kecil"))
            if jenis == "apartemen" and not tipe.startswith("apartemen"):
                tipe = "apartemen_studio"
            kota = b.get("kota") or (p["city"] if p["city"] in P.CITY_TIER and p["city"] != "yogyakarta"
                                     else "kota_menengah")
            zona = b.get("zona", "pinggiran")
            kondisi = b.get("kondisi", "baru")
            if tipe not in P.PROPERTY_TYPES or kota not in ("jakarta", "kota_menengah", "daerah") \
                    or zona not in L.ZONES or kondisi not in ("baru", "inden", "second"):
                p["decision_errors"].append("Properti: tipe/kota/zona/kondisi tidak dikenal.")
                return
            if tipe == "rumah_subsidi" and kondisi == "second":
                kondisi = "baru"
            price = self.property_price(tipe, kota, zona, kondisi, prices)
            idx = P.PROPERTY_TYPES[tipe]["index"]
            dp_pct = max(P.KPR["min_dp"] if tipe != "rumah_subsidi" else 0.01,
                         min(1.0, float(b.get("dp_persen", 20)) / 100))
            tenor = int(min(20, max(5, b.get("tenor", 20))))
            dp = price * dp_pct
            fee = price * P.BUY_FEES + (price * P.SECOND_RENOVATION if kondisi == "second" else 0)
            loan = price - dp
            hh_net = self._household_net_income(p, prices)
            syariah = bool(b.get("syariah"))
            if tipe == "rumah_subsidi":
                gross = job_monthly_gross(p, prices)
                cap = (P.FLPP["max_income_married"] if p["family"]["married"] else P.FLPP["max_income_single"]) * cpi
                if f["rumah"] or gross > cap:
                    p["decision_errors"].append("Rumah subsidi ditolak: penghasilan di atas batas FLPP atau sudah punya rumah.")
                    return
                if self._flpp_rule() and (not b.get("dihuni", True) or kota != p["city"]):
                    p["decision_errors"].append("Rumah subsidi ditolak: FLPP wajib dihuni sendiri, jadi harus dibeli "
                                                "dengan `dihuni: true` di kota tempat tinggalmu sekarang.")
                    return
                rate, floating = P.FLPP["rate"], None
            elif syariah:
                rate, floating = P.KPR_SYARIAH["margin"], None
            else:
                rate, floating = P.KPR["fixed_rate"], self.turn + P.KPR["fixed_years"]
            monthly = F.annuity(loan, rate, tenor) if loan > 0 else 0
            if loan > 0:
                why = None
                if f["gagal_bayar_sampai"] >= self.turn:
                    why = "riwayat gagal bayar"
                elif not (p["job"] or p["practice"] or p["business"]):
                    why = "tidak punya penghasilan tetap"
                elif monthly + F.monthly_installments(f) > P.KPR["max_dti"] * max(hh_net, 1):
                    why = (f"cicilan {jt(monthly)}/bln (+ cicilan lain {jt(F.monthly_installments(f))}) melebihi 35% "
                           f"penghasilan bersih rumah tangga ({jt(hh_net)}/bln)")
                if why:
                    p["decision_errors"].append(f"KPR ditolak bank: {why}.")
                    return
            liquid = (f["kas"] + f["deposito"] + f["units"]["rdpt"] * prices["rdpt"] +
                      f["units"]["saham"] * prices["saham"] + f["units"]["emas"] * prices["emas"])
            if dp + fee > liquid:
                p["decision_errors"].append(f"Properti: uang muka + biaya {jt(dp + fee)} tidak cukup "
                                            f"(dana likuid {jt(liquid)}).")
                return
            f["kas"] -= dp + fee
            hid = p["next_house_id"]
            p["next_house_id"] += 1
            ready = self.turn
            rng = self.srng(pid, "beli")
            mangkrak = False
            if kondisi == "inden":
                ready = self.turn + rng.choice(P.INDEN["years"])
                if rng.random() < P.INDEN["p_late"][idx]:
                    ready += 1
                if rng.random() < P.INDEN["p_mangkrak"][idx]:
                    ready += rng.randint(*P.INDEN["delay"])
                    mangkrak = True
            h = {"id": hid, "tipe": tipe, "kota": kota, "zona": zona, "kondisi": kondisi,
                 "units": price / prices[idx], "index": idx, "dihuni": False, "harga_beli": price,
                 "ready_turn": ready, "mangkrak": mangkrak, "beli_turn": self.turn}
            f["rumah"].append(h)
            if loan > 0:
                f["utang"]["kpr"].append({"balance": loan, "rate": rate, "monthly": monthly, "years_left": tenor,
                                          "floating_from": floating, "house_id": hid, "syariah": syariah})
            h["sewakan"] = not b.get("dihuni", True)
            if b.get("dihuni", True) and kota == p["city"] and ready <= self.turn:
                p["flags"]["prev_hunian"] = p["housing"].get("hunian")
                p["housing"] = {"hunian": "rumah_sendiri", "zona": zona}
            label = P.PROPERTY_TYPES[tipe]["label"]
            extra = f"; serah terima {P.START_YEAR + ready}" if ready > self.turn else ""
            self.log(pid, f"Membeli {label} ({kondisi}, {zona}) di {P.CITIES[kota]} seharga {jt(price)} "
                          f"(DP {dp_pct * 100:.0f}%, cicilan {jt(monthly)}/bln{', KPR syariah' if syariah else ''}{extra}).")
            F.cover_shortfall(f, prices, max(job_monthly_gross(p, prices), 3e6), self.turn, lambda m: self.log(pid, m))
        elif jenis in ("motor", "mobil"):
            price = P.BIG_COSTS[jenis] * cpi
            if b.get("kredit"):
                dp = price * P.CAR_LOAN["min_dp"]
                loan = price - dp
                monthly = F.annuity(loan, P.CAR_LOAN["rate"], P.CAR_LOAN["tenor"])
                if f["gagal_bayar_sampai"] >= self.turn or monthly + F.monthly_installments(f) > 0.35 * max(
                        self._household_net_income(p, prices), 1):
                    p["decision_errors"].append(f"Kredit {jenis} ditolak.")
                    return
                f["kas"] -= dp
                f["utang"]["kendaraan"].append({"balance": loan, "rate": P.CAR_LOAN["rate"], "monthly": monthly,
                                                "years_left": P.CAR_LOAN["tenor"], "floating_from": None})
            else:
                f["kas"] -= price
            f["kendaraan"].append({"jenis": jenis, "nilai": price})
            self.log(pid, f"Membeli {jenis} seharga {jt(price)}{' secara kredit' if b.get('kredit') else ''}.")
            F.cover_shortfall(f, prices, max(job_monthly_gross(p, prices), 3e6), self.turn, lambda m: self.log(pid, m))
        else:
            p["decision_errors"].append(f"Pembelian '{jenis}' tidak dikenal.")

    def _quit_job(self, pid, p, reason):
        if p["job"]:
            self.log(pid, f"Berhenti dari pekerjaan ({reason}).")
            if p["fin"]["jht"] > 0:
                p["fin"]["kas"] += p["fin"]["jht"]
                self.log(pid, f"Saldo JHT {jt(p['fin']['jht'])} dicairkan.")
                p["fin"]["jht"] = 0.0
        p["job"] = None

    def _apply_career(self, pid, p, d):
        rng = self.srng(pid, "karier")
        f = p["fin"]
        cpi = self.eco["cpi"]
        if d.get("pindah_jurusan"):
            new = d["pindah_jurusan"]
            self.log(pid, f"Pindah jurusan ke {P.MAJOR_LABEL[new]}; kuliah diulang dari tahun pertama "
                          f"(biaya tambahan ditanggung sendiri).")
            p["major"] = new
            total = P.STUDY_YEARS.get(new, P.DEFAULT_STUDY_YEARS)
            p["study"] = {"kind": "s1", "year": 1, "total": total, "funded_left": total - 1, "delayed": False,
                          "self_pay_years": 1}
            p["ipk_hist"] = []
        if d["resign"] and p["job"]:
            self._quit_job(pid, p, "resign")
            p["status"] = "menganggur"
        if d["tutup_usaha"] and (p["business"] or p["practice"]):
            if p["business"]:
                rec = f["usaha_nilai"] * 0.5
                f["kas"] += rec
                f["usaha_nilai"] = 0.0
                self.log(pid, f"Menutup usaha; aset usaha terjual {jt(rec)}.")
            p["business"], p["practice"] = None, None
            if p["status"] == "usaha":
                p["status"] = "menganggur"
        # magang mahasiswa
        if d["magang"] and p["status"] == "kuliah" and p["study"]["year"] >= 3:
            pr = 0.45 + 0.25 * ((p["ipk"] or 3.0) - 3.0) + p["attr"]["jaringan"] / 200
            if rng.random() < pr:
                p["flags"]["magang"] = True
                self.log(pid, "Diterima magang 3 bulan (liburan semester).")
            else:
                self.log(pid, "Lamaran magang tidak diterima.")
        # studi lanjut
        s = d["studi"]
        if s:
            self._start_study(pid, p, s, rng, cpi)
        # usaha
        if d["usaha"]:
            self._start_business(pid, p, d["usaha"], rng)

    def _start_study(self, pid, p, s, rng, cpi):
        f = p["fin"]
        err = p["decision_errors"]
        if is_student(p) and s not in ("advokat",):
            err.append("Sedang kuliah/studi; studi lanjut belum bisa dimulai.")
            return
        if s == "advokat":
            if p["major"] != "hukum":
                err.append("PKPA/UPA hanya untuk lulusan hukum.")
                return
            if p["status"] == "kuliah" and p["study"]["year"] < p["study"]["total"]:
                err.append("PKPA/UPA baru bisa setelah/menjelang lulus (tahun terakhir).")
                return
            f["kas"] -= P.ADVOKAT["cost"] * cpi
            p["flags"]["upa_attempt"] = True
            self.log(pid, "Ikut PKPA dan mendaftar Ujian Profesi Advokat.")
        elif s == "cpa":
            if p["major"] != "akuntansi" and "s2" not in p["certs"]:
                err.append("Ujian CPA ditujukan untuk lulusan akuntansi.")
                return
            f["kas"] -= P.CPA["cost"] * cpi
            p["flags"]["cpa_attempt"] = True
            self.log(pid, "Mendaftar ujian sertifikasi CPA.")
        elif s == "seleksi_pppk":
            if p["major"] != "pendidikan" and "ppg" not in p["certs"]:
                err.append("Seleksi PPPK guru butuh latar pendidikan/PPG.")
                return
            p["flags"]["pppk_attempt"] = True
            self.log(pid, "Mendaftar seleksi PPPK guru.")
        elif s in ("s2", "mkn", "ppg", "ppds_universitas", "ppds_rs"):
            kind = {"ppds_universitas": "ppds", "ppds_rs": "ppds"}.get(s, s)
            if kind == "ppds":
                if "dokter" not in p["certs"]:
                    err.append("PPDS butuh status dokter (lulus internsip).")
                    return
                jalur = "universitas" if s == "ppds_universitas" else "rs"
                pr = P.PPDS_ACCEPT[jalur] * max(0.5, min(1.3, 1 + (p["attr"]["skill_inti"] - 60) / 60))
                if rng.random() >= pr:
                    self.log(pid, f"Tidak lolos seleksi PPDS (jalur {jalur}). Bisa mencoba lagi tahun depan.")
                    return
                years = rng.randint(*P.PPDS_YEARS)
                self._quit_job(pid, p, "masuk PPDS")
                p["status"] = "studi"
                p["study"] = {"kind": "ppds", "jalur": jalur, "years_left": years, "total": years}
                if jalur == "rs":
                    p["study"]["stipend"] = rng.uniform(*P.PPDS_STIPEND_RS) * self.eco["wage_index"]
                self.log(pid, f"LOLOS seleksi PPDS jalur {jalur}! Masa studi {years} tahun.")
                return
            if kind == "ppg":
                if p["major"] != "pendidikan" and p["status"] == "kuliah":
                    err.append("PPG setelah lulus S1.")
                    return
                pr = P.PPG_SELECT + 0.15 * ((p["ipk"] or 3.0) - 3.2)
                if rng.random() >= pr:
                    self.log(pid, "Tidak lolos seleksi PPG tahun ini.")
                    return
                if p["job"] and TRACK[p["job"]["track"]].id in ("gr_pns", "gr_pppk", "gr_swasta"):
                    # guru yang sudah mengajar ikut PPG Dalam Jabatan: tetap bekerja, sertifikat di akhir tahun
                    p["flags"]["ppg_dalam_jabatan"] = True
                    self.log(pid, "Lolos seleksi PPG Dalam Jabatan (biaya ditanggung negara), 1 tahun sambil tetap mengajar.")
                    return
                self._quit_job(pid, p, "ikut PPG penuh waktu") if p["job"] and TRACK[p["job"]["track"]].id != "gr_honorer" else None
                p["status"] = "studi"
                p["study"] = {"kind": "ppg", "years_left": 1, "total": 1}
                self.log(pid, "Lolos seleksi PPG (biaya ditanggung negara), 1 tahun.")
                return
            if kind == "mkn" and p["major"] != "hukum":
                err.append("M.Kn butuh S1 hukum.")
                return
            cost = (P.MKN["cost"] if kind == "mkn" else rng.uniform(*P.S2["cost"])) * cpi
            lpdp = False
            if kind == "s2" and (p["ipk"] or 0) >= P.S2["lpdp_min_ipk"] and p["attr"]["bahasa_inggris"] >= P.S2["lpdp_min_eng"]:
                lpdp = rng.random() < P.S2["lpdp_p"]
            self._quit_job(pid, p, f"kuliah {kind.upper()}")
            p["status"] = "studi"
            years = P.MKN["years"] if kind == "mkn" else P.S2["years"]
            p["study"] = {"kind": kind, "years_left": years, "total": years, "lpdp": lpdp,
                          "cost_per_year": 0 if lpdp else cost / years}
            self.log(pid, f"Mulai kuliah {kind.upper()} {years} tahun" +
                     (" dengan beasiswa LPDP (biaya + tunjangan hidup)." if lpdp else f", biaya total {jt(cost)}."))

    def _start_business(self, pid, p, u, rng):
        f = p["fin"]
        err = p["decision_errors"]
        if is_student(p):
            err.append("Usaha penuh belum bisa saat kuliah; pakai poin 'sampingan'.")
            return
        if u.get("jenis") == "praktik":
            kind = u.get("tipe")
            if kind not in PRACTICE:
                err.append(f"Jenis praktik '{kind}' tidak dikenal.")
                return
            if PRACTICE[kind].get("majors") and p["major"] not in PRACTICE[kind]["majors"]:
                err.append(f"Praktik {kind} tidak sesuai jurusanmu.")
                return
            for c in PRACTICE[kind]["req"]:
                if c not in p["certs"] and not (kind == "notaris" and "notaris" in p["certs"]):
                    err.append(f"Praktik {kind} butuh sertifikat {c}.")
                    return
            if kind == "notaris" and "notaris" not in p["certs"]:
                err.append("Notaris butuh M.Kn + magang 2 tahun + umur >=27 (sertifikat 'notaris').")
                return
            self._quit_job(pid, p, "membuka praktik/freelance penuh waktu")
            p["practice"] = {"kind": kind, "start_turn": self.turn}
            p["business"] = None
            p["status"] = "usaha"
            self.log(pid, f"Mulai {PRACTICE[kind]['label']} penuh waktu.")
            return
        bidang = u.get("bidang")
        if bidang not in BUSINESS_FIELDS:
            err.append(f"Bidang usaha '{bidang}' tidak dikenal.")
            return
        req = BUSINESS_FIELDS[bidang].get("req")
        if req and req not in p["certs"]:
            err.append(f"Usaha {bidang} butuh sertifikat {req}.")
            return
        prices = self.yr["start_prices"]
        modal = float(u.get("modal", 0))
        avail = (f["kas"] + f["deposito"] + f["units"]["rdpt"] * prices["rdpt"] + f["units"]["saham"] * prices["saham"]
                 + f["units"]["emas"] * prices["emas"] + f["units"]["btc"] * prices["btc"])
        if modal < 10e6 or modal > avail:
            err.append(f"Modal usaha harus antara Rp10 jt dan aset likuidmu ({jt(avail)}).")
            return
        f["kas"] -= modal
        F.cover_shortfall(f, prices, 3e6, self.turn, lambda m: self.log(pid, m))
        full = bool(u.get("penuh_waktu", False))
        if full:
            self._quit_job(pid, p, "fokus usaha")
            p["status"] = "usaha"
        p["business"] = {"bidang": bidang, "modal": modal, "age": 0, "full": full,
                         "match": BUSINESS_FIELDS[bidang]["major"] == p["major"],
                         "desc": str(u.get("deskripsi", ""))[:200]}
        f["usaha_nilai"] = modal
        self.log(pid, f"Memulai usaha {bidang} dengan modal {jt(modal)} ({'penuh waktu' if full else 'sampingan'}).")

    def _apply_life(self, pid, p, d):
        fam = p["family"]
        f = p["fin"]
        cpi = self.eco["cpi"]
        fam["parents_support"] = d["bantu_ortu"]
        if fam["pending_parent_bill"] > 0:
            if d["bayar_biaya_ortu"]:
                f["kas"] -= fam["pending_parent_bill"]
                self.log(pid, f"Membayar biaya pengobatan orang tua {jt(fam['pending_parent_bill'])}.")
                self.ctx[pid]["event_happy"] += 3
                F.cover_shortfall(f, self.yr["start_prices"], 3e6, self.turn, lambda m: self.log(pid, m))
            else:
                self.log(pid, "Tidak menanggung biaya pengobatan orang tua (ditanggung saudara/BPJS); hubungan keluarga tegang.")
                self.ctx[pid]["event_happy"] -= 10
                self.ctx[pid]["event_stress"] += 5
            fam["pending_parent_bill"] = 0.0
        if d["menikah"] and fam["partner"] and not fam["married"]:
            total = P.BIG_COSTS["nikah"][d["menikah"]] * cpi
            # dibagi dengan keluarga pasangan & sebagian tertutup amplop tamu [ASUMSI]
            cost = total * P.WEDDING_OWN_SHARE
            liquid = sum(v for a, v in F.asset_values(f, self.yr["start_prices"]).items()
                         if a == "kas" or a in F.LIQUID_ORDER)
            if liquid < cost:
                p["decision_errors"].append(
                    f"Pernikahan ({d['menikah']}) ditunda: bagianmu {jt(cost)} (dari total {jt(total)}), "
                    f"aset likuidmu hanya {jt(liquid)}. Menabung dulu atau pilih resepsi lebih sederhana.")
            else:
                f["kas"] -= cost
                fam["married"] = True
                fam["partner"]["married_turn"] = self.turn
                self.log(pid, f"MENIKAH dengan {fam['partner']['name']} (resepsi {d['menikah']}, total {jt(total)}, "
                              f"bagianmu {jt(cost)}).")
                self.ctx[pid]["event_happy"] += 10
                F.cover_shortfall(f, self.yr["start_prices"], 3e6, self.turn, lambda m: self.log(pid, m))
        elif d["menikah"] and not fam["partner"]:
            p["decision_errors"].append("Belum punya pasangan untuk menikah.")
        p["flags"]["coba_anak"] = d["coba_anak"] and fam["married"]
        p["flags"]["pasangan_luar_kota"] = d.get("pasangan_luar_kota", "serumah")
        p["flags"]["cari_pasangan"] = d["cari_pasangan"]
        if d["city"] and not p["job"] and not is_student(p):
            if d["city"] != p["city"]:
                self.ctx[pid]["moved_city"] = p["city"] not in ("yogyakarta",)
                p["city"] = d["city"]
        if d["housing"]:
            prev = p["flags"].pop("prev_hunian", None)
            if prev is not None and d["housing"].get("hunian") in (prev, None):
                d["housing"] = {}        # baru beli & dihuni: template lama tidak membatalkan pindah ke rumah sendiri
            p["housing"].update(d["housing"])
        notes = []
        L.resolve_housing(p, notes)
        for nt in notes:
            (p["decision_errors"].append if "otomatis" in nt else (lambda m: self.log(pid, m)))(nt)

    # ------------------------------------------------------------------ 2. pasar kerja
    def _start_job(self, pid, p, o, day_idx=0):
        rng = self.srng(pid, "mulai_kerja")
        t = TRACK[o["track"]]
        sal = M.offer_salary(o, p, rng)
        old_city = p["city"]
        if p["job"]:
            self._quit_job(pid, p, "pindah kerja")
        if p["business"] and p["business"]["full"]:
            p["business"]["full"] = False
        p["practice"] = None
        p["job"] = {"track": t.id, "level": o["level"], "city": o["city"], "salary": sal,
                    "years_in_level": 0, "years_in_job": 0, "start_turn": self.turn}
        if t.usd:
            p["job"]["usd"] = True
            p["job"]["salary_usd"] = sal / self.yr["start_prices"]["usd"]
        p["status"] = "kerja"
        if t.id != "it_remote":
            if old_city not in (o["city"], "yogyakarta"):
                self.ctx[pid]["moved_city"] = True
                pt = p["family"]["partner"]
                if self._ldr_rule() and p["family"]["married"] and pt and pt["employed"] and not pt.get("away"):
                    self._partner_apart(pid, p, f"Kamu pindah kerja ke {P.CITIES.get(o['city'], o['city'])}")
            p["city"] = o["city"]
            notes = []
            L.resolve_housing(p, notes)
            for nt in notes:
                self.log(pid, nt)
        when = "awal tahun" if day_idx == 0 else f"bulan ke-{day_idx // 30 + 1}"
        self.log(pid, f"DITERIMA KERJA ({when}): {t.levels[o['level']].name} di {t.label}, "
                      f"{P.CITIES.get(o['city'], o['city'])}, gaji {jt(sal)}/bln.")

    def job_market(self, day_idx=0):
        if day_idx == 0:
            apps = {pid: self.nd[pid]["lamar"] for pid, p in self.people.items()
                    if self.nd[pid]["lamar"] and not is_student(p) and p["status"] != "internsip"}
            openings = self.st["openings"]
        else:
            round_no = 2 if day_idx < 200 else 3
            openings = M.generate_openings(self.eco, self.turn, round_no)
            apps = {}
            for pid, p in self.people.items():
                if p["status"] == "menganggur" and p["auto_search"] and not is_student(p):
                    vis = M.visible_openings(p, openings, limit=999)
                    # yang sudah berkeluarga / punya rumah dihuni tidak otomatis pindah kota
                    rooted = p["family"]["married"] or any(h.get("dihuni") for h in p["fin"]["rumah"])
                    if rooted and self.turn >= self.st.get("rules", {}).get("auto_search_rooted_from_turn", 0):
                        vis = [o for o in vis if o["city"] == p["city"]]
                    home = [o for o in vis if p["major"] in TRACK[o["track"]].majors] or vis
                    by_sal = sorted(home, key=lambda o: -o["salary_hi"])[:2]
                    easy = sorted([o for o in home if o not in by_sal], key=lambda o: o["npc"] / o["slots"])[:1]
                    if by_sal or easy:
                        apps[pid] = [o["id"] for o in by_sal + easy]
        if not apps:
            return
        res, notes = M.resolve(apps, openings, self.people, self.eco, self.turn, 1 if day_idx == 0 else 2)
        for pid, o in res.items():
            p = self.people[pid]
            tag = "Lamaran awal tahun" if day_idx == 0 else "Pencarian kerja otomatis (pertengahan tahun)"
            self.ctx[pid]["apply_notes"].append(f"{tag}: " + "; ".join(notes[pid]))
            if o:
                self._start_job(pid, p, o, day_idx)
            elif day_idx == 0:
                self.log(pid, "Semua lamaran awal tahun belum berhasil.")

    # ------------------------------------------------------------------ 3. jadwal kejadian
    def schedule_events(self):
        n = len(self.yr["days"])
        regime = self.yr["regime"]
        for pid, p in self.people.items():
            rng = self.srng(pid, "usaha")
            sch = self.ctx[pid]["schedule"]
            j = p["job"]
            if j and j["track"] in TRACK and not TRACK[j["track"]].pns:
                t = TRACK[j["track"]]
                pr = t.levels[j["level"]].phk * P.LAYOFF_REGIME_MULT[regime]
                if t.id.startswith("sp_") and self.yr["pu_budget_cut"]:
                    pr *= 1.5
                if t.id.startswith("dkv_") and self.yr["ai_wave"]:
                    pr *= 1.3
                if t.employer == "startup" and regime != "normal":
                    pr *= 1.5
                if p["attr"]["skill_inti"] < expected_skill(j["level"]) - 15:
                    pr *= 1.3
                if j.get("start_turn") == self.turn:
                    pr *= 0.5
                r = self.srng(pid, "phk")
                if r.random() < pr:
                    sch.append((r.randrange(30, n), "phk", None))
            age = p["age"]
            ps = P.SICK["p_30"] if age >= 30 else P.SICK["p_lt30"]
            if p["attr"]["kesehatan"] < 50:
                ps *= 3
            r = self.srng(pid, "sakit")
            if r.random() < ps:
                sch.append((r.randrange(n), "sakit", None))
            r = self.srng(pid, "banjir")
            for h in p["fin"]["rumah"]:
                if h.get("index", "rumah") == "rumah" and r.random() < P.FLOOD[h["kota"]][h.get("zona", "pinggiran")] \
                        * h.setdefault("flood_risk", r.choice((0.3, 1.0, 1.0, 2.5))):
                    sch.append((r.randrange(n), "banjir", h["id"]))
            r = self.srng(pid, "burnout")
            if p["flags"]["stress_high_years"] >= 2 and r.random() < 0.5:
                sch.append((r.randrange(n), "burnout", None))
            fam = p["family"]
            if p["flags"].get("cari_pasangan") and not fam["partner"] and \
                    p["time"]["istirahat_keluarga"] + p["time"]["jaringan"] >= 10 and age >= 20:
                r = self.srng(pid, "pasangan")
                if r.random() < P.PARTNER["p_meet"]:
                    sch.append((r.randrange(n), "pasangan", None))
            r = self.srng(pid, "anak")
            if p["flags"].get("coba_anak") and r.random() < P.P_CHILD:
                sch.append((r.randrange(n), "anak", None))
            r = self.srng(pid, "cerai")
            away = bool(fam["married"] and fam["partner"] and fam["partner"].get("away"))
            if away:
                self.ctx[pid]["event_stress"] += P.PARTNER_AWAY["stres"]
                self.ctx[pid]["event_happy"] += P.PARTNER_AWAY["bahagia"]
            if fam["married"] and r.random() < P.P_DIVORCE + (0.03 if p["attr"]["stres"] > 70 else 0) \
                    + (P.PARTNER_AWAY["cerai_tambah"] if away else 0):
                sch.append((r.randrange(n), "cerai", None))
            r = self.srng(pid, "ortu")
            if age >= P.PARENTS["min_age"] and not fam["parents_need"] and r.random() < P.PARENTS["p_need"]:
                sch.append((r.randrange(n), "ortu", None))
            r = self.srng(pid, "warisan")
            if age >= P.INHERIT["min_age"] and r.random() < P.INHERIT["p"]:
                sch.append((r.randrange(n), "warisan", None))
            risky = p["alloc"].get("bitcoin", 0) + p["alloc"].get("saham", 0)
            r = self.srng(pid, "tipu")
            if r.random() < P.SCAM["p"] * (1.5 if risky >= 50 else 1.0) and not is_student(p):
                sch.append((r.randrange(n), "tipu", None))
            r = self.srng(pid, "undian")
            if r.random() < P.LOTTERY["p"]:
                sch.append((r.randrange(n), "undian", None))
            if p["practice"] and PRACTICE[p["practice"]["kind"]].get("p_lose") and \
                    self.srng(pid, "klien_hilang").random() < PRACTICE[p["practice"]["kind"]]["p_lose"]:
                sch.append((self.srng(pid, "klien_hilang").randrange(n), "klien_hilang", None))
            # usaha: tentukan bertahan/gagal tahun ini & laba
            b = p["business"]
            if b:
                bp = P.BUSINESS
                surv = bp["survive"][min(b["age"], 2)]
                surv += bp["network_bonus"] if p["attr"]["jaringan"] >= 60 else 0
                surv += 0.05 if b["match"] else 0
                surv += 0.05 if b["full"] else (-0.10 if p["time"]["sampingan"] < 15 else 0)
                surv -= {"normal": 0, "tekanan": 0.05, "resesi": 0.12, "krisis": 0.25}[regime]
                if rng.random() > surv:
                    sch.append((rng.randrange(30, n), "usaha_gagal", None))
                r = bp["profit_mean"] * (bp["major_match_mult"] if b["match"] else 1) + rng.gauss(0, bp["profit_sd"])
                if rng.random() < bp["p_boom"]:
                    r = abs(r) * bp["boom_mult"] + 0.5
                    self.log(pid, "Usahamu mendapat momentum besar tahun ini (pelanggan melonjak).")
                scale = 1.0 if b["full"] else max(0.25, min(1.0, p["time"]["sampingan"] / 25))
                b["profit_rate"] = r * scale
            # praktik: faktor tahunan
            if p["practice"]:
                pr_ = PRACTICE[p["practice"]["kind"]]
                p["practice"]["year_factor"] = math.exp(rng.gauss(0, pr_["sigma"]) - pr_["sigma"] ** 2 / 2)
                p["practice"]["lost_client"] = False
            sch.sort()

    # ------------------------------------------------------------------ 4. loop harian
    def run_days(self, writer):
        days = self.yr["days"]
        n = len(days)
        path = self.yr["path"]
        prev_prices = self.yr["start_prices"]
        month_idx = 0
        for di, day in enumerate(days):
            prices = {a: path[a][di] for a in E.ASSETS}
            cpi = self.yr["cpi_path"][di]
            if di in (120, 240):
                self.job_market(di)
            for pid, p in self.people.items():
                c = self.ctx[pid]
                while c["schedule"] and c["schedule"][0][0] == di:
                    _, kind, data = c["schedule"].pop(0)
                    self._event(pid, p, kind, prices, cpi, di, n, data)
                f = p["fin"]
                if day.day == 1:
                    self._monthly_costs(pid, p, prices, cpi, month_idx)
                if day.day == 25:
                    self._monthly_income(pid, p, prices, cpi, month_idx)
                    self._invest_surplus(pid, p, prices, cpi)
                F.accrue_daily(f, self.yr, di, n)
                if f["kas"] < 0:
                    F.cover_shortfall(f, prices, max(job_monthly_gross(p, prices), 3e6), self.turn,
                                      lambda m, pid=pid: self.log(pid, m))
                nw, v = F.net_worth(f, prices)
                real = nw / (cpi / self.eco["cpi_start"])
                writer.writerow([day.isoformat(), pid, round(nw), round(real), round(v["kas"] + v["deposito"]),
                                 round(v["sbn"] + v["rdpt"] + v["saham"] + v["emas"] + v["btc"]),
                                 round(v["rumah"] + v["kendaraan"]), round(v["usaha"]), round(v["jht"]),
                                 round(F.total_debt(f))])
                if p["job"] or p["status"] in ("internsip",) or (p["status"] == "usaha"):
                    c["months_worked"] += 12 / n
                elif p["status"] == "menganggur":
                    c["unemployed_months"] += 12 / n
            if day.day == 25:
                month_idx += 1
            prev_prices = prices
        self.end_prices = prev_prices

    def _ldr_rule(self):
        return self.turn >= (self.st.get("rules") or {}).get("pasangan_luar_kota_from_turn", 0)

    def _partner_apart(self, pid, p, why):
        """Pasangan bekerja dan keluarga akan terpisah kota: ikuti pilihan `pasangan_luar_kota`."""
        pt = p["family"]["partner"]
        if p["flags"].get("pasangan_luar_kota", "serumah") == "ldr":
            pt["away"] = True
            self.log(pid, f"{why}; kalian memilih LDR: {pt['name']} tetap bekerja di kota lain "
                          f"(biaya bolak-balik & tempat tinggal kedua, stres naik).")
        else:
            pt["employed"], pt["income"], pt["away"] = False, 0.0, False
            self.log(pid, f"{why}; supaya tetap serumah, {pt['name']} melepas pekerjaannya.")

    def _flpp_rule(self):
        return self.turn >= self.st.get("rules", {}).get("flpp_wajib_huni_from_turn", 0)

    def _flpp_kpr(self, p, h):
        return next((k for k in p["fin"]["utang"]["kpr"] if k.get("house_id") == h["id"] and k["balance"] > 0), None)

    def _flpp_bound(self, p, h):
        """Rumah FLPP yang subsidinya masih berjalan: wajib dihuni sendiri, tidak boleh disewakan."""
        return (self._flpp_rule() and h["tipe"] == "rumah_subsidi" and not h.get("flpp_dicabut")
                and self._flpp_kpr(p, h) is not None)

    def _flpp_check(self, pid, p):
        """Rumah FLPP yang dibiarkan kosong 12 bulan: subsidi dicabut, KPR jadi bunga komersial mengambang."""
        for h in p["fin"]["rumah"]:
            if h.get("ready_turn", 0) > self.turn or not self._flpp_bound(p, h):
                continue
            if h["dihuni"]:
                h["flpp_kosong_bulan"] = 0
                continue
            h["flpp_kosong_bulan"] = h.get("flpp_kosong_bulan", 0) + 1
            if h["flpp_kosong_bulan"] == 1:
                self.log(pid, f"Rumah subsidi FLPP #{h['id']} tidak dihuni. Aturan FLPP: wajib dihuni sendiri, "
                              f"tidak boleh disewakan; kalau kosong 12 bulan subsidi dicabut.")
            if h["flpp_kosong_bulan"] >= 12:
                k = self._flpp_kpr(p, h)
                k["floating_from"] = self.turn
                h["flpp_dicabut"] = True
                self.log(pid, f"Subsidi FLPP rumah #{h['id']} dicabut karena 12 bulan tidak dihuni: sisa KPR "
                              f"{jt(k['balance'])} kini berbunga komersial mengambang (BI-Rate + "
                              f"{P.KPR['float_spread'] * 100:.0f}%). Rumah boleh disewakan.")

    def _monthly_costs(self, pid, p, prices, cpi, month_idx):
        f = p["fin"]
        notes = []
        L.resolve_housing(p, notes)
        for nt in notes:
            self.log(pid, nt)
        self._flpp_check(pid, p)
        br = L.monthly_breakdown(p, cpi, lambda h: F.house_value(h, prices))
        living = sum(br.values())
        sd = p.setdefault("spend_detail", {})
        for k, v in br.items():
            sd[k] = sd.get(k, 0.0) + v
        if month_idx == 11:          # liburan sekolah Juni/Juli
            _, hol = L.annual_lumps(p, cpi)
            living += hol
            sd["liburan"] = sd.get("liburan", 0.0) + hol
        school = school_cost_annual(p, self.turn, cpi) / 12
        sd["sekolah_anak"] = sd.get("sekolah_anak", 0.0) + school
        support = p["family"]["parents_support"]
        kta = min(f["utang"]["kta"], p["flags"].get("kta_monthly", 0) + f["utang"]["kta"] * P.KTA["rate"] / 12)
        f["kas"] -= living + school + support + kta
        f["utang"]["kta"] -= kta
        if f["utang"]["kta"] <= 1:
            f["utang"]["kta"] = 0.0
            p["flags"]["kta_monthly"] = 0
        inst = F.pay_installments(f, self.yr["bi_rate"], self.turn)
        F.pay_sbn_coupons_monthly(f, self.turn)
        p["spend_year"] += living + school + support + kta + inst
        p["flags"]["last_monthly_need"] = living + school + support + kta + inst
        sd["cicilan"] = sd.get("cicilan", 0.0) + inst + kta
        sd["bantuan_ortu"] = sd.get("bantuan_ortu", 0.0) + support

    def _monthly_income(self, pid, p, prices, cpi, month_idx):
        f = p["fin"]
        wi = self.eco["wage_index"]
        rng = self.srng(pid, "gaji")
        inc = 0.0
        st = p["status"]
        burnout = p["flags"]["burnout_until_day"] >= 0
        if st in ("kuliah", "koas") and p["study"].get("funded_left", 0) > 0:
            inc += P.START["uang_saku_bulanan"] * cpi
        if st == "kuliah":
            inc += p["time"]["sampingan"] * P.STUDENT_PARTTIME_PER_POINT * wi
            if p["flags"]["magang"] and month_idx >= 9:
                inc += 2e6 * wi
        if p["job"]:
            gross = job_monthly_gross(p, prices)
            t = TRACK.get(p["job"]["track"])
            if t and not t.pns:
                gross *= 1 + 0.005 * p["lembur"]
            if month_idx == 8:          # THR (sekitar Maret/April)
                gross *= 2
            if p["job"].get("usd"):
                # kontraktor perusahaan luar negeri: PPh orang pribadi, tanpa BPJS/JHT
                net = gross - F.pph21_annual(gross * 12, p["family"]["married"], len(p["family"]["children"]),
                                             self.eco["ptkp_mult"]) / 12
            else:
                net, jht_emp, jht_er = F.net_salary_monthly(gross, p["family"]["married"],
                                                            len(p["family"]["children"]), self.eco["ptkp_mult"])
                f["jht"] += jht_emp + jht_er
            inc += net
        if st == "internsip":
            inc += p["flags"]["internsip_salary"]
        if st == "studi":
            sd = p["study"]
            if sd["kind"] == "ppds" and sd.get("jalur") == "rs":
                inc += sd["stipend"]
            if sd.get("lpdp"):
                inc += 6e6 * wi
        # sampingan (bukan mahasiswa S1)
        if st not in ("kuliah", "koas") and p["time"]["sampingan"] > 0 and not burnout:
            rate = P.SIDE_RATE[p["major"]]
            if p["major"] == "kedokteran":
                rate = P.SIDE_RATE_DOKTER_LICENSED if "dokter" in p["certs"] else 0
            side = p["time"]["sampingan"] * rate * (p["attr"]["skill_inti"] / 50) * wi * math.exp(rng.gauss(0, 0.3) - 0.045)
            inc += side
        if st == "menganggur" and p["time"]["kerja_utama"] >= 30 and not burnout:
            inc += P.SERABUTAN_MONTHLY * wi * min(1.0, p["time"]["kerja_utama"] / 60) * rng.uniform(0.5, 1.2)
        if p["practice"] and not burnout:
            pr = PRACTICE[p["practice"]["kind"]]
            a = p["attr"]
            base = pr["median"] * 1e6 * wi * (a["skill_inti"] / 60)
            k = p["practice"]["kind"]
            if k == "notaris":
                base *= 0.4 + a["jaringan"] / 80
            elif k == "freelance_dkv":
                base *= 0.4 + a["portofolio"] / 80
            elif k == "freelance_global":
                base *= (0.4 + a["portofolio"] / 100) * (a["bahasa_inggris"] / 70) * prices["usd"]
                if p["practice"].get("lost_client"):
                    base *= 0.5
            m = base * p["practice"]["year_factor"] * math.exp(rng.gauss(0, 0.2) - 0.02)
            if pr.get("p_zero_month") and rng.random() < pr["p_zero_month"]:
                m = 0.0
            m *= 0.8 if self.yr["regime"] != "normal" else 1.0
            inc += m
            p["flags"]["last_self_income"] = m
        if p["business"]:
            b = p["business"]
            prof = f["usaha_nilai"] * b.get("profit_rate", 0) / 12
            inc += prof
            p["flags"]["last_self_income"] = max(0.0, prof)
        pt = p["family"]["partner"]
        if p["family"]["married"] and pt and pt["employed"]:
            inc += pt["income"] * 0.9
            if pt.get("away"):
                inc -= P.PARTNER_AWAY["biaya_bulanan"] * cpi + P.PARTNER_AWAY["porsi_gaji"] * pt["income"]
        for h in f["rumah"]:
            if not h["dihuni"] and h.get("ready_turn", 0) <= self.turn and not self._flpp_bound(p, h):
                ix = h.get("index", "rumah")
                inc += F.house_value(h, prices) * P.RENT_YIELD_BY[ix] * (1 - P.RENT_VACANCY[ix]) / 12
        f["kas"] += inc
        p["income_year"] += inc
        sd = p.setdefault("spend_detail", {})
        zs = L.zakat_sedekah(p, job_monthly_gross(p, prices), inc, cpi)
        if zs > 0:
            f["kas"] -= zs
            p["spend_year"] += zs
            sd["zakat_sedekah"] = sd.get("zakat_sedekah", 0.0) + zs
        if month_idx == 8:           # mudik Lebaran (setelah THR)
            mudik, _ = L.annual_lumps(p, cpi)
            f["kas"] -= mudik
            p["spend_year"] += mudik
            sd["mudik_lebaran"] = sd.get("mudik_lebaran", 0.0) + mudik

    def _invest_surplus(self, pid, p, prices, cpi):
        f = p["fin"]
        need = p["flags"].get("last_monthly_need") or monthly_living_cost(p, cpi)
        # utang konsumtif mahal dilunasi dulu (otomatis), menyisakan 1 bulan kebutuhan
        spare = f["kas"] - need
        for key in ("pinjol", "cc"):
            pay = max(0.0, min(spare, f["utang"][key]))
            f["utang"][key] -= pay
            if key == "pinjol":
                f["utang"]["pinjol_max"] = max(0.0, f["utang"].get("pinjol_max", 0.0) - pay)
            f["kas"] -= pay
            spare -= pay
        target = p["emergency_months"] * need
        surplus = f["kas"] - target
        if surplus < 100_000:
            return
        for k, pct in p["alloc"].items():
            amt = surplus * pct / 100
            if amt <= 0 or k == "tunai":
                continue
            a = "btc" if k == "bitcoin" else k
            F.buy(f, a, amt, prices, self.turn, self.yr)

    # ------------------------------------------------------------------ kejadian
    def _event(self, pid, p, kind, prices, cpi, di, n, data=None):
        rng = self.srng(pid, kind)
        f = p["fin"]
        c = self.ctx[pid]
        fam = p["family"]
        when = f"bulan ke-{min(12, di * 12 // max(n, 1) + 1)}"
        if kind == "phk" and p["job"]:
            j = p["job"]
            gross = job_monthly_gross(p, prices)
            sev = 0.0 if j.get("usd") else P.SEVERANCE_MONTHS(j["years_in_job"]) * gross
            label = TRACK[j["track"]].label
            self._quit_job(pid, p, "PHK")
            p["status"] = "menganggur"
            f["kas"] += sev
            c["event_stress"] += 25
            self.log(pid, f"KENA PHK ({when}) dari {label}; pesangon {jt(sev)}.")
        elif kind == "banjir":
            h = next((x for x in f["rumah"] if x["id"] == data), None)
            if h:
                (pr_l, c_l), (_, c_b) = P.FLOOD["cost"]
                cost = (c_l if rng.random() < pr_l else c_b) * 1e6 * cpi
                f["kas"] -= cost
                if h["dihuni"]:
                    c["event_happy"] -= 5
                    c["event_stress"] += 5
                self.log(pid, f"Rumah #{h['id']} kebanjiran ({when}); biaya perbaikan {jt(cost)}.")
        elif kind == "sakit":
            cost = rng.uniform(*P.SICK["cost"]) * cpi
            own = cost * rng.uniform(*P.SICK["bpjs_share"])
            if p["spend"].get("asuransi_swasta"):
                own *= 0.3
            if is_student(p) or (p["status"] == "menganggur" and p["with_parents"]):
                p["family_paid_education"] += own   # ditanggung orang tua (dicatat sebagai bantuan keluarga)
                own_note = " (dibayar orang tua)"
            else:
                f["kas"] -= own
                own_note = ""
            c["sick_hit"] += 20
            c["event_stress"] += 10
            self.log(pid, f"Sakit berat ({when}); biaya total {jt(cost)}, ditanggung sendiri {jt(own)}{own_note} (sisanya BPJS).")
        elif kind == "burnout":
            months = rng.randint(3, 6)
            p["flags"]["burnout_until_day"] = di + months * 30
            c["event_stress"] -= 10
            c["sick_hit"] += 10
            msg = f"BURNOUT ({when}): tidak bisa bekerja {months} bulan."
            if p["job"] and not TRACK[p["job"]["track"]].pns and rng.random() < 0.5:
                self._quit_job(pid, p, "burnout")
                p["status"] = "menganggur"
                msg += " Kehilangan pekerjaan."
            self.log(pid, msg)
        elif kind == "pasangan":
            employed = rng.random() > P.PARTNER["p_unemployed"]
            income = P.PARTNER["income_median"] * self.eco["wage_index"] * math.exp(rng.gauss(0, P.PARTNER["income_sigma"]))
            name = P.partner_name_for(pid, rng.choice(P.PARTNER_NAMES))   # selalu NPC lawan jenis
            fam["partner"] = {"name": name, "employed": employed, "income": income if employed else 0.0,
                              "met_turn": self.turn}
            c["event_happy"] += 6
            self.log(pid, f"Bertemu pasangan: {name} ({'bekerja, penghasilan ' + jt(income) + '/bln' if employed else 'saat itu tidak bekerja'}).")
        elif kind == "anak":
            fam["children"].append(self.turn)
            cost = rng.uniform(*P.BIG_COSTS["lahir_bpjs"]) if p["job"] else rng.uniform(*P.BIG_COSTS["lahir_swasta"])
            if rng.random() < P.BIG_COSTS["p_caesar"]:
                cost = rng.uniform(*P.BIG_COSTS["caesar"]) * (0.2 if p["job"] else 1.0)
            cost *= cpi
            f["kas"] -= cost
            c["event_happy"] += 8
            c["event_stress"] += 5
            self.log(pid, f"Anak ke-{len(fam['children'])} lahir ({when}); biaya persalinan {jt(cost)}.")
        elif kind == "cerai":
            fam["married"] = False
            fam["partner"] = None
            for k in ("kas", "deposito", "usaha_nilai"):
                f[k] *= 0.5
            for a in f["units"]:
                f["units"][a] *= 0.5
            for s in f["sbn"]:
                s["amount"] *= 0.5
            for h in f["rumah"]:
                h["units"] *= 0.5
            for k in f["utang"]["kpr"]:
                k["balance"] *= 0.5
                k["monthly"] *= 0.5
            c["event_happy"] -= 20
            c["event_stress"] += 20
            self.log(pid, f"BERCERAI ({when}); harta bersama dibagi dua. Anak tetap ditanggung.")
        elif kind == "ortu":
            if rng.random() < 0.6:
                amt = rng.uniform(*P.PARENTS["monthly"]) * cpi
                fam["parents_need"] = {"type": "bulanan", "amount": amt}
                self.log(pid, f"Orang tua pensiun dan butuh bantuan rutin sekitar {jt(amt)}/bln (keputusan di laporan berikut).")
            else:
                bill = rng.uniform(*P.PARENTS["sick"]) * cpi
                fam["pending_parent_bill"] = bill
                self.log(pid, f"Orang tua sakit; ada tagihan pengobatan {jt(bill)} yang tidak ditanggung BPJS "
                              f"(keputusan di laporan berikut).")
        elif kind == "warisan":
            amt = rng.uniform(*P.INHERIT["amount"]) * cpi
            f["kas"] += amt
            self.log(pid, f"Menerima warisan {jt(amt)}.")
        elif kind == "tipu":
            liquid = max(0.0, f["kas"] + f["deposito"])
            loss = min(liquid * rng.uniform(*P.SCAM["loss"]), rng.uniform(*P.SCAM["cap"]) * cpi)
            f["kas"] -= loss
            c["event_stress"] += 10
            self.log(pid, f"Tertipu investasi bodong/penipuan online ({when}); rugi {jt(loss)}.")
        elif kind == "undian":
            amt = rng.uniform(*P.LOTTERY["amount"]) * cpi
            f["kas"] += amt
            self.log(pid, f"Menang undian/doorprize {jt(amt)}!")
        elif kind == "klien_hilang" and p["practice"]:
            p["practice"]["lost_client"] = True
            self.log(pid, f"Klien utama luar negeri berhenti ({when}); pendapatan freelance turun.")
        elif kind == "usaha_gagal" and p["business"]:
            loss = f["usaha_nilai"] * rng.uniform(*P.BUSINESS["fail_loss"])
            rest = f["usaha_nilai"] - loss
            f["kas"] += rest
            f["usaha_nilai"] = 0.0
            b = p["business"]
            p["business"] = None
            c["event_stress"] += 20
            self.log(pid, f"USAHA {b['bidang']} GAGAL & tutup ({when}); modal hilang {jt(loss)}.")
            if p["status"] == "usaha":
                p["status"] = "menganggur"

    # ------------------------------------------------------------------ 5. akhir tahun
    def year_end(self):
        prices = self.end_prices
        eco = self.eco
        infl = self.yr["inflation"]
        for pid, p in self.people.items():
            rng = self.srng(pid, "tahunan")
            c = self.ctx[pid]
            # pengalaman
            if p["job"] or p["status"] in ("internsip", "usaha"):
                p["pengalaman"] += c["months_worked"] / 12
                if p["job"] and p["job"]["track"].startswith("hk_"):
                    p["law_exp"] += c["months_worked"] / 12
            self._career_progress(pid, p, rng, infl, prices)
            self._study_progress(pid, p, rng)
            self._certs(pid, p, rng)
            # orang tua: kebutuhan bulanan yang diabaikan
            need = p["family"]["parents_need"]
            if need and need["type"] == "bulanan":
                if p["family"]["parents_support"] < need["amount"] * 0.5:
                    c["event_happy"] -= 6
                    c["event_stress"] += 4
            for k in p["fin"]["kendaraan"]:
                k["nilai"] *= 1 - P.BIG_COSTS["depresiasi_kendaraan"]
            if p["business"]:
                p["business"]["age"] += 1
                pr = p["business"].get("profit_rate", 0)
                if pr > 0.5:
                    p["fin"]["usaha_nilai"] *= 1 + min(pr, 2) * 0.3
            fam = p["family"]
            if fam["partner"] and fam["partner"]["employed"]:
                fam["partner"]["income"] *= 1 + infl + 0.01
                if rng.random() < 0.04 * P.LAYOFF_REGIME_MULT[self.yr["regime"]]:
                    fam["partner"]["employed"] = False
                    self.log(pid, f"Pasanganmu ({fam['partner']['name']}) kehilangan pekerjaan.")
            elif fam["partner"] and not fam["partner"]["employed"] and rng.random() < 0.3:
                fam["partner"]["employed"] = True
                fam["partner"]["income"] = P.PARTNER["income_median"] * eco["wage_index"] * math.exp(rng.gauss(0, 0.5))
            pt = fam["partner"]
            if pt and not pt["employed"]:
                pt["away"] = False
            if self._ldr_rule() and fam["married"] and pt and pt["employed"]:
                r = self.srng(pid, "mutasi")
                if pt.get("away"):
                    if r.random() < P.PARTNER_AWAY["p_pulang"]:
                        pt["away"] = False
                        self.log(pid, f"{pt['name']} kembali bekerja di kotamu; LDR selesai.")
                elif r.random() < P.PARTNER_AWAY["p_mutasi"]:
                    self._partner_apart(pid, p, f"{pt['name']} dimutasi/mendapat kerja di kota lain")
            p["flags"]["burnout_until_day"] = -1
            p["flags"]["magang"] = False
            F.cover_shortfall(p["fin"], prices, max(job_monthly_gross(p, prices), 3e6), self.turn,
                              lambda m, pid=pid: self.log(pid, m))
        for pid, p in self.people.items():
            for h in p["fin"]["rumah"]:
                if h.get("ready_turn", 0) == self.turn + 1:
                    self.log(pid, f"Properti #{h['id']} ({P.PROPERTY_TYPES[h['tipe']]['label']}) siap huni/serah terima "
                                  f"tahun depan." + (" Proyeknya sempat mangkrak bertahun-tahun." if h.get("mangkrak") else ""))
                    h["mangkrak"] = False
                elif h.get("mangkrak") and h.get("ready_turn", 0) > self.turn + 1 and not h.get("mangkrak_told"):
                    h["mangkrak_told"] = True
                    self.ctx[pid]["event_stress"] += 10
                    self.log(pid, f"Developer properti #{h['id']} bermasalah: proyek MANGKRAK, serah terima mundur ke "
                                  f"{P.START_YEAR + h['ready_turn']}. Cicilan KPR tetap jalan.")
        # perbandingan sosial: peringkat pendapatan
        ranked = sorted(self.people, key=lambda q: -self.people[q]["income_year"])
        for i, pid in enumerate(ranked):
            self.ctx[pid]["social_rank_bonus"] = 3 - i * 6 / 7
        for pid, p in self.people.items():
            c = self.ctx[pid]
            f = p["fin"]
            need = p["flags"].get("last_monthly_need") or 1
            c["emergency_ok"] = (f["kas"] + f["deposito"]) >= 3 * need
            c["defaulted"] = f["gagal_bayar_sampai"] >= self.turn
            debt_ratio = F.total_debt(f) / max(1, p["income_year"])
            c["money_stress"] = (8 if not c["emergency_ok"] else 0) + min(15, 5 * max(0, debt_ratio - 1)) + \
                                (15 if c["defaulted"] else 0)
            c["job_stress"] = job_stress(p)
            c["field_match"] = field_match(p)
            c["ppds"] = p["status"] == "studi" and p["study"].get("kind") == "ppds"
            agg = c.get("agg", {})
            c["crisis_months"] = min(12, sum(v for k, v in agg.items() if not k.startswith("Menjual")))
            c["comfort_happy"] = L.comfort_happiness(p) - (5 if c["crisis_months"] >= 3 else 0)
            c["comfort_stress"] = L.comfort_stress(p)
            c["comfort_health"] = L.health_effect(p, c["crisis_months"])
            c["soft_happy"] = self.turn >= self.st.get("rules", {}).get("bahagia_plafon_lunak_from_turn", 0)
            update_attributes(p, c)
            a = p["attr"]
            p["flags"]["stress_high_years"] = p["flags"]["stress_high_years"] + 1 if a["stres"] > 80 else 0
            if c["unemployed_months"] >= 11:
                p["unemployed_years"] += 1
            for label, cnt in c.get("agg", {}).items():
                c["events"].append(f"{label} ({cnt}x sepanjang tahun).")
            nw, v = F.net_worth(f, prices)
            real = nw / (self.yr["cpi_path"][-1] / eco["cpi_start"])
            p["history"].append({
                "turn": self.turn, "year": self.yr["year"], "age": p["age"], "status": p["status"],
                "pekerjaan": job_label(p), "gaji_bulanan": round(job_monthly_gross(p, prices)),
                "pendapatan_tahun": round(p["income_year"]), "pengeluaran_tahun": round(p["spend_year"]),
                "kekayaan_bersih": round(nw), "kekayaan_riil_2027": round(real),
                "aset": {k: round(x) for k, x in v.items()}, "utang": round(F.total_debt(f)),
                "atribut": {k: round(x, 1) for k, x in a.items()}, "keluarga": dict(
                    menikah=p["family"]["married"], anak=len(p["family"]["children"])),
                "peristiwa": c["events"] + c["apply_notes"],
            })
            p["events"] = c["events"]
            p["apply_notes"] = c["apply_notes"]
            p["last_income_year"], p["last_spend_year"] = p["income_year"], p["spend_year"]
            p["income_year"] = p["spend_year"] = 0.0
            p["last_spend_detail"] = p.pop("spend_detail", {})
            p["age"] += 1

    def _career_progress(self, pid, p, rng, infl, prices):
        j = p["job"]
        if not j or j["track"] not in TRACK:
            return
        t = TRACK[j["track"]]
        j["years_in_level"] += 1
        j["years_in_job"] += 1
        lv = t.levels[j["level"]]
        promoted = False
        if j["years_in_level"] >= lv.min_years and j["level"] + 1 < len(t.levels):
            nxt = t.levels[j["level"] + 1]
            ok = all(cert in p["certs"] for cert in nxt.req)
            if t.id == "hk_firma_top" and j["level"] + 1 == 3 and p["attr"]["jaringan"] < 60:
                ok = False
            a = p["attr"]
            perf = 1 + (a["skill_inti"] - expected_skill(j["level"])) / 40 + 0.01 * (p["time"]["kerja_utama"] - 60) \
                + 0.02 * p["lembur"]
            perf = max(0.3, min(1.5, perf))
            pr = lv.promo * (perf if not t.pns else min(perf, 1.1))
            if j["level"] + 2 == len(t.levels) and not t.pns:
                pr *= 0.5          # piramida: kursi puncak sangat sedikit
            if ok and rng.random() < pr:
                promoted = True
                scale = prices["usd"] * P.USD_WAGE_GROWTH ** self.turn if t.usd else self.eco["wage_index"]
                floor = nxt.lo * M.city_mult(t, j["city"]) * scale * 1e6
                if t.usd:
                    j["salary_usd"] = max(j["salary_usd"] * rng.uniform(1.15, 1.3), floor / prices["usd"])
                else:
                    j["salary"] = max(j["salary"] * rng.uniform(1.15, 1.30), floor)
                j["level"] += 1
                j["years_in_level"] = 0
                self.log(pid, f"NAIK JABATAN menjadi {nxt.name}.")
            elif not ok and j["years_in_level"] >= lv.min_years and nxt.req:
                miss = [cc for cc in nxt.req if cc not in p["certs"]]
                if miss:
                    self.log(pid, f"Belum bisa naik ke {nxt.name}: butuh sertifikat {', '.join(miss)}.")
        if not promoted:
            if t.usd:
                j["salary_usd"] *= 1 + rng.uniform(0, 0.02)
            elif t.pns:
                j["salary"] *= 1 + 0.8 * infl + 0.01 + (rng.uniform(0, 0.08) if rng.random() < 0.3 else 0)
            else:
                raise_ = infl + rng.uniform(0, 0.03) + (0.01 if p["attr"]["skill_inti"] > expected_skill(j["level"]) else 0)
                if self.yr["regime"] in ("resesi", "krisis"):
                    raise_ = min(raise_, infl * 0.5)
                if t.id.startswith("dkv_") and self.yr["ai_wave"] and p["time"]["belajar_skill"] < 10:
                    raise_ -= P.AI_WAVE["pay_cut"]
                cap = lv.hi * M.city_mult(t, j["city"]) * self.eco["wage_index"] * 1.15e6
                if j["salary"] > cap:
                    raise_ = min(raise_, infl)
                j["salary"] *= 1 + raise_

    def _study_progress(self, pid, p, rng):
        s = p["study"]
        c = self.ctx[pid]
        if p["flags"].pop("ppg_dalam_jabatan", False):
            if "ppg" not in p["certs"]:
                p["certs"].append("ppg")
            self.log(pid, "Selesai PPG Dalam Jabatan; memperoleh sertifikat 'ppg' (tunjangan profesi mulai berlaku).")
        if p["status"] in ("kuliah", "koas"):
            k = p["time"]["kerja_utama"]
            ipk_y = 2.3 + 0.018 * k - 0.006 * p["time"]["sampingan"] + rng.gauss(0, 0.15)
            p["ipk_hist"].append(max(2.0, min(4.0, ipk_y)))
            p["ipk"] = round(sum(p["ipk_hist"]) / len(p["ipk_hist"]), 2)
            if s.get("funded_left", 0) > 0:
                p["family_paid_education"] += P.UKT_PER_YEAR[p["major"]] * self.eco["cpi"]
                s["funded_left"] -= 1
            else:
                p["fin"]["kas"] -= P.UKT_PER_YEAR[p["major"]] * self.eco["cpi"]
                self.log(pid, "Biaya kuliah tahun ini dibayar sendiri (tanggungan orang tua sudah habis).")
            s["year"] += 1
            if p["major"] == "kedokteran" and s["year"] == 5 and p["status"] == "kuliah":
                p["status"] = "koas"
                self.log(pid, "Lulus S.Ked; mulai koas (pendidikan profesi dokter).")
            elif s["year"] > s["total"]:
                if k < 30 and not s["delayed"] and rng.random() < 0.5:
                    s["delayed"] = True
                    s["total"] += 1
                    self.log(pid, "Belum lulus tepat waktu (skripsi/tugas tertunda); tambah 1 tahun.")
                    return
                if p["major"] == "kedokteran":
                    delay = 0
                    while rng.random() > P.UKMPPD_PASS and delay < 12:
                        delay += 3
                    loc = p["flags"]["internsip_lokasi"]
                    sal = (rng.uniform(3.2, 3.5) if loc == "jawa" else rng.uniform(3.5, 6.5)) * 1e6 * self.eco["wage_index"]
                    p["status"] = "internsip"
                    p["flags"]["internsip_salary"] = sal * (12 - delay) / 12
                    p["city"] = "kota_menengah" if loc == "jawa" else "daerah"
                    p["housing"] = {"hunian": "kos_murah", "zona": "pinggiran"}
                    self.log(pid, f"Lulus profesi dokter; UKMPPD {'lulus percobaan pertama' if delay == 0 else f'baru lulus setelah {delay} bulan'}. "
                                  f"Internsip 1 tahun di {'Jawa' if loc == 'jawa' else 'luar Jawa'}, BBH {jt(sal)}/bln.")
                else:
                    p["status"] = "menganggur"
                    p["city"] = "kota_menengah"
                    p["housing"] = {"hunian": "dengan_ortu", "zona": "pinggiran"}
                    p["time"] = dict(DEFAULT_TIME_WORK)
                    self.log(pid, f"LULUS S1 dengan IPK {p['ipk']:.2f}. Untuk sementara pulang ke rumah orang tua.")
        elif p["status"] == "internsip":
            p["certs"].append("dokter")
            p["status"] = "menganggur"
            p["time"] = dict(DEFAULT_TIME_WORK)
            self.log(pid, "Internsip selesai: resmi menjadi dokter (STR). Bisa melamar kerja/praktik/PPDS.")
        elif p["status"] == "studi":
            if s.get("cost_per_year"):
                p["fin"]["kas"] -= s["cost_per_year"]
            if s["kind"] == "ppds" and s.get("jalur") == "universitas":
                p["fin"]["kas"] -= P.PPDS_COST_UNI * self.eco["cpi"]
            if s["kind"] == "ppds" and rng.random() < 0.03:
                p["status"] = "menganggur"
                self.log(pid, "Mundur dari PPDS (tekanan berat).")
                return
            s["years_left"] -= 1
            if s["years_left"] <= 0:
                cert = {"s2": "s2", "ppg": "ppg", "mkn": "mkn", "ppds": "spesialis"}[s["kind"]]
                if cert not in p["certs"]:
                    p["certs"].append(cert)
                if s["kind"] == "s2":
                    p["attr"]["skill_inti"] = min(100, p["attr"]["skill_inti"] + 10)
                if s["kind"] == "mkn":
                    p["flags"]["mkn_done_turn"] = self.turn
                p["status"] = "menganggur"
                self.log(pid, f"Selesai {s['kind'].upper()}; memperoleh sertifikat/gelar '{cert}'.")

    def _certs(self, pid, p, rng):
        fl = p["flags"]
        if fl.pop("upa_attempt", False):
            if rng.random() < P.ADVOKAT["upa_pass"] + (p["attr"]["skill_inti"] - 60) / 200:
                fl["upa"] = True
                self.log(pid, "LULUS Ujian Profesi Advokat (UPA).")
            else:
                self.log(pid, "Tidak lulus UPA tahun ini.")
        if fl.get("upa") and "advokat" not in p["certs"] and p["law_exp"] >= P.ADVOKAT["magang_years"]:
            p["certs"].append("advokat")
            self.log(pid, "Disumpah menjadi ADVOKAT.")
        if fl.pop("cpa_attempt", False):
            if p["pengalaman"] >= P.CPA["min_exp"] and rng.random() < P.CPA["pass"] + (p["attr"]["skill_inti"] - 60) / 200:
                p["certs"].append("cpa")
                self.log(pid, "LULUS sertifikasi CPA.")
            else:
                self.log(pid, "Belum lulus CPA (butuh pengalaman >=2 thn dan persiapan).")
        if "mkn" in p["certs"] and "notaris" not in p["certs"] and p["age"] >= P.MKN["min_age"] and \
                fl.get("mkn_done_turn") is not None and self.turn >= fl["mkn_done_turn"] + P.MKN["magang_years"]:
            p["certs"].append("notaris")
            self.log(pid, "Memenuhi syarat diangkat NOTARIS (bisa membuka kantor notaris).")
        if fl.pop("pppk_attempt", False):
            pr = 0.30 if "ppg" in p["certs"] else 0.15
            if p["job"] and p["job"]["track"] == "gr_honorer":
                pr += 0.05
            if rng.random() < pr:
                old = p["job"]
                p["job"] = {"track": "gr_pppk", "level": 0, "city": p["city"] if p["city"] in M.P.SALARY_CITY_MULT else "kota_menengah",
                            "salary": rng.uniform(3.2, 5.3) * 1e6 * self.eco["wage_index"],
                            "years_in_level": 0, "years_in_job": 0, "start_turn": self.turn + 1}
                p["status"] = "kerja"
                self.log(pid, "LOLOS seleksi PPPK guru! Mulai tahun depan sebagai guru PPPK." +
                         (" (meninggalkan status honorer)" if old else ""))
            else:
                self.log(pid, "Tidak lolos seleksi PPPK tahun ini.")


class _NullWriter:
    def writerow(self, row):
        pass


def step(st, decisions, run_dir):
    """Simulasikan satu giliran penuh. `decisions`: {pid: dict}."""
    y = Year(st, decisions)
    y.apply_decisions()
    y.job_market(0)
    y.schedule_events()
    if run_dir is None:
        y.run_days(_NullWriter())
    else:
        path = os.path.join(run_dir, "daily_wealth.csv")
        new = not os.path.exists(path)
        with open(path, "a", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            if new:
                w.writerow(DAILY_FIELDS)
            y.run_days(w)
    y.year_end()
    E.close_year(st["eco"], y.yr)
    st["turn"] += 1
    st["openings"] = M.generate_openings(st["eco"], st["turn"]) if st["turn"] < P.N_TURNS else []
    return y
