# Checks for the sharper estimates

[Proof](proof.pdf) · [Run instructions](README.md) · [Output](check_output.txt)

## The obstruction

As a second derivation of (5), test the averaged Hessian against any real pair of directions $e_1,e_2$ of determinant one. The imaginary part of their complex Gram pairing is still $\pi$ in absolute value for each line. By Cauchy–Schwarz the sum of the two real directional Gram norms squared is therefore at least $2\pi$ per line. Including the factor 4 and both lines, the sum of the two second derivatives is at least $16\pi$. Minimizing over such pairs for a positive definite two-by-two matrix gives twice the square root of its determinant, by diagonalizing and balancing the two eigenvalues. This agrees with the determinant estimate.

A second check on the square constant: the Fourier transform of the combined hitting density at height zero for the strip of half-width one is $1/\cosh \xi$ in angular frequency. Indeed the bounded harmonic extension of $e^{i\xi p}$ prescribed on both sides is $e^{i\xi p}\cosh(\xi Y)/\cosh \xi$. Inverting with the Fourier transform of the hyperbolic secant gives the density in (3). The endpoint maximizers must be included when verifying the sign of the partial Legendre Laplacian. Ignoring them and solving the interior equation on the whole strip would not give a proof. For the inverse construction the first derivative of the harmonic convolution approaches both endpoint slopes without attaining them at finite $p$.

For the last page, $\gamma>2$ implies $\sqrt k e^{-8\gamma k-12}<10^{-10}$ for every positive integer $k$ by monotonicity. The constant $440 e^{-12}$ is below $1/192$. No rate transfer from a flat model back to the oscillator is assumed.

## Strip certificates

[integrals.py](integrals.py) uses 50-digit numerical quadrature. It checks the two-strip constant relation, the mass and conditional mean at three angles, and the continuous potential $H(\cosh u)$ using the substitution $t=\cosh a$. The resulting measure has density $2\operatorname{arcosh}(\sinh a)/\pi^2$. The integral is split at the logarithmic singularity. Finite cutoffs and high precision here are diagnostics, not a proof of the analytic identities. The proof passes the boundary using analytic derivatives and fixes the integration constant on the other side of the cut. A change to that constant could invalidate the strip comparison.

[finite.py](finite.py) tests a separate 271-zero product of the form on p. 15 with $L=10000$, $\rho=3/500$, $T=4G/\pi$ and $a_j=\operatorname{arsinh}1+0.03(j+1/2)$ for $0\le j<271$. It rounds up midpoint masses in the $a$ coordinate with the multiplier $\lambda=\pi^2/(4T^2)$. The count is not a theorem about convergence. Instead, on all 272 intervals up to 10 it checks $P(u)-\lambda u>0.005$ by verified tangents, and beyond 10 by $\rho\cosh u$ and its derivative. Thus (8) holds with $A=\lambda T-B+0.005$, $d=\lambda$, and it certifies a rate above 2.10. This check is independent of the 46-zero example. The analytic approximation on pp. 13–14 uses a quadratic tail in place of $\rho\cosh$ and reaches the supremum in the limit.

## Pair certificate

[discover.py](discover.py) is an optional linear-program search on a finite grid, not used for verification. It chooses nonnegative weights at a normalized center value of one. Auxiliary nondecreasing variables below the sampled potential provide lower bounds for its **grid** suffix minima, so it can maximize a lower estimate for all sampled pair sums. It then scales and rounds. Discretizing the singularities, restricting the grid and any numerical optimization errors are immaterial to the proof, which uses only the archived [integer weights](weights.txt).

[pair.py](pair.py) verifies convex lower tangents with 160-bit ball arithmetic. [cells.py](cells.py) instead bounds the decreasing log-coth terms separately using 96-bit outward integer tables. Its suffix scan covers 2,300,029,999 ordered cell pairs (including boundary contacts) without explicitly enumerating them. The two programs use different formulas for the kernel and separate encodings of the prescribed pole locations. The reported center estimates use an upper bound; using a lower bound would be unsafe for both rates. The Gaussian in (10) is retained for summability.

[reject.py](reject.py) removes one term at a time, keeping the other weights unchanged and renormalizing the center. The three altered lists all pass the **center upper** check. They fail the pair check respectively at $(509/500,491/500)$, $(31/10,0)$ and $(11/2,0)$. The last control tests the region beyond the finite grid. It omits the hyperbolic cosine tail, which cannot be justified from a bounded-interval result alone.

The strip optimum does not bound all pair certificates. Conversely, the explicit pair construction proves a lower rate bound but does not optimize this broader family or the unrestricted band problem.
