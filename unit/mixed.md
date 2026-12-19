# Eliminating the mixed sine

At $u=v=0$ the squared lengths are $24+w\pm2g_0$ with
$$
 g_0=\bar A\cdot\bar B+ez,\qquad w=e^2-\Delta.
$$
Thus $2|g_0|\le w\le1$. To control $e$, set $f(x)=|D(x,\pi/2)|^2$ and $Z_-=Z(-1,0)=(a+c)/2$. Then
$$
 f'(\pi)=-2g_-,\qquad g_-=\bar A\cdot B_-+e Z_- .
$$
The trigonometric polynomial $f-24.5$ has degree at most two and every Fourier coefficient has modulus at most $1/2$. Hence $|f''|\le5$. Taylor's inequality at $\pi$ with step $f'(\pi)/5$ gives
$$
 g_-^2\le\tfrac52(25-f(\pi))\le\tfrac52 p_B
$$
since $Z_-^2\ge24$. Subtract $g_0/3$ from $g_-$ and use $w\le\sqrt w$:
$$
\begin{aligned}
 |e|(Z_--z/3)
 &\le\sqrt{5/2}\sqrt{p_B}+\tfrac16\sqrt w+3|h_B|\\
 &\le \sqrt{5/2+1/36+5}\,|e|.
\end{aligned}
$$
Indeed $p_B+w+\tfrac95|h_B|^2\le e^2$. The coefficient on the left exceeds $s-1>3$, while the last square root is less than three. This forces $e=0$.

### Equality

Now $\Delta=w=g_0=0$ and every $p,q,h$ vanishes. Hence $a=b=c=s$ and $z=s/2$, giving $d_4=s$. The two affine vectors are $3+2v$ and $3+2u$ times orthogonal unit vectors. Degree fixes their orientation, as in the south pole test. A rotation around the axis gives $D_*$.
