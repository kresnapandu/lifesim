"""Heuristic 'careful average person' bot. Used to test the engine and as the Monte Carlo baseline
(not a replacement for the LLM agents)."""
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
    k, h, fin = d["career"], d["life"], d["finance"]
    age = p["age"]
    certs = p["certs"]
    liquid = f["cash"] + f["deposit"] + f["units"]["fixed_income"] * prices["fixed_income"] \
        + f["units"]["stocks"] * prices["stocks"] + f["units"]["gold"] * prices["gold"]
    if is_student(p):
        d["time"] = {"main_work": 55, "skill_study": 10, "english": 10, "side_work": 10, "networking": 10,
                     "rest_family": 5, "overtime": 0}
        if p["status"] == "student" and p["study"]["year"] >= 3:
            k["internship"] = True
        if p["major"] == "law" and p["status"] == "student" and p["study"]["year"] >= p["study"]["total"]:
            k["further_study"] = "advocate"
        d["lifestyle"] = "frugal"
        fam = p["family"]       # while studying/in PPDS: do not let an old wish for children stay on
        h["try_for_child"] = fam["married"] and len(fam["children"]) < q["target_children"] and age >= q["child_age"]
        fin["surplus_allocation"] = {"deposit": 60, "stocks": 25, "gold": 15}
        fin["emergency_fund_months"] = 3
        return d
    d["time"] = {**q["time"], "overtime": q["overtime"]}
    if p["major"] in ("computer_science", "vcd") and q is DEFAULT_PERSONA:
        d["time"].update({"side_work": 10, "rest_family": 5})
    # applications
    if p["status"] != "internship":
        vis = M.visible_openings(p, st["openings"], limit=999)
        j = p["job"]
        fav = q.get("favorite_tracks")     # agent clone: prefer the career tracks the agent chose
        if not j:
            home = [o for o in vis if p["major"] in TRACK[o["track"]].majors] or vis
            if fav and p.get("unemployed_years", 0) < 2:
                home = [o for o in vis if o["track"] in fav] or home
            if q["mobility"] == "local" and p.get("unemployed_years", 0) < 1:
                home = [o for o in home if o["city"] == p["city"]] or home
            by_sal = sorted(home, key=lambda o: -o["salary_hi"])[:2]
            rest = [o for o in home if o not in by_sal]
            easy = sorted(rest, key=lambda o: o["npc"] / o["slots"])[:3]
            k["apply"] = [o["id"] for o in by_sal + easy]
        else:
            cur = job_monthly_gross(p, prices)
            better = [o for o in vis if o["salary_lo"] > cur * (1 + q["job_switch_threshold"])
                      and (o["track"] in fav if fav else p["major"] in TRACK[o["track"]].majors)
                      and (q["mobility"] == "anywhere" or o["city"] == p["city"])]
            better.sort(key=lambda o: -o["salary_lo"])
            k["apply"] = [o["id"] for o in better[:q["applications_per_year"]]]
    # certification / further study
    if p["major"] == "accounting" and "cpa" not in certs and p["experience"] >= 2 and p["job"]:
        k["further_study"] = "cpa"
    if p["major"] == "law" and not p["flags"].get("upa") and p["job"]:
        k["further_study"] = "advocate"
    if p["major"] == "education":
        if "teacher_cert" not in certs and (not p["job"] or p["job"]["track"] == "teacher_honorary"):
            k["further_study"] = "teacher_cert"
        elif not p["job"] or p["job"]["track"] in ("teacher_honorary", "teacher_private"):
            k["further_study"] = "pppk_selection"
    if q["pursue_specialist"] and "doctor" in certs and "specialist" not in certs and p["experience"] >= 2 and age <= 33:
        k["further_study"] = "residency_university" if liquid >= 150e6 * eco["cpi"] else "residency_hospital"
    # lifestyle
    net = job_monthly_gross(p, prices) * 0.85 + p["flags"].get("last_self_income", 0)
    pt = p["family"]["partner"]
    if p["family"]["married"] and pt and pt["employed"]:
        net += pt["income"] * 0.9
    net -= F.monthly_installments(f)
    saved = (p["lifestyle"], p["family"]["married"], dict(p["spend"]), dict(p["housing"]))
    if p["family"]["partner"] and age >= 25:
        p["family"]["married"] = True           # anticipate getting married
    d["lifestyle"] = "frugal"
    fam_size = p["family"]["married"] or p["family"]["children"]
    for ls in ("comfortable", "luxury", "very_luxury"):
        pr = P.PRESETS[ls]
        p["spend"].update({k: pr[k] for k in ("food", "transport", "fun", "holiday")})
        if p["housing"]["dwelling"] not in ("own_home", "with_parents"):
            p["housing"]["dwelling"] = pr["family"] if fam_size else pr["single"]
        if monthly_living_cost(p, eco["cpi"], prices) <= q["living_ratio"] * net:
            d["lifestyle"] = ls
    p["lifestyle"], p["family"]["married"], p["spend"], p["housing"] = saved
    # if last year ran a deficit, tighten the belt: minimal food, no homecoming/charity
    if p.get("last_spend_year") and p.get("last_income_year") is not None and \
            p["last_spend_year"] > 1.02 * p["last_income_year"] and d["lifestyle"] == "frugal":
        d["spending"] = {"food": "minimal", "homecoming": False, "charity_percent": 0, "holiday": "none",
                         "transport": "public", "fun": "frugal"}
    else:
        pr = P.PRESETS[d["lifestyle"]]
        d["spending"] = {**{k: pr[k] for k in ("food", "transport", "fun", "holiday")}, "homecoming": q["homecoming"],
                         "charity_percent": q["charity"]}
    if d["lifestyle"] != "frugal" and p["job"] and not f["vehicles"] and liquid > 3 * P.BIG_COSTS["motorcycle"] * eco["cpi"]:
        fin.setdefault("buy", []).append({"kind": "motorcycle"})
    if not p["job"] and p["status"] == "unemployed":
        d["residence"] = {"city": "mid_city", "dwelling": "with_parents"}
    fin["emergency_fund_months"] = q["emergency_fund"]
    fin["surplus_allocation"] = dict(q["allocation"])
    hist = eco.get("history") or []
    if q["panic_sell"] > 0 and hist and hist[-1]["returns"]["stocks"] < -0.20 and f["units"]["stocks"] > 0:
        fin["sell"] = {"stocks": round(100 * q["panic_sell"])}
    # family
    h["seek_partner"] = q["wants_marriage"] and age >= 23
    fam = p["family"]
    if q["wants_marriage"] and fam["partner"] and not fam["married"] and age >= q["marriage_age"] \
            and liquid > 80e6 * eco["cpi"]:
        h["marry"] = "simple" if liquid < 250e6 * eco["cpi"] else "medium"
    h["try_for_child"] = fam["married"] and len(fam["children"]) < q["target_children"] and age >= q["child_age"]
    if fam["parents_need"]:
        h["parent_support_per_month"] = round(min(fam["parents_need"]["amount"], net * q["parent_support_max"]))
    if fam["pending_parent_bill"]:
        h["pay_parent_bill"] = liquid > q["parent_bill_multiple"] * fam["pending_parent_bill"]
    # house
    if q["buy_house"] and not f["houses"] and age >= q["house_age"] and p["job"] \
            and p["city"] in ("jakarta", "mid_city", "regional"):
        type_ = q["house_type"]
        price = P.PROPERTY_TYPES[type_]["price"][P.CITY_TIER[p["city"]]] * 1e6 * prices["house"]
        if liquid > (q["down_payment_percent"] + 10) / 100 * price:
            fin["buy"] = fin.get("buy", []) + [{"kind": "house", "type": type_, "city": p["city"], "zone": "suburb",
                                                "condition": "new", "down_payment_percent": q["down_payment_percent"],
                                                "tenor": 20, "occupy": True}]
    if F.total_debt(f) > 0 and f["debt"]["personal_loan"] + f["debt"]["cc"] > 0:
        fin["surplus_allocation"] = {"debt_repayment": 50, "deposit": 50}
    d["journal"] = "(bot)"
    return d
