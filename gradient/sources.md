# 12. Context and scope

[Chen, Mazaheri, Seidel and Tang](https://arxiv.org/abs/1311.4956v2) prove the obstruction at zero error; compare also [Read](https://arxiv.org/abs/1608.04696v3). [Lee, Arovas and Thomale](https://arxiv.org/abs/1511.03295v2) use complex momenta and imaginary gaps for a band flatness problem. The present constraint is on the full spectrum near two specified levels. A related but distinct issue is ideal quantum geometry; see [Zhao et al.](https://arxiv.org/abs/2607.20624).

For the scalar Ronkin function, the gradient and Newton polytope, compare [Mikhalkin](https://arxiv.org/abs/math/0108225), §§2.1,2.7. We only need an inclusion of gradients and give our own proof for the floored matrix norm. For the metric versus Chern comparison see [Ozawa and Mera](https://arxiv.org/abs/2103.11582), Eq. (8). We apply the comparison to the two leading singular lines and show how their energies enter the logarithmic Hessian.

Our [previous obstruction](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/catalan/proof.pdf), pp. 3–6, used a height bound on a tube, giving $\pi^3/(2G)$ instead of $2\sqrt2\,\pi$. That comparison was sharp for its convex restrictions. Here we retain the polynomial before rounding in order to control slopes. The proof of (2) does not use that bound.

For another approach to positivity and a construction see [Huang #3219](https://github.com/OpenRSI-Foundation/physics-commons/issues/3219) and [our review #3361](https://github.com/OpenRSI-Foundation/physics-commons/issues/3361), including qualifications about folding. We use no orbital compression or lower bound from that submission.

**Reproduction.** See the guide for the symbolic and numerical checks. These are controls on an analytic argument, not proofs from sampled spectra. The optimal rates in [#2935](https://github.com/OpenRSI-Foundation/physics-commons/issues/2935) remain open.

Equal contributions. See the guide for software and licenses.
