# The Mars Papers: rules for agents

Two journal papers split from the final report of the coursework repository
`loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data` (local: `..\Mars_Terrestrial_GlobalMosaic_GIS-Data`). Read
`README.md` for the layout and `docs/split-map.md` for which report section went where.

## Never

- **Never edit the coursework repository from here**, least of all its final paper
  (`Mars Remote Sensing Project/Deliverables/Final/paper/`): the author is submitting it to the professor exactly as
  it is. Read it; change nothing.
- **Never edit `source/`.** It is the report frozen at coursework commit `48cf014`; CI fails if a byte changes
  (`source/SHA256SUMS`). New or changed figures go in the paper's own `figures/` folder, which takes precedence.
- **Never rerun `tools/split_report.py --force`, `tools/split_paper3.py`, `tools/make_supplement.py`, `tools/trim_p3.py`, `tools/cut_abstracts.py` or a finished step of `tools/condense_p2.py`** once a paper has been edited by hand: it overwrites the papers with
  the seed. `--check` is only expected to pass while the papers are untouched.

## Numbers

- Every number in a paper must trace to a source. The `KB §…` comments refer to the coursework repository's
  `Mars Remote Sensing Project/PROJECT-KNOWLEDGE.md` **at commit `48cf014`**; keep them beside the numbers.
- A number quoted from a later coursework commit names that commit in its comment. A new number needs a comment
  naming the script or log that produced it, and a line in `papers/<paper>/new-numbers.txt`; `tools/check_numbers.py`
  (in CI) fails on any number the report does not state. Never write a number from memory.
- Rewriting prose: keep the report's plain, impersonal voice. Reuse its sentences where they fit, and mark rewritten
  passages with a dated comment saying what went where.

## Working

- **`papers/*/icarus/*.tex` are generated** by `tools/make_icarus.py` from the AASTeX papers (Elsevier's
  `elsarticle`, for Icarus). Never edit them: edit the AASTeX source, then rerun the script and commit both; CI
  (`make_icarus.py --check`) fails on a stale copy. `tools/build.py` builds them too (`tlmgr.bat install elsarticle
  lineno`, 2026-12-05, on this laptop).
- **Upload only the packs.** Editorial Manager takes no subfolders and does not see the companion's `.aux`, so the
  manuscripts in `papers/*/icarus/` cannot be uploaded as they are. `tools/pack_icarus.py` (after `tools/build.py`)
  writes `upload/icarus/<doc>/` (git-ignored): a flat source zip, its PDF and the highlights, and fails unless the
  zip builds alone to the same pages, labels and citations. CI keeps them as the `<paper>-icarus-upload` artifact.

- Both papers use AASTeX 7. Build and check with `python tools/build.py` before every commit that touches a paper;
  it runs CI's steps (`.github/workflows/papers.yml`) and fails on a LaTeX error, an undefined citation, or an
  undefined `\ref` (both papers are `strict_refs: true` since 2026-12-05). On this laptop AASTeX came from TinyTeX
  (`tlmgr.bat install aastex`, 2026-12-05); put `%APPDATA%\TinyTeX\bin\windows` on PATH first. The other machine
  may not have it yet; CI is the check there.
- The papers are Paper I (`p1-thermal`), Paper II (`p2-landforms`) and Paper III (`p3-detectors`). Point at a
  companion with `\paperI` / `\paperII` / `\paperIII`, never `\ref` to a label that lives in the other paper; keep the old label in an end-of-line comment.
- Paper II's supplement (`p2-supplement.tex`) and the paper read each other's labels through `xr`; always build them
  together (`tools/build.py p2-landforms` does), and refer to its sections as `Supplement~\ref{...}`.
- The bibliography is the shared `bib/references.bib`; add entries there, not in `source/`.
- Track work in GitHub issues under the paper's milestone and label (`paper-1`, `paper-2`).
- Run `date` before writing a date anywhere.
- End commit messages with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` when an agent wrote the change.
