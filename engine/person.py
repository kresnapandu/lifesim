"""Person state, decision validation, and yearly attribute updates."""
import copy
import math

from . import params as P
from . import living as L
from .careers import TRACK
from .finance import new_finance

TIME_KEYS = ("main_work", "skill_study", "english", "side_work", "networking", "rest_family")
ALLOC_KEYS = ("cash", "deposit", "bonds", "fixed_income", "stocks", "gold", "bitcoin", "debt_repayment")
STUDY_OPTIONS = ("masters", "teacher_cert", "advocate", "cpa", "notary_masters", "residency_university",
                 "residency_hospital", "pppk_selection")
LIFESTYLES = ("frugal", "comfortable", "luxury", "very_luxury")
WORK_CITIES = ("jakarta", "mid_city", "regional")

BUSINESS_FIELDS = {
    "software_house": {"major": "computer_science"},
    "primary_clinic": {"major": "medicine", "req": "doctor"},
    "accounting_tax_services": {"major": "accounting"},
    "small_contractor": {"major": "civil_engineering"},
    "law_firm": {"major": "law", "req": "advocate"},
    "design_studio": {"major": "vcd"},
    "tutoring_center": {"major": "education"},
    "retail_trade": {"major": "management"},
    "food_business": {"major": "management"},
    "online_store": {"major": "management"},
}

DEFAULT_TIME_STUDENT = {"main_work": 55, "skill_study": 10, "english": 10, "side_work": 5,
                        "networking": 10, "rest_family": 10}
DEFAULT_TIME_WORK = {"main_work": 65, "skill_study": 10, "english": 5, "side_work": 0,
                     "networking": 5, "rest_family": 15}


def new_person(pid, name, major):
    study_years = P.STUDY_YEARS.get(major, P.DEFAULT_STUDY_YEARS)
    return {
        "id": pid, "name": name, "major": major, "age": 18,
        "status": "student",
        "study": {"kind": "bachelor", "year": 1, "total": study_years, "funded_left": study_years + 1,
                  "delayed": False},
        "job": None, "practice": None, "business": None,
        "city": "yogyakarta", "with_parents": False, "lifestyle": "frugal",
        "spend": L.default_spend("frugal"), "housing": {"dwelling": "room_basic", "zone": "suburb"},
        "gpa": None, "gpa_hist": [], "experience": 0.0, "law_exp": 0.0, "certs": [],
        "attr": copy.deepcopy(P.START["attributes"]),
        "fin": new_finance(P.START["savings"]),
        "family": {"partner": None, "married": False, "children": [], "school": "public",
                   "parents_need": None, "parents_support": 0.0, "pending_parent_bill": 0.0},
        "time": dict(DEFAULT_TIME_STUDENT), "overtime": 0,
        "alloc": {"cash": 20, "deposit": 50, "bonds": 0, "fixed_income": 0, "stocks": 20, "gold": 10, "bitcoin": 0,
                  "debt_repayment": 0},
        "emergency_months": 3,
        "auto_search": True,
        "flags": {"upa": False, "notary_masters_done_turn": None, "stress_high_years": 0, "burnout_until_day": -1,
                  "search_rounds_failed": 0, "internship": False, "internship_location": "java"},
        "family_paid_education": 0.0,
        "unemployed_years": 0,
        "events": [],              # events of this turn (for the next report)
        "decision_errors": [],
        "history": [],
        "journal": [],
        "income_year": 0.0, "spend_year": 0.0, "months_worked": 0.0,
        "next_house_id": 1,
    }


def is_student(p):
    return p["status"] in ("student", "clinical_rotation", "grad_study")


def household_size_label(p):
    fam = p["family"]
    if fam["married"]:
        n = len(fam["children"])
        return f"married, {n} {'child' if n == 1 else 'children'}"
    return "single"


# ---------------------------------------------------------------- decision validation
def _num(x, default, lo=None, hi=None):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return default
    if lo is not None:
        v = max(lo, v)
    if hi is not None:
        v = min(hi, v)
    return v


def normalize_decision(p, d, visible_ids, errors):
    """Turn the agent's JSON into a clean decision. Errors are logged; invalid parts = unchanged."""
    out = {}
    if not isinstance(d, dict):
        errors.append("The decision is not a JSON object; everything is treated as unchanged.")
        d = {}
    # time
    w = d.get("time") or {}
    t = {k: _num(w.get(k), p["time"].get(k, 0), 0, 100) for k in TIME_KEYS}
    tot = sum(t.values())
    if tot <= 0:
        t, tot = dict(p["time"]), 100
    if abs(tot - 100) > 1:
        errors.append(f"Time points total {tot:.0f}, not 100; normalized.")
    out["time"] = {k: v * 100 / tot for k, v in t.items()}
    out["overtime"] = _num(w.get("overtime"), p["overtime"], 0, 30)

    k = d.get("career") or {}
    apply = k.get("apply") or []
    if not isinstance(apply, list):
        apply = [apply]
    if apply and is_student(p):
        errors.append("Still studying: job applications ignored (use `internship` for 3rd-year+ students).")
        apply = []
    clean = []
    for x in apply[:5]:
        if x in visible_ids:
            clean.append(x)
        else:
            errors.append(f"Opening {x} does not exist / you cannot apply for it.")
    out["apply"] = clean
    out["resign"] = bool(k.get("resign", False))
    st = k.get("further_study")
    if isinstance(st, str) and st.startswith("change_major:"):
        maj = st.split(":", 1)[1]
        if maj in P.MAJOR_LABEL and p["status"] == "student" and p["study"]["year"] == 1 and p["study"]["kind"] == "bachelor":
            out["change_major"] = maj
        else:
            errors.append("You can only change major at the end of the first year of a bachelor's degree.")
        st = None
    if st not in (None, "", *STUDY_OPTIONS):
        errors.append(f"Unknown further study '{st}'.")
        st = None
    out["study"] = st or None
    out["internship"] = bool(k.get("internship", False))
    out["close_business"] = bool(k.get("close_business", False))
    out["business"] = k.get("start_business") if isinstance(k.get("start_business"), dict) else None
    loc = k.get("internship_location")
    if loc in ("java", "outside_java"):
        p["flags"]["internship_location"] = loc
    if "auto_job_search" in k:
        p["auto_search"] = bool(k["auto_job_search"])

    tt = d.get("residence") or {}
    city = tt.get("city")
    out["city"] = city if city in WORK_CITIES else None
    if city and city not in WORK_CITIES:
        errors.append(f"Unknown city '{city}' (choose jakarta/mid_city/regional).")
    hs = {}
    dw = tt.get("dwelling")
    if tt.get("with_parents") is True and not dw:
        dw = "with_parents"
    if dw:
        if dw in L.HOUSING_KINDS:
            hs["dwelling"] = dw
        else:
            errors.append(f"Unknown dwelling '{dw}' (choose: {', '.join(L.HOUSING_KINDS)}).")
    if tt.get("zone"):
        if tt["zone"] in L.ZONES:
            hs["zone"] = tt["zone"]
        else:
            errors.append("Zone must be suburb/center.")
    out["housing"] = hs

    gh = d.get("lifestyle")
    out["lifestyle"] = gh if gh in LIFESTYLES else p["lifestyle"]
    if gh and gh not in LIFESTYLES:
        errors.append(f"Unknown lifestyle '{gh}'.")
    spend = dict(p.get("spend") or L.default_spend(out["lifestyle"]))
    if out["lifestyle"] != p["lifestyle"]:
        pr = P.PRESETS[out["lifestyle"]]
        for kk in ("food", "transport", "fun", "holiday"):
            spend[kk] = pr[kk]
        if not hs.get("dwelling"):
            cur = p.get("housing", {}).get("dwelling")
            if cur not in ("own_home", "with_parents"):
                married = p["family"]["married"] or bool(p["family"]["children"])
                hs["dwelling"] = pr["family"] if married else pr["single"]
    pg = d.get("spending") or {}
    if isinstance(pg, dict):
        choices = {"food": L.FOOD_LEVELS, "transport": L.TRANSPORT_KINDS, "fun": L.FUN_LEVELS,
                   "holiday": L.HOLIDAY_KINDS}
        for kk, opts in choices.items():
            v = pg.get(kk)
            if v is None:
                continue
            if v in opts:
                spend[kk] = v
            else:
                errors.append(f"spending.{kk} '{v}' is unknown (choose: {', '.join(opts)}).")
        for kk in ("homecoming", "housekeeper", "private_insurance", "zakat"):
            if kk in pg:
                spend[kk] = bool(pg[kk])
        if "bpjs_class" in pg:
            spend["bpjs_class"] = int(_num(pg["bpjs_class"], 3, 1, 3))
        if "charity_percent" in pg:
            spend["charity_percent"] = _num(pg["charity_percent"], 0, 0, 30)
    out["spend"] = spend

    f = d.get("finance") or {}
    out["emergency_months"] = _num(f.get("emergency_fund_months"), p["emergency_months"], 0, 60)
    a = f.get("surplus_allocation")
    if isinstance(a, dict):
        alloc = {kk: _num(a.get(kk), 0, 0, 100) for kk in ALLOC_KEYS}
        s = sum(alloc.values())
        unknown = [kk for kk in a if kk not in ALLOC_KEYS]
        if unknown:
            errors.append(f"Unknown instruments: {unknown}.")
        if s <= 0:
            out["alloc"] = dict(p["alloc"])
        else:
            if abs(s - 100) > 1:
                errors.append(f"Allocation totals {s:.0f}%, normalized to 100%.")
            out["alloc"] = {kk: v * 100 / s for kk, v in alloc.items()}
    else:
        out["alloc"] = dict(p["alloc"])
    sell = f.get("sell") or {}
    # value ≤100 = percent of holding; >100 = rupiah amount
    out["sell"] = {kk: _num(v, 0, 0, 1e15) for kk, v in sell.items()
                   if kk in ("deposit", "bonds", "fixed_income", "stocks", "gold", "bitcoin")} if isinstance(sell, dict) else {}
    buy = f.get("buy") or []
    if isinstance(buy, dict):
        buy = [buy]
    out["buy"] = [b for b in buy if isinstance(b, dict)][:3]
    pj = f.get("borrow") or {}
    out["personal_loan"] = _num(pj.get("personal_loan") if isinstance(pj, dict) else 0, 0, 0)
    jr = f.get("sell_house") or []
    out["sell_house"] = jr if isinstance(jr, list) else [jr]
    rf = f.get("refinance_mortgage") or []
    out["refinance"] = rf if isinstance(rf, list) else [rf]
    rv = f.get("renovate")
    out["renovate"] = rv if isinstance(rv, dict) and rv.get("house_id") is not None else None

    h = d.get("life") or {}
    out["seek_partner"] = bool(h.get("seek_partner", False))
    m = h.get("marry")
    out["marry"] = m if m in P.BIG_COSTS["wedding"] else None
    out["try_for_child"] = bool(h.get("try_for_child", False))
    plk = h.get("partner_job_elsewhere")
    out["partner_job_elsewhere"] = plk if plk in ("together", "ldr") else p["flags"].get("partner_job_elsewhere", "together")
    sk = h.get("children_school")
    if sk in ("public", "private"):
        p["family"]["school"] = sk
    out["parent_support"] = _num(h.get("parent_support_per_month"), p["family"]["parents_support"], 0)
    out["pay_parent_bill"] = bool(h.get("pay_parent_bill", False))
    out["journal"] = str(d.get("journal", ""))[:1500]
    return out


# ---------------------------------------------------------------- yearly attributes
def clip(x, lo=0.0, hi=100.0):
    return max(lo, min(hi, x))


def expected_skill(level):
    return 50 + 9 * level


def update_attributes(p, ctx):
    """ctx: dict of the current year's results (employed_months, field_match, debt_stress, etc.)."""
    a, t = p["attr"], p["time"]
    student = ctx["was_student"]
    working = ctx["months_worked"] > 0
    field = ctx["field_match"]
    # core skill
    gain = (0.20 if student else (0.08 if field else 0.03)) * t["main_work"] + 0.25 * t["skill_study"]
    if p["major"] in ("computer_science", "vcd", "civil_engineering", "accounting") and not student:
        gain += 0.05 * t["side_work"]
    gain *= max(0.0, 1 - a["core_skill"] / 100)   # the more expert, the slower it rises
    if not student and not working and t["skill_study"] < 10:
        gain -= 3
    if ctx.get("residency"):
        gain += 6
    a["core_skill"] = clip(a["core_skill"] + gain)
    # networking
    a["networking"] = clip(a["networking"] + 0.45 * t["networking"] + (2 if working else 0) - 1.5
                           - (a["networking"] * 0.3 if ctx.get("moved_city") else 0))
    a["english"] = clip(a["english"] + 0.6 * t["english"] * (1 - a["english"] / 120))
    port_gain = 0.3 * t["side_work"] + (0.06 * t["main_work"] if p["major"] in ("vcd", "computer_science") and working else 0)
    if student and p["major"] in ("vcd", "computer_science"):
        port_gain += 0.05 * t["main_work"]
    a["portfolio"] = clip(a["portfolio"] + port_gain * (1 - a["portfolio"] / 100) - 1.5)
    # stress
    load = t["main_work"] + 2 * p["overtime"] + 0.5 * t["side_work"]
    target = 20 + 0.45 * (load - 60) - 0.6 * (t["rest_family"] - 10)
    target += ctx.get("job_stress", 0) + ctx.get("money_stress", 0) + ctx.get("event_stress", 0) + ctx.get("comfort_stress", 0)
    if ctx.get("unemployed_months", 0) >= 6:
        target += 15
    a["stress"] = clip(0.5 * a["stress"] + 0.5 * clip(target))
    # health
    dh = 0.15 * (t["rest_family"] - 10) - max(0.0, a["stress"] - 55) * 0.25 - (0.5 if p["age"] >= 30 else 0)
    dh -= ctx.get("sick_hit", 0)
    dh += ctx.get("comfort_health", 0)
    a["health"] = clip(a["health"] + dh + (1.5 if a["health"] < 70 and a["stress"] < 50 else 0))
    # happiness
    fam = p["family"]
    hp = 50.0
    hp += ctx.get("comfort_happy", 0)
    hp += 6 if fam["married"] else (2 if fam["partner"] else 0)
    hp += 4 * min(2, len(fam["children"]))
    hp += 6 if field and working else 0
    hp -= 15 if ctx.get("unemployed_months", 0) >= 6 else 0
    hp -= 0.35 * (a["stress"] - 40)
    hp += 0.2 * (a["health"] - 75)
    hp += 5 if ctx.get("emergency_ok") else -5
    hp -= 15 if ctx.get("defaulted") else 0
    hp += ctx.get("event_happy", 0)
    hp += ctx.get("social_rank_bonus", 0)
    if p["with_parents"] and p["age"] >= 25:
        hp -= 5
    if ctx.get("soft_happy"):
        hp = soft_ceiling(hp)
    a["happiness"] = clip(0.5 * a["happiness"] + 0.5 * clip(hp))


def soft_ceiling(x, knee=70.0, room=30.0):
    """Unchanged below `knee`; above it, harder to rise and never reaches 100 (raw 100 -> 89, 112 -> 92)."""
    return x if x <= knee else knee + room * (1 - math.exp(-(x - knee) / room))


def job_stress(p):
    j = p["job"]
    if p["status"] == "clinical_rotation":
        return 12
    if p["status"] == "grad_study" and p["study"]["kind"] == "residency":
        return 20
    if not j:
        return 0
    t = TRACK[j["track"]]
    s = {"startup": 6, "law_firm": 8, "hospital": 8, "corporate": 4, "soe": 2, "government": 0, "remote": 3,
         "school": 2}[t.employer]
    if t.id == "acc_big4" and j["level"] <= 2:
        s += 8
    if t.id == "law_firm_top":
        s += 8
    if t.id.startswith("ce_contractor"):
        s += 4
    return s
