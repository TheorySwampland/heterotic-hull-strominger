# Conformal tangent rigidity

Date: 2026-11-15. A scalar maximum principle gives all-coupling rigidity when the gauge metric is the determinant-normalized conformal tangent metric. More generally, pointwise domination of the signed projective tangent-curvature energy by the gauge energy forces Kählerness. The argument does not impose a tangent instanton equation on the original problem; it describes an additional hypothesis under which rigidity follows. It supplies no domination theorem for unrestricted solutions. These exploration derivations await separate review.

## Scalar balance identity

Let \(X\) be a compact connected complex threefold with a nowhere-zero holomorphic volume form, and let \(\omega\) be a smooth positive Hermitian form satisfying

\[
d(f\omega^2)=0,\qquad f=\|\Omega\|_\omega,\qquad u=\log f.
\]

Write \(D=i\partial\bar\partial\), \(dV=\omega^3/6\), and use the complex Laplacian \(\Delta_\omega u=\Lambda_\omega Du\). Thus \(\Delta_\omega u\leq0\) at a maximum. Set \(s=|\partial\omega|_\omega^2\).

Conformal balance gives \(\partial\omega^2=-\partial u\wedge\omega^2\) and its conjugate. Differentiating once more gives

\[
0=f^{-1}D(f\omega^2)
=Du\wedge\omega^2-i\partial u\wedge\bar\partial u\wedge\omega^2
+2D\omega\wedge\omega+2i\partial\omega\wedge\bar\partial\omega.
\tag{1}
\]

The primitive decomposition \(\partial\omega=\psi-\tfrac12\partial u\wedge\omega\) implies

\[
i\partial\omega\wedge\bar\partial\omega
=\bigl(-s+|\partial u|^2\bigr)dV,
\qquad
i\partial u\wedge\bar\partial u\wedge\omega^2
=2|\partial u|^2dV.
\]

The gradient terms cancel in (1), leaving the exact pointwise identity

\[
\boxed{\qquad
\Delta_\omega u
=s-\frac{D\omega\wedge\omega}{dV}.
\qquad}
\tag{2}
\]

Its weighted integral recovers the torsion identity in [global estimate](global-estimate.md), but its pointwise sign at an extremum contains additional information.

## A maximum principle with a quadratic Hessian term

Let \(H=\omega^{-1}Du\) denote the Hermitian complex Hessian endomorphism, and put

\[
\sigma_2(H)=\sum_{i<j}\lambda_i\lambda_j
=\tfrac12\left((\operatorname{Tr}H)^2-\operatorname{Tr}(H^2)\right).
\]

Suppose a smooth nonnegative function \(\gamma\) satisfies

\[
\Delta_\omega u-2\gamma\sigma_2(H)\geq0
\quad\text{everywhere}.
\tag{3}
\]

Then \(u\) is constant. Indeed, at any global maximum, \(H\leq0\), so \(\sigma_2(H)\geq0\), while \(\operatorname{Tr}H\leq0\). Equation (3) forces \(\operatorname{Tr}H=0\), and consequently \(H=0\).

The equation can be written as a linear inequality for this fixed function, with smooth coefficients depending on its Hessian:

\[
L_u u\geq0,
\qquad
L_u v=
\left[I-\gamma\bigl((\operatorname{Tr}H)I-H\bigr)\right]
:\bigl(\omega^{-1}Dv\bigr).
\tag{4}
\]

At every maximum point the coefficient endomorphism is exactly \(I\), hence positive on a neighborhood. The usual strong maximum principle for this locally uniformly elliptic real operator makes \(u\) constant on that neighborhood. The global maximum set is therefore open as well as closed. Connectedness proves the claim.

No ellipticity assumption away from the maximum set is used. The coefficient in (4) is not asserted to be positive everywhere before the argument.

As a first consequence, if

\[
D\omega=-\gamma(Du)^2,\qquad\gamma\geq0,
\tag{5}
\]

then (2) becomes

\[
\Delta_\omega u-2\gamma\sigma_2(H)=s\geq0.
\]

Thus \(u\) is constant and then \(s=0\): \(\omega\) is Kähler and Ricci-flat. This statement needs neither a Kähler reference nor a small coefficient.

## Projective curvature criterion

Now assume the full anomaly and gauge HYM equations of the research problem. Write

\[
r=\operatorname{Tr}R_\omega,\qquad
R^0=R_\omega-\tfrac13rI_3,
\qquad
Q=\operatorname{Tr}\bigl((R^0)^2\bigr)-\operatorname{Tr}F_h^2.
\]

The holomorphic volume form gives

\[
r=2\partial\bar\partial u=-2iDu.
\]

Consequently anomaly is exactly

\[
D\omega=\alpha'Q-\frac{4\alpha'}3(Du)^2.
\tag{6}
\]

Define the real scalar

\[
q=\frac{Q\wedge\omega}{dV}
=|R^0|^2-|\Lambda_\omega R^0|^2-|F_h|^2,
\tag{7}
\]

where the last equality uses \(\Lambda_\omega F_h=0\). Combining (2) and (6),

\[
\boxed{\qquad
\Delta_\omega u-\frac{8\alpha'}3\sigma_2(H)
=s-\alpha' q.
\qquad}
\tag{8}
\]

If \(q\leq0\) pointwise, the right side is nonnegative. The maximum principle proves \(u\) constant, and (8) then gives \(s=\alpha' q\). Both signs force \(s=q=0\). Thus \(\omega\) is Kähler and Ricci-flat at every positive coupling.

For a normalized solution of the original fixed datum, the harmonic condition \(H_{\omega_0}\omega=\omega_0\) now fixes the Kähler class. Calabi–Yau uniqueness gives \(\omega=\omega_0\); normalized HYM uniqueness gives \(h=h_0\). This conclusion is conditional on (7) being nonpositive everywhere, not on an additional tangent HYM equation.

The pointwise hypothesis is stronger than an integrated projective-energy comparison. The trace contribution cannot simply be discarded in the weighted integral, so the integral comparison alone is not established as sufficient here.

## Conformal tangent metric

Suppose the allowed fixed holomorphic bundle is \(E\cong T^{1,0}X\), so in particular this tangent bundle is stable for the reference class. Assume the unknown gauge metric is conformal to the tangent metric \(g\) defined by \(\omega\). Its determinant normalization fixes the factor:

\[
h=c\,f^{2/3}g,
\tag{9}
\]

where \(c>0\) is the constant determined by the prescribed determinant section and \(\Omega\). Multiplication by a constant has no effect on Chern curvature. Under a conformal change,

\[
F_h
=R_\omega-\frac23\partial\bar\partial u\,I_3
=R_\omega-\tfrac13rI_3
=R^0.
\tag{10}
\]

Thus \(Q=0\) as a full \((2,2)\)-form, and anomaly reduces to (5) with \(\gamma=4\alpha'/3\). The maximum principle proves Kählerness without even needing the HYM equation at this intermediate step. The full normalized system then selects exactly \((\omega_0,h_0)\) for every \(\alpha'>0\).

The reference pair exists in this sector: the Ricci-flat tangent metric, adjusted by a constant to normalize its determinant, is HYM and has exactly the same Chern curvature as \(\omega_0\). Thus anomaly vanishes at the reference for every coupling.

The same argument allows \(E=T^{1,0}X\otimes L\) for a fixed unitary flat line bundle with compatible determinant trivialization, when the datum satisfies the stated stability and integral Chern-class requirements. Tensoring (9) with its flat metric leaves (10) unchanged. No claim that every such flat twist automatically satisfies the integral Chern-class condition is needed.

## Limit of the argument

This is a restriction on the relation between the two unknown metrics. For a general solution on \(E=T^{1,0}X\), the HYM metric need not equal the conformal metric (9); its existence does not imply that \(R^0\) is primitive or that \(Q\) vanishes. Stability supplies uniqueness of the gauge metric for a given base metric, but does not identify it with a candidate that has not been shown to be HYM.

More generally, the research problem supplies no pointwise inequality \(q\leq0\). On a hypothetical weak-curvature nonflat solution with flat reference and flat gauge bundle, the projective sector isolated in [signed curvature](signed-curvature.md) instead carries positive leading energy. The new maximum principle therefore does not close that route. It shows that any additional solution must violate the projective domination condition somewhere, and that the conformal tangent sector cannot provide a counterexample at any coupling.
