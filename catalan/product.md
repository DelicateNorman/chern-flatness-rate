# From the continuous potential to finite products

Take $T=4G/\pi$, $\lambda=\pi^2/(4T^2)$, so that
$$
           H(1)=T/2,\qquad\lambda T=\gamma .
$$
Fix $\delta,\epsilon>0$. We choose finitely many $t_j\ge\sqrt2$, positive weights $a_j$, a large $L$ and integers $n_j=\lceil L a_j\rceil$ such that
$$
 \begin{aligned}
 P(w)&=\sum_j(n_j/L) K(w,t_j),\\
 P(1)&\le \lambda T/2+\epsilon,\\
 P(\cosh u)+\delta u^2&\ge\lambda|u|-\epsilon
                         \quad(u\in\mathbb R).
 \end{aligned} \tag{14}
$$

Only $|u|\le\lambda/\delta$ needs approximation since the kernel is nonnegative. On the corresponding compact range $1\le w\le\cosh(\lambda/\delta)$, approximate $\lambda H$ from below using a finite integration interval and a cap on $K$. The capped kernel is continuous including on the diagonal. Increasing both truncation levels to infinity gives monotone convergence to a continuous function, hence uniform convergence by Dini's theorem. Take the cap larger than $\sup_{t\ge\sqrt2}K(1,t)$.

Partition the finite $t$ interval into short pieces. Use one point $t_j$ per piece and the mass of $\lambda\rho(t)\,dt$ there as $a_j$. Uniform continuity gives an arbitrarily small uniform quadrature error for the capped kernel. Removing the cap at the chosen points can only increase the sum, and does not change it at $w=1$. Rounding the weights up has the same one-sided benefit and costs at most $\sum_j K(1,t_j)/L$ at the center. Choose truncation, quadrature and then $L$ to keep the total error below $\epsilon$. Applying (12) gives (14).

The number of points and $L$ can depend on the desired accuracy. They will be fixed before sending $m$ to infinity in (10).
