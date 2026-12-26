"""Orchestrates one turn (1 year) with a daily wealth simulation for everyone at once."""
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
from .careers import (TRACK, PRACTICE, TEACHER_ALLOWANCE_TRACKS, TEACHER_ALLOWANCE_NON_CIVIL,
                      TEACHER_ALLOWANCE_CIVIL_FRAC_BASE, eligible)
from .person import (new_person, normalize_decision, update_attributes, job_stress, is_student,
                     expected_skill, BUSINESS_FIELDS, DEFAULT_TIME_WORK)

DAILY_FIELDS = ["date", "pid", "net_worth", "net_worth_real", "cash_deposit", "investments", "property",
                "business", "jht", "debt"]

# Random-stream names were renamed to English, but the seed salt of the what-if fallback streams and the tie-break
# order of same-day events must stay as they were so recorded worlds replay identically. These two tables keep the
# original (Indonesian) stream names as seed salt and the original alphabetical order of event kinds.
_LEGACY_STREAM_SALT = {
    "buy": "beli", "career": "karier", "job_start": "mulai_kerja", "business": "usaha", "layoff": "phk",
    "illness": "sakit", "flood": "banjir", "burnout": "burnout", "partner": "pasangan", "child": "anak",
    "divorce": "cerai", "parents": "ortu", "inheritance": "warisan", "scam": "tipu", "lottery": "undian",
    "client_lost": "klien_hilang", "business_failed": "usaha_gagal", "yearly": "tahunan", "income": "gaji",
    "transfer": "mutasi",
}
_EVENT_TIE_ORDER = {k: i for i, k in enumerate(sorted(
    ("layoff", "illness", "flood", "burnout", "partner", "child", "divorce", "parents", "inheritance", "scam",
     "lottery", "client_lost", "business_failed"), key=lambda k: _LEGACY_STREAM_SALT[k]))}


# ======================================================================= state
# Draw recording for the what-if study (see Year.srng). None = normal mode.
TAPE = None
_METHODS = ("random", "randrange", "randint", "uniform", "gauss", "choice")


class _Rec:
    """Passes draws through to the original stream while recording (method, args, result)."""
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
    """Reuses recorded draws as long as method & arguments match; otherwise uses a fallback stream."""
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


def rp(x):
    return f"Rp{x / 1e6:,.1f} mn"


# ======================================================================= costs & income
def monthly_living_cost(p, cpi, prices=None, include_lumps=True):
    """Total routine living cost per month (all items + average homecoming/holiday), nominal rupiah."""
    hv = (lambda h: F.house_value(h, prices)) if prices else None
    return L.monthly_total(p, cpi, hv, include_lumps)


def school_cost_annual(p, turn, cpi):
    total = 0.0
    for birth in p["family"]["children"]:
        age = turn - birth
        if 6 <= age <= 17:
            if p["family"]["school"] == "private":
                total += P.BIG_COSTS["private_school_per_year"]
                if age in (6, 12, 15):
                    total += P.BIG_COSTS["private_school_entry_fee"]
            else:
                total += P.BIG_COSTS["public_school_per_year"]
    return total * cpi


def job_label(p):
    j = p["job"]
    if p["status"] == "student":
        s = p["study"]
        return f"{P.MAJOR_LABEL[p['major']]} student, year {s['year']}"
    if p["status"] == "clinical_rotation":
        return "Junior doctor (clinical rotation, koas)"
    if p["status"] == "grad_study":
        return {"masters": "Master's student", "teacher_cert": "Teacher certification (PPG) participant",
                "notary_masters": "Master of Notary Law (M.Kn) student",
                "residency": "Specialist resident (PPDS)"}.get(p["study"]["kind"], "Studying")
    if p["status"] == "internship":
        return "Intern doctor"
    if p["status"] == "self_employed":
        if p["practice"]:
            return PRACTICE[p["practice"]["kind"]]["label"]
        if p["business"]:
            return f"Self-employed ({p['business']['field']})"
    if j:
        t = TRACK[j["track"]]
        return f"{t.levels[j['level']].name} — {t.label} ({P.CITIES.get(j['city'], j['city'])})"
    return "Unemployed / job hunting"


def job_monthly_gross(p, prices):
    j = p["job"]
    if not j:
        return 0.0
    if j.get("usd"):
        return j["salary_usd"] * prices["usd"]
    g = j["salary"]
    if j["track"] in TEACHER_ALLOWANCE_TRACKS and "teacher_cert" in p["certs"]:
        if TRACK[j["track"]].civil:
            g += j["salary"] * TEACHER_ALLOWANCE_CIVIL_FRAC_BASE
        else:
            g += TEACHER_ALLOWANCE_NON_CIVIL * 1e6
    return g


def field_match(p):
    j = p["job"]
    if p["status"] == "self_employed":
        return True
    if j and j["track"] in TRACK:
        return p["major"] in TRACK[j["track"]].majors
    return p["status"] in ("internship",)


# ======================================================================= yearly step
class Year:
    """Context of one turn for everyone."""

    def __init__(self, st, decisions):
        self.st = st
        self.turn = st["turn"]
        self.eco = st["eco"]
        self.people = st["people"]
        self.yr = E.draw_year(self.eco, self.turn)
        if self.turn < (st.get("rules") or {}).get("online_loan_policy_from_turn", 0):
            self.yr["online_loan"] = P.ONLINE_LOAN_POLICY_START      # old runs: fixed online-loan rules
        F.ONLINE_LOAN_NOW["policy"] = self.yr.get("online_loan", P.ONLINE_LOAN_POLICY_START)
        self.decisions_raw = decisions
        self.nd = {}
        self.ctx = {pid: {"events": [], "event_stress": 0, "event_happy": 0, "sick_hit": 0, "months_worked": 0.0,
                          "unemployed_months": 0.0, "was_student": is_student(p), "moved_city": False,
                          "schedule": [], "apply_notes": []} for pid, p in self.people.items()}
        self.rng = {pid: random.Random(f"{st['seed']}-life-{pid}-{self.turn}") for pid in self.people}
        self._seed = st["seed"]
        self._srng = {}

    def srng(self, pid, kind):
        """Random stream for one kind of event/section. Normally this is the shared stream per person per year.
        The what-if study (engine/whatif.py) installs TAPE: the base replay records every draw per kind, then the
        scenarios reuse the draws of the same kind, so changing one decision does not shift other luck."""
        if TAPE is None:
            return self.rng[pid]
        key = (pid, self.turn, kind)
        if TAPE["mode"] == "record":
            return _Rec(self.rng[pid], TAPE["data"].setdefault(key, []))
        if (pid, kind) not in self._srng:
            salt = _LEGACY_STREAM_SALT.get(kind, kind)
            self._srng[(pid, kind)] = _Play(TAPE["data"].get(key, []),
                                            random.Random(f"{self._seed}-tape-{pid}-{self.turn}-{salt}"))
        return self._srng[(pid, kind)]

    AGG = (("Sold ", "Sold assets to cover cash shortfalls"),
           ("Used credit card", "Used credit card (interest 21%/yr)"),
           ("Forced to borrow from an online lender", "Forced to borrow from an online lender (pinjol) "
                                                      "(interest per that year's OJK rules)"))

    def log(self, pid, msg):
        # repeated messages (emergency asset sales, credit card, online loans) are summarized per year
        for prefix, label in self.AGG:
            if msg.startswith(prefix) and "to cover" in msg or (msg.startswith(prefix) and prefix != "Sold "):
                agg = self.ctx[pid].setdefault("agg", {})
                agg[label] = agg.get(label, 0) + 1
                return
        self.ctx[pid]["events"].append(msg)

    # ------------------------------------------------------------------ 1. start-of-year decisions
    def apply_decisions(self):
        visible = {pid: {o["id"] for o in M.visible_openings(p, self.st["openings"], limit=999)}
                   for pid, p in self.people.items()}
        prices = self.yr["start_prices"]
        for pid, p in self.people.items():
            errs = []
            d = normalize_decision(p, self.decisions_raw.get(pid, {}), visible[pid], errs)
            self.nd[pid] = d
            p["decision_errors"] = errs
            p["time"], p["overtime"] = d["time"], d["overtime"]
            p["lifestyle"], p["alloc"], p["emergency_months"] = d["lifestyle"], d["alloc"], d["emergency_months"]
            p["spend"] = d["spend"]
            if d["journal"]:
                p["journal"].append({"year": self.yr["year"], "age": p["age"], "text": d["journal"]})
            self._apply_finance(pid, p, d, prices)
            self._apply_career(pid, p, d)
            self._apply_life(pid, p, d)

    def _apply_finance(self, pid, p, d, prices):
        f = p["fin"]
        for asset, val in d["sell"].items():
            a = "btc" if asset == "bitcoin" else asset
            if a == "deposit":
                held = f["deposit"]
            elif a == "bonds":
                held = sum(s["amount"] for s in f["bonds"])
            else:
                held = f["units"][a] * prices[a]
            amt = held * val / 100 if val <= 100 else min(val, held)   # ≤100 = percent, >100 = rupiah
            got = F.sell(f, a, amt, prices)
            if got:
                self.log(pid, f"Sold {asset} worth {rp(got)}.")
        for hid in d["sell_house"]:
            h = next((x for x in f["houses"] if x["id"] == hid), None)
            if not h:
                p["decision_errors"].append(f"House id {hid} does not exist.")
                continue
            val = F.house_value(h, prices) * (1 - P.SELL_FEES)
            for k in list(f["debt"]["mortgage"]):
                if k.get("house_id") == hid:
                    val -= k["balance"]
                    f["debt"]["mortgage"].remove(k)
            f["houses"].remove(h)
            f["cash"] += val
            self.log(pid, f"House #{hid} sold; net proceeds after paying off the mortgage {rp(val)}.")
        for b in d["buy"]:
            self._buy_big(pid, p, b, prices)
        for hid in d["refinance"]:
            self._refinance(pid, p, hid)
        if d["renovate"]:
            self._renovate(pid, p, d["renovate"], prices)
        if d["personal_loan"] > 0:
            gross = job_monthly_gross(p, prices)
            if not p["job"] or f["default_until"] >= self.turn:
                p["decision_errors"].append("Personal loan (KTA) rejected: requires a steady job & a good credit history.")
            else:
                amt = min(d["personal_loan"], P.PERSONAL_LOAN["limit_x_salary"] * gross)
                f["debt"]["personal_loan"] += amt
                f["cash"] += amt
                p["flags"]["personal_loan_monthly"] = p["flags"].get("personal_loan_monthly", 0) + amt / 36
                self.log(pid, f"Took a personal loan (KTA) of {rp(amt)} (interest ~22%/yr).")

    def _refinance(self, pid, p, hid):
        f = p["fin"]
        k = next((x for x in f["debt"]["mortgage"] if x.get("house_id") == hid), None)
        if not k:
            p["decision_errors"].append(f"Refinancing: no mortgage for house #{hid}.")
            return
        if f["default_until"] >= self.turn:
            p["decision_errors"].append("Refinancing rejected: bad credit history.")
            return
        fee = k["balance"] * P.REFINANCE["fee"] + P.REFINANCE["admin"] * 1e6 * self.eco["cpi"]
        f["cash"] -= fee
        k["rate"] = self.yr["bi_rate"] + P.REFINANCE["fixed_spread"]
        k["floating_from"] = self.turn + P.REFINANCE["fixed_years"]
        k["monthly"] = F.annuity(k["balance"], k["rate"], max(1, k["years_left"]))
        self.log(pid, f"Refinanced / took over the mortgage on house #{hid}: fixed rate {k['rate'] * 100:.2f}% for "
                      f"{P.REFINANCE['fixed_years']} yrs, fee {rp(fee)}, new installment {rp(k['monthly'])}/month.")

    def _renovate(self, pid, p, r, prices):
        f = p["fin"]
        h = next((x for x in f["houses"] if x["id"] == r.get("house_id")), None)
        cost = float(r.get("cost") or 0)
        if not h or cost <= 0:
            p["decision_errors"].append("Renovation: invalid house_id/cost.")
            return
        f["cash"] -= cost
        h["units"] += cost * P.RENOVATION_VALUE_ADD / prices[h.get("index", "house")]
        self.ctx[pid]["event_happy"] += 3 if h.get("occupied") else 0
        self.log(pid, f"Renovated house #{h['id']} for {rp(cost)} (adds about {rp(cost * P.RENOVATION_VALUE_ADD)} of value).")
        F.cover_shortfall(f, prices, max(job_monthly_gross(p, prices), 3e6), self.turn, lambda m: self.log(pid, m))

    def _household_net_income(self, p, prices):
        gross = job_monthly_gross(p, prices)
        net, _, _ = F.net_salary_monthly(gross, p["family"]["married"], len(p["family"]["children"]),
                                         self.eco["tax_allowance_mult"])
        if p["practice"] or p["business"]:
            net += p["flags"].get("last_self_income", 0)
        pt = p["family"]["partner"]
        if p["family"]["married"] and pt and pt["employed"]:
            net += pt["income"] * 0.9
        return net

    # ---------------------------------------------------------------- property
    def property_price(self, type_, city, zone, condition, prices):
        """Current market price of a property (nominal). The property price index is already nominal (not times CPI)."""
        t = P.PROPERTY_TYPES[type_]
        ti = L.tier(city)
        zm = (P.ZONE_MULT_APT if t["index"] == "apartment" else P.ZONE_MULT)[zone][ti]
        if type_ == "house_subsidized":
            zm = 1.0
        price = t["price"][ti] * 1e6 * zm * prices[t["index"]]
        if condition == "second":
            price *= 1 - P.SECOND_DISCOUNT
        elif condition == "off_plan":
            price *= 1 - P.OFF_PLAN["discount"]
        return price

    def _buy_big(self, pid, p, b, prices):
        f = p["fin"]
        cpi = self.eco["cpi"]
        kind = b.get("kind")
        if kind in ("house", "apartment"):
            type_ = P.TYPE_ALIAS.get(b.get("type", "house_small"), b.get("type", "house_small"))
            if kind == "apartment" and not type_.startswith("apartment"):
                type_ = "apartment_studio"
            city = b.get("city") or (p["city"] if p["city"] in P.CITY_TIER and p["city"] != "yogyakarta"
                                     else "mid_city")
            zone = b.get("zone", "suburb")
            condition = b.get("condition", "new")
            if type_ not in P.PROPERTY_TYPES or city not in ("jakarta", "mid_city", "regional") \
                    or zone not in L.ZONES or condition not in ("new", "off_plan", "second"):
                p["decision_errors"].append("Property: unknown type/city/zone/condition.")
                return
            if type_ == "house_subsidized" and condition == "second":
                condition = "new"
            price = self.property_price(type_, city, zone, condition, prices)
            idx = P.PROPERTY_TYPES[type_]["index"]
            dp_pct = max(P.MORTGAGE["min_dp"] if type_ != "house_subsidized" else 0.01,
                         min(1.0, float(b.get("down_payment_percent", 20)) / 100))
            tenor = int(min(20, max(5, b.get("tenor", 20))))
            dp = price * dp_pct
            fee = price * P.BUY_FEES + (price * P.SECOND_RENOVATION if condition == "second" else 0)
            loan = price - dp
            hh_net = self._household_net_income(p, prices)
            sharia = bool(b.get("sharia"))
            if type_ == "house_subsidized":
                gross = job_monthly_gross(p, prices)
                cap = (P.FLPP["max_income_married"] if p["family"]["married"] else P.FLPP["max_income_single"]) * cpi
                if f["houses"] or gross > cap:
                    p["decision_errors"].append("Subsidized house rejected: income above the FLPP limit or you already own a house.")
                    return
                if self._flpp_rule() and (not b.get("occupy", True) or city != p["city"]):
                    p["decision_errors"].append("Subsidized house rejected: FLPP homes must be owner-occupied, so it must "
                                                "be bought with `occupy: true` in the city where you live now.")
                    return
                rate, floating = P.FLPP["rate"], None
            elif sharia:
                rate, floating = P.MORTGAGE_SHARIA["margin"], None
            else:
                rate, floating = P.MORTGAGE["fixed_rate"], self.turn + P.MORTGAGE["fixed_years"]
            monthly = F.annuity(loan, rate, tenor) if loan > 0 else 0
            if loan > 0:
                why = None
                if f["default_until"] >= self.turn:
                    why = "history of default"
                elif not (p["job"] or p["practice"] or p["business"]):
                    why = "no steady income"
                elif monthly + F.monthly_installments(f) > P.MORTGAGE["max_dti"] * max(hh_net, 1):
                    why = (f"installment {rp(monthly)}/month (+ other installments {rp(F.monthly_installments(f))}) exceeds 35% "
                           f"of net household income ({rp(hh_net)}/month)")
                if why:
                    p["decision_errors"].append(f"Mortgage (KPR) rejected by the bank: {why}.")
                    return
            liquid = (f["cash"] + f["deposit"] + f["units"]["fixed_income"] * prices["fixed_income"] +
                      f["units"]["stocks"] * prices["stocks"] + f["units"]["gold"] * prices["gold"])
            if dp + fee > liquid:
                p["decision_errors"].append(f"Property: down payment + fees {rp(dp + fee)} not affordable "
                                            f"(liquid funds {rp(liquid)}).")
                return
            f["cash"] -= dp + fee
            hid = p["next_house_id"]
            p["next_house_id"] += 1
            ready = self.turn
            rng = self.srng(pid, "buy")
            stalled = False
            if condition == "off_plan":
                ready = self.turn + rng.choice(P.OFF_PLAN["years"])
                if rng.random() < P.OFF_PLAN["p_late"][idx]:
                    ready += 1
                if rng.random() < P.OFF_PLAN["p_stalled"][idx]:
                    ready += rng.randint(*P.OFF_PLAN["delay"])
                    stalled = True
            h = {"id": hid, "type": type_, "city": city, "zone": zone, "condition": condition,
                 "units": price / prices[idx], "index": idx, "occupied": False, "purchase_price": price,
                 "ready_turn": ready, "stalled": stalled, "purchase_turn": self.turn}
            f["houses"].append(h)
            if loan > 0:
                f["debt"]["mortgage"].append({"balance": loan, "rate": rate, "monthly": monthly, "years_left": tenor,
                                              "floating_from": floating, "house_id": hid, "sharia": sharia})
            h["rent_out"] = not b.get("occupy", True)
            if b.get("occupy", True) and city == p["city"] and ready <= self.turn:
                p["flags"]["prev_dwelling"] = p["housing"].get("dwelling")
                p["housing"] = {"dwelling": "own_home", "zone": zone}
            label = P.PROPERTY_TYPES[type_]["label"]
            extra = f"; handover {P.START_YEAR + ready}" if ready > self.turn else ""
            self.log(pid, f"Bought a {label} ({condition}, {zone}) in {P.CITIES[city]} for {rp(price)} "
                          f"(down payment {dp_pct * 100:.0f}%, installment {rp(monthly)}/month"
                          f"{', sharia mortgage' if sharia else ''}{extra}).")
            F.cover_shortfall(f, prices, max(job_monthly_gross(p, prices), 3e6), self.turn, lambda m: self.log(pid, m))
        elif kind in ("motorcycle", "car"):
            price = P.BIG_COSTS[kind] * cpi
            if b.get("credit"):
                dp = price * P.CAR_LOAN["min_dp"]
                loan = price - dp
                monthly = F.annuity(loan, P.CAR_LOAN["rate"], P.CAR_LOAN["tenor"])
                if f["default_until"] >= self.turn or monthly + F.monthly_installments(f) > 0.35 * max(
                        self._household_net_income(p, prices), 1):
                    p["decision_errors"].append(f"Loan for {kind} rejected.")
                    return
                f["cash"] -= dp
                f["debt"]["vehicles"].append({"balance": loan, "rate": P.CAR_LOAN["rate"], "monthly": monthly,
                                              "years_left": P.CAR_LOAN["tenor"], "floating_from": None})
            else:
                f["cash"] -= price
            f["vehicles"].append({"kind": kind, "value": price})
            self.log(pid, f"Bought a {kind} for {rp(price)}{' on credit' if b.get('credit') else ''}.")
            F.cover_shortfall(f, prices, max(job_monthly_gross(p, prices), 3e6), self.turn, lambda m: self.log(pid, m))
        else:
            p["decision_errors"].append(f"Unknown purchase '{kind}'.")

    def _quit_job(self, pid, p, reason):
        if p["job"]:
            self.log(pid, f"Left job ({reason}).")
            if p["fin"]["jht"] > 0:
                p["fin"]["cash"] += p["fin"]["jht"]
                self.log(pid, f"JHT balance of {rp(p['fin']['jht'])} withdrawn.")
                p["fin"]["jht"] = 0.0
        p["job"] = None

    def _apply_career(self, pid, p, d):
        rng = self.srng(pid, "career")
        f = p["fin"]
        cpi = self.eco["cpi"]
        if d.get("change_major"):
            new = d["change_major"]
            self.log(pid, f"Changed major to {P.MAJOR_LABEL[new]}; university restarts from year one "
                          f"(extra cost paid yourself).")
            p["major"] = new
            total = P.STUDY_YEARS.get(new, P.DEFAULT_STUDY_YEARS)
            p["study"] = {"kind": "bachelor", "year": 1, "total": total, "funded_left": total - 1, "delayed": False,
                          "self_pay_years": 1}
            p["gpa_hist"] = []
        if d["resign"] and p["job"]:
            self._quit_job(pid, p, "resigned")
            p["status"] = "unemployed"
        if d["close_business"] and (p["business"] or p["practice"]):
            if p["business"]:
                rec = f["business_value"] * 0.5
                f["cash"] += rec
                f["business_value"] = 0.0
                self.log(pid, f"Closed the business; business assets sold for {rp(rec)}.")
            p["business"], p["practice"] = None, None
            if p["status"] == "self_employed":
                p["status"] = "unemployed"
        # student internship
        if d["internship"] and p["status"] == "student" and p["study"]["year"] >= 3:
            pr = 0.45 + 0.25 * ((p["gpa"] or 3.0) - 3.0) + p["attr"]["networking"] / 200
            if rng.random() < pr:
                p["flags"]["internship"] = True
                self.log(pid, "Accepted for a 3-month internship (semester break).")
            else:
                self.log(pid, "Internship application not accepted.")
        # further study
        s = d["study"]
        if s:
            self._start_study(pid, p, s, rng, cpi)
        # business
        if d["business"]:
            self._start_business(pid, p, d["business"], rng)

    def _start_study(self, pid, p, s, rng, cpi):
        f = p["fin"]
        err = p["decision_errors"]
        if is_student(p) and s not in ("advocate",):
            err.append("Currently studying; further study cannot start yet.")
            return
        if s == "advocate":
            if p["major"] != "law":
                err.append("PKPA/UPA is only for law graduates.")
                return
            if p["status"] == "student" and p["study"]["year"] < p["study"]["total"]:
                err.append("PKPA/UPA is only possible after/close to graduating (final year).")
                return
            f["cash"] -= P.ADVOCATE["cost"] * cpi
            p["flags"]["upa_attempt"] = True
            self.log(pid, "Took the advocate training (PKPA) and registered for the Advocate Professional Exam (UPA).")
        elif s == "cpa":
            if p["major"] != "accounting" and "masters" not in p["certs"]:
                err.append("The CPA exam is meant for accounting graduates.")
                return
            f["cash"] -= P.CPA["cost"] * cpi
            p["flags"]["cpa_attempt"] = True
            self.log(pid, "Registered for the CPA certification exam.")
        elif s == "pppk_selection":
            if p["major"] != "education" and "teacher_cert" not in p["certs"]:
                err.append("The PPPK teacher selection requires an education background/PPG.")
                return
            p["flags"]["pppk_attempt"] = True
            self.log(pid, "Registered for the PPPK teacher selection.")
        elif s in ("masters", "notary_masters", "teacher_cert", "residency_university", "residency_hospital"):
            kind = {"residency_university": "residency", "residency_hospital": "residency"}.get(s, s)
            if kind == "residency":
                if "doctor" not in p["certs"]:
                    err.append("Specialist residency (PPDS) requires doctor status (internship completed).")
                    return
                path = "university" if s == "residency_university" else "hospital"
                pr = P.RESIDENCY_ACCEPT[path] * max(0.5, min(1.3, 1 + (p["attr"]["core_skill"] - 60) / 60))
                if rng.random() >= pr:
                    self.log(pid, f"Not accepted in the PPDS selection ({path} track). You can try again next year.")
                    return
                years = rng.randint(*P.RESIDENCY_YEARS)
                self._quit_job(pid, p, "entering PPDS")
                p["status"] = "grad_study"
                p["study"] = {"kind": "residency", "path": path, "years_left": years, "total": years}
                if path == "hospital":
                    p["study"]["stipend"] = rng.uniform(*P.RESIDENCY_STIPEND_HOSPITAL) * self.eco["wage_index"]
                self.log(pid, f"ACCEPTED into specialist residency (PPDS), {path} track! Study length {years} years.")
                return
            if kind == "teacher_cert":
                if p["major"] != "education" and p["status"] == "student":
                    err.append("PPG comes after the bachelor's degree.")
                    return
                pr = P.TEACHER_CERT_SELECT + 0.15 * ((p["gpa"] or 3.0) - 3.2)
                if rng.random() >= pr:
                    self.log(pid, "Not accepted in the PPG selection this year.")
                    return
                if p["job"] and TRACK[p["job"]["track"]].id in ("teacher_civil", "teacher_pppk", "teacher_private"):
                    # teachers already teaching take in-service PPG: keep working, certificate at year end
                    p["flags"]["teacher_cert_in_service"] = True
                    self.log(pid, "Accepted into in-service PPG (paid by the state), 1 year while still teaching.")
                    return
                self._quit_job(pid, p, "full-time PPG") if p["job"] and TRACK[p["job"]["track"]].id != "teacher_honorary" else None
                p["status"] = "grad_study"
                p["study"] = {"kind": "teacher_cert", "years_left": 1, "total": 1}
                self.log(pid, "Accepted into PPG (paid by the state), 1 year.")
                return
            if kind == "notary_masters" and p["major"] != "law":
                err.append("M.Kn requires a law bachelor's degree.")
                return
            cost = (P.NOTARY_MASTERS["cost"] if kind == "notary_masters" else rng.uniform(*P.MASTERS["cost"])) * cpi
            lpdp = False
            if kind == "masters" and (p["gpa"] or 0) >= P.MASTERS["lpdp_min_gpa"] and p["attr"]["english"] >= P.MASTERS["lpdp_min_eng"]:
                lpdp = rng.random() < P.MASTERS["lpdp_p"]
            name = {"masters": "master's", "notary_masters": "M.Kn"}[kind]
            self._quit_job(pid, p, f"{name} studies")
            p["status"] = "grad_study"
            years = P.NOTARY_MASTERS["years"] if kind == "notary_masters" else P.MASTERS["years"]
            p["study"] = {"kind": kind, "years_left": years, "total": years, "lpdp": lpdp,
                          "cost_per_year": 0 if lpdp else cost / years}
            self.log(pid, f"Started a {years}-year {name} degree" +
                     (" with an LPDP scholarship (tuition + living allowance)." if lpdp else f", total cost {rp(cost)}."))

    def _start_business(self, pid, p, u, rng):
        f = p["fin"]
        err = p["decision_errors"]
        if is_student(p):
            err.append("A full business is not possible while studying; use 'side_work' points.")
            return
        if u.get("kind") == "practice":
            kind = u.get("type")
            if kind not in PRACTICE:
                err.append(f"Unknown practice type '{kind}'.")
                return
            if PRACTICE[kind].get("majors") and p["major"] not in PRACTICE[kind]["majors"]:
                err.append(f"Practice {kind} does not match your major.")
                return
            for c in PRACTICE[kind]["req"]:
                if c not in p["certs"] and not (kind == "notary" and "notary" in p["certs"]):
                    err.append(f"Practice {kind} requires certificate {c}.")
                    return
            if kind == "notary" and "notary" not in p["certs"]:
                err.append("A notary needs an M.Kn + 2-year apprenticeship + age >=27 (certificate 'notary').")
                return
            self._quit_job(pid, p, "opening a full-time practice/freelance")
            p["practice"] = {"kind": kind, "start_turn": self.turn}
            p["business"] = None
            p["status"] = "self_employed"
            self.log(pid, f"Started full-time: {PRACTICE[kind]['label']}.")
            return
        field = u.get("field")
        if field not in BUSINESS_FIELDS:
            err.append(f"Unknown business field '{field}'.")
            return
        req = BUSINESS_FIELDS[field].get("req")
        if req and req not in p["certs"]:
            err.append(f"Business {field} requires certificate {req}.")
            return
        prices = self.yr["start_prices"]
        capital = float(u.get("capital", 0))
        avail = (f["cash"] + f["deposit"] + f["units"]["fixed_income"] * prices["fixed_income"]
                 + f["units"]["stocks"] * prices["stocks"]
                 + f["units"]["gold"] * prices["gold"] + f["units"]["btc"] * prices["btc"])
        if capital < 10e6 or capital > avail:
            err.append(f"Business capital must be between Rp10 mn and your liquid assets ({rp(avail)}).")
            return
        f["cash"] -= capital
        F.cover_shortfall(f, prices, 3e6, self.turn, lambda m: self.log(pid, m))
        full = bool(u.get("full_time", False))
        if full:
            self._quit_job(pid, p, "focusing on the business")
            p["status"] = "self_employed"
        p["business"] = {"field": field, "capital": capital, "age": 0, "full": full,
                         "match": BUSINESS_FIELDS[field]["major"] == p["major"],
                         "desc": str(u.get("description", ""))[:200]}
        f["business_value"] = capital
        self.log(pid, f"Started a business ({field}) with capital {rp(capital)} ({'full-time' if full else 'on the side'}).")

    def _apply_life(self, pid, p, d):
        fam = p["family"]
        f = p["fin"]
        cpi = self.eco["cpi"]
        fam["parents_support"] = d["parent_support"]
        if fam["pending_parent_bill"] > 0:
            if d["pay_parent_bill"]:
                f["cash"] -= fam["pending_parent_bill"]
                self.log(pid, f"Paid parents' medical bill of {rp(fam['pending_parent_bill'])}.")
                self.ctx[pid]["event_happy"] += 3
                F.cover_shortfall(f, self.yr["start_prices"], 3e6, self.turn, lambda m: self.log(pid, m))
            else:
                self.log(pid, "Did not cover parents' medical bill (paid by siblings/BPJS); family relations are strained.")
                self.ctx[pid]["event_happy"] -= 10
                self.ctx[pid]["event_stress"] += 5
            fam["pending_parent_bill"] = 0.0
        if d["marry"] and fam["partner"] and not fam["married"]:
            total = P.BIG_COSTS["wedding"][d["marry"]] * cpi
            # shared with the partner's family & partly covered by guests' gifts [ASSUMPTION]
            cost = total * P.WEDDING_OWN_SHARE
            liquid = sum(v for a, v in F.asset_values(f, self.yr["start_prices"]).items()
                         if a == "cash" or a in F.LIQUID_ORDER)
            if liquid < cost:
                p["decision_errors"].append(
                    f"Wedding ({d['marry']}) postponed: your share is {rp(cost)} (of a total {rp(total)}), "
                    f"your liquid assets are only {rp(liquid)}. Save first or choose a simpler reception.")
            else:
                f["cash"] -= cost
                fam["married"] = True
                fam["partner"]["married_turn"] = self.turn
                self.log(pid, f"MARRIED {fam['partner']['name']} ({d['marry']} reception, total {rp(total)}, "
                              f"your share {rp(cost)}).")
                self.ctx[pid]["event_happy"] += 10
                F.cover_shortfall(f, self.yr["start_prices"], 3e6, self.turn, lambda m: self.log(pid, m))
        elif d["marry"] and not fam["partner"]:
            p["decision_errors"].append("You do not have a partner to marry yet.")
        p["flags"]["try_for_child"] = d["try_for_child"] and fam["married"]
        p["flags"]["partner_job_elsewhere"] = d.get("partner_job_elsewhere", "together")
        p["flags"]["seek_partner"] = d["seek_partner"]
        if d["city"] and not p["job"] and not is_student(p):
            if d["city"] != p["city"]:
                self.ctx[pid]["moved_city"] = p["city"] not in ("yogyakarta",)
                p["city"] = d["city"]
        if d["housing"]:
            prev = p["flags"].pop("prev_dwelling", None)
            if prev is not None and d["housing"].get("dwelling") in (prev, None):
                d["housing"] = {}        # just bought & occupied: the old template does not cancel the move into your own home
            p["housing"].update(d["housing"])
        notes = []
        L.resolve_housing(p, notes)
        for nt in notes:
            (p["decision_errors"].append if "automatically" in nt else (lambda m: self.log(pid, m)))(nt)

    # ------------------------------------------------------------------ 2. job market
    def _start_job(self, pid, p, o, day_idx=0):
        rng = self.srng(pid, "job_start")
        t = TRACK[o["track"]]
        sal = M.offer_salary(o, p, rng)
        old_city = p["city"]
        if p["job"]:
            self._quit_job(pid, p, "changing jobs")
        if p["business"] and p["business"]["full"]:
            p["business"]["full"] = False
        p["practice"] = None
        p["job"] = {"track": t.id, "level": o["level"], "city": o["city"], "salary": sal,
                    "years_in_level": 0, "years_in_job": 0, "start_turn": self.turn}
        if t.usd:
            p["job"]["usd"] = True
            p["job"]["salary_usd"] = sal / self.yr["start_prices"]["usd"]
        p["status"] = "employed"
        if t.id != "it_remote":
            if old_city not in (o["city"], "yogyakarta"):
                self.ctx[pid]["moved_city"] = True
                pt = p["family"]["partner"]
                if self._ldr_rule() and p["family"]["married"] and pt and pt["employed"] and not pt.get("away"):
                    self._partner_apart(pid, p, f"You moved for work to {P.CITIES.get(o['city'], o['city'])}")
            p["city"] = o["city"]
            notes = []
            L.resolve_housing(p, notes)
            for nt in notes:
                self.log(pid, nt)
        when = "start of year" if day_idx == 0 else f"month {day_idx // 30 + 1}"
        self.log(pid, f"HIRED ({when}): {t.levels[o['level']].name} at {t.label}, "
                      f"{P.CITIES.get(o['city'], o['city'])}, salary {rp(sal)}/month.")

    def job_market(self, day_idx=0):
        if day_idx == 0:
            apps = {pid: self.nd[pid]["apply"] for pid, p in self.people.items()
                    if self.nd[pid]["apply"] and not is_student(p) and p["status"] != "internship"}
            openings = self.st["openings"]
        else:
            round_no = 2 if day_idx < 200 else 3
            openings = M.generate_openings(self.eco, self.turn, round_no)
            apps = {}
            for pid, p in self.people.items():
                if p["status"] == "unemployed" and p["auto_search"] and not is_student(p):
                    vis = M.visible_openings(p, openings, limit=999)
                    # people with a family / an occupied own home do not move city automatically
                    rooted = p["family"]["married"] or any(h.get("occupied") for h in p["fin"]["houses"])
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
            tag = "Start-of-year applications" if day_idx == 0 else "Automatic job search (mid-year)"
            self.ctx[pid]["apply_notes"].append(f"{tag}: " + "; ".join(notes[pid]))
            if o:
                self._start_job(pid, p, o, day_idx)
            elif day_idx == 0:
                self.log(pid, "None of the start-of-year applications succeeded.")

    # ------------------------------------------------------------------ 3. event schedule
    def schedule_events(self):
        n = len(self.yr["days"])
        regime = self.yr["regime"]
        for pid, p in self.people.items():
            rng = self.srng(pid, "business")
            sch = self.ctx[pid]["schedule"]
            j = p["job"]
            if j and j["track"] in TRACK and not TRACK[j["track"]].civil:
                t = TRACK[j["track"]]
                pr = t.levels[j["level"]].layoff * P.LAYOFF_REGIME_MULT[regime]
                if t.id.startswith("ce_") and self.yr["infra_budget_cut"]:
                    pr *= 1.5
                if t.id.startswith("vcd_") and self.yr["ai_wave"]:
                    pr *= 1.3
                if t.employer == "startup" and regime != "normal":
                    pr *= 1.5
                if p["attr"]["core_skill"] < expected_skill(j["level"]) - 15:
                    pr *= 1.3
                if j.get("start_turn") == self.turn:
                    pr *= 0.5
                r = self.srng(pid, "layoff")
                if r.random() < pr:
                    sch.append((r.randrange(30, n), "layoff", None))
            age = p["age"]
            ps = P.SICK["p_30"] if age >= 30 else P.SICK["p_lt30"]
            if p["attr"]["health"] < 50:
                ps *= 3
            r = self.srng(pid, "illness")
            if r.random() < ps:
                sch.append((r.randrange(n), "illness", None))
            r = self.srng(pid, "flood")
            for h in p["fin"]["houses"]:
                if h.get("index", "house") == "house" and r.random() < P.FLOOD[h["city"]][h.get("zone", "suburb")] \
                        * h.setdefault("flood_risk", r.choice((0.3, 1.0, 1.0, 2.5))):
                    sch.append((r.randrange(n), "flood", h["id"]))
            r = self.srng(pid, "burnout")
            if p["flags"]["stress_high_years"] >= 2 and r.random() < 0.5:
                sch.append((r.randrange(n), "burnout", None))
            fam = p["family"]
            if p["flags"].get("seek_partner") and not fam["partner"] and \
                    p["time"]["rest_family"] + p["time"]["networking"] >= 10 and age >= 20:
                r = self.srng(pid, "partner")
                if r.random() < P.PARTNER["p_meet"]:
                    sch.append((r.randrange(n), "partner", None))
            r = self.srng(pid, "child")
            if p["flags"].get("try_for_child") and r.random() < P.P_CHILD:
                sch.append((r.randrange(n), "child", None))
            r = self.srng(pid, "divorce")
            away = bool(fam["married"] and fam["partner"] and fam["partner"].get("away"))
            if away:
                self.ctx[pid]["event_stress"] += P.PARTNER_AWAY["stress"]
                self.ctx[pid]["event_happy"] += P.PARTNER_AWAY["happiness"]
            if fam["married"] and r.random() < P.P_DIVORCE + (0.03 if p["attr"]["stress"] > 70 else 0) \
                    + (P.PARTNER_AWAY["divorce_add"] if away else 0):
                sch.append((r.randrange(n), "divorce", None))
            r = self.srng(pid, "parents")
            if age >= P.PARENTS["min_age"] and not fam["parents_need"] and r.random() < P.PARENTS["p_need"]:
                sch.append((r.randrange(n), "parents", None))
            r = self.srng(pid, "inheritance")
            if age >= P.INHERIT["min_age"] and r.random() < P.INHERIT["p"]:
                sch.append((r.randrange(n), "inheritance", None))
            risky = p["alloc"].get("bitcoin", 0) + p["alloc"].get("stocks", 0)
            r = self.srng(pid, "scam")
            if r.random() < P.SCAM["p"] * (1.5 if risky >= 50 else 1.0) and not is_student(p):
                sch.append((r.randrange(n), "scam", None))
            r = self.srng(pid, "lottery")
            if r.random() < P.LOTTERY["p"]:
                sch.append((r.randrange(n), "lottery", None))
            if p["practice"] and PRACTICE[p["practice"]["kind"]].get("p_lose") and \
                    self.srng(pid, "client_lost").random() < PRACTICE[p["practice"]["kind"]]["p_lose"]:
                sch.append((self.srng(pid, "client_lost").randrange(n), "client_lost", None))
            # business: decide survival/failure this year & profit
            b = p["business"]
            if b:
                bp = P.BUSINESS
                surv = bp["survive"][min(b["age"], 2)]
                surv += bp["network_bonus"] if p["attr"]["networking"] >= 60 else 0
                surv += 0.05 if b["match"] else 0
                surv += 0.05 if b["full"] else (-0.10 if p["time"]["side_work"] < 15 else 0)
                surv -= {"normal": 0, "stress": 0.05, "recession": 0.12, "crisis": 0.25}[regime]
                if rng.random() > surv:
                    sch.append((rng.randrange(30, n), "business_failed", None))
                r = bp["profit_mean"] * (bp["major_match_mult"] if b["match"] else 1) + rng.gauss(0, bp["profit_sd"])
                if rng.random() < bp["p_boom"]:
                    r = abs(r) * bp["boom_mult"] + 0.5
                    self.log(pid, "Your business took off this year (customers surged).")
                scale = 1.0 if b["full"] else max(0.25, min(1.0, p["time"]["side_work"] / 25))
                b["profit_rate"] = r * scale
            # practice: yearly factor
            if p["practice"]:
                pr_ = PRACTICE[p["practice"]["kind"]]
                p["practice"]["year_factor"] = math.exp(rng.gauss(0, pr_["sigma"]) - pr_["sigma"] ** 2 / 2)
                p["practice"]["lost_client"] = False
            # same-day events keep their original order (see _EVENT_TIE_ORDER)
            sch.sort(key=lambda e: (e[0], _EVENT_TIE_ORDER[e[1]], e[2]))

    # ------------------------------------------------------------------ 4. daily loop
    def run_days(self, writer):
        if getattr(writer, "month_end_only", False):
            return self._run_days_fast(writer)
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
                if f["cash"] < 0:
                    F.cover_shortfall(f, prices, max(job_monthly_gross(p, prices), 3e6), self.turn,
                                      lambda m, pid=pid: self.log(pid, m))
                nw, v = F.net_worth(f, prices)
                real = nw / (cpi / self.eco["cpi_start"])
                writer.writerow([day.isoformat(), pid, round(nw), round(real), round(v["cash"] + v["deposit"]),
                                 round(v["bonds"] + v["fixed_income"] + v["stocks"] + v["gold"] + v["btc"]),
                                 round(v["property"] + v["vehicles"]), round(v["business"]), round(v["jht"]),
                                 round(F.total_debt(f))])
                if p["job"] or p["status"] in ("internship",) or (p["status"] == "self_employed"):
                    c["months_worked"] += 12 / n
                elif p["status"] == "unemployed":
                    c["unemployed_months"] += 12 / n
            if day.day == 25:
                month_idx += 1
            prev_prices = prices
        self.end_prices = prev_prices

    def _run_days_fast(self, writer):
        """Same arithmetic as run_days (identical results, bit for bit), but net worth is only valued on the last day
        of each month: writer.month_end(day, pid, real). Quiet stretches, where only daily interest accrues, run in
        tight loops. Used by the million-life Monte Carlo (engine/mc_million.py --verify checks it)."""
        days = self.yr["days"]
        n = len(days)
        stops = [di for di, day in enumerate(days)
                 if day.day in (1, 25) or di in (120, 240) or di + 1 == n or days[di + 1].day == 1]
        month_idx = nxt = 0
        for di in stops:
            if nxt < di:
                for pid, p in self.people.items():
                    sch = self.ctx[pid]["schedule"]
                    a = nxt
                    while sch and a <= sch[0][0] < di:
                        e = sch[0][0]
                        self._accrue_quiet(p, self.ctx[pid], e - a)
                        self._one_day(pid, p, e, month_idx, None)
                        a = e + 1
                    self._accrue_quiet(p, self.ctx[pid], di - a)
            if di in (120, 240):
                self.job_market(di)
            for pid, p in self.people.items():
                self._one_day(pid, p, di, month_idx, writer)
            if days[di].day == 25:
                month_idx += 1
            nxt = di + 1
        self.end_prices = {a: self.yr["path"][a][-1] for a in E.ASSETS}

    def _accrue_quiet(self, p, c, k):
        """k days with nothing but interest (F.accrue_daily) and the month counters. Cash is never negative here."""
        if k <= 0:
            return
        yr, f = self.yr, p["fin"]
        u = f["debt"]
        n = len(yr["days"])
        d = 1.0 / n
        ks = range(k)
        x = f["cash"]
        if x > 0:
            r = P.SAVINGS_RATE
            for _ in ks:
                x += x * r * d
            f["cash"] = x
        x = f["deposit"]
        if x:
            r, keep = yr["deposit_rate"], 1 - P.DEPOSIT_TAX
            for _ in ks:
                x += x * r * keep * d
            f["deposit"] = x
        for key, r in (("personal_loan", P.PERSONAL_LOAN["rate"]), ("cc", P.CC["rate"])):
            x = u[key]
            if x:
                for _ in ks:
                    x += x * r * d
                u[key] = x
        x = u["online_loan"]
        if x:
            r = 1 + P.ONLINE_LOAN_POLICY[yr.get("online_loan", P.ONLINE_LOAN_POLICY_START)]["rate"] * d
            cap = u.get("online_loan_max", 0.0)
            for _ in ks:
                x = min(x * r, max(cap, x))
            u["online_loan"] = x
        key = ("months_worked" if p["job"] or p["status"] in ("internship", "self_employed") else
               "unemployed_months" if p["status"] == "unemployed" else None)
        if key:
            x, s = c[key], 12 / n
            for _ in ks:
                x += s
            c[key] = x

    def _one_day(self, pid, p, di, month_idx, writer):
        """One person's full day, in the same order as run_days."""
        yr, c, f = self.yr, self.ctx[pid], p["fin"]
        days, path, cpi = yr["days"], yr["path"], yr["cpi_path"][di]
        n, dom = len(days), days[di].day
        prices = {a: path[a][di] for a in E.ASSETS}
        sch = c["schedule"]
        while sch and sch[0][0] == di:
            _, kind, data = sch.pop(0)
            self._event(pid, p, kind, prices, cpi, di, n, data)
        if dom == 1:
            self._monthly_costs(pid, p, prices, cpi, month_idx)
        if dom == 25:
            self._monthly_income(pid, p, prices, cpi, month_idx)
            self._invest_surplus(pid, p, prices, cpi)
        F.accrue_daily(f, yr, di, n)
        if f["cash"] < 0:
            F.cover_shortfall(f, prices, max(job_monthly_gross(p, prices), 3e6), self.turn,
                              lambda m: self.log(pid, m))
        if writer is not None and (di + 1 == n or days[di + 1].day == 1):
            writer.month_end(days[di], pid, F.net_worth(f, prices)[0] / (cpi / self.eco["cpi_start"]))
        if p["job"] or p["status"] in ("internship", "self_employed"):
            c["months_worked"] += 12 / n
        elif p["status"] == "unemployed":
            c["unemployed_months"] += 12 / n

    def _ldr_rule(self):
        return self.turn >= (self.st.get("rules") or {}).get("partner_away_from_turn", 0)

    def _partner_apart(self, pid, p, why):
        """An employed partner and the family would live in different cities: follow `partner_job_elsewhere`."""
        pt = p["family"]["partner"]
        if p["flags"].get("partner_job_elsewhere", "together") == "ldr":
            pt["away"] = True
            self.log(pid, f"{why}; you chose a long-distance relationship: {pt['name']} keeps working in another city "
                          f"(commuting & second-home costs, more stress).")
        else:
            pt["employed"], pt["income"], pt["away"] = False, 0.0, False
            self.log(pid, f"{why}; to keep living together, {pt['name']} gave up their job.")

    def _flpp_rule(self):
        return self.turn >= self.st.get("rules", {}).get("flpp_must_occupy_from_turn", 0)

    def _flpp_mortgage(self, p, h):
        return next((k for k in p["fin"]["debt"]["mortgage"] if k.get("house_id") == h["id"] and k["balance"] > 0), None)

    def _flpp_bound(self, p, h):
        """FLPP house whose subsidy is still running: must be owner-occupied, may not be rented out."""
        return (self._flpp_rule() and h["type"] == "house_subsidized" and not h.get("flpp_revoked")
                and self._flpp_mortgage(p, h) is not None)

    def _flpp_check(self, pid, p):
        """FLPP house left empty for 12 months: subsidy revoked, mortgage moves to a commercial floating rate."""
        for h in p["fin"]["houses"]:
            if h.get("ready_turn", 0) > self.turn or not self._flpp_bound(p, h):
                continue
            if h["occupied"]:
                h["flpp_empty_months"] = 0
                continue
            h["flpp_empty_months"] = h.get("flpp_empty_months", 0) + 1
            if h["flpp_empty_months"] == 1:
                self.log(pid, f"Subsidized FLPP house #{h['id']} is not occupied. FLPP rule: it must be owner-occupied "
                              f"and may not be rented out; if empty for 12 months the subsidy is revoked.")
            if h["flpp_empty_months"] >= 12:
                k = self._flpp_mortgage(p, h)
                k["floating_from"] = self.turn
                h["flpp_revoked"] = True
                self.log(pid, f"FLPP subsidy on house #{h['id']} revoked after 12 months unoccupied: the remaining "
                              f"mortgage of {rp(k['balance'])} now carries a commercial floating rate (BI rate + "
                              f"{P.MORTGAGE['float_spread'] * 100:.0f}%). The house may now be rented out.")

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
        if month_idx == 11:          # school holidays June/July
            _, hol = L.annual_lumps(p, cpi)
            living += hol
            sd["holiday"] = sd.get("holiday", 0.0) + hol
        school = school_cost_annual(p, self.turn, cpi) / 12
        sd["school"] = sd.get("school", 0.0) + school
        support = p["family"]["parents_support"]
        ploan = min(f["debt"]["personal_loan"], p["flags"].get("personal_loan_monthly", 0)
                    + f["debt"]["personal_loan"] * P.PERSONAL_LOAN["rate"] / 12)
        f["cash"] -= living + school + support + ploan
        f["debt"]["personal_loan"] -= ploan
        if f["debt"]["personal_loan"] <= 1:
            f["debt"]["personal_loan"] = 0.0
            p["flags"]["personal_loan_monthly"] = 0
        inst = F.pay_installments(f, self.yr["bi_rate"], self.turn)
        F.pay_bond_coupons_monthly(f, self.turn)
        p["spend_year"] += living + school + support + ploan + inst
        p["flags"]["last_monthly_need"] = living + school + support + ploan + inst
        sd["installments"] = sd.get("installments", 0.0) + inst + ploan
        sd["parent_support"] = sd.get("parent_support", 0.0) + support

    def _monthly_income(self, pid, p, prices, cpi, month_idx):
        f = p["fin"]
        wi = self.eco["wage_index"]
        rng = self.srng(pid, "income")
        inc = 0.0
        st = p["status"]
        burnout = p["flags"]["burnout_until_day"] >= 0
        if st in ("student", "clinical_rotation") and p["study"].get("funded_left", 0) > 0:
            inc += P.START["monthly_allowance"] * cpi
        if st == "student":
            inc += p["time"]["side_work"] * P.STUDENT_PARTTIME_PER_POINT * wi
            if p["flags"]["internship"] and month_idx >= 9:
                inc += 2e6 * wi
        if p["job"]:
            gross = job_monthly_gross(p, prices)
            t = TRACK.get(p["job"]["track"])
            if t and not t.civil:
                gross *= 1 + 0.005 * p["overtime"]
            if month_idx == 8:          # THR holiday bonus (around March/April)
                gross *= 2
            if p["job"].get("usd"):
                # contractor for a foreign company: personal income tax, no BPJS/JHT
                net = gross - F.income_tax_annual(gross * 12, p["family"]["married"], len(p["family"]["children"]),
                                                  self.eco["tax_allowance_mult"]) / 12
            else:
                net, jht_emp, jht_er = F.net_salary_monthly(gross, p["family"]["married"],
                                                            len(p["family"]["children"]), self.eco["tax_allowance_mult"])
                f["jht"] += jht_emp + jht_er
            inc += net
        if st == "internship":
            inc += p["flags"]["internship_salary"]
        if st == "grad_study":
            sd = p["study"]
            if sd["kind"] == "residency" and sd.get("path") == "hospital":
                inc += sd["stipend"]
            if sd.get("lpdp"):
                inc += 6e6 * wi
        # side work (not for bachelor students)
        if st not in ("student", "clinical_rotation") and p["time"]["side_work"] > 0 and not burnout:
            rate = P.SIDE_RATE[p["major"]]
            if p["major"] == "medicine":
                rate = P.SIDE_RATE_DOCTOR_LICENSED if "doctor" in p["certs"] else 0
            side = p["time"]["side_work"] * rate * (p["attr"]["core_skill"] / 50) * wi * math.exp(rng.gauss(0, 0.3) - 0.045)
            inc += side
        if st == "unemployed" and p["time"]["main_work"] >= 30 and not burnout:
            inc += P.ODD_JOBS_MONTHLY * wi * min(1.0, p["time"]["main_work"] / 60) * rng.uniform(0.5, 1.2)
        if p["practice"] and not burnout:
            pr = PRACTICE[p["practice"]["kind"]]
            a = p["attr"]
            base = pr["median"] * 1e6 * wi * (a["core_skill"] / 60)
            k = p["practice"]["kind"]
            if k == "notary":
                base *= 0.4 + a["networking"] / 80
            elif k == "freelance_design":
                base *= 0.4 + a["portfolio"] / 80
            elif k == "freelance_global":
                base *= (0.4 + a["portfolio"] / 100) * (a["english"] / 70) * prices["usd"]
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
            prof = f["business_value"] * b.get("profit_rate", 0) / 12
            inc += prof
            p["flags"]["last_self_income"] = max(0.0, prof)
        pt = p["family"]["partner"]
        if p["family"]["married"] and pt and pt["employed"]:
            inc += pt["income"] * 0.9
            if pt.get("away"):
                inc -= P.PARTNER_AWAY["monthly_cost"] * cpi + P.PARTNER_AWAY["salary_share"] * pt["income"]
        for h in f["houses"]:
            if not h["occupied"] and h.get("ready_turn", 0) <= self.turn and not self._flpp_bound(p, h):
                ix = h.get("index", "house")
                inc += F.house_value(h, prices) * P.RENT_YIELD_BY[ix] * (1 - P.RENT_VACANCY[ix]) / 12
        f["cash"] += inc
        p["income_year"] += inc
        sd = p.setdefault("spend_detail", {})
        zs = L.zakat_charity(p, job_monthly_gross(p, prices), inc, cpi)
        if zs > 0:
            f["cash"] -= zs
            p["spend_year"] += zs
            sd["zakat_charity"] = sd.get("zakat_charity", 0.0) + zs
        if month_idx == 8:           # Lebaran homecoming trip (mudik, after THR)
            homecoming, _ = L.annual_lumps(p, cpi)
            f["cash"] -= homecoming
            p["spend_year"] += homecoming
            sd["homecoming"] = sd.get("homecoming", 0.0) + homecoming

    def _invest_surplus(self, pid, p, prices, cpi):
        f = p["fin"]
        need = p["flags"].get("last_monthly_need") or monthly_living_cost(p, cpi)
        # expensive consumer debt is paid off first (automatically), keeping 1 month of needs
        spare = f["cash"] - need
        for key in ("online_loan", "cc"):
            pay = max(0.0, min(spare, f["debt"][key]))
            f["debt"][key] -= pay
            if key == "online_loan":
                f["debt"]["online_loan_max"] = max(0.0, f["debt"].get("online_loan_max", 0.0) - pay)
            f["cash"] -= pay
            spare -= pay
        target = p["emergency_months"] * need
        surplus = f["cash"] - target
        if surplus < 100_000:
            return
        for k, pct in p["alloc"].items():
            amt = surplus * pct / 100
            if amt <= 0 or k == "cash":
                continue
            a = "btc" if k == "bitcoin" else k
            F.buy(f, a, amt, prices, self.turn, self.yr)

    # ------------------------------------------------------------------ events
    def _event(self, pid, p, kind, prices, cpi, di, n, data=None):
        rng = self.srng(pid, kind)
        f = p["fin"]
        c = self.ctx[pid]
        fam = p["family"]
        when = f"month {min(12, di * 12 // max(n, 1) + 1)}"
        if kind == "layoff" and p["job"]:
            j = p["job"]
            gross = job_monthly_gross(p, prices)
            sev = 0.0 if j.get("usd") else P.SEVERANCE_MONTHS(j["years_in_job"]) * gross
            label = TRACK[j["track"]].label
            self._quit_job(pid, p, "laid off")
            p["status"] = "unemployed"
            f["cash"] += sev
            c["event_stress"] += 25
            self.log(pid, f"LAID OFF ({when}) from {label}; severance {rp(sev)}.")
        elif kind == "flood":
            h = next((x for x in f["houses"] if x["id"] == data), None)
            if h:
                (pr_l, c_l), (_, c_b) = P.FLOOD["cost"]
                cost = (c_l if rng.random() < pr_l else c_b) * 1e6 * cpi
                f["cash"] -= cost
                if h["occupied"]:
                    c["event_happy"] -= 5
                    c["event_stress"] += 5
                self.log(pid, f"House #{h['id']} was flooded ({when}); repair cost {rp(cost)}.")
        elif kind == "illness":
            cost = rng.uniform(*P.SICK["cost"]) * cpi
            own = cost * rng.uniform(*P.SICK["bpjs_share"])
            if p["spend"].get("private_insurance"):
                own *= 0.3
            if is_student(p) or (p["status"] == "unemployed" and p["with_parents"]):
                p["family_paid_education"] += own   # covered by parents (recorded as family support)
                own_note = " (paid by parents)"
            else:
                f["cash"] -= own
                own_note = ""
            c["sick_hit"] += 20
            c["event_stress"] += 10
            self.log(pid, f"Serious illness ({when}); total cost {rp(cost)}, paid yourself {rp(own)}{own_note} (the rest by BPJS).")
        elif kind == "burnout":
            months = rng.randint(3, 6)
            p["flags"]["burnout_until_day"] = di + months * 30
            c["event_stress"] -= 10
            c["sick_hit"] += 10
            msg = f"BURNOUT ({when}): unable to work for {months} months."
            if p["job"] and not TRACK[p["job"]["track"]].civil and rng.random() < 0.5:
                self._quit_job(pid, p, "burnout")
                p["status"] = "unemployed"
                msg += " Lost the job."
            self.log(pid, msg)
        elif kind == "partner":
            employed = rng.random() > P.PARTNER["p_unemployed"]
            income = P.PARTNER["income_median"] * self.eco["wage_index"] * math.exp(rng.gauss(0, P.PARTNER["income_sigma"]))
            name = P.partner_name_for(pid, rng.choice(P.PARTNER_NAMES))   # always an NPC of the opposite sex
            fam["partner"] = {"name": name, "employed": employed, "income": income if employed else 0.0,
                              "met_turn": self.turn}
            c["event_happy"] += 6
            self.log(pid, f"Met a partner: {name} ({'employed, earning ' + rp(income) + '/month' if employed else 'not working at the time'}).")
        elif kind == "child":
            fam["children"].append(self.turn)
            cost = rng.uniform(*P.BIG_COSTS["birth_bpjs"]) if p["job"] else rng.uniform(*P.BIG_COSTS["birth_private"])
            if rng.random() < P.BIG_COSTS["p_caesarean"]:
                cost = rng.uniform(*P.BIG_COSTS["caesarean"]) * (0.2 if p["job"] else 1.0)
            cost *= cpi
            f["cash"] -= cost
            c["event_happy"] += 8
            c["event_stress"] += 5
            self.log(pid, f"Child #{len(fam['children'])} born ({when}); delivery cost {rp(cost)}.")
        elif kind == "divorce":
            fam["married"] = False
            fam["partner"] = None
            for k in ("cash", "deposit", "business_value"):
                f[k] *= 0.5
            for a in f["units"]:
                f["units"][a] *= 0.5
            for s in f["bonds"]:
                s["amount"] *= 0.5
            for h in f["houses"]:
                h["units"] *= 0.5
            for k in f["debt"]["mortgage"]:
                k["balance"] *= 0.5
                k["monthly"] *= 0.5
            c["event_happy"] -= 20
            c["event_stress"] += 20
            self.log(pid, f"DIVORCED ({when}); joint assets split in half. Children remain your responsibility.")
        elif kind == "parents":
            if rng.random() < 0.6:
                amt = rng.uniform(*P.PARENTS["monthly"]) * cpi
                fam["parents_need"] = {"type": "monthly", "amount": amt}
                self.log(pid, f"Your parents retired and need regular support of about {rp(amt)}/month (decide in the next report).")
            else:
                bill = rng.uniform(*P.PARENTS["sick"]) * cpi
                fam["pending_parent_bill"] = bill
                self.log(pid, f"A parent fell ill; there is a medical bill of {rp(bill)} not covered by BPJS "
                              f"(decide in the next report).")
        elif kind == "inheritance":
            amt = rng.uniform(*P.INHERIT["amount"]) * cpi
            f["cash"] += amt
            self.log(pid, f"Received an inheritance of {rp(amt)}.")
        elif kind == "scam":
            liquid = max(0.0, f["cash"] + f["deposit"])
            loss = min(liquid * rng.uniform(*P.SCAM["loss"]), rng.uniform(*P.SCAM["cap"]) * cpi)
            f["cash"] -= loss
            c["event_stress"] += 10
            self.log(pid, f"Scammed by a fake investment/online fraud ({when}); lost {rp(loss)}.")
        elif kind == "lottery":
            amt = rng.uniform(*P.LOTTERY["amount"]) * cpi
            f["cash"] += amt
            self.log(pid, f"Won a lottery/door prize of {rp(amt)}!")
        elif kind == "client_lost" and p["practice"]:
            p["practice"]["lost_client"] = True
            self.log(pid, f"Main foreign client left ({when}); freelance income drops.")
        elif kind == "business_failed" and p["business"]:
            loss = f["business_value"] * rng.uniform(*P.BUSINESS["fail_loss"])
            rest = f["business_value"] - loss
            f["cash"] += rest
            f["business_value"] = 0.0
            b = p["business"]
            p["business"] = None
            c["event_stress"] += 20
            self.log(pid, f"BUSINESS {b['field']} FAILED and closed ({when}); capital lost {rp(loss)}.")
            if p["status"] == "self_employed":
                p["status"] = "unemployed"

    # ------------------------------------------------------------------ 5. year end
    def year_end(self):
        prices = self.end_prices
        eco = self.eco
        infl = self.yr["inflation"]
        for pid, p in self.people.items():
            rng = self.srng(pid, "yearly")
            c = self.ctx[pid]
            # experience
            if p["job"] or p["status"] in ("internship", "self_employed"):
                p["experience"] += c["months_worked"] / 12
                if p["job"] and p["job"]["track"].startswith("law_"):
                    p["law_exp"] += c["months_worked"] / 12
            self._career_progress(pid, p, rng, infl, prices)
            self._study_progress(pid, p, rng)
            self._certs(pid, p, rng)
            # parents: ignored monthly need
            need = p["family"]["parents_need"]
            if need and need["type"] == "monthly":
                if p["family"]["parents_support"] < need["amount"] * 0.5:
                    c["event_happy"] -= 6
                    c["event_stress"] += 4
            for k in p["fin"]["vehicles"]:
                k["value"] *= 1 - P.BIG_COSTS["vehicle_depreciation"]
            if p["business"]:
                p["business"]["age"] += 1
                pr = p["business"].get("profit_rate", 0)
                if pr > 0.5:
                    p["fin"]["business_value"] *= 1 + min(pr, 2) * 0.3
            fam = p["family"]
            if fam["partner"] and fam["partner"]["employed"]:
                fam["partner"]["income"] *= 1 + infl + 0.01
                if rng.random() < 0.04 * P.LAYOFF_REGIME_MULT[self.yr["regime"]]:
                    fam["partner"]["employed"] = False
                    self.log(pid, f"Your partner ({fam['partner']['name']}) lost their job.")
            elif fam["partner"] and not fam["partner"]["employed"] and rng.random() < 0.3:
                fam["partner"]["employed"] = True
                fam["partner"]["income"] = P.PARTNER["income_median"] * eco["wage_index"] * math.exp(rng.gauss(0, 0.5))
            pt = fam["partner"]
            if pt and not pt["employed"]:
                pt["away"] = False
            if self._ldr_rule() and fam["married"] and pt and pt["employed"]:
                r = self.srng(pid, "transfer")
                if pt.get("away"):
                    if r.random() < P.PARTNER_AWAY["p_return"]:
                        pt["away"] = False
                        self.log(pid, f"{pt['name']} is working in your city again; the long-distance arrangement ends.")
                elif r.random() < P.PARTNER_AWAY["p_transfer"]:
                    self._partner_apart(pid, p, f"{pt['name']} was transferred / got a job in another city")
            p["flags"]["burnout_until_day"] = -1
            p["flags"]["internship"] = False
            F.cover_shortfall(p["fin"], prices, max(job_monthly_gross(p, prices), 3e6), self.turn,
                              lambda m, pid=pid: self.log(pid, m))
        for pid, p in self.people.items():
            for h in p["fin"]["houses"]:
                if h.get("ready_turn", 0) == self.turn + 1:
                    self.log(pid, f"Property #{h['id']} ({P.PROPERTY_TYPES[h['type']]['label']}) is ready / handed over "
                                  f"next year." + (" The project was stalled for years." if h.get("stalled") else ""))
                    h["stalled"] = False
                elif h.get("stalled") and h.get("ready_turn", 0) > self.turn + 1 and not h.get("stalled_told"):
                    h["stalled_told"] = True
                    self.ctx[pid]["event_stress"] += 10
                    self.log(pid, f"Developer of property #{h['id']} is in trouble: the project has STALLED, handover "
                                  f"pushed back to {P.START_YEAR + h['ready_turn']}. Mortgage installments still run.")
        # social comparison: income ranking
        ranked = sorted(self.people, key=lambda q: -self.people[q]["income_year"])
        for i, pid in enumerate(ranked):
            self.ctx[pid]["social_rank_bonus"] = 3 - i * 6 / 7
        for pid, p in self.people.items():
            c = self.ctx[pid]
            f = p["fin"]
            need = p["flags"].get("last_monthly_need") or 1
            c["emergency_ok"] = (f["cash"] + f["deposit"]) >= 3 * need
            c["defaulted"] = f["default_until"] >= self.turn
            debt_ratio = F.total_debt(f) / max(1, p["income_year"])
            c["money_stress"] = (8 if not c["emergency_ok"] else 0) + min(15, 5 * max(0, debt_ratio - 1)) + \
                                (15 if c["defaulted"] else 0)
            c["job_stress"] = job_stress(p)
            c["field_match"] = field_match(p)
            c["residency"] = p["status"] == "grad_study" and p["study"].get("kind") == "residency"
            agg = c.get("agg", {})
            c["crisis_months"] = min(12, sum(v for k, v in agg.items() if not k.startswith("Sold")))
            c["comfort_happy"] = L.comfort_happiness(p) - (5 if c["crisis_months"] >= 3 else 0)
            c["comfort_stress"] = L.comfort_stress(p)
            c["comfort_health"] = L.health_effect(p, c["crisis_months"])
            c["soft_happy"] = self.turn >= self.st.get("rules", {}).get("happiness_soft_cap_from_turn", 0)
            update_attributes(p, c)
            a = p["attr"]
            p["flags"]["stress_high_years"] = p["flags"]["stress_high_years"] + 1 if a["stress"] > 80 else 0
            if c["unemployed_months"] >= 11:
                p["unemployed_years"] += 1
            for label, cnt in c.get("agg", {}).items():
                c["events"].append(f"{label} ({cnt}x during the year).")
            nw, v = F.net_worth(f, prices)
            real = nw / (self.yr["cpi_path"][-1] / eco["cpi_start"])
            p["history"].append({
                "turn": self.turn, "year": self.yr["year"], "age": p["age"], "status": p["status"],
                "job": job_label(p), "monthly_salary": round(job_monthly_gross(p, prices)),
                "income_year": round(p["income_year"]), "spending_year": round(p["spend_year"]),
                "net_worth": round(nw), "real_wealth_2027": round(real),
                "assets": {k: round(x) for k, x in v.items()}, "debt": round(F.total_debt(f)),
                "attributes": {k: round(x, 1) for k, x in a.items()}, "family": dict(
                    married=p["family"]["married"], children=len(p["family"]["children"])),
                "events": c["events"] + c["apply_notes"],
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
            if t.id == "law_firm_top" and j["level"] + 1 == 3 and p["attr"]["networking"] < 60:
                ok = False
            a = p["attr"]
            perf = 1 + (a["core_skill"] - expected_skill(j["level"])) / 40 + 0.01 * (p["time"]["main_work"] - 60) \
                + 0.02 * p["overtime"]
            perf = max(0.3, min(1.5, perf))
            pr = lv.promo * (perf if not t.civil else min(perf, 1.1))
            if j["level"] + 2 == len(t.levels) and not t.civil:
                pr *= 0.5          # pyramid: very few seats at the top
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
                self.log(pid, f"PROMOTED to {nxt.name}.")
            elif not ok and j["years_in_level"] >= lv.min_years and nxt.req:
                miss = [cc for cc in nxt.req if cc not in p["certs"]]
                if miss:
                    self.log(pid, f"Cannot yet be promoted to {nxt.name}: requires certificate {', '.join(miss)}.")
        if not promoted:
            if t.usd:
                j["salary_usd"] *= 1 + rng.uniform(0, 0.02)
            elif t.civil:
                j["salary"] *= 1 + 0.8 * infl + 0.01 + (rng.uniform(0, 0.08) if rng.random() < 0.3 else 0)
            else:
                raise_ = infl + rng.uniform(0, 0.03) + (0.01 if p["attr"]["core_skill"] > expected_skill(j["level"]) else 0)
                if self.yr["regime"] in ("recession", "crisis"):
                    raise_ = min(raise_, infl * 0.5)
                if t.id.startswith("vcd_") and self.yr["ai_wave"] and p["time"]["skill_study"] < 10:
                    raise_ -= P.AI_WAVE["pay_cut"]
                cap = lv.hi * M.city_mult(t, j["city"]) * self.eco["wage_index"] * 1.15e6
                if j["salary"] > cap:
                    raise_ = min(raise_, infl)
                j["salary"] *= 1 + raise_

    def _study_progress(self, pid, p, rng):
        s = p["study"]
        c = self.ctx[pid]
        if p["flags"].pop("teacher_cert_in_service", False):
            if "teacher_cert" not in p["certs"]:
                p["certs"].append("teacher_cert")
            self.log(pid, "Completed in-service PPG; obtained certificate 'teacher_cert' (professional allowance now applies).")
        if p["status"] in ("student", "clinical_rotation"):
            k = p["time"]["main_work"]
            gpa_y = 2.3 + 0.018 * k - 0.006 * p["time"]["side_work"] + rng.gauss(0, 0.15)
            p["gpa_hist"].append(max(2.0, min(4.0, gpa_y)))
            p["gpa"] = round(sum(p["gpa_hist"]) / len(p["gpa_hist"]), 2)
            if s.get("funded_left", 0) > 0:
                p["family_paid_education"] += P.TUITION_PER_YEAR[p["major"]] * self.eco["cpi"]
                s["funded_left"] -= 1
            else:
                p["fin"]["cash"] -= P.TUITION_PER_YEAR[p["major"]] * self.eco["cpi"]
                self.log(pid, "This year's tuition was paid yourself (parents' support has run out).")
            s["year"] += 1
            if p["major"] == "medicine" and s["year"] == 5 and p["status"] == "student":
                p["status"] = "clinical_rotation"
                self.log(pid, "Graduated S.Ked (bachelor of medicine); started clinical rotation (koas).")
            elif s["year"] > s["total"]:
                if k < 30 and not s["delayed"] and rng.random() < 0.5:
                    s["delayed"] = True
                    s["total"] += 1
                    self.log(pid, "Did not graduate on time (thesis/coursework delayed); one more year.")
                    return
                if p["major"] == "medicine":
                    delay = 0
                    while rng.random() > P.UKMPPD_PASS and delay < 12:
                        delay += 3
                    loc = p["flags"]["internship_location"]
                    sal = (rng.uniform(3.2, 3.5) if loc == "java" else rng.uniform(3.5, 6.5)) * 1e6 * self.eco["wage_index"]
                    p["status"] = "internship"
                    p["flags"]["internship_salary"] = sal * (12 - delay) / 12
                    p["city"] = "mid_city" if loc == "java" else "regional"
                    p["housing"] = {"dwelling": "room_basic", "zone": "suburb"}
                    self.log(pid, f"Graduated as a doctor; medical licensing exam (UKMPPD) "
                                  f"{'passed on the first attempt' if delay == 0 else f'passed only after {delay} months'}. "
                                  f"1-year internship {'in Java' if loc == 'java' else 'outside Java'}, stipend (BBH) {rp(sal)}/month.")
                else:
                    p["status"] = "unemployed"
                    p["city"] = "mid_city"
                    p["housing"] = {"dwelling": "with_parents", "zone": "suburb"}
                    p["time"] = dict(DEFAULT_TIME_WORK)
                    self.log(pid, f"GRADUATED with a bachelor's degree, GPA {p['gpa']:.2f}. Moving back to your parents' home for now.")
        elif p["status"] == "internship":
            p["certs"].append("doctor")
            p["status"] = "unemployed"
            p["time"] = dict(DEFAULT_TIME_WORK)
            self.log(pid, "Internship finished: officially a doctor (STR registration). You can apply for jobs/practice/PPDS.")
        elif p["status"] == "grad_study":
            if s.get("cost_per_year"):
                p["fin"]["cash"] -= s["cost_per_year"]
            if s["kind"] == "residency" and s.get("path") == "university":
                p["fin"]["cash"] -= P.RESIDENCY_COST_UNI * self.eco["cpi"]
            if s["kind"] == "residency" and rng.random() < 0.03:
                p["status"] = "unemployed"
                self.log(pid, "Withdrew from PPDS (too much pressure).")
                return
            s["years_left"] -= 1
            if s["years_left"] <= 0:
                cert = {"masters": "masters", "teacher_cert": "teacher_cert", "notary_masters": "notary_masters",
                        "residency": "specialist"}[s["kind"]]
                if cert not in p["certs"]:
                    p["certs"].append(cert)
                if s["kind"] == "masters":
                    p["attr"]["core_skill"] = min(100, p["attr"]["core_skill"] + 10)
                if s["kind"] == "notary_masters":
                    p["flags"]["notary_masters_done_turn"] = self.turn
                p["status"] = "unemployed"
                self.log(pid, f"Finished {s['kind']}; obtained certificate/degree '{cert}'.")

    def _certs(self, pid, p, rng):
        fl = p["flags"]
        if fl.pop("upa_attempt", False):
            if rng.random() < P.ADVOCATE["upa_pass"] + (p["attr"]["core_skill"] - 60) / 200:
                fl["upa"] = True
                self.log(pid, "PASSED the Advocate Professional Exam (UPA).")
            else:
                self.log(pid, "Did not pass the UPA this year.")
        if fl.get("upa") and "advocate" not in p["certs"] and p["law_exp"] >= P.ADVOCATE["apprentice_years"]:
            p["certs"].append("advocate")
            self.log(pid, "Sworn in as an ADVOCATE.")
        if fl.pop("cpa_attempt", False):
            if p["experience"] >= P.CPA["min_exp"] and rng.random() < P.CPA["pass"] + (p["attr"]["core_skill"] - 60) / 200:
                p["certs"].append("cpa")
                self.log(pid, "PASSED the CPA certification.")
            else:
                self.log(pid, "Did not pass the CPA yet (needs >=2 yrs of experience and preparation).")
        if "notary_masters" in p["certs"] and "notary" not in p["certs"] and p["age"] >= P.NOTARY_MASTERS["min_age"] and \
                fl.get("notary_masters_done_turn") is not None and \
                self.turn >= fl["notary_masters_done_turn"] + P.NOTARY_MASTERS["apprentice_years"]:
            p["certs"].append("notary")
            self.log(pid, "Qualified to be appointed a NOTARY (can open a notary office).")
        if fl.pop("pppk_attempt", False):
            pr = 0.30 if "teacher_cert" in p["certs"] else 0.15
            if p["job"] and p["job"]["track"] == "teacher_honorary":
                pr += 0.05
            if rng.random() < pr:
                old = p["job"]
                p["job"] = {"track": "teacher_pppk", "level": 0,
                            "city": p["city"] if p["city"] in M.P.SALARY_CITY_MULT else "mid_city",
                            "salary": rng.uniform(3.2, 5.3) * 1e6 * self.eco["wage_index"],
                            "years_in_level": 0, "years_in_job": 0, "start_turn": self.turn + 1}
                p["status"] = "employed"
                self.log(pid, "PASSED the PPPK teacher selection! Starting next year as a PPPK teacher." +
                         (" (leaving honorary status)" if old else ""))
            else:
                self.log(pid, "Did not pass the PPPK selection this year.")


class _NullWriter:
    def writerow(self, row):
        pass


def step(st, decisions, run_dir):
    """Simulate one full turn. `decisions`: {pid: dict}."""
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
