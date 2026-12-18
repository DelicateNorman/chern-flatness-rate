# A cosine product for flat Chern spectra

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[12-page proof](proof.pdf) · [Audit](checks.md) · [Output](check_output.txt) · [Research record](log.md) · [Timed technical excerpts](trace.jsonl)

Supplement to [Physics Commons #2935](https://github.com/OpenRSI-Foundation/physics-commons/issues/2935) for review. We exhibit range-one Bloch matrices of upper rank $k$ and Chern number one whose actual worst two-cluster error is $\exp(-(8G/\pi+o(1))k)$ with $G$ Catalan's constant. This improves the lower estimate for the general rate to about $2.332487$. The [general upper estimate](../catalan/dual.md) is still $\pi^3/(2G)$. Neither sharp general limit is determined.

- [Result](result.md), [cosine product](product.md), [logarithmic cost](cost.md).
- [Difference law](recurrence.md), [off-grid argument](iteration.md), [high-frequency contour](vertical.md).
- [Time and frequency pairs](tail.md), [matrix](transfer.md), [matching corner](corner.md), [folding](fold.md).
- [Scalar obstruction](obstruction.md) and [strip proof](slit.md): the rate for the uniform shifted tail alone cannot exceed $\pi$. Compare the different [pair and strip method](../reflected/method.md).

From this directory run with assertions enabled (Python 3.12.3, python-flint 0.9.0, NumPy 2.5.5). The third command requires Pandoc and pdfLaTeX with the packages in [the shared layout](../layout.tex).

~~~sh
python3 -B fourier.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B bands.py
python3 -B render.py
~~~

Sources: [Fourier check](fourier.py), [spectra and topology](bands.py), [PDF build](render.py). The proof is analytic. Floating-point results may vary in the last digits.

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for derivation, research, writing and checks, with Python, python-flint, NumPy, Ruff, GitHub CLI, arXiv, OpenAlex, DataCite, Pandoc, pdfLaTeX and pdftotext. Text and data CC BY 4.0; code Apache-2.0.
