# Elliptic-invariant K3 reduction

Date: 2026-11-15. Every elliptic-translation-invariant solution on a product of a K3 surface and an elliptic curve, with a pulled-back bundle, reduces to a scalar warped product over a Ricci-flat Kähler metric on the K3 surface. Mixed coefficients disappear. The base Kähler class is initially an unknown, and its harmonic constraint must be retained. For the pulled-back K3 tangent bundle this yields all-coupling rigidity throughout the full invariant metric class, extending the fixed-base ansatz in [K3 product](k3-product.md). The derivation awaits separate review.

## Datum and invariant solution

The later [bundle splitting argument](bundle-splitting.md) proves that every allowed stable bundle on this product is a pullback up to a finite-order unitary flat line factor. That factor has no curvature, so the reduction below applies to every allowed bundle when the unknown metric is elliptic invariant. In particular, the standard-embedding rigidity also allows this flat twist.

Let

\[
X=S\times C,\qquad
\omega_0=\kappa_0+c_0E_C,\qquad
E_C=i\,d\zeta\wedge d\bar\zeta,\qquad
\Omega=\Omega_S\wedge d\zeta,
\]

where \(S\) is K3, \(\kappa_0\) is Ricci-flat Kähler, \(c_0>0\), and \(C\) is an elliptic curve. Let \(E=\pi_S^*V\), with \(V\) a determinant-trivial bundle stable for \(\kappa_0\), and \(c_2(V)=c_2(TS)\). Use the pulled-back determinant-normalized reference HYM metric.

Assume only that a positive smooth solution metric \(\omega\) is invariant under all translations of \(C\). No block-diagonal, conformal, fixed-base-class, or small-curvature condition is imposed. The bundle metric is initially unrestricted.

For the fixed \(\omega\), translation pullback of its normalized HYM metric is again a normalized HYM metric on the same simple holomorphic bundle. HYM uniqueness, as used in [local boundary](local-boundary.md), therefore makes \(h\) invariant under \(C\) as well. Thus \(h\) is pulled back from a Hermitian metric on \(V\).

## Elimination of the mixed coefficient

Write the global Schur decomposition

\[
\omega=\eta+c\,i\theta\wedge\bar\theta,\qquad
\theta=d\zeta+\xi,
\]

where \(\eta\) is a positive base \((1,1)\)-form, \(c>0\) is a base function, and \(\xi\) is a base \((1,0)\)-form.

Use local holomorphic frames of \(TS\oplus TC\) pulled back from the base. All connection coefficients of both Chern connections have only base differential-form legs, since the metrics and the frame transition functions are independent of \(\zeta\). Consequently
\(\operatorname{Tr}R_\omega^2-\operatorname{Tr}F_h^2\) has only base legs.

The component of anomaly with two fiber legs is therefore \(Dc=0\), where \(D=i\partial\bar\partial\). Compactness gives \(c\) constant. The component with one fiber leg then gives

\[
\partial\bar\partial\xi=0.
\]

The base \(\partial\bar\partial\)-lemma writes
\(\xi=\xi_{\mathrm{hol}}+\partial\varphi\). Since \(H^{1,0}(S)=0\), the holomorphic term vanishes:

\[
\xi=\partial\varphi
\tag{1}
\]

for a global complex-valued smooth function \(\varphi\).

Put \(f=\|\Omega\|_\omega\), and let \(f_0=\|\Omega\|_{\omega_0}\), a fixed positive constant. The decomposition of

\[
f\omega^2=f\eta^2+2c\,i(f\eta)\wedge\theta\wedge\bar\theta
\]

by fiber degree gives

\[
d(f\eta)=0,\qquad (f\eta)\wedge d\theta=0.
\tag{2}
\]

Thus

\[
\kappa=\frac f{f_0}\eta
\]

is Kähler. The Schur determinant and the norm of the fixed volume form give

\[
\kappa^2=\frac{c_0}{c}\,\kappa_0^2.
\tag{3}
\]

In particular \(\kappa\) is Ricci-flat, although its Kähler class has not yet been identified.

By (1), the remaining condition in (2) is
\(\kappa\wedge\bar\partial\partial\varphi=0\). This is the scalar harmonic equation for the complex function \(\varphi\), so compactness makes \(\varphi\) constant. Hence \(\xi=0\): the mixed base–fiber metric coefficient vanishes.

We have proved the normal form

\[
\boxed{\quad
\omega=a\kappa+cE_C,\qquad
a=\frac{f_0}{f}>0,\qquad c>0\text{ constant},
\quad}
\tag{4}
\]

with \(\kappa\) Ricci-flat Kähler and satisfying (3).

## Bundle and scalar equation

For the pulled-back curvature, the HYM equation for (4) is equivalent to

\[
F_h\wedge\kappa=0.
\]

Thus \(h\) is the unique normalized HYM metric \(h_\kappa\) on \(V\) for this base metric. This assertion applies to base classes admitting that metric; existence of the original solution already supplies it.

The physical tangent metric is the direct sum of \(a\kappa\) and a constant line metric. Ricci flatness gives \(\operatorname{Tr}R_\kappa=0\), so

\[
\operatorname{Tr}R_\omega^2
=\operatorname{Tr}R_\kappa^2-2(D\log a)^2.
\]

Anomaly is exactly

\[
\boxed{\quad
Da\wedge\kappa+2\alpha'(D\log a)^2
=\alpha'\psi_\kappa,\qquad
\psi_\kappa=
\operatorname{Tr}R_\kappa^2-\operatorname{Tr}F_{h_\kappa}^2.
\quad}
\tag{5}
\]

The form \(\psi_\kappa\) has zero integral. The source is fixed if \(\kappa\) is fixed, but it need not remain the same when comparing solutions with different base Kähler classes.

## Exact harmonic constraint

Because \(H^{1,0}(S)=0\), the product harmonic \((1,1)\)-forms split into the base harmonic forms and the constant fiber form. The exact normalization from the research problem becomes

\[
\boxed{\quad
c=c_0,\qquad
H_{\kappa_0}(a\kappa)=\kappa_0,\qquad
\kappa^2=\kappa_0^2.
\quad}
\tag{6}
\]

The last equality uses (3). In general, the middle condition is a system of base harmonic moments, not just the scalar condition \(\langle a\rangle=1\). The latter follows only after \(\kappa=\kappa_0\) is known.

Consequently the complete invariant reduction for a nonstandard bundle is (5)–(6), with the volume-normalized Ricci-flat base class among the unknowns. Replacing \(\psi_\kappa\) by the reference source without first fixing \(\kappa\) would discard a possible part of the invariant solution space.

## Base comparison identity

The harmonic constraint and anomaly give a further exact test for variation of the base metric. Let \(\kappa_h\) be the \(\kappa_0\)-harmonic representative of \([\kappa]\), and write

\[
\kappa=\kappa_h+D\varphi
\]

with a real global potential. Harmonic orthogonality in (6), and the fact that the Hodge star preserves harmonic forms, imply

\[
\int_S(a\kappa-\kappa_0)\wedge(\kappa_h-\kappa_0)=0.
\]

Since \(\kappa^2=\kappa_0^2\) pointwise, integration by parts gives

\[
\begin{aligned}
\mathcal L
&:=\int_S(a+1)(\kappa\wedge\kappa_0-\kappa_0^2)\\
&=-\int_S\varphi\,Da\wedge\kappa\\
&=-\alpha'\int_S\varphi\,\psi_\kappa
 +2\alpha'\int_S\varphi\,(D\log a)^2.
\end{aligned}
\tag{7}
\]

Pointwise arithmetic–geometric mean for two positive Hermitian matrices of the same determinant gives
\(\kappa\wedge\kappa_0\geq\kappa_0^2\), with equality exactly when \(\kappa=\kappa_0\). Therefore \(\mathcal L\geq0\), and it vanishes exactly at the reference base metric.

In particular, a base metric already harmonic for \(\kappa_0\) is forced to be \(\kappa_0\) by normalization alone, since then \(\varphi=0\). In general the two curvature terms on the last line of (7) are not controlled here. This identity exposes where the full anomaly equation would have to bound base-class variation; it does not supply such a bound.

## Standard embedding rigidity

Now take \(V=T^{1,0}S\). For every Ricci-flat Kähler \(\kappa\), its tangent metric, adjusted by a constant determinant normalization, is HYM for \(\kappa\). The uniqueness above identifies it with \(h_\kappa\), and hence

\[
\operatorname{Tr}F_{h_\kappa}^2=\operatorname{Tr}R_\kappa^2.
\]

Equation (5) has zero source. The local minimum-principle argument in [K3 product](k3-product.md) therefore forces \(a\) constant at every \(\alpha'>0\), without a global ellipticity assumption.

The metric (4) is now Kähler. For a closed \((1,1)\)-form, the harmonic constraint in (6) identifies its cohomology class, so

\[
a[\kappa]=[\kappa_0].
\]

Taking squares and using \(\kappa^2=\kappa_0^2\) gives \(a^2=1\), hence \(a=1\). The two Ricci-flat Kähler metrics are in the same class, so Calabi–Yau uniqueness gives \(\kappa=\kappa_0\). It follows that

\[
\boxed{\quad
(\omega,h)=(\omega_0,h_0).
\quad}
\]

Thus no nonstandard normalized solution in the entire elliptic-invariant metric class exists for the pulled-back K3 tangent bundle, at any positive coupling. This conclusion includes arbitrary initial mixed coefficients and arbitrary initial base Kähler classes. It does not impose an independent HYM equation on the full tangent connection \(R_\omega\).

For a general pulled-back \(V\), the scalar source in (5) remains. Neither a classification of its positive solutions nor a proof that (6) fixes the base class for all such solutions is supplied here. Metrics depending on the elliptic coordinate also remain outside this reduction.

The subsequent [base-class criterion](base-class.md) characterizes positive harmonic normalization by a finite-dimensional convex condition, while [base drift](base-drift.md) proves quantitative concentration and warp divergence for any nontrivial class sequence approaching the reference. Neither result resolves the full normalized scalar equation.
