# Slide: data and sample (2:00–4:00)

## How we matched 79 Fed decisions to 158 ordinary weekdays

![Each dot pairs a Fed-day move with the average of its two comparison moves. Thirty-three dots sit above the diagonal and 46 below.](matched_moves.png)

Source: Coinbase Bitcoin via [FRED](https://fred.stlouisfed.org/series/CBBTCUSD), [Federal Reserve calendars](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) and [historical records](https://www.federalreserve.gov/monetarypolicy/fomc_historical.htm), 2016–2025. Chart data are in [matched_days.csv](../data/matched_days.csv).

## Speaking notes

We started with a practical question. What counts as an ordinary day for Bitcoin?
A two percent swing was bigger than the typical daily move in 2016, but smaller
than the typical move just a year later. Using one average for the whole decade
would miss that difference.

We pulled daily Bitcoin prices from Coinbase through FRED. For each scheduled
Fed announcement, we looked at how much Bitcoin moved from the previous day's
price. A three percent rise counts the same as a three percent drop. Then we
took the same weekday a week earlier and a week later and averaged those two
moves.

Every dot here represents one decision. The horizontal axis shows that
comparison average. The vertical axis shows what happened on the Fed day.
The dashed line is where the two would be equal.

Look at the high dot marked April 29, 2020. Bitcoin moved just over 13 percent
that day. The two nearby Wednesdays averaged about 2.7 percent. But plenty
of dots sit below the line too. On those days, Bitcoin moved less than its
comparison average.

We checked the calendar carefully, including the canceled March 2020 meeting.
We also checked all six prices needed for every dot. The one missing price in
the decade fell outside those sets, so we could use all 79 decisions.

Next we'll show how the differences average out and how much uncertainty
there is around that estimate.

## Before presenting

Done: the 79 dates were confirmed against a second, independently compiled
calendar (`data/decisions.csv`). If the sample ever changes, update the slide
and Section 2 together. Plot comparison_avg_pct horizontally
and decision_move_pct vertically. The April 29 example uses April 22 and May 6.
