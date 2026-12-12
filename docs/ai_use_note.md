# AI-use note (team submission, draft)

<!-- Draft started by Cole from docs/ai_use_log.md. Each member adds the tools and
     tasks they used. Keep it brief (half a page) and factual. -->

**Tools used:** Claude (Anthropic), [other tools teammates used, e.g., ChatGPT, Gemini, GitHub Copilot].

**What AI helped with**

| Task | Tool | How we checked the output |
|---|---|---|
| Reviewing the research design (timing of the daily price vs. the announcement, exclusion rules, choice of sensitivity check) | Claude | Discussed as a team. Confirmed the FRED observation time and the Fed's statement time on the source websites. [Confirm.] |
| Writing the analysis script (`fomc_gap_analysis.py`) and the comparison tool | Claude | Reproduced the hand-calculated March 2016 example (gap −0.14 pp). Checked a two-day-window meeting by hand. 13 automated tests. Jacob reran everything from a clean copy. [Confirm after rerun.] |
| Searching for related literature | Claude | Confirmed each paper exists. Team members read [list] before citing. One suggested source, "Yang and Wang (2026)", could not be found and was [removed / replaced]. |
| Drafting text for Section 3 and the paper skeleton | Claude | Rewritten and edited by the section owner. All numbers are taken from the script output, not typed by hand. |
| Building the shared GitHub repository, README and checklists | Claude | Reviewed by the team. |
| [Teammates' uses: e.g., building decisions.csv, drafting the introduction, slides] | [ ] | [ ] |

**What AI did not do:** choose the research question, decide the final design,
or produce any number we did not regenerate from the data ourselves. Every
claim and result in the paper was checked by a team member, as described above.

**Examples of AI suggestions we corrected or rejected:** [Pick two or three from
`docs/ai_use_log.md`, e.g., the unfindable citation; the placeholder standard
deviation of 3.0 pp replaced with the observed value.]
