# Wealth ranking by major: how it works and the results

This document explains, in plain language, how the major ranking in lifesim is computed: what is randomized, how many times, and how to read the results. The numbers come from the engine as of 21 December 2026.

## 1. The question

Eight people with the same intelligence enter a public university (PTN) in Yogyakarta in August 2027, at age 18, with different majors. The simulation runs 22 years, to August 2049, age 40. What is measured: **real net worth at age 40**, in 2027 rupiah (corrected for inflation, so it is comparable to today's purchasing power).

| Agent | Major |
|---|---|
| Andi | Computer Science |
| Bunga | Medicine |
| Citra | Accounting |
| Dimas | Civil Engineering |
| Eka | Law |
| Fajar | Business Management |
| Gita | Visual Communication Design (VCD) |
| Hadi | Education (Teacher) |

Wealth at age 40 is determined by three things:

1. **Major**: career path, salary, length of study.
2. **Decisions**: where to work, how much to save, what to invest in, when to marry, whether to buy a house.
3. **Luck**: economic conditions, layoffs, finding a partner, illness, and so on.

A single simulation mixes all three, so there is no way to tell whether someone is rich because of their major or because they were lucky. That is why decisions and luck are randomized thousands of times and then averaged. What remains is the difference due to major, plus a reasonable way of playing that major.

## 2. Three layers of randomization

### Layer 1: play styles from the three agent runs

Lifesim has been played three times (run1, run2, run3). Each time, eight Claude agents with the same brief decided their own lives year by year in a different world (seed). From each run, each agent's decisions are condensed into one **clone**: a bot that imitates their habits. What is imitated:

- Investment mix: time deposit, government bonds (SBN), stocks, gold, bitcoin.
- Time split: main job, side work, rest/family, learning skills, networking.
- Overtime and the number of job applications per year.
- The cost-of-living cap as a share of income (calibrated so that the clone's spending ratio is close to the original agent's).
- Preferred career path, willingness to move city, the pay-rise threshold for switching jobs.
- Age at marriage, age at having children, target number of children.
- Whether to buy a house, and at what age.
- Support to parents and the emergency fund.
- The habit of selling stocks in a panic.
- For doctors: whether to pursue a specialty.

As a result, each major has **3 play styles**.

### Layer 2: randomized decisions (50 variants per style)

![3 styles, 150 variants and 200 worlds become 30,000 lives](docs/anim/many_lives.webp)

Each clone is turned into 50 variants with slightly shifted decisions, so that the result does not depend on one decision value that happened to fit:

| Decision | Shift |
|---|---|
| Stock share | ±10 percentage points (max 90%) |
| Gold share | ±5 percentage points (max 40%); the remainder is redistributed to time deposit, SBN, bitcoin in the old proportions |
| Cost-of-living cap | multiplied by 0.9–1.1 |
| Time on main job, side work, rest | each ±5 points, then normalized to 100 |
| Time on learning skills and networking | each ±3 points |
| Overtime | −5, 0, or +5 hours |
| Number of applications per year | −1, 0, or +1 (0–3) |
| Pay-rise threshold for switching jobs | multiplied by 0.75–1.25 |
| Willing to work in another city | flipped with 15% probability |
| Career | 20% of variants drop the favorite path and may apply to all paths of their major |
| Age at marriage | ±2 years |
| Age at having children | ±2 years (not before marriage) |
| Target number of children | ±1 with 30% probability |
| Buying a house | decision flipped with 10% probability |
| Age at buying a house | ±2 years |
| Support to parents | multiplied by 0.8–1.2 (max 50% of income) |
| Emergency fund | −3, 0, or +3 months (min 1) |
| Panic selling when the market falls | 20% of variants become panic sellers |
| Pursuing a specialty (doctors) | flipped with 15% probability |

These shifts are deterministic from the name (for example, variant 7 of Andi's run2 style is always the same), so they can be repeated exactly.

### Layer 3: randomized worlds (200 worlds)

![Three random worlds and what they do to the same clone](docs/anim/worlds.webp)

Each variant is run in the same **200 worlds** (seeds 1000 to 1199). A seed is the starting number of a random generator: the same seed always produces the same story, and a different seed produces a different story. Within one world, the eight people live together and compete for the same job openings.

**What is randomized for the economy (the same for everyone in that world):**

- **The economic regime each year**: normal, stress, recession, or crisis. It starts at "stress" (the December 2026 condition). Example probabilities from normal: stay normal 81%, stress 13%, recession 5%, crisis 1%. In the long run roughly 72% normal, 21% stress, 6% recession, 1% crisis.
- **Daily asset prices**, following the regime. Average yearly return on stocks is +16% in normal times and −45% in a crisis. Gold actually rises in a crisis (+50%). Houses +4% in normal times, −8% in a crisis. There are also the dollar exchange rate and bitcoin (crash year 25%).
- **Inflation and the BI rate**: a crisis adds about 30 points to inflation.
- **The number of job openings**: in a crisis only 40% of normal remain.
- **OJK online lender (pinjol) rules**: strict (~36%/yr, cap 20% of salary), standard (~75%/yr, 30% of salary), or loose (~110%/yr, 40% of salary). They can change every year.

**What is randomized for each person:**

- Whether job applications are accepted, also the selection for civil servant (PNS/PPPK) posts, PPG, UKMPPD, and PPDS.
- Layoffs: the probability depends on the type of job, multiplied by 1.5 in stress, 3 in recession, 4 in crisis.
- Burnout, serious illness (0.3–0.5%/yr, cost Rp80–250 million partly covered by BPJS).
- House flooding (2–5%/yr, depending on city and location).
- Finding a partner (25%/yr when looking). Partner unemployed 30%, median partner salary Rp6 million.
- A child program succeeds (70%/yr), divorce (2%/yr).
- Partner transferred to another city (2.5%/yr).
- Parents need money, starting at age 30 (8%/yr: Rp1–3 million monthly or medical costs of Rp20–150 million).
- Inheritance, starting at age 35 (1%/yr, Rp50–500 million).
- Getting scammed (2%/yr), winning a lottery (0.2%/yr).
- Business: clients disappear, or it takes off (3%).

### Total

**3 styles × 50 variants × 200 worlds = 30,000 lives per major** (240,000 lives overall). The age-40 wealth of those 30,000 lives is averaged, then ranked.

An analogy: eight recipes, each cooked 30,000 times by cooks with slightly different styles in kitchens whose conditions are random. The best recipe is the one whose average tastes best, not the one that happened to be cooked well once.

## 3. Results: the major ranking

![Median net worth by age for the eight majors](docs/anim/race.webp)

Million 2027 rupiah, real net worth at age 40. Source: `runs/mc_monthly/major_ranking.csv`.

| # | Major | Average | Median | p10 (unlucky life) | p90 (lucky life) | Chance ≥ 1 bn | Ever unemployed |
|---|---|---|---|---|---|---|---|
| 1 | Computer Science | 2,812 | 2,607 | 1,488 | 4,392 | 98% | 24% |
| 2 | Accounting | 2,453 | 2,319 | 1,199 | 3,824 | 94% | 35% |
| 3 | Law | 2,361 | 2,083 | 1,047 | 4,011 | 91% | 21% |
| 4 | Business Management | 2,173 | 2,025 | 1,074 | 3,439 | 92% | 34% |
| 5 | Visual Communication Design (VCD) | 2,111 | 2,022 | 1,142 | 3,158 | 94% | 12% |
| 6 | Medicine | 1,929 | 1,723 | 867 | 3,238 | 85% | 1% |
| 7 | Civil Engineering | 1,652 | 1,539 | 775 | 2,659 | 81% | 31% |
| 8 | Education (Teacher) | 1,172 | 1,084 | 428 | 1,998 | 55% | 1% |

**How to read it:**

- **Average**: the total wealth of the 30,000 lives divided by 30,000. Pulled slightly upward by very lucky lives.
- **Median**: the "middle" life; half the lives are above it, half below.
- **p10**: the 10% unluckiest lives end below this number.
- **p90**: only the 10% luckiest lives pass this number.

**Average per play style:**

| Major | run1 style | run2 style | run3 style |
|---|---|---|---|
| Computer Science | 2,464 | 3,439 | 2,534 |
| Accounting | 2,204 | 2,294 | 2,861 |
| Law | 2,556 | 2,944 | 1,581 |
| Business Management | 2,411 | 2,048 | 2,060 |
| Visual Communication Design (VCD) | 1,845 | 2,180 | 2,307 |
| Medicine | 1,860 | 2,179 | 1,748 |
| Civil Engineering | 1,772 | 1,644 | 1,540 |
| Education (Teacher) | 1,260 | 1,199 | 1,058 |

The three styles are run in the same 200 worlds, so the differences between columns are purely due to play style. For example Law: the run3 style (joining the prosecutor's office as a civil servant) averages almost 1.4 bn lower than the run2 style (in-house legal).

**Main findings:**

- **Computer Science** leads on every measure. Even its unlucky lives are still around 1.5 bn.
- **Law** has the widest range: it can be very high (law firm partner) or far lower (civil servant prosecutor). The result depends heavily on the path chosen.
- **Medicine** comes in below what many people expect. The causes are 6 years of study plus internship, the civil servant GP salary, and the small chance of getting into a PPDS specialist residency (12% at universities, 6% at hospitals). The specialist path is deliberately not specially calibrated.
- **Teacher** is far below the others. The chance of reaching 1 bn is only 55%, even though they are almost never unemployed.
- The professions that are almost never unemployed (doctor and civil servant teacher) are not the richest. Job security is paid for with a lower salary.

## 4. Wealth by month

The file `runs/mc_monthly/monthly_wealth_by_major.csv` holds real net worth at the end of each month, August 2027 to July 2049 (264 months), for each major. The 30,000 lives are averaged per month.

| Column | Meaning |
|---|---|
| `month` | month (YYYY-MM) |
| `year` | calendar year |
| `age` | approximate age (year − 2009) |
| `major`, `agent` | the major and the agent's name |
| `lives` | the number of lives averaged (30,000) |
| `mean_mn` | average real net worth, million 2027 rupiah |
| `median_mn` | median |
| `p10_mn`, `p90_mn` | the cutoffs for the unluckiest 10% and the luckiest 10% of lives |
| `negative_percent` | percent of lives whose wealth is negative (debt larger than assets) that month |

The file `runs/mc_monthly/monthly_wealth_by_style.csv` is the same, but split by play style (`style_run` = run1/run2/run3, 10,000 lives each), with the columns `mean_mn` and `median_mn`.

The last month's figure can differ by up to about Rp2 million from the age-40 figure in the ranking, because the ranking is taken after the annual close of the books, whereas the monthly figure is taken on the last day of that month.

### Summary of the journey

Average real wealth (million 2027 rupiah) per major at several ages:

| Major | 22 (Jul 2031) | 25 (Jul 2034) | 30 (Jul 2039) | 35 (Jul 2044) | 40 (Jul 2049) |
|---|---:|---:|---:|---:|---:|
| Computer Science | 58 | 248 | 757 | 1,582 | 2,813 |
| Accounting | 57 | 202 | 626 | 1,415 | 2,453 |
| Law | 50 | 144 | 465 | 1,183 | 2,361 |
| Business Management | 57 | 183 | 602 | 1,237 | 2,173 |
| VCD | 57 | 217 | 618 | 1,207 | 2,111 |
| Medicine | 58 | 64 | 466 | 920 | 1,930 |
| Civil Engineering | 57 | 185 | 547 | 1,050 | 1,652 |
| Teacher | 58 | 108 | 369 | 762 | 1,172 |

When the average first crosses:

| Major | Rp100 mn | Rp500 mn | Rp1 bn |
|---|---|---|---|
| Computer Science | Jun 2032 | May 2037 | Apr 2041 (age 32) |
| Accounting | Oct 2032 | May 2038 | Mar 2042 (33) |
| Business Management | Nov 2032 | Aug 2038 | Dec 2042 (33) |
| VCD | Jul 2032 | Apr 2038 | Jan 2043 (34) |
| Law | May 2033 | Jan 2040 | Jul 2043 (34) |
| Civil Engineering | Nov 2032 | Jan 2039 | Feb 2044 (35) |
| Medicine | Jan 2035 | Mar 2040 | Feb 2045 (36) |
| Teacher | Apr 2034 | May 2041 | Aug 2047 (38) |

What the monthly data shows:

- **During university everyone is almost the same** (±57 million at age 22, from allowance and side jobs). Law is slightly lower because of tuition costs.
- **Computer Science leads from 2032** and is never overtaken through age 40.
- **Medicine starts slowest.** At age 25 its average is only 64 million (clinical rotation and internship years), then it catches up after starting practice. Even so, by age 40 it is still below five other majors.
- **Law is the late sprinter.** At age 30 it is still 7th, then overtakes VCD and Business Management after age 35 and finishes 3rd. Its career (partner, senior in-house) only pays off big later.
- **VCD is fast early, slows at the end.** 2nd at age 25, down to 5th at age 40.
- **Civil Engineering is overtaken by Law and Medicine** in the second half.
- **Negative wealth is rare.** The highest percentage in a single month: Medicine 2.6% (August 2042) and Teacher 0.7% (June 2035). Other majors 0%.


## 5. Limitations

- **Not the maximum potential of a major.** Only variations around the three play styles of the Claude agents are randomized. Very different strategies are untested, for example a doctor who seriously pursues a specialty from the start, or a teacher who also opens a large tutoring business. So this ranking is "major + a reasonable way of playing".
- **The parameters are a model.** Salaries, event probabilities, and asset returns are calibrated from public data where available, and the rest are assumptions (marked [ASSUMPTION] in `RULES.md`).
- **Everyone lives in the same world.** They compete in the same job market, so a major with few openings is also affected by its competitors.
- **The clones of the three styles choose to stay in the same home** when the partner is transferred (the partner gives up their job). The long-distance (LDR) option has not been used by the clones.

## 6. How to repeat it

```
python -m engine.mc_player --worlds 200      # clone of each agent (runs/mc_player/clones.json)
python -m engine.mc_jitter                   # 50 variants × 200 worlds, final result at age 40
python -m engine.mc_monthly                  # the same simulation, with monthly recording
```

Every step is deterministic: with the same engine and clones, the result is identical down to the rupiah. `mc_monthly` uses exactly the same variants as `mc_jitter` (`runs/mc_jitter/variants.json`), and its final values have been checked to match the `mc_jitter` results.
