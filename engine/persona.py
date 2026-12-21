"""Bot personality: decision 'knobs' that can be randomized for the two-layer Monte Carlo (world × decisions).

DEFAULT reproduces the old 'careful average person' bot exactly. sample() randomizes the knobs within ranges taken
from the behaviour of the 8 LLM agents in run1 (widened a little so some are more spendthrift/bolder/more timid).
"""
import random

DEFAULT = {
    "name": "default",
    "living_ratio": 0.65,           # max living cost as a multiple of net income (sets the lifestyle)
    "allocation": {"deposit": 20, "bonds": 20, "stocks": 40, "gold": 15, "bitcoin": 5},
    "panic_sell": 0.0,              # share of stocks sold after the IHSG falls >20% in a year
    "job_switch_threshold": 0.20,   # apply elsewhere if the starting salary > current salary × (1 + threshold)
    "applications_per_year": 2,     # applications per year while employed
    "mobility": "anywhere",         # anywhere = apply in any city; local = current city only (unless long unemployed)
    "time": {"main_work": 65, "skill_study": 10, "english": 5, "side_work": 5, "networking": 5,
             "rest_family": 10},
    "overtime": 5,
    "wants_marriage": True,
    "marriage_age": 25,
    "target_children": 2,
    "child_age": 27,
    "parent_support_max": 0.15,     # max share of net salary for parents
    "parent_bill_multiple": 2.0,    # pay a parent's medical bill if liquid funds > multiple × bill
    "buy_house": True,
    "house_age": 28,
    "house_type": "house_small",
    "down_payment_percent": 20,
    "emergency_fund": 6,
    "charity": 2.5,
    "homecoming": True,
    "pursue_specialist": True,      # doctors only
}

# numeric knobs for the effect analysis (name -> value getter)
KNOBS = {
    "living_ratio": lambda q: q["living_ratio"],
    "stock_share": lambda q: q["allocation"]["stocks"] / sum(q["allocation"].values()),
    "panic_sell": lambda q: q["panic_sell"],
    "job_switch_threshold": lambda q: q["job_switch_threshold"],
    "mobility_anywhere": lambda q: 1.0 if q["mobility"] == "anywhere" else 0.0,
    "work_hours": lambda q: q["time"]["main_work"] + q["overtime"],
    "side_hours": lambda q: q["time"]["side_work"],
    "family_hours": lambda q: q["time"]["rest_family"],
    "married": lambda q: 1.0 if q["wants_marriage"] else 0.0,
    "target_children": lambda q: q["target_children"] if q["wants_marriage"] else 0,
    "parent_support_max": lambda q: q["parent_support_max"],
    "buy_house": lambda q: 1.0 if q["buy_house"] else 0.0,
    "house_medium": lambda q: 1.0 if q["buy_house"] and q["house_type"] == "house_medium" else 0.0,
    "down_payment_percent": lambda q: q["down_payment_percent"] if q["buy_house"] else 0,
    "emergency_fund": lambda q: q["emergency_fund"],
}

KNOB_LABEL = {
    "living_ratio": "Living-cost cap (× income)",
    "stock_share": "Stock share of investments",
    "panic_sell": "Sell stocks when the market falls",
    "job_switch_threshold": "Pay-rise threshold to switch jobs",
    "mobility_anywhere": "Willing to work in another city",
    "work_hours": "Main work time + overtime",
    "side_hours": "Side-work time",
    "family_hours": "Rest/family time",
    "married": "Wants to marry",
    "target_children": "Target number of children",
    "parent_support_max": "Support to parents (max × salary)",
    "buy_house": "Buy a house",
    "house_medium": "Mid-size house (not small)",
    "down_payment_percent": "House down payment (%)",
    "emergency_fund": "Emergency fund (months)",
}


def sample(seed):
    """One random personality, deterministic from the seed (string or number)."""
    r = random.Random(f"persona-{seed}")
    stocks = r.uniform(10, 70)
    gold = r.uniform(0, 25)
    btc = 0.0 if r.random() < 0.8 else r.uniform(1, 10)
    rest = max(0.0, 100 - stocks - gold - btc)
    dep_share = r.random()
    time = {"main_work": r.uniform(50, 65), "skill_study": r.uniform(3, 15), "english": r.uniform(2, 10),
            "side_work": 0.0 if r.random() < 0.5 else r.uniform(3, 25), "networking": r.uniform(4, 20),
            "rest_family": r.uniform(5, 30)}
    tot = sum(time.values())
    time = {k: round(v * 100 / tot) for k, v in time.items()}
    time["main_work"] += 100 - sum(time.values())
    wants_marriage = r.random() < 0.85
    buy = r.random() < 0.85
    return {
        "name": f"random-{seed}",
        "living_ratio": round(r.uniform(0.40, 0.85), 3),
        "allocation": {"deposit": round(rest * dep_share), "bonds": round(rest * (1 - dep_share)), "stocks": round(stocks),
                       "gold": round(gold), "bitcoin": round(btc)},
        "panic_sell": 0.0 if r.random() < 0.6 else round(r.uniform(0.2, 0.8), 2),
        "job_switch_threshold": round(r.uniform(0.10, 0.60), 2),
        "applications_per_year": r.choice([1, 2, 3]),
        "mobility": r.choice(["anywhere", "local"]),
        "time": time,
        "overtime": r.choice([0, 0, 5, 10]),
        "wants_marriage": wants_marriage,
        "marriage_age": r.randint(24, 32),
        "target_children": r.choice([0, 1, 2, 2, 3]),
        "child_age": r.randint(26, 33),
        "parent_support_max": round(r.uniform(0.10, 0.35), 2),
        "parent_bill_multiple": round(r.uniform(1.0, 3.0), 2),
        "buy_house": buy,
        "house_age": r.randint(25, 36),
        "house_type": r.choice(["house_small", "house_small", "house_medium"]),
        "down_payment_percent": r.choice([10, 20, 30, 50, 100]),
        "emergency_fund": r.choice([3, 6, 9, 12]),
        "charity": r.choice([0, 1, 1.5, 2.5]),
        "homecoming": r.random() < 0.9,
        "pursue_specialist": r.random() < 0.7,
    }
