# A cost attaining the pair constraint

Put $C=\pi^2/(2T)$. The preceding inequality implies
$$
           \mathcal R(T)\le C(1-2\limsup b).                  \tag{10}
$$
Indeed the rate is $\min(S,C)-2B$. Use $S\le C$ and $S\ge C$ separately, noting $b\le1/2$.

For the other direction reuse $W$ and define the even function $F$ on the real line by
$$
    F(0)=b,\qquad F'(x)=a\{W(x-T)-W(x+T)\}.
$$
Use the absolutely continuous primitive. For positive $x$ it is nondecreasing and reaches $1-b$ at $2T$, by (9). Evenness of $W$ gives
$$
 F(x)+F(2T-x)=1 \quad(0\le x\le2T),\qquad
 F(x)=1-b \quad(x\ge2T).
$$
Thus $F$ satisfies the entire pair condition at threshold one. We must also realize it, up to small errors, by log magnitudes of holomorphic functions.

Since $F$ differs from a constant by a compactly supported $H^1$ function, $DF$ differs from $(2/\pi)(1-b)$ by an $L^2$ function. Its distributional derivative is a difference of translates of (8), in $L^1$. It has a bounded continuous representative with limit $(2/\pi)(1-b)$ at both infinities. In particular the two translates do not produce point jumps of $DF$ at $T$.

We show that $DF$ is everywhere bounded below by a quantity tending to zero from below as the source shrinks. The source itself need not be bounded uniformly.
