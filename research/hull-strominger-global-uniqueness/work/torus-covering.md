# Torus covering reduction

For the flat complex torus subcase, a single nonflat solution at any positive coupling would disprove the sufficiently small coupling proposition for one fixed datum. This is a conditional reduction, not a constructed counterexample. The derivation below is new work in this exploration and awaits independent review.

## Datum and normalization

Let \(X=\mathbb C^3/\Lambda\), let \(\Omega\) be a nonzero constant holomorphic volume form, and take \(E=\mathcal O_X\) with its fixed determinant section. The determinant normalization forces \(h=1\), so \(F_h=0\). A translation invariant positive form \(\omega_0\) is the Ricci flat reference in its Kähler class.

Write \(H_0\) for harmonic projection on real \((1,1)\) forms for \(\omega_0\). The class condition in the [problem](../input/99-hull-strominger-global-uniqueness.md) is equivalent, on solutions, to

\[
H_0\omega=\omega_0.
\]

Indeed \(B_0\eta\) is orthogonal to every \(\partial\bar\partial\)-closed \((1,1)\) form: integrate the two adjoints in its definition against such a form. In particular its harmonic projection vanishes. The corrected representative \(P_0\omega=\omega-B_0(i\partial\bar\partial\omega)\) is pluriclosed, has the same harmonic projection as \(\omega\), and on a compact Kähler manifold a pluriclosed form represents zero in Aeppli cohomology exactly when its harmonic component vanishes. On a flat torus, \(H_0\omega\) is simply the coefficientwise translation average in a constant holomorphic frame.

Consequently every smooth positive torus metric has a positive translation invariant average. If a nonflat solution is found without a prescribed average, choose that average as \(\omega_0\) and its class as \(\kappa\). This chooses one datum once; it does not change the datum along the sequence below.

## Covering construction

Suppose \(\omega_*\) solves

\[
d(\|\Omega\|_{\omega_*}\omega_*^2)=0,
\qquad
i\partial\bar\partial\omega_*
=a\operatorname{Tr}R_{\omega_*}^2,
\qquad H_0\omega_*=\omega_0
\]

for some \(a>0\), and suppose \(\omega_*\ne\omega_0\). For an integer \(m\geq1\), let \(p_m:X\to X\) be multiplication by \(m\), and define

\[
\omega_m=m^{-2}p_m^*\omega_*,
\qquad a_m=m^{-2}a.
\]

These are smooth positive forms on the same complex torus. In the constant coordinate frame, their coefficient matrix is \(g_*(mz)\). Translation average is invariant under \(p_m\), so \(H_0\omega_m=\omega_0\).

The Chern connection is unchanged by constant scaling of its Hermitian metric and is natural under holomorphic local isomorphisms. Thus

\[
R_{\omega_m}=p_m^*R_{\omega_*},
\qquad
i\partial\bar\partial\omega_m
=m^{-2}a\,p_m^*(\operatorname{Tr}R_{\omega_*}^2)
=a_m\operatorname{Tr}R_{\omega_m}^2.
\]

For balance, \(p_m^*\Omega=m^3\Omega\), while scaling a Hermitian form by \(m^{-2}\) scales the norm of a three form by \(m^3\). The factors cancel:

\[
\|\Omega\|_{\omega_m}=p_m^*\|\Omega\|_{\omega_*},
\qquad
\|\Omega\|_{\omega_m}\omega_m^2
=m^{-4}p_m^*(\|\Omega\|_{\omega_*}\omega_*^2).
\]

This proves conformal balance. The bundle and its normalized metric stay fixed and flat, so all equations and the exact normalization are satisfied for the same \(D\) at \(a_m\downarrow0\).

The flat pair \((\omega_0,1)\) is itself a solution for every positive coupling. Every element of \(\mathcal G_D\) fixes that pair. If \(\omega_m=\omega_0\), then \(p_m^*\omega_*=p_m^*\omega_0\), and surjectivity and local invertibility of \(p_m\) give \(\omega_*=\omega_0\), contrary to the hypothesis. Thus the two solutions are inequivalent at every \(a_m\).

The map \(p_m\) is not being included in \(\mathcal G_D\); it is a finite covering used to construct another solution.

## Consequence for the research target

For a fixed flat torus datum with trivial line bundle, the following statements are equivalent:

1. The normalized solution is unique modulo \(\mathcal G_D\) for every sufficiently small positive coupling.
2. The normalized solution is the flat reference for every positive coupling.

The forward implication is the covering construction by contradiction. The reverse implication is immediate. The reduction removes the need to locate a small coupling seed on a torus: any positive coupling would suffice. It does not supply such a seed.

The exclusion of elementary rescaling in the problem remains correct. The construction combines scaling with an expanding finite self covering, which restores every harmonic pairing and hence the prescribed class.

## Derivative scale

If \(g_*\) is nonconstant, the coefficient oscillation of \(g_*(mz)\) does not decrease with \(m\), while its derivatives of order \(k\) scale by \(m^k\). The metrics remain uniformly equivalent to \(\omega_0\), because the range of the coefficient matrix does not change. Curvature measured in \(\omega_m\) scales by \(m^2\), and

\[
a_m\|R_{\omega_m}\|_{L^\infty(\omega_m)}
=a\|R_{\omega_*}\|_{L^\infty(\omega_*)}.
\]

Such a sequence, if a seed exists, would evade derivative compactness while keeping uniform metric equivalence and the exact corrected class. It need not lie in a regime of small coupling times curvature.

## Next calculation

The scalar product ansatz and metrics depending on one complex coordinate are excluded in [the explicit branch note](explicit-branch.md). A viable torus seed must leave those families. A direct search should use the conformally balanced variable \(\Psi=\|\Omega\|_\omega\omega^2\), enforce positivity and closure, and solve the full Chern anomaly equation without imposing an unproved global ellipticity condition.
