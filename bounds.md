# Bounds and interpretation

**Theorem.** Put $\gamma=7\pi/12$. For all $k\ge1$,
$$
 \varepsilon_k\ \ge\
 \frac{\exp(-16\sqrt2\, k)}{12\cdot 4^{\pi/\sqrt2}}.            \tag{1}
$$
For all sufficiently large integers $m$,
$$
               \varepsilon_{m^2}\le C m e^{-\gamma m^2}       \tag{2}
$$
with an absolute constant $C$. Adding constant upper orbitals preserves the error and Chern number. Using $m=\lfloor\sqrt k\rfloor$, we obtain
$$
 \frac{7\pi}{12}\le\liminf_k\frac{\log(1/\varepsilon_k)}{k}
 \le\limsup_k\frac{\log(1/\varepsilon_k)}{k}\le16\sqrt2 .
$$
The lower bound (1) does not limit the number of lower orbitals. The construction for (2) uses $m^4$ orbitals before padding.

**Two arguments.** A matrix that is close to a projection remains approximately idempotent over a tube of complex momenta. Rounding it there produces a holomorphic projection in the algebraic sense. Its determinant line forces a growth bound, which limits the width of the tube.

For the construction, a family of twisted wavefunctions gives a nearly normalized Bloch vector. We bound its outer product's hopping tails with a quartic pulse. Grouping $m^2$ cells turns a rank-one, range-$m$ example into a rank-$m^2$, range-one example without multiplying the total Chern number.

**Application.** The same estimate gives a quantitative version of the obstruction for [Physics Commons #2902](https://github.com/OpenRSI-Foundation/physics-commons/issues/2902). Any probe attaining photon excess $O(n^{-1/2})$ needs at least logarithmically many additional reference dimensions. The last pages give the precise reduction; the Chern-band question and its bounds are independent of that application.
