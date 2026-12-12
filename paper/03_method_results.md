# 3. Empirical method and main results

<!-- Owner: Cole. Target: about 1¼ pages (~600 words, excluding Table 1).
     Bracketed items [ ] come from the final run of fomc_gap_analysis.py.
     Do not type numbers by hand. Copy them from output/table1_*.csv. -->

## 3.1 Measuring the size of a daily move

Our question concerns how large Bitcoin's price moves are on Fed decision days,
regardless of direction. For each calendar day *d*, we measure the absolute
percentage change in the Coinbase Bitcoin price from the previous calendar day:

> move(*d*) = | P(*d*) / P(*d* − 1) − 1 | × 100

where P(*d*) is the FRED-reported Coinbase price for day *d*. Because Bitcoin
trades every day, the previous calendar day is always a trading day, and weekends
are kept. We use the absolute value because an investor who cares about risk is
exposed to a large drop as much as to a large rise. A signed return would let up
and down moves cancel and could hide a real increase in the size of moves.

FRED records each daily price as of 5 p.m. Pacific time. FOMC policy statements
are released at 2:00 p.m. Eastern time (11:00 a.m. Pacific), so the decision-day
move covers the statement, the press conference that follows, and roughly six
hours of trading afterward. Any reaction that continues overnight falls into the
next day's move. Section 4 tests whether including that next day changes the
conclusion.

## 3.2 The comparison: same weekday, one week before and after

For each scheduled decision on date *D*, we compare the decision-day move with
the moves on *D* − 7 and *D* + 7. Each of these comparison days falls on the same
weekday as the decision, which is almost always a Wednesday. The comparison has
two advantages:

1. **Same weekday.** Bitcoin trading activity varies across the week,
   especially between weekdays and weekends. Matching the weekday ensures that
   any difference we find comes from the decision, not from the day of the week.
2. **Close in time.** Bitcoin volatility changed a lot between 2016 and 2025.
   Using days one week away means each decision is compared with days in the
   same market conditions, so a calm 2016 meeting is not set against a
   turbulent 2021 one.

For each meeting *i*, the gap is

> gap*ᵢ* = move(*Dᵢ*) − ½ [ move(*Dᵢ* − 7) + move(*Dᵢ* + 7) ]

measured in percentage points. A positive gap means Bitcoin moved more on the
decision day than on a typical nearby day of the same weekday.

**Exclusions.** A meeting's set of six prices (each of the three days plus its
prior day) is dropped if any price is missing or if either comparison day is
itself a Fed policy decision, scheduled or unscheduled. Missing prices are never
filled in. Section 2 reports every exclusion and its reason.

## 3.3 Testing whether the gap differs from zero

Because each meeting serves as its own comparison, we treat the gaps as one
observation per meeting and test whether their mean differs from zero with a
one-sample *t*-test. This is equivalent to a paired comparison of decision-day
moves with comparison-day moves. We report the mean gap with a 95% confidence
interval. If the interval includes zero, we describe the evidence as
inconclusive rather than as proof of no effect.

The *t*-interval assumes the meeting gaps are independent and that their mean is
approximately normally distributed. With [N] meetings, the second assumption is
reasonable even though daily Bitcoin moves have fat tails. Because a few extreme
days could still pull the mean, Section 4 also reports the median gap.

**What the sample can detect.** Given the observed standard deviation of the
gaps ([SD] pp) and [N] meetings, a true mean gap would need to be about [MDE] pp
for this test to detect it 80% of the time at the 5% level. Smaller differences
may exist but cannot be distinguished from noise with ten years of meetings.

## 3.4 Main results

Table 1 summarizes the result. Of [total] scheduled decisions between January
2016 and December 2025, [excluded] were dropped, leaving [N].

On decision days, Bitcoin's average absolute move was [dec]%, compared with
[comp]% on the same weekday one week before and after. The mean gap is [gap]
percentage points (95% CI: [lo] to [hi]; *t* = [t], *p* = [p]). In [share]% of
meetings, the decision-day move was larger than its comparison average.

*If the interval excludes zero:* Bitcoin moved [more/less] on Fed decision
days by about [gap] percentage points, roughly [gap/comp × 100]% of a typical
day's move. This difference is [economically small/meaningful] for an investor
because [...].

*If the interval includes zero:* We cannot distinguish decision-day moves from
moves on comparable days. The interval rules out a true difference larger than
[max(|lo|, |hi|)] percentage points in either direction, so any effect of the
decision day on the size of Bitcoin's moves is at most modest at the daily
frequency.

In either case, these results describe an association. Other news released on
decision days, or price swings that reversed before the 5 p.m. reading, could
also shape the gap. Section 4 discusses both.

---

**Table 1. Bitcoin's absolute daily moves on FOMC decision days and comparison days, 2016–2025**

| | Value |
|---|---|
| Scheduled decisions in period | [total] |
| Excluded (see Section 2) | [excluded] |
| Meetings used (N) | [N] |
| Average absolute move, decision days (%) | [dec] |
| Average absolute move, comparison days (%) | [comp] |
| Mean gap (percentage points) | [gap] |
| 95% confidence interval (percentage points) | [lo] to [hi] |
| *t*-statistic (*p*-value) | [t] ([p]) |

*Notes:* Moves are absolute percentage changes in the FRED Coinbase Bitcoin
price (CBBTCUSD, observed at 5 p.m. Pacific) from the previous calendar day.
Comparison days are the same weekday seven days before and after each decision.
The gap is the decision-day move minus the average of the two comparison moves.
The confidence interval is from a one-sample *t*-test across meetings.
