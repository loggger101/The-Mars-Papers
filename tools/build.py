"""Build the papers locally with the same steps and checks as CI (.github/workflows/papers.yml).

    python tools/build.py                 # every paper in the workflow's matrix
    python tools/build.py p1-thermal      # one
    python tools/build.py --strict        # also fail on undefined references, whatever the workflow says

A paper's folder may hold a supplement (*-supplement.tex) that reads the paper's labels and the paper its labels
through xr; the two are built together: pdflatex on each, bibtex on each, then pdflatex twice on each. Prints each
document's page count, any undefined citation or reference, and overfull boxes over 10 pt. Exit 1 on a LaTeX error or
undefined citation, and on an undefined reference for a paper whose matrix entry in papers.yml has strict_refs: true
(or with --strict). Needs AASTeX 7 (tlmgr install aastex). A paper's generated Icarus copy (icarus/, from
tools/make_icarus.py) is built after it the same way; it needs elsarticle and lineno (tlmgr install elsarticle lineno).
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = ROOT / ".github" / "workflows" / "papers.yml"


def strict_in_workflow():
    """{paper: strict_refs} from the workflow's matrix, so local and CI checks cannot drift apart."""
    text = WORKFLOW.read_text(encoding="utf-8")
    return {p: s == "true" for p, s in re.findall(r"- paper: (\S+)\s+strict_refs: (true|false)", text)}


def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode


def latex(doc, d):
    return run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{doc}.tex"], d)


def build(paper, strict):
    """The AASTeX paper, then its generated Icarus copy (icarus/, tools/make_icarus.py) with the same checks."""
    d = ROOT / "papers" / paper
    ok = build_dir(d, paper, strict, "")
    if (d / "icarus" / f"{paper}.tex").exists():
        ok = build_dir(d / "icarus", paper, strict, "icarus/") and ok
    return ok


def build_dir(d, paper, strict, prefix):
    docs = [paper] + sorted(p.stem for p in d.glob("*-supplement.tex"))
    for doc in docs:
        if latex(doc, d) != 0:
            log = (d / f"{doc}.log").read_text(errors="replace")
            print(f"{prefix}{doc}: LaTeX error on the first pass\n" + "".join(log.splitlines(True)[-30:]))
            return False
    for doc in docs:
        if "\\bibliography{" in (d / f"{doc}.tex").read_text(encoding="utf-8") and run(["bibtex", doc], d) not in (0, 1):
            print(f"{doc}: bibtex failed (see {doc}.blg)")
            return False
    for _ in range(2):
        for doc in docs:
            if latex(doc, d) != 0:
                print(f"{prefix}{doc}: LaTeX error on a later pass")
                return False
    ok = True
    for doc in docs:
        text = (d / f"{doc}.log").read_text(errors="replace")
        out = re.search(r"Output written on .*?\((\d+) pages", text)
        cites = sorted(set(re.findall(r"Citation `([^']+)' .*undefined", text)))
        refs = sorted(set(re.findall(r"Reference `([^']+)' .*undefined", text)))
        boxes = [float(x) for x in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide", text)]
        print(f"{prefix}{doc}: {out.group(1) if out else '?'} pages; undefined citations {cites or 'none'}; "
              f"undefined references {refs or 'none'}; overfull boxes over 10 pt: {sum(b > 10 for b in boxes)}")
        ok = ok and not cites and not (strict and refs)
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("papers", nargs="*")
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    matrix = strict_in_workflow()
    papers = a.papers or sorted(matrix)
    ok = all([build(p, a.strict or matrix.get(p, False)) for p in papers])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
