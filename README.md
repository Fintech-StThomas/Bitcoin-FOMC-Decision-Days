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
| `output/` | Table 1, matched sets, exclusion log (generated) | — |
| `docs/ai_use_log.md` | AI prompts/outputs we accepted, corrected or rejected | Everyone |

## Reproduce the main result

1. Install Python 3 with `pandas`, `numpy` and `scipy`.
2. Download prices: `python fetch_prices.py`, or by hand from https://fred.stlouisfed.org/series/CBBTCUSD
   (Download → CSV, save as `data/CBBTCUSD.csv`, then `python fetch_prices.py --log-only`).
   This logs the download date in `data/download_log.txt`. Check the dates file: `python check_decisions.py data/decisions.csv`.
3. Run the automated checks: `python -m pytest -q tests` (18 should pass).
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

Price data downloaded on: _YYYY-MM-DD (fill in)_

## Why the price file is not in the repo

FRED's notes for this series say Coinbase data may not be reproduced without
Coinbase's permission. The `.gitignore` keeps `data/CBBTCUSD.csv` out of the
repo; each person downloads it with the steps above.

## Sources

- Coinbase, Coinbase Bitcoin [CBBTCUSD], retrieved from FRED, Federal Reserve Bank of St. Louis.
- Board of Governors of the Federal Reserve System, FOMC meeting calendars and historical materials.
