# Moment and endpoint formulas

For both certificates the moments use primitives $I_j$ of $y^j\sqrt{1-y^2}$. Put $s=\sqrt{1-y^2}$. We may take
$$
   I_0=(ys+\arcsin y)/2,\quad I_1=-s^3/3,\qquad
   I_j=\frac{(j-1) I_{j-2}-y^{j-1}s^3}{j+2}\quad(j\ge2)
$$
by differentiation. The programs check the cell masses and means with ball arithmetic. For the inverse squares in the second certificate use, for $z>1$,
$$
 R_0(z)=\int_0^1\frac{\sqrt{1-y^2}}{z-y}\,dy
       =1+\frac{\pi z}2-\sqrt{z^2-1}\left(\frac\pi2+\arcsin(1/z)\right).
$$
This follows by setting $y=\sin\theta$, dividing $1-y^2$ by $z-y$ and using the tangent half-angle substitution. For $p(y)=\sum_j p_j y^j$ let
$$
   S(z)=\sum_{j\ge1}p_j\sum_{i=0}^{j-1}
                          z^i\int_0^1 y^{j-1-i}\sqrt{1-y^2}\,dy .
$$
Subtract $p(z)$ in the Cauchy integral and differentiate:
$$
           \int_0^1\frac{\phi(y)}{(z-y)^2}\,dy
                      = S'(z)-(pR_0)'(z).
$$
Use $z=2\pm x$. At $z=1$ the last derivative is $p'(1)(1+\pi/2)$ by $p(1)=0$ and the square-root expansion. Dominated convergence applies since the worst integrand is $O((1-y)^{-1/2})$ there.

Both certificates use explicit finite covers and check strict inequalities including the analytic remainder costs. Together they prove (1). They do not say that a finite list of zeros optimizes (2) or that the pair method includes all possible ways to bound the ambiguity integral.
