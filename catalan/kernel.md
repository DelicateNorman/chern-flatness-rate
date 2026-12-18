# The two strip comparisons

We use harmonic measure twice. On $0<\operatorname{Re}z<\pi/2$, starting at $\alpha\in(0,\pi/2)$, the density on the right boundary at height $v$ is
$$
             K_\alpha(v)=\frac{\sin(2\alpha)}
                  {\pi(\cosh(2v)+\cos(2\alpha))}.              \tag{2}
$$
Indeed $e^{2iz}$ maps the strip to the upper half-plane and this boundary to $-e^{-2v}$. Use the Poisson density there. The substitution
$$
        \theta=\arctan(\tan\alpha\,\tanh v)
$$
gives $K_\alpha(v)\,dv=d\theta/\pi$ for $-\alpha<\theta<\alpha$. In particular the mass is $2\alpha/\pi$.

A nonnegative superharmonic function dominates the integral of its lower boundary limits with this measure; the other boundary can be omitted. To see this, map the starting point to the center of a disk, use the circular mean inequality on concentric subdisks and then Fatou's lemma. The two strip ends have zero boundary measure. This permits logarithmic infinities from zeros of holomorphic functions.

On the horizontal strip $|y|<1$, in coordinates $p+iy$ starting at zero, the combined density on the two sides in $p$ is
$$
            \frac1{2\cosh(\pi p/2)}
$$
by scaling and rotation in (2). The first absolute moment is
$$
       \int_0^\infty\frac{p\,dp}{\cosh(\pi p/2)}
                   =\frac{8G}{\pi^2}=:C_* .                  \tag{3}
$$
For the integral expand the reciprocal hyperbolic cosine into twice the alternating series of odd exponentials. Absolute integrals with weight $p$ are summable.

The constants satisfy $4\pi/C_*=8\gamma$. The same $G$ will enter a different integral on the construction side.
