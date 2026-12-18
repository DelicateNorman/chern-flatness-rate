# Testing all holomorphic candidates

Consider (2) with positive rate. Set $S=A+2B$ and
$$
       F(z)=\min\big\{S,\ B-L^{-1}\log|f(z)|\big\}.
$$
This is bounded, nonnegative, continuous and superharmonic in the strip, even across the real line. The cap removes infinities at zeros. On the line $F(0)=B$ and $F(u)+F(v)\ge S$ on the pair region, since an individual value cut down to $S$ suffices.

We have $\int F(x)DW(x)\,dx\ge0$. To justify this, first smooth $F$ by symmetric nonnegative mollifiers on slightly smaller strips. On an upper half-strip of height $H$ below the remaining edge, such a smooth function dominates the harmonic extension of its bottom data with top value zero. This follows by harmonic measure, or the maximum principle with bounded data. Its own inward derivative is zero by symmetry. Thus the bottom data have nonnegative image under $D_H$, the multiplier $|\xi|\coth(H|\xi|)$, by comparing inward derivatives. Let $H\uparrow\pi/2$ as the smoothing radius tends to zero. Against every nonnegative smooth compact test $\psi$, this gives $\int F D\psi\ge0$: use local uniform convergence, boundedness and $D_H\psi\to D\psi$ in $L^1$ by the scaled kernel (5). Finally mollify the compactly supported $W$ itself, using $DW\in L^1$ from (8), to obtain the claimed sign.

Pairing the two parts of (8) reflected about $T$, we get
$$
 \int Fg\ \ge\
  2\int_T^{2T} h(y)(F(y)+F(2T-y))\,dy
            +2\int_{2T}^\infty h(y) F(y)\,dy
 \ \ge\ 2H_1 S-2H_2 B.
$$
As $e\to0$, $\int Fg=B+o(1)$. Hence $B\ge S\limsup b$ for each fixed candidate.
