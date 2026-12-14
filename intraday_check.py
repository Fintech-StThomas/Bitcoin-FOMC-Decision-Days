"""Intraday check (Section 4.3): Bitcoin volatility in the hour around each FOMC statement.

    python intraday_check.py --fetch     # download 1-minute candles (once, ~10 minutes)
    python intraday_check.py             # compute output/intraday_check.csv

Data: Coinbase Exchange public BTC-USD 1-minute candles (the same exchange as FRED's
CBBTCUSD), one file per day running from 5 p.m. Pacific local time (PDT in summer) the
day before to 5 p.m. Pacific local time; FRED states its reading as 5 p.m. PST, so in
summer the full-day window here starts and ends one hour earlier than FRED's day,
for every scheduled decision in data/decisions.csv and its +-7-day comparison days.
Raw candles go to data/intraday/ (git-ignored: Coinbase data may not be redistributed);
only summary statistics are written to output/.

Design: the paper's own comparison, at minute resolution. For each window, the measure on
the decision day minus the average of the same clock-time window one week before and one
week after. The two announcement windows were set from the literature before looking
at the one-minute data:
  -10 to +30 minutes around 2:00 p.m. Eastern (starts 10 minutes before the statement,
      as in Karau, 2023; ends 30 minutes after, as in Kroner, Mohammed and Vega, 2026)
  -10 to +90 minutes (Karau's window for meetings with a press conference, which starts
      at 2:30 p.m.; before 2019 only every other meeting had one)
  10:00-10:40 a.m. Eastern on the same days (placebo: no announcement; chosen by us, and
      moved from 9:50-10:30 after a first exploratory run)
  the full day (5-minute returns)
Measures: realized volatility = 100 * sqrt(sum of squared 1-minute log returns) (5-minute
for the full day); absolute return over the window (%); traded volume (BTC).
The price at minute t is the open of the candle that starts at t (Coinbase time stamps
mark the start of each minute), so a window from t0 to t1 uses prices at exactly t0..t1.
Coinbase returns a candle for every minute, including zero-volume minutes; each file must
hold the full 1500 minutes fetched, or the script stops.
"""

import argparse
import datetime as dt
import json
import time
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent
ET, PT = ZoneInfo("America/New_York"), ZoneInfo("America/Los_Angeles")
API = "https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=60&start={}&end={}"
WINDOWS = {  # label: (start, end) in minutes relative to 2:00 p.m. Eastern
    "−10 to +30 min": (-10, 30),
    "−10 to +90 min": (-10, 90),
    "Placebo 10:00–10:40 a.m.": (-240, -200),
}


def day_start(day):
    """Start of the day ending at 5 p.m. Pacific local time on `day` (5 p.m. the day before), in UTC."""
    return (dt.datetime(day.year, day.month, day.day, 17, tzinfo=PT)
            - dt.timedelta(days=1)).astimezone(dt.timezone.utc)


def study_days(decisions):
    dec = pd.to_datetime(decisions.loc[decisions["type"].str.strip().str.lower() == "scheduled", "date"])
    return dec, sorted({d + pd.Timedelta(days=o) for d in dec for o in (-7, 0, 7)})


def fetch(days, raw_dir):
    raw_dir.mkdir(parents=True, exist_ok=True)
    for day in days:
        out = raw_dir / f"{day:%Y-%m-%d}.json"
        if out.exists():
            continue  # never overwrite a saved pull
        rows, t0 = [], day_start(day)
        for k in range(5):  # 5 x 300 minutes covers the 24-hour day
            s = t0 + dt.timedelta(minutes=300 * k)
            url = API.format(f"{s:%Y-%m-%dT%H:%M:%SZ}", f"{s + dt.timedelta(minutes=299):%Y-%m-%dT%H:%M:%SZ}")
            for attempt in range(5):
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "research-script"})
                    rows += json.load(urllib.request.urlopen(req, timeout=30))
                    break
                except OSError:
                    time.sleep(2 * (attempt + 1))
            else:
                raise RuntimeError(f"could not fetch {url}")
            time.sleep(0.25)
        if len({r[0] for r in rows}) != 1500:
            raise RuntimeError(f"{day:%Y-%m-%d}: expected 1500 minutes, got {len({r[0] for r in rows})}")
        out.write_text(json.dumps(rows))
        print("saved", out.name)


def minute_series(day, raw_dir):
    """(price, volume) per minute over the day. Price at t = open of the candle starting at t."""
    df = pd.DataFrame(json.loads((raw_dir / f"{day:%Y-%m-%d}.json").read_text()),
                      columns=["t", "low", "high", "open", "close", "volume"])
    df = df.drop_duplicates("t").sort_values("t")
    idx = pd.date_range(day_start(day), periods=24 * 60 + 1, freq="1min")
    when = pd.to_datetime(df["t"], unit="s", utc=True)
    if not idx.isin(when).all():
        raise ValueError(f"{day:%Y-%m-%d}: candles missing inside the day; refetch this file")
    price = pd.Series(df["open"].to_numpy(), index=when).reindex(idx)
    volume = pd.Series(df["volume"].to_numpy(), index=when).reindex(idx)
    return price, volume


def realized_vol(price):
    r = np.log(price).diff().dropna()
    return 100 * np.sqrt((r ** 2).sum())


def day_measures(day, raw_dir):
    price, volume = minute_series(day, raw_dir)
    two_pm = pd.Timestamp(dt.datetime(day.year, day.month, day.day, 14, tzinfo=ET)).tz_convert("UTC")
    out = {}
    for label, (a, b) in WINDOWS.items():
        s, e = two_pm + pd.Timedelta(minutes=a), two_pm + pd.Timedelta(minutes=b)
        out[("Realized volatility (%)", label)] = realized_vol(price.loc[s:e])
        out[("Absolute return (%)", label)] = 100 * abs(price.loc[e] / price.loc[s] - 1)
        out[("Volume (BTC)", label)] = volume.loc[s:e - pd.Timedelta(minutes=1)].sum()
    out[("Realized volatility (%)", "Full day (5-minute)")] = realized_vol(price.iloc[::5])
    return out


def summarize(dec, raw_dir):
    rows = []
    per = {d: {o: day_measures(d + pd.Timedelta(days=o), raw_dir) for o in (-7, 0, 7)} for d in dec}
    samples = {"2016–2025": dec, "2016–2020": [d for d in dec if d.year <= 2020],
               "2021–2025": [d for d in dec if d.year >= 2021]}
    for sample, meetings in samples.items():
        for key in per[dec.iloc[0]][0]:
            d = np.array([per[m][0][key] for m in meetings])
            c = np.array([(per[m][-7][key] + per[m][7][key]) / 2 for m in meetings])
            g = d - c
            lo, hi = stats.t.interval(0.95, len(g) - 1, loc=g.mean(), scale=stats.sem(g))
            rows.append({"Sample": sample, "Measure": key[0], "Window": key[1], "Meetings": len(g),
                         "Decision day": d.mean(), "Comparison days": c.mean(), "Mean gap": g.mean(),
                         "95% CI lower": lo, "95% CI upper": hi,
                         "p-value": stats.ttest_1samp(g, 0.0).pvalue, "Median gap": np.median(g),
                         "Meetings with positive gap": int((g > 0).sum())})
    return pd.DataFrame(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fetch", action="store_true", help="download missing 1-minute candles first")
    ap.add_argument("--decisions", default=str(ROOT / "data" / "decisions.csv"))
    ap.add_argument("--raw-dir", default=str(ROOT / "data" / "intraday"))
    ap.add_argument("--outdir", default=str(ROOT / "output"))
    a = ap.parse_args()
    dec, days = study_days(pd.read_csv(a.decisions))
    raw_dir = Path(a.raw_dir)
    if a.fetch:
        fetch(days, raw_dir)
    missing = [d for d in days if not (raw_dir / f"{d:%Y-%m-%d}.json").exists()]
    if missing:
        raise SystemExit(f"{len(missing)} days have no candles; run with --fetch first")
    table = summarize(dec.reset_index(drop=True), raw_dir)
    out = Path(a.outdir) / "intraday_check.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(out, index=False)
    with pd.option_context("display.width", 200, "display.max_columns", 20):
        print(table.round(3).to_string(index=False))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
