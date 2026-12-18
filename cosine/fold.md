# Range one and arbitrary upper rank

For clarity, folding preserves the **actual** maximum error. Write $H(x)=\sum_d H_d e^{2\pi i d\cdot x}$, now with vector momentum. For $a,b\in\mathcal J=\{0,\ldots,m-1\}^2$ take the blocks
$$
 K_{ab}(X)=\sum_{j\in\mathbb Z^2}H_{b-a+mj}e^{2\pi i j\cdot X}.
$$
This matrix is Hermitian of size $m^4$. If any $|j_i|\ge2$, then $|b_i-a_i+mj_i|\ge m+1$, outside the support. Thus the coordinate range is at most one.

Put $x_c=(X+c)/m$, $c\in\mathcal J$. The unitary $W_{ac}=m^{-1}e^{2\pi i a\cdot x_c}$, acting trivially on the original orbitals, satisfies
$$
                     W^*KW=\bigoplus_c H(x_c).
$$
Indeed at fixed $a$, $b-a+mj$ runs once over all displacements, and $mj\cdot x_c=j\cdot X$ modulo one. The branches together cover the original torus once. Therefore the upper rank is $m^2$ and the maximum error equals $d_m$.

Use local frames on the branches and transform the direct sum frame by $W$. The extra trace connection term from $W^*\partial_iW$ is constant, since each diagonal block is $2\pi i(m-1)/(2m)$ times the identity and each branch has rank one. Its curl vanishes. The trace curvature is thus the sum of the original densities at $x_c$ divided by $m^2$ by the chain rule. Integration gives Chern number one, even though the individual branches need not be periodic.

For large $k$, set $m=\lfloor\sqrt{k}\rfloor$ and append $k-m^2$ constant upper orbitals. They change neither the Chern number nor the maximum error, so $\delta_k=d_m$. Since $m^2/k\to1$, (6) and the matching upper estimate prove the theorem.
