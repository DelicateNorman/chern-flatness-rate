# Sharper rates for Chern spectral flattening

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / Supplement to [#2935](https://github.com/OpenRSI-Foundation/physics-commons/issues/2935)

Take a periodic Hermitian Bloch matrix on $\mathbb R^2/\mathbb Z^2$ with frequencies in $\{-1,0,1\}^2$ and arbitrary finite size $N>k$. Require its top $k$ eigenvalues within $\varepsilon$ of one and the others within $\varepsilon$ of zero everywhere, with $\varepsilon<1/2$ and upper Chern number one. Denote the infimum error by $\varepsilon_k$ as in the [original note](https://github.com/DelicateNorman/chern-flatness-rate/blob/76a154c89ce28515cf820d9bfb68acff0683ef8c/proof.pdf).

**Theorem.** Put
$$
  G=\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2},\qquad
  \gamma=\frac{\pi^3}{16G}.
$$
Then
$$
 \frac94\le\liminf_k\frac{\log(1/\varepsilon_k)}{k}
 \le\limsup_k\frac{\log(1/\varepsilon_k)}{k}
 \le 8\gamma .                                               \tag{1}
$$
This improves both $7\pi/12$ and $16\sqrt2$ in the original note. The new endpoints are approximately $2.25$ and $16.92546$. The exact band rates are still unknown.

The upper endpoint uses the determinant of a Hessian, not just its trace. A partial Legendre transform converts the comparison into a strip problem. This step is sharp for the stated convex-function inequality. For the lower endpoint we first optimize a class of strip certificates for rapidly decaying windows. Its best exponent is exactly $\gamma\approx2.11568$. We then **exceed** this rate by bounding two shifted window values together. Two independent finite checks support the last step. The following pages develop the strip arguments and product construction; the pair certificate is given separately below.
