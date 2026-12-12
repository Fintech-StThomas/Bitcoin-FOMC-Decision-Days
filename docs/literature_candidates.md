# Literature: replacing "Yang and Wang (2026)"

*Compiled 2026-12-12 with AI help (Claude). Every entry was found and its
bibliographic details confirmed through web search, but **no one on the team has
read these papers yet**. Before citing a paper, open it and check that it says
what the summary below claims. Summaries are in our own words, not quotes.*

## Status of the blueprint's three papers

| Paper in blueprint | Status |
|---|---|
| Pyo and Lee (2020) | **Confirmed.** Finance Research Letters, vol. 37. |
| Benigno and Rosa (2023) | **Confirmed.** NY Fed Staff Report no. 1052, Feb 2023. |
| Yang and Wang (2026) | **Not found** in any search. Replace it, or find the actual paper and its source. |

## Candidates

### 1. Corbet, Larkin, Lucey, Meegan & Yarovaya (2020): recommended replacement
"Cryptocurrency reaction to FOMC announcements: Evidence of heterogeneity based on
blockchain stack position." *Journal of Financial Stability*, 46, 100706.
https://doi.org/10.1016/j.jfs.2019.100706
(Open version: https://eprints.soton.ac.uk/436932/)

- **What it does:** examines how many digital assets respond to U.S. rate and
  quantitative-easing announcements, focusing on **volatility** spillovers
  (GARCH models). It groups assets as currencies, protocols or dApps and finds
  that currency-type assets like Bitcoin respond differently after announcements.
- **Why it fits:** it is the closest published paper to our question, because it
  studies the size and volatility of moves rather than their direction. It is
  also the paper Benigno and Rosa cite next to Pyo and Lee.
- **Contrast with us:** GARCH volatility models and an earlier, shorter sample,
  vs. our simple same-weekday comparison over 2016–2025.

### 2. Lucca & Moench (2015): background for the hypothesis
"The Pre-FOMC Announcement Drift." *Journal of Finance*, 70(1), 329–371.
https://doi.org/10.1111/jofi.12196
(Open version: NY Fed Staff Report 512)

- **What it does:** documents that U.S. stocks earn unusually large returns in the
  24 hours *before* scheduled FOMC announcements.
- **Why it fits:** it is the standard reference that FOMC days are special for
  risky assets, which supports our hypothesis. It also raises a design point we
  should discuss: if markets move in anticipation, the **week-before** comparison
  day is not affected (it is 7 days out), but a pre-announcement drift on the
  decision day itself would be captured in our move.
- **Contrast with us:** equities and a signed return, vs. Bitcoin and absolute moves.

### 3. Kroner, Mohammed & Vega (2026): recent, but verify the source first
"How Do Cryptocurrencies Price Economic News?" Federal Reserve Board, March 2026.

- **What it reportedly does:** uses intraday data from 2015 to 2025 and finds
  that crypto prices react to economic news within about 30 minutes, behave more
  like stocks than currencies, and have become **more sensitive since 2021**.
- **Why it fits:** it disagrees with Benigno and Rosa, which gives our
  introduction a clear framing: the evidence is mixed, and our long daily sample
  adds to it. It would also motivate a pre/post-2021 sample split as a further
  check.
- **Caution:** we found this paper only through a secondary summary
  (rwatimes.substack.com). Locate the original (likely a FEDS working paper on
  federalreserve.gov) before citing it. If it can't be found, drop it.

## How the three core papers compare with our design

| | Pyo & Lee (2020) | Benigno & Rosa (2023) | Corbet et al. (2020) | **Our study** |
|---|---|---|---|---|
| Data frequency | Daily | Intraday (30-min window) | Daily, GARCH volatility | Daily (5 p.m. PT) |
| What is measured | Returns, dummy variables | Response to news surprises | Volatility spillovers | Absolute move vs. same weekday ±7 days |
| Main finding (to verify) | Tests FOMC and macro announcements | Bitcoin largely unresponsive except to CPI | Currency-type assets respond differently | — |
| Sample | Check (ends by 2019) | 2017–2022 | Check (ends by 2019) | 2016–2025 |

## Suggested plan for Yuepheng
1. Read Corbet et al. (2020) and use it as the third core paper.
2. Use Lucca & Moench (2015) in the hypothesis paragraph.
3. Try to locate Kroner, Mohammed & Vega (2026). If found and read, it is a strong
   fourth citation.
4. Log the "Yang and Wang" episode in `docs/ai_use_log.md` as an AI suggestion
   we could not verify.
