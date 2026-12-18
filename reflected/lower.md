# A trial at $T=7/8$

**lower.py** proves $\sup B_{7/8}<25\pi/57$ and hence $\mathcal R(7/8)>57/25$. Use
$$
        p(x)=\sum_{j=0}^{10} c_j U_{2j}(x),\qquad
        P(x)=\sum_{j=0}^{10}(2j+1)c_j U_{2j}(x).
$$
For $j=2,\ldots,10$ the coefficients $10^9c_j$ are respectively
$$
 \begin{gathered}
 -36516190,\ -19049354,\ -11586794,\ -7330691,\ -4513783,\\
 -2571870,\ -1274825,\ -494571,\ -111179 .
 \end{gathered}
$$
Determine $c_0,c_1$ by $p(0)=1$, $p(1)=0$. The resulting coefficients for $j\ge1$ are negative. Thus $p\ge0$, since $U_{2j}(x)\le 2j+1$ on the interval and $p(1)=0$. The endpoint zero makes the singular part integrable even at $x=1$.

In (13) split each $k_T(d)$ as $1/d^2-j_T(d)$. Integrate the two inverse squares exactly by the next page. For the four smooth terms, the same weighted means with $q=16$ have total error at most
$$
    \frac{4}{4}\cdot\frac12\cdot\frac{2T^4}{15}
             \cdot\frac1{4q^2}=\frac{T^4}{60q^2}.
$$

On each $x$ interval use the chord of the two upper estimates for $B_T-P$. Its second derivative is bounded below by $-T^4/15$ using the **original** form of (13) and the convex terms. Thus the chord plus $T^4/120$ times squared interval length is an upper bound, also by continuity up to one. Add $P$ in the Bernstein basis of degree 20, with the chord represented by equally spaced values. Bound by the largest coefficient, using midpoint subdivision until every upper bound is below $25\pi/57$.
