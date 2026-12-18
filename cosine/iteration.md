# All the intermediate frequencies

Take $0\le\xi\le1$. Write $\xi=u_0+Jh$ with $0\le u_0<h$ and integer $0\le J\le2N$. At each step $u=u_0+jh$, $0\le j<J$, we have
$$
 |C(u+1/2)|\le 1/\sqrt2\le C(u+h-1/2).
$$
Thus forward iteration of (3) cannot amplify an additive error. As $J\le2N$, the total additive error is $\lesssim_*e^{-AN}$. The multiplier in absolute value of the starting value $F(u_0)$ is
$$
 \frac{C(u_0-1/2)}{C(\xi-1/2)}
 \prod_{j=0}^{J-1}
  \frac{|C(u_0+jh+1/2)|}{C(u_0+jh-1/2)} .
$$
The prefactor is bounded. The logarithm of the product is at most
$$
 \begin{aligned}
 &h^{-1}\int_{u_0}^{\xi}\big(L(s+1/2)-L(s-1/2)\big)\,ds
       +O(\log(2N))\\
 &\qquad=-N\big(U(\xi)-U(u_0)\big)+O(\log(2N)).
 \end{aligned}
$$
This is the same variation argument as in (2), now with left endpoints and on a possibly shorter interval. The denominator logs again do not change. A zero numerator simply kills the starting term; no division by it is needed.

Since $NU(u_0)=O(1)$ and $|F(u_0)|\le\|g\|_1$, evenness and $U\le A$ give
$$
                 |F(\xi)|\lesssim_*e^{-NU(\xi)}
                          \quad (|\xi|\le1).                    \tag{4}
$$
Contractivity is only needed on this interval. Continuing the same iteration indefinitely would not give the summability needed for hopping estimates.
