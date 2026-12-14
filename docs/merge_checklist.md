# Final merge checklist

Run `python build_paper.py` after each round of edits. It merges `paper/*.md`
into `paper_draft.md` and `paper_draft.docx`, and prints words, pages and
unfilled `[ ]` blanks per section.

## How we write without overwriting each other
- Anyone can edit any section. Tell the group which file you are editing to avoid conflicts.
- Pull before you start (`git pull`), commit and push when you stop.
- Don't edit `paper_draft.md` or `.docx` by hand. They're rebuilt from the section files.

## Page budget (main text, ~500 words per page)

| Section | Target | Status |
|---|---|---|
| 1. Introduction, literature, hypothesis | ~1¼ pages | Drafted |
| 2. Data and sample | ~1¼ pages | Drafted |
| 3. Method and main results | ~1¼ pages | Drafted, final numbers |
| 4. Robustness and conclusion | ~1¼ pages | Drafted |
| **Total** | **4–6 pages** | |

Title, abstract, tables, figures, references and appendix don't count.

## Before submitting: content
- [x] `build_paper.py` reports **0 blanks** in every section (remaining matches are formulas, captions and reference labels).
- [x] Abstract is 100–150 words (141) and gives: question, dates, N, comparison, gap, interval, and the key implication (the assignment asks for an implication or a limitation).
- [x] Every number in the text matches `output/table1_*.csv` from the **final** run (same date and price file).
- [ ] `python check_numbers.py output/` reports 0 unmatched numbers.
- [ ] After any rerun, recheck by hand the two results allowlisted in `paper/number_allowlist.txt` (−0.24 and 2.90 in Section 4.2).
- [ ] N is the same in the abstract, Section 2's table, Table 1 and the slides.
- [ ] Table 1 and Figure 1 have titles, units (% or percentage points) and notes, and are referred to in the text.
- [ ] The sensitivity check is reported, and the text says whether the conclusion changes.
- [ ] No causal wording ("the Fed causes," "drives," "leads to"). Use "is associated with" or "on decision days, Bitcoin moved…"
- [ ] If the interval includes zero, the text says "inconclusive" and gives the range ruled out.

## Before submitting: sources
- [ ] Every in-text citation has a reference entry, and every reference is cited.
- [ ] One citation style throughout (author–date).
- [x] "Yang and Wang (2026)" is removed or replaced with a verified source.
- [ ] Each paper was read by at least one team member, who confirms it supports the sentence citing it.
- [x] Download dates are filled in for FRED and the Fed calendar.

## Before submitting: package
- [ ] README reproduces the main result from a clean clone (someone other than the last editor reruns it).
- [ ] `CBBTCUSD.csv` is **not** in the repo (`git ls-files data/`).
- [ ] AI-use note is written (from `docs/ai_use_log.md`).
- [ ] Slides use the same numbers as the paper.
- [ ] Each person's reflection is submitted separately.
