"""One-time trim of Paper III to the crater and channel paper (issue #9), 2026-12-05.

Paper III was seeded from Paper II (tools/split_paper3.py) and given whole copies of three Paper II subsections
(tools/condense_p2.py step 1). This script cuts the shared sections to what Paper III reports:
  * a new abstract; the introduction's last paragraph names the goals and hypotheses this paper serves (H2, H4, Q5);
  * Reference data keeps the geologic map, the crater database, the IAU list and the valley maps; the TES and THEMIS
    inertia references are Paper I's;
  * the processing-chain caption is cut to the detector branch; a short paragraph defines the diurnal-contrast index,
    which H2 reads (its full definition is in Paper I);
  * Who judged what keeps the candidate review and its checks; the hypotheses discussion keeps H2, H4 and Q5;
    Against earlier automated mapping keeps the crater and valley comparisons; Limits keeps the detectors paragraph
    and the review paragraph; Future work keeps the rilles and the crater-diameter steps;
  * Conclusions keep the grid, crater and channel items, with new items for T2, H2 and the review;
  * Data availability and the acknowledgments name only what this paper uses.
Passages kept are moved byte-exact (extracted from the file, never retyped). Paper II then drops the IAU-Robbins
matching sentence, which Paper III now holds.

Refuses to run twice. Do not rerun it: later hand edits would be lost.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P2 = ROOT / "papers" / "p2-landforms" / "p2-landforms.tex"
P3 = ROOT / "papers" / "p3-detectors" / "p3-detectors.tex"
TAG = "trimmed to Paper III under issue #9, 2026-12-05"
COPIED = ("%% Copied whole from Paper II, step 1 of the Paper II condensation (issue #2), 2026-12-05; "
          "to be trimmed to Paper III under issue #9\n")


def once(text, old, new):
    n = text.count(old)
    if n != 1:
        sys.exit(f"expected 1 match, found {n}: {old[:90]!r}")
    return text.replace(old, new)


def between(text, start, end, include_end=False):
    """The one span from `start` to the first `end` after it (end excluded unless include_end)."""
    if text.count(start) != 1:
        sys.exit(f"start not unique: {start[:90]!r}")
    i = text.index(start)
    j = text.find(end, i + len(start))
    if j < 0:
        sys.exit(f"end not found after start: {end[:90]!r}")
    return text[i:j + (len(end) if include_end else 0)]


def swap(text, start, end, new, include_end=False):
    return once(text, between(text, start, end, include_end), new)


ABSTRACT = r"""%% Rewritten for this paper 2026-12-05 (issue #9) from its own Results; no number here is new.
%% KB §53.4, §54.4, §69.45, §69.47, §53.6, §42.2, §69.132, §69.140, §55.4, §47.4, §69.133
Closed depressions and drainage channels were taken from the HRSC/MOLA blended elevation model of Mars, co-registered
with Viking MDIM~2.1 colour and the THEMIS day and night thermal-infrared mosaics on one grid spanning \pmsixty\
latitude, 86.6\% of Mars, and scored against independent catalogues. Fill depth yields 465,354 closed depressions
$\ge1$~km. Against the Robbins and Hynek crater database their precision rises from 15.3\% at $\ge1$~km to 63.2\% at
$\ge5$~km and 87.4\% at $\ge20$~km; recall levels off near one half (52.4\% at $\ge5$~km) and falls with rim
degradation, from 83.1\% of the freshest rims to 38.4\% of the most degraded, and breached craters, which are not
closed, are not seen. Below about 5~km the depressions' density follows the elevation model's makeup rather than the
craters', and it reverses the catalogue's order of the geologic units at Athabasca Valles. Image gradients find rims
that fill depth misses: the gradient of the five spectral bands finds 104 of 109 named craters larger than 100~km
(chance 4.7\%), largely through the topography the visible and day-infrared mosaics carry, and 62.3 to 79.4\% of
catalogued rims from 20 to 100~km, so the hypothesis that image gradients recover most of the large named craters is
supported. Of 969,822 routed channel segments 89.8\% lie on slopes under $2^{\circ}$; the network of order 3 and
higher meets a published valley map no more often than the same map rotated in longitude, and its highest order
follows the catchment threshold. On the geologic map's own rilles and channels, fluvial and volcanic channels do not
separate on gradient and thermal response, and that hypothesis is not supported. The routed network is the elevation
model's drainage, not a valley map, and the closed depressions are crater candidates with measured precision and
recall.
"""

INTRO_P3_END = r"""Here the visible, thermal-infrared and elevation
mosaics are stacked first, and craters and channels are taken from the one stack and scored against independent
catalogues. %% KB §69.40; """ + TAG + r""" (the landform-mapping sentence went with Paper II)"""

INTRO_P4 = r"""This paper reports the crater and channel detectors built on that stack and how they score. The project behind it
had four goals: (1) one co-registered stack of Viking visible colour, THEMIS day and night infrared and HRSC/MOLA
topography on a single grid; (2) maps of the three landform families, first in a type area and then across the whole
extent; (3) a test of whether the thermal infrared separates surfaces that visible light cannot; and (4) a score for
every product against something it never saw. This paper serves goal (2) for craters and channels, and goal (4) for
both; the landform maps of goal (2) are reported in \paperII\ and goal (3) in \paperI. Of the four hypotheses set when
the project was proposed, two are tested here: H2, that fluvial channels have shallower gradients than volcanic ones
and the two separate on gradient against thermal response; and H4, that crater rims found from image gradients recover
most of the 141 named craters larger than 100~km. Of the six narrower questions the plan that followed asked, Q1 to
Q6, one is answered here: Q5, whether the elevation model resolves tributary orders. H1, on lava-flow margins, is
tested in \paperI, and H3 and the other questions in \paperII. Each test below wrote its prediction and verdict rule
into its script before it ran (Appendix~\ref{app:predictions}). %% KB §14.1, §47, §51.1, §69.132; """ + TAG

REFERENCES = r"""Independent references score the products \citep{Congalton1991}. The USGS Geologic Map of Mars, SIM~3292
\citep{Tanaka2014}, supplies 1,311 unit polygons and, in its structure layer, the rilles and channels that test H2.
The Robbins and Hynek database \citep{Robbins2012}, 2020 release, holds 385,049 craters $\ge1$~km. The IAU gazetteer
\citep{Gazetteer} names 141 craters larger than 100~km. Every IAU crater larger than 100~km matches a Robbins crater
with a median centre offset of 1.0\% of its diameter, and the Athabasca Valles floor falls in unit \lAv\ of the
geologic map, as published. The valley networks of \citet{Hynek2010} and \citet{Alemanno2018} are the channel
references (Section~\ref{sec:channels}). %% KB §41, §6, §69.134, §54.4; """ + TAG + r""" (the TES and THEMIS
%% inertia, albedo and dust references are Paper I's)"""

PIPELINE_CAPTION = r"""\caption{The processing chain, of which this paper reports the detector branch. Four mosaics in three frames go onto
one \pmsixty\ grid; terrain, the seven-band stack and the diurnal-contrast index are built on it, and closed
depressions and channels are taken from the elevation model as candidates for review by hand, of which 3,791 of
9,287 were reviewed; the accepted ones fill the digitising classes (202 channels, 381 crater rims). The landform
classifiers and their scores are the subject of \paperII. """   # caption cut under issue #9

INDEX_PARA = r"""The thermal response of a channel is read from the diurnal-contrast index of \paperI: each THEMIS band is scaled by
its own 2nd and 98th percentiles to $[0,1]$ and night is subtracted from day, giving a value in $[-1,1]$ that is low
for a damped diurnal swing (rock and coarse debris). It is valid only within the area over which it was stretched,
so each candidate is compared with its own window or block; a candidate with an index below $-0.15$ is called
rock-floored. %% KB §24.2, §25.2, §51.1; added under issue #9, 2026-12-05, so that H2 reads without Paper I

"""

WHO_P1 = r"""%% """ + TAG + r""": the label-set and probability-sample readings are Paper II's
\subsection{Who judged what} \label{sec:who}

Two kinds of judgement enter the results, and they are kept apart. The author reviewed 3,791 of the 9,287 type-area
candidates as accept, reject or unsure (Figure~\ref{fig:review}). The rest was read by an automated process: the
remaining candidate channels at Athabasca Valles and the origin of each accepted channel. %% KB §69.33, §69.55, §69.105"""

WHO_CHECKS = r"""Each of the automated readings was given a check, registered before it began, and the checks are reported whether
or not they passed. The process read candidates from contact sheets that show each one in four panels at 100~m (local
relief, a hillshade, Viking colour and day infrared) with no review field, index or slope shown. Blind on 48
candidates the author had already judged, it agreed with the author at chance (46.5\%, \kap\,0.08), so the candidate
review stayed the author's. Its channel review and its channel origins failed their repeat checks too. At the
author's decision those readings are in the data all the same, each row marked as automated, and no decision of the
author's is overwritten by one; the paper gives each with its measured agreement and says so wherever a number rests
on them. %% KB §69.51, §69.52, §69.53, §69.55, §69.105; """ + TAG

HYPDISC = r"""Table~\ref{tab:hyp} collects the verdicts of the tests reported here. H4, that image gradients recover most of the
large named craters, is supported as stated (Section~\ref{sec:craters}), largely through the topography the bands
carry. H2 was tested on stand-ins (windows), and then on the geologic map's own rilles and channels in the five blocks
that hold both, and is not supported at either (Section~\ref{sec:channels}); a second stand-in, the third of its three
stages, agrees. That stand-in, origin taken from the valley map and the geologic map over the whole network, gives the
same answer: the 155,236 order-$\ge2$ segments on volcanic units are shallower than the 10,799 on mapped valleys
(median 2.4 against 13.9~m~km$^{-1}$), and the two differ little on the thermal index (Cohen's $d=-0.21$;
\citealt{Cohen1988}). Of the project's other hypotheses H1 is tested in \paperI\ and H3 in \paperII. %% KB §47.3, §47.5, §69.50 (A7)

Of the six questions of the plan one belongs here: Q5, whether the elevation model resolves tributary orders, has no
answer it supports, since the highest order follows the catchment threshold (T7, Section~\ref{sec:channels}). Q1 to
Q4 and Q6 are answered in \paperII. %% KB §47.4; """ + TAG

TABLE_ROWS = r"""H2 & Fluvial and volcanic channels separate & not supported, three stages & mapped rilles: unresolved, $d=-0.49$ \\
H4 & Large IAU craters recovered & supported (topography) & 104 of 109; chance 4.7\% \\
T7 & Tributary orders resolved at 100~m & no DEM-supported answer & order follows threshold \\
\hline
Q5 & Tributary orders recoverable & none the DEM supports & T7 above \\
"""

AGAINST = r"""%% """ + TAG + r""": the landform-class and thermal-share comparisons are Paper II's and Paper I's
\subsection{Against earlier automated mapping}

Each detector here falls short of the method built for its own landform, and the comparison shows where. A
convolutional network on lunar elevation models recovers 92\% of a human-made test set's craters
\citep{Silburt2019}; fill depth on the Mars model recovers 52.4\% of the catalogued craters $\ge5$~km and does not see
degraded or breached rims, which a learned detector was not tried on here. The global valley map of \citet{Luo2009}
was found by an algorithm on topography and then edited by eye; unedited, the routed network here meets the valley
lines of \citet{Alemanno2018} no more often than the same map rotated in longitude, so the editing is the method, and
the candidate review stands in for it. What the one grid adds is a second route to the rims: image gradients find
those of 104 of 109 large named craters, breached ones among them, because a breached crater's walls still shade.
%% KB §69.40, §69.50 (W3), §69.132

\subsection{Limits}

The detectors are elevation-model products. Closed depressions miss breached craters by construction, and below about
5~km their density follows the sharpness of the HRSC/MOLA blend. Channels inherit the same dependence, and the fill
mask that removes synthetic lakes also breaks networks where the DEM is pitted. The thermal response read for H2 comes
from THEMIS display mosaics stretched region by region, which carry local contrast and not calibrated inertia
(\paperI), so a channel's index is compared only with its own window or block. %% """ + TAG + r"""

"""

FUTURE = r"""
%% """ + TAG + r""": the sample, material-label, lava-margin and retraining steps are Paper II's and Paper I's
\subsection{Future work}

Two steps would move these results furthest. Rilles mapped at a finer scale would give H2's second stage more than
seven volcanic lines. For the craters, a rim-based diameter or merged nested basins would recover the 23\% of missed
craters that hold only a smaller closed basin, 72\% of the misses at $\ge50$~km."""

NEW_ITEMS_T2 = r"""\item Crater density per geologic unit puts the flood-lava unit \lAv\ lowest at Athabasca Valles in the catalogue, as
the stratigraphy does; the closed depressions reverse the order by counting non-crater pits on flat lava, so the
detector cannot rank surfaces by crater density (T2). %% KB §42.2; added under issue #9, 2026-12-05
"""

NEW_ITEMS_END = r"""\item H2 is not supported. With the window standing in for origin the volcanic candidates are the shallower; on the
geologic map's own rilles and channels the rilles are steeper by median but unresolved with seven lines, and the
thermal index separates them by $d=-0.49$, just short of the 0.5 the rule asked for. %% KB §51.1, §69.133, §69.137
\item Of the 9,287 type-area candidates the author reviewed 3,791; precision is 54\% on the steep, rock-floored Ius
channels and 10 to 13\% on the closed depressions, so the machine products are candidates with measured recall and
precision. %% KB §66.5, §69.33; the H2 and review items added under issue #9, 2026-12-05
"""

DATA_AVAILABILITY = r"""\section*{Data availability}

The type-area products, the candidate layers with their review fields, every build script and the project record are
published at \citet{Edwards2026data}: the scripts, the record and the vector layers in the repository, the rasters as
the files of its release \texttt{data-2026-11-12}; the code under the MIT licence and everything else under
CC~BY~4.0. A script there regenerates every product and figure, and the repository lists the software and versions
that each machine ran. The source mosaics, the elevation model, the geologic map, the crater database and the valley
maps are public from the sources cited in Section~\ref{sec:data}. %% KB §69.105 (D23); """ + TAG + r"""

"""


def trim_p3():
    t = P3.read_text(encoding="utf-8")
    if t.count(COPIED) != 3:
        sys.exit("Paper III no longer holds the three copied subsections: already trimmed? Not rerunning.")

    # Abstract and keywords
    t = swap(t, "%% TODO: Paper II's abstract as seeded", r"\end{abstract}", ABSTRACT)
    t = once(t, "\\uat{Volcanism}{2174}, \\uat{Remote sensing}{2191}, \\uat{Astronomy image processing}{2306},\n"
                "\\uat{Support vector machine}{1936}, \\uat{Convolutional neural networks}{1938}, \\uat{Cross-validation}{1909}}",
             "\\uat{Volcanism}{2174}, \\uat{Remote sensing}{2191}, \\uat{Astronomy image processing}{2306},\n"
             "\\uat{Cross-validation}{1909}}   % the SVM and CNN concepts went with Paper II (issue #9, 2026-12-05)")
    t = once(t, "Astronomy image processing,\n    Support vector machine, Convolutional neural networks, Cross-validation}}",
             "Astronomy image processing,\n    Cross-validation}}")

    # Introduction
    t = swap(t, "Landform classes have been\nmapped without labels",
             " %% KB §69.40", INTRO_P3_END, include_end=True)
    t = swap(t, "This paper reports the stack, the landform products", "%% KB §14.1, §47, §51.1, §69.132",
             INTRO_P4, include_end=True)

    # Data
    t = swap(t, "Seven independent references score the products", "%% KB §41, §6, §69.134", REFERENCES,
             include_end=True)
    t = once(t, "in orange, the lava-flow reference of this study.", "in orange.")
    t = swap(t, r"\caption{The processing chain.", r"\label{fig:pipeline}}", PIPELINE_CAPTION)

    # Methods: the index, then Who judged what
    who_start = COPIED + "\\subsection{Who judged what}"
    t = once(t, who_start, INDEX_PARA + who_start)
    t = swap(t, who_start, "%% KB §69.33, §69.55, §69.105", WHO_P1, include_end=True)
    t = swap(t, "Each of the automated readings was given a check", "%% KB §69.51, §69.52, §69.53, §69.55, §69.105",
             WHO_CHECKS, include_end=True)

    # Discussion: hypotheses
    t = swap(t, r"Table~\ref{tab:hyp} collects the verdicts.", "Slope does no better than the composite (0.541). %% KB §69.132",
             HYPDISC, include_end=True)
    t = swap(t, "H1 & Day IR shows flow margins", "\\hline\n\\end{tabular}", TABLE_ROWS)

    # Against earlier, Limits, Future work: keep the review paragraph byte-exact
    review = between(t, "the manual review of the 9,287 type-area candidates", "NEXT-STEPS §6", include_end=True)
    review = "The" + review[len("the"):]
    future_steps = between(t, "Five steps would move these results furthest.", "misses at $\\ge50$~km.", include_end=True)
    assert "rilles mapped at a finer scale" in future_steps and "rim-based diameter" in future_steps
    old_block = between(t, COPIED + "\\subsection{Against earlier automated mapping}", "\n\n%% =====")
    assert old_block.rstrip().endswith("misses at $\\ge50$~km.")
    t = once(t, old_block, AGAINST + review + "\n" + FUTURE)

    # Conclusions: keep the grid, crater and channel items byte-exact
    concl = between(t, "\\section{Conclusions} \\label{sec:conclusions}", "\\end{enumerate}", include_end=True)
    grid = between(concl, "\\item Four global products", "\\item Viking colour")
    craters = between(concl, "\\item Image gradients find the rims", "\\item Routed channels")
    channels = between(concl, "\\item Routed channels", "\\item The four-class")
    new_concl = ("\\section{Conclusions} \\label{sec:conclusions}\n\n\\begin{enumerate}\n" + grid + craters + NEW_ITEMS_T2
                 + channels + NEW_ITEMS_END + "\\end{enumerate}")
    t = once(t, concl, new_concl)

    # Data availability and acknowledgments
    t = swap(t, "\\section*{Data availability}", "\\begin{acknowledgments}", DATA_AVAILABILITY)
    t = once(t, "distributed by the USGS Astrogeology Science Center; TES thermal inertia by the Planetary Science Institute; and the\ncrater database",
             "distributed by the USGS Astrogeology Science Center; and the crater database")
    t = once(t, "readings of \\paperII{}; the author directed the work and is responsible for its content.   %% was Section \\ref{sec:who}",
             "readings of Section~\\ref{sec:who}; the author directed the work and is responsible for its content.")

    assert COPIED not in t and "TODO" not in t
    P3.write_text(t, encoding="utf-8", newline="\n")


def trim_p2():
    t = P2.read_text(encoding="utf-8")
    t = once(t, "141 craters larger than 100~km. Every IAU crater larger than 100~km matches a Robbins crater with a median centre\n"
                "offset of 1.0\\% of its diameter, and the Athabasca Valles floor falls in unit \\lAv\\ of the geologic map, as\n"
                "published. %% KB §41, §6, §69.134",
             "141 craters larger than 100~km. The Athabasca Valles floor falls in unit \\lAv\\ of the geologic map, as\n"
             "published. %% KB §41, §6, §69.134; the IAU-Robbins match (H4) went to Paper III under issue #9, 2026-12-05")
    P2.write_text(t, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    trim_p3()
    trim_p2()
    print("Paper III trimmed; Paper II's IAU-Robbins sentence removed.")
