# The exterior density and endpoints

On $I$, $DW=g-LW\le g$ by positivity. Using $D\beta\ge1$ and testing against the positive part of $W-\|g\|_\infty\beta$ in the original energy gives
$$
                       0\le W\le \|g\|_\infty\beta .
$$
For $y>T$ formula (5) gives $h(y)=\int_I K(y-x)W(x)\,dx$. It is decreasing, decays exponentially at infinity and is $O_g((y-T)^{-1/2})$ at the endpoint, by comparison with $\int_0^{2T}\sqrt t/(t+y-T)^2\,dt$. Thus, on the whole line,
$$
 DW=g-\nu,\qquad
 \nu(x)=
 \begin{cases}
      h(2T-|x|), & |x|<T,\\
      h(|x|), & |x|>T .
 \end{cases}                                                  \tag{8}
$$
Indeed both expressions agree off the endpoints and belong to $H^{-1/2}$: for the density use $L^{4/3}$ and the Sobolev embedding into $L^4$ on the dual side. No distribution supported on the endpoints can occur: localize at one point, where such a distribution would have polynomial times phase as its Fourier transform, impossible in $H^{-1/2}$ unless zero.

Integrating (8) using the multiplier at zero yields
$$
       (2/\pi)M=1-4H_1+2H_2,\qquad
       1-2b=aM,\qquad a=\frac{2/\pi}{1+2H_2}.                \tag{9}
$$
In particular $0<b<1/2$. By inversion, $0\le W\le R*g$, so $\|W\|_2\le\|R\|_2$ independently of $e$. Also $M$ stays bounded below for fixed $T$: pair (3) with a smooth test supported near zero and equal to one on $[-T/2,T/2]$. Its images under $D$ and the transposed integral kernel are bounded on $I$, so $1\le C_T M$.
