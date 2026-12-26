"""Shared job market: yearly openings, NPC applicants, simultaneous resolution."""
import random

from . import params as P
from .careers import TRACKS, TRACK, eligible, entry_exp_required


def city_mult(track, city):
    m = track.city_mult if track.city_mult is not None else P.SALARY_CITY_MULT
    return m.get(city, 1.0)


def generate_openings(eco, turn, round_no=1):
    """Openings for turn `turn`, based on the previous year's regime (publicly known)."""
    rng = random.Random(f"{eco['seed']}-openings-{turn}-{round_no}")
    regime = eco["prev_regime"] if eco["history"] else P.START_REGIME
    mult = P.OPENINGS_REGIME_MULT[regime]
    out, n = [], 0
    for t in TRACKS:
        for li in t.open_levels:
            for city in t.cities:
                p = t.open_p * mult
                if t.id.startswith("ce_") and eco.get("infra_budget_cut"):
                    p *= 0.75
                if t.id.startswith("vcd_") and eco.get("ai_wave") and li == 0:
                    p *= 1 - P.AI_WAVE["junior_openings_cut"]
                if t.employer == "startup" and regime != "normal":
                    p *= 0.8
                if round_no == 2:
                    p *= 0.5
                if rng.random() >= min(1.0, p):
                    continue
                n += 1
                lv = t.levels[li]
                slots = (rng.randint(1, 3) if li == 0 else 1) if not t.civil else rng.randint(2, 6)
                cm = city_mult(t, city)
                # USD salaries: follow the exchange rate & global wage growth, not the rupiah wage index
                scale = eco["prices"]["usd"] * P.USD_WAGE_GROWTH ** turn if t.usd else eco["wage_index"]
                out.append({
                    "id": f"L{P.START_YEAR + turn}-{round_no}{n:03d}", "track": t.id, "level": li, "city": city,
                    "slots": slots, "npc": max(1, round(slots * t.npc_ratio * (1 + 0.5 * li) * rng.uniform(0.7, 1.3))),
                    "salary_lo": lv.lo * cm * scale * 1e6,
                    "salary_hi": lv.hi * cm * scale * 1e6,
                })
    return out


def person_score(p, track, rng, cross_mult):
    a = p["attr"]
    w = track.weights
    exp_ = min(p["experience"], 12)
    gpa_w = 1.0 if p["experience"] < 3 else 0.3
    s = (2.0 * a["core_skill"] * cross_mult / 100
         + gpa_w * (p.get("gpa", 3.0) - 3.0)
         + 0.12 * exp_
         + (0.6 + w.get("networking", 0)) * a["networking"] / 100
         + (0.3 + w.get("english", 0)) * a["english"] / 100
         + w.get("portfolio", 0) * a["portfolio"] / 100
         + (0.15 if "masters" in p["certs"] else 0.0)
         + P.SCORE["ptn_top"] * max(0.0, 1 - p["experience"] / 5)   # the university name matters early in a career
         + rng.gauss(0, P.SCORE["noise"]))
    return s


def npc_mu(track, level):
    # NPC applicants for senior positions are also experienced & highly skilled
    return track.npc_mu + 0.12 * entry_exp_required(track, level) + 0.6 * level


def cross_mult(p, track):
    if p["major"] in track.majors:
        return 1.0
    if track.open_to_all:
        return 0.8
    return P.SCORE["cross_field_skill"]


def visible_openings(p, openings, limit=30):
    """Openings this person may apply for, sorted: own field first, then salary."""
    rows, group = [], {}        # eligibility depends only on (track, level), so check each pair once
    for o in openings:
        k = (o["track"], o["level"])
        g = group.get(k)
        if g is None:
            t = TRACK[k[0]]
            home = p["major"] in t.majors
            ok = eligible(p, t, k[1])[0] and (home or k[1] == 0)
            g = group[k] = (0 if home else 1) if ok else -1
        if g >= 0:
            rows.append((g, -o["salary_hi"], o))
    rows.sort(key=lambda r: (r[0], r[1]))
    return [r[2] for r in rows[:limit]]


def resolve(applications, openings, people, eco, turn, round_no=1):
    """applications: {pid: [opening_id,...] (preference order)}. Returns {pid: opening or None} + log."""
    rng = random.Random(f"{eco['seed']}-hire-{turn}-{round_no}")
    by_id = {o["id"]: o for o in openings}
    # score all applicants
    cand = {}     # oid -> list of (score, pid or None)
    for oid, o in by_id.items():
        applicants = [pid for pid, lst in applications.items() if oid in lst]
        if not applicants:
            continue
        t = TRACK[o["track"]]
        mu = npc_mu(t, o["level"])
        lst = [(rng.gauss(mu, 0.6), None) for _ in range(o["npc"])]
        for pid in applicants:
            prng = random.Random(f"{eco['seed']}-score-{turn}-{round_no}-{pid}-{oid}")
            lst.append((person_score(people[pid], t, prng, cross_mult(people[pid], t)), pid))
        lst.sort(key=lambda x: -x[0])
        cand[oid] = lst
    # staged acceptance: each person accepts the offer they prefer most
    declined = {oid: set() for oid in cand}
    result = {}
    for _ in range(10):
        offers = {}
        for oid, lst in cand.items():
            slots = by_id[oid]["slots"]
            taken = 0
            for score, pid in lst:
                if taken >= slots:
                    break
                if pid is not None and pid in declined[oid]:
                    continue
                taken += 1
                if pid is not None:
                    offers.setdefault(pid, []).append(oid)
        changed = False
        result = {}
        for pid, oids in offers.items():
            pref = applications[pid]
            best = min(oids, key=lambda x: pref.index(x))
            result[pid] = best
            for x in oids:
                if x != best and pid not in declined[x]:
                    declined[x].add(pid)
                    changed = True
        if not changed:
            break
    out, info = {}, {}
    for pid in applications:
        oid = result.get(pid)
        out[pid] = by_id[oid] if oid else None
        # report the ranking so the agent can learn
        notes = []
        for x in applications[pid]:
            if x not in cand:
                continue
            rank = next(i for i, (_, q) in enumerate(cand[x]) if q == pid) + 1
            notes.append(f"{x}: ranked {rank} of {len(cand[x])} applicants for {by_id[x]['slots']} seats")
        info[pid] = notes
    return out, info


def offer_salary(o, p, rng):
    """Starting salary when hired: position within the range is set by skill."""
    q = min(1.0, max(0.0, 0.15 + 0.6 * (p["attr"]["core_skill"] - 40) / 60 + rng.gauss(0, 0.1)))
    sal = o["salary_lo"] + (o["salary_hi"] - o["salary_lo"]) * q
    if "masters" in p["certs"]:
        sal *= 1.05
    if p.get("job") and p["job"].get("salary"):
        sal = max(sal, p["job"]["salary"] * rng.uniform(1.10, 1.25)) if o["level"] >= p["job"]["level"] else sal
        sal = min(sal, o["salary_hi"] * 1.15)
    return sal
