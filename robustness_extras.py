"""Extra robustness statistics quoted in Section 4, computed from a matched-days file.

    python robustness_extras.py output/matched_days_offset7_window1_2016-2025.csv

Writes output/robustness_extras_<tag>.csv with: Wilcoxon signed-rank p-value; mean gap
and t-test p-value after dropping the two largest and two smallest gaps; and mean gap
and N for 2016-2020 and 2021-2025 (an exploratory split chosen after seeing the data).
"""

import argparse
from pathlib import Path

import pandas as pd
from scipy import stats


def extras(sets):
    used = sets[sets["included"].astype(str).str.lower() == "true"]
    g = used["gap_pp"].sort_values()
    trimmed = g.iloc[2:-2]
    year = pd.to_datetime(used["decision_date"]).dt.year
    early, late = used.loc[year <= 2020, "gap_pp"], used.loc[year >= 2021, "gap_pp"]
    return {
        "Wilcoxon signed-rank p-value": stats.wilcoxon(g).pvalue,
        "Mean gap without 2 largest and 2 smallest (pp)": trimmed.mean(),
        "t-test p-value without 2 largest and 2 smallest": stats.ttest_1samp(trimmed, 0.0).pvalue,
        "Meetings without 2 largest and 2 smallest": len(trimmed),
        "Mean gap 2016-2020 (pp)": early.mean(),
        "Meetings 2016-2020": len(early),
        "Mean gap 2021-2025 (pp)": late.mean(),
        "Meetings 2021-2025": len(late),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("matched", help="output/matched_days_*.csv from fomc_gap_analysis.py")
    ap.add_argument("--outdir", default="output")
    a = ap.parse_args()
    tag = Path(a.matched).stem.replace("matched_days_", "")
    result = extras(pd.read_csv(a.matched))
    out = Path(a.outdir) / f"robustness_extras_{tag}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    pd.Series(result, name="Value").rename_axis("Statistic").to_csv(out)
    for k, v in result.items():
        print(f"  {k:<50} {v:.4f}" if isinstance(v, float) else f"  {k:<50} {v}")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
