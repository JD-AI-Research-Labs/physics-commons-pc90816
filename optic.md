# Joining the two optical modes at zero

This is a local result for the magnetic Maxwell problem of [PC-90816](https://github.com/OpenRSI-Foundation/physics-commons/issues/6392). The spectral variable $\lambda$ is squared frequency. Products of complex vectors use the bilinear dot product unless explicitly stated otherwise.

Let $D_0$ be the effective dielectric matrix. For constant $e$ define it by
$$
 D_0 e=\langle\varepsilon(e+\nabla\phi_e)\rangle,\qquad
 \operatorname{div}(\varepsilon(e+\nabla\phi_e))=0,
 \qquad \langle\phi_e\rangle=0 ,
$$
where brackets denote the cell average. Positivity on mean-zero potentials gives existence and uniqueness. Testing against the other potential in the formula for $f^T D_0e$ gives symmetry and positive definiteness on real vectors. The inverse of this effective matrix in the leading magnetic dispersion agrees with [Dorodnyi and Suslina, equations (2.8)–(2.15)](https://arxiv.org/pdf/2008.03047). We derive the local holomorphic equation as well.

**Optical joining lemma.** The closure of the nonzero-frequency Bloch variety has a reduced irreducible hypersurface germ at $(k,\lambda)=(0,0)$ under any of the following conditions.

1. $D_0$ has three distinct eigenvalues. This condition is open and dense in the smooth positive scalar dielectrics.
2. The real span of the Fourier support of $\varepsilon$ has dimension two.
3. $\varepsilon(x)=\prod_{j=1}^3 f_j(x_j)$ for smooth positive one-periodic profiles, at least two of which are nonconstant. This includes examples with two or three coincident effective eigenvalues.

In each case the nonzero-frequency sheets that approach the free and electrostatic momentum hypersurfaces at zero belong to **one** irreducible component. This conclusion refers to the germs through the origin. Statements about other parts of the spectrum require a global argument.

## 1. Exact reduction

Write $d_k=-i\nabla+k$ and $p=k^Tk$. At $\lambda\ne0$ pass to $E=\varepsilon^{-1}\nabla_k\times H$. The equation is
$$
 \nabla_k\times\nabla_k\times E=\lambda\varepsilon E .
$$
Conversely a nonzero distributional $L^2$ solution yields a nonzero magnetic field $H=\nabla_k\times E$. It satisfies the magnetic equation and $\nabla_k\cdot H=0$. Adding $-\nabla_k\nabla_k\cdot$ makes that equation elliptic, so $H$ is smooth.

On the mean-zero modes $G\in2\pi\mathbb Z^3\setminus\{0\}$ put $q=k+G$ and use the Fourier multipliers
$$
 \Pi_q=qq^T/(q^Tq),\qquad R_q=(I-\Pi_q)/(q^Tq).
$$
They give bounded holomorphic operators $\Pi,R$ on the mean-zero $L^2$ space for all sufficiently small $k$, since $|q^Tq|\ge |G|^2/2$ there. Write $Q$ for removal of the mean. For $E=e+u$, $\langle E\rangle=e$, the nonconstant-mode equations are equivalent at nonzero $\lambda$ to
$$
 (I-\Pi)u+\Pi Q\varepsilon(e+u)-\lambda R Q\varepsilon(e+u)=0.       \tag{O1}
$$
Indeed the longitudinal part is the dielectric divergence constraint and the transverse part is the inverted double curl. At the origin, the operator on $u$ first determines its transverse part and then its longitudinal part by the compression $\Pi Q\varepsilon\Pi$ on the longitudinal space. There $\Pi$ is orthogonal and the compression is bounded below by $\min\varepsilon$. Thus (O1) determines $u$ uniquely and holomorphically near the origin, also at $\lambda=0$.

Define $D(k,\lambda)e=\langle\varepsilon(e+u)\rangle$. At the origin $u$ is a periodic gradient and (O1) gives $D(0,0)=D_0$. Thus $A=D^{-1}$ is holomorphic near zero. The remaining matrix is $pI-kk^T-\lambda D$. Its determinant divided by $-\lambda\det D$ gives
$$
 F(k,\lambda)=\lambda^2-\lambda\bigl(p\operatorname{tr} A-k^TAk\bigr)
                  +p\,k^T\operatorname{adj}(A)k .                      \tag{O2}
$$
This follows by expanding the determinant and using $\operatorname{adj}(pI-kk^T)=pkk^T$. Put $B(k)=D(k,0)$. Then
$$
 F(k,0)=\frac{p\,s(k)}{\det B(k)},\qquad s(k)=k^T B(k)k .               \tag{O3}
$$
In particular $F$ has no factor $\lambda$, and its zero set is exactly the local closure from $\lambda\ne0$. Indeed at nonzero $\lambda$ any kernel vector must have $e\ne0$ by (O1), and no component of the hypersurface lies in $\{\lambda=0\}$. This closure does not include arbitrary static gradients.

At $\lambda=0$, (O1) means $e+u=e+d_k w_e$ with $w_e$ mean-zero and $d_k\cdot\varepsilon(e+d_kw_e)$ constant. Taking $e=k$ gives the field $d_k(1+w_k)$. Its constant divergence residual in the $d_k$ convention is $s(k)$. This is precisely the scalar Schur complement for
$$
 d_k\cdot\varepsilon d_k=-\nabla_k\cdot\varepsilon\nabla_k
$$
on constants, since the mean-zero compression remains invertible from mean-zero $H^1$ to its dual by the coercive bound at $k=0$. Also $B(k)^T=B(-k)$. To see this, integrate
$(f+d_{-k}w_f(-k))^T\varepsilon(e+d_kw_e(k))$. Either corrector can be removed separately by integration by parts against a constant divergence.

## 2. Biaxial leading polynomial and genericity

Give momentum weight one and $\lambda$ weight two. The initial polynomial of (O2) has weight four and is obtained by replacing $A$ by $A_0=D_0^{-1}$. Its constant coefficient in $\lambda$ is the product of $p$ and $k^T\operatorname{adj}(A_0)k$, both irreducible quadratics of rank three. Any nontrivial factorization of the monic polynomial must be into two monic factors linear in $\lambda$. Their constant terms have degree two by weighted homogeneity, so they are proportional to those two quadratics in some order. In principal axes, with $a_j$ the eigenvalues of $A_0$, the linear coefficient would require
$$
 \operatorname{tr}A_0-a_j=c+d/a_j,\qquad j=1,2,3,
$$
for common constants $c,d$. Multiplying by $a_j$ gives a quadratic equation with at most two roots. Hence the initial polynomial is irreducible for three distinct eigenvalues. Since initial forms multiply, $F$ is then irreducible even as a convergent power series.

The effective matrix depends continuously on the positive coefficient in the uniform norm and real analytically on affine paths through positive coefficients, by inversion in (O1). For products $\prod_j f_j(x_j)$ one has
$$
 D_0=\langle\varepsilon\rangle\operatorname{diag}(m_1,m_2,m_3),
 \qquad m_j=(\langle f_j\rangle\langle f_j^{-1}\rangle)^{-1}.
$$
Indeed the corrected field in direction $j$ is $e_j/(f_j\langle f_j^{-1}\rangle)$, with $e_j$ the unit coordinate vector. Choosing $f_j=1+a_j'\cos(2\pi x_j)$ with $0<a_1'<a_2'<a_3'<1$ gives $m_j=\sqrt{1-(a_j')^2}$ by the tangent half-angle substitution. Join any given dielectric to this example by a line segment. The discriminant of the effective matrix is analytic and nonzero at the far end, hence nonzero arbitrarily close to the given coefficient. The resulting approximation converges in every smooth seminorm. This proves openness and density. A layered dielectric has the arithmetic mean as an eigenvalue on the entire plane transverse to its layers, so it cannot pass the distinct-eigenvalue test.

## 3. A static intersection test

Each of $p,s$ is irreducible as a germ, by its quadratic initial form of rank three. If $F$ splits into two nonunits in the local analytic ring, restriction to $\lambda=0$ gives, up to units, exactly one of these germs in each factor by (O3) and unique factorization. This argument also allows associated germs. Consequently
$$
 F_\lambda(k,0)=0\quad\text{on}\quad p=s=0
$$
near the origin. But at these intersections (O2) gives
$$
 F_\lambda(k,0)=k^TB(k)^{-1}k
   =\frac{(B(k)^Tk)^T B(k)k}{\det B(k)},                             \tag{O4}
$$
using $\operatorname{adj} B=B^2-(\operatorname{tr} B)B+(\operatorname{tr}\operatorname{adj} B)I$. For nonzero null $k$, the two vectors in the numerator belong to $k^\perp$. The induced bilinear form on $k^\perp/\mathbb C k$ is nondegenerate of dimension one. Therefore the numerator is nonzero if neither vector is proportional to $k$. Finding such intersections arbitrarily close to zero suffices for irreducibility.

## 4. Fourier support spanning a plane

Suppose the real span $W$ of the Fourier support of $\varepsilon$ has dimension two. Write $c=\langle\varepsilon\rangle$ and let $n$ be a real unit normal to $W$. Translation along $n$ preserves $\varepsilon$, as well as $f=\sqrt\varepsilon$ and $\Phi=\Delta f/f$. At $k=0$,
$$
 c\,|e|^2-e^TD_0e=\langle\varepsilon|\nabla\phi_e|^2\rangle
 \qquad(e\in\mathbb R^3).
$$
Equality of $e^TD_0e$ with $c\,|e|^2$ occurs exactly for $e$ parallel to $n$, since it requires $e\cdot\nabla\varepsilon=0$. Hence $c$ is a simple eigenvalue. By §2 we need only consider $D_0=a I_W\oplus c$ with $a<c$.

For $k$ in the complexified plane, $B(k)n=cn$ by (O1), since $d_k\cdot(\varepsilon n)=0$. The transpose relation gives
$B(k)=B_W(k)\oplus c$. We first show that on either complex null line $k=t\zeta$ in the plane, $s(t\zeta)$ does not vanish identically near zero. Write $\zeta=v+iw$ for orthonormal real $v,w\in W$.

Work in the scalar Fourier subspace with frequencies in the rank-two lattice $\Lambda=W\cap 2\pi\mathbb Z^3$. It is invariant under the scalar operators, and
$$
 d_k\cdot\varepsilon d_k=f(-\nabla_k\cdot\nabla_k+\Phi)f .
$$
The mean-zero scalar corrector defining $s(k)$ lies in this subspace by uniqueness. Thus if $s(t\zeta)$ vanished identically near zero, the operator inside the parentheses, restricted to this subspace, would be singular for every complex $t$ by the analytic Fredholm theorem. The family has fixed $H^2$ domain and index zero by compact lower-order perturbation of the shifted Laplacian.

To exclude this, choose $R<|t|<2R$ for arbitrarily large $R$ so that
$$
 \big||G|^2+2t\zeta\cdot G\big|>\sqrt R
 \quad (G\in\Lambda\setminus\{0\}).
$$
Indeed $|\zeta\cdot G|=|G|$. Frequencies with $|G|>5R$ already satisfy the bound. The others exclude discs of radii $\sqrt R/(2|G|)$ of total area $O(R\log R)$ by rank-two lattice counting. The annulus has area $3\pi R^2$. For such $t$ the nonconstant block with the bounded potential included has inverse of $L^2$ norm $O(R^{-1/2})$ by a Neumann series. The constant-mode Schur complement tends to $\langle\Phi\rangle=\langle|\nabla\log f|^2\rangle>0$. This proves the asserted nonvanishing.

Now suppose $F$ factors. Since $F(0,\lambda)=\lambda^2$, its two factors vanish simply in $\lambda$ at $k=0$. The implicit function theorem and (O3) give their roots as $p\,u(k)$ and $s(k)\,v(k)$ with holomorphic units $u,v$. Here $u(0)=1/a$, since the initial polynomial from §2 is
$$
 (\lambda-p/a)
 \left(\lambda-\frac{k_W^Tk_W}{c}-\frac{(n^Tk)^2}{a}\right)
$$
with $k_W$ the planar component. At a small nonzero point of the null line with $s(k)\ne0$, differentiate $F(k,p\,u(k))=0$ normally to the cone, taking $p$ as coordinate. The two-dimensional inverse formula yields
$$
 0=\frac{s(k)}{\det B(k)}+u(k)F_\lambda(k,0),
 \qquad
 F_\lambda(k,0)=k^T B_W(k)^{-1}k=-\frac{s(k)}{\det B_W(k)} .
$$
Thus $u(k)=1/c$ along the line wherever $s(k)\ne0$, forcing $u(0)=1/c$. This contradicts $a<c$.


## 5. Products with repeated effective eigenvalues

For a single positive profile $f$ let $\nu(t)$ be the small eigenvalue with periodic factor $u$ solving
$$
 (-i\partial_x+t) f(-i\partial_x+t)u=\nu(t)f u,\qquad\langle u\rangle=1 .
$$
It is analytic at zero by the simple constant kernel and the gap on its complement, and even by complex conjugation at real $t$. Write $h=\langle f^{-1}\rangle^{-1}$. The change $dy/dx=h/f$ preserves period and Bloch multiplier. In the new coordinate the quasiperiodic equation becomes a string equation. After taking out $e^{ity}$ its periodic factor $v$ satisfies
$$
 (-i\partial_y+t)^2 v=\nu(t)\rho v,\qquad
 \rho(y)=f(x(y))^2/h^2,\qquad \langle\rho\rangle_y=\langle f\rangle_x/h .
$$
Normalize $v$ to mean one. The nonconstant modes give
$v-1=\nu(t)(-\partial_y^2)^{-1}Q\rho+O(|t\nu(t)|+|\nu(t)|^2)$
in $L^2$, by inverting on those modes at zero. The mean equation $t^2=\nu(t)\langle\rho v\rangle$ and evenness give
$$
 \nu(t)=m t^2+\beta t^4+O(t^6),\qquad
 m=h/\langle f\rangle,\qquad
 \beta=-m^3\sum_{n\ne0}\frac{|\widehat\rho_n|^2}{(2\pi n)^2}.         \tag{O5}
$$
In particular $\beta<0$ for every nonconstant profile.

For the product dielectric use these one-dimensional data with subscripts $j$. Denote by $g_j$ the analytic germ satisfying $g_j(t^2)=\nu_j(t)$. Whenever $\sum_j g_j(k_j^2)=0$, the product $W=\prod_j u_j$ solves the scalar electrostatic equation with mean one, by separation of variables. Thus $s(k)=0$ and $B(k)k=\langle\varepsilon d_k W\rangle$. Integrating each one-dimensional equation gives
$$
 B(k)k=\left(\prod_j\langle f_j u_j\rangle\right)
      \left(\frac{\nu_j(k_j)}{k_j}\right)_{j=1}^3.                       \tag{O6}
$$
Ratios extend analytically at zero. The prefactor is nonzero near zero. The transpose relation and evenness of $\nu_j$ give the same direction for $B(k)^T k$. It suffices to find arbitrarily small triples $x_j=k_j^2\ne0$ with
$$
 \sum_j x_j=0,\qquad \sum_j g_j(x_j)=0,
 \qquad \text{the three ratios }g_j(x_j)/x_j\text{ not all equal}.     \tag{O7}
$$

If $m_1=m_2=m\ne m_3$, after a possible permutation, both first profiles are nonconstant. Indeed $m_j=1$ exactly for constant profiles by Cauchy–Schwarz, and at least two profiles vary. Set $x_1=t$, $x_2=-t-x_3$. The second equation in (O7) has a unique small solution by the implicit function theorem, with
$$
 x_3=-\frac{\beta_1+\beta_2}{m_3-m}t^2+O(t^3).
$$
All three entries are nonzero for small nonzero $t$ and the third ratio has a different limit.

If $m_1=m_2=m_3=m$, all three profiles are nonconstant. Put $(x_1,x_2,x_3)=t(1,v,-1-v)$. Divide the second equation of (O7) by $t^2$. At zero the resulting analytic equation is
$$
 \beta_1+\beta_2v^2+\beta_3(1+v)^2=0 .
$$
All three coefficients $\beta_j$ are strictly negative, so the two roots are simple nonreal numbers. Continue either by the implicit function theorem. All entries are again nonzero for small nonzero $t$. The first two ratios in (O7) have different linear coefficients $\beta_1$ and $\beta_2v(0)$. Thus (O4) gives the claimed joining even in the isotropic effective case. Two varying factors also directly rule out layering, since the nonzero Fourier support then contains two independent axial frequencies.

## 6. From a germ to a common component

For clarity, removal of the static slice cannot separate the two sheets found here. By $F(0,\lambda)=\lambda^2$ and Weierstrass preparation, $F$ is a unit times a monic quadratic in $\lambda$ over a sufficiently small momentum ball. Remove from the ball the zeros of its discriminant and constant coefficient, neither identically zero by irreducibility. The remaining base is connected. If the two-sheeted covering over it were disconnected, it would consist of two holomorphic sections. They are bounded by the polynomial root bound on a smaller ball, so removable singularities extend them holomorphically to zero, contradicting irreducibility of the germ.

The resulting connected smooth set lies in one global irreducible component of $B_\varepsilon$. It is dense in the local hypersurface before removal of $\lambda=0$ by continuity of the roots, and the exceptional set above the removed base has dimension at most two because the projection is finite. Thus every local nonzero-frequency branch belongs to that component. Equivalently, any two global irreducible hypersurface components of the extended variety incident with the free and electrostatic germs in (O3) at the origin must coincide. In the original space with $\lambda\ne0$ the same conclusion holds for components approaching these germs. Reciprocal lattice translation gives the corresponding statement at every translated origin.

In particular, for the extension $M$ in [the divisor reduction, (R2)](reduction.md), the multiplicity at this irreducible germ is one. Indeed its support is the local closure since there is no vertical component at zero. Restrict a local defining function to $\lambda=0$. By (R2) it gives $p\,s(k)$ up to a unit, which already equals the restriction of $F$ up to a unit by (O3). Hence no higher power of $F$ occurs.
