# An analyticity obstruction for sums of three profiles

Let $m_1,m_2,m_3$ be linearly independent real unit directions parallel to reciprocal vectors. Assume $m_3$ is perpendicular to the plane of $m_1,m_2$. With $x=m_1\cdot r$, $y=m_2\cdot r$, $z=m_3\cdot r$ for physical position $r$, suppose

$$
 f(r)=\sqrt{\varepsilon(r)}=X(x)+Y(y)+Z(z)
$$

with smooth nonconstant real periodic profiles on the corresponding axial circles. The periods may be taken to be $2\pi/\ell_j$ with $\ell_jm_j$ the primitive reciprocal vectors. We show that [the hypothetical splitting (I1)](intersection.md) forces **both planar profiles to be real analytic**. In the mutually orthogonal case it forces all three to be real analytic by permutation. Thus in that case any one smooth profile failing to be real analytic suffices for irreducibility modulo reciprocal translations by [the global argument](global.md).

Put $\Phi=\Delta f/f$. All angular averages below are normalized. The three angular variables are independently uniform under Haar measure, as seen by integrating their Fourier characters and using linear independence. We choose the additive constants so that

$$
 \langle\Phi X\rangle=\langle\Phi Y\rangle=\langle\Phi Z\rangle=0 .
$$

Indeed the adjustments sum to zero since $\langle\Phi f\rangle=0$ and $\langle\Phi\rangle>0$. Put $c=m_1\cdot m_2$. Then

$$
 W(x,y)=\langle\Phi\rangle_z=(X''+Y'')H(X+Y)+G(X+Y),
 \qquad
 H(t)=\left\langle\frac1{t+Z}\right\rangle_z,\quad
 G(t)=\left\langle\frac{Z''}{t+Z}\right\rangle_z .
$$

These scalar functions are analytic for real $t>-\min Z$ and $H$ is strictly decreasing. The arguments stay strictly in this interval by positivity of $f$. No analyticity of $Z$ is required.

## A finite set of Fourier lines

For a frequency $p=\alpha m_1+\beta m_2$, $\alpha\in\ell_1\mathbb Z$, $\beta\in\ell_2\mathbb Z$, $\alpha\beta\ne0$, set $n=p/|p|$. Use $\zeta=(u+i m_3)/\sqrt2$ in [the further axial test (T2)](further.md), where $u$ is a real unit vector in the plane perpendicular to $n$. The coefficients $(n\cdot m_j)/(\zeta\cdot m_j)$ are real, the third being zero. The first two are proportional with a common nonzero factor to
$$
 (\alpha+c\beta)/\beta,\qquad -(\beta+c\alpha)/\alpha,
$$
by $u\cdot p=0$. In (T2) the axial profiles of mean zero can be replaced by our adjusted profiles, since adding a constant to the test function shifts the two sides equally. With our normalization the right hand side of (T2) vanishes. Taking the coefficient at $p$ gives

$$
 \alpha(\alpha+c\beta)\widehat{XW}(\alpha,\beta)
   =\beta(\beta+c\alpha)\widehat{YW}(\alpha,\beta)
$$

outside finitely many lines. Therefore

$$
 F=(\partial_x^2+c\partial_x\partial_y)(XW)
      -(\partial_y^2+c\partial_x\partial_y)(YW)
$$

has Fourier support in finitely many lines through the origin, including the coordinate axes. For each fixed $\beta\ne0$ its $y$-Fourier coefficient $F_\beta(x)$ is a trigonometric polynomial, since the horizontal slice meets each such line at most once.

## Regular equations for the profile

Fix a point $x_0$ with $X(x_0)\ne0$. Taking the $\beta$ coefficient in the last formula for $F$ gives an ordinary differential equation

$$
 F_\beta(x)=X\,H_\beta(X)\, X^{(4)}
 +\Psi_\beta(X,X',X'',X'''),\qquad
 H_\beta(X)=\left\langle e^{-i\beta y}H(X+Y(y))\right\rangle_y .
$$

Indeed only $\partial_x^2(XW)$ differentiates $X''$ twice. All remaining terms are analytic in the displayed arguments near the point, by integration over the fixed $y$ circle with denominators bounded away from zero. Since $H$ is strictly decreasing and $Y$ nonconstant, $H(X(x_0)+Y(y))$ is nonconstant. Thus some $\beta\ne0$ has $H_\beta(X(x_0))\ne0$. Taking the real or imaginary part with nonzero leading coefficient yields a regular analytic fourth-order equation. Its smooth solution $X$ is real analytic near $x_0$ by local analytic ODE existence and uniqueness.

At points with $X(x_0)=0$ use (I7) in the $m_1$ direction. The projected potential is
$$
 V(x)=X''H_1(X)+G_1(X),\qquad
 H_1(t)=\left\langle\frac{1}{t+Y+Z}\right\rangle_{y,z},\quad
 G_1(t)=\left\langle\frac{Y''+Z''}{t+Y+Z}\right\rangle_{y,z}.
$$
The functions $H_1,G_1$ are analytic near zero by $0+\min Y+\min Z>0$. Formula (I7) gives a finite sum $X=\sum_s v_s$ with
$$
 v_s''=Vv_s-2is v_s' .
$$
There is no remaining additive constant, because each equation integrated over the axial period gives $\langle Vv_s\rangle_x=0$, while $\langle VX\rangle_x=0$ and $\langle V\rangle_x>0$. Summing gives
$$
 (1-X H_1(X))X''=XG_1(X)-2i\sum_s s v_s'.
$$
The multiplier on the left equals one at the point. Solving for $X''$ and substituting in the equations for $v_s''$ gives a regular analytic system, proving analyticity there as well. Exchanging the planar axes proves the same statement for $Y$.
