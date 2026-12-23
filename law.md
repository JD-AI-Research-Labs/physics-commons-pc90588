# The complete distribution in large finite samples

Use the notation and input of [the window comparison](bridge.md). Put
$$
     X_L=M/N,\qquad X_A=|A|^{-1}\sum_{x\in A}\eta_x S_x,\qquad
     r_{\rm N}=\mathcal M/2 .
$$
Here $M$ is the three-component staggered spin, $N=L^2$, and the N in $r_{\rm N}$ denotes Néel order. The radius is independent of the volume. Let $\sigma$ be uniform probability on the unit sphere.

In the original spin coordinates there are states $\omega_d$ indexed by unit vectors $d$, with $\omega_d(\eta_x S_x)=r_{\rm N}d$. For any fixed local spin observable $B$, any noncommutative polynomial $p$ in three variables and **any** sequence of nonempty subsets $A=A_L$ with $|A_L|\to\infty$,
$$
       \lim_{L\to\infty}\langle B\,p(X_A)\rangle_L
          =\int_{\mathbb S^2}\omega_d(B)\, p(r_{\rm N}d)\,d\sigma(d).     \tag{L1}
$$
This includes the whole torus and subsets with vanishing density. Products on the left may use several such subsets, replacing each average on the right by the same vector. In particular a single component converges in law to the uniform distribution on $[-r_{\rm N},r_{\rm N}]$. We also identify the finite-volume sublattice spin and a selection procedure for the ordered states.

## 1. Identifying the orientation law

Take an arbitrary subsequential local limit, extracting further as in [the window comparison](bridge.md). In boson coordinates it is translation invariant and minimizing, hence is a periodic minimizer with period four in each coordinate. Indeed in [the definitions of periodic minimization](https://github.com/takkyu2/square-xxz-lean/blob/6aba3acc6e205d384d44f62d09d2c8766e296099/Solution.lean#L266-L273) one may take the parameter 1 for period 4. The cell mean equals the original state. This minimizing state has zero transverse mean by singlet symmetry, so $\mathcal M\ge0$ by the supremum definition. The external lower bound in (B1) therefore gives $r_{\rm N}>0$.

Use Misaki's [sphere theorem](https://github.com/takkyu2/square-xxz-lean/blob/6aba3acc6e205d384d44f62d09d2c8766e296099/Solution.lean#L782-L790) for this same period. Undo the staggered gauge. Its family gives the states $\omega_d$, continuous on each local observable, with spatial clustering for all local observables. The complex coordinate is the one-site lowering expectation, so with $S^-=S^x-iS^y$ we write $d=(\operatorname{Re}z,-\operatorname{Im}z,w)$ for the sphere coordinates $(z,w)$ there. The parity signs multiplying the transverse operators do not affect the vanishing of the connected correlations. The sphere theorem gives a probability mixture of these states for the limit under consideration.

Physical spin rotations permute the family in the usual way. One way to check this without a choice of rotation angles is to use the periodic extreme-point assertion of the same theorem. Rotation by any fixed spin rotation, conjugated by the staggered gauge, preserves period four. For such states the minimizing condition on the cell mean is preserved since the physical energy averaged over a period is invariant and the boson energy differs only by a constant after the linear terms cancel over a period. The transformation and its inverse are affine, so preserve extreme points. The one-site means distinguish the points since $r_{\rm N}>0$. Thus the action on the index is the usual rotation. Each finite-volume ground state is a singlet and hence the limit is rotation invariant. Averaging the mixture over rotations gives precisely $\int \omega_d\,d\sigma(d)$. This identifies **every** local limit with a single state.

## 2. Passing from local to macroscopic observables

For a fixed direction $d$, let $W_R$ be a square of side $R$. In the state $\omega_d$,
$$
       \omega_d\big((X_{W_R}^a-r_{\rm N}d_a)^2\big)\longrightarrow0
$$
for every component $a$. Indeed staggered one-point means are constant. The connected term tends to zero as the displacement tends to infinity by spatial clustering. This is uniform in the first site since there are only finitely many classes modulo the period. Pairs at bounded distance form a vanishing fraction. By telescoping from the right and Cauchy–Schwarz, boundedness of the spin averages gives convergence of all the polynomial moments with a fixed left factor $B$. Integrating over the sphere by bounded convergence proves (L1) in the iterated limit of first $L$, then $R$.

To compare with moving sets, write $\Omega_L$ for the ground vector. The window estimate gives
$$
  \|(X_A^a-X_L^a)\Omega_L\|^2
       = b_L(A)-b_L\le |A|^{-1/2},                                 \tag{L2}
$$
by translation invariance and spin rotation. In fact the cross term is the full-torus second moment, since averaging either coordinate over the whole torus eliminates dependence on the other site. Also
$$
             \|[X_A^a,X_D^b]\|\le\frac{|A\cap D|}{2|A||D|}.
$$
Replace averages one at a time in each monomial by $X_L$, commuting each difference to the far right before applying (L2). All errors vanish as the minimum support size increases. Comparing the moving sets and the fixed square through $X_L$, taking first the limsup in $L$, leaves at most $C_{B,p}(R^{-1/2}+R^{-2})$. Sending $R$ to infinity proves (L1).

## 3. Two consequences

Let the two sublattices have spin sums $J_A,J_B$. On the singlet subspace $J_A^2=J_B^2$ and $M^2=2J_A^2+2J_B^2-(J_A+J_B)^2=4J_A^2$, with squares denoting the sum of component squares. These Casimirs commute. If $s$ is the measured total-spin label on the first sublattice, (L1) for the first two moments of $X_L^2$ gives
$$
                    2s/N \longrightarrow r_{\rm N}
                  \quad\text{in probability}.
$$
Indeed $4s(s+1)/N^2$ has mean tending to $r_{\rm N}^2$ and variance tending to zero, and $s\le N/4$. This identifies the limiting label density beyond an upper tail bound as in [#5386](https://github.com/OpenRSI-Foundation/physics-commons/issues/5386).

For a unit vector $e$ and $-r_{\rm N}<z<r_{\rm N}$, condition a measurement of $e\cdot X_A$ on a value above $z$. The probability tends to $(1-z/r_{\rm N})/2$, and the postselected state converges locally to the uniform mixture on the cap $r_{\rm N}e\cdot d>z$. To verify the second statement let $P$ denote the corresponding spectral projection. Approximate the indicator in the limiting one-component $L^2$ law by continuous cutoffs between zero and one and then by uniformly bounded polynomials. Weak convergence and the absence of an atom at $z$ control the norm of the error on $\Omega_L$ in the limit. In $\langle P B P\rangle_L$ we can therefore replace both projections by polynomials with arbitrarily small limiting error. The commutator of a fixed polynomial with $B$ tends to zero since $B$ has fixed support. Now apply (L1) and divide by the cap probability. Sending $z$ up to $r_{\rm N}$ **after** the volume limit gives $\omega_e$ by continuity. No interchange with a symmetry-breaking field limit is needed.

## 4. Exponential tails above the true radius

For every fixed $\epsilon>0$ there is $c_\epsilon>0$ such that at all sufficiently large even $L$,
$$
  \Pr(X_L^x\ge r_{\rm N}+\epsilon)
     +\Pr(2s/N\ge r_{\rm N}+\epsilon)\le e^{-c_\epsilon N}.          \tag{L3}
$$
This uses the tilt from [Qian and Yu, #5386](https://github.com/QingyunQian/OpenProblemHunter/blob/7a931c76a8f1f36aca6bbe597b18e3177358ca81/problems/PC-090588-advance/proof.md). Here the threshold is the actual radius, and we give no explicit rate. By (L1) the first probability has a positive limit for every threshold strictly below the radius.

For any $\epsilon>0$ there are $\delta>0$ and $L_0$ such that **every** state of the torus with $L\ge L_0$ even and energy at most $E_{0,L}+\delta N$ has expectation of $X_L^x$ at most $r_{\rm N}+\epsilon/2$. Otherwise take a sequence of counterexamples with excess energy density tending to zero. Pass to the boson gauge and average each state over torus translations in that gauge. This preserves energy and the expectation in question, since $X_L^x$ becomes the average of $(b_i+b_i^\dagger)/2$. Extract a local limit along with a local limit of the gauged ground states for the same volumes. The two translation-invariant limits have equal energy density, as the interaction is local. The second minimizes by the periodic theorem in [the window comparison](bridge.md), so the first also minimizes. Its transverse mean divided by two is at most $\mathcal M/2=r_{\rm N}$ by definition. This is a contradiction.

Let $Z(t)=\langle e^{tM_x}\rangle_L$. The normalized vector proportional to $e^{tM_x/2}\Omega_L$ has excess energy at most $N(\cosh t-1)$. Indeed conjugate $H$ by the exponential and by its inverse and average. In the $x$ basis this multiplies each transverse bond term by $\cosh t$, since its transitions change $M_x$ by two in magnitude. The averaged operator has expectation $E_{0,L}$ in the tilted vector by the ground-state equation, and each of the $2N$ transverse terms has norm $1/2$. Choose $t_0>0$ with $\cosh t_0-1\le\delta$. Thus
$$
          \frac1N\frac{d}{dt}\log Z(t)\le r_{\rm N}+\epsilon/2
                \qquad(0\le t\le t_0).
$$
Integrate and apply Markov's inequality at $t_0$ to obtain $\exp(-Nt_0\epsilon/2)$ for the first probability in (L3). Conditional on $s$, the $x$ component of the first sublattice spin is uniform on the $2s+1$ weights by spin invariance, and the second component along this same axis on the other sublattice is its negative by the singlet condition. In particular $X_L^x=2s/N$ with probability at least $1/(N+1)$ conditional on this label. Hence the second probability is at most $N+1$ times the first, proving (L3). For deviations below the true radius see the separate [lower tail argument](lower_tail.md).
