# A potential with a linear tail

For $w\ge0$, $t\ge\sqrt2$ put
$$
  K(w,t)=\log\left|\frac{t+w}{t-w}\right|,\qquad
  \rho(t)=\frac2{\pi^2}\,
          \frac{\operatorname{arcosh}\sqrt{t^2-1}}{\sqrt{t^2-1}},
 \quad H(w)=\int_{\sqrt2}^\infty K(w,t)\rho(t)\,dt .
$$
The kernel is nonnegative. The integral is continuous: the density is locally bounded, the singularity is logarithmic, and the tail for bounded $w$ is $O((\log t)/t^2)$ in the integrand. We claim
$$
 H(1)=\frac{2G}{\pi},\quad
 H(w)\ge\operatorname{arcosh}w\ (w\ge1),\quad
 H(w)=\operatorname{arcosh}w\ (w\ge\sqrt2).                   \tag{12}
$$

To evaluate the derivative, set
$$
       D(s)=\int_2^\infty\frac{\rho(\sqrt r)}{r-s}\,dr
            =\frac2\pi\int_0^1\frac{du}{\sqrt{1+(1-s)u^2}}
            =\frac2\pi\frac{\arcsin\sqrt{s-1}}{\sqrt{s-1}}.    \tag{13}
$$
For the middle equality first take real $s<2$. Use
$$
 \frac1{\sqrt{a-s}}=\frac1\pi\int_a^\infty
                 \frac{dr}{(r-s)\sqrt{r-a}},\qquad a=1+u^{-2},
$$
by elementary substitution. Extract $1/u$ from the middle integrand of (13). Interchanging positive integrals leaves
$$
 \int_{1/\sqrt{r-1}}^1\frac{du}{\sqrt{(r-1)u^2-1}}
         =\frac{\operatorname{arcosh}\sqrt{r-1}}{\sqrt{r-1}} .
$$
This verifies the density including its prefactor. The identities continue analytically off $[2,\infty)$, using the branch specified by the middle integral, with a removable value at one.
