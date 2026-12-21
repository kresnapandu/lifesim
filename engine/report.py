"""Annual report (markdown) read by the agent + answer template."""
import json

from . import params as P
from . import economy as E
from . import finance as F
from . import market as M
from .careers import TRACK, PRACTICE
from .person import is_student, BUSINESS_FIELDS, STUDY_OPTIONS
from . import living as LV
from .sim import rp, job_label, job_monthly_gross, monthly_living_cost


def _study_options(p):
    opts = []
    c = p["certs"]
    if is_student(p):
        if p["status"] == "student" and p["study"]["year"] == 1 and p["study"]["kind"] == "bachelor":
            opts.append("`change_major:<major>` — change major (restart from year 1, extra cost paid by you)")
        if p["major"] == "law" and p["status"] == "student" and p["study"]["year"] >= p["study"]["total"]:
            opts.append("`advocate` — advocate training (PKPA) + Advocate Professional Exam (UPA) (±Rp7.5 mn)")
        return opts
    opts.append("`masters` — full-time master's degree, 2 yrs (Rp60–150 mn, or an LPDP scholarship if GPA & English are "
                "high); you quit your job")
    if p["major"] == "law":
        if "advocate" not in c:
            opts.append("`advocate` — PKPA + UPA (can be done while working; you become an advocate after 2 yrs of legal "
                        "experience)")
        opts.append("`notary_masters` — Master of Notarial Law (M.Kn), 2 yrs (±Rp100 mn) → notary track (age ≥27 + 2 yrs "
                    "after graduating)")
    if p["major"] == "accounting" and "cpa" not in c:
        opts.append("`cpa` — CPA certification exam (while working, needs ≥2 yrs of experience; required to become a "
                    "public accounting firm (KAP) partner)")
    if p["major"] == "education" or "teacher_cert" in c:
        if "teacher_cert" not in c:
            opts.append("`teacher_cert` — Teacher Professional Education (PPG), 1 yr (free if you pass selection) → "
                        "professional allowance; civil-servant (PNS), PPPK and private-school teachers take in-service "
                        "PPG without quitting")
        if not (p["job"] and p["job"]["track"] in ("teacher_pppk", "teacher_civil")):
            opts.append("`pppk_selection` — take the PPPK teacher selection (result at the end of the year)")
    if "doctor" in c and "specialist" not in c:
        opts.append("`residency_university` — specialist residency (PPDS), university track (pay ±Rp46 mn/yr, 4–6 yrs, "
                    "no salary)")
        opts.append("`residency_hospital` — PPDS, hospital track (paid Rp5–10 mn/month, fewer seats)")
    return opts


def _practice_options(p):
    out = []
    for k, v in PRACTICE.items():
        if v.get("majors") and p["major"] not in v["majors"]:
            continue
        if all(c in p["certs"] for c in v["req"]) and (k != "notary" or "notary" in p["certs"]):
            out.append(f"`{{\"kind\": \"practice\", \"type\": \"{k}\"}}` — {v['label']}")
    return out


def _gossip(st, pid):
    lines = []
    for qid, q in st["people"].items():
        if qid == pid:
            continue
        bits = [job_label(q)]
        if q["family"]["married"]:
            bits.append("married")
        if q["family"]["children"]:
            n = len(q["family"]["children"])
            bits.append(f"{n} {'child' if n == 1 else 'children'}")
        if q["fin"]["houses"]:
            bits.append("owns a home")
        lines.append(f"- {q['name']} ({P.MAJOR_LABEL[q['major']]}): " + ", ".join(bits))
    return "\n".join(lines)


def _yn(b):
    return "yes" if b else "no"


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
    L.append(f"# Annual Report — {p['name']} — August {year} (age {p['age']}) — turn {turn + 1}/{P.N_TURNS}")
    L.append("")
    L.append("## Economic news")
    L.append(E.news_text(eco))
    L.append("")
    L.append("## Your situation")
    L.append(f"- Status: **{job_label(p)}**")
    if p["job"]:
        L.append(f"- Gross salary: {rp(job_monthly_gross(p, prices))}/month; {p['job']['years_in_level']} yrs at this "
                 f"level, {p['job']['years_in_job']} yrs at this employer")
    if p["business"]:
        b = p["business"]
        L.append(f"- Business: {b['field']} ({'full-time' if b['full'] else 'side business'}), {b['age']} yrs old, "
                 f"book value {rp(f['business_value'])}")
    L.append(f"- Major: {P.MAJOR_LABEL[p['major']]}; GPA: {p['gpa'] if p['gpa'] else '-'}; "
             f"work experience: {p['experience']:.1f} yrs; certificates: {', '.join(p['certs']) or '-'}")
    hs = p["housing"]
    sp = p["spend"]
    L.append(f"- Living in: {P.CITIES.get(p['city'], p['city'])}, {P.HOUSING_LABEL[hs['dwelling']]} (zone {hs['zone']}); "
             f"base lifestyle: {p['lifestyle']}")
    L.append(f"- Spending pattern: food {sp['food']}, transport {LV.effective_transport(p)}"
             f"{' (you chose ' + sp['transport'] + ', but do not own that vehicle yet)' if LV.effective_transport(p) != sp['transport'] else ''}, "
             f"fun {sp['fun']}, holiday {sp['holiday']}, homecoming trip (mudik) {_yn(sp['homecoming'])}, "
             f"housekeeper (ART) {_yn(sp['housekeeper'])}, private insurance {_yn(sp['private_insurance'])}, "
             f"self-paid BPJS health insurance class {sp['bpjs_class']}, zakat/charity {sp['charity_percent']:.1f}% of income")
    fam = p["family"]
    fs = "single"
    if fam["partner"]:
        pt = fam["partner"]
        fs = (f"{'married to' if fam['married'] else 'dating'} {pt['name']} "
              f"({'working, ' + rp(pt['income']) + '/month' if pt['employed'] else 'not working'}"
              f"{'; long-distance (LDR), working in another city' if pt.get('away') else ''})")
    if fam["children"]:
        fs += (f"; children: {', '.join(str(turn - b) + ' yrs' for b in fam['children'])} "
               f"({fam['school']} school)")
    L.append(f"- Family: {fs}")
    if fam["parents_need"]:
        L.append(f"- Your parents need regular support of ±{rp(fam['parents_need']['amount'])}/month "
                 f"(you currently send {rp(fam['parents_support'])}/month)")
    if fam["pending_parent_bill"] > 0:
        L.append(f"- **Decision needed:** your parents' medical bill {rp(fam['pending_parent_bill'])} → set `pay_parent_bill`")
    if fam["partner"] and not fam["married"]:
        L.append("- **Decision needed:** get married this year? set `marry` to simple/medium/luxury (or null)")
    if fam["married"] and fam["partner"] and fam["partner"]["employed"]:
        L.append("- `partner_job_elsewhere` (currently `" + p["flags"].get("partner_job_elsewhere", "together") + "`): applies "
                 "if you move to a job in another city or your partner is transferred. `together` = your partner gives up "
                 "their job; `ldr` = your partner keeps working, commuting costs ±Rp1.5 mn/month (2026 prices) + 15% of "
                 "their salary, stress goes up, happiness goes down, divorce risk rises slightly.")
    L.append(f"- Attributes (0–100): field skill {a['core_skill']:.0f}, network {a['networking']:.0f}, English "
             f"{a['english']:.0f}, portfolio {a['portfolio']:.0f}, health {a['health']:.0f}, "
             f"stress {a['stress']:.0f}, happiness {a['happiness']:.0f}")
    L.append("")
    L.append("## Finances")
    L.append(f"- **Net worth: {rp(nw)}** (≈ {rp(real)} in 2027 rupiah)")
    L.append(f"- Cash {rp(v['cash'])} · time deposit/money market fund {rp(v['deposit'])} · government bonds (SBN) "
             f"{rp(v['bonds'])} · fixed-income fund (RDPT) {rp(v['fixed_income'])} · stocks {rp(v['stocks'])} · "
             f"gold {rp(v['gold'])} · Bitcoin {rp(v['btc'])}")
    if f["houses"]:
        for h in f["houses"]:
            mtg = next((k for k in f["debt"]["mortgage"] if k.get("house_id") == h["id"]), None)
            if h.get("ready_turn", 0) > turn:
                use = f"not yet handed over (off-plan, ready {P.START_YEAR + h['ready_turn']})"
            else:
                use = "occupied by you" if h["occupied"] else "rented out"
            kp = ""
            if mtg:
                fl = mtg.get("floating_from")
                kp = (f"; mortgage (KPR) balance {rp(mtg['balance'])}, installment {rp(mtg['monthly'])}/month, rate "
                      f"{mtg['rate'] * 100:.2f}% "
                      + ("(fixed)" if fl is None or fl > turn else "(floating)") + f", {round(mtg['years_left'])} yrs left")
            L.append(f"- Property #{h['id']}: {P.PROPERTY_TYPES[h['type']]['label']} ({h.get('condition', 'new')}, zone "
                     f"{h.get('zone', 'suburb')}) in {P.CITIES[h['city']]}, bought for {rp(h['purchase_price'])}, now worth "
                     f"{rp(F.house_value(h, prices))} — {use}{kp}")
    if f["vehicles"]:
        L.append("- Vehicles: " + ", ".join(f"{k['kind']} ({rp(k['value'])})" for k in f["vehicles"]))
    if f["business_value"]:
        L.append(f"- Business value: {rp(f['business_value'])}")
    L.append(f"- JHT old-age savings balance (BPJS, locked): {rp(v['jht'])}")
    debt = F.total_debt(f)
    if debt > 0:
        u = f["debt"]
        L.append(f"- Total debt {rp(debt)}: mortgage {rp(sum(k['balance'] for k in u['mortgage']))}, vehicle "
                 f"{rp(sum(k['balance'] for k in u['vehicles']))}, personal loan (KTA) {rp(u['personal_loan'])}, "
                 f"credit card {rp(u['cc'])}, online lender (pinjol) {rp(u['online_loan'])}; fixed installments "
                 f"{rp(F.monthly_installments(f))}/month")
    if f["default_until"] >= turn:
        L.append(f"- ⚠ Default record: you cannot take credit until {P.START_YEAR + f['default_until']}.")
    if p.get("last_income_year") is not None:
        L.append(f"- Last year: money in {rp(p['last_income_year'])}, regular spending {rp(p['last_spend_year'])}")
    L.append(f"- Current settings: emergency fund {p['emergency_months']:.0f} months of spending; surplus allocation: " +
             ", ".join(f"{k} {x:.0f}%" for k, x in p["alloc"].items() if x > 0))
    L.append("")
    sd = p.get("last_spend_detail")
    if sd:
        L.append("### Last year's spending breakdown")
        L.append("| Item | Per year | Per month |")
        L.append("|---|---|---|")
        lab = dict(LV.LABEL, holiday="holiday", school="children's school", installments="mortgage/vehicle/KTA installments",
                   parent_support="money sent to parents", zakat_charity="zakat & charity",
                   homecoming="Lebaran homecoming trip (mudik)")
        for k, v in sorted(sd.items(), key=lambda kv: -kv[1]):
            if v >= 1000:
                L.append(f"| {lab.get(k, k)} | {rp(v)} | {rp(v / 12)} |")
        L.append("")
    L.append("### Estimated monthly living cost this year (current city, dwelling & family; includes average "
             "homecoming/holiday)")
    saved = (dict(p["spend"]), dict(p["housing"]))
    for ls in ("frugal", "comfortable", "luxury", "very_luxury"):
        pr = P.PRESETS[ls]
        p["spend"].update({k: pr[k] for k in ("food", "transport", "fun", "holiday")})
        if saved[1]["dwelling"] not in ("own_home", "with_parents"):
            p["housing"]["dwelling"] = pr["family"] if (p["family"]["married"] or p["family"]["children"]) else pr["single"]
        L.append(f"- preset `{ls}` ({P.HOUSING_LABEL[p['housing']['dwelling']]}, food {pr['food']}, transport "
                 f"{LV.effective_transport(p)}, holiday {pr['holiday']}): {rp(monthly_living_cost(p, eco['cpi'], prices))}")
    p["spend"], p["housing"] = saved
    L.append(f"- **your current choice: {rp(monthly_living_cost(p, eco['cpi'], prices))}**")
    L.append("")
    if p.get("events") or p.get("apply_notes") or p.get("decision_errors"):
        L.append("## What happened last year")
        for e in p.get("events", []):
            L.append(f"- {e}")
        for e in p.get("apply_notes", []):
            L.append(f"- {e}")
        for e in p.get("decision_errors", []):
            L.append(f"- ⚠ Your decision could not be carried out: {e}")
        L.append("")
    L.append("## News from classmates (alumni group chat)")
    L.append(_gossip(st, pid))
    L.append("")
    # job openings
    vis = M.visible_openings(p, st["openings"]) if not is_student(p) and p["status"] != "internship" else []
    L.append("## Job openings you can apply to (max. 5, list in order of priority)")
    if is_student(p):
        L.append("You are still studying. Focus on your studies. Students in year 3+ can set `internship: true`.")
    elif p["status"] == "internship":
        L.append("You are doing your 1-year medical internship.")
    elif not vis:
        L.append("No suitable openings this year.")
    else:
        L.append("| ID | Track | Position | City | Salary/month | Seats | Other applicants |")
        L.append("|---|---|---|---|---|---|---|")
        for o in vis:
            t = TRACK[o["track"]]
            L.append(f"| {o['id']} | {t.label} | {t.levels[o['level']].name} | {P.CITIES[o['city']]} | "
                     f"{rp(o['salary_lo'])}–{rp(o['salary_hi'])} | {o['slots']} | ±{o['npc']} |")
        L.append("")
        L.append("If you have no job yet, `auto_job_search: true` applies to new openings in the middle of the year "
                 "(also if you are laid off mid-year). If you are married or live in your own home, you are only "
                 "applied to openings in the city where you live; openings may be at a lower level.")
    L.append("")
    so = _study_options(p)
    if so:
        L.append("## `further_study` options")
        L.extend(f"- {x}" for x in so)
        L.append("")
    if not is_student(p):
        L.append("## Business options (`start_business`)")
        L.append("- Business with capital: `{\"kind\": \"business\", \"field\": <field>, \"capital\": <rupiah>, "
                 "\"full_time\": true/false}`; "
                 f"fields: {', '.join(BUSINESS_FIELDS)}")
        po = _practice_options(p)
        if po:
            L.append("- Full-time practice/freelance (no large capital needed): " + "; ".join(po))
        L.append("")
        L.extend(_housing_section(p, eco, prices))
    L.append("Notes on `finance`: `sell` = sell assets now, for example `{\"stocks\": 25}` (≤100 means percent of "
             "holdings) or `{\"gold\": 100000000}` (>100 means a rupiah amount). Time deposits and government bonds can "
             "also be cashed out, for example `{\"deposit\": 100}` (all deposits) or `{\"deposit\": 50000000, "
             "\"bonds\": 100}`; the proceeds go to cash and are then split through `surplus_allocation`. "
             "`sell_house`/`refinance_mortgage` use the property/mortgage number shown in the Finances section "
             "(Property #1 → 1).")
    L.append("")
    L.append("## Answer format")
    L.append("Reply ONLY with one JSON block like this (current values are filled in; change what you want to change):")
    L.append("```json")
    L.append(json.dumps(template(p), ensure_ascii=False, indent=2))
    L.append("```")
    return "\n".join(L)


def _housing_section(p, eco, prices):
    from .sim import Year
    L = []
    cpi = eco["cpi"]
    L.append("## Housing & property")
    city = p["city"] if p["city"] in ("jakarta", "mid_city", "regional") else "mid_city"
    ti = LV.tier(city)
    L.append(f"Monthly rent in {P.CITIES[city]} (suburb zone; center zone ±{P.RENT_CENTER_MULT:.1f}× but without "
             f"traffic/extra commuting costs): " + ", ".join(
                 f"`{k}` {rp(v[ti] * 1e6 * cpi)}" for k, v in P.HOUSING_RENT.items() if k not in ("own_home", "with_parents"))
             + ". `with_parents` only in your hometown (mid-sized city), while unmarried.")
    L.append("")
    L.append("Current property prices (`buy`: kind house/apartment, type, city, zone, condition):")
    L.append("| Type | " + " | ".join(f"{c} {z}" for c in ("jakarta", "mid_city", "regional") for z in ("suburb", "center")) + " |")
    L.append("|---|" + "---|" * 6)
    for type_ in P.PROPERTY_TYPES:
        cells = []
        for c in ("jakarta", "mid_city", "regional"):
            for z in ("suburb", "center"):
                cells.append("-" if type_ == "house_subsidized" and z == "center" else
                             rp(Year.property_price(None, type_, c, z, "new", prices)))
        L.append(f"| `{type_}` | " + " | ".join(cells) + " |")
    L.append("")
    L.append('Example: `"buy": [{"kind": "house", "type": "house_small", "city": "jakarta", "zone": "suburb", '
             '"condition": "new", "down_payment_percent": 20, "tenor": 20, "occupy": true, "sharia": false}]` (a mortgage '
             '(KPR) is taken automatically for the price left after the down payment; `down_payment_percent: 100` = cash). '
             'A property bought with `occupy: true` in the city where you live is moved into right away (`dwelling` '
             'automatically becomes `own_home`).')
    L.append(f"- Condition: `new` (ready to move in), `off_plan` (−{P.OFF_PLAN['discount'] * 100:.0f}%, handover in 1–2 "
             f"yrs, risk of a stalled developer project), `second` (−{P.SECOND_DISCOUNT * 100:.0f}%, plus initial "
             f"renovation {P.SECOND_RENOVATION * 100:.0f}%). Purchase costs {P.BUY_FEES * 100:.0f}% (BPHTB transfer tax, "
             f"notary), selling costs {P.SELL_FEES * 100:.0f}%.")
    L.append(f"- Owning a house: upkeep + property tax (PBB) ±{P.OWN_COST_PCT['house'] * 100:.1f}%/yr of the house value; "
             f"apartment ±{P.OWN_COST_PCT['apartment'] * 100:.1f}%/yr + service charge (IPL). Landed houses can flood "
             f"(higher risk in the suburbs). Properties you do not occupy are rented out automatically (house "
             f"±{P.RENT_YIELD_BY['house'] * 100:.1f}%/yr, apartment ±{P.RENT_YIELD_BY['apartment'] * 100:.1f}%/yr net, "
             f"after vacancy of ±{P.RENT_VACANCY['house'] * 100:.0f}%/{P.RENT_VACANCY['apartment'] * 100:.0f}%).")
    L.append(f"- Conventional mortgage (KPR): fixed rate {P.MORTGAGE['fixed_rate'] * 100:.0f}% for "
             f"{P.MORTGAGE['fixed_years']} yrs, then floating (BI rate + {P.MORTGAGE['float_spread'] * 100:.0f}%, now ±"
             f"{(eco.get('bi_rate', 0.06) + P.MORTGAGE['float_spread']) * 100:.1f}%). Sharia mortgage (`\"sharia\": true`): "
             f"margin fixed at {P.MORTGAGE_SHARIA['margin'] * 100:.1f}% for the whole tenor. FLPP (`house_subsidized`): "
             f"5% fixed, 1% down payment, only for salaries ≤{rp(P.FLPP['max_income_single'] * cpi)} (single) / "
             f"≤{rp(P.FLPP['max_income_married'] * cpi)} (married) & no existing home; you must live in it yourself (it "
             f"cannot be rented out while the FLPP mortgage runs; empty for 12 months = subsidy revoked, the rate becomes "
             f"commercial floating). Minimum down payment 10%, installments on all debts at most 35% of household net "
             f"income.")
    L.append(f"- `refinance_mortgage: [id]` = take over to a new fixed rate (BI rate + "
             f"{P.REFINANCE['fixed_spread'] * 100:.1f}% for {P.REFINANCE['fixed_years']} yrs, cost "
             f"{P.REFINANCE['fee'] * 100:.0f}% of the remaining principal). "
             f"`renovate: {{\"house_id\": id, \"cost\": rupiah}}` adds ±{P.RENOVATION_VALUE_ADD * 100:.0f}% of the cost "
             f"to the value.")
    L.append(f"- Vehicles: motorcycle {rp(P.BIG_COSTS['motorcycle'] * cpi)}, car {rp(P.BIG_COSTS['car'] * cpi)} "
             f"(`{{\"kind\": \"motorcycle\", \"credit\": true}}`); tax+service+insurance ±"
             f"{rp(P.VEHICLE_FIXED['motorcycle'] * 1e6 * cpi)}/{rp(P.VEHICLE_FIXED['car'] * 1e6 * cpi)} per month.")
    L.append("")
    L.append("`spending` choices: food minimal/frugal/comfortable/luxury/very_luxury (minimal damages health), "
             "transport walk/public/ride_hailing/motorcycle/car (motorcycle/car require owning the vehicle), fun "
             "frugal/comfortable/luxury/very_luxury, holiday none/domestic/southeast_asia/long_haul, homecoming "
             "true/false, housekeeper true/false, private_insurance true/false, zakat true/false (2.5% of gross salary "
             "if ≥ nisab), bpjs_class 1/2/3 (self-paid if you are not an office employee), charity_percent 0–30. "
             "Changing `lifestyle` resets all items to its preset.")
    L.append("")
    return L


def template(p):
    return {
        "time": {**{k: round(v) for k, v in p["time"].items()}, "overtime": round(p["overtime"])},
        "career": {"apply": [], "resign": False, "further_study": None, "internship": False, "start_business": None,
                   "close_business": False, "auto_job_search": p["auto_search"],
                   **({"internship_location": p["flags"]["internship_location"]} if p["major"] == "medicine" else {})},
        "residence": {"city": p["city"] if p["city"] in ("jakarta", "mid_city", "regional") else None,
                      "dwelling": p["housing"]["dwelling"], "zone": p["housing"]["zone"]},
        "lifestyle": p["lifestyle"],
        "spending": {k: (round(v, 1) if isinstance(v, float) else v) for k, v in p["spend"].items()},
        "finance": {"emergency_fund_months": round(p["emergency_months"]),
                    "surplus_allocation": {k: round(v) for k, v in p["alloc"].items()},
                    "sell": {}, "buy": [], "borrow": {"personal_loan": 0}, "sell_house": [], "refinance_mortgage": [],
                    "renovate": None},
        "life": {"seek_partner": p["flags"].get("seek_partner", False), "marry": None,
                 "try_for_child": p["flags"].get("try_for_child", False), "children_school": p["family"]["school"],
                 "parent_support_per_month": round(p["family"]["parents_support"]), "pay_parent_bill": False,
                 "partner_job_elsewhere": p["flags"].get("partner_job_elsewhere", "together")},
        "journal": "",
    }
