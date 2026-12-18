# Twisted samples give a rank-one matrix

Write the momentum variables as $x,y$ in turns. Introduce a column of length $m^2$ indexed by $0\le j,l<m$:
$$
 v_{jl}(x,y)=\frac{e^{2\pi i l x/m}}m
       \sum_{a\in\mathbb Z} f_m(x-j/m-a)e^{2\pi ia(y-l/m)} .
$$
The series and derivatives converge uniformly on compact sets. The column is periodic in $y$, and
$$
                         v(x+1,y)=e^{2\pi i y} v(x,y)
$$
by changing $a$ to $a+1$. Thus $M=vv^*$ is smooth and periodic. Where $v$ is globally nonzero, normalizing it gives a frame on the cylinder with gluing phase $e^{2\pi iy}$, hence Chern number one.

Use Fourier indices $p,q\in\mathbb Z$ in $x,y$ respectively. In entry $(jl,j'l')$ of $M$, the sum indices must be $a,a-q$ for order $q$. On substituting $u=x-a$ in the $x$ coefficient and joining the unit intervals, we get
$$
 \frac{e^{-2\pi iql'/m}}{m^2}
  \int_{\mathbb R} f_m(u-j/m) f_m(u+q-j'/m)
         e^{-2\pi i(p-(l-l')/m)u}\,du.
$$
Thus the absolute value is
$$
           m^{-2}|A_m(p-(l-l')/m,\ q+(j-j')/m)|.              \tag{10}
$$
For a diagonal entry the integral has the common factor $A_m(p,q)$ and phase $e^{-2\pi i p(j/m-q/2)}$. Both finite character sums in the trace vanish unless $p,q$ are multiples of $m$. The constant trace coefficient is one and all remaining trace coefficients have magnitude at most $|A_m(p,q)|$ on that sublattice.

We next control the trace defect and the hopping discarded by truncating $M$ to the square $|p|,|q|\le m$. The orbital offsets in (10) matter for the cutoff.
