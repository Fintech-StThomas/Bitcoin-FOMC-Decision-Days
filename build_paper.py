"""
Merge the section files in paper/ into one draft and report progress.

USAGE
  python build_paper.py            -> paper_draft.md (+ paper_draft.docx if pandoc is installed)

It also prints, for each section:
  - main-text words (tables, comments and headings excluded)
  - estimated pages (~500 words per page)
  - number of unfilled [placeholders] left
Target from the assignment: 4–6 pages of main text (~2,000–3,000 words),
excluding title, abstract, tables, figures, references and appendix.
"""

import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent
SECTIONS = sorted((ROOT / "paper").glob("[0-9][0-9]_*.md"))
MAIN_TEXT = {"01", "02", "03", "04"}   # sections counted toward the page limit
WORDS_PER_PAGE = 500


def strip_for_count(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)        # comments
    text = re.sub(r"^---.*?---", "", text, flags=re.S)        # YAML header
    lines = [l for l in text.splitlines()
             if not l.lstrip().startswith(("|", "#", ">"))]   # tables, headings, formulas
    return " ".join(lines)


def main():
    parts, total = [], 0
    print(f"{'Section':32s} {'Words':>6s} {'Pages':>6s} {'Blanks':>7s}")
    for f in SECTIONS:
        text = f.read_text()
        parts.append(text.strip())
        words = len(strip_for_count(text).split())
        blanks = len(re.findall(r"\[[^\]]*\]", re.sub(r"<!--.*?-->", "", text, flags=re.S)))
        counted = f.name[:2] in MAIN_TEXT
        total += words if counted else 0
        flag = "" if counted else "  (not counted)"
        print(f"{f.name:32s} {words:6d} {words / WORDS_PER_PAGE:6.1f} {blanks:7d}{flag}")
    print(f"{'MAIN TEXT TOTAL':32s} {total:6d} {total / WORDS_PER_PAGE:6.1f}   target 4–6 pages")

    out = ROOT / "paper_draft.md"
    out.write_text("\n\n".join(parts) + "\n")
    print(f"\nWrote {out.name}")
    if shutil.which("pandoc"):
        subprocess.run(["pandoc", str(out), "-o", str(ROOT / "paper_draft.docx")], check=True)
        print("Wrote paper_draft.docx")


if __name__ == "__main__":
    main()
