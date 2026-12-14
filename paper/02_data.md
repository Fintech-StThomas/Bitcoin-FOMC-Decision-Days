# 2. Data and sample

<!-- Target: about 1¼ pages. Final: the matched sample is confirmed by two independently compiled calendars (data/matched_days.csv and data/decisions.csv). -->

## 2.1 Bitcoin prices

We used daily U.S. dollar prices for one bitcoin from Coinbase, retrieved
through the Federal Reserve Bank of St. Louis's FRED database on December 13,
2026 (Coinbase, n.d.-a, series CBBTCUSD). FRED records a price at 5 p.m.
Pacific standard time each day. We kept weekends because Bitcoin trades
continuously. We used the December 31, 2015 observation to calculate the
first daily change in our January 2016 through December 2025 sample.

Of 3,653 calendar days, only September 4, 2020 lacked a price. We left it
missing. The change on September 4 required that day's price, and the change
on September 5 required it as the starting price. This left 3,651 usable
daily moves.

## 2.2 Scheduled decisions and comparison days

We used the Federal Open Market Committee's published calendars and historical
records to identify the dates of scheduled policy statements (Board of
Governors of the Federal Reserve System, n.d.). We included decisions to
leave rates unchanged and excluded meeting minutes and emergency actions.
In March 2020, the Committee issued unscheduled statements on March 3 and 15
and canceled its March 17–18 meeting. This left seven scheduled decisions
in 2020 and eight in each other year.

We matched each statement with the same weekday one week earlier and one
week later. This gave us 76 sets of Wednesdays and three sets of Thursdays.
Each set required six prices, one for each date and one for the preceding
calendar day. All 79 sets had complete prices, and none of the 158 comparison
dates coincided with a scheduled or unscheduled policy decision.

## 2.3 How much Bitcoin moved

Bitcoin's median absolute daily move ranged from 0.80% in 2016 to 2.44%
in 2017. Matching nearby weekdays helps account for this variation. The
table summarizes individual days. Section 3 averages the two comparison
moves for each meeting before calculating the gap.

| Absolute daily move, 2016–2025 | Days | Median | Middle 50% | Maximum |
|---|---:|---:|---:|---:|
| All usable days | 3,651 | 1.44% | 0.58%–3.17% | 37.41% |
| Scheduled decision days | 79 | 1.60% | 0.93%–3.61% | 13.05% |
| Matched comparison days | 158 | 1.77% | 0.79%–3.77% | 20.24% |

The middle half of moves covered similar ranges in both matched groups.
A single unusually large move could still shift a meeting's benchmark.
On December 13, 2017, Bitcoin moved 5.87%. The surrounding Wednesdays saw
moves of 20.24% and 7.52%, averaging 13.88%. Even a large decision-day move
therefore produced a negative gap of 8.01 percentage points.

## 2.4 Data checks

We checked the six March 2016 example prices against FRED's published table.
Separate downloads confirmed the September 2020 gap and the prices around
the November 2024 and December 2025 decisions. We compiled the statement
calendar twice, independently, from the Federal Reserve's pages. The two
calendars agree on all 79 dates, and two separate calculations of the moves and
gaps agree on all 79 sets.
