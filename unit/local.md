# Moving the sixteen contacts

At equality $h-1/2$ vanishes at every contact by the error formula. Even the $3\times3$ subgrid with indices $0,1,2$ determines all nine scalar coefficients by tensor interpolation. This finishes Theorem 1.

For Theorem 2 work in coordinates obtained from $D$ by reflecting the first coordinate and dividing the last by $\sqrt6$. Use the inner product with matrix $G=\operatorname{diag}(1,1,6)$. This is an isometry for lengths; the degree sign is reversed only in this calculation. The reference becomes
$$
 d_0=(a,b,c)=(X(3+2v),Y(3+2u),1-u-v-uv).
$$
Use the coefficient norm given by the square root of the integral mean of squared length, invariant under translations and physical rotations. Let $p\in\mathcal V^3$ be a perturbation and $F=\langle d_0,p\rangle_G$.

At a contact $t=(i\pi/2,j\pi/2)$ put $\eta=(-1)^{i+j}$. Define the linear row $L_t p=2\eta F(t)$. Testing the shell at **displaced** points gives, with $\xi=-\eta\nabla F(t)$,
$$
\begin{aligned}
 &\eta\big(|(d_0+p)(t+\xi)|_G^2-|d_0(t)|_G^2\big)\\
 &\quad=L_t p+\eta|p(t)|_G^2-|\nabla F(t)|^2+O(\|p\|^3).
\end{aligned}
$$
Indeed the signed reference square has zero gradient and Hessian $2I$ at $t$. The terms $|\xi|^2+2\eta\nabla F(t)\cdot\xi$ give the negative square. All fixed-order derivatives of $p$ are bounded by constants times its norm. Thus the remainder is uniform. Testing at the original grid alone would miss this negative term.
