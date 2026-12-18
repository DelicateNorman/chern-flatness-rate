# A limitation of the scalar tail

**Proposition.** For any unit $f\in L^2(\mathbb R)$ with $f,\widehat f\in L^1$ and integer $m\ge1$,
$$
                  E_m(f)\ge \frac{e^{-\pi m^2}}{400m^3}.
$$
Thus the best asymptotic rate for this particular scalar tail lies between $8G/\pi$ and $\pi$. A bound on the whole tail is sufficient for truncation, but we have no converse for arbitrary matrices or even for cancellations within a truncation.

**Proof.** Write $E=E_m(f)$. Assume $E<1/(400m^3)$ since otherwise there is nothing to prove. Use the continuous representatives vanishing at infinity. For any $|q|\ge m$, include that $q$ in a translate of the integer lattice, then average in the frequency shift. Also average both shifts for the second inequality:
$$
 \int |B_f(p,q)|\,dp\le E,\qquad
 \int_{|q|\ge m}\int |B_f(p,q)|\,dp\,dq\le E.
$$
Fourier inversion in $p$ bounds $|f(x)f(x+q)|$ by the first integral for each $x$. Integrating this pointwise estimate also gives
$$
 |f(x)|\int_{|y-x|\ge m}|f(y)|\,dy\le E.
$$
By Fourier covariance both statements apply to $\widehat f$ as well.

At a point $x_0$ of maximum modulus $M$, split the mass of $|f|^2$ inside and outside distance $m$. This gives $1\le2m M^2+E$, hence $M\ge1/(2\sqrt m)$. The set $|f|>\sqrt E$ contains $x_0$ and has diameter at most $m$ by the product estimate. Enclose it in a closed interval $I$ of length $m$. Then
$$
 \int_{\mathbb R\setminus I}|f|\le2m\sqrt E+E/M\le4m\sqrt E.
$$
