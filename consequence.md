# How much additional memory is necessary?

Compare the Chern integrals by first replacing the leading factor $P$ by $Q$, then replacing one derivative at a time. Using the preceding bounds gives
$$
  2\pi |c(P)-c(Q)|
    \le \left(92\cdot2\cdot40\cdot7
             +2\cdot2\cdot14000\cdot7\right)s\sqrt k <1 .
$$
Here the first term uses $\|[\partial_1 P,\partial_2 P]\|_2\le2\cdot40\cdot7\sqrt k$; in the other terms use $\|Q\|_\infty=1$ and pair the Frobenius factors in $L^2$. Since $c(P)$ is an integer and $c(Q)=1$, we have $c(P)=1$.

Thus $T$ itself is admissible for the range-one question at error at most $2\|D\|_\infty\le440s$. But
$$
 440s<440e^{-14}e^{-16\sqrt2\,k}
         <(12\cdot4^{\pi/\sqrt2})^{-1}e^{-16\sqrt2\,k},
$$
contradicting (1). This proves (12) for every allowed probe, hence also for the infimum.

If the excess above $\pi n/6-1/2$ is $O(n^{-1/2})$, it follows that
$$
                      k\ \ge\ \frac{\log n}{64\sqrt2}-O(1).
$$
This also applies to matching the unrestricted first correction in the [original asymptotic result](https://github.com/DelicateNorman/dense-square-photon-cost/blob/2f379530a6502d41e27bb763d829514375c81f1f/proof.pdf). In the other direction the [earlier construction](https://github.com/DelicateNorman/dense-square-photon-cost/blob/b946942c791992d78b7e972a81e23946237a274f/compress/proof.pdf) gives sufficiency of $O(\log^2 n)$ additional dimensions for that precision. We have no conversion from a general approximately flat Chern Hamiltonian back to a probe that closes this gap.
