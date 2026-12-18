# Independent verification of (14) and the two bounds

[Paper](proof.pdf) · [Programs and commands](README.md) · [Output](check_output.txt)

## Reflected profile

[upper.py](upper.py) and [lower.py](lower.py) implement the estimates on pp. 13–16. Here is the different route used in [audit.py](audit.py). Extend the test profile by
$$
 S(x)=\begin{cases}
 \phi(|x|),& |x|\le1,\\
 -\phi(2-|x|),&1<|x|<2,\\
 -1,&|x|\ge2 .
 \end{cases}
$$
Inserting this instead of the zero extension into (5), in scaled coordinates, gives exactly $B_T$ on $[0,1)$: the middle portions give the two reflected integrals in (13), while the constant exterior gives the two $J_T$ terms. In particular those terms have coefficient one regardless of the value of the test at $x=1$. It follows independently that the average of $B_T$ against $W$ at scale $T$ is given by testing (8) against $T S(\cdot/T)$. The two reflected contributions cancel and the remaining exterior adds $2T H_2$. Subtract the constant tail first for Sobolev duality. This rechecks the sign of the reflected kernel and the numerator of (14).

By the second formula in (5),
$$
   B_T(x)=B_0(x)-\frac{2T}{\pi}
          +\frac1\pi\int_{-2}^2(1+S(z))j_T(x-z)\,dz.
$$
Indeed the integral of $j_T$ is $2T$. Our two tests have $\phi\ge0$, $\int_0^1\phi\le\pi/4$, so the total absolute mass in this convolution is at most $(4+\pi)/\pi$. This also holds for the unshaped semicircle used in a rejection test.

## Uniform error budget

The independent program integrates the cubic Taylor polynomial of $j_T$ on 16 equal intervals in $[-2,2]$ using exact profile moments with ball arithmetic. The series variable points in the negative direction because the argument is $x-z$. The fourth derivative is bounded by $16T^6/63$ by Fourier positivity as on p. 13, now using the coefficient $2/189$ of $z^4$ in $j_1(z)$. The Taylor remainder therefore costs at most
$$
       \frac{4+\pi}{\pi}\,\frac{16T^6}{63\cdot24\cdot8^4}.
$$
At the 129 endpoints in $x$ these enclosures bound the smooth correction. Interpolation between them adds at most $(4+\pi)2T^4/(15\pi\cdot8\cdot128^2)$ by the smooth second derivative bound. For the all-scale test, the grid in $T$ is now 55 slices in steps of $1/25$ ending at $54/25>43/20$. Its interpolation budget is $2/(8\cdot25^2)$ by p. 13. This last bound is independent of any mixed derivatives. The fixed-scale test has no interpolation in $T$.

For $B_0$ the program reconstructs $|\partial|\phi$ directly from the principal-value integral by polynomial division, rather than multiplying the Chebyshev coefficients by eigenvalues. In particular the normalized full semicircle even moments of order $2j$ are $\operatorname{Catalan}(j)/2^{2j+1}$. They follow by the beta integral; the odd moments vanish. The rest of $B_0$ is convex in $x$ by the positivity of $\phi$ and the two reciprocal kernels. For the all-scale test use a tangent at the midpoint for a lower estimate; for the fixed-scale test take the chord for an upper estimate. Convert the polynomial plus all linear estimates directly to Bernstein coefficients on each of the 128 intervals. The bounds hold when every coefficient passes after the three error allowances.

For these tangents and chords let $A_j,B_j,C_j$ denote half-interval semicircle integrals with numerator $y^j$ and denominators $(z-y)^l$ for $l=1,2,3$ respectively. Start with $R_0,-R_0',R_0''/2$ from p. 16. For the next triple multiply by $z$ and subtract respectively the ordinary moment, $A_j$ and $B_j$. The third integral gives the derivative of the second via $-2C_j$. At the one endpoint $z=1$ needed for the chord, divide out the factor $1-y$ in $p$ first. This requires only the first integrals. All endpoint limits here are from the interior; the degree-eight all-scale trial uses a lower tangent, not the divergent inverse-square integral at the endpoint.

As negative controls the code uses the same convolution errors at $x=0$. Replacing the degree-eight test by the pure semicircle at $T=7/8$ fails the required lower residual. Keeping the degree-twenty test but changing $T$ to $1/4$ fails the required upper residual. These are failures of the proposed tests, not impossibility statements for other trial functions.

## Analytical checks and limits

The source in (3) is never a delta. The endpoint barrier may depend on the smooth source, but the mass and $L^2$ bounds used when shrinking it do not. The sign of the upper bound in (10) follows by taking the limsup of $b$ with the holomorphic candidate fixed. Conversely (12) can be discretized anew for each source and accuracy. Only then is the orbital limit taken. No uniform convergence in the strip scale is needed in (4); uniformity in the final upper bound comes from (14) and the finite cover.

The operator in (3) need not be symmetric. The test identity uses its transpose. All three programs use the same two trial polynomials; the independent computation changes the representation, integration and subdivision rather than simply increasing working precision. They check continuum inequalities in (14), not the infinite-dimensional comparison or the sharp rate for all Chern spectra.
