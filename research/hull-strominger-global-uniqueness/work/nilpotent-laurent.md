# Unipotent Laurent obstruction

The real-valued finite-Laurent triangular Gram family is rigid: it contains no nonflat torus seed at any positive coupling, including the fully coupled three-entry chain. The proof combines the highest Fourier coefficient of the anomaly equation with the first balance equation and does not require a noncollision hypothesis. For complex-valued factors, the route remains open when all three entries vary; every constant-entry branch is excluded. This note also derives an exact positive Bott–Chern correction for the full complex family. All calculations allow six real torus coordinates. No nonflat compact seed or solution of the main uniqueness question is obtained. These are exploration derivations, not an independent review of earlier work.

## Convention and positive family

Work on the square complex torus with \(z_j=x_j+iy_j\), all six real coordinates of period \(2\pi\). Write \(\partial_j=\partial/\partial z_j\), \(\mathcal D=i\partial\bar\partial\), and

\[
L=\begin{pmatrix}1&f&g\\0&1&h\\0&0&1\end{pmatrix},
\qquad H=LL^*,\qquad G=H^{-1}=\operatorname{adj}H,
\qquad \omega=iG_{a\bar b}\,dz_a\wedge d\bar z_b.
\tag{1}
\]

Here \(f,g,h\) are smooth complex-valued periodic functions. Finite Laurent means finite Fourier support in all six real coordinates. Then \(L^{-1}\), \(H\), and \(G\) are also finite Laurent. Positivity and \(\det H=\det G=1\) hold globally for arbitrary amplitudes. The actual tangent-bundle matrix is \(h_{\rm phys}=G^T\), as in [the complex convention](torus-complex.md).

In particular, this family does not have a determinant divisor on its complexification. A pole obstruction at a zero of \(\det H\) therefore cannot exclude it. Nor does a finite Laurent inverse imply that its Chern connection tends to a constant along a complex Fourier ray.

Expanding the balanced matrix gives

\[
H=\begin{pmatrix}
1+|f|^2+|g|^2&f+g\bar h&g\\
\bar f+h\bar g&1+|h|^2&h\\
\bar g&\bar h&1
\end{pmatrix}.
\]

The complex row-divergence condition \(\sum_j\partial_jH_{ij}=0\), together with its conjugate, is exactly conformal balance. Its three equations are

\[
\begin{aligned}
\partial_1\bar g+\partial_2\bar h&=0,\\
\partial_1(\bar f+h\bar g)+\partial_2|h|^2+\partial_3h&=0,\\
\partial_1(|f|^2+|g|^2)+\partial_2(f+g\bar h)+\partial_3g&=0.
\end{aligned}
\tag{2}
\]

Define the complex vector fields

\[
D_2=\partial_2+\bar f\partial_1,
\qquad D_3=\partial_3+\bar g\partial_1+\bar h\partial_2.
\]

Equation (2) is equivalently

\[
\operatorname{div}D_3=0,
\qquad D_3h=-\partial_1\bar f,
\qquad D_3g=-D_2f-f\partial_1\bar f.
\tag{3}
\]

The divergences here use the constant torus volume form. For real functions of \(x_1,x_2,x_3\) alone, suppressing the common factor \(1/2\), these become

\[
g_1+h_2=0,\qquad
h_3+g h_1+h h_2=-f_1,\qquad
g_3+g g_1+h g_2=-f_2-2f f_1.
\tag{4}
\]

Thus the full system retains a coupled divergence-free transport problem. The forcing terms involving \(f\) cannot be discarded when applying the single-column argument below.

## Exact curvature correction for the full chain

Put

\[
A=L^{-1}\partial L
=\begin{pmatrix}
0&\partial f&\partial g-f\partial h\\
0&0&\partial h\\
0&0&0
\end{pmatrix}
\]

and define the positive semidefinite real \((1,1)\)-form

\[
\boxed{\quad
\kappa=i\bigl[
\partial f\wedge\bar\partial\bar f
+\partial h\wedge\bar\partial\bar h
+(\partial g-f\partial h)\wedge
  (\bar\partial\bar g-\bar f\bar\partial\bar h)
\bigr].\quad}
\tag{5}
\]

For the physical Chern curvature, with the ordinary matrix trace convention of the problem, one has the exact identity

\[
\boxed{\operatorname{Tr}R_{\omega}^{\,2}=2\mathcal D\kappa.}
\tag{6}
\]

No balance equation is needed for this identity. It holds for arbitrary smooth periodic \(f,g,h\).

To derive it while retaining the physical transpose, set \(S=\bar L^{-1}\). Then

\[
h_{\rm phys}=(H^{-1})^T=S^*S.
\]

More generally, for a triangular unipotent matrix \(S\), let

\[
B=\bar\partial S\,S^{-1},\qquad Q=B^*.
\]

Changing the holomorphic frame by \(S^{-1}\) makes the bundle metric the identity and its unitary connection \(Q-B\). The Maurer–Cartan identities are

\[
\bar\partial B=B^2,\qquad \partial Q=-Q^2.
\]

Consequently its curvature is

\[
F=U-V-QB-BQ,
\qquad U=\bar\partial Q,\quad V=\partial B.
\]

Here \(B,V\) are strictly triangular and \(Q,U\) have the opposite triangularity, so \(\operatorname{Tr}U^2=\operatorname{Tr}V^2=0\). Graded cyclicity gives

\[
\begin{aligned}
\operatorname{Tr}F^2
={}&-2\operatorname{Tr}(UV)
-2\operatorname{Tr}\bigl(U(QB+BQ)\bigr)\\
&+2\operatorname{Tr}\bigl(V(QB+BQ)\bigr)
-2\operatorname{Tr}(Q^2B^2),\\
\partial\bar\partial\operatorname{Tr}(QB)
={}&\operatorname{Tr}(UV)
+\operatorname{Tr}\bigl(U(QB+BQ)\bigr)\\
&-\operatorname{Tr}\bigl(V(QB+BQ)\bigr)
+\operatorname{Tr}(Q^2B^2).
\end{aligned}
\]

All products in these two identities are wedge products. Thus

\[
\operatorname{Tr}F^2=-2\partial\bar\partial\operatorname{Tr}(QB)
=2\mathcal D\bigl(i\operatorname{Tr}(QB)\bigr).
\]

For \(S=\bar L^{-1}\), specifically, \(B=-\bar A\) and \(Q=-A^T\), so \(i\operatorname{Tr}(QB)\) is exactly (5). This proves (6), including its sign.

The allowed bundle on the torus is the normalized trivial line, so its curvature vanishes. Therefore the full anomaly equation in this family is exactly

\[
\boxed{\mathcal D(\omega-2\alpha'\kappa)=0.}
\tag{7}
\]

Together, (2) and (7) are an explicit polynomial differential system for \(f,g,h\). With finite Laurent input, both sides are finite Laurent, so equality of their full Fourier coefficients is a continuum certificate. A collocation residual alone is not such a certificate.

The correction \(\kappa\) is positive, but the pluriclosed form \(\eta=\omega-2\alpha'\kappa\) need not be positive. Even if \(\eta\) is positive, balance of \(\omega\) does not imply conformal balance of \(\eta\); no such implication has been derived here. Thus the compact theorem that a conformally balanced pluriclosed metric is Kähler does not apply to (7). There is also no assertion that this particular Bott–Chern representative is the fixed Green-operator representative in the problem's corrected Aeppli normalization; (7) is being used as an equivalent form of the anomaly equation.

## Constant-entry exclusion

**Proposition.** Suppose \(f,g,h\) are finite Laurent on the square complex three-torus and the metric (1) satisfies conformal balance and the anomaly equation at positive coupling. If at least one of \(f,g,h\) is constant, then the metric is flat. The fixed corrected class consequently selects the reference metric.

The cases of constant \(g\) or constant \(h\) below hold for arbitrary smooth functions. Finite Fourier support is used only in the constant-\(f\) case.

### Constant final adjacent entry

If \(h=c\) is constant, the first equation of (2) gives \(\partial_1\bar g=0\). Periodicity on the \(z_1\) elliptic factor makes \(g\) independent of the full complex coordinate \(z_1\). The second equation then gives \(\partial_1\bar f=0\), with the same consequence for \(f\). All metric coefficients are invariant under that elliptic translation. [Elliptic-translation rigidity](explicit-branch.md) excludes every nonflat seed in this branch.

### Constant long-root entry

If \(g=c\) is constant, the first equation makes \(h\) independent of \(z_2\). The second becomes

\[
\partial_1\bar f=-(\partial_3+\bar c\partial_1)h,
\]

whose right side is independent of \(z_2\). Subtract the average of \(f\) over the \(z_1\) elliptic factor. On the remaining nonzero \(z_1\) Fourier modes, \(\partial_1\) is invertible, so

\[
f-\langle f\rangle_{z_1}
\]

is independent of \(z_2\). The last equation of (2) now reads

\[
\partial_1|f|^2+\partial_2f=0.
\]

Averaging it over \(z_1\) gives \(\partial_2\langle f\rangle_{z_1}=0\). Periodicity makes this average independent of \(z_2\) as well. Thus \(f,h\), and every metric coefficient, have the \(z_2\) elliptic translation symmetry, proving the exclusion.

### Constant initial adjacent entry

Suppose \(f=c\) is constant and write \(u=(g,h)^T\). The constant \(f\) contributes no derivative in (2), leaving

\[
\delta:=\partial_1\bar u_1+\partial_2\bar u_2=0,
\qquad Du=0,
\qquad D:=\partial_3+\bar u_1\partial_1+\bar u_2\partial_2.
\tag{8}
\]

Conjugation gives \(\bar D\bar u=0\). Directly,

\[
[D,\bar D]
=\sum_{j=1}^2(Du_j)\bar\partial_j
-\sum_{j=1}^2(\bar D\bar u_j)\partial_j=0.
\]

With the constant volume form, \(\operatorname{div}D=\delta=0\) and \(D^\dagger=-\bar D\). For each component,

\[
\|\bar D u_j\|_{L^2}^2
=\langle u_j,-D\bar D u_j\rangle
=\langle u_j,-\bar D D u_j\rangle=0.
\tag{9}
\]

Thus \(D\) and \(\bar D\) annihilate \(u\) and its conjugate. The commuting real vector fields

\[
X=D+\bar D,\qquad Y=i(D-\bar D)
\]

therefore have coefficients constant along their own complete joint orbits. On the universal cover these orbits are affine complex lines with nonzero direction

\[
a(p)=(\bar u_1(p),\bar u_2(p),1).
\tag{10}
\]

At this stage their direction could depend on the leaf. Finite Fourier support removes that possibility in the form needed here.

**Finite Fourier affine-leaf lemma.** Let \(u(p)=\sum_{k\in S}c_ke^{ik\cdot p}\) be a finite Fourier map with every \(c_k\ne0\). Suppose \(u\) is constant on each affine orbit of real directions \(X(p)\) and \(Y(p)=JX(p)\). Then every supported frequency annihilates both \(X(p)\) and \(Y(p)\), for every \(p\).

For each nonempty subset \(T\subseteq S\), the vector-valued trigonometric polynomial \(\sum_{k\in T}c_ke^{ik\cdot p}\) is not identically zero, by Fourier independence. Its zero set has empty interior. There are finitely many such subsets, so outside their union lies a dense open set. At a point in this set, restriction to the affine \(X(p)\)-line gives

\[
u(p+tX(p))
=\sum_{k\in S}c_ke^{ik\cdot p}e^{itk\cdot X(p)}
=u(p).
\]

For a nonzero exponent, independence of one-dimensional exponentials would force the corresponding nonempty coefficient sum to vanish, contrary to the choice of \(p\). Thus \(k\cdot X(p)=0\) for all \(k\). Apply the same reasoning to \(Y\), then extend by continuity to every \(p\). This proves the lemma.

Apply it to (10). The fixed subspace

\[
K=\bigcap_{k\in S}\ker k\cap\ker(k\circ J)
\]

is nonzero, \(J\)-invariant, and rational: the square torus has integral \(J\), and all \(k\) are integral. Hence \(K\) contains a nonzero rational vector \(v\), and the complex line spanned by \(v,Jv\) descends to an elliptic subtorus. Every coefficient of \(u,H,G\) is invariant under its translations. A rational complex complement gives a product after a finite isogeny, so the elliptic-translation rigidity theorem applies to the pullback and then to the original metric. This completes the proposition.

The argument does not say that every smooth solution of (8) has a common elliptic translation direction; that last conclusion used finite Fourier support explicitly.

## Real Laurent full-chain rigidity

**Proposition.** If \(f,g,h\) are real-valued finite Fourier functions of all six real coordinates, every conformally balanced metric (1) satisfying the Chern anomaly equation at positive coupling is flat. The same conclusion holds if each function is a constant complex phase times a real-valued finite Fourier function, with the three phases chosen independently.

It suffices to prove the real-valued case with all three entries nonconstant, since the previous proposition handles every constant-entry branch. Write a real frequency as \(k=(m,n)\in\mathbb Z^3\oplus\mathbb Z^3\), and set

\[
\chi_k=e^{i(m\cdot x+n\cdot y)},\qquad
\xi_k=\frac12\sum_j(im_j+n_j)\,dz_j.
\]

Then

\[
\partial\chi_k=\chi_k\xi_k,\qquad
\bar\partial\chi_k=-\chi_k\bar\xi_k.
\tag{11}
\]

In particular, if a real function has leading Fourier term \(F\chi_p\), its formal conjugate has the same leading term \(F\chi_p\), not \(\bar F\chi_p\). This point accounts for the common complex scalar that can be divided out below.

Let \(P_f,P_h,P_g\) be the Newton polytopes of the three functions. Reality makes each polytope centrally symmetric, so each contains the origin. Choose a generic real exposing direction \(N\), with unique maximizing frequencies \(p,q,r\) for \(f,h,g\), respectively. Its complement excludes finitely many hyperplanes. Their growth rates

\[
a=N\cdot p,\qquad b=N\cdot q,\qquad c=N\cdot r
\]

are strictly positive, since the three functions are nonconstant and real. Let \(F,H_1,G_1\) be their nonzero leading Fourier coefficients. The use of \(H_1\) here denotes a scalar coefficient, not the balanced matrix.

Define the centrally symmetric polytope

\[
P=\operatorname{conv}\bigl((P_f+P_h)\cup P_g\bigr).
\tag{12}
\]

Its exposed vertex is \(p+q\) when \(a+b>c\), and \(r\) when \(c>a+b\). If \(c=a+b\) on an open set of generic directions, the two exposed frequencies coincide, \(r=p+q\). Equality between distinct exposed frequencies can be avoided by enlarging the finite exceptional set of hyperplanes.

### Product-leading case

Suppose \(a+b>c\). Since

\[
L^{-1}=
\begin{pmatrix}
1&-f&fh-g\\0&1&-h\\0&0&1
\end{pmatrix},
\]

the uniquely highest-growth coefficient of the metric matrix is

\[
G_{3\bar3}\sim(FH_1)^2\chi_{2(p+q)}.
\]

All other coefficients have strictly lower growth. Similarly, the uniquely highest-growth part of \(\kappa\) comes from the product term \(-f\partial h\) in (5). By (11),

\[
\kappa\sim
-i(FH_1)^2\chi_{2(p+q)}\,
\xi_q\wedge\bar\xi_q.
\]

Thus the highest coefficient of \(\eta=\omega-2\alpha'\kappa\) is

\[
i(FH_1)^2\chi_{2(p+q)}
\left(
dz_3\wedge d\bar z_3+
2\alpha'\xi_q\wedge\bar\xi_q
\right).
\tag{13}
\]

Apply \(\mathcal D\eta=0\) at this frequency and divide by the nonzero complex scalar \((FH_1)^2\). The result says that the positive semidefinite Hermitian form with coefficient vectors \(dz_3\) and \(\sqrt{2\alpha'}\,\xi_q\) vanishes after restriction transverse to \(\xi_{p+q}\). Equivalently, wedge it with \(\xi_{p+q}\) and \(\bar\xi_{p+q}\). Positivity prevents cancellation between the resulting two rank-one terms. Consequently

\[
dz_3\in\mathbb C\xi_{p+q},
\qquad
\xi_q\in\mathbb C\xi_{p+q}.
\tag{14}
\]

In particular the exposed frequency \(p+q\) lies entirely in the real two-plane of \(x_3,y_3\). Equation (14) also places \(p,q\) individually in that plane, although only the conclusion about their sum is needed.

### Long-root-leading case, including collision

Suppose \(c\geq a+b\). Then \(c>a,b\). In the first row of the balance equation, written last in (2), the uniquely highest-growth term is

\[
\partial_1(g^2)
\sim 2G_1^2\,(\xi_r)_1\,\chi_{2r}.
\]

Indeed the competing terms have growth at most \(2a\), \(a\), \(c+b\), or \(c\), all strictly below \(2c\). Therefore

\[
(\xi_r)_1=0.
\tag{15}
\]

This says that both the \(x_1\) and \(y_1\) components of the exposed frequency \(r\) vanish. The argument includes an exact leading collision \(r=p+q\), whether or not \(FH_1-G_1\) vanishes. It uses no sign assumption on that difference.

### Newton-polytope conclusion

In both cases every exposed vertex of \(P\) has zero \(x_1,y_1\) components: (14) gives the stronger \(x_3,y_3\)-plane conclusion in the product-leading case, while (15) gives exactly what is needed in the other case. Every vertex is exposed by an open set of directions, so one can choose a generic direction for each vertex. Hence the whole polytope \(P\) lies in the subspace omitting \(x_1,y_1\).

Because \(0\in P_f,P_h\),

\[
P_f\subseteq P_f+P_h\subseteq P,\qquad
P_h\subseteq P_f+P_h\subseteq P,\qquad
P_g\subseteq P.
\]

Thus every frequency of all three functions omits \(x_1,y_1\). The metric is invariant under the \(z_1\) elliptic translation. The earlier elliptic-translation rigidity theorem gives flatness and proves the proposition.

If \(f=e^{i\theta_f}f_0\), \(h=e^{i\theta_h}h_0\), and \(g=e^{i\theta_g}g_0\), with real \(f_0,h_0,g_0\), the same proof applies to their Newton polytopes. In the product-leading case the constant phases cancel in \(|fh|^2\) and in the leading term of \(\kappa\); in the other case they cancel in \(|g|^2\). Thus (13) and (15) are unchanged after replacing the scalar coefficients by those of the real functions.

This proof needs neither distinct leading frequencies nor the stronger sufficient condition \(S_g\cap(S_f+S_h)=\varnothing\), where \(S_f,S_h,S_g\) denote the Fourier supports. Leading collisions would obstruct a proof using the anomaly equation alone, but the highest balance coefficient handles them.

The argument does not cover general complex-valued Laurent factors. Their Fourier supports need not be centrally symmetric, their conjugate factors can have different exposed frequencies, and the common scalar multiplying the positive form in (13) need not exist. Global positivity of \(H=LL^*\) by itself does not restore these missing properties.

## A full-chain necessary condition

The inverse in (1) has \(G_{1\bar1}=1\). Write \(\eta=\omega-2\alpha'\kappa\). If (7) holds, integrate its coefficient with holomorphic indices \(\{1,j\}\) and antiholomorphic indices \(\{1,j\}\), for \(j=2,3\), over the \(z_1\) elliptic factor. All terms involving a \(z_1\) derivative integrate to zero. The remaining term gives

\[
\partial_j\bar\partial_j
\int_{T^2_{z_1}}\kappa_{1\bar1}=0.
\]

Use normalized fiber volume. Compactness of the transverse torus then implies that

\[
\boxed{
\int_{T^2_{z_1}}
\left(
|\partial_1 f|^2+|\partial_1h|^2
+|\partial_1g-f\partial_1h|^2
\right)
\quad\text{is constant in }(z_2,z_3).
}
\tag{16}
\]

This is a necessary condition for the full coupled chain, not just a constant-entry branch. Its constant is nonnegative but is not forced to vanish. In particular, the fiber average of \(\eta_{1\bar1}\) is \(1-2\alpha'\langle\kappa_{1\bar1}\rangle\), which need not be positive. Equation (16) therefore does not supply the missing coercive estimate.

## Character-orbit exclusion

A separate exact obstruction covers constant-spectrum nilpotent-leading Fourier families. Suppose

\[
H(p)=U(p)H_0U(p)^*,
\qquad U(p)=\operatorname{diag}(e^{i\ell_1\cdot p},e^{i\ell_2\cdot p},e^{i\ell_3\cdot p}),
\]

with constant positive \(H_0\) and integral six-dimensional characters \(\ell_j\). Every translation acts by a constant unitary congruence. The physical metric consequently has constant-congruence translation covariance, and every coefficient of \(\operatorname{Tr}R_\omega^2\) is translation invariant. Since the tangent bundle is trivial, this Chern–Weil form is exact. A constant exact form on a torus is zero. The anomaly equation then gives \(\mathcal D\omega=0\); compact conformal balance forces the metric to be Kähler and Ricci-flat, hence constant.

This rules out the entire character-orbit family at every coupling. It does not extend to a sum of rotating projectors without a simultaneous character-orbit representation, or to the general unipotent family (1).

## Remaining gap

A surviving finite-Laurent triangular seed must have all three entries \(f,g,h\) nonconstant and cannot have each entry valued in a fixed real line in \(\mathbb C\). It must evade the affine-leaf reduction, satisfy the full balance system (2), and solve the polynomial anomaly system (7). The entire real-valued full chain, constant-entry models, and simultaneous diagonal character orbits are excluded. The positive correction (5) and the constant fiber energy (16) constrain the remaining complex family, but neither establishes positivity or conformal balance of the corrected pluriclosed form, nor a vanishing derivative integral. No general complex full-chain rigidity theorem or genuine compact seed has been established here.
