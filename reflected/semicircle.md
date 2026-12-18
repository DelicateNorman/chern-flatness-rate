# Semicircle tests

Let $U_j$ be the Chebyshev polynomial of the second kind. On $|x|<1$,
$$
 |\partial|\left[\sqrt{(1-x^2)_+}\,U_j(x)\right]=(j+1)U_j(x). \tag{7}
$$
Indeed the real-line Hilbert transform with kernel $1/(\pi x)$ of the function in brackets is $T_{j+1}(x)$ in this interval, with $T_{j+1}$ of the first kind. For $j=0$ use the real part of $z-\sqrt{z^2-1}$ from above, obtained by substituting $y=\cos\theta$ in the Cauchy integral and taking the branch asymptotic to $z$. The $j=1$ case follows by moving $2y$ through the kernel and subtracting one. Then use $U_{j+1}=2xU_j-U_{j-1}$, since $\int_{-1}^1\sqrt{1-y^2}U_j(y)\,dy=0$ for $j\ge1$. Differentiation proves (7). Compare [Dyda, Kuznetsov and Kwaśnicki, Theorem 3](https://arxiv.org/abs/1509.08529v1).

These functions belong to $H^{1/2}(\mathbb R)$: for a square root at an endpoint the interior squared difference quotient is $1/(\sqrt x+\sqrt y)^2$ in distances to the endpoint, locally integrable on the quadrant. The exterior integral has only the inverse distance weight against the square of the function.

For the rest of the proof use the real Hilbert space of $H^{1/2}(\mathbb R)$ functions vanishing outside $I$. Smooth functions supported strictly inside are dense: first dilate the support toward the origin then mollify. This works in the full line norm and preserves nonnegativity if needed. From (5) and (7) the function $\beta(x)=\sqrt{(T^2-x^2)_+}$ satisfies $D\beta\ge1$ inside $I$. Such interior identities against smooth compact tests extend by density whenever the asserted right side defines a continuous functional.
