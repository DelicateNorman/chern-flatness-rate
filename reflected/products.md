# Realization by holomorphic products

For $u\ge0$ the potential on the right of (12) is
$$
 \frac1\pi\int_0^\infty
 \log\left|\frac{\cosh t+\cosh u}{\cosh t-\cosh u}\right|\mu(t)\,dt.
$$
This follows by factoring the sum and difference of the hyperbolic cosines. Write $K_t(u)$ for the logarithm. For fixed $e$ and arbitrarily small $\delta>0$, choose $L$ large and
$$
 P(u)=\delta\cosh u+\sum_j(n_j/L) K_{t_j}(u),\qquad t_j>0,\quad
 n_j\in\mathbb N,
$$
so that $P(0)\le C(b+\eta_e)+2\delta$ and $P(u)\ge C F(u)-\delta$ everywhere.

Indeed the first term handles $|u|$ so large that $\delta\cosh u\ge C$. On the remaining compact set, truncate the integral for $C(F+\eta_e)$ to a compact subinterval of $0<t<\infty$ and cap the logarithm. The continuous capped potentials increase to a continuous limit and converge uniformly by Dini's theorem. Choose the cap also above every value at zero on the fixed integration interval. Approximate by a finite positive sum using uniform continuity, remove the cap and round each coefficient **up** to a multiple of $1/L$. Neither of the last two operations lowers the sum. The center rounding error is at most $\sum_j K_{t_j}(0)/L$, which can be made arbitrarily small.

Now take
$$
 f(z)=e^{L(P(0)-\delta\cosh z)}
  \prod_j\left(\frac{\cosh t_j-\cosh z}{\cosh t_j+\cosh z}\right)^{n_j}.
$$
These fractions are bounded by one on the strip since $\operatorname{Re}\cosh z>0$. We have (2) with $B=P(0)$ and $A=C-2\delta-2B$ whenever positive. As $1-2b=aM$ is bounded below for fixed $T$ by (9), positivity holds for sufficiently small $e,\delta$. Letting both decrease to zero gives $\mathcal R(T)\ge C(1-2\liminf b)$. Together with (10) this proves (4).
