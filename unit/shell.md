# The spectral objective

Use a fixed periodic basis, Cartesian momenta $x,y$ modulo $2\pi$ and orientation $dx\wedge dy$. Put
$$
 u=\cos x,\quad X=\sin x,\qquad v=\cos y,\quad Y=\sin y.
$$
The four real coefficients of the Hamiltonian below belong to the span $\mathcal V$ of $(1,u,X)\otimes(1,v,Y)$ over the reals. These are exactly the real trigonometric polynomials with frequencies in $\{-1,0,1\}^2$.

Write the Hermitian matrix as $H=hI+d\cdot\sigma$ with the conventional Pauli matrices in order. Require $d$ nowhere zero. For the upper projector $P=(I+\hat d\cdot\sigma)/2$, $\hat d=d/|d|$, require
$$
 \frac1{2\pi i}\int\operatorname{tr}P[P_x,P_y]
 =\frac1{4\pi}\int\hat d\cdot(\hat d_x\times\hat d_y)=1 .
$$
Both integrals use $dx\,dy$ on a period. This follows from the Pauli product rule and is the oriented degree.

Target energies $1,0$ for $h\pm|d|$ give worst absolute error
$$
 \mathcal E(H)=\max_{x,y}\big(|h-1/2|+\big||d|-1/2\big|\big).
$$
Setting $h=1/2$ never hurts. For $s=\sqrt{24}$ put $D=(5+s)d$. Error at most $\varepsilon_*$ forces
$$
                       24\le |D|^2\le25 ,
$$
and conversely this suffices at $h=1/2$. Both implications hold with strict inequalities by compactness. Optimizing an overall positive scale for radii $m\le|d|\le M$ (actual extremes) gives $(M-m)/(2(M+m))$ by balancing the endpoints.
