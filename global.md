# From local root counts to global components

Use [P1–P5](packets.md) at a fixed energy. We continue the method of [Bo Chen, Lemmas 3.9–3.11 and §4 of the PC-610 proof](https://github.com/bochencs/pc0610-periodic-schrodinger-fermi-variety-irreducibility/blob/9b380a5bd56a9836496dd4eefc6c6ef580a93dab/PROOF.md). We transport a count for each effective subdivisor. In dimension three we can use all imaginary directions in P5, minimize a quadratic function and connect ordinary orthogonal frames. This avoids any assumption that a polarization is globally simple.

## G1. Counting in a singleton

Fix $R$ large and the scale $L$ in P1. Call a center $z$ with distinguished index $n$ usable if
$$
 R/2<|y|<2R,\quad |D_n(z)|< L/4,\qquad
 |D_{n+h}(z)|>2A \quad (0<|h|\le 2H).
$$
Here and below the shifts are integral. The packet $P=\{n\}$ has $m$ inner roots, all of modulus less than $1/2$ when $|v|\le6r$. Indeed its matrix is
$$
 (D_n(z)+2i L |y|s/R)I_m+E,\qquad
 \|E\|\le 2B+O(Lr+L^2/R^2)
$$
for $|s|\le 6$. Use the near-orthogonality of $x+n$ and $y$ and the P1 path bound. The assertion follows by homotopy on the half-unit circle and the same estimate up to the outer circle.

For an effective subdivisor $\mathcal E$ of $\mathcal D$, let $w(z,n)$ be its count from P4 for this packet at a base $|v|<r/2$ separated for $\mathcal F_P$ at exponent $C_0$ of P5. Such points exist by P3. In choosing exponents we allow a fixed increase, specified below. P3 and P4 show independence of the base and of the choice of sufficiently small polynomial neighborhood used in the count. The total weight for $\mathcal D$ is $m$.

**The weight is locally constant on usable centers.** We supply the overlap argument since other indices can enter and leave the core. Choose one separated base, and use the same coordinates $v$ in a continuously varying local real frame. At a root $\alpha$ of the localized singleton, the full operator with the site $n$ deleted is invertible with inverse of norm at most $R^D$ on $\ell^2$, for some fixed $D$. Indeed elimination for the remaining core has the same remaining blocks of $M$ with the $n$ row and column deleted. All other packet roots are at distance at least $10^{-J_0^2}R^{-C_0}$, so (P1)–(P2) give the bound. The eliminated inverse and the convolution coupling to it are uniformly bounded. This argument includes the empty remaining core.

For fixed $R$, on a sufficiently small neighborhood of the center the inverse still has norm at most $2R^D$ at every new localized singleton root. This follows by continuity from the fixed domain $H^2$ into $\ell^2$, continuity of the singleton localization (its index set is fixed), and continuity of its multiset of roots. At such a root the new Schur complement with $n$ deleted therefore has smallest singular value at least $(2R^D)^{-1}$, since its inverse is the compression of the deleted operator inverse. By (P1) each other localized block has smallest singular value at least $(3R^D)^{-1}$. Its bounded derivative in $s$ gives distance at least $c R^{-D}$ to every outer root of that block. Thus the original choice of $v$ is still separated, for the new families, at some fixed exponent $A_1\ge C_0$, for instance $(D+2)J_0^2+C_0$. No iteration of exponents is involved. At every center compare this transported base to a fresh $C_0$-separated one by a path at the P3 exponent for $A_1$. Fix $T$ in P4 larger than that exponent plus three throughout. On changing centers slightly at the original base, the exact count stays constant by the same zero-free annulus and continuity argument as in P4, now with moving normal lines. This proves local constancy. Translation by a lattice vector and the opposite relabeling of $n$ preserve the count.

## G2. Finding a good imaginary direction on each component

Let $C$ be any irreducible component of $F$. It contains points with $|y|=R$ for every sufficiently large $R$. Otherwise, by connectedness the imaginary projection would be bounded and $C$ compact. A compact irreducible analytic subset of $(\mathbb C^*)^3\simeq\mathcal X$ is a point by the maximum principle on its coordinate functions, whereas $C$ has complex dimension two.

Take $y_0=Rb_*$ at such a point. Choose real $u_*\perp b_*$ with $|u_*|\le R^{1/4}$ such that
$$
 |(y_0+u_*)\cdot e|\ge 4R^{1/8},\qquad
 e=h/|h|,\quad 0<|h|\le 10H .
$$
For $|b_*\cdot e|>4R^{-3/4}$ this is automatic. For the other directions exclude strips of width $O(R^{1/8})$ from the radius-$R^{1/4}$ disk. Their total area fraction is $O(H^3 R^{-1/8})=o(1)$.

Write $y=u+t b_*$, $u\perp b_*$. Minimize
$$
 |u-u_*|^2+R^{-1/2}(t-R)^2
$$
over $C$. Sublevel sets are compact and the minimum is at most $R^{1/2}$. There $|u|\le2R^{1/4}$, $|t-R|\le R^{1/2}$ and $b=y/|y|=b_*+O(R^{-3/4})$.

In fact $|u-u_*|<R^{1/8}$. Otherwise take $w$ to be the normalized projection of $u_*-u$ onto $b^\perp$. At the point supplied by (P5) the change in the first square has linear term at most $-c L |u-u_*| r/R$. Indeed the normal displacement contributes at most $O(L|u-u_*|R^{-3/4}/R)$ and the tangential error is at most $Lr/(20R)$. The penalized square has linear term $O(L/R)$ and both quadratic errors together are $O(L^2/R^2)$. This strictly reduces the objective, a contradiction.

For the directions in the strip argument, the radial error times $|b_*\cdot e|$ is at most $4R^{-1/4}$. The other directions still have $|t b_*\cdot e|>3R^{1/4}$. Thus at the minimizing point
$$
 |y\cdot e|\ge 2R^{1/8}\qquad(0<|h|\le 10H). \tag{G1}
$$
In particular all core sites are isolated since differences of diagonal imaginary parts are $2y\cdot h$.

At this center use the second conclusion of P5 with $v$ separated for the entire family. Its tiny exact root lies arbitrarily close, to any fixed polynomial accuracy, to a localized root in a packet $\{n\}$. By the P1 estimate on that block at this root, $|D_n(z)|\le 2B+o(1)<L/8$. The other short offsets have modulus greater than $2A$ by (G1). The center is usable, and P4 gives positive weight for every subdivisor containing $C$ there.

## G3. One common group

After relabeling $n$ as zero, the usable center just found can be moved to a free frame
$$
 z=\rho R(a+i b),\qquad |a|=|b|=1,\quad a\cdot b=0,\quad 3/4\le\rho\le5/4 .
$$
Keep $y$ fixed. The real part $X=x+n$ has $|X\cdot b|=O(L/R)$ and its projection onto $b^\perp$ has length $|y|+O(L/R)$. Connect $X$ by a line segment to this projection rescaled to length $|y|$. The diagonal along that segment differs from the interpolation of the endpoint diagonals by $O(L^2/R^2)$, and (G1) remains unchanged. Hence the path stays usable.

Connect frames by requiring the unoriented normal, represented by $a\times b$, to stay out of the closed spherical caps of angular radius $R^{-9/10}$ about all directions $h/|h|$ with $0<|h|\le 10H$. Equal centers are counted only once. The starting frame is outside by (G1). The caps are disjoint for large $R$, since distinct nonparallel lattice directions have sine of angle at least $(10H)^{-2}$. Their complement is path connected, as can be seen by detouring around slightly enlarged disjoint caps. Lift a path by continuous rotation of orthonormal frames along it, then use a rotation in the terminal plane. One can also vary $\rho$ in the indicated interval. All these frames are usable since
$$
 |D_h(z)|\ge 2\rho R |h|\sin(\angle(h,a\times b))-|h|^2
             \ge c R^{1/10}|h|-|h|^2>2A \qquad(0<|h|\le2H).
$$
Here both signs of each direction have been excluded. By G1 every subdivisor has a common weight throughout this set of frames. By G2 the weight is positive for any given nonempty subdivisor for all sufficiently large $R$ (the threshold may depend on the subdivisor).

For later use choose one such frame at $\rho=1$ where also
$$
 |D_h(z)|>R^{1/10}\quad\text{for all }h\ne0. \tag{G2}
$$
This simultaneous choice involves no potential. Here is a measure estimate. Use a Haar-random frame, write $d=|h|$ and $M=R^{1/10}$. A violation requires
$$
 |b\cdot(h/d)|\le \eta,\qquad
 |a\cdot(h/d)+d/(2R)|\le\eta,\qquad \eta=M/(2Rd).
$$
The first probability is $\eta$. Given the first coordinate, the second is distributed like a cosine times a radius between $\sqrt{1-\eta^2}$ and one. For $d\le R$ its interval therefore has probability $O(\eta)$. Summing over shells with $O(j^2)$ lattice points for $j\le d<j+1$ gives $O(M^2/R)$. For $R<d<2R-1$, put $j=\lfloor 2R-d\rfloor\ge1$. The density is at most $C\sqrt{R/j}$ on that interval, giving in total at most
$$
 C R^2(M/R^2)^2\sum_{1\le j\le R}\sqrt{R/j}=O(M^2/R).
$$
For $|d-2R|\le1$ the conditional probability is $O(\sqrt\eta)$ even at a cosine endpoint. The sum is $O(R^2(M/R^2)^{3/2})=o(1)$. Larger $d$ are impossible. The caps exclude measure $O(H^3 R^{-9/5})=o(1)$ as well.

At this frame, in the unscaled normal variable $\sigma$ with argument $z+\sigma b/R$, every nonzero site stays invertible as a block after deleting zero, uniformly for bounded $\sigma$ and for bounded potentials. Indeed the diagonal gap for $|h|\le 4R$ remains at least $M-O(1)$ and for larger $h$ the real part is of order $|h|^2$. The Schur complement at zero is
$$
 (2i\sigma+\sigma^2/R^2)I_m+U_0+O(M^{-1})
$$
uniformly on fixed disks. On any circle $|\sigma|=K$ with fixed $K\ge L$, homotopy thus counts $m$ roots. Its count for a subdivisor equals the common weight. For $K=L$ the circle remains free of zeros for $|v|\le6r$ in P1, so we may move to a separated base. All $m$ counted roots there are in the singleton group by P4. Larger fixed radii have the same total, hence the same individual counts.

In particular any fixed-energy matrix problem of P1 has total component multiplicity at most $m$. If more, choose finitely many terms with sum exceeding $m$ and apply the common count at sufficiently large $R$. For $m=1$ the divisor is nonempty, reduced and irreducible. This last assertion includes smooth complex scalar potentials in dimension three.

## G4. The physical count and the two static labels

Work on $\mathcal X\times\mathbb C$ with $k=2\pi z$ and the extension $M$ in [R1–R2](reduction.md). The symbol $M$ here denotes the Maxwell divisor. All restrictions to fixed $\lambda$ are proper intersections since $H_6$ has an invertible point there. Any nonempty component has a nonempty effective divisor as its restriction at some energy. Indeed take any point on it and use that no component is a constant-energy hyperplane.

Take a finite list of components and choose such an energy for each. Join these energies to zero by paths in a compact set. Use one frame (G2) at a common large $R$, and a fixed radius $K$ larger than the scales $L$ of all the operators in (R1) along those paths and of the two static scalar problems in (R2). The bound on the Fourier norm sums is uniform. At the selected energies G1–G3 apply to the restrictions of the components as subdivisors of $[H_6]$. Take $R$ large enough for each of this finite list. Every selected component is then counted positively inside the normal circle.

Along the paths the boundary stays free of zeros by the last estimate in G3. The separate counts for all components remain constant, by local equations and the argument principle as in P4. This uses the high-momentum estimate uniformly on the paths, and needs no uniformity of component thresholds in G2. By (R1) the total count for $M$ is $(6-1-1)/2=2$. This proves **at most two components, counted with multiplicity**, including components which might have no real points. The very same bound holds separately on every fixed energy slice by the fixed-energy argument.

At zero energy (R2) and the scalar case of G3 give the sum of two irreducible reduced divisors. When $f$ is nonconstant they are distinct. At a frame (G2), the free root at zero is exact while the other Schur complement there tends to the strictly positive scalar $\langle|\nabla\log f|^2\rangle/(4\pi^2)$. Consequently, if $M$ has two components, they are simple and, in some order, they restrict at zero energy to precisely
$$
 [-\Delta_k],\qquad [-\Delta_k+\Phi_+].
$$
In particular at the origin their local equations have these restrictions up to analytic units. The same holds at every intersection of the static divisors. This is the splitting tested in [the optical argument](optic.md) and [the high-momentum argument](intersection.md).

Finally, removing the section $\lambda=0$ preserves the irreducible components in the sense of restriction. A connected regular locus of an irreducible component remains connected after deleting a proper analytic subset, which has real codimension at least two there. It remains dense in that component off the deleted section. Distinct components remain distinct by local finiteness and the existence of regular points on each away from the others. In lifting from the quotient to $\mathbb C^3\times\mathbb C^*$ the regular locus away from the other components lifts to connected pieces permuted transitively by deck translations. Indeed a path to a fixed base point lifts from any point, and the deck group acts transitively on its fiber. These pieces are the regular parts away from intersections of the irreducible components upstairs, because the covering is locally biholomorphic. Taking closures gives the asserted correspondence of components downstairs with translation classes upstairs.
