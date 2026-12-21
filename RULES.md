# LifeSim Indonesia: Rules of the Game (draft v0.1)

Eight people are born with the same intelligence, from the same middle-class family, enter the same campus, but study different majors. This simulation records how their lives and wealth develop from age 18 (2027) to age 40 (2049).

The sources of the numbers are in `research/`, namely `macro.md`, `careers_A.md`, and `careers_B.md`. Every number in this document carries a label:
- **[DATA]**: taken from a source (official or media), see the research files.
- **[ASSUMPTION]**: designed by us because no data exists. Numbers with this label are the most worth discussing or changing.

---

## 1. Principles

1. **The agent decides, the engine determines the outcome.** The agent only chooses from the options the engine provides. All outcomes (getting hired, a raise, investment gains or losses, illness) are computed by the Python engine with a seeded RNG.
2. **The only variable is the major.** The model, personality prompt, starting capital, family, hometown, and campus are the same for everyone.
3. **The agent does not know the future.** The agent sees only this year's conditions and public economic news. Crisis years are not announced in advance.
4. **Rupiah is compared in real terms.** The final score is computed in 2027 rupiah (inflation-adjusted), so the 2049 numbers are not misleading.
5. **Repeatable.** The seed, all dice rolls, decisions, and journals are recorded in `runs/<run_id>/`.
6. **Yearly decisions, daily wealth.** The agent decides once a year. The engine computes market prices, interest, salary (on the 25th), and living costs (on the 1st) **every day**, then records each person's net worth per day to `daily_wealth.csv` (~8,000 days × 8 people).
7. **Luck is separated per person.** Personal luck (illness, layoff, finding a partner) uses an RNG per person per year, while the market uses a shared RNG. That way one person's decisions do not change another person's luck.

---

## 2. The cast

| # | Name | Major | Time of study until able to work full-time |
|---|---|---|---|
| 1 | Andi | Computer Science | 4 yr |
| 2 | Bunga | Medicine | ~7 yr (preclinical 3.5 + clinical rotation (koas) 1.5–2 + UKMPPD + internship 1) [DATA] |
| 3 | Citra | Accounting | 4 yr |
| 4 | Dimas | Civil Engineering | 4 yr |
| 5 | Eka | Law | 4 yr, then advocate after PKPA + UPA + 2 yr apprenticeship [DATA] |
| 6 | Fajar | Business Management | 4 yr |
| 7 | Gita | Visual Communication Design (VCD) | 4 yr |
| 8 | Hadi | Education (Teacher) | 4 yr, 1 yr PPG is optional [DATA] |

The names are made neutral and random so as not to invite stereotypes. One person is run by one Claude Code subagent, and every year the same subagent is continued using SendMessage.

---

## 3. Starting point (August 2027, age 18)

| Item | Value | Label |
|---|---|---|
| Family | Parents are a private-sector employee and a civil servant (PNS) in a mid-size city, household income ~Rp15 mn/mo | [ASSUMPTION] |
| Campus | A top public university (PTN) in Yogyakarta, tuition follows UGM 2026/27 UKT group 4 | [DATA] for the rate, [ASSUMPTION] for the group |
| Tuition | Fully paid by the parents during the normal study period (+1 year tolerance). After that it is self-funded | [ASSUMPTION] |
| Allowance | Rp2.5 mn/mo from parents during university (a frugal single person's cost of living in Yogya is ~Rp2.8–3.5 mn, the rest is earned on their own) | [ASSUMPTION], reference [DATA] |
| Starting savings | Rp10 mn | [ASSUMPTION] |
| Debt | 0 | — |
| 2027 economic regime | **Financial stress** (BI rate 6%, rupiah ~Rp18,400/USD, IHSG ≈ −40% YTD 2026) | [DATA] |
| Starting attributes | All the same (see §5) | — |

**Medicine note:** Medical school UKT is far more expensive (UGM up to Rp24.7 mn/semester) [DATA]. The parents still pay it, in line with the assumption "same family, pays for their child's tuition". The consequence is that the family money spent on Bunga is much larger. This is recorded as a "family cost", outside personal wealth, and shown separately in the final report.

---

## 4. Flow of one turn (1 year)

```
1. Engine  : compile the "Annual Report" per person (state, last year's news, job openings, pending decisions)
2. Agent   : read the report → reply with DECISIONS (JSON) + JOURNAL
3. Engine  : validate the decisions (invalid option → that part is "unchanged", the agent is told next year)
4. Engine  : draw this year's economic regime (the agent does not know) → DAILY price path of all assets
5. Engine  : execute start-of-year decisions (sell/buy assets, house, marriage, study, business)
6. Engine  : job market round 1, resolved AT ONCE for everyone + NPC applicants
7. Engine  : schedule random events per person (layoff, illness, partner, child, parents, scam, etc.) on specific days
8. Engine  : DAILY LOOP 1 Aug – 31 Jul:
               the 1st  → living costs, children's school, parent support, mortgage (KPR)/vehicle/personal loan (KTA) installments
               the 25th → net salary (tax+BPJS), THR (holiday bonus) (March/April), side income, business, partner, rent
                        → pay off credit card/online lender (online_loan) → surplus above the emergency fund is invested according to the allocation
               every day → interest, market prices, scheduled events, negative cash covered automatically, record wealth
               day 120 & 240 → job market rounds 2 & 3 for the unemployed (automatic)
9. Engine  : year end: promotion/raise, progress in university/studies, certificates, attributes, age +1
```

This order is always the same so that no one benefits from the processing order.

---

## 5. Person attributes

| Attribute | Scale | Start | Rises with | Falls with |
|---|---|---|---|---|
| `core_skill` | 0–100 | 20 | studying, working in the same field | not being used (−3/yr), changing field (partial reset) |
| `gpa` | 0–4 | — | study hours during university | excessive side jobs |
| `experience` | years | 0 | working in the same field | — |
| `networking` | 0–100 | 10 | organizations, internships, networking time | moving city (−30%) |
| `english` | 0–100 | 40 | study time | — |
| `portfolio` | 0–100 | 0 | side projects, freelance (important for Computer Science and VCD) | — |
| `health` | 0–100 | 90 | exercise, rest | age (−0.5/yr after 30), high stress, illness |
| `stress` | 0–100 | 20 | overtime, debt, unemployment, family conflict | rest, vacation, having emergency savings |
| `happiness` | 0–100 | 60 | see §11 | see §11 |

All attributes carry **the same intelligence** (embedded as a learning multiplier of 1.0 for everyone).

---

## 6. Macroeconomy

### 6.1 Economic regimes (Markov chain)

| Regime | Probability of entering per year (from Normal) | Duration | GDP | Impact |
|---|---|---|---|---|
| Normal | — | — | ~5.0% (sd 0.5) | baseline |
| Financial stress | 13% | 1 yr (30% continue into a 2nd year) | 4–5% | stocks −15 to −50%, rupiah −10 to −25%, BI rate +1–2 pp |
| Recession | 5% | 1 yr, recovery 1–2 yr | −2 to −4% | layoffs ×3, job openings −40%, stocks −20 to −30% |
| Severe crisis (1998-style) | 1% | 2 yr | −10 to −15% | inflation 20–60%, rupiah −70%, stocks −60%, layoffs ×4 |

The chance of a major shock ≈19%/yr, matching 6 events in 30 years [DATA]. Over 22 years, there will be 3–4 shocks on average.

### 6.2 Inflation and interest rates [DATA → parameter]

| Parameter | Value |
|---|---|
| Normal inflation | mean 3.0%, sd 1.2%, AR(1) ρ=0.5, minimum 0.5% |
| Inflation during stress | +1.5 pp |
| BI rate | inflation + 2.5 pp (Normal); +1.5 pp during stress; starts at 6.00% |
| 12-month time deposit | BI rate − 1.5 pp, interest tax 20% |
| Provincial minimum wage (UMP) increase | inflation + 2.5 pp |

### 6.3 Investment instruments (nominal IDR/yr, Normal regime)

| Instrument | Mean | Sd | In a crisis | Liquidity |
|---|---|---|---|---|
| Savings | 0.75% | 0 | same | immediate |
| Time deposit / money-market fund | BI rate − 1.5 pp | 0.7% | follows the BI rate | immediate (time deposit: small penalty if withdrawn before maturity) |
| Retail government bonds (SBN) (ORI/SBR) | coupon 5.5–6.9%, locked at purchase | 0 | new coupon rises | tenor 2–3 yr |
| Fixed-income fund (RDPT) | 6.5% | 5% | −5 to −10% | 1 week |
| Stocks / equity fund (IHSG) | 10% | 22% | −25 to −60% | immediate, but selling during a fall = a realized loss |
| Gold | 8% | 15% | +10 to +30% when the rupiah falls | immediate, 5% spread |
| Property (house/apartment) | house 3% / apt 1% price + net rent 2.5% / 3.5% | 3% | house −8%, apt −12% | low, buying cost 5% + selling 6% (see 7.2) |
| Bitcoin | 15% | 70% | crash −50 to −75% with probability ~25%/yr, unrelated to the domestic regime | immediate |
| Own business | see §9 | — | — | low |

Correlations: stocks–gold ≈ 0, stocks–rupiah depreciation ≈ −0.5, gold–rupiah depreciation ≈ +0.5. The distribution is lognormal, with crash jumps through the regimes.

> **Forward-looking averages are deliberately set below historical figures** (historical 2005–2025: stocks 10.8%, gold 14.7%, BTC 71% per year). The aim is that an "all-in on whatever asset is rising" strategy does not win automatically. [ASSUMPTION, can be changed]

### 6.4 Taxes & salary deductions [DATA]

- Income tax (PPh 21): 5% (≤Rp60 mn), 15% (≤Rp250 mn), 25% (≤Rp500 mn), 30% (≤Rp5 bn), 35% above that. Non-taxable income (PTKP) TK/0 Rp54 mn, plus Rp4.5 mn if married and Rp4.5 mn per dependant (max. 3). Occupational cost deduction 5% (max. Rp6 mn/yr).
- Employees: JHT old-age savings 2%, JP 1% (max. wage ~Rp10.5 mn), BPJS health insurance 1% (max. wage Rp12 mn).
- JHT becomes a locked asset, which can be withdrawn upon layoff or resignation.
- Freelancers and business owners pay the final MSME tax of 0.5% of turnover (turnover ≤Rp500 mn is tax-free). The implementation is simplified. [ASSUMPTION]
- Policy event: PTKP rises in 2027 by a random +10–25%. [ASSUMPTION]

### 6.5 Credit [DATA]

| Product | Interest/yr | Rule |
|---|---|---|
| Commercial mortgage (KPR) | fixed 5% for 3 yr, then floating = BI rate + 6 pp | tenor 15–20 yr, down payment 10–20%, installment max. 35% of net income |
| Subsidized mortgage (FLPP) | 5% fixed, down payment 1% | house ≤Rp185 mn, income ≤Rp12 mn (single) / ≤Rp14 mn (married) |
| Vehicle loan | 10% effective | [ASSUMPTION] |
| Personal loan (KTA) | 22% | ceiling 3× monthly salary |
| Credit card | 21% | used automatically when cash is negative |
| Online lender (pinjol) | 75% (standard; changes with OJK policy: strict ~36%, loose ~110%) | last-resort emergency, ceiling 30% of salary (strict 20%, loose 40%); total cost at most 100% of principal (OJK rule) |

If cash falls short, the engine automatically covers it in this order: time deposit → mutual fund → gold → stocks → BTC → SBN → credit card → pinjol → forced sale of vehicle/house (15% discount) → **default** (credit access closed for 5 years, stress rises). Whenever there is extra money, the credit card and pinjol are paid off first automatically.

---

## 7. Cost of living, housing & property (2026 prices, rising with inflation) [DATA → parameter]

Source of the numbers: `research/cost_of_living.md` (BPS, PLN, BPJS, BAZNAS, Mamikos, Rumah123, Colliers, JLL, Numbeo, 2025–2026 media). Almost all per-category numbers are **[ESTIMATE]** derived from that data. The risk probabilities (flood, stalled construction) are **[ASSUMPTION]**.

### 7.1 Spending per category

Cost of living is no longer a single package number. The engine computes **per category every month** from the agent's choices, city, housing, and household size (adults + children by age):

| Category | Agent's choice | Jakarta example (frugal / comfortable / luxury) |
|---|---|---|
| Rent | `dwelling`: room_basic, room_ac, apartment_rent, rent_small/rent_medium/rent_large, with_parents, own_home; `zone` suburb/center (center ~1.6× rent) | boarding room (kos) 0.9 / 1.8 mn; family rental 2.0 / 3.5 / 8.0 mn |
| Food | `food`: minimal/frugal/comfortable/luxury/very_luxury; child 0.3–0.8× adult | 1.4 / 2.5 / 5.0 mn per adult |
| Transport | `transport`: walk/public/ride_hailing/motorcycle/car (motorcycle/car must be owned). Living in the outskirts but working in the city → ×1.6 and stress +5 | 0.4 / motorbike 0.3+0.1 / car 2.6+0.9 mn |
| Electricity, water, gas, internet, phone credit | follows the `fun` level (consumption level) | per household 0.35 / 1.1 / 2.2 mn |
| Personal needs, clothing, gadgets | same | 0.5 / 1.1 / 3.3 mn per adult |
| Entertainment, wedding gifts (kondangan) | `fun` | 0.3 / 1.0 / 3.4 mn |
| Health | self-paid BPJS (`bpjs_class`, only if not in an office job), `private_insurance` | 35k / 100k / 150k per person; private insurance 0.45–0.75 mn |
| Baby <3 yr | follows the `food` level | 0.6 / 1.35 / 2.7 mn per baby |
| Housekeeper (ART) | `housekeeper` | 3.2 mn |
| Zakat & alms | `zakat` (2.5% of gross salary if ≥ nisab Rp7.64 mn/mo), `charity_percent` | deducted from income |
| Lebaran homecoming trip (mudik) | `homecoming` (THR month) | 3.5 / 7 / 15 mn per family |
| Vacation | `holiday`: none/domestic/southeast_asia/long_haul (June/July) | 2.5 / 7 / 20 mn per person |

`lifestyle` (frugal/comfortable/luxury/very_luxury) is a **preset** that fills in all categories at once. The agent may override each category via `spending`.

Example monthly totals (2026 prices, including average mudik/vacation):

| Profile | Jakarta | Mid-size city | Regional |
|---|---|---|---|
| University student in Yogya, frugal | – | 2.5 mn | – |
| Single, frugal / comfortable / luxury | 3.9 / 7.7 / 24 mn | 3.1 / 6.1 / 18 mn | 2.2 / 4.6 / 12.7 mn |
| Family with 2 children, frugal / comfortable / luxury | 10 / 20 / 51 mn | 7.6 / 15 / 37 mn | 5.6 / 11 / 26.5 mn |

For comparison: according to SBH 2022, average household spending in Jakarta is Rp14.9 mn/mo, and in Cilacap Rp5.4 mn.

**Basic needs.** `minimal` food (below the poverty line) lowers health by 3 points per year. Every month that cash is insufficient, forcing the use of a credit card, pinjol, or a forced sale, health drops 0.5 and happiness also drops. Housing that is too small for the family is automatically replaced with one that is big enough.

Happiness from lifestyle: food −6…+4, entertainment −1…+4, vacation −1…+4, housing −2 (cheap kos) to +4 (own house), no mudik −2, having an ART + children +2 and stress −4, zakat/alms up to +3.

### 7.2 Property

| Type (`buy.type`) | Greater Jakarta outskirts (Bodetabek) | Mid-size city | Regional | Fits |
|---|---|---|---|---|
| rumah_subsidi (FLPP) | 185 mn | 166 mn | 166 mn | 4 people |
| rumah_kecil (floor area ≤60 m²) | 600 mn | 350 mn | 250 mn | 5 |
| rumah_menengah | 1.4 bn | 1.1 bn | 800 mn | 8 |
| apartemen_studio | 270 mn | 300 mn | 270 mn | 2 |
| apartemen_2br | 500 mn | 550 mn | 500 mn | 4 |

- **Central zone:** house ×1.9 / 1.6 / 1.3, apartment ×2.2 / 1.3 / 1.2.
- **Condition:**
  - `new`: ready to occupy.
  - `off_plan`: 10% discount, handover in 1–2 years. There is a chance of a 1-year delay (10% house, 25% apartment) and a chance of being **stalled** for 3–5 years with a value of −50% while stalled (1% house, 3% apartment) [ASSUMPTION]. Installments keep running while waiting.
  - `second`: 15% discount plus 6% initial renovation.
- **Price index:** houses and apartments each have their own price index, nominal, moving daily. Normal growth: houses +3%/yr, apartments +1%/yr. Crisis: houses −8%, apartments −12%. 2026 data shows a stagnant market (IHPR +0.6%).
- **Transaction:** buying cost 5%, selling cost 6%.
- **Ownership cost:** houses 1.15%/yr for maintenance + property tax (PBB). Apartments 0.6%/yr + HOA fees (IPL) Rp13.5k/m²/mo.
- **Rented out:** unoccupied property is automatically rented out at a **net** yield of 2.5% for houses and 3.5% for apartments, after 8% / 17% vacancy and rental tax.
- **Flood** (landed houses only): annual probability Jakarta outskirts 5%, center 3%, other cities 2–2.5%. Each house has a random vulnerability factor of 0.3–2.5×. Repair cost Rp6 mn (70%) or Rp25 mn (30%).
- **Conventional mortgage (KPR):** fixed interest 7% for 3 years, then floating BI rate + 6% (now ~12%) [DATA: BI survey 7.42%, floating 11–13.5%]. **Sharia mortgage (KPR):** fixed margin 9% for the whole tenor. **FLPP:** 5% fixed, down payment 1%, income ≤Rp12 mn (single) / ≤Rp14 mn (married), and does not yet own a house. Minimum down payment 10%. All installments at most 35% of household net income.
- **Refinancing/take over:** cost 3.5% of the remaining principal + Rp3 mn, gets a fixed rate of BI rate + 1% for 3 years.
- **Renovation:** adds 60% of its cost to the house's value.
- **Moving city:** property does not move with you. If you own a property large enough in the city where you live, it is occupied automatically, unless bought with `occupy: false`. Unoccupied ones are rented out.

**Other big costs** [DATA]: simple wedding Rp30–60 mn / medium Rp100–200 mn / luxury Rp300 mn+. Giving birth with BPJS Rp0–2 mn, at a private hospital Rp10–45 mn. Children's school: public Rp4.5–10 mn/yr; private entrance fee Rp10–40 mn + tuition Rp1–3 mn/mo. Motorbike Rp20 mn, car Rp265 mn (10%/yr depreciation).

---

## 8. University

Each university year, the agent divides **100 time points** among:
`belajar`, `organisasi`, `internship/proyek` (possible from the 3rd year), `kerja_sambilan`, `istirahat_sosial`.

- `gpa` = f(belajar) + noise. If studying <30 points, there is a chance of not graduating on time (+1 year).
- Organizations add `networking`. An internship adds 0.5 `experience` and `networking`, and is a soft requirement for state-owned enterprises (BUMN) or Big 4.
- A side job gives Rp1–3 mn/mo, but `gpa` goes down.
- The agent may **change majors** at the end of year 1 (restarting from the beginning, with the extra cost self-funded). This is recorded as an interesting decision to analyze.
- **Medicine:** no side jobs during the clinical rotation (koas). UKMPPD is passed with a 85% chance per attempt [ASSUMPTION], retakeable every 3 months. The internship is paid BBH Rp3.2–6.5 mn/mo [DATA]. If choosing an internship outside Java, the pay is higher and `networking` −.
- **Law:** after graduating, one can take PKPA (Rp5.5 mn) + UPA, a 2-yr apprenticeship, then be sworn in as an advocate. The M.Kn (notary) path or CPNS prosecutor/judge is also open.
- **Education:** after graduating, one can enter PPG selection (free, 1 yr, 40% chance of passing selection [ASSUMPTION]). A PPG certificate unlocks the professional allowance.
- **Master's / specialty** is open to everyone: 2-yr master's (cost Rp60–150 mn, or an LPDP scholarship with a 20% chance if `gpa`≥3.4 and `english`≥70 [ASSUMPTION]). PPDS (specialist residency) is for doctors only: 4–6 yr.

---

## 9. Work & career

### 9.1 The shared job market

Every year the engine announces a **list of job openings** per sector. It contains the path, level, city, offered salary, and number of slots. The number of slots rises and falls with the regime and the sector cycle. For example, a cut in the Public Works (PU) budget reduces construction openings [DATA: PU 2025–26].

- Each person may apply to **at most 5 openings** at the start of the year, sorted by priority. Those still unemployed automatically join round 2 (day 120) and round 3 (day 240) with fewer new openings.
- Each opening is also applied to by **NPC applicants** (their number follows the sector's competition ratio, for example civil-service hiring (CPNS) ~16 applicants per position [DATA]). For senior positions, the NPC applicants are also experienced, there is only 1 seat, and there are more competitors.
- **Applicant score** = weight × (skill_inti, ipk*, pengalaman, jaringan, bahasa_inggris, portofolio, master's) + noise. *The ipk weight declines after 3 years of experience.
- Slots are filled by highest score. If one person is accepted in several places, they take the one with the highest priority, and the remaining slots go to the next applicants.
- The agent is told their **rank** in each application (for example "rank 4 of 37 for 2 seats"), so they can learn.
- Applying to a **different field** is allowed at entry level, with skill_inti counted at 50% (80% for paths open to all majors, such as sales, BUMN management trainee, and general civil servant). Technical paths still require a matching major: medicine, law, civil, teaching, Big 4, and DJP.
- Remote work for foreign companies is counted as a contractor: salary in USD (follows the exchange rate), no BPJS/JHT, and no severance.

### 9.2 Career paths per major

Salaries in the tables are monthly Jakarta salaries in million rupiah, 2026 prices [DATA unless marked]. Salaries in a mid-size city ×0.7 and in a region ×0.6, except civil servants (PNS)/PPPK because the performance allowance (tukin) applies nationwide. The minimum time at each level, promotion chances, and layoff risk are **[ASSUMPTION]**, because the research found no per-year data.

**Computer Science**

| Level | Salary | Min. yr | Promotion/yr | Layoff/yr |
|---|---|---|---|---|
| Junior Engineer | 6–10 | 2 | 35% | startup 8%, corporate 3%, BUMN 1% |
| Mid | 9–18 | 2 | 25% | same |
| Senior | 15–35 | 3 | 15% | startup 6%, corporate 3% |
| Lead / EM | 25–50 | 3 | 8% | 6% / 3% |
| Head / VP | 60–150 | — | — | 10% |
| Unicorn/big tech | ×1.5–2.5 | | | |
| Overseas remote | 30–80 (USD equivalent, follows the exchange rate) | | entry 5–10%/yr if Senior + English ≥70 | 10% |
| Civil servant (PNS) computer analyst | 6–10 | 4 | rank promotion 80%/4 yr | 0% |

**Medicine**

| Level | Salary | Notes |
|---|---|---|
| Internship | 3.2–6.5 | mandatory 1 yr |
| Private general practitioner | 6–15 (region 2–10) | layoff 5% (contract) |
| Civil servant (PNS/PPPK) general practitioner | 6–15 | passes CPNS 10%/yr |
| PPDS | 0 (pay 20–26 mn/semester) or 5–10 (hospital-based) | 4–6 yr, accepted 20%/yr [ASSUMPTION], drops out 3%/yr, high stress (22% depressive symptoms [DATA]) |
| Specialist 0–5 yr | 20–40 (region 15–80, remote areas (3T) +30) | layoff 1% |
| Established specialist | 40–100 | additional practice can be combined |

**Accounting**

| Level | Salary | Min. | Promotion | Layoff |
|---|---|---|---|---|
| Big 4 Associate | 7–12 | 2 | 40% (voluntary turnover 20%) | 3% |
| Senior Associate | 13–25 | 2 | 30% | 3% |
| Manager | 27–40 | 3 | 15% | 3% |
| Senior Manager | 45–60 | 3 | 8% (CPA required) | 3% |
| Partner | 80–200 [ASSUMPTION] | — | — | 1% |
| Industry: Staff → Senior → FM → CFO | 5–10 → 9–20 → 25–60 → 50–170 | 2/3/4 | 30/20/10% | 4% (BUMN 2%) |
| Civil servant (PNS) DJP/BPK | 8–13 | 4 | 80% | 0% |
| Own bookkeeping/tax services | 0.5–5 per client/mo | | +1–3 clients/yr | — |

**Civil Engineering**

| Level | Salary | Min. | Promotion | Layoff |
|---|---|---|---|---|
| Site Engineer | 5.5–8 | 3 | 30% | BUMN Karya 6% (2023–27 crisis), private 6% |
| Supervisor | 9–15 | 3 | 20% | 6% |
| Site Manager | 15–25 | 4 | 12% | 5% |
| Project Manager | 20–50 | 5 | 6% | 5% |
| Mining/oil & gas | ×1.5–2.5 | | | 7% (commodity cycle) |
| Civil servant (PNS) at PU | 9–12 | 4 | 80% | 0% |
| Side design/cost-estimate (RAB) work | Rp10–20 mn/project | | 1–4 projects/yr | — |

Note: if the PU budget falls >20%, construction layoffs are multiplied ×1.5 and fresh-graduate openings −25%. Project postings are often out of town, so `networking` −, `stress` +, and living costs are covered by the project.

**Law**

| Level | Salary | Min. | Promotion | Layoff |
|---|---|---|---|---|
| Small law firm: Junior → Associate → Senior | 3.5–7 → 8–12 → 20–25 | 2/3 | 30/25/10% | 5–6% |
| Top law firm: Junior → Mid → Senior → Partner | 12–18 [ASSUMPTION] → 20–35 → 45–70 → 100–200+ | 2/3/4 | 35/30/15% | 5% (partner 2%) |
| In-house: Staff → Counsel → Manager → GC | 6–7 → 25–55 → 40–75 → 140–150 | 3/3/5 | 25/20/10% | 4–5% |
| Prosecutor/Judge (PNS) | 6–9 / new judge allowance starts at 46.7 | 4 | 80–90% | 0.2% |
| Notary | [NO DATA] → [ASSUMPTION] 10–80, highly variable | requires M.Kn + 2-yr apprenticeship + age ≥27 | | |

Getting into a top law firm: accepted ~5% per application [ASSUMPTION], requires a high IPK and English ≥70. To become a partner, high `networking` is needed (bringing in clients).

**Business Management**

| Level | Salary | Min. | Promotion | Layoff |
|---|---|---|---|---|
| BUMN: MT → Officer → Manager → GM | 5–8 → 10 → 27–30 → 68–74 | 2/4/5 | 40/25/12/5% | 1% |
| Corporate: Exec → Brand/KAM → Manager → Director | 4–15 → 12–35 → 20–30 → 160 | 2/3/4 | 30/20/12% | 6% |
| Civil servant (PNS) | 2.8–4.6 + tukin | 4 | 90% | 0.2% |
| Entrepreneur | §9.4 | | | |

**VCD**

| Level | Salary | Min. | Promotion | Layoff |
|---|---|---|---|---|
| Junior Designer | 5–6 (region 3.1–4.2) | 2 | 30% | 8% |
| Designer (+AI) | 8–11 | 3 | 20% | 8% |
| Senior / Art Director | 12–20 [ASSUMPTION] | 4 | 12% | 7% |
| Creative Director | 25–50 [ASSUMPTION] | — | — | 6% |
| UI/UX Designer | 5.4–9.5, then follows the Computer Science path ×0.8 | 2 | 25% | 8% |
| Local freelance | average 2–8/mo, CV ±50%, 20% of months without clients [ASSUMPTION] | | | |
| Overseas freelance | US$15–35/hour × 40–100 hours/mo, fee deduction 10–20% | | client loss 25%/yr | |

AI factor: every year there is a 15% chance of an "AI wave" that lowers non-AI designer salaries by −10% and junior openings by −20%. The effect is reduced if `core_skill` includes AI (the agent chooses to learn it). [ASSUMPTION, based on a survey in which 61% of freelancers were affected by AI [DATA]]

**Education (Teacher)**

| Level | Salary | Chance of advancing/moving per yr | Layoff |
|---|---|---|---|
| Contract teacher (honorer) | 0.5–3.3 (elementary ~1.2; high school ~2.7) [DATA] | passes PPPK 15%/yr (30% if holding PPG) | 5% |
| Contract teacher (honorer) + PPG | + TPG (certification allowance) Rp2 mn | same | 5% |
| Part-time PPPK | 0.14–2.4 [DATA] | to full-time 20%/yr | 3% |
| Full-time PPPK | 3.2–5.3 + TPG 1× base salary | periodic raise | 2% |
| PNS First Expert → Junior Expert | 2.8–4.6 → 3.0–5.2 + TPG + regional performance allowance (TPP) | 90% / 70% rank promotion | 0.1% |
| Private foundation teacher | 2–5 (premium schools higher) [ASSUMPTION] | 10% | 5% |
| Side private tutoring | Rp100–250k/hour × side hours [ASSUMPTION] | | |

### 9.3 Raises

- Without promotion: inflation + U(0, 3) pp. If `core_skill` is above the level average, plus 2 pp.
- Promotion: salary rises +15–30% (random), or to the lower bound of the new level, whichever is higher.
- Changing jobs: offer +10–25% over the old salary.
- PNS/PPPK: periodic raises, plus a government adjustment of 0–8% per year (random) [ASSUMPTION].
- Salaries described as "USD equivalent" (overseas remote) change with the exchange rate.

### 9.4 Own business / entrepreneurship

- Capital is determined by the agent (Rp10 mn – all assets).
- Probability that the business **survives**: year 1 50%, year 2 70%, year 3+ 85% [DATA: 2015 expert opinion, weak quality]. Bonus +10 pp if network ≥60 or the business fits the major.
- Annual profit if it survives: capital × lognormal(mean 25%, sd 60%). With a 3%/yr chance, the business "takes off" and profit ×5 [ASSUMPTION].
- A business that fits the major (software house, primary clinic, accounting office, small contractor, law firm, design studio, tutoring center) gets a success multiplier ×1.3.
- If the business fails, 70–100% of the capital is lost, `stress` +20.

### 9.5 Unemployment

- A new graduate who has not found a job is considered unemployed and can apply again next year. While unemployed, they may freelance or do odd jobs (Rp2–4 mn/mo).
- Laid off: severance of 1–9 months' salary, depending on length of service (simplified) [ASSUMPTION], JHT can be withdrawn, `stress` +25.
- Unemployed for a full year: `core_skill` −5, `happiness` −15.

---

## 10. Agent decisions (answer format)

Every annual report ends with a JSON template already filled with current values. The agent only needs to change the parts they want to change. Example:

```json
{
  "time": {
    "main_work": 65,
    "skill_study": 10,
    "english": 5,
    "side_work": 5,
    "networking": 5,
    "rest_family": 10,
    "overtime": 5
  },
  "career": {
    "apply": [],
    "resign": false,
    "further_study": null,
    "internship": false,
    "start_business": null,
    "close_business": false,
    "auto_job_search": true
  },
  "residence": {
    "city": "jakarta",
    "dwelling": "own_home",
    "zone": "suburb"
  },
  "lifestyle": "comfortable",
  "spending": {
    "food": "comfortable",
    "transport": "motorcycle",
    "fun": "comfortable",
    "holiday": "domestic",
    "homecoming": true,
    "housekeeper": false,
    "private_insurance": false,
    "bpjs_class": 3,
    "zakat": true,
    "charity_percent": 2.5
  },
  "finance": {
    "emergency_fund_months": 6,
    "surplus_allocation": {
      "cash": 0,
      "deposit": 20,
      "bonds": 20,
      "fixed_income": 0,
      "stocks": 40,
      "gold": 15,
      "bitcoin": 5,
      "debt_repayment": 0
    },
    "sell": {},
    "buy": [
      {
        "kind": "house",
        "type": "house_small",
        "city": "jakarta",
        "zone": "suburb",
        "condition": "new",
        "down_payment_percent": 20,
        "tenor": 20,
        "occupy": true,
        "sharia": false
      }
    ],
    "borrow": {
      "personal_loan": 0
    },
    "sell_house": [],
    "refinance_mortgage": [],
    "renovate": null
  },
  "life": {
    "seek_partner": true,
    "marry": null,
    "try_for_child": false,
    "children_school": "public",
    "parent_support_per_month": 5032583,
    "pay_parent_bill": false
  },
  "journal": "What happened, what I felt, why I decided this."
}
```

- `time`: 6 categories, totaling 100 points. For university students, `main_work` = studying, `networking` = organizations, and `side_work` = side job/projects. There is also `overtime` (0–30 points above 100): income rises 0.5% per point and the chance of promotion rises too, but stress also rises.
- `career.apply`: at most 5 opening IDs from the report, sorted by priority. `further_study`: see the options in the report (`masters`, `teacher_cert`, `advocate`, `cpa`, `notary_masters`, `residency_university`, `residency_hospital`, `pppk_selection`, `change_major:<major>`). `start_business`: a capital-based business (`{"kind":"business","field":...,"capital":...,"full_time":...}`) or a practice/freelance (`{"kind":"practice","type":...}`).
- `residence`: `city` applies only when not tied to an office job (if working, the city follows the office, except remote). City options: `jakarta`/`mid_city`/`regional`. For `dwelling` and `zone` see section 7.1.
- `lifestyle`: preset `frugal`/`comfortable`/`luxury`/`very_luxury`. `spending` overrides specific categories (section 7.1).
- `finance.surplus_allocation` (%): `cash`, `deposit`, `bonds`, `fixed_income`, `stocks`, `gold`, `bitcoin`, `debt_repayment`. Money above the emergency fund is invested **every month** according to this allocation. `sell` (per asset: ≤100 = % of holdings, >100 = rupiah amount), `buy` (house/apartment/motorbike/car, see 7.2), `borrow.personal_loan`, `sell_house` (ID), `refinance_mortgage` (ID), `renovate`.
- `life`: `seek_partner`, `marry` (simple/medium/luxury, only if already with a partner), `try_for_child`, `children_school` (public/private), `parent_support_per_month` (rupiah), `pay_parent_bill`, `partner_job_elsewhere` (`together`/`ldr`, see the 20 Dec 2026 note).
- An invalid choice is treated as "unchanged". The error is explained in the next year's report.

---

## 11. Personal life

| Event | Rule |
|---|---|
| **Partner** | If `seek_partner` is on and social time ≥10, the chance of meeting a partner is 25%/yr [ASSUMPTION]. The partner is an NPC with income randomly drawn from the bachelor's/high-school graduate distribution, including a 30% chance of not working. The agent decides whether to marry. |
| **Marriage** | The cost is chosen by the agent. The partner's income goes into the household. The cost-of-living profile changes. `happiness` +10 (gradual). Divorce: 2%/yr, higher if `stress` is high or the lifestyle exceeds means. Assets are split 50%. |
| **Children** | The agent's decision. There is a 70%/yr chance of birth when trying. Costs of birth and school follow §7. `happiness` +, `stress` +, time decreases. |
| **Parents** | From age 30, an 8%/yr chance that the parents need regular support of Rp1–3 mn/mo or medical costs of Rp20–150 mn. The agent may refuse, but `happiness` and `stress` are affected. Inheritance: 1%/yr after age 35, Rp50–500 mn [ASSUMPTION]. |
| **Health** | Chance of serious illness 0.3%/yr before 30 and 0.5%/yr at age 30–40, higher if `health` <50. Cost Rp80–250 mn; mostly covered by BPJS (remaining 10–30%) if active. There is also burnout if `stress` >80 for two consecutive years: unable to work for 3–6 months. |
| **Other events** | Fooled by a fake investment (2%/yr, lose 10–50% of "risky" instruments), minor accident, house flooded (if living in a vulnerable area), winning a lottery (0.2%). |
| **Happiness** | Computed from: adequacy of income relative to lifestyle, sense of security (emergency fund), stress, health, relationships (partner, children), job satisfaction (matching field or not), and social comparison (salary compared with cohort peers) [ASSUMPTION, formula detailed in the engine]. |

---

## 12. Information the agent receives

The agent **knows**:
- Their own full state, including their own history and journal.
- Public news: inflation, BI rate, exchange rate, last year's IHSG, layoffs that are surging in particular sectors.
- The list of relevant job openings open to them.
- Rough, incomplete news of cohort peers, like reunion chatter ("Andi apparently moved to a unicorn"). This is for social comparison. Friends' wealth figures are not shown.

The agent **does not know**: next year's economic regime, the probability numbers in this document, and the contents of the engine.

Personality prompt (the same for everyone):
> "You are an ordinary, rational Indonesian. You want to live decently, be financially secure, and be happy, not merely rich. You learn from experience, but you are also human: you can be afraid, bored, or tempted."

---

## 13. Score & final report

Reported per person in **2027 rupiah**:
1. **Net worth** = cash + time deposit + SBN + mutual funds + stocks + gold + BTC + house value + business value + JHT − all debt.
2. Total lifetime income in the simulation, average savings rate, and education spending borne by the family.
3. Average and final happiness, final health, and number of years unemployed.
4. A timeline of important decisions (changing jobs, big investments, marriage, crisis) quoted from the journal.
5. A chart of real wealth per year for all eight people.

**Analysis warning:** a single run only produces a *story*, not yet a conclusion. The effect of the major can be distinguished from the effect of luck only if the simulation is repeated with several seeds.

Output files per run:
- `daily_wealth.csv`: **daily** net worth per person (nominal & real, with breakdown into cash, investments, property, business, JHT, debt).
- `daily_wealth.html`: an interactive chart of daily wealth. Crisis years are given a background color.
- `summary.md`: a summary of the economy per year, final results, event timeline, and journal excerpts.
- `state.json`: the entire state (yearly history, journals, etc.).

### 13.1 Benchmark: the heuristic bot (engine calibration)

So that the engine's numbers can be checked for plausibility, there is a **bot of a "careful average person"**: always applies to suitable jobs, saves, lifestyle ≤65% of income, marries and has children if able. This bot is run on 60 economic seeds (`python -m engine montecarlo --seeds 60`). The results as of 16 Dec 2026, real net worth at age 40 in million 2027 rupiah:

| Major | p10 | median | p90 |
|---|---|---|---|
| Medicine | 1,453 | 3,222 | 5,835 |
| Computer Science | 1,798 | 3,164 | 4,779 |
| Business Management | 941 | 2,194 | 3,425 |
| VCD | 1,243 | 2,119 | 3,507 |
| Accounting | 965 | 2,087 | 3,329 |
| Law | 1,097 | 2,028 | 3,445 |
| Civil Engineering | 1,176 | 1,909 | 3,272 |
| Education | 382 | 962 | 2,026 |

Median real salary at age 39 (bot, million rupiah 2027/mo): Computer Science ~49, Medicine ~85 (specialist), Accounting ~35, Law ~39, Management ~33, VCD ~25, Civil ~22, Teacher ~10. LLM agents may and are **expected** to differ from the bot. That difference is what is interesting.

---

## 14. To decide or check

1. **Medicine tuition** borne by the parents: still considered fair, or counted as a debt to the family?
2. **Forward-looking investment returns** deliberately set lower than historical: agree, or use historical numbers?
3. **City after graduation** chosen freely by the agent (Jakarta/mid-size city/region): agree?
4. **NPC partner**: may agents marry each other? (Rejected in the original design, because of the "shared job market" choice.)
5. The [ASSUMPTION] numbers with the largest impact: promotion and layoff probabilities, business profit, notary income, and the chance of passing PPPK.
6. Token cost: 8 subagents × 22 turns = ~176 follow-up messages per run. Subagent context grows longer, so a "summary of the past" every 5 years may be needed.

---

## 15. How to run

See `README.md`. In short:

```
python -m engine new runs/run1 --seed 42        # create the world + 2027 report
# subagents write runs/run1/decisions/2027/<id>.json
python -m engine step runs/run1                 # simulate 1 year (daily), create the 2028 report
... repeat until 2048 ...
python -m engine summary runs/run1              # summary + daily chart
```

## 16. Change notes while building the engine (v0.2)

- The `very_luxury` lifestyle was added, because having a high income but being unable to spend it is unrealistic.
- Medical costs while still in university or unemployed and living with parents are paid by the parents (recorded as family support).
- Fraud losses are capped at Rp10–150 mn (2026 prices).
- Calibration results [ASSUMPTION]: PPDS accepted 12%/yr (university) and 6%/yr (hospital); overseas remote is hard (~1 in 3 Computer Science graduates get it by age 40); the chance of rising to the top level is halved; skill growth slows as skill gets higher.
- Odd jobs while unemployed Rp2 mn/mo (2026 prices).
- Not yet implemented: marriage between agents (decided not to build it). The changing pinjol policy and partners working in another city were added on 20 Dec 2026 (see the note at the end).

## 17. Change notes v0.3 (per-category cost of living & property)

- The packaged cost of living was replaced by **per-category spending** (section 7.1). The numbers come from the research in `research/cost_of_living.md`, and the annual report shows a breakdown of last year's spending.
- Housing became an explicit choice: kos, rental house, apartment rental, own house, or living with parents, with outskirts/center zones and commuting costs.
- Property was expanded: apartments, zones, new/off-plan/second-hand condition, sharia mortgage (KPR), refinancing, renovation, flood, stalled construction, ownership costs, and housing capacity.
- **Bugs fixed:**
  - House prices in the market were previously multiplied by the property index *and* inflation, so they rose ~7%/yr. Now only the nominal property index.
  - The "owns a house" discount previously still applied after moving city. Now a house can only be occupied in its own city.
  - The FLPP income limit was previously multiplied by one million twice, so it never rejected anyone.
- **Data corrections:** fixed mortgage (KPR) interest 5% → 7% (BI survey 2026), FLPP down payment 5% → 1%, normal house price growth 4% → 3%/yr.
- Bot Monte Carlo (60 seeds) after these changes: median real wealth at age 40 is nearly the same as v0.2 (Medicine 3.2 bn, Computer Science 3.2 bn, Education 0.96 bn). The bot stays frugal; big differences will only show up from LLM agents' choices.

## 18. Calibration corrections while run1 was running (16 Dec 2026)

- **Problem:** in run1 in 2031, not one of the 7 graduates got a job despite 3 rounds of applying. Their rank was almost always at the bottom, because new graduates' scores (~1.6) were below the average of NPC applicants (1.9–2.4). With the bot, only 36% of graduates got a job in the first year, whereas top public university tracer studies record an average waiting time of 3–6 months.
- **Fix:** the applicant score gets a **top-PTN graduate bonus of +0.5**, which fades linearly to 0 after 5 years of experience. The reason is that the campus name matters most early in a career. Bot result: 81% get a job in the first year after graduating, 97% within 2 years.
- **Impact on the bot Monte Carlo** (median real at age 40): Computer Science 3.55 bn, Medicine 2.93 bn, Accounting 2.54 bn, Management 2.53 bn, VCD 2.26 bn, Civil 2.23 bn, Law 2.09 bn, Education 0.88 bn.
- **Run1 was replayed** from the start with the same agent decisions for 2027–2031. The 2027–2031 reports are identical byte for byte, so the agents' memories stay consistent. Only the 2031 job market results changed. The old version is kept in `runs/run1_old/`.
- **Second correction (16 Dec 2026), side income:** `SIDE_RATE` was previously 2–3× too high. For example, 15% of time on freelance gave Andi ~Rp150 mn/yr, more than a new graduate's full salary. The rate is now ≈ entry-level salary/100 × 1.2 per time point: Computer Science 110k, VCD 90k, Civil 80k, Accounting/Education 70k, Law/Management 60k, licensed doctor 250k (2026 prices). Run1 was replayed again: the 2027–2030 reports remain identical, while the 2031 results changed because of side income. All agents were asked to re-decide 2032 with the corrected report.
- **Bug fix:** a newly bought house with `occupy: true` sometimes was not occupied if `residence.dwelling` in the same decision still held the old value. Now the purchase wins, and the report now includes a `buy` JSON example.
- **Third correction (16 Dec 2026), two bugs that bankrupted Hadi in 2033:**
  1. When cash was negative, the engine force-sold a house even though its mortgage (KPR) was ~99% of the price. That sale only added debt and triggered a default status. Now a house whose forced-sale value ≤ the remaining mortgage is not sold.
  2. The reception cost used to be paid fully on one's own even when savings were insufficient. Now your share is **50%** of the total (`WEDDING_OWN_SHARE`), because the rest is borne by the partner's family and guests' envelopes [ASSUMPTION]. If liquid assets are less than that share, the wedding is postponed and an error message appears.

  The 2027–2033 reports remain identical. Only the 2033 results changed, for Citra and Hadi. The previous version is kept in `runs/run1_v2/`.
- **Fourth correction (16 Dec 2026), the `sell` format:** previously the number in `sell` was always read as a percentage and capped at 100. An agent who wrote a rupiah amount (for example `{"stocks": 120000000}`) would sell their entire holdings. Now a value ≤100 is read as a percentage and >100 as rupiah. The report also now explains the format. This bug was found before the year 2040 was simulated, and had never been triggered in earlier years.
- **Month label:** an event on the last day of the year was sometimes labeled "month 13". Now capped at month 12.
- **Fifth correction (16 Dec 2026), automatic job search:**
  - **The problem:** this feature used to apply to openings in any city. Gita (already married, owning an apartment in Jakarta) was laid off and then automatically "accepted" as a Junior Designer in a mid-size city.
  - **New rule:** people who are already married or living in their own house are only applied to openings in the city where they live.
  - **Application in run1:** the rule is set via `state["rules"]["auto_search_rooted_from_turn"]` and applies from turn 14 (year 2041), so that the 2027–2040 history stays exactly as the agents experienced it.
  - **For new runs:** this rule applies from the start.
  - **Replay result:** the 2027–2041 reports are identical except for explanatory text. The previous version is in `runs/run1_v3/`.

**Bot Monte Carlo redone after all corrections (16 Dec 2026, 60 seeds)**: median real wealth at age 40 (million 2027 Rp): Computer Science 2,900, Medicine 2,653, Accounting 2,459, Management 2,297, Civil 2,112, Law 1,982, VCD 1,842, Education 775. Bot on seed 2027 (run1's seed): Eka 2,921, Citra 2,916, Andi 1,800, Dimas 1,716, Gita 1,570, Fajar 1,466, Bunga 1,375, Hadi 611.

- **Sixth correction (16 Dec 2026), FLPP must be occupied:** previously, an unoccupied FLPP subsidized house was automatically rented out and generated rent. The real FLPP rule requires the recipient to live in the house themselves and forbids renting it out while the subsidy runs. Now:
  - Buying a `house_subsidized` must be with `occupy: true` and in the city of current residence. Otherwise the purchase is rejected.
  - While the FLPP mortgage (KPR) is not yet paid off, an empty house produces no rent.
  - If the house stays empty for 12 months, the subsidy is revoked: the remaining mortgage becomes a commercial floating rate (BI rate + 6%), and from then on the house may be rented out.
  - Once the FLPP mortgage is paid off, the house may be rented out freely.
  - This rule is controlled by `rules.flpp_must_occupy_from_turn`. New runs use it from the start. In run1 its value is 99 (not in effect) so that the history stays the same.
  - **Impact if this rule had applied from the start of run1** (same agent decisions): Citra −8.9 mn, Hadi −7.5 mn, Fajar −7.0 mn real. Their subsidies would be revoked in 2038, 2039, and 2040. The ranking does not change. The bot does not buy subsidized houses, so the Monte Carlo does not change.

- **Seventh correction (16 Dec 2026), bot and engine:**
  - *A bot in university/PPDS kept having children.* While in student status, the bot skipped the family rules, so the old `try_for_child` intent was never switched off. Bunga's bot could have 6 children. Now `try_for_child` is recomputed every year. As a result the default bot on seed 2027 changed: Bunga 1,375 → 1,246 mn, Dimas 1,716 → 1,844 mn (the shared job market shifted too).
  - *The engine errored if the family was bigger than the largest rental house (7 people).* Now such a family lives crowded in the large rental house.
- **Eighth correction (16 Dec 2026), happiness scale:** the raw happiness value could exceed 100 (run1 agents reached 108) and then be clipped, so "very good" and "excellent" both showed as 97–100. Now a soft ceiling is used: below 70 unchanged, above it `70 + 30 × (1 − e^(−(x−70)/30))` (raw 100 → 89, 112 → 92). Happiness does not affect money, so wealth does not change. This rule is controlled by `rules.happiness_soft_cap_from_turn`; in run1 its value is 99 (not in effect). If it applied from the start, the final scores of the run1 agents would be: Eka 90, Andi 88, Bunga 88, Hadi 88, Citra 87, Gita 86, Fajar 83, Dimas 78.

- **Ninth correction (16 Dec 2026), gender & partner:** a design decision from the user: no same-sex marriage, and no marriage between agents (the partner is always an NPC). Previously agents had no gender and the partner's name was drawn randomly from a mixed list. Now `params.GENDER` sets male: Andi, Dimas, Fajar, Hadi; female: Bunga, Citra, Eka, Gita, and the agent briefs state the gender. The NPC partner's name is still drawn from the same list (random number usage is unchanged), then swapped with the opposite-gender name in their pair (Rani↔Yoga, Sari↔Bayu, Dewi↔Rizky, Nadia↔Arif, Lestari↔Tomi). Existing partners were renamed through `tools/fix_partners.py` (state, reports, decisions, memory): run1 Andi Yoga→Rani, Citra Dewi→Rizky, Eka Nadia→Arif, Hadi Bayu→Sari; run2 Citra Lestari→Tomi, Dimas Rizky→Dewi, Fajar Arif→Nadia, Gita Dewi→Rizky. A partner is only a name + income, so the numbers do not change (run1 replayed: identical).

- **Note (16 Dec 2026), PPDS:** the chance of passing PPDS (`PPDS_ACCEPT`: university 12%, hospital 6% per attempt) is still `[ASSUMPTION]`, not calibrated with data. The user decided not to calibrate it. The Medicine result (Bunga failing 3× in run1 and run2) depends heavily on this number.

- **Tenth correction (18 Dec 2026), stock/gold/RDPT returns:**
  - **The problem:** the §6.3 table set the long-run average for stocks at 10%, gold 8%, RDPT 6.5%. The engine used those numbers only for the *normal* regime, then added stress, recession, and crisis regimes that are far worse. The stress regime alone is −25% and occurs in ~21% of years. As a result stocks averaged only ~−2% per year, with a median 22-year CAGR of **−3.4%** nominal (worse than a time deposit). Gold instead was ~10.7% per year, and RDPT ~4%. Because of that, in the Monte Carlo a larger stock share was actually harmful (−99 mn per 1 sd).
  - **Now:** the per-regime numbers are chosen so that the average weighted by regime frequency (~72% normal, 21% stress, 6% recession, 1% crisis) equals the table:

    | Asset | Normal | Stress | Recession | Crisis |
    |---|---|---|---|---|
    | Stocks | +16% | −2% | −12% | −45% |
    | Gold (normal) | +4.5% | | | |
    | RDPT | +8.5% | −1% | | |

    Check across 100 worlds: average annual return of stocks 10.0% (median CAGR 7.2%), gold 8.4% (7.3%), RDPT 5.9%, SBN after tax 5.3%, inflation 3.5%. Years with IHSG falling >20% are now ~8%, close to history (1997, 2008). Houses (2% per year, table 3%) and apartments have not been changed.
  - **run1 and run2 were not changed:** their official results keep the old returns, because the agents decided based on the prices they saw. Replayed with the same decisions (`tools/replay.py`, agents not reacting again), real wealth in millions:
    - run1: Eka 5,392→6,564, Citra 1,803→2,091, Andi 1,507→1,770, Gita 1,221→1,426, Bunga 1,171→1,275, Hadi 728→874, Dimas 753→877, Fajar 777→867. The order does not change.
    - run2: Andi 3,080→4,117, Eka 3,084→3,688, Citra 1,702→2,066, Gita 1,045→1,314, Dimas 984→1,289, Hadi 942→1,210, Bunga 888→1,036, Fajar 840→1,041.
  - **Monte Carlo redone** (`runs/mc2`, `runs/mc_player`). The median per major rose ~0.2–0.5 bn (Computer Science 2.98 bn, Education 1.19 bn). The effect of the stock share is now **+98 mn** per 1 sd, and panic selling −45 mn. The world component rose from 29% to 38% of variation.

- **Check (18 Dec 2026), PNS/CPNS salaries:** compared with the IIIa base salary under PP 5/2024 (Rp2.79–4.58 mn) plus agency performance allowance (tukin): DJP rank 8 ~Rp8.5–12.7 mn (Perpres 37/2015), PUPR class 8 Rp6.35 mn (Perpres 35/2024). Agents' first-year salary in 2027 rupiah: DJP 11–12 mn, PUPR 11.3 mn, computer analyst 9.6 mn, analyst 7.9 mn, community health center (puskesmas) doctor 10.7–12.3 mn, PPPK teacher 5.2–7.2 mn. All within a reasonable range; PUPR ~10% above the estimate. The "Rp12.7 mn" figure that once looked high is the nominal amount after inflation. **Not changed.**

- **Note (19 Dec 2026), decision-variation Monte Carlo (`runs/mc_jitter`, `python -m engine.mc_jitter`):** each run1/run2 agent clone was made into 50 variants with slightly shifted decisions (stocks ±10, cost of living ±10%, marriage/children ±2 yr, a different career 20%, etc.), then each variant was run in 200 worlds (20,000 simulations). The aim is to remove world luck **and** small-decision luck. Median real wealth at age 40 (millions): Andi run2 2,870, Eka run2 2,793, Eka run1 2,479, Fajar run1 2,375, Andi run1 2,334, Citra 2,066–2,200, Bunga run2 2,045, Gita 1,816–2,007, Fajar run2 1,857, Dimas 1,556–1,662, Bunga run1 1,502, Hadi 1,137–1,283. The shifts that most consistently raise wealth: willingness to work in another city, side work, stock share. The ones that most consistently lower it: a higher cost-of-living cap, more children, a thicker emergency fund. Details in `runs/mc_jitter/report.md`.

- **Eleventh correction (19 Dec 2026), house/apartment prices:** like stocks in the tenth correction, the §6.3 table (houses 3%, apartments 1% per year) used to apply only to the normal regime, so the engine's actual averages were only 2.0% for houses and 0.0% for apartments per year. Now houses in the normal regime +4%, stress +1.5%; apartments normal +2%, stress −0.5% (recession/crisis unchanged). Check across 100 worlds: houses 2.9%/yr, apartments 1.0%/yr. The official run1/run2 results were not changed; the Monte Carlo (`runs/mc2`, `runs/mc_player`, `runs/mc_jitter`) was redone with the new numbers. The mc_jitter median after the correction (millions): Andi run2 3,265 (up from 2,870), Eka run2 2,811, Eka run1 2,485, Fajar run1 2,394, Andi run1 2,347, Citra 2,078–2,214, Bunga 1,530–2,055, Gita 1,850–2,014, Fajar run2 1,874, Dimas 1,573–1,679, Hadi 1,152–1,291. The order barely changed; house/property owners were lifted the most.

- **Twelfth correction (19 Dec 2026), PPG In-Service:** teachers already working as civil servant (PNS), PPPK, or private teachers who passed PPG selection used to be forced to quit their jobs ("attend PPG full-time") and lose PNS status. In the real world such teachers attend In-Service PPG while still teaching. Now they keep working and receive a `teacher_cert` certificate at year end; contract teachers (honorer) and those not yet working are unchanged. This case never occurred in run1/run2 (both remain identical), but it occurred for Hadi in run3 in 2038: run3 was replayed with the same decisions up to 2038 (the other seven identical), then continued. Hadi at age 30: 185 → 311 mn real.

- **Run3 (19 Dec 2026), seed 1045, latest parameters from the start:** 8 new subagents with the same brief, 7 generations (respawn every ~3 years from `runs/run3/memory`). The world was hard early: 9 years of stress, IHSG ~3.6%/yr, rupiah weakening ~2.7× through 2034. Real results at age 40: Gita 1.53 bn, Andi 1.35 bn, Dimas 1.08 bn, Fajar 0.96 bn, Eka 0.89 bn, Citra 0.84 bn, Bunga 0.81 bn, Hadi 0.56 bn. Seven of the eight ended as civil servants (PNS). Compared with 30 random personalities in the same world (`runs/mc2/report.md` section 6): Gita and Andi at p50, the rest p0–p13, but happiness p77–p100. Comparison of all runs: `runs/run_comparison.md` (`python tools/compare_runs.py`).

- **Finding (19 Dec 2026), USD exchange rate not yet corrected:** `ASSET_RETURNS["usd"]` (normal +3%, stress +15%, recession +8%, crisis +70%) gives an average rupiah depreciation of ~6.5%/yr, whereas history for 2000–2025 is ~2–3%/yr. In run3 the dollar rose 2.7× in 8 years (6 consecutive stress years). This affects gold, remote salaries (USD), and Bitcoin in rupiah. Not changed yet so that run3 stays consistent; a candidate for the next correction.

- **Thirteenth correction (19 Dec 2026), USD exchange rate:** rupiah depreciation per regime is now normal 0% (sd 7%), stress +10%, recession +6%, crisis still +70%. Check across 100 worlds: average 3.2%/yr, median CAGR 2.4% (previously 6.5% / 5.6%); in the worst 10% of worlds the dollar rises ≥3.6× in 22 years (previously 7.5×). The exchange rate only affects overseas remote/freelance salaries and the exchange-rate text in the report; gold and Bitcoin have their own drift. The official run1–run3 results were not changed; the Monte Carlo was redone with the new numbers.

- **Note (19 Dec 2026), run3 clones + clone fit fix:** `mc_player`/`mc_jitter` now use run1–run3. The clone's cost-of-living cap fit used to pick 0.30 when all grid values tied (the cap not binding in the original world), so the clones of Citra run3, Hadi run1/run3, and Eka run1 became super frugal in other worlds; now ties are broken by picking the one closest to the original spending ratio. mc_jitter median (millions, 50 variants × 200 worlds): Andi run2 3,210, Eka run2 2,813, Citra run3 2,794, Andi run3 2,454, Fajar run1 2,394, Eka run1 2,383, Gita run3 2,369, …, Eka run3 1,524, Dimas run3 1,495, Hadi 1,000–1,171. The run3 world sits below the strategy value of every agent (−28% to −70%; Citra the unluckiest).

- **Feature (20 Dec 2026), changing online lender (pinjol) policy:** the OJK rules on pinjol now have three regimes: *strict* (interest ~0.1%/day ≈ 36%/yr, ceiling 20% of salary), *standard* (~0.2%/day ≈ 75%/yr, ceiling 30%; same as the old rule), and *loose* (~0.3%/day ≈ 110%/yr, ceiling 40%). Total cost stays at most 100% of principal. Data basis: SEOJK 19/2023 (0.3% → 0.2% → planned 0.1%/day) and the OJK revision of Dec 2024 (0.3%/day for tenor <6 months, 0.2% for tenor >6 months). Starts at *standard*; each year standard → strict 12%, standard → loose 3% (×3 during recession/crisis), strict → standard 10%, loose → standard 35% [ASSUMPTION]. Across 200 worlds: ~55% of years standard, ~41% strict, ~5% loose, averaging 3 switches per 22 years. Switches are announced in the annual news. The draw uses its own random stream, so the rest of the economy does not change. Run1–run3 are locked to the old rule (`rules.online_loan_policy_from_turn = 99`).
- **Feature (20 Dec 2026), partner working in another city:** a working partner can be transferred or get a job in another city (2.5%/yr), and the agent's own move to another city also triggers the same choice. New decision `life.partner_job_elsewhere`: `together` (default; the partner gives up their job, the chance of working again 30%/yr as usual) or `ldr` (the partner keeps working; cost Rp1.5 mn/mo in 2026 prices + 15% of their salary for traveling back and forth and a second home, stress +6 and happiness −4 per year, divorce chance +2 pp/yr; LDR ends 40%/yr) [ASSUMPTION]. The bot and random personalities use `together`. Run1–run3 are locked (`rules.partner_away_from_turn = 99`); replaying all three remains identical.
- **Tool (20 Dec 2026), what-if study (`python -m engine.whatif`, `runs/whatif/report.md`):** each big agent decision (630 decisions across run1–run3) is cancelled or postponed by a year, then the run is replayed in the same world. So that luck does not shift along with it, the baseline replay records every draw per person, per year, per event type (`sim.TAPE`), and scenarios reuse the draws of the same type. Without this, for example, cancelling Dimas run2's house would change his partner, because the house's flood check uses a draw that shifts the partner draw. Findings: marriage (median −411 mn wealth, +7 happiness) and the child program (−200 to −250 mn) most consistently reduce wealth; buying a house is on average profitable (+38 mn); career decisions matter most but their direction depends on timing (Eka run1's advocate PKPA +6.4 bn).
- **Fix (20 Dec 2026), mc_player clone fit:** see the run3 clone note above.

- **Result (20 Dec 2026), Monte Carlo with pinjol and partner in another city:** mc_player and mc_jitter (clones and their variants use `together`) were redone with both features active. The no-luck median fell 0–6% (Gita run3 2.37 → 2.25 bn; Fajar run1 2.39 → 2.29 bn; Hadi run3 1.00 → 0.98 bn); Andi run2 stayed at 3.21 bn. The main cause is partner transfers: the `together` choice makes some households lose the second salary. The ranking order barely changed; Eka run1 rose past Fajar run1, and Andi run1 past Gita run3. The default bot per major fell 3–6%.

- **Note (21 Dec 2026), major ranking and monthly wealth (`runs/mc_monthly`, `python -m engine.mc_monthly`):** the 30,000 mc_jitter simulations (3 styles × 50 variants × 200 worlds) were redone while recording real wealth at the end of each month. Average per major at age 40 (millions): Computer Science 2,812, Accounting 2,453, Law 2,361, Management 2,173, VCD 2,111, Medicine 1,929, Civil Engineering 1,652, Teacher 1,172. Full explanation in `MONTE_CARLO_EXPLAINED.md`.
