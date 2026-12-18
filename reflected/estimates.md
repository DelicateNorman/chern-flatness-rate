# Kernel bounds for the certificates

We use (13) also at $T=0$ by limits. Here are uniform derivative bounds with their constants.

* $k_T(z)$ and $J_T(z)$ are convex in $z>0$ by differentiation. Also $|j_T''(z)|\le 2T^4/15$. Indeed $j_1=\pi J$ has nonnegative Fourier transform by (5), namely $\pi |\xi|(\coth(\pi|\xi|/2)-1)$. Its second derivative in absolute value is therefore bounded by $-j_1''(0)=2/15$ by Fourier inversion and the Taylor expansion. Scale $j_T=T^2 j_1(Tz)$.
* The absolute second derivatives in $T$ of $k_T(z)$ and $j_T(z)$ are at most $2/3$. Indeed $k_T(z)=z^{-2}f(Tz)$ for $f(u)=(u/\sinh u)^2$. The Euler product for $\sinh$ represents $f$ as the limit of products of $(1+u^2/(\pi n)^2)^{-2}$. Every such finite product is a characteristic function, by convolution of symmetric exponential laws. Hence its second derivative magnitude is bounded by the variance, minus its second derivative at zero. The products converge with derivatives locally on the real line by normal convergence off the poles, giving the bound $-f''(0)=2/3$. Use continuity for $j_T(0)$.
* For $z>0$, $0\le\partial_T^2 J_T(z)\le 2z/3$. Indeed $(u\coth u)''=2(u\coth u-1)/\sinh^2u$ and $u\coth u\le1+u^2/3$ by the series for $\sinh,\cosh$.

For either trial below, $\phi\ge0$ and $\int_0^1\phi(y)\,dy/\pi<1/4$. Consequently $|\partial_T^2 B_T(x)|\le(2\pi+8)/(3\pi)<2$ for $0\le x<1$: the four kernel terms use $4(2/3)/4$, and the two tail distances sum to four.
