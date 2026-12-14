"""Reproduce Section 2 with python describe_sample.py after running fetch_prices.py.

Add --out output/section2_sample.txt to also save the printed lines to a text file
(so check_numbers.py can compare Section 2 with them).
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from fomc_gap_analysis import load_prices


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", help="also write the printed lines to this text file")
    a = ap.parse_args()
    lines = []

    def show(*parts):
        print(*parts)
        lines.append(" ".join(str(x) for x in parts))

    data = Path(__file__).resolve().parent / "data"
    prices = load_prices(data / "CBBTCUSD.csv")
    dates = pd.date_range("2015-12-31", "2025-12-31")
    daily = prices.reindex(dates).pct_change(fill_method=None).abs().mul(100).iloc[1:]
    matched = pd.read_csv(data / "matched_days.csv")
    sample = matched.loc[matched["included"]]
    show(f"Calendar days 2016-2025: {len(daily):,}")
    weekdays = pd.to_datetime(sample["decision_date"]).dt.day_name().value_counts()
    show("Decision weekdays:", ", ".join(f"{day} {n}" for day, n in weekdays.items()))
    show("Dates without a daily move:", daily.index[daily.isna()].strftime("%Y-%m-%d").tolist())
    show("Annual medians (%)")
    show(daily.groupby(daily.index.year).median().round(2))
    moves = {}
    for role, offset in [("decision", 0), ("before", -7), ("after", 7)]:
        observed = pd.to_datetime(sample[f"{role}_date"])
        expected = pd.to_datetime(sample["decision_date"]) + pd.to_timedelta(offset, unit="D")
        if not observed.equals(expected):
            raise ValueError(f"Unexpected {role} dates in the matched file")
        moves[role] = daily.loc[observed]
        np.testing.assert_allclose(moves[role], sample[f"{role}_move_pct"], atol=1e-8, rtol=0,
                                   equal_nan=False)
    controls = pd.concat([moves["before"], moves["after"]])
    if not controls.index.append(moves["decision"].index).is_unique:
        raise ValueError("Dates overlap between matched sets")
    groups = {"All usable days": daily, "Scheduled decision days": moves["decision"],
              "Matched comparison days": controls}
    show("Group | Days | Median | Middle 50% | Maximum")
    for name, values in groups.items():
        lower, median, upper = values.quantile([0.25, 0.5, 0.75])
        show(f"{name} | {values.count():,} | {median:.2f}% | {lower:.2f}%–{upper:.2f}% | {values.max():.2f}%")
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text("\n".join(lines) + "\n")
        print(f"Wrote {a.out}")


if __name__ == "__main__":
    main()
