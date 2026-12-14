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
| 2026-12-14 | Yuepheng | Claude | Build decisions.csv from the Fed's pages | 79 scheduled dates plus March 2020 unscheduled/cancelled rows, each with a source URL | Verified by AI; Yuepheng's spot-check pending | Built without Nikhil's file; compare_matched.py: agrees on all 79 meetings; a review agent re-read every date from the Fed pages. October 2019 unscheduled meeting added after review |
| 2026-12-14 | Yuepheng | Claude | Draft Section 1 and abstract | Introduction with citations tagged VERIFIED (page found by AI) or CHECK; abstract from the final run | Pending: team must read each cited paper | Pyo and Lee (2020) only abstract seen; Kroner et al. (2026) not found, so not cited |
| 2026-12-14 | Yuepheng | Claude | Check that paper numbers come from outputs | check_numbers.py; flagged a hand-computed SD (3.52) that matched only by coincidence, and two Section 2 counts no script printed | Corrected | SD added to Table 1; describe_sample.py now prints calendar days and weekday split; 0 unmatched |
| 2026-12-14 | Yuepheng | Claude | Draft Section 4 for Jacob | Two-day window (agreed check) and ±14-day comparison; ±14 flips the sign of the mean | Pending: Jacob to check | Both checks reported, both intervals include zero |
| 2026-12-14 | Yuepheng | Claude | Web research for more sources and facts | docs/web_research.md (Karau 2023 and others; Kroner et al. 2026 found on SSRN, abstract only; press-conference history; FRED timing); data/macro_releases.csv from ALFRED | Partly accepted | Karau (2023) added with CHECK tag; Kroner et al. "since 2021" claim dropped (not in abstract); CPI overlap recounted independently (7 decision, 13 comparison days); BLS and Oefele pages blocked, team to open in a browser |
| 2026-12-14 | Yuepheng | Claude | Independent AI review of all changes (two rounds) | Found: check_numbers ignored signs and could match coincidental values; Corbet et al. window misdescribed; Karau window misquoted as under an hour; an unsupported claim about which years had the largest gaps | Corrected | Each fixed and checked against the source text or outputs |
