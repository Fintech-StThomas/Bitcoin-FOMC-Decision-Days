# Web research: literature, Fed/FRED facts, macro release dates, Oefele (2025)

*Compiled 2026-12-14 with AI help (Claude), using live web access (curl) from the
project container. **Each item must be read by a team member before it is cited.**
For every claim, the source URL and what was actually opened are listed. "Abstract
only" means only the abstract was read, so nothing beyond the abstract should be
attributed to that paper. Summaries are in our own words.*

This file adds to `docs/literature_candidates.md`. It does not repeat Pyo and Lee (2020),
Benigno and Rosa (2023), Corbet et al. (2020, JFS) or Lucca and Moench (2015).

---

## A. Literature

### A1. Kroner, Mohammed and Vega (2026): **found**, it is an SSRN working paper
- **Citation:** Kroner, T. N., Mohammed, I., & Vega, C. (2026). *How do cryptocurrencies
  price economic news?* SSRN Working Paper. https://doi.org/10.2139/ssrn.6447644
  (SSRN page: https://www.ssrn.com/abstract=6447644). Crossref lists the posting date as March 31, 2026.
  OpenAlex lists all three authors at the Federal Reserve Board of Governors.
- **Where it is not:** it does not appear in the FEDS 2025 or 2026 lists
  (https://www.federalreserve.gov/econres/feds/2026.htm, .../2025.htm), the IFDP 2026 list,
  the 2026 FEDS Notes index, or the Fed staff pages of Kroner and Vega (all opened
  2026-12-14). So "Fed Board working paper" is not accurate. Cite it as an SSRN working paper.
- **Access:** the SSRN page returned a Cloudflare bot check (HTTP 403, "Just a moment...").
  We did not try to get around it. The abstract was read from the Crossref record
  (https://api.crossref.org/works/10.2139/ssrn.6447644). **Abstract only.** Not peer-reviewed.
- **What the abstract says:** using new intraday data on crypto markets around U.S.
  monetary policy, inflation and jobs announcements, (1) volatility, volume and bid-ask
  spreads jump at the announcement and stay high for up to about 30 minutes compared with
  similar non-announcement intervals. (2) Surprises that raise yields or signal "risk-off"
  lower crypto prices. (3) The size and sign of reactions change over time and look more like
  U.S. stocks than like currencies or commodities. (4) Order-flow price impact is consistent
  with more institutional participation.
- **"More sensitive since 2021":** this is **not in the abstract**. The abstract says only
  "time-varying" reactions and a possible strengthening of monetary transmission "in recent
  years". The 2015–2025 sample and the "since 2021" claim come only from the secondary summary
  noted in `literature_candidates.md`. Do not repeat them unless someone reads the full paper
  (for example by opening SSRN in a normal browser).
- **Relevance:** it supports the idea that announcement *volatility* exists, but within
  30 minutes. A daily 5 p.m. PT close-to-close move can dilute this.

### A2. Karau (2023): closest design to ours, at intraday frequency
- **Citation:** Karau, S. (2023). Monetary policy and Bitcoin. *Journal of International
  Money and Finance*, 137, 102880. https://doi.org/10.1016/j.jimonfin.2023.102880.
  Peer-reviewed. Open working-paper version: Deutsche Bundesbank Discussion Paper 41/2021,
  https://www.econstor.eu/bitstream/10419/247679/1/1779881703.pdf (opened. The published
  JIMF version was **not** opened).
- **Sample / frequency / measure (full text of DP, pp. 4–5 and footnotes 6–7):** January 2014
  to June 2021. Realized volatility from 5-minute Bitcoin returns (USD and EUR) in narrow
  windows around FOMC and ECB announcements. FOMC window: 10 min before to 20 min after the
  statement, or to 60 min after the press conference begins when there is one. The comparison
  is the same time windows on days without monetary news. The most volatile decile of days is
  dropped.
- **Finding (full text, DP p. 5):** the distribution of Bitcoin volatility is shifted up in
  announcement windows for both the Fed and the ECB. The t-tests of equal means reject at
  p < 0.01. Trading volume is also higher (footnote 10). The rest of the paper (proxy VAR)
  finds that Fed tightening *raises* Bitcoin prices (abstract of SSRN 3949549, read via Crossref).
- **Relevance:** our design asks the same question as Karau's Figure 1 (announcement vs. comparable
  non-announcement periods), but with daily data. It is a good contrast for Section 1 or 4.

### A3. Vidal-Tomás and Ibañez (2018): event study, daily data
- **Citation:** Vidal-Tomás, D., & Ibañez, A. (2018). Semi-strong efficiency of Bitcoin.
  *Finance Research Letters*, 27, 259–265. https://doi.org/10.1016/j.frl.2018.03.013.
  Peer-reviewed. Accepted manuscript (open): https://roderic.uv.es/server/api/core/bitstreams/3cc3da57-45a7-4fe2-828a-a0da65294819/content
  (item page https://hdl.handle.net/10550/92331). Opened.
- **Sample / measure (full text, data section):** daily log returns, Bitstamp from 13 Sep
  2011 to 17 Dec 2017 and Mt.Gox from 2011 to Feb 2014. AR-CGARCH-M event study with abnormal
  returns on the event day and a (−1,+1) window. The monetary events are the main policy actions
  of the Fed, ECB, BoJ and BoE, coded as expansionary (positive) or contractionary (negative).
  Event dummies also enter the variance equation (footnote 7).
- **Finding (abstract and Table 4):** Bitcoin reacts to its own news (for example hacks and regulation)
  but not to monetary-policy news on the larger Bitstamp market. In Table 4, negative monetary events are significant for the older Mt.Gox market. The authors read this as
  Bitcoin being disconnected from central-bank actions.
- **Relevance:** an older daily study with a null result, consistent with our inconclusive gap.

### A4. Lyócsa, Molnár, Plíhal and Širaňová (2020): volatility, scheduled macro news
- **Citation:** Lyócsa, Š., Molnár, P., Plíhal, T., & Širaňová, M. (2020). Impact of
  macroeconomic news, regulation and hacking exchange markets on the volatility of bitcoin.
  *Journal of Economic Dynamics and Control*, 119, 103980. https://doi.org/10.1016/j.jedc.2020.103980.
  Peer-reviewed, open access (hybrid) at ScienceDirect, but ScienceDirect returned HTTP 403 to
  our script. The Norwegian repository record (https://hdl.handle.net/11250/3040628, via the
  NVA API) gave the abstract, and its file download was refused (403).
- **Abstract only:** volatility is measured as realized variance and its jump component.
  Bitcoin volatility reacts most to regulation news and exchange hacks. It is **not**
  affected by most scheduled U.S. macro announcements, **including monetary policy
  announcements**, but it does react to forward-looking indicators such as consumer confidence.
  Sample period and frequency were not checked (they are not in the abstract).
- **Relevance:** this is the most direct published evidence on *volatility* (size of moves) and FOMC days, and
  it agrees with our null.

### A5. Ben Omrane, Dabbou, Saadi, Savaser and Sebai (2025): newer intraday volatility evidence
- **Citation:** Ben Omrane, W., Dabbou, H., Saadi, S., Savaser, T., & Sebai, S. (2025).
  Exploring volatility reactions in cryptocurrency markets using intraday macroeconomic news
  analysis. *International Review of Economics & Finance*, 103, 104509.
  https://doi.org/10.1016/j.iref.2025.104509. Peer-reviewed, gold OA (listed in DOAJ; licence not checked),
  but ScienceDirect redirected or blocked the script. The abstract was read from the DOAJ API
  (https://doaj.org/api/search/articles/doi:10.1016%2Fj.iref.2025.104509).
- **Abstract only:** 5-minute Bitcoin and Ethereum data, 2016–2023, with U.S., German and
  Japanese releases. Volatility reacts to some news categories, often *before* the release.
  U.S. monetary policy news moves volatility in every phase, more strongly during the pandemic.
  Ethereum is more sensitive than Bitcoin.
- **Relevance:** a recent paper that disagrees with A3 and A4. It suggests that time variation (pandemic period)
  matters, which supports a pre/post-2020 split.

### A6. Mužić and Gržeta (2022): daily data, CPI and jobs, no FOMC
- **Citation:** Mužić, I., & Gržeta, I. (2022). Expectations of macroeconomic news
  announcements: Bitcoin vs. traditional assets. *Risks*, 10(6), 123.
  https://doi.org/10.3390/risks10060123. Peer-reviewed, open: https://www.mdpi.com/2227-9091/10/6/123/pdf (opened).
- **Sample (full text, p. 4):** daily data, 1 Jan 2015 to 29 Nov 2021. Seven U.S. releases
  (non-farm payrolls, retail sales, inflation, core inflation, durable goods, personal spending,
  personal income). FOMC is not included. Returns, volatility and volume are compared with gold,
  the S&P 500 and Treasuries.
- **Finding (abstract, p. 1):** Bitcoin moves in the expected direction on announcement days,
  similar to 2-year Treasuries. Its volume does not change. Negative announcements have stronger
  effects on returns, and Bitcoin returns are more volatile after positive announcements.
- **Relevance:** daily-frequency evidence that CPI and jobs days can matter. This is a reason to check
  whether our comparison days coincide with these releases (see B4).

### A7. Kroner (2025): context for "markets became more sensitive after 2021" (not crypto)
- **Citation:** Kroner, T. N. (2025). *How markets process macro news: The importance of
  investor attention.* FEDS 2025-022, Federal Reserve Board. https://doi.org/10.17016/FEDS.2025.022.
  Working paper. The abstract was read on https://www.federalreserve.gov/econres/feds/2025.htm.
- **Abstract only:** in intraday data, reactions of bond yields, inflation expectations and other
  asset prices to CPI surprises rose sharply during the 2021–2023 inflation surge, while reactions
  to other releases changed little. The author links this to investor attention.
- **Relevance:** this is a citable Fed source for heightened sensitivity *to CPI* in 2021–2023. It
  does not cover crypto.

### A8. Corbet, Larkin, Lucey, Meegan and Yarovaya (2020, EJF): optional
- Corbet, S., et al. (2020). The impact of macroeconomic news on Bitcoin returns. *European
  Journal of Finance*, 26(14). https://doi.org/10.1080/1351847X.2020.1737168. Preprint opened:
  https://doras.dcu.ie/25037/ (PDF). **Preprint abstract only:** news *sentiment* after
  unemployment and durable-goods releases is related to Bitcoin returns, while GDP and CPI news is not.
  This is less relevant because it measures sentiment, not FOMC.

Not used (seen only in search results, not read): Buthelezi (2024, *American Economist*,
monthly data); Ben Omrane et al. (2021, *Annals of OR*, jumps); Falay (2024, *J. Math. Finance*).
Pyo and Lee (2020) is still closed access (OpenAlex: `oa_status: closed`).

---

## B. Facts for the paper

### B1. Press conferences: quarterly until 2018, every meeting from January 2019
- Powell, June 13, 2018 press conference transcript, p. 2: the Chair will hold a press
  conference "after every one of our scheduled FOMC meetings ... beginning in January" (2019).
  Source opened: https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20180613.pdf
- Before this, press conferences followed the quarterly meetings that had economic projections. The
  March 24, 2011 press release introduced briefings "four times per year":
  https://www.federalreserve.gov/newsevents/pressreleases/monetary20110324a.htm (opened).
- Press-conference pages listed on https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
  and the historical pages (fomchistorical2016/2017/2018/2020.htm), all opened. Matched against our
  79 dates in `data/decisions.csv`:
  - **2016–2018 with press conference (12):** 2016-03-16, 06-15, 09-21, 12-14; 2017-03-15,
    06-14, 09-20, 12-13; 2018-03-21, 06-13, 09-26, 12-19.
  - **2016–2018 without (12):** 2016-01-27, 04-27, 07-27, 11-02; 2017-02-01, 05-03, 07-26,
    11-01; 2018-01-31, 05-02, 08-01, 11-08.
  - **2019–2025:** all 55 scheduled meetings had a press conference.
  - So **67 of 79** decision days had a press conference and 12 did not.

### B2. FRED CBBTCUSD observation time and notes
- Series page https://fred.stlouisfed.org/series/CBBTCUSD (opened 2026-12-14): Source Coinbase.
  Release "Coinbase Cryptocurrencies". Units U.S. dollars, not seasonally adjusted. Frequency
  "Daily, 7-Day". Notes: **"All data is as of 5 PM PST."** followed by "Copyright, 2018,
  Coinbase. Reproduction of Coinbase data in any form is prohibited except with the prior
  written permission of Coinbase."
- Implications: (i) 5 p.m. PST is 8 p.m. ET in winter. FRED does not say whether summer
  observations are 5 p.m. PDT, so the timestamp is either 8 or 9 p.m. EDT. In both cases the 2:00 p.m.
  ET statement and the press conference fall inside the decision day's move. (ii) The copyright
  note supports the team's choice not to commit `CBBTCUSD.csv`.

### B3. FOMC statement release time
- All **79** scheduled statements in our sample state "For release at 2:00 p.m." (56 EDT,
  23 EST). This was checked by opening each press release
  `https://www.federalreserve.gov/newsevents/pressreleases/monetaryYYYYMMDDa.htm`.
  Unscheduled actions were at other times: 2019-10-11 at 11:00 a.m., 2020-03-03 at 10:00 a.m.,
  2020-03-15 at 5:00 p.m.
- When 2:00 p.m. began: press release of March 13, 2013. From then on, statements for all regularly
  scheduled meetings are released at 2 p.m. ET, and press conferences start at about 2:30 p.m.
  https://www.federalreserve.gov/newsevents/pressreleases/monetary20130313a.htm (opened).
  Before that, statements came out at about 12:30 p.m. on press-conference days (2011 release above).
  So there was **no timing change during 2016–2025**.

### B4. CPI and Employment Situation release dates → `data/macro_releases.csv`
- **BLS blocked** our requests (HTTP 403 "Access Denied" on https://www.bls.gov/bls/news-release/cpi.htm).
  FRED's release calendar only goes back to 2025 ("The first year that releases are available is 2025",
  https://fred.stlouisfed.org/releases/calendar?rid=10).
- Instead we used **ALFRED vintage dates**, the dates on which new data appeared, from the
  download forms https://alfred.stlouisfed.org/series/downloaddata?seid=CPIAUCNS (CPI, not
  seasonally adjusted) and ...?seid=PAYNSA (payrolls, not seasonally adjusted). We used the NSA series
  because the SA series have extra vintages for revisions only: CPIAUCSL has an extra vintage each
  February (seasonal factors), PAYEMS has one on 2020-05-11, and UNRATE has one on 2024-01-10.
- **Coverage: full 2016–2025.** There are 119 CPI dates and 119 jobs dates (12 per year, 11 in 2025). In 2025,
  the government shutdown moved the September CPI release to 2025-10-24 and the next one to 2025-12-18,
  and the September and November jobs reports came out on 2025-11-20 and 2025-12-16. Jobs dates are Fridays
  except 2020-07-02, 2025-07-03, 2025-11-20 and 2025-12-16.
- **Caveat:** these are ALFRED vintage dates, not the BLS schedule itself. A team member should
  spot-check a few against BLS archive pages in a normal browser.
- **Overlap with our sample (computed from the CSV and `data/decisions.csv`, comparison = ±7 days):**
  - **7 of 79 decision days are CPI days** (2016-03-16, 2017-03-15, 2017-06-14, 2017-12-13,
    2019-12-11, 2020-06-10, 2024-06-12).
  - **13 of 158 comparison days are CPI days** (8.2%, vs. 8.9% for decision days).
  - No decision or comparison day is a jobs-report day (jobs reports come out on Fridays).
  - For the two-day window, the day after the decision is a CPI day for 2016-06-15 and 2016-12-14, and a
    jobs day for the Thursday decision 2020-11-05 (jobs report 2020-11-06).

---

## C. Oefele (2025), the model paper
- Oefele, N. (2025). One year of bitcoin spot ETPs: A brief market and fund flow analysis.
  *Economics Letters*, 250, 112304. https://doi.org/10.1016/j.econlet.2025.112304. Author
  affiliation (OpenAlex): University of Western Australia. Cover date April 2025 (Elsevier API metadata).
- **Open access: yes, CC BY 4.0** (Elsevier API metadata: `openaccessArticle true`, licence
  creativecommons.org/licenses/by/4.0, funded by CAUL). An SSRN version also exists: https://doi.org/10.2139/ssrn.5114273.
- **Blocked:** the ScienceDirect article and PDF pages returned HTTP 403 to our script. The
  Elsevier API returned only metadata without a key, SSRN showed a bot check, and the UWA
  repository returned 403. Semantic Scholar lists **10 references** and no abstract. **We could not
  read the section list, length or how the main table and figure are presented.** A team member should open
  https://www.sciencedirect.com/science/article/pii/S0165176525001417 in a browser (it is free).
  Write down the section headings, page count and the layout of the main table and figure, and add them here.

---

## How this could help the paper
1. **Section 1 citations:** Karau (2023) for intraday evidence that Fed announcements raise
   Bitcoin volatility relative to comparable windows, and Lyócsa et al. (2020) and Vidal-Tomás and
   Ibañez (2018) for evidence of no effect at lower frequency or for monetary news. Together they explain why our
   daily test can be inconclusive even if a short-lived intraday effect exists. Kroner, Mohammed and Vega
   (2026) can be cited as an SSRN working paper (abstract only so far), and the "since 2021" claim should be dropped.
2. **Daily vs. intraday:** Kroner et al. find reactions lasting up to about 30 minutes; Karau measures volatility in fixed windows around the statement and press conference (up to about 100 minutes) rather than estimating how long effects last. A
   24-hour 5 p.m. PT move adds about 23 hours of other news. This is worth one sentence in Section 4 as a reason for low power.
3. **Press-conference regime:** 12 decision days (2016–2018) had no press conference. One possible check is
   the mean gap for press-conference meetings (67) vs. others (12), or 2019–2025 only. The sample of 12 is small, so this should be presented as descriptive.
4. **CPI and jobs overlap:** CPI falls on 7 decision days and 13 comparison days, at nearly the same rate, so it
   is unlikely to drive the gap. One option is to report this, or to rerun dropping the affected sets. Benigno and Rosa
   (2023) find that Bitcoin responds to CPI, so this addresses a reasonable referee question.
5. **Timing facts for Section 2:** all 79 statements were released at 2:00 p.m. ET (fixed since March 2013), and FRED's
   note says "as of 5 PM PST". Both can be cited with the URLs above.
6. **Sub-period split:** Ben Omrane et al. (2025) find stronger effects during the pandemic, and Kroner (2025) finds stronger CPI reactions
   in 2021–2023. A pre/post-2020 split of the gap would be a natural, clearly labelled extra check.
