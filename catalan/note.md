# Consequence and context

**Photon application.** Equation (7) also sharpens the memory obstruction in the [original note, pp. 11–14](https://github.com/DelicateNorman/chern-flatness-rate/blob/76a154c89ce28515cf820d9bfb68acff0683ef8c/proof.pdf), which uses the [row frame from #2902](https://github.com/DelicateNorman/dense-square-photon-cost/blob/102116fb571184f5285704d3873da68bb35bbb68/obstruction/proof.pdf). With its notation for the minimum photon cost at reference dimension $n+k$,
$$
              m_{n+k}(n)-(\pi n/6-1/2)\ge e^{-16\gamma k-24}.
$$
Indeed if the square root $s$ of the excess of a feasible probe were less than $e^{-8\gamma k-12}$, then $s\sqrt k<10^{-10}$ for $k\ge1$. This last inequality is all that is needed in the rounding and integer-stability estimates there. They give a range-one model of error at most $440s$. But $440e^{-12}<1/192$, contradicting (7). Hence an excess $O(n^{-1/2})$ requires
$$
                  k\ge\frac{\log n}{32\gamma}-O(1).
$$
This implication uses no conversion in the reverse direction.

**References.** The tube rounding, folded model and prior literature are in the [base paper](https://github.com/DelicateNorman/chern-flatness-rate/tree/76a154c89ce28515cf820d9bfb68acff0683ef8c). For partial Legendre transformations see [Guan and Phong](https://arxiv.org/abs/1010.2111v1) and [Liu](https://arxiv.org/abs/2007.11297v1). For a related normalized strip density in the Stein–Hirschman inequality see [Sutter, Berta and Tomamichel, Theorem 3.1](https://arxiv.org/abs/1604.03023v3). Our comparisons use the strip Poisson formula directly.

We have not determined whether the two rate limits coincide. In particular the two sharp auxiliary comparisons do not imply sharpness for the Hamiltonian problem.
