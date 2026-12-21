# Per-player Monte Carlo: 50 decision variants × 200 worlds

Each agent clone (see `runs/mc_player/report.md`) gets 50 variants. Its decisions are nudged a little: stock share ±10 points, gold ±5, living-cost cap ±10%, time split ±3–5 points, overtime ±5, number of applications ±1, age at marriage and first child ±2 years, number of children ±1 (30%), buy a house or not (flipped 10%), age at house purchase ±2, support to parents ±20%, emergency fund ±3 months, panic selling (20%), willing to work in another city (flipped 15%), and switching to another career track (20%). The eight people's variants run together (shared job market) in worlds 1000–1199.

This averages out both world luck (economy, layoffs, partners, illness) **and** small decision details. What remains is the value of each agent's lifestyle and strategy. Numbers are real net worth at age 40, in million 2027 rupiah.

## 1. Ranking without luck (all variants × all worlds)

| # | Player | Median | p10 | p90 | P(≥1 bn) | Strategy range* | Exact clone (median) | Default bot, same major |
|---|---|---|---|---|---|---|---|---|
| 1 | Andi (run2) | **3,210** | 2,034 | 5,203 | 100% | 3,087 – 3,764 | 3,163 | 3,196 |
| 2 | Eka (run2) | **2,764** | 1,481 | 4,619 | 98% | 2,622 – 3,245 | 2,775 | 2,320 |
| 3 | Citra (run3) | **2,761** | 1,562 | 4,223 | 98% | 2,386 – 3,185 | 2,989 | 2,763 |
| 4 | Andi (run3) | **2,391** | 1,450 | 3,807 | 99% | 2,286 – 2,789 | 2,326 | 3,196 |
| 5 | Eka (run1) | **2,335** | 1,132 | 4,216 | 93% | 2,157 – 2,783 | 2,303 | 2,320 |
| 6 | Fajar (run1) | **2,288** | 1,276 | 3,714 | 96% | 2,193 – 2,672 | 2,297 | 2,627 |
| 7 | Andi (run1) | **2,282** | 1,295 | 3,876 | 96% | 2,136 – 2,784 | 2,048 | 3,196 |
| 8 | Gita (run3) | **2,245** | 1,340 | 3,302 | 97% | 2,081 – 2,542 | 2,310 | 2,201 |
| 9 | Citra (run2) | **2,162** | 1,081 | 3,570 | 92% | 2,092 – 2,491 | 2,099 | 2,763 |
| 10 | Gita (run2) | **2,095** | 1,238 | 3,217 | 96% | 1,950 – 2,369 | 2,032 | 2,201 |
| 11 | Citra (run1) | **2,045** | 1,089 | 3,417 | 93% | 1,895 – 2,492 | 2,009 | 2,763 |
| 12 | Bunga (run2) | **1,916** | 969 | 3,785 | 89% | 1,837 – 2,778 | 1,811 | 3,035 |
| 13 | Fajar (run3) | **1,915** | 1,033 | 3,271 | 91% | 1,852 – 2,255 | 1,832 | 2,627 |
| 14 | Fajar (run2) | **1,889** | 988 | 3,315 | 90% | 1,838 – 2,290 | 1,865 | 2,627 |
| 15 | Gita (run1) | **1,741** | 946 | 2,847 | 88% | 1,626 – 2,105 | 1,775 | 2,201 |
| 16 | Bunga (run3) | **1,682** | 893 | 2,661 | 86% | 1,368 – 2,177 | 1,675 | 3,035 |
| 17 | Dimas (run1) | **1,632** | 752 | 2,939 | 82% | 1,591 – 1,973 | 1,531 | 2,444 |
| 18 | Bunga (run1) | **1,588** | 772 | 3,371 | 81% | 1,483 – 2,139 | 1,520 | 3,035 |
| 19 | Dimas (run2) | **1,536** | 819 | 2,624 | 82% | 1,451 – 1,829 | 1,460 | 2,444 |
| 20 | Eka (run3) | **1,494** | 868 | 2,386 | 83% | 1,353 – 1,885 | 1,390 | 2,320 |
| 21 | Dimas (run3) | **1,465** | 758 | 2,428 | 78% | 1,370 – 1,786 | 1,351 | 2,444 |
| 22 | Hadi (run1) | **1,146** | 460 | 2,161 | 59% | 1,119 – 1,394 | 1,184 | 958 |
| 23 | Hadi (run2) | **1,125** | 503 | 1,951 | 59% | 1,045 – 1,353 | 1,150 | 958 |
| 24 | Hadi (run3) | **975** | 338 | 1,859 | 48% | 887 – 1,208 | 950 | 958 |

\* Average wealth (over 200 worlds) of the p10 vs p90 variant: how far small decision nudges can move the result. A narrow range = a stable strategy.

## 2. Decision nudges that raise/lower each player's wealth the most

Regression of each variant's average wealth (over all worlds) on its decision knobs, run1, run2, run3 pooled (150 variants per person, with a run indicator). Number = change in wealth when the knob moves by the tried variation (1 standard deviation). Only the 3 largest effects are shown, and only clear ones (|t| ≥ 2).

| Player | Raises | Lowers | R² |
|---|---|---|---|
| Andi | Side-work time +221; Willing to work in another city +170; Stock share of investments +66 | Living-cost cap (× income) −156; Target number of children −70; Buy a house −67 | 0.97 |
| Bunga | Side-work time +201; Pursue specialist (doctor) +165; Willing to work in another city +164 | Living-cost cap (× income) −94; Target number of children −54; Stay on the agent's career track −37 | 0.78 |
| Citra | Stock share of investments +82; Willing to work in another city +57 | Living-cost cap (× income) −133; Target number of children −93; Rest/family time −62 | 0.76 |
| Dimas | Side-work time +51; Stock share of investments +50; Willing to work in another city +20 | Living-cost cap (× income) −150; Emergency fund (months) −39; Target number of children −39 | 0.78 |
| Eka | Stock share of investments +162; Willing to work in another city +139 | Living-cost cap (× income) −280; Stay on the agent's career track −91; Pay-rise threshold to switch jobs −45 | 0.91 |
| Fajar | Willing to work in another city +96; Side-work time +72; Stock share of investments +51 | Living-cost cap (× income) −156; Emergency fund (months) −62; Target number of children −51 | 0.86 |
| Gita | Side-work time +133; Stock share of investments +65; Willing to work in another city +42 | Living-cost cap (× income) −124; Emergency fund (months) −37; Rest/family time −34 | 0.88 |
| Hadi | Side-work time +87; Stock share of investments +39 | Target number of children −70; Living-cost cap (× income) −48; Emergency fund (months) −20 | 0.88 |

Sign: "+" means raising that knob (for example a larger stock share, or yes for a yes/no choice) raises wealth.

