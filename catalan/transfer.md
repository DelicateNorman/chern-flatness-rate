# From a certificate to energy bands

For $|q|\ge m$ we have $|x-q/2|+|x+q/2|\ge |q|$. By (8) the sum of the two real linear costs is then at least $2A+(2Td/m)(|q|-m)\ge0$. Rounding the power up only helps. Integrating the Gaussian factor gives
$$
 |J_m(p,q)|\le C_\eta e^{-2A m^2-2Td m(|q|-m)-\eta q^2/2}.
$$
For $|p|\ge m$ fix $0<h<\pi/(4T)$ and shift $x$ by $-i\,\operatorname{sgn}(p)hm$. The strip bound and Gaussian kill the two ends. Since $L\lceil m^2/L\rceil\le m^2+L$, this gives
$$
 |J_m(p,q)|\le C_{\eta,h}
     e^{-(2\pi h-2B-2\eta h^2)m^2-2\pi hm(|p|-m)-\eta q^2/2}.
$$
The constants may depend on the certificate. For each $0<r'<r$ choose $h$ sufficiently close to its upper endpoint and then $\eta$ small enough. Both bounds have rate at least $r'$.

The construction on pp. 8–10 of the original note now applies with $w_m$ instead of the quartic window. In detail, summing over $|p|\ge m$ uses a geometric series and the Gaussian in $q$; in $|p|<m$, $|q|\ge m$ there are at most $2m+1$ first indices. These estimates are uniform in fractional shifts. Thus the trace defect and operator error after the square cutoff are both $O(m e^{-r'm^2})$. The vector still has the same winding by its defining sum. Cell folding gives upper rank $m^2$, range one and index one. Padding to $k$ with $m=\lfloor\sqrt k\rfloor$ gives the liminf bound $r'$, hence $r$.

Neither limit requires a cutoff-independent choice of $h$ or $\eta$ as $r'\uparrow r$: first take the rank limit for each fixed $r'$.
