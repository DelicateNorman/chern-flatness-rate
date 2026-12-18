# The range-one obstruction

For every closed disk of radius $R$ centered at the origin inside the allowed $v$ region, apply the subharmonic mean inequality to $g(v)-4\pi |v|^2$ using (7). This gives
$$
      4\pi R^2\le\frac1{2\pi}\int_0^{2\pi}
                       g(R\cos u,R\sin u)\,du .
$$
On the other hand $E$ has rank one, so its operator and Frobenius norms agree. The norm of the exterior power is the product of the $k$ nonzero singular values of $A$, hence at most $\|A\|_{\rm op}^k$. By (5),
$$
 g(v)\le 2k\log4+4\pi k(|v_1|+|v_2|).
$$
The circle average of $|v_1|+|v_2|$ is $4R/\pi$. Thus
$$
          4\pi R^2\le 2k\log4+16kR,
 \qquad R\le \frac{4k}{\pi}+\frac{\log4}{8}.                  \tag{8}
$$
For the second inequality, if $R>4k/\pi$, divide $4\pi R(R-4k/\pi)\le2k\log4$ by $4\pi R>16k$.

At zero error (4) would allow all radii, a contradiction. At any $0<\varepsilon<1/12$ take $R$ up to $\log(1/(12\varepsilon))/(4\pi\sqrt2)$ from below since $|v_1|+|v_2|\le\sqrt2 R$ on the disk. We get
$$
          \log(1/\varepsilon)
             \le16\sqrt2\,k+\log12+\frac{\pi}{\sqrt2}\log4 .
$$
This proves (1), including passage to the infimum. More generally the same argument for coordinate range $d\ge1$ replaces $16\sqrt2\,k$ by $16\sqrt2\,kd^2$: replace $\rho$ by $d\rho$ in the exponential factors of (4)–(5) and repeat the circle argument.
