# The split of the report into papers

Written by `tools/split_report.py` on 2026-12-05 from `source/mars_global_mosaic.tex` (the report at
coursework commit 48cf014). Lines are the report's. Shared units were copied into both papers and are
to be trimmed in each.

| Report lines | Unit | Paper 1 | Paper 2 |
|---|---|:-:|:-:|
| 57–94 | `section{Introduction}` | ✓ | ✓ |
| 95–96 | `section{Data}` | ✓ | ✓ |
| 97–127 | `subsection{The source mosaics}` | ✓ | ✓ |
| 128–142 | `subsection{Reference data}` | ✓ | ✓ |
| 143–186 | `subsection{The analysis extent and the type areas}` | ✓ | ✓ |
| 187–194 | `section{Methods}` | ✓ | ✓ |
| 195–215 | `subsection{Co-registration on one grid}` | ✓ | ✓ |
| 216–224 | `subsection{The classification stack}` | ✓ |  |
| 225–232 | `subsection{The diurnal-contrast index}` | ✓ |  |
| 233–256 | `subsection{Object-based classes at the type area}` |  | ✓ |
| 257–281 | `subsection{Closed depressions and channels}` |  | ✓ |
| 282–373 | `subsection{Supervised classification and its score}` |  | ✓ |
| 374–387 | `subsection{Deep learning}` |  | ✓ |
| 388–395 | `subsection{Uncertainty}` |  | ✓ |
| 396–424 | `subsection{Predictions, checks and what repeats}` |  | ✓ |
| 425–458 | `subsection{Who judged what}` |  | ✓ |
| 459–460 | `section{Results}` | ✓ | ✓ |
| 461–496 | `subsection{The mosaic and the case for fusion}` | ✓ |  |
| 497–591 | `subsection{What the thermal pair can and cannot do}` | ✓ |  |
| 592–699 | `subsection{Craters}` |  | ✓ |
| 700–827 | `subsection{Channels}` |  | ✓ |
| 828–887 | `subsection{Lava flows}` | ✓ |  |
| 888–1075 | `subsection{The landform classification}` |  | ✓ |
| 1076–1131 | `subsection{Seven classes}` |  | ✓ |
| 1132–1208 | `subsection{Deep learning}` |  | ✓ |
| 1209–1362 | `subsection{The third label set: the lead maps}` |  | ✓ |
| 1363–1391 | `subsection{Where the two methods agree}` |  | ✓ |
| 1392–1434 | `subsection{A probability sample}` |  | ✓ |
| 1435–1480 | `subsection{Whether the composite's classes repeat (H3)}` |  | ✓ |
| 1481–1482 | `section{Discussion}` | ✓ | ✓ |
| 1483–1534 | `subsection{The hypotheses and questions}` |  | ✓ |
| 1535–1556 | `subsection{The question at Athabasca Valles}` | ✓ |  |
| 1557–1573 | `subsection{The thermal infrared at four distances}` | ✓ |  |
| 1574–1650 | `subsection{What the thermal bands carry: calibrated material labels}` | ✓ |  |
| 1651–1677 | `subsection{What each score measures}` |  | ✓ |
| 1678–1698 | `subsection{Against earlier automated mapping}` |  | ✓ |
| 1699–1776 | `subsection{Limits}` | ✓ | ✓ |
| 1777–1792 | `subsection{Future work}` |  | ✓ |
| 1793–1837 | `section{Conclusions}` | ✓ | ✓ |
| 1838–1860 | `section*{Data availability}` | ✓ | ✓ |
| 1861–1862 | `appendix` |  | ✓ |
| 1863–1943 | `section{The rules of the third label set}` |  | ✓ |
| 1944–2117 | `section{Predictions written before each run, and their outcomes}` |  | ✓ |
| 2118–2189 | `section{The U-Net trainings class by class and block by block}` |  | ✓ |

## p1-thermal.tex

14 figures, 27 labels. References to labels that are now in the other paper or gone (5), each to be rewritten or removed:

- `sec:hypdisc`
- `sec:landforms`
- `sec:segments`
- `sec:v3`
- `sec:who`

## p2-landforms.tex

39 figures, 67 labels. References to labels that are now in the other paper or gone (3), each to be rewritten or removed:

- `fig:t8`
- `sec:lava`
- `sec:material`

## Since the seed

- **2026-12-05: every dangling reference above is resolved.** Each now names the companion paper, `\paperI` or
  `\paperII` (defined in both preambles as "Paper I" / "Paper II", to become a citation at submission), and keeps the
  report label it replaced in a comment at the end of its line. Both papers are `strict_refs: true` in CI. The lists
  above record the seed and are not kept current; `tools/split_report.py --check` no longer passes, as expected.
- **Two places where one paper leans on the other's material**, for the trim:
  - Paper I's diurnal-contrast result at Ius Chasma uses the object-based classes whose method is in Paper II
    (`sec:segments`). Either describe the classes briefly in Paper I or cite Paper II for them.
  - Paper II compares its seven-class map with SIM 3292 units as "the seven-class form of" `fig:t8`, a figure that
    went to Paper I with the lava-flow section. **Resolved 2026-12-05:** `fig:t8` and `fig:mapsunits` (with its
    paragraph) moved to Paper II; Paper I cites Paper II for them.
  - The Ius Chasma classes: **resolved 2026-12-05** by a short paragraph in Paper I's Methods.
  - Paper I has its own predictions appendix since 2026-12-05: the report's two material-label groups, verbatim.

## Paper III (2026-12-05)

The author decided to split paper 2 further. `tools/split_paper3.py` moved three units out of paper 2 into a new
`papers/p3-detectors/p3-detectors.tex`: *Closed depressions and channels* (Methods), *Craters* and *Channels*
(Results), with their figures. Paper III also got copies of paper 2's Introduction, Data, Methods heading,
Co-registration, Results and Discussion headings, *The hypotheses and questions*, Limits, Conclusions and Data
availability, to be trimmed. Every reference to a label that now lives in another paper names that paper
(`\paperI`/`\paperII`/`\paperIII`), and the old label is kept in a comment; comments themselves were not rewritten.
Paper II: 36 pages, 30 figures. Paper III: 16 pages, 14 figures.

## Paper II's supplement (2026-12-05)

The author decided to move Paper II's three appendices to a supplement. `tools/make_supplement.py` moved them,
unchanged, into `papers/p2-landforms/p2-supplement.tex` as sections S1-S3 (tables S1-S3). The paper and the
supplement read each other's labels through `xr`, so "Appendix~\ref{...}" became "Supplement~\ref{...}" in the paper
and nothing else in either text changed. Paper II: 36 -> 30 pages. Papers I and III each carry their own predictions
appendix, copied verbatim from the report's groups that belong to them; the supplement keeps the whole list.

## Paper II's condensation (issue #2)

The author decided not to split Paper II again but to condense it: lead with the third label set, move the four- and
seven-class rounds to the supplement, move test T1 to Paper I, and move the four-class map to the supplement. The
plan, step by step, is on issue #2. `tools/condense_p2.py` does each step once.

**Step 1 (2026-12-05): what belongs to Papers I and III leaves Paper II.** Three subsections Paper III had no copy of
were copied into it whole: *Who judged what* (with the candidate-review figure, `fig:review`), *Against earlier
automated mapping* and *Future work*; references to labels only Paper II defines point at `\paperII`, each with its
`%% was ...` comment. Paper III trims them under issue #9. Paper II then lost:

| Where | What went | To |
|---|---|---|
| Abstract | closed depressions, routed channels, lava flows, the hypothesis count and H4's rims; H3's verdict came in | III, I |
| Introduction | "Section answers each" now says which paper tests which hypothesis | |
| Pipeline caption | the candidate counts | III |
| Who judged what | the candidate review, `fig:review`, the margins and channel readings and their checks | III, I |
| Hypotheses | the H1, H2 and H4 discussion; Q5 and T7; table rows H1, H2, H4, T3, T7, Q5 | I, III |
| Against earlier automated mapping | the crater (Silburt) and valley (Luo, Alemanno) comparisons | III |
| Limits | the detector paragraph and the candidate-review precisions | III (already in its Limits) |
| Future work | the H1 margins, H2 rilles and crater-diameter steps (five steps become three) | I, III |
| Conclusions | items on crater rims and routed channels, and the H2 clause | III |

Paper II: 30 -> 29 pages, 30 -> 29 figure panels. Paper III: 17 -> 18 pages.

**Step 2 (2026-12-05): test T1 moves to Paper I.** Whether the thermal bands help the landform classification is
Paper I's question, and Paper I already summarised it from Paper II. The four T1 units of Paper II's results (the
maximum-likelihood ablation and the SVM retrained without each band group; how much of the map the thermal bands
decide; the U-Net and the scikit-learn stand-in retrained without them; Table `tab:t1`) and its two figures
(`fig:ablation`, `fig:thermalchange`) moved, unchanged but for references, into a new Paper I results subsection,
*The thermal bands on landform labels* (`sec:t1`), before *Lava flows*, under one new paragraph saying where the
maps are. References to Paper II's `fig:extraruns` and `sec:v3` point at `\paperII`; the predictions reference
now names Paper I's own appendix, which gained the supplement's two T1 groups (*The U-Net without the thermal
bands*, *The thermal bands mapped over ±60°*), copied unchanged; the supplement keeps the whole list.

| Paper | Change |
|---|---|
| I | new `sec:t1`; one new abstract sentence and conclusion item; five pointers to "Paper II's T1" now name `sec:t1` |
| II | one new summary paragraph in place of T1; the thermal-share sentence of *Against earlier automated mapping* and the thermal sentences of conclusion 5 cut to a citation of Paper I |

Paper I: 14 -> 16 pages, 11 -> 13 figures. Paper II: 29 -> 27 pages, 29 -> 27 figure panels.

**Steps 3-5 (2026-12-05): the history goes to the supplement.** `tools/condense_p2.py steps3to5` moved, unchanged
but for references, these Paper II units to three new supplement sections:

| Supplement | What | From Paper II |
|---|---|---|
| S4 *The four- and seven-class rounds* (`app:rounds`) | the four-class map paragraphs and figures (`fig:landforms`, `fig:accuracy`, `fig:zoom`), *Seven classes* (`fig:landforms7`), *Deep learning* (`fig:dl`, `fig:unet`, `fig:unet7`), and `fig:t8` | Results |
| S5 *Object-based classes and H3 at Ius Chasma* (`app:h3`) | *Object-based classes at the type area* (`fig:segsweep`), *Whether the composite's classes repeat (H3)* (`tab:t6`, `fig:t6`) | Methods, Results |
| S6 *The retraining against the extra volcanic edifice* (`app:squares`) | the squares paragraph | *The third label set* |

Each new section opens with one or two new sentences. Paper II gained *How the labels evolved* (`sec:evolved`), two
new paragraphs summarising the first two rounds, followed by what stayed of *The landform classification*: the
geography and height baselines, `fig:baselines`, `tab:svm` and the T1 summary. A one-sentence stub replaces the
squares paragraph. Main-text `Section~\ref` to a moved label became `Supplement~\ref`, and in the moved text
`Supplement~\ref` to a supplement label became `Section~\ref`, each with its `%% was` comment. Figure and table
references needed no change: `xr` prints them with their S.

Paper II: 27 -> 20 pages, 27 -> 14 figure panels. Supplement: 7 -> 14 pages, 0 -> 13 figure panels.

**Step 6 (2026-12-05): the shared sections cut to the landform paper.** Hand edits, each marked in a `%% step 6`
comment:

| Where | Change |
|---|---|
| Introduction | "the three families" became "landform classes"; the goals list says which goals Papers I and III serve; a semicolon left by step 1 became a full stop |
| What each score measures | the block-independence paragraph cut to what the landform scores need; the numbers are Paper I's |
| Limits | the THEMIS data limit and the material-label numbers left to Paper I; the label audit, now in *How the labels evolved*, cut to what it does not say; the squares reference points at S6; "the catalogue the crater results are checked against" became "the crater catalogue" |
| Future work | the material-label and THEMIS-inertia step left to Paper I (three steps became two); the squares reference points at S6 |
| Conclusions | eight items in the report, now five: stack with Q6 and H3; the four-class map and baselines; seven classes; the lead maps; a new item on what one pixel's class means (second training, agreement) |

Paper I: its *Lava flows* discussion pointed to "the calibrated products named under Future work", a section Paper I
does not have; it now points to *Limits* (`sec:limits`, new label), which names them.

## Paper III's trim (issue #9, 2026-12-05)

`tools/trim_p3.py`, run once, cut the shared sections Paper III was seeded with to the crater and channel paper. Kept
passages were extracted from the file, not retyped; new or rewritten text carries a dated `issue #9` comment.

| Where | Change |
|---|---|
| Abstract | rewritten from Paper III's own Results; no new number |
| Keywords | the SVM and CNN concepts dropped (Paper II's) |
| Introduction | the landform-class sentence left to Paper II; the goals paragraph names the goals and hypotheses this paper serves: H2, H4 and Q5 |
| Reference data | the TES and THEMIS inertia, albedo and dust references left to Paper I; the geologic map's structure layer and the two valley maps named; the IAU-Robbins match kept |
| Figures | the locator caption no longer calls the volcanic units "the lava-flow reference of this study"; the processing-chain caption cut to the detector branch |
| Methods | a new paragraph defines the diurnal-contrast index, which H2 reads, and the rock-floored cut ($<-0.15$) |
| Who judged what | the candidate review and its checks only; the label-set and probability-sample readings are Paper II's |
| The hypotheses and questions | H2 and H4, with Q5; Table `tab:hyp` keeps H2, H4, T7 and Q5 |
| Against earlier automated mapping | the crater and valley comparisons, and one closing sentence on image gradients; the landform-class and thermal-share comparisons left to Papers II and I |
| Limits | the detectors paragraph, a sentence on the display mosaics behind H2's thermal response, and the review paragraph (byte-exact) |
| Future work | two steps: finer rilles for H2, a rim-based crater diameter |
| Conclusions | the grid, crater and channel items byte-exact; new items for T2, H2 and the review |
| Data availability, acknowledgments | only what this paper uses; the automated readings point to `sec:who` |

Co-registration was left whole, as in Paper I. Paper II dropped its IAU-Robbins matching sentence, now Paper III's.
Paper III: 18 -> 16 pages.

## The stack goes to Paper II; each paper keeps only its own (2026-12-06)

The author decided that Paper II, whose first goal is the co-registered stack, holds the description of the stack in
full, and that Papers I and III keep only what their own tests rest on and cite Paper II for the rest, so that the
three companions do not repeat the same 1.5 pages to the journal. A read of all three papers for anything in the wrong
paper found the rest of the changes below. Kept passages were not retyped; the two moved paragraphs were copied by
script, byte for byte. Each change carries a dated `2026-12-06` comment.

| Paper | Change |
|---|---|
| II | *The classification stack* (`sec:stack`) moved in whole from Paper I: Paper II classifies on it and never described it |
| II | Introduction opens on the three data sets, not on Paper I's Athabasca Valles question; the crater and valley literature cut to a clause and a pointer to Paper III |
| II | Reference data: the dust cover index and the 100 m THEMIS inertia mosaic (Paper I's material-label tests only), "the lava-flow reference" and the Athabasca floor's unit left to Paper I; the IAU gazetteer kept |
| II | the Athabasca type-area figure left to Paper I; the locator caption no longer says "the lava-flow reference of this study" |
| II | Uncertainty: the flow-margin (Paper I) and channel (Paper III) intervals cut; the pipeline caption points to Paper I for T1; Q4 points to Paper I for the band correlations; the data statement names the IAU names and the valley map, not the dust cover and THEMIS inertia maps |
| I | Data and Methods condensed: no table of the source mosaics, no locator figure, the extent in two sentences, co-registration in one paragraph (the THEMIS pair never resampled, the DEM exact at 200 m), the classification stack in two sentences, all pointing to Paper II; the THEMIS display-product paragraph kept whole, since the paper rests on it |
| I | the Athabasca discussion names Paper III for the closed-depression detector's reversed crater order and the channel candidates' gradients and thermal response |
| I | Limits gains the report's block-independence paragraph (KB §69.141), which Paper II cites Paper I for and which only Paper I's appendix (group B) had reported |
| I | appendix: T13, about Paper II's maps on the thermophysical units, cut (material-label group 22 -> 18 predictions, 18 -> 15 held); acknowledgment names Paper I's own automated reading (the traced margins) |
| I, III | the grid conclusion item, Paper II's, cut |
| III | Introduction opens on what an elevation model finds (fill, routing), not on Paper I's question |
| III | Data and Methods condensed like Paper I's: no table, locator, Athabasca or processing-chain figure (the review figure shows both windows); co-registration keeps the DEM warp, Horn's method and the last-column repair, which the detectors rest on |
| III | appendix: Q6-1 to Q6-3 cut (Q6 is Paper II's; group 6 -> 3 predictions, 4 -> 2 held); Limits no longer counts the 86 traced margins among the detector products; review caption names Paper I for the margins; PyTorch and TES left out of software and facilities |

Shared 12-word runs between the papers' prose (comments removed), before -> after: I-II 1,765 -> 840 words of
Paper I, I-III 1,684 -> 676, II-III 1,998 -> 899 words of Paper II. What is left is mostly the author block, keywords,
acknowledgments, data statements, the type-area sentence, the shared references, Paper I's THEMIS paragraph and the
DEM sentences Paper III's detectors rest on.

Paper I: 16 -> 15 pages, 13 -> 12 figures. Paper II: 20 -> 19 pages, 14 -> 13 figure panels. Paper III: 16 -> 13
pages, 15 -> 12 figures. Supplement unchanged.

### A referee's read of the three papers (2026-12-06, later)

| Paper | Change |
|---|---|
| II | two sentences the morning's dated comments had hidden from the PDF restored: "Polygons in one held-out block share its geology and its errors" (Uncertainty) and "Q5, on tributary orders, is answered in Paper III" (Discussion); a comment had been put mid-line in front of them. Every line that commit added was checked for the same fault; no other was found |
| II | the hypothesis table's T1 row names Paper I, where T1 is reported |
| I | *What the thermal bands carry: calibrated material labels* (`sec:material`) moved, unchanged and by script, from the Discussion to the Results, before *Lava flows*: it reports results that the Discussion's *thermal infrared at four distances* then drew on before they were given |
| I | the Ius Chasma classes point to the index subsection (`sec:index`), not to the Methods as a whole; T1's second paragraph no longer repeats its first; the appendix's T13 sentence reworded |
| III | the two sentences on H2's third stage joined, as they said one thing |
| III, supplement | prediction H4-1: "The agent expected this one to fail" names the AI assistant, as the acknowledgments do |

No number changed. Pages are as above.

## The bibliography checked and the supplement read (2026-12-06)

Each of the 44 DOIs in `bib/references.bib` was resolved at doi.org and its registered title, year, authors, journal,
volume and pages compared with the entry. 40 matched outright. The four flagged were sound: Tanaka2014's title names
the map's series and scale; Ronneberger2015 is registered under its Lecture Notes series; Kunsch1989 differed by a
LaTeX umlaut; GDAL cites the project's concept DOI as GDAL asks, which resolves to the latest release. Mellon2000's
registered record lists only its first author; Semantic Scholar lists the four the entry gives. He2016 and Lin2017
gained DOIs, each matched at doi.org and OpenAlex, and Lin2017's pages became the IEEE record's (2999--3007, not the
CVF open-access 2980--2988). The three claims quoted from other papers were read in their abstracts and hold:
Silburt2019's 92%, Wilhelm2020's 16,150 samples of fifteen landforms, Luo2009's map edited by eye.

| Document | Change |
|---|---|
| supplement | S1 and S5 pointed to Paper II's whole Discussion for statements in its Limits; now to `sec:limits` (label added in Paper II) |
| supplement | S3 cited "Appendix S2"; now "Section S2", as elsewhere; S4 no longer says "as the report gave them" (a source the reader cannot see) or "this paper" for Paper II |

Every prediction count in S2 was re-added from its items: 33 and 21 held, 61 and 45, 94 and 66, each group's own.

## Each paper and its materials stand alone, with no passage repeated that one of them does not need (2026-12-06)

| Document | Change |
|---|---|
| supplement | S2 listed all 94 of the project's predictions, those of Papers I and III among them (word for word as their own appendices give them). It now lists only Paper II's: the runs behind the lead maps, Q6 and T13; 38 predictions, 25 held. The U-Net retrained without the thermal bands (T1, T2) is Paper I's test and stays in Paper I's appendix. Papers I's and III's appendix openings no longer say the supplement gives their predictions in full |
| II | the THEMIS paragraph cut to one sentence that points to Paper I, whose argument rests on the labels and stretches; the Viking sentences said in Paper II's own shorter words; the T1 summary cut to its verdict; the diurnal-contrast index in the pipeline caption points to Paper I |
| III | the project's four goals, listed in Paper II, cut to one clause; the "global mosaics ... available for years" framing, the extent, the methods opening, the co-registration and the automated-readings sentence reworded and shortened so as not to repeat Papers I's and II's; the cubic-warp comparison left to Paper II |
| I | the "available for years ... three coordinate frames" framing, Paper II's, cut to one clause; the data statement lists this paper's products, not Paper II's maps and models; the T1 section names the three label sets, their held-out polygons and the seven classes, so the 237 and 1,652 polygons read without Paper II |
| tools | `check_numbers.py` ignores `\citealt` and the citation-alias commands, as it did `\citep`; a planted number is still caught |

Shared 12-word runs, words of the first document, before -> after this pass: I-II 697 -> 620, I-III 492 -> 492
(Paper III's reworded sentences were mostly shared with Paper II), II-III 680 -> 617, I-supplement 731 -> 60,
III-supplement 382 -> 60. What is left is what each paper needs to stand alone and journals expect to recur: the
author block and keywords, the acknowledgments, the data statements' licences, the reference data's identities, the
two type areas' coordinates and the appendices' opening sentence.
