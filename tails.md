# Uniform truncation and the gap

For any shifts $|\alpha|,|\beta|<1$, put $P=p+\alpha$, $Q=q+\beta$. Sum first over $|P|\ge m$, using (9). Uniformly in both shifts,
$$
 \sum_{|P|\ge m}e^{-\pi m(|P|-m)}=O(1),\qquad
 \sum_q e^{-\pi Q^4/(12m^2)}=O(\sqrt m)
$$
by a geometric series and a decreasing integral comparison on the two half-lines. This part costs $O(m e^{-\gamma m^2})$. For $|P|<m$, $|Q|\ge m$, use the first bound of (9) and
$$
   \pi Q^2/2+\pi Q^4/(12m^2)\ge\gamma m^2+\pi m(|Q|-m).
$$
There are at most $2m+1$ choices of $p$, so the same bound holds for this part.

For the trace, use zero shifts: every nonconstant surviving coefficient has $|p|\ge m$ or $|q|\ge m$. Hence $\|v\|^2=1+O(m e^{-\gamma m^2})$ uniformly. For each matrix entry use the shifts of (10). Every discarded index has $|p|\ge m+1$ or $|q|\ge m+1$, so is covered by the estimates. Its **entrywise tail sum** is bounded by $m^{-2}O(m e^{-\gamma m^2})$.

Let $H_m$ be the truncated Hermitian polynomial. Multiplying the largest entry bound by the matrix size $m^2$ gives
$$
         \sup\|H_m-M\|_{\rm op}\le C m e^{-\gamma m^2}.        \tag{11}
$$
Thus $v$ never vanishes for large $m$ and $H_m$ is within $O(m e^{-\gamma m^2})$ of $M/\|v\|^2$. Eigenvalue perturbation gives the two clusters along the entire straight interpolation to that projection, with gap at least $1/2$ for large $m$. Their upper line has Chern number one by (6).
