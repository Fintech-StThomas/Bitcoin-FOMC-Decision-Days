"""
Download the FRED Coinbase Bitcoin series and record when and what was downloaded.

Owner: Nikhil (data). Anyone reproducing the study can run it.

USAGE
  python fetch_prices.py
    -> data/CBBTCUSD.csv            (NOT committed: Coinbase data may not be redistributed)
    -> data/download_log.txt        (committed: date, rows, first/last date, file fingerprint)

If the download fails (firewall, proxy), download it by hand from
https://fred.stlouisfed.org/series/CBBTCUSD (Download -> CSV), save it as
data/CBBTCUSD.csv, and run:  python fetch_prices.py --log-only
"""

import argparse
import hashlib
import io
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=CBBTCUSD"
ROOT = Path(__file__).parent
CSV = ROOT / "data" / "CBBTCUSD.csv"
LOG = ROOT / "data" / "download_log.txt"


def summarize(raw: bytes) -> str:
    df = pd.read_csv(io.BytesIO(raw))
    dates = pd.to_datetime(df.iloc[:, 0])
    values = pd.to_numeric(df.iloc[:, 1], errors="coerce")
    return (f"rows: {len(df)}\n"
            f"first date: {dates.min().date()}\n"
            f"last date: {dates.max().date()}\n"
            f"missing values: {int(values.isna().sum())}\n"
            f"sha256: {hashlib.sha256(raw).hexdigest()}\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log-only", action="store_true", help="only log an existing data/CBBTCUSD.csv")
    a = ap.parse_args()

    CSV.parent.mkdir(exist_ok=True)
    if a.log_only:
        raw, how = CSV.read_bytes(), "manual download"
    else:
        with urllib.request.urlopen(URL, timeout=60) as r:
            raw = r.read()
        CSV.write_bytes(raw)
        how = URL

    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    entry = f"--- downloaded {stamp} via {how}\n{summarize(raw)}"
    with LOG.open("a") as f:
        f.write(entry)
    print(entry)
    print(f"Saved {CSV} (do not commit) and appended to {LOG}.")
    print("Put the download date in the README and the paper's data section.")


if __name__ == "__main__":
    main()
