# Quadratic growth of the determinant norm

Let $E=\bigwedge^k A$. It is a holomorphic rank-one idempotent on (4). Define
$$
              g(v)=\int_{\mathbb T^2}\log\|E(x+iv)\|_F^2\,d^2x
$$
with Frobenius norm. This is smooth since $E$ never vanishes. Its real-slice value is zero. The range lines of $E$ and $E^{\mathsf T}$ on the real slice have Chern numbers $1,-1$, by (6) and $E^{\mathsf T}=\overline E$ there. These numbers persist on every translated torus within (4) by deformation.

Locally $E=a b^{\mathsf T}$ with holomorphic nonzero columns $a,b$: take a nonvanishing entry and factor using its column and its row divided by that entry. Then $\log\|E\|_F^2=\log\|a\|^2+\log\|b\|^2$. Put $P_a=aa^*/\|a\|^2$ and $u_j=(I-P_a)\partial_{x_j}a/\|a\|$. Differentiation using the Cauchy–Riemann equations gives
$$
 (\Delta_x+\Delta_v)\log\|a\|^2=4\sum_j\|u_j\|^2,\qquad
 \operatorname{tr}P_a[(P_a)_1,(P_a)_2]=u_1^*u_2-u_2^*u_1 .
$$
The first equality follows from $4\partial_{z_j}\partial_{\bar z_j}$ in each variable. The absolute value of the second expression is at most the sum of the two squared norms. The same calculation applies to $b$, whose line is the range of the transpose.

Add the two inequalities before integrating. The global logarithm is periodic in $x$, so its $x$-Laplacian integrates to zero. The two **absolute** curvature integrals are each at least $2\pi$. It follows that
$$
                            \Delta_v g\ge16\pi.                \tag{7}
$$
No global holomorphic frame or pointwise curvature sign is assumed.
