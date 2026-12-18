# A class of strip certificates

Take $T,L>0$, $A,B\ge0$, $d>0$. Let $f$ be even and holomorphic in $|\operatorname{Im}z|<\pi/2$, real on the real axis, with $f(0)=1$. We allow zeros. Require
$$
 \begin{aligned}
    \log |f(z)|&\le LB &&\text{throughout the strip},\\
    \log |f(u)|&\le-L\big(A+d(|u|-T)\big) &&(u\in\mathbb R).
 \end{aligned}                                                \tag{8}
$$
We call the certified rate
$$
                 r=\min\left(2A,\ \frac{\pi^2}{2T}-2B\right).
                                                               \tag{9}
$$
We show that each positive $r$ is a lower bound on the band liminf in (1) and that the supremum over these certificates is exactly $\gamma$. The real linear bound and one contour displacement are restrictions on the **method**, not extra assumptions on the original problem.

For integer $m$ use the real window
$$
          w_m(x)=c_m e^{-\eta x^2}
                        f(2T x/m)^{\lceil m^2/L\rceil},         \tag{10}
$$
where $\eta>0$ is fixed and $c_m>0$ gives unit $L^2$ norm. These normalizers are bounded above: on $|x|\le1$ for large $m$, $\log|f(2T x/m)|=O(m^{-2})$ by evenness and $f(0)=1$. The window and every derivative have rapid decay for each $m$, using Cauchy estimates on a smaller strip. The added Gaussian supplies integrability on each displaced contour.

For the ambiguity integral use
$$
       J_m(p,q)=\int_{\mathbb R} w_m(x-q/2)w_m(x+q/2)
                                       e^{-2\pi i p x}\,dx.
$$
Its arguments will run over independently shifted integer grids.
