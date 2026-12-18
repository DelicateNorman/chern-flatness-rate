# How flat can a range-one Chern spectrum be?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / Proposed problem and bounds for review

On a square lattice use a fixed periodic orbital basis and momenta $x=(x_1,x_2)\in\mathbb R^2/\mathbb Z^2$ in turns. A range-one Bloch Hamiltonian is
$$
 H(x)=\sum_{a,b=-1}^1 H_{ab}e^{2\pi i(a x_1+b x_2)},\qquad
 H_{-a,-b}=H_{ab}^* .
$$
Thus the four diagonal neighbors are allowed. The number $N$ of orbitals per cell can be any finite integer greater than $k$. For $0\le\varepsilon<1/2$ require at every $x$ exactly $k$ eigenvalues in $[1-\varepsilon,1+\varepsilon]$ and the rest in $[-\varepsilon,\varepsilon]$, counting multiplicities. The upper spectral projection $P$ must have
$$
           c(P)=\frac1{2\pi i}\int_{\mathbb T^2}
            \operatorname{tr}P[\partial_1P,\partial_2P]\,d^2x=1 .
$$
Reversing an axis exchanges the two orientations. There are no conditions on crossings within either cluster.

Let $\varepsilon_k$ be the infimum of the admissible $\varepsilon$ over all such $N,H$, with $1/2$ for an empty set. This measures simultaneous flattening about **two** energy levels. If we only flattened the upper cluster, $H$ would not necessarily approximate a projection.

**Question.** Determine the exact values of
$$
 \liminf_{k\to\infty}\frac{\log(1/\varepsilon_k)}{k},
 \qquad \limsup_{k\to\infty}\frac{\log(1/\varepsilon_k)}{k}.
$$
In particular do they agree? Logarithms are natural. Both quantities turn out to be positive and finite. We do not know their sharp values.
