# Bundle splitting on the K3 product

Date: 2026-11-15. Every stable bundle allowed by the research problem on a product \(K3\times C\) is a pulled-back stable K3 bundle, up to a finite-order unitary flat line factor from the elliptic curve. The reference HYM curvature has no elliptic or mixed legs. This extends the elliptic-invariant scalar reduction to every allowed bundle on this product, rather than assuming a pullback at the outset. It does not classify the base bundle or solve the scalar equation. The derivation awaits separate review.

## Reference geometry

Let \(X=S\times C\), with \(S\) K3 and \(C\) elliptic. Since \(H^1(S)=0\), a Kähler class on \(X\) has no mixed component. Its Ricci-flat representative is the product

\[
\omega_0=\kappa_0+c_0E_C,\qquad c_0>0,
\]

by Calabi–Yau uniqueness. Let \(E\) be an arbitrary holomorphic bundle from the datum, of rank \(r\), with fixed determinant trivialization and stable for this reference class. Write \(h_0\) for its normalized HYM metric and \(F_0\) for the Chern curvature.

The determinant normalization and HYM equation give

\[
\operatorname{Tr}F_0=0,\qquad
\Lambda_{\omega_0}F_0=0.
\]

The topological condition is

\[
c_2(E)=c_2(TX)=\pi_S^*c_2(TS).
\tag{1}
\]

## A nonnegative topological pairing

At a point use an \(\omega_0\)-unitary coframe with indices \(1,2\) on the K3 factor and index \(3\) on the elliptic factor. Then

\[
\kappa_0=E_1+E_2,\qquad
\omega_0=E_1+E_2+E_3,\qquad
E_j=i\,\theta^j\wedge\bar\theta^j.
\]

Write the curvature coefficients as \(F_{i\bar j}\); unitarity makes
\(F_{j\bar i}=F_{i\bar j}^*\), and the diagonal coefficients are Hermitian in this convention. The zero-slope HYM equation says

\[
F_{1\bar1}+F_{2\bar2}+F_{3\bar3}=0.
\tag{2}
\]

Direct wedge expansion gives

\[
\begin{aligned}
\frac{\operatorname{Tr}F_0^2\wedge\kappa_0}{dV_{\omega_0}}
&=2\sum_{i=1}^2
\left(
\operatorname{Tr}(F_{i\bar3}F_{3\bar i})
-\operatorname{Tr}(F_{i\bar i}F_{3\bar3})
\right)\\
&=2\left(
|F_{1\bar3}|^2+|F_{2\bar3}|^2+|F_{3\bar3}|^2
\right)\geq0.
\end{aligned}
\tag{3}
\]

The last equality uses (2). It is special to the rank-two semipositive reference form \(\kappa_0\); no general positivity assertion for arbitrary test forms is needed.

On the other hand, Chern–Weil and (1) give

\[
\int_X\operatorname{Tr}F_0^2\wedge\kappa_0
=8\pi^2\int_Xc_2(E)\wedge\kappa_0=0.
\]

The last wedge is pulled back from a six-form on the four-dimensional base. Thus every term in (3) vanishes everywhere:

\[
\boxed{\quad
F_{1\bar3}=F_{2\bar3}=F_{3\bar3}=0.
\quad}
\tag{4}
\]

Their conjugates vanish as well. The reference connection is flat along the elliptic factor and has no mixed curvature. Its restriction to each K3 slice is HYM for \(\kappa_0\).

## Parallel decomposition

Lift to \(S\times\mathbb C\), the universal cover in the elliptic direction. Parallel transport in that direction identifies the bundle with the pullback of
\(V=E|_{S\times\{\zeta_0\}}\). Flatness in (4) makes transport path independent on this cover, while vanishing mixed curvature makes it commute with the connection in the base directions.

In this identification the complete reference connection is pulled back from a unitary connection on \(V\). Its Dolbeault operator is the product Dolbeault operator, so the identification is holomorphic as well as unitary.

The deck transformations of the elliptic lattice act by commuting unitary parallel automorphisms \(U_\gamma\) of \(V\). Each \(U_\gamma\) commutes with the base holonomy and with the other deck monodromies. Stability of \(E\) makes its HYM connection irreducible: a proper parallel subbundle would be a holomorphic subbundle of the same zero slope. Schur's lemma therefore gives

\[
U_\gamma=\chi(\gamma)I_r
\]

for a unitary character \(\chi:\pi_1(C)\to U(1)\).

The base connection is irreducible too. Otherwise one of its proper invariant subspaces would also be preserved by the scalar deck action, contradicting total irreducibility. Hence \(V\) is stable for \(\kappa_0\).

The determinant section of \(E\) is parallel: it is holomorphic and has constant norm one. Its monodromy is trivial, so

\[
\chi(\gamma)^r=1
\qquad\text{for every }\gamma.
\]

Let \(L_\chi\) be the corresponding unitary flat holomorphic line bundle on \(C\). We have proved

\[
\boxed{\quad
(E,h_0)\cong
\bigl(\pi_S^*V\otimes\pi_C^*L_\chi,\
h_V\otimes h_\chi\bigr),
\qquad
L_\chi^{\otimes r}\cong\mathcal O_C.
\quad}
\tag{5}
\]

Restriction of the determinant trivialization and of (1) gives

\[
\det V\cong\mathcal O_S,\qquad c_2(V)=c_2(TS).
\]

Multiplication by \(r\) on the elliptic factor trivializes \(L_\chi\), so a finite isogeny makes the pullback description literal. The finite-order twist already has zero curvature and need not be removed to analyze the equations.

This conclusion does not identify \(V\) with \(TS\). Many nonstandard stable base bundles remain possible.

## Elliptic-invariant unknown metric

The reference splitting also supplies unitary holomorphic lifts of elliptic translations, obtained by parallel transport on the cover. Different choices of lifted path differ by the scalar \(\chi(\gamma)\), which preserves the bundle metric and determinant section. These lifts preserve the fixed reference data.

Suppose an unknown solution metric \(\omega\) is elliptic invariant. Pulling its normalized HYM metric \(h\) back by any such lift gives another normalized HYM metric for the same \(\omega\). Uniqueness on the simple holomorphic bundle implies invariance of \(h\). In (5), it consequently has the form

\[
h=h_V'\otimes h_\chi,
\]

with \(h_V'\) a metric on the base bundle. Its curvature has only base legs.

Every step of [the elliptic K3 reduction](elliptic-k3.md) now applies. In particular all mixed metric coefficients vanish and

\[
\omega=a\kappa+c_0E_C,\qquad
\kappa^2=\kappa_0^2,\qquad
H_{\kappa_0}(a\kappa)=\kappa_0,
\]

where \(\kappa\) is Ricci-flat Kähler. The bundle metric is the base HYM metric for \(\kappa\), tensored with the fixed flat line. The scalar source is

\[
\psi_\kappa=
\operatorname{Tr}R_\kappa^2-
\operatorname{Tr}F_{h_\kappa}^2.
\tag{6}
\]

Thus the pullback-bundle hypothesis in that reduction loses no allowed product datum after including the harmless finite-order factor. It remains an invariant-metric reduction, not a theorem for metrics varying along \(C\).

If \(V\cong TS\), the flat twist leaves the two curvature squares equal and the earlier minimum argument yields the reference solution at every positive coupling. For a nonstandard \(V\), (6) is still a geometric K3 source. Its analyticity in the Ricci-flat base geometry cannot be bypassed by choosing an exotic non-pullback bundle on the product. The smooth nonanalytic sources in freely forced scalar constructions therefore remain outside this invariant sector.
