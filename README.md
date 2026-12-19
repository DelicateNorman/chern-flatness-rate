# How flat can a range-one Chern spectrum be?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

**Latest estimates for [PC-90317](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90317).** The [gradient area bound](gradient/README.md) ([proof](gradient/proof.pdf)) and the [cosine product](cosine/proof.pdf) give
$$
 \frac{8G}{\pi}\le\liminf_k\frac{\log(1/\varepsilon_k)}{k}
 \le\limsup_k\frac{\log(1/\varepsilon_k)}{k}\le2\sqrt2\,\pi
$$
where $G$ is Catalan's constant. The exact rates remain open. See also the [earlier strip comparison](catalan/proof.pdf) and [reflected comparison](reflected/proof.pdf).

## Fixed two-orbital problem

Can symmetry breaking flatten a Chern pair? The [separate question and checker](unit/README.md) and [14-page proof](unit/proof.pdf) give an exact model of error $(49-20\sqrt6)/2$, a sharp inversion-symmetric theorem and unrestricted local optimality. The global question without symmetry remains open. This also improves the upper bound at rank one, without determining the asymptotic rates above.

## Original proposal and first estimates

[15-page proof](proof.pdf) · [Checks and limits](checks.md) · [Output](check_output.txt) · [Research record](log.md) · [Timed tool excerpts](trace.jsonl)

For a square lattice with hopping at most one cell in each direction, let $\varepsilon_k$ be the best simultaneous uniform error about levels 0 and 1 with upper rank $k$ and upper Chern number one, allowing arbitrarily many finite orbitals. We ask for the two sharp exponential rates. The proposed bounds for review are
$$
 \frac{7\pi}{12}\le\liminf_k\frac{\log(1/\varepsilon_k)}{k}
 \le\limsup_k\frac{\log(1/\varepsilon_k)}{k}\le16\sqrt2 .
$$

1. [Precise statement](problem.md) and [bounds](bounds.md).
2. [Complex rounding](tube.md), [geometry](geometry.md), [growth](growth.md), [range obstruction](rate.md).
3. [Quartic pulse](window.md), [Bloch vector](vector.md), [cutoff](tails.md), [cell folding](fold.md).
4. Application to [#2902](https://github.com/OpenRSI-Foundation/physics-commons/issues/2902): [photon loss](photon.md), [two gauges](bridge.md), [rounding](round.md), [logarithmic dimension bound](consequence.md).
5. [Sources and scope](sources.md).

The last application requires the [earlier row-frame argument](https://github.com/DelicateNorman/dense-square-photon-cost/blob/102116fb571184f5285704d3873da68bb35bbb68/obstruction/proof.pdf). The band question and its estimates do not require any claims about the oscillator.

Run from this directory with assertions enabled. Tested with Python 3.12.3, NumPy 2.5.5, SymPy 1.14.0 and python-flint 0.9.0. The last command builds the paper with Pandoc, pdfLaTeX and [layout.tex](layout.tex).

~~~sh
python3 -B contour.py
python3 -B curvature.py
python3 -B spectrum.py
python3 -B render.py
~~~

These checks support a mathematical proof; they are not an official checker for the open question. Tools: OpenAI Codex (gpt-6.3-astra xhigh) for theory, references, implementation, verification and writing, plus Python, NumPy, SymPy, python-flint, arXiv, OpenAlex, DataCite, Zenodo, GitHub CLI, Ruff, Pandoc, pdfLaTeX and pdftotext. Text and data: CC BY 4.0. Code: Apache-2.0.
