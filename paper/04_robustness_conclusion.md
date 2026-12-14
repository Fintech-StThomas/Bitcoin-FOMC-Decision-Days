# 4. Robustness and conclusion

<!-- Owner: Jacob. Target: about 1¼ pages (~600 words).
     AI-assisted draft (Claude, 2026-12-14) for Jacob to check and revise.
     Numbers come from output/table1_offset7_window1, _offset7_window2 and
     _offset14_window1 (final run with the completed decisions.csv), and the
     per-meeting gaps in output/matched_days_offset7_window1_2016-2025.csv.
     The two-day window is the check the team agreed before the final run; the
     ±14-day comparison is reported as a second check because its mean changes sign. -->

## 4.1 Mean vs. median

The median gap is −0.38 percentage points, close to the mean of −0.22 and of
the same sign. Only 33 of 79 meetings (42%) had a decision-day move larger than
their comparison average, so the main result does not rest on a few extreme days.

The largest gaps in both directions come from single large moves. The biggest
positive gap, 10.34 points on April 29, 2020, reflects a 13.05% decision-day move
during the early pandemic. The most negative gaps come mainly from turbulent
*comparison* days. Besides December 13, 2017
(Section 2), the November 2, 2022 decision had a comparison average of 8.91%
because the week after was the collapse of the FTX exchange, giving a gap of
−7.29 points. Crypto-specific news on comparison days adds noise to the
benchmark and can push a meeting's gap below zero.

## 4.2 Sensitivity checks

**Two-day window.** A statement released at 2:00 p.m. Eastern leaves only a few
hours of trading before FRED's 5 p.m. Pacific price. If the reaction continues
overnight, the one-day move misses part of it. We therefore repeat the analysis
using the two-day move, which covers the decision day and the next day (the
price change from the day before the decision to the day after it), and the
same two-day span for each comparison day. Decision-day moves average
3.79% and comparison moves 4.02%. The mean gap is −0.24 points (95% CI: −1.40
to 0.93; *p* = 0.69), and the median is −0.57. Only 36 of 79 gaps are positive.
The conclusion does not change: decision days are not distinguishable from
comparison days.

**Comparison days two weeks away.** Using the same weekday 14 days before and
after each decision lowers the comparison average to 2.39%, and the mean gap
becomes +0.29 points (95% CI: −0.38 to 0.97; *p* = 0.39). The median, −0.09,
stays slightly negative. The sign of the mean therefore depends on which nearby
days serve as the benchmark, but under every choice the interval includes zero.

**Figure 1** plots the gap for each of the 79 decisions in the main
specification. Gaps are scattered on both sides of zero throughout the decade,
and the largest gaps in either direction come from single days with very large
moves.

**Figure 1.** Gap between Bitcoin's absolute move on each scheduled FOMC decision
day and the average of the same weekday one week before and after, 2016–2025.
Horizontal line at zero. Axis labels: "Decision date" and "Gap (percentage points)".

## 4.3 Limitations

Daily prices cannot separate the Fed's statement from other news released the
same day, and a comparison day can coincide with a CPI release, a jobs report or
crypto-specific news. Using release dates from ALFRED (data/macro_releases.csv),
CPI releases fell on a similar share of decision days and comparison days, and
no decision or comparison day was a jobs-report day, so these releases are
unlikely to explain the gap. Intraday studies measure Bitcoin's reaction to Fed news in
short windows around the statement and press conference (Karau, 2023); Benigno
and Rosa (2023) use 30-minute windows.
A daily move adds many hours of unrelated trading, so a short-lived reaction may
be too small to see, and one that reverses within the day would not appear in a
5 p.m. price at all. We use one exchange's price, so venue-specific moves are not averaged
out. Finally, with 79 meetings, the study can detect an average gap of about
1.12 points 80% of the time (Section 3.2). Smaller effects could exist without
our being able to see them.

## 4.4 Conclusion

Over 2016–2025, Bitcoin did not move more on scheduled FOMC decision days than
on the same weekday a week earlier or later. The estimated difference is small,
its interval includes zero, and the result holds for a two-day window and for
comparison days two weeks away. For an investor, scheduled Fed decision days do
not stand out from nearby days in the size of Bitcoin's daily move, although
this says nothing about intraday swings or about which way the price moves.
We did not test whether the pattern changed over the decade; splitting the
sample would leave too few meetings in each part to say much.
