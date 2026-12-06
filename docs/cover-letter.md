# Cover letter (draft)

Drafted 2026-12-06 from the three papers' titles, abstracts and introductions; every number is in the papers. **The
author's to confirm or rewrite before use.** Icarus asks for a short letter, under a page, with no funding,
declarations or suggested reviewers in it (`docs/icarus-submission.md`). One letter introduces the three companions;
upload the same letter with each.

---

Dear Editor,

I submit three companion manuscripts for consideration in *Icarus*:

1. *The THEMIS Global Mosaics of Mars Hold Thermal Inertia Only as Local Contrast* (Paper I);
2. *Landform Maps of Mars at ±60° from a Co-registered Visible, Thermal-Infrared and Elevation Stack, Scored on
   Unseen Blocks, a Geography Baseline and a Probability Sample* (Paper II), with a supplement;
3. *An Elevation Model Finds Half of Mars's Craters and Few of Its Valleys: Closed Depressions, Image-Gradient Rims and
   Routed Channels at ±60°* (Paper III).

The three come from one project, which co-registered Viking MDIM 2.1 colour, the THEMIS day and night infrared
mosaics and the HRSC/MOLA elevation model on one grid over ±60° latitude, 86.6% of Mars, and asked whether that stack
separates lava, water and impact landforms. Paper II describes the stack and the landform maps made from it; Papers I
and III cite it for the stack and report their own tests. Each paper stands alone, and none repeats another's results.

Paper I asks how much calibrated thermal inertia the global THEMIS mosaics carry. They are 8-bit display products
stretched region by region. Against TES and 100 m THEMIS thermal inertia they
keep inertia as local contrast within about 10 km and lose it across regions, and on three calibrated material labels
they add under two points of accuracy across held-out ground.

Paper II maps landforms from the stack and scores the maps on whole 15° blocks never used in training, beside a
geography-only baseline and a probability sample. A U-Net trained on rule-made labels scores 87.6% on held-out
polygons, holds 86.6% and 85.4% on two other draws of held-out blocks, and falls to 49.6% on the probability sample;
the paper reports why the scores differ.

Paper III scores crater and channel detectors built on the elevation model against independent catalogues. Closed
depressions recover about half of the catalogued craters of 5 km and more, fewer as rims degrade; image gradients
find the rims of 104 of 109 named craters larger than 100 km; and routed channels meet a published valley map no more
often than the same map rotated in longitude.

Every test in the three papers had its prediction and verdict rule written before it ran, and each prediction is
reported held or not held. The maps, trained models and every script are openly available (Edwards, 2026), and a
script there regenerates every product and figure.

The manuscripts have not been published and are not under consideration elsewhere. Because they cite each other,
copies of the two companions accompany each submission for the reviewers.

Sincerely,

Logan M Edwards
Florida Institute of Technology, Melbourne, FL 32901, USA
ORCID 0009-0005-3334-2386
