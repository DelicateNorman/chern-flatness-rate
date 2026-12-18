# The best possible strip constant

Let $b=\pi/4$. We have $J(b)=G$ by substituting $s=\tan\theta$ and integrating $-\log s/(1+s^2)$ from zero to one by series. By reflection $J(2b-\alpha)=J(\alpha)$. For $0\le u\le b$,
$$
    J(b-u)=G-\int_0^u\operatorname{arctanh}(\sin(2v))\,dv .
$$
The integrand equals $\log\cot(b-v)$, vanishes at zero and has increasing derivative $2/\cos(2v)$ before the endpoint. For such a convex function $h$,
$$
 \frac1{u^2}\int_0^u h(v)\,dv
              =\int_0^1 t\,\frac{h(ut)}{ut}\,dt
$$
is nondecreasing. Its limiting value at $u=b$ is $G/b^2$. Hence
$$
                  J(\alpha)\ge G\frac{\alpha(2b-\alpha)}{b^2}.
$$

From (9) and (11),
$$
  r\le\frac{\pi^2}{2T}\left(1-\frac{2\alpha}{\pi}\right)
      =\frac{\pi\alpha(2b-\alpha)}{J(\alpha)}
      \le\frac{\pi^3}{16G}=\gamma .
$$
For the first inequality, if $r>0$ then $A\ge r/2$ and $B\ge \alpha r/(\pi-2\alpha)$, which we insert into the other term of (9).

Equality in the last comparison singles out $\alpha=b$, giving $T=4G/\pi$. The corresponding slit begins at $1/\sin b=\sqrt2$. To approach the bound we now place zeros over this slit. The next pages construct the required potential explicitly and then turn it into finite products.
