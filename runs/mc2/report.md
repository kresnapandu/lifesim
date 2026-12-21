# Two-layer Monte Carlo: world × decisions

60 worlds (economic seeds; the first world = seed 2027, the same as run1) × 30 random personalities per person = 14,400 life paths, plus the default bot in every world as a comparison. Personality k is used in every world (crossed design), so the effects of the world and of the decisions can be separated.

All wealth = real net worth at age 40, in 2027 rupiah.

## 1. Wealth spread per major

| Major | p10 | Median | p90 | Default bot median | Happiness (median) | Unemployed ≥1 yr |
|---|---|---|---|---|---|---|
| Medicine | 1.39 bn | **2.89 bn** | 6.05 bn | 3.32 bn | 82 | 0% |
| Accounting | 1.55 bn | **2.82 bn** | 4.66 bn | 3.00 bn | 87 | 23% |
| Computer Science | 1.48 bn | **2.76 bn** | 4.91 bn | 3.32 bn | 86 | 20% |
| Business Management | 1.41 bn | **2.75 bn** | 5.26 bn | 2.94 bn | 84 | 30% |
| Civil Engineering | 1.39 bn | **2.50 bn** | 4.55 bn | 2.52 bn | 83 | 17% |
| Law | 1.28 bn | **2.43 bn** | 4.36 bn | 2.53 bn | 84 | 15% |
| Visual Communication Design | 1.02 bn | **1.95 bn** | 3.42 bn | 2.24 bn | 77 | 14% |
| Education (Teacher) | 494 mn | **1.21 bn** | 2.52 bn | 961 mn | 76 | 0% |

## 2. Where do differences in wealth come from?

Total variation in wealth (all majors) is split into:
- **Major**: differences in the average between majors.
- **World**: economic fate (crises, IHSG (Jakarta Composite Index), inflation), the same for every personality in that world.
- **Decisions**: the personality, averaged over all worlds.
- **Interaction + personal luck**: decisions that are good in one world but bad in another, plus the personal dice (getting hired, layoffs, illness, finding a partner) that also shift because decisions differ.

| Source | Share of variation |
|---|---|
| Major | **16%** |
| World | **39%** |
| Decisions | **12%** |
| Interaction + personal luck | 34% |

Per major (without the major component):

| Major | World | Decisions | Interaction + luck | Decision range* |
|---|---|---|---|---|
| Computer Science | 48% | 15% | 37% | 2.35 bn – 3.75 bn |
| Medicine | 38% | 22% | 40% | 2.33 bn – 4.42 bn |
| Accounting | 53% | 8% | 40% | 2.48 bn – 3.59 bn |
| Civil Engineering | 55% | 8% | 37% | 2.35 bn – 3.37 bn |
| Law | 37% | 13% | 50% | 2.17 bn – 3.43 bn |
| Business Management | 48% | 13% | 40% | 2.33 bn – 3.83 bn |
| Visual Communication Design | 49% | 14% | 37% | 1.59 bn – 2.77 bn |
| Education (Teacher) | 45% | 13% | 41% | 1.05 bn – 1.72 bn |

\* Average wealth (over all worlds) of the p10 vs p90 personality: how far decisions alone can shift the result.

## 3. Which decisions matter most?

Regression of wealth and happiness on the personality knobs, after removing the effect of major and world. Figure = average change if the knob is moved by 1 standard deviation (± a third of its range).

| Knob | Wealth | Happiness |
|---|---|---|
| Side-work time | +278 mn | -0.6 |
| Living-cost cap (× income) | −213 mn | +1.5 |
| Willing to work in another city | +100 mn | +0.2 |
| Stock share of investments | +97 mn | -0.0 |
| Target number of children | −77 mn | +2.1 |
| Buy a house | −71 mn | +0.6 |
| Mid-size house (not small) | −49 mn | -0.7 |
| Rest/family time | −40 mn | +2.5 |
| Sell stocks when the market falls | −38 mn | +0.1 |
| Support to parents (max × salary) | +27 mn | -0.0 |
| Emergency fund (months) | −27 mn | +0.1 |
| Pay-rise threshold to switch jobs | −20 mn | -0.4 |
| Wants to marry | +19 mn | +1.7 |
| Main work time + overtime | +11 mn | -1.6 |
| House down payment (%) | +11 mn | +0.6 |

These knobs explain 14% of the variation in wealth and 42% of the variation in happiness within the same major × world pair. The rest is personal luck and interaction.

## 4. Agents run1 compared with 30 random personalities in the same world (seed 2027)

Percentile = the percentage of random personalities of the same major that the agent beats. The agent's wealth is taken from its original run; if asset returns were recalibrated after that run (see RULES.md, tenth correction), the agent's figure uses the old returns and tends to be lower.

Note: the rules (`rules`) of run1 differ from this Monte Carlo's rules ({'auto_search_rooted_from_turn': 14, 'flpp_must_occupy_from_turn': 99, 'happiness_soft_cap_from_turn': 99, 'partner_away_from_turn': 99, 'online_loan_policy_from_turn': 99} vs {'auto_search_rooted_from_turn': 14, 'flpp_must_occupy_from_turn': 99, 'happiness_soft_cap_from_turn': 99}), so the comparison is slightly uneven.

| Name | Major | Agent | Random median (same world) | Wealth percentile | Agent happiness | Happiness percentile |
|---|---|---|---|---|---|---|
| Eka | Law | **5.39 bn** | 1.77 bn | p100 | 100 | p100 |
| Citra | Accounting | **1.80 bn** | 2.46 bn | p7 | 94 | p87 |
| Andi | Computer Science | **1.51 bn** | 2.40 bn | p10 | 97 | p97 |
| Gita | Visual Communication Design | **1.22 bn** | 1.72 bn | p10 | 93 | p97 |
| Bunga | Medicine | **1.17 bn** | 1.91 bn | p3 | 96 | p100 |
| Fajar | Business Management | **777 mn** | 1.75 bn | p0 | 87 | p80 |
| Dimas | Civil Engineering | **753 mn** | 1.50 bn | p7 | 79 | p67 |
| Hadi | Education (Teacher) | **728 mn** | 1.67 bn | p3 | 98 | p100 |

## 5. Agents run2 compared with 30 random personalities in the same world (seed 1030)

Percentile = the percentage of random personalities of the same major that the agent beats. The agent's wealth is taken from its original run; if asset returns were recalibrated after that run (see RULES.md, tenth correction), the agent's figure uses the old returns and tends to be lower.

Note: the rules (`rules`) of run2 differ from this Monte Carlo's rules ({'partner_away_from_turn': 99, 'online_loan_policy_from_turn': 99} vs {'auto_search_rooted_from_turn': 14, 'flpp_must_occupy_from_turn': 99, 'happiness_soft_cap_from_turn': 99}), so the comparison is slightly uneven.

| Name | Major | Agent | Random median (same world) | Wealth percentile | Agent happiness | Happiness percentile |
|---|---|---|---|---|---|---|
| Eka | Law | **3.08 bn** | 2.74 bn | p60 | 90 | p73 |
| Andi | Computer Science | **3.08 bn** | 2.90 bn | p60 | 84 | p37 |
| Citra | Accounting | **1.70 bn** | 3.69 bn | p0 | 87 | p37 |
| Gita | Visual Communication Design | **1.04 bn** | 2.12 bn | p7 | 81 | p93 |
| Dimas | Civil Engineering | **984 mn** | 3.80 bn | p0 | 89 | p80 |
| Hadi | Education (Teacher) | **942 mn** | 1.15 bn | p20 | 87 | p97 |
| Bunga | Medicine | **888 mn** | 4.53 bn | p0 | 90 | p53 |
| Fajar | Business Management | **840 mn** | 2.67 bn | p0 | 87 | p90 |

## 6. Agents run3 compared with 30 random personalities in the same world (seed 1045)

Percentile = the percentage of random personalities of the same major that the agent beats. The agent's wealth is taken from its original run; if asset returns were recalibrated after that run (see RULES.md, tenth correction), the agent's figure uses the old returns and tends to be lower.

Note: the rules (`rules`) of run3 differ from this Monte Carlo's rules ({'partner_away_from_turn': 99, 'online_loan_policy_from_turn': 99} vs {'auto_search_rooted_from_turn': 14, 'flpp_must_occupy_from_turn': 99, 'happiness_soft_cap_from_turn': 99}), so the comparison is slightly uneven.

| Name | Major | Agent | Random median (same world) | Wealth percentile | Agent happiness | Happiness percentile |
|---|---|---|---|---|---|---|
| Gita | Visual Communication Design | **1.53 bn** | 1.54 bn | p50 | 88 | p77 |
| Andi | Computer Science | **1.35 bn** | 1.29 bn | p53 | 84 | p100 |
| Dimas | Civil Engineering | **1.08 bn** | 2.46 bn | p3 | 88 | p80 |
| Fajar | Business Management | **959 mn** | 1.45 bn | p7 | 90 | p90 |
| Eka | Law | **892 mn** | 1.71 bn | p13 | 89 | p80 |
| Citra | Accounting | **843 mn** | 1.44 bn | p7 | 90 | p83 |
| Bunga | Medicine | **806 mn** | 1.72 bn | p0 | 89 | p93 |
| Hadi | Education (Teacher) | **563 mn** | 934 mn | p3 | 85 | p80 |
