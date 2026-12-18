# A quartic window and its two tails

Let $m\ge1$ be an integer. Take the real unit vector
$$
    f_m(x)=c_m\exp\left(-\pi x^2-\frac{2\pi x^4}{3m^2}\right)
$$
on the line. Its positive normalizing constant is bounded above uniformly by comparison with the case $m=1$. Define
$$
 A_m(p,q)=\int_{\mathbb R}f_m(x-q/2)f_m(x+q/2)e^{-2\pi i p x}\,dx .
$$
For real $p,q$ we claim
$$
 \begin{aligned}
 |A_m(p,q)|&\le C\exp\left(-\pi q^2/2-\pi q^4/(12m^2)\right),\\
 |A_m(p,q)|&\le C\sqrt m\exp\left(-7\pi m^2/12
               -\pi m(|p|-m)-\pi q^4/(12m^2)\right)
                    && (|p|\ge m).
 \end{aligned} \tag{9}
$$
The first estimate follows by expanding the two polynomials on the real line. For the second shift the contour by $-i\,\operatorname{sgn}(p)m/2$; the quartic decay kills the ends of each fixed strip as the real part tends to either infinity. For real $u$,
$$
 \operatorname{Re}\left[-\pi(u\pm im/2)^2
         -\frac{2\pi}{3m^2}(u\pm im/2)^4\right]
           =\frac{5\pi m^2}{24}-\frac{2\pi u^4}{3m^2}.
$$
Apply this at $u=x\pm q/2$. The Fourier factor supplies $-\pi m|p|$ in the exponent, and the integral of $\exp(-4\pi x^4/(3m^2))$ is $O(\sqrt m)$. This proves (9).

At the two coordinate thresholds the two bounds have the same exponential rate $\gamma=7\pi/12$. For comparison, the pure normalized Gaussian gives magnitude $\exp(-\pi(p^2+q^2)/2)$ and only $\pi/2$ by this construction.
