# AI-use note (team submission, draft)

<!-- Drafted from docs/ai_use_log.md. Add any tools or uses missing below, and
     confirm each "how we checked" entry is true before submitting. Keep it to
     about half a page. -->

**Tools used:** Claude (Anthropic); OpenAI Codex; [add any others].

**What AI helped with**

| Task | Tool | How we checked the output |
|---|---|---|
| Reviewing the research design (timing of the daily price vs. the announcement, exclusion rules, sensitivity checks) | Claude | Discussed as a team. Confirmed the FRED observation time and the Fed's 2 p.m. statement time on the source websites. [Confirm.] |
| Writing the analysis, comparison, download and checking scripts | Claude | Reproduced the hand-calculated March 2016 example (gap −0.14 pp); 18 automated tests; three matched sets recomputed with separate code. |
| Building the matched sample and data section | OpenAI Codex | An independently written script and a separately compiled calendar gave identical results for all 79 meetings. |
| Compiling the FOMC statement calendar (`data/decisions.csv`) | Claude | Each date taken from federalreserve.gov calendar pages; matches the independently compiled calendar on all 79 dates. |
| Searching and summarizing related literature | Claude | Each paper's existence and details confirmed on the publisher, SSRN or RePEc. One suggested source, "Yang and Wang (2026)", could not be found and was not cited. [Add which team members read which papers.] |
| Drafting paper text (introduction, method, robustness, conclusion, abstract) and slide notes | Claude | [Describe how the team reviewed and rewrote these sections.] All numbers come from the script output, not typed by hand. |
| Setting up the shared GitHub repository, README and checklists | Claude | Reviewed by the team. |

**What AI did not do:** choose the research question or produce any number we did
not regenerate from the data ourselves. [Confirm, and add anything else.]

**Examples of AI output we corrected or rejected:**
- A citation suggested early on ("Yang and Wang, 2026") could not be found and was dropped.
- A first price download covered only five years (FRED's default range). The file
  fingerprint did not match the logged download, so it was replaced before use.
- A placeholder standard deviation (3.0 pp) in the power calculation was replaced with
  the observed value (3.52 pp).
- A secondary summary claimed one paper found rising sensitivity "since 2021". The
  original abstract does not say this, so the paper says "in recent years" instead.
