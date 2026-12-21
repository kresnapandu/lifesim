"""Living costs by item & housing (v0.3).

All parameter numbers are in million rupiah at 2026 prices (see params.py); the functions here return nominal rupiah
for the current year (multiplied by the consumer price index `cpi`).
"""
from . import params as P

MN = 1e6
FOOD_LEVELS = tuple(P.FOOD)
FUN_LEVELS = ("frugal", "comfortable", "luxury", "very_luxury")
TRANSPORT_KINDS = tuple(P.TRANSPORT)
HOLIDAY_KINDS = tuple(P.HOLIDAY_PER_PERSON)
HOUSING_KINDS = tuple(P.HOUSING_RENT)
ZONES = ("suburb", "center")
YOGYA_MULT = 0.85          # Yogyakarta is cheaper than other mid-sized cities [DATA SBH: Yogya among the cheapest in Java]


def default_spend(level="frugal"):
    pr = P.PRESETS[level]
    return {"food": pr["food"], "transport": pr["transport"], "fun": pr["fun"],
            "holiday": pr["holiday"], "homecoming": True, "housekeeper": False, "private_insurance": False,
            "bpjs_class": 3 if level == "frugal" else 2, "zakat": True, "charity_percent": 1.0}


def tier(city):
    return P.CITY_TIER.get(city, 1)


def cmult(city):
    return YOGYA_MULT if city == "yogyakarta" else 1.0


def household(p):
    fam = p["family"]
    turn = p["age"] - 18
    kids = [turn - b for b in fam["children"]]
    adults = 2 if fam["married"] else 1
    return adults, kids


def owned_home_in_city(p, size=1):
    """Own property in the current city that is ready to live in and big enough for the family (largest first)."""
    ok = [h for h in p["fin"]["houses"] if h["city"] == p["city"] and h.get("ready_turn", 0) <= p["age"] - 18
          and P.PROPERTY_TYPES[h["type"]]["cap"] >= size]
    return max(ok, key=lambda h: P.PROPERTY_TYPES[h["type"]]["cap"]) if ok else None


def resolve_housing(p, notes=None):
    """Make sure the housing choice is valid for the current city & family. Changes p['housing'] if needed."""
    hs = p.setdefault("housing", {"dwelling": "room_basic", "zone": "suburb"})
    adults, kids = household(p)
    size = adults + len(kids)
    kind = hs.get("dwelling", "room_basic")
    own = owned_home_in_city(p, size)
    why = None
    if own and kind != "own_home" and not own.get("rent_out") and not own.get("moved_in_once"):
        own["moved_in_once"] = True
        if notes is not None:
            notes.append(f"Moved into own property #{own['id']} in this city.")
        hs["dwelling"] = kind = "own_home"
    if kind == "own_home" and not own:
        why = "you have no property in this city that is ready to live in and big enough for the whole family"
    elif kind == "with_parents" and (p["city"] != "mid_city" or p["family"]["married"]):
        why = "living with parents is only possible in your hometown (mid-sized city) and while unmarried"
    elif kind != "own_home" and P.HOUSING_CAPACITY.get(kind, 1) < size:
        why = f"{P.HOUSING_LABEL.get(kind, kind)} is too small for {size} people"
    if why:
        if own:
            new = "own_home"
        else:
            new = next((k for k in ("room_basic", "room_ac", "rent_small", "rent_medium", "rent_large")
                        if P.HOUSING_CAPACITY[k] >= size), "rent_large")   # very large family: crowded
        if notes is not None:
            # NOTE: the word "automatically" routes this note to decision_errors in sim.Year._apply_life
            notes.append(f"Dwelling automatically changed to {P.HOUSING_LABEL[new]}: {why}.")
        hs["dwelling"] = kind = new
    # mark which house is occupied (the others are rented out / empty until ready)
    for h in p["fin"]["houses"]:
        h["occupied"] = bool(kind == "own_home" and own is not None and h["id"] == own["id"])
    if kind == "own_home" and own:
        hs["zone"] = own.get("zone", "suburb")
        own["moved_in_once"] = True
    p["with_parents"] = kind == "with_parents"
    return kind


def _vehicle_owned(p, kind):
    return any(k["kind"] == kind for k in p["fin"]["vehicles"])


def effective_transport(p):
    t = p["spend"]["transport"]
    if t == "car" and not _vehicle_owned(p, "car"):
        t = "motorcycle"
    if t == "motorcycle" and not _vehicle_owned(p, "motorcycle"):
        t = "ride_hailing"
    return t


def commutes(p):
    """Does this person commute to an office/campus (not remote/unemployed)?"""
    if p["status"] in ("student", "clinical_rotation", "grad_study", "internship"):
        return True
    j = p["job"]
    return bool(j and not j.get("usd"))


def formal_bpjs(p):
    """BPJS health insurance paid through payroll (employer) or by parents (students)."""
    if p["status"] in ("student", "clinical_rotation"):
        return True
    j = p["job"]
    if j and not j.get("usd"):
        return True
    return p["status"] == "internship"


def child_food_ratio(age):
    return next(r for lo, hi, r in P.CHILD_FOOD_RATIO if lo <= age <= hi)


def monthly_breakdown(p, cpi, house_value=None):
    """Routine monthly costs by item (nominal rupiah). Excludes installments, school, parent support, homecoming/holiday,
    zakat/charity (deducted from income)."""
    s = p["spend"]
    kind = p.get("housing", {}).get("dwelling", "room_basic")
    zone = p.get("housing", {}).get("zone", "suburb")
    city = p["city"]
    ti, cm = tier(city), cmult(city)
    adults, kids = household(p)
    size = adults + len(kids)
    lv = s["fun"]                           # general consumption level (household)
    out = {}
    rent = P.HOUSING_RENT.get(kind, (0, 0, 0))[ti] * cm
    if zone == "center" and kind not in ("with_parents", "own_home"):
        rent *= P.RENT_CENTER_MULT
    out["rent"] = rent
    out["food"] = P.FOOD[s["food"]][ti] * cm * (adults + sum(child_food_ratio(k) for k in kids))
    if kind == "with_parents":
        out["food"] *= 0.4          # parents cover most meals
    t = effective_transport(p)
    tr = P.TRANSPORT[t][ti] * cm * (1.0 if commutes(p) else 0.35)
    if zone == "suburb" and city in ("jakarta", "mid_city") and commutes(p) and kind != "with_parents":
        tr *= P.COMMUTE_SUBURB["transport_mult"]
    pt = p["family"]["partner"]
    if p["family"]["married"] and pt and pt.get("employed"):
        tr += P.TRANSPORT["public"][ti]
    out["transport"] = tr + sum(P.VEHICLE_FIXED[k["kind"]] for k in p["fin"]["vehicles"])
    if kind in P.UTIL_ROOM:
        util = P.UTIL_ROOM[kind]
    else:
        util = P.UTIL_HOUSEHOLD[lv][ti] * (P.UTIL_SINGLE_MULT if size == 1 else 1.0 + 0.1 * max(0, size - 3))
        util += P.INTERNET[lv][ti]
    out["utilities"] = util * cm + P.DATA_PER_PERSON[lv] * (adults + sum(1 for k in kids if k >= 12))
    out["personal"] = P.PERSONAL[lv][ti] * cm * (adults + 0.5 * len(kids)) + P.GADGET[lv] * adults
    out["fun"] = P.FUN[lv][ti] * cm * (adults + 0.5 * len(kids))
    out["social"] = P.SOCIAL[lv][ti]
    out["health"] = 0.0 if formal_bpjs(p) else P.BPJS_SELF_PAID[int(s.get("bpjs_class", 3))] * size
    if s.get("private_insurance"):
        out["health"] += P.PRIVATE_INSURANCE[0 if p["age"] <= 30 else 1] * adults + 0.3 * len(kids)
    out["baby_supplies"] = P.BABY_SUPPLIES[s["food"]] * sum(1 for k in kids if k < 3)
    out["housekeeper"] = P.HOUSEKEEPER_SALARY[ti] if s.get("housekeeper") else 0.0
    res = {k: v * MN * cpi for k, v in out.items()}
    own = 0.0
    for h in p["fin"]["houses"]:
        if h.get("occupied"):
            idx = P.PROPERTY_TYPES.get(h["type"], {}).get("index", "house")
            val = house_value(h) if house_value else h.get("purchase_price", 0)
            own += val * P.OWN_COST_PCT[idx] / 12
            if idx == "apartment":
                own += P.PROPERTY_TYPES[h["type"]]["m2"] * P.SERVICE_CHARGE_PER_M2[tier(h["city"])] * MN * cpi
    res["home_upkeep"] = own
    return res


def annual_lumps(p, cpi):
    """Once-a-year costs: homecoming trip (mudik, Lebaran month) & holiday (June/July)."""
    adults, kids = household(p)
    ti = tier(p["city"])
    s = p["spend"]
    homecoming = 0.0
    if s.get("homecoming", True) and p.get("housing", {}).get("dwelling") != "with_parents":
        homecoming = P.HOMECOMING_FAMILY[s["fun"]] * P.HOMECOMING_CITY_MULT[ti] * (0.5 if adults == 1 and not kids else 1.0)
    hol = P.HOLIDAY_PER_PERSON[s["holiday"]] * (adults + 0.7 * len(kids))
    return homecoming * MN * cpi, hol * MN * cpi


def zakat_charity(p, gross_monthly, net_income, cpi):
    """Zakat 2.5% of gross if above nisab (if chosen) + charity as % of net income."""
    z = 0.0
    s = p["spend"]
    if s.get("zakat") and gross_monthly >= P.ZAKAT["nisab_monthly"] * MN * cpi:
        z += P.ZAKAT["rate"] * gross_monthly
    return z + net_income * s.get("charity_percent", 0) / 100


def monthly_total(p, cpi, house_value=None, include_lumps=True):
    t = sum(monthly_breakdown(p, cpi, house_value).values())
    if include_lumps:
        m, h = annual_lumps(p, cpi)
        t += (m + h) / 12
    return t


LABEL = {"rent": "rent", "food": "food", "transport": "transport (+vehicle tax/servicing)",
         "utilities": "electricity, water, gas, internet, phone credit", "personal": "personal needs & gadgets",
         "fun": "entertainment & hanging out", "social": "wedding gifts (kondangan), arisan, donations",
         "health": "self-paid BPJS / insurance", "baby_supplies": "baby milk & diapers", "housekeeper": "housekeeper (ART)",
         "home_upkeep": "home maintenance, property tax (PBB), service charge (IPL)"}


def comfort_happiness(p):
    """Contribution of spending pattern & housing to yearly happiness."""
    s = p["spend"]
    kind = p.get("housing", {}).get("dwelling", "room_basic")
    hp = {"minimal": -6, "frugal": -2, "comfortable": 2, "luxury": 3, "very_luxury": 4}[s["food"]]
    hp += {"frugal": -1, "comfortable": 2, "luxury": 3, "very_luxury": 4}[s["fun"]]
    hp += {"none": -1, "domestic": 2, "southeast_asia": 3, "long_haul": 4}[s["holiday"]]
    hp += {"with_parents": 0, "room_basic": -2, "room_ac": 0, "apartment_rent": 2, "rent_small": 0,
           "rent_medium": 1, "rent_large": 2, "own_home": 4}.get(kind, 0)
    if not s.get("homecoming", True):
        hp -= 2
    if s.get("housekeeper") and p["family"]["children"]:
        hp += 2
    hp += min(3.0, s.get("charity_percent", 0) * 0.3 + (1 if s.get("zakat") else 0))
    return hp


def comfort_stress(p):
    st = 0.0
    if p.get("housing", {}).get("zone") == "suburb" and p["city"] in ("jakarta", "mid_city") and commutes(p) \
            and p["housing"].get("dwelling") != "with_parents":
        st += P.COMMUTE_SUBURB["stress"]
    if p["spend"].get("housekeeper") and p["family"]["children"]:
        st -= 4
    return st


def health_effect(p, crisis_months):
    dh = -3.0 if p["spend"]["food"] == "minimal" else 0.0
    dh -= 0.5 * min(12, crisis_months)
    return dh
