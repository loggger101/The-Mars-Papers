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
- **Never rerun `tools/split_report.py --force`** once a paper has been edited by hand: it overwrites the papers with
  the seed. `--check` is only expected to pass while the papers are untouched.

## Numbers

- Every number in a paper must trace to a source. The `KB §…` comments refer to the coursework repository's
  `Mars Remote Sensing Project/PROJECT-KNOWLEDGE.md` **at commit `48cf014`**; keep them beside the numbers.
- A number quoted from a later coursework commit names that commit in its comment. A new number needs a comment
  naming the script or log that produced it. Never write a number from memory.

## Working

- Both papers use AASTeX 7. This laptop's TinyTeX has no `aastex701.cls`, so CI (`.github/workflows/papers.yml`)
  is the compile check: it fails on any LaTeX error or undefined citation. Undefined `\ref`s only warn while
  a paper is in the matrix with `strict_refs: false`; set it to `true` once that paper's dangling references
  (listed in `docs/split-map.md`) are resolved.
- The bibliography is the shared `bib/references.bib`; add entries there, not in `source/`.
- Track work in GitHub issues under the paper's milestone and label (`paper-1`, `paper-2`).
- Run `date` before writing a date anywhere.
- End commit messages with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` when an agent wrote the change.
