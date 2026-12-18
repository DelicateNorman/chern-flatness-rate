# A product on half a period

Let $N$ be a positive integer (later $m^2$, not the orbital count). Put $h=1/(2N)$, $a=h/2$, $C(z)=\cos(\pi z/2)$ and $t_j=(j+1/2)h$. Define
$$
 P_N(z)=\prod_{j=-N}^{N-1}\frac{C(z+t_j)}{C(t_j)},\qquad b=P_N(1).
$$
This is an even trigonometric polynomial of period two with harmonics $e^{i\pi lz}$, $|l|\le N$. None of the $t_j$ is zero, so $b\ne0$. Two identities drive the construction:
$$
 \begin{aligned}
 C(z-1/2)P_N(z+a)&=C(z+1/2)P_N(z-a),\\
 P_N(z)P_N(1-z)&=b\cos(2\pi Nz).
 \end{aligned}                                                   \tag{1}
$$
In the first, both products use shifts $jh$ for $-N\le j\le N$ after inserting the missing factor. In the second, evenness changes $1-z$ to $z-1$. The two sets of zeros together are all $4N$ half-steps $(j+1/2)h$ modulo two. Multiplying by $e^{2\pi iNz}$ leaves a polynomial of degree at most $4N$ in $e^{i\pi z}$. Its roots determine it up to scaling, fixed at $z=0$.

For related finite Fourier products see [Kuznetsov](https://arxiv.org/abs/1501.07646v1) and [Kuznetsov and Kwaśnicki](https://arxiv.org/abs/1706.08740v1), especially Lemma 2.5 and Theorem 2.6 of the latter. We make no novelty claim for the product idea. The issue here is uniform decay of a **continuous** transform including frequencies between grid points and beyond the first period of the coefficients in the difference law.

Write $X\lesssim_* Y$ for $X\le C_0(1+N)^{C_1}Y$ with absolute constants, uniformly in other displayed variables. Polynomial factors can change between bounds.
