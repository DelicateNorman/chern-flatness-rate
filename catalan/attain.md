# Approaching the strip optimum

Use (14) in the finite product
$$
 f(z)=\exp\big(LP(1)-L\delta z^2\big)
       \prod_j\left(\frac{t_j-\cosh z}{t_j+\cosh z}\right)^{n_j}.
$$
It is real on the real axis and even. Each factor inside the power is analytic and bounded in modulus by one in the strip since $\operatorname{Re}\cosh z>0$. Its value at zero is positive, and the normalization makes $f(0)=1$. Thus
$$
 \begin{aligned}
 L^{-1}\log|f(z)|&\le\lambda T/2+\epsilon+\delta\pi^2/4,\\
 L^{-1}\log|f(u)|&=P(1)-\delta u^2-P(\cosh u)\\
        &\le -\lambda T/2+2\epsilon-\lambda(|u|-T).
 \end{aligned}
$$
This is (8) with $d=\lambda$, $A=\lambda T/2-2\epsilon$, $B=\lambda T/2+\epsilon+\delta\pi^2/4$ for sufficiently small parameters. Since $\pi^2/(2T)=2\lambda T$, both terms in (9) tend to $\lambda T=\gamma$ as $\epsilon,\delta\downarrow0$. This proves the claimed supremum of the certificate rates, and the intermediate band bound $\liminf_k k^{-1}\log(1/\varepsilon_k)\ge\gamma$. The next three pages prove the stronger lower endpoint of (1).

The centers of individual zeros need not be placed on a lattice. Neither the finite quadrature nor the strip comparison invokes a density hypothesis on the orbitals of a general Hamiltonian. We have not shown that all such Hamiltonians can be obtained from (10).
