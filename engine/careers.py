"""Career tracks per major. Salary = Jakarta monthly salary range, million rupiah at 2026 prices.

Salary ranges [DATA] from research/karier_A.md & karier_B.md, except those marked [A] (assumption).
min_years, promo, layoff per level = [ASSUMPTION] (the research found no per-year data).
"""
from dataclasses import dataclass, field


@dataclass
class Level:
    name: str
    lo: float
    hi: float
    min_years: int = 2
    promo: float = 0.0
    layoff: float = 0.03
    req: tuple = ()          # required certificates, e.g. ("advocate",)


@dataclass
class Track:
    id: str
    label: str
    employer: str            # startup/corporate/soe/government/law_firm/hospital/school/remote
    majors: tuple            # "home" majors (full skill)
    levels: list
    open_to_all: bool = False        # entry level accepts other majors (skill counted at 50%)
    cities: tuple = ("jakarta", "mid_city", "regional")
    city_mult: dict = None           # None -> params.SALARY_CITY_MULT
    npc_mu: float = 1.9              # average strength of NPC applicants (calibrated)
    npc_ratio: float = 6             # NPC applicants per slot
    open_p: float = 0.8              # chance of an opening per (level, city) per year
    open_levels: tuple = (0, 1, 2)   # levels that post external openings
    weights: dict = field(default_factory=dict)   # extra weights: english, portfolio, networking
    usd: bool = False                # salary follows the USD exchange rate
    civil: bool = False              # government pay scale (periodic raises), no layoffs
    req_major: tuple = ()            # major requirement (besides certificates)
    note: str = ""


L = Level
FLAT = {"jakarta": 1.0, "mid_city": 1.0, "regional": 1.0}

TRACKS = [
    # ------------------------------------------------------------ COMPUTER SCIENCE
    Track("it_corporate", "Software engineer at a corporation/bank", "corporate", ("computer_science",), [
        L("Junior Engineer", 6, 10, 2, .35, .03), L("Mid Engineer", 9, 18, 2, .25, .03),
        L("Senior Engineer", 15, 35, 3, .15, .03), L("Lead / Engineering Manager", 25, 50, 3, .08, .03),
        L("Head of Engineering", 60, 150, 99, 0, .05)], weights={"portfolio": 0.5}),
    Track("it_startup", "Software engineer at a startup/unicorn", "startup", ("computer_science",), [
        L("Junior Engineer", 8, 14, 2, .35, .08), L("Mid Engineer", 13, 25, 2, .25, .08),
        L("Senior Engineer", 22, 50, 3, .15, .06), L("Lead / Engineering Manager", 35, 75, 3, .08, .06),
        L("VP Engineering", 90, 200, 99, 0, .10)], cities=("jakarta",), npc_mu=2.4, npc_ratio=10,
        weights={"portfolio": 0.8, "english": 0.3}, note="unicorn x1.5-2.5 corporate [DATA]"),
    Track("it_soe", "IT at a state-owned enterprise (BUMN)", "soe", ("computer_science",), [
        L("IT Staff", 6, 9, 3, .30, .01), L("Senior IT", 9, 16, 4, .20, .01),
        L("IT Manager", 20, 35, 5, .08, .01), L("VP IT", 40, 70, 99, 0, .01)], npc_mu=2.2, npc_ratio=30,
        open_levels=(0,)),
    Track("it_remote", "Remote engineer for a foreign company", "remote", ("computer_science",), [
        L("Remote Engineer", 30, 55, 3, .20, .10), L("Remote Senior/Staff", 50, 80, 99, 0, .10)],
        cities=("jakarta", "mid_city", "regional"), city_mult=FLAT, npc_mu=4.3, npc_ratio=25, open_p=0.35,
        open_levels=(0,), weights={"english": 1.0, "portfolio": 0.6}, usd=True,
        note="practical requirement: experience >=5 yrs, strong English"),
    Track("it_civil", "Civil servant (PNS), computer specialist", "government", ("computer_science",), [
        L("First Expert (IIIa)", 6, 10, 4, .80, 0), L("Junior Expert (IIIc)", 8, 13, 4, .70, 0),
        L("Mid Expert (IVa)", 11, 17, 99, 0, 0)], city_mult=FLAT, civil=True, npc_mu=1.8, npc_ratio=16,
        open_levels=(0,), open_p=0.5),
    # ------------------------------------------------------------ MEDICINE
    Track("dr_general", "General practitioner at a private clinic/hospital", "hospital", ("medicine",), [
        L("General Practitioner", 6, 15, 5, .30, .05, ("doctor",)), L("Senior General Practitioner", 10, 20, 99, 0, .04, ("doctor",))],
        city_mult={"jakarta": 1.0, "mid_city": 0.75, "regional": 0.55}, npc_mu=1.6, npc_ratio=3,
        open_levels=(0, 1), req_major=("medicine",)),
    Track("dr_civil", "Civil-servant (PNS/PPPK) GP at a community health centre", "government", ("medicine",), [
        L("First Expert Doctor", 6, 12, 4, .80, 0, ("doctor",)), L("Junior Expert Doctor", 9, 15, 99, 0, 0, ("doctor",))],
        city_mult={"jakarta": 1.0, "mid_city": 1.0, "regional": 1.15}, civil=True, npc_mu=1.8, npc_ratio=8,
        open_levels=(0,), open_p=0.5, req_major=("medicine",)),
    Track("dr_specialist", "Specialist doctor", "hospital", ("medicine",), [
        L("New specialist", 20, 40, 5, .50, .01, ("doctor", "specialist")),
        L("Established specialist", 40, 100, 99, 0, .01, ("doctor", "specialist"))],
        city_mult={"jakarta": 1.0, "mid_city": 0.95, "regional": 1.1}, npc_mu=1.5, npc_ratio=1.5,
        open_levels=(0, 1), req_major=("medicine",), note="remote (3T) regions +Rp30 mn/month (Perpres 81/2025) [DATA]"),
    # ------------------------------------------------------------ ACCOUNTING
    Track("acc_big4", "Big 4 audit firm (KAP) auditor", "corporate", ("accounting",), [
        L("Associate", 7, 12, 2, .40, .03), L("Senior Associate", 13, 25, 2, .30, .03),
        L("Supervisor", 20, 30, 2, .25, .03), L("Manager", 27, 40, 3, .15, .03),
        L("Senior Manager", 45, 60, 3, .08, .03), L("Partner", 80, 200, 99, 0, .01, ("cpa",))],
        cities=("jakarta", "mid_city"), npc_mu=2.3, npc_ratio=8, open_levels=(0, 1),
        req_major=("accounting", "management"), note="Partner [A]; busy season >60 hours/week"),
    Track("acc_industry", "Accountant/finance at a private company", "corporate", ("accounting",), [
        L("Staff Accountant", 5, 10, 2, .30, .04), L("Senior Accountant", 9, 20, 3, .20, .04),
        L("Finance Manager", 25, 60, 4, .10, .04), L("CFO / Financial Controller", 50, 170, 99, 0, .05)],
        open_levels=(0, 1, 2), open_to_all=True),
    Track("acc_soe", "Accountant at a state-owned enterprise (BUMN)", "soe", ("accounting",), [
        L("Finance Staff", 6, 9, 3, .30, .02), L("Senior Finance Officer", 9, 16, 4, .20, .02),
        L("Finance Manager", 20, 35, 5, .08, .02), L("VP Finance", 40, 70, 99, 0, .02)],
        npc_mu=2.2, npc_ratio=30, open_levels=(0,)),
    Track("acc_civil", "Civil servant (PNS) at the tax office/audit board (DJP/BPK)", "government", ("accounting",), [
        L("First Expert Auditor", 8, 13, 4, .80, 0), L("Junior Expert", 11, 17, 4, .70, 0),
        L("Mid Expert", 15, 24, 99, 0, 0)], city_mult=FLAT, civil=True, npc_mu=1.9, npc_ratio=16,
        open_levels=(0,), open_p=0.5, req_major=("accounting", "management", "law")),
    # ------------------------------------------------------------ CIVIL ENGINEERING
    Track("ce_contractor", "Contractor (state-owned or private)", "corporate", ("civil_engineering",), [
        L("Site Engineer", 5.5, 8, 3, .30, .06), L("Field Supervisor", 9, 15, 3, .20, .06),
        L("Site Manager", 15, 25, 4, .12, .05), L("Project Manager", 20, 50, 5, .06, .05),
        L("Project Director", 50, 100, 99, 0, .04)], city_mult={"jakarta": 1.0, "mid_city": 0.85, "regional": 0.85},
        open_levels=(0, 1, 2), req_major=("civil_engineering",), note="project postings; sensitive to public-works budget"),
    Track("ce_consultant", "Design/supervision consultant", "corporate", ("civil_engineering",), [
        L("Consulting Engineer", 5, 7.5, 3, .25, .04), L("Senior Engineer", 8, 14, 4, .15, .04),
        L("Team Leader", 15, 30, 99, 0, .04)], open_levels=(0, 1), req_major=("civil_engineering",)),
    Track("ce_mining", "Civil engineer in mining/oil & gas", "corporate", ("civil_engineering",), [
        L("Mining Engineer", 10, 16, 3, .25, .07), L("Senior Engineer", 16, 30, 4, .15, .07),
        L("Superintendent", 30, 60, 99, 0, .07)], cities=("regional",), city_mult=FLAT, npc_mu=2.3, npc_ratio=10,
        open_levels=(0, 1), req_major=("civil_engineering",), note="x1.5-2.5 contractor [DATA]; commodity cycle"),
    Track("ce_civil", "Civil servant (PNS) at the Ministry of Public Works", "government", ("civil_engineering",), [
        L("First Expert Roads & Bridges Engineer", 9, 12, 4, .80, 0), L("Junior Expert", 11, 15, 4, .70, 0),
        L("Mid Expert", 14, 20, 99, 0, 0)], city_mult=FLAT, civil=True, npc_mu=1.9, npc_ratio=16,
        open_levels=(0,), open_p=0.5, req_major=("civil_engineering",)),
    # ------------------------------------------------------------ LAW
    Track("law_firm_small", "Small/mid-size law firm", "law_firm", ("law",), [
        L("Junior Associate", 3.5, 7, 2, .30, .06), L("Associate (advocate)", 8, 12, 3, .25, .05, ("advocate",)),
        L("Senior Associate", 20, 25, 5, .10, .05, ("advocate",)), L("Small-firm Partner", 30, 60, 99, 0, .03, ("advocate",))],
        npc_mu=1.6, npc_ratio=5, open_levels=(0, 1), req_major=("law",), note="Small-firm Partner [A]"),
    Track("law_firm_top", "Top-tier law firm", "law_firm", ("law",), [
        L("Junior Associate", 12, 18, 2, .35, .05), L("Mid Associate", 20, 35, 3, .30, .05, ("advocate",)),
        L("Senior Associate", 45, 70, 4, .15, .05, ("advocate",)), L("Partner", 100, 200, 99, 0, .02, ("advocate",))],
        cities=("jakarta",), npc_mu=2.9, npc_ratio=20, open_levels=(0, 1), req_major=("law",),
        weights={"english": 1.0}, note="Junior [A]; partner needs networking>=60"),
    Track("law_inhouse", "In-house corporate legal", "corporate", ("law",), [
        L("Legal Staff", 6, 7.3, 3, .25, .05), L("Legal Officer", 10, 20, 3, .20, .05),
        L("Legal Counsel", 25, 55, 4, .15, .05), L("Legal Manager", 40, 75, 5, .08, .05),
        L("General Counsel", 140, 150, 99, 0, .04)], open_levels=(0, 1, 2), req_major=("law",),
        note="Legal Officer [A]"),
    Track("law_prosecutor", "Prosecutor (civil servant)", "government", ("law",), [
        L("Junior Associate Prosecutor", 6, 9, 4, .90, 0), L("First Prosecutor", 9, 14, 4, .80, 0),
        L("Mid Prosecutor", 14, 22, 99, 0, 0)], city_mult=FLAT, civil=True, npc_mu=2.0, npc_ratio=30,
        open_levels=(0,), open_p=0.5, req_major=("law",), note="levels 2-3 [A]"),
    Track("law_judge", "Judge", "government", ("law",), [
        L("Trainee Judge", 6, 9, 3, .90, 0), L("First Judge", 46.7, 60, 6, .60, 0),
        L("Mid Judge", 70, 110, 99, 0, 0)], city_mult=FLAT, civil=True, npc_mu=2.4, npc_ratio=60,
        open_levels=(0,), open_p=0.3, req_major=("law",), note="allowances PP 42/2025 [DATA]; trainee duration [A]"),
    # ------------------------------------------------------------ MANAGEMENT
    Track("mgmt_soe", "State-owned enterprise (BUMN) management trainee", "soe", ("management",), [
        L("Management Trainee / Staff", 5, 8, 2, .40, .01), L("Officer", 10, 15, 4, .25, .01),
        L("Assistant Manager", 15, 22, 4, .18, .01), L("Manager", 27, 30, 5, .12, .01),
        L("Branch Manager / GM", 68, 74, 99, 0, .01)], open_to_all=True, npc_mu=2.2, npc_ratio=30,
        open_levels=(0,), note="Assistant Manager [A]"),
    Track("mgmt_corporate", "Corporate sales/marketing", "corporate", ("management",), [
        L("Sales/Marketing Executive", 4, 15, 2, .30, .06), L("Brand / Key Account Manager", 12, 35, 3, .20, .06),
        L("Sales/Marketing Manager", 25, 45, 4, .12, .06), L("Director / GM", 80, 160, 99, 0, .05)],
        open_to_all=True, open_levels=(0, 1, 2), note="Manager raised to be > KAM [A]"),
    Track("mgmt_startup", "Startup business/operations", "startup", ("management",), [
        L("Associate", 6, 12, 2, .35, .08), L("Senior Associate / Lead", 12, 25, 3, .20, .08),
        L("Manager", 25, 45, 4, .10, .08), L("Head", 50, 100, 99, 0, .10)],
        cities=("jakarta",), open_to_all=True, npc_mu=2.3, npc_ratio=10, open_levels=(0, 1), note="all [A]"),
    Track("civil_general", "Civil servant (PNS), administration/analyst (general)", "government", ("management",), [
        L("First Expert Analyst (IIIa)", 5, 8, 4, .90, 0), L("Junior Expert", 7, 11, 4, .70, 0),
        L("Mid Expert", 10, 15, 99, 0, 0)], city_mult=FLAT, civil=True, open_to_all=True, npc_mu=1.9,
        npc_ratio=16, open_levels=(0,), open_p=0.6, note="base pay 2.8-4.6 + performance allowance [DATA]"),
    # ------------------------------------------------------------ VISUAL COMMUNICATION DESIGN
    Track("vcd_agency", "Agency/in-house designer", "corporate", ("vcd",), [
        L("Junior Designer", 5, 6, 2, .30, .08), L("Graphic Designer (+AI)", 8, 11, 3, .20, .08),
        L("Senior / Art Director", 12, 20, 4, .12, .07), L("Creative Director", 25, 50, 99, 0, .06)],
        city_mult={"jakarta": 1.0, "mid_city": 0.75, "regional": 0.65}, npc_mu=1.8, npc_ratio=8,
        open_levels=(0, 1, 2), weights={"portfolio": 1.2}, note="AD & CD [A]"),
    Track("vcd_uiux", "UI/UX designer for digital products", "startup", ("vcd", "computer_science"), [
        L("UI/UX Designer", 5.4, 9.5, 2, .25, .08), L("Mid Product Designer", 8, 14, 3, .20, .08),
        L("Senior Product Designer", 12, 28, 3, .12, .06), L("Design Lead", 20, 40, 99, 0, .06)],
        cities=("jakarta", "mid_city"), npc_mu=2.1, npc_ratio=10, open_levels=(0, 1, 2),
        weights={"portfolio": 1.2, "english": 0.3}, note="levels 2-4: IT track x0.8 [A]"),
    # ------------------------------------------------------------ EDUCATION
    Track("teacher_honorary", "Honorary (contract) teacher at a public school", "school", ("education",), [
        L("Honorary Teacher", 1.0, 3.0, 99, 0, .05)], city_mult=FLAT, npc_mu=1.2, npc_ratio=2, open_p=1.0,
        open_levels=(0,), req_major=("education",), note="primary ~1.2; senior high ~2.7 [DATA]"),
    Track("teacher_pppk", "PPPK (government contract) teacher", "government", ("education",), [
        L("PPPK Grade IX", 3.2, 5.3, 4, .90, .02), L("PPPK Grade IX (periodic raise)", 3.8, 6.0, 99, 0, .02)],
        city_mult=FLAT, civil=True, npc_mu=9, npc_ratio=1, open_p=0.0, open_levels=(), req_major=("education",),
        note="entry via the annual PPPK selection, not openings"),
    Track("teacher_civil", "Civil-servant (PNS) teacher", "government", ("education",), [
        L("First Expert Teacher (IIIa)", 4, 7, 4, .90, 0), L("Junior Expert Teacher", 5, 8.5, 4, .70, 0),
        L("Mid Expert Teacher", 6.5, 11, 99, 0, 0)], city_mult=FLAT, civil=True, npc_mu=1.9, npc_ratio=16,
        open_levels=(0,), open_p=0.6, req_major=("education",),
        note="base pay + regional allowance [A]; +teacher allowance 1x base pay with PPG"),
    Track("teacher_private", "Teacher at a private foundation school", "school", ("education",), [
        L("Foundation Teacher", 2, 5, 4, .15, .05), L("Senior Teacher / Vice Principal", 4, 8, 5, .10, .05),
        L("Principal", 7, 15, 99, 0, .04)], npc_mu=1.6, npc_ratio=4, open_levels=(0, 1),
        req_major=("education",), note="all [A]; premium private schools pay more"),
]

TRACK = {t.id: t for t in TRACKS}

# special rules per major
TEACHER_ALLOWANCE_TRACKS = ("teacher_pppk", "teacher_civil", "teacher_honorary", "teacher_private")   # professional allowance (TPG) with PPG
TEACHER_ALLOWANCE_NON_CIVIL = 2.0       # million/month [DATA]
TEACHER_ALLOWANCE_CIVIL_FRAC_BASE = 0.55   # TPG = 1x base pay; base pay ~55% of the total salary in the table [A]

# independent professional practice (status 'self_employed' with a special kind)
PRACTICE = {
    "notary": {"req": ("notary_masters",), "median": 25.0, "sigma": 0.8, "label": "Notary office"},   # [A] no data
    "doctor_practice": {"req": ("doctor",), "median": 8.0, "sigma": 0.5, "label": "Independent doctor's practice"},
    "freelance_design": {"req": (), "majors": ("vcd",), "median": 5.0, "sigma": 0.5, "label": "Local freelance design", "p_zero_month": 0.20},
    "freelance_global": {"req": (), "majors": ("vcd", "computer_science"), "median": 12.0, "sigma": 0.6, "label": "Freelance for foreign clients (USD)", "usd": True,
                         "p_lose": 0.25},
    "freelance_it": {"req": (), "majors": ("computer_science",), "median": 9.0, "sigma": 0.6, "label": "Freelance software"},
    "private_tutoring": {"req": (), "median": 4.0, "sigma": 0.4, "label": "Independent tutoring/private lessons"},
}


def entry_exp_required(track: Track, level_idx: int) -> float:
    """Minimum experience (years) to apply for a given level from outside."""
    k = (track.id, level_idx)
    if k not in _ENTRY_EXP:
        _ENTRY_EXP[k] = 0.7 * sum(lv.min_years for lv in track.levels[:level_idx] if lv.min_years < 99)
    return _ENTRY_EXP[k]


_ENTRY_EXP = {}


def eligible(person, track: Track, level_idx: int) -> tuple:
    """(may_apply, reason_if_not)."""
    lv = track.levels[level_idx]
    if track.req_major and person["major"] not in track.req_major:
        if not (track.id.startswith("teacher_") and "teacher_cert" in person["certs"]):
            return False, "major does not match"
    if person["major"] not in track.majors and not track.open_to_all and not track.req_major:
        if level_idx > 0:
            return False, "cross-field applicants can only apply at entry level"
    for c in lv.req:
        if c not in person["certs"]:
            return False, f"requires certificate {c}"
    if person["experience"] + 0.01 < entry_exp_required(track, level_idx):
        return False, "not enough experience"
    if track.id == "it_remote" and person["experience"] < 4:
        return False, "not enough experience"
    return True, ""
