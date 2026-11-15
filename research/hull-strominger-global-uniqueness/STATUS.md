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

## Flat reference gap

For every datum with flat \(\omega_0\), including a flat quotient with nontrivial unitary tangent holonomy, there is a dimensional \(c_3>0\) such that

\[
\alpha'\sup_X\left(
\frac{\lambda_{\max}(\omega_0^{-1}\omega)}
{\lambda_{\min}(\omega_0^{-1}\omega)}
|R_\omega|_\omega\right)<c_3
\quad\Longrightarrow\quad (\omega,h)=(\omega_0,h_0).
\]

This requires no derivative bound, metric closeness, or bound on overall metric scale. It follows from a weighted coframe Bochner identity and flat-reference Chern transgression. An additional branch with bounded anisotropy must have intrinsic curvature at least of order \(1/\alpha'\). The needed curvature–anisotropy bound is not derived from the fixed class. See [flat reference gap](work/global-compactness.md).

For every diagonal conformally balanced torus metric, the stronger intrinsic criterion

\[
\sqrt6\,\alpha'\|R_\omega\|_{L^\infty(\omega)}<1
\quad\Longrightarrow\quad\omega=\omega_0
\]

now removes the anisotropy factor entirely. The pointwise connection estimate \(|A|^2\leq3|\partial\omega|^2\), together with flat transgression, proves it for variable determinant and arbitrary coordinate dependence. Thus every additional diagonal branch must have intrinsic curvature at least \(1/(\sqrt6\alpha')\), regardless of collapse or anisotropy. See [intrinsic gap](work/intrinsic-gap.md). The earlier mixed anomaly equations remain in [diagonal torus equation](work/torus-diagonal.md).

## Counterexample reduction

On a flat complex three torus, every bundle allowed by the question is the trivial line bundle. One nonflat metric solution at any positive coupling \(a\), with average \(\omega_0\), would yield counterexamples for that same fixed datum at

\[
\omega_m=m^{-2}[m]^*\omega,
\qquad \alpha'_m=a/m^2\downarrow0.
\]

The construction preserves the exact harmonic normalization. Thus the torus subcase of sufficiently small coupling uniqueness is equivalent to uniqueness at every positive coupling. No nonflat seed is known from this exploration. See [torus covering](work/torus-covering.md).

## Numerical torus search

A search in general nondiagonal real-symmetric balanced Fourier variables found a nonzero low-mode Galerkin root. Increasing the support improved its projected equation but worsened its full residual. A subsequent solve against the full anomaly equation reduced the finer-grid RMS residual to approximately \(8.40\times10^{-3}\), still about 34 percent of the linear-term RMS. A same-space continuation plateaued with only a few parts per million relative improvement.

This is a failed candidate, not a PDE solution or a counterexample. The metric remained positive at the diagnostic grid points; neither small full residual nor continuum positivity certification was achieved. The code, coefficients, and progress history are retained through [compact torus search](work/torus-search.md). The completed numerical branch should not be restarted without a new mechanism or a materially different search space.

The full complex-Hermitian enlargement has now also been tested. Transpose-sensitive Chern and Hodge conventions were checked by direct exterior algebra before running five mixed real/imaginary full-residual trials at coefficient norms \(0.25\) and \(0.6\). Their finer-grid errors remained 36–52 percent of the linear term. Four eliminated the imaginary component numerically; the fifth retained a small remnant with large error. No near-solution or certified counterexample emerged. All runs finished, and their coefficients and checkpoints are preserved in [complex torus search](work/torus-complex.md). Those five runs were restricted to real-coordinate dependence and modest anisotropy.

A subsequent rotating-projector family enforced positivity globally and probed strong anisotropy: \(H\geq0.01I\), \(G\geq10^{-4}I\), with final sampled reference condition numbers about 188–196. Both full-residual runs selected the coupling's lower bound and retained essentially 100 percent of the linear anomaly error. They produced no cancellation or near-solution. Scale-normalized errors and all parameters are saved in [positive balanced family](work/positive-balanced.md). The preceding fixed-projector finite-profile and nonresonant Jacobi alternatives were excluded analytically before optimization; no runs of those excluded families were made.

The enlargement to all six real coordinates has also finished. Eight rotating frequencies spanning \(\mathbb Z^6\) preserve exact positivity and balance, with separate holomorphic and antiholomorphic derivatives checked at genuinely complex jets. Both runs again selected the coupling's lower bound. Independent 16,384-point Sobol diagnostics retained normalized RMS errors about \(0.165\), essentially 100 percent of the linear term; explicit anisotropic core probes had maximum coefficient defects about \(0.983\) and reference condition numbers 168–170. An exact mean-scale bound excludes overall scale collapse as the explanation. Neither endpoint is a near-solution, and no process remains live. See [six-coordinate search](work/torus-six.md). These sampled failures do not exclude the full rotating family.

## Excluded family

| Family | Result | Derivation |
| --- | --- | --- |
| A product two torus and elliptic curve, metric invariant under the elliptic translations, arbitrary mixed coefficients | Flat for every positive coupling | [Explicit branch](work/explicit-branch.md) |
| Product of elliptic curves, diagonal metric with constant determinant | Flat for every positive coupling | [Global estimate](work/global-estimate.md) |
| Separated product conformally Kähler torus metric | Flat for every positive coupling | [Conformally Kähler reduction](work/conformal-kahler.md) |
| Diagonal balanced torus metric with finite Fourier logarithms \(a_i=\log q_i\), arbitrary finite support | Flat for every positive coupling | [Compact torus search](work/torus-search.md) |
| Coefficients depending only on real coordinates, with constant positive real part of \(H=\sqrt{\det G}G^{-1}\) and arbitrary imaginary skew part | Constant for every positive coupling | [Skew sector](work/skew-sector.md) |
| Fixed transverse rank-one projectors with finite trigonometric profiles and pairwise noncolliding highest frequencies | Constant for every positive coupling | [Positive balanced family](work/positive-balanced.md) |
| Jacobi elliptic ridge profiles with the specified nonresonant direction condition | No solution in the nonconstant positive-weight family | [Meromorphic pole](work/meromorphic-pole.md) |
| Three-axis cyclic rotating projectors | Only zero oscillatory weights can solve anomaly | [Phase cycle](work/phase-cycle.md) |
| A positive constant matrix conjugated by diagonal Fourier characters | Flat for every positive coupling | [Unipotent Laurent obstruction](work/nilpotent-laurent.md) |
| Unipotent triangular Gram matrix \(H=LL^*\), real-valued finite Fourier entries in six coordinates, allowing independent constant phases | Flat for every positive coupling | [Unipotent Laurent obstruction](work/nilpotent-laurent.md) |
| The same triangular family with complex finite Fourier entries, at least one entry constant | Flat for every positive coupling | [Unipotent Laurent obstruction](work/nilpotent-laurent.md) |
| Warped \(K3\times C\) metric with the pulled-back K3 tangent bundle | Only the reference solution for every positive coupling | [K3 product](work/k3-product.md) |

The scalar rigidity proof works by a local minimum principle and does not assume global ellipticity. These are restrictions on ansatz families, not uniqueness theorems for every metric on the respective manifolds.

For the constant-real-part skew family, fiber integration of the physical tangent Chern–Simons form gives

\[
\Delta\phi+\frac{\alpha'}2
\frac{1+|b|^2}{(1-|b|^2)^2}\det D^2\phi=0,
\qquad b=b_0+\nabla\phi,
\]

after normalizing the constant real part. Positivity of the determinant coefficient gives the minimum principle. If the real part varies, the necessary scalar equation acquires a mixed commutator term of indefinite sign. The full reduction and an explicit local obstruction to simply extending that argument are in [mixed torus coupling](work/mixed-torus.md).

The finite-profile exclusion uses a rank-one flag along complex Fourier rays: Chern curvature decays while any nonzero polynomial anomaly term grows on a suitable ray. The Jacobi exclusion instead compares pole orders, with explicit nondegeneracy hypotheses. The cyclic rotating family is excluded by a translation symmetry of the curvature trace that the metric anomaly does not share. These are separate mechanisms with separate hypotheses, not a theorem for every positive balanced matrix.

Finite Fourier matrices also satisfy a necessary condition at complex determinant zeros: the exact physical curvature form is \(\mathcal N/(\det H)^3\), with an explicit Laurent-polynomial numerator. Anomaly requires coefficientwise divisibility by \((\det H)^3\). A positive balanced six-coordinate example has a nonzero cubic pole and is thereby excluded. This is not a universal rotating-family exclusion; constant-determinant Laurent matrices evade the pole condition. See [determinant zero](work/determinant-zero.md).

For the unipotent triangular family, an explicit semipositive form \(\kappa\) gives the exact anomaly equation \(i\partial\bar\partial(\omega-2\alpha'\kappa)=0\). Combining its highest Fourier coefficient with balance excludes every real-valued finite Fourier chain, including leading-frequency collisions. The remaining complex chain must have all three entries nonconstant and obey a constant nonnegative fiber-energy constraint. Neither positivity nor conformal balance of the corrected form follows. See [unipotent Laurent obstruction](work/nilpotent-laurent.md).

## Unresolved route

The affirmative route requires metric compactness for all solutions. The fixed harmonic normalization controls mass but does not itself control eigenvalues or derivatives. A uniformly equivalent, conformally balanced family with the correct projected class and unbounded derivatives is recorded in the estimate note; it fails the anomaly equation and is not a counterexample.

Two global tests have now been delimited more sharply. The skew-energy identity has both signs on positive balanced fields with the same harmonic target; an off-shell family even satisfies the integrated identity at arbitrarily small couplings while failing local anomaly. See [mixed energy](work/mixed-energy.md). Also, every conformally balanced torus metric satisfies the sharp bound \(\int\sqrt{\det H}\leq\sqrt{\det\int H}\). Equality characterizes a conformally Kähler family and permits unbounded derivatives with both relevant mean matrices fixed. See [balanced determinant](work/balanced-determinant.md). Neither test replaces the missing use of the full anomaly equation.

The intrinsic-gap route reduces to a global weighted connection estimate for general matrices. A local holomorphic shear rules out the pointwise version but does not settle the integrated version. A two-active-real-coordinate Hessian identity gives an exact estimate with weight \(f^{5/4}\); its rigidity application belongs to an already excluded symmetry family. In three active real directions, an exact Fourier calculation produces both signs at fourth order, disproving the same constant-three comparison. The ordinary Kähler cofactor identity controls only fixed derivative contractions and still loses a metric comparison factor. A larger universal intrinsic estimate remains open. See [intrinsic gap](work/intrinsic-gap.md).

The negative route requires a genuinely varying torus seed, or an extra branch of the sourced scalar equation on \(K3\times C\). For a nonstandard bundle, the latter reduces to

\[
i\partial\bar\partial v\wedge\omega_S
+2(i\partial\bar\partial\log v)^2=\psi,
\qquad \langle v\rangle_S=1/\alpha',
\]

with fixed geometric source \(\psi=\operatorname{Tr}R_S^2-\operatorname{Tr}F_{h_0}^2\). Extra positive solutions with arbitrarily large mean would be needed. Standard admissible-branch estimates cannot be assumed for every smooth positive solution.

For this scalar equation, sliding the known large-mean family from below and above gives a stronger necessary condition. Any additional normalized product branch at small coupling has

\[
\min_S f<C\alpha',
\]

and its scalar principal form changes from positive definite to negative definite, becoming singular somewhere. At an upper contact point, \(f\geq1-O(\alpha')\) while \(i\partial\bar\partial\log f<-f\kappa/(4\alpha')\). Thus both collapse and curvature on the inverse-coupling scale are necessary within this ansatz. See [sourced scalar](work/sourced-scalar.md), which also gives a smooth noncompact radial profile crossing ellipticity and explains why it does not produce the required compact large-mean sequence.

## Ellipticity obstruction

Positivity and the differential equations do not imply ellipticity locally. The full Chern system has an explicit smooth positive local solution

\[
\omega=E_1+q(E_2+E_3),
\qquad q=1+\frac{z_2+\bar z_2}{\sqrt{2\alpha'}},
\qquad E_j=i\,dz_j\wedge d\bar z_j,
\]

on the open set \(q>0\), with a genuine principal-symbol kernel at the origin. It does not extend by this construction to an allowed compact datum. See [ellipticity](work/ellipticity.md). Any successful automatic ellipticity argument for the research problem must use compactness or its global normalization essentially.

The exact Chern transgression makes the canonical correction derivative an order zero operator,

\[
DC_g[v]=Q_0\bigl(2i\operatorname{Tr}(g^{-1}vR_g)\bigr),
\qquad Q_0=B_0i\partial\bar\partial.
\]

This gives normal-direction invertibility when coupling times curvature is small. However, the dilaton volume has an indefinite Hessian on the harmonic slice, and the natural ambient correction to its first variation is not closed. The simple straight-segment variational route therefore does not yield global uniqueness. See [dilaton variation](work/variational-route.md).

## Next route

The scalar equation now has the closed-coefficient form

\[
Dv\wedge\widehat\kappa=\psi,
\qquad \widehat\kappa=\kappa-2D(1/v),
\qquad [\widehat\kappa]=[\kappa].
\]

An extra large-mean branch forces degeneration of this coefficient. The exact local model \(v_\varepsilon=(\varepsilon+x_1^2+x_2^2)^{-1}\) has logarithmically divergent mass near a totally real surface. Under a controlled Morse–Bott reciprocal limit, this real codimension two geometry is necessary; a complex curve is excluded. Simple additive regularization cannot globalize the model. See [reciprocal limit](work/reciprocal-limit.md).

The remaining scalar problem is specifically a compact, collapsing, type-changing branch for one fixed geometric source. That source is real analytic, so an exact source-free open patch cannot simply be inserted. Nevertheless a fixed nonzero radial analytic source admits a local forced tube with the same divergent mass. A compact matching retaining that asymptotic would have a core parameter exponentially small in \(1/\alpha'\). These local models and the precise geometric-source restrictions are in [geometric source](work/geometric-source.md).

The tube matching calculation now isolates two obstacles. In the tangentially invariant sector, angular mode \(m\geq2\) has exact hypergeometric solutions and infinitely many Dirichlet or fixed-Robin resonance parameters, with ratio tending to \(\exp[-2\pi/\sqrt{3m^2-4}]\). But forced matching at a resonance requires a weighted orthogonality condition. More seriously, the full operator has signature \((2,2)\) outside the core and is non-Fredholm in the usual elliptic Sobolev scale, even away from these resonances. A standard elliptic inverse or finite-dimensional reduction therefore does not provide the missing construction. Regular polynomial responses to finite source jets exist at the leading core level. See [tube matching](work/compact-matching.md).

A compact scalar approximate family also shows that smooth source bounds and semipositivity of \(\widehat\kappa\) cannot alone yield a uniform mean bound across sources. Its sources converge smoothly, its mean diverges logarithmically, and its residual for the limiting fixed smooth source is exponentially small in the mean. The limit source is nonanalytic and not an allowed geometric source; no exact fixed-source branch follows. See [compact approximate concentration](work/scalar-global-bound.md).

The negative route requires a curved-background local expansion for the actual source and an exterior matching theory adapted to this full mixed-type operator. The known core modes provide a concrete matching condition, but the missing full inverse theory is a substantive obstacle. The affirmative alternative is a global estimate using the exact geometric source, beyond smooth source norm bounds and semipositivity. Neither has been established. Positivity and closedness of the balanced current alone do not exclude this real concentration geometry.

For the full proposition, the metric compactness route and fully varying torus seed route remain open. Any further result must retain the same fixed datum along the coupling sequence and use the full anomaly form equation, not only its scalar trace. No global construction or estimate currently bridges these gaps.

The completed six-coordinate rotating search closes the previously proposed numerical enlargement without finding a candidate. Further optimization needs a new mechanism or substantially different family. The exact determinant-divisibility condition can screen finite Fourier proposals first. A surviving unimodular triangular seed must have all three entries nonconstant, with at least one not confined to a fixed real line in \(\mathbb C\); the full real-valued family and its constant-phase variants are excluded. The positive correction and fiber-energy constraint offer a concrete polynomial system for that remaining complex case. On the affirmative side, the unrestricted weighted connection estimate is the precise gap after the diagonal intrinsic result, and the three-coordinate sign calculation rules out only its simplest constant, not every possible estimate.

## Resume instruction

Read `ENTRY.md` fully on resumption, then this status and the work note relevant to the next route. Preserve the proven exclusions, avoid repeating their calculation without a concrete new issue, and continue at the compactness or seed obstruction. The goal remains active.
