# Maxwell and scalar characteristic divisors

We use the magnetic equation and conventions in [Physics Commons PC-90816](https://github.com/OpenRSI-Foundation/physics-commons/issues/6392). Write

$$
 D=\nabla+ik,\quad C=D\times,\quad B=D\cdot,\quad \Delta_k=BD,\quad
 f=\sqrt{\varepsilon},\quad a=\nabla\log f,\quad
 \Phi_\pm=|a|^2\pm\operatorname{div}a,\quad \Phi_0=0.
$$

Products in complex momentum are bilinear. For $j=0,+,-$ set $F_j=-\Delta_k+\Phi_j-\lambda\varepsilon$ and define the six-component operator

$$
 H_6(k,\lambda)=
 \begin{pmatrix}
 F_+ I_3-2\nabla a & -2\lambda f(a\times)\\
 -2 f(a\times)& F_0 I_3
 \end{pmatrix},\qquad (\nabla a)_{ij}=\partial_i a_j .
$$

Here $\Phi_+=\Delta f/f$. The electric diagonal correction is the matrix in [Filonov and Prokhorov, (3.2)](https://arxiv.org/pdf/1801.10440) at $\varepsilon$. We need the following equalities **with multiplicity**, including the removal of auxiliary scalar solutions. Brackets denote characteristic divisors.

**Reduction.** There is an effective reciprocal-periodic divisor $M$ in $(k,\lambda)\in\mathbb C^3\times\mathbb C$ whose support off $\lambda=0$ is precisely $B_\varepsilon$. It has no component in a constant-energy hyperplane. One has

$$
 [H_6]=2M+[F_0]+[F_-], \tag{R1}
$$

$$
 M|_{\lambda=0}=[-\Delta_k]+[-B\varepsilon D]
              =[-\Delta_k]+[-\Delta_k+\Phi_+]. \tag{R2}
$$

In particular the static section refers to the extension of the physical divisor through zero energy. The unrestricted curl equation at zero energy has a kernel of gradients for every $k$.

## Divisor conventions

For a holomorphic, generically invertible Fredholm family of index zero we use the divisor of the determinant of a local finite-dimensional Schur complement. Split off an invertible block by complementing the kernel and range at the base point. We use elliptic maps from $H^{s+m}$ to $H^s$ for order $m$ on the torus. All scalar and square elliptic families used below have index zero, by homotopy of the positive leading coefficients to constants, or directly from the constant principal symbol. The splittings for constrained spaces will be given explicitly.

Here are useful checks of the multiplicity rules. On a transverse analytic disc with parameter $u$ on which the operator is generically invertible, the order equals the eventual dimension of its kernel on jets modulo $u^n$. After the Schur reduction this follows by diagonalizing the finite matrix over the ring of one-variable holomorphic germs, since a diagonal entry $u^l$ contributes $\min(n,l)$. Equivalently the order is the length of the cokernel on germs. Hence it is independent of the splitting. Products add orders by the cokernel exact sequence for two injective maps on germs. Triangular systems add the diagonal orders by the same reasoning, using the exact sequence of their two diagonal complexes. Transposition preserves the order by transposing the Schur reduction. Elliptic regularity applied successively to the jet coefficients makes these tests independent of the Sobolev level, also when a transpose is realized on dual spaces. These disc tests at generic smooth points of each hypersurface suffice for equality of divisors. Local equations for equal effective divisors differ by holomorphic units, so the identities also restrict to slices or curves not contained in the supports.

## The physical part and the static section

For smooth positive $g$ put

$$
 A_g=C\varepsilon^{-1}C-gDB-\lambda,\qquad
 Q_g=-BgD-\lambda,\qquad BA_g=Q_gB .
$$

These are elliptic families. At real nonreciprocal $k$ and $\lambda=0$, $Q_g$ is invertible, and a kernel vector of $A_g$ must have $Bv=0$ and then $Cv=0$ by integration against $v$. Hence it vanishes by Fourier series. This supplies generic invertibility.

For $k\notin 2\pi\mathbb Z^3$ the sequence of twisted gradient, curl and divergence is split exact locally in $k$, with a loss of one Sobolev order at each arrow. Indeed on a Fourier mode with $p=k+G$ use the covector $\overline{p_*}/(p\cdot\overline{p_*})$ at a fixed nearby base momentum $p_*=k_*+G$. It pairs to one with $p$ and is $O((1+|G|)^{-1})$ uniformly near $k_*$. Contraction with this covector divided by $i$ is a homotopy for exterior multiplication by $ip$, by the elementary anticommutator identity. This also covers nonzero isotropic $p$.

Write $V^s=\ker(B:H^s(\mathbb C^3)\to H^{s-1})$. Splitting by $B$ gives triangular blocks $C\varepsilon^{-1}C-\lambda:V^{s+2}\to V^s$ and $Q_g:H^{s+1}\to H^{s-1}$. In particular the first is Fredholm of index zero, and

$$
 M=[A_g]-[Q_g]=[C\varepsilon^{-1}C-\lambda\text{ on }V]. \tag{R3}
$$

Thus the left difference for any $g$ defines the same effective divisor globally, since the omitted set has codimension three. It is periodic by Fourier reindexing. For $\lambda\ne0$, even at reciprocal $k$, choose $g$ a positive constant avoiding $\lambda=g(k+G)^2$ for all $G$. Then $Q_g$ is locally invertible and the augmented equation forces $Bv=0$. This gives exactly the desired support. Also $M(-k,\lambda)=M(k,\lambda)$ by bilinear transposition of $A_g,Q_g$ for constant $g$.

At $\lambda=0$ factor the constrained operator as $K_{\varepsilon^{-1}}K_1$ with $K_g=Cg:V^{s+1}\to V^s$ at the corresponding Sobolev levels. For the divisor of $K_g$ use the map

$$
 v\in H^{s+1}(\mathbb C^3)\ \longmapsto\ (Cgv,Bv)\in V^s\oplus H^s.
$$

Splitting the domain by $B$ gives diagonal blocks $K_g,I$. Alternatively, write $gv=Jw+Du$ with $J$ a local holomorphic right inverse of curl, $w\in V^s$, $u\in H^{s+2}$. The diagonal blocks are then $I,Bg^{-1}D$. This proves Fredholmness and $[K_g]=[-Bg^{-1}D]$. The product gives (R2), since $-B\varepsilon D=f(-\Delta_k+\Phi_+)f$. All these restrictions are legitimate by invertibility at real nonreciprocal $k$, and the result extends over the omitted codimension-three set.

## A first-order factorization

For a vector $b$ put

$$
 T(b)(s,v)=(-b\cdot v,bs+b\times v),\qquad
 U(b)(s,v)=(-b\cdot v,bs-b\times v).
$$

For constant vectors these are left and right quaternion multiplication, so $T(b)$ and $U(c)$ commute and their squares are $-b^2I$ and $-c^2I$. Use $T=T(D)$, $U=U(a)$ and, locally for $\lambda\ne0$, choose $\omega^2=\lambda$, $t=\omega f$. Define

$$
 P=\begin{pmatrix}T+U&-t\\-t&T\end{pmatrix},\qquad
 P'=\begin{pmatrix}T-U&t\\t&T\end{pmatrix}.
$$

We first compute $[P]$. In the kernel, with unknowns $(e,h)$, the second row gives $e=t^{-1}Th$. Substitution and multiplication by $t$ give

$$
 \big((T+U-T(a))T-t^2\big)h=0.
$$

This elimination is an isomorphism on smooth kernel jets of every order since $t$ is invertible. It therefore preserves divisor orders despite the derivative in the substitution. As $U-T(a)$ sends $(s,v)$ to $(0,-2a\times v)$, this is a triangular system with scalar diagonal $F_0$ and vector diagonal

$$
 -\Delta_k I_3-2(a\times) C-\lambda\varepsilon I_3
 =\varepsilon A_{\varepsilon^{-1}}.
$$

Here $Q_{\varepsilon^{-1}}=f^{-1}F_- f^{-1}$. These identities also verify generic invertibility, for instance at real nonreciprocal $k$ and small nonzero $\lambda$. By (R3),

$$
 [P]=M+[F_0]+[F_-].
$$

Since $P'(k)$ is $P(-k)^{\mathsf T}$ conjugated by $\operatorname{diag}(I_4,-I_4)$ under bilinear transposition, it has the same divisor, using the symmetry of $M$ and of the scalar divisors.

Finally multiply $P'P$. Its upper diagonal block is $-\Delta_k+[T,U]+|a|^2-t^2$. The commutator is multiplication by $\sum_j T(e_j)U(\partial_j a)$, which acts by $-\operatorname{div}a$ on the scalar and $(\operatorname{div}a)I_3-2\nabla a$ on the vector because $\nabla\times a=0$. The lower diagonal block is $F_0 I_4$. Both off-diagonal blocks are $t(U-T(a))$, since $\nabla t=ta$. Thus the two scalars separate as $F_-,F_0$. Conjugate the remaining vector system by $S=\operatorname{diag}(I_3,\omega I_3)$, taking $S^{-1}(\cdot)S$, to obtain $H_6$. The divisor rules yield

$$
 2M+2[F_0]+2[F_-]=[F_-]+[F_0]+[H_6].
$$

This proves (R1) for $\lambda\ne0$. All terms are free of a vertical component at $\lambda=0$. For $M$ this was checked in (R3), and for the Schrödinger operators it follows at every fixed $\lambda$ by taking $k=(\pi+iR,0,0)$ with large real $R$. Every free Fourier diagonal has modulus at least $2\pi |R|$, which dominates the bounded multiplication potentials. Hence (R1) holds globally, and excludes any constant-energy component of $M$ as well.

## Counting an isolated free mode

Here is a precise local counting form. Fix $\lambda$, or a compact set of allowed values, and take $b_0$ greater than the multiplication operator norms on $L^2$ of the potentials of $H_6,F_0,F_-$, uniformly over the allowed values. On an analytic momentum disc suppose one free diagonal $(k+G)^2$ has one simple zero and no others, every other diagonal is nonzero throughout the closed disc, and on the boundary **all** free diagonals have modulus greater than $b_0$. Then the physical divisor has exactly two zeros on the disc counted with multiplicity.

Indeed, continuously switching on the three bounded potentials leaves the boundary invertible by the free resolvent bound. The total divisor counts remain $6,1,1$ by the argument principle. Equivalently, on the compact disc one can eliminate all sufficiently high Fourier modes uniformly throughout this homotopy and use the ordinary finite determinant. By (R1) the remaining count is $(6-1-1)/2=2$. The same proof gives $2m$ for a cluster of free modes with total scalar count $m$.
