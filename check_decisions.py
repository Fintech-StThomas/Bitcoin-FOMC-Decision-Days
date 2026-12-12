"""
Sanity-check data/decisions.csv before it is used.

Helps Yuepheng (who builds the file) and Nikhil (who checks it against the
Fed archive). It does NOT replace checking the dates against the Fed's website;
it catches typos and gaps.

USAGE
  python check_decisions.py data/decisions.csv
  python check_decisions.py data/decisions.csv --start 2016-01-01 --end 2025-12-31

Errors (exit code 1): missing columns, unreadable dates, unknown types,
duplicate dates, empty source links.
Warnings (review by hand): a year without 8 scheduled decisions, a scheduled
date that is not a Wednesday, missing March 2020 entries, a scheduled decision
whose comparison day lands on another Fed action.
"""

import argparse
import sys

import pandas as pd

TYPES = {"scheduled", "unscheduled", "canceled"}
MARCH_2020 = {"2020-03-03": "unscheduled", "2020-03-15": "unscheduled", "2020-03-18": "canceled"}


def check(df, start, end, offset=7):
    errors, warnings = [], []
    missing = {"date", "type", "source"} - set(df.columns)
    if missing:
        return [f"missing column(s): {', '.join(sorted(missing))}"], []

    dates = pd.to_datetime(df["date"], errors="coerce")
    for i in df.index[dates.isna()]:
        errors.append(f"row {i + 2}: unreadable date '{df.at[i, 'date']}' (use YYYY-MM-DD)")
    df = df.assign(date=dates, type=df["type"].astype(str).str.strip().str.lower())

    for i in df.index[~df["type"].isin(TYPES)]:
        errors.append(f"row {i + 2}: unknown type '{df.at[i, 'type']}' (use {', '.join(sorted(TYPES))})")
    for d in df.loc[df["date"].duplicated(keep=False) & df["date"].notna(), "date"].dt.date.unique():
        errors.append(f"duplicate date {d}")
    for i in df.index[df["source"].isna() | (df["source"].astype(str).str.strip() == "")]:
        errors.append(f"row {i + 2}: empty source link")

    sched = df[(df["type"] == "scheduled") & df["date"].between(start, end)]
    counts = sched.groupby(sched["date"].dt.year).size()
    for y in range(start.year, end.year + 1):
        n = int(counts.get(y, 0))
        if n != 8:
            warnings.append(f"{y}: {n} scheduled decisions (usually 8). Check the Fed calendar for that year.")
    for d in sched.loc[sched["date"].dt.dayofweek != 2, "date"]:
        warnings.append(f"{d.date()} is a {d.day_name()}, not a Wednesday. Is it the statement date?")

    if start <= pd.Timestamp("2020-03-31") and end >= pd.Timestamp("2020-03-01"):
        have = {str(d.date()): t for d, t in zip(df["date"], df["type"]) if pd.notna(d)}
        for d, t in MARCH_2020.items():
            if have.get(d) != t:
                warnings.append(f"March 2020: expected {d} as '{t}', found '{have.get(d, 'nothing')}'. Check by hand.")

    actions = set(df.loc[df["type"].isin(["scheduled", "unscheduled"]), "date"])
    for d in sched["date"]:
        for k, role in ((-offset, "week-before"), (offset, "week-after")):
            if d + pd.Timedelta(days=k) in actions:
                warnings.append(f"{d.date()}: {role} comparison day is a Fed action. This set will be excluded.")

    return errors, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path")
    ap.add_argument("--start", default="2016-01-01")
    ap.add_argument("--end", default="2025-12-31")
    a = ap.parse_args()
    errors, warnings = check(pd.read_csv(a.path), pd.Timestamp(a.start), pd.Timestamp(a.end))
    for e in errors:
        print("ERROR:  ", e)
    for w in warnings:
        print("WARNING:", w)
    if not errors and not warnings:
        print("No problems found. Still check the dates against the Fed archive by hand.")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
