"""Seed the two papers from the frozen report in source/ (run once, 2026-12-05).

The report is cut into units at every \\section, \\section*, \\subsection and \\appendix line, and each unit is
copied byte for byte into the paper(s) the section map below gives it. Nothing is retyped: the only lines that
differ from the report are the front-matter edits in EDITS and the \\bibliography line, and --check proves that.

    python tools/split_report.py            # write papers/*/<name>.tex and docs/split-map.md (refuses to overwrite)
    python tools/split_report.py --force    # overwrite them
    python tools/split_report.py --check    # rebuild in memory and compare with the files on disk; exit 1 on a difference

After seeding, the papers are edited by hand; --check is then expected to fail, and only proves the seed.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "source" / "mars_global_mosaic.tex"

BOTH, P1, P2 = "both", "p1", "p2"

# Every unit of the report by its heading line; the section map agreed on 2026-12-05.
SECTION_MAP = {
    r"\section{Introduction} \label{sec:intro}": BOTH,
    r"\section{Data} \label{sec:data}": BOTH,
    r"\subsection{The source mosaics}": BOTH,
    r"\subsection{Reference data}": BOTH,
    r"\subsection{The analysis extent and the type areas}": BOTH,
    r"\section{Methods} \label{sec:methods}": BOTH,
    r"\subsection{Co-registration on one grid}": BOTH,
    r"\subsection{The classification stack}": P1,
    r"\subsection{The diurnal-contrast index}": P1,
    r"\subsection{Object-based classes at the type area} \label{sec:segments}": P2,
    r"\subsection{Closed depressions and channels}": P2,
    r"\subsection{Supervised classification and its score}": P2,
    r"\subsection{Deep learning}": P2,
    r"\subsection{Uncertainty}": P2,
    r"\subsection{Predictions, checks and what repeats} \label{sec:honest}": P2,
    r"\subsection{Who judged what} \label{sec:who}": P2,
    r"\section{Results} \label{sec:results}": BOTH,
    r"\subsection{The mosaic and the case for fusion}": P1,
    r"\subsection{What the thermal pair can and cannot do} \label{sec:thermal}": P1,
    r"\subsection{Craters} \label{sec:craters}": P2,
    r"\subsection{Channels} \label{sec:channels}": P2,
    r"\subsection{Lava flows} \label{sec:lava}": P1,
    r"\subsection{The landform classification} \label{sec:landforms}": P2,
    r"\subsection{Seven classes}": P2,
    r"\subsection{Deep learning} \label{sec:dl}": P2,
    r"\subsection{The third label set: the lead maps} \label{sec:v3}": P2,
    r"\subsection{Where the two methods agree} \label{sec:agree}": P2,
    r"\subsection{A probability sample} \label{sec:sample}": P2,
    r"\subsection{Whether the composite's classes repeat (H3)} \label{sec:h3}": P2,
    r"\section{Discussion} \label{sec:discussion}": BOTH,
    r"\subsection{The hypotheses and questions} \label{sec:hypdisc}": P2,
    r"\subsection{The question at Athabasca Valles} \label{sec:athabasca}": P1,
    r"\subsection{The thermal infrared at four distances} \label{sec:scales}": P1,
    r"\subsection{What the thermal bands carry: calibrated material labels} \label{sec:material}": P1,
    r"\subsection{What each score measures} \label{sec:scores}": P2,
    r"\subsection{Against earlier automated mapping}": P2,
    r"\subsection{Limits}": BOTH,
    r"\subsection{Future work}": P2,
    r"\section{Conclusions} \label{sec:conclusions}": BOTH,
    r"\section*{Data availability}": BOTH,
    r"\appendix": P2,
    r"\section{The rules of the third label set} \label{app:rules}": P2,
    r"\section{Predictions written before each run, and their outcomes} \label{app:predictions}": P2,
    r"\section{The U-Net trainings class by class and block by block} \label{app:perclass}": P2,
}

PAPERS = {
    P1: {
        "path": ROOT / "papers" / "p1-thermal" / "p1-thermal.tex",
        "title": "How Much Do the THEMIS Global Mosaics of Mars Say About Thermal Inertia?",
        "short": "THEMIS mosaics and thermal inertia",
        "info": "Draft, paper 1 of The Mars Papers",
    },
    P2: {
        "path": ROOT / "papers" / "p2-landforms" / "p2-landforms.tex",
        "title": "A Landform Map of Mars at $\\pm60^{\\circ}$ from a Co-registered Visible, Thermal-Infrared "
                 "and Elevation Stack",
        "short": "Landforms of Mars at $\\pm60^{\\circ}$",
        "info": "Draft, paper 2 of The Mars Papers",
    },
}

HEADER = """%% {name}: {info}. AASTeX 7 (aastex701.cls). WORKING TITLE.
%% Seeded on 2026-12-05 by tools/split_report.py from source/mars_global_mosaic.tex, the final report as committed in
%% loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data at 48cf014. Every "KB §" comment refers to that repository's
%% Mars Remote Sensing Project/PROJECT-KNOWLEDGE.md at that commit. Figures not in ./figures come from source/figures.
"""

UNIT_START = re.compile(r"^\\(sub)?section\*?\{|^\\appendix\s*$")


def edits(key):
    """(old, new) pairs applied to the report's front matter; each old must occur exactly once."""
    p = PAPERS[key]
    title_old = ("\\title{A Co-registered Visible, Thermal-Infrared and Elevation Stack of Mars at $\\pm60^{\\circ}$: "
                 "What It Maps and What It Cannot}")
    pdf_old = ("pdftitle={A Co-registered Visible, Thermal-Infrared and Elevation Stack of Mars at ±60°: "
               "What It Maps and What It Cannot}")
    pdf_title = p["title"].replace("$\\pm60^{\\circ}$", "±60°")
    return [
        ("\\usepackage{amsmath}\n", "\\usepackage{amsmath}\n\\graphicspath{{./}{../../source/}}   "
                                    "% own figures first, then the report's\n"),
        ("\\shorttitle{Mars Global Mosaic}", "\\shorttitle{" + p["short"] + "}"),
        ("\\journalinfo{Final report, OCN 4704 Remote Sensing, Fall 2026}", "\\journalinfo{" + p["info"] + "}"),
        (pdf_old, "pdftitle={" + pdf_title + "}"),
        ("pdfsubject={Final report, OCN 4704 Remote Sensing, Fall 2026}", "pdfsubject={" + p["info"] + "}"),
        (title_old, "\\title{" + p["title"] + "}   % WORKING TITLE"),
        ("\\affiliation{Florida Institute of Technology, OCN 4704 Remote Sensing, Melbourne, FL 32901, USA}",
         "\\affiliation{Florida Institute of Technology, Melbourne, FL 32901, USA}"),
        ("\\begin{abstract}\n", "\\begin{abstract}\n%% TODO: the whole report's abstract, to be rewritten for this "
                                "paper alone.\n"),
    ]


BIB_OLD = "\\bibliography{references}{}"
BIB_NEW = "\\bibliography{../../bib/references}{}   % the shared, editable copy of source/references.bib"


def cut(text):
    """Split the report into head, [(heading, text)], tail; their concatenation is the report exactly."""
    lines = text.splitlines(keepends=True)
    starts = [i for i, ln in enumerate(lines) if UNIT_START.match(ln)]
    tail_at = next(i for i, ln in enumerate(lines) if ln.startswith("\\bibliography{"))
    head = "".join(lines[: starts[0]])
    units = []
    for n, s in enumerate(starts):
        e = starts[n + 1] if n + 1 < len(starts) else tail_at
        units.append((lines[s].rstrip("\n"), "".join(lines[s:e]), s + 1, e))
    tail = "".join(lines[tail_at:])
    assert head + "".join(u[1] for u in units) + tail == text, "the cut does not reassemble the report"
    return head, units, tail


def build(text):
    head, units, tail = cut(text)
    seen = [u[0] for u in units]
    unknown = [h for h in seen if h not in SECTION_MAP]
    missing = [h for h in SECTION_MAP if h not in seen]
    dupes = {h for h in seen if seen.count(h) > 1}
    if unknown or missing or dupes:
        sys.exit(f"section map out of step with the report: unknown {unknown}, missing {missing}, repeated {dupes}")
    out = {}
    for key, p in PAPERS.items():
        h = head.split("\n", 4)[4]  # drop the report's four-line header comment
        assert head.startswith("%% Mars Global Mosaic: the final paper")
        for old, new in edits(key):
            if h.count(old) != 1:
                sys.exit(f"{key}: front-matter edit expects one {old!r}, found {h.count(old)}")
            h = h.replace(old, new)
        if tail.count(BIB_OLD) != 1:
            sys.exit("bibliography line not found once")
        body = [u for u in units if SECTION_MAP[u[0]] in (key, BOTH)]
        doc = (HEADER.format(name=p["path"].name, info=p["info"]) + h + "".join(u[1] for u in body)
               + tail.replace(BIB_OLD, BIB_NEW))
        out[key] = (doc, body)
    return out, units


def labels_and_refs(doc):
    defined = set(re.findall(r"\\label\{([^}]+)\}", doc))
    used = set()
    for group in re.findall(r"\\(?:ref|eqref|autoref)\{([^}]+)\}", doc):
        used.update(x.strip() for x in group.split(","))
    figs = sorted(set(re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", doc)))
    return defined, used, figs


def split_map(out, units):
    rows = ["# The split of the report into papers", "",
            "Written by `tools/split_report.py` on 2026-12-05 from `source/mars_global_mosaic.tex` (the report at",
            "coursework commit 48cf014). Lines are the report's. Shared units were copied into both papers and are",
            "to be trimmed in each.", "",
            "| Report lines | Unit | Paper 1 | Paper 2 |", "|---|---|:-:|:-:|"]
    for heading, _, s, e in units:
        dest = SECTION_MAP[heading]
        title = re.sub(r"\\label\{[^}]*\}", "", heading).replace("\\", "").strip()
        rows.append(f"| {s}–{e} | `{title}` | {'✓' if dest in (P1, BOTH) else ''} | {'✓' if dest in (P2, BOTH) else ''} |")
    for key, (doc, _) in out.items():
        defined, used, figs = labels_and_refs(doc)
        dangling = sorted(used - defined)
        rows += ["", f"## {PAPERS[key]['path'].name}", "",
                 f"{len(figs)} figures, {len(defined)} labels. "
                 f"References to labels that are now in the other paper or gone ({len(dangling)}), "
                 "each to be rewritten or removed:", ""]
        rows += [f"- `{lab}`" for lab in dangling] or ["- none"]
    return "\n".join(rows) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    text = SOURCE.read_text(encoding="utf-8", newline="")
    out, units = build(text)
    mp = ROOT / "docs" / "split-map.md"
    targets = [(p["path"], out[k][0]) for k, p in PAPERS.items()] + [(mp, split_map(out, units))]
    if a.check:
        bad = [str(path.relative_to(ROOT)) for path, content in targets
               if not path.exists() or path.read_text(encoding="utf-8", newline="") != content]
        print("seed matches" if not bad else f"differs from the seed: {bad}")
        sys.exit(1 if bad else 0)
    for path, content in targets:
        if path.exists() and not a.force:
            sys.exit(f"{path.relative_to(ROOT)} exists; the papers are seeded once (use --force to overwrite)")
    for path, content in targets:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="")
        print(f"wrote {path.relative_to(ROOT)} ({content.count(chr(10))} lines)")


if __name__ == "__main__":
    main()
