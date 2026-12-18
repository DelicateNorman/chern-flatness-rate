# Invertibility and the sign of the solution

Write $E(x)=\int_{\mathbb R\setminus I}K(x-z)\,dz$ for $x\in I$. By (5) the squared energy $\langle u,Du\rangle$ is equivalent to the squared $H^{1/2}$ norm, and equals
$$
 \frac2\pi\int_I u^2+\frac12\iint_{I^2}(u(x)-u(y))^2 K(x-y)
                         +\int_I E u^2 .
$$
Equation (3) adds to $D$ the integral kernel
$$
                 L(x,y)=K(2T\operatorname{sgn}x-x-y).
$$
Its row and column integrals are bounded by $E$ in the corresponding variable: the reflected intervals in each integral are subsets of the exterior, disjoint for the two halves in the column computation. Thus its form is bounded by weighted Cauchy–Schwarz.

On each same-sign square the quadratic form of $L$ is nonnegative. Use $K(t)=(4/\pi)\sum_{j\ge1} j e^{-2j|t|}$; each term separates as a positive multiple of a square in the form. Passage to the limit is justified by the absolute form bound.

On the opposite-sign rectangles both row and column bounds improve to $E/2$. To see this put $J_+(d)=\int_d^\infty K=2/(\pi(e^{2d}-1))$. The row integral at $x>0$ is bounded by $J_+(2T-x)\le J_+(T-x)/2$; the column at $y>0$ by $J_+(T+y)\le E(y)/2$. Reflect for negative arguments. The full form is consequently coercive with constant at least half the original energy.

Lax–Milgram gives a unique solution, even by reflection. It is nonnegative: the form on a nonnegative input and a disjoint nonnegative test is nonpositive since $L(x,y)\le K(x-y)$. Test with the negative part and use coercivity. Positive and negative parts belong to the space by the difference quotient criterion. The nonzero source precludes a zero solution.
