# Global uniqueness exploration status

Updated 2026-11-15. The [research proposition](input/99-hull-strominger-global-uniqueness.md) is unresolved. No proof for unrestricted data and no counterexample have been obtained. The full [entry](ENTRY.md) and input authority statement were read before starting. The results below have explicit working derivations and await separately commissioned review; no independent review campaign was performed.

## Main result

The exact corrected Aeppli condition is equivalent, on solutions, to the linear harmonic normalization

\[
H_{\omega_0}\omega=\omega_0.
\]

For fixed \(D\), \(0<\beta<1\), and \(c,K>0\), every sufficiently small positive coupling solution satisfying

\[
\omega\geq c\omega_0,
\qquad \|\omega\|_{C^{2,\beta}(\omega_0)}\leq K
\]

equals the perturbative solution. No separate bound on the bundle metric is needed. The coupling threshold in this conditional result depends on \(c,K,\beta\), so it does not supply the unrestricted threshold in the question. See [local boundary](work/local-boundary.md).

The key estimate, with \(f=\|\Omega\|_\omega\), is

\[
\int_X f|\partial\omega|^2dV_\omega
=\alpha'\int_Xf\bigl(|R_\omega|^2-|\Lambda_\omega R_\omega|^2-|F_h|^2\bigr)dV_\omega.
\]

It proves zero coupling rigidity and controls torsion when tangent curvature is controlled. Its positive curvature term prevents an unconditional absorption argument. See [global estimate](work/global-estimate.md).

## Counterexample reduction

On a flat complex three torus, every bundle allowed by the question is the trivial line bundle. One nonflat metric solution at any positive coupling \(a\), with average \(\omega_0\), would yield counterexamples for that same fixed datum at

\[
\omega_m=m^{-2}[m]^*\omega,
\qquad \alpha'_m=a/m^2\downarrow0.
\]

The construction preserves the exact harmonic normalization. Thus the torus subcase of sufficiently small coupling uniqueness is equivalent to uniqueness at every positive coupling. No nonflat seed is known from this exploration. See [torus covering](work/torus-covering.md).

## Excluded family

| Family | Result | Derivation |
| --- | --- | --- |
| A product two torus and elliptic curve, metric invariant under the elliptic translations, arbitrary mixed coefficients | Flat for every positive coupling | [Explicit branch](work/explicit-branch.md) |
| Product of elliptic curves, diagonal metric with constant determinant | Flat for every positive coupling | [Global estimate](work/global-estimate.md) |
| Separated product conformally Kähler torus metric | Flat for every positive coupling | [Conformally Kähler reduction](work/conformal-kahler.md) |
| Warped \(K3\times C\) metric with the pulled-back K3 tangent bundle | Only the reference solution for every positive coupling | [K3 product](work/k3-product.md) |

The scalar rigidity proof works by a local minimum principle and does not assume global ellipticity. These are restrictions on ansatz families, not uniqueness theorems for every metric on the respective manifolds.

## Unresolved route

The affirmative route requires metric compactness for all solutions. The fixed harmonic normalization controls mass but does not itself control eigenvalues or derivatives. A uniformly equivalent, conformally balanced family with the correct projected class and unbounded derivatives is recorded in the estimate note; it fails the anomaly equation and is not a counterexample.

The negative route requires a genuinely varying torus seed, or an extra branch of the sourced scalar equation on \(K3\times C\). For a nonstandard bundle, the latter reduces to

\[
i\partial\bar\partial v\wedge\omega_S
+2(i\partial\bar\partial\log v)^2=\psi,
\qquad \langle v\rangle_S=1/\alpha',
\]

with fixed geometric source \(\psi=\operatorname{Tr}R_S^2-\operatorname{Tr}F_{h_0}^2\). Extra positive solutions with arbitrarily large mean would be needed. Standard admissible-branch estimates cannot be assumed for every smooth positive solution.

Current follow-up calculations concern the Chern-system principal symbol, the sourced scalar equation outside its usual elliptic cone, and the variational obstruction to a global comparison argument. Any result must retain the same fixed datum along the coupling sequence and use the full anomaly form equation, not only its scalar trace.

## Resume instruction

Read `ENTRY.md` fully on resumption, then this status and the work note relevant to the next route. Preserve the proven exclusions, avoid repeating their calculation without a concrete new issue, and continue at the compactness or seed obstruction. The goal remains active.
