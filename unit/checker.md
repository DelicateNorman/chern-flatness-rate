# Certifying a strict improvement

**verify.py** takes integer coefficient rows in the displayed nine-mode order, giving three functions $a,b,c$ before division. It tests
$$
 D=(a,b,\sqrt6 c)/N,\qquad N\in\mathbb Z_{>0}.
$$
Use four copies of the rational quadrant chart in each angle:
$$
 (\cos x,\sin x)=R_{j\pi/2}
 \left(\frac{1-t^2}{1+t^2},\frac{2t}{1+t^2}\right),
 \qquad 0\le t\le1,\quad j=0,1,2,3,
$$
and similarly for $y$ with parameter $z$. Here $R$ is counterclockwise rotation. Clearing $N^2(1+t^2)^2(1+z^2)^2$ in each of $|D|^2-24$ and $25-|D|^2$ gives integer polynomials of bidegree at most $(4,4)$.

### Uniform spectral test

On each dyadic box substitute coordinates centered and scaled to $[-1,1]^2$, clearing the denominators by a positive factor. A constant coefficient strictly larger than the sum of absolute values of the other coefficients proves positivity. Otherwise split into four, rejecting a nonpositive center or an unresolved box at the depth limit.

A strict solution has a uniform margin, and all nonconstant coefficients of the unscaled-value expansion tend uniformly to zero as the boxes shrink. Thus some finite depth suffices. Touching the boundary is not enough: the exact model in **boundary.json** must fail this strict test. Failure alone does not rule out improvement by a candidate with better proof parameters.
