"""Draw the main finding: share of Pass vs Conditional Pass inspections citing each category.

Reads reports/02_category_by_outcome.csv (run src/analyze.py first) and writes
reports/category_by_outcome.png.
"""
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
PASS, COND = "#257de0", "#f47230"
INK, MUTED, GRID = "#1d1c1a", "#5d5a54", "#e4e1da"
# Too few citations to say anything (8 in three years).
DROP = {"Health Protection and Promotion Act"}


def main():
    df = pd.read_csv(REPORTS / "02_category_by_outcome.csv")
    df = df[~df["category"].isin(DROP)].sort_values("pct_conditional")
    y = range(len(df))

    fig, ax = plt.subplots(figsize=(10, 5.6), dpi=150)
    for i, (_, r) in enumerate(df.iterrows()):
        ax.plot([r.pct_pass, r.pct_conditional], [i, i], color=GRID, lw=2, zorder=1)
    ax.scatter(df.pct_pass, y, s=70, color=PASS, edgecolor="white", lw=2, zorder=3, label="Pass with a deficiency (32,407)")
    ax.scatter(df.pct_conditional, y, s=70, color=COND, edgecolor="white", lw=2, zorder=3, label="Conditional pass (4,950)")
    for i, (_, r) in enumerate(df.iterrows()):
        lo, hi = sorted([r.pct_pass, r.pct_conditional])
        left_is_pass = r.pct_pass <= r.pct_conditional
        ax.text(lo - 1.5, i, f"{(r.pct_pass if left_is_pass else r.pct_conditional):.0f}%", ha="right", va="center", fontsize=9, color=INK)
        ax.text(hi + 1.5, i, f"{(r.pct_conditional if left_is_pass else r.pct_pass):.0f}%", ha="left", va="center", fontsize=9, color=INK)

    ax.set_yticks(list(y), df.category, fontsize=10, color=INK)
    ax.set_xlim(-8, 100)
    ax.set_xticks(range(0, 101, 20), [f"{v}%" for v in range(0, 101, 20)], fontsize=9, color=MUTED)
    ax.grid(axis="x", color=GRID, lw=1)
    ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    ax.set_xlabel("Share of inspections citing the category at least once", fontsize=9, color=MUTED)
    fig.text(0.01, 0.97, "No inspection with a pest control or food temperature finding was given a plain pass", fontsize=13, color=INK, va="top")
    fig.text(0.01, 0.01, "Toronto DineSafe, inspections 2023-11-10 to 2026-10-24 with at least one deficiency. One inspection counts once per category.",
             fontsize=8, color=MUTED)
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, frameon=False, fontsize=9, handletextpad=0.3, borderaxespad=0.2)
    fig.tight_layout(rect=(0, 0.03, 1, 0.90))
    out = REPORTS / "category_by_outcome.png"
    fig.savefig(out, facecolor="white")
    print(out)


if __name__ == "__main__":
    main()
