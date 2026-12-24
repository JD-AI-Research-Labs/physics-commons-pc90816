# An additional necessary test for the remaining axial profiles

This is a supplementary observation for the finite collection of directions left by [the static argument](intersection.md). It does not settle all of those profiles.

Assume (I1) and write $f=f_0+\sum_j f_j$, with $f_0=\langle f\rangle$ and the mean-zero $f_j$ supported on distinct reciprocal lines with real unit directions $m_j$. Use $\Phi=\Delta f/f$. Choose a rational direction $n$ outside all these lines and outside all lines parallel to the finite pole set $\mathcal P$ of §2 of the static argument. With the notation of (I3) put
$$
 h=\sum_j\frac{n\cdot m_j}{\zeta\cdot m_j}f_j,\qquad
 Y=\overline{\Phi h},
$$
where the bar on the last expression means Fourier projection onto the axial modes of $n$. Then
$$
 s\longmapsto\langle Y A_s^{-1}Y\rangle
 \quad\text{has no poles}.                                          \tag{T1}
$$
In particular, if the complex numbers $(n\cdot m_j)/(\zeta\cdot m_j)$ lie on a common real affine line in $\mathbb C$, one must have
$$
 Y=\frac{\langle\Phi h\rangle}{\langle\Phi\rangle}\,\overline\Phi . \tag{T2}
$$

To prove this, set $L_\pm=L(\pm k(s,t))$, $g=e(s,t)\cdot\nabla f$, and $r_\pm=tg\mp iL_\pm h/2$. Because $\zeta\cdot\nabla h=n\cdot\nabla f$, both $r_\pm$ have bounded limits as $|t|\to\infty$, uniformly for bounded $s$. Their axial projections are $\mp iY/2$. Bilinear transposition gives the exact equality
$$
 t^2\langle g L_+^{-1}g\rangle
  =\langle r_- L_+^{-1}r_+\rangle-\tfrac14\langle h L(0)h\rangle .
$$
Here the two cross terms cancel, and $\langle h L_+h\rangle=\langle h L(0)h\rangle$ by periodicity and $k^2=0$. On a sufficiently small circle about each candidate pole of $A_s^{-1}$ apply [the line averaging lemma](line.md) to the right side. Its limiting contour integral is one quarter of the contour integral in (T1). On the left, (I2) and the absence of allowed axial poles give zero contour integral for large selected $t$. All poles of $A_s^{-1}$ are simple by its self-adjoint compact pencil, so this gives (T1).

In the affine-line case write $h=\alpha+\beta f+\gamma h_0$ with $h_0$ real, allowing complex constants. Projection of $\Phi f=\Delta f$ vanishes and $\overline\Phi=A_s1$. Thus adding any multiple of $\overline\Phi$ to $Y$ changes (T1) only by a constant. For the real residual, the positive spectral weights in (I5) imply that $A_0^{-1/2}\overline{\Phi h_0}$ lies in the kernel of $T$, hence $\overline{\Phi h_0}$ is proportional to $\overline\Phi$. The case $\gamma=0$ is immediate. Taking averages proves (T2).

For example let $f$ be a sum of three single-coordinate functions. For $n$ parallel to $(u,v,0)$ with nonzero integers $u,v$, take $\zeta$ proportional to $(v,-u,i\sqrt{u^2+v^2})$. The coefficients in $h$ are then proportional to $(u/v,-v/u,0)$. Defining $b_j=\langle\Phi f_j\rangle/\langle\Phi\rangle$, (T2) implies
$$
 u^2\widehat{\Phi(f_1-b_1)}(u,v,0)
 =v^2\widehat{\Phi(f_2-b_2)}(u,v,0)
$$
in integer Fourier indexing outside finitely many lines. There are corresponding conditions on the other coordinate planes. These provide tests on mixed frequencies beyond the one-dimensional equations (I7). In the general complex case it would be incorrect to take positive residues from (T1) directly because the pairing is bilinear.
