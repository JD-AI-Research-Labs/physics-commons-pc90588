# Suppression of sublattice spin below the true radius

Use the notation of [the limiting law](law.md). Let $s$ be the spin label on the first sublattice and $r=r_{\rm N}=\mathcal M/2$. For every fixed $0<\epsilon\le1$ and all sufficiently large even $L$ we prove
$$
      \Pr_{\Omega_L}\left(\frac{4s(s+1)}{N^2}\le r^2-\epsilon\right)
                     \le \exp(-\epsilon^{3/2}L/6).               \tag{R1}
$$
In particular $\Pr_{\Omega_L}(2s/N\le r-\gamma)\le e^{-c_\gamma L}$ at any fixed $0<\gamma\le r$, by taking $\epsilon=r\gamma/2$ and using $4s/N^2\le1/N$. Together with (L3) this gives exponential bounds on both sides, with different speeds. We do not claim these speeds are optimal. The volume threshold in (R1) is qualitative.

The main estimate is a finite-volume window comparison for **near** ground states. It controls the discrepancy by the total excess energy, uniformly in the torus size. Applying the estimate mode by mode could cost an extra logarithm in two dimensions. We instead localize arbitrary families of commuting modes together.

## 1. Localization of Fourier modes

All expectations in this section are in normalized vectors. Let $\psi$ have excess energy $\delta=\langle H-E_{0,L}\rangle_\psi$, and let $g_\alpha$ be a real orthonormal basis of the mean-zero space diagonalizing the Laplacian $K$ with eigenvalues $\lambda_\alpha>0$. Put
$$
 X(g)=\sum_j g(j)T_j^x,\qquad X_\alpha=X(g_\alpha).
$$
For any vector state $\chi$, Gaussian domination in [§1 of the comparison](bridge.md) implies
$$
   \sum_{\alpha}\lambda_\alpha \langle X_\alpha\rangle_\chi^2
                           \le 2\langle H-E_{0,L}\rangle_\chi .    \tag{R2}
$$
Indeed use $H(h)\ge E_{0,L}I$ with $h=\sum_\alpha \langle X_\alpha\rangle_\chi g_\alpha$.

We claim that for every subset $I$ of these indices,
$$
    \sum_{\alpha\in I}\lambda_\alpha\langle X_\alpha^2\rangle_\psi
          \le 2\delta+2\sum_{\alpha\in I}\sqrt{\lambda_\alpha}.    \tag{R3}
$$
For $\alpha\in I$ choose $v_\alpha>0$ and use the simultaneous Gaussian multipliers
$$
  A_y=\prod_{\alpha\in I}(2\pi v_\alpha)^{-1/4}
        \exp\left(-\frac{(X_\alpha-y_\alpha)^2}{4v_\alpha}\right),
               \qquad y\in\mathbb R^I .
$$
All $X_\alpha$ commute, so $\int A_y^2\,dy=1$. Average the normalized vectors $\chi_y=A_y\psi/\|A_y\psi\|$ with density $\|A_y\psi\|^2\,dy$, writing $\mathbb E_y$ for this average of expectations. For each $\alpha\in I$,
$$
 \mathbb E_y\langle X_\alpha^2\rangle_{\chi_y}=\langle X_\alpha^2\rangle_\psi,
 \qquad \mathbb E_y\operatorname{Var}_{\chi_y}(X_\alpha)
       \le\mathbb E_y\langle(X_\alpha-y_\alpha)^2\rangle_{\chi_y}=v_\alpha .
$$

The energy cost is
$$
    \left\|\int A_y H A_y\,dy-H\right\|
                        \le \frac12\sum_{\alpha\in I} v_\alpha^{-1} .
$$
To verify this let $u_\alpha$ be independent centered normal variables of variance $1/(4v_\alpha)$ and $g=\sum_{\alpha\in I}u_\alpha g_\alpha$. The integral equals the mean of $e^{\mathrm i X(g)}H e^{-\mathrm i X(g)}$. Indeed on the entry between joint eigenvalues $x,x'$ both multiply by $\exp[-\sum_\alpha(x_\alpha-x'_\alpha)^2/(8v_\alpha)]$, with the sum over $I$. Expand the conjugation to first order with integral remainder. The linear term averages to zero and the second derivative has norm bounded by $4\|g\|_2^2$, by the double commutator computation in [the comparison](bridge.md), which holds in operator norm for any real $g$. Thus the cost is at most $2\mathbb E\|g\|_2^2$ as asserted. Averaging (R2) and adding the variance contributions gives $2\delta+\sum_{\alpha\in I}(v_\alpha^{-1}+\lambda_\alpha v_\alpha)$, proving (R3) with $v_\alpha=\lambda_\alpha^{-1/2}$.

## 2. Arbitrary windows in near ground states

Apply (R3) to all upper level sets of $w_\alpha/\lambda_\alpha$ and integrate in the level, for any weights $w_\alpha\ge0$. This gives
$$
   \sum_\alpha w_\alpha\langle X_\alpha^2\rangle_\psi
       \le 2\delta\max_\alpha\frac{w_\alpha}{\lambda_\alpha}
                       +2\sum_\alpha\frac{w_\alpha}{\sqrt{\lambda_\alpha}} .
$$
Suppose $\psi$ is translation invariant as a state. Take the real sine and cosine basis, with the single real modes used for self-inverse frequencies. Assign both real modes of a frequency pair the same weight $|w(k)|^2$ as in §2 of [the comparison](bridge.md). The sum of their squares equals the sum of the two complex Fourier mode squares $T(k)^\dagger T(k)$ at $k,-k$. Divide by $N$ and use two-point translation invariance. Since $|w(k)|\le1$ and $\lambda_\alpha\ge16/L^2$, the shell estimate there gives
$$
    0\le \langle (X_A^x)^2\rangle_\psi-\langle(X_L^x)^2\rangle_\psi
                  \le\delta/8+2/\sqrt{|A|}.                      \tag{R4}
$$
Here $X_A^x$ and $X_L^x$ are the normalized staggered averages of [the law](law.md).

For fixed $0<\epsilon\le1$, any translation-invariant singlet vector state with $\delta\le\epsilon/3$ consequently satisfies
$$
         \langle X_L^2\rangle_\psi\ge r^2-\epsilon/2               \tag{R5}
$$
for all sufficiently large even $L$, where $X_L^2=\sum_a(X_L^a)^2$. To see this take a fixed square window $A$ of side $R\ge24/\epsilon$. Uniformly for such vectors, eventually
$\langle (X_A^x)^2\rangle_\psi\ge r^2/3-\epsilon/24$.
Indeed a countersequence has a local limiting state in the boson gauge, translation invariant since an odd translation in that gauge includes a global spin rotation in the original coordinates. It minimizes energy density by the same comparison with ground states as in (L3), since $\delta/N\to0$. Isotropy in the original coordinates gives the ratio two between the two kinds of finite-window averages in §3 of [the comparison](bridge.md). Taking infima and using Misaki's sum rule shows that the limiting checkerboard infimum is $r^2/3$. Every fixed window is at least this large, a contradiction. This proves the claimed uniformity. Insert the window into (R4), use singlet symmetry and the choices of $\delta,R$ to obtain (R5).

## 3. Tilting the Casimir

On the full space let $Q=4J_A^2/N$, now using $A$ for the first sublattice as in §3 of [the law](law.md). On the singlet subspace $Q/N=X_L^2$. For $t\ge0$ use the normalized vector proportional to $e^{-tQ/2}\Omega_L$. It is still a singlet and translation invariant as a state. Indeed translations exchange the two sublattices or preserve them, and their Casimirs agree on singlets.

A bond operator changes $s$ by at most one. Its factor on the first sublattice transforms as a spin-one vector under rotations there, so the possible output spins belong to the decomposition of $1\otimes s$. Equivalently, acting on a spin-$s$ multiplet with the three components gives an equivariant image of that tensor product. Write $P_s$ for the spectral projections and $q_s=4s(s+1)/N$. Consecutive labels satisfy $q_{s+1}-q_s=8(s+1)/N\le2$ since $s+1\le N/4$ whenever the higher label occurs.

As in the tilt in (L3), the symmetrized conjugate
$$
     \tfrac12\left(e^{tQ/2}He^{-tQ/2}+e^{-tQ/2}He^{tQ/2}\right)
$$
has expectation $E_{0,L}$ in the tilted vector. Its difference from $H$ has only neighboring off-diagonal blocks, where $P_{s+1} H P_s$ is multiplied by $\cosh(t(q_{s+1}-q_s)/2)-1$, and likewise for the adjoint. The norm in one direction is at most $(\cosh t-1)\|H\|$ since the source and target spaces are separately orthogonal. Thus the excess energy is at most $3N(\cosh t-1)$ by $\|H\|\le3N/2$.

Put $t_0=\sqrt\epsilon/(3L)$. Throughout $0\le t\le t_0$ the excess is at most $\epsilon/3$ since $\cosh t-1\le t^2$ on $[0,1]$. Consequently (R5) gives
$$
  -\frac1N\frac{d}{dt}\log\langle e^{-tQ}\rangle_L
                       \ge r^2-\epsilon/2 .
$$
Integrate up to $t_0$ and apply Markov's inequality at the event $Q/N\le r^2-\epsilon$. This yields $\exp(-Nt_0\epsilon/2)$ and proves (R1).
