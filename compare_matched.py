"""
Independent check: compare two matched-days files row by row.

Owner: Cole Pawlenty (independent check of Nikhil's matched_days.csv)

USAGE
  1) Build your own matched file from the raw prices:
       python fomc_gap_analysis.py --prices data/CBBTCUSD.csv --decisions data/decisions.csv
     -> output/matched_days_offset7_window1_2016-2025.csv
  2) Compare it with Nikhil's file:
       python compare_matched.py output/matched_days_offset7_window1_2016-2025.csv \
                                 data/matched_days.csv --out output/check_report.md

Both files need a `decision_date` column. Every other column that appears in both
files is compared. Numbers count as equal if they differ by less than --tol
(default 1e-6), so harmless rounding in the last decimal is ignored.
Exit code 0 = files agree, 1 = differences found.
"""

import argparse
import sys

import numpy as np
import pandas as pd


def load(path):
    df = pd.read_csv(path)
    if "decision_date" not in df.columns:
        sys.exit(f"{path}: needs a 'decision_date' column")
    df["decision_date"] = pd.to_datetime(df["decision_date"]).dt.date.astype(str)
    if df["decision_date"].duplicated().any():
        dups = df.loc[df["decision_date"].duplicated(), "decision_date"].tolist()
        sys.exit(f"{path}: duplicate decision dates {dups}")
    return df.set_index("decision_date")


def same(a, b, tol):
    if pd.isna(a) and pd.isna(b):
        return True
    if pd.isna(a) or pd.isna(b):
        return False
    try:
        return abs(float(a) - float(b)) < tol
    except (TypeError, ValueError):
        return str(a).strip().lower() == str(b).strip().lower()


def compare(mine, theirs, tol):
    lines = []
    only_mine = sorted(set(mine.index) - set(theirs.index))
    only_theirs = sorted(set(theirs.index) - set(mine.index))
    both = sorted(set(mine.index) & set(theirs.index))
    cols = [c for c in mine.columns if c in theirs.columns]
    skipped = sorted(set(mine.columns) ^ set(theirs.columns))

    lines.append(f"- Meetings in my file: {len(mine)}; in their file: {len(theirs)}; in both: {len(both)}")
    lines.append(f"- Columns compared: {', '.join(cols) if cols else '(none)'}")
    if skipped:
        lines.append(f"- Columns in only one file (not compared): {', '.join(skipped)}")
    if only_mine:
        lines.append(f"- **Only in my file:** {', '.join(only_mine)}")
    if only_theirs:
        lines.append(f"- **Only in their file:** {', '.join(only_theirs)}")

    diffs = []
    for d in both:
        for c in cols:
            a, b = mine.at[d, c], theirs.at[d, c]
            if not same(a, b, tol):
                diffs.append((d, c, a, b))

    if diffs:
        lines.append(f"\n**{len(diffs)} differing values:**\n")
        lines.append("| Decision date | Column | Mine | Theirs |")
        lines.append("|---|---|---|---|")
        for d, c, a, b in diffs:
            lines.append(f"| {d} | {c} | {a} | {b} |")
    ok = not (diffs or only_mine or only_theirs)
    lines.append("\n**Result: files agree.**" if ok else "\n**Result: differences found. Resolve each one with Nikhil and log the cause.**")
    return ok, "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mine")
    ap.add_argument("theirs")
    ap.add_argument("--tol", type=float, default=1e-6)
    ap.add_argument("--out")
    a = ap.parse_args()

    ok, body = compare(load(a.mine), load(a.theirs), a.tol)
    report = f"# Independent check of matched days\n\nMine: `{a.mine}`  \nTheirs: `{a.theirs}`\n\n{body}\n"
    print(report)
    if a.out:
        with open(a.out, "w") as f:
            f.write(report)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
