"""Reproduce Section 2 with python describe_sample.py after running fetch_prices.py."""

from pathlib import Path

import numpy as np
import pandas as pd

from fomc_gap_analysis import load_prices


def main():
    data = Path(__file__).resolve().parent / "data"
    prices = load_prices(data / "CBBTCUSD.csv")
    dates = pd.date_range("2015-12-31", "2025-12-31")
    daily = prices.reindex(dates).pct_change(fill_method=None).abs().mul(100).iloc[1:]
    matched = pd.read_csv(data / "matched_days.csv")
    sample = matched.loc[matched["included"]]
    print("Dates without a daily move:", daily.index[daily.isna()].strftime("%Y-%m-%d").tolist())
    print("Annual medians (%)")
    print(daily.groupby(daily.index.year).median().round(2))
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
    print("Group | Days | Median | Middle 50% | Maximum")
    for name, values in groups.items():
        lower, median, upper = values.quantile([0.25, 0.5, 0.75])
        print(f"{name} | {values.count():,} | {median:.2f}% | {lower:.2f}%–{upper:.2f}% | {values.max():.2f}%")


if __name__ == "__main__":
    main()
