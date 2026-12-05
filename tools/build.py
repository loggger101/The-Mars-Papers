"""Build the papers locally with the same steps and checks as CI (.github/workflows/papers.yml).

    python tools/build.py                 # both papers
    python tools/build.py p1-thermal      # one
    python tools/build.py --strict        # also fail on undefined references, whatever the workflow says

pdflatex, bibtex, pdflatex twice; prints each paper's page count, any undefined citation or reference, and overfull
boxes over 10 pt. Exit 1 on a LaTeX error or undefined citation, and on an undefined reference for a paper whose
matrix entry in papers.yml has strict_refs: true (or with --strict). Needs AASTeX 7 (tlmgr install aastex).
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


def build(paper, strict):
    d = ROOT / "papers" / paper
    tex = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{paper}.tex"]
    log = d / f"{paper}.log"
    if run(tex, d) != 0:
        print(f"{paper}: LaTeX error on the first pass\n" + "".join(log.read_text(errors="replace").splitlines(True)[-30:]))
        return False
    if run(["bibtex", paper], d) not in (0, 1):
        print(f"{paper}: bibtex failed (see {paper}.blg)")
        return False
    run(tex, d)
    if run(tex, d) != 0:
        print(f"{paper}: LaTeX error on the last pass")
        return False
    text = log.read_text(errors="replace")
    out = re.search(r"Output written on .*?\((\d+) pages", text)
    cites = sorted(set(re.findall(r"Citation `([^']+)' .*undefined", text)))
    refs = sorted(set(re.findall(r"Reference `([^']+)' .*undefined", text)))
    boxes = [float(x) for x in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide", text)]
    print(f"{paper}: {out.group(1) if out else '?'} pages; undefined citations {cites or 'none'}; "
          f"undefined references {refs or 'none'}; overfull boxes over 10 pt: {sum(b > 10 for b in boxes)}")
    return not cites and not (strict and refs)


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
