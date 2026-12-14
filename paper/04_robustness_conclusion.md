# 4. Robustness, limitations and conclusion

<!-- Target: about 1¼ pages (~600 words, excluding Table 2 and Figure 1).
     Numbers from output/table1_*.csv, output/matched_days_*.csv and
     output/robustness_extras_*.csv (robustness_extras.py) from the final run;
     CPI and jobs-report overlaps from output/release_overlaps_offset7.csv
     (release_overlaps.py); Table 3 and Section 4.3 from output/intraday_check.csv
     (intraday_check.py). -->

## 4.1 Extreme meetings and the median

Bitcoin's daily moves have fat tails, so a few meetings could drive the mean.
Figure 1 shows the gap for each of the 79 decisions. Large gaps occur in both
directions and in every part of the sample. The median gap is −0.38 percentage
points, the same sign as the mean, and a Wilcoxon signed-rank test, which uses
only the ranks of the gaps, gives *p* = 0.33. Dropping the two largest and two
smallest gaps leaves a mean of −0.27 points (*p* = 0.45). The main result does
not depend on a handful of extreme meetings.

![Figure 1. Decision-day move minus comparison-day average, by meeting, 2016–2025 (N = 79). Points above zero mean Bitcoin moved more on the decision day than on the same weekday ±7 days. Dashed line: mean gap (−0.22 pp); dotted line: median gap (−0.38 pp). Source: FRED (CBBTCUSD); Federal Reserve FOMC calendars.](output/figure1.png)

The most negative gaps come from turbulent *comparison* days rather than quiet
decision days. Section 2.3 describes the most extreme case, December 2017. In
another case, the comparison day one week after the November 2, 2022 decision
saw a 14.6% move during the collapse of the FTX exchange. Crypto-specific shocks like these add noise to the benchmark and can
push the gap below zero.

## 4.2 Sensitivity to the event window and comparison days

Table 2 repeats the test under two alternative choices. **Two-day window:**
because FRED records prices at 5 p.m. Pacific, a reaction that continues
overnight falls outside the decision-day move. Measuring the move from the day
before to the day after the decision, and treating the comparison days the same
way, gives a mean gap of −0.24 points. **Comparison days ±14:** using the same
weekday two weeks before and after gives +0.29 points.

**Table 2. Sensitivity of the mean gap to the event window and comparison days (N = 79)**

| Version | Decision move (%) | Comparison move (%) | Mean gap (pp) | 95% CI (pp) | *p* | Median gap (pp) |
|---|---|---|---|---|---|---|
| Main: one-day move, ±7 days | 2.69 | 2.90 | −0.22 | −1.00 to 0.57 | 0.59 | −0.38 |
| Two-day move, ±7 days | 3.79 | 4.02 | −0.24 | −1.40 to 0.93 | 0.69 | −0.57 |
| One-day move, ±14 days | 2.69 | 2.39 | +0.29 | −0.38 to 0.97 | 0.39 | −0.09 |

*Notes:* No meetings were excluded in any version. Moves are average absolute
percentage changes. The two-day move runs from 5 p.m. Pacific on the day before
to 5 p.m. Pacific on the day after. Medians are of the per-meeting gaps.

The conclusion does not change: every interval includes zero. The sign of the
mean gap does change with ±14 days, but only because those comparison days were
calmer (2.39% versus 2.90%). The decision-day moves are identical. The estimate
is small compared with how much it shifts when the benchmark changes.

## 4.3 Intraday check: the hour around the statement

Intraday studies find that Bitcoin's volatility rises for a short time after Fed
announcements (Karau, 2023; Kroner, Mohammed and Vega, 2026), which a daily price
could miss. We therefore repeat our comparison with one-minute prices from
Coinbase, the same exchange as our daily series (Coinbase, n.d.-b). For each
meeting we measure realized volatility, the square root of the sum of squared
one-minute log returns, from 10 minutes before the 2:00 p.m. Eastern statement
(as in Karau, 2023) to 30 minutes after it (as in Kroner, Mohammed and Vega,
2026). We compare it with the same clock-time window one week before and one
week after, exactly as in Section 3. We also use Karau's longer window, which
runs to 60 minutes after the start of the press conference. We set both windows
before looking at the one-minute data. Table 3 reports the results.

**Table 3. Bitcoin's intraday volatility on FOMC decision days and comparison days, 2016–2025 (N = 79)**

| Window (Eastern time) | Decision day (%) | Comparison days (%) | Mean gap (pp) | 95% CI (pp) | *p* | Meetings with a positive gap |
|---|---|---|---|---|---|---|
| Statement: 1:50–2:30 p.m. | 0.92 | 0.53 | +0.39 | 0.18 to 0.60 | <0.001 | 55 of 79 |
| Statement and press conference: 1:50–3:30 p.m. | 1.37 | 0.84 | +0.53 | 0.27 to 0.78 | <0.001 | 54 of 79 |
| Placebo: 10:00–10:40 a.m. | 0.51 | 0.66 | −0.15 | −0.25 to −0.05 | 0.005 | 28 of 79 |
| Full day (five-minute returns) | 3.34 | 3.53 | −0.19 | −0.68 to 0.30 | 0.44 | 40 of 79 |

*Notes:* Realized volatility is 100 times the square root of the sum of squared
one-minute log returns in the window (five-minute returns for the full day).
Prices are the opening prices of Coinbase BTC-USD one-minute candles. The full
day runs from 5 p.m. to 5 p.m. Pacific local time, one hour earlier than FRED's
day in summer. Before 2019 only every other meeting had a press conference, so
for the other meetings the 1:50–3:30 p.m. window is simply a longer window.
Comparison days are the same weekday seven days before and after, at the same
clock time. Gap = decision-day value minus the average of the two comparison
values. Source: output/intraday_check.csv (intraday_check.py).

Volatility in the 40 minutes around the statement was 0.92% on decision days
against 0.53% on comparison days, a gap of 0.39 points (95% CI: 0.18 to 0.60),
and it was higher at 55 of 79 meetings. The longer window that covers the press
conference gives a similar result. The rise does not extend to the rest of the
day. In a placebo window at 10:00 a.m., which we chose ourselves, decision days
were significantly calmer than comparison days, and over the full day realized
volatility shows no clear difference (−0.19 points, 95% CI: −0.68 to 0.30). So
decision days are not simply more volatile days: they are calmer in the morning
and more volatile just after the statement. Because the mornings differ too, the
comparison days are a less exact benchmark within the day than they are for the
daily move.

When we split the sample at 2021, a split we did not plan (Section 4.4), the
rise appears only in recent years. In 2021–2025, volatility in the 40-minute
window was higher at 38 of 40 meetings (gap 0.84 points, 95% CI: 0.51 to 1.16).
In 2016–2020 there was no rise (gap −0.07 points, 95% CI: −0.26 to 0.11). Over
the full day, decision days were calmer than comparison days in 2016–2020
(−0.79 points, 95% CI: −1.55 to −0.02) and showed no clear difference in
2021–2025 (+0.39 points, 95% CI: −0.21 to 0.98). In short, scheduled Fed
statements are associated with a short burst of Bitcoin volatility, while
full-day volatility on decision days is not clearly higher.

## 4.4 Limitations

First, daily prices cannot isolate the announcement. Other news on the same day
enters the decision-day move, and an intraday reaction that reverses before
5 p.m. Pacific leaves no trace. Section 4.3 finds such a short-lived rise in
volatility, so our daily answer describes the full day, not the hour after the
statement. Second, comparison days can coincide with crypto-specific events or other
macroeconomic releases, which makes the benchmark noisier. Using release dates
from ALFRED (Federal Reserve Bank of St. Louis, n.d.), CPI reports came out on
7 of the 79 decision days and 13 of the 158 comparison days, a similar share,
and no decision or comparison day had a jobs report (these usually come out on
Fridays), so these releases do not tilt the comparison. Third, we use one
exchange's price. Prices on major
exchanges move closely together, but we do not test this. Finally, with 79
meetings, a true mean gap smaller than about 1.1 points would be hard to detect.

We also noticed, after seeing the results, that the mean gap is negative in
2016–2020 (−0.53 points, 39 meetings) and slightly positive in 2021–2025 (+0.09,
40 meetings). This is loosely in line with Kroner, Mohammed and Vega (2026), who
find that crypto price reactions to announcements vary over time, but
we did not plan this comparison, neither half differs clearly from zero, and we
do not treat it as a finding.

## 4.5 Conclusion

From 2016 to 2025, Bitcoin did not move noticeably more on scheduled FOMC
decision days than on the same weekday one week earlier or later. The average
difference is −0.22 percentage points, and the 95% interval rules out an average
increase larger than about 0.6 points, roughly a fifth of a typical day's move.
The result holds with a two-day window, wider comparison spacing, the median
and the removal of extreme meetings.

For an investor who holds Bitcoin over whole days, decision days were not
measurably riskier than ordinary days. This does not show that Fed decisions
leave Bitcoin unaffected. One-minute prices show higher volatility in the 40
minutes around the statement, at 55 of 79 meetings, while full-day volatility on
decision days is not clearly higher. For a trader active around 2:00 p.m.
Eastern, Fed days stand out; for a holder over the full day, they do not. These
results describe associations, at both the daily and the intraday level, not
causal effects.
