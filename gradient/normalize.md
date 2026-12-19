# 2. The support polygon and the tube

More generally take any centrally symmetric convex polygon $S=-S$ with nonempty interior. Require all frequencies to lie in $S$, including its boundary. Write $h(v)=\max_{m\in S}m\cdot v$, $S^\circ=\{v:h(v)\le1\}$ and $|S|$ for area. Allow any $c=c(P)\ne0$. We will prove, with $r=\min(k,N-k)$,
$$
 \log\frac{1+4\varepsilon^2}{4\varepsilon}
       \le 1+\frac{2\pi r}{|c|}\sqrt{\frac{|S|}{|S^\circ|}} .
                                                               \tag{2}
$$
If necessary replace $H$ by $I-H$, so we may take $r=k$. The change reverses $c$ because a commutator has zero trace. Work first with positive error; an exact model would allow every positive tolerance.

Normalize and continue the Fourier series to $z=x+iv$:
$$
 T=\frac12\left(I+\frac{2H-I}{\sqrt{1+4\varepsilon^2}}\right),
       \qquad D=T^2-T .
$$
At real arguments the upper projection is unchanged. Since $(2\lambda-1)^2$ lies between $(1-2\varepsilon)^2$ and $(1+2\varepsilon)^2$ for every eigenvalue, we have
$$
        \|D(x)\|\le\delta=\frac{\varepsilon}{1+4\varepsilon^2}.
$$
Norms of matrices are operator norms. The support of $D$ lies in $2S$, so
$$
        \|D(x+iv)\|\le\delta e^{4\pi h(v)}.
$$
Indeed test against two unit vectors and continue on $x+\zeta v$. Multiplication by $\exp(4\pi i h(v)\zeta)$ leaves a bounded holomorphic function in the upper half-plane. Its real-axis bound applies throughout, by the maximum principle (divide first by $1-i\eta\zeta$, exhaust by half disks, then send $\eta\downarrow0$). Evaluate at $\zeta=i$.
