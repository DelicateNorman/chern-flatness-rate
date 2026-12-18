# Curvature conventions

Here are the facts we use about smooth families of subspaces, represented by their orthogonal projections $P$. Locally choose a smooth orthonormal frame $F$ of columns. Then
$$
 \operatorname{tr} P[P_1,P_2]
  =\partial_1\operatorname{tr}(F^*\partial_2 F)
   -\partial_2\operatorname{tr}(F^*\partial_1 F).               \tag{6}
$$
Indeed $P_j F=(I-P)\partial_j F$. Substituting cancels the $P$ terms by cyclicity and skew-adjointness of $F^*\partial_j F$. The remaining two terms are the curl. The wedge of the frame columns has the same connection as the trace in (6), by multilinearity and orthonormality. Thus the determinant line has the same Chern integral.

For clarity, $c(P)$ is an integer. Take a frame on the cylinder $0\le x_1\le1$ periodic in $x_2$. To construct it, transport first around the initial circle and then along each horizontal interval using the unitary evolution with generator $[\dot P,P]$. It intertwines the projections by $[[\dot P,P],P]=\dot P$. Around the initial circle the transported frame on the covering line satisfies $F(u+1)=F(u)V$ for a constant unitary $V$. Right multiplication by $\exp(-uK)$ for a skew-Hermitian logarithm $K$ of $V$ makes it periodic. After horizontal transport the two end frames differ on the right by a periodic unitary $W(x_2)$. Integration of (6) gives the winding of $\det W$ by the logarithmic derivative formula.

Consequently $c$ is constant under smooth deformations by continuity. Complex conjugation negates it, and direct sums add it. For a nonorthogonal idempotent of constant rank we apply this to the orthogonal projection onto its range; local independent columns and orthonormalization show that this projection varies smoothly. These arguments also apply with either coordinate reversed, with the corresponding sign change for orientation.
