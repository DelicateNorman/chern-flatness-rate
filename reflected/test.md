# Testing the exact formula

For an even polynomial $p$ with $p(0)=1$, set $\phi(x)=\sqrt{(1-x^2)_+}\,p(x)$. Define on $0\le x<1$
$$
 \begin{aligned}
 k_T(z)&=T^2/\sinh^2(Tz),\quad j_T(z)=z^{-2}-k_T(z),\\
 J_T(z)&=T\coth(Tz)-T\quad(z>0),\\
 B_T(x)&=|\partial|\phi(x)
  +\frac1\pi\sum_{\sigma=\pm1}\left[J_T(2+\sigma x)\right.\\
 &\qquad\left. +\int_0^1\phi(y)\big(j_T(x+\sigma y)
                      +k_T(2-y+\sigma x)\big)\,dy\right].
 \end{aligned}                                                \tag{13}
$$
Use the removable value $j_T(0)=T^2/3$. Then
$$
 \inf_{0\le x<1} B_T(x)\ \le\ \frac{\pi}{\mathcal R(T)}
                     \ \le\ \sup_{0\le x<1} B_T(x).           \tag{14}
$$

To see this, test (3) with $T\phi(\cdot/T)$, moving both operators to the test. The $D$ term gives $|\partial|\phi$ and the integral with $j_T$ by (5). The reflected term gives the integral with $k_T$ by adding the arguments on the two half intervals. Adding $2T H_2$ contributes exactly the two $J_T$ terms by integration of $K$ over the two exterior tails. Thus
$$
 \int_I W(y)B_T(|y|/T)\,dy=T\int_I \phi(y/T)g(y)\,dy+2T H_2.
$$
All integrals are finite by the energy bounds and endpoint estimates. Divide by $M$ and let $e\to0$, using $\phi(0)=1$ and (4). The averages lie between the extrema because $W\ge0$. This proves (14); no positivity of $p$ itself was needed for this comparison.
