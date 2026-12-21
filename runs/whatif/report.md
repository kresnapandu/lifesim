# What if: the value of each major agent decision

Every major decision an agent actually took (applying for jobs, resigning, further study, business, moving city, buying/selling property, personal loan (KTA), marrying, trying for a child, paying parents' bills) is cancelled or delayed by a year, then the run is replayed to age 40 in the same world (original seed and run rules, current engine). All other recorded decisions stay unchanged.

**Decision value** = real wealth at age 40 if the decision is taken as originally (replay) − if that decision is cancelled (or delayed a year), in million 2027 rupiah. Positive = the original decision added wealth; negative = the original decision reduced wealth. The happiness column = the difference in the age-40 happiness score, computed the same way.

**Limitation:** decisions in later years do not react. Cancelling a marriage or a house means "never", except for the "delay" variant; later decisions that refer to a house that was never bought are rejected by the engine (err column). Luck for each kind of event is reused from the original story, but draws within the same section (for example the outcome of job applications) can still shift if the number of draws changes.

## 0. Replay with the current engine

| Run | Andi | Bunga | Citra | Dimas | Eka | Fajar | Gita | Hadi |
|---|---|---|---|---|---|---|---|---|
| run1 | 1,767 (1,507) | 1,276 (1,171) | 2,119 (1,803) | 887 (753) | 6,594 (5,392) | 873 (777) | 1,438 (1,221) | 897 (728) |
| run2 | 4,113 (3,080) | 1,017 (888) | 2,055 (1,702) | 1,286 (984) | 3,653 (3,084) | 1,024 (840) | 1,310 (1,045) | 1,198 (942) |
| run3 | 1,291 (1,346) | 806 | 843 | 1,082 | 892 | 959 | 1,530 | 563 |

Numbers in brackets = the run's official result (different because of engine corrections made after that run). All decision values below are computed against the replay, not the official result.

## 1. The most decisive decisions, all runs

| # | Run | Person | Decision | Tested by | Value | Happiness | Effect on the other 7 |
|---|---|---|---|---|---|---|---|
| 1 | run1 | Eka | 2031: further study (advocate) | cancel | **+6,352** | +17 | +241 |
| 2 | run1 | Eka | 2034: applied for jobs (5 applications) | cancel | **+5,102** | +15 | +0 |
| 3 | run2 | Citra | 2031: applied for jobs (5 applications) | cancel | **+3,131** | +83 | +1,547 |
| 4 | run2 | Dimas | 2031: applied for jobs (5 applications) | cancel | **+1,515** | +46 | +0 |
| 5 | run1 | Bunga | 2041: further study (residency_university) | delay | **+1,478** | +59 | +0 |
| 6 | run2 | Dimas | 2035: married (simple reception) | cancel | **−1,477** | +6 | +0 |
| 7 | run2 | Eka | 2044: applied for jobs (1 applications) | cancel | **+1,396** | +1 | +0 |
| 8 | run3 | Dimas | 2032: applied for jobs (5 applications) | cancel | **+1,245** | +32 | −7 |
| 9 | run1 | Andi | 2036: married (simple reception) | cancel | **−1,220** | +11 | +0 |
| 10 | run3 | Andi | 2034: married (simple reception) | cancel | **−1,144** | +2 | +0 |
| 11 | run1 | Citra | 2036: applied for jobs (3 applications) | cancel | **+1,027** | -1 | +709 |
| 12 | run1 | Fajar | 2032: applied for jobs (5 applications) | cancel | **+950** | +29 | +468 |
| 13 | run2 | Andi | 2044: applied for jobs (3 applications) | cancel | **+933** | +1 | +1,396 |
| 14 | run2 | Fajar | 2033: married (simple reception) | cancel | **−930** | +3 | +0 |
| 15 | run2 | Hadi | 2031: further study (teacher_cert) | cancel | **+923** | +8 | +0 |
| 16 | run2 | Hadi | 2031: further study (teacher_cert) | delay | **+923** | +8 | +0 |
| 17 | run3 | Hadi | 2034: applied for jobs (1 applications) | cancel | **+891** | +39 | +0 |
| 18 | run2 | Gita | 2034: married (simple reception) | cancel | **−882** | +7 | +0 |
| 19 | run1 | Citra | 2035: started trying for a child | cancel (no more children) | **−850** | +8 | +0 |
| 20 | run1 | Citra | 2031: applied for jobs (5 applications) | cancel | **−819** | +0 | −180 |
| 21 | run1 | Andi | 2039: applied for jobs (3 applications) | cancel | **+799** | +23 | +0 |
| 22 | run1 | Dimas | 2033: applied for jobs (5 applications) | cancel | **+755** | +50 | +0 |
| 23 | run2 | Dimas | 2036: started trying for a child | cancel (no more children) | **−752** | +3 | +0 |
| 24 | run2 | Fajar | 2037: applied for jobs (2 applications) | cancel | **−745** | +10 | +499 |
| 25 | run3 | Eka | 2033: applied for jobs (5 applications) | cancel | **−733** | -0 | −169 |

The effect on others comes from the shared job market (openings taken or left).

## 2. Average value per kind of decision

| Decision | Tested by | Count | Median value | Adds wealth | Median happiness |
|---|---|---|---|---|---|
| applied for jobs | cancel | 206 | +0 | 29% | +0.0 |
| sold investments | cancel | 91 | −1 | 37% | +0.0 |
| bought | cancel | 46 | +38 | 61% | +0.4 |
| bought | delay | 46 | +11 | 59% | +0.0 |
| started trying for a child | delay | 46 | −201 | 0% | +1.5 |
| started trying for a child | cancel | 46 | −253 | 0% | +3.7 |
| further study | cancel | 28 | +0 | 21% | +0.0 |
| further study | delay | 28 | +0 | 36% | +0.0 |
| married | cancel | 25 | −411 | 12% | +7.3 |
| married | delay | 25 | +7 | 56% | +0.0 |
| sold a house | cancel | 12 | −1 | 42% | +0.0 |
| paid parents' medical bill | cancel | 5 | −63 | 0% | +0.2 |
| started a business | cancel | 2 | +0 | 0% | +0.0 |
| renovated | cancel | 2 | −16 | 0% | +0.0 |

## run1: each person's three best and worst decisions

| Person | Most beneficial | Most harmful |
|---|---|---|
| Andi | 2039: applied for jobs (3 applications) — tested by cancel **+799** (err +11)<br>2044: applied for jobs (5 applications) — tested by cancel **+619**<br>2047: applied for jobs (2 applications) — tested by cancel **+137** | 2036: married (simple reception) — tested by cancel **−1,220**<br>2038: started trying for a child — tested by cancel (no more children) **−465**<br>2038: started trying for a child — tested by delay **−341** |
| Bunga | 2041: further study (residency_university) — tested by delay **+1,478** (err +7)<br>2036: applied for jobs (1 applications) — tested by cancel **+693** (err +7)<br>2035: married (simple reception) — tested by cancel **+130** | 2037: started trying for a child — tested by cancel (no more children) **−440**<br>2037: started trying for a child — tested by delay **−295**<br>2042: started trying for a child — tested by delay **−146** |
| Citra | 2036: applied for jobs (3 applications) — tested by cancel **+1,027**<br>2032: bought (house_subsidized) — tested by cancel **+91** (err +5)<br>2033: married (simple reception) — tested by delay **+50** | 2035: started trying for a child — tested by cancel (no more children) **−850**<br>2031: applied for jobs (5 applications) — tested by cancel **−819**<br>2035: started trying for a child — tested by delay **−477** |
| Dimas | 2033: applied for jobs (5 applications) — tested by cancel **+755** (err +20)<br>2043: applied for jobs (5 applications) — tested by cancel **+199**<br>2035: bought (house_small) — tested by cancel **+94** (err +14) | 2037: started trying for a child — tested by cancel (no more children) **−377**<br>2037: started trying for a child — tested by delay **−225**<br>2035: married (medium reception) — tested by cancel **−186** |
| Eka | 2031: further study (advocate) — tested by cancel **+6,352** (err +8)<br>2034: applied for jobs (5 applications) — tested by cancel **+5,102** (err +16)<br>2040: bought (apartment_2br) — tested by cancel **+176** (err +7) | 2039: married (medium reception) — tested by cancel **−555**<br>2040: started trying for a child — tested by cancel (no more children) **−370**<br>2045: started trying for a child — tested by delay **−160** |
| Fajar | 2032: applied for jobs (5 applications) — tested by cancel **+950** (err +16)<br>2040: applied for jobs (5 applications) — tested by cancel **+713** (err +3)<br>2043: applied for jobs (1 applications) — tested by cancel **+599** (err +1) | 2034: married (simple reception) — tested by cancel **−497**<br>2036: started trying for a child — tested by delay **−231**<br>2036: started trying for a child — tested by cancel (no more children) **−231** |
| Gita | 2042: applied for jobs (2 applications) — tested by cancel **+414**<br>2032: applied for jobs (2 applications) — tested by cancel **+211** (err +7)<br>2035: bought (apartment_2br) — tested by cancel **+150** (err +13) | 2035: married (simple reception) — tested by cancel **−709**<br>2036: started trying for a child — tested by cancel (no more children) **−447**<br>2036: started trying for a child — tested by delay **−308** |
| Hadi | 2036: applied for jobs (2 applications) — tested by cancel **+709**<br>2031: further study (teacher_cert) — tested by cancel **+630**<br>2031: further study (teacher_cert) — tested by delay **+630** | 2035: started trying for a child — tested by cancel (no more children) **−518**<br>2038: started trying for a child — tested by cancel (no more children) **−227**<br>2033: married (simple reception) — tested by cancel **−73** |

## run2: each person's three best and worst decisions

| Person | Most beneficial | Most harmful |
|---|---|---|
| Andi | 2044: applied for jobs (3 applications) — tested by cancel **+933**<br>2038: applied for jobs (3 applications) — tested by cancel **+525**<br>2032: applied for jobs (4 applications) — tested by cancel **+287** | 2034: bought (house_subsidized) — tested by cancel **−244** (err +14)<br>2031: applied for jobs (5 applications) — tested by cancel **−41** (err +3)<br>2040: sold investments (stocks) — tested by cancel **−33** |
| Bunga | 2038: applied for jobs (2 applications) — tested by cancel **+181**<br>2039: married (simple reception) — tested by delay **+41** | 2040: started trying for a child — tested by cancel (no more children) **−338**<br>2034: applied for jobs (4 applications) — tested by cancel **−291** (err +1)<br>2040: started trying for a child — tested by delay **−216** |
| Citra | 2031: applied for jobs (5 applications) — tested by cancel **+3,131** (err +27)<br>2032: bought (house_subsidized) — tested by cancel **+84** (err +8)<br>2045: sold investments (stocks) — tested by cancel **+14** | 2035: started trying for a child — tested by cancel (no more children) **−699**<br>2035: started trying for a child — tested by delay **−399**<br>2037: started trying for a child — tested by delay **−307** |
| Dimas | 2031: applied for jobs (5 applications) — tested by cancel **+1,515** (err +19)<br>2032: bought (motorcycle) — tested by cancel **+312**<br>2032: bought (motorcycle) — tested by delay **+312** | 2035: married (simple reception) — tested by cancel **−1,477**<br>2036: started trying for a child — tested by cancel (no more children) **−752**<br>2036: started trying for a child — tested by delay **−464** |
| Eka | 2044: applied for jobs (1 applications) — tested by cancel **+1,396**<br>2033: applied for jobs (5 applications) — tested by cancel **+158**<br>2031: applied for jobs (5 applications) — tested by cancel **+156** | 2044: married (medium reception) — tested by cancel **−274**<br>2044: started trying for a child — tested by cancel (no more children) **−253**<br>2040: bought (apartment_2br) — tested by cancel **−248** (err +5) |
| Fajar | 2035: bought (motorcycle) — tested by cancel **+180**<br>2033: bought (house_subsidized) — tested by cancel **+71** (err +8)<br>2033: married (simple reception) — tested by delay **+61** | 2033: married (simple reception) — tested by cancel **−930**<br>2037: applied for jobs (2 applications) — tested by cancel **−745**<br>2034: started trying for a child — tested by cancel (no more children) **−565** |
| Gita | 2037: applied for jobs (4 applications) — tested by cancel **+499** (err +5)<br>2031: applied for jobs (5 applications) — tested by cancel **+454** (err +12)<br>2042: applied for jobs (2 applications) — tested by cancel **+404** (err +5) | 2034: married (simple reception) — tested by cancel **−882**<br>2035: started trying for a child — tested by cancel (no more children) **−286**<br>2040: started trying for a child — tested by cancel (no more children) **−98** |
| Hadi | 2031: further study (teacher_cert) — tested by cancel **+923** (err +5)<br>2031: further study (teacher_cert) — tested by delay **+923** (err +5)<br>2032: applied for jobs (5 applications) — tested by cancel **+504** (err +20) | 2036: married (simple reception) — tested by cancel **−514**<br>2037: started trying for a child — tested by cancel (no more children) **−448**<br>2037: started trying for a child — tested by delay **−261** |

## run3: each person's three best and worst decisions

| Person | Most beneficial | Most harmful |
|---|---|---|
| Andi | 2041: applied for jobs (2 applications) — tested by cancel **+305**<br>2043: applied for jobs (2 applications) — tested by cancel **+175**<br>2034: applied for jobs (3 applications) — tested by cancel **+97** | 2034: married (simple reception) — tested by cancel **−1,144**<br>2035: started trying for a child — tested by cancel (no more children) **−596**<br>2035: started trying for a child — tested by delay **−331** |
| Bunga | 2036: applied for jobs (1 applications) — tested by cancel **+688** (err +8)<br>2035: bought (motorcycle) — tested by cancel **+151**<br>2035: bought (motorcycle) — tested by delay **+151** | 2034: applied for jobs (4 applications) — tested by cancel **−509** (err +7)<br>2037: started trying for a child — tested by cancel (no more children) **−508**<br>2035: married (simple reception) — tested by cancel **−303** |
| Citra | 2037: bought (house_subsidized) — tested by cancel **+65** (err +11)<br>2035: applied for jobs (5 applications) — tested by cancel **+33**<br>2045: sold investments (stocks) — tested by cancel **+28** | 2036: applied for jobs (4 applications) — tested by cancel **−608** (err +12)<br>2044: married (simple reception) — tested by cancel **−381**<br>2044: married (simple reception) — tested by delay **−236** |
| Dimas | 2032: applied for jobs (5 applications) — tested by cancel **+1,245** (err +11)<br>2045: sold investments (stocks) — tested by cancel **+57**<br>2043: bought (house_small) — tested by cancel **+26** (err +6) | 2037: married (simple reception) — tested by cancel **−667**<br>2038: started trying for a child — tested by cancel (no more children) **−527**<br>2038: started trying for a child — tested by delay **−295** |
| Eka | 2035: applied for jobs (5 applications) — tested by cancel **+670**<br>2036: bought (house_subsidized) — tested by cancel **+200** (err +13)<br>2034: applied for jobs (5 applications) — tested by cancel **+19** | 2033: applied for jobs (5 applications) — tested by cancel **−733**<br>2039: started trying for a child — tested by cancel (no more children) **−364**<br>2038: married (simple reception) — tested by cancel **−325** |
| Fajar | 2033: married (simple reception) — tested by delay **+164** (err +11)<br>2035: bought (house_subsidized) — tested by cancel **+80** (err +10)<br>2045: sold investments (stocks, deposit) — tested by cancel **+41** | 2036: started trying for a child — tested by cancel (no more children) **−451**<br>2040: started trying for a child — tested by delay **−199**<br>2040: started trying for a child — tested by cancel (no more children) **−199** |
| Gita | 2045: applied for jobs (2 applications) — tested by cancel **+384**<br>2037: applied for jobs (4 applications) — tested by cancel **+131**<br>2041: applied for jobs (1 applications) — tested by cancel **+75** | 2037: married (simple reception) — tested by cancel **−411**<br>2038: started trying for a child — tested by cancel (no more children) **−297**<br>2042: started trying for a child — tested by delay **−135** |
| Hadi | 2034: applied for jobs (1 applications) — tested by cancel **+891** (err +9)<br>2038: further study (teacher_cert) — tested by cancel **+467** (err +5)<br>2034: bought (house_subsidized) — tested by cancel **+182** (err +16) | 2033: married (simple reception) — tested by cancel **−612**<br>2035: started trying for a child — tested by cancel (no more children) **−527**<br>2035: started trying for a child — tested by delay **−283** |

