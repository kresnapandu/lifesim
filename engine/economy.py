"""Ekonomi makro: rezim tahunan + jalur harga HARIAN yang sama untuk semua orang."""
import math
import random
from datetime import date, timedelta

from . import params as P


def lognormal_params(mean, sd):
    """Konversi mean/sd aritmetik imbal hasil tahunan -> (mu, sigma) log."""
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
ASSETS = ("saham", "emas", "usd", "rdpt", "rumah", "apartemen", "btc")


def turn_dates(turn):
    """Tanggal mulai & daftar hari untuk giliran ke-`turn` (0-based)."""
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
        # indeks relatif terhadap rata-rata 2026 = 1.0
        "cpi": 1.0 + P.START_INFLATION * 1.1,
        "wage_index": 1.0 + (P.START_INFLATION + P.WAGE_REAL_GROWTH) * 1.1,
        "prices": {"saham": 1.0, "emas": 1.0, "usd": 1.0, "rdpt": 1.0, "rumah": 1.0, "apartemen": 1.0, "btc": 1.0},
        "cpi_start": 1.0 + P.START_INFLATION * 1.1,
        "ptkp_mult": 1.0,
        "ai_wave": False,
        "pu_budget_cut": False,
        "history": [],
    }


def pinjol_policy(eco, turn, regime):
    """Kebijakan OJK soal pinjol tahun ini. Aliran acak sendiri, jadi tidak menggeser variabel ekonomi lain."""
    cur = eco.get("pinjol_policy", P.PINJOL_POLICY_START)
    if turn == 0:
        return cur
    r = random.Random(f"{eco['seed']}-pinjol-{turn}").random()
    acc = 0.0
    for k, pr in P.PINJOL_POLICY_MOVE[cur].items():
        acc += pr * (P.PINJOL_LOOSEN_BAD_YEAR if k == "longgar" and regime in ("resesi", "krisis") else 1.0)
        if r < acc:
            return k
    return cur


def draw_year(eco, turn):
    """Tentukan rezim & variabel makro tahun ini, lalu buat jalur harian. Deterministik per (seed, turn)."""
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
    # inflasi AR(1)
    inf_base = P.INFLATION["mean"] + P.INFLATION["rho"] * (eco["inflation"] - P.INFLATION["mean"] -
                                                           P.INFLATION_REGIME_ADD.get(eco["prev_regime"], 0) * 0.5)
    inflation = max(P.INFLATION["floor"], inf_base + rng.gauss(0, P.INFLATION["sd"]) +
                    P.INFLATION_REGIME_ADD[regime] * (rng.uniform(0.6, 1.4) if regime == "krisis" else 1.0))
    target_bi = inflation + P.BI_SPREAD[regime]
    bi = round((0.5 * eco["bi_rate"] + 0.5 * target_bi) * 400) / 400   # kelipatan 25 bps
    if turn == 0:
        bi = P.START_BI_RATE
    gdp = rng.gauss(*P.GDP[regime])
    ai_wave = rng.random() < P.AI_WAVE["p"]
    pu_cut = rng.random() < (0.15 if regime == "normal" else 0.35)

    start, days = turn_dates(turn)
    n = len(days)
    # parameter log harian
    lp = {}
    for a in ("saham", "emas", "usd", "rdpt", "rumah", "apartemen"):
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
        shocks = {"saham": zc[0], "emas": zc[1], "usd": zc[2], "rdpt": rng.gauss(0, 1),
                  "rumah": rng.gauss(0, 1), "apartemen": rng.gauss(0, 1), "btc": rng.gauss(0, 1)}
        for a in ASSETS:
            mu, sig = lp[a]
            cur[a] *= math.exp(mu / n + sig / sq * shocks[a])
            path[a].append(cur[a])
    cpi_path = [eco["cpi"] * (1 + inflation) ** ((i + 1) / n) for i in range(n)]

    year = {
        "turn": turn, "year": P.START_YEAR + turn, "regime": regime, "inflation": inflation, "bi_rate": bi,
        "deposit_rate": max(0.005, bi - P.DEPOSIT_SPREAD), "sbn_rate": max(0.01, bi + P.SBN_SPREAD),
        "gdp": gdp, "btc_crash": btc_crash, "ai_wave": ai_wave, "pu_budget_cut": pu_cut,
        "days": days, "path": path, "cpi_path": cpi_path,
        "start_prices": dict(eco["prices"]),
        "pinjol": pinjol_policy(eco, turn, regime),
    }
    if turn == 0:
        eco["ptkp_mult"] = 1.0 + rng.uniform(*P.PTKP_2027_BUMP)
    return year


def close_year(eco, yr):
    """Simpan hasil tahun ke state ekonomi (dipanggil setelah semua orang disimulasikan)."""
    end_prices = {a: yr["path"][a][-1] for a in ASSETS}
    rets = {a: end_prices[a] / yr["start_prices"][a] - 1 for a in ASSETS}
    eco["history"].append({
        "year": yr["year"], "regime": yr["regime"], "inflation": round(yr["inflation"], 4),
        "bi_rate": yr["bi_rate"], "gdp": round(yr["gdp"], 4), "returns": {k: round(v, 4) for k, v in rets.items()},
        "ai_wave": yr["ai_wave"], "pu_budget_cut": yr["pu_budget_cut"],
    })
    eco["prices"] = end_prices
    eco["prev_regime"] = yr["regime"]
    eco["regime"] = yr["regime"]
    eco["inflation"] = yr["inflation"]
    eco["bi_rate"] = yr["bi_rate"]
    eco["cpi"] = yr["cpi_path"][-1]
    eco["wage_index"] *= (1 + yr["inflation"] + P.WAGE_REAL_GROWTH * (1 if yr["gdp"] > 0 else -1))
    eco["ai_wave"] = yr["ai_wave"]
    eco["pu_budget_cut"] = yr["pu_budget_cut"]
    if "pinjol" in yr:
        eco["pinjol_changed"] = yr["pinjol"] != eco.get("pinjol_policy", P.PINJOL_POLICY_START)
        eco["pinjol_policy"] = yr["pinjol"]


def news_text(eco):
    """Berita publik tentang tahun lalu (yang boleh diketahui agent)."""
    if not eco["history"]:
        return ("Kondisi Desember 2026 (data nyata): IHSG turun ~40% sepanjang 2026, rupiah rekor terlemah "
                "±Rp18.400/USD, BI-Rate dinaikkan ke 6%. PDB masih tumbuh ~5,4%, inflasi ~3%. PHK naik, "
                "kelas menengah tertekan, pasar properti lesu. Pasar kerja teknologi & konstruksi (BUMN Karya) sedang lesu.")
    h = eco["history"][-1]
    r = h["returns"]
    usd_level = 18400 * eco["prices"]["usd"]
    def pct(x, d=1, sign=True):
        s = f"{x * 100:+.{d}f}" if sign else f"{x * 100:.{d}f}"
        return s.replace(".", ",") + "%"

    rp = f"{usd_level:,.0f}".replace(",", ".")
    lines = [
        f"Tahun lalu ({h['year']}/{h['year'] + 1}): ekonomi {describe_gdp(h['gdp'])} (PDB {pct(h['gdp'])}), "
        f"inflasi {pct(h['inflation'], sign=False)}, BI-Rate {pct(h['bi_rate'], 2, sign=False)}.",
        f"Pasar: IHSG {pct(r['saham'], 0)}, emas {pct(r['emas'], 0)}, Bitcoin {pct(r['btc'], 0)}, "
        f"harga rumah {pct(r['rumah'], 0)}; rupiah sekarang ±Rp{rp}/USD.",
    ]
    if eco.get("pinjol_changed"):
        lines.append(f"Kebijakan baru: {P.PINJOL_POLICY[eco['pinjol_policy']]['label']}.")
    if h["regime"] in ("resesi", "krisis"):
        lines.append("Gelombang PHK besar terjadi di banyak sektor; lowongan kerja jauh berkurang.")
    elif h["regime"] == "tekanan":
        lines.append("Pasar keuangan bergejolak; perusahaan menahan rekrutmen dan sebagian melakukan efisiensi.")
    if h["ai_wave"]:
        lines.append("Gelombang adopsi AI generatif: banyak perusahaan memangkas posisi desain & administrasi junior.")
    if h["pu_budget_cut"]:
        lines.append("Anggaran infrastruktur pemerintah dipangkas; kontraktor mengurangi proyek dan pegawai.")
    return " ".join(lines)


def describe_gdp(g):
    if g < -0.05:
        return "krisis berat"
    if g < 0:
        return "resesi"
    if g < 0.045:
        return "melambat"
    return "tumbuh normal"
