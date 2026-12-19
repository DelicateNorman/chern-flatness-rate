# An exact boundary model

In the shell variables take
$$
 D_*=\begin{pmatrix}
  -(3+2v)X\\ (3+2u)Y\\ \sqrt6(1-u-v-uv)
 \end{pmatrix},\qquad
 H_*=\frac I2+\frac{D_*\cdot\sigma}{5+s}.
$$
The first two entries vanish together only at the four corners $u,v=\pm1$. Only $(x,y)=(0,0)$ maps to the south pole. The first two derivatives there form the diagonal matrix $(-5,5)$ before normalization. The orientation of the sphere in these coordinates at the south pole is negative, giving local and total degree $+1$.

Squaring gives
$$
 |D_*|^2=24+u^2+v^2-2u^2v^2
         =\frac{49-\cos(2x)\cos(2y)}2 .
$$
The contacts are exactly the sixteen points $(i\pi/2,j\pi/2)$, $0\le i,j\le3$. Even $i+j$ gives radius $s$ and odd gives radius $5$. Thus the claimed error is attained, with inversion implemented by $\sigma_z$.

### Existence of a best model

A minimizing sequence may be confined to a fixed error strictly below $1/2$. All coefficients are bounded by integration and the gaps stay uniformly positive. A coefficient limit along a subsequence has the same degree, by the straight-line homotopy for sufficiently close nonzero vectors. Thus the unrestricted infimum is attained. It is positive by the finite-range no-go theorem of Chen et al. (see Sources). Neither compactness nor that obstruction gives the proposed sharp constant.
