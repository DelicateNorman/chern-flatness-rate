# Clipping and the Fourier difference law

Set
$$
 g(x)=(P_N(x)-b){\bf1}_{[-1,1]}(x),\qquad
 F(\xi)=\int_{\mathbb R} g(x)e^{-2\pi iN\xi x}\,dx .
$$
The endpoint subtraction gives a $C^1$ function: $P_N'$ vanishes at both endpoints by evenness and periodicity. From (2), $\|g\|_1+\|g\|_2\lesssim_*1$. Also $\|g\|_2^{-1}\lesssim_*1$: for $|x|\le1/(8N)$, the logarithms of the factors have bounded derivatives there, giving $P_N(x)\ge c>0$. Use (2) for large $N$, and nonconstancy for any remaining $N$.

Replace $P_N$ by $g$ in the first identity of (1) and subtract the right side from the left. The residual $D$ satisfies
$$
 \|D\|_1\lesssim_*e^{-AN}.
$$
Indeed where both arguments are inside, the only change comes from $b$. When just one is inside it lies within $h$ of an endpoint. There $U\ge A-O(h^2)$ since $U(t)=O(t^2)$ near zero. Outside both, $D$ is zero.

Transform $D$ at frequency $N(u+a)$. Since $2\pi Na=\pi/2$, the two frequencies created by the cosine are $Nu$ and $N(u+h)$. The coefficient of $F(u)$ is
$$
 \tfrac12\big(e^{i\pi(u-1/2)/2}-e^{-i\pi(u-1/2)/2}\big)
 =-iC(u+1/2).
$$
The other coefficient is $iC(u+h-1/2)$. Consequently
$$
 |C(u+h-1/2)F(u+h)-C(u+1/2)F(u)|\lesssim_*e^{-AN}.             \tag{3}
$$
This holds for every real $u$.
