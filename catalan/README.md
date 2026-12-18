# Sharper rates for Chern spectral flattening

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[18-page supplement](proof.pdf) · [Base paper](../proof.pdf) · [Verification notes](checks.md) · [Output](check_output.txt) · [Research record](log.md) · [Timed tool excerpts](trace.jsonl)

For [#2935](https://github.com/OpenRSI-Foundation/physics-commons/issues/2935), with Catalan's constant $G$, we propose
$$
 \frac94\le\liminf_k\frac{\log(1/\varepsilon_k)}{k}
     \le\limsup_k\frac{\log(1/\varepsilon_k)}{k}
     \le\frac{\pi^3}{2G}.
$$
The exact spectral rates are open. The upper rate follows from a sharp convex inequality. The optimum $\pi^3/(16G)$ in a class of linear strip bounds is **not** an upper bound on the band rate. The explicit $9/4$ construction exceeds it by estimating a pair of shifted window values jointly.

1. [Statement](theorem.md), [strip kernel](kernel.md), [Hessian](hessian.md), [square](square.md), [partial transform](dual.md), [sharpness](extreme.md).
2. [Linear certificates](certificate.md), [transfer](transfer.md), [slit](slit.md), [upper bound](optimum.md), [potential](potential.md), [boundary values](boundary.md), [finite products](product.md), [strip optimum](attain.md).
3. [Pair construction](pair.md), [tangents](pairrate.md), [cells](cells.md), [photon application and references](note.md).

From this directory run with assertions enabled. Tested with Python 3.12.3, python-flint 0.9.0, NumPy 2.5.5 and mpmath 1.3.0. Only the optional search uses SciPy 1.18.1. Rebuilding uses the [parent header](../layout.tex), Pandoc and pdfLaTeX.

~~~sh
python3 -B pair.py
python3 -B cells.py
python3 -B reject.py
python3 -B finite.py
python3 -B integrals.py
python3 -B discover.py
python3 -B render.py
~~~

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for theory, literature checks, implementation, verification and writing, plus the above software, Ruff, arXiv, OpenAlex, DataCite, GitHub CLI and pdftotext. Text and data: CC BY 4.0. Code: Apache-2.0.
