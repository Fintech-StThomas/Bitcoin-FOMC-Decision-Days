"""Tests for intraday_check.py on synthetic data (no network, no Coinbase files)."""
import datetime as dt
import json

import numpy as np
import pandas as pd

import intraday_check as ic


def test_realized_vol_matches_hand_calculation():
    p = pd.Series([100.0, 101.0, 100.0, 100.0])
    r = np.log([101 / 100, 100 / 101, 1.0])
    assert np.isclose(ic.realized_vol(p), 100 * np.sqrt((r ** 2).sum()))


def test_day_start_is_5pm_pacific_day_before_across_dst():
    winter = ic.day_start(pd.Timestamp("2016-01-27"))   # PST, UTC-8
    summer = ic.day_start(pd.Timestamp("2016-06-15"))   # PDT, UTC-7
    assert winter == dt.datetime(2016, 1, 27, 1, tzinfo=dt.timezone.utc)
    assert summer == dt.datetime(2016, 6, 15, 0, tzinfo=dt.timezone.utc)


def test_study_days_include_comparisons_and_skip_unscheduled():
    dec = pd.DataFrame({"date": ["2016-03-16", "2020-03-03"], "type": ["scheduled", "unscheduled"]})
    scheduled, days = ic.study_days(dec)
    assert list(scheduled.dt.strftime("%Y-%m-%d")) == ["2016-03-16"]
    assert [d.strftime("%Y-%m-%d") for d in days] == ["2016-03-09", "2016-03-16", "2016-03-23"]


def test_two_pm_eastern_window_and_empty_minutes(tmp_path):
    day = pd.Timestamp("2022-07-27")                      # EDT: 2:00 p.m. = 18:00 UTC
    start = ic.day_start(day)
    jump = dt.datetime(2022, 7, 27, 18, 5, tzinfo=dt.timezone.utc)
    rows = []
    for m in range(24 * 60 + 1):
        t = start + dt.timedelta(minutes=m)
        price = 100.0 if t < jump else 110.0              # one jump at 2:05 p.m. Eastern
        if m % 7 == 3:
            continue                                      # empty minutes carry the last price forward
        rows.append([int(t.timestamp()), price, price, price, price, 1.0])
    (tmp_path / "2022-07-27.json").write_text(json.dumps(rows))
    out = ic.day_measures(day, tmp_path)
    assert np.isclose(out[("Absolute return (%)", "−10 to +30 min")], 10.0)
    assert np.isclose(out[("Realized volatility (%)", "−10 to +30 min")], 100 * np.log(1.1))
    assert out[("Realized volatility (%)", "Placebo 10:00–10:40 a.m.")] == 0.0
