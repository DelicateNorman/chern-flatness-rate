# Beyond the transition

For $\xi\ge1$ integrate $(P_N(z)-b)e^{-2\pi iN\xi z}$ on a rectangle from $[-1,1]$ into the lower half-plane. The bottom vanishes as its depth tends to infinity: the polynomial grows at most as $C_N e^{\pi N|\operatorname{Im}z|}$ for fixed $N$. On either vertical side at depth $y\ge0$, (1) gives
$$
 R(y):=\frac{P_N(\pm1-iy)}{b}
      =\frac{\cosh(2\pi Ny)}{P_N(iy)},\qquad
 P_N(iy)\ge\cosh^{2N}(\pi y/2).
$$
In fact $P_N(iy)$ is positive by pairing opposite shifts, and
$$
 |C(t-iy)|^2=C(t)^2+\sinh^2(\pi y/2)\ge C(t)^2\cosh^2(\pi y/2).
$$
Applying this also at the endpoint shifts shows $|R|\ge1$, so $R\ge1$.

The contour therefore gives
$$
 |F(\xi)|\le2|b|\int_0^\infty(R(y)-1)e^{-2\pi N\xi y}\,dy.
$$
The integrand is bounded by $\operatorname{sech}^{2N}(\pi y/2)$, with integral bounded uniformly in $N\ge1$. For $\xi\ge2$, we can instead use $R-1\le\cosh(2\pi Ny)-1$ and $\cosh t-1\le t^2e^t$ for $t\ge0$. After integration this costs $O(1/(N(\xi-1)^3))$.

Combining with (2) and (4), put $V(t)=U(\min(|t|,1))$. We have shown
$$
 |g(t)|+|F(t)|\lesssim_* \frac{e^{-NV(t)}}{1+t^2}
                              \qquad(t\in\mathbb R).            \tag{5}
$$
It matters that $V$ stays at $A$ after the first maximum, even though the original product is periodic.
