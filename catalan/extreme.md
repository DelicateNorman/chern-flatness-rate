# Sharpness of the convex comparison

For the class in (6), $C_*$ is the best lower bound for the supremum on the square. Here is an inverse construction. In $|Y|<1$ put
$$
           V_0(p,Y)=\int_{\mathbb R} |p-t|\,K_Y(t)\,dt,
$$
where $K_Y$ is the combined density for the two boundaries, obtained by scaling (2). With $\alpha=\pi(1+Y)/4$ this is
$$
 K_Y(t)=\frac{\sin(2\alpha)}{4}
       \left(\frac1{\cosh(\pi t/2)+\cos(2\alpha)}
            +\frac1{\cosh(\pi t/2)-\cos(2\alpha)}\right).
$$
It is even in $t$, strictly positive and integrates to one. The convolution is harmonic in $(p,Y)$ by the strip Poisson formula, or differentiating the shifted kernel under the integral, justified by exponential decay locally in $Y$. Hence $V_0\ge|p|$ by convexity of the absolute value, $(V_0)_{pp}=2K_Y(p)>0$, and $(V_0)_p$ runs from $-1$ to $1$.

For $|X|,|Y|<1$ form
$$
     U_0(X,Y)=C_*+\sup_p\{pX-V_0(p,Y)\}.
$$
The maximizer is interior and smooth in both variables. The inverse formulas give $(U_0)_{XX}>0$ and $\det D^2 U_0=-(V_0)_{YY}/(V_0)_{pp}=1$. Also $U_0\le C_*$ and $U_0(0,0)=0$ by (3). Evenness in both variables gives the minimum at zero. For $0<r<1$ take $r^{-2}U_0(rX,rY)$ to obtain smooth competitors on a neighborhood of the closed square with supremum at most $C_*/r^2$. Let $r\uparrow1$.

This establishes sharpness only under the convex restrictions (6). Further constraints from Bloch Hamiltonians could still improve (7).
