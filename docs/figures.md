# Figures re-rendered for print (2026-12-06)

Icarus prints through Elsevier, whose artwork guide asks for at least 300 dpi for halftones and 500 dpi for
combination art (images with labels, lines or legends) at the printed size. Measured at the Icarus template's widths
(`elsarticle` 5p: 522 pt text, 252 pt column, times each `\includegraphics` width), 24 of the papers' 49 raster
figures printed below 300 dpi and none at full width reached 500.

## What was done

Twenty matplotlib charts were drawn again from the coursework repository's own scripts at coursework commit
`48cf014`, with nothing changed but the resolution they are saved at, and put in each paper's `figures/` folder,
which `\graphicspath` (and so `tools/make_icarus.py` and `tools/pack_icarus.py`) reads before `source/figures/`.
`source/` is unchanged.

- The scripts were run from a copy of the coursework's `build/` folder (logs included), never in the coursework
  repository itself, which stayed clean throughout.
- Every `Figure.savefig` was intercepted to set only `dpi`, chosen so each figure is at least 500 dpi at its printed
  width; figure size, layout, fonts and data are the script's own.
- Each chart was drawn by the matplotlib its original was (the PNG's `Software` tag): 3.11.1 (the system Python)
  or 3.10.8 (ArcGIS Pro's Python, for the three originals tagged 3.10.6).
- `extra_runs`, `svm_windows` and `r2_vs_polygons` had their slide footnotes cut off as `build_final_paper.py` cuts
  them, the pixel counts scaled to the new width.
- Each new image was scaled to its original's size and compared: all twenty differ by anti-aliasing only (mean
  absolute difference 1.9 to 6.0 of 255, best aligned 5.1 for `material_thermal_gain`, whose original sits 2 px
  off), and each of the six with the larger differences was viewed beside its original. The aspect ratios agree
  to 0.1%.
- One change of content, the only one: `geomap_v3`'s legend said "labels placed on this unit (Appendix A)", the
  report's appendix; in Paper II those rules are Supplement S1, so the copy of `make_fig_geomap_v3.py` drew
  "(Supplement S1)". The two renders differ only inside that line of text (4,687 pixels in one box).
- `global60_thermal` was not replaced: the paper's copy is an earlier deck render (`pres1_img`) whose legend the
  current script places differently. It prints at 319 dpi.

| Figure | Paper | Printed width | Before | After | Drawn by |
|---|---|---|---|---|---|
| `geomap_v3.png` | p2-landforms | 7.22 in | 274 dpi (1977x1949) | **505 dpi** (3648x3597) | `make_fig_geomap_v3.py`, matplotlib 3.10.8 |
| `maps_on_units.png` | p2-landforms | 7.22 in | 278 dpi (2009x827) | **506 dpi** (3654x1504) | `make_fig_material.py`, matplotlib 3.10.8 |
| `t2_density.png` | p3-detectors | 6.64 in | 282 dpi (1875x690) | **510 dpi** (3387x1246) | `make_fig_checks.py`, matplotlib 3.11.1 |
| `tes_block_scale.png` | p1-thermal | 6.50 in | 339 dpi (2200x880) | **511 dpi** (3322x1328) | `make_fig_tes_scale.py`, matplotlib 3.11.1 |
| `material_thermal_gain.png` | p1-thermal | 7.22 in | 346 dpi (2500x1280) | **511 dpi** (3687x1888) | `make_fig_material.py`, matplotlib 3.10.8 |
| `lava_relabel.png` | p1-thermal | 6.14 in | 306 dpi (1875x585) | **511 dpi** (3137x978) | `make_fig_checks.py`, matplotlib 3.11.1 |
| `block_split.png` | p2-landforms | 7.22 in | 277 dpi (2000x1520) | **511 dpi** (3690x2804) | `make_fig_block_split.py`, matplotlib 3.11.1 |
| `svm_baselines.png` | p2-landforms | 3.49 in | 424 dpi (1480x1400) | **511 dpi** (1783x1687) | `make_fig_baselines.py`, matplotlib 3.11.1 |
| `svm_windows.png` | p2-landforms | 6.50 in | 308 dpi (2000x830) | **511 dpi** (3320x1377) | `make_fig_final.py`, matplotlib 3.11.1, footnote cropped as `build_final_paper.py` does |
| `accuracy_200m.png` | p2-supplement | 7.22 in | 260 dpi (1875x750) | **511 dpi** (3687x1475) | `make_fig_checks.py`, matplotlib 3.11.1 |
| `t8_enrichment.png` | p2-supplement | 6.14 in | 358 dpi (2200x920) | **511 dpi** (3135x1311) | `make_fig_t8.py`, matplotlib 3.11.1 |
| `extra_runs.png` | p2-supplement | 6.50 in | 308 dpi (2000x1237) | **511 dpi** (3320x2053) | `make_fig_final.py`, matplotlib 3.11.1, footnote cropped as `build_final_paper.py` does |
| `svm_vs_unet.png` | p2-supplement | 7.22 in | 277 dpi (2000x780) | **511 dpi** (3690x1439) | `make_fig_final.py`, matplotlib 3.11.1 |
| `depressions_vs_robbins.png` | p3-detectors | 7.22 in | 277 dpi (2000x780) | **511 dpi** (3690x1439) | `make_fig_final.py`, matplotlib 3.11.1 |
| `crater_sfd.png` | p3-detectors | 6.79 in | 383 dpi (2600x920) | **511 dpi** (3471x1228) | `make_fig_crater_sfd.py`, matplotlib 3.11.1 |
| `t4_channels.png` | p3-detectors | 6.35 in | 346 dpi (2200x840) | **511 dpi** (3245x1239) | `make_fig_t4.py`, matplotlib 3.11.1 |
| `t5_traced.png` | p1-thermal | 5.42 in | 369 dpi (2000x1060) | **512 dpi** (2770x1468) | `make_fig_t5_traced.py`, matplotlib 3.11.1 |
| `r2_vs_polygons.png` | p2-landforms | 6.14 in | 326 dpi (2000x795) | **512 dpi** (3140x1248) | `make_fig_final.py`, matplotlib 3.11.1, footnote cropped as `build_final_paper.py` does |
| `t6_stability.png` | p2-supplement | 6.14 in | 326 dpi (2000x840) | **512 dpi** (3140x1318) | `make_fig_tests567.py`, matplotlib 3.11.1 |
| `t7_orders.png` | p3-detectors | 6.14 in | 326 dpi (2000x840) | **512 dpi** (3140x1318) | `make_fig_tests567.py`, matplotlib 3.11.1 |

## Left as they were (21), and why

These need what this machine does not hold: the project drive (`Z:` here, `F:` on the desktop) with the rasters,
and for the map layouts ArcGIS Pro's project and licence. They must be re-exported where the drive is, at the
resolution in the last column, and placed in the paper's `figures/` folder the same way.

| Figure | Paper | Printed width | Now | Needs | Export at least (px wide) |
|---|---|---|---|---|---|
| `crater_limit.png` | p3-detectors | 7.22 in | 205 dpi (1480x780) | `make_fig_crater_limit.py`: type-area DEM rasters | 3610 |
| `ius_segmentation_sweep.png` | p2-supplement | 6.50 in | 227 dpi (1478x977) | `make_fig_segmentation.py`: type-area rasters | 3250 |
| `20_labels_v3.png` | p2-landforms | 7.22 in | 245 dpi (1767x1120) | ArcGIS Pro layout export (`build_final_paper.py` lists it) | 3610 |
| `18_t3_tes_blocks.png` | p1-thermal | 7.22 in | 268 dpi (1938x1152) | ArcGIS Pro layout export (`build_final_paper.py` lists it) | 3610 |
| `11_global60_depressions.png` | p3-detectors | 7.22 in | 269 dpi (1944x1118) | ArcGIS Pro layout export (`build_final_paper.py` lists it) | 3610 |
| `21_thermal_change.png` | p1-thermal | 7.22 in | 272 dpi (1964x1120) | ArcGIS Pro layout export (`build_final_paper.py` lists it) | 3610 |
| `19_channels_vs_valleys.png` | p3-detectors | 7.22 in | 272 dpi (1964x1120) | ArcGIS Pro layout export (`build_final_paper.py` lists it) | 3610 |
| `08_global60_mosaic.png` | p1-thermal | 7.22 in | 279 dpi (2012x818) | ArcGIS Pro layout export (`build_final_paper.py` lists it) | 3610 |
| `10_global60_locator.png` | p2-landforms | 7.22 in | 284 dpi (2048x923) | ArcGIS Pro layout export (`build_final_paper.py` lists it) | 3610 |
| `04c_global60_landforms_v3.png` | p2-landforms | 7.22 in | 284 dpi (2048x1119) | ArcGIS Pro layout export (`build_final_paper.py` lists it) | 3610 |
| `04_global60_landforms.png` | p2-supplement | 7.22 in | 284 dpi (2048x1022) | ArcGIS Pro layout export (`build_final_paper.py` lists it) | 3610 |
| `04b_global60_landforms_v2.png` | p2-supplement | 7.22 in | 284 dpi (2048x1090) | ArcGIS Pro layout export (`build_final_paper.py` lists it) | 3610 |
| `14_validation.png` | p3-detectors | 7.22 in | 284 dpi (2048x833) | ArcGIS Pro layout export (`build_final_paper.py` lists it) | 3610 |
| `07_global60_basins.png` | p3-detectors | 7.22 in | 284 dpi (2048x1102) | ArcGIS Pro layout export (`build_final_paper.py` lists it) | 3610 |
| `12_global60_channels.png` | p3-detectors | 7.22 in | 284 dpi (2048x817) | ArcGIS Pro layout export (`build_final_paper.py` lists it) | 3610 |
| `15_athabasca_type_area.png` | p1-thermal | 5.78 in | 291 dpi (1678x1177) | ArcGIS Pro layout export (`build_final_paper.py` lists it) | 2890 |
| `ius_thermal_contrast.png` | p1-thermal | 4.91 in | 295 dpi (1449x1285) | `make_fig_thermal.py`: type-area rasters | 2455 |
| `map_agreement_v3.png` | p2-landforms | 6.64 in | 301 dpi (2000x1520) | `make_fig_map_agreement.py`: its cached `map_agreement_*_3200m.npy` arrays | 3320 |
| `typearea_zoom.png` | p2-supplement | 7.22 in | 307 dpi (2220x900) | `make_fig_typearea_zoom.py`: arcpy and rasters | 3610 |
| `global60_thermal.png` | p1-thermal | 7.22 in | 319 dpi (2300x885) | already above 300 dpi; see above | 3610 |
| `ius_channel_candidates.png` | p3-detectors | 3.49 in | 415 dpi (1449x1346) | `make_fig_channels.py`: arcpy and rasters | 1745 |
