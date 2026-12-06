"""One-time cut of Papers I and III's abstracts to the 250 words both chosen journals allow (Icarus: "does not exceed
250 words"; AGU: "less than 250 words"; read 2026-12-05). Paper II's is already under. No number is new: every one is
in the abstract it replaces. Refuses to run twice."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMIT = 245   # a margin under 250 for the journals' own count
NOTE = "%% cut to under 250 words for the journals' limit, 2026-12-05 (tools/cut_abstracts.py)\n"

P1 = r"""The THEMIS day and night thermal-infrared mosaics of Mars are 8-bit display products, stretched region by region.
Co-registered with Viking MDIM~2.1 colour and the HRSC/MOLA elevation model on one grid spanning \pmsixty\ latitude,
86.6\% of Mars, they were tested for how much calibrated thermal inertia they carry. Across the planet they carry
almost none: dusty and rocky provinces differ by $-0.19$ and $+0.02$~DN in day and night infrared, against 47.67~DN in
Viking red and a fivefold contrast in TES thermal inertia. Against TES inertia the THEMIS pair keeps a weak local
signal ($|r|\approx0.1$) that vanishes planet-wide, while Viking colour tracks inertia across the planet ($r=-0.36$).
Against 100~m THEMIS inertia the night mosaic ranks the ground within 10~km tiles ($\rho\approx0.5$--0.6) but less
closely across a whole type area. On three calibrated material labels the thermal pair adds under two points across
held-out blocks, resolved in accuracy and balanced accuracy together in 2 of 15 runs and in none once map coordinates
are given; on landform labels it adds 1.4 to 2.0 points of accuracy and none by balanced accuracy. No band separates
the geologic map's lava contacts or margins traced on Context Camera images at Athabasca Valles much better than
chance, so the hypothesis that day infrared shows lava-flow margins that visible colour misses is not supported. The
mosaics hold thermal inertia as local contrast within about 10~km; naming a surface's material across regions needs
calibrated products.
"""

P3 = r"""Closed depressions and channels were taken from the HRSC/MOLA blended elevation model of Mars, co-registered
with Viking MDIM~2.1 colour and THEMIS day and night infrared on one grid spanning \pmsixty\ latitude, and scored
against independent catalogues. Fill depth yields 465,354 closed depressions $\ge1$~km. Against the Robbins and Hynek
crater database their precision rises from 15.3\% at $\ge1$~km to 63.2\% at $\ge5$~km; recall levels off near one
half (52.4\% at $\ge5$~km), falling from 83.1\% of the freshest rims to 38.4\% of the most degraded, and breached
craters are not closed and go unseen. Below about 5~km the depressions' density follows the elevation model's
makeup rather than the craters'. Image gradients find rims that fill depth misses: the five spectral bands'
gradient finds 104 of 109 named craters larger than 100~km (chance 4.7\%), largely through the topography the visible
and day-infrared mosaics carry, and 62.3 to 79.4\% of catalogued rims from 20 to 100~km. Of 969,822 routed channel
segments 89.8\% lie on slopes under $2^{\circ}$; the network of order 3 and higher meets a published valley map no
more often than the same map rotated in longitude, and its highest order follows the catchment threshold. On the
geologic map's own rilles and channels, fluvial and volcanic channels do not separate on gradient and thermal
response. The routed network is the elevation model's drainage, not a valley map; the closed depressions are crater
candidates with measured precision and recall.
"""


def words(a):
    a = "\n".join(re.sub(r"(?<!\\)%.*", "", ln) for ln in a.splitlines())
    a = re.sub(r"\\pmsixty\\?", "±60°", a)
    a = re.sub(r"\$[^$]*\$", "X", a)
    return len(re.sub(r"\\[a-zA-Z]+", "", a).replace("~", " ").split())


def cut(path, new):
    t = path.read_text(encoding="utf-8")
    if NOTE in t:
        sys.exit(f"{path.name}: already cut; not rerunning")
    head, rest = t.split("\\begin{abstract}\n", 1)
    body, tail = rest.split("\\end{abstract}", 1)
    comments = [ln for ln in body.splitlines() if ln.startswith("%%")]
    n = words(new)
    print(f"{path.name}: {words(body)} -> {n} words")
    if n > LIMIT:
        sys.exit(f"{path.name}: still {n} words")
    path.write_text(head + "\\begin{abstract}\n" + "\n".join(comments) + "\n" + NOTE + new + "\\end{abstract}" + tail,
                    encoding="utf-8", newline="\n")


if __name__ == "__main__":
    for p, new in ((ROOT / "papers/p1-thermal/p1-thermal.tex", P1), (ROOT / "papers/p3-detectors/p3-detectors.tex", P3)):
        if words(new) > LIMIT:
            sys.exit(f"{p.name}: draft is {words(new)} words")
    cut(ROOT / "papers/p1-thermal/p1-thermal.tex", P1)
    cut(ROOT / "papers/p3-detectors/p3-detectors.tex", P3)
