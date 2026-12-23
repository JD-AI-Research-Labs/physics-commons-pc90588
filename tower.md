# A variational rotor spectrum with exact spin and momentum

The qualitative connection between order and low-energy towers goes back to work including [Koma and Tasaki](https://arxiv.org/abs/cond-mat/9708132) and [Tasaki](https://arxiv.org/abs/1807.05847). Here we evaluate a polynomial variational form using [the limiting sphere law](law.md). This gives an explicit coefficient with the angular dependence $\ell(\ell+1)$ for exact total spin $\ell$ on the even square torus. A simple application of Gaussian domination gives the lower side. The two constants need not coincide.

Write $r=r_{\rm N}>0$ and use the states $\omega_d$ of (L1) in physical spin coordinates. Let $e$ be the energy per site of any one of these states and $e_\parallel$ the part using the spin components along $d$. Take a cell average over period four when defining these energies. Spin covariance makes both independent of $d$. For each **fixed** integer $\ell\ge1$ let $E_{\ell,L}$ be the least eigenvalue at total spin $\ell$ and momentum shifted by $\ell(\pi,\pi)$ relative to the ground state. Then
$$
 \limsup_{L\to\infty} N(E_{\ell,L}-E_{0,L})
    \le \frac{-e-e_\parallel}{r^2}\,\ell(\ell+1)
    \le \frac{12500}{81}\,\ell(\ell+1).                             \tag{T1}
$$
Here $E_{0,L}$ is the ground energy and $N=L^2$. The numerical bound uses only $r^2\ge81/10000$, $e_\parallel\ge-1/2$ and $e\ge-3/4$. The longitudinal inequality counts two bonds per site. For the other, the interaction of a spin with its four neighbors is bounded below by $-3/2$, by adding a spin $1/2$ to a spin at most 2. Each bond belongs to two such stars.

## The lower side

In fact at every even $L\ge4$ and for every spin $\ell$ present,
$$
               N(E_{\ell,L}-E_{0,L})\ge 4\ell^2                      \tag{T0}
$$
whenever the stated sector is nonempty. This lower estimate holds also without a momentum restriction. To see it, in the Gaussian domination inequality of [the window comparison](bridge.md) set $h_i=u\eta_i/8$. The Laplacian eigenvalue on $\eta$ is eight, so in the zero-temperature limit
$$
          H-u S_{\rm tot}^x+\frac{Nu^2}{16}\ \ge\ E_{0,L}I .
$$
Choose in any spin-$\ell$ energy multiplet a vector with $S_{\rm tot}^x=\ell$, which is possible without changing its momentum. Optimizing at $u=8\ell/N$ gives (T0).

## The quadratic form

Put $X=M/N$ and use completely symmetrized evaluation of a real polynomial $f$ in the three coordinates. Denote the resulting self-adjoint operator by $F$. In the ground vector $\Omega$,
$$
 N\langle F(H-E_{0,L})F\rangle_L
           =\tfrac12\langle N[F,[H,F]]\rangle_L .                  \tag{T2}
$$
Define $D_{ab}=N[X^a,[H,X^b]]$. This is an intensive sum of local bond terms, since a commutator with $M$ differentiates only the two spins on each bond. Its norm is uniformly bounded, and $[D_{ab},X^c]=O(1/N)$ in norm. Also $[H,X^b]$ is bounded with the same commutation estimate. The indices on $D$ are symmetric by Jacobi and conservation of total spin.

For clarity, expanding (T2) by the product rule yields
$$
 \tfrac12\sum_{a,b}\big\langle D_{ab}\,
          (\partial_a f)(X)(\partial_b f)(X)\big\rangle_L+o(1).
                                                                    \tag{T3}
$$
Indeed, the terms with the outer commutator hitting the inner commutator factor give one $D_{ab}$ for each choice of a letter in each monomial. Commuting bounded factors into the displayed order costs $O_f(1/N)$ since $[X^a,X^b]=i\sum_c\epsilon_{abc}S_{\rm tot}^c/N^2$. In all other terms there is a factor $N[X^a,X^b]$. Move this normalized total spin to the right, where it annihilates $\Omega$. Its commutators with $X$ and $[H,X]$ are $O(1/N)$ by spin covariance. The degrees are fixed independently of $L$, proving (T3).

Since the two signs from $M$ cancel, $D_{ab}$ is a translation average. The polynomial factor is invariant under even-parity translations. We may therefore replace the average in the expectation by the average of local representatives at the two parities. Equivalently in the limit one can use a period-four cell, since a fixed even-translation representative gives the same expectation at every $L$ (a fixed $4\times4$ square has equally many of the two parities). Apply (L1) to these finitely many local terms.

Let $E(d)$ denote the symmetric real matrix of spin-component bond energies per site in $\omega_d$, averaged over a period, so $u^\top E(d)u$ is the energy part using $u\cdot S$ for unit $u$. Its trace is $e$. Rotation about $d$ leaves the state invariant by (L1) and the covariance of its component states. Thus the longitudinal eigenvalue is $e_\parallel$ and the transverse one is $(e-e_\parallel)/2$. For any unit vector $u$, the double commutator on a bond $ij$ with $\eta_i u\cdot S_i+\eta_j u\cdot S_j$ equals
$$
               -4\big(S_i\cdot S_j-(u\cdot S_i)(u\cdot S_j)\big).
$$
For $u$ along the third axis the transverse flips change the staggered component by two, and the longitudinal term commutes. Rotation gives the identity in general. By polarization the limiting local matrix in (T3) is $4(E(d)-e I)$. Consequently the limit in (T2) is
$$
       2\int_{\mathbb S^2}\nabla f(rd)^\top(E(d)-eI)
                                      \nabla f(rd)\,d\sigma(d).     \tag{T4}
$$
The limiting squared norm of $F\Omega$ is $\int f(rd)^2\,d\sigma(d)$.

## Removing the radial derivative

For a real spherical harmonic $Y$ of degree $\ell$, let $P$ be its homogeneous harmonic extension. Choose
$$
       f(x)=r^{-\ell}P(x)
           \left(1+\frac{\ell}{2}\left(1-\frac{|x|^2}{r^2}\right)\right).
$$
Then $f(rd)=Y(d)$ and $\nabla f(rd)=r^{-1}\nabla_{\mathbb S^2}Y(d)$ is purely tangential. Using $\int|\nabla_{\mathbb S^2}Y|^2=\ell(\ell+1)\int Y^2$ in (T4) gives the first coefficient in (T1) after normalization.

Finally the map $Y\mapsto F\Omega$ intertwines spin rotations by symmetrization and singlet invariance. The complexified harmonics form the irreducible spin-$\ell$ representation. Hence this map is either zero or its image has exactly that spin. Its limiting norm for any fixed nonzero $Y$ excludes the zero case for large $L$. A unit translation negates $X$, so relative to $\Omega$ the translation eigenvalue in each direction is $(-1)^\ell$. The variational principle in this joint sector proves (T1).
