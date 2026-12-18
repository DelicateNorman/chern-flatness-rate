# Application to a dense displacement alphabet

In [Physics Commons #2902](https://github.com/OpenRSI-Foundation/physics-commons/issues/2902), $m_r(n)$ is the infimum of $\operatorname{Tr}(N\rho)$ for one oscillator, $[a,a^\dagger]=1$, $N=a^\dagger a$, over finite-energy densities of rank at most $r$ satisfying
$$
   \operatorname{Tr}\big(\rho\exp(za^\dagger-\bar z a)\big)=0
       \quad\big(0\ne z\in\sqrt{\pi/n}(\mathbb Z+i\mathbb Z)\big).
$$
Here $r$ is the dimension available for a noiseless reference. We show, for every $n,k\ge1$,
$$
             m_{n+k}(n)-(\pi n/6-1/2)
                    \ \ge\ e^{-32\sqrt2\,k-28}.               \tag{12}
$$
The proof uses the row identities and Fourier estimates of our [earlier note, pp. 3–7](https://github.com/DelicateNorman/dense-square-photon-cost/blob/102116fb571184f5285704d3873da68bb35bbb68/obstruction/proof.pdf), not its compactness argument. We detail the constants because uniformity in the overhead $k$ is the point.

Write $\Delta=s^2$ for a probe's photon excess over $\pi n/6-1/2$, $s\ge0$; this $s$ is not a lattice spacing. The earlier note gives a periodic $H^1$ rank-$k$ projection $Q$ of size $n+k$, with Chern integral one. In each of the two directions separately $Q=I-W^*W$, $WW^*=I_n$ using the respective row gauge. Each loss $D_i$ is $\pi$ times the integrated sum of squared row Fourier coefficients times $j^2+2xj$, for an offset $|x|\le1/2$ per row, $D_1+D_2=\Delta$. In this application use $\|\cdot\|_2$ for integrated $L^2$ Frobenius norm and $\|\cdot\|_\infty$ for supremum operator norm.
