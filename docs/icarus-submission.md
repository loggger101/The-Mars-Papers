# Submitting the three papers to Icarus

Chosen 2026-12-05 (issues #3, #4, #9): all three papers go to *Icarus* (Elsevier) together, as companions, on the
subscription route, which has no publication charge. Requirements below are from the Icarus Guide for Authors
(sciencedirect.com/journal/icarus/publish/guide-for-authors), read 2026-12-05; check it again before submitting.

## What each paper needs, and where it stands

| Item | Icarus asks | State |
|---|---|---|
| Manuscript | editable source (`.tex`) and a PDF; LaTeX may be two-column; the Elsevier LaTeX template is encouraged, not required | done: `papers/*/icarus/*.tex`, generated from the AASTeX papers by `tools/make_icarus.py` (two-column 5p, author-year, line numbers); built in CI |
| LaTeX upload | Editorial Manager cannot process subfolders: every file at one level ([Elsevier's LaTeX instructions](https://www.elsevier.com/researcher/author/policies-and-guidelines/latex-instructions), read 2026-12-05); if a PDF is allowed, the PDF as item "Manuscript" and one archive of the sources as "LaTeX source files"; LaTeX never as supplementary material | done: `tools/pack_icarus.py` writes `upload/icarus/<doc>/` with `<doc>-latex-source.zip`, `<doc>.pdf` and `<doc>-highlights.txt`, and proves the zip builds alone; CI's `<paper>-icarus-upload` artifact holds the same |
| Abstract | at most 250 words | done (#18): Paper I 242, Paper II 146, Paper III 244 |
| Highlights | 3 to 5 bullets, each at most 85 characters with spaces, uploaded as a separate file with "highlights" in its name | drafted: `papers/*/icarus/highlights.txt`; numbers checked by `tools/check_numbers.py` |
| Keywords | 3 to 5, in English, avoiding multi-word phrases with "and" or "of" | drafted: `papers/*/icarus/keywords.txt`; they replace the UAT keywords in the Elsevier template |
| Reference style | author-year (Harvard) | the papers already cite author-year through natbib |
| Generative-AI declaration | a section before the references, *Declaration of generative AI and AI-assisted technologies in the manuscript preparation process* | **the author's to write**; draft below |
| Competing interests | the declarations tool, and a statement | **the author's**; draft below |
| Funding | a statement, including when there was none | **the author's**; draft below |
| Author contributions | CRediT roles | **the author's**; draft below |
| Research data | deposit in a repository and give a link at submission, or state why not | the release `data-2026-12-06` on GitHub holds every file the papers cite (data-2026-11-12, the thermal-change rasters and report of final-2026-11-29, and the repository at 48cf014); archive it on Zenodo for a DOI (**the author's account**) |
| Cover letter | short, under a page; no funding, declarations or reviewers in it | drafted 2026-12-06: `docs/cover-letter.md`, one letter for the three companions; **the author's to confirm**, including that none is under consideration elsewhere |
| Graphical abstract | encouraged, optional | none |
| Figure resolution | Elsevier's artwork guide: halftones at least 300 dpi, combination art (images with labels or lines) at least 500 dpi, at the printed size; check the guide again before production | **partly done** (`docs/figures.md`): of the 49 raster figures, 24 printed below 300 dpi at the Icarus template's widths (522 pt text, 252 pt column). On 2026-12-06 twenty matplotlib charts were drawn again from their coursework scripts at 505--512 dpi into each paper's `figures/` folder, so 28 now print at 500 dpi or more. The 21 left need the project drive's rasters or ArcGIS Pro (the map layouts): 17 still print below 300 dpi, `crater_limit` (205), `ius_segmentation_sweep` (227) and `20_labels_v3` (245) lowest; `docs/figures.md` gives the pixel width each must be exported at. `pipeline.pdf` is vector |

Paper II's supplement goes as supplementary material, as its PDF (`upload/icarus/p2-supplement/p2-supplement.pdf`),
since Elsevier asks that LaTeX not be uploaded as supplementary material; Paper II's pack already prints the
supplement's numbers (Supplement S1, Table S1), so it does not need the supplement's files. Each companion still under review is cited as such; send the
editor copies with the submission. Since 2026-12-06 each paper cites its companions as `EdwardsPaperI`, `EdwardsPaperII`
and `EdwardsPaperIII` in `bib/references.bib`, in full at the first mention ("Edwards (2026a, hereafter Paper II)")
and as "Paper II" after it; the entries say "Submitted to Icarus", which is true only once the three are submitted
together. Change the status, and the year if it changes, when a paper is accepted or published.

## Draft declarations (the author confirms or rewrites each before use)

These are statements only the author can make. Each is a draft from what the repository records; none is in a paper
yet.

**Declaration of generative AI and AI-assisted technologies in the manuscript preparation process.** During the
preparation of this work the author used Claude (Anthropic), an AI assistant, to split the project report into these
three papers, to condense and edit their text, and to draft their abstracts and highlights. After using this tool,
the author reviewed and edited the content as needed and takes full responsibility for the content of the
publication.

The analysis itself also used the assistant (the analysis code, and the automated readings each paper reports with
their measured agreement); that is research use, described in each paper's methods and acknowledgments, not
manuscript preparation.

**Declaration of competing interest.** The author declares no known competing financial interests or personal
relationships that could have appeared to influence the work reported in this paper.

**Funding.** This research did not receive any specific grant from funding agencies in the public, commercial, or
not-for-profit sectors. *(Confirm: the work was coursework for OCN 4704 at the Florida Institute of Technology; name
any support that did exist.)*

**CRediT author statement.** Logan M Edwards: Conceptualization, Methodology, Software, Validation, Formal analysis,
Investigation, Data curation, Visualization, Writing – original draft, Writing – review and editing.

## Before submitting

1. ORCID iD: done, 0009-0005-3334-2386 (2026-12-05). It is on each AASTeX paper's `\author` line and, as a
   footnote, on each Icarus manuscript; enter it in Editorial Manager's author profile too.
2. Zenodo DOI for `data-2026-12-06` (upload its 18 assets to one record, about 14.6 GB); cite it in each paper's data statement and in `Edwards2026data`.
3. Confirm the four declarations above and add them to each paper.
4. After the last edit: `python tools/make_icarus.py`, `python tools/build.py`, `python tools/pack_icarus.py`.
   Upload from `upload/icarus/<paper>/` (or the CI run's `<paper>-icarus-upload` artifact for the merged commit):
   the PDF as "Manuscript", the zip as "LaTeX source files", the highlights as "Highlights"; never the files in
   `papers/*/icarus/` directly.
5. Preprints (arXiv astro-ph.EP) if wanted; Elsevier's sharing policy allows them.
6. The 21 figures `docs/figures.md` lists as left re-exported where the project drive is (the map layouts from
   ArcGIS Pro), at the pixel widths it gives, into each paper's `figures/` folder; before production at the latest.
7. Cover letter (`docs/cover-letter.md`, confirmed by the author), then submit the three together.
