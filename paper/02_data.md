# 2. Data and sample

<!-- Owner: Nikhil. Counts use the independent calendar. Reconcile with the team's completed decisions.csv before submission. -->

## 2.1 Bitcoin prices

We used Coinbase's daily U.S. dollar price for one bitcoin, available through
the Federal Reserve Bank of St. Louis's FRED database under the series code
CBBTCUSD (Coinbase, n.d.). We downloaded the series on December 13, 2026.
FRED reports a daily observation at 5 p.m. Pacific standard time, including
weekends. This gives us a consistent daily measurement for a market that
trades around the clock. The download date and file fingerprint appear in
the project's download log. The README explains how to retrieve the prices
directly from FRED.

Our sample covers January 1, 2016 through December 31, 2025. We also used the
December 31, 2015 price to calculate the first daily change. Of 3,653 calendar
days in the sample, 3,652 had a reported price. The only gap occurred on
September 4, 2020. We left that observation missing. Calculating a daily move
requires two consecutive prices, so we lost the returns for both September 4
and September 5. That left 3,651 daily moves.

## 2.2 Decision dates

We identified scheduled Federal Open Market Committee (FOMC) policy
statements using the meeting calendars and historical records of the Board
of Governors of the Federal Reserve System (n.d.). For meetings that lasted
two days, we used the day the Committee released its statement. We included
decisions to hold interest rates steady because the statement can still
change expectations about future policy. We excluded releases of meeting
minutes and unscheduled policy actions from the decision sample.

March 2020 required particular care. The Committee issued unscheduled
statements on March 3 and March 15 and canceled its March 17–18 meeting.
Counting March 18 would have assigned a decision to a day when the scheduled
meeting never took place. We identified seven scheduled decisions in 2020
and eight in each of the other nine years.

## 2.3 Matching and exclusions

We matched each decision with the same weekday seven days earlier and seven
days later. Of the 79 decisions, 76 fell on Wednesdays. The other three fell
on Thursdays in November 2018, 2020 and 2024. We matched those three with
Thursdays as well.

Each set required six prices, one for each of the three dates and one for
each preceding calendar day. We also checked both comparison dates against
scheduled and unscheduled Fed decisions. The September 2020 gap fell outside
all matched sets. All 158 comparison dates were distinct.

| Sample selection, 2016–2025 | Meetings |
|---|---:|
| Scheduled policy statements | 79 |
| Excluded for missing prices | 0 |
| Excluded for a conflicting Fed decision | 0 |
| **Final matched sample** | **79** |

## 2.4 How much Bitcoin typically moved

The median absolute daily move across the full decade was 1.44%. The annual
median ranged from 0.80% in 2016 to 2.44% in 2017. A 2% move would have
exceeded the typical daily move in 2016 but fallen below it in 2017. This
variation motivated our choice of nearby weekdays as a benchmark. Other
news can still affect any of the three dates.

## 2.5 Checks against the source

We checked the six prices for the March 16, 2016 decision and its comparison
days against FRED's published table. The absolute moves were 0.39% on March 9,
0.16% on March 16 and 0.21% on March 23. Separate downloads confirmed the
September 2020 gap and the prices around the November 7, 2024 and December 10,
2025 decisions. We also compared the full study period with our earlier
download and found the same prices and missing date throughout.
