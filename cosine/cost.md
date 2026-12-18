# The decay profile

Write $L(t)=\log|C(t)|$ and define an even, two-periodic function
$$
 U(x)=2\int_{-1/2}^{1/2}\big(L(t)-L(t+x)\big)\,dt .
$$
It is absolutely continuous, with
$$
 U'(x)=2\big(L(x-1/2)-L(x+1/2)\big)
      =2\operatorname{atanh}(\sin\pi x)
$$
away from the singularities. The second equality follows by squaring the cosine ratio. Thus $U$ increases on $[0,1]$ and $U'(x)=U'(1-x)$ almost everywhere there. In particular
$$
 U(x)+U(1-x)=U(1)=\frac8\pi\int_0^{\pi/4}\log\cot t\,dt=A
 \quad(0\le x\le1).
$$
Indeed set $s=\tan t$ and expand $1/(1+s^2)$ against $-\log s$; the integrated absolute terms are summable.

Uniformly for real $x$,
$$
 |P_N(x)|\lesssim_* e^{-NU(x)},\qquad \log|b|=-NA+O(\log(2N)).      \tag{2}
$$
To see this, replace $L$ by $\max(L,-\log(8N))$. Its variation per period is $O(\log(2N))$. The integral increases by $O(1/N)$ or less on any interval of length at most two: at distance $d$ from the nearest odd integer, $|C|\ge d$, so integrate $\log(1/(8Nd))$ for $d<1/(8N)$. On any mesh of step $h$, the sum over one sample per cell differs from $h^{-1}$ times the integral by at most the variation. For the unshifted denominator and at $x=1$, the cutoff changes no sample since $d\ge h/2$. This gives both assertions, with the upper bound automatic at zeros.
