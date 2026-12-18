# An approximate projection with explicit constants

In each gauge retain orders zero and the first order opposite to the sign of $x$, choosing either first order at zero, writing $W=A+R$ for retained and discarded parts. For the corresponding direction $i$ we have
$$
 \|R\|_2\le\sqrt{2D_i/\pi},\qquad
 \|\partial_i R\|_2\le 2\pi\sqrt{2D_i/\pi},\qquad
 \|\partial_i A\|_\infty\le4\pi .
$$
Indeed discarded weights are at least $j^2/2$, and the coefficient matrices are contractions even after row selection. Differentiate $Q-(I-A^*A)$ as
$$
  -(\partial_i R)^*W-W^*(\partial_i R)
                 -R^*\partial_i A-(\partial_i A)^*R .
$$
Its derivative norm is at most $12\pi\sqrt{2D_i/\pi}$. Each row of $A$ uses two adjacent orders, so $I-A^*A$ has degree at most one in this direction. No transverse derivative of the chosen gauge is needed.

Let $T$ be the Fourier truncation of $Q$ to $[-1,1]^2$. Charge the squared gradient of each omitted mode to its largest coordinate, losing at most a factor two in the square. By the preceding derivative estimates and Parseval,
$$
 \|\nabla(Q-T)\|_2^2\le576\pi s^2,\quad
 \|\nabla(Q-T)\|_2\le43s,\quad\|Q-T\|_2\le4s,                 \tag{13}
$$
where the last estimate uses minimum omitted angular frequency $4\pi$. Each coefficient of $T$ has operator norm at most one, so $\|T\|_\infty\le9$, $\|\partial_iT\|_\infty\le12\pi$. Write $D=T^2-T$. Expanding about $Q$ gives
$$
             \|D\|_2\le11\|Q-T\|_2\le44s,\qquad
             \|D\|_\infty\le5\|D\|_2\le220s                   \tag{14}
$$
by Cauchy–Schwarz over at most 25 modes.
