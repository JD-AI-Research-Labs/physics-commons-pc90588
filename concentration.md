# Deviations of arbitrary samples from the torus magnetization

In a fixed spin direction, the magnetization of a large sample concentrates around the **random** whole-torus magnetization. For every even $L\ge4$, every nonempty $A$ of size $m$ and $0\le\epsilon\le1$,
$$
    \Pr_{\Omega_L}(|X_A^x-X_L^x|\ge\epsilon)
       \le 2\exp\left(-\frac{\epsilon^2\sqrt m}{2\sqrt2}\right).    \tag{C1}
$$
The two measured components commute. Here $X_A^x$ and $X_L^x$ are the averages in [the law](law.md). The same statement holds on every axis. This estimate uses no external numerical input.

More generally, for a real mean-zero site function $g$ and $X(g)=\sum_j g(j)T_j^x$, let $K$ be the Laplacian of [the comparison](bridge.md), with negative powers taken on the mean-zero space. Then
$$
      \log\langle e^{tX(g)}\rangle_L
          \le \frac{t^2}{\sqrt2}\,(g,K^{-1/2}g)
               \qquad (t\in\mathbb R).                     \tag{C2}
$$
The right hand side uses the same quadratic form as the second-moment infrared estimate.

For a real $f$ of sup norm at most $\sqrt2$, tilt the ground vector by $e^{X(f)/2}$ and normalize. As in (L3), average the conjugations of the Hamiltonian by that exponential and its inverse. Each transverse bond term in the $x$ basis has norm $1/2$ and is multiplied by $\cosh((f_i+f_j)/2)$, because the bond connects opposite sublattices. Since the averaged operator has expectation $E_{0,L}$ in the tilted vector, its energy excess satisfies
$$
  \delta_f\le \frac12\sum_{\langle i,j\rangle}
               \left(\cosh\frac{f_i+f_j}{2}-1\right)
           \le\frac18\sum_{\langle i,j\rangle}(f_i+f_j)^2
           \le\|f\|_2^2 .
$$
Here we used $\cosh z-1\le z^2$ for $|z|\le\sqrt2$ and degree four. Indeed the first term of $(\cosh z-1)/z^2$ is $1/2$ and the remaining ratios are at most $1/6$. By Gaussian domination as in (R2) of [the lower tail estimate](lower_tail.md), the tilted means $v_i=\langle T_i^x\rangle_f$ satisfy $(v,Kv)\le 2\delta_f$.

Now take $f_s=t e^{-s\sqrt K}g$ for $s\ge0$. This path goes to zero. First suppose $|t|\|g\|_\infty\le\sqrt2$. Then $\|f_s\|_\infty\le\sqrt2$ for all $s$. Indeed $K=4(I-P)$ with $P$ the nearest-neighbor transition matrix. The binomial series gives $\sqrt K=2(I-Q)$ with $Q=\sum_{n\ge1}a_n P^n$ for $a_n>0$, $\sum_n a_n=1$, by expanding $1-\sqrt{1-z}$ and taking $z\uparrow1$. Thus the series is absolutely convergent even at the spectral endpoints, and $e^{-s\sqrt K}$ is a convex combination of powers of the stochastic matrix $Q$.

Since all $X(f_s)$ commute, for $F(s)=\log\langle e^{X(f_s)}\rangle_L$,
$$
         |F'(s)|=|(\sqrt K\,v,f_s)|
               \le\sqrt{2\delta_{f_s}}\|f_s\|_2
               \le\sqrt2\,\|f_s\|_2^2 ,
$$
using the means tilted at $f_s$. Integrate to infinity. Spectral decomposition gives $\int_0^\infty \|f_s\|_2^2\,ds=t^2(g,K^{-1/2}g)/2$, proving (C2) under the temporary assumption.

To remove the sup-norm restriction put $h=tg$, $c=1/\sqrt2$ and $D(a)=(a,K^{-1/2}a)$ on mean-zero vectors. On the compact cube $\|u\|_\infty\le1/2$ choose a maximizer of
$$
          (u,h)-\frac1{4c}(u,\sqrt K\,u)
$$
and set $p=\sqrt K\,u/(2c)$. Then $p$ has mean zero and $\|p\|_\infty\le1/c=\sqrt2$ because $\sqrt K=2(I-Q)$. The gradient at the maximizer is $h-p$, hence $(u,h-p)=\|h-p\|_1/2$ by the directional derivative toward any point of the cube. Since $X(p)$ and $X(h-p)$ commute and $\|X(h-p)\|\le\|h-p\|_1/2$,
$$
  \log\langle e^{X(h)}\rangle_L
          \le cD(p)+(u,h-p)
          = cD(h)-cD(h-p)
          \le cD(h).
$$
Here $u$ agrees with $2c K^{-1/2}p$ up to an additive constant. This proves (C2) for unrestricted $t$.

Finally take $g=\mathbf1_A/m-1/N$. The shell estimate in §2 of [the comparison](bridge.md) gives $(g,K^{-1/2}g)\le1/\sqrt m$, since the nonzero Fourier coefficients in the orthonormal basis have moduli $|w(k)|/\sqrt N$. Also $\|g\|_\infty\le1/m$. Markov's inequality with $t=\pm\epsilon\sqrt{m/2}$ proves (C1).
