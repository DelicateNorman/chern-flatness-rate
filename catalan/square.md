# A convex function on a square

For every real direction $e$ the Cauchy–Riemann calculation of the original note gives
$$
  (\partial_{x,e}^2+\partial_{v,e}^2)\log\|a\|^2
                 =4\left\|\sum_j e_j u_j\right\|^2.
$$
Add the formula for $b$ before integrating, so the logarithm is global and the $x$ derivative integrates to zero. Polarization gives
$$
        D^2 g=4(S_a+S_b),\qquad
        \sqrt{\det D^2g}\ge8\pi .                             \tag{5}
$$
Indeed $\sqrt{\det(S+T)}\ge\sqrt{\det S}+\sqrt{\det T}$ for positive two-by-two matrices by applying the arithmetic-geometric mean inequality to the two eigenvalues of $S^{-1/2}TS^{-1/2}$.

For $R>0$ strictly below the tube radius on p. 3, change variables by
$$
    v=\tfrac R2(X+Y,X-Y),\qquad U(X,Y)=\frac{g(v)}{4\pi R^2}.
$$
This maps the square $[-1,1]^2$ to the diamond $\|v\|_1\le R$. The absolute Jacobian is $R^2/2$, so $U$ is smooth and strictly convex on a neighborhood of the square with
$$
        \det D^2 U\ge1,\qquad U(0,0)=0,\qquad
        0\le U\le C_R:=k/R+k\log4/(2\pi R^2).                \tag{6}
$$
Here we use the full diamond. On an inscribed disk the trace of the Hessian suffices for a weaker bound, but loses the square comparison below.
