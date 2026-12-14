"""
Check that every number typed into paper/*.md comes from a generated output file.

USAGE
  python check_numbers.py                       -> compare paper/ with every *.csv, *.txt, *.md in output/
  python check_numbers.py output/ other/file.txt
  python check_numbers.py output/ --show-matches   (also list which file each number came from)

Exit code 0 if every number is matched or allowlisted, 1 otherwise.
Section 2's table comes from describe_sample.py, so run it with
--out output/section2_sample.txt before checking.

WHAT IS CHECKED
  Every number in the paper text and tables, except:
    - HTML comments <!-- -->, [bracketed placeholders], the YAML header
    - URLs and DOIs; the reference list (paper/05_references.md)
    - heading numbers ("## 3.1 ...") and "Section 2", "Table 1", "Figure 1"
    - years 2000-2030 and dates written with a month name ("March 17-18", "September 4, 2020")
  Formatting is ignored: unicode minus (−), thousands commas (3,651), "%" and "pp".

MATCHING RULES
  1. A number with a unit (%, pp, point(s)) or decimals matches if any output value,
     rounded to the number's displayed decimals, equals it. Absolute values are
     compared, so "−0.22" and "0.22 points" both match -0.2156.
  2. A bare whole number with no unit (79, 33, 158) is a count: it must equal an
     output value exactly; 78.6 does not match 79.
  3. Derived forms, only for rows of a Table 1 file ("Statistic,Value") whose
     statistic starts with "Share": share x 100 (0.4177 -> 42%) and share x N,
     with N from "Meetings used (N)" (0.4177 x 79 = 33 meetings).
  4. Numbers listed in paper/number_allowlist.txt (fixed constants such as 5 p.m.)
     are accepted.
  Summary files (Table 1, text output) are searched before row-level files (one row
  per meeting, e.g. matched_days_*.csv). Row-level files hold thousands of values,
  so a two-decimal number can match one by chance: the summary line counts those
  matches, and --show-matches names the file so they can be checked by eye.
"""

import argparse
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).parent
SKIP_FILES = {"05_references.md"}
MONTHS = ("January|February|March|April|May|June|July|August|September|"
          "October|November|December")
NUMBER = re.compile(
    r"(?<![\w.,:])"                      # not part of a word, decimal or time
    r"([-−]?)"                           # sign (ignored when matching)
    r"(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?"  # 3,651 or 3651, optional decimals
    r"(?![\w:])(?!\.\d)"
    r"(\s*(?:%|pp\b|percentage points?\b|points?\b))?")
TIME = re.compile(r"(?<![\w.])\d{1,2}:\d{2}(?!\d)")


def blank(match):
    """Replace a span with the same number of newlines, so line numbers stay right."""
    return "\n" * match.group(0).count("\n")


def spaces(match):
    """Replace a span with a space, keeping its newlines."""
    return " " + blank(match)


def clean_paper(text):
    text = re.sub(r"\A---\n.*?\n---", blank, text, flags=re.S)        # YAML header
    text = re.sub(r"<!--.*?-->", blank, text, flags=re.S)             # comments
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)              # [link](url) -> link
    text = re.sub(r"\[[^\]]*\]", blank, text)                         # [placeholders]
    text = re.sub(r"https?://\S+|\bdoi:\s*\S+|\b10\.\d{4,}/\S+", spaces, text)
    text = re.sub(r"^(#+\s*)\d+(?:\.\d+)*\.?", r"\1", text, flags=re.M)  # heading numbers
    text = re.sub(r"\b(?:Sections?|Tables?|Figures?)\s+\d+(?:\.\d+)*", spaces, text)
    text = re.sub(rf"\b(?:{MONTHS})\s+\d{{1,2}}\b(?:\s*(?:–|-|and)\s*\d{{1,2}}\b)*"
                  rf"(?:,\s*\d{{4}}\b)?", spaces, text)               # "March 17–18", "May 4, 2020"
    return text


def parse_number(m):
    """Return (shown text, value, decimals, has_unit) for a NUMBER match."""
    digits, decimals, unit = m.group(2).replace(",", ""), m.group(3) or "", m.group(4)
    return (m.group(0).strip(), float(digits + decimals), max(len(decimals) - 1, 0),
            bool(unit))


def paper_numbers(text):
    """Yield (line number, shown text, key, value, decimals, has_unit) for one section."""
    for i, line in enumerate(clean_paper(text).splitlines(), 1):
        for m in TIME.finditer(line):
            yield i, m.group(0), m.group(0), None, 0, False
        line = TIME.sub(" ", line)
        for m in NUMBER.finditer(line):
            shown, value, dp, unit = parse_number(m)
            if dp == 0 and 2000 <= value <= 2030 and "," not in m.group(2):
                continue                                              # a year
            key = m.group(2).replace(",", "") + (m.group(3) or "")
            yield i, shown, key, value, dp, unit


def text_values(text):
    text = re.sub(r"\d{4}-\d{2}-\d{2}", " ", text)                    # ISO dates
    text = TIME.sub(" ", text)
    return [float(m.group(0).replace(",", "")) for m in re.finditer(
        r"(?<![\w.])(?:\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)", text)]


def csv_values(path):
    """Return (values, is_row_level). Row-level files have one row per meeting."""
    df = pd.read_csv(path)
    values = []
    for col in df.columns:
        values += pd.to_numeric(df[col], errors="coerce").dropna().tolist()
    if list(df.columns) == ["Statistic", "Value"]:                   # Table 1: derived forms
        stat = dict(zip(df["Statistic"], pd.to_numeric(df["Value"], errors="coerce")))
        n = stat.get("Meetings used (N)")
        for name, v in stat.items():
            if str(name).startswith("Share") and pd.notna(v):
                values.append(v * 100)
                if pd.notna(n):
                    values.append(v * n)
    return values, "decision_date" in df.columns


def output_values(paths):
    """Return {file name: (values, is_row_level)}, summary files first."""
    files = []
    for p in map(Path, paths):
        if p.is_dir():
            files += sorted(f for f in p.iterdir() if f.suffix in {".csv", ".txt", ".md"})
        elif p.exists():
            files.append(p)
        else:
            print(f"Warning: {p} not found")
    out = {}
    for f in files:
        try:
            out[f.name] = (csv_values(f) if f.suffix == ".csv"
                           else (text_values(f.read_text()), False))
        except (pd.errors.EmptyDataError, pd.errors.ParserError, UnicodeDecodeError):
            out[f.name] = (text_values(f.read_text(errors="ignore")), False)
    return dict(sorted(out.items(), key=lambda kv: kv[1][1]))


def load_allowlist(path):
    """One entry per line: number, then the reason. Lines starting with # are comments."""
    allowed = {}
    if path and Path(path).exists():
        for line in Path(path).read_text().splitlines():
            if line.strip() and not line.lstrip().startswith("#"):
                number, _, reason = line.strip().partition(" ")
                allowed[number.replace(",", "")] = reason.strip()
    return allowed


def find_match(value, dp, unit, outputs):
    """Return the name of the first output file with a matching value, else None."""
    target = f"{abs(value):.{dp}f}"
    exact = dp == 0 and not unit
    for name, (values, _) in outputs.items():
        for v in values:
            if exact:
                if abs(abs(v) - value) < 1e-9:
                    return name
            elif f"{abs(v):.{dp}f}" == target:
                return name
    return None


def check(paper_dir, outputs, allowed):
    """Return list of (section, line no., shown, line text, status, source)."""
    results = []
    for f in sorted(Path(paper_dir).glob("*.md")):
        if f.name in SKIP_FILES:
            continue
        text = f.read_text()
        raw = text.splitlines()
        for i, shown, key, value, dp, unit in paper_numbers(text):
            if key in allowed:
                status, source = "allowlisted", allowed[key]
            elif value is None:
                status, source = "unmatched", None
            else:
                source = find_match(value, dp, unit, outputs)
                status = "matched" if source else "unmatched"
            results.append((f.name, i, shown, raw[i - 1].strip(), status, source))
    return results


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("outputs", nargs="*", default=[str(ROOT / "output")],
                    help="output files or folders (default: output/)")
    ap.add_argument("--paper", default=str(ROOT / "paper"))
    ap.add_argument("--allowlist", default=str(ROOT / "paper" / "number_allowlist.txt"))
    ap.add_argument("--show-matches", action="store_true")
    a = ap.parse_args(argv)

    outputs = output_values(a.outputs)
    if not outputs:
        print("Warning: no output files found; every number will be unmatched.")
    results = check(a.paper, outputs, load_allowlist(a.allowlist))

    for section in dict.fromkeys(r[0] for r in results):
        rows = [r for r in results if r[0] == section]
        bad = [r for r in rows if r[4] == "unmatched"]
        print(f"{section}: {len(rows)} numbers, {len(bad)} unmatched")
        for _, i, shown, line, status, source in rows:
            if status == "unmatched":
                print(f"  line {i:3d}: {shown:10s} | {line}")
            elif a.show_matches:
                print(f"  line {i:3d}: {shown:10s}   {status}: {source}")

    n_bad = sum(r[4] == "unmatched" for r in results)
    n_allow = sum(r[4] == "allowlisted" for r in results)
    n_rows = sum(r[4] == "matched" and outputs[r[5]][1] for r in results)
    print(f"\n{len(results)} numbers checked against {len(outputs)} output files: "
          f"{len(results) - n_bad - n_allow} matched ({n_rows} only in row-level files; "
          f"check those with --show-matches), {n_allow} allowlisted, {n_bad} unmatched.")
    return 1 if n_bad else 0


if __name__ == "__main__":
    sys.exit(main())
