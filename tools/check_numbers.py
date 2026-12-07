"""Check that every number in a paper's text is one the frozen report states, or is listed as new.

    python tools/check_numbers.py                # both papers
    python tools/check_numbers.py p1-thermal     # one

A paper may only quote what the report (source/mars_global_mosaic.tex, KB-traced) already says, until a number has
its own source. Numbers are read from the text and math of each paper, with comments, labels, references, citation
keys and figure paths removed, and compared as written (thousands separators normalised) with the numbers in the
report. A number that is new on purpose goes in papers/<paper>/new-numbers.txt, one per line, followed by the script
or log it comes from; the check fails on any other number not in the report.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "source" / "mars_global_mosaic.tex"
PAPERS = ["p1-thermal", "p2-landforms", "p3-detectors"]

COMMENT = re.compile(r"(?<!\\)%.*")
# citealt and the alias commands added 2026-12-06: a year in \citealt{Archinal2018} was read as a number of the text
NOISE = re.compile(r"\\(?:author|label|ref|eqref|citep?|citet|citealp|citealt|citetalias|citepalias|defcitealias|"
                   r"includegraphics|uat|hyphenation|graphicspath|"
                   r"bibliography|bibliographystyle|setlength|vspace|email|affiliation|hypersetup)"
                   r"(?:\[[^\]]*\])?\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}(?:\{[^{}]*\})?")
SIZES = re.compile(r"\[(?:width|height)=[^\]]*\]|\{(?:0\.\d+)?\\(?:textwidth|columnwidth)\}|[\d.]+pt")
NUMBER = re.compile(r"\d+(?:,\d{3})*(?:\.\d+)?")


def numbers(tex):
    body = tex.split("\\begin{document}", 1)[-1]
    text = "\n".join(COMMENT.sub("", ln) for ln in body.splitlines())
    text = text.replace("{,}", ",")
    text = NOISE.sub(" ", text)
    text = SIZES.sub(" ", text)
    return set(NUMBER.findall(text))


def main():
    papers = sys.argv[1:] or PAPERS
    report = numbers(SOURCE.read_text(encoding="utf-8"))
    ok = True
    for paper in papers:
        d = ROOT / "papers" / paper
        allowed = set()
        allow = d / "new-numbers.txt"
        if allow.exists():
            allowed = {ln.split()[0] for ln in allow.read_text(encoding="utf-8").splitlines()
                       if ln.strip() and not ln.startswith("#")}
        found = set()
        for f in [d / f"{paper}.tex"] + sorted(d.glob("*-supplement.tex")):  # a supplement is checked with its paper
            found |= numbers(f.read_text(encoding="utf-8"))
        for f in sorted(d.glob("icarus/*.txt")):  # the journal's highlights and keywords, '#' lines being notes
            found |= numbers("\n".join(ln for ln in f.read_text(encoding="utf-8").splitlines() if not ln.startswith("#")))
        new = sorted(found - report - allowed, key=lambda s: float(s.replace(",", "")))
        print(f"{paper}: {len(found)} distinct numbers; not in the report and not listed as new: {new or 'none'}")
        ok = ok and not new
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
