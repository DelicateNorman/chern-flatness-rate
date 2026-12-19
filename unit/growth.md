# From jets to a neighborhood

Write $\rho$ for the distance to the reference vector orbit. Consider the violation
$$
 V(D)=\max\{0,\,24-\min|D|^2,\,\max|D|^2-25\}.
$$
We claim $V\ge c_1\rho^2$ near that orbit for some $c_1>0$. Otherwise there would be a sequence with $\rho\downarrow0$, $\rho>0$ and $V=o(\rho^2)$. By compactness of the group, align a nearest orbit point with the reference. In the weighted coordinates write the result $d_0+p$. Then $\|p\|=\rho$ and $p$ is perpendicular to the five orbit directions by first variation of squared distance.

Extract a limit $q$ of $p/\rho$, of norm one. Each displaced test has left side at least $-V$. Division by $\rho$ gives $Lq\ge0$. Positive weights annihilate $L$, so $Lq=0$. Summing the tests first cancels the linear terms exactly:
$$
 Q(p)\le V\sum_t W_t+O(\rho^3).
$$
Hence $Q(q)\le0$, contradicting positivity on nonzero normal directions in the kernel.

### Recovering the full Hamiltonian

Put $\delta=\mathcal E(H)-\varepsilon_*$. If $\delta<0$, then $V=0$, forcing $\rho=0$, which already costs $\varepsilon_*$. Thus $\delta\ge0$ nearby and $V\le C\delta$ by squaring the perturbed shell bounds. At every aligned reference contact the scalar displacement satisfies $|h-1/2|\le\delta+C'\rho$ by the reverse triangle inequality. Tensor interpolation controls its entire norm by the same bound up to a constant. Consequently the squared distance of $H$ to the full orbit in mean-square norm is $O(\delta)$. This proves Theorem 2.
