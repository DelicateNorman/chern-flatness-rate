# A cosine product for flat Chern spectra

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / Supplement to [#2935](https://github.com/OpenRSI-Foundation/physics-commons/issues/2935)

Take Hermitian Bloch matrices on the two-torus in turns with harmonics in $\{-1,0,1\}^2$. Allow arbitrary finite size greater than $k$. At each momentum require $k$ eigenvalues within $\varepsilon$ of one and all others within $\varepsilon$ of zero, $\varepsilon<1/2$. Require the upper bundle to have Chern number one in the convention $\int\operatorname{tr}P[d_1P,d_2P]/(2\pi i)$ for its spectral projection $P$. Write $\varepsilon_k$ for the infimum error, or $1/2$ for an empty class.

**Theorem.** There are explicit examples for all sufficiently large $k$ with actual uniform error $\delta_k$ satisfying
$$
  \lim_{k\to\infty}\frac{\log(1/\delta_k)}k=A,\qquad
  A=\frac{8G}{\pi}=2.33248\ldots,\qquad
  G=\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2}.
$$
In particular, combining this with the [earlier obstruction](https://github.com/DelicateNorman/chern-flatness-rate/blob/93acdb6aad850f8345a3b6499a8c55c3aa4833b0/catalan/proof.pdf),
$$
 A\le\liminf_k\frac{\log(1/\varepsilon_k)}k
 \le\limsup_k\frac{\log(1/\varepsilon_k)}k\le\frac{\pi^3}{2G}.
$$
We do not know if either outer inequality is sharp.

The construction pairs samples separately in time and frequency. It exceeds the $2.30$ ceiling for the [more restrictive strip estimate](https://github.com/DelicateNorman/chern-flatness-rate/blob/55343690ec704c3591c64a3607ac6ee269df9542/reflected/method.md). A single retained trace coefficient fixes the rate of these examples. The last two pages give a separate upper bound of $\pi$ on the rate obtainable by making a scalar ambiguity tail small. This is **not** a universal obstruction for bands.
