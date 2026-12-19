# Can symmetry breaking flatten a Chern pair?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each: supervision and computing resources.

[14-page manuscript](proof.pdf) · [Question](result.md) · [Exact model](witness.md) · [Checks and scope](checks.md) · [Output](check_output.txt) · [Research log](log.md) · [Selected timed tool excerpts](trace.jsonl)

**Open question.** Can a degree-one, three-component trigonometric polynomial supported on the nine square-lattice modes have squared length strictly between 24 and 25 everywhere? The explicit model reaches both endpoints. It is globally optimal with constant-unitary inversion symmetry and locally optimal without imposing symmetry. An unrestricted, distant improvement is not excluded.

1. [Spectrum and degree](shell.md) · [Parity](parity.md) · [Edge estimates](budget.md) · [Mixed term](mixed.md).
2. [Displacing contacts](local.md) · [Kernel](matrix.md) · [Quadratic form](quadratic.md) · [Growth](growth.md) · [Cuts](cuts.md).
3. [Spectral check](checker.md) · [Degree check](degree.md) · [Sources](sources.md).

## Try a strict improvement

From this directory, use Python 3.12 (standard library only):

~~~sh
python3 -B verify.py boundary.json
~~~

This example **must exit 1**. It is the equality case. For another input, replace [boundary.json](boundary.json) with your own file. [verify.py](verify.py) exits 0 only on certification. It is a proposed one-sided tool, not an official checker. A rejection can mean the proof parameters were insufficient.

- Use exactly the five fields of the sample. All numbers must be integers.
- Each of three coefficient rows multiplies $(1,v,Y,u,uv,uY,X,Xv,XY)$, with $u,v$ the two cosines and $X,Y$ the two sines. Multiply the third component by $\sqrt6$ and divide all components by the positive common denominator.
- **mesh** is the number of subdivisions per quadrant per axis, **depth** the maximum number of subdivisions along a branch of the spectral proof. Increase the respective parameter for coarse grids or unresolved boxes.
- **ray** is a nonzero triple in the coordinates *before* applying the $\sqrt6$ weight. Change it if it lies in an edge plane. The ray counts the upper-band Chern number with orientation $dx\wedge dy$.

## Reproduce the evidence

Use assertions, Python 3.12.3 and SymPy 1.14.0. Only the first two tests need SymPy. The last command uses Pandoc, pdfLaTeX and [layout.tex](layout.tex).

~~~sh
python3 -B identity.py
python3 -B contacts.py
python3 -B shift.py
python3 -B controls.py
python3 -B render.py
~~~

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for research, derivation, checking, software and writing; Python, NumPy, SciPy, SymPy, arXiv, Crossref, DataCite, GitHub CLI, Black, Pandoc, pdfLaTeX and Poppler. Text and data CC BY 4.0; code Apache-2.0.
