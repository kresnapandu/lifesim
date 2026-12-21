"""What-if study: the value of each major agent decision, one at a time, in the same world.

For every person and every year, each major decision actually taken (applying for jobs, resigning, further study,
business, buying/selling property, personal loan (KTA), marrying, trying for a child, paying parents' bills) is
cancelled or delayed by a year. The run is then replayed from the start of that year to 2048 with the current engine,
the original seed and run rules, and all other recorded decisions unchanged. Decision value = real wealth at age 40
(replay as taken) minus wealth if the decision had not been taken.

The base replay uses the engine's draws as usual (the original story) while recording every draw per person, per year,
per kind of event (layoff, illness, partner, child, divorce, flood, career, ...). Scenarios reuse the recorded draws of
the same kind (sim.TAPE), so cancelling one decision does not shift other luck: the partner met, layoffs, illness and
so on stay the same unless their odds actually change because of that decision.
Limitation: decisions in later years do not react (the agent does not know its decision was cancelled), so cancelling
a marriage or a house means "never", except for the "delay" variant.

Usage:  python -m engine.whatif [runs/run1 runs/run2 ...] --out runs/whatif
"""
import argparse
import copy
import csv
import glob
import json
import os
import pickle
import re
from concurrent.futures import ProcessPoolExecutor

from . import params as P, sim
from .__main__ import load_decisions

NAMES = {pid: name for pid, name, _ in P.PEOPLE}
_CACHE = {}


def base_replay(run_dir):
    """Replay a run with the current engine; keep a state snapshot at the start of every year."""
    if run_dir in _CACHE:
        return _CACHE[run_dir]
    orig = sim.load_state(run_dir)
    st = sim.new_state(orig["seed"])
    if orig.get("rules"):
        st["rules"] = dict(orig["rules"])
    decs, snaps, errs = [], [], []
    acc = {pid: 0 for pid in st["people"]}
    tape = {}
    sim.TAPE = {"mode": "record", "data": tape}
    while st["turn"] < P.N_TURNS:
        d, _ = load_decisions(st, run_dir, False)
        decs.append(d)
        snaps.append(pickle.dumps(st))
        errs.append(dict(acc))
        sim.step(st, copy.deepcopy(d), None)
        for pid, p in st["people"].items():
            acc[pid] += len(p.get("decision_errors", []))
    sim.TAPE = None
    st["_err"] = acc
    _CACHE[run_dir] = (decs, snaps, st, errs, tape)
    return _CACHE[run_dir]


def outcome(st):
    out = {}
    for pid, p in st["people"].items():
        h = p["history"][-1]
        out[pid] = {"w": h["real_wealth_2027"] / 1e6, "b": h["attributes"]["happiness"], "err": st["_err"][pid]}
    return out


def _g(d, *keys, default=None):
    for k in keys:
        if not isinstance(d, dict) or k not in d:
            return default
        d = d[k]
    return d


def _set(d, keys, val):
    for k in keys[:-1]:
        d = d.setdefault(k, {})
    d[keys[-1]] = val


def variants(decs, pid):
    """[(turn, kind, label, fn(decs_copy))] for the major decisions this person actually took."""
    out = []
    n = len(decs)
    for t in range(n):
        d = decs[t].get(pid) or {}
        yr = P.START_YEAR + t

        def cancel(keys, val, t=t):
            def f(ds):
                _set(ds[t][pid], keys, val)
            return f

        def delay(keys, empty, t=t):
            def f(ds):
                v = copy.deepcopy(_g(ds[t][pid], *keys))
                _set(ds[t][pid], keys, copy.deepcopy(empty))
                if t + 1 < n and not _g(ds[t + 1].get(pid) or {}, *keys):
                    _set(ds[t + 1].setdefault(pid, {}), keys, v)
            return f

        if _g(d, "career", "apply"):
            out.append((t, "apply", f"{yr}: applied for jobs ({len(d['career']['apply'])} applications) | cancel",
                        cancel(("career", "apply"), [])))
        if _g(d, "career", "resign"):
            out.append((t, "resign", f"{yr}: resigned | cancel", cancel(("career", "resign"), False)))
        if _g(d, "career", "further_study"):
            s = d["career"]["further_study"]
            s = s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)
            out.append((t, "study", f"{yr}: further study ({s}) | cancel", cancel(("career", "further_study"), None)))
            out.append((t, "study", f"{yr}: further study ({s}) | delay", delay(("career", "further_study"), None)))
        if _g(d, "career", "start_business"):
            out.append((t, "business", f"{yr}: started a business | cancel", cancel(("career", "start_business"), None)))
        if _g(d, "career", "close_business"):
            out.append((t, "business", f"{yr}: closed the business | cancel", cancel(("career", "close_business"), False)))
        # moving city is not tested: the city follows the job, the city field only applies when not working (always 0)
        buy = _g(d, "finance", "buy")
        if buy:
            what = ", ".join(b.get("type") or b.get("kind", "?") for b in buy if isinstance(b, dict))
            out.append((t, "buy", f"{yr}: bought ({what}) | cancel", cancel(("finance", "buy"), [])))
            out.append((t, "buy", f"{yr}: bought ({what}) | delay", delay(("finance", "buy"), [])))
        sell = _g(d, "finance", "sell")
        if sell:
            out.append((t, "sell", f"{yr}: sold investments ({', '.join(sell)}) | cancel", cancel(("finance", "sell"), {})))
        if (_g(d, "finance", "borrow", "personal_loan") or 0) > 0:
            out.append((t, "personal_loan", f"{yr}: took a personal loan (KTA) | cancel",
                        cancel(("finance", "borrow", "personal_loan"), 0)))
        if _g(d, "finance", "sell_house"):
            out.append((t, "sell_house", f"{yr}: sold a house | cancel", cancel(("finance", "sell_house"), [])))
        if _g(d, "finance", "refinance_mortgage"):
            out.append((t, "refinance", f"{yr}: refinanced the mortgage | cancel",
                        cancel(("finance", "refinance_mortgage"), [])))
        if _g(d, "finance", "renovate"):
            out.append((t, "renovate", f"{yr}: renovated | cancel", cancel(("finance", "renovate"), None)))
        if _g(d, "life", "marry"):
            out.append((t, "marry", f"{yr}: married ({d['life']['marry']} reception) | cancel", cancel(("life", "marry"), None)))
            out.append((t, "marry", f"{yr}: married ({d['life']['marry']} reception) | delay", delay(("life", "marry"), None)))
        prev_child = _g(decs[t - 1].get(pid) or {}, "life", "try_for_child") if t else False
        if _g(d, "life", "try_for_child") and not prev_child:
            def never(ds, t=t):
                for u in range(t, n):
                    if ds[u].get(pid) and _g(ds[u][pid], "life", "try_for_child"):
                        ds[u][pid]["life"]["try_for_child"] = False
            out.append((t, "child", f"{yr}: started trying for a child | delay", cancel(("life", "try_for_child"), False)))
            out.append((t, "child", f"{yr}: started trying for a child | cancel (no more children)", never))
        if _g(d, "life", "pay_parent_bill"):
            out.append((t, "parents", f"{yr}: paid parents' medical bill | cancel", cancel(("life", "pay_parent_bill"), False)))
    return out


def run_variant(args):
    run_dir, pid, idx = args
    decs, snaps, _, errs, tape = base_replay(run_dir)
    t, kind, label, fn = variants(decs, pid)[idx]
    ds = copy.deepcopy(decs)
    fn(ds)
    st = pickle.loads(snaps[t])
    acc = dict(errs[t])
    sim.TAPE = {"mode": "play", "data": tape}
    try:
        while st["turn"] < P.N_TURNS:
            sim.step(st, copy.deepcopy(ds[st["turn"]]), None)
            for q, p in st["people"].items():
                acc[q] += len(p.get("decision_errors", []))
    finally:
        sim.TAPE = None
    st["_err"] = acc
    return run_dir, pid, t, kind, label, outcome(st)


def run_base(run_dir):
    st = base_replay(run_dir)[2]
    return run_dir, outcome(st)


def fmt(x, sign=False):
    s = f"{abs(x):,.0f}"
    return (("+" if x >= 0 else "−") + s) if sign else s


def report(out, runs, base, rows, official):
    L = ["# What if: the value of each major agent decision", "",
         "Every major decision an agent actually took (applying for jobs, resigning, further study, business, moving "
         "city, buying/selling property, personal loan (KTA), marrying, trying for a child, paying parents' bills) is "
         "cancelled or delayed by a year, then the run is replayed to age 40 in the same world (original seed and run "
         "rules, current engine). All other recorded decisions stay unchanged.", "",
         "**Decision value** = real wealth at age 40 if the decision is taken as originally (replay) − if that decision "
         "is cancelled (or delayed a year), in million 2027 rupiah. Positive = the original decision added wealth; "
         "negative = the original decision reduced wealth. The happiness column = the difference in the age-40 "
         "happiness score, computed the same way.", "",
         "**Limitation:** decisions in later years do not react. Cancelling a marriage or a house means \"never\", "
         "except for the \"delay\" variant; later decisions that refer to a house that was never bought are rejected "
         "by the engine (err column). Luck for each kind of event is reused from the original story, but draws within "
         "the same section (for example the outcome of job applications) can still shift if the number of draws "
         "changes.", ""]
    L += ["## 0. Replay with the current engine", "",
          "| Run | " + " | ".join(NAMES[p] for p, _, _ in P.PEOPLE) + " |", "|---|" + "---|" * len(P.PEOPLE)]
    for r in runs:
        name = os.path.basename(r)
        L.append(f"| {name} | " + " | ".join(
            f"{fmt(base[r][p]['w'])}" + ("" if abs(base[r][p]['w'] - official[r][p]) < 1 else f" ({fmt(official[r][p])})")
            for p, _, _ in P.PEOPLE) + " |")
    L += ["", "Numbers in brackets = the run's official result (different because of engine corrections made after "
          "that run). All decision values below are computed against the replay, not the official result.", ""]

    # value per row
    val = []
    for r, pid, t, kind, label, oc in rows:
        b = base[r]
        val.append({"run": os.path.basename(r), "pid": pid, "t": t, "kind": kind, "label": label,
                    "v": b[pid]["w"] - oc[pid]["w"], "hb": b[pid]["b"] - oc[pid]["b"],
                    "others": sum(b[q]["w"] - oc[q]["w"] for q in b if q != pid),
                    "err": oc[pid]["err"] - b[pid]["err"]})
    L += ["## 1. The most decisive decisions, all runs", "",
          "| # | Run | Person | Decision | Tested by | Value | Happiness | Effect on the other 7 |",
          "|---|---|---|---|---|---|---|---|"]
    top = sorted(val, key=lambda x: -abs(x["v"]))[:25]
    for i, x in enumerate(top, 1):
        dec, mode = x["label"].split(" | ")
        L.append(f"| {i} | {x['run']} | {NAMES[x['pid']]} | {dec} | {mode} | **{fmt(x['v'], True)}** | "
                 f"{x['hb']:+.0f} | {fmt(x['others'], True)} |")
    L += ["", "The effect on others comes from the shared job market (openings taken or left).", ""]

    # per decision kind
    L += ["## 2. Average value per kind of decision", "",
          "| Decision | Tested by | Count | Median value | Adds wealth | Median happiness |", "|---|---|---|---|---|---|"]
    kinds = {}
    for x in val:
        dec, mode = x["label"].split(": ", 1)[1].split(" | ")
        kinds.setdefault(f"{dec.split(' (')[0]} | {mode.split(' (')[0]}", []).append(x)
    for k, xs in sorted(kinds.items(), key=lambda kv: -len(kv[1])):
        vs = sorted(x["v"] for x in xs)
        hs = sorted(x["hb"] for x in xs)
        L.append(f"| {k} | {len(xs)} | {fmt(vs[len(vs) // 2], True)} | {100 * sum(v > 1 for v in vs) / len(vs):.0f}% | "
                 f"{hs[len(hs) // 2]:+.1f} |")
    L.append("")

    # per run per person
    for r in runs:
        name = os.path.basename(r)
        L += [f"## {name}: each person's three best and worst decisions", "",
              "| Person | Most beneficial | Most harmful |", "|---|---|---|"]
        for pid, _, _ in P.PEOPLE:
            xs = [x for x in val if x["run"] == name and x["pid"] == pid]
            good = sorted([x for x in xs if x["v"] > 1], key=lambda x: -x["v"])[:3]
            bad = sorted([x for x in xs if x["v"] < -1], key=lambda x: x["v"])[:3]
            f = lambda ys: "<br>".join(f"{y['label'].replace(' | ', ' — tested by ')} **{fmt(y['v'], True)}**" + (f" (err +{y['err']})" if y["err"] > 0 else "")
                                       for y in ys) or "-"
            L.append(f"| {NAMES[pid]} | {f(good)} | {f(bad)} |")
        L.append("")
    path = os.path.join(out, "report.md")
    open(path, "w", encoding="utf-8").write("\n".join(L) + "\n")
    return path


def main():
    ap = argparse.ArgumentParser(description="What-if study: value of each major agent decision.")
    ap.add_argument("runs", nargs="*")
    ap.add_argument("--out", default="runs/whatif")
    ap.add_argument("--jobs", type=int, default=None)
    a = ap.parse_args()
    runs = a.runs or sorted((d for d in glob.glob("runs/run*") if re.fullmatch(r"run\d+", os.path.basename(d))),
                            key=lambda d: int(os.path.basename(d)[3:]))
    runs = [r for r in runs if sim.load_state(r)["turn"] >= P.N_TURNS]
    os.makedirs(a.out, exist_ok=True)
    official = {r: {pid: p["history"][-1]["real_wealth_2027"] / 1e6 for pid, p in sim.load_state(r)["people"].items()}
                for r in runs}
    tasks = []
    for r in runs:
        decs = base_replay(r)[0]
        for pid in decs[0] or sim.load_state(r)["people"]:
            tasks += [(r, pid, i) for i in range(len(variants(decs, pid)))]
    _CACHE.clear()
    print(f"{len(runs)} runs, {len(tasks)} scenarios", flush=True)
    rows = []
    with ProcessPoolExecutor(max_workers=a.jobs) as ex:
        base = dict(ex.map(run_base, runs))
        for i, row in enumerate(ex.map(run_variant, tasks, chunksize=4), 1):
            rows.append(row)
            if i % 100 == 0:
                print(f"  {i}/{len(tasks)}", flush=True)
    with open(os.path.join(a.out, "results.csv"), "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["run", "pid", "year", "kind", "label", "base_wealth_mn", "wealth_without_mn", "value_mn",
                     "base_happiness", "happiness_without"])
        for r, pid, t, kind, label, oc in rows:
            b = base[r][pid]
            wr.writerow([os.path.basename(r), pid, P.START_YEAR + t, kind, label, round(b["w"], 1),
                         round(oc[pid]["w"], 1), round(b["w"] - oc[pid]["w"], 1), round(b["b"], 1), round(oc[pid]["b"], 1)])
    print("Report:", report(a.out, runs, base, rows, official))


if __name__ == "__main__":
    main()
