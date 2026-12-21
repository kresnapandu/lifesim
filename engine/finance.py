"""Personal finance: taxes, portfolio, debt, liquidity, daily valuation."""
from . import params as P


def _rp(x):
    return f"Rp{x / 1e6:,.1f} mn"

MARKET_ASSETS = ("stocks", "gold", "fixed_income", "btc")     # held in units, value = units x price
LIQUID_ORDER = ("deposit", "fixed_income", "gold", "stocks", "btc", "bonds")


def new_finance(cash):
    return {
        "cash": cash, "deposit": 0.0, "bonds": [],          # bonds: [{"amount", "rate", "maturity_turn"}]
        "units": {a: 0.0 for a in MARKET_ASSETS},
        "cost_basis": {a: 0.0 for a in MARKET_ASSETS},
        "jht": 0.0,
        "houses": [],       # [{"type","city","units","occupied":bool}] units of the house price index
        "vehicles": [],     # [{"kind","value"}]
        "business_value": 0.0,
        "debt": {"mortgage": [], "vehicles": [], "personal_loan": 0.0, "cc": 0.0, "online_loan": 0.0,
                 "online_loan_max": 0.0},
        "default_until": -1,
    }


# ---------------------------------------------------------------- taxes & deductions
def income_tax_annual(gross_annual, married, dependents, allowance_mult=1.0):
    """Employee income tax (PPh 21) per year."""
    bj = min(gross_annual * P.JOB_EXPENSE_DEDUCTION[0], P.JOB_EXPENSE_DEDUCTION[1])
    ptkp = (P.TAX_ALLOWANCE_BASE + (P.TAX_ALLOWANCE_MARRIED if married else 0)
            + P.TAX_ALLOWANCE_DEPENDENT * min(dependents, 3)) * allowance_mult
    contrib = min(gross_annual / 12, P.BPJS["jp_cap"]) * 12 * P.BPJS["jp"] + gross_annual * P.BPJS["jht"]
    pkp = max(0.0, gross_annual - bj - contrib - ptkp)
    tax, lower = 0.0, 0.0
    for upper, rate in P.INCOME_TAX_BRACKETS:
        if pkp > lower:
            tax += (min(pkp, upper) - lower) * rate
        lower = upper
    return tax


def net_salary_monthly(gross_monthly, married, dependents, allowance_mult=1.0, employee=True):
    """(net salary, employee JHT deduction, employer JHT contribution)."""
    if not employee or gross_monthly <= 0:
        return gross_monthly, 0.0, 0.0
    jht = gross_monthly * P.BPJS["jht"]
    jp = min(gross_monthly, P.BPJS["jp_cap"] * 1.0) * P.BPJS["jp"]
    kes = min(gross_monthly, P.BPJS["kes_cap"]) * P.BPJS["kes"]
    tax = income_tax_annual(gross_monthly * 12, married, dependents, allowance_mult) / 12
    return gross_monthly - jht - jp - kes - tax, jht, gross_monthly * P.JHT_EMPLOYER


def small_business_tax_monthly(turnover_annual):
    if turnover_annual <= P.SMALL_BUSINESS_TAX[1]:
        return 0.0
    return (turnover_annual - P.SMALL_BUSINESS_TAX[1]) * P.SMALL_BUSINESS_TAX[0] / 12


# ---------------------------------------------------------------- debt
def annuity(principal, annual_rate, years_left):
    r = annual_rate / 12
    n = max(1, int(round(years_left * 12)))
    if r <= 0:
        return principal / n
    return principal * r / (1 - (1 + r) ** -n)


def total_debt(f):
    u = f["debt"]
    return (sum(k["balance"] for k in u["mortgage"]) + sum(k["balance"] for k in u["vehicles"]) +
            u["personal_loan"] + u["cc"] + u["online_loan"])


def monthly_installments(f):
    u = f["debt"]
    return sum(k["monthly"] for k in u["mortgage"]) + sum(k["monthly"] for k in u["vehicles"])


def pay_installments(f, bi_rate, turn):
    """Pay monthly mortgage & vehicle installments (interest + principal). Floating mortgage rates follow the BI rate."""
    paid = 0.0
    for lst in (f["debt"]["mortgage"], f["debt"]["vehicles"]):
        for k in lst:
            if k["balance"] <= 0:
                continue
            if k.get("floating_from") is not None and turn >= k["floating_from"]:
                new_rate = bi_rate + P.MORTGAGE["float_spread"]
                if abs(new_rate - k["rate"]) > 1e-9:
                    k["rate"] = new_rate
                    k["monthly"] = annuity(k["balance"], k["rate"], k["years_left"])
            interest = k["balance"] * k["rate"] / 12
            principal = min(k["balance"], k["monthly"] - interest)
            k["balance"] -= principal
            k["years_left"] = max(1 / 12, k["years_left"] - 1 / 12)
            paid += interest + principal
    for lst in (f["debt"]["mortgage"], f["debt"]["vehicles"]):
        lst[:] = [k for k in lst if k["balance"] > 1]
    f["cash"] -= paid
    return paid


def accrue_daily(f, yr, day_idx, n_days):
    """Daily interest: savings, time deposits (+), consumer debt (-)."""
    d = 1.0 / n_days
    if f["cash"] > 0:
        f["cash"] += f["cash"] * P.SAVINGS_RATE * d
    f["deposit"] += f["deposit"] * yr["deposit_rate"] * (1 - P.DEPOSIT_TAX) * d
    u = f["debt"]
    u["personal_loan"] += u["personal_loan"] * P.PERSONAL_LOAN["rate"] * d
    u["cc"] += u["cc"] * P.CC["rate"] * d
    # OJK: total online-loan cost is capped at 100% of principal -> the balance cannot exceed 2x the principal
    rate = P.ONLINE_LOAN_POLICY[yr.get("online_loan", P.ONLINE_LOAN_POLICY_START)]["rate"]
    u["online_loan"] = min(u["online_loan"] * (1 + rate * d), max(u.get("online_loan_max", 0.0), u["online_loan"]))


def pay_bond_coupons_monthly(f, turn):
    total = 0.0
    for s in f["bonds"]:
        total += s["amount"] * s["rate"] * (1 - P.SBN_TAX) / 12
    f["cash"] += total
    # maturity
    keep = []
    for s in f["bonds"]:
        if turn >= s["maturity_turn"]:
            f["cash"] += s["amount"]
        else:
            keep.append(s)
    f["bonds"] = keep
    return total


# ---------------------------------------------------------------- valuation
def house_value(h, prices):
    v = h["units"] * prices[h.get("index", "house")]
    if h.get("stalled"):
        v *= 1 - P.OFF_PLAN["stalled_value_hit"]
    return v


def asset_values(f, prices):
    v = {
        "cash": f["cash"], "deposit": f["deposit"], "bonds": sum(s["amount"] for s in f["bonds"]),
        "fixed_income": f["units"]["fixed_income"] * prices["fixed_income"],
        "stocks": f["units"]["stocks"] * prices["stocks"],
        "gold": f["units"]["gold"] * prices["gold"], "btc": f["units"]["btc"] * prices["btc"],
        "property": sum(house_value(h, prices) for h in f["houses"]),
        "vehicles": sum(k["value"] for k in f["vehicles"]),
        "business": f["business_value"], "jht": f["jht"],
    }
    return v


def net_worth(f, prices):
    v = asset_values(f, prices)
    return sum(v.values()) - total_debt(f), v


# ---------------------------------------------------------------- transactions
def buy(f, asset, amount, prices, turn=None, yr=None):
    if amount <= 0:
        return
    f["cash"] -= amount
    if asset == "deposit":
        f["deposit"] += amount
    elif asset == "bonds":
        f["bonds"].append({"amount": amount, "rate": yr["sbn_rate"], "maturity_turn": turn + 3})
    elif asset in MARKET_ASSETS:
        eff = amount * (1 - (P.GOLD_SPREAD / 2 if asset == "gold" else 0.0))
        f["units"][asset] += eff / prices[asset]
        f["cost_basis"][asset] += amount
    elif asset == "debt_repayment":
        f["cash"] += amount
        prepay(f, amount)
    elif asset == "cash":
        f["cash"] += amount


def sell(f, asset, amount, prices):
    """Sell `amount` worth (or everything if less is held). Return the cash received."""
    got = 0.0
    if amount <= 0:
        return 0.0
    if asset == "deposit":
        got = min(amount, f["deposit"])
        f["deposit"] -= got
    elif asset == "bonds":
        while f["bonds"] and got < amount:
            s = f["bonds"].pop()
            got += s["amount"] * 0.99           # sold on the secondary market at a small discount
    elif asset in MARKET_ASSETS:
        value = f["units"][asset] * prices[asset]
        if value <= 0:
            return 0.0
        frac = min(1.0, amount / value)
        haircut = P.GOLD_SPREAD / 2 if asset == "gold" else 0.0
        got = value * frac * (1 - haircut)
        f["units"][asset] *= (1 - frac)
        f["cost_basis"][asset] *= (1 - frac)
    f["cash"] += got
    return got


def prepay(f, amount):
    """Pay off debt starting with the highest interest."""
    u = f["debt"]
    for key in ("online_loan", "cc", "personal_loan"):
        pay = min(amount, u[key], f["cash"])
        u[key] -= pay
        if key == "online_loan":
            u["online_loan_max"] = max(0.0, u.get("online_loan_max", 0.0) - pay)
        f["cash"] -= pay
        amount -= pay
    for lst in (u["vehicles"], u["mortgage"]):
        for k in sorted(lst, key=lambda x: -x["rate"]):
            pay = min(amount, k["balance"], f["cash"])
            if pay <= 0:
                continue
            k["balance"] -= pay
            f["cash"] -= pay
            amount -= pay
            if k["balance"] > 1:
                k["monthly"] = annuity(k["balance"], k["rate"], k["years_left"])
        lst[:] = [k for k in lst if k["balance"] > 1]


# online-lending policy for the current year; set by Sim at the start of each year (see economy.online_loan_policy)
ONLINE_LOAN_NOW = {"policy": P.ONLINE_LOAN_POLICY_START}


def cover_shortfall(f, prices, monthly_income_ref, turn, log):
    """Negative cash -> sell liquid assets -> credit card -> online loan -> forced sale -> default."""
    if f["cash"] >= 0:
        return
    for a in LIQUID_ORDER:
        if f["cash"] >= 0:
            return
        sold = sell(f, a, -f["cash"], prices)
        if sold > 0:
            log(f"Sold {a} {_rp(sold)} to cover a cash shortfall.")
    if f["cash"] >= 0:
        return
    u = f["debt"]
    if f["default_until"] < turn:
        cc_limit = max(P.CC["min_limit"], P.CC["limit_x_salary"] * monthly_income_ref)
        room = max(0.0, cc_limit - u["cc"])
        take = min(room, -f["cash"])
        if take > 0:
            u["cc"] += take
            f["cash"] += take
            log(f"Used credit card {_rp(take)} (interest 21%/yr).")
        if f["cash"] < 0:
            pol = P.ONLINE_LOAN_POLICY[ONLINE_LOAN_NOW["policy"]]
            pl_limit = max(P.ONLINE_LOAN["min_limit"], pol["limit_x_salary"] * monthly_income_ref)
            room = max(0.0, pl_limit - u["online_loan"])
            take = min(room, -f["cash"])
            if take > 0:
                u["online_loan"] += take
                u["online_loan_max"] = u.get("online_loan_max", 0.0) + 2 * take
                f["cash"] += take
                log(f"Forced to borrow from an online lender (pinjol) {_rp(take)} (interest ~{pol['rate'] * 100:.0f}%/yr).")
    if f["cash"] < 0:
        # forced sale of vehicles, then houses
        for k in list(f["vehicles"]):
            if f["cash"] >= 0:
                break
            f["cash"] += k["value"] * (1 - P.FORCED_SALE_DISCOUNT)
            f["vehicles"].remove(k)
            log(f"Vehicle ({k['kind']}) sold under forced sale.")
        for h in list(f["houses"]):
            if f["cash"] >= 0:
                break
            val = house_value(h, prices) * (1 - P.FORCED_SALE_DISCOUNT - P.PROPERTY_TXN)
            owed = sum(k["balance"] for k in f["debt"]["mortgage"] if k.get("house_id") == h["id"])
            if val <= owed:
                continue        # "underwater" house: selling yields no cash, so the bank does not force a sale
            f["cash"] += val
            f["houses"].remove(h)
            # pay off the linked mortgage
            for k in list(f["debt"]["mortgage"]):
                if k.get("house_id") == h["id"]:
                    f["cash"] -= k["balance"]
                    f["debt"]["mortgage"].remove(k)
            log("House sold under forced sale below market price.")
    if f["cash"] < 0:
        # the remaining shortfall becomes bad debt (no extra interest), collected from future income
        f["debt"]["online_loan"] += -f["cash"]
        f["debt"]["online_loan_max"] = f["debt"].get("online_loan_max", 0.0) + -f["cash"]
        f["cash"] = 0.0
        if f["default_until"] < turn:
            log("DEFAULT: debts piled up, credit access closed for 5 years.")
        f["default_until"] = turn + 5
