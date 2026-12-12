# Cole's slide (4:00–6:00): method and main result

You have **2 minutes** for **one slide**. Speaking pace is about 130–150 words per
minute, so the notes below are roughly 260 words. Bracketed numbers come from
the final Table 1.

## What goes on the slide

**Title:** Did Bitcoin move more on Fed decision days?

**Left half: the comparison (simple diagram)**
```
  Wed, week before        Fed decision (Wed)        Wed, week after
     move = a%      vs.        move = d%        vs.     move = b%

              gap = d − (a + b) / 2     (one gap per meeting)
```

**Right half: Table 1, key rows only**

| | |
|---|---|
| Meetings (N) | [N] |
| Avg. move, decision days | [dec]% |
| Avg. move, comparison days | [comp]% |
| **Mean gap** | **[gap] pp** |
| **95% interval** | **[lo] to [hi] pp** |

**Bottom line (one sentence, large font):**
"[On average, Bitcoin moved X points more on decision days] / [We can't tell decision days apart from comparable days]."

Keep everything else (t-statistic, p-value, detectable gap) in your notes for Q&A.

## Speaking notes (~2 minutes)

**(0:00–0:40) The method.**
"Nikhil showed you the data. Here's how we compare. For each Fed decision, we
take Bitcoin's absolute daily move: how big the swing was, up or down. We
compare it with the moves on the same weekday one week before and one week
after. Same weekday, so day-of-week patterns don't matter. One week away, so a
calm 2016 meeting is compared with calm 2016 days, not with 2021."

**(0:40–1:00) The test.**
"Each meeting gives us one gap: the decision-day move minus the average of its
two comparison days. A positive gap means a bigger move on decision day. We
average the [N] gaps and put a 95% confidence interval around that average."

**(1:00–1:45) The result.**
"On decision days, Bitcoin moved [dec]% on average, versus [comp]% on comparison
days. That's a gap of [gap] points, with an interval from [lo] to [hi].
[Either:] Because the interval excludes zero, decision days do show [larger]
moves, about [X]% more than a typical day.
[Or:] Because the interval includes zero, we can't distinguish decision days
from comparable days, and we can rule out gaps larger than about [Y] points."

**(1:45–2:00) Hand-off.**
"That's our main estimate. Jacob will show whether it holds up when we change
the window and look at the median."

## Rehearsal checklist
- [ ] Time yourself twice. Cut words, not speed, if you run over.
- [ ] Every number on the slide matches the paper's Table 1.
- [ ] Be ready to run `--show 2016-03-16` if asked to trace a number to raw prices.
- [ ] Review `docs/qa_prep_cole.md`.
