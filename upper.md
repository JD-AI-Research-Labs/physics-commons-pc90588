# An improved upper bound from a local field inequality

We adapt the patch method of [Qian, #5156](https://github.com/QingyunQian/OpenProblemHunter/blob/ad3455591c2a852beaded82de15e344cdb05e3c1/problems/PC-090588-neel-patch-upper/README.md) with many more diagonal constraints. The patch still has only sixteen spins. No semidefinite solver is needed for verification.

With the notation of [the comparison](bridge.md), write
$$
      B=0.668778532,\qquad C=0.41565,\qquad k=2.4199330161 .
$$
Here and below the terminating decimals are exact. Our operator inequality in any unit direction $d$, for every even $L\ge 4$, is
$$
       d\cdot M/N-k(H/N+B I)\ \le C I.                      \tag{U1}
$$
In particular, given $\limsup E_{0,L}/N\le -B_*$, we have
$$
      \limsup b_L\le (C+k(B-B_*))^2/3 .                    \tag{U2}
$$
With $B_*=B$ this gives $23035323/400000000=0.0575883075$. Indeed the second inequality of [Misaki's strip_pressure](https://github.com/takkyu2/square-xxz-lean/blob/6aba3acc6e205d384d44f62d09d2c8766e296099/Solution.lean#L1087-L1091) at $t=1/2,K=1$ gives $-e_\infty\ge 2(177774342+156614924)/10^9=B$ by the energy shift in §3 of the comparison. More explicitly, every local limit in the boson gauge minimizes, its density energy equals minus the pressure, and the original energy per site is larger by $1/2$. This uses the same external work as the lower bound. Independently of that work we can use $B_*=0.668047$ from [Chadha et al., Eq. (25)](https://arxiv.org/pdf/2611.03241) and still obtain a bound strictly below $0.05808$.

## Local certificate

Take $d$ along the third axis by spin symmetry. Rotate the odd sublattice by $\pi$ about the second axis. In the new coordinates $M_z$ is the **uniform** sum of third components. Label a basis word by the sites where the Pauli sign $b_i$ is negative. In this basis a bond has diagonal $-b_i b_j/4$ and off-diagonal $-1/2$ between the two equal-sign assignments on the bond, with no other terms. Write $F_{ij}$ for this flip with unit amplitude.

Index a $4\times4$ square by $4x+y$ starting at zero. In [patch.json](patch.json), divide every entry of the diagonal and flips dictionaries by the common denominator, obtaining $d_U$ and $a_e$ respectively. Keys are integer masks with bit $i$ for site $i$. Use the operator
$$
       A = \sum_U d_U \prod_{i\in U} b_i + \sum_e a_e F_e .
$$
Average over translations and the eight square symmetries **in these rotated coordinates**. The symmetry and translation average of a diagonal monomial depends only on its shape. To check equality of shape, apply the eight symmetries, then translate each image to minimum coordinate zero in each axis and take the lexicographically first list of sites. The empty mask contributes $-kB$. The sum of coefficients in the one-point shape is $1/2$, and the nearest-neighbor shape has sum $k/2$. The sum in every other nonempty shape is zero. All flip masks are nearest-neighbor pairs, with positive coefficients of sum $k$. The checks are exact. There are $2N$ bonds and $N$ sites, each sampled uniformly in its class. Thus the average of $A$ is the rotated left side of (U1).

To show $A\le C I$ it suffices to find a strictly positive vector $p$ with
$$
        (C-A_{ii})p_i > \sum_{j\ne i} |A_{ij}|p_j
$$
at every word $i$. Indeed congruence by the diagonal matrix of $p$ gives strict diagonal dominance with positive diagonal. Our vector in the file is indexed by the minimum word in each orbit of square symmetries. The [verifier](check_patch.py) expands it and checks **every row**, using integer arithmetic after clearing denominators. The Walsh transform in that script evaluates the sign polynomials by successively substituting $+1,-1$ at each bit. Each applicable flip changes exactly the two bits in its mask. No charge decomposition, symmetry of an eigenvector or accuracy assumption on numerical optimization enters the check. See the [output](patch_results.txt).

## Macroscopic consequence

Here is a short argument for (U2) independent of any description of the infinite-volume states. Follow the [tilt of Qian and Yu, #5386](https://github.com/QingyunQian/OpenProblemHunter/blob/7a931c76a8f1f36aca6bbe597b18e3177358ca81/problems/PC-090588-advance/proof.md). In the normalized vector proportional to $e^{t M_z/2}\Omega_L$ the energy excess is at most $N(\cosh t-1)$ by the bond calculation in [§4 of the law](law.md). Thus by (U1)
$$
 \frac1N\frac{d}{dt}\log\langle e^{tM_z}\rangle_L
       \le C+k(B+E_{0,L}/N)+k(\cosh t-1).
$$
For each $\delta>0$, the probability of $M_z/N>C+k(B-B_*)+\delta$ therefore decreases exponentially in $N$ by integrating over a sufficiently short fixed positive interval and using Markov's inequality. The threshold without $\delta$ is nonnegative by (U1) applied to the singlet. As explained in (L3), conditional on the sublattice spin $s$, the largest value $2s/N$ occurs with probability at least $1/(N+1)$. The upper tail for $2s/N$ also tends to zero. Since $3b_L$ is the mean of $4s(s+1)/N^2$ and $s\le N/4$, boundedness and then $\delta\downarrow0$ give (U2).
