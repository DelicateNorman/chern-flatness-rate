# Independent checks and limits

[Proof](proof.pdf) · [Commands](README.md) · [Output](check_output.txt)

## Complex growth

The rounded matrix in (4)–(5) is formed with the analytic binomial branch, not by orthogonalizing at complex momentum. In (7) the second factor is the **transpose** line. Hermitian conjugation at a complex argument would break holomorphicity. On the real torus the two line indices have opposite signs; using only the sum of their signed curvatures would give no bound. Each absolute integral contributes separately.

An independent real-slice factor check uses $E=E^*=E^2$ of rank one on the real torus. In the holomorphic expansion at $x+i h e_j$ the linear term is $ih E_j$ and the quadratic term is $-h^2 E_{jj}/2$. Since $\operatorname{tr}(E E_{jj})=-\operatorname{tr}(E_j^2)$ on the real slice, the squared Frobenius norm is $1+2h^2\|E_j\|_F^2+O(h^3)$. Thus
$$
 \Delta_v g(0)=4\int\sum_j\|E_j\|_F^2
       \ge16\pi
$$
for index one, using the two equal off-diagonal contributions to each derivative norm. The tube argument is needed to propagate the bound to nonzero $v$.

[curvature.py](curvature.py) tests this identity and the shifted growth on a two-band model with Pauli vector $(\sin a,\sin b,M+\cos a+\cos b)$, $a=2\pi x_1$, $b=2\pi x_2$. See [Qi, Wu and Zhang, Eq. (7)](https://arxiv.org/abs/cond-mat/0505308v4) for the related lattice model, up to conventions. The upper line has degree one at $M=-1$ by the unique positive north-pole preimage, and zero at $M=-3$ by the hemisphere test. The numerical check uses the degree integral, the energy of the normalized Pauli vector and finite differences of the complex norm with two step sizes, on a 96 by 96 grid. At shift $(0.01,-0.007)$ only the degree-one example exceeds $16\pi$. This is a diagnostic; no finite mesh proves the growth inequality.

## The construction

[contour.py](contour.py) verifies the quartic contour identity symbolically and compares the real-line and shifted ambiguity integrals at 176 bits, with three choices for each of $m=2,3,4$. They include equality at $|p|=m$ and a shift by $1/m$. The common normalization integral is on the real line. For $|x|\ge6$ and these $m$, the absolute integrands without normalization are bounded by $\exp(-\pi x^4/12)$ on either contour, using $p\ge m$ on the shifted one. The tangent slope of $\pi x^4/12$ at 6 exceeds one, giving a two-tail bound $2\exp(-\pi 6^4/12)<10^{-90}$ included before division. The printed digits are for comparison. Formula (9) and summation of the shifted tails, not these finite enclosures, prove the asymptotic bound.

[spectrum.py](spectrum.py) takes a second route without using the ambiguity formula. It samples $v$ directly with translates $-5$ through $5$, numerical real normalization and two different Fourier grids (48 and 67), then truncates $vv^*$. It checks the folded spectrum against the union of branch spectra at four momenta for each size. The coarse matrix is built by residue and cell displacement, without using its known diagonalization. On 8 and 13 point grids per direction the script evaluates the two-cluster error and determinant link index before and after folding, following [Fukui, Hatsugai and Suzuki, Eq. (16)](https://arxiv.org/abs/cond-mat/0503172v2). The tests check overlap determinants and plaquette arguments. Exchanging axes retains flatness but must give the wrong Chern sign. Reported errors are sample maxima, not continuum bounds.

Independent folding check: translation by one period of the first coarse momentum permutes the $m$ sheets of each of the $m$ second-momentum branches. Only the last sheet in each first-momentum cycle picks up the old gluing phase. For the original $v$ the product of these phases is $\prod_{b=0}^{m-1}\exp(2\pi i(X_2+b)/m)$, of winding one. The permutation signs are constant. The second coarse coordinate has only a constant permutation; the Fourier factors in the folding matrix also transform by the same column relabeling, since the cell labels are integers. Gap-preserving interpolation then gives the same winding for the truncated Hamiltonian.

## Photon bound

The proof starts from the two gauges of the earlier note, verified there also by a direct Fourier transform. In forming $T$ the largest-coordinate assignment charges each omitted mode once. The binomial derivative bound does not assume that the derivative commutes with the matrix. The constant checks in **contour.py** use rational or ball comparisons; $s\sqrt k$ is maximal under the assumed exponential envelope at $k=1$ by monotonicity.

A second check on the derivative step uses a real-slice eigenbasis of $T$. There the spectral rounding function has divided differences zero within either cluster, and across the clusters absolute value at most $\sqrt2$ since $|2\lambda-1|\ge1/\sqrt2$. For the derivative of $P-T$, on same-cluster entries differentiate $D=T^2-T$ to get the multiplier $\lambda_i+\lambda_j-1$, of absolute value at least $1/\sqrt2$. On cross-cluster entries the difference between the rounding divided difference and one is at most $4\sqrt2\|D\|_\infty$ by the two scalar rounding errors. The derivative formula follows directly by differentiating $P^2=P$ on diagonal blocks and $PT=TP$ on off-diagonal blocks. This independently bounds the integrated Frobenius derivative error by $\sqrt2\|\partial_iD\|_2+4\sqrt2\|D\|_\infty\|\partial_iT\|_2$. It is adequate for preserving the integer under the assumed exponentially small loss, though the main argument has a dimension-free derivative error estimate.

The memory estimate is a necessary condition. The existence of almost flat Bloch models does not imply the existence of pulses of the same quality. Neither spectral rate limit in the question is determined here.
