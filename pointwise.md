# Correlations at arbitrary diverging separations

For the same even square tori as in [the window comparison](bridge.md) write
$$
 C_L(u,v)=\langle T^x_{(0,0)}T^x_{(u,v)}\rangle_L,\qquad
 r=\|(u,v)\|_\infty
$$
using periodic distance. We prove, for $1\le r\le L/2$,
$$
            |C_L(u,v)-b_L|\le \frac{13+5\log r}{4r}.              \tag{P1}
$$
This finite-volume estimate uses only §1 of [the comparison](bridge.md). In conjunction with (B1) it gives convergence to $\mathcal M^2/12\ge27/10000$ for all separations tending to infinity simultaneously with $L$, including at distances of order $L$. The explicit error compares with the actual torus order $b_L$, without specifying a convergence rate of $b_L$ to its limit.

## 1. Transverse Fourier components

By symmetry take $u=r$. With $p,k$ the two centered frequency indices of (B2), put
$$
 c_k(u)=\frac{1}{L^2}\sum_p S_L(p,k)e^{2\pi\mathrm i p u/L},\qquad
 C_L(u,v)=\sum_k c_k(u)e^{2\pi\mathrm i k v/L}.
$$
By both coordinate reflection symmetries $c_k$ is real and even. Reflection positivity across the bond from $0$ to $1$ in the first coordinate gives
$$
             [c_k(i+j+1)]_{0\le i,j<L/2}\succeq 0 .               \tag{P2}
$$
Indeed use $O_i=L^{-1}\sum_y e^{2\pi\mathrm i k y/L}T^x_{(-i,y)}$ on the left. Reflection sends $-j$ to $1+j$ and conjugates the phase. The matrix of $\langle O_i\Theta(O_j)\rangle_L$ is (P2) by translation invariance.

In particular the odd sequence $c_k(1),c_k(3),\ldots,c_k(L-1)$ is nonnegative. It is convex by testing (P2) with $e_i-e_{i+2}$, which gives $c_k(2i+1)-2c_k(2i+3)+c_k(2i+5)\ge0$ whenever $i+2<L/2$. Since it is symmetric about $L/2$, the entries for odd arguments up to $L/2$ are nonincreasing. At even $2\le u\le L/2$ the adjacent two-by-two principal submatrix with off-diagonal entry $c_k(u)$ gives
$$
                 |c_k(u)|\le \sqrt{c_k(u-1)c_k(u+1)}
                              \le c_k(u-1).
$$
The second inequality includes $u=L/2$ by symmetry when that is even.

Thus, for $n=\lceil r/2\rceil$,
$$
         |c_k(r)|\le\frac1{n^2}\sum_{a,b=0}^{n-1} c_k(1+2(a-b)).
$$
The arguments on the right are odd and have absolute value at most $2n-1$, the largest odd integer at most $r$. If $W(p)=n^{-1}\sum_{a=0}^{n-1}e^{4\pi\mathrm i p a/L}$, the bound is at most
$$
                   \frac1{L^2}\sum_p S_L(p,k)|W(p)|^2.            \tag{P3}
$$
Here we used $S_L\ge0$ and dropped the unit-modulus phase from the shift by one. We have $|W|\le1$ and $\sum_p|W(p)|^2=L/n$ since the $n$ positions with step two are distinct modulo $L$.

## 2. Summation

For $k=0$ use (B2) directly:
$$
              |c_0(r)-b_L|\le\frac{1+\log(L/2)}{2L}
                                  \le\frac{1+\log r}{4r}
$$
by $L\ge2r$ and monotonicity. For the other $k$, sum (P3) using (B2). Set $J=\lfloor L/n\rfloor$. For $0<|k|\le J$ bound the reciprocal radius by
$$
 \frac1{\max(|k|,|p|)}\le
 \frac1{J+1}+\left(\frac1{\max(|k|,|p|)}-\frac1{J+1}\right)_+ .
$$
For the constant term use the one-dimensional Parseval identity above and at most $2J$ transverse frequencies. For the positive part use $|W|\le1$ and the shell count from §2 of [the comparison](bridge.md). This gives
$$
     \sum_{0<|k|\le J}|c_k(r)|
          \le \frac1{4L}\left(\frac{2J L}{(J+1)n}+4J\right)
          \le \frac{3}{2n}.
$$
For $|k|>J$ replace the reciprocal radius by $1/|k|$ and again use Parseval, to get
$$
        \sum_{|k|>J}|c_k(r)|
           \le\frac1{2n}\sum_{s=J+1}^{L/2}\frac1s
           \le\frac{\log n}{2n}.
$$
The sum is empty if $J\ge L/2$, and otherwise $J\ge L/(2n)$. Combining the bounds, using $r/2\le n\le r$, proves (P1).
