# Certifying the degree

Subdivide each chart into an $m\times m$ grid with positive orientation. Define $W$ by summing absolute input coefficients, multiplying row three by 3, and counting each mode once for every angle in which it is nonconstant. Since each angle has chart speed at most two, the physical vector anywhere in a cell differs from each vertex there by at most $2W/(Nm)$. Require this less than $\sqrt{24}$.

Interpolate physical vertex values linearly on the two oriented triangles per cell, splitting along the increasing diagonal. The charts match at boundaries. By convexity the same estimate holds for the interpolant, so the straight homotopy to it avoids zero. Transforming the third coordinate by a positive scaling preserves degree. Vertex vectors in these unweighted coordinates can each be scaled by positive denominators for the ray test.

For an ordered triangle $A,B,C$, count its intersections with the positive ray of a supplied integer vector $r$. Reject rays lying in any independent edge pair's span, or parallel to a repeated direction. With $T=\det(A,B,C)\ne0$, an interior hit occurs exactly when
$$
 r\cdot(B\times C),\quad r\cdot(C\times A),\quad r\cdot(A\times B)
$$
all have the strict sign of $T$, by Cramer's rule. Its orientation is that sign since $A\cdot((B-A)\times(C-A))=T$. For $T=0$ the excluded spans already rule out a hit. Sum the signs and require $+1$.

Only finitely many proper subspaces are excluded, so a generic integer ray works. Rational inputs in the scaled coordinates are dense, and the strict shell and degree are stable under small uniform perturbations. Any improvement therefore has a finite certificate in principle, ignoring implementation resource limits. This is not a termination argument for a search in the negative case.
