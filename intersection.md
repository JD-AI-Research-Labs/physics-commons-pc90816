# Variation along the static free cone

Keep the notation of [the Maxwell reduction](reduction.md). We study the consequence of a splitting into effective divisors

$$
 M=M_{\rm f}+M_{\rm e},\qquad
 M_{\rm f}|_{\lambda=0}=[-\Delta_k],\qquad
 M_{\rm e}|_{\lambda=0}=[-\Delta_k+\Phi_+]. \tag{I1}
$$

Throughout this argument $f=\sqrt\varepsilon$ is real, positive and non-layered. Write $L(k)=-\Delta_k+\Phi_+$, $k^2=k\cdot k$, and $\langle u\rangle=\int_{\mathbb T^3}u$. We work on the punctured cone $X=\{k^2=0,\ k\ne0\}$.

## 1. The derivative of the free factor

First take $k\in X$ with $(k+p)^2\ne0$ for every nonzero reciprocal vector $p$ and with $L(k)$ invertible. Let $m$ be a local equation with multiplicities for $M$. For a normal coordinate $\tau=k^2$ put

$$
 R(k)=-\frac{\partial_\lambda m}{\partial_\tau m}(k,0).
$$

By (R2) the denominator is nonzero and the quotient is intrinsic. For any $e\cdot k=0$, $e^2=1$, the formula is

$$
 R(k)=\langle\varepsilon\rangle-
 4\left\langle (e\cdot\nabla f)\, L(k)^{-1}(e\cdot\nabla f)\right\rangle . \tag{I2}
$$

There is no conjugation in the integral. We derive (I2) without a choice of normalization of determinant lines.

On $V=\ker B$ the physical family is $A-\lambda$ with $A=K_{\varepsilon^{-1}}K_1$ as in (R3). At the point in question $K_{\varepsilon^{-1}}$ is invertible, while $K_1^{-1}=C(-\Delta_k)^{-1}$ off the free divisor because $C^2=-\Delta_k$ on $V$. Consequently the residue of $A^{-1}$ at $\tau=0$ is

$$
 \mathcal R\,v=ik\times\left\langle K_{\varepsilon^{-1}}^{-1}v\right\rangle ,
$$

as a constant field. This formula applies in local holomorphic trivializations of the constrained spaces. The result has range in $\mathbb C k$, since the mean of a divergence-free field is in $k^\perp$. The simple transverse determinant zero gives $R(k)=\operatorname{tr}\mathcal R$, with the natural inclusion of domain into target understood. Indeed, for an operator $A(\tau)$ with a simple determinant zero, a null vector $u$ and a cokernel functional $l$, the residue is $u\,l/l(A'(0)u)$. The one-dimensional Schur complement for $A-\lambda$ has normal and energy derivatives proportional to $l(A'(0)u)$ and $-l(u)$. This proves the trace rule even when the energy derivative vanishes.

Now $ik\times e=\sigma k$ for $\sigma=\pm1$, as follows by squaring the cross product with $e$. On $k^\perp$ one has $ik\times v=\sigma k(e\cdot v)$. The solution of $K_{\varepsilon^{-1}}h=k$ is
$$
 h=\sigma\varepsilon(e+D\phi),\qquad
 -B\varepsilon D\phi=e\cdot\nabla\varepsilon .
$$
Thus the trace is $\sigma e\cdot\langle h\rangle$. Integration by parts, $e\cdot k=0$ and $-B\varepsilon D=f L(k) f$ give (I2).

## 2. Possible poles under (I1)

On $X$ the ratio is meromorphic under (I1) by using a local equation of $M_{\rm f}$ alone in its definition. The regular set is nonempty by applying [the averaging lemma](line.md) with $s$ near but different from zero, since $A_0$ in (I3) is strictly positive by §3. The ratio agrees with (I2) on the indicated regular set. Poles are then possible only on the free intersections
$$
 X_p=\{k\in X:2 k\cdot p+p^2=0\},\qquad
 0\ne p\in2\pi\mathbb Z^3 .
$$
Each $X_p$ is a smooth irreducible affine conic. In coordinates transverse to $p$ the nonzero squared length is $-p^2/4$, so it is isomorphic to $\mathbb C^*$. Distinct $p$ give distinct curves. The collection is locally finite by the quadratic growth of $p^2$. The scalar free determinant has one factor $(k+p)^2$ for each resonant mode. Hence the poles along these curves have order at most one.

In fact $X_p$ is removable unless $L(k)$ is singular **identically** on $X_p$. Otherwise take a generic point of the curve at which $L$ is invertible and no third free mode is present. Formula (I2) extends holomorphically there, taking any local holomorphic unit vector $e$ orthogonal to $k$. Such a vector is obtained by projecting a fixed vector along a fixed direction with nonzero pairing with $k$, then dividing by a local square root. Equivalently, the magnetic static kernel there has dimension two, so all first derivatives of its determinant vanish. The apparent pole cancels along that irreducible curve. At crossings, cancellation is interpreted divisor by divisor on the smooth surface $X$.

Only finitely many $p$ can satisfy the identically singular alternative. We give details using the [high-momentum averaging lemma](line.md). For a unit direction $n$ parallel to a reciprocal vector, let $\ell n$ be the shortest positive reciprocal vector in that direction. Let $\mathcal H_n$ consist of Fourier modes on $\ell\mathbb Z n$, use bars on periodic functions for orthogonal projection onto that space, and write $\partial=n\cdot\nabla$. Choose a transverse complex vector $\zeta$ with $\zeta^2=0$, $\zeta\cdot\overline\zeta=1$. Set
$$
 k(s,t)=s n+t\zeta-\frac{s^2}{2t}\overline\zeta,\qquad
 e(s,t)=n-\frac{s}{t}\overline\zeta,\qquad
 A_s=-\partial^2-2is\partial+\overline{\Phi_+}
 \quad\text{on }\mathcal H_n. \tag{I3}
$$
Then $k\in X$, $e\cdot k=0$ and $e^2=1$. For $n=p/|p|$, $s=-|p|/2$ parametrizes $X_p$ as $t$ varies. If $A_s$ is invertible at this $s$, the averaging lemma at the single value $s$ gives points on $X_p$ with $L(k)$ invertible.

To see invertibility of $A_{-|p|/2}$ for sufficiently large $|p|$ uniformly over directions, put $|p|=m\ell$. The free axial entries are $\ell^2 j(j-m)$ for $j\in\mathbb Z$. Off $0,m$ they have modulus at least $\ell|p|/2$, using $m\ge1$. Since $\ell\ge2\pi$ and $\|\overline{\Phi_+}\|_\infty\le\|\Phi_+\|_\infty$, eliminating the other modes leaves the matrix
$$
 \begin{pmatrix}
 b&\widehat{\Phi_+}(-p)\\
 \widehat{\Phi_+}(p)&b
 \end{pmatrix}+O_{\varepsilon}(|p|^{-1}),
 \qquad b=\langle\Phi_+\rangle=\langle|a|^2\rangle>0.
$$
It is invertible by Fourier decay. This proves the finiteness assertion.

## 3. Spectral obstruction and Fourier support

Let $\mathcal P$ be the finite set of $p$ for which $L$ is identically singular on $X_p$. We show that (I1) forces
$$
 \operatorname{supp}\widehat f\ \subset\
 \{0\}\cup\bigcup_{p\in\mathcal P}\mathbb R p. \tag{I4}
$$
In fact, for each axial direction $n$ we get a finite-dimensional condition on $\overline f$.

First, $A_0$ is strictly positive on $\mathcal H_n$. Its quadratic form is
$$
 (v,A_0v)=\int_{\mathbb T^3}|\nabla v-av|^2
$$
by integration by parts. A zero vector of the form would be a constant multiple of $f$, but $f$ does not lie in $\mathcal H_n$. Compact resolvent gives a positive lower bound for each fixed $n$. On this axial Hilbert space let
$$
 T=A_0^{-1/2}(2i\partial) A_0^{-1/2},\qquad
 b_n=\partial\overline f,\qquad h=A_0^{-1/2}b_n.
$$
The operator $T$ is compact self-adjoint by the Sobolev mapping properties of $A_0^{-1/2}$. Its kernel is spanned by $A_0^{1/2}1$, to which $h$ is orthogonal. Since $b_n$ is real, the bilinear pairing below equals the usual Hilbert pairing with $b_n$ in the first slot. For spectral projections $P_\gamma$ of $T$,
$$
 \left\langle b_n A_s^{-1}b_n\right\rangle
 =(h,(I-sT)^{-1}h)
 =\sum_{\gamma\ne0}\frac{\|P_\gamma h\|^2}{1-s\gamma}. \tag{I5}
$$
This series is locally normally convergent away from the real discrete poles. The identity follows from the form factorization $A_s=A_0^{1/2}(I-sT)A_0^{1/2}$. In particular an active eigenvalue, meaning $P_\gamma h\ne0$, gives a genuine simple pole regardless of multiplicity.

For any such $\gamma$ let $s_0=1/\gamma$. Take a sufficiently small circle centered at $s_0$ avoiding all singularities of $A_s$ and all free resonances from **nonzero** axial modes on its circumference. In the closed disc the only possible singularity of $A_s$ is $s_0$. By the high-momentum averaging lemma on this circle there are $|t|\to\infty$ for which the right side of (I2) at (I3) converges uniformly on the circumference to
$$
 \langle\varepsilon\rangle-4\left\langle b_n A_s^{-1}b_n\right\rangle .
$$
Here $e(s,t)\to n$ and the axial projection of $n\cdot\nabla f$ is $b_n$. The contour integral of the limit is nonzero by (I5).

On the other hand, for large $|t|$ the finitely many $X_p$ with $p\in\mathcal P$ not parallel to $n$ miss the whole disc, since $\zeta\cdot p\ne0$. For $p$ parallel to $n$ the only possible intersection is $s=-p\cdot n/2$. If $s_0$ is not one of these values, shrink the circle first to exclude all of them. The left side of (I2) is then holomorphic throughout the disc by §2 and (I1), contradicting the contour integral. Thus
$$
 P_\gamma h\ne0\quad\Longrightarrow\quad
 \gamma^{-1}=-p\cdot n/2\ \text{ for some }p\in\mathcal P,\ p\parallel n. \tag{I6}
$$
If $\overline f$ is nonconstant then $h\ne0$, so at least one such $p$ must exist. This proves (I4).

More precisely, $h$ is supported on only the finitely many eigenspaces in (I6). Applying $A_0^{1/2}$ and using $A_0 v=2i\gamma^{-1}\partial v$ for $v=A_0^{-1/2}P_\gamma h$ gives
$$
 \overline f=c+\sum_{\gamma:\,P_\gamma h\ne0}
       2i\gamma^{-1} A_0^{-1/2}P_\gamma h . \tag{I7}
$$
In particular $\overline f$ is a constant plus a finite sum of solutions of the axial differential equations $A_s v=0$ at the indicated Bragg parameters.
