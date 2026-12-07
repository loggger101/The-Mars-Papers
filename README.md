# The Mars Papers

Journal papers drawn from *A Co-registered Visible, Thermal-Infrared and Elevation Stack of Mars at ±60°: What It
Maps and What It Cannot*, the final report (51 pages, 50 figures) for OCN 4704 Remote Sensing at the Florida Institute
of Technology, Fall 2026. The report is too long and covers too much for one journal paper, so it is split into three
papers here.

The report itself, and the data, models and scripts behind every number in it, stay in the coursework repository
[loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data).
This repository holds only the work on the papers.

## The papers

| | Working title | Folder | Status |
|---|---|---|---|
| 1 | The THEMIS Global Mosaics of Mars Hold Thermal Inertia Only as Local Contrast | [`papers/p1-thermal`](papers/p1-thermal) | trimmed, with test T1 on the landform labels moved in from paper 2 (15 pages, 12 figures): own title, abstract, introduction, scoring method, limits, conclusions and predictions appendix; the stack described briefly, citing paper 2 |
| 2 | Landform Maps of Mars at ±60° from a Co-registered Visible, Thermal-Infrared and Elevation Stack, Scored on Unseen Blocks, a Geography Baseline and a Probability Sample | [`papers/p2-landforms`](papers/p2-landforms) | condensed (issue #2): crater and channel detection moved to paper 3 and test T1 to paper 1; leads with the third label set, the earlier rounds in the supplement; holds the stack (data, co-registration, classification stack) in full for all three (19 pages, 13 figure panels; supplement 14 pages, 13) |
| 3 | An Elevation Model Finds Half of Mars's Craters and Few of Its Valleys: Closed Depressions, Image-Gradient Rims and Routed Channels at ±60° | [`papers/p3-detectors`](papers/p3-detectors) | trimmed to the crater and channel paper (issue #9): own abstract, H2, H4 and Q5, the candidate review and its checks; the stack described briefly, citing paper 2 (14 pages, 12 figures; 13 in the Icarus layout); findings-style title chosen |

Paper 1 covers the thermal-infrared finding: the THEMIS day and night mosaics are 8-bit products stretched region by
region, so they track calibrated thermal inertia only weakly. It also holds the lava-flow and Athabasca Valles results.
Paper 2 is the ±60° landform map: the support vector machine and U-Net classifications and the open data release.
Paper 3 is the detectors: closed depressions and image-gradient crater rims against the crater catalogue, and routed
channels against the valley map, with hypotheses H2 and H4. [`docs/split-map.md`](docs/split-map.md) lists which section of the report went
to which paper. All three go to *Icarus* together ([`docs/icarus-submission.md`](docs/icarus-submission.md));
progress is tracked in the
[issues](https://github.com/loggger101/The-Mars-Papers/issues) and one milestone per paper.

## Layout

| Path | What it is |
|---|---|
| `source/` | A frozen, byte-exact copy of the report's paper folder at coursework commit `48cf014`: `.tex`, `.bib`, `.bbl`, PDF and figures. Never edited; CI checks it against `source/SHA256SUMS`. |
| `papers/p1-thermal/`, `papers/p2-landforms/`, `papers/p3-detectors/` | One folder per paper, each with its own `.tex`. Figures in a paper's own `figures/` take precedence over `source/figures/`. |
| `bib/references.bib` | The shared bibliography, started as a copy of the report's. |
| `tools/split_report.py` | The script that seeded papers 1 and 2 from `source/` (run once, 2026-12-05). `--check` proves the seed. |
| `papers/p2-landforms/p2-supplement.tex` | Paper 2's supplement: its three former appendices (S1–S3), the first two label rounds (S4), the object-based classes and H3 (S5), and the retraining against the extra edifice (S6). Paper and supplement read each other's labels (`xr`) and are built together. |
| `tools/make_supplement.py` | The script that moved paper 2's appendices into the supplement (run once, 2026-12-05). |
| `tools/split_paper3.py` | The script that moved crater and channel detection from paper 2 into paper 3 (run once, 2026-12-05). |
| `tools/condense_p2.py` | The steps of paper 2's condensation (issue #2), one function each; each step runs once. |
| `tools/trim_p3.py` | The trim of paper 3 to the crater and channel paper (issue #9; run once, 2026-12-05). |
| `docs/split-map.md` | Which report section went where, and the cross-references each paper has lost. |
| `docs/icarus-submission.md` | What Icarus asks for at submission, where each item stands, and draft declarations for the author. |
| `papers/*/icarus/` | Each paper's Icarus manuscript, generated (never edited) by `tools/make_icarus.py`, with its highlights and keywords; `tools/check_numbers.py` checks the highlights' numbers. |
| `tools/make_icarus.py` | Generates the Icarus (`elsarticle`) manuscripts from the AASTeX papers; `--check` (in CI) fails on a stale copy. |
| `tools/pack_icarus.py` | Packs each Icarus manuscript for Editorial Manager: one flat zip of the source and figures (references to the companion resolved to their numbers), its PDF and the highlights, in `upload/icarus/` (git-ignored; CI's `<paper>-icarus-upload` artifact). Fails unless the zip builds alone exactly as the repository's build does. |

## Where the numbers come from

Every number in the report has a comment beside it naming the section of the coursework repository's knowledge base
(`KB §…`, in `Mars Remote Sensing Project/PROJECT-KNOWLEDGE.md`) it is quoted from. The papers keep those comments.
They refer to the coursework repository **at commit `48cf014`**, so each number can still be checked against its
source.

## Building

The papers use AASTeX 7 (`aastex701.cls`). On every push, GitHub Actions compiles both papers in a pinned TeX Live
image and keeps the PDFs as run artifacts; PDFs of the papers are not committed. A broken `\ref` or citation fails
the build.

To build locally you need AASTeX 7 (`tlmgr install aastex`; with TinyTeX on Windows, `tlmgr` is `tlmgr.bat` in
`%APPDATA%\TinyTeX\bin\windows`, which may not be on PATH). Then, from the repository root:

```
python tools/build.py              # both papers, the same steps and checks as CI
python tools/build.py p1-thermal   # one paper
```

It prints each paper's page count and any undefined citation or reference, and fails where CI would.

`python tools/check_numbers.py` checks that every number in a paper's text is one the report states. A number that is
new on purpose goes in `papers/<paper>/new-numbers.txt` with the script or log it comes from. CI runs this check
too. It matches numbers, not the sentences they appear in, so it catches a mistyped or invented figure but not one
copied into the wrong sentence.

## Licence and citation

Text, figures and data are under [CC BY 4.0](LICENSE-CC-BY-4.0.txt); code is under the [MIT licence](LICENSE). To
cite this work, use [`CITATION.cff`](CITATION.cff); for the maps, models and scripts, cite the coursework repository.
