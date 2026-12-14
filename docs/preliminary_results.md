# Preliminary results (2026-12-13)

**Status: PRELIMINARY.** Computed from Nikhil's `data/matched_days.csv`, which
uses his own FOMC calendar. Final numbers come from rerunning
`fomc_gap_analysis.py` with Yuepheng's `decisions.csv`, after
`compare_matched.py` shows that the two independently built files agree.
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

## Notes for Jacob (Section 4)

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

## Partial check and sensitivity runs, 2022–2025 only (2026-12-13)

Cole uploaded a FRED file covering **2021-12-12 to 2026-12-12 only** (1,827 rows,
sha256 `efd36e5c…`). That is the FRED website's default 5-year download, **not**
Nikhil's full file (`160c92df…`, from 2014). Re-download with the full range:
`python fetch_prices.py`, or on the FRED page set the date range to *Max*
before clicking Download.

**Independent check, 2022–2025:** rebuilt all 32 meetings from these raw prices
using Nikhil's dates and compared them with `compare_matched.py`. **All 32 agree
on every field** (dates, three moves, comparison average, gap, inclusion).
2016–2021 is still unchecked, and so is Nikhil's calendar itself (it needs
Yuepheng's file).

**Sensitivity runs on 2022–2025 (N = 32, none excluded):**

| Version | Avg. move, decision (%) | Avg. move, comparison (%) | Mean gap (pp) | 95% CI (pp) | *p* | Median gap (pp) |
|---|---|---|---|---|---|---|
| Main: one-day, ±7 days | 2.50 | 2.19 | +0.31 | −0.67 to 1.30 | 0.52 | +0.28 |
| Two-day window, ±7 days | 2.50 | 2.45 | +0.05 | −1.05 to 1.15 | 0.92 | −0.79 |
| One-day, ±14 days | 2.50 | 2.10 | +0.40 | −0.43 to 1.24 | 0.33 | +0.01 |

All three intervals include zero, so the conclusion does not change in this
period. One detail for Section 4: decision-day two-day moves (2.50%) are no larger
than the one-day moves (2.50%), while comparison-day moves grow from 2.19% to
2.45%. That *may* mean part of the decision-day move reverses the next day, but
with 32 meetings this is a description, not a finding.

Rerun all three on 2016–2025 once the full price file is available.
