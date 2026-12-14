# 3. Empirical method and main results

<!-- Owner: Cole. Target: about 1¼ pages (~600 words, excluding Table 1).
     Bracketed items [ ] come from the final run of fomc_gap_analysis.py.
     Do not type numbers by hand. Copy them from output/table1_*.csv.
     FINAL NUMBERS (2026-12-13): fomc_gap_analysis.py on the FRED file
     (sha256 160c92df...) with data/decisions.csv built from the Fed calendar.
     Matches the independently built data/matched_days.csv on all 79 meetings. Rerun with Yuepheng's decisions.csv, confirm the two
     agree with compare_matched.py, then replace any number that changes. -->

## 3.1 Measure and comparison

For each day *d*, we measure the absolute percentage change in the Coinbase
Bitcoin price from the previous calendar day:

> move(*d*) = | P(*d*) / P(*d* − 1) − 1 | × 100.

We use the absolute value because our question concerns the size of swings, not
their direction. With signed returns, a large rise and a large fall would cancel
out.

Because FRED records prices at 5 p.m. Pacific and FOMC statements are released
at 2:00 p.m. Eastern (11:00 a.m. Pacific), the decision-day move includes the
statement, the press conference and about six hours of trading. A reaction that
continues overnight falls into the next day, which Section 4 examines.

For each scheduled decision on date *D*, we compare its move with the moves on
*D* − 7 and *D* + 7:

> gap = move(*D*) − ½ [ move(*D* − 7) + move(*D* + 7) ].

The comparison days fall on the same weekday as the decision, almost always a
Wednesday, so weekday patterns in trading cannot explain the gap. Because they
are only a week away, each meeting is compared with days in the same market
conditions. This matters because Bitcoin was far more volatile in some years of
the sample than in others. A positive gap, in percentage points, means Bitcoin
moved more on the decision day.

## 3.2 Statistical test

Each meeting serves as its own comparison, so we treat the gaps as one
observation per meeting. We test whether their mean differs from zero with a
one-sample *t*-test, which is equivalent to a paired comparison, and report a
95% confidence interval. With 79 meetings, the sample mean is approximately
normal even though daily Bitcoin moves have fat tails. Section 4 reports the
median as a check against a few extreme days. Given the observed standard
deviation of the gaps (3.52 pp), a true mean gap of about 1.12 pp would be
detected 80% of the time at the 5% level. Smaller effects cannot be
distinguished from noise in this sample.

## 3.3 Main results

Table 1 reports the results for all 79 scheduled decisions; none was excluded (Section 2). On decision days,
Bitcoin's average absolute move was 2.69%, compared with 2.90% on the matched
comparison days. The mean gap is −0.22 percentage points (95% CI: −1.00 to 0.57).
In 33 of 79 meetings (42%), the decision-day move exceeded its comparison average.

The point estimate is slightly negative, but the interval includes zero, so we
cannot distinguish decision-day moves from moves on comparable days. The
interval rules out an average increase larger than about 0.6 points, roughly a
fifth of a typical day's move, and an average decrease larger than about 1
point. Any link between scheduled Fed decisions and the size of Bitcoin's daily
moves is therefore at most modest at the daily frequency.

These results describe an association, not a causal effect. Other news on
decision days, or intraday swings that reverse before 5 p.m., could also shape
the gap.

**Table 1. Bitcoin's absolute daily moves on FOMC decision days and comparison days, 2016–2025**

| | Value |
|---|---|
| Meetings used (N) | 79 |
| Average absolute move, decision days (%) | 2.69 |
| Average absolute move, comparison days (%) | 2.90 |
| Mean gap (percentage points) | −0.22 |
| 95% confidence interval (percentage points) | −1.00 to 0.57 |
| *t*-statistic (*p*-value) | −0.54 (0.59) |

*Notes:* Moves are absolute percentage changes in the FRED Coinbase Bitcoin price
(CBBTCUSD, 5 p.m. Pacific) from the previous calendar day. Comparison days are
the same weekday seven days before and after each scheduled decision. Gap =
decision-day move minus the average of the two comparison moves. Exclusions are
reported in Section 2.
