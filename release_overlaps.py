"""Count decision and comparison days that coincide with CPI or jobs-report releases.

    python release_overlaps.py [--offset 7]

Reads data/decisions.csv (scheduled rows) and data/macro_releases.csv (release dates
from ALFRED vintage dates) and writes output/release_overlaps_offset<N>.csv.
"""

import argparse
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent


def overlaps(decisions, releases, offset=7):
    d = pd.to_datetime(decisions.loc[decisions["type"].str.strip().str.lower() == "scheduled", "date"])
    comparison = pd.concat([d - pd.Timedelta(days=offset), d + pd.Timedelta(days=offset)])
    dates = {name: set(pd.to_datetime(g["date"])) for name, g in releases.groupby("release")}
    cpi, jobs = dates["CPI"], dates["Employment Situation"]  # fail loudly if a label changes
    return {
        "Decision days": len(d),
        "Comparison days": len(comparison),
        "Decision days with a CPI release": int(d.isin(cpi).sum()),
        "Comparison days with a CPI release": int(comparison.isin(cpi).sum()),
        "Decision days with a jobs report": int(d.isin(jobs).sum()),
        "Comparison days with a jobs report": int(comparison.isin(jobs).sum()),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--offset", type=int, default=7)
    ap.add_argument("--outdir", default=str(ROOT / "output"))
    a = ap.parse_args()
    result = overlaps(pd.read_csv(ROOT / "data" / "decisions.csv"),
                      pd.read_csv(ROOT / "data" / "macro_releases.csv"), a.offset)
    out = Path(a.outdir) / f"release_overlaps_offset{a.offset}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    pd.Series(result, name="Value").rename_axis("Statistic").to_csv(out)
    for k, v in result.items():
        print(f"  {k:<40} {v}")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
