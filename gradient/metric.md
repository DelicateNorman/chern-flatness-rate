# 7. Paying for both singular lines

Write $u_e,w_e$ for the perpendicular parts of derivatives of unit left and right leading vectors along the **real** direction $e$. For a pair of matching phases at the given point, differentiating $MM^*$ and $M^*M$ as on p. 6 gives transverse components
$$
          \frac{s a_j+t_j\overline{b_j}}{s^2-t_j^2},
          \qquad
          \frac{t_j a_j+s\overline{b_j}}{s^2-t_j^2}.
$$
The two-by-two numerator map acting on $(a_j,\overline{b_j})$ has norm $s+t_j$. Consequently (3) and (6) give
$$
 (\partial_{x,e}^2+\partial_{v,e}^2)L
              \ \ge\ 4\sqrt{1-u}\,(\|u_e\|^2+\|w_e\|^2).
                                                               \tag{7}
$$
The factor tends to zero only at the rim. No factor depending on the dimension of the exterior power appears.

At fixed $v$, let $S_u$ be the real part of the integrated complex Gram matrix of the two coordinate derivatives $u_1,u_2$; define $S_w$ similarly. Such pairings are independent of the local unit section since the perpendicular derivatives transform by the same phase. By (4) the off-diagonal imaginary part of each integrated Gram matrix is $\pi c$, since the curvature is $u_1^*u_2-u_2^*u_1$ for the first line, and similarly for the other. Positivity of the complex Gram matrices implies
$$
                      \det S_u,\det S_w\ \ge\ \pi^2 c^2 .
$$

Integrate (7) over $x$. The $x$ derivative integrates to zero. Hence
$$
       D^2g(v)\ \succeq\ 4\sqrt{1-u}\,(S_u+S_w),\qquad
       \det D^2g(v)\ \ge\ 64\pi^2 c^2(1-u).                     \tag{8}
$$
Indeed $\sqrt{\det}$ is superadditive on positive two-by-two matrices: conjugate the first summand to the identity and use the arithmetic-geometric mean inequality on the two eigenvalues of the second.
