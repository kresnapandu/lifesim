"""Two-layer Monte Carlo report: split of the influence of major / world / decisions, effect of each knob,
and where the LLM agents stand among the random personalities."""
import csv
import json
import os
import statistics

import numpy as np

from . import params as P
from .persona import KNOBS, KNOB_LABEL


def _load(out_dir):
    with open(os.path.join(out_dir, "results.csv"), encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        for k in ("world", "persona", "unemployed_years", "married", "children", "owns_house"):
            r[k] = int(float(r[k]))
        for k in ["real_wealth_mn", "happiness", "health"] + list(KNOBS):
            r[k] = float(r[k])
    with open(os.path.join(out_dir, "config.json"), encoding="utf-8") as fh:
        cfg = json.load(fh)
    return rows, cfg


def _q(xs, f):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(f * len(xs)))]


def _pct(xs, v):
    return 100 * sum(1 for x in xs if x < v) / len(xs)


def _anova(Y):
    """Balanced Y[w, k]. Returns (SS_world, SS_decision, SS_interaction, SS_total)."""
    W, K = Y.shape
    gm = Y.mean()
    ssw = K * ((Y.mean(axis=1) - gm) ** 2).sum()
    ssk = W * ((Y.mean(axis=0) - gm) ** 2).sum()
    sst = ((Y - gm) ** 2).sum()
    return ssw, ssk, sst - ssw - ssk, sst


def fmt(v):
    """Million rupiah -> '1.23 bn' / '850 mn'."""
    return f"{v / 1000:,.2f} bn" if abs(v) >= 1000 else f"{v:,.0f} mn"


def write(out_dir, compare_run=None):
    rows, cfg = _load(out_dir)
    worlds, K = cfg["worlds"], cfg["personas"]
    W = len(worlds)
    widx = {w: i for i, w in enumerate(worlds)}
    rand = [r for r in rows if r["persona"] >= 0]
    default = [r for r in rows if r["persona"] < 0]
    majors = [m for _, _, m in P.PEOPLE]
    L = ["# Two-layer Monte Carlo: world × decisions", "",
         f"{W} worlds (economic seeds; the first world = seed {worlds[0]}, the same as run1) × {K} random personalities "
         f"per person = {W * K * 8:,} life paths, plus the default bot in every world as a comparison. "
         "Personality k is used in every world (crossed design), so the effects of the world and of the decisions can "
         "be separated.",
         "", "All wealth = real net worth at age 40, in 2027 rupiah.", ""]

    # ---- 1. spread per major
    L += ["## 1. Wealth spread per major", "",
          "| Major | p10 | Median | p90 | Default bot median | Happiness (median) | Unemployed ≥1 yr |",
          "|---|---|---|---|---|---|---|"]
    order = sorted(majors, key=lambda m: -statistics.median(r["real_wealth_mn"] for r in rand if r["major"] == m))
    for m in order:
        xs = [r["real_wealth_mn"] for r in rand if r["major"] == m]
        ds = [r["real_wealth_mn"] for r in default if r["major"] == m]
        hb = [r["happiness"] for r in rand if r["major"] == m]
        ng = sum(1 for r in rand if r["major"] == m and r["unemployed_years"] >= 1) / len(xs)
        L.append(f"| {P.MAJOR_LABEL[m]} | {fmt(_q(xs, .1))} | **{fmt(statistics.median(xs))}** | {fmt(_q(xs, .9))} | "
                 f"{fmt(statistics.median(ds))} | {statistics.median(hb):.0f} | {ng * 100:.0f}% |")
    L.append("")

    # ---- 2. split of influence
    L += ["## 2. Where do differences in wealth come from?", "",
          "Total variation in wealth (all majors) is split into:",
          "- **Major**: differences in the average between majors.",
          "- **World**: economic fate (crises, IHSG (Jakarta Composite Index), inflation), the same for every "
          "personality in that world.",
          "- **Decisions**: the personality, averaged over all worlds.",
          "- **Interaction + personal luck**: decisions that are good in one world but bad in another, plus the personal "
          "dice (getting hired, layoffs, illness, finding a partner) that also shift because decisions differ.", ""]
    Ys = {}
    for m in majors:
        Y = np.zeros((W, K))
        for r in rand:
            if r["major"] == m:
                Y[widx[r["world"]], r["persona"]] = r["real_wealth_mn"]
        Ys[m] = Y
    allY = np.stack([Ys[m] for m in majors])
    gm = allY.mean()
    ss_major = W * K * sum((Ys[m].mean() - gm) ** 2 for m in majors)
    parts = [_anova(Ys[m]) for m in majors]
    ssw, ssk, ssi = (sum(p[i] for p in parts) for i in range(3))
    sst = ss_major + ssw + ssk + ssi
    L += ["| Source | Share of variation |", "|---|---|",
          f"| Major | **{ss_major / sst * 100:.0f}%** |", f"| World | **{ssw / sst * 100:.0f}%** |",
          f"| Decisions | **{ssk / sst * 100:.0f}%** |", f"| Interaction + personal luck | {ssi / sst * 100:.0f}% |", "",
          "Per major (without the major component):", "",
          "| Major | World | Decisions | Interaction + luck | Decision range* |", "|---|---|---|---|---|"]
    for m, (a, b, c, t) in zip(majors, parts):
        col = Ys[m].mean(axis=0)
        L.append(f"| {P.MAJOR_LABEL[m]} | {a / t * 100:.0f}% | {b / t * 100:.0f}% | {c / t * 100:.0f}% | "
                 f"{fmt(_q(list(col), .1))} – {fmt(_q(list(col), .9))} |")
    L += ["", "\\* Average wealth (over all worlds) of the p10 vs p90 personality: how far decisions alone can "
          "shift the result.", ""]

    # ---- 3. effect of knobs
    def effects(target):
        cell = {}
        for r in rand:
            cell.setdefault((r["major"], r["world"]), []).append(r[target])
        mean = {k: sum(v) / len(v) for k, v in cell.items()}
        y = np.array([r[target] - mean[(r["major"], r["world"])] for r in rand])
        names = list(KNOBS)
        X = np.array([[r[n] for n in names] for r in rand])
        mu, sd = X.mean(axis=0), X.std(axis=0)
        sd[sd == 0] = 1
        Xs = np.column_stack([np.ones(len(y)), (X - mu) / sd])
        beta, *_ = np.linalg.lstsq(Xs, y, rcond=None)
        r2 = 1 - ((y - Xs @ beta) ** 2).sum() / ((y - y.mean()) ** 2).sum()
        return dict(zip(names, beta[1:])), r2

    ew, r2w = effects("real_wealth_mn")
    eh, r2h = effects("happiness")
    L += ["## 3. Which decisions matter most?", "",
          "Regression of wealth and happiness on the personality knobs, after removing the effect of major and world. "
          "Figure = average change if the knob is moved by 1 standard deviation (± a third of its range).", "",
          "| Knob | Wealth | Happiness |", "|---|---|---|"]
    for n in sorted(ew, key=lambda n: -abs(ew[n])):
        L.append(f"| {KNOB_LABEL[n]} | {'+' if ew[n] >= 0 else '−'}{fmt(abs(ew[n]))} | {eh[n]:+.1f} |")
    L += ["", f"These knobs explain {r2w * 100:.0f}% of the variation in wealth and {r2h * 100:.0f}% of the variation "
          f"in happiness within the same major × world pair. The rest is personal luck and interaction.", ""]

    # ---- 4. LLM agents compared with random personalities in the same world
    if isinstance(compare_run, str):
        compare_run = [c for c in compare_run.split(",") if c]
    sec = 4
    for run_dir in compare_run or []:
        sp = os.path.join(run_dir, "state.json")
        if not os.path.exists(sp):
            continue
        with open(sp, encoding="utf-8") as fh:
            st = json.load(fh)
        name = os.path.basename(os.path.normpath(run_dir))
        seed = st["seed"]
        if st["turn"] < P.N_TURNS:
            L += [f"## {sec}. Agents {name}: not finished yet (turn {st['turn']}/{P.N_TURNS}), skipped.", ""]
            sec += 1
            continue
        if seed not in widx:
            L += [f"## {sec}. Agents {name}: seed {seed} is not one of the worlds in this Monte Carlo, skipped.", "",
                  f"Rerun `mc2` with a larger `--worlds` or with seed {seed} in the world list.", ""]
            sec += 1
            continue
        same_rules = (st.get("rules") or {}) == (cfg.get("rules") or {})
        L += [f"## {sec}. Agents {name} compared with {K} random personalities in the same world (seed {seed})", "",
              "Percentile = the percentage of random personalities of the same major that the agent beats. The agent's "
              "wealth is taken from its original run; if asset returns were recalibrated after that run (see RULES.md, "
              "tenth correction), the agent's figure uses the old returns and tends to be lower."]
        if not same_rules:
            L += ["", f"Note: the rules (`rules`) of {name} differ from this Monte Carlo's rules "
                  f"({st.get('rules')} vs {cfg.get('rules')}), so the comparison is slightly uneven."]
        L += ["", "| Name | Major | Agent | Random median (same world) | Wealth percentile | Agent happiness | "
              "Happiness percentile |", "|---|---|---|---|---|---|---|"]
        res = []
        for pid, p in st["people"].items():
            h = p["history"][-1]
            a, hb = h["real_wealth_2027"] / 1e6, h["attributes"]["happiness"]
            same = [r for r in rand if r["pid"] == pid and r["world"] == seed]
            xs = [r["real_wealth_mn"] for r in same]
            res.append((a, f"| {p['name']} | {P.MAJOR_LABEL[p['major']]} | **{fmt(a)}** | "
                           f"{fmt(statistics.median(xs))} | p{_pct(xs, a):.0f} | {hb:.0f} | "
                           f"p{_pct([r['happiness'] for r in same], hb):.0f} |"))
        L += [r for _, r in sorted(res, key=lambda t: -t[0])] + [""]
        sec += 1
    with open(os.path.join(out_dir, "report.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L))
    return os.path.join(out_dir, "report.md")
