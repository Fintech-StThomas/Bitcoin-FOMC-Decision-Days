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
    - HTML comments <!-- -->, the YAML header, and bracketed placeholders with no
      digits ("[Month Year]", "[date]"); any bracket containing a digit is checked,
      even with letters in it ("[−1.00, 0.57]", "[CI: 8.88 to 7.77]")
    - URLs and DOIs; the reference list (paper/05_references.md)
    - heading numbers ("## 3.1 ...") and "Section 2", "Table 1", "Figure 1"
    - years 2000-2030, dates written with a month name ("March 17-18",
      "September 4, 2020") and ISO dates ("2020-04-29")
  Thousands commas (3,651), "%" and "pp" (also attached: "0.22pp") are formatting.
  A number with any other attached suffix ("1.5x", "79th") is not checked; it is
  listed in a warning line instead, so nothing is skipped silently.

MATCHING RULES
  1. A number with a unit (%, pp, point(s)) or decimals matches an output value that,
     rounded half-up to the number's displayed decimals, equals it (0.125 -> 0.13).
  2. A bare whole number with no unit (79, 33, 158) is a count: it must equal an
     output value exactly; 78.6 does not match 79.
  3. Derived forms, only for rows of a Table 1 file ("Statistic,Value") whose
     statistic starts with "Share": share x 100 (0.4177 -> 42%) and share x N,
     with N from "Meetings used (N)" (0.4177 x 79 = 33 meetings).
  4. Signs: a number written with a minus (- or −) only matches a negative output
     value and one written with "+" only a positive one. An unsigned number matches
     either sign ("a decrease of about 1 point" matches -1.0037), because the prose
     often carries the sign.
  5. Row-level files (any CSV with a decision_date column, e.g. matched_days_*.csv:
     one row per meeting) hold thousands of values, so a two-decimal number would
     often match one by chance. A number may match a row only if its paragraph
     (text between blank lines) contains a full date equal to that row's
     decision_date, before_date or after_date: "April 29, 2020", "March 17–18, 2020"
     or "2020-04-29". "The biggest gap, 10.34 points on April 29, 2020" passes;
     the same 10.34 without the date does not.
  6. One specification per paragraph (each table row counts as a paragraph): summary tables named table1_* each hold one
     specification (offset, window). Among the numbers of a paragraph that match
     only table1_* files, the paragraph is assigned the table1 file that matches
     the most of them; a number that matches only a different table1 file is
     unmatched, and the report names both files. So "+0.22 pp (95% CI −0.57 to
     1.00)" fails twice over: +0.22 exists only as one meeting's gap in a
     matched_days file (no date in the paragraph), and −0.57 is the two-day
     window's median while 1.00 belongs to the main specification. Numbers that
     also match a non-table1 summary file (section2_sample.txt) or a dated row are
     not affected by this rule.
  7. Numbers listed in paper/number_allowlist.txt (fixed constants such as 5 p.m.)
     are accepted. An entry matches only a number with the same sign ("95" does not
     accept "−95%"). Entries can be scoped: "5 context=p.m." only accepts a 5 that
     is followed by "p.m.", "100 before=×" only one preceded by "×" (spaces
     ignored), "58 file=01_introduction.md" only one in that section.
  The summary line counts numbers matched only through row-level files, and
  --show-matches names the file each number matched.
"""

import argparse
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).parent
SKIP_FILES = {"05_references.md"}
MONTHS = ("January|February|March|April|May|June|July|August|September|"
          "October|November|December")
MONTH_NUMBER = {m: i for i, m in enumerate(MONTHS.split("|"), start=1)}
DATE_COLUMNS = ("decision_date", "before_date", "after_date")
NUMBER = re.compile(
    r"(?<![\w.,:])"                      # not part of a word, decimal or time
    r"([-−+]?)"                          # sign: -, − or +
    r"(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?"  # 3,651 or 3651, optional decimals
    r"(?!\.\d)"
    r"(pp\b|(?!\w|:\d)\s*(?:%|pp\b|percentage points?\b|points?\b))?"  # unit
    r"(?!\w|:\d)")                       # "7:" is a number, "7:30" is not
# a number with letters attached that are not a unit ("1.5x", "79th"): not checked, warned
ATTACHED = re.compile(r"(?<![\w.,:])[-−+]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?!pp\b)[A-Za-z]+\w*")
TIME = re.compile(r"(?<![\w.])\d{1,2}:\d{2}(?!\d)")
# "March 17–18", "May 4, 2020", "April 29,\n2020": month-name dates, stripped before checking
MONTH_DATE = re.compile(rf"\b({MONTHS})\s+(\d{{1,2}}\b(?:\s*(?:–|-|and)\s*\d{{1,2}}\b)*)"
                        rf"(?:,?\s*(\d{{4}})\b)?")
ISO_DATE = re.compile(r"(?<![\w.-])(\d{4})-(\d{2})-(\d{2})(?![\w-])")


def blank(match):
    """Replace a span with the same number of newlines, so line numbers stay right."""
    return "\n" * match.group(0).count("\n")


def spaces(match):
    """Replace a span with a space, keeping its newlines."""
    return " " + blank(match)


def strip_hidden(text):
    """Remove the YAML header and HTML comments (keeping line numbers)."""
    text = re.sub(r"\A---\n.*?\n---", blank, text, flags=re.S)        # YAML header
    return re.sub(r"<!--.*?-->", blank, text, flags=re.S)             # comments


def clean_paper(text):
    text = strip_hidden(text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)              # [link](url) -> link
    text = re.sub(r"\[[^\]\d]*\]", blank, text)                       # [placeholders] without digits
    text = re.sub(r"https?://\S+|\bdoi:\s*\S+|\b10\.\d{4,}/\S+", spaces, text)
    text = re.sub(r"^(#+\s*)\d+(?:\.\d+)*\.?", r"\1", text, flags=re.M)  # heading numbers
    text = re.sub(r"\b(?:Sections?|Tables?|Figures?)\s+\d+(?:\.\d+)*", spaces, text)
    text = MONTH_DATE.sub(spaces, text)                               # "March 17–18", "May 4, 2020"
    text = ISO_DATE.sub(spaces, text)                                 # "2020-04-29"
    return text


def paragraphs(text):
    """Return (para, dates): para[i] is the paragraph number of line i (1-based; index 0
    unused) and dates maps a paragraph number to the ISO dates written in it. Paragraphs
    are separated by blank lines; the YAML header and comments count as blank. Each
    Markdown table row (a line starting with "|") is its own paragraph, so a table may
    report one specification per row. Only full
    dates count: "April 29, 2020", "March 17–18, 2020" (both days) or "2020-04-29"."""
    text = strip_hidden(text)
    para, n, prev_blank = [0], 0, True
    for line in text.split("\n"):
        is_blank = not line.strip()
        is_table_row = line.lstrip().startswith("|")
        if is_table_row or (not is_blank and prev_blank):
            n += 1
        para.append(n)
        prev_blank = is_blank or is_table_row
    dates = {}
    for m in MONTH_DATE.finditer(text):
        if m.group(3):
            for day in re.findall(r"\d+", m.group(2)):
                iso = f"{m.group(3)}-{MONTH_NUMBER[m.group(1)]:02d}-{int(day):02d}"
                dates.setdefault(para[line_of(text, m.start())], set()).add(iso)
    for m in ISO_DATE.finditer(text):
        dates.setdefault(para[line_of(text, m.start())], set()).add(m.group(0))
    return para, dates


def parse_number(m):
    """Return (shown text, value, decimals, has_unit, sign) for a NUMBER match.
    sign is -1 (written with - or −), +1 (written with +) or 0 (unsigned)."""
    digits, decimals, unit = m.group(2).replace(",", ""), m.group(3) or "", m.group(4)
    sign = {"": 0, "+": 1}.get(m.group(1), -1)
    return (" ".join(m.group(0).split()), float(digits + decimals),
            max(len(decimals) - 1, 0), bool(unit), sign)


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def paper_numbers(text):
    """Yield (line, shown, key, value, decimals, has_unit, sign, after, before) for one
    section. `after` is the text that follows the number's digits and `before` the text
    in front of it (and its sign); both are used by allowlist contexts. The whole section
    is scanned at once, so a unit on the next line ("about 1\npoint") still counts."""
    text = clean_paper(text)
    found = [(m.start(), m.group(0), m.group(0), None, 0, False, 0, text[m.end():],
              text[:m.start()]) for m in TIME.finditer(text)]
    text = TIME.sub(lambda m: " " * len(m.group(0)), text)            # keep offsets
    for m in NUMBER.finditer(text):
        shown, value, dp, unit, sign = parse_number(m)
        if dp == 0 and 2000 <= value <= 2030 and "," not in m.group(2) and not sign:
            continue                                                  # a year
        key = m.group(2).replace(",", "") + (m.group(3) or "")
        end = m.end(3) if m.group(3) else m.end(2)
        found.append((m.start(), shown, key, value, dp, unit, sign, text[end:],
                      text[:m.start()]))
    for pos, *rest in sorted(found, key=lambda r: r[0]):
        yield (line_of(text, pos), *rest)


def attached_suffixes(text):
    """Return [(line, shown)] for numbers with a non-unit suffix attached ("1.5x")."""
    text = clean_paper(text)
    return [(line_of(text, m.start()), m.group(0)) for m in ATTACHED.finditer(text)]


def text_values(text):
    text = re.sub(r"\d{4}-\d{2}-\d{2}", " ", text)                    # ISO dates
    text = TIME.sub(" ", text)
    return [float(m.group(0).replace(",", "").replace("−", "-")) for m in re.finditer(
        r"(?<![\w.])[-−]?(?:\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)",
        text)]


def numeric_columns(df):
    return [pd.to_numeric(df[c], errors="coerce") for c in df.columns
            if not pd.api.types.is_bool_dtype(df[c])]               # True/False is not 1/0


def csv_values(path):
    """Return (values, rows). rows is None for a summary file; for a row-level file
    (one row per meeting, with a decision_date column) it is a list of
    (dates, values, decision_date) per row, dates being the set of the row's
    decision/before/after dates."""
    df = pd.read_csv(path)
    cols = numeric_columns(df)
    values = [v for col in cols for v in col.dropna().tolist()]
    if list(df.columns) == ["Statistic", "Value"]:                   # Table 1: derived forms
        stat = dict(zip(df["Statistic"], pd.to_numeric(df["Value"], errors="coerce")))
        n = stat.get("Meetings used (N)")
        for name, v in stat.items():
            if str(name).startswith("Share") and pd.notna(v):
                values.append(v * 100)
                if pd.notna(n):
                    values.append(v * n)
    if "decision_date" not in df.columns:
        return values, None
    date_cols = [pd.to_datetime(df[c], errors="coerce") for c in DATE_COLUMNS if c in df]
    rows = []
    for i in range(len(df)):
        dates = [d[i].strftime("%Y-%m-%d") if pd.notna(d[i]) else None for d in date_cols]
        rows.append(({d for d in dates if d}, [c[i] for c in cols if pd.notna(c[i])],
                     dates[0] or "?"))
    return values, rows


def is_table1(path, rows):
    return rows is None and Path(path).name.startswith("table1")


def output_values(paths):
    """Return {file path: (values, is_row_level, rows)}, summary files first.
    rows is None for summary files, else a list of (dates, values, decision_date)."""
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
            values, rows = (csv_values(f) if f.suffix == ".csv"
                            else (text_values(f.read_text()), None))
        except (pd.errors.EmptyDataError, pd.errors.ParserError, UnicodeDecodeError):
            values, rows = text_values(f.read_text(errors="ignore")), None
        out[str(f)] = (values, rows is not None, rows)
    return dict(sorted(out.items(), key=lambda kv: kv[1][1]))


def split_sign(token):
    """'−7' -> ('7', -1), '+7' -> ('7', 1), '7' -> ('7', 0)."""
    if token[:1] in ("-", "−", "+"):
        return token[1:], (1 if token[0] == "+" else -1)
    return token, 0


def load_allowlist(path):
    """Return a list of allowlist entries (dicts with number, sign, file, context,
    before, reason).

    One entry per line: [SIGN]NUMBER [file=NAME.md] [context=WORD] [before=TEXT] reason.
    Lines starting with # are comments. An entry without a sign only accepts an
    unsigned number; "−95" only accepts "−95". file= limits the entry to one paper
    section; context= requires the number to be followed directly by WORD (after
    spaces or a hyphen), e.g. "5 context=p.m." or "30 context=minute" (matches
    "30-minute"); before= requires the text in front of the number, with spaces
    removed, to end with TEXT, e.g. "100 before=×" for "× 100"."""
    allowed = []
    if path and Path(path).exists():
        for line in Path(path).read_text().splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            tokens = line.split()
            number, sign = split_sign(tokens[0].replace(",", ""))
            entry = {"number": number, "sign": sign, "file": None, "context": None,
                     "before": None}
            rest = tokens[1:]
            while rest and rest[0].startswith(("file=", "context=", "before=")):
                name, _, value = rest.pop(0).partition("=")
                entry[name] = value
            entry["reason"] = " ".join(rest)
            allowed.append(entry)
    return allowed


def allow_reason(key, section, after, allowed, sign=0, before=""):
    """Return the reason of the first allowlist entry that covers this number, else None."""
    for e in allowed:
        if (e["number"] != key or e.get("sign", 0) != sign
                or (e["file"] and e["file"] != section)):
            continue
        if e["context"]:
            pattern = r"[\s\-–]*" + re.escape(e["context"])
            if e["context"][-1].isalnum():
                pattern += r"(?!\w)"
            if not re.match(pattern, after):
                continue
        if e.get("before") and not re.sub(r"\s+", "", before[-60:]).endswith(e["before"]):
            continue
        return e["reason"] or "allowlisted"
    return None


def rounded(v, dp):
    """Round |v| half-up to dp decimals (0.125 -> 0.13)."""
    return Decimal(repr(abs(float(v)))).quantize(Decimal(1).scaleb(-dp), rounding=ROUND_HALF_UP)


def matches(value, dp, unit, values, sign=0):
    """True if any of `values` matches the paper number (see MATCHING RULES).
    sign -1 needs a negative output value, +1 a positive one, 0 accepts either."""
    target = Decimal(repr(value)).quantize(Decimal(1).scaleb(-dp), rounding=ROUND_HALF_UP)
    exact = dp == 0 and not unit
    for v in values:
        if (sign < 0 and not v < 0) or (sign > 0 and not v > 0):
            continue
        if exact:
            if abs(abs(v) - value) < 1e-9:
                return True
        elif rounded(v, dp) == target:
            return True
    return False


def label(path):
    return Path(path).stem


def classify(value, dp, unit, sign, outputs, dates):
    """Return (other, table1s, row_file, undated_row) for one paper number:
    other: first non-table1 summary file that matches (or None); table1s: list of
    table1 files that match; row_file: first row-level file with a matching value in a
    row dated in the paragraph (`dates`); undated_row: (file, date) of a matching row
    whose date is not in the paragraph, for the report."""
    other, table1s, row_file, undated_row = None, [], None, None
    for name, (values, row_level, rows) in outputs.items():
        if not row_level:
            if matches(value, dp, unit, values, sign):
                if is_table1(name, rows):
                    table1s.append(name)
                elif other is None:
                    other = name
            continue
        for row_dates, row_values, decision in rows:
            if row_file is None and row_dates & dates and matches(value, dp, unit, row_values, sign):
                row_file = name
            if undated_row is None and matches(value, dp, unit, row_values, sign):
                undated_row = (name, decision)
    return other, table1s, row_file, undated_row


def check(paper_dir, outputs, allowed):
    """Return list of (section, line no., shown, line text, status, source).
    For an unmatched number, source is None or a short reason."""
    results = []
    for f in sorted(Path(paper_dir).glob("*.md")):
        if f.name in SKIP_FILES:
            continue
        text = f.read_text()
        raw = text.splitlines()
        para, para_dates = paragraphs(text)
        rows, pending = [], {}          # pending: paragraph -> [(row index, table1s, row_file)]
        for i, shown, key, value, dp, unit, sign, after, before in paper_numbers(text):
            row = [f.name, i, shown, raw[i - 1].strip(), "unmatched", None]
            reason = allow_reason(key, f.name, after, allowed, sign, before)
            if reason:
                row[4:] = ["allowlisted", reason]
            elif value is not None:
                dates = para_dates.get(para[i], set())
                other, table1s, row_file, undated = classify(value, dp, unit, sign,
                                                             outputs, dates)
                if other:
                    row[4:] = ["matched", other]
                elif table1s:
                    pending.setdefault(para[i], []).append((len(rows), table1s, row_file))
                elif row_file:
                    row[4:] = ["matched", row_file]
                elif undated:
                    row[5] = (f"matches only a row of {label(undated[0])} "
                              f"(decision {undated[1]}); that date is not in the paragraph")
            rows.append(row)
        # one Table 1 specification per paragraph: the table1 file matching the most numbers
        for items in pending.values():
            counts = {}
            for _, table1s, _ in items:
                for name in table1s:
                    counts[name] = counts.get(name, 0) + 1
            best = max(counts, key=lambda n: (counts[n], -list(outputs).index(n)))
            for idx, table1s, row_file in items:
                if best in table1s:
                    rows[idx][4:] = ["matched", best]
                elif row_file:
                    rows[idx][4:] = ["matched", row_file]
                else:
                    rows[idx][5] = (f"matches {' / '.join(map(label, table1s))} only; "
                                    f"paragraph uses {label(best)}")
        results += [tuple(r) for r in rows]
    return results


def suffix_warnings(paper_dir):
    """Return [(section, line, shown)] for numbers skipped because of an attached suffix."""
    return [(f.name, i, shown)
            for f in sorted(Path(paper_dir).glob("*.md")) if f.name not in SKIP_FILES
            for i, shown in attached_suffixes(f.read_text())]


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
    for section, i, shown in suffix_warnings(a.paper):
        print(f"Warning: {section} line {i}: {shown!r} has an attached suffix and was "
              f"not checked (write the unit separately or check it by hand)")

    for section in dict.fromkeys(r[0] for r in results):
        rows = [r for r in results if r[0] == section]
        bad = [r for r in rows if r[4] == "unmatched"]
        print(f"{section}: {len(rows)} numbers, {len(bad)} unmatched")
        for _, i, shown, line, status, source in rows:
            if status == "unmatched":
                print(f"  line {i:3d}: {shown:10s} | {line}")
                if source:
                    print(f"            {'':10s}   ({source})")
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
