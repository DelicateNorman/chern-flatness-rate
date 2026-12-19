# 5. The global slope bound

Use the polynomial $M$ on **all** imaginary translates. Define
$$
 L(z)=\max\{\log\|M(z)\|^2,-2k\log2\},\qquad
 g(v)=\int_{\mathbb T^2} L(x+iv)\,d^2x .
$$
The floor makes $L$ continuous even at zero matrices; by (3) it is inactive on the open tube, where $L=\log s^2$ is smooth.

We have
$$
               g \text{ convex},\qquad
               \nabla g(v)\in4\pi k S\quad (h(v)<R).          \tag{5}
$$
In fact $L$ is subharmonic on every complex line: where the log is above the floor, use a scalar matrix element between fixed unit vectors attaining the norm at the point. Its log squared modulus satisfies the submean inequality and is bounded above by $L$ everywhere. Otherwise use the constant floor.

For a real direction $e$, integrate the submean inequality along $z=x+iv+\zeta e$ over $x$. Translation invariance removes the real part of $\zeta$. Thus $g(v+(\operatorname{Im}\zeta)e)$ is subharmonic, which gives convexity along the line (its distributional second derivative in the remaining variable is nonnegative).

The entries of $M$ are minors of $T$, with frequencies in $kS$. Bounding individual Fourier terms gives
$$
                   g(v)\le C_H+4\pi k h(v).
$$
No uniform bound on $C_H$ is needed. At a smooth point $v$, use the supporting plane inequality along $v+te$, divide by $t>0$ and take $t\to\infty$. The slope is at most $4\pi k h(e)$. Intersecting these half-planes proves (5).

The former height bound on the rounded idempotent applied only inside the tube. The extension used here can pass through singular value crossings elsewhere without any differentiation there.
