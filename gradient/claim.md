# How fast can Chern bands flatten?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / [PC-90317](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90317)

Let $H$ be a periodic Hermitian matrix in a fixed orbital basis on $\mathbb T^2$, momenta measured in turns. Allow only the nine Fourier modes in $\{-1,0,1\}^2$. Require at all momenta exactly $k$ eigenvalues within $\varepsilon$ of 1 and the rest within $\varepsilon$ of 0, for $0\le\varepsilon<1/2$. Require the upper projection $P$ to have
$$
 c(P)=\frac1{2\pi i}\int_{\mathbb T^2}
            \operatorname{tr}P[\partial_1P,\partial_2P]=1 .
$$
The number $N>k$ of orbitals can be arbitrarily large but finite. Let $\varepsilon_k$ be the infimum error, using $1/2$ for an empty class.

**Theorem.** For every positive integer $k$,
$$
         \varepsilon_k\ \ge\ \frac1{4e}\exp(-2\sqrt2\,\pi k).
                                                               \tag{1}
$$
Together with our [cosine construction](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/cosine/proof.pdf), this gives, with Catalan's constant $G$,
$$
 \frac{8G}{\pi}\le\liminf_k \frac{\log(1/\varepsilon_k)}{k}
 \le\limsup_k \frac{\log(1/\varepsilon_k)}{k}\le2\sqrt2\,\pi .
$$
The right endpoint improves from $16.925459\ldots$ to $8.885765\ldots$. The left endpoint is $2.332487\ldots$. Neither exact limit nor equality of the two is claimed.

The new idea is to bound the **area swept out by a gradient**. A polynomial matrix controls this area from above. Below, we use both leading singular lines of the same matrix at complex momenta.
