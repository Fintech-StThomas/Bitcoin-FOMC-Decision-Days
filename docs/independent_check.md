# Independent check: Cole Pawlenty

**Task (from the blueprint):** recalculate three of Nikhil's matched sets from raw
prices, including the March 2016 example on page 2, and confirm the full file.

Price file: `CBBTCUSD.csv`, downloaded from FRED on **[date]** by **[Cole]**
Nikhil's file: `matched_days.csv`, version dated **[date]**

## Part A: Full-file comparison

Command:
```
python compare_matched.py output/matched_days_offset7_window1_2016-2025.csv data/matched_days.csv --out output/check_report.md
```

| Item | Result |
|---|---|
| Meetings in my file / Nikhil's file | 79 / 79 (using Nikhil's dates; rerun with Yuepheng's) |
| Meetings in only one file | None |
| Differing values | 0 across 10 shared fields |
| How each difference was resolved | Not needed. Price file fingerprint matches Nikhil's log (sha256 160c92df…) |

## Part B: Three sets checked by hand

For each set, look up the six prices **directly on the FRED website** (not from
either CSV), compute by hand or in a separate spreadsheet, then compare with
`python fomc_gap_analysis.py ... --show DATE`.

Move = |price ÷ prior-day price − 1| × 100. Gap = decision move − average of the two comparison moves.

### Set 1: 2016-03-16 (worked example in the blueprint)

| Role | Date | Prior-day price (FRED) | Day price (FRED) | My move (%) | Script move (%) | Match? |
|---|---|---|---|---|---|---|
| Week before | 2016-03-09 | | | | | |
| Decision | 2016-03-16 | | | | | |
| Week after | 2016-03-23 | | | | | |
| **Gap (pp)** | | | | | | |

Blueprint values: 0.39%, 0.16%, 0.21%; gap −0.14 pp.

### Set 2: [a high-volatility meeting, e.g., from 2017, 2021 or 2022]

| Role | Date | Prior-day price (FRED) | Day price (FRED) | My move (%) | Script move (%) | Match? |
|---|---|---|---|---|---|---|
| Week before | | | | | | |
| Decision | | | | | | |
| Week after | | | | | | |
| **Gap (pp)** | | | | | | |

### Set 3: [an excluded meeting, to check the drop rule]

| Item | Value |
|---|---|
| Decision date | |
| Reason given in the exclusion log | |
| What I found on FRED / the Fed calendar | |
| Exclusion correct? | |

## Conclusion

[One or two sentences: does Nikhil's file match an independent rebuild from raw
prices? Were any errors found, and how were they fixed?]
