# Can symmetry breaking flatten a Chern pair?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 19 December 2026 / Problem and results for review

How close to two prescribed energy levels can a square-lattice Bloch Hamiltonian get with two orbitals, hopping to the eight neighboring cells and upper Chern number one?

We exhibit a model of uniform error
$$
 \varepsilon_*=\frac{5-\sqrt{24}}{2(5+\sqrt{24})}
 =\frac{49-20\sqrt6}{2}=0.005102572168219\ldots .
$$

**Theorem 1.** With inversion implemented by a constant unitary about some momentum center, this is the minimum. The optimizer is unique up to translations of momentum and constant changes of orbital basis.

**Theorem 2.** In the full coefficient space, the same orbit is a local minimum with at least quadratic growth transverse to the orbit. No symmetry assumption on perturbations is needed.

**Open problem.** Is there a two-orbital model in the specified range with strictly smaller error? Equivalently, does there exist a certain nine-mode vector of degree one lying entirely in the open shell between radii $\sqrt{24}$ and $5$?

The issue is a possible distant competitor. In particular this is a finite optimization question, distinct from the large-rank exponent of [PC-90317](https://github.com/OpenRSI-Foundation/physics-commons/issues/2935). We give a one-sided certificate checker for a strict improvement.
