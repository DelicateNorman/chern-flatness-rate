# Two necessary cuts without symmetry

For any nonzero degree vector in the closed shell, write
$$
 D(x,y)=m(y)+h_y(x),\qquad h_y(x+\pi)=-h_y(x)
$$
by taking $m$ to be the $x$-average. The following two kinds of slices must **both** occur, with $r=(5-s)/2$:
$$
\begin{array}{lll}
 \text{large mean:}& |m|\ge s,& \min_x|h_y(x)|\le r;\\
 \text{small mean:}& |m|\le r,& \min_x|h_y(x)|\ge\sqrt{24-r^2}.
\end{array}
$$

Indeed $t m+h_y$ must vanish somewhere for $0\le t<1$. Otherwise normalization would deform the given map to an antiperiodic one. The latter has degree zero since translation preserves orientation and the sphere antipodal map reverses it. At a zero of the deformation we have $h_y=-tm$. Testing $D$ there and a half-period away gives
$$
 |m|-|h_y|\ge s,\qquad |m|+|h_y|\le5.
$$
Likewise $m+t h_y$ must vanish somewhere, or one could deform to a map of $y$ alone. This gives $|m|\le r$ by interchanging roles. At every $x$ the average of the two opposite squared radii is $|m|^2+|h_y(x)|^2$, proving the remaining estimate. It also gives $\max_x|h_y|\le1$ on the large-mean slice.

The same statements hold in the other direction. The large- and small-mean cuts need not be assumed to be a half-period apart. We have no argument aligning them in a general competitor. This is where simply importing the four corners of Theorem 1 would be unjustified.
