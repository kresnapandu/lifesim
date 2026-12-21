# Agent run comparison: run1, run2, run3

Each run = 8 Claude subagents with the same brief, in a different world (seed). Wealth = real net worth at age 40 (2049) in 2027 rupiah, from the original run (parameters as of when that run was executed).

## 1. The worlds

| Run | Seed | Years per regime (22) | IHSG/yr | Gold/yr | House/yr | Inflation/yr | Worst IHSG year |
|---|---|---|---|---|---|---|---|
| run1 | 2027 | normal 14, stress 5, recession 2, crisis 1 | -6.2% | +8.2% | +1.4% | 5.2% | 2029 (-57%) |
| run2 | 1030 | normal 15, stress 4, recession 3 | +1.7% | +9.0% | +0.7% | 3.0% | 2027 (-36%) |
| run3 | 1045 | normal 11, stress 9, recession 2 | +3.6% | +4.6% | +1.9% | 4.1% | 2028 (-36%) |

## 2. Age-40 wealth per person

| Name | Major | run1 | run2 | run3 | Average | Rank |
|---|---|---|---|---|---|---|
| Eka | Law | 5.39 bn | 3.08 bn | 892 mn | **3.12 bn** | #1, #1, #5 |
| Andi | Computer Science | 1.51 bn | 3.08 bn | 1.35 bn | **1.98 bn** | #3, #2, #2 |
| Citra | Accounting | 1.80 bn | 1.70 bn | 843 mn | **1.45 bn** | #2, #3, #6 |
| Gita | Visual Communication Design (VCD) | 1.22 bn | 1.04 bn | 1.53 bn | **1.27 bn** | #4, #4, #1 |
| Bunga | Medicine | 1.17 bn | 888 mn | 806 mn | **955 mn** | #5, #7, #7 |
| Dimas | Civil Engineering | 753 mn | 984 mn | 1.08 bn | **940 mn** | #7, #5, #3 |
| Fajar | Business Management | 777 mn | 840 mn | 959 mn | **859 mn** | #6, #8, #4 |
| Hadi | Education (Teacher) | 728 mn | 942 mn | 563 mn | **744 mn** | #8, #6, #8 |

## 3. Actual outcome vs strategy value without luck

Strategy value = median wealth of the agent's clone in that run, 50 decision variants × 200 worlds (`runs/mc_jitter`, latest parameters). A positive difference = the agent was luckier (or sharper) in their world than the average value of their style. The actual outcome uses the parameters from when the run was executed, so the difference is rough.

| Nama | run1 actual / strategy | run2 actual / strategy | run3 actual / strategy |
|---|---|---|---|
| Andi | 1.51 bn / 2.28 bn (-34%) | 3.08 bn / 3.21 bn (-4%) | 1.35 bn / 2.39 bn (-44%) |
| Bunga | 1.17 bn / 1.59 bn (-26%) | 888 mn / 1.92 bn (-54%) | 806 mn / 1.68 bn (-52%) |
| Citra | 1.80 bn / 2.04 bn (-12%) | 1.70 bn / 2.16 bn (-21%) | 843 mn / 2.76 bn (-69%) |
| Dimas | 753 mn / 1.63 bn (-54%) | 984 mn / 1.54 bn (-36%) | 1.08 bn / 1.46 bn (-26%) |
| Eka | 5.39 bn / 2.34 bn (+131%) | 3.08 bn / 2.76 bn (+12%) | 892 mn / 1.49 bn (-40%) |
| Fajar | 777 mn / 2.29 bn (-66%) | 840 mn / 1.89 bn (-56%) | 959 mn / 1.92 bn (-50%) |
| Gita | 1.22 bn / 1.74 bn (-30%) | 1.04 bn / 2.09 bn (-50%) | 1.53 bn / 2.25 bn (-32%) |
| Hadi | 728 mn / 1.15 bn (-37%) | 942 mn / 1.12 bn (-16%) | 563 mn / 975 mn (-42%) |

## 4. Life paths

**Andi** (Computer Science)

- run1: Senior Engineer — Startup/unicorn software engineer (Jakarta); married, 2 children; owns a house; jakarta; unemployed 1 yr; happiness 97; **1.51 bn**
- run2: Lead / Engineering Manager — Corporate/bank software engineer (Jakarta); unmarried; owns a house; jakarta; unemployed 0 yr; happiness 84; **3.08 bn**
- run3: First Expert (IIIa) — Civil servant (PNS) computer analyst (Jakarta); unmarried, 2 children; owns a house; jakarta; unemployed 2 yr; happiness 84; **1.35 bn**

**Bunga** (Medicine)

- run1: Junior Expert Doctor — Civil servant (PNS/PPPK) general practitioner at a community health center (puskesmas) (Mid-size city); married, 2 children; owns a house; kota_menengah; unemployed 0 yr; happiness 96; **1.17 bn**
- run2: Junior Expert Doctor — Civil servant (PNS/PPPK) general practitioner at a community health center (puskesmas) (Mid-size city); married, 2 children; owns a house; kota_menengah; unemployed 0 yr; happiness 90; **888 mn**
- run3: Junior Expert Doctor — Civil servant (PNS/PPPK) general practitioner at a community health center (puskesmas) (Mid-size city); married, 2 children; owns a house; kota_menengah; unemployed 0 yr; happiness 89; **806 mn**

**Citra** (Accounting)

- run1: Manager — Big 4 accounting firm auditor (Jakarta); married, 2 children; owns a house; jakarta; unemployed 0 yr; happiness 94; **1.80 bn**
- run2: Intermediate Expert — Civil servant (PNS) at DJP/BPK (Jakarta); married, 2 children; owns a house; jakarta; unemployed 0 yr; happiness 87; **1.70 bn**
- run3: Intermediate Expert — Civil servant (PNS) at DJP/BPK (Jakarta); married, 1 child; owns a house; jakarta; unemployed 1 yr; happiness 90; **843 mn**

**Dimas** (Civil Engineering)

- run1: Sales/Marketing Manager — Corporate sales/marketing (Mid-size city); married, 2 children; owns a house; kota_menengah; unemployed 2 yr; happiness 79; **753 mn**
- run2: Intermediate Expert — Civil servant (PNS) at the Ministry of Public Works (Mid-size city); married, 2 children; owns a house; kota_menengah; unemployed 0 yr; happiness 89; **984 mn**
- run3: Intermediate Expert — Civil servant (PNS) at the Ministry of Public Works (Regency/rural area); married, 2 children; owns a house; daerah; unemployed 0 yr; happiness 88; **1.08 bn**

**Eka** (Law)

- run1: Partner — Top-tier law firm (Jakarta); married, 2 children; owns a house; jakarta; unemployed 0 yr; happiness 100; **5.39 bn**
- run2: Legal Manager — Corporate in-house legal (Jakarta); married, 2 children; owns a house; jakarta; unemployed 0 yr; happiness 90; **3.08 bn**
- run3: Intermediate Prosecutor — Prosecutor (civil servant) (Jakarta); married, 2 children; owns a house; jakarta; unemployed 1 yr; happiness 89; **892 mn**

**Fajar** (Business Management)

- run1: Brand / Key Account Manager — Corporate sales/marketing (Regency/rural area); unmarried, 1 child; owns a house; daerah; unemployed 4 yr; happiness 87; **777 mn**
- run2: Intermediate Expert — Civil servant (PNS) administration/analyst (general) (Mid-size city); married, 2 children; owns a house; kota_menengah; unemployed 0 yr; happiness 87; **840 mn**
- run3: Intermediate Expert — Civil servant (PNS) administration/analyst (general) (Mid-size city); married, 2 children; owns a house; kota_menengah; unemployed 1 yr; happiness 90; **959 mn**

**Gita** (Visual Communication Design (VCD))

- run1: Senior Product Designer — Digital product UI/UX designer (Jakarta); married, 2 children; owns a house; jakarta; unemployed 0 yr; happiness 93; **1.22 bn**
- run2: Senior / Art Director — Agency/in-house designer (Mid-size city); unmarried, 2 children; owns a house; kota_menengah; unemployed 0 yr; happiness 81; **1.04 bn**
- run3: Senior Product Designer — Digital product UI/UX designer (Jakarta); married, 2 children; owns a house; jakarta; unemployed 0 yr; happiness 88; **1.53 bn**

**Hadi** (Education (Teacher))

- run1: Intermediate Expert Teacher — Civil servant (PNS) teacher (Mid-size city); married, 2 children; owns a house; kota_menengah; unemployed 0 yr; happiness 98; **728 mn**
- run2: Intermediate Expert Teacher — Civil servant (PNS) teacher (Mid-size city); married, 2 children; owns a house; kota_menengah; unemployed 0 yr; happiness 87; **942 mn**
- run3: Intermediate Expert Teacher — Civil servant (PNS) teacher (Jakarta); married, 2 children; owns a house; jakarta; unemployed 0 yr; happiness 85; **563 mn**
