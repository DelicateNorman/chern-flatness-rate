# How far can two shifted window bounds go?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / Further results for [#2935](https://github.com/OpenRSI-Foundation/physics-commons/issues/2935)

For finite-range Chern spectral flattening let $\varepsilon_k$ be the infimum of the simultaneous uniform spectral errors about 1 and 0 for a periodic Hermitian matrix on $\mathbb R^2/\mathbb Z^2$ with frequencies in $\{-1,0,1\}^2$. The upper cluster has rank $k$ and Chern number one; any finite number of lower orbitals is allowed. Errors must be below $1/2$; use $1/2$ as empty infimum.

**Theorem.** Our pair method has an optimal rate $\mathcal R$ with
$$
          2.28 < \mathcal R < 2.30,\qquad
          \liminf_{k\to\infty}\frac{\log(1/\varepsilon_k)}{k}
                      \ \ge\ \mathcal R .                     \tag{1}
$$
The proof below gives a formula for the optimum at each strip scale and two finite certificates. This improves the earlier band lower rate of $9/4$ and establishes a limitation **only of this method**. The general upper rate remains at most $\pi^3/(2G)$ from the [preceding supplement](https://github.com/DelicateNorman/chern-flatness-rate/blob/93acdb6aad850f8345a3b6499a8c55c3aa4833b0/catalan/proof.pdf), with $G$ Catalan's constant.

The method estimates an integral by real-axis decay of a product of two translates and a bound on a strip of complex arguments. These estimates do not fully exploit oscillatory cancellation. We turn their joint optimization into a linear equation for a positive function on an interval. Reflection matches the exterior mass to the interior argument of the pair. Two translates of the same function then give a family of nearly optimal costs, which we realize by holomorphic products.
