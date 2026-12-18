"""Typeset the manuscript with Pandoc and pdfLaTeX."""

from pathlib import Path
from subprocess import run

parts = "problem bounds tube geometry growth rate window vector tails fold photon bridge round consequence sources".split()
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        "proof.pdf",
        "-H",
        "layout.tex",
        "-V",
        "geometry:margin=22mm",
        "-V",
        "papersize:a4",
        "-V",
        "fontsize=12pt",
        "-V",
        "colorlinks=true",
        "-V",
        "fontfamily:newtxtext",
    ],
    input="\n\n\\clearpage\n\n".join(Path(p + ".md").read_text() for p in parts),
    text=True,
    check=True,
)
