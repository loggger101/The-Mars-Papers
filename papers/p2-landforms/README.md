# Paper 2: the ±60° landform map

**Working title:** A Landform Map of Mars at ±60° from a Co-registered Visible, Thermal-Infrared and Elevation Stack

The landform maps of the report: the stack, the support vector machine and the U-Net, how the labels evolved over
three rounds, the lead maps on the third label set, where the two methods agree, and the probability sample.
Crater and channel detection went to paper 3 and test T1 to paper 1. The supplement (`p2-supplement.tex`) holds the
label rules, the predictions, the U-Net trainings by class and block, the four- and seven-class rounds in full, the
object-based classes and H3, and the retraining against the extra edifice. The condensation plan is on issue #2;
step 6 (trim Discussion, Limits and Conclusions; settle the title) is left.

- Source: `p2-landforms.tex`, seeded 2026-12-05 by `tools/split_report.py`.
- Figures: put new or changed figures in `figures/` here; anything else comes from `source/figures/`.
- Venue: not chosen. Candidates discussed: Earth and Space Science (AGU) as a data-and-methods paper; The Planetary
  Science Journal (AAS).
- To do: milestone *Paper 2* in the issues; dangling references in `docs/split-map.md`.
