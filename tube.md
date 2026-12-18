# Rounding at complex momenta

Suppose $H$ is admissible at error $\varepsilon$. Write $z=x+iv$ in turns and $\rho=|v_1|+|v_2|$. For a matrix Fourier polynomial $A$ of coordinate degrees at most $d$,
$$
        \|A(x+iv)\|_{\rm op}
           \le e^{2\pi d\rho}\sup_x\|A(x)\|_{\rm op}.          \tag{3}
$$
Apply the scalar maximum principle to each unit matrix element in one coordinate at a time. In the disk multiply the Laurent polynomial by the $d$th power of the circle variable. In the exterior use the reciprocal variable. This proof introduces no factor depending on matrix size.

The real-slice bounds for $H$ and $D=H^2-H$ are $3/2$ and $3\varepsilon/2$. Their degrees are at most one and two, respectively. Thus throughout
$$
            12\varepsilon e^{4\pi\rho}<1                       \tag{4}
$$
we have $4\|D\|_{\rm op}<1/2$. We may assume $\varepsilon<1/12$, since otherwise (1) is immediate. The norm-convergent binomial series defines
$$
 B=(I+4D)^{-1/2},\qquad A=\tfrac12(I+(2H-I)B).
$$
It is holomorphic and periodic. The factors commute and $(2H-I)^2=I+4D$, so $A^2=A$. On the real slice $A=P$ by applying the formula to each eigenvalue. The rank is $k$ throughout the connected tube by continuity of the integer trace. We have $\|B\|_{\rm op}\le\sqrt2$ by the scalar majorant, hence
$$
                     \|A(z)\|_{\rm op}\le 4e^{2\pi\rho}.       \tag{5}
$$
Off the real slice this is an idempotent, not necessarily an orthogonal projection. The possible growth of its norm will be essential.
