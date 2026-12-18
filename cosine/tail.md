# Pairing in two representations

For a unit vector $f\in L^2(\mathbb R)$ define its ambiguity function and tail by
$$
 \begin{aligned}
 B_f(p,q)&=\int f(x-q/2)\overline{f(x+q/2)}\,e^{-2\pi ipx}\,dx,\\
 E_m(f)&=\sup_{\alpha,\beta\in[0,1)}
 \sum_{\substack{p\in\mathbb Z+\alpha,\ q\in\mathbb Z+\beta\\
                 \max(|p|,|q|)\ge m}} |B_f(p,q)|.
 \end{aligned}
$$
Write $\widehat f$ for the Fourier transform in turns. Plancherel applied to the two factors with the modulation split equally gives
$|B_f(p,q)|=|B_{\widehat f}(q,-p)|$.

Now take $N=m^2$ with integer $m\ge1$, and set
$$
 w(x)=\frac{g(x/m)}{\sqrt m\|g\|_2},\qquad
 \widehat w(p)=\frac{\sqrt m}{\|g\|_2}F(p/m).
$$
If $|s-t|\ge1$ then $V(s)+V(t)\ge A$: either one cost is already $A$ or use $|s|+|t|\ge1$ and the reflection formula on page 3. Thus (5) on the real axis gives $|B_w(p,q)|\lesssim_*e^{-AN}$ for $|q|\ge m$, and support gives zero for $|q|>2m$ regardless of frequency. For $|p|\ge m$ use (5) on the Fourier side:
$$
 |B_w(p,q)|\lesssim_* e^{-AN}/(1+(p/m)^2).
$$
Indeed one shifted argument has magnitude at least $|p|/2$; bound its rational weight there and integrate the other weight at cost $\pi m$, summing both choices. The rational bound sums over any translate of the integers at cost $O(m)$ by integral comparison. There are $O(m)$ allowed $q$ and $O(m)$ values with $|p|<m$. Hence $E_m(w)\lesssim_* e^{-AN}$.
