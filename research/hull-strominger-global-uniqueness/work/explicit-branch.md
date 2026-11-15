# Explicit branch exploration

Status: partial rigidity results, 2026-11-15. The proposition in [the problem](../input/99-hull-strominger-global-uniqueness.md) remains unresolved. The argument below excludes an entire symmetry class of potential torus counterexamples; it does not exclude metrics depending on every torus direction. The calculations are research results awaiting any separately commissioned review.

## Bundle reduction on a torus

For a compact complex torus \(X\), every bundle allowed by the problem is the trivial line bundle. Indeed, \(c_1(E)=c_2(E)=0\), and the reference Hermitian–Yang–Mills connection has zero curvature by its Chern–Weil energy identity against the flat Kähler form. Stability makes its unitary monodromy irreducible. Since \(\pi_1(X)\) is abelian, an irreducible unitary representation has rank one. The specified nowhere-zero determinant section then trivializes \(E\), and its pointwise normalization fixes \(h=1\) in that trivialization. In particular \(F_h=0\) for every unknown admitted by the problem.

Thus the torus seed question is exactly the metric system

\[
d(\|\Omega\|_\omega\omega^2)=0,
\qquad
i\partial\bar\partial\omega=\alpha'\operatorname{Tr}R_\omega^2.
\]

## Rigidity with an elliptic translation symmetry

**Proposition.** Let \(X=S\times C\), where \(S\) is a compact complex two-torus and \(C\) an elliptic curve. Every smooth positive solution of the preceding system with \(\alpha'>0\) whose metric is invariant under translations of \(C\) is a constant Hermitian metric in the global holomorphic frame. Consequently, after imposing the fixed corrected Aeppli normalization, it equals the flat reference metric. No smallness, ellipticity, or curvature hypothesis is needed within this symmetry class.

The proof allows arbitrary mixed base–fiber coefficients. Write the Schur decomposition

\[
\omega=\eta+c\,i\theta\wedge\bar\theta,
\qquad
\theta=dz+\xi,
\]

where \(z\) is the elliptic coordinate, \(\eta\) is a positive \((1,1)\)-form on \(S\), \(c>0\) is a function on \(S\), and \(\xi\) is a smooth \((1,0)\)-form on \(S\). All these objects are global: \(dz\) denotes the global holomorphic one-form on \(C\).

### Anomaly equation

In a constant holomorphic frame for \(TX\), the Hermitian matrix depends only on the base variables. Hence its Chern curvature has only base differential-form legs, and \(\operatorname{Tr}R_\omega^2\) is a base \((2,2)\)-form.

The coefficient of \(dz\wedge d\bar z\) in \(i\partial\bar\partial\omega\) therefore gives

\[
\partial\bar\partial c=0.
\]

Compactness gives that \(c\) is constant. The coefficient with exactly one fiber leg then gives

\[
\partial\bar\partial\xi=0.
\]

Since \(S\) is Kähler, the \(\partial\bar\partial\)-lemma implies

\[
\xi=\xi_0+\partial v,
\]

where \(v\) is a global complex-valued smooth function and \(\xi_0\) is holomorphic. For completeness, \(\bar\partial\xi\) is \(d\)-closed and \(\bar\partial\)-exact, so it is \(\partial\bar\partial\)-exact; subtracting the corresponding \(\partial\)-potential leaves a holomorphic one-form. On a torus \(\xi_0\) has constant coefficients.

### Conformal balance

Put \(\rho=\|\Omega\|_\omega\). Up to a fixed positive constant,

\[
\rho=(c\det\eta)^{-1/2}.
\]

The determinant here is measured against a constant holomorphic volume form on \(S\). From

\[
\rho\omega^2=\rho\eta^2+2c\,i(\rho\eta)\wedge\theta\wedge\bar\theta
\]

and the decomposition by number of fiber legs, conformal balance gives

\[
d\kappa=0,
\qquad
\kappa\wedge d\theta=0,
\qquad
\kappa:=\rho\eta.
\]

Thus \(\kappa\) is a Kähler metric on \(S\). Since \(c\) is constant,

\[
\det\kappa=\rho^2\det\eta=\text{constant},
\]

so \(\kappa\) is Ricci-flat. It is therefore the translation-invariant flat representative of its Kähler class on the torus.

Using \(\xi=\xi_0+\partial v\), the remaining balance equation is

\[
\kappa\wedge\bar\partial\partial v=0.
\]

This is the scalar harmonic equation for the complex function \(v\). Compactness gives \(v\) constant. Consequently \(\theta=dz+\xi_0\) is a constant holomorphic one-form, and

\[
\omega=e^u\kappa+c\,i\theta\wedge\bar\theta
\]

for a globally defined real function \(u\) on \(S\).

### Scalar rigidity without an ellipticity assumption

In the constant holomorphic frame adapted to \(\theta\), the tangent metric is the direct sum of \(e^u\kappa\) and a constant line metric. Since \(\kappa\) is flat,

\[
\operatorname{Tr}R_\omega^2
=2(\partial\bar\partial u)^2
=-2A^2,
\qquad A:=i\partial\bar\partial u.
\]

The anomaly equation becomes

\[
i\partial\bar\partial(e^u)\wedge\kappa+2\alpha' A^2=0.
\tag{1}
\]

At a global minimum \(p\) of \(u\), one has \(du(p)=0\) and \(A(p)\geq0\). Equation (1) gives

\[
e^{u(p)}A(p)\wedge\kappa+2\alpha' A(p)^2=0.
\]

Both terms are nonnegative, and the first vanishes only if \(A(p)=0\). Hence

\[
\chi:=e^u\kappa+2\alpha' A
\]

is positive in a neighborhood of \(p\). On that neighborhood, (1) can be written as the linear equation with coefficients frozen at the given solution,

\[
i\partial\bar\partial u\wedge\chi
+e^u i\partial u\wedge\bar\partial u\wedge\kappa=0.
\]

The second term is a first-order drift applied to \(u\), with smooth real coefficients obtained by freezing one factor \(du\). The principal part is uniformly elliptic on a sufficiently small neighborhood, and there is no zeroth-order term. The strong minimum principle shows that \(u\) equals its global minimum throughout this neighborhood. Applying this at every minimum shows that the minimum set is both open and closed. Therefore \(u\) is constant on connected \(S\).

This argument uses positivity only near a minimum; it does not assume a globally admissible elliptic branch.

### Normalization

The resulting \(\omega\) has constant coefficients, so \(R_\omega=0\) and its corrected representative is \(\omega\) itself. The reference metric on a torus is also constant. Distinct constant real \((1,1)\)-forms represent distinct Aeppli classes. The fixed target class therefore implies \(\omega=\omega_0\).

## More elementary excluded family

If the coefficient matrix of a torus metric factors through one elliptic coordinate, its Chern curvature has form \(M\,dz\wedge d\bar z\), hence \(\operatorname{Tr}R_\omega^2=0\). The anomaly equation then makes \(\omega\) pluriclosed. Conformal balance together with pluriclosedness forces the compact metric to be Kähler, as recalled in the [local reference](../input/arxiv-2607.15804v1/source/main.tex), introduction immediately after equations (1)–(3). Conformal balance makes that Kähler metric Ricci-flat; the fixed class gives \(\omega_0\). The stronger proposition above also excludes metrics depending on two full complex coordinates and having mixed fiber coefficients.

## Remaining direction

The covering mechanism described in the unit's other work reduces a torus counterexample at arbitrarily small coupling to finding one nonflat normalized positive solution at any positive coupling. The proposition above shows that such a seed on a product torus cannot retain a full elliptic-factor translation symmetry. Metrics depending on all three complex coordinates, or a genuinely non-product reduction, remain possible routes; no existence evidence has been obtained for them here.

For the analogous \(K3\times C\) warped product and a nonzero bundle source, see [the product calculation](k3-product.md). In the standard-embedding case its scalar equation is again (1), so the same minimum argument rules out every nonconstant warp factor at every positive coupling. The nonstandard bundle source is the first surviving scalar route.
