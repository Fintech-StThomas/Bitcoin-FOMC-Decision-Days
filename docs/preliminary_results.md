# Main results (confirmed 2026-12-14)

**Status: CONFIRMED.** First computed on 2026-12-13 from Nikhil's
`data/matched_days.csv`. On 2026-12-14 the analysis was rerun with Yuepheng's
completed `data/decisions.csv`, built separately from the Fed's pages;
`compare_matched.py` shows the two files agree on all 79 meetings, so no number
below changed. Two-day window: mean gap −0.24 pp (95% CI −1.40 to 0.93, p = 0.69).
Comparison days ±14: mean gap +0.29 pp (95% CI −0.38 to 0.97, p = 0.39).
Figure: `output/figure1.png` (final; same data as `figure1_preliminary.png`).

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
- **Two-day window (`--window 2`):** not yet run. Needs the price file and the
  final `decisions.csv`.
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
