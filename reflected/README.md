# How far can two shifted window bounds go?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[16-page proof](proof.pdf) · [Additional audit](audit.md) · [Output](check_output.txt) · [Research record](log.md) · [Timed tool excerpts](trace.jsonl)

**Proposed partial result for [#2935](https://github.com/OpenRSI-Foundation/physics-commons/issues/2935).** The optimum $\mathcal R$ of the holomorphic pair method satisfies
$$
     2.28<\mathcal R<2.30,\qquad
     \liminf_k \log(1/\varepsilon_k)/k\ge\mathcal R.
$$
Only the lower bound transfers to the general Chern-band rate. We do not bound that rate by 2.30. See the [initial note](../proof.pdf) and [strip supplement](../catalan/proof.pdf) for the transfer to finite-range spectra and the earlier bounds.

1. [Statement](statement.md), [scope](method.md), [exact formula](formula.md).
2. [Strip operator](operator.md), [semicircles](semicircle.md), [reflected equation](equation.md), [exterior mass](flux.md).
3. [Necessary bound](necessary.md), [candidate](candidate.md), [sign](sign.md), [products](products.md).
4. [Test identity](test.md), [kernel estimates](estimates.md), [rate ceiling](upper.md), [attainable bound](lower.md), [moments](moments.md).

Run in this directory with assertions enabled, Python 3.12.3, python-flint 0.9.0 and SymPy 1.14.0. The first two scripts certify the bounds; the third independently checks both inequalities. The last builds the paper using the [parent header](../layout.tex), Pandoc and pdfLaTeX.

~~~sh
python3 -B upper.py
python3 -B lower.py
python3 -B audit.py
python3 -B render.py
~~~

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for derivation, research, implementation, checking and writing; Python, NumPy, SciPy, SymPy, python-flint, Ruff, arXiv, DataCite, OpenAlex, GitHub CLI, Pandoc, pdfLaTeX and pdftotext. Text and data: CC BY 4.0. Code: Apache-2.0.
