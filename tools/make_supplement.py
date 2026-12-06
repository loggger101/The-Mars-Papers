"""Move Paper II's three appendices into a supplement, papers/p2-landforms/p2-supplement.tex (run once, 2026-12-05).

Paper II is cut into units as in tools/split_report.py. The \\appendix unit and the three appendix sections leave the
paper and become the supplement's sections S1--S3, byte for byte. Cross-references stay \\ref{label} in both
documents: each reads the other's labels through the xr package (\\externaldocument), so the paper prints
"Supplement S1" and the supplement prints the paper's own section and figure numbers. The only text edits are
"Appendix~\\ref{" -> "Supplement~\\ref{" in the paper, outside comments, and the supplement's front matter.

    python tools/make_supplement.py      # refuses if the supplement exists
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPER = ROOT / "papers" / "p2-landforms" / "p2-landforms.tex"
SUPP = ROOT / "papers" / "p2-landforms" / "p2-supplement.tex"
UNIT_START = re.compile(r"^\\(sub)?section\*?\{|^\\appendix\s*$")
APPENDIX = [r"\appendix",
            r"\section{The rules of the third label set} \label{app:rules}",
            r"\section{Predictions written before each run, and their outcomes} \label{app:predictions}",
            r"\section{The U-Net trainings class by class and block by block} \label{app:perclass}"]
GRAPHICS = "\\graphicspath{{./}{../../source/}}   % own figures first, then the report's\n"
TITLE = "A Landform Map of Mars at $\\pm60^{\\circ}$ from a Co-registered Visible, Thermal-Infrared and Elevation Stack"


def once(text, old, new):
    if text.count(old) != 1:
        sys.exit(f"expected one {old[:70]!r}, found {text.count(old)}; nothing written")
    return text.replace(old, new)


def cut(text):
    lines = text.splitlines(keepends=True)
    starts = [i for i, ln in enumerate(lines) if UNIT_START.match(ln)]
    tail_at = next(i for i, ln in enumerate(lines) if ln.startswith("\\bibliography{"))
    units = [(lines[s].rstrip("\n"), "".join(lines[s:(starts[n + 1] if n + 1 < len(starts) else tail_at)]))
             for n, s in enumerate(starts)]
    head, tail = "".join(lines[: starts[0]]), "".join(lines[tail_at:])
    assert head + "".join(u for _, u in units) + tail == text
    return head, units, tail


def outside_comments(text, old, new):
    out = []
    for line in text.splitlines(keepends=True):
        m = re.search(r"(?<!\\)%", line)
        code, comment = (line[:m.start()], line[m.start():]) if m else (line, "")
        out.append(code.replace(old, new) + comment)
    return "".join(out)


def main():
    if SUPP.exists():
        sys.exit("the supplement exists; it is made once")
    text = PAPER.read_text(encoding="utf-8", newline="")
    head, units, tail = cut(text)
    names = [n for n, _ in units]
    if [n for n in names if n in APPENDIX] != APPENDIX or names[-len(APPENDIX):] != APPENDIX:
        sys.exit("the appendices are not the paper's last four units as expected")
    body = "".join(u for n, u in units if n not in APPENDIX)
    appendix = "".join(u for n, u in units if n in APPENDIX[1:])

    # The paper: no appendices, reads the supplement's labels, says "Supplement" for them
    paper = once(head, GRAPHICS, GRAPHICS + "\\usepackage{xr}\n\\externaldocument{p2-supplement}   % the supplement's "
                 "labels (S1--S3, Tables S1--S3); appendices moved there 2026-12-05\n")
    paper += outside_comments(body, "Appendix~\\ref{", "Supplement~\\ref{") + tail

    # The supplement: Paper II's preamble and title block, no abstract or keywords, sections numbered S1, ...
    assert head.startswith("%% p2-landforms.tex")
    pre = head.split("\n", 4)[4].split("\\begin{abstract}")[0]
    for old, new in [
        (GRAPHICS, GRAPHICS + "\\usepackage{xr}\n\\externaldocument{p2-landforms}   % Paper II's own section, figure "
                              "and table numbers\n\\renewcommand{\\thesection}{S\\arabic{section}}\n"
                              "\\renewcommand{\\thetable}{S\\arabic{table}}\n\\renewcommand{\\thefigure}{S\\arabic{figure}}\n"),
        ("\\journalinfo{Draft, paper 2 of The Mars Papers}", "\\journalinfo{Supplementary material, paper 2 of The Mars Papers}"),
        ("pdfsubject={Draft, paper 2 of The Mars Papers}", "pdfsubject={Supplementary material, paper 2 of The Mars Papers}"),
        ("\\title{" + TITLE + "}   % WORKING TITLE", "\\title{Supplementary Material for ``" + TITLE + "''}   % WORKING TITLE"),
    ]:
        pre = once(pre, old, new)
    intro = ("\\begin{abstract}   % AASTeX sets the title block when the abstract ends, so the supplement's note is its abstract\n"
             "This supplement holds the rules of \\paperII's third label set, the predictions written before each run of\n"
             "the project with their outcomes, and the U-Net trainings class by class and block by block. Section, figure and\n"
             "table numbers without an S refer to \\paperII. %% made 2026-12-05 by tools/make_supplement.py from Paper II's\n"
             "%% three appendices, unchanged\n\\end{abstract}\n\n")
    supp_tail = tail if "\\cite" in appendix else "\\end{document}\n"
    supp = ("%% p2-supplement.tex: Supplementary material, paper 2 of The Mars Papers. AASTeX 7 (aastex701.cls).\n"
            "%% Made on 2026-12-05 by tools/make_supplement.py from the three appendices of papers/p2-landforms/p2-landforms.tex,\n"
            "%% unchanged. Every \"KB §\" comment refers to the coursework repository's PROJECT-KNOWLEDGE.md at commit 48cf014.\n"
            "%% Build it with the paper (tools/build.py p2-landforms): each reads the other's labels.\n"
            + pre + intro + appendix + supp_tail)
    PAPER.write_text(paper, encoding="utf-8", newline="")
    SUPP.write_text(supp, encoding="utf-8", newline="")
    print(f"paper {paper.count(chr(10))} lines, supplement {supp.count(chr(10))} lines; "
          f"supplement cites: {'yes' if '\\cite' in appendix else 'no'}")


if __name__ == "__main__":
    main()
