# The method and its transfer

Fix $T>0$ and the strip $|\operatorname{Im}z|<\pi/2$. Use an even holomorphic $f$, real on the real axis with $f(0)=1$. Allow zeros. For $L>0$ and $A,B\ge0$ require
$$
 \begin{aligned}
       \log|f(z)|&\le LB &&\text{in the strip},\\
       \log|f(u)f(v)|&\le-LA &&(u,v\ge0,\ u+v\ge2T).
 \end{aligned}                                                \tag{2}
$$
Define $\mathcal R(T)$ as the supremum over such data of
$$
              \min(A,\pi^2/(2T)-2B),
     \qquad \mathcal R=\sup_{T>0}\mathcal R(T).
$$
The pair condition includes the case $v=0,\ u\ge2T$. It is stronger than bounding only shifts of exactly $2T$.

Here is the link to (1), using the [original construction, pp. 8–10](https://github.com/DelicateNorman/chern-flatness-rate/blob/76a154c89ce28515cf820d9bfb68acff0683ef8c/proof.pdf). For integer $m$ take the normalized window proportional to
$$
           e^{-\eta x^2} f(2Tx/m)^{\lceil m^2/L\rceil}.
$$
Evenness controls the normalizer by considering $|x|\le1$. At real shifts $|q|\ge m$ the two arguments for $x\pm q/2$ have absolute values summing to at least $2T$. Thus the product bound gives a factor at most $e^{-A m^2}$. At frequencies $|p|\ge m$ shift the contour by $-i\,\operatorname{sgn}(p)hm$, $0<h<\pi/(4T)$, to obtain rate $2\pi h-2B-2\eta h^2$ as on pp. 8 and 16 of the preceding supplement. The Gaussian supplies summability in $q$. Taking $h$ close to its endpoint and then $\eta$ small gives every strictly smaller positive rate after Fourier truncation, folding and rank padding. Hence (1)'s second inequality.
