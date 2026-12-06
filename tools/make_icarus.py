"""Generate each paper's Icarus manuscript (Elsevier's elsarticle class) from its AASTeX source.

    python tools/make_icarus.py           # write papers/<paper>/icarus/<doc>.tex for every paper and supplement
    python tools/make_icarus.py --check   # render into a scratch directory and fail if a committed copy differs

The AASTeX files are the one authority: edit them, never papers/*/icarus/*.tex, then rerun this script. CI runs
--check, so a stale Icarus copy fails the build. The Icarus files keep the source's file names inside icarus/, so
Paper II and its supplement still read each other's labels through xr.

What changes, and nothing else:
  * class and preamble: elsarticle (two-column 5p, author-year), line numbers, hyperref, xr-hyper for xr; AASTeX's
    \\shorttitle, \\shortauthors and \\journalinfo dropped; paths one level deeper;
  * front matter: title, author, e-mail, affiliation and abstract go into elsarticle's frontmatter, the author's
    ORCID iD (AASTeX's \\author[ORCID]) becoming a footnote, as elsarticle has no field for it; the UAT keywords
    give way to icarus/keywords.txt (the highlights stay a separate file, as Icarus asks);
  * the acknowledgments environment becomes a section; \\facilities and \\software print as labelled lines;
  * the bibliography style becomes elsarticle-harv.
Every change is a replacement that must match exactly once, so a change to the source's front matter fails loudly.
"""
import argparse
import difflib
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPERS = ["p1-thermal", "p2-landforms", "p3-detectors"]
AFFILIATION = "Florida Institute of Technology, Melbourne, FL 32901, USA"
AFFIL_KEYS = ("organization={Florida Institute of Technology}, city={Melbourne}, state={FL}, postcode={32901}, "
              "country={USA}")
PREAMBLE_EXTRA = r"""\usepackage{graphicx}
\usepackage{lineno}
\usepackage{microtype}
\setlength{\emergencystretch}{1.5em}   % elsarticle's narrower columns: let long words such as HRSC/MOLA wrap
\newcommand{\facilities}[1]{\par\medskip\noindent\textit{Facilities:} #1\par}   % AASTeX's, as a labelled line
\newcommand{\software}[1]{\par\noindent\textit{Software:} #1\par}
"""


def once(text, old, new, what):
    n = text.count(old)
    if n != 1:
        sys.exit(f"{what}: expected one match, found {n}: {old[:80]!r}")
    return text.replace(old, new)


def braced(text, start):
    """The index just past the group whose opening brace is the first '{' at or after `start`."""
    i = text.index("{", start)
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
            if depth == 0:
                return j + 1
    sys.exit("unbalanced braces")


def command(text, name, what):
    """(start, end, argument) of the one `\\name{...}` in text, end including the rest of its line."""
    hits = [m.start() for m in re.finditer(re.escape("\\" + name) + r"\{", text)]
    if len(hits) != 1:
        sys.exit(f"{what}: expected one \\{name}, found {len(hits)}")
    s = hits[0]
    e = braced(text, s)
    arg = text[text.index("{", s) + 1:e - 1]
    eol = text.find("\n", e)
    return s, eol + 1, arg


def keywords(paper):
    f = ROOT / "papers" / paper / "icarus" / "keywords.txt"
    words = [ln.strip() for ln in f.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    if not 3 <= len(words) <= 5:
        sys.exit(f"{f}: Icarus asks for 3 to 5 keywords, found {len(words)}")
    return " \\sep ".join(words)


def convert(src, paper):
    what = src.name
    t = src.read_text(encoding="utf-8")
    t = once(t, "\\documentclass[twocolumn]{aastex701}",
             "\\documentclass[5p,authoryear]{elsarticle}   % Icarus: LaTeX may be two-column", what)
    t = once(t, "\\usepackage{amsmath}\n", "\\usepackage{amsmath}\n" + PREAMBLE_EXTRA, what)
    t = once(t, "\\graphicspath{{./}{../../source/}}", "\\graphicspath{{../}{../../../source/}}", what)
    if "\\usepackage{xr}" in t:
        t = once(t, "\\usepackage{xr}", "\\usepackage{xr-hyper}", what)
    for name in ("shorttitle", "shortauthors", "journalinfo"):
        s, e, _ = command(t, name, what)
        t = t[:s] + t[e:]
    t = once(t, "\\hypersetup{", "\\usepackage[hidelinks]{hyperref}\n\\hypersetup{", what)

    # front matter
    s_title, e_title, title = command(t, "title", what)
    m = re.search(r"\\author\[(\d{4}-\d{4}-\d{4}-\d{3}[\dX])\]\{([^{}]*)\}[^\n]*\n", t)   # AASTeX's \author[ORCID]{name}
    if not m:
        sys.exit(f"{what}: expected \\author[ORCID]{{name}}")
    orcid, author = m.groups()
    t = t[:m.start()] + "\\author{" + author + "}\n" + t[m.end():]   # elsarticle has no ORCID field: a footnote below
    _, _, affil = command(t, "affiliation", what)
    _, _, email = command(t, "email", what)
    if affil != AFFILIATION:
        sys.exit(f"{what}: affiliation changed; update AFFILIATION and AFFIL_KEYS in this script")
    a0 = t.index("\\begin{abstract}")
    a1 = t.index("\\end{abstract}") + len("\\end{abstract}")
    if not s_title < a0:
        sys.exit(f"{what}: title after abstract")
    abstract = t[a0:a1]
    front_end = a1
    kw = ""
    if "\\keywords{" in t:
        s_kw, e_kw, _ = command(t, "keywords", what)
        if s_kw < a1:
            sys.exit(f"{what}: keywords before the abstract")
        between = t[a1:s_kw]
        if any(ln.strip() and not ln.lstrip().startswith("%") for ln in between.splitlines()):
            sys.exit(f"{what}: text between the abstract and the keywords")
        front_end = e_kw
        kw = f"\\begin{{keyword}}\n{keywords(paper)}\n\\end{{keyword}}\n"
    front = (f"\\begin{{frontmatter}}\n\\title{{{title}}}\n\\author{{{author}\\fnref{{orcid}}}}\n\\ead{{{email}}}\n"
             f"\\fntext[orcid]{{ORCID: \\href{{https://orcid.org/{orcid}}}{{{orcid}}}}}\n"
             f"\\affiliation{{{AFFIL_KEYS}}}\n\n{abstract}\n\n{kw}\\end{{frontmatter}}\n\\linenumbers\n")
    t = t[:s_title] + front + t[front_end:]

    if "\\begin{acknowledgments}" in t or "\\end{acknowledgments}" in t:   # the supplement has none
        t = once(t, "\\begin{acknowledgments}", "\\section*{Acknowledgments}", what)
        t = once(t, "\\end{acknowledgments}", "", what)
    if "\\bibliography{" in t or "\\bibliographystyle{" in t:
        t = once(t, "\\bibliographystyle{aasjournalv7}", "\\bibliographystyle{elsarticle-harv}", what)
        t = once(t, "\\bibliography{../../bib/references}", "\\bibliography{../../../bib/references}", what)
    leftover = re.findall(r"\\(?:uat|keywords|shorttitle|shortauthors|journalinfo|email|bibliographystyle\{aas)\b", t)
    if leftover:
        sys.exit(f"{what}: AASTeX commands left over: {sorted(set(leftover))}")
    head = (f"%% GENERATED by tools/make_icarus.py from ../{src.name}: never edit this file; edit the AASTeX source and\n"
            f"%% rerun the script (CI fails on a stale copy). Icarus manuscript, Elsevier elsarticle class.\n")
    return head + t


def render(out_root):
    files = {}
    for paper in PAPERS:
        d = ROOT / "papers" / paper
        for src in [d / f"{paper}.tex"] + sorted(d.glob("*-supplement.tex")):
            rel = Path("papers") / paper / "icarus" / src.name
            files[rel] = convert(src, paper)
    for rel, text in files.items():
        (out_root / rel).parent.mkdir(parents=True, exist_ok=True)
        (out_root / rel).write_text(text, encoding="utf-8", newline="\n")
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if not a.check:
        files = render(ROOT)
        print(f"wrote {len(files)} Icarus manuscripts")
        return
    with tempfile.TemporaryDirectory() as tmp:
        files = render(Path(tmp))
        stale = []
        for rel in files:
            committed = ROOT / rel
            fresh = (Path(tmp) / rel).read_text(encoding="utf-8")
            if not committed.exists():
                stale.append(f"{rel}: missing")
            elif committed.read_text(encoding="utf-8") != fresh:
                diff = difflib.unified_diff(committed.read_text(encoding="utf-8").splitlines(), fresh.splitlines(),
                                            "committed", "from source", lineterm="", n=0)
                stale.append(f"{rel}: stale\n" + "\n".join(list(diff)[:12]))
    if stale:
        print("Icarus manuscripts out of date; run python tools/make_icarus.py\n" + "\n".join(stale))
        sys.exit(1)
    print(f"{len(files)} Icarus manuscripts match their AASTeX sources")


if __name__ == "__main__":
    main()
