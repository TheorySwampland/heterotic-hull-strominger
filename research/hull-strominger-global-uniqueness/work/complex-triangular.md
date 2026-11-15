# Complex triangular Laurent route

The genuinely complex triangular Laurent family remains open. This exploration extends the earlier real-valued exclusion in three directions: elliptic diagonal-gauge covariance is excluded for arbitrary positive balanced matrices; one character in the final adjacent entry already forces translation symmetry; and a nonlinear polynomial dependence between the last-column entries collapses to a constant entry. An explicit complex family with dependence on all three coordinates satisfies balance exactly but is excluded by the new gauge argument. No nonflat compact seed or general complex exclusion is established. These are exploration derivations, not an independent review of the unchanged real-valued theorem.

## System and scope

Use the square complex torus, \(z_j=x_j+iy_j\), with real periods \(2\pi\), and the convention

\[
L=\begin{pmatrix}1&f&g\\0&1&h\\0&0&1\end{pmatrix},
\qquad H=LL^*,\qquad G=H^{-1}=\operatorname{adj}H,
\qquad \omega=iG_{a\bar b}\,dz_a\wedge d\bar z_b.
\]

The physical tangent matrix is \(G^T\). Put \(\mathcal D=i\partial\bar\partial\). The [unipotent calculation](nilpotent-laurent.md) gives exact balance

\[
\begin{aligned}
\partial_1\bar g+\partial_2\bar h&=0,\\
\partial_1(\bar f+h\bar g)+\partial_2|h|^2+\partial_3h&=0,\\
\partial_1(|f|^2+|g|^2)+\partial_2(f+g\bar h)+\partial_3g&=0,
\end{aligned}
\tag{1}
\]

and the exact anomaly equation

\[
\mathcal D(\omega-2\alpha'\kappa)=0,
\tag{2}
\]

where

\[
\kappa=i\left[
\partial f\wedge\bar\partial\bar f+
\partial h\wedge\bar\partial\bar h+
(\partial g-f\partial h)\wedge
(\bar\partial\bar g-\bar f\bar\partial\bar h)
\right].
\]

The previous note excludes every constant-entry branch and every family in which each entry is a constant complex phase times a real-valued finite Fourier function. Those conclusions are used without redoing their proofs.

For a real frequency \(k=(m,n)\in\mathbb Z^3\oplus\mathbb Z^3\), define

\[
\chi_k=e^{i(m\cdot x+n\cdot y)},\qquad
\xi_k=\frac12\sum_j(im_j+n_j)\,dz_j.
\tag{3}
\]

Then \(\partial\chi_k=\chi_k\xi_k\) and \(\bar\partial\chi_k=-\chi_k\bar\xi_k\). The component notation \(M_j\) below denotes the coefficient of \(dz_j\) in \(\xi_m\); it already includes the factor \(i/2\).

## Elliptic diagonal-gauge rigidity

**Proposition.** Let \(H\) be any smooth positive Hermitian balanced matrix on the square complex three-torus, and put \(G=\operatorname{adj}H\). Suppose translations of the first elliptic factor act by

\[
H(z_1+s,z')=U(s)H(z_1,z')U(s)^*,
\qquad
U(s)=\operatorname{diag}(\chi_{a_1}(s),\chi_{a_2}(s),\chi_{a_3}(s)),
\tag{4}
\]

where the \(a_j\) are characters of that factor. If \(\mathcal D\omega\) is translation invariant, then \(H\) itself is translation invariant.

Consequently a positive-coupling torus solution of the full Chern system with (4) is flat. The proposition does not require constant determinant, triangular factorization, or finite Fourier support of the coefficients transverse to \(z_1\). It does require that the unitary representation be diagonal in the coordinate frame used in (4).

The covariance gives

\[
H_{ij}(z)=\chi_{a_i-a_j}(z_1)\widehat H_{ij}(z_2,z_3).
\]

The same formula holds for \(G\). Constant unitary congruence preserves the trace of the physical Chern-curvature square, so the full anomaly equation supplies the assumed invariance of \(\mathcal D\omega\). Every nonzero character component of \(\mathcal D\omega\) must therefore vanish.

If all three weights agree, invariance is immediate. Consider first \(a_1=a_2\ne a_3\). Write, for the nonzero character \(\chi=\chi_{a_1-a_3}(z_1)\),

\[
(H_{13},H_{23})=\chi(v_1,v_2),\qquad
(G_{13},G_{23})=\chi(P,Q),
\]

where all displayed coefficient functions are independent of \(z_1\). Set \(\partial_1\chi=\zeta\chi\), with \(\zeta\ne0\). The cofactor formula gives

\[
\binom P Q=-J\binom{v_1}{v_2},\qquad
J=
\begin{pmatrix}
H_{22}&-H_{12}\\
-H_{21}&H_{11}
\end{pmatrix}>0.
\tag{5}
\]

Here \(J\) is the adjugate of the positive upper-left two-by-two block.

The charge-\(-\chi\) part of the third balance row gives

\[
\partial_2\bar v_2=\zeta\bar v_1.
\tag{6}
\]

The charge-\(\chi\) component of \(\mathcal D\omega\), with holomorphic indices \(\{1,2\}\) and antiholomorphic indices \(\{1,3\}\), gives

\[
\partial_2P=\zeta Q.
\tag{7}
\]

Indeed the antiholomorphic derivative in \(z_1\) contributes a nonzero scalar, leaving \(\partial_1Q-\partial_2P=0\). No uncharged diagonal entry contributes at this character.

For each fixed \(z_3\), integrate (5) over the \(z_2\) elliptic factor and use (6)–(7):

\[
\begin{aligned}
\int v^*Jv
&=-\int(\bar v_1P+\bar v_2Q)\\
&=-\frac1\zeta\int
\left((\partial_2\bar v_2)P+\bar v_2\partial_2P\right)\\
&=-\frac1\zeta\int\partial_2(\bar v_2P)=0.
\end{aligned}
\tag{8}
\]

Positivity of \(J\) forces \(v_1=v_2=0\). Thus all charged entries vanish. The case \(a_1=a_3\ne a_2\) is the same after exchanging coordinates \(2,3\).

It remains to treat \(a_1\) distinct from both other weights. In each balance row, terms from column \(1\) have a character different from the terms from columns \(2,3\). The nonzero derivative in \(z_1\) therefore forces

\[
H_{21}=H_{31}=0.
\]

If \(a_2=a_3\), every remaining entry is uncharged. If all three weights differ, the only potentially charged entry is \(H_{23}\), and

\[
G_{23}=-H_{11}H_{23}.
\]

Its character is nonzero. The component of \(\mathcal D\omega\) with holomorphic indices \(\{1,2\}\) and antiholomorphic indices \(\{1,3\}\) now consists, at that character, solely of the nonzero \(z_1,\bar z_1\) derivative of \(G_{23}\). Hence \(G_{23}=0\) and \(H_{23}=0\). This proves the proposition.

Once invariance is established, [elliptic-translation rigidity](explicit-branch.md) gives flatness. The argument applies to any coordinate elliptic factor after permuting the indices.

## One character in the final adjacent entry

**Proposition.** Suppose

\[
h=c\chi_m,\qquad c\ne0,\quad m\ne0,
\tag{9}
\]

and \(f,g\) are arbitrary smooth periodic functions. If (1) holds, then the complete metric has a fixed complex translation symmetry. Every solution of the full positive-coupling system in this class is consequently flat.

Write \(\xi_m=\sum_jM_j\,dz_j\). Necessarily \(M_1\ne0\). Otherwise the first equation of (1), averaged over \(z_1\), gives \(M_2=0\), and averaging the second equation then gives \(M_3=0\), contrary to \(m\ne0\).

Define

\[
k=-\frac{\bar M_2}{\bar M_1},
\qquad
s=-\frac{\bar M_3}{\bar M_1}.
\tag{10}
\]

The first balance equation can be integrated exactly:

\[
g=kh+v,\qquad v\text{ independent of complex }z_1.
\tag{11}
\]

The second then gives

\[
f=(s-v)\bar h+F,\qquad F\text{ independent of complex }z_1.
\tag{12}
\]

Here independence follows from periodicity: the kernel of \(\partial_1\) on a compact elliptic factor consists of functions constant on that factor.

Set \(r=|c|^2\). Since

\[
H_{12}=f+g\bar h=s\bar h+F+kr,
\]

the last balance equation splits into its two opposite nonzero \(z_1\)-characters and its zero character. The result is precisely

\[
(s-v)(\bar F-\bar k)=0,\qquad
\partial_2F+\partial_3v=0.
\tag{13}
\]

This also gives a global smooth classification, without analyticity assumptions. On the open set \(v\ne s\), one has \(F=k\), so \(\partial_3v=0\). The same derivative vanishes on the interior of \(v=s\). The union of these two open sets is dense, and continuity gives \(\partial_3v=0\) everywhere. Periodicity now gives \(v=v(z_2,\bar z_2)\), and the second equation of (13) gives \(F=F(z_3,\bar z_3)\). Their separated variables in the first equation force one of the following alternatives:

\[
\boxed{
\begin{aligned}
g&=kh+v(z_2),&
f&=(s-v(z_2))\bar h+k;
\end{aligned}}
\tag{14}
\]

or

\[
\boxed{
g=kh+s,\qquad f=F(z_3).
}
\tag{15}
\]

In (14), all coefficients are invariant along the nonzero complex direction

\[
(M_3,0,-M_1).
\]

In (15), they are invariant along

\[
(M_2,-M_1,0).
\]

Both directions are Gaussian-rational on the square torus, so their translations contain an elliptic subtorus. A rational complex complement gives a product after a finite isogeny, and the existing elliptic theorem applies.

A nonzero finite Laurent function of constant modulus is a single character: the Newton polytope of its modulus square is the difference of its Newton polytope with itself, and a constant product has zero width in every direction. Therefore a surviving finite-Laurent complex seed must have nonconstant modulus in \(h\), not merely a nonconstant phase.

## Inherited symmetry and polynomial dependence

There is a useful balance-only inheritance statement. Suppose \(g,h\) are invariant under a fixed complex translation direction inside the \((z_1,z_2)\)-plane. Translate \(f\) along that direction and call the difference \(F\). Subtract the second balance equation for the translated and original functions. It gives \(\partial_1\bar F=0\), so \(F\) is independent of \(z_1\). Subtract the last balance equation and average over \(z_1\); the remaining equation is \(\partial_2F=0\), so \(F=F(z_3)\).

Along the chosen translation, \(z_3\) is fixed. Thus these differences form a continuous additive cocycle in each real flow parameter. They are bounded because \(f\) is periodic, so each cocycle is zero. Hence \(f\) shares the translation symmetry of \(g,h\). On the square torus a common nonzero complex Fourier annihilator contains a Gaussian-rational direction, so the full metric has an elliptic symmetry.

This excludes an affine dependence \(g=ah+b\): the first balance equation makes \(h\), and then \(g\), invariant along the constant complex direction \((\bar a,1,0)\), and the inheritance statement applies.

A stronger conclusion holds for a nonlinear polynomial dependence:

**Proposition.** Let \(g=P(h)\), where \(P\) is a complex polynomial of degree \(d\ge2\), and suppose \(h\) is finite Laurent. Balance forces \(h\) and \(g\) to be constant.

Put \(v=\bar h\) and \(Q(v)=\overline{P(\bar v)}\). The first equation in (1) is

\[
\partial_1Q(v)+\partial_2v=0.
\tag{16}
\]

Consider the convex hull of the origin and the Fourier support of \(v\). Every nonzero vertex can be exposed by a generic direction with positive growth \(a>0\). If its leading term is \(V\chi_p\), the unique highest-growth term of (16) is

\[
d\,Q_d V^d(\xi_p)_1\,\chi_{dp},
\]

of growth \(da>a\). Its coefficient must vanish, so \((\xi_p)_1=0\). Every vertex, and hence the entire support of \(v\), omits \(x_1,y_1\). Equation (16) then gives \(\partial_2v=0\), so \(h\) depends only on \(z_3\). Averaging the second balance equation over \(z_1\) gives \(\partial_3h=0\). Periodicity makes \(h\) constant, as claimed.

The conclusion is specific to polynomial dependence. It does not classify arbitrary algebraic relations between two Laurent factors.

## An explicit complex balanced family

The gauge obstruction applies to a nonempty family outside the earlier real-valued exclusion. Let \(\chi=\chi_\lambda(z_1)\) be a nonconstant character and write

\[
\partial_1\chi=\zeta\chi,\qquad \zeta\ne0.
\]

Choose arbitrary finite Laurent functions \(v(z_2)\) and \(u(z_3)\), and set

\[
w(z_3)=\frac{\bar\partial_3\bar u}{\bar\zeta},
\qquad
h=\chi^{-1}u,\qquad
g=v,\qquad
f=\chi(w-v\bar u).
\tag{17}
\]

The associated \(H=LL^*\) is positive everywhere with determinant one and is exactly balanced.

Indeed \(g\) is independent of \(z_1\), and \(h\) of \(z_2\), so the first balance equation holds. For the second, note

\[
\bar f+h\bar g=\chi^{-1}\bar w,\qquad
\partial_1(\chi^{-1}\bar w)
=-\zeta\chi^{-1}\bar w
=-\chi^{-1}\partial_3u
=-\partial_3h,
\]

and \(\partial_2|h|^2=0\). For the last equation, \(|f|^2+|g|^2\) is independent of \(z_1\), while

\[
f+g\bar h=\chi w
\]

is independent of \(z_2\), and \(\partial_3g=0\).

Taking, for example, nonconstant \(u(z_3)\) and \(v(z_2)\) gives dependence on all three complex coordinate factors. Nevertheless its charges are coherent:

\[
L(z_1+s,z')=U(s)L(z_1,z')U(s)^{-1},
\qquad
U(s)=\operatorname{diag}(\chi(s),1,\chi(s)).
\]

Therefore (4) holds, and the gauge-rigidity proposition excludes every nonflat full-PDE solution in (17), at any positive coupling. This family was not optimized numerically.

## Asymmetric exposed-pair obstruction

The remaining Newton-polytope difficulty can be stated as an exact coefficient equation.

Choose a generic real direction exposing maximal and minimal frequencies

\[
p_+,p_-\text{ for }f,\qquad
q_+,q_-\text{ for }h.
\]

Assume the projections of both supports straddle the origin strictly. Assume also that the entire projection of the \(g\)-support lies strictly between the two product extremes \(p_-+q_-\) and \(p_++q_+\). These hypotheses make the highest metric term come uniquely from \(|fh|^2\) in \(G_{3\bar3}\), and the highest \(\kappa\) term from \(f\partial h\) and its conjugate.

Set

\[
K=p_++q_+-p_--q_-.
\]

After division by a nonzero scalar Fourier coefficient, the leading coefficient of (2) says

\[
\xi_K\wedge
\left(
dz_3\wedge d\bar z_3
-2\alpha'\xi_{q_+}\wedge\bar\xi_{q_-}
\right)
\wedge\bar\xi_K=0.
\tag{18}
\]

Let \(\pi_K\) denote the quotient of \((1,0)\)-covectors by \(\mathbb C\xi_K\), and write

\[
E=\pi_K(dz_3),\qquad Q_\pm=\pi_K(\xi_{q_\pm}).
\]

Equivalently,

\[
E\otimes\bar E=2\alpha'Q_+\otimes\bar Q_-.
\tag{19}
\]

If \(E\ne0\), this forces \(Q_+=aE\), \(Q_-=bE\), with

\[
a\bar b=\frac1{2\alpha'}>0.
\tag{20}
\]

If \(E=0\), at least one of \(Q_+,Q_-\) must vanish. These are useful exact restrictions on asymmetric leading pairs.

For real-valued \(h\), one has \(q_-=-q_+\). Equation (19) then equates a positive rank-one form to a negative one, producing the earlier rigidity. For complex \(h\), the two projected extreme covectors can instead point in the same phase, as (20) requires. Positivity of the real-torus Gram matrix does not prevent this.

For a concrete diagnostic, take

\[
f=2\cos x_1,\qquad
h=2e^{ix_3}\cos x_1,\qquad
g=e^{ix_2}.
\tag{21}
\]

Along a direction close to \(e_{x_1}\), \(K=4e_{x_1}\), while

\[
Q_+=Q_-=\frac i2\,dz_3,\qquad E=dz_3.
\]

The highest anomaly coefficient (19) therefore cancels at \(\alpha'=2\). This is not a seed: at \(x_1=0\), the second balance row equals \(ie^{ix_3}\ne0\). The example establishes only that the real-valued leading-coefficient sign argument cannot be extended unchanged to complex factors, even for a positive determinant-one Gram matrix with all three entries varying.

## Remaining gap

A surviving complex triangular Laurent seed must evade all of the following: constant entries, fixed-phase real factors, constant modulus in \(h\), polynomial dependence \(g=P(h)\), and elliptic diagonal-character covariance. The explicit balanced family (17) reaches all three coordinate factors but fails the last condition and is excluded.

The outstanding issue is to combine the asymmetric rank-one relation (19), the other exposed coefficients, and balance without assuming a common character gauge. Neither the single leading coefficient nor Gram positivity supplies the real-valued sign needed for the existing Newton-polytope collapse. No balanced family breaking the gauge obstruction and satisfying all anomaly coefficients has been found, and no general complex exclusion has been proved.
