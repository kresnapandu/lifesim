# Per-player Monte Carlo: personality clones in 200 worlds

Each LLM agent from run1, run2, run3 is turned into a bot that imitates its decisions: investment mix, time split, the career tracks it chose, age at marriage and at having children, when and what home it bought, support for its parents, and how it reacted when markets fell. The clone's living-cost cap is fitted so that its spending-to-income ratio matches the original agent. The clones then live in the same random economic worlds as everyone else (worlds 1000–1199), together with the default bot as a paired comparison.

All figures are real net worth at age 40 (2049), in millions of 2027 rupiah.

**Limitation:** a clone only imitates the broad strokes. Specific moments, such as which job offer was taken or when the agent resigned, are not copied. So a clone's figure means "a person with that lifestyle and those choices", not the agent itself.

## 1. How close the clone is to the original (original world, original rules)

| Person | Run1 original | Clone run1 | Run2 original | Clone run2 | Run3 original | Clone run3 |
|---|---|---|---|---|---|---|
| Andi | 1,507 | 2,440 | 3,080 | 3,550 | 1,346 | 1,081 |
| Bunga | 1,171 | 1,385 | 888 | 2,928 | 806 | 1,134 |
| Citra | 1,802 | 2,233 | 1,702 | 3,072 | 843 | 812 |
| Dimas | 753 | 797 | 984 | 2,061 | 1,082 | 550 |
| Eka | 5,392 | 1,451 | 3,084 | 3,106 | 892 | 1,144 |
| Fajar | 777 | 1,927 | 840 | 2,438 | 959 | 1,192 |
| Gita | 1,221 | 1,658 | 1,045 | 1,529 | 1,530 | 3,011 |
| Hadi | 728 | 621 | 942 | 1,471 | 563 | 374 |

A large gap means the agent's result was driven more by specific moments than by its general style.

## 2a. Wealth spread of the run1 clones

| Person | p10 | p25 | Median | p75 | p90 | P(≥1 bn) | Original world is at percentile | Mean years unemployed |
|---|---|---|---|---|---|---|---|---|
| Eka | 1,134 | 1,585 | **2,303** | 2,935 | 3,957 | 94% | p20 | 0.3 |
| Fajar | 1,248 | 1,656 | **2,297** | 3,062 | 3,607 | 97% | p34 | 0.3 |
| Andi | 1,245 | 1,641 | **2,048** | 2,795 | 3,542 | 94% | p66 | 0.4 |
| Citra | 1,145 | 1,528 | **2,009** | 2,642 | 3,170 | 94% | p58 | 0.6 |
| Gita | 994 | 1,400 | **1,775** | 2,428 | 2,901 | 90% | p43 | 0.1 |
| Dimas | 754 | 1,194 | **1,531** | 2,080 | 2,828 | 80% | p10 | 0.5 |
| Bunga | 711 | 1,062 | **1,520** | 2,235 | 3,095 | 78% | p44 | 0.0 |
| Hadi | 519 | 763 | **1,184** | 1,621 | 2,123 | 60% | p16 | 0.0 |

The "original world" column shows how lucky that run's world was for this strategy. Note: the original world uses that run's old rules, so the comparison is somewhat rough.

## 2b. Wealth spread of the run2 clones

| Person | p10 | p25 | Median | p75 | p90 | P(≥1 bn) | Original world is at percentile | Mean years unemployed |
|---|---|---|---|---|---|---|---|---|
| Andi | 2,148 | 2,514 | **3,163** | 4,001 | 4,981 | 100% | p58 | 0.2 |
| Eka | 1,474 | 2,042 | **2,775** | 3,513 | 4,512 | 98% | p60 | 0.2 |
| Citra | 999 | 1,499 | **2,099** | 2,841 | 3,522 | 90% | p80 | 0.7 |
| Gita | 1,314 | 1,631 | **2,032** | 2,538 | 3,220 | 97% | p20 | 0.1 |
| Fajar | 995 | 1,384 | **1,865** | 2,580 | 3,352 | 90% | p72 | 0.5 |
| Bunga | 944 | 1,348 | **1,811** | 2,467 | 3,398 | 86% | p84 | 0.0 |
| Dimas | 812 | 1,094 | **1,460** | 1,923 | 2,349 | 80% | p78 | 0.5 |
| Hadi | 493 | 724 | **1,150** | 1,530 | 1,929 | 60% | p73 | 0.0 |

The "original world" column shows how lucky that run's world was for this strategy. Note: the original world uses that run's old rules, so the comparison is somewhat rough.

## 2c. Wealth spread of the run3 clones

| Person | p10 | p25 | Median | p75 | p90 | P(≥1 bn) | Original world is at percentile | Mean years unemployed |
|---|---|---|---|---|---|---|---|---|
| Citra | 1,597 | 2,244 | **2,989** | 3,564 | 4,142 | 98% | p0 | 0.3 |
| Andi | 1,434 | 1,790 | **2,326** | 3,041 | 3,658 | 98% | p2 | 0.3 |
| Gita | 1,424 | 1,751 | **2,310** | 2,898 | 3,249 | 97% | p79 | 0.1 |
| Fajar | 1,024 | 1,323 | **1,832** | 2,351 | 3,290 | 90% | p17 | 0.5 |
| Bunga | 1,026 | 1,301 | **1,675** | 2,029 | 2,333 | 92% | p14 | 0.0 |
| Eka | 870 | 1,067 | **1,390** | 1,713 | 2,093 | 84% | p28 | 0.2 |
| Dimas | 636 | 974 | **1,351** | 1,751 | 2,128 | 74% | p6 | 0.4 |
| Hadi | 364 | 596 | **950** | 1,422 | 1,798 | 46% | p11 | 0.0 |

The "original world" column shows how lucky that run's world was for this strategy. Note: the original world uses that run's old rules, so the comparison is somewhat rough.

## 3. Agent strategy vs default bot in the same world

The difference is computed per world (clone − default bot of the same major), so the economic fate is exactly the same.

| Person | Median difference run1 | Clone run1 wins | Median difference run2 | Clone run2 wins | Median difference run3 | Clone run3 wins | Default bot median |
|---|---|---|---|---|---|---|---|
| Andi | -927 | 14% | -68 | 48% | -733 | 16% | 3,196 |
| Bunga | -1,229 | 10% | -1,210 | 18% | -1,436 | 11% | 3,035 |
| Citra | -578 | 26% | -480 | 30% | -39 | 48% | 2,763 |
| Dimas | -755 | 15% | -873 | 11% | -1,033 | 8% | 2,444 |
| Eka | -187 | 41% | +233 | 59% | -1,000 | 14% | 2,320 |
| Fajar | -305 | 35% | -798 | 22% | -831 | 17% | 2,627 |
| Gita | -350 | 25% | -104 | 44% | +16 | 51% | 2,201 |
| Hadi | +173 | 63% | +108 | 57% | -37 | 47% | 958 |

## 4. Fate vs decisions

Width of fate = p10–p90 distance of the same clone across different worlds. Decision effect = distance between the highest and lowest clone median across runs (same major, different decisions).

| Major (person) | Width of fate run1 | Width of fate run2 | Width of fate run3 | Decision effect across runs |
|---|---|---|---|---|
| Computer Science (Andi) | 2,297 | 2,833 | 2,224 | 1,116 |
| Medicine (Bunga) | 2,384 | 2,453 | 1,307 | 291 |
| Accounting (Citra) | 2,025 | 2,522 | 2,545 | 980 |
| Civil Engineering (Dimas) | 2,074 | 1,536 | 1,492 | 180 |
| Law (Eka) | 2,823 | 3,038 | 1,223 | 1,385 |
| Business Management (Fajar) | 2,360 | 2,358 | 2,266 | 466 |
| Visual Communication Design (Gita) | 1,907 | 1,906 | 1,825 | 535 |
| Education (Teacher) (Hadi) | 1,604 | 1,436 | 1,434 | 234 |

## 5. How often each person ends up the richest

| Person | Clone run1 | Clone run2 | Clone run3 |
|---|---|---|---|
| Andi | 13% | 44% | 24% |
| Bunga | 13% | 8% | 0% |
| Citra | 13% | 8% | 52% |
| Dimas | 4% | 1% | 1% |
| Eka | 26% | 30% | 0% |
| Fajar | 27% | 7% | 8% |
| Gita | 4% | 2% | 16% |
| Hadi | 0% | 0% | 0% |

## 6. Clone settings

| Clone | Stocks | Max living cost | Work+overtime | Side work | Applications/yr | Mobility | Career tracks | Marriage/children | Home | Parent support |
|---|---|---|---|---|---|---|---|---|---|---|
| Andi run1 | 35% | 0.85 | 48 | 7 | 2 | local | it_corporate, it_startup | age 27 / 2 children | subsidized at age 24, down payment 1% | 0.11 |
| Bunga run1 | 32% | 0.85 | 59 | 0 | 0 | local | dr_civil, dr_general, dr_specialist | age 26 / 2 children | small at age 25, down payment 20% | 0.06 |
| Citra run1 | 30% | 0.75 | 58 | 0 | 1 | local | acc_big4, acc_civil | age 24 / 2 children | subsidized at age 22, down payment 1% | 0.06 |
| Dimas run1 | 35% | 0.75 | 55 | 2 | 0 | local | mgmt_corporate | age 26 / 2 children | small at age 25, down payment 30% | 0.16 |
| Eka run1 | 47% | 0.45 | 58 | 0 | 1 | local | law_firm_top, law_inhouse | age 30 / 2 children | small at age 27, down payment 30% | 0.09 |
| Fajar run1 | 30% | 0.90 | 33 | 11 | 2 | anywhere | acc_industry, mgmt_corporate | age 25 / 1 children | subsidized at age 24, down payment 10% | 0.36 |
| Gita run1 | 35% | 0.85 | 49 | 10 | 1 | anywhere | vcd_agency, vcd_uiux | age 26 / 2 children | small at age 25, down payment 20% | 0.16 |
| Hadi run1 | 38% | 0.80 | 55 | 6 | 0 | local | teacher_civil, teacher_pppk | age 24 / 2 children | subsidized at age 23, down payment 1% | 0.12 |
| Andi run2 | 38% | 0.65 | 44 | 11 | 2 | anywhere | vcd_uiux, it_corporate, it_civil | no | subsidized at age 24, down payment 1% | 0.11 |
| Bunga run2 | 26% | 0.75 | 55 | 1 | 0 | local | dr_civil, dr_general, dr_specialist | age 30 / 2 children | small at age 28, down payment 20% | 0.16 |
| Citra run2 | 24% | 0.65 | 58 | 1 | 0 | local | acc_civil | age 24 / 2 children | subsidized at age 22, down payment 1% | 0.12 |
| Dimas run2 | 28% | 0.90 | 55 | 2 | 0 | local | ce_civil | age 26 / 2 children | subsidized at age 23, down payment 10% | 0.16 |
| Eka run2 | 32% | 0.50 | 56 | 0 | 3 | anywhere | law_inhouse | age 35 / 2 children | small at age 30, down payment 50% | 0.11 |
| Fajar run2 | 26% | 0.80 | 51 | 3 | 0 | local | mgmt_corporate, civil_general | age 24 / 2 children | subsidized at age 23, down payment 1% | 0.08 |
| Gita run2 | 24% | 0.75 | 43 | 14 | 2 | anywhere | vcd_agency, vcd_uiux | age 25 / 2 children | small at age 33, down payment 100% | 0.14 |
| Hadi run2 | 23% | 0.85 | 54 | 8 | 0 | local | teacher_civil, teacher_pppk | age 27 / 2 children | subsidized at age 26, down payment 1% | 0.14 |
| Andi run3 | 25% | 0.80 | 41 | 14 | 2 | local | it_corporate, it_civil, it_startup, mgmt_corporate | age 25 / 2 children | small at age 25, down payment 30% | 0.07 |
| Bunga run3 | 20% | 0.80 | 59 | 3 | 0 | local | dr_civil, dr_general | age 26 / 2 children | subsidized at age 26, down payment 1% | 0.23 |
| Citra run3 | 19% | 0.75 | 40 | 2 | 1 | anywhere | acc_big4, acc_industry, acc_civil | age 35 / 1 children | subsidized at age 27, down payment 1% | 0.11 |
| Dimas run3 | 16% | 0.85 | 55 | 1 | 0 | local | ce_consultant, ce_civil | age 28 / 2 children | subsidized at age 23, down payment 1% | 0.12 |
| Eka run3 | 14% | 0.85 | 43 | 2 | 1 | local | law_firm_small, law_prosecutor | age 29 / 2 children | subsidized at age 26, down payment 1% | 0.09 |
| Fajar run3 | 30% | 0.90 | 44 | 6 | 1 | local | it_corporate, mgmt_corporate, civil_general | age 24 / 2 children | subsidized at age 24, down payment 1% | 0.28 |
| Gita run3 | 22% | 0.65 | 40 | 13 | 2 | anywhere | vcd_agency, vcd_uiux | age 28 / 2 children | small at age 28, down payment 25% | 0.12 |
| Hadi run3 | 27% | 0.80 | 54 | 4 | 0 | local | teacher_civil, teacher_private | age 24 / 2 children | subsidized at age 24, down payment 1% | 0.08 |
