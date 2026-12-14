# Q&A prep: method and main results

Short answers to the questions most likely to come up. Learn the reasoning
rather than memorizing the words. After the real run, replace the bracketed
items with real numbers.

---

**Why use the absolute move instead of the return?**
Our question is about the *size* of swings, which is a risk question. With
signed returns, a +3% day and a −3% day average to zero and would hide a real
increase in volatility. The absolute value counts both as a 3-point move.

**Why compare with the same weekday one week before and after?**
Two reasons. Matching the weekday ensures the difference doesn't come from the
day of the week. Staying within a week ensures each decision is compared with
days in the same market conditions, which matters because Bitcoin was far more
volatile in some years (2017, 2021) than others. Using both a before and an
after day means a trend in volatility around the meeting doesn't push the
comparison in one direction.

**Why not compare with all non-FOMC days?**
Pooling all other days would mix calm and turbulent periods and give each
meeting a poorly matched benchmark. Our design pairs each meeting with its own
nearby days. The ±14-day check (`--offset 14`) shows whether the choice of
comparison days matters.

**Why a t-test when Bitcoin returns have fat tails?**
We test the *average of 79 meeting gaps*, not individual daily returns. With
about 80 observations, the average is close to normally distributed even if the
gaps are not. Because a few extreme days could still pull the mean, Section 4
reports the median as well. If the two tell different stories, we say so.

**Are the meetings independent?**
They are about six weeks apart, and each gap uses only days within a week of its
meeting, so no prices are shared between meetings. Volatility does cluster over
time, but taking the difference within each meeting removes most of that.

**Why not run a regression with controls?**
For one comparison, a regression of absolute moves on an FOMC-day indicator with
matched comparison days gives essentially the same answer as our paired t-test.
The paired design already controls for weekday and the volatility level at the
time. We chose the simplest method that answers the question and that we can
trace by hand.

**Does the daily price capture the announcement?**
Yes. The statement comes out at 2:00 p.m. Eastern (11:00 a.m. Pacific), and FRED
records the price at 5 p.m. Pacific, so the decision-day move includes the
statement, the press conference and about six hours of trading. (Before 2019 the
Fed held a press conference only after every other meeting, so 12 of our 79
decision days had none; from 2019 every meeting had one.) A reaction that
continues overnight lands in the next day, which is why we run the two-day check
(`--window 2`).

**Why only scheduled meetings?**
Scheduled dates are known in advance, so they aren't chosen in response to that
day's market conditions. Emergency cuts, like those in March 2020, happen
*because* markets are already in turmoil, so including them would mix the
Fed's effect with the crisis that prompted it.

**Why include meetings where rates were held steady?**
A hold still comes with a statement, projections at some meetings, and a press
conference, all of which can change expectations. Many of the meetings in our
sample were holds, so dropping them would also shrink the sample a lot.

**Can you say the Fed *caused* bigger moves?**
No. We show an association. Other news can land on decision days, and a
comparison day could coincide with a CPI release or a crypto-specific event. We
discuss this as a limitation. CPI fell on 7 of 79 decision days and 13 of 158
comparison days, a similar share, and jobs reports (usually released on Fridays) never
fell on either.

**What if your interval includes zero?**
Then we can't tell decision days apart from comparable days *at the daily
frequency*. The interval still tells us something: it rules out average gaps
larger than about 0.6 points and average decreases larger than about 1 point.
With 79 meetings, a true gap would need to be about 1.1 points for us to detect it reliably.

**Why FRED's Coinbase price instead of another exchange?**
It's free, documented, covers the whole sample, and has a stated observation
time, so anyone can reproduce our numbers. Prices on major exchanges track each
other closely, but using a single exchange is a limitation worth naming.

**Walk us through one number in Table 1.**
Run `python fomc_gap_analysis.py --prices data/CBBTCUSD.csv --decisions data/decisions.csv --show 2016-03-16`.
It shows the six FRED prices, the three moves (0.39%, 0.16%, 0.21%) and the gap
(−0.14 points). The mean gap in Table 1 is the average of 79 such gaps.

**What did AI do in your part, and what did you check?**
AI drafted the analysis script and the method section. We verified the script
against the hand-calculated March 2016 example, checked a two-day-window meeting
by hand, and replaced a placeholder standard deviation with the real one. [Add
your own example.]

**Other studies find Bitcoin reacts to Fed announcements. Doesn't your result contradict them?**
No. They measure volatility in the first 30 to 90 minutes; we measure the move over
the whole day. Section 4.3 repeats our comparison with one-minute Coinbase prices:
volatility from 1:50 to 2:30 p.m. Eastern is higher on decision days (gap 0.39 points,
95% CI 0.18 to 0.60, at 55 of 79 meetings), while full-day volatility is not clearly
higher. In a 10:00 a.m. placebo window decision days are actually calmer, so decision
days are quieter before the statement and busier just after it. The rise shows up
since 2021 (38 of 40 meetings) and not in 2016–2020, but that split was not planned,
so we lead with the full-sample result.
