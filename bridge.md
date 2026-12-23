# From the infinite-volume order parameter to the whole torus

In the setting of [PC-90588, #4162](https://github.com/OpenRSI-Foundation/physics-commons/issues/4162), let $N=L^2$, $L\ge4$ even, $\eta_i=(-1)^{i_1+i_2}$ and $T_i^a=\eta_i S_i^a$ for $S^a=\sigma^a/2$, $a=x,y,z$. For the ground state of $H=\sum_{\langle i,j\rangle}\mathbf S_i\cdot\mathbf S_j$, put
$$
 M_a=\sum_i T_i^a,\qquad
 b_L=\langle (M_x/N)^2\rangle_L,\qquad
 b_L(A)=\left\langle\left(\frac1{|A|}\sum_{i\in A}T_i^x\right)^2\right\rangle_L
$$
for any nonempty subset of the torus. All three components give the same numbers.

**Result.** With $\mathcal M$ denoting Misaki's $M(1/2,1,2)$ and $r_N=\mathcal M/2$ the Néel radius (independent of the volume),
$$
      0\le b_L(A)-b_L\le |A|^{-1/2},\qquad
      \lim_{L\to\infty,\ L\ {\rm even}} b_L
       =\frac{r_N^2}{3}=\frac{\mathcal M^2}{12}
       \ge\frac{27}{10000}.                                     \tag{B1}
$$
In particular the task's $\liminf$ is a limit. The comparison costs at most $1/R$ on a square of side $R$, uniformly in $L\ge R$. The same limiting value holds for every sequence of subsets whose cardinalities tend to infinity, without any condition on shape or location.

The finite-volume comparison is independent of Misaki's result. The identification and numerical lower bound use three external theorems from his public Lean proof, specified in §3. We give the infrared argument to make the conventions and the comparison explicit. This step uses the classical reflection-positivity and susceptibility method as in [Chadha, Wang, Nosov, Scheer and Khalaf, Eqs. (7)–(11) and (A1)–(A8)](https://arxiv.org/pdf/2611.03241). No numerical energy estimate or quadrature enters this step.

## 1. Infrared bound on the finite torus

First the ground state is a unique singlet. In the zero total $S^z$ sector, change the sign of a basis configuration by $(-1)$ for each up spin on one sublattice. The transformed Hamiltonian has nonpositive off-diagonal entries and is irreducible since adjacent swaps on a connected graph generate all permutations. By Perron–Frobenius the lowest vector in this sector is unique and strictly positive in this basis. A product of singlets on a nearest-neighbor perfect matching has a constant sign on its support after this change of basis and so overlaps that vector. By spin symmetry and uniqueness the latter has definite total spin, necessarily zero. Every spin multiplet here has integer spin and contains a zero-weight vector. This proves the assertion in the full Hilbert space. In particular all ground-state expectations respect lattice and spin symmetries.

Write $T_i=T_i^x$, and write $K$ for the graph Laplacian. For real $h$ set
$$
 H(h)=H-\sum_i T_i(Kh)_i+\tfrac12(h,Kh),\qquad Z(h)=\operatorname{Tr}e^{-\beta H(h)} .
$$
Thus the $x$ bond term is $\tfrac12(T_i-T_j-h_i+h_j)^2-1/4$. We recall why $Z(h)\le Z(0)$ for every $\beta>0$.

Cut the torus into equal halves at two parallel bond planes, with reflection $\rho$ and antilinear operator-algebra map $\Theta$ given by this reflection and spin time reversal. Then $\Theta(S_i^a)=-S_{\rho i}^a$, and $\Theta(T_i^a)=T_{\rho i}^a$ because reflection exchanges the sublattices. Each crossing bond joins $i$ to $\rho i$. In $-\beta H(h)$ it contributes, apart from terms internal to each half, the product
$$
 \beta(T_i-h_i)\Theta(T_i-h_{\rho i})
$$
and analogous terms for the other components without shifts. Expand the exponential in the crossing products by the ordered Duhamel expansion. The trace of each term factors into a trace on the left and a complex conjugate trace on the reflected right with the same component labels and ordered times. The expansion uses positive integration weights, and is absolutely convergent at finite volume. Cauchy–Schwarz therefore gives
$$
                 Z(h)^2\le Z(h^{\rm left}) Z(h^{\rm right})
$$
where each half is reflected to fill the whole torus. At zero shift the same expansion with a left observable $O$ and its reflection inserted at the beginning of the trace gives $\langle O\Theta(O)\rangle_L\ge0$ on taking $\beta\to\infty$.

The maximum of $Z$ is attained modulo additive constants, since the strictly positive quadratic term on the mean-zero space dominates the linear perturbation at infinity. Among maximizers choose one minimizing $(h,Kh)$. Both reflected configurations are maximizers. Their average Laplacian energy equals the original energy minus the sum of squared differences on the crossing bonds. Any nonconstant maximizer of minimum energy would have an unequal bond, which we can include in such a cut. This proves Gaussian domination.

Now take a real $K$-eigenfunction $h$ of eigenvalue $\lambda>0$, and $X=\sum_i h_i T_i$. By sending $\beta\to\infty$, the smallest eigenvalue of $H(sh)=H-s\lambda X+s^2\lambda\|h\|_2^2/2$ is minimized at $s=0$. Its second-order perturbation coefficient is thus nonnegative. For eigenvectors $|n\rangle$ of $H$ and gaps $\omega_n=E_n-E_0$ this gives
$$
      \sum_{n\ne0}\frac{|\langle n|X|0\rangle|^2}{\omega_n}
                 \le \frac{\|h\|_2^2}{2\lambda}.
$$
The first moment is
$$
 \sum_{n\ne0}\omega_n|\langle n|X|0\rangle|^2
  =\tfrac12\langle [X,[H,X]]\rangle_L
  =-\tfrac12\sum_{\langle i,j\rangle}(\eta_i h_i-\eta_j h_j)^2
            \langle S_i^yS_j^y+S_i^zS_j^z\rangle_L
  \le 2\|h\|_2^2.
$$
Indeed the operator in the last expectation has norm at most $1/2$, the degree is four and $(u-v)^2\le2u^2+2v^2$. By Cauchy–Schwarz and $\langle X\rangle_L=0$, we obtain $\langle X^2\rangle_L\le\|h\|_2^2/\sqrt\lambda$.

For centered residue representatives $k\in(-L/2,L/2]^2\cap\mathbb Z^2$ put
$$
  T(k)=N^{-1/2}\sum_j e^{2\pi \mathrm i k\cdot j/L} T_j,\qquad
  S_L(k)=\langle T(k)^\dagger T(k)\rangle_L .
$$
Applying the estimate to real and imaginary parts, whose operators commute, yields
$$
  S_L(0)=N b_L,\qquad
  0\le S_L(k)\le\frac{1}{\sqrt{4\sum_a\sin^2(\pi k_a/L)}}
           \le\frac{L}{4\|k\|_\infty}\quad(k\ne0),                \tag{B2}
$$
by concavity of sine on the first quadrant. The staggered sign already shifts the ordering momentum to zero.

## 2. Uniform comparison for arbitrary sets

Let $m=|A|$ and $w(k)=m^{-1}\sum_{j\in A}\exp(2\pi i k\cdot j/L)$. We have $|w|\le1$ and $\sum_k|w(k)|^2=N/m$. Two-point translation invariance and finite Fourier inversion give
$$
           b_L(A)-b_L=\frac1N\sum_{k\ne0}|w(k)|^2S_L(k)\ge0 .
$$
Each shell of radius $r=\|k\|_\infty\ge1$ has at most $8r$ points. For any integer $J\ge0$ use
$1/r\le1/(J+1)+(1/r-1/(J+1))_+$
in (B2), then Parseval on the first term and the pointwise bound on $w$ on the second. We find
$$
 b_L(A)-b_L
   \le \frac1{4L}\left(\frac{L^2}{m(J+1)}
                  +\sum_{r=1}^J8r\left(\frac1r-\frac1{J+1}\right)\right)
   = \frac{L}{4m(J+1)}+\frac{J}{L}.
$$
With $J=\lfloor L/(2\sqrt m)\rfloor$ each term is at most $1/(2\sqrt m)$. This proves the first assertion of (B1).

## 3. Application of the external window theorem

We invoke the following three theorems of [Kou Misaki's square-lattice XXZ formalization](https://github.com/takkyu2/square-xxz-lean/blob/6aba3acc6e205d384d44f62d09d2c8766e296099/README.md), at $t=1/2$, repulsion $2t=1$, chemical potential $4t=2$. These links point to the proof entry points in **Solution.lean**.

* [periodic](https://github.com/takkyu2/square-xxz-lean/blob/6aba3acc6e205d384d44f62d09d2c8766e296099/Solution.lean#L368-L370) makes any bulk limit of periodic ground vectors a translation-invariant energy-density minimizer.
* [neel_sum_rule](https://github.com/takkyu2/square-xxz-lean/blob/6aba3acc6e205d384d44f62d09d2c8766e296099/Solution.lean#L857-L859) gives $\mathrm{condensate}(\omega)+b_z(\omega)=\mathcal M^2/4$ for every such minimizer.
* [neel_lower](https://github.com/takkyu2/square-xxz-lean/blob/6aba3acc6e205d384d44f62d09d2c8766e296099/Solution.lean#L1099-L1101) gives $\mathcal M^2/4\ge81/10000$.

Here $\mathcal M$ is the [supremum of the transverse polarization](https://github.com/takkyu2/square-xxz-lean/blob/6aba3acc6e205d384d44f62d09d2c8766e296099/Solution.lean#L159-L161) over minimizing states. See the [verification record](https://github.com/takkyu2/square-xxz-lean/blob/6aba3acc6e205d384d44f62d09d2c8766e296099/docs/verified.txt), [certificate archive instructions](https://github.com/takkyu2/square-xxz-lean/blob/6aba3acc6e205d384d44f62d09d2c8766e296099/docs/Certificates.md) and [full verification procedure](https://github.com/takkyu2/square-xxz-lean/blob/6aba3acc6e205d384d44f62d09d2c8766e296099/docs/Verification.md) for the external input. We read the declarations and relevant definitions and use these results as external theorems. We did not independently run the full Lean build. The separate file Challenge.lean specifies the statements with proof placeholders.

To check the translation, represent the bosons by
$$
     b_i=\eta_i(S_i^x-\mathrm i S_i^y),\qquad n_i=b_i^\dagger b_i=1/2+S_i^z .
$$
This is a sitewise basis change. With the [finite-volume definitions](https://github.com/takkyu2/square-xxz-lean/blob/6aba3acc6e205d384d44f62d09d2c8766e296099/Solution.lean#L14-L120), Misaki's side parameter is $L-3$, and his Hamiltonian becomes
$$
       -\tfrac12\sum_{\langle i,j\rangle}(b_i^\dagger b_j+b_j^\dagger b_i)
       +\sum_{\langle i,j\rangle}n_i n_j-2\sum_i n_i
             =H-N/2 .
$$
The transverse term uses $\eta_i\eta_j=-1$ on every bond. The four incident density terms at each site cancel its linear spin term. The Hilbert space includes all number sectors.

On any sequence of even $L\to\infty$ extract a subsequence along which $b_L\to b$ and all fixed bosonic word moments converge to a table $\omega$. This is possible by boundedness and countability, and is exactly the subsequence condition in Misaki's definition of **Bulk**. The first theorem applies, as periodic limits through even sides are allowed. For every fixed finite nonempty $F\subset\mathbb Z^2$, project $F$ to the torus, injectively for sufficiently large $L$. In the table $\omega$ Misaki's [checkerWindow](https://github.com/takkyu2/square-xxz-lean/blob/6aba3acc6e205d384d44f62d09d2c8766e296099/Solution.lean#L204-L214) is
$$
               W(F)=\lim b_L(F)
$$
along this subsequence, by $n_i-1/2=S_i^z$ and isotropy. His [window](https://github.com/takkyu2/square-xxz-lean/blob/6aba3acc6e205d384d44f62d09d2c8766e296099/Solution.lean#L79-L93) is $2W(F)$, since on the torus
$$
           \Re\langle b_i^\dagger b_j\rangle_L
                       =2\langle T_i^x T_j^x\rangle_L .
$$
This holds on the diagonal too, where the left side is $1/2$.

By §2, $b\le W(F)\le b+|F|^{-1/2}$. Taking the infimum over all nonempty finite windows now gives $b_z(\omega)=b$ and $\mathrm{condensate}(\omega)=2b$ by their very definitions. The sum rule yields $3b=\mathcal M^2/4$ and the third theorem gives $b\ge27/10000$. This determines the same limit on every such extraction, proving (B1). It does not require equating a field-selected order parameter with a zero-field fluctuation by assumption.
