# LifeSim Indonesia

Eight people start equally smart, from the same kind of family, and enter the same university in Yogyakarta in 2027. Only their majors differ. Each one is played by a Claude agent, year by year, until age 40. Who ends up richest, and how much of that is just luck?

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/anim/race.png">
  <img src="docs/anim/race.webp" alt="Animated chart: median net worth of eight majors from age 18 to 40. All are level during university, then Computer Science leads and ends at Rp2.61 billion, Education ends at Rp1.08 billion. The lines then turn into bars showing the middle 80 percent of lives per major." width="100%">
</picture>

Every line, dot and number in these animations is real output from the simulator. Money is always real net worth in 2027 rupiah. The economy, salaries and costs use Indonesian data where it exists (see [`research/`](research/)); the rest are labeled assumptions in [`RULES.md`](RULES.md).

## How it works

### 1. One year in one life

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/anim/one_year.png">
  <img src="docs/anim/one_year.webp" alt="Animation: Andi reads the 2036 report, the agent decides savings, job applications and family support, the engine simulates 365 days, and the cycle repeats for 22 years." width="100%">
</picture>

An agent sees only what a person would know: their own report, the news, and the job openings. It answers with one JSON file and a short journal. A plain Python engine then runs the year day by day: salary, tax, rent, markets, illness, layoffs, love. The eight people compete in the same job market.

### 2. The world rolls its own dice

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/anim/worlds.png">
  <img src="docs/anim/worlds.webp" alt="Animation: three simulated worlds over 22 years, each year colored normal, stress, recession or crisis, with the stock index of each world above. The same clone of Andi ends with 3.64, 3.71 and 1.77 billion rupiah." width="100%">
</picture>

A **world** is one random seed. It fixes the economy for all 22 years: calm or crisis, stock and house prices, inflation, layoffs, job openings. Personal luck is rolled on top. The same seed always gives the same world, so any result can be repeated exactly.

### 3. One story proves nothing

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/anim/one_life.png">
  <img src="docs/anim/one_life.webp" alt="Animation: one simulated life is replayed in 200 random worlds. The lines fan out from 1.11 to 6.49 billion rupiah, with the middle life at 3.12 billion." width="100%">
</picture>

A rich ending can be skill or luck. So each agent's habits are copied into a **clone** (how it saves, invests, applies for jobs, marries, buys a house), and the clone lives in 200 different worlds. The middle life says what those habits are worth without the luck.

### 4. Shake the decisions too

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/anim/many_lives.png">
  <img src="docs/anim/many_lives.webp" alt="Animation: 3 play styles become 150 decision variants, each run in 200 worlds. The resulting 30,000 lives are colored by wealth and then fall into a histogram with a median of 2.61 billion rupiah." width="100%">
</picture>

One set of habits could still be a lucky pick. Each major therefore gets 3 play styles × 50 nudged variants × 200 worlds = **30,000 lives**. The same worlds are used for every major, so the comparison is fair.

### 5. What was one decision worth?

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/anim/what_if.png">
  <img src="docs/anim/what_if.webp" alt="Animation: Eka's recorded life ends at 6.59 billion rupiah. Replayed without the 2031 advocate course it ends at 242 million, without the 2034 job hunt at 1.49 billion, without the 2039 wedding at 7.15 billion." width="100%">
</picture>

The engine records every dice roll of a finished run. It can then cancel one decision and replay the rest with the same luck. This was done for 608 big decisions. Later decisions do not react to the change, so read it as "everything else as it happened". All results are in [`runs/whatif/report.md`](runs/whatif/report.md).

## Results

Net worth at 40 per major, 30,000 lives each, in billion 2027 rupiah:

| # | Major | Median life | Unlucky (p10) | Lucky (p90) | Reaches Rp1 bn |
|---|---|---|---|---|---|
| 1 | Computer Science | **2.61** | 1.49 | 4.39 | 98% |
| 2 | Accounting | **2.32** | 1.20 | 3.82 | 94% |
| 3 | Law | **2.08** | 1.05 | 4.01 | 91% |
| 4 | Business Management | **2.02** | 1.07 | 3.44 | 92% |
| 5 | Visual Communication Design | **2.02** | 1.14 | 3.16 | 94% |
| 6 | Medicine | **1.72** | 0.87 | 3.24 | 85% |
| 7 | Civil Engineering | **1.54** | 0.78 | 2.66 | 81% |
| 8 | Education (Teacher) | **1.08** | 0.43 | 2.00 | 55% |

This ranks "a major plus a sensible way of living it", not the most a major could ever earn. The full method, every randomized setting and the limits are in [MONTE_CARLO_EXPLAINED.md](MONTE_CARLO_EXPLAINED.md).

## One run in five episodes (run2, seed 1030)

Each frame shows the eight people in the same year, one isometric room each. Everything in a room comes from that year's report: the home (budget boarding room, rented house, parents' house, own house with a fence), the city behind it (Jakarta, a mid-sized city or a rural district), the job (uniform, white coat, or crumpled job applications when unemployed), the major (desk props), the partner and children, a motorbike, a grey cloud when stress is high, and a stack of gold coins for net worth (1 coin = Rp10 mn in 2027 rupiah).

| Ep 1 · University (2027, age 18) | Ep 2 · Graduating & job hunting (2033, age 24) | Ep 3 · Careers & marriage (2036, age 27) |
|---|---|---|
| ![2027](docs/img/run2_2027.png) | ![2033](docs/img/run2_2033.png) | ![2036](docs/img/run2_2036.png) |

| Ep 4 · Houses & kids (2042, age 33) | Ep 5 · Settled: who wins? (2048, age 39) |
|---|---|
| ![2042](docs/img/run2_2042.png) | ![2048](docs/img/run2_2048.png) |

Render any year of any run (needs `sculta` from npm, Python, Microsoft Edge, and internet for three.js):

```powershell
.\video\render.ps1 -Run run2 -Years 2027,2033,2036,2042,2048   # -> video/out/<run>_<year>/frame_<year>.png
```

## What is in this repo

- `RULES.md`: the full rulebook. Every number is labeled [DATA] or [ASSUMPTION].
- `AGENT_BRIEF.md`: the brief sent to each subagent.
- `engine/`: the simulator (Python 3, no dependencies).
  - `params.py`, `careers.py`: all the numbers.
  - `economy.py`: regimes and daily price paths.
  - `finance.py`: taxes, debt, and liquidity.
  - `market.py`: the shared job market.
  - `sim.py`: the yearly turn and the daily loop.
  - `report.py`: the report for agents.
  - `bot.py`: a heuristic agent for testing.
  - `summary.py`: summary and charts.
  - `persona.py`: bot personality knobs (stock share, cost of living, marriage, etc.).
  - `mc2.py`, `mc2_report.py`: Monte Carlo of world × random personality.
  - `mc_player.py`, `mc_player_report.py`: personality clones of each agent, tested across many worlds.
  - `mc_jitter.py`: agent clones with slightly shifted decisions (variants) × many worlds.
  - `mc_monthly.py`: replays mc_jitter exactly, recording end-of-month wealth along the way, then averages it per major (CSV).
  - `mc_million.py`: the same Monte Carlo at one million lives per major (faster path, identical results).
  - `whatif.py`: per-decision what-if for agents (cancel/postpone), with draws recorded per event type so luck does not shift.
- `tools/`: `replay.py` (replay a run with the recorded decisions), `turn.sh`, `make_memory.py`, `fix_partners.py`, `plot_illustrations.py` (the README charts).
- `video/`: isometric diorama frames for a timelapse (one room per person per year), modelled with [sculta](https://github.com/wrong-nebula/sculta) and rendered with three.js.
- `docs/anim/`: the animations on this page. `tools/anim/` draws them.
- `docs/img/`: the diorama frames below and two static charts.

## Commands

```powershell
python -m engine new runs/run1 --seed 42      # new world + the 2027 report in runs/run1/reports/2027/
python -m engine step runs/run1               # 1 year: read runs/run1/decisions/<year>/*.json, run the daily simulation
python -m engine step runs/run1 --bot-missing # same, but people without a decision are filled in by the bot
python -m engine summary runs/run1            # summary.md + daily_wealth.html
python -m engine bot runs/bot1 --seed 42      # a full 22 years with the bot (engine check, no LLM)
python -m engine montecarlo --seeds 60        # distribution of age-40 wealth per major, bot policy
python -m engine compare runs/run1 --seeds 60  # bot benchmark (same seed + 60 seeds) in daily_wealth.html
python -m engine mc2 --worlds 60 --personas 30  # two-layer Monte Carlo: world × random personality → runs/mc2/report.md
python -m engine mc2 --report-only --compare-run runs/run1,runs/run2  # rewrite the report; section 4+ = the agents of each run
python -m engine.mc_player --worlds 200         # clone the run1/run2 agents across 200 worlds → runs/mc_player/report.md
python -m engine.mc_jitter --variants 50 --worlds 200  # 50 decision variants per clone × 200 worlds (~2.5 hours, resumable)
python -m engine.mc_monthly                           # wealth per month per major, average of 30,000 lives (~3 hours) → runs/mc_monthly/
python -m engine.whatif                          # what-if: the value of each of the agent's big decisions → runs/whatif/report.md
python tools/replay.py runs/run1 runs/replay_run1  # replay run1 with the current rules/parameters, same decisions
python tools/compare_runs.py                    # comparison report of all agent runs → runs/run_comparison.md
bash tools/turn.sh runs/run1                    # run one year once all 8 decisions are in
```

## Run protocol with subagents (one subagent = one person)

1. `python -m engine new runs/<run>`
2. **Year 2027:** the coordinator creates 8 subagents. Each is given the brief from `AGENT_BRIEF.md` (with its name, id, and major) and asked to read `reports/2027/<id>.md`, then write `decisions/2027/<id>.json`.
3. Once all 8 decision files are in, run `python -m engine step runs/<run>`.
4. **Following years:** the coordinator continues the same subagents via SendMessage ("the <year> report is ready at …"). The subagent carries its own conversation memory.
5. Repeat for 22 years. Every ~8 years, if a subagent's context gets too long, a new subagent is created and given the brief + its personal journal (`state.json → people.<id>.journal`) as "memory".
6. `summary.md` and `daily_wealth.html` are generated automatically after the last year.

Estimated cost: 8 × 22 = 176 subagent turns per run. One run produces one *story*. To separate the effects of major and decisions from luck, use `mc2`, `engine.mc_player`, and `engine.mc_jitter`. The `runs/mc_*/` folders are git-ignored except `report.md`, `config.json`, and settings files (added with `git add -f`).

### Redraw the animations

```powershell
python tools/anim/extract.py    # collect the numbers from the runs → tools/anim/data.js
python tools/anim/render.py     # draw → docs/anim/*.webp and a still *.png for each (needs playwright, Pillow, Microsoft Edge)
```

Open `tools/anim/scenes.html` in a browser to preview them live. `python tools/plot_illustrations.py` redraws the two static charts.
