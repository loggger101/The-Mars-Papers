"""Pack each Icarus manuscript into a flat upload for Elsevier's Editorial Manager, and prove the pack builds alone.

    python tools/pack_icarus.py                  # every paper (after tools/build.py)
    python tools/pack_icarus.py p2-landforms     # one

Editorial Manager takes no subfolders: every file of a LaTeX submission sits at one level (Elsevier's LaTeX
instructions, read 2026-12-05). The generated manuscripts (papers/*/icarus/*.tex, tools/make_icarus.py) read their
figures from ../../../source/figures/ and, for Paper II and its supplement, each other's labels through xr, so they
cannot be uploaded as they are. For each document this writes upload/icarus/<doc>/ (ignored by git; CI keeps it as
a run artifact):

  <doc>-latex-source.zip   the item "LaTeX source files": <doc>.tex, its .bbl, references.bib and every figure it
                           includes, all at one level
  <doc>.pdf                built from exactly those files, for the item "Manuscript"
  <doc>-highlights.txt     the highlights, notes removed (papers only; a separate item)

In the packed .tex the figure paths lose their folder, the bibliography is references.bib beside it, and a reference
to the companion document (xr) becomes the number the companion's .aux gives, as the companion is not compiled with
it. Nothing else changes. The pack is then built in a scratch folder holding only its own files (pdflatex three
times, no bibtex, as the .bbl is shipped) and must give the same pages, labels and citations as the repository's
build of the same manuscript, with no undefined citation or reference and no missing file; bibtex run on the packed
files must also give back the shipped .bbl. Exit 1 otherwise.

Needs the repository's build first (tools/build.py), for each manuscript's .bbl and .aux.
"""
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPERS = ["p1-thermal", "p2-landforms", "p3-detectors"]
OUT = ROOT / "upload" / "icarus"
BIB = ROOT / "bib" / "references.bib"


def once(text, old, new, what):
    n = text.count(old)
    if n != 1:
        sys.exit(f"{what}: expected one match, found {n}: {old[:80]!r}")
    return text.replace(old, new)


def labels(aux):
    """{label: printed number} from an .aux file's \\newlabel lines."""
    out = {}
    for m in re.finditer(r"^\\newlabel\{([^}]+)\}\{\{([^{}]*)\}", aux.read_text(encoding="utf-8", errors="replace"), re.M):
        out[m.group(1)] = m.group(2)
    return out


def flatten(src, what):
    """The packed .tex and the figure files it needs, as (text, [(file name in pack, path on disk)])."""
    t = src.read_text(encoding="utf-8")
    m = re.search(r"^\\graphicspath\{((?:\{[^{}]*\})+)\}[^\n]*\n", t, re.M)
    if not m:
        sys.exit(f"{what}: no \\graphicspath")
    dirs = [src.parent / d for d in re.findall(r"\{([^{}]*)\}", m.group(1))]
    t = t[:m.start()] + "% figures sit beside this file: Editorial Manager takes no subfolders\n" + t[m.end():]

    figures = []
    def figure(mm):
        rel = mm.group(2)
        hits = [d / rel for d in dirs if (d / rel).is_file()]
        if not hits:
            sys.exit(f"{what}: figure {rel} not found on the graphicspath")
        name = Path(rel).name
        if any(n == name and p != hits[0] for n, p in figures):
            sys.exit(f"{what}: two figures named {name}")
        figures.append((name, hits[0]))
        return f"{mm.group(1)}{{{name}}}"
    t = re.sub(r"(\\includegraphics(?:\[[^\]]*\])?)\{([^{}]+)\}", figure, t)

    ext = re.search(r"^\\externaldocument\{([^{}]+)\}[^\n]*\n", t, re.M)
    if ext:
        companion = labels(src.parent / f"{ext.group(1)}.aux")
        own = set(re.findall(r"\\label\{([^{}]+)\}", t))
        t = t[:ext.start()] + t[ext.end():]
        t = once(t, "\\usepackage{xr-hyper}\n", "", what)
        def number(mm):
            key = mm.group(1)
            if key in own or key not in companion:
                return mm.group(0)
            return companion[key]
        t = re.sub(r"\\ref\{([^{}]+)\}", number, t)
    if "\\bibliography{" in t:
        t = once(t, "\\bibliography{../../../bib/references}", "\\bibliography{references}", what)
    head = (f"%% PACKED by tools/pack_icarus.py from papers/<paper>/icarus/{src.name} for Editorial Manager (no subfolders);\n"
            f"%% do not edit: edit the AASTeX paper, then rerun tools/make_icarus.py, tools/build.py and this script.\n")
    return head + t, figures


def latex(doc, d):
    return subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{doc}.tex"], cwd=d,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode


def facts(d, doc):
    """Pages, each label's number and page, and the citations as printed, from a build's .log and .aux. A label's
    stored title is left out: in the pack a caption's \\ref to the companion is already its number."""
    log = (d / f"{doc}.log").read_text(encoding="utf-8", errors="replace")
    pages = re.search(r"Output written on .*?\((\d+) pages", log)
    aux = (d / f"{doc}.aux").read_text(encoding="utf-8", errors="replace")
    keep = sorted(re.findall(r"^\\newlabel\{[^}]+\}\{\{[^{}]*\}\{[^{}]*\}", aux, re.M)
                  + [ln for ln in aux.splitlines() if ln.startswith("\\bibcite")])
    return (pages.group(1) if pages else None), keep, log


def pack(paper, doc):
    what = f"{doc}"
    icarus = ROOT / "papers" / paper / "icarus"
    src = icarus / f"{doc}.tex"
    for need in (icarus / f"{doc}.aux", icarus / f"{doc}.log"):
        if not need.exists():
            sys.exit(f"{what}: {need.relative_to(ROOT)} missing; run tools/build.py {paper} first")
    tex, figures = flatten(src, what)
    files = {f"{doc}.tex": tex.encode("utf-8")}
    has_bib = "\\bibliography{" in tex
    if has_bib:
        files[f"{doc}.bbl"] = (icarus / f"{doc}.bbl").read_bytes()
        files["references.bib"] = BIB.read_bytes()
    for name, path in figures:
        files[name] = path.read_bytes()

    out = OUT / doc
    out.mkdir(parents=True, exist_ok=True)
    for old in out.iterdir():   # emptied, not removed: OneDrive can hold the folder itself open
        old.unlink()
    with zipfile.ZipFile(out / f"{doc}-latex-source.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for name in sorted(files):
            z.writestr(name, files[name])
    hl = icarus / "highlights.txt"
    if doc == paper and hl.exists():
        lines = [ln for ln in hl.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
        (out / f"{doc}-highlights.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # build the pack alone, from the zip, and hold it to the repository's build
    problems = []
    with tempfile.TemporaryDirectory() as tmp:
        b = Path(tmp)
        with zipfile.ZipFile(out / f"{doc}-latex-source.zip") as z:
            z.extractall(b)
        for i in range(3):
            if latex(doc, b) != 0:
                tail = "".join((b / f"{doc}.log").read_text(errors="replace").splitlines(True)[-25:])
                sys.exit(f"{what}: the pack does not compile alone (pass {i + 1})\n{tail}")
        pages, keep, log = facts(b, doc)
        ref_pages, ref_keep, _ = facts(icarus, doc)
        if pages != ref_pages:
            problems.append(f"{pages} pages against {ref_pages} in the repository's build")
        if keep != ref_keep:
            diff = sorted(set(keep) ^ set(ref_keep))
            problems.append(f"labels or citations differ from the repository's build: {diff[:4]}")
        for pat, name in ((r"Citation `([^']+)' .*undefined", "undefined citations"),
                          (r"Reference `([^']+)' .*undefined", "undefined references"),
                          (r"File `([^']+)' not found", "missing files")):
            bad = sorted(set(re.findall(pat, log)))
            if bad:
                problems.append(f"{name}: {bad}")
        shutil.copy(b / f"{doc}.pdf", out / f"{doc}.pdf")
        if has_bib:
            (b / f"{doc}.bbl").unlink()
            subprocess.run(["bibtex", doc], cwd=b, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if not (b / f"{doc}.bbl").exists() or (b / f"{doc}.bbl").read_bytes() != files[f"{doc}.bbl"]:
                problems.append("bibtex on the packed files does not give back the shipped .bbl")
    size = (out / f"{doc}-latex-source.zip").stat().st_size / 1e6
    status = "; ".join(problems) or "builds alone, same as the repository's build"
    print(f"{doc}: {len(files)} files, {len(figures)} figures, {size:.1f} MB zipped, {pages} pages; {status}")
    return not problems


def main():
    papers = sys.argv[1:] or PAPERS
    ok = True
    for paper in papers:
        icarus = ROOT / "papers" / paper / "icarus"
        for doc in [paper] + sorted(p.stem for p in icarus.glob("*-supplement.tex")):
            ok = pack(paper, doc) and ok
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
