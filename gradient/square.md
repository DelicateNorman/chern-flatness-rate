# 9. Consequences for hopping range

For square support $S=[-1,1]^2$ the polar is $|v_1|+|v_2|\le1$, so $|S|=4$ and $|S^\circ|=2$. Equation (2) gives
$$
             \varepsilon\ \ge\
 \frac{1+4\varepsilon^2}{4e}
       \exp\left(-2\sqrt2\,\pi\,\frac{\min(k,N-k)}{|c|}\right).
$$
Taking $|c|=1$ and using $\min(k,N-k)\le k$ proves (1), uniformly before the infimum over $N$. The bound holds also with the empty-class convention.

For rectangular support with positive half widths $d_1,d_2$, the same formula holds with $2\sqrt2\,\pi$ replaced by $2\sqrt2\,\pi d_1d_2$. For hoppings to just the four axial neighbors and within the cell the support polygon is the diamond. The polar is the square and the coefficient is $\sqrt2\,\pi$. No symmetry of the Hamiltonian beyond Hermiticity on the real torus was required.

**Check on scaling.** For a fixed support change by a nonsingular integer matrix $J$ on frequencies, the support area multiplies by $|\det J|$, and the polar area by its inverse. Composing momenta with $J^{\mathsf T}$ multiplies $c$ by $\det J$. Thus (2) gives the same estimate for the pulled-back problem. This change of variables is different from regrouping cells, which multiplies the rank instead.

The argument also allows $S$ to be any centrally symmetric convex body about zero, by the same support-function proof. A support confined to a line cannot have $c\ne0$: its two real derivatives are linearly dependent, and the same is true of the spectral projection derivatives.
