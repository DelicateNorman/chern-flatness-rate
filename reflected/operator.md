# Strip kernels

For smooth tests the multiplier in (3) has the formulas
$$
 \begin{aligned}
 Df(x)&=\frac2\pi f(x)+\operatorname{pv}\int (f(x)-f(y))K(x-y)\,dy,
          & K(t)&=\frac{1}{\pi\sinh^2 t},\\
 Df&=|\partial| f+J*f,
          & J(t)&=\frac1\pi(t^{-2}-\sinh^{-2}t).
 \end{aligned}                                                \tag{5}
$$
Here $|\partial|$ has multiplier $|\xi|$. Indeed, the harmonic extension to $0<y<\pi/2$ with zero top data and prescribed bottom data has bottom-data convolution kernel
$$
               \frac{\sin(2y)}{\pi(\cosh(2x)-\cos(2y))}
$$
by mapping the strip to the upper half-plane. Its mass is $1-2y/\pi$. Taking the negative inward derivative at zero gives the first formula (symmetrize to cancel the linear term). Solving the Fourier mode equation gives the stated multiplier. The half-plane calculation replaces $K$ by $1/(\pi t^2)$ with zero mass term. Since $J\ge0$ and $\int J=2/\pi$ by integration, the second formula follows.

The inverse is convolution with the positive kernel
$$
          R(t)=\frac1\pi\log\coth(|t|/2)\in L^1\cap L^2.        \tag{6}
$$
For example expand the logarithm as twice the sum of $e^{-j|t|}/j$ over positive odd $j$. The transform is $(4/\pi)\sum_{j>0,\ j\ {\rm odd}}(j^2+\xi^2)^{-1}=\tanh(\pi\xi/2)/\xi$ by the partial fraction expansion for $\coth$ with the even indices subtracted. Equivalently use the sine series for the strip mixed boundary problem. The multiplier and its reciprocal are smooth with polynomially bounded derivatives, so inversion also holds distributionally with tempered data. For bounded inputs convolution with $R$ is literal, by integrability and duality with test functions.
