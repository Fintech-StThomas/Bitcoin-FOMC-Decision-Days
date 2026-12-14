# Do Bitcoin prices move more on Fed decision days?

Team: Yuepheng Yang, Nikhil Jangir, Cole Pawlenty, Jacob Moreno

We compare the size of Bitcoin's daily price move on each scheduled FOMC
policy-statement day with its moves on the same weekday one week before and
one week after (2016–2025).

## Repository layout

Every task is open to anyone on the team.

| Path | What it is |
|---|---|
| `paper/` | One file per paper section; `build_paper.py` merges them |
| `build_paper.py` | Merges `paper/` into `paper_draft.md`/`.docx`, shows page count and blanks |
| `fomc_gap_analysis.py` | Builds matched sets, computes gaps, Table 1 |
| `compare_matched.py` | Compares two matched-days files row by row |
| `make_figure1.py` | Figure 1: gap per meeting, line at zero |
| `fetch_prices.py` | Downloads the FRED prices and logs date, rows and a fingerprint |
| `check_decisions.py` | Catches typos and gaps in `decisions.csv` |
| `intraday_check.py` | Section 4.3 and Table 3: volatility in the hour around each statement from Coinbase one-minute candles (`--fetch` downloads them to the git-ignored `data/intraday/`) |
| `release_overlaps.py` | Counts decision and comparison days with CPI or jobs-report releases (Section 4.3) |
| `robustness_extras.py` | Wilcoxon test, trimmed mean and period split quoted in Section 4 |
| `check_numbers.py` | Flags numbers in `paper/*.md` not found in `output/` (constants in `paper/number_allowlist.txt`) |
| `requirements.txt` | Python packages: `pip install -r requirements.txt` |
| `tests/` | Automated checks (`python -m pytest -q tests`) |
| `data/decisions.csv` | FOMC statement dates, type, source link (from federalreserve.gov) |
| `data/matched_days.csv` | Second, independently built 79-meeting file (moves and dates only) |
| `data/CBBTCUSD.csv` | FRED Coinbase Bitcoin prices, **not committed** (see below) |
| `output/` | Table 1 and sensitivity tables, exclusion logs, check report, Figure 1 |
| `docs/independent_check.md` | Full-file comparison and three sets checked by hand |
| `docs/preliminary_results.md` | All results, sensitivity runs and notes |
| `docs/literature_candidates.md` | Sources checked for the literature review |
| `docs/web_research.md` | Further sources and facts found on the web (2026-12-14), to read before citing |
| `data/macro_releases.csv` | CPI and jobs-report release dates 2016–2025 (ALFRED vintage dates) |
| `docs/slide_data.md`, `docs/slide_method_results.md` | Slide layouts and speaking notes |
| `docs/qa_prep_method.md` | Likely Q&A questions on the method, with answers |
| `docs/merge_checklist.md` | Page budget and final pre-submission checks |
| `docs/ai_use_note.md`, `docs/ai_use_log.md` | AI-use note (draft) and running log |
| `docs/reflection_guide.md` | Structure for individual reflections |

## Reproduce the main result

1. Install Python 3, then `pip install -r requirements.txt` (pandas, numpy, scipy, matplotlib, pytest).
2. Download prices: `python fetch_prices.py`, or by hand from https://fred.stlouisfed.org/series/CBBTCUSD
   (Download → CSV, save as `data/CBBTCUSD.csv`, then `python fetch_prices.py --log-only`).
   This logs the download date in `data/download_log.txt`. Check the dates file: `python check_decisions.py data/decisions.csv`.
3. Run the automated checks: `python -m pytest -q tests` (48 should pass).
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

Prices were downloaded on **December 13, 2026**. See [the download log](data/download_log.txt)
for the full series fingerprint. Of 3,653 calendar days in 2016–2025, only
September 4, 2020 lacks a price. The full download spans additional years.

## Cross-checking the matched sample

The statement calendar was compiled twice, independently, from the Federal
Reserve's pages: once for `data/matched_days.csv` and once as
`data/decisions.csv`. Compare the two:

```sh
python compare_matched.py output/matched_days_offset7_window1_2016-2025.csv data/matched_days.csv --out output/check_report.md
```

Result (December 13, 2026): **all 79 meetings agree on all ten shared fields**
(see `output/check_report.md`). Things worth knowing: the March 17–18, 2020
meeting was cancelled; the March 3 and March 15, 2020 emergency actions are
listed as unscheduled; and the decisions of November 8, 2018, November 5, 2020
and November 7, 2024 fell on Thursdays. The price-bearing output stays local.

## Why the price file is not in the repo

FRED's notes for this series say Coinbase data may not be reproduced without
Coinbase's permission. The `.gitignore` keeps `data/CBBTCUSD.csv` out of the
repo; each person downloads it with the steps above. The same applies to the one-minute candles used by
`intraday_check.py`: they stay in the git-ignored `data/intraday/` folder, and only
summary statistics (`output/intraday_check.csv`) are committed.

## Sources

- Coinbase, Coinbase Bitcoin [CBBTCUSD], retrieved from FRED, Federal Reserve Bank of St. Louis.
- Board of Governors of the Federal Reserve System, FOMC meeting calendars and historical materials.
- Coinbase Exchange public market data, BTC-USD one-minute candles (`intraday_check.py`).
