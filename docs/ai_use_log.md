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
