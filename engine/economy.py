"""Macro economy: yearly regime + a DAILY price path shared by everyone."""
import math
import random
from datetime import date, timedelta

from . import params as P


def lognormal_params(mean, sd):
    """Convert arithmetic mean/sd of annual returns -> log (mu, sigma)."""
    m = 1.0 + mean
    m = max(m, 0.05)
    s2 = math.log(1.0 + (sd * sd) / (m * m))
    return math.log(m) - s2 / 2.0, math.sqrt(s2)


def cholesky(a):
    n = len(a)
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = sum(L[i][k] * L[j][k] for k in range(j))
            if i == j:
                L[i][j] = math.sqrt(max(a[i][i] - s, 1e-12))
            else:
                L[i][j] = (a[i][j] - s) / L[j][j]
    return L


CHOL = cholesky(P.CORR)
ASSETS = ("stocks", "gold", "usd", "fixed_income", "house", "apartment", "btc")


def turn_dates(turn):
    """Start date & list of days for turn number `turn` (0-based)."""
    start = date(P.START_YEAR + turn, P.TURN_START_MONTH, 1)
    end = date(P.START_YEAR + turn + 1, P.TURN_START_MONTH, 1)
    days = [start + timedelta(d) for d in range((end - start).days)]
    return start, days


def new_economy(seed):
    return {
        "seed": seed,
        "regime": None,
        "prev_regime": P.START_REGIME,
        "inflation": P.START_INFLATION,
        "bi_rate": P.START_BI_RATE,
        # index relative to the 2026 average = 1.0
        "cpi": 1.0 + P.START_INFLATION * 1.1,
        "wage_index": 1.0 + (P.START_INFLATION + P.WAGE_REAL_GROWTH) * 1.1,
        "prices": {"stocks": 1.0, "gold": 1.0, "usd": 1.0, "fixed_income": 1.0, "house": 1.0, "apartment": 1.0, "btc": 1.0},
        "cpi_start": 1.0 + P.START_INFLATION * 1.1,
        "tax_allowance_mult": 1.0,
        "ai_wave": False,
        "infra_budget_cut": False,
        "history": [],
    }


def online_loan_policy(eco, turn, regime):
    """OJK online-lending (pinjol) policy this year. Own random stream, so it does not shift other economic variables."""
    cur = eco.get("online_loan_policy", P.ONLINE_LOAN_POLICY_START)
    if turn == 0:
        return cur
    # the seed string keeps the original "pinjol" salt so existing worlds draw identical numbers
    r = random.Random(f"{eco['seed']}-pinjol-{turn}").random()
    acc = 0.0
    for k, pr in P.ONLINE_LOAN_POLICY_MOVE[cur].items():
        acc += pr * (P.ONLINE_LOAN_LOOSEN_BAD_YEAR if k == "loose" and regime in ("recession", "crisis") else 1.0)
        if r < acc:
            return k
    return cur


def draw_year(eco, turn):
    """Draw this year's regime & macro variables, then build the daily path. Deterministic per (seed, turn)."""
    rng = random.Random(f"{eco['seed']}-market-{turn}")
    if turn == 0:
        regime = P.START_REGIME
    else:
        trans = P.REGIME_TRANSITION[eco["prev_regime"]]
        r, acc, regime = rng.random(), 0.0, "normal"
        for k, p in trans.items():
            acc += p
            if r < acc:
                regime = k
                break
    # AR(1) inflation
    inf_base = P.INFLATION["mean"] + P.INFLATION["rho"] * (eco["inflation"] - P.INFLATION["mean"] -
                                                           P.INFLATION_REGIME_ADD.get(eco["prev_regime"], 0) * 0.5)
    inflation = max(P.INFLATION["floor"], inf_base + rng.gauss(0, P.INFLATION["sd"]) +
                    P.INFLATION_REGIME_ADD[regime] * (rng.uniform(0.6, 1.4) if regime == "crisis" else 1.0))
    target_bi = inflation + P.BI_SPREAD[regime]
    bi = round((0.5 * eco["bi_rate"] + 0.5 * target_bi) * 400) / 400   # multiples of 25 bps
    if turn == 0:
        bi = P.START_BI_RATE
    gdp = rng.gauss(*P.GDP[regime])
    ai_wave = rng.random() < P.AI_WAVE["p"]
    infra_cut = rng.random() < (0.15 if regime == "normal" else 0.35)

    start, days = turn_dates(turn)
    n = len(days)
    # daily log parameters
    lp = {}
    for a in ("stocks", "gold", "usd", "fixed_income", "house", "apartment"):
        mean, sd = P.ASSET_RETURNS[a][regime]
        lp[a] = lognormal_params(mean, sd)
    btc_crash = rng.random() < P.BTC["p_crash"]
    lp["btc"] = lognormal_params(*(P.BTC["crash"] if btc_crash else P.BTC["normal"]))

    path = {a: [] for a in ASSETS}
    cur = dict(eco["prices"])
    sq = math.sqrt(n)
    for _ in range(n):
        z = [rng.gauss(0, 1) for _ in range(3)]
        zc = [sum(CHOL[i][k] * z[k] for k in range(3)) for i in range(3)]
        shocks = {"stocks": zc[0], "gold": zc[1], "usd": zc[2], "fixed_income": rng.gauss(0, 1),
                  "house": rng.gauss(0, 1), "apartment": rng.gauss(0, 1), "btc": rng.gauss(0, 1)}
        for a in ASSETS:
            mu, sig = lp[a]
            cur[a] *= math.exp(mu / n + sig / sq * shocks[a])
            path[a].append(cur[a])
    cpi_path = [eco["cpi"] * (1 + inflation) ** ((i + 1) / n) for i in range(n)]

    year = {
        "turn": turn, "year": P.START_YEAR + turn, "regime": regime, "inflation": inflation, "bi_rate": bi,
        "deposit_rate": max(0.005, bi - P.DEPOSIT_SPREAD), "sbn_rate": max(0.01, bi + P.SBN_SPREAD),
        "gdp": gdp, "btc_crash": btc_crash, "ai_wave": ai_wave, "infra_budget_cut": infra_cut,
        "days": days, "path": path, "cpi_path": cpi_path,
        "start_prices": dict(eco["prices"]),
        "online_loan": online_loan_policy(eco, turn, regime),
    }
    if turn == 0:
        eco["tax_allowance_mult"] = 1.0 + rng.uniform(*P.TAX_ALLOWANCE_2027_BUMP)
    return year


def close_year(eco, yr):
    """Store the year's results in the economy state (called after everyone has been simulated)."""
    end_prices = {a: yr["path"][a][-1] for a in ASSETS}
    rets = {a: end_prices[a] / yr["start_prices"][a] - 1 for a in ASSETS}
    eco["history"].append({
        "year": yr["year"], "regime": yr["regime"], "inflation": round(yr["inflation"], 4),
        "bi_rate": yr["bi_rate"], "gdp": round(yr["gdp"], 4), "returns": {k: round(v, 4) for k, v in rets.items()},
        "ai_wave": yr["ai_wave"], "infra_budget_cut": yr["infra_budget_cut"],
    })
    eco["prices"] = end_prices
    eco["prev_regime"] = yr["regime"]
    eco["regime"] = yr["regime"]
    eco["inflation"] = yr["inflation"]
    eco["bi_rate"] = yr["bi_rate"]
    eco["cpi"] = yr["cpi_path"][-1]
    eco["wage_index"] *= (1 + yr["inflation"] + P.WAGE_REAL_GROWTH * (1 if yr["gdp"] > 0 else -1))
    eco["ai_wave"] = yr["ai_wave"]
    eco["infra_budget_cut"] = yr["infra_budget_cut"]
    if "online_loan" in yr:
        eco["online_loan_changed"] = yr["online_loan"] != eco.get("online_loan_policy", P.ONLINE_LOAN_POLICY_START)
        eco["online_loan_policy"] = yr["online_loan"]


def news_text(eco):
    """Public news about last year (what agents are allowed to know)."""
    if not eco["history"]:
        return ("Conditions in December 2026 (real data): the IHSG (Jakarta Composite Index) fell ~40% over 2026, the "
                "rupiah hit a record low of ±Rp18,400/USD, the BI rate was raised to 6%. GDP still grew ~5.4%, inflation "
                "~3%. Layoffs are rising, the middle class is under pressure, the property market is sluggish. The tech "
                "and construction (state-owned contractors) job markets are slow.")
    h = eco["history"][-1]
    r = h["returns"]
    usd_level = 18400 * eco["prices"]["usd"]
    def pct(x, d=1, sign=True):
        s = f"{x * 100:+.{d}f}" if sign else f"{x * 100:.{d}f}"
        return s + "%"

    rp = f"{usd_level:,.0f}"
    lines = [
        f"Last year ({h['year']}/{h['year'] + 1}): the economy {describe_gdp(h['gdp'])} (GDP {pct(h['gdp'])}), "
        f"inflation {pct(h['inflation'], sign=False)}, BI rate {pct(h['bi_rate'], 2, sign=False)}.",
        f"Markets: IHSG {pct(r['stocks'], 0)}, gold {pct(r['gold'], 0)}, Bitcoin {pct(r['btc'], 0)}, "
        f"house prices {pct(r['house'], 0)}; the rupiah is now ±Rp{rp}/USD.",
    ]
    if eco.get("online_loan_changed"):
        lines.append(f"New policy: {P.ONLINE_LOAN_POLICY[eco['online_loan_policy']]['label']}.")
    if h["regime"] in ("recession", "crisis"):
        lines.append("A big wave of layoffs hit many sectors; job openings fell sharply.")
    elif h["regime"] == "stress":
        lines.append("Financial markets were volatile; companies held back hiring and some cut costs.")
    if h["ai_wave"]:
        lines.append("Wave of generative-AI adoption: many companies cut junior design & administration positions.")
    if h["infra_budget_cut"]:
        lines.append("The government's infrastructure budget was cut; contractors reduced projects and staff.")
    return " ".join(lines)


def describe_gdp(g):
    if g < -0.05:
        return "was in a severe crisis"
    if g < 0:
        return "was in recession"
    if g < 0.045:
        return "slowed"
    return "grew normally"
