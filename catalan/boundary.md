# Passing the cut

For $0\le w<\sqrt2$, differentiation under the integral and $r=t^2$ give $H'(w)=D(w^2)$. For the boundary values above $\sqrt2$, integrate the analytic logarithm $\log(t+z)-\log(t-z)$ against the same density in the upper half-plane, with principal logarithms. Its complex derivative is $D(z^2)$ by the same substitution. On compact positive real intervals the real part of the logarithmic integral tends to $H(w)$ as $z=w+i\eta$ approaches the axis. This follows by the local integrable logarithmic bound and the uniform tail estimate.

By (13), $D((w+i\eta)^2)$ is bounded up to the cut on such intervals, including its endpoint. For $w>\sqrt2$ its limiting real part is $1/\sqrt{w^2-1}$, since the boundary real part of $\arcsin$ above one is $\pi/2$. Integrate the derivative along horizontal segments and pass to the limit. This gives the derivative of $H$ above the cut without differentiating a singular real kernel there.

It remains to check the constants. From zero to one substitute $w=\cos\theta$:
$$
       H(1)=\frac2\pi\int_0^{\pi/2}
                 \operatorname{arsinh}(\sin\theta)\,d\theta
            =\frac{2G}{\pi}.
$$
For the last integral put a parameter $a$ in front of $\sin\theta$. The derivative with respect to $a$ is $\arctan(a)/a$ by substitution of $\cos\theta$. Integration over $[0,1]$ yields $G$ by series.

From one to $\sqrt2$ set $\sqrt{w^2-1}=\sin\theta$. Integration by parts gives
$$
 H(\sqrt2)-H(1)=\frac2\pi\int_0^{\pi/2}
       \theta\,d\operatorname{arsinh}(\sin\theta)
       =\operatorname{arsinh}1-2G/\pi.
$$
Hence $H(\sqrt2)=\operatorname{arcosh}\sqrt2$. Below that point on $(1,\sqrt2)$, (13) gives $H'(w)<1/\sqrt{w^2-1}$. Above it the derivatives agree. This proves (12).
