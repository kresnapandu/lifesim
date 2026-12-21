"""All simulation parameters. Money amounts are in rupiah at 2026 PRICES unless stated otherwise.

Tags: [DATA] = from research/*.md, [ASSUMPTION] = our own design. See RULES.md.
"""

MN = 1_000_000

START_YEAR = 2027          # first turn starts 1 August 2027, age 18
N_TURNS = 22               # until August 2049, age 40
TURN_START_MONTH = 8

PEOPLE = [
    ("andi", "Andi", "computer_science"),
    ("bunga", "Bunga", "medicine"),
    ("citra", "Citra", "accounting"),
    ("dimas", "Dimas", "civil_engineering"),
    ("eka", "Eka", "law"),
    ("fajar", "Fajar", "management"),
    ("gita", "Gita", "vcd"),
    ("hadi", "Hadi", "education"),
]
GENDER = {"andi": "M", "bunga": "F", "citra": "F", "dimas": "M", "eka": "F", "fajar": "M", "gita": "F", "hadi": "M"}
GENDER_LABEL = {"M": "male", "F": "female"}
# A partner is always an NPC of the opposite sex. The order matches the old list so random-number use does not change:
# the drawn name is swapped with its counterpart in the other column if its gender equals the agent's.
PARTNER_NAMES = ["Rani", "Yoga", "Sari", "Bayu", "Dewi", "Rizky", "Nadia", "Arif", "Lestari", "Tomi"]
PARTNER_SWAP = {"Rani": "Yoga", "Yoga": "Rani", "Sari": "Bayu", "Bayu": "Sari", "Dewi": "Rizky", "Rizky": "Dewi",
                "Nadia": "Arif", "Arif": "Nadia", "Lestari": "Tomi", "Tomi": "Lestari"}
PARTNER_GENDER = {"Rani": "F", "Sari": "F", "Dewi": "F", "Nadia": "F", "Lestari": "F",
                  "Yoga": "M", "Bayu": "M", "Rizky": "M", "Arif": "M", "Tomi": "M"}


def partner_name_for(pid, name):
    """NPC partner name for agent `pid`: always the opposite sex."""
    return PARTNER_SWAP[name] if PARTNER_GENDER.get(name) == GENDER.get(pid) else name

MAJOR_LABEL = {
    "computer_science": "Computer Science", "medicine": "Medicine", "accounting": "Accounting",
    "civil_engineering": "Civil Engineering", "law": "Law", "management": "Business Management",
    "vcd": "Visual Communication Design", "education": "Education (Teacher)",
}

# ---------------------------------------------------------------- starting point
START = {
    "savings": 10 * MN,                  # [ASSUMPTION]
    "monthly_allowance": 2.5 * MN,       # [ASSUMPTION] from parents while at university
    "attributes": {"core_skill": 20, "networking": 10, "english": 40, "portfolio": 0,
                   "health": 90, "stress": 20, "happiness": 60},
}

# study length (turns) until bachelor's degree / professional stage; parents pay until duration + 1 [ASSUMPTION]
STUDY_YEARS = {"medicine": 6}             # 4 preclinical + start of clinical rotation (koas), 2 koas; then 1-year internship
DEFAULT_STUDY_YEARS = 4
# tuition (UKT) per year (2 semesters) — UGM 2026/27 bracket 4 [DATA]; Medicine middle bracket [ASSUMPTION on bracket]
TUITION_PER_YEAR = {
    "computer_science": 2 * 6.15 * MN, "medicine": 2 * 14.0 * MN, "accounting": 2 * 4.6 * MN,
    "civil_engineering": 2 * 6.15 * MN, "law": 2 * 4.6 * MN, "management": 2 * 4.6 * MN,
    "vcd": 2 * 6.15 * MN, "education": 2 * 3.0 * MN,
}

# ---------------------------------------------------------------- macro economy
REGIMES = ["normal", "stress", "recession", "crisis"]
REGIME_LABEL = {"normal": "Normal", "stress": "Financial stress", "recession": "Recession",
                "crisis": "Severe crisis"}
# annual transition probabilities [DATA frequency 6 shocks / 30 yrs -> 19%/yr]
REGIME_TRANSITION = {
    "normal":    {"normal": 0.81, "stress": 0.13, "recession": 0.05, "crisis": 0.01},
    "stress":    {"normal": 0.62, "stress": 0.30, "recession": 0.07, "crisis": 0.01},
    "recession": {"normal": 0.75, "stress": 0.15, "recession": 0.10, "crisis": 0.00},
    "crisis":    {"normal": 0.30, "stress": 0.30, "recession": 0.10, "crisis": 0.30},
}
START_REGIME = "stress"      # [DATA] conditions in Dec 2026
START_BI_RATE = 0.06         # [DATA]
START_INFLATION = 0.030      # [DATA] Nov 2026 3.01%

INFLATION = {"mean": 0.030, "sd": 0.012, "rho": 0.5, "floor": 0.005}   # [DATA->param]
INFLATION_REGIME_ADD = {"normal": 0.0, "stress": 0.015, "recession": -0.005, "crisis": 0.30}
BI_SPREAD = {"normal": 0.025, "stress": 0.040, "recession": 0.015, "crisis": 0.08}
GDP = {"normal": (0.050, 0.005), "stress": (0.045, 0.005), "recession": (-0.03, 0.01),
       "crisis": (-0.12, 0.02)}

# annual arithmetic returns (mean, sd) per regime, nominal IDR
ASSET_RETURNS = {
    # Correction 18 Dec 2026: per-regime numbers chosen so the LONG-RUN AVERAGE (regime frequency weights
    # ~72/21/6/1%) matches the table in RULES §6.3: stocks ~10%, gold ~8%, fixed-income fund (RDPT) ~6%. The old
    # version used the table numbers for the normal regime only -> stocks averaged -3.4%/yr (median CAGR), gold ~10.7%,
    # RDPT ~4%.
    "stocks":       {"normal": (0.16, 0.22), "stress": (-0.02, 0.18), "recession": (-0.12, 0.22), "crisis": (-0.45, 0.20)},
    "gold":         {"normal": (0.045, 0.15), "stress": (0.18, 0.15), "recession": (0.10, 0.15), "crisis": (0.50, 0.25)},
    "fixed_income": {"normal": (0.085, 0.05), "stress": (-0.01, 0.05), "recession": (0.03, 0.05), "crisis": (-0.10, 0.08)},
    # Correction 19 Dec 2026: rupiah depreciation calibrated to 2000-2025 history (+-2-3%/yr); the old version had
    # normal +3%, stress +15%, recession +8% -> average 6.5%/yr (median CAGR 5.6%). Now average 3.2%, median CAGR 2.4%.
    "usd":          {"normal": (0.0, 0.07), "stress": (0.10, 0.08), "recession": (0.06, 0.08), "crisis": (0.70, 0.30)},
    # Correction 19 Dec 2026: houses/apartments also calibrated to the table average (house 3%, apt 1%); the old
    # version had normal 3%/1%, stress 0.5%/−1.5% -> average 2.0% / 0.0% per year.
    "house":        {"normal": (0.04, 0.03), "stress": (0.015, 0.025), "recession": (-0.02, 0.03), "crisis": (-0.08, 0.05)},
    "apartment":    {"normal": (0.02, 0.03), "stress": (-0.005, 0.03), "recession": (-0.04, 0.04), "crisis": (-0.12, 0.06)},
}
# Bitcoin is not tied to the domestic regime: crash years 25% [DATA 3 of 11 yrs]
BTC = {"p_crash": 0.25, "crash": (-0.60, 0.15), "normal": (0.40, 0.60)}
# daily correlation between (stocks, gold, usd)  [DATA->param]
CORR = [[1.0, 0.0, -0.5], [0.0, 1.0, 0.5], [-0.5, 0.5, 1.0]]

RENT_YIELD = 0.035           # net rent on an investment house [ASSUMPTION]
DEPOSIT_SPREAD = 0.015       # time deposit = BI rate - 1.5pp [DATA]
DEPOSIT_TAX = 0.20
SBN_SPREAD = -0.0025         # retail government bond (SBN) coupon ~ BI rate - 0.25pp [DATA ORI/SBR vs BI]
SBN_TAX = 0.10
SAVINGS_RATE = 0.0075
GOLD_SPREAD = 0.05           # gold buy-sell spread
PROPERTY_TXN = 0.08          # house transaction cost

WAGE_REAL_GROWTH = 0.015     # wage index = inflation + 1.5pp [ASSUMPTION]
USD_WAGE_GROWTH = 1.01       # remote salaries in USD rise 1%/yr [ASSUMPTION]
TAX_ALLOWANCE_2027_BUMP = (0.10, 0.25)   # [ASSUMPTION] policy event (PTKP non-taxable income raised)

# ---------------------------------------------------------------- taxes & deductions [DATA]
INCOME_TAX_BRACKETS = [(60 * MN, 0.05), (250 * MN, 0.15), (500 * MN, 0.25), (5000 * MN, 0.30), (float("inf"), 0.35)]
TAX_ALLOWANCE_BASE = 54 * MN          # PTKP (non-taxable income)
TAX_ALLOWANCE_MARRIED = 4.5 * MN
TAX_ALLOWANCE_DEPENDENT = 4.5 * MN
JOB_EXPENSE_DEDUCTION = (0.05, 6 * MN)   # biaya jabatan
BPJS = {"jht": 0.02, "jp": 0.01, "jp_cap": 10.5 * MN, "kes": 0.01, "kes_cap": 12 * MN}
JHT_EMPLOYER = 0.037          # also goes into the JHT balance
SMALL_BUSINESS_TAX = (0.005, 500 * MN)  # 0.5% of turnover, exempt up to Rp500 mn/yr

# ---------------------------------------------------------------- credit [DATA]
MORTGAGE = {"fixed_rate": 0.07, "fixed_years": 3, "float_spread": 0.06, "tenor": 20, "min_dp": 0.10,
            "max_dti": 0.35}
FLPP = {"rate": 0.05, "max_price": 185 * MN, "max_income_single": 12 * MN, "max_income_married": 14 * MN,
        "tenor": 20}
CAR_LOAN = {"rate": 0.10, "tenor": 5, "min_dp": 0.20}
PERSONAL_LOAN = {"rate": 0.22, "limit_x_salary": 3}       # KTA (unsecured personal loan)
CC = {"rate": 0.21, "limit_x_salary": 3, "min_limit": 5 * MN}
ONLINE_LOAN = {"rate": 0.75, "limit_x_salary": 0.30, "min_limit": 3 * MN}   # online lender (pinjol)
# Online lending (pinjol) rules change over time (correction 20 Dec 2026). Data: SEOJK 19/2023 cut the cap on economic
# benefit for consumer pinjol in stages (0.3%/day 2024 -> 0.2% 2025 -> planned 0.1% 2026); OJK revision Dec 2024 (SP-214):
# 0.3%/day for tenor <6 months, 0.2%/day for tenor >6 months. Total cost still capped at 100% of principal. Regimes &
# transition probabilities [ASSUMPTION].
ONLINE_LOAN_POLICY = {
    "strict":   {"rate": 0.365, "limit_x_salary": 0.20, "label": "OJK tightens online lending (pinjol): interest capped at ±0.1%/day, limit 20% of salary"},
    "standard": {"rate": 0.75,  "limit_x_salary": 0.30, "label": "standard online lending (pinjol) rules: interest ±0.2%/day (±75%/yr), limit 30% of salary"},
    "loose":    {"rate": 1.10,  "limit_x_salary": 0.40, "label": "OJK loosens online lending (pinjol): interest capped at ±0.3%/day, limit 40% of salary"},
}
ONLINE_LOAN_POLICY_START = "standard"
ONLINE_LOAN_POLICY_MOVE = {"standard": {"strict": 0.12, "loose": 0.03}, "strict": {"standard": 0.10}, "loose": {"standard": 0.35}}
ONLINE_LOAN_LOOSEN_BAD_YEAR = 3.0     # chance of loosening ×3 in recession/crisis (credit stimulus) [ASSUMPTION]
FORCED_SALE_DISCOUNT = 0.15

# ---------------------------------------------------------------- monthly living costs [DATA->param]
CITIES = {"jakarta": "Jakarta", "mid_city": "Mid-sized city", "regional": "Regional town",
          "yogyakarta": "Yogyakarta (university city)", "hometown": "Hometown (living with parents)"}
LIFESTYLE_COST = {
    #                        jakarta  mid_city  regional
    "frugal":              (5.0,    3.2,      2.5),
    "comfortable":         (8.5,    5.0,      3.8),
    "luxury":              (15.0,   9.0,      6.0),
    "very_luxury":         (30.0,   18.0,     12.0),   # [ASSUMPTION] for very high incomes
}
FAMILY_MULT = {"single": 1.0, "married": 1.45, "per_child": 0.35}   # per extra child [ASSUMPTION from family profile]
LIFESTYLE_FAMILY = {"frugal": 11.5 / 5.0, "comfortable": 19.0 / 8.5, "luxury": 35.0 / 15.0}  # family of 2 kids / single
CITY_INDEX = {"jakarta": 0, "mid_city": 1, "regional": 2, "yogyakarta": 1, "hometown": 1}
STUDENT_COST_YOGYA = {"frugal": 2.8, "comfortable": 4.0, "luxury": 6.5, "very_luxury": 10.0}   # [DATA single in Yogya 2.8–3.5]
OWN_HOME_DISCOUNT = 0.20
LIVE_WITH_PARENTS_DISCOUNT = 0.50
SALARY_CITY_MULT = {"jakarta": 1.0, "mid_city": 0.7, "regional": 0.6}

BIG_COSTS = {
    "wedding": {"simple": 45 * MN, "medium": 150 * MN, "luxury": 350 * MN},
    "birth_bpjs": (0, 2 * MN), "birth_private": (10 * MN, 20 * MN), "caesarean": (20 * MN, 45 * MN),
    "p_caesarean": 0.30,
    "public_school_per_year": 7 * MN, "private_school_per_year": 30 * MN, "private_school_entry_fee": 25 * MN,
    "motorcycle": 20 * MN, "car": 265 * MN, "vehicle_depreciation": 0.10,
}
HOUSE_PRICES = {   # typical prices (2026) per city [DATA Greater Jakarta, ASSUMPTION other cities]
    "jakarta": {"subsidized": 185 * MN, "small": 600 * MN, "medium": 1300 * MN},
    "mid_city": {"subsidized": 170 * MN, "small": 400 * MN, "medium": 850 * MN},
    "regional": {"subsidized": 160 * MN, "small": 280 * MN, "medium": 550 * MN},
}

# ---------------------------------------------------------------- side income
# rupiah per time point per month (2026) at skill 50 [ASSUMPTION]: ≈ entry-level salary / 100 × 1.2 (freelance premium,
# irregular income). 100 points = full working time. Corrected 16 Dec 2026 (previously 2–3× too high).
SIDE_RATE = {"computer_science": 110_000, "medicine": 0, "accounting": 70_000, "civil_engineering": 80_000,
             "law": 60_000, "management": 60_000, "vcd": 90_000, "education": 70_000}
SIDE_RATE_DOCTOR_LICENSED = 250_000
STUDENT_PARTTIME_PER_POINT = 80_000      # student part-time work: 20 points ~ Rp1.6 mn/month
ODD_JOBS_MONTHLY = 2 * MN                # odd jobs / ride-hailing while unemployed [ASSUMPTION]

# ---------------------------------------------------------------- chances & events [ASSUMPTION unless tagged]
LAYOFF_REGIME_MULT = {"normal": 1.0, "stress": 1.5, "recession": 3.0, "crisis": 4.0}
OPENINGS_REGIME_MULT = {"normal": 1.0, "stress": 0.8, "recession": 0.6, "crisis": 0.4}
SEVERANCE_MONTHS = lambda years: min(9, 1 + int(years))
UKMPPD_PASS = 0.85                   # medical licensing exam (UKMPPD)
TEACHER_CERT_SELECT = 0.40           # teacher professional program (PPG) selection
RESIDENCY_ACCEPT = {"university": 0.12, "hospital": 0.06}   # specialist residency (PPDS) [ASSUMPTION]
RESIDENCY_YEARS = (4, 6)
RESIDENCY_COST_UNI = 46 * MN              # per year [DATA 20–26 mn/semester]
RESIDENCY_STIPEND_HOSPITAL = (5 * MN, 10 * MN)  # per month [DATA]
MASTERS = {"years": 2, "cost": (60 * MN, 150 * MN), "lpdp_p": 0.20, "lpdp_min_gpa": 3.4, "lpdp_min_eng": 70}
ADVOCATE = {"cost": 7.5 * MN, "upa_pass": 0.60, "apprentice_years": 2}   # PKPA 5.5 mn [DATA] + UPA [ASSUMPTION]
CPA = {"cost": 15 * MN, "pass": 0.35, "min_exp": 2}                     # [ASSUMPTION]
NOTARY_MASTERS = {"years": 2, "cost": 100 * MN, "apprentice_years": 2, "min_age": 27}   # M.Kn
CIVIL_SERVICE_TEST_COST = 0

PARTNER = {"p_meet": 0.25, "p_unemployed": 0.30, "income_median": 6 * MN, "income_sigma": 0.5}
# Partner working in another city (20 Dec 2026) [ASSUMPTION]: an employed partner is transferred / gets a job in another
# city 2.5%/yr; an agent moving city for work also triggers this choice. "together" = partner gives up their job,
# "ldr" = keeps working with commuting costs (Rp1.5 mn/month at 2026 prices + 15% of partner's salary for a second
# home), stress +6, happiness −4 per year, divorce +2 pp/yr. Long-distance ends 40%/yr (transfer back / job change).
PARTNER_AWAY = {"p_transfer": 0.025, "p_return": 0.40, "monthly_cost": 1.5 * MN, "salary_share": 0.15,
                "stress": 6, "happiness": -4, "divorce_add": 0.02}
P_DIVORCE = 0.02
P_CHILD = 0.70
PARENTS = {"min_age": 30, "p_need": 0.08, "monthly": (1 * MN, 3 * MN), "sick": (20 * MN, 150 * MN)}
INHERIT = {"min_age": 35, "p": 0.01, "amount": (50 * MN, 500 * MN)}
SICK = {"p_lt30": 0.003, "p_30": 0.005, "cost": (80 * MN, 250 * MN), "bpjs_share": (0.10, 0.30)}
SCAM = {"p": 0.02, "loss": (0.10, 0.50), "cap": (10 * MN, 150 * MN)}   # [ASSUMPTION]
LOTTERY = {"p": 0.002, "amount": (10 * MN, 100 * MN)}
AI_WAVE = {"p": 0.15, "pay_cut": 0.10, "junior_openings_cut": 0.20}

BUSINESS = {"survive": [0.50, 0.70, 0.85], "network_bonus": 0.10, "profit_mean": 0.25, "profit_sd": 0.60,
            "p_boom": 0.03, "boom_mult": 5, "fail_loss": (0.70, 1.00), "major_match_mult": 1.3}

# job-market scoring (calibrated with the bot)
WEDDING_OWN_SHARE = 0.5   # share of the reception cost paid yourself (rest: partner's family / guest gifts) [ASSUMPTION]

SCORE = {"noise": 0.5, "cross_field_skill": 0.5,
         "ptn_top": 0.5}   # fades linearly to 5 yrs of experience; top public-university (PTN) graduates are above the average applicant [ASSUMPTION, calibrated to tracer-study wait of 3–6 months]

# =====================================================================================
# LIVING COSTS BY ITEM (v0.3) — million rupiah per month at 2026 PRICES, columns: (jakarta, mid_city, regional)
# Source: research/biaya_hidup.md ("Usulan parameter simulasi"), [ESTIMATE] derived from 2025–2026 data.
# Jakarta "suburb" = Bodetabek.
# =====================================================================================
CITY_TIER = {"jakarta": 0, "mid_city": 1, "regional": 2, "yogyakarta": 1}
LEVELS = ("frugal", "comfortable", "luxury", "very_luxury")

HOUSING_RENT = {   # rent per month, suburb zone
    "with_parents":     (0.0, 0.0, 0.0),
    "room_basic":       (0.9, 0.65, 0.45),    # boarding room (kos), no AC, shared bathroom [Mamikos/media 2026]
    "room_ac":          (1.8, 1.3, 1.0),      # kos with AC, private bathroom
    "apartment_rent":   (4.5, 3.0, 2.0),      # studio/1BR [Numbeo 1BR outside central Jkt 3.8 mn]
    "rent_small":       (2.0, 1.2, 0.8),      # simple 2-bedroom rented house [Bekasi 1.8–2.25 mn]
    "rent_medium":      (3.5, 2.0, 1.2),      # decent 2-bedroom house / suburban 2BR
    "rent_large":       (8.0, 4.0, 2.5),      # mid-size 3-bedroom house [Numbeo 3BR outside central Jkt 8.7 mn]
    "own_home":         (0.0, 0.0, 0.0),
}
HOUSING_LABEL = {
    "with_parents": "living with parents (hometown)", "room_basic": "basic boarding room (kos, no AC, shared bathroom)",
    "room_ac": "boarding room (kos) with AC + private bathroom", "apartment_rent": "rented studio/1BR apartment",
    "rent_small": "simple rented 2-bedroom house", "rent_medium": "decent rented 2-bedroom house",
    "rent_large": "rented mid-size 3-bedroom house", "own_home": "own house/apartment",
}
HOUSING_CAPACITY = {"with_parents": 1, "room_basic": 1, "room_ac": 2, "apartment_rent": 2, "rent_small": 4,
                    "rent_medium": 5, "rent_large": 7, "own_home": 99}
RENT_CENTER_MULT = 1.6        # city-centre rent vs suburb [Bekasi centre 3.75–5.8 vs suburb 1.8–2.25]
FOOD = {"minimal": (0.9, 0.7, 0.55),          # below this, health declines [DKI poverty line 0.85 mn/capita]
        "frugal": (1.4, 1.1, 0.85), "comfortable": (2.5, 1.9, 1.4), "luxury": (5.0, 3.5, 2.5),
        "very_luxury": (9.0, 6.5, 4.5)}
CHILD_FOOD_RATIO = ((0, 1, 0.3), (2, 12, 0.5), (13, 99, 0.8))   # OECD scale, raised for school age
TRANSPORT = {"walk": (0.05, 0.05, 0.05), "public": (0.4, 0.3, 0.25), "ride_hailing": (1.3, 1.0, 0.6),
             "motorcycle": (0.3, 0.25, 0.2), "car": (2.6, 1.6, 1.1)}   # running cost per commuting adult
VEHICLE_FIXED = {"motorcycle": 0.1, "car": 0.9}          # tax, servicing, insurance per month
UTIL_HOUSEHOLD = {"frugal": (0.35, 0.3, 0.22), "comfortable": (0.81, 0.7, 0.51), "luxury": (1.8, 1.48, 1.17),
                  "very_luxury": (3.0, 2.4, 1.8)}        # electricity+water+gas per household (house/apartment)
UTIL_ROOM = {"room_basic": 0.0, "room_ac": 0.2, "with_parents": 0.0}
UTIL_SINGLE_MULT = 0.6        # single person in a house/apartment
INTERNET = {"frugal": (0, 0, 0), "comfortable": (0.25, 0.23, 0.2), "luxury": (0.4, 0.35, 0.3), "very_luxury": (0.6, 0.5, 0.4)}
DATA_PER_PERSON = {"frugal": 0.06, "comfortable": 0.11, "luxury": 0.25, "very_luxury": 0.4}
PERSONAL = {"frugal": (0.3, 0.24, 0.18), "comfortable": (0.65, 0.52, 0.4), "luxury": (1.8, 1.4, 1.0),
            "very_luxury": (4.0, 3.0, 2.2)}         # toiletries + clothing per adult (children 0.5×)
GADGET = {"frugal": 0.18, "comfortable": 0.41, "luxury": 1.5, "very_luxury": 2.5}   # phone+laptop amortized, per adult
FUN = {"frugal": (0.2, 0.15, 0.1), "comfortable": (0.7, 0.5, 0.3), "luxury": (2.5, 1.8, 1.0),
       "very_luxury": (5.0, 3.5, 2.0)}             # per person (children 0.5×)
SOCIAL = {"frugal": (0.085, 0.07, 0.06), "comfortable": (0.25, 0.2, 0.17), "luxury": (0.94, 0.75, 0.6),
          "very_luxury": (1.5, 1.2, 1.0)}          # wedding gifts (kondangan) etc. per household
BPJS_SELF_PAID = {1: 0.15, 2: 0.10, 3: 0.035}           # per person [OFFICIAL, not raised as of Dec 2026]
PRIVATE_INSURANCE = (0.45, 0.75)                     # per adult: age <31, 31–40 [industry.co.id 2026]
BABY_SUPPLIES = {"minimal": 0.4, "frugal": 0.6, "comfortable": 1.35, "luxury": 2.7, "very_luxury": 4.0}  # milk+diapers <3 yrs
HOUSEKEEPER_SALARY = (3.2, 2.5, 1.7)                 # housekeeper (ART)
ZAKAT = {"rate": 0.025, "nisab_monthly": 7.64}         # BAZNAS 2026, on gross income ≥ nisab
# annual
HOMECOMING_FAMILY = {"frugal": 3.5, "comfortable": 7.0, "luxury": 15.0, "very_luxury": 25.0}   # homecoming trip (mudik) per migrant family
HOMECOMING_CITY_MULT = (1.0, 0.85, 0.5)
HOLIDAY_PER_PERSON = {"none": 0.0, "domestic": 2.5, "southeast_asia": 7.0, "long_haul": 20.0}   # per person per year

PRESETS = {
    "frugal":      {"food": "frugal", "transport": "public", "fun": "frugal", "holiday": "none",
                    "single": "room_basic", "family": "rent_small"},
    "comfortable": {"food": "comfortable", "transport": "motorcycle", "fun": "comfortable", "holiday": "domestic",
                    "single": "room_ac", "family": "rent_medium"},
    "luxury":      {"food": "luxury", "transport": "car", "fun": "luxury", "holiday": "southeast_asia",
                    "single": "apartment_rent", "family": "rent_large"},
    "very_luxury": {"food": "very_luxury", "transport": "car", "fun": "very_luxury", "holiday": "long_haul",
                    "single": "apartment_rent", "family": "rent_large"},
}

# =====================================================================================
# PROPERTY (v0.3) — 2026 prices in the suburb zone, million rupiah; columns (jakarta, mid_city, regional)
# [research/biaya_hidup.md part C; Rumah123 Aug 2026, Colliers, JLL]
# =====================================================================================
PROPERTY_TYPES = {
    "house_subsidized": {"cap": 4, "price": (185, 166, 166), "index": "house", "m2": 30, "label": "subsidized FLPP house"},
    "house_small":      {"cap": 5, "price": (600, 350, 250), "index": "house", "m2": 55, "label": "small landed house (floor area ≤60 m²)"},
    "house_medium":     {"cap": 8, "price": (1400, 1100, 800), "index": "house", "m2": 120, "label": "mid-size landed house"},
    "apartment_studio": {"cap": 2, "price": (270, 300, 270), "index": "apartment", "m2": 24, "label": "studio apartment"},
    "apartment_2br":    {"cap": 4, "price": (500, 550, 500), "index": "apartment", "m2": 45, "label": "2BR apartment"},
}
ZONE_MULT = {"suburb": (1.0, 1.0, 1.0), "center": (1.9, 1.6, 1.3)}       # East Jakarta/Bekasi 2.08; South Jakarta/Bekasi 1.95
ZONE_MULT_APT = {"suburb": (1.0, 1.0, 1.0), "center": (2.2, 1.3, 1.2)}
SECOND_DISCOUNT = 0.15        # [ASSUMPTION, no national data found]
SECOND_RENOVATION = 0.06      # initial renovation (% of price)
BUY_FEES = 0.05               # BPHTB 5% above NPOPTKP + notary/provision [needs verification]
SELL_FEES = 0.06              # final income tax 2.5% + agent commission 2.5–3%
OWN_COST_PCT = {"house": 0.0115, "apartment": 0.006}    # maintenance + effective property tax (PBB) per year
SERVICE_CHARGE_PER_M2 = (0.0135, 0.011, 0.009)   # mn/m2/month incl. sinking fund (IPL) [OCBC Rp7–20k/m2]
RENT_YIELD_BY = {"house": 0.025, "apartment": 0.035}    # NET yield (gross 3.5–4.5% / 5% − 1.75 points, 10% tax)
RENT_VACANCY = {"house": 0.08, "apartment": 0.17}
COMMUTE_SUBURB = {"transport_mult": 1.6, "stress": 5}
FLOOD = {"jakarta": {"suburb": 0.05, "center": 0.03}, "mid_city": {"suburb": 0.025, "center": 0.02},
         "regional": {"suburb": 0.02, "center": 0.02},
         "cost": ((0.7, 6.0), (0.3, 25.0))}           # (chance, million rupiah 2026) light/heavy [Bappenas + inflation]
REFINANCE = {"fee": 0.035, "admin": 3.0, "fixed_spread": 0.01, "fixed_years": 3}   # penalty 2.5% + provision 1% + 3 mn
RENOVATION_VALUE_ADD = 0.6
TYPE_ALIAS = {"subsidized": "house_subsidized", "small": "house_small", "medium": "house_medium",
              "studio": "apartment_studio", "2br": "apartment_2br"}
OFF_PLAN = {"discount": 0.10, "years": (1, 2), "p_late": {"house": 0.10, "apartment": 0.25},
            "p_stalled": {"house": 0.01, "apartment": 0.03}, "delay": (3, 5), "stalled_value_hit": 0.5}
MORTGAGE_SHARIA = {"margin": 0.09}      # fixed margin for the whole tenor, non-subsidized 8–10% [ASSUMPTION from research]
