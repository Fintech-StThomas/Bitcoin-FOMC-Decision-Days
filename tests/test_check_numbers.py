"""
Checks for check_numbers.py. Run from the repo root:

    python -m pytest -q tests

All paper text and output values here are made up for testing.
"""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_numbers as cn  # noqa: E402

TABLE1 = """Statistic,Value
Meetings used (N),79.0
Mean gap (pp),-0.21559277448901282
95% CI lower (pp),-1.0036894015941176
Share of meetings with positive gap,0.4177215189873418
"""


def numbers(text):
    return [shown for _, shown, *_ in cn.paper_numbers(text)]


class TestCheckNumbers(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.paper, self.out = root / "paper", root / "output"
        self.paper.mkdir()
        self.out.mkdir()
        (self.out / "table1.csv").write_text(TABLE1)
        self.allow = root / "allow.txt"
        self.allow.write_text("# comment line\n5   FRED's 5 p.m. price time\n2:00  release time\n")

    def tearDown(self):
        self.tmp.cleanup()

    def run_check(self, text):
        (self.paper / "03_method_results.md").write_text(text)
        outputs = cn.output_values([self.out])
        return cn.check(self.paper, outputs, cn.load_allowlist(self.allow))

    def statuses(self, text):
        return {shown: status for _, _, shown, _, status, _ in self.run_check(text)}

    def test_rounding_match(self):
        s = self.statuses("The mean gap is −0.22 pp, about 0.2 points, not 0.23 pp.")
        self.assertEqual(s["−0.22 pp"], "matched")
        self.assertEqual(s["0.2 points"], "matched")
        self.assertEqual(s["0.23 pp"], "unmatched")

    def test_unicode_minus_and_abs(self):
        s = self.statuses("Lower bound −1.00, or 1.00 points below zero; -1.00 too.")
        self.assertEqual(set(s.values()), {"matched"})

    def test_counts_must_be_exact(self):
        # 79 is in the output; 80 is not, even though 79.4 would round to it
        s = self.statuses("All 79 meetings, not 80 meetings.")
        self.assertEqual(s["79"], "matched")
        self.assertEqual(s["80"], "unmatched")

    def test_share_derived_forms(self):
        s = self.statuses("In 33 of 79 meetings (42%) the move was larger.")
        self.assertEqual(set(s.values()), {"matched"})

    def test_thousands_comma(self):
        (self.out / "sample.txt").write_text("All usable days | 3,651 | 1.44%\n")
        s = self.statuses("This left 3,651 usable daily moves (median 1.44%).")
        self.assertEqual(s, {"3,651": "matched", "1.44%": "matched"})

    def test_comments_placeholders_and_dates_ignored(self):
        text = ("---\ntitle: \"Evidence, 2016–2025\"\n---\n"
                "<!-- 12.34 in a comment -->\n"
                "[Report 9.99 here.] See Section 4 and Table 1.\n"
                "## 3.1 Measure\n"
                "On September 4, 2020 and March 17–18, from 2016 to 2025,\n"
                "see https://doi.org/10.1016/j.jfs.2019.100706 for details.\n")
        self.assertEqual(numbers(text), [])

    def test_month_year_is_not_a_date_number(self):
        # "December 2025" is a month and year; the year must not leave "25" behind
        self.assertEqual(numbers("From January 2016 through December 2025."), [])

    def test_line_numbers_survive_stripping(self):
        text = "<!-- a\nmulti-line\ncomment -->\nretrieved on December 13,\n2026. Of 7 days\n"
        self.assertEqual([i for i, *_ in cn.paper_numbers(text)], [5])

    def test_allowlist(self):
        s = self.statuses("Prices are recorded at 5 p.m.; statements come at 2:00 p.m. and 11:00 a.m.")
        self.assertEqual(s["5"], "allowlisted")
        self.assertEqual(s["2:00"], "allowlisted")
        self.assertEqual(s["11:00"], "unmatched")

    def test_exit_code(self):
        (self.paper / "03_method_results.md").write_text("The mean gap is −0.22 pp.\n")
        args = [str(self.out), "--paper", str(self.paper), "--allowlist", str(self.allow)]
        self.assertEqual(cn.main(args), 0)
        (self.paper / "02_data.md").write_text("We typed 3.14% by hand.\n")
        self.assertEqual(cn.main(args), 1)

    def test_references_skipped(self):
        (self.paper / "05_references.md").write_text("Lucca (2015). Journal, 70(1), 329–371.\n")
        self.assertEqual(self.run_check("Nothing here."), [])


if __name__ == "__main__":
    unittest.main()
