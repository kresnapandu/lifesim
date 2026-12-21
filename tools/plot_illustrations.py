"""Static charts for the README, drawn from the Monte Carlo CSVs in runs/mc_monthly/.

  python tools/plot_illustrations.py      -> docs/img/wealth_by_age.png, docs/img/age40_range.png

Needs matplotlib (only this script; the engine itself has no dependencies).
"""
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
MC = ROOT / "runs" / "mc_monthly"
OUT = ROOT / "docs" / "img"
COLORS = {
    "Computer Science": "#2a6fdb", "Accounting": "#e07b39", "Law": "#7a3e9d",
    "Business Management": "#d1495b", "Visual Communication Design": "#e8b10b",
    "Medicine": "#2a9d8f", "Civil Engineering": "#6a994e", "Education (Teacher)": "#8d6e63",
}
INK, MUTED, GRID = "#1d2433", "#6b6257", "#e6dfd3"


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#bdb3a4")
    ax.tick_params(colors=MUTED, labelsize=10)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def wealth_by_age():
    series = defaultdict(list)
    with open(MC / "monthly_wealth_by_major.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            y, m = map(int, r["month"].split("-"))
            t = 18 + (y - 2027) + (m - 8) / 12        # age in years, starting August 2027
            series[r["major"]].append((t, float(r["median_mn"]) / 1000))
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    fig.patch.set_facecolor("#fbf8f3")
    ax.set_facecolor("#fbf8f3")
    style(ax)
    ends = sorted(series, key=lambda k: series[k][-1][1])
    last_y = -1
    for major in ends:
        pts = series[major]
        ax.plot([p[0] for p in pts], [p[1] for p in pts], color=COLORS.get(major, "#888"), linewidth=2.2)
        y = max(pts[-1][1], last_y + 0.13)            # nudge end labels apart
        last_y = y
        ax.text(pts[-1][0] + 0.25, y, f"{major}  Rp{pts[-1][1]:.2f} bn", va="center", fontsize=9.5,
                color=COLORS.get(major, "#888"), fontweight="bold")
    ax.set_xlim(18, 44.8)
    ax.set_xticks(range(18, 41, 2))
    ax.set_xlabel("Age", color=MUTED)
    ax.set_ylabel("Median net worth (Rp bn, 2027 rupiah)", color=MUTED)
    ax.set_title("Median net worth by age and major\n30,000 simulated lives per major (agent clones × decision variants × worlds)",
                 loc="left", color=INK, fontsize=13, fontweight="bold")
    fig.tight_layout()
    fig.savefig(OUT / "wealth_by_age.png", facecolor=fig.get_facecolor())
    plt.close(fig)


def age40_range():
    rows = list(csv.DictReader(open(MC / "major_ranking.csv", encoding="utf-8")))
    rows.sort(key=lambda r: float(r["median_mn"]))
    fig, ax = plt.subplots(figsize=(10, 5.2), dpi=150)
    fig.patch.set_facecolor("#fbf8f3")
    ax.set_facecolor("#fbf8f3")
    style(ax)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    for i, r in enumerate(rows):
        c = COLORS.get(r["major"], "#888")
        p10, p90, med = (float(r[k]) / 1000 for k in ("p10_mn", "p90_mn", "median_mn"))
        ax.plot([p10, p90], [i, i], color=c, linewidth=9, alpha=0.35, solid_capstyle="round")
        ax.plot([med], [i], "o", color=c, markersize=10)
        ax.text(p90 + 0.08, i, f"median Rp{med:.2f} bn", va="center", fontsize=9, color=MUTED)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([f"{r['major']} ({r['name']})" for r in rows], color=INK, fontsize=10)
    ax.set_xlabel("Net worth at age 40 (Rp bn, 2027 rupiah)", color=MUTED)
    ax.set_xlim(left=0)
    ax.set_title("Where each major ends up at 40\ndot = median, bar = 10th to 90th percentile of 30,000 lives",
                 loc="left", color=INK, fontsize=13, fontweight="bold")
    fig.tight_layout()
    fig.savefig(OUT / "age40_range.png", facecolor=fig.get_facecolor())
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    wealth_by_age()
    age40_range()
    print("wrote", OUT / "wealth_by_age.png", "and", OUT / "age40_range.png")
