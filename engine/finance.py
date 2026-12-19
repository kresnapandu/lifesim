"""Keuangan pribadi: pajak, portofolio, utang, likuiditas, valuasi harian."""
from . import params as P


def _jt(x):
    return f"Rp{x / 1e6:,.1f} jt".replace(",", "#").replace(".", ",").replace("#", ".")

MARKET_ASSETS = ("saham", "emas", "rdpt", "btc")     # disimpan dalam unit, nilai = unit x harga
LIQUID_ORDER = ("deposito", "rdpt", "emas", "saham", "btc", "sbn")


def new_finance(cash):
    return {
        "kas": cash, "deposito": 0.0, "sbn": [],          # sbn: [{"amount", "rate", "maturity_turn"}]
        "units": {a: 0.0 for a in MARKET_ASSETS},
        "cost_basis": {a: 0.0 for a in MARKET_ASSETS},
        "jht": 0.0,
        "rumah": [],        # [{"tipe","kota","units","dihuni":bool}] units di indeks harga rumah
        "kendaraan": [],    # [{"jenis","nilai"}]
        "usaha_nilai": 0.0,
        "utang": {"kpr": [], "kendaraan": [], "kta": 0.0, "cc": 0.0, "pinjol": 0.0, "pinjol_max": 0.0},
        "gagal_bayar_sampai": -1,
    }


# ---------------------------------------------------------------- pajak & potongan
def pph21_annual(gross_annual, married, dependents, ptkp_mult=1.0):
    bj = min(gross_annual * P.BIAYA_JABATAN[0], P.BIAYA_JABATAN[1])
    ptkp = (P.PTKP_BASE + (P.PTKP_KAWIN if married else 0) + P.PTKP_TANGGUNGAN * min(dependents, 3)) * ptkp_mult
    iuran = min(gross_annual / 12, P.BPJS["jp_cap"]) * 12 * P.BPJS["jp"] + gross_annual * P.BPJS["jht"]
    pkp = max(0.0, gross_annual - bj - iuran - ptkp)
    tax, lower = 0.0, 0.0
    for upper, rate in P.PPH_BRACKETS:
        if pkp > lower:
            tax += (min(pkp, upper) - lower) * rate
        lower = upper
    return tax


def net_salary_monthly(gross_monthly, married, dependents, ptkp_mult=1.0, employee=True):
    """(gaji bersih, potongan JHT karyawan, iuran JHT pemberi kerja)."""
    if not employee or gross_monthly <= 0:
        return gross_monthly, 0.0, 0.0
    jht = gross_monthly * P.BPJS["jht"]
    jp = min(gross_monthly, P.BPJS["jp_cap"] * 1.0) * P.BPJS["jp"]
    kes = min(gross_monthly, P.BPJS["kes_cap"]) * P.BPJS["kes"]
    tax = pph21_annual(gross_monthly * 12, married, dependents, ptkp_mult) / 12
    return gross_monthly - jht - jp - kes - tax, jht, gross_monthly * P.JHT_EMPLOYER


def umkm_tax_monthly(omzet_annual):
    if omzet_annual <= P.UMKM_TAX[1]:
        return 0.0
    return (omzet_annual - P.UMKM_TAX[1]) * P.UMKM_TAX[0] / 12


# ---------------------------------------------------------------- utang
def annuity(principal, annual_rate, years_left):
    r = annual_rate / 12
    n = max(1, int(round(years_left * 12)))
    if r <= 0:
        return principal / n
    return principal * r / (1 - (1 + r) ** -n)


def total_debt(f):
    u = f["utang"]
    return (sum(k["balance"] for k in u["kpr"]) + sum(k["balance"] for k in u["kendaraan"]) +
            u["kta"] + u["cc"] + u["pinjol"])


def monthly_installments(f):
    u = f["utang"]
    return sum(k["monthly"] for k in u["kpr"]) + sum(k["monthly"] for k in u["kendaraan"])


def pay_installments(f, bi_rate, turn):
    """Bayar cicilan bulanan KPR & kendaraan (bunga + pokok). Bunga floating KPR menyesuaikan BI-Rate."""
    paid = 0.0
    for lst in (f["utang"]["kpr"], f["utang"]["kendaraan"]):
        for k in lst:
            if k["balance"] <= 0:
                continue
            if k.get("floating_from") is not None and turn >= k["floating_from"]:
                new_rate = bi_rate + P.KPR["float_spread"]
                if abs(new_rate - k["rate"]) > 1e-9:
                    k["rate"] = new_rate
                    k["monthly"] = annuity(k["balance"], k["rate"], k["years_left"])
            interest = k["balance"] * k["rate"] / 12
            principal = min(k["balance"], k["monthly"] - interest)
            k["balance"] -= principal
            k["years_left"] = max(1 / 12, k["years_left"] - 1 / 12)
            paid += interest + principal
    for lst in (f["utang"]["kpr"], f["utang"]["kendaraan"]):
        lst[:] = [k for k in lst if k["balance"] > 1]
    f["kas"] -= paid
    return paid


def accrue_daily(f, yr, day_idx, n_days):
    """Bunga harian: tabungan, deposito (+), utang konsumtif (-)."""
    d = 1.0 / n_days
    if f["kas"] > 0:
        f["kas"] += f["kas"] * P.SAVINGS_RATE * d
    f["deposito"] += f["deposito"] * yr["deposit_rate"] * (1 - P.DEPOSIT_TAX) * d
    u = f["utang"]
    u["kta"] += u["kta"] * P.KTA["rate"] * d
    u["cc"] += u["cc"] * P.CC["rate"] * d
    # OJK: total biaya pinjol maksimal 100% dari pokok -> saldo tidak bisa melebihi 2x pokok
    rate = P.PINJOL_POLICY[yr.get("pinjol", P.PINJOL_POLICY_START)]["rate"]
    u["pinjol"] = min(u["pinjol"] * (1 + rate * d), max(u.get("pinjol_max", 0.0), u["pinjol"]))


def pay_sbn_coupons_monthly(f, turn):
    total = 0.0
    for s in f["sbn"]:
        total += s["amount"] * s["rate"] * (1 - P.SBN_TAX) / 12
    f["kas"] += total
    # jatuh tempo
    keep = []
    for s in f["sbn"]:
        if turn >= s["maturity_turn"]:
            f["kas"] += s["amount"]
        else:
            keep.append(s)
    f["sbn"] = keep
    return total


# ---------------------------------------------------------------- valuasi
def house_value(h, prices):
    v = h["units"] * prices[h.get("index", "rumah")]
    if h.get("mangkrak"):
        v *= 1 - P.INDEN["mangkrak_value_hit"]
    return v


def asset_values(f, prices):
    v = {
        "kas": f["kas"], "deposito": f["deposito"], "sbn": sum(s["amount"] for s in f["sbn"]),
        "rdpt": f["units"]["rdpt"] * prices["rdpt"], "saham": f["units"]["saham"] * prices["saham"],
        "emas": f["units"]["emas"] * prices["emas"], "btc": f["units"]["btc"] * prices["btc"],
        "rumah": sum(house_value(h, prices) for h in f["rumah"]),
        "kendaraan": sum(k["nilai"] for k in f["kendaraan"]),
        "usaha": f["usaha_nilai"], "jht": f["jht"],
    }
    return v


def net_worth(f, prices):
    v = asset_values(f, prices)
    return sum(v.values()) - total_debt(f), v


# ---------------------------------------------------------------- transaksi
def buy(f, asset, amount, prices, turn=None, yr=None):
    if amount <= 0:
        return
    f["kas"] -= amount
    if asset == "deposito":
        f["deposito"] += amount
    elif asset == "sbn":
        f["sbn"].append({"amount": amount, "rate": yr["sbn_rate"], "maturity_turn": turn + 3})
    elif asset in MARKET_ASSETS:
        eff = amount * (1 - (P.GOLD_SPREAD / 2 if asset == "emas" else 0.0))
        f["units"][asset] += eff / prices[asset]
        f["cost_basis"][asset] += amount
    elif asset == "pelunasan_utang":
        f["kas"] += amount
        prepay(f, amount)
    elif asset == "tunai":
        f["kas"] += amount


def sell(f, asset, amount, prices):
    """Jual senilai `amount` (atau semua jika kurang). Kembalikan uang tunai yang didapat."""
    got = 0.0
    if amount <= 0:
        return 0.0
    if asset == "deposito":
        got = min(amount, f["deposito"])
        f["deposito"] -= got
    elif asset == "sbn":
        while f["sbn"] and got < amount:
            s = f["sbn"].pop()
            got += s["amount"] * 0.99           # jual di pasar sekunder, diskon kecil
    elif asset in MARKET_ASSETS:
        value = f["units"][asset] * prices[asset]
        if value <= 0:
            return 0.0
        frac = min(1.0, amount / value)
        haircut = P.GOLD_SPREAD / 2 if asset == "emas" else 0.0
        got = value * frac * (1 - haircut)
        f["units"][asset] *= (1 - frac)
        f["cost_basis"][asset] *= (1 - frac)
    f["kas"] += got
    return got


def prepay(f, amount):
    """Lunasi utang dari bunga tertinggi."""
    u = f["utang"]
    for key in ("pinjol", "cc", "kta"):
        pay = min(amount, u[key], f["kas"])
        u[key] -= pay
        if key == "pinjol":
            u["pinjol_max"] = max(0.0, u.get("pinjol_max", 0.0) - pay)
        f["kas"] -= pay
        amount -= pay
    for lst in (u["kendaraan"], u["kpr"]):
        for k in sorted(lst, key=lambda x: -x["rate"]):
            pay = min(amount, k["balance"], f["kas"])
            if pay <= 0:
                continue
            k["balance"] -= pay
            f["kas"] -= pay
            amount -= pay
            if k["balance"] > 1:
                k["monthly"] = annuity(k["balance"], k["rate"], k["years_left"])
        lst[:] = [k for k in lst if k["balance"] > 1]


# kebijakan pinjol tahun berjalan; diisi Sim di awal setiap tahun (lihat economy.pinjol_policy)
PINJOL_NOW = {"policy": P.PINJOL_POLICY_START}


def cover_shortfall(f, prices, monthly_income_ref, turn, log):
    """Kas negatif -> jual aset likuid -> kartu kredit -> pinjol -> jual paksa -> gagal bayar."""
    if f["kas"] >= 0:
        return
    for a in LIQUID_ORDER:
        if f["kas"] >= 0:
            return
        sold = sell(f, a, -f["kas"], prices)
        if sold > 0:
            log(f"Menjual {a} {_jt(sold)} untuk menutup kekurangan kas.")
    if f["kas"] >= 0:
        return
    u = f["utang"]
    if f["gagal_bayar_sampai"] < turn:
        cc_limit = max(P.CC["min_limit"], P.CC["limit_x_salary"] * monthly_income_ref)
        room = max(0.0, cc_limit - u["cc"])
        take = min(room, -f["kas"])
        if take > 0:
            u["cc"] += take
            f["kas"] += take
            log(f"Memakai kartu kredit {_jt(take)} (bunga 21%/thn).")
        if f["kas"] < 0:
            pol = P.PINJOL_POLICY[PINJOL_NOW["policy"]]
            pl_limit = max(P.PINJOL["min_limit"], pol["limit_x_salary"] * monthly_income_ref)
            room = max(0.0, pl_limit - u["pinjol"])
            take = min(room, -f["kas"])
            if take > 0:
                u["pinjol"] += take
                u["pinjol_max"] = u.get("pinjol_max", 0.0) + 2 * take
                f["kas"] += take
                log(f"Terpaksa pinjol {_jt(take)} (bunga ~{pol['rate'] * 100:.0f}%/thn).")
    if f["kas"] < 0:
        # jual paksa kendaraan, lalu rumah
        for k in list(f["kendaraan"]):
            if f["kas"] >= 0:
                break
            f["kas"] += k["nilai"] * (1 - P.FORCED_SALE_DISCOUNT)
            f["kendaraan"].remove(k)
            log(f"Kendaraan ({k['jenis']}) dijual paksa.")
        for h in list(f["rumah"]):
            if f["kas"] >= 0:
                break
            val = house_value(h, prices) * (1 - P.FORCED_SALE_DISCOUNT - P.PROPERTY_TXN)
            owed = sum(k["balance"] for k in f["utang"]["kpr"] if k.get("house_id") == h["id"])
            if val <= owed:
                continue        # rumah "underwater": dijual pun tidak menghasilkan kas, bank tidak memaksa jual
            f["kas"] += val
            f["rumah"].remove(h)
            # lunasi KPR yang terkait
            for k in list(f["utang"]["kpr"]):
                if k.get("house_id") == h["id"]:
                    f["kas"] -= k["balance"]
                    f["utang"]["kpr"].remove(k)
            log("Rumah dijual paksa di bawah harga pasar.")
    if f["kas"] < 0:
        # sisa kekurangan menjadi utang macet (tanpa bunga tambahan) yang ditagih dari penghasilan berikutnya
        f["utang"]["pinjol"] += -f["kas"]
        f["utang"]["pinjol_max"] = f["utang"].get("pinjol_max", 0.0) + -f["kas"]
        f["kas"] = 0.0
        if f["gagal_bayar_sampai"] < turn:
            log("GAGAL BAYAR: utang menumpuk, akses kredit ditutup 5 tahun.")
        f["gagal_bayar_sampai"] = turn + 5
