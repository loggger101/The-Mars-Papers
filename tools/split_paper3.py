"""Seed Paper III (crater, closed-depression and channel detection) from Paper II (run once, 2026-12-05).

Like tools/split_report.py: Paper II is cut into units at every \\section, \\section*, \\subsection and \\appendix line,
and each unit is moved or copied byte for byte. Paper III gets the units in P3_MOVE (taken out of Paper II) and those in
P3_COPY (shared, copied whole, to be trimmed in each paper); only its front matter is edited. Then, in all three
papers, a reference to a label that now lives in another paper is pointed at that paper (\\paperI, \\paperII,
\\paperIII) with the old label kept in an end-of-line comment; references in forms it cannot rewrite are listed and
fail the run.

    python tools/split_paper3.py           # refuses if Paper III exists
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATHS = {k: ROOT / "papers" / k / f"{k}.tex" for k in ("p1-thermal", "p2-landforms", "p3-detectors")}
MACRO = {"p1-thermal": "\\paperI", "p2-landforms": "\\paperII", "p3-detectors": "\\paperIII"}
UNIT_START = re.compile(r"^\\(sub)?section\*?\{|^\\appendix\s*$")

P3_MOVE = [r"\subsection{Closed depressions and channels}",
           r"\subsection{Craters} \label{sec:craters}",
           r"\subsection{Channels} \label{sec:channels}"]
P3_COPY = [r"\section{Introduction} \label{sec:intro}", r"\section{Data} \label{sec:data}",
           r"\subsection{The source mosaics}", r"\subsection{Reference data}",
           r"\subsection{The analysis extent and the type areas}", r"\section{Methods} \label{sec:methods}",
           r"\subsection{Co-registration on one grid}", r"\section{Results} \label{sec:results}",
           r"\section{Discussion} \label{sec:discussion}",
           r"\subsection{The hypotheses and questions} \label{sec:hypdisc}", r"\subsection{Limits}",
           r"\section{Conclusions} \label{sec:conclusions}", r"\section*{Data availability}"]

TITLE = ("Impact Craters, Closed Depressions and Channels on Mars at $\\pm60^{\\circ}$ from an Elevation Model and "
         "Image Gradients")
HEADER = """%% p3-detectors.tex: Draft, paper 3 of The Mars Papers. AASTeX 7 (aastex701.cls). WORKING TITLE.
%% Seeded on 2026-12-05 by tools/split_paper3.py from papers/p2-landforms/p2-landforms.tex, itself seeded from
%% source/mars_global_mosaic.tex (the final report at coursework commit 48cf014). Every "KB §" comment refers to that
%% repository's Mars Remote Sensing Project/PROJECT-KNOWLEDGE.md at that commit. Figures come from source/figures.
"""
MACRO_LINE = "\\newcommand{\\paperII}{Paper~II}\n"


def once(text, old, new):
    if text.count(old) != 1:
        sys.exit(f"expected one {old[:70]!r}, found {text.count(old)}; nothing written")
    return text.replace(old, new)


def cut(text):
    lines = text.splitlines(keepends=True)
    starts = [i for i, ln in enumerate(lines) if UNIT_START.match(ln)]
    tail_at = next(i for i, ln in enumerate(lines) if ln.startswith("\\bibliography{"))
    head = "".join(lines[: starts[0]])
    units = [(lines[s].rstrip("\n"), "".join(lines[s:(starts[n + 1] if n + 1 < len(starts) else tail_at)]))
             for n, s in enumerate(starts)]
    tail = "".join(lines[tail_at:])
    assert head + "".join(u for _, u in units) + tail == text
    return head, units, tail


def labels(text):
    return set(re.findall(r"\\label\{([^}]+)\}", text))


def point_refs(text, home, others):
    """Rewrite '<Word>~\\ref{X}' where X is another paper's label; return text and the refs it could not rewrite."""
    out, stuck = [], []
    for line in text.splitlines(keepends=True):
        was = []
        # Only the text before the first unescaped % is rewritten: comments are the audit trail and stay as written.
        m_c = re.search(r"(?<!\\)%", line)
        code, comment = (line[:m_c.start()], line[m_c.start():]) if m_c else (line, "")
        for lab, paper in others.items():
            for m in re.finditer(r"(?:Sections?|Figures?|Tables?|Appendix)~\\ref\{" + re.escape(lab) + r"\}", code):
                was.append(m.group(0))
            code = re.sub(r"(?:Sections?|Figures?|Tables?|Appendix)~\\ref\{" + re.escape(lab) + r"\}",
                          lambda _m, p=paper: MACRO[p] + "{}", code)
        line = code + comment
        if was:
            body, nl = line.rstrip("\n"), "\n" if line.endswith("\n") else ""
            sep = "; was " if re.search(r"(?<!\\)%", body) else "   %% was "
            line = body + sep + ", ".join(w.replace("~", " ") for w in was) + nl
        for lab in others:
            if "\\ref{" + lab + "}" in re.sub(r"(?<!\\)%.*", "", line):
                stuck.append((home, lab, line.strip()[:120]))
        out.append(line)
    return "".join(out), stuck


def main():
    if PATHS["p3-detectors"].exists():
        sys.exit("papers/p3-detectors exists; Paper III is seeded once")
    p2 = PATHS["p2-landforms"].read_text(encoding="utf-8", newline="")
    head, units, tail = cut(p2)
    names = [h for h, _ in units]
    for h in P3_MOVE + P3_COPY:
        if names.count(h) != 1:
            sys.exit(f"unit {h!r} found {names.count(h)} times in Paper II")

    # Paper III: its front matter from Paper II's, then the moved and copied units in Paper II's order
    h3 = head.split("\n", 4)[4]
    assert head.startswith("%% p2-landforms.tex")
    for old, new in [
        ("\\shorttitle{Landforms of Mars at $\\pm60^{\\circ}$}", "\\shorttitle{Craters and channels at $\\pm60^{\\circ}$}"),
        ("\\journalinfo{Draft, paper 2 of The Mars Papers}", "\\journalinfo{Draft, paper 3 of The Mars Papers}"),
        ("pdftitle={A Landform Map of Mars at ±60° from a Co-registered Visible, Thermal-Infrared and Elevation Stack}",
         "pdftitle={" + TITLE.replace("$\\pm60^{\\circ}$", "±60°") + "}"),
        ("pdfsubject={Draft, paper 2 of The Mars Papers}", "pdfsubject={Draft, paper 3 of The Mars Papers}"),
        ("\\title{A Landform Map of Mars at $\\pm60^{\\circ}$ from a Co-registered Visible, Thermal-Infrared and Elevation Stack}   % WORKING TITLE",
         "\\title{" + TITLE + "}   % WORKING TITLE"),
        ("\\begin{abstract}\n", "\\begin{abstract}\n%% TODO: Paper II's abstract as seeded, to be rewritten for this paper.\n"),
    ]:
        h3 = once(h3, old, new)
    keep = set(P3_MOVE) | set(P3_COPY)
    p3 = HEADER + h3 + "".join(u for n, u in units if n in keep) + tail
    p2 = head + "".join(u for n, u in units if n not in P3_MOVE) + tail

    texts = {"p1-thermal": PATHS["p1-thermal"].read_text(encoding="utf-8", newline=""), "p2-landforms": p2,
             "p3-detectors": p3}
    for k in texts:  # \paperIII beside \paperII in every preamble
        texts[k] = once(texts[k], MACRO_LINE, MACRO_LINE + "\\newcommand{\\paperIII}{Paper~III}   % p3-detectors, from 2026-12-05\n")
    # The one list of references the generic rewrite cannot take apart (Paper II's predictions appendix)
    texts["p2-landforms"] = once(
        texts["p2-landforms"],
        "Sections~\\ref{sec:craters}, \\ref{sec:channels} and \\ref{sec:hypdisc}, the material-label tests of \\paperI, and the maps of the thermal   %% was ... and \\ref{sec:material}\n",
        "Section~\\ref{sec:hypdisc}, the crater and channel tests of \\paperIII, the material-label tests of \\paperI, and the maps of the thermal   %% was Sections~\\ref{sec:craters}, \\ref{sec:channels} and \\ref{sec:hypdisc} ... and \\ref{sec:material}\n")
    owned = {k: labels(t) for k, t in texts.items()}
    stuck = []
    for k in texts:
        others = {}
        for j in texts:
            if j != k:
                for lab in owned[j] - owned[k]:
                    others.setdefault(lab, j)
        texts[k], s = point_refs(texts[k], k, others)
        stuck += s
    if stuck:
        for s in stuck:
            print("cannot rewrite:", s)
        sys.exit("nothing written")
    PATHS["p3-detectors"].parent.mkdir(parents=True, exist_ok=True)
    for k, t in texts.items():
        PATHS[k].write_text(t, encoding="utf-8", newline="")
        print(f"wrote {PATHS[k].relative_to(ROOT)} ({t.count(chr(10))} lines)")


if __name__ == "__main__":
    main()
