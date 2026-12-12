"""
Figure 1: one gap per FOMC decision, with a horizontal line at zero.

Starter for Jacob. Reads the matched-days file written by fomc_gap_analysis.py.

USAGE
  python make_figure1.py output/matched_days_offset7_window1_2016-2025.csv
  python make_figure1.py output/matched_days_offset7_window1_2016-2025.csv --out output/figure1.png
"""

import argparse

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("matched")
    ap.add_argument("--out", default="output/figure1.png")
    a = ap.parse_args()

    df = pd.read_csv(a.matched, parse_dates=["decision_date"])
    df = df[df["included"]].sort_values("decision_date")
    mean, median = df["gap_pp"].mean(), df["gap_pp"].median()

    fig, ax = plt.subplots(figsize=(7.5, 3.6), dpi=200)
    colors = ["#2a6f97" if g > 0 else "#c75c33" for g in df["gap_pp"]]
    ax.vlines(df["decision_date"], 0, df["gap_pp"], colors=colors, linewidth=0.8, alpha=0.6)
    ax.scatter(df["decision_date"], df["gap_pp"], c=colors, s=14, zorder=3)
    ax.axhline(0, color="black", linewidth=0.9)
    ax.axhline(mean, color="#555555", linewidth=0.9, linestyle="--",
               label=f"Mean gap: {mean:.2f} pp")
    ax.axhline(median, color="#555555", linewidth=0.9, linestyle=":",
               label=f"Median gap: {median:.2f} pp")

    ax.set_xlabel("FOMC decision date")
    ax.set_ylabel("Gap (percentage points)")
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    ax.set_title(f"Figure 1. Decision-day move minus comparison-day average, by meeting (N = {len(df)})",
                 fontsize=9, loc="left")
    fig.text(0.01, 0.005,
             "Above zero: Bitcoin moved more on the decision day than on the same weekday ±7 days. "
             "Source: FRED (CBBTCUSD), Federal Reserve.",
             fontsize=6.5, color="#444444")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(a.out)
    print(f"Wrote {a.out}")


if __name__ == "__main__":
    main()
