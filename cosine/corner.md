# A sharp lower bound from the corner

For large $m$, $v$ is nowhere zero. The Hermitian polynomial $H$ is within $2E_m(w)$ of $M/\|v\|^2$. The straight segment stays gapped at $1/2$, so the upper line has Chern number one: the frame $v/\|v\|$ has winding one across the $x$ seam. Explicitly, its connection $u^*du$ changes by $2\pi i\,dy$ there, giving the stated sign by Stokes. Equivalently one may first smooth $w$ by compactly supported mollification, preserving the seam law and nonvanishing by uniform convergence for fixed $m$.

Let $d_m$ be the actual worst error of the eigenvalues of $H$ from their respective targets. Then $|\operatorname{tr}H-1|\le m^2d_m$. The corner $(m,m)$ remains in the square. Thus
$$
 m^2d_m\ge |B_w(m,m)|
 =\frac1{\|g\|_2^2}\left|\int_0^1 g(u)g(1-u)e^{-2\pi iNu}\,du\right|
 =\frac{|b|}{2\|g\|_2^2}.                                     \tag{6}
$$
For the first equality take $u=x/m+1/2$ and drop a constant phase. For the second, expand the product using (1):
$$
 b\cos(2\pi Nu)-b\big(P_N(u)+P_N(1-u)\big)+b^2.
$$
The cosine contributes $b/2$ and the constant integrates to zero. The two linear terms combine, by $u\mapsto u-1$ in the second and evenness, to $-b$ times
$$
                \int_{-1}^1 P_N(u)e^{-2\pi iNu}\,du=0.
$$
This is exact: harmonic $2N$ lies beyond degree $N$. Hence $d_m$ and also $E_m(w)$ are $\exp(-Am^2+O(\log(2m)))$ by (2), (5) and the norm estimates.
