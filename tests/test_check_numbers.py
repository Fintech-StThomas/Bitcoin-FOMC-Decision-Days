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
95% CI upper (pp),0.5725038526160918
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
        self.scoped = root / "scoped.txt"
        self.scoped.write_text("5 context=p.m.  price time\n"
                               "30 context=minute  literature window\n"
                               "58 file=01_introduction.md  literature fact\n")

    def tearDown(self):
        self.tmp.cleanup()

    def run_check(self, text, allow=None, name="03_method_results.md"):
        (self.paper / name).write_text(text)
        outputs = cn.output_values([self.out])
        return cn.check(self.paper, outputs, cn.load_allowlist(allow or self.allow))

    def statuses(self, text, allow=None, name="03_method_results.md"):
        return {shown: status for _, _, shown, _, status, _
                in self.run_check(text, allow, name)}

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

    def test_signs_must_agree(self):
        # the review's example: Table 1 has mean -0.2156 and CI -1.0037 to 0.5725
        s = self.statuses("The mean gap is +0.22 pp (95% CI: −0.57 to 1.00).")
        self.assertEqual(s["+0.22 pp"], "unmatched")
        self.assertEqual(s["−0.57"], "unmatched")
        args = [str(self.out), "--paper", str(self.paper), "--allowlist", str(self.allow)]
        self.assertEqual(cn.main(args), 1)

    def test_explicit_signs_match_same_sign(self):
        s = self.statuses("The mean gap is −0.22 pp (CI: -1.00 to +0.57).")
        self.assertEqual(set(s.values()), {"matched"})

    def test_unsigned_accepts_either_sign_and_unit_on_next_line(self):
        s = self.statuses("It rules out a decrease larger than about 1\npoint, or 0.22 pp.")
        self.assertEqual(s, {"1 point": "matched", "0.22 pp": "matched"})

    def test_scoped_allowlist(self):
        s = self.statuses("Prices at 5 p.m. over a 30-minute window; 5 days; 30 days; 58 assets.",
                          allow=self.scoped)
        self.assertEqual(s["5"], "unmatched")       # the 5 in "5 days"
        self.assertEqual(s["58"], "unmatched")      # wrong section
        results = self.run_check("Prices at 5 p.m. over a 30-minute window; 5 days; 30 days.",
                                 allow=self.scoped)
        got = [(shown, status) for _, _, shown, _, status, _ in results]
        self.assertEqual(got, [("5", "allowlisted"), ("30", "allowlisted"),
                               ("5", "unmatched"), ("30", "unmatched")])
        s = self.statuses("They study 58 digital assets.", allow=self.scoped,
                          name="01_introduction.md")
        self.assertEqual(s["58"], "allowlisted")

    def test_numeric_brackets_checked(self):
        self.assertEqual(numbers("CI [−1.00, 0.57] and [Month Year] and [date 9]."),
                         ["−1.00", "0.57"])
        s = self.statuses("CI [−1.00, 9.99].")
        self.assertEqual(s, {"−1.00": "matched", "9.99": "unmatched"})

    def test_attached_units_and_warnings(self):
        s = self.statuses("The gap is −0.22pp, 42%, about 1.5x, the 79th meeting.")
        self.assertEqual(s, {"−0.22pp": "matched", "42%": "matched"})
        self.assertEqual([shown for _, shown in cn.attached_suffixes(
            "The gap is −0.22pp, about 1.5x, the 79th meeting.")], ["1.5x", "79th"])
        warned = cn.suffix_warnings(self.paper)
        self.assertEqual([w[2] for w in warned], ["1.5x", "79th"])

    def test_outputs_keyed_by_full_path(self):
        for sub, value in (("a", "1.23"), ("b", "4.56")):
            (self.out / sub).mkdir()
            (self.out / sub / "same.txt").write_text(f"value {value}\n")
        outputs = cn.output_values([self.out / "a", self.out / "b"])
        self.assertEqual(len(outputs), 2)   # same file name, both kept
        (self.paper / "03_method_results.md").write_text("Values 1.23 and 4.56.")
        res = cn.check(self.paper, outputs, [])
        self.assertEqual([r[4] for r in res], ["matched", "matched"])

    def test_boolean_columns_not_numbers(self):
        (self.out / "rows.csv").write_text("decision_date,included,gap_pp\n"
                                           "2016-01-27,True,2.5\n2016-03-16,False,3.5\n")
        values, row_level = cn.csv_values(self.out / "rows.csv")
        self.assertTrue(row_level)
        self.assertEqual(sorted(values), [2.5, 3.5])

    def test_round_half_up(self):
        (self.out / "half.txt").write_text("x 0.125 y 2.675\n")
        s = self.statuses("Values 0.13 and 2.68, not 0.12.")
        self.assertEqual(s, {"0.13": "matched", "2.68": "matched", "0.12": "unmatched"})


if __name__ == "__main__":
    unittest.main()
