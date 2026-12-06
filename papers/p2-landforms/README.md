# Paper 2: the ±60° landform map

**Title:** Landform Maps of Mars at ±60° from a Co-registered Visible, Thermal-Infrared and Elevation Stack, Scored on Unseen Blocks, a Geography Baseline and a Probability Sample

The landform maps of the report: the stack, the support vector machine and the U-Net, how the labels evolved over
three rounds, the lead maps on the third label set, where the two methods agree, and the probability sample.
Crater and channel detection went to paper 3 and test T1 to paper 1. The supplement (`p2-supplement.tex`) holds the
label rules, the predictions, the U-Net trainings by class and block, the four- and seven-class rounds in full, the
object-based classes and H3, and the retraining against the extra edifice. The condensation plan on issue #2 is
done but for the title.

- Source: `p2-landforms.tex`, seeded 2026-12-05 by `tools/split_report.py`.
- Figures: put new or changed figures in `figures/` here; anything else comes from `source/figures/`.
- Venue: *Icarus* (chosen 2026-12-05, with the other two papers as companions). Highlights and keywords in
  `icarus/`; what is left before submitting is in `docs/icarus-submission.md`.
- To do: milestone *Paper 2* in the issues; dangling references in `docs/split-map.md`.
