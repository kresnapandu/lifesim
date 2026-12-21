# Annual Report — Bunga — August 2027 (age 18) — turn 1/22

## Economic news
Conditions in December 2026 (real data): IHSG (Jakarta Composite Index) fell ~40% during 2026, rupiah at a record low of ±Rp18,400/USD, BI rate raised to 6%. GDP still growing ~5.4%, inflation ~3%. Layoffs are rising, the middle class is under pressure, the property market is sluggish. The tech and construction (state-owned Karya contractors) job markets are weak.

## Your situation
- Status: **Medicine student, year 1**
- Major: Medicine; GPA: -; work experience: 0.0 yrs; certificates: -
- Living in: Yogyakarta (university city), budget boarding room (kos) (no AC, outside bathroom) (outskirts zone); base lifestyle: frugal
- Spending pattern: food frugal, transport public transit, entertainment frugal, vacation none, homecoming trip (mudik) yes, housekeeper (ART) no, private insurance no, self-paid BPJS class 3, zakat/charity 1.0% of income
- Family: single
- Attributes (0–100): field skill 20, network 10, English 40, portfolio 0, health 90, stress 20, happiness 60

## Finances
- **Net worth: Rp10.0 mn** (≈ Rp10.0 mn in 2027 rupiah)
- Cash Rp10.0 mn · time deposit/money-market fund Rp0.0 mn · government bonds (SBN) Rp0.0 mn · fixed-income fund Rp0.0 mn · stocks Rp0.0 mn · gold Rp0.0 mn · Bitcoin Rp0.0 mn
- JHT old-age savings balance (BPJS, locked): Rp0.0 mn
- Current settings: emergency fund 3 months of expenses; allocation of remaining money: cash 20%, time deposit 50%, stocks 20%, gold 10%

### Estimated monthly cost of living this year (current city, housing & family; includes average homecoming trip (mudik)/vacation)
- preset `frugal` (budget boarding room (kos) (no AC, outside bathroom), food frugal, transport public transit, vacation none): Rp2.6 mn
- preset `comfortable` (AC boarding room (kos) with private bathroom, food comfortable, transport ride-hailing, vacation domestic): Rp6.0 mn
- preset `luxury` (rented studio/1BR apartment, food luxury, transport ride-hailing, vacation Southeast Asia): Rp14.2 mn
- preset `very_luxury` (rented studio/1BR apartment, food very luxurious, transport ride-hailing, vacation long-distance): Rp23.5 mn
- **your current choice: Rp2.6 mn**

## News from your cohort (alumni group chat)
- Andi (Computer Science): Computer Science student, year 1
- Citra (Accounting): Accounting student, year 1
- Dimas (Civil Engineering): Civil Engineering student, year 1
- Eka (Law): Law student, year 1
- Fajar (Business Management): Business Management student, year 1
- Gita (Visual Communication Design (VCD)): Visual Communication Design (VCD) student, year 1
- Hadi (Education (Teacher)): Education (Teacher) student, year 1

## Jobs you can apply for (max 5, in priority order)
You are still in college/studies. Focus on your studies. Students in year 3+ can use `internship: true`.

## `further_study` options
- `change_major:<major>` — change major (restart from year 1, extra costs paid by you)

Note on `finance`: `sell` = sell assets now, e.g. `{"stocks": 25}` (≤100 means percentage of holdings) or `{"gold": 100000000}` (>100 means nominal rupiah). Time deposits and SBN (government bonds) can also be cashed out, e.g. `{"deposit": 100}` (all time deposits) or `{"deposit": 50000000, "bonds": 100}`; proceeds go to cash and are then split via `surplus_allocation`. `sell_house`/`refinance_mortgage` use the property/mortgage (KPR) numbers shown in the Finances section (Property #1 → 1).

## Answer format
Reply ONLY with a single JSON block like this (current values are filled in; change what you want to change):
```json
{
  "time": {
    "main_work": 55,
    "skill_study": 10,
    "english": 10,
    "side_work": 5,
    "networking": 10,
    "rest_family": 10,
    "overtime": 0
  },
  "career": {
    "apply": [],
    "resign": false,
    "further_study": null,
    "internship": false,
    "start_business": null,
    "close_business": false,
    "auto_job_search": true,
    "internship_location": "java"
  },
  "residence": {
    "city": null,
    "dwelling": "room_basic",
    "zone": "suburb"
  },
  "lifestyle": "frugal",
  "spending": {
    "food": "frugal",
    "transport": "public",
    "fun": "frugal",
    "holiday": "none",
    "homecoming": true,
    "housekeeper": false,
    "private_insurance": false,
    "bpjs_class": 3,
    "zakat": true,
    "charity_percent": 1.0
  },
  "finance": {
    "emergency_fund_months": 3,
    "surplus_allocation": {
      "cash": 20,
      "deposit": 50,
      "bonds": 0,
      "fixed_income": 0,
      "stocks": 20,
      "gold": 10,
      "bitcoin": 0,
      "debt_repayment": 0
    },
    "sell": {},
    "buy": [],
    "borrow": {
      "personal_loan": 0
    },
    "sell_house": [],
    "refinance_mortgage": [],
    "renovate": null
  },
  "life": {
    "seek_partner": false,
    "married": null,
    "try_for_child": false,
    "children_school": "public",
    "parent_support_per_month": 0,
    "pay_parent_bill": false
  },
  "journal": ""
}
```