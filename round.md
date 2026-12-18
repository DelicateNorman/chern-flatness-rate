# Preserving the rank and the integer

Suppose $s<e^{-16\sqrt2\,k-14}$. Then $s\sqrt k<10^{-10}$ for $k\ge1$. On real momenta $T$ is Hermitian and $\|D\|_\infty<1/8$. Round $T$ by the formula on p. 3:
$$
 B=(I+4D)^{-1/2},\qquad P=\tfrac12(I+(2T-I)B).
$$
This is its upper orthogonal projection at threshold $1/2$. The scalar distance to the nearer of zero and one is at most twice $|\lambda^2-\lambda|$. Hence
$$
             \|P-T\|_2\le88s,\qquad \|P-Q\|_2\le92s .
$$
The rank is constant and must equal $k$ since projections of unequal ranks have Frobenius distance at least one.

The binomial series and its differentiated majorant give, in either of our two norms,
$$
    \|B-I\|\le6\|D\|,\qquad
    \|\partial_i B\|\le6\|\partial_iD\| .
$$
Indeed $2(1-4/8)^{-3/2}<6$ bounds the scalar derivative majorant; in each matrix product use operator norms on all other factors. We have
$$
 \|\partial_iD\|_2\le4\pi\|D\|_2,\qquad
 \|\partial_iD\|_\infty\le5\|\partial_iD\|_2 .
$$
Also $\|2T-I\|_\infty\le2$ by squaring. Differentiating $P-T=(2T-I)(B-I)/2$ now gives
$$
 \|\partial_i(P-T)\|_2\le6(12\pi+4\pi)44s,\quad
 \|\partial_i(P-T)\|_\infty\le6(12\pi+4\pi)220s.
$$
Consequently $\|\partial_i(P-Q)\|_2\le14000s$ and $\|\partial_i P\|_\infty\le40$. Both $P$ and $Q$ have individual derivative norms in $L^2$ at most $7\sqrt k$, using $\|\partial_iT\|_2\le2\pi\sqrt k$ and (13).
