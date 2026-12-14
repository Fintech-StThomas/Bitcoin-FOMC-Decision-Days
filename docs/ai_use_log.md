# AI-use log

Add an entry whenever an AI suggestion is accepted, corrected, rejected or verified.
These feed the team AI-use note and each person's reflection.

| Date | Who | Tool | Prompt (short) | What AI suggested | Accepted / corrected / rejected / verified | How we checked |
|---|---|---|---|---|---|---|
| 2026-12-11 | Cole | Claude | Review team blueprint | Flagged "Yang and Wang (2026)" as unfindable | Pending | Search for the paper |
| 2026-12-12 | Cole | Claude | Find replacement papers | Corbet et al. (2020), Lucca & Moench (2015), Kroner et al. (2026) | Pending: read before citing | See `docs/literature_candidates.md` |
| 2026-12-12 | Cole | Claude | Add next-day sensitivity | `--window 2` option | Verified | Hand-computed one meeting matched script |
| 2026-12-11 | Cole | Claude | Write analysis script | Script reproduces March 2016 example (gap −0.14 pp) | Verified | `--example` matches blueprint |
| 2026-12-11 | Cole | Claude | Detectable-gap estimate | Used placeholder SD of 3.0 pp | Correct later | Replace with SD from real data |
| 2026-12-12 | Cole | Claude | Tests, Figure 1 starter, AI-use note draft | 13 tests; plotting script | Verified | Tests pass; figure checked on synthetic data |
| 2026-12-13 | Nikhil | OpenAI Codex | Prepare the data section and matches for the team repo | Map the independent returns to Cole's column names and retain derived values only | Calculations verified, independent calendar review pending | The FRED download matched the earlier sample. Cole's code agreed on 79 meetings and ten shared fields using Nikhil's calendar. Repeat with Yuepheng's completed file. |
| 2026-12-13 | Cole | Claude | Preliminary main result from Nikhil's matched file | Mean gap −0.22 pp, 95% CI −1.00 to 0.57, N = 79; filled Section 3 | Pending: rerun with Yuepheng's calendar | Compare with compare_matched.py; check 3 sets by hand |
| 2026-12-13 | Cole | Claude | Run checks on uploaded price file | Found the file covers only 2021-12-12 onward (FRED 5-year default); rebuilt 2022–2025 and ran sensitivity checks | Verified | 32/32 meetings match Nikhil's file; two-day moves hand-checked |
| 2026-12-13 | Cole | Claude | Full rebuild from raw FRED file + sensitivity checks | 79/79 match Nikhil; two-day and ±14 versions all include zero | Verified | Fingerprint matched Nikhil's log; compare_matched.py; example reproduced |
| 2026-12-13 | Cole | Claude | Hand-check three matched sets | Standalone calculation from raw file: 2016-03-16, 2017-12-13, 2020-11-05 | Verified | Matched script and Nikhil to 4 dp; FRED website spot-check pending |
| 2026-12-13 | Cole | Claude | Compile FOMC calendar from federalreserve.gov | data/decisions.csv (79 scheduled + March 2020 entries) | Verified | Matches independent calendar 79/79; March 3, 2020 date confirmed from Fed press release |
| 2026-12-13 | Cole | Claude | Draft Sections 1 and 4, abstract, references | Full draft; Kroner et al. located on SSRN; Corbet DOI confirmed | Pending team review | Claims checked against abstracts/open full text; "since 2021" claim dropped |
| 2026-12-14 | Yuepheng | Claude | Check that paper numbers come from outputs | check_numbers.py with tests; two rounds of independent AI review made it sign-aware and stopped coincidental matches | Corrected, then verified | 48 tests pass; reviewer's counter-examples now fail |
| 2026-12-14 | Yuepheng | Claude | Web research for more sources and facts | docs/web_research.md (Karau 2023 and others; press-conference history; FRED timing); data/macro_releases.csv from ALFRED | Partly accepted | Kept as notes for the team, not cited yet; release dates matched ALFRED in review; CPI falls on 7 decision and 13 comparison days, no jobs-report days |
| 2026-12-14 | Yuepheng | Claude | Recheck the calendar | Added the October 2019 unscheduled meeting (statement October 11) as an unscheduled row | Verified | Does not touch any decision or comparison day; results unchanged |
| 2026-12-14 | Yuepheng | Claude | Apply the web research to the paper and slides | Section 1: daily evidence now mixed (adds Vidal-Tomás and Ibañez 2018; Corbet's 50-day window); intraday volatility evidence (adds Karau 2023); Benigno and Rosa comparison assets corrected (no bonds). Section 3.1: press conferences after every other meeting before 2019. Section 4.3: CPI and jobs overlaps from release_overlaps.py. Abstract: ±14 sign noted. Slides 3, 9, 10 and notes updated | Verified, team to read | Each claim checked against the opened text (Vidal-Tomás and Ibañez abstract; Karau DP footnote 6; Benigno and Rosa p. 3); references confirmed on Crossref; check_numbers 0 unmatched |
