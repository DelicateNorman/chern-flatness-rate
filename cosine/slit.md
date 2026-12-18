# Converting localization to a rate

Likewise $|\widehat f|\le\sqrt E$ off a closed interval $J$ of length $m$ and $\|\widehat f\|_\infty\ge1/(2\sqrt m)$. Translate and modulate to center $I,J$ at zero; the modulus estimates just translate. Put
$$
              H(z)=\int_I f(x)e^{-2\pi i xz}\,dx .
$$
Then $|H(z)|\le\sqrt m\,e^{\pi m|\operatorname{Im}z|}$. On the real line $H$ approximates $\widehat f$ within $4m\sqrt E$, so
$$
 \sup_{\mathbb R}|H|\ge\frac1{4\sqrt m},\qquad
 \sup_{|t|\ge m/2,\ t\in\mathbb R}|H(t)|\le5m\sqrt E,
$$
using continuity at the two endpoints and $E<1/(400m^3)$.

For $|\operatorname{Re}z|\le\pi/2$, consider
$$
      H\big((m/2)\sin z\big)\exp\big(-(\pi m^2/2)\cos z\big).
$$
This is bounded by $\sqrt m$ since $|\operatorname{Im}\sin z|\le\operatorname{Re}\cos z$. On the vertical edges the sine is real of magnitude at least one and the exponential has modulus one. The edge bound $5m\sqrt E$ holds throughout by the maximum principle. For instance multiply by $\exp(-\eta\cos(z/2))$ for $\eta>0$, exhaust by rectangles using uniform decay at the horizontal ends, and let $\eta\downarrow0$.

Taking real $z$ covers the missing interval and shows
$$
             \frac1{4\sqrt m}\le5m\sqrt E\,e^{\pi m^2/2}.
$$
Squaring proves the proposition. This argument uses the supremum over **all** lattice shifts and does not assume a fixed shape or parity for $f$.
