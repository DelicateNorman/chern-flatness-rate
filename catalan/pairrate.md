# Transfer and two finite proofs of (16)

Use (10) with $\eta=1/1000$. In the real estimate the product of the two powered factors is at most $\exp(-(4.93-2B)m^2)$. The Gaussian supplies a summable $e^{-\eta q^2/2}$, so we do not need extra exponential decay in $|q|-m$. For $|p|\ge m$ use the same shift as before with $h=157/200<\pi/4$. Both
$$
              4.93-2B,\qquad 2\pi h-2B-2\eta h^2
$$
exceed $9/4$. The same summation, folding and padding prove (15).

**Tangent proof.** For $u\ge0$,
$$
   K(\cosh u,\cosh a)=J_0(|a-u|)+J_0(a+u),\quad
   J_0(s)=\log\coth(s/2) .
$$
This follows by factoring $\cosh a\pm\cosh u$. We have $J_0'=-1/\sinh s$, $J_0''>0$. Thus $P$ is convex between its poles and increases on $[0,1)$ by evenness. If both variables are at least one it suffices to bound $2P(u)$ for $u\ge1$. Otherwise we can lower the smaller variable to $(2-u)_+$ where $u$ is the larger. On each interval cut out of $[1,5]$ by the poles, both $2P(u)$ and $P(u)+P((2-u)_+)$ are convex; $2$ is itself a pole.

**pair.py** bounds each function $F$ from below on each such interval $[l,r]$ by $F(x)-(r-l)|F'(x)|$ at one interior point. Floating point merely suggests $x$; membership and every bound are checked by ball arithmetic. All 92 lower bounds exceed $4.93$. For $u\ge5$, $\rho\cosh u>5$, and the other summands are nonnegative. The code also checks $B$ and the two rate comparisons. The next page gives a second proof without derivatives.
