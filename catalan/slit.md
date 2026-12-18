# An upper bound for every certificate

For $0<\alpha<\pi/2$ set
$$
             J(\alpha)=\int_0^\alpha\log\cot \theta\,d\theta .
$$
Choose $\alpha$ so $J(\alpha)/\alpha=T$. This average decreases continuously and strictly from infinity to zero by monotonicity of the integrand and reflection.

By evenness, $f(z)$ in (8) descends under $w=\cosh z$ to a holomorphic function $F$ on $\operatorname{Re}w>0$. Indeed $\cosh$ maps the strip onto this half-plane with inverse branches differing only by sign (solve the quadratic in $e^z$). At $w=1$ evenness removes the branch point. Now compose with
$$
                w=\frac{\sin \zeta}{\sin\alpha},
                 \quad 0<\operatorname{Re}\zeta<\pi/2 .
$$
This maps into the right half-plane and sends $\alpha$ to one. On the right edge $\zeta=\pi/2+iv$ the inverse real argument is
$$
       u(v)=\operatorname{arcosh}\frac{\cosh v}{\sin\alpha}.
$$
The nonnegative superharmonic function $B-L^{-1}\log |F(w)|$ equals $B$ at $\alpha$. Its right boundary values are at least $B+A+d(u(v)-T)$.

Conditionally on that edge the mean of $u$ is $J(\alpha)/\alpha$. Indeed (2) makes $\theta$ uniform on $(-\alpha,\alpha)$ and
$$
 \tanh u=\frac{\cos\alpha}{\cos\theta},\qquad
 u=\tfrac12\left[\log\cot\frac{\alpha+\theta}2+
                  \log\cot\frac{\alpha-\theta}2\right].
$$
This proves the mean identity by substitution. Applying the strip inequality therefore gives
$$
                       B\ge\frac{2\alpha}{\pi}(B+A).           \tag{11}
$$
Zeros cause no difficulty: the function being averaged is bounded below, not above.
