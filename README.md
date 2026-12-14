# Do Bitcoin prices move more on Fed decision days?

Team: Yuepheng Yang, Nikhil Jangir, Cole Pawlenty, Jacob Moreno

We compare the size of Bitcoin's daily price move on each scheduled FOMC
policy-statement day with its moves on the same weekday one week before and
one week after (2016–2025).

## Repository layout

| Path | What it is | Owner |
|---|---|---|
| `fomc_gap_analysis.py` | Builds matched sets, computes gaps, Table 1 | Cole |
| `compare_matched.py` | Independent check: compares two matched-days files row by row | Cole |
| `docs/independent_check.md` | Hand-check of three matched sets against FRED | Cole |
| `docs/qa_prep_cole.md` | Likely Q&A questions on the method, with answers | Cole |
| `paper/` | One file per paper section; each person edits only their own | Everyone |
| `build_paper.py` | Merges `paper/` into `paper_draft.md`/`.docx`, shows page count and blanks | Cole |
| `check_numbers.py` | Flags numbers in `paper/*.md` not found in `output/` (constants in `paper/number_allowlist.txt`) | Cole |
| `docs/merge_checklist.md` | Page budget and final pre-submission checks | Cole |
| `docs/slide_cole.md` | Slide layout and speaking notes, 4:00–6:00 | Cole |
| `make_figure1.py` | Figure 1 starter: gap per meeting, line at zero | Jacob |
| `tests/` | Automated checks (`python -m pytest -q tests`) | Cole |
| `docs/ai_use_note.md` | Team AI-use note (draft) | Everyone |
| `docs/reflection_guide.md` | Structure for individual reflections | Everyone |
| `fetch_prices.py` | Downloads the FRED prices and logs date, rows and a fingerprint | Nikhil |
| `check_decisions.py` | Catches typos and gaps in `decisions.csv` | Yuepheng / Nikhil |
| `data/decisions.csv` | FOMC statement dates, type, source link | Yuepheng |
| `data/CBBTCUSD.csv` | FRED Coinbase Bitcoin prices — **not committed** (see below) | Nikhil |
| [data/matched_days.csv](data/matched_days.csv) | Independent 79-meeting comparison file, derived moves and dates only | Nikhil |
| [docs/slide_nikhil.md](docs/slide_nikhil.md) | Sample chart and speaking notes, 2:00–4:00 | Nikhil |
| `output/` | Table 1, matched sets, exclusion log (generated) | — |
| `docs/ai_use_log.md` | AI prompts/outputs we accepted, corrected or rejected | Everyone |

## Reproduce the main result

1. Install Python 3, then `pip install -r requirements.txt` (pandas, numpy, scipy, matplotlib, pytest).
2. Download prices: `python fetch_prices.py`, or by hand from https://fred.stlouisfed.org/series/CBBTCUSD
   (Download → CSV, save as `data/CBBTCUSD.csv`, then `python fetch_prices.py --log-only`).
   This logs the download date in `data/download_log.txt`. Check the dates file: `python check_decisions.py data/decisions.csv`.
3. Run the automated checks: `python -m pytest -q tests` (38 should pass).
   Then check the worked example:
   `python fomc_gap_analysis.py --example`  (should print "YES")
4. Full run:
   `python fomc_gap_analysis.py --prices data/CBBTCUSD.csv --decisions data/decisions.csv`
5. Trace one meeting to its raw prices:
   `python fomc_gap_analysis.py --prices data/CBBTCUSD.csv --decisions data/decisions.csv --show 2016-03-16`

Figure 1: `python make_figure1.py output/matched_days_offset7_window1_2016-2025.csv`

Sensitivity checks (Section 4):
- Two-day move (decision day + next day): add `--window 2`
- Comparison days ±14 instead of ±7: add `--offset 14`
- Different sample period: `--start 2016-01-01 --end 2026-12-31`

Nikhil downloaded prices on **December 13, 2026**. See [the download log](data/download_log.txt)
for the full series fingerprint. Of 3,653 calendar days in 2016–2025, only
September 4, 2020 lacks a price. The full download spans additional years.

## Cross-checking the matched sample

Nikhil's [independent matches](data/matched_days.csv) use the 2016–2025
statement dates he collected from the Fed archive, a one-day move and
comparison days seven days either side. The file contains 79 rows and
excludes the six raw price columns. The three moves and their comparison
average are percentages. The gap is in percentage points.

Run the full analysis in step 4 with Yuepheng's completed calendar before
comparing the files. A calendar containing only the March 2016 worked
example produces just one row. Keep the two date sources independent.

```sh
python compare_matched.py output/matched_days_offset7_window1_2016-2025.csv data/matched_days.csv --out output/check_report.md
```

Check that 79 dates and ten shared fields agree. Investigate differences
against the original statements and price dates. In particular, verify the
[March 2020 cancellation](https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm)
and the Thursday decisions of November 8, 2018, November 5, 2020 and
November 7, 2024. The price-bearing output stays local.

## Why the price file is not in the repo

FRED's notes for this series say Coinbase data may not be reproduced without
Coinbase's permission. The `.gitignore` keeps `data/CBBTCUSD.csv` out of the
repo; each person downloads it with the steps above.

## Sources

- Coinbase, Coinbase Bitcoin [CBBTCUSD], retrieved from FRED, Federal Reserve Bank of St. Louis.
- Board of Governors of the Federal Reserve System, FOMC meeting calendars and historical materials.
