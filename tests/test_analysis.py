"""
Automated checks for the analysis code. Run from the repo root:

    python -m pytest -q tests          (or: python -m unittest discover tests)

All data here is synthetic (made up for testing); no FRED prices are used.
"""

import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import compare_matched as cm  # noqa: E402
import fomc_gap_analysis as fga  # noqa: E402


def make_prices(start="2016-02-20", end="2016-04-10", seed=0):
    days = pd.date_range(start, end)
    rng = np.random.default_rng(seed)
    return pd.Series(400 * np.exp(np.cumsum(rng.normal(0, 0.02, len(days)))), index=days)


def decisions(rows):
    df = pd.DataFrame(rows, columns=["date", "type"])
    df["date"] = pd.to_datetime(df["date"])
    return df


def build(prices, dec, window=1, offset=7):
    return fga.build_sets(prices, dec, offset, pd.Timestamp("2016-01-01"),
                          pd.Timestamp("2025-12-31"), window)


class TestWorkedExample(unittest.TestCase):
    def test_march_2016_matches_blueprint(self):
        self.assertTrue(fga.run_example())

    def test_abs_move(self):
        self.assertAlmostEqual(fga.abs_move(100, 103), 3.0)
        self.assertAlmostEqual(fga.abs_move(100, 97), 3.0)   # direction ignored


class TestMatching(unittest.TestCase):
    def setUp(self):
        self.p = make_prices()
        self.dec = decisions([("2016-03-16", "scheduled")])

    def test_gap_by_hand(self):
        r = build(self.p, self.dec).iloc[0]
        m = lambda d: abs(self.p[pd.Timestamp(d)] / self.p[pd.Timestamp(d) - pd.Timedelta(days=1)] - 1) * 100
        expected = m("2016-03-16") - (m("2016-03-09") + m("2016-03-23")) / 2
        self.assertTrue(r["included"])
        self.assertAlmostEqual(r["gap_pp"], expected, places=10)

    def test_missing_price_drops_set(self):
        p = self.p.copy()
        p[pd.Timestamp("2016-03-22")] = np.nan          # prior day of week-after
        r = build(p, self.dec).iloc[0]
        self.assertFalse(r["included"])
        self.assertIn("missing price around after day", r["exclusion_reason"])
        self.assertTrue(np.isnan(r["gap_pp"]))           # never filled in

    def test_comparison_day_is_fed_decision(self):
        dec = decisions([("2016-03-16", "scheduled"), ("2016-03-23", "unscheduled")])
        r = build(self.p, dec).iloc[0]
        self.assertFalse(r["included"])
        self.assertIn("after comparison window contains a Fed decision", r["exclusion_reason"])

    def test_canceled_meeting_not_studied(self):
        dec = decisions([("2016-03-16", "canceled")])
        self.assertEqual(len(build(self.p, dec)), 0)

    def test_two_day_window(self):
        r = build(self.p, self.dec, window=2).iloc[0]
        m2 = lambda d: abs(self.p[pd.Timestamp(d) + pd.Timedelta(days=1)]
                           / self.p[pd.Timestamp(d) - pd.Timedelta(days=1)] - 1) * 100
        expected = m2("2016-03-16") - (m2("2016-03-09") + m2("2016-03-23")) / 2
        self.assertAlmostEqual(r["gap_pp"], expected, places=10)

    def test_two_day_window_screens_next_day(self):
        # A Fed action the day after the week-before comparison day must drop the set
        dec = decisions([("2016-03-16", "scheduled"), ("2016-03-10", "unscheduled")])
        self.assertTrue(build(self.p, dec, window=1).iloc[0]["included"])
        self.assertFalse(build(self.p, dec, window=2).iloc[0]["included"])


class TestStatistics(unittest.TestCase):
    def test_interval_matches_scipy(self):
        from scipy import stats
        rng = np.random.default_rng(1)
        g = rng.normal(0.3, 2.0, 80)
        sets = pd.DataFrame({"included": True, "gap_pp": g,
                             "decision_move_pct": g + 2, "comparison_avg_pct": 2.0})
        res = fga.main_test(sets)
        lo, hi = stats.t.interval(0.95, len(g) - 1, loc=g.mean(), scale=stats.sem(g))
        self.assertAlmostEqual(res["95% CI lower (pp)"], lo)
        self.assertAlmostEqual(res["95% CI upper (pp)"], hi)
        self.assertEqual(res["Meetings used (N)"], 80)

    def test_mde_shrinks_with_more_meetings(self):
        self.assertGreater(fga.mde(3.0, 40), fga.mde(3.0, 80))


class TestCompareTool(unittest.TestCase):
    def setUp(self):
        self.a = pd.DataFrame({"decision_date": ["2016-03-16", "2016-04-27"],
                               "gap_pp": [-0.14, 0.5], "included": [True, True]}).set_index("decision_date")

    def test_identical_files_agree(self):
        ok, _ = cm.compare(self.a, self.a.copy(), 1e-6)
        self.assertTrue(ok)

    def test_tiny_rounding_ignored(self):
        b = self.a.copy()
        b.loc["2016-03-16", "gap_pp"] += 1e-9
        self.assertTrue(cm.compare(self.a, b, 1e-6)[0])

    def test_differences_reported(self):
        b = self.a.copy()
        b.loc["2016-04-27", "included"] = False
        ok, report = cm.compare(self.a, b, 1e-6)
        self.assertFalse(ok)
        self.assertIn("2016-04-27", report)


if __name__ == "__main__":
    unittest.main()


import check_decisions as cd  # noqa: E402
import fetch_prices as fp  # noqa: E402


class TestCheckDecisions(unittest.TestCase):
    def good(self):
        # 8 Wednesdays in 2016, six weeks apart
        dates = pd.date_range("2016-01-27", periods=8, freq="6W-WED")
        return pd.DataFrame({"date": dates.strftime("%Y-%m-%d"), "type": "scheduled", "source": "x"})

    def run_check(self, df):
        return cd.check(df, pd.Timestamp("2016-01-01"), pd.Timestamp("2016-12-31"))

    def test_clean_file(self):
        self.assertEqual(self.run_check(self.good()), ([], []))

    def test_errors(self):
        df = self.good()
        df.loc[0, "date"] = "2016-13-01"
        df.loc[1, "type"] = "meeting"
        df.loc[2, "source"] = ""
        df.loc[3, "date"] = df.loc[4, "date"]
        errors, _ = self.run_check(df)
        text = " ".join(errors)
        for part in ("unreadable date", "unknown type", "empty source", "duplicate date"):
            self.assertIn(part, text)

    def test_warnings(self):
        df = self.good()
        df.loc[0, "date"] = "2016-01-28"        # a Thursday
        df = df.drop(index=7)                    # only 7 in the year
        _, warnings = self.run_check(df)
        text = " ".join(warnings)
        self.assertIn("Thursday", text)
        self.assertIn("7 scheduled", text)

    def test_march_2020_flagged(self):
        df = pd.DataFrame({"date": ["2020-01-29"], "type": ["scheduled"], "source": ["x"]})
        _, warnings = cd.check(df, pd.Timestamp("2020-01-01"), pd.Timestamp("2020-12-31"))
        self.assertTrue(any("March 2020" in w for w in warnings))


class TestFetchSummary(unittest.TestCase):
    def test_summary(self):
        raw = b"observation_date,CBBTCUSD\n2016-03-15,415.41\n2016-03-16,.\n2016-03-17,416.07\n"
        s = fp.summarize(raw)
        self.assertIn("rows: 3", s)
        self.assertIn("last date: 2016-03-17", s)
        self.assertIn("missing values: 1", s)
