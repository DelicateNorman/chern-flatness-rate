# Partial Legendre comparison

With $U$ as in (6) define
$$
              V(p,Y)=\max_{-1\le X\le1}\{pX-U(X,Y)\}.
$$
We have $V(0,0)=0$ and $V(p,Y)\ge|p|-C_R$. In the region where the maximizer is interior, $U_X=p$ and differentiating yields
$$
 V_{pp}=\frac1{U_{XX}},\qquad V_{YY}=-\frac{\det D^2 U}{U_{XX}}.
$$
Hence $V$ is superharmonic there. For $p$ outside the interval with endpoints $U_X(\pm1,Y)$, the maximizer is an endpoint. Then $V_{pp}=0$ and $V_{YY}=-U_{YY}\le0$. The first derivatives $V_p=X$ and $V_Y=-U_Y$ agree across the two interfaces. These are smooth graphs in $Y$ separated by strict convexity, so distributional differentiation gives no extra measure. In particular $V+C_R$ is nonnegative and superharmonic on the entire strip. Equivalently one can smooth locally and pass to the mean inequality by continuity.

Apply (3) to this function. The two boundary values are at least $|p|$, giving
$$
                    C_*\le C_R .
$$
Consequently $R\le k/C_*+\log4/(2\pi)$: if $C_* R>k$, then $C_*R-k\le k\log4/(2\pi R)< C_*\log4/(2\pi)$. Taking $R$ up to the tube radius gives
$$
               \varepsilon_k\ \ge\
                  \frac1{192}\exp(-8\gamma k).                \tag{7}
$$
The estimate is immediate for errors at least $1/12$. Zero error is impossible since it would allow every $R$. This proves the upper rate in (1).

The partial transform is classical; see [J. Liu, Eqs. (2.1)–(2.5)](https://arxiv.org/abs/2007.11297v1). The endpoint regions and their boundary terms matter here because the supremum uses a bounded interval.
