"""One-time condensation of Paper II (issue #2), one function per step of the plan posted there.

Step 1 (2026-12-05): what belongs to Papers I and III leaves Paper II.
  * Three Paper II subsections that Paper III has no copy of (Who judged what, with the candidate-review figure;
    Against earlier automated mapping; Future work) are copied into Paper III whole and byte-exact, except that a
    reference to a label Paper III does not define is pointed at \\paperII (the old reference kept in an
    end-of-line `%% was ...` comment). Paper III trims them under issue #9.
  * Paper II's own copies are then cut to the landform paper by the replacements in STEP1_P2.

Each step refuses to run twice. Do not rerun a finished step: later hand edits would be lost.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P2 = ROOT / "papers" / "p2-landforms" / "p2-landforms.tex"
P3 = ROOT / "papers" / "p3-detectors" / "p3-detectors.tex"
STEP1 = "step 1 of the Paper II condensation (issue #2), 2026-12-05"


def once(text, old, new):
    n = text.count(old)
    if n != 1:
        sys.exit(f"expected 1 match, found {n}: {old[:90]!r}")
    return text.replace(old, new)


def span(text, start, end, include_end=False):
    """The text from `start` up to (not including, unless include_end) the first `end` after it."""
    if text.count(start) != 1:
        sys.exit(f"start marker found {text.count(start)} times: {start[:80]!r}")
    i = text.index(start)
    j = text.index(end, i + len(start))
    return text[i:j + (len(end) if include_end else 0)]


def code_of(text):
    return "".join(re.sub(r"(?<!\\)%.*", "", l) for l in text.splitlines(keepends=True))


def labels(text):
    return set(re.findall(r"\\label\{([^}]+)\}", code_of(text)))


REF = re.compile(r"(Supplement|Sections?|Figures?|Tables?|Appendix)~\\ref\{([^}]+)\}")


def point_to_paper2(text, known):
    """Point references to labels not in `known` at Paper II; comments are left as written."""
    out = []
    for line in text.splitlines(keepends=True):
        m_c = re.search(r"(?<!\\)%", line)
        code, comment = (line[:m_c.start()], line[m_c.start():]) if m_c else (line, "")
        was = []

        def sub(m):
            if m.group(2) in known:
                return m.group(0)
            was.append(m.group(0).replace("~", " "))
            return "\\paperII's supplement" if m.group(1) == "Supplement" else "\\paperII{}"

        code = REF.sub(sub, code)
        line = code + comment
        if was:
            body, nl = line.rstrip("\n"), "\n" if line.endswith("\n") else ""
            sep = "; was " if re.search(r"(?<!\\)%", body) else "   %% was "
            line = body + sep + ", ".join(was) + nl
        out.append(line)
    return "".join(out)


def same_but_refs(old, new):
    """Line by line, `new` equals `old` except where a reference was pointed at Paper II."""
    a, b = old.splitlines(), new.splitlines()
    if len(a) != len(b):
        return False
    return all(x == y or ("\\ref{" in x and "was " in y) for x, y in zip(a, b))


STEP1_P2 = [
    # Abstract: the crater, channel, lava-flow and hypothesis-count sentences go; H3 comes in.
    ("model were co-registered on one grid spanning \\pmsixty\\ latitude, 86.6\\% of Mars, to map impact craters, fluvial\n"
     "channels and lava flows. Fill depth yields 465,354 closed depressions $\\ge1$~km; 63.2\\% of those $\\ge5$~km are\n"
     "catalogued craters, and most craters missed are degraded or breached. Of 969,822 routed channel segments 89.8\\%\n"
     "lie on slopes under $2^{\\circ}$. A support vector machine trained on hand-drawn polygons and scored in whole\n",
     "model were co-registered on one grid spanning \\pmsixty\\ latitude, 86.6\\% of Mars, and classified into landforms.\n"
     "A support vector machine trained on hand-drawn polygons and scored in whole\n"),
    ("draws of other blocks, and 49.6\\% on a probability sample. Lava flows are not separable in these bands and are taken\n"
     "from the geologic map. Three of the project's four hypotheses are not supported; the fourth is: image gradients find\n"
     "the rims of 104 of 109 large named craters. The maps, the trained models and every script are released openly.\n",
     "draws of other blocks, and 49.6\\% on a probability sample. Classes clustered from the stack repeat across trainings\n"
     "less than those of any single input (adjusted Rand index 0.40 against 0.61 to 0.89). The maps, the trained models\n"
     "and every script are released openly.\n"
     "%% " + STEP1 + ": the crater, channel and lava-flow sentences went to Papers III and I; the H3 sentence is KB §47.3\n"),
    # Introduction: say which paper tests which hypothesis.
    ("Section~\\ref{sec:hypdisc} answers each; H1, with what the thermal infrared says of surface materials, is tested in a\n"
     "companion paper, \\paperI. Each test below",
     "This paper tests H3 and answers Q1 to Q4 and Q6 (Section~\\ref{sec:hypdisc}); H1, with what the thermal infrared\n"
     "says of surface materials, is tested in \\paperI, and H2, H4 and Q5 in \\paperIII. Each test below"),
    # Pipeline caption: the candidate counts go with the detectors.
    ("as candidates for review by hand, of which 3,791 of 9,287 were reviewed; the accepted ones fill the digitising classes\n"
     "(202 channels, 381 crater rims), beside 86 lava margins traced on CTX, none drawn from scratch. A support vector machine and a U-Net are\n",
     "as candidates for review by hand (\\paperIII), beside 86 lava margins traced on CTX (\\paperI). A support vector\n"
     "machine and a U-Net are\n"),
    # Discussion: the questions paragraph loses Q5 and T7.
    ("The six questions of the plan are answered in the lower half of Table~\\ref{tab:hyp}. Q1 to Q5 were settled on the\nway:",
     "Five of the six questions of the plan are answered in the lower half of Table~\\ref{tab:hyp}. Q1 to Q4 were settled\non the way:"),
    ("the 8-bit depth matters less than the mosaics' stretch region by region; night infrared is the band least like any\n",
     "the 8-bit depth matters less than the mosaics' stretch region by region; and night infrared is the band least like any\n"),
    ("other ($|r|\\le0.12$ in the type area); and no tributary order count is supported by the elevation model (T7). Q6, whether\n",
     "other ($|r|\\le0.12$ in the type area). Q5, on tributary orders, is answered in \\paperIII. Q6, whether\n"),
    # The table keeps H3, T1, Q1-Q4 and Q6.
    ("H1 & Day IR shows flow margins Viking misses & not supported, both tests & day $-$ Viking $+4.9$ pt, interval $-2.7$ to $+13.1$ \\\\\n"
     "H2 & Fluvial and volcanic channels separate & not supported, three stages & mapped rilles: unresolved, $d=-0.49$ \\\\\n", ""),
    ("H4 & Large IAU craters recovered & supported (topography) & 104 of 109; chance 4.7\\% \\\\\n", ""),
    ("T3 & THEMIS tracks calibrated inertia & weakly, locally & within-block $|r|\\approx0.1$; Viking $-0.36$ \\\\\n"
     "T7 & Tributary orders resolved at 100~m & no DEM-supported answer & order follows threshold \\\\\n", ""),
    ("Q5 & Tributary orders recoverable & none the DEM supports & T7 above \\\\\n", ""),
    # Against earlier automated mapping: the crater and valley comparisons go to Paper III.
    ("What the stack adds is the one grid: the three families are mapped from co-registered",
     "What the stack adds is the one grid: the landform classes are mapped from co-registered"),
    ("%% KB §69.40, §69.50 (W3), §69.86, §69.99, §69.100, §69.101\n",
     "%% KB §69.40, §69.50 (W3), §69.86, §69.99, §69.100, §69.101\n"
     "%% " + STEP1 + ": the crater (Silburt) and valley (Luo, Alemanno) comparisons went to Paper III\n"),
    # Limits: the detector paragraph goes.
    ("The detectors are elevation-model products. Closed depressions miss breached craters by construction, and below about\n"
     "5~km their density follows the sharpness of the HRSC/MOLA blend. Channels inherit the same dependence, and the fill\n"
     "mask that removes synthetic lakes also breaks networks where the DEM is pitted.\n\n", ""),
    # Future work: the H1, H2 and crater steps go.
    ("Five steps would move these results furthest.", "Three steps would move these results furthest."),
    (" A check of the lava margins traced on Context Camera images\n"
     "\\citep{Malin2007} by an analyst would make H1's test independent, and rilles mapped at a finer scale would give H2's\n"
     "second stage more than seven volcanic lines.", ""),
    (" For the craters, a rim-based diameter or merged\n"
     "nested basins would recover the 23\\% of missed craters that hold only a smaller closed basin, 72\\% of the\n"
     "misses at $\\ge50$~km.\n",
     "\n%% " + STEP1 + ": the H1 margins, H2 rilles and crater-diameter steps went to Papers I and III\n"),
    # Conclusions: the H2 clause goes.
    ("reference (\\paperI);\nH2 is not supported on the geologic map's own rilles and channels either.   %% H1 went to Paper I, 2026-12-05\n",
     "reference (\\paperI).   %% H1 went to Paper I, 2026-12-05; the H2 clause to Paper III, " + STEP1 + "\n"),
]

NEW_WHO = (
    "\\subsection{Who judged what} \\label{sec:who}\n"
    "\n"
    "Three kinds of judgement enter the results, and they are kept apart. The author drew the 512 four-class polygons and\n"
    "reviewed the proposals of the seven-class scheme. Written rules, fixed before they ran, screened the apron and fluvial\n"
    "proposals of the second label set and placed every polygon of the third (Supplement~\\ref{app:rules}); no one looked at\n"
    "those rows to accept them. The rest was read by an automated process: the probability sample of\n"
    "Section~\\ref{sec:sample} and six edifice polygons outside Tharsis. The detector candidates and the traced lava\n"
    "margins, read partly by the author and partly by the same process, are reported in \\paperIII\\ and \\paperI.\n"
    "%% KB §69.33, §69.55, §69.105; " + STEP1 + ": the candidate review and its figure went to Paper III\n"
    "\n"
    "Each automated reading was given a check, registered before it began, and the checks are reported whether or not\n"
    "they passed. On the hidden calibration points of the probability sample, 35 points inside the author's own polygons,\n"
    "it scored 66.7\\%, \\kap\\,0.60, under the gate set for it. At the author's decision its readings are in the data all\n"
    "the same, each row marked as automated, and no decision of the author's is overwritten by one; the paper gives each\n"
    "with its measured agreement and says so wherever a number rests on them. %% KB §69.51, §69.52, §69.53, §69.55, §69.105\n"
    "\n"
)

NEW_HYP = (
    "Table~\\ref{tab:hyp} collects the verdicts of the tests reported here. H3 failed outright (Section~\\ref{sec:h3}): Iso\n"
    "Cluster partitions trained on the west and east halves of Ius Chasma agree less for the four-band composite (adjusted\n"
    "Rand index 0.40, \\citealt{Hubert1985}) than for any single input (0.61 to 0.89), although the composite gives the most\n"
    "coherent maps; a one-band clustering is close to a density slice and reproduces easily. Of the project's other\n"
    "hypotheses H1 is tested in \\paperI, and H2 and H4 in \\paperIII; only H4, that image gradients recover most of the\n"
    "large named craters, is supported. %% KB §47.3, §47.5; " + STEP1 + ": the H1, H2 and H4 discussion went to Papers I and III\n"
)


def step1():
    p2 = P2.read_text(encoding="utf-8", newline="")
    p3 = P3.read_text(encoding="utf-8", newline="")
    if "\\subsection{Against earlier automated mapping}" in p3:
        sys.exit("step 1 has run: Paper III already holds Against earlier automated mapping")

    # 1. Paper III: copy three subsections whole.
    who = span(p2, "\\subsection{Who judged what}", "%% ====")
    against = span(p2, "\\subsection{Against earlier automated mapping}", "\\subsection{Limits}")
    future = span(p2, "\\subsection{Future work}", "\\section{Conclusions}")
    known = labels(p3) | labels(who)
    note = "%% Copied whole from Paper II, " + STEP1 + "; to be trimmed to Paper III under issue #9\n"
    copies = {}
    for name, block in (("who", who), ("against", against), ("future", future)):
        moved = point_to_paper2(block, known)
        if not same_but_refs(block, moved):
            sys.exit(f"{name}: the copy differs from Paper II beyond its references")
        copies[name] = note + moved
    p3_new = once(p3, "\\section{Results} \\label{sec:results}", copies["who"] + "\\section{Results} \\label{sec:results}")
    p3_new = once(p3_new, "\\subsection{Limits}", copies["against"] + "\\subsection{Limits}")
    m = re.search(r"(%% =+\n)\\section\{Conclusions\}", p3_new)
    if not m:
        sys.exit("Paper III: no separator line before Conclusions")
    p3_new = p3_new[:m.start()] + copies["future"] + p3_new[m.start():]
    rebuilt = p3_new
    for c in copies.values():
        rebuilt = rebuilt.replace(c, "", 1)
    if rebuilt != p3:
        sys.exit("Paper III changed beyond the three insertions")

    # 2. Paper II: cut to the landform paper.
    p2_new = once(p2, who, NEW_WHO)
    hyp = span(p2_new, "Table~\\ref{tab:hyp} collects the verdicts.", "\n\nThe six questions")
    p2_new = once(p2_new, hyp + "\n", NEW_HYP)
    earlier = span(p2_new, "Each product here falls short of the method built for its own landform", "DoMars16k")
    p2_new = once(p2_new, earlier, "")
    review = span(p2_new, " Finally, the manual review of the 9,287 type-area candidates", "NEXT-STEPS §6\n", include_end=True)
    p2_new = once(p2_new, review, "\n%% " + STEP1 + ": the candidate-review sentences (KB §66.5, §6, §69.33, §69.52, "
                                    "§69.55, NEXT-STEPS §6) went to Paper III, which holds them in its Limits\n")
    items = span(p2_new, "\\item Image gradients find the rims of 104 of 109", "\\item The four-class landform map scores")
    p2_new = once(p2_new, items, "")
    for old, new in STEP1_P2:
        p2_new = once(p2_new, old, new)

    P3.write_text(p3_new, encoding="utf-8", newline="")
    P2.write_text(p2_new, encoding="utf-8", newline="")
    print(f"step 1: Paper II {len(p2.splitlines())} -> {len(p2_new.splitlines())} lines; "
          f"Paper III {len(p3.splitlines())} -> {len(p3_new.splitlines())} lines")


if __name__ == "__main__":
    steps = {"step1": step1}
    if len(sys.argv) != 2 or sys.argv[1] not in steps:
        sys.exit("usage: condense_p2.py " + "|".join(steps))
    steps[sys.argv[1]]()
