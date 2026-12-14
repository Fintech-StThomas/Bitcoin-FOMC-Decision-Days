# Preliminary results (2026-12-13)

**Status: FINAL (2026-12-13).** These numbers were first computed from
`data/matched_days.csv` and then reproduced exactly by `fomc_gap_analysis.py`
with `data/decisions.csv`, a second calendar compiled independently from the
Fed's pages. `compare_matched.py` shows that the two agree on all 79 meetings.
Prices were downloaded from FRED on 2026-12-13 (see `data/download_log.txt`).

## Main result (one-day window, comparison days ±7)

| | Value |
|---|---|
| Meetings used (N) | 79 (none excluded) |
| Average absolute move, decision days | 2.69% |
| Average absolute move, comparison days | 2.90% |
| **Mean gap** | **−0.22 pp** |
| Std. error | 0.40 pp |
| **95% CI** | **−1.00 to 0.57 pp** |
| *t* (*p*) | −0.54 (0.59) |
| Median gap | −0.38 pp |
| Meetings with a positive gap | 33 of 79 (42%) |
| SD of gaps | 3.52 pp |
| Smallest gap detectable with 80% power | 1.12 pp |

**Reading:** inconclusive. Decision-day moves are not distinguishable from moves on
the same weekday a week earlier or later. The interval rules out an average
increase larger than about 0.6 pp, roughly a fifth of a typical day's move.

Figure: `output/figure1_preliminary.png`.

## Notes for Section 4

- **Median:** −0.38 pp, same sign as the mean, so the conclusion does not hinge
  on extreme days. A signed-rank test (Wilcoxon) gives *p* = 0.33. Optional
  extra; decide whether to report it.
- **Dropping the two largest and two smallest gaps:** mean −0.27 pp, *p* = 0.45.
  Same conclusion.
- **Two-day window and ±14 days:** run on 2022–2025 only so far. See below.
- **Largest gaps** come from decision days with big moves: 2020-04-29 (+10.3 pp),
  2020-12-16, 2024-03-20, 2020-11-05, 2022-07-27.
- **Most negative gaps** come from turbulent *comparison* days, not quiet
  decision days: 2017-12-13 (comparison average 13.9%, near the December 2017
  price peak), 2022-11-02 (comparison average 8.9%; the week after was the
  FTX collapse), 2017-09-20, 2021-04-28, 2018-03-21. This supports the
  limitation that crypto-specific news on comparison days adds noise and can push
  the gap toward zero or below. Worth one sentence in 4.3.

## An exploratory pattern (not a pre-planned test)

| | Meetings | Mean gap | Median gap |
|---|---|---|---|
| 2016–2020 | 39 | −0.53 pp | −0.68 pp |
| 2021–2025 | 40 | +0.09 pp | +0.28 pp |

The gap is negative early and near zero or slightly positive later. That fits
the claim in Kroner, Mohammed & Vega (2026) that crypto became more sensitive to
macro news after 2021. **But** we noticed this split only after seeing the
data, each half has about 40 meetings, and neither half differs clearly from
zero. If the team mentions it, present it as exploratory, describe it as a
pattern rather than a finding, and don't test it as if it had been planned.

## Full independent check and sensitivity runs, 2016–2025 (2026-12-13)

Price file: the full FRED series. **sha256 `160c92df…`,
identical to the logged download** (4,395 rows, 2014-12-01 to 2026-12-12).
(An earlier upload covered only 2021-12-12 onward, the FRED website's 5-year
default, and is superseded.)

**Independent check:** `fomc_gap_analysis.py` rebuilt all 79 meetings from the
raw prices using the dates in `matched_days.csv`. `compare_matched.py` reports that **all 79 agree on every
field**. The script also reproduces the March 2016 worked example. Rerunning with
the independently compiled `data/decisions.csv` gives identical results.

**Main result and sensitivity checks (N = 79, none excluded in any version):**

| Version | Avg. move, decision (%) | Avg. move, comparison (%) | Mean gap (pp) | 95% CI (pp) | *p* | Median gap (pp) | Signed-rank *p* |
|---|---|---|---|---|---|---|---|
| **Main: one-day, ±7 days** | 2.69 | 2.90 | −0.22 | −1.00 to 0.57 | 0.59 | −0.38 | 0.33 |
| Two-day window, ±7 days | 3.79 | 4.02 | −0.24 | −1.40 to 0.93 | 0.69 | −0.57 | 0.41 |
| One-day, ±14 days | 2.69 | 2.39 | +0.29 | −0.38 to 0.97 | 0.39 | −0.09 | 0.77 |

**Conclusion unchanged in every version:** every interval includes zero. The
mean gap changes sign with ±14 days because the ±14 comparison days happen to be
calmer on average (2.39% vs. 2.90%), not because decision days changed. The
median stays near zero or negative. This is itself a useful point for Section 4:
the estimate is small relative to how much it moves when the comparison days
change.

The 2022–2025-only runs from the partial file (N = 32) also all included zero.
