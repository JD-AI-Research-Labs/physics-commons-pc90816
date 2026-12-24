# Local continuation for a matrix potential in dimension three

This section adapts the method of **Bo Chen**, [PC-610, submission #2768](https://github.com/OpenRSI-Foundation/physics-commons/issues/2768), [proof at the submitted revision, §§1 and 3](https://github.com/bochencs/pc0610-periodic-schrodinger-fermi-variety-irreducibility/blob/9b380a5bd56a9836496dd4eefc6c6ef580a93dab/PROOF.md). We give the changes to Lemmas 3.1–3.8, keeping Chen's notation where possible. The potential can have an arbitrary matrix mean, each packet can carry several divisors, and **every** direction of the imaginary momentum is allowed in these local statements.

## P1. Charts and Schur complements

On the unit three-torus consider $(-i\nabla+k)^2 I_m+V-EI_m$ for fixed $m$, smooth complex matrix $V$ and fixed complex $E$. Use
$$
 z=k/(2\pi)=x+iy,\qquad
 K(z)=\operatorname{diag}(D_n(z)I_m)+U,\qquad D_n(z)=(z+n)^2 ,
$$
where $n\in\mathbb Z^3$, the square is bilinear and $U$ is convolution with the Fourier coefficients $U_h$ of $(V-EI_m)/(4\pi^2)$. Put $B=\sum_h\|U_h\|$, $L=1000(1+B)$ and $A=10^5 L$. All polynomial moments of this norm sum are finite. The domain is the Fourier representation of $H^2$. Local finite Schur determinants define an effective divisor $\mathcal D$ on $\mathcal X=\mathbb C^3/\mathbb Z^3$ with support the noninvertibility set $F$. Indeed on any bounded chart keep all sites where $|D_n|$ can be $\le 2B+1$, leaving an invertible block by the Neumann series. Any two such reductions agree up to a holomorphic unit by first retaining the union. Lattice translations just permute the sites. The determinants are nontrivial since $x_1=1/2,\ y=T e_1,\ T>B$ gives an invertible operator. Use the same convention for the larger retained sets below.

Take $R$ sufficiently large, $R/2<|y|<2R$, and set
$$
 H=R^{1/3000},\quad r=R^{-1/40},\quad b=y/|y|,\qquad
 z'=z+L(v+s b)/R,\quad v\in b^\perp_{\mathbb C},\quad |v|\le1,\quad |s|\le10.
$$
Base coordinates use a real orthonormal frame. Keep the core $\mathcal C=\{n:|D_n(z)|\le A\}$ fixed and join core sites at distance $\le H$. Let $P$ run over the connected components (packets). Write $M(s,v)$ for the Schur matrix of $K(z')$ on the core, and $M_P(s,v)$ for the Schur matrix on $P$ after first restricting to $I_P=\{l:\operatorname{dist}(l,P)\le H/4\}$. In each operation keep or eliminate all $m$ internal coordinates together.

For $p_n=x+n$ at a core site, $|p_n|^2=|y|^2+O(A)$ and $|p_n\cdot y|\le A/2$. Thus the core has $O(R^3)$ sites. Every incident edge $h$ satisfies $|p_n\cdot h|\le A+H^2$ and $|y\cdot h|\le A$. If two such edges were independent, their area would be at least one by integrality. The dual basis in their plane would have both lengths at most $H$. The projections of $p_n,y$ on that plane would each be $O(H(A+H^2))=o(R)$, impossible since the two vectors have lengths comparable to $R$ and are asymptotically orthogonal, while the orthogonal complement has dimension one. Consequently a packet lies on a line. As in Chen's Lemma 3.1, the real quadratic on this line restricts arclength to at most two intervals of total length at most $2\sqrt{2A}$. Thus $|P|\le K_0=4+\lceil 2\sqrt{2A}\rceil$ and its diameter is at most $K_0 H$.

The matrices are holomorphic, uniformly bounded with their fixed derivatives on smaller charts, and satisfy, for each fixed $N$,
$$
 \left\|M-\bigoplus_P M_P\right\|\le C_N R^{-N}. \tag{P1}
$$
In fact the diagonal changes by at most $200L$ if $|p_n|\le5R$, and otherwise has real part at least $c|p_n|^2$ throughout the chart. The eliminated diagonal therefore has modulus at least $A/2$. Its reciprocal is holomorphic in operator norm by uniform tail convergence and the inverse after adding the compressed convolution maps into the domain by the equation. For Chen's path expansion use the ordered product of matrix coefficients. With either endpoint fixed the sum of norms for $\ell\ge1$ convolution steps is at most $B^\ell(2/A)^{\ell-1}$. Omitted paths have total step length at least $H/4$. For any positive integer $q$, weighting by the $q$-th power of total length bounds the same sum by
$$
 \ell^q (2B/A)^{\ell-1}\sum_h |h|^q\|U_h\| .
$$
This follows by bounding the $q$-th power of the sum by $\ell^{q-1}$ times the sum of $q$-th powers. The row and column estimates prove (P1). The case $B=0$ is immediate.

## P2. Limits and root polynomials

In any sequence with $R\to\infty$ extract packets of fixed size with $|y|/R\to\rho\in[1/2,2]$, and pass to classes of bounded differences as in Chen's Lemma 3.2. More explicitly, on a subsequence every difference is fixed or escapes to infinity. For each class representative $n$ and each fixed $h$ stabilize core membership of $n+h$ and arrange convergence of $D_{n+h}(z)$ to a finite limit or to infinity in modulus. The finite offsets form a subgroup $\Lambda$ because $D_{n+h}-D_n-|h|^2=2(z+n)\cdot h$. Two independent finite offsets are impossible by the same projection argument as in P1. The limiting diagonal on $\Lambda$ is $d_h=d_0+\ell(h)+|h|^2$ for an additive function $\ell$. Its retained set consists precisely of the class offsets, since any fixed core offset eventually joins the representative. For all other offsets $|d_h|\ge A$.

The matrices $M_P(s,0)$ converge locally uniformly for $|s|<9$ to the direct sum of class Schur matrices $G(s)$ obtained by eliminating the unretained offsets in
$$
 \operatorname{diag}_{h\in\Lambda}\big((d_h+2i\rho Ls)I_m\big)
       +(U_{h-j})_{h,j\in\Lambda}.
$$
For this step truncate **both** the number of steps and the total length in P1. The geometric bound controls arbitrarily many zero steps even when $U_0\ne0$. For fixed cutoffs only finitely many paths remain, all within their original neighborhood for large $R$. Paths between distinct classes disappear, and a divergent intermediate diagonal makes its term tend to zero. The remaining terms converge directly. The limit at $s=0$ before elimination has compact resolvent, since the real parts of its diagonal tend to $+\infty$ on an infinite line and a large positive scalar shift is invertible by a Neumann series with compact diagonal inverse. In finite dimension the same shift suffices. Thus by discreteness of the spectrum the limit determinant is not identically zero. This uses no normality assumption.

Chen's Lemma 3.3 now applies with matrix sizes at most $mK_0$. There are fixed $a\in(0,1/2)$, $\kappa,g>0$, $J_0\ge1$. Each packet admits circles centered at zero with radii in $(1,2)$ and $(4,5)$, on which $|\det M_P|\ge\kappa$ for $|v|\le a$. The roots within either circle have constant total multiplicity at most $J_0$. All roots in $|s|\le6$ have distance at least $g$ from both circles. Let $p_P,q_P$ be the monic polynomials of the inner and outer root multisets respectively, with empty product one. They have uniformly bounded holomorphic coefficients. For $|v|\le a,\ |s|\le4$, if $s$ is at distance at least $\eta\in(0,1]$ from the roots of $q_P$, then
$$
 \|M_P(s,v)^{-1}\|\le C\eta^{-J_0}. \tag{P2}
$$
Indeed, simultaneous choices of circles at $v=0$ with uniform bounds follow by contradiction using the nonzero limit, circles avoiding its zeros and Rouché's theorem. Uniform derivatives give $a,g$ after decreasing the lower bound. Contour power sums and Newton's identities give the coefficients. Apply the minimum modulus principle to $\det M_P/q_P$ inside the outer circle and use the bounded adjugate to obtain (P2).

## P3. Separation

For a fixed $P$ let $\mathcal F_P$ comprise the resultants $\operatorname{Res}_s(p_P,q_Q)$ over $Q\ne P$ and put $\mathcal F=\bigcup_P\mathcal F_P$. The resultants $f$ are holomorphic and bounded by $10^{J_0^2}$ for $|v|\le a$. There exist fixed $J\ge1$ and $c>0$ independent of charts and pairs such that
$$
 \max_{|\nu|\le J}|[v^\nu]f|\ge cR^{-J}. \tag{P3}
$$

Here are details of Chen's rescaling argument (Lemma 3.4) for our normalization. Ignore constant unit resultants. In an arbitrary sequence of pairs as $R\to\infty$ pass to the limits of P2 for both packets with fixed degrees and converging circles and $b$. With representatives $n\in P$, $m'\in Q$, put $D=|m'-n|>H$. Every cross distance is comparable to $D$ since each exceeds $H$ and their differences are at most $2K_0 H$. Pass to limits for all differences divided by $D$. They are perpendicular to the limiting $b$ since $|p_l\cdot b|\le A/R$ for core sites. Choose real unit $w\in b^\perp$ converging to a direction nonorthogonal to every cross limit, by finite hyperplane avoidance and projection.

Use $\delta=t w/D+\beta b$ preserving $D_n(z+\delta)=D_n(z)$, $\beta(0)=0$. The small quadratic root is holomorphic on $|t|\le1$ with $|\beta|\le C|t|/D$, since the linear coefficient in $\beta$ has modulus $\ge R$ and the constant term is $O(R|t|/D)$. In the two **localized** problems shifted from $z+Ls b/R$ by $\delta$, the diagonal change at $l$ is
$$
 2(l-n)\cdot\delta + 2Ls\beta/R .
$$
It is $O(|t|)$ uniformly on $I_P\cup I_Q$ for $|s|\le8$. Hence on a small fixed $t$-disk the same elimination and contour bounds hold, with contour minimum at least $\kappa/2$ by the resolvent identity. At fixed offsets from a class representative $l$ the change tends to $2t u_l$ with $u_l=\lim(l-n)\cdot w/D$. Applying the two truncations of P2 yields the class limit $G_l(s+t u_l/(i\rho L))$. The shift acts before elimination, including on all eliminated sites.

The limiting root multisets on the selected circles translate class by class, with unchanged multiplicities, after shrinking the $t$-disk to respect the gaps. The shifted resultants converge locally uniformly by the contour power sums. Their limit is a polynomial with nonzero leading coefficient of degree $j=(\deg p_P)(\deg q_Q)$, since each cross difference has nonzero slope. This works even for persistent multiple roots within a packet. In the original coordinates the shifted resultant is the germ $f(Rt w/(LD))$, as the common normal translation $R\beta/L$ cancels in each difference. The identity only needs a neighborhood of zero for each finite member. Cauchy's formula thus gives a lower bound $c'(LD/R)^j$ for the modulus of the degree-$j$ homogeneous part of $f$ evaluated at $w$ along this subsequence. Some coefficient of order $j\le J_0^2$ is at least $c''R^{-j}$. Since every sequence admits this extraction, (P3) follows with $J=J_0^2$ by contradiction.

Call a base *separated at exponent* $A_1$ for a given subfamily if every corresponding modulus there is at least $R^{-A_1}$. Chen's Lemmas 3.5–3.6, which concern only bounded holomorphic functions, give the following consequences.

* For any fixed $b_0>1$, every ball of radius $R^{-b_0}$ inside $|v|<r$ contains a separated point at a fixed exponent $C_0$.
* Any two points in $|v|<r$ separated at a fixed $A_1>0$ are joined in $|v|\le6r$ by a path separated at some fixed $C_1\ge A_1$.

Indeed the family size is $O(R^6)$, the base has two complex coordinates and the common holomorphic bound and (P3) are precisely the inputs of those lemmas with $d=3$. For clarity, translating the Taylor series to a ball center at distance $\le r$ from zero and truncating at $J'$ with $(J'+1-J)/40>J$ loses $o(R^{-J})$ in each coefficient through degree $J$. Cauchy's estimate then gives a point in the half-radius ball where one chosen function has modulus at least $R^{-J-b_0J'-1}$. On every complex line from this point in units of the ball radius the function stays bounded up to radius $R^{1/2}$. Jensen's formula bounds the number of zeros in radius eight by a constant. Dividing by the disk Blaschke factors for a zero-free circumference between radii six and eight and applying Harnack's inequality to the log of a constant divided by the zero-free modulus gives a polynomial lower bound in radius three, outside disks of radius $R^{-p}$ around the zeros for any fixed $p$. Each factor there has modulus at least $R^{-p}/11$. Taking $p>6$, the excluded volume fraction per function is $O(R^{-p})$ by radial integration in four real dimensions. For the path, restrict to $v_0+t(v_1-v_0)$, now bounded up to $|t|=R^{1/80}$. The same estimate applies at $t=0$ and all zeros within radius eight are at least $c R^{-A_1}$ from both endpoints by the derivative bound. Taking $p>A_1+8$ allows detours in $|t|\le2$ since the sum of all excluded radii is $o(R^{-A_1})$. Merge touching disks into containing disks of summed radii and follow boundary arcs around them, as in Chen's proof.

## P4. Continuation with multiplicity

An exact root means a zero of $\det M$ in $s$. For $|v|\le6r$, every exact root in $|s|\le3$ is within $R^{-T}$ of some outer root for **any fixed** $T>0$, once $R$ is large depending on $T$. Indeed the straight homotopy from $\bigoplus_Q M_Q$ to $M$ is invertible wherever all the outer roots have distance at least $c R^{-T}$ for $|s|\le4$, for any fixed $c>0$. Use (P1) with $N>TJ_0+1$ and (P2). The number of exact roots in $|s|\le3$ is $O(R^3)$ counting multiplicity, by choosing a circle of radius between three and four avoiding the $R^{-5}$ neighborhoods of all $O(R^3)$ outer root moduli and applying this homotopy.

Fix $P$ and a path in $|v|\le6r$ separated for $\mathcal F_P$ at a fixed $A_2>0$. For fixed $T>A_2+2$, write $\tau=R^{-T}$ and
$$
 Z_P(v)=\{s:p_P(s,v)=0\},\qquad
 \Omega_P(v)=\{s:\operatorname{dist}(s,Z_P(v))<\tau\}.
$$
For each effective subdivisor $\mathcal E\le\mathcal D$, its intersection count on the normal line $s\mapsto[z+L(v+s b)/R]$ inside $\Omega_P(v)$ is constant along the path. For $\mathcal D$ the count is $\deg p_P$. In particular the vector of counts of the terms of $\mathcal D$ corresponding to the global irreducible components is constant and sums to $\deg p_P$. The same constancy holds for counts using reduced component equations.

To prove this refinement of Chen's Lemma 3.7, omit the trivial empty group. Every other packet's outer roots have distance at least $10^{-J_0^2}R^{-A_2}$ from $Z_P(v)$ by the resultant product, and the remaining roots of $q_P$ have the inner circle gap. Hence the homotopy is invertible throughout
$$
 \tau/2\le\operatorname{dist}(s,Z_P(v))\le2\tau .
$$
At each fixed base the total count in $\Omega_P(v)$ equals that of the direct sum. This follows by local constancy in the homotopy parameter, enclosing finitely many distinct interior zeros by small disjoint circles and using compactness on the remaining closed region. The same argument applies to the count for a fixed subdivisor as the base varies, using its local holomorphic equations, whose units do not change orders. Indeed the roots of $p_P$ vary continuously as an unordered multiset. If the root set moves by less than $\tau/4$ in Hausdorff distance, the old boundary and the symmetric difference of the two domains lie in the displayed zero-free region for the new base. Thus one can freeze the domain locally. No regularity of the boundary of the union of disks is needed. The count is also independent of increasing the fixed $T$ at a separated base for all sufficiently large $R$, by nesting and equality of the total counts.

## P5. Moving an arbitrary component

Suppose $[z]\in C$ for a component of $F$. For every real unit $w\perp b$ there is a point of $C$ of the form
$$
 [z+L(v+s b)/R],\qquad |v-i r w/2|<r/20,\qquad |s|<3. \tag{P5}
$$
There is also such an intersection with $|v|<R^{-b_0}$, $v$ separated for $\mathcal F$ at exponent $C_0$, and $|s|<2R^{-1}$, where $b_0>6J_0+2$ is fixed and $C_0$ is as in P3. The second intersection uses a separate base.

As in Chen's Lemma 3.8, at $v=0$ choose a radius in $(R^{-1},2R^{-1})$ avoiding all outer root moduli by at least $R^{-6}$. The deleted intervals have total length $O(R^{-3})$. By (P2) the direct sum inverse is $O(R^{6J_0})$ there, so the uniform derivative bound and (P1) imply exact invertibility on this circle for $|v|\le2R^{-b_0}$. The component continues to meet its interior by the local intersection count, starting with $s=0$. Choose separated bases $v_0,v_1$ in the balls of radius $R^{-b_0}$ around zero and $irw/2$, and a path between them at exponent $C_1$ for $\mathcal F$. At $v_0$ the intersection just obtained is within $R^{-T}$ of an outer root for fixed $T>C_1+3$. This root has modulus less than one and hence is an inner root of some packet. Its group carries a positive count for $C$ to $v_1$ by P4, yielding (P5). All thresholds are independent of $w$ and the component.
