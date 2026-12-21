# LifeSim Indonesia

A life simulation of eight people with the same intelligence from the same family, but with different majors, from age 18 (2027) to age 40 (2049). The economy and job market use real Indonesian data (see `research/`). Decisions are made once a year by Claude subagents, while **wealth is computed daily** by a Python engine.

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
  - `whatif.py`: per-decision what-if for agents (cancel/postpone), with draws recorded per event type so luck does not shift.
- `tools/`: `replay.py` (replay a run with the recorded decisions), `turn.sh`, `make_memory.py`, `fix_partners.py`, `plot_illustrations.py` (the README charts).
- `video/`: isometric diorama frames for a timelapse (one room per person per year), modelled with [sculta](https://github.com/wrong-nebula/sculta) and rendered with three.js.
- `docs/img/`: the illustrations below.

## Illustrations

### One life in five episodes (run2, seed 1030)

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

### What 30,000 lives per major look like

From `runs/mc_monthly/` (see [MONTE_CARLO_EXPLAINED.md](MONTE_CARLO_EXPLAINED.md)): each agent's personality clone, with small decision variations, lived through many random worlds.

![Median net worth by age and major](docs/img/wealth_by_age.png)

![Net worth at 40 by major: median and 10th to 90th percentile](docs/img/age40_range.png)

Redraw with `python tools/plot_illustrations.py` (needs matplotlib).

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
