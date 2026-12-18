# Folding into a larger cell

Write $H_m(x)=\sum_d H_d e^{2\pi i d\cdot x}$ with both components of $d$ between $-m$ and $m$. Let $\mathcal J=\{0,\ldots,m-1\}^2$. For $a,b\in\mathcal J$ use the blocks
$$
              G_{ab}(X)=\sum_{j\in\mathbb Z^2}
                           H_{b-a+mj}e^{2\pi i j\cdot X}.
$$
This is Hermitian. A component $|j_i|\ge2$ would give $|b_i-a_i+mj_i|\ge m+1$, so the new range is one. Define $x_c=(X+c)/m$ for $c\in\mathcal J$. The scalar block unitary with entries
$$
               W_{ac}(X)=m^{-1}e^{2\pi i a\cdot x_c}
$$
diagonalizes the cell structure: $GW=W\bigoplus_c H_m(x_c)$, with the identity on original orbitals understood. Indeed $b-a+mj=d$ runs once through the old displacements at fixed $a$, and $mj\cdot x_c=j\cdot X\bmod1$. Thus the same spectral error applies with upper rank $m^2$.

For the upper projection use local unit frames of the old lines on the branches $x_c$, combine by direct sum and multiply by $W$. In the trace connection of (6) the extra term for direction $i$ uses the diagonal blocks of $W^*\partial_i W$. Each equals the identity times $2\pi i(m-1)/(2m)$, by averaging $a_i/m$. Hence this term is constant and drops out of the curl. The new curvature density is therefore $m^{-2}$ times the sum of the old densities at $x_c$. Integrating covers the old torus once and yields $c=1$. This local calculation avoids assuming that the individual branches or $W$ are periodic.

This proves (2) and completes the two bounds. Rank multiplication under folding does **not** multiply the Chern integral.
