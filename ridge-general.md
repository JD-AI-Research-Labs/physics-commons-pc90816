# A trigonometric profile plus an arbitrary transverse profile

In [the axial obstruction (I7)](intersection.md), a single nonconstant trigonometric polynomial can suffice to rule out the splitting (I1). Suppose the positive non-layered function $f=\sqrt\varepsilon$ has the form
$$
 f(x)=F(G\cdot x)+g(x)
$$
where $0\ne G\in2\pi\mathbb Z^3$, $F$ is a real nonconstant trigonometric polynomial of period $2\pi$, and $g$ is smooth and real with Fourier support in a real linear plane $W$ not containing $G$. No orthogonality or primitivity is required. We prove that the physical Bloch variety is irreducible modulo reciprocal translations.

Write $d=|G|$, $n=G/d$, $t=G\cdot x$, and use $V(t)$ for the axial projection of $\Phi_+=\Delta f/f$. The axial projections of $f$ and $\Phi_+$ are
$$
 F(t)+\langle g\rangle,\qquad
 V(t)=\int_{\mathbb T^3}
 \frac{d^2 F''(t)+\Delta g(y)}{F(t)+g(y)}\,dy . \tag{U1}
$$
Indeed $t$ and the angles corresponding to a lattice basis of $W\cap2\pi\mathbb Z^3$ have joint uniform distribution by independence of the frequency vectors. This means that the torus homomorphism to those angles is surjective and sends Haar measure to Haar measure. Since the variables vary independently, $\min F+\min g>0$. In the Fourier series in these angles only terms constant in the transverse variables can give frequencies parallel to $G$. This proves (U1), including when $G$ is imprimitive.

Assume (I1). By (I7) there is a constant $b$ and a finite set $S\subset\mathbb R\setminus\{0\}$ such that, in the lifted real coordinate $t$,
$$
 F(t)+\langle g\rangle=b+\sum_{s\in S}u_s(t),\qquad
 -d^2u_s''-2isd\,u_s'+V(t)u_s=0. \tag{U2}
$$
All summands with a given $s$ can be combined.

## Continuing the axial equation

Write $F(t)=P(z)$ for $z=e^{it}$. The Laurent polynomial $P$ has poles of equal order $m\ge1$ at $0,\infty$ by reality. Let $U$ be the connected component of
$$
 \{z\in\mathbb C^*: P(z)\notin[-\max g,-\min g]\}
$$
containing the unit circle. It contains a punctured neighborhood of zero. Indeed, otherwise $U$ would avoid an entire punctured neighborhood of zero, since there $|P|$ is large and that neighborhood is connected. By the symmetry $P(1/\overline z)=\overline{P(z)}$ it would also avoid a neighborhood of infinity. On the compact closure of $U$, $\operatorname{Im}P$ would then be continuous, harmonic in the interior and zero on the boundary. The maximum principle would make $P$ real throughout $U$, impossible for a nonconstant holomorphic function.

The integral in (U1) is holomorphic on $U$ in the variable $z$, with $F''$ replaced by $-(z\,d/dz)^2P$. The denominator stays uniformly away from zero on each compact subset. Near zero, divide numerator and denominator by $P(z)$. This gives a holomorphic extension of $V$ across zero and
$$
 V(0)=-d^2 m^2, \qquad P(z)=c_{-m}z^{-m}(1+O(z)),\qquad c_{-m}\ne0 ,
$$
where $V(0)$ now denotes the value in the $z$ coordinate. The solutions of (U2) for real $t$ extend as analytic germs by their equations. Continue them along a path in $U$ from the unit circle to a small positive $z$, then along the positive ray towards zero. The identity of their sum with the Laurent expression continues along the same path. No global single-valuedness of the individual summands is needed.

## Leading exponents

In the $z$ coordinate the equation is
$$
 \left((z\,d/dz)^2+2(s/d)(z\,d/dz)+V(z)/d^2\right)u_s=0 .
$$
Its two exponents at zero are
$$
 r_\pm(s)=-s/d\pm\sqrt{(s/d)^2+m^2},\qquad r_-<0<r_+.
$$
Every solution either tends to zero on the positive ray or has leading term $c_s z^{r_-(s)}$ with $c_s\ne0$. To see this even in the case of integral exponent difference, first solve for $u_+=z^{r_+}(1+\sum_{j\ge1}a_j z^j)$. With $a_0=1$ and $V(z)/d^2=-m^2+\sum_{l\ge1}v_l z^l$, the recurrence is
$$
 j(j+r_+-r_-)a_j=-\sum_{l=1}^j v_l a_{j-l}.
$$
It converges by choosing $\rho>0$ with $\sum_{l\ge1}|v_l|\rho^l<1$ and inducting on $|a_j|\rho^j\le1$. A second solution by reduction of order is
$$
 u_+(z)\int_{z_0}^{z}\frac{x^{-1-2s/d}}{u_+(x)^2}\,dx
   \ \sim\ \frac{z^{r_-}}{r_--r_+}
$$
on the positive ray, with $z_0$ sufficiently small. This proves the claimed alternatives.

The negative exponent is strictly decreasing in real $s$ and equals $-m$ only at $s=0$. Thus among the unbounded summands of (U2) the most negative leading exponent cannot cancel, and it cannot be $-m$. If there are no unbounded summands the right hand side stays bounded. Both conclusions contradict the pole of $P$. The splitting is excluded, proving the claim by [G4](global.md).
