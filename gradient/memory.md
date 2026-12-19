# 10. Extra memory for displacements

For [PC-90316](https://github.com/OpenRSI-Foundation/physics-commons/issues/2902) consider one oscillator with $[a,a^\dagger]=1$. Write $m_r(n)$ for the infimum of the mean photon number of a density $\rho$ of rank at most $r$ satisfying
$$
 \operatorname{Tr}\big(\rho\exp(za^\dagger-\bar z a)\big)=0
     \quad(0\ne z\in\sqrt{\pi/n}(\mathbb Z+i\mathbb Z)).
$$
This is the signal cost for perfect discrimination with retained reference dimension at most $r$. The new bound for every $n,k\ge1$ is
$$
          m_{n+k}(n)-(\pi n/6-1/2)\ \ge\
                         \exp(-4\sqrt2\,\pi k-34).
$$

Indeed let $s$ be the nonnegative square root of a feasible probe's excess. The [row argument](https://github.com/DelicateNorman/dense-square-photon-cost/blob/102116fb571184f5285704d3873da68bb35bbb68/obstruction/proof.pdf), pp. 3–7, and [real-slice rounding estimates](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/proof.pdf), pp. 11–14, give a model admissible in (1) with error at most $440s$ whenever $s\sqrt k<10^{-10}$. If $s<\exp(-2\sqrt2\,\pi k-17)$, this smallness holds by monotonicity from $k=1$, whereas $440e^{-17}<1/(4e)$ contradicts (1).

For an excess of order $O(n^{-1/2})$ this requires
$$
               k\ \ge\ \frac{\log n}{8\sqrt2\,\pi}-O(1).
$$
Thus the necessary coefficient increases from $0.01477\ldots$ to $0.02813\ldots$. [Our logarithmic construction #3356](https://github.com/OpenRSI-Foundation/physics-commons/issues/3356) gives sufficiency in order, not with this coefficient. Nothing from that construction is needed in (1) or (2).
