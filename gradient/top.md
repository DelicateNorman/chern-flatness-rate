# 4. Two lines of the same degree

At each fixed $v$ with $h(v)<R$ take the top left and right singular lines of $M(x+iv)$ over the real torus in $x$. These are smooth: use the isolated largest eigenvalues of $MM^*$ and $M^*M$. Both lines have Chern number $c$.

Here are details. For a local orthonormal column frame $F$ of a projection $Q$,
$$
 \operatorname{tr} Q[Q_1,Q_2]
   =\partial_1\operatorname{tr}(F^*\partial_2 F)
          -\partial_2\operatorname{tr}(F^*\partial_1 F).
                                                               \tag{4}
$$
Indeed $Q_j F=(I-Q)\partial_j F$; when the right side is expanded the terms involving $Q$ cancel by cyclicity. For the unit exterior product of the frame columns, the connection entries are the same traces, by multilinearity. Thus the determinant line has the same Chern number.

For clarity, the integral divided by $2\pi i$ is an integer. On $x_1=0$ transport a frame around $x_2$ by the unitary equation with generator $[\dot Q,Q]$, which intertwines the projections by $[[\dot Q,Q],Q]=\dot Q$. Its monodromy can be removed by right multiplication by $\exp(-x_2 K)$ for a skew-Hermitian logarithm $K$ of the monodromy matrix. Transport the resulting periodic frame horizontally. The two ends of this cylinder frame differ by a periodic unitary. By (4) its determinant winding gives the integral. Hence the number is constant along smooth deformations by continuity.

On $v=0$, $T$ is Hermitian, with upper singular subspace equal to $\operatorname{ran}P$ by p. 3. Both lines are its determinant. Continuation along the segment to $v$ preserves both numbers. We take the **right singular line itself**, not its complex conjugate.
