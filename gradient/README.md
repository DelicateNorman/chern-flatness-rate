# A finite-rank obstruction to flattening Chern bands

[PC-90317](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90317) · [12-page proof](proof.pdf) · [Output](check_output.txt) · [Research record](log.md) · [Selected timed tool excerpts](trace.jsonl)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers, equal contributions (50% each): supervision and computing resources.

For the square of nine allowed modes, upper rank $k$ and Chern number one, we prove
$$
\varepsilon_k\ge (4e)^{-1}\exp(-2\sqrt2\,\pi k)
$$
even with no bound on the finite number of orbitals. The proof compares the area of the gradient image of a convex function with two integrated quantum metrics. It works for a general frequency polygon and any nonzero Chern number. See pp. 2–8 for the proof, p. 9 for support changes, p. 10 for a consequence for the oscillator problem and p. 11 for a refinement using minors.

This decreases the upper rate from [the previous obstruction](../catalan/proof.pdf) to about 8.886. The [cosine construction](../cosine/proof.pdf) gives a lower rate of about 2.332. Neither endpoint is known to be optimal. We make no assumption on crossings within either cluster or on normality at complex arguments.

## Reproduce

From this directory in a checkout of the repository, run with assertions enabled:

~~~sh
python3 -B identities.py
python3 -B local.py
python3 -B global_check.py
python3 -B render.py
~~~

Tested with Python 3.12.3, SymPy 1.14.0, mpmath 1.3.0 and NumPy 2.5.5. The last command alone requires Pandoc, pdfLaTeX, newtxtext and the [shared preamble](../layout.tex). It sets the order of the twelve Markdown sources. The PDF is supplied; no build is needed to read it.

- [Symbolic evidence](identities.py): implicit differentiation of a two-by-two characteristic polynomial with general complex perturbation. Checks the remainder identity on p. 11 and integrates directly over a triangle times four. Half-sized coefficients are negative controls. The four numbers printed are the rate, the logarithmic memory coefficient, the bound on the small parameter at $k=1$, and the ratio $440\cdot4e^{-16}$ used on p. 10.
- [Local tests](local.py): 84 decimal digits, central differences at step $10^{-19}$ on quadratic matrix curves. Independent eigensolvers for the two projectors check their derivatives and the scalar Laplacian. Tests include zero, repeated and near-leading subordinate singular values and rescaling by $10^{12}$. Residuals divide the absolute error by one plus the norm of the predicted quantity. Omitting the gap weight fails in 22 of 40 cases.
- [Global tests](global_check.py): write $X=2\pi d x_1$, $Y=2\pi x_2$ and $a=(-\sin X,\sin Y,m-\cos X-\cos Y)\cdot\sigma$ with the Pauli matrices. The original matrix is $(I+a/2)/2$ at $m=1$ and $(I+a/3)/2$ at $m=3$. On real momenta the vector length ranges from 1 to 3 and 1 to 5 respectively (its square is separately affine in the two cosines). The errors are $1/4$ and $1/3$, so the normalized matrices use denominators $\sqrt5$ and $\sqrt{13}$. For $m=1$ the south pole has a unique preimage before the degree-$d$ pullback and local sign +1 there. For $m=3$ the vector stays in the northern hemisphere.
- For each mesh, mass and degree, the first line of output uses real arguments; the second shifts by $i(0.004,-0.006)$ for mass 1 and half that for mass 3. We use the enclosing support rectangle. Link phases computed from SVD give the two Chern numbers. The scalar Hessian uses a separate quadratic formula and two meshes of differences with Richardson extrapolation. The output compares the minimum sampled gap and the square root of the Hessian determinant with their respective lower bounds.

These finite checks do not certify a continuum minimum or prove the theorem. No official checking program is supplied for this question.

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for research, derivation, tests and writing; software above plus arXiv, OpenAlex, GitHub CLI, Black and Poppler. Text and data CC BY 4.0; code Apache-2.0.
