# High-momentum averaging on a lattice line

Let $n$ be a real unit vector parallel to a nonzero vector of $2\pi\mathbb Z^3$ and $\ell n$ the shortest positive reciprocal vector in that direction. Write $P$ for the orthogonal projection onto the modes $\ell\mathbb Z n$, with range $\mathcal H_n$, and $Q=I-P$. Use $\partial=n\cdot\nabla$. For a real orthonormal pair $u,v$ perpendicular to $n$ put $\zeta=(u+iv)/\sqrt2$. For a fixed $w\in\mathbb C$ set
$$
 k(s,t)=s n+t\zeta+\frac{w-s^2}{2t}\overline\zeta,\qquad
 k(s,t)^2=w,\qquad t\in\mathbb C^*.
$$
For a bounded periodic scalar or fixed-size matrix potential $V$, let
$$
 L(k)=-(\nabla+ik)^2+V,\qquad
 A_s=P L(k(s,t)) P\big|_{\mathcal H_n}
      =-\partial^2-2is\partial+w+PVP\big|_{\mathcal H_n}.
$$
The second-order domains are the corresponding $H^2$ spaces. The compression of multiplication on the line is multiplication by the transverse average of $V$ there, by Fourier coefficients. In [the static-cone application](intersection.md) use $w=0$, $V=\Phi_+$.

**Averaging lemma.** Fix $S>0$ and $M>1+2\|V\|_\infty$. Let $\Gamma$ be a point or a circle of radius $\delta$ in $|s|\le S$, with $\delta$ sufficiently small depending only on $n,S,w,M$. For every sufficiently large $T$ one can choose a single $T<|t|<2T$ such that
$$
 |(k(s,t)+p)^2|>M
 \qquad (s\in\Gamma,\ p\in 2\pi\mathbb Z^3\setminus\ell\mathbb Z n). \tag{L1}
$$
If $A_s$ is invertible throughout $\Gamma$, then for these choices and all sufficiently large $T$, $L(k(s,t))$ is invertible throughout $\Gamma$. Its inverse is uniformly bounded there. As $T\to\infty$,
$$
 L(k(s,t))^{-1}\ \longrightarrow\ P A_s^{-1} P \tag{L2}
$$
strongly, uniformly in $s\in\Gamma$ on each fixed input. With $P$ on the right, the convergence holds in operator norm. In particular any continuous family of inputs indexed by $\Gamma$ is allowed in the strong limit. The limit operator is extended by zero on $Q$.

## Choice of a common complex parameter

For a nonaxial $p$, put $\alpha=n\cdot p$, $r=|p-\alpha n|$ and $c=\zeta\cdot p$, so $|c|=r/\sqrt2$. There is $r_*>0$ depending only on $n$ with $r\ge r_*$, since $p\times(\ell n)$ is a nonzero vector of $(2\pi)^2\mathbb Z^3$. The diagonal equals
$$
 d_p=w+r^2+\alpha^2+2s\alpha+2tc+(w-s^2)\overline c/t.
$$
If $|d_p|\le M$ somewhere in the annulus and on $\Gamma$, then
$$
 r^2+\alpha^2\le CTr,\qquad
 \left|t+\frac{w+r^2+\alpha^2+2s\alpha}{2c}\right|
 \le\frac{M}{\sqrt2 r}+\frac{|w|+S^2}{2T}\le C M/r .
$$
For the first bound absorb $2S|\alpha|$ by $\alpha^2/2+2S^2$ and use $r\ge r_*$. In particular $r\le CT$, giving the last bound. Here and below $C$ may depend on $n,S,w$ and $T$ is sufficiently large for the fixed $M$.

The centers in the last inequality trace a circle of radius $\delta|\alpha|/|c|$ or a point. The area of its $CM/r$ neighborhood is at most
$$
 C\left(M^2/r^2+(M/r)\,\delta\sqrt{T/r}\right),
$$
using the difference of the outer and inner disk areas, taking the inner radius to be zero if necessary. In each shell $a\le r<2a$, $a=2^j r_*$, $j\ge0$, at most $C a^2\sqrt{Ta}$ lattice points need consideration. Indeed they lie in a cylinder of radius $2a$ and half-height $C\sqrt{Ta}$, and disjoint balls of fixed radius about them fit in a cylinder enlarged by that radius. The total excluded area in the annulus is bounded by
$$
 C\sum_{a\le CT}\left(M^2\sqrt{Ta}+M\delta Ta\right)
 \le C'\left(M^2T+M\delta T^2\right).
$$
Choose $\delta$ small and then $T$ large so this is strictly less than $3\pi T^2$. This proves (L1), including the point case $\delta=0$.

## From the diagonal estimate to averaging

On the $Q$ space let $D$ be the free diagonal and $B=Q L(k(s,t))Q$. Then
$$
 B^{-1}=(I+D^{-1}QVQ)^{-1}D^{-1},\qquad \|B^{-1}\|\le 2/M .
$$
These inverses map into the domain by the equation. For each fixed nonaxial mode the term $2tc$ forces $|d_p|\to\infty$ uniformly on $\Gamma$. By truncating an input in Fourier space, $D^{-1}$ and hence $B^{-1}$ tend strongly to zero uniformly there. By a finite net this is uniform on every compact set of inputs.

The inverses $A_s^{-1}$ are compact on $\mathcal H_n$ and continuous in operator norm on $\Gamma$, by the second-order domain, compact Sobolev inclusion on the line and the bounded-inverse theorem applied from $H^2$ to $L^2$. Thus the union of images of the unit ball by $QVP A_s^{-1}$ over $\Gamma$ is relatively compact, by a finite covering in operator norm. It follows that
$$
 \|PVQ B^{-1} QVP A_s^{-1}\|\longrightarrow0
$$
uniformly. The Schur complement $A_s-PVQ B^{-1}QVP$ therefore has inverse $G$ converging in norm to $A_s^{-1}$, uniformly on $\Gamma$. In the solution with right side $g$ the two coordinates are
$$
 h_P=G(Pg-PVQ B^{-1}Qg),\qquad h_Q=B^{-1}(Qg-QVP h_P).
$$
They give a uniformly bounded inverse. For fixed $g$, the first coordinate tends uniformly to $A_s^{-1}Pg$, and the second tends uniformly to zero by the compact-input observation. For $g=Pg$ in the unit ball the two limits are uniform on that ball by the same relative compactness used for the Schur complement. This proves (L2).
