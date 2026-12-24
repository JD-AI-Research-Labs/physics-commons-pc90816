# Arbitrarily many directions with common minima

Here is an application of [the axial obstruction (I7)](intersection.md) to a full-rank class. Assume, after translating the origin, that
$$
 f=\sqrt\varepsilon=c+\sum_{G\in S}a_G(1-\cos(G\cdot x)),\qquad
 c>0,\quad a_G>0 ,
$$
for a finite subset $S\subset2\pi\mathbb Z^3\setminus\{0\}$ spanning $\mathbb R^3$. The vectors can have different lengths and need not be orthogonal, primitive or independent. We prove that the splitting (I1) is impossible. This includes $f=\mu+\sum_{i=1}^3a_i\cos(G_i\cdot x+\theta_i)$ for independent $G_i$, $a_i>0$ and $\mu>\sum_i a_i$, since one can then translate all three phases to $\pi$.

## 1. Constants in the axial equations

Set $\mu=\langle f\rangle=c+\sum_G a_G$ and $\Phi=\Delta f/f$. Choose one real unit vector $n$ on each distinct line represented by $S$, forming a set $\mathcal N$ of size $d$. For $n\in\mathcal N$ let $F_n,V_n$ be the axial projections of $f,\Phi$ respectively, expressed in the longitudinal coordinate $r=n\cdot x$. Suppose (I1) holds. By (I7),
$$
 F_n(r)=b_n+\sum_{s\in S_n}u_s(r),\qquad
 -u_s''-2is u_s'+V_n u_s=0,                                    \tag{J1}
$$
where $S_n$ is finite, all functions are periodic with the axial period, and scalar coefficients are absorbed in the solutions. Integration gives $\langle\Phi(F_n-b_n)\rangle=0$, since the integral of a derivative vanishes and $F_n$ is axial. Now $\sum_n F_n=f+(d-1)\mu$ and $\langle\Phi f\rangle=\langle\Delta f\rangle=0$. Since $\langle\Phi\rangle=\langle|\nabla\log f|^2\rangle>0$, we obtain
$$
 \sum_{n\in\mathcal N} b_n=(d-1)\mu.                             \tag{J2}
$$

## 2. A logarithmic singularity on every axial continuation

Use the real convex body
$$
 K=\{\eta\in\mathbb R^3:P(\eta)\le\mu\},\qquad
 P(\eta)=\sum_G a_G\cosh(G\cdot\eta).
$$
It is compact, contains zero in its interior, and has smooth strictly convex boundary. Indeed the spanning assumption gives growth at infinity and positive definite Hessian, with the unique minimum at zero. Let $\eta_n$ be the unique maximizer of $n\cdot\eta$ on $K$ and $Y_n=n\cdot\eta_n>0$. Then $\nabla P(\eta_n)$ is parallel to $n$.

Let $\ell n$ be the shortest positive reciprocal vector on the line. Average over the two-dimensional torus $T_n=\{v:\ell n\cdot v=0\bmod 2\pi\}$ inside the unit cell with its normalized Haar measure. For real $r$,
$$
 V_n(r)=\int_{T_n}\Phi(v+r\eta_n/Y_n)\,dv ,
$$
since this translation has axial coordinate $r$ and the average retains exactly the axial frequencies. This formula continues $V_n$ analytically along $r=i\rho Y_n$, $0\le\rho<1$, because
$$
 \operatorname{Re} f(v+i\rho\eta_n)
 =\mu-P(\rho\eta_n)+\sum_G a_G\cosh(\rho G\cdot\eta_n)(1-\cos(G\cdot v))>0.
$$
We claim that as $\rho\uparrow1$,
$$
 \operatorname{Re} V_n(i\rho Y_n)\longrightarrow+\infty,\qquad
 |V_n(i\rho Y_n)|=O(1+|\log(1-\rho)|).                            \tag{J3}
$$

At the endpoint the real part of the denominator vanishes precisely at points with $G\cdot v\in 2\pi\mathbb Z$ for every $G$. These are finitely many by the spanning condition and include zero. In a neighborhood of each, let $w$ be the small displacement in the plane $n^\perp$. The displayed real part is comparable to $(1-\rho)+|w|^2$ by strict radial growth at the boundary and positive definiteness of the Hessian. The imaginary part is
$$
 \sum_G a_G\sinh(\rho G\cdot\eta_n)\sin(G\cdot w)
 =\nabla P(\eta_n)\cdot w+O((1-\rho)|w|+|w|^3)
 =O((1-\rho)|w|+|w|^3).
$$
The numerator $\Delta f$ tends at each such point to the strictly positive real number $\sum_G |G|^2a_G\cosh(G\cdot\eta_n)$. On sufficiently small neighborhoods and for $\rho$ close to one, $\operatorname{Re}\Phi$ is therefore bounded below by a positive constant times $((1-\rho)+|w|^2)^{-1}$ and $|\Phi|$ is bounded above by another constant times the same function. The complement contributes a bounded term. Integration in polar coordinates proves (J3).

## 3. Incompatible values at the boundary

All solutions in (J1) continue along the segment by analyticity of the coefficients. The bound (J3) is integrable. The first-order system for $(u_s,u_s')$ along this segment has integrable coefficient norm, so both entries remain bounded by Gronwall's inequality. Summing (J1) shows that $V_n(F_n-b_n)$ stays bounded since $F_n''$ is entire and there are only finitely many $s$. Thus the divergence in (J3) forces
$$
 b_n=F_n(iY_n)=\mu-P_n(\eta_n),\qquad
 P_n(\eta)=\sum_{G\parallel n}a_G\cosh(G\cdot\eta).
$$
Here $P_n$ sums over $G\in S$ on the indicated line. Its maximum on $K$ occurs precisely at $\pm\eta_n$, by central symmetry of $K$ and strict increase in $|n\cdot\eta|$. Two distinct lines cannot have a common maximizer because a smooth boundary point has a unique normal line. Evaluating at any one point of $\partial K$ thus gives
$$
 \sum_{n\in\mathcal N} P_n(\eta_n)>\mu .
$$
But (J2) requires the sum to equal $\mu$. This contradiction excludes (I1), with no restriction on the contrast or on the locations of axial Bragg points.
