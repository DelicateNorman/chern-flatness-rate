# The bound for all strip scales

For $T\ge43/20$ the trivial rate bound $\pi^2/(2T)$ is uniformly below $23/10$. For $0\le T\le43/20$ use
$$
 p(x)=1+(-170x^2-120x^4+67x^6-220x^8)/1000 .
$$
This is positive on $[0,1]$. By (7) $P=|\partial|\phi$ on $(-1,1)$ equals
$$
 35341/32000-2511 x^2/8000-63 x^4/100+1239 x^6/1000-99 x^8/50.
$$
It is concave: in $P''$ the terms of positive degree have sign controlled by $-49280x^4+16520x^2-3360<0$ after factoring out a positive multiple of $x^2$.

**upper.py** checks $B_T(x)>10\pi/23$ as follows.

1. Use the 44 slices $T=i/20$ including both endpoints. Interpolation costs at most $2/3200$ by the second derivative estimate and the chord error $M h^2/8$.
2. Divide the $y$ interval into $q=16$ equal cells. Use the exact mass and mean of $\phi(y)\,dy/\pi$ in each cell. For $k_T$ Jensen gives a lower bound. For each $j_T$ the absolute second derivative is below three. The variance is at most $1/(4q^2)$ in a cell, giving a total lower error at most $3/(16q^2)$ from the two terms with mass at most $1/4$ each.
3. The resulting nonpolynomial part has second $x$ derivative bounded below by $-3/2$ by convexity of the other terms. Use its midpoint tangent minus $3/4$ times squared distance. Adding $P$ gives a concave lower estimate before the two errors above. Test both endpoints and bisect if necessary.

At $x=1$ only the finite cell model is evaluated. The proof needs the original expression only for $x<1$. The finite cover gives a uniform strict margin. By (14) this proves $\mathcal R<23/10$.
