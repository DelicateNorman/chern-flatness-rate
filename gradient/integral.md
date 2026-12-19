# 8. The area budget

By (8) the Hessian is positive definite inside the diamond or, in general, the open polygon $h(v)<R$. The gradient is injective there by integrating the positive directional second derivative between any two distinct points. The change-of-variables formula and (5) give
$$
 \begin{aligned}
  64\pi^2 c^2\int_{h(v)<R}(1-e^{4\pi(h(v)-R)})\,d^2v
    &\le\int_{h(v)<R}\det D^2g(v)\,d^2v\\
    &\le(4\pi k)^2 |S| .
 \end{aligned}                                                \tag{9}
$$
One may exhaust by smaller open polygons. No simplicity or differentiability at the rim is used.

The sublevel area of $h$ at $t>0$ is $t^2 |S^\circ|$. Dividing the integral on the left by $|S^\circ|$ gives
$$
 \begin{aligned}
  I(R)&=2\int_0^R t(1-e^{4\pi(t-R)})\,dt\\
      &=R^2-\frac{R}{2\pi}+\frac{1-e^{-4\pi R}}{8\pi^2}\\
      &=\left(R-\frac1{4\pi}\right)^2+
                                \frac{1-2e^{-4\pi R}}{16\pi^2}.
 \end{aligned}
$$
In particular
$$
       I(R)\le\frac{k^2}{4c^2}\frac{|S|}{|S^\circ|}.
$$
For $4\pi R\ge1$ the last term of the square completion is positive, so
$$
          4\pi R\le 1+\frac{2\pi k}{|c|}
                             \sqrt{\frac{|S|}{|S^\circ|}} .
$$
For $4\pi R<1$ this is immediate. Recalling $4\pi R=\log((1+4\varepsilon^2)/(4\varepsilon))$ proves (2). $\square$
