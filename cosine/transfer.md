# Passing to a Bloch matrix

We give details to track an equality through the [original transfer](https://github.com/DelicateNorman/chern-flatness-rate/blob/76a154c89ce28515cf820d9bfb68acff0683ef8c/proof.pdf). For $0\le j,l<m$ define
$$
 v_{jl}(x,y)=\frac{e^{2\pi i l x/m}}m
           \sum_{s\in\mathbb Z} w(x-j/m-s)e^{2\pi i s(y-l/m)} .
$$
The sums are locally finite. The $C^1$ column is periodic in $y$ and $v(x+1,y)=e^{2\pi iy}v(x,y)$. Consequently $M=vv^*$ is periodic. In entry $(jl,j'l')$, the Fourier coefficient for $(p,q)\in\mathbb Z^2$ is
$$
 \frac{e^{-2\pi iql'/m}}{m^2}\int_{\mathbb R} w(u-j/m)w(u+q-j'/m)
          e^{-2\pi i(p-(l-l')/m)u}\,du .
$$
Indeed the indices are $s,s-q$, and $u=x-s$ joins the integration intervals. The magnitude is
$$
 m^{-2}|B_w(p-(l-l')/m,q+(j-j')/m)|.
$$
On the diagonal the further phase from centering is $e^{-2\pi ip(j/m-q/2)}$. Summing gives zero trace coefficient unless $m$ divides both indices. When it does, the trace coefficient has magnitude exactly $|B_w(p,q)|$ and is one at the origin.

Retain the square $|p|,|q|\le m$ to get $H$. Every discarded coefficient in an entry has a shifted index of magnitude at least $m$ because each shift is smaller than one. Thus the absolute series converge, and each discarded entry sum costs at most $E_m(w)/m^2$. All nonconstant trace terms are covered without shifts. Uniformly,
$$
  |\|v\|^2-1|\le E_m(w),\qquad
  \|H-M\|_{\rm op}\le E_m(w).
$$
