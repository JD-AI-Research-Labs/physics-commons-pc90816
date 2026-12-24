# A rationality constraint on the static response

We sharpen the obstruction in [the static argument](intersection.md). Keep its hypotheses, including the hypothetical splitting (I1). The solution of the milestone is independent of this refinement. Write $b=\langle\Phi_+\rangle>0$, $m=\langle\varepsilon\rangle$ and
$$
 D(k)=\prod_{p\in\mathcal P}\big(1+2 k\cdot p/|p|^2\big),\qquad d=|\mathcal P|.
$$
Then $D(k)(R(k)-m)$ is the restriction to $k^2=0$ of a polynomial of degree at most $d-2$ (zero for negative degree). The central point is controlling growth near complex resonances, where the resolvent in (I2) need not be bounded.

## 1. Typical points on a ray

Take $k=t\zeta$ for a fixed complex null vector $\zeta$ of Hermitian norm one such that $\zeta\cdot p\ne0$ for every nonzero reciprocal lattice vector $p$. These directions are dense by countable point avoidance on the projective conic. Use a constant real unit vector $e$ perpendicular to both real and imaginary parts. For a sufficiently large **fixed** $M$ call $t$ good if
$$
 \big||p|^2+2t\zeta\cdot p\big|>M \qquad(p\ne0).
$$
In the disk $|t|\le T$ the area fraction of bad points is $o(1)$. For each $p$ with $|p|^2>2M$ the excluded disk has radius $M/(2|\zeta\cdot p|)$ and can meet the disk in question only when $2T|\zeta\cdot p|\ge |p|^2/2$. Its area fraction is bounded by $4M^2/|p|^4$, summable in dimension three. For every fixed $p$ it tends to zero, including the finitely many remaining modes.

At good points the inverse of $L(k)$ is uniformly bounded in $L^2$. Eliminate the nonconstant modes by a Neumann series. The constant Schur complement differs from $b$ by at most $\|\Phi_+\|_\infty^2/(M-\|\Phi_+\|_\infty)$, less than $b/2$ by choice. Moreover $L(k)^{-1}$ tends strongly to the projection on constants divided by $b$ there as $|t|\to\infty$. The eliminated inverse tends strongly to zero by truncating the input, using the diverging diagonal on each fixed nonzero mode and the uniform bound on the Neumann factor. Back substitution proves the assertion.

Define $U(k)=D(k)(R(k)-m)$. It is holomorphic on the punctured cone by the simple-pole bound in §2 of the static argument. It extends holomorphically to zero. For instance pull back by the quadratic parametrization
$$
 (u,v)\mapsto (u^2-v^2,i(u^2+v^2),2uv).
$$
The pullback extends by Hartogs and is even under simultaneous negation. Its power series is therefore a convergent series in $u^2,uv,v^2$ near zero, which are linear in the three coordinates of the cone. In particular $U(t\zeta)$ is entire.

## 2. A coarse growth bound

For clarity we prove a finite-order bound without using regularized determinants. Fix a good point $t_*$. On $|t|\le 5T$ compress $L(t\zeta)$ to the modes $|p|\le 30T$ by eliminating the exterior, for $T$ large. The exterior diagonal has modulus at least $|p|^2/2$, so the eliminated inverse is holomorphic of norm $O(T^{-2})$. The Schur complement has dimension $O(T^3)$, norm $O(T^2)$ and determinant $q_T(t)$. At $t_*$ its inverse is uniformly bounded by compression of the full inverse, so
$$
 \log|q_T(t_*)|\ge -C T^3 .
$$
On this disk both $q_T$ and $q_T U(t\zeta)$ have log-modulus bounded above by $C T^3\log T$. For the latter use (I2), the block inverse formula and the adjugate of the Schur matrix. Its minors are bounded by the corresponding powers of the matrix norm. The identity after multiplication by $q_T$ extends across its zeros.

Average on $|t-t_*|=3T$. The mean of $\log |q_T|$ is at least $\log|q_T(t_*)|$ by subharmonicity. Hence the mean of $\log^-|q_T|$ is at most $C T^3\log T$, where $\log^-x=\max(0,-\log x)$. The same upper bound holds for the mean of $\log^+|U(t\zeta)|$ using the product estimate. Poisson majorization on $|t|\le T$ now gives
$$
 H(T):=\sup_{|t|\le T}\log^+|U(t\zeta)|=O(T^4).
$$

## 3. From typical bounds to a polynomial

On good points in $|t|\le 2T$ the uniform inverse bound gives $|U(t\zeta)|\le C(1+T)^d$. Apply the disk mean inequality for $\log^+|U|$ at every point of $|t|\le T$ with averaging radius $T$. Since the bad area fraction tends to zero, for every sufficiently large $T$,
$$
 H(T)\le C\log(2T)+2^{-6}H(2T).
$$
Iteration and the coarse growth bound give $H(T)=O(\log T)$. By Cauchy's estimates the restriction of $U$ to the ray is a polynomial.

The degree is at most $d-2$. In fact by (I4) write $f=\mu+\sum_j F_j$ with mean-zero profiles on distinct lines of real unit directions $m_j$. Set
$$
 h=\sum_j\frac{e\cdot m_j}{\zeta\cdot m_j}F_j,\quad
 g=e\cdot\nabla f=\zeta\cdot\nabla h,\quad
 L_0=-\Delta+\Phi_+ .
$$
For $L_\pm=L(\pm t\zeta)$ one has $t g=\pm i(L_\pm-L_0)h/2$. Bilinear transposition gives
$$
 4t^2\langle g L_+^{-1}g\rangle
 =\langle (L_0h)L_+^{-1}(L_0h)\rangle-\langle h L_0h\rangle .          \tag{Q1}
$$
This bounds $R-m$ by $O(|t|^{-2})$ on the unbounded good set, proving the degree bound. Every homogeneous Taylor term of $U$ of higher degree thus vanishes on a dense set of null directions and hence on the entire cone. Analytic continuation gives the stated polynomial restriction globally.

A further necessary condition follows from the same argument. Along each such ray the rational function satisfies
$$
 \lim_{t\to\infty}t^2(R(t\zeta)-m)
 =\langle h L_0h\rangle-\langle\Phi_+ h\rangle^2/b.                    \tag{Q2}
$$
Indeed evaluate (Q1) along good points using strong convergence. All products in this formula are bilinear. It is not a positivity statement for complex $h$.
