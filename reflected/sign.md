# Recovering positivity as the source shrinks

On $0<x<T$ the two reflected $h$ terms cancel in $(DF)'$, leaving $a g(x-T)$. Hence $DF=c$ on $|x|<T-e$, and $c\le DF\le c+a$ on the remaining interior pieces. Testing against $W$ gives
$$
 \int W\,DF=\int F\,DW=\int Fg-b\ \ge0 .                     \tag{11}
$$
For the first equality subtract the constant tail from $F$, apply self-adjoint duality, and put back the constant by (9). For the second, the matched sums are exactly one and the far value is $1-b$, so $\int F\nu=2H_1-2bH_2=b$. The inequality uses monotonicity.

By the uniform $L^2$ bound on $W$, the left side of (11) is at most $cM+a\sqrt{2e}\|R\|_2$. Since $M$ is bounded below and $a\le 2/\pi$, we have $c\ge-O_T(\sqrt e)$.

On the exterior, (8) gives
$$
 \frac{(DF)'(x)}a=
 \begin{cases}
 g(x-T)-h(3T-x)+h(x+T),& T<x<2T,\\
 -h(x-T)+h(x+T), & x>2T .
 \end{cases}
$$
On $(T,T+e)$ the negative term is uniformly bounded for fixed $T$, since $3T-x\ge 3T/2$ and $M\le\pi/2$. Beyond $T+e$ the derivative is nonpositive by monotonicity of $h$, with $DF$ tending to a positive constant. This and evenness prove the required lower bound on $DF$.

Add a nonnegative constant $\eta_e=O_T(\sqrt e)$ to $F$ so that $\mu=D(F+\eta_e)\ge0$, using $D1=2/\pi$. We may take $\mu$ bounded and even, with no claim of a uniform upper bound. By (6),
$$
                       F+\eta_e=R*\mu .                       \tag{12}
$$
