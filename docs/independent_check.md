# Independent check

**Task:** recalculate three matched sets from raw prices, including the March
2016 example, and confirm the full matched file.

Price file: `CBBTCUSD.csv`, downloaded from FRED on **December 13, 2026** (sha256 `160c92df…`)
Second matched file: `data/matched_days.csv`

## Part A: Full-file comparison

Command:
```
python compare_matched.py output/matched_days_offset7_window1_2016-2025.csv data/matched_days.csv --out output/check_report.md
```

| Item | Result |
|---|---|
| Meetings in script output / `matched_days.csv` | 79 / 79, built from two independently compiled date lists (`data/decisions.csv` vs. the calendar behind `matched_days.csv`) |
| Meetings in only one file | None |
| Differing values | 0 across 10 shared fields |
| How each difference was resolved | Not needed. Price file fingerprint matches the download log (sha256 160c92df…) |

## Part B: Three sets checked by hand

Prices read from the full FRED file (sha256 `160c92df…`, the logged download), using a short standalone calculation that does not use any
project script. Results were then compared with `fomc_gap_analysis.py` and
with `data/matched_days.csv`.

**Still to do (anyone):** open https://fred.stlouisfed.org/series/CBBTCUSD and
confirm at least one price per set on the website itself (tick the last column).

Move = |price ÷ prior-day price − 1| × 100. Gap = decision move − average of the two comparison moves.

### Set 1: 2016-03-16, Wednesday (worked example)

| Role | Date | Prior-day price | Day price | Move, by hand (%) | Script (%) | matched_days.csv (%) | Seen on FRED site |
|---|---|---|---|---|---|---|---|
| Week before | 2016-03-09 | 411.18 | 412.80 | 0.3940 | 0.3940 | 0.3940 | [ ] |
| Decision | 2016-03-16 | 415.41 | 416.07 | 0.1589 | 0.1589 | 0.1589 | [ ] |
| Week after | 2016-03-23 | 416.66 | 417.53 | 0.2088 | 0.2088 | 0.2088 | |
| **Gap (pp)** | | | | **−0.1425** | −0.1425 | −0.1425 | |

Matches the blueprint (0.39%, 0.16%, 0.21%; gap −0.14 pp).

### Set 2: 2017-12-13, Wednesday (high volatility; most negative gap in the sample)

| Role | Date | Prior-day price | Day price | Move, by hand (%) | Script (%) | matched_days.csv (%) | Seen on FRED site |
|---|---|---|---|---|---|---|---|
| Week before | 2017-12-06 | 11,718.35 | 14,090.00 | 20.2388 | 20.2388 | 20.2388 | [ ] |
| Decision | 2017-12-13 | 17,730.12 | 16,689.61 | 5.8686 | 5.8686 | 5.8686 | |
| Week after | 2017-12-20 | 17,838.73 | 16,496.89 | 7.5221 | 7.5221 | 7.5221 | |
| **Gap (pp)** | | | | **−8.0118** | −8.0118 | −8.0118 | |

The decision day itself moved 5.9%, but the week-before day (+20.2%, during
the December 2017 run-up) makes the comparison average very large. This is the
"turbulent comparison day" case discussed in Section 4.

### Set 3: 2020-11-05, Thursday (checks the Thursday matching rule)

The rule for dropping sets was never triggered (no meeting was excluded), so this
set checks instead that a Thursday decision, moved because of the U.S. election,
is matched to Thursdays.

| Role | Date | Prior-day price | Day price | Move, by hand (%) | Script (%) | matched_days.csv (%) | Seen on FRED site |
|---|---|---|---|---|---|---|---|
| Week before | 2020-10-29 (Thu) | 13,280.00 | 13,460.00 | 1.3554 | 1.3554 | 1.3554 | |
| Decision | 2020-11-05 (Thu) | 14,160.00 | 15,636.60 | 10.4280 | 10.4280 | 10.4280 | [ ] |
| Week after | 2020-11-12 (Thu) | 15,723.81 | 16,319.72 | 3.7899 | 3.7899 | 3.7899 | |
| **Gap (pp)** | | | | **+7.8553** | +7.8553 | +7.8553 | |

Comparison days fall on Thursdays, as intended.

## Conclusion

The second matched file agrees with an independent rebuild from the raw FRED prices
for all 79 meetings and all 10 shared fields (Part A). Three sets recomputed by
hand, a calm 2016 meeting, the most extreme 2017 meeting and a Thursday 2020
meeting, match both files to four decimal places (Part B). No errors were
found. Part A was repeated with `data/decisions.csv`, compiled separately from the Fed
calendar pages, and still agrees on all 79 meetings. Remaining: confirm the
ticked prices on the FRED website.
