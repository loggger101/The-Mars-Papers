"""One-time condensation of Paper II (issue #2), one function per step of the plan posted there.

Step 1 (2026-12-05): what belongs to Papers I and III leaves Paper II.
  * Three Paper II subsections that Paper III has no copy of (Who judged what, with the candidate-review figure;
    Against earlier automated mapping; Future work) are copied into Paper III whole and byte-exact, except that a
    reference to a label Paper III does not define is pointed at \\paperII (the old reference kept in an
    end-of-line `%% was ...` comment). Paper III trims them under issue #9.
  * Paper II's own copies are then cut to the landform paper by the replacements in STEP1_P2.

Step 2 (2026-12-05): test T1, whether the thermal bands help the landform classification, moves to Paper I.
  * Its four units (the ablation and SVM paragraph, the map-change paragraph, the U-Net and stand-in retrainings,
    Table tab:t1) and its two figures (fig:ablation, fig:thermalchange) move byte-exact, but for references, into
    a new Paper I results subsection, sec:t1, before Lava flows; a new opening paragraph says where the maps are.
  * The supplement's two T1 prediction groups are copied, unchanged, into Paper I's predictions appendix.
  * Paper II keeps one new summary paragraph in their place; Paper I's pointers to "Paper II's T1" now point at sec:t1.

Each step refuses to run twice. Do not rerun a finished step: later hand edits would be lost.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P2 = ROOT / "papers" / "p2-landforms" / "p2-landforms.tex"
P3 = ROOT / "papers" / "p3-detectors" / "p3-detectors.tex"
P1 = ROOT / "papers" / "p1-thermal" / "p1-thermal.tex"
SUPP = ROOT / "papers" / "p2-landforms" / "p2-supplement.tex"
STEP1 = "step 1 of the Paper II condensation (issue #2), 2026-12-05"
STEP2 = "step 2 of the Paper II condensation (issue #2), 2026-12-05"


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
                if m.group(1) != "Supplement":
                    return m.group(0)
                # The receiving paper has the label itself (its own predictions appendix): an appendix there.
                was.append(m.group(0).replace("~", " "))
                return "Appendix~\\ref{" + m.group(2) + "}"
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


T1_HEAD = (
    "\\subsection{The thermal bands on landform labels} \\label{sec:t1}\n"
    "\n"
    "\\paperII\\ classifies \\pmsixty\\ into landforms, four classes and then seven, with a support vector machine and a\n"
    "U-Net trained on hand-drawn polygons and scored on the same 14 held-out $15^{\\circ}$ blocks; its maps and methods are\n"
    "given there. Test T1 asked whether the thermal bands improve that classification, and it was run on each kind of model.\n"
    "%% New paragraph, " + STEP2 + "; the rest of this subsection, its table and its two figures moved from Paper II\n"
    "\n"
)

T1_SUMMARY = (
    "Whether the thermal bands help this classification (test T1) is reported in full in \\paperI, with its table and\n"
    "figures. They add 1.36 and 1.97 points of held-out accuracy to the support vector machine at 200 and 400~m, a gain\n"
    "resolved at both cells, and none by balanced accuracy, and in a maximum-likelihood ablation slope and relief alone\n"
    "(68.6\\%) match all seven bands (67.0\\%). Over the whole extent they decide more than their score suggests: without\n"
    "them 14.9\\% of the four-class map changes class. Given 51~km of surroundings they carry more, 6.4 to 7.6 points for\n"
    "the U-Net (not resolved by block) and 8.0 for a support vector machine, but for the latter the point's map\n"
    "coordinates, given in their place, make up all of it: there the bands tell a classifier where a pixel lies rather\n"
    "than what it is made of.\n"
    "%% KB §56.1, §69.18, §69.86, §69.99--§69.101, §69.106, §69.148; " + STEP2 + ": test T1, Table tab:t1 and\n"
    "%% Figures fig:ablation and fig:thermalchange went to Paper I (Section sec:t1); this paragraph is new\n"
)

STEP2_P1 = [
    # Abstract: one sentence on the landform labels.
    ("gains nothing. No band separates",
     "gains nothing. On landform labels the pair adds 1.4 to 2.0 points of accuracy and none by balanced accuracy, and\n"
     "with 51~km of surroundings what it adds is made up by map coordinates. No band separates"),
    ("needs calibrated products.\n\\end{abstract}",
     "needs calibrated products.\n%% " + STEP2 + ": the landform-label sentence is new (KB §56.1, §69.101)\n\\end{abstract}"),
    # Pointers to Paper II's T1 now point at the section.
    ("with the Gaussian classifier of \\paperII's test T1 at 1.6~km",
     "with the Gaussian classifier of test T1 (Section~\\ref{sec:t1}) at 1.6~km"),
    ("machine of \\paperII, and none by balanced accuracy. Inside one area it",
     "machine of \\paperII, and none by balanced accuracy (Section~\\ref{sec:t1}). Inside one area it"),
    ("\\paperII, but map coordinates given in their place recover",
     "\\paperII\\ (Section~\\ref{sec:t1}), but map coordinates given in their place recover"),
    ("since slope and relief predict them alone.\nThe geologic",
     "since slope and relief predict them alone\n(Section~\\ref{sec:t1}).\nThe geologic"),
    ("as at 51~km on the landform labels (\\paperII).", "as at 51~km on the landform labels (Section~\\ref{sec:t1})."),
    # Conclusions: one item on the landform labels.
    ("\\item At Athabasca Valles the flood lava",
     "\\item On the landform labels of \\paperII\\ the thermal pair adds a resolved 1.36 and 1.97 points of accuracy to a\n"
     "support vector machine and none by balanced accuracy, yet without it 14.9\\% of the four-class map changes class;\n"
     "given 51~km of surroundings, the 8.0 points it carries for a support vector machine are made up by the point's map\n"
     "coordinates. %% " + STEP2 + ": new item, from Section sec:t1 (KB §56.1, §69.101, §69.148)\n"
     "\\item At Athabasca Valles the flood lava"),
    # Appendix: say what the two added groups are.
    ("Each test of the material labels and of where", "Each test of the material and landform labels and of where"),
    ("The two groups are copied unchanged from the project's list,",
     "The four groups, the last two from the landform tests of\nSection~\\ref{sec:t1}, are copied unchanged from the project's list,"),
]


def figure_env(text, label):
    m = re.search(r"\\begin\{(figure\*?)\}\[t\]\n(?:(?!\\end\{figure).)*?\\label\{" + re.escape(label)
                  + r"\}\}\n\\end\{\1\}\n", text, re.S)
    if not m or text.count(m.group(0)) != 1:
        sys.exit(f"figure {label}: not found once")
    return m.group(0)


def step2():
    p1 = P1.read_text(encoding="utf-8", newline="")
    p2 = P2.read_text(encoding="utf-8", newline="")
    supp = SUPP.read_text(encoding="utf-8", newline="")
    if "\\label{sec:t1}" in p1:
        sys.exit("step 2 has run: Paper I already has sec:t1")

    # 1. Out of Paper II: the T1 units and figures.
    t1 = span(p2, "Whether the thermal bands help (test T1) was measured twice", "%% KB §56.1\n", include_end=True)
    if "\\label{tab:t1}" not in t1 or "\\subsection" in t1:
        sys.exit("T1 span is not the four units it should be")
    f_abl = figure_env(p2, "fig:ablation")
    f_tc = figure_env(p2, "fig:thermalchange")

    # 2. Into Paper I, before Lava flows; references to labels Paper I lacks point at Paper II.
    known = labels(p1) | labels(t1) | labels(f_abl) | labels(f_tc)
    block = t1 + "\n" + f_abl + "\n" + f_tc
    moved = point_to_paper2(block, known)
    if not same_but_refs(block, moved):
        sys.exit("T1: the move changed more than references")
    p1_new = once(p1, "\\subsection{Lava flows}", T1_HEAD + moved + "\n\\subsection{Lava flows}")

    # 3. The supplement's T1 prediction groups, copied unchanged into Paper I's appendix.
    g1 = span(supp, "\\emph{The U-Net without the thermal bands}", "\\end{enumerate}\n", include_end=True)
    g2 = span(supp, "\\emph{The thermal bands mapped over \\pmsixty}", "\\end{enumerate}\n", include_end=True)
    p1_new = once(p1_new, "\\end{enumerate}\n\n\\bibliography{",
                  "\\end{enumerate}\n\n%% The next two groups are copied unchanged from Paper II's supplement, " + STEP2
                  + "\n" + g1 + "\n" + g2 + "\n\\bibliography{")
    for old, new in STEP2_P1:
        p1_new = once(p1_new, old, new)

    # 4. Paper II: one summary paragraph in place of T1; the figures go; two later mentions shrink.
    p2_new = once(p2, t1, T1_SUMMARY)
    p2_new = once(p2_new, f_abl + "\n", "")
    p2_new = once(p2_new, f_tc + "\n", "")
    thermal_share = span(p2_new, "and the thermal bands' share is measured rather than assumed",
                         "\n%% KB §69.40, §69.50 (W3)")
    p2_new = once(p2_new, thermal_share, "and the thermal bands' share is measured rather than assumed (\\paperI).")
    p2_new = once(p2_new, "comparisons went to Paper III\n",
                  "comparisons went to Paper III\n%% " + STEP2 + ": the thermal share's numbers went to Paper I\n")
    conc = span(p2_new, ", yet without them 14.9\\% of the map", "A U-Net reaches 98.9")
    p2_new = once(p2_new, conc, " (\\paperI). ")
    p2_new = once(p2_new, "\\item Revised to seven classes, the maps separate",
                  "%% " + STEP2 + ": the item's thermal-band sentences went to Paper I\n"
                  "\\item Revised to seven classes, the maps separate")

    P1.write_text(p1_new, encoding="utf-8", newline="")
    P2.write_text(p2_new, encoding="utf-8", newline="")
    print(f"step 2: Paper I {len(p1.splitlines())} -> {len(p1_new.splitlines())} lines; "
          f"Paper II {len(p2.splitlines())} -> {len(p2_new.splitlines())} lines")


STEPS35 = "steps 3-5 of the Paper II condensation (issue #2), 2026-12-05"

EVOLVED = (
    "\\subsection{How the labels evolved} \\label{sec:evolved}\n"
    "\n"
    "The labels went through three rounds, and the maps of each are kept; the first two are given in full in\n"
    "Supplement~\\ref{app:rounds}. In the first, 512 polygons hand-drawn in four classes, the support vector machine map\n"
    "with an $11\\times11$ majority filter scores 73.8\\%, \\kap\\,0.583, and a balanced accuracy of 66.7\\% on the 183\n"
    "held-out polygons, against 58.6\\% for one class everywhere. Lava tube is not a usable class (user's accuracy\n"
    "2.4\\%), and at full resolution the map follows terrain rather than naming landforms. The U-Net scores 98.9\\%,\n"
    "\\kap\\,0.980, on the same polygons, but as a map of terrain provinces: it labels 91.3\\% of the ground inside named\n"
    "craters as Crater and 82.6\\% of the ring around them, so its score measures agreement with the hand-drawn areas at\n"
    "the scale of its 51~km view. A RetinaNet detector, tried first, never named hills or lava tube.\n"
    "\n"
    "An audit of those labels found five Crater polygons drawn around volcanoes, Arsia Mons alone 31\\% of the held-out\n"
    "Crater area. The second round therefore narrowed Crater to impact craters and added volcanic edifice, apron and\n"
    "fluvial channel: 971 polygons, 237 of them held out in the same 14 blocks. On those polygons the seven-class support\n"
    "vector machine scores 42.5\\%, \\kap\\,0.310, and the U-Net 69.0\\%, \\kap\\,0.606, against 29.5\\% for one class\n"
    "everywhere. Both failed the rule written before they ran, on the four original classes, and each over-paints one\n"
    "new class: the support vector machine gives fluvial channel 33.0\\% of \\pmsixty\\ and the U-Net volcanic edifice\n"
    "40.0\\%. The seven classes were kept for what they name. The third round, asked for after those scores were read,\n"
    "cut the polygons into smaller pieces and added new ones by rule (Section~\\ref{sec:v3}).\n"
    "%% New, " + STEPS35 + ": summarises the four-class, seven-class and deep-learning subsections, now\n"
    "%% Supplement S4 (KB §55.3, §57, §66.2, §66.6--§66.9, §68.1--§68.4, §69.24--§69.26)\n"
    "\n"
)

SQUARES_STUB = (
    "A retraining with Normal Ground squares placed on the U-Net's extra volcanic edifice, judged first on validation\n"
    "blocks of its own, failed four of its five predictions in a training that went unlike the others; trained again at\n"
    "the control's learning rate it kept its score but missed the validation bound, so the lead map is not changed\n"
    "(Supplement~\\ref{app:squares}). %% " + STEPS35 + ": the full paragraph is Supplement S6 (KB §69.125, §69.126)\n"
)

S4_HEAD = (
    "\\section{The four- and seven-class rounds} \\label{app:rounds}\n"
    "\n"
    "This section gives the first two rounds of labels as the report gave them. Section~\\ref{sec:evolved} summarises\n"
    "them, and their scores are in Table~\\ref{tab:svm} and Figure~\\ref{fig:baselines}.\n"
    "%% Moved from Paper II's results, " + STEPS35 + "; unchanged but for references\n"
    "\n"
)
S5_HEAD = (
    "\\section{Object-based classes and H3 at Ius Chasma} \\label{app:h3}\n"
    "\n"
    "Two studies of the Ius Chasma type area that the landform maps do not depend on: the object-based classes, and\n"
    "the test of H3, whose verdict Section~\\ref{sec:hypdisc} gives.\n"
    "%% Moved from Paper II's methods and results, " + STEPS35 + "; unchanged but for references\n"
    "\n"
)
S6_HEAD = (
    "\\section{The retraining against the extra volcanic edifice} \\label{app:squares}\n"
    "\n"
    "%% Moved from Paper II's Section sec:v3, " + STEPS35 + "; unchanged but for references\n"
)


def subsection(text, heading):
    """A whole subsection: from its heading to the next \\subsection, \\section or separator line."""
    i = text.index(heading)
    if text.count(heading) != 1:
        sys.exit(f"heading found {text.count(heading)} times: {heading}")
    m = re.compile(r"^(\\subsection\{|\\section\{|%% =+\n)", re.M).search(text, i + len(heading))
    return text[i:m.start()]


def retarget(text, labels_here, word_from, word_to):
    """`word_from~\\ref{X}` -> `word_to~\\ref{X}` for X in labels_here, old form kept in a `%% was` comment."""
    out = []
    for line in text.splitlines(keepends=True):
        m_c = re.search(r"(?<!\\)%", line)
        code, comment = (line[:m_c.start()], line[m_c.start():]) if m_c else (line, "")
        was = []

        def sub(m):
            if m.group(1) not in labels_here:
                return m.group(0)
            was.append(m.group(0).replace("~", " "))
            return word_to + "~\\ref{" + m.group(1) + "}"

        code = re.sub(re.escape(word_from) + r"~\\ref\{([^}]+)\}", sub, code)
        line = code + comment
        if was:
            body, nl = line.rstrip("\n"), "\n" if line.endswith("\n") else ""
            sep = "; was " if re.search(r"(?<!\\)%", body) else "   %% was "
            line = body + sep + ", ".join(was) + nl
        out.append(line)
    return "".join(out)


def steps3to5():
    p2 = P2.read_text(encoding="utf-8", newline="")
    supp = SUPP.read_text(encoding="utf-8", newline="")
    if "\\label{sec:evolved}" in p2:
        sys.exit("steps 3-5 have run: Paper II already has sec:evolved")

    # Step 3: the four-class part of 'The landform classification', 'Seven classes' and 'Deep learning' go to S4.
    landforms = subsection(p2, "\\subsection{The landform classification} \\label{sec:landforms}")
    keep_from = landforms.index("Geography alone is a stronger baseline")
    four, kept = landforms[:keep_from], landforms[keep_from:]
    seven = subsection(p2, "\\subsection{Seven classes}")
    dl = subsection(p2, "\\subsection{Deep learning} \\label{sec:dl}")
    if p2.count(landforms + seven + dl) != 1:
        sys.exit("the three subsections are not contiguous")
    # Step 4: from the lead-maps section, the squares retraining to S6 and the four-class enrichment figure to S4.
    squares = span(p2, "The retraining against the extra volcanic edifice was judged first", "%% KB §69.125, §69.126\n",
                   include_end=True)
    f_t8 = figure_env(p2, "fig:t8")
    # Step 5: the object-based classes and H3 to S5.
    segments = subsection(p2, "\\subsection{Object-based classes at the type area} \\label{sec:segments}")
    h3 = subsection(p2, "\\subsection{Whether the composite's classes repeat (H3)} \\label{sec:h3}")

    moved_text = four + seven + dl + f_t8 + squares + segments + h3
    to_supp = labels(moved_text) | {"app:rounds", "app:h3", "app:squares"}
    supp_labels = labels(supp) | to_supp

    # The supplement: S4-S6 before the bibliography; inside them, Supplement~\ref to its own labels reads Section~\ref.
    def into_supp(block):
        out = retarget(block, supp_labels, "Supplement", "Section")
        if not same_but_refs(block, out):
            sys.exit("a moved block changed beyond its references")
        return out

    s4 = S4_HEAD + into_supp(four) + "\n" + into_supp(f_t8) + "\n" + into_supp(seven) + into_supp(dl)
    s5 = S5_HEAD + into_supp(segments) + into_supp(h3)
    s6 = S6_HEAD + into_supp(squares) + "\n"
    supp_new = once(supp, "\\clearpage\n\\bibliography{", s4 + s5 + s6 + "\\clearpage\n\\bibliography{")
    supp_new = once(supp_new, "bands' effect in Section~\\ref{sec:landforms}, wrote their predictions",
                    "bands' effect in \\paperI, wrote their predictions")
    supp_new = once(supp_new, "wrote their predictions the same way, before each first run, as did the\n",
                    "wrote their predictions the same way, before each first run, as did the   %% was Section \\ref{sec:landforms}, "
                    + STEPS35 + "\n")
    supp_new = once(supp_new, "and the U-Net trainings class by class and block by block. Section, figure and",
                    "the U-Net trainings class by class and block by block, the first two label rounds, the object-based\n"
                    "classes and H3, and the retraining against the extra volcanic edifice. Section, figure and")

    # Paper II: the new summary subsection in place of the moved ones; stubs for the rest.
    p2_new = once(p2, landforms + seven + dl, EVOLVED + kept)
    p2_new = once(p2_new, squares, SQUARES_STUB)
    p2_new = once(p2_new, f_t8 + "\n", "")
    p2_new = once(p2_new, segments, "")
    p2_new = once(p2_new, h3, "")
    p2_new = retarget(p2_new, to_supp, "Section", "Supplement")
    for lab in to_supp:
        if "\\label{" + lab + "}" in code_of(p2_new):
            sys.exit(f"{lab} is defined in both Paper II and its supplement")

    SUPP.write_text(supp_new, encoding="utf-8", newline="")
    P2.write_text(p2_new, encoding="utf-8", newline="")
    print(f"steps 3-5: Paper II {len(p2.splitlines())} -> {len(p2_new.splitlines())} lines; "
          f"supplement {len(supp.splitlines())} -> {len(supp_new.splitlines())} lines")


if __name__ == "__main__":
    steps = {"step1": step1, "step2": step2, "steps3to5": steps3to5}
    if len(sys.argv) != 2 or sys.argv[1] not in steps:
        sys.exit("usage: condense_p2.py " + "|".join(steps))
    steps[sys.argv[1]]()
