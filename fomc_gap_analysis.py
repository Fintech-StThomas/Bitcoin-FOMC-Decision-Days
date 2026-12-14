"""
Bitcoin moves on FOMC decision days vs. same weekday one week before/after.

Owner: Cole Pawlenty (method + main results, Table 1)

USAGE
  1) Check the worked example (no data needed):
       python fomc_gap_analysis.py --example

  2) Full run (once Nikhil and Yuepheng share their files):
       python fomc_gap_analysis.py --prices CBBTCUSD.csv --decisions decisions.csv

     Optional:
       --offset 14          comparison days +/-14 instead of +/-7 (sensitivity)
       --window 2           two-day move: decision day plus next day, vs. the same
                            two-day span on comparison days (sensitivity)
       --start 2016-01-01 --end 2025-12-31   sample period
       --show 2016-03-16    print the six raw prices behind one meeting (Q&A trace)
       --outdir output      where Table 1 and the matched file are written

  3) Before the data arrives, estimate the smallest detectable gap:
       python fomc_gap_analysis.py --mde-only --assumed-sd 3.0 --n 79

INPUT FILES
  CBBTCUSD.csv  - downloaded from https://fred.stlouisfed.org/series/CBBTCUSD
                  (Download -> CSV). Columns: observation_date (or DATE), CBBTCUSD.
                  Do NOT redistribute: Coinbase data on FRED may not be reproduced
                  without permission. Record the download date in the README.
  decisions.csv - one row per scheduled FOMC statement, plus unscheduled meetings
                  and canceled scheduled meetings (built from the Fed's pages).
                  Notation votes (2020-03-19, 03-23, 03-31, 08-27; 2025-08-22)
                  are not listed; none falls on a decision or comparison day,
                  or on the day before one, under +-7 or +-14 or --window 2. Columns:
                    date      YYYY-MM-DD (statement date; day 2 of two-day meetings)
                    type      scheduled | unscheduled | canceled
                    source    link to the Fed archive page
                    note      free text (optional)
                  Only "scheduled" rows are studied. "scheduled" and "unscheduled"
                  rows both count as Fed decisions when checking comparison days.

METHOD (matches the team blueprint)
  move(d)  = |P(d) / P(d - 1 calendar day) - 1| * 100              (percent)
  gap      = move(decision) - mean(move(d - 7), move(d + 7))       (percentage points)
  A set is dropped (and logged) if any of the six prices is missing or either
  comparison day is itself a Fed decision. Missing prices are never filled.
  Main test: mean gap with a 95% t-interval across meetings. Unrounded throughout.
"""

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

# Worked example from the blueprint (March 2016): (prior-day price, day price)
EXAMPLE = {
    "2016-03-09": (411.18, 412.80),  # week before
    "2016-03-16": (415.41, 416.07),  # Fed decision (hold)
    "2016-03-23": (416.66, 417.53),  # week after
}


def abs_move(prev_price, price):
    """Absolute daily move in percent."""
    return abs(price / prev_price - 1) * 100


def run_example():
    m = {d: abs_move(*p) for d, p in EXAMPLE.items()}
    comp = (m["2016-03-09"] + m["2016-03-23"]) / 2
    gap = m["2016-03-16"] - comp
    print("Worked example, March 2016 (unrounded, then shown to 4 dp)")
    for d, v in m.items():
        print(f"  {d}: {v:.4f}%")
    print(f"  Comparison average: {comp:.4f}%")
    print(f"  Gap: {gap:.4f} percentage points")
    expected = {"2016-03-09": 0.39, "2016-03-16": 0.16, "2016-03-23": 0.21}
    ok = all(round(m[d], 2) == expected[d] for d in expected) and round(gap, 2) == -0.14
    print("  Matches blueprint (0.39, 0.16, 0.21, gap -0.14):", "YES" if ok else "NO")
    return ok


def load_prices(path):
    df = pd.read_csv(path)
    date_col = "observation_date" if "observation_date" in df.columns else df.columns[0]
    val_col = "CBBTCUSD" if "CBBTCUSD" in df.columns else df.columns[1]
    s = pd.to_numeric(df[val_col], errors="coerce")  # FRED marks missing as "." or blank
    s.index = pd.to_datetime(df[date_col]).dt.normalize()
    s = s[~s.index.duplicated()]
    return s.sort_index()


def load_decisions(path):
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"]).dt.normalize()
    df["type"] = df["type"].str.strip().str.lower()
    return df


def price_pair(prices, day, window=1):
    """(price on the day before the window, price on the window's last day).

    window=1: prior calendar day and the day itself (the main measure).
    window=2: prior calendar day and the NEXT day, i.e. the two-day move
              that also captures the overnight reaction.
    NaN if either price is missing.
    """
    prev = prices.get(day - pd.Timedelta(days=1), np.nan)
    cur = prices.get(day + pd.Timedelta(days=window - 1), np.nan)
    return prev, cur


def build_sets(prices, decisions, offset, start, end, window=1):
    fed_days = set(decisions.loc[decisions["type"].isin(["scheduled", "unscheduled"]), "date"])
    sched = decisions[(decisions["type"] == "scheduled")
                      & (decisions["date"] >= start) & (decisions["date"] <= end)]
    rows = []
    for d in sorted(sched["date"]):
        before, after = d - pd.Timedelta(days=offset), d + pd.Timedelta(days=offset)
        row = {"decision_date": d.date(), "before_date": before.date(), "after_date": after.date(),
               "window_days": window}
        reasons = []
        for role, day in (("before", before), ("decision", d), ("after", after)):
            prev, cur = price_pair(prices, day, window)
            row[f"{role}_prev_price"], row[f"{role}_price"] = prev, cur
            if np.isnan(prev) or np.isnan(cur):
                reasons.append(f"missing price around {role} day")
                row[f"{role}_move_pct"] = np.nan
            else:
                row[f"{role}_move_pct"] = abs_move(prev, cur)
        # A comparison window may not contain any Fed decision; the decision
        # window may not contain a second one.
        for role, day in (("before", before), ("after", after), ("decision", d)):
            first = 1 if role == "decision" else 0
            span = [day + pd.Timedelta(days=k) for k in range(first, window)]
            if any(x in fed_days for x in span):
                label = "decision window contains another" if role == "decision" \
                    else f"{role} comparison window contains a"
                reasons.append(f"{label} Fed decision")
        row["included"] = not reasons
        row["exclusion_reason"] = "; ".join(reasons)
        if row["included"]:
            row["comparison_avg_pct"] = (row["before_move_pct"] + row["after_move_pct"]) / 2
            row["gap_pp"] = row["decision_move_pct"] - row["comparison_avg_pct"]
        else:
            row["comparison_avg_pct"] = row["gap_pp"] = np.nan
        rows.append(row)
    return pd.DataFrame(rows)


def mde(sd, n, alpha=0.05, power=0.80):
    """Smallest true mean gap detectable with given power (two-sided t-test)."""
    t_crit = stats.t.ppf(1 - alpha / 2, n - 1)
    t_pow = stats.t.ppf(power, n - 1)
    return (t_crit + t_pow) * sd / np.sqrt(n)


def main_test(sets):
    used = sets[sets["included"]]
    g = used["gap_pp"].to_numpy()
    n = len(g)
    mean, sd = g.mean(), g.std(ddof=1)
    se = sd / np.sqrt(n)
    t_crit = stats.t.ppf(0.975, n - 1)
    t_stat, p_val = stats.ttest_1samp(g, 0.0)
    return {
        "Meetings in calendar (scheduled, in period)": len(sets),
        "Meetings excluded": int((~sets["included"]).sum()),
        "Meetings used (N)": n,
        "Avg. absolute move, decision day (%)": used["decision_move_pct"].mean(),
        "Avg. absolute move, comparison days (%)": used["comparison_avg_pct"].mean(),
        "Mean gap (pp)": mean,
        "SD of gaps (pp)": sd,
        "Std. error of mean gap (pp)": se,
        "95% CI lower (pp)": mean - t_crit * se,
        "95% CI upper (pp)": mean + t_crit * se,
        "t-statistic": t_stat,
        "p-value (two-sided)": p_val,
        "Median gap (pp)": np.median(g),
        "Share of meetings with positive gap": (g > 0).mean(),
        "Min. detectable gap, 80% power (pp)": mde(sd, n),
    }


def show_meeting(sets, date):
    r = sets[sets["decision_date"].astype(str) == date]
    if r.empty:
        print(f"No scheduled decision on {date} in the sample.")
        return
    r = r.iloc[0]
    print(f"\nTrace for decision {date}")
    for role in ("before", "decision", "after"):
        day = r[f"{role}_date"] if role != "decision" else r["decision_date"]
        end = "day" if r["window_days"] == 1 else "next day"
        print(f"  {role:8s} {day}: prior day {r[f'{role}_prev_price']}, {end} {r[f'{role}_price']}, "
              f"move {r[f'{role}_move_pct']:.4f}%")
    if r["included"]:
        print(f"  gap = {r['gap_pp']:.4f} pp")
    else:
        print(f"  EXCLUDED: {r['exclusion_reason']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--example", action="store_true")
    ap.add_argument("--prices")
    ap.add_argument("--decisions")
    ap.add_argument("--offset", type=int, default=7)
    ap.add_argument("--window", type=int, default=1,
                    help="1 = one-day move (main); 2 = day plus next day (sensitivity)")
    ap.add_argument("--start", default="2016-01-01")
    ap.add_argument("--end", default="2025-12-31")
    ap.add_argument("--show")
    ap.add_argument("--outdir", default="output")
    ap.add_argument("--mde-only", action="store_true")
    ap.add_argument("--assumed-sd", type=float, default=3.0)
    ap.add_argument("--n", type=int, default=79)
    a = ap.parse_args()

    if a.example:
        sys.exit(0 if run_example() else 1)
    if a.mde_only:
        print(f"With SD of gaps = {a.assumed_sd} pp and N = {a.n}, the smallest true gap "
              f"detectable with 80% power is about {mde(a.assumed_sd, a.n):.2f} pp.")
        return
    if not (a.prices and a.decisions):
        ap.error("give --prices and --decisions, or use --example / --mde-only")

    prices = load_prices(a.prices)
    decisions = load_decisions(a.decisions)
    if a.window not in (1, 2):
        ap.error("--window must be 1 (decision day) or 2 (decision day plus next day)")
    sets = build_sets(prices, decisions, a.offset, pd.Timestamp(a.start), pd.Timestamp(a.end),
                      a.window)

    out = Path(a.outdir)
    out.mkdir(exist_ok=True)
    tag = f"offset{a.offset}_window{a.window}_{a.start[:4]}-{a.end[:4]}"
    sets.to_csv(out / f"matched_days_{tag}.csv", index=False)
    sets[~sets["included"]][["decision_date", "exclusion_reason"]].to_csv(
        out / f"excluded_{tag}.csv", index=False)

    if sets["included"].sum() < 3:
        print("Too few usable meetings to test. Check the input files.")
        return
    res = main_test(sets)
    table = pd.DataFrame({"Statistic": res.keys(), "Value": res.values()})
    table.to_csv(out / f"table1_{tag}.csv", index=False)

    span = "one-day" if a.window == 1 else "two-day (day + next day)"
    print(f"\nTable 1. Bitcoin absolute {span} moves on FOMC decision days vs. "
          f"same weekday +/-{a.offset} days ({a.start} to {a.end})")
    for k, v in res.items():
        print(f"  {k:45s} {v:.4f}" if isinstance(v, float) else f"  {k:45s} {v}")
    lo, hi = res["95% CI lower (pp)"], res["95% CI upper (pp)"]
    verdict = "includes zero: inconclusive" if lo <= 0 <= hi else "excludes zero"
    print(f"\n  The 95% interval {verdict}.")
    print(f"  Files written to {out.resolve()}")
    if a.show:
        show_meeting(sets, a.show)


if __name__ == "__main__":
    main()
