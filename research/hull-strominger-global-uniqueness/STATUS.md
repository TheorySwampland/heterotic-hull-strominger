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

For every datum with flat \(\omega_0\), including a flat quotient with nontrivial unitary tangent holonomy, the improved sufficient criterion is

\[
\alpha'\sup_X\left(
\sqrt{\frac{\lambda_{\max}(\omega_0^{-1}\omega)}
{\lambda_{\min}(\omega_0^{-1}\omega)}}
|R_\omega|_\omega\right)<\frac1{6\sqrt3}
\quad\Longrightarrow\quad (\omega,h)=(\omega_0,h_0).
\]

This requires no derivative bound, metric closeness, or bound on overall metric scale. Retaining the positive torsion term in the weighted coframe Bochner identity reduces the previous full anisotropy factor to its square root. An exact positive local balanced example shows that square-root dependence cannot be removed from this particular pointwise transgression bound; it is not an anomaly solution or a counterexample to a global estimate. An additional branch with bounded anisotropy must still have intrinsic curvature of order \(1/\alpha'\). The fixed class supplies no such curvature bound. See [square-root anisotropy gap](work/bochner-weight.md), building on [flat reference gap](work/global-compactness.md).

A different full-torus criterion now has a logarithmic metric factor. In a fixed global holomorphic frame let \(v_r\) be the logarithm of the squared norm of its first \(r\) vectors wedged together, and put \(\mathcal L_\omega=1+\operatorname{osc}v_1+\operatorname{osc}v_2\). For \(M=\|R_\omega\|_\infty\),

\[
\alpha'M(1+\alpha'M)\mathcal L_\omega<c_{\dim}
\quad\Longrightarrow\quad\omega=\omega_0.
\]

Takhtajan's positive first-derivative Bott–Chern potential \(D\Pi=\operatorname{Tr}R^2\), weighted flag Bochner identities, and direct anomaly pairing prove this. The off-diagonal potential energy is bounded by torsion alone; the diagonal energy retains the oscillations. Under a global comparison \(c_0\omega_0\leq\omega\leq C_0\omega_0\), the factor is at most \(1+3\log(C_0/c_0)\). This is not asserted to dominate the pointwise square-root criterion when overall metric scale varies. The positive representative has a nonzero harmonic shift and is not the fixed Green correction. See [positive potential and logarithmic gap](work/positive-potential.md).

A monotone flag multiplier now localizes that loss to the torsion-weighted height \(1+\sum_r(v_r-\min v_r)\), with precise upper-level and exponential-weight estimates. The oscillation-free estimate remains open. On a Kähler two-torus, its remaining diagonal part is equivalent to a weighted Cauchy–Riemann inequality; the natural fiber entropy cancels the uncontrolled term. See [flag truncation](work/flag-truncation.md). The complete normalized Pogorelov family that disproved the coordinate-connection estimate has bounded \(E_\Pi/E_T\), so it does not refute this new route. A Taub–NUT core has cubic diagonal-energy growth; the cost of a general Kähler extension remains unresolved, with the specific Euclidean gluing treated below. See [Cholesky calibration](work/cholesky-calibration.md).

The complete scalar fiber-entropy identity now controls the remaining transport term by \(\tfrac14(1+\log(a_+/a_-))\) times determinant Fisher energy. An elementary multiplier inequality makes this logarithmic coefficient optimal within the stated nonnegative entropy method, including its signed-term extension; this is not a metric counterexample. See [fiber entropy](work/fiber-entropy.md). A different weighted Hardy argument proves a uniform positive-potential bound for every smooth Euclidean-radial Kähler bubble with flat exterior, without monotonicity and with arbitrary balanced scalar warp. See [radial Cholesky bound](work/radial-cholesky.md). The existing isotropic Euclidean-ball Taub–NUT gluing pays Fisher energy at least \(cA^4\log A\), defeating the proposed cheap-core argument. Its larger retained core also adds potential energy, so this does not bound the complete ratio or exclude every gluing method. See [Taub–NUT gluing](work/taub-nut-gluing.md).

Metric-adapted projective averaging also has an exact limitation. Differentiating its measure supplies a variance term that cancels the apparent flag coercivity at the isotropic exponent. The next exponent returns the normalized inverse-metric Bochner identity, retaining anisotropy even after the full anomaly substitution. See [adaptive flag](work/adaptive-flag.md).

For every diagonal conformally balanced torus metric, the stronger intrinsic criterion

\[
\sqrt6\,\alpha'\|R_\omega\|_{L^\infty(\omega)}<1
\quad\Longrightarrow\quad\omega=\omega_0
\]

now removes the anisotropy factor entirely. The pointwise connection estimate \(|A|^2\leq3|\partial\omega|^2\), together with flat transgression, proves it for variable determinant and arbitrary coordinate dependence. Thus every additional diagonal branch must have intrinsic curvature at least \(1/(\sqrt6\alpha')\), regardless of collapse or anisotropy. See [intrinsic gap](work/intrinsic-gap.md). The earlier mixed anomaly equations remain in [diagonal torus equation](work/torus-diagonal.md).

An intrinsic gap now also holds for the generally nondiagonal conformal Hessian family \(K=B+D_x^2\phi>0\), \(G=(\det K)K\), with all three real coordinates active:

\[
\sqrt{13/2}\,\alpha'\|R_G\|_{L^\infty(G)}<1
\quad\Longrightarrow\quad G\text{ is constant}.
\]

The proof establishes a universal half-density bound \(E_{1/2}\leq(3/2)F_{1/2}\) for the cubic Hessian energy versus the determinant-gradient energy, using the canonical real orthonormal frame. It also controls every fixed determinant power, including the original weight. No eigenvalue or determinant-oscillation bound is needed. This extends beyond the previously excluded elliptic-factor subclass, but not to arbitrary complex Kähler potentials. See [intrinsic connection estimate](work/connection-estimate.md).

Every conformally balanced torus metric with constant physical Cholesky diagonal, including the full smooth complex unipotent Gram class, also has an intrinsic gap:

\[
\alpha'\|R_\omega\|_\infty<\frac1{2\sqrt2}
\quad\Longrightarrow\quad\omega=\omega_0.
\]

Its flag logs vanish, the positive potential has energy at most \(8E_T\), and constant determinant allows two anomaly substitutions before absorption. The stated number uses the unitary-component curvature norm in [triangular gap](work/triangular-gap.md). This does not exclude the surviving positive-carrier branch at arbitrary coupling.

For arbitrary complex Kähler \(K\) on a three-torus in the conformal family \(G=(\det K)K\), there is a different sufficient gap:

\[
\alpha'\|R_G\|_\infty
\frac{\max\det K}{\min\det K}<c_{\dim}
\quad\Longrightarrow\quad G\text{ is constant}.
\]

It follows from an exact curvature-energy reduction and the solution-specific mean-curvature estimate below. This requires no eigenvalue-ratio bound, but retains determinant oscillation. See [curvature energy ratio](work/curvature-ratio.md).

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
| Metric diagonal in a constant holomorphic frame, with finite Fourier metric coefficients in all six real coordinates | Flat for every positive coupling | [Finite Fourier diagonal rigidity](work/diagonal-laurent.md) |
| Coefficients depending only on real coordinates, with constant positive real part of \(H=\sqrt{\det G}G^{-1}\) and arbitrary imaginary skew part | Constant for every positive coupling | [Skew sector](work/skew-sector.md) |
| Fixed transverse rank-one projectors with finite trigonometric profiles and pairwise noncolliding highest frequencies | Constant for every positive coupling | [Positive balanced family](work/positive-balanced.md) |
| Jacobi elliptic ridge profiles with the specified nonresonant direction condition | No solution in the nonconstant positive-weight family | [Meromorphic pole](work/meromorphic-pole.md) |
| Three-axis cyclic rotating projectors | Only zero oscillatory weights can solve anomaly | [Phase cycle](work/phase-cycle.md) |
| A positive constant matrix conjugated by diagonal Fourier characters | Flat for every positive coupling | [Unipotent Laurent obstruction](work/nilpotent-laurent.md) |
| Any positive balanced matrix with coordinate-diagonal unitary covariance under a full elliptic translation | Covariance collapses to invariance, hence flatness | [Complex triangular route](work/complex-triangular.md) |
| Unipotent triangular Gram matrix \(H=LL^*\), real-valued finite Fourier entries in six coordinates, allowing independent constant phases | Flat for every positive coupling | [Unipotent Laurent obstruction](work/nilpotent-laurent.md) |
| The complex triangular Laurent family with a constant entry, constant modulus in \(h\), polynomial dependence \(g=P(h)\), or \(\partial_1g=0\) | Flat for every positive coupling | [Unipotent Laurent obstruction](work/nilpotent-laurent.md), [complex triangular route](work/complex-triangular.md), [Fourier face](work/triangular-face.md) |
| Any elliptic-invariant metric on \(K3\times C\) with the pulled-back K3 tangent bundle, including a finite-order flat line twist, allowing mixed coefficients and varying base class initially | Only the reference solution for every positive coupling | [Elliptic K3 reduction](work/elliptic-k3.md), [bundle splitting](work/bundle-splitting.md) |
| An allowed tangent-bundle datum with gauge metric conformal to the unknown tangent metric, including compatible flat line twists | Only the reference solution for every positive coupling | [Conformal tangent rigidity](work/conformal-tangent.md) |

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

The complex analysis now also excludes coherent character shifts: a positive adjugate pairing turns elliptic diagonal-gauge covariance into actual translation invariance. This rejects an explicitly constructed positive balanced complex family depending on all three coordinate factors. A one-character \(h\) admits a complete smooth balance classification with an elliptic symmetry; polynomial dependence \(g=P(h)\) also collapses. The generic asymmetric leading coefficient can still cancel at positive coupling, and a concrete off-equation example demonstrates why the real-valued sign proof does not extend unchanged. See [complex triangular route](work/complex-triangular.md).

A coupled use of balance and anomaly now constrains the generic complex support further. Balance confines the support of \(f\) to differences and signed copies of the joint \(g,h\) support, apart from the third-coordinate plane. For unique joint extremes straddling the origin in a direction supported on the first two complex coordinates, nonzero first covector components force the two projected covectors to be parallel. Otherwise balance generates two extreme \(f\)-modes whose highest anomaly coefficient is incompatible. Tied faces, one-sided supports, and vanishing first components remain. Two exact global pairings also give necessary scalar identities, but explicit balanced examples defeat their proposed sign closures. See [global triangular route](work/triangular-global.md).

The newer face analysis proves a balance-only width bound in the first-coordinate frequency plane and handles arbitrary transverse coefficients on opposite scalar-carrier faces. It makes anomaly unnecessary for the earlier generated-opposite-mode contradiction. Full anomaly also excludes strictly one-sided joint \(g,h\) support when \(f\) straddles zero, and the whole branch \(\partial_1g=0\) reduces to an excluded constant-entry or coherent-gauge family. Adjacent faces with several first-coordinate carriers still require the coupled equations; an explicit example disproves a stronger standalone reciprocity claim. See [Fourier face](work/triangular-face.md).

A boundary phase argument excludes centrally symmetric projected support polygons with one full mode per boundary vertex, antipodal lifts, and no adjacent characteristic-slope coincidence, even with arbitrary interior modes. See [triangular carrier](work/triangular-carrier.md). Its singular moment recursion is now closed for Laurent families: fixed endpoints and fractional moments force every interior coefficient to be constant. A valuation bound and a forbidden coefficient gap prove this without a regular-rank assumption. Consequently the entire one-sided cyclic carrier branch with no positive \(f\)-carrier has coherent transverse characters and reduces by rational shear to an excluded family. The positive-\(f\) branch, characteristic-slope blocks, and multi-mode polygons remain. See [Laurent moment rigidity](work/triangular-moment.md).

In the positive-\(f\) branch, highest anomaly fixes the remaining zero carrier and makes the top product a single character, permitting a lattice-compatible normalization. An exact reciprocal-coefficient resonance excludes the maximal gap \(M=N-m\); a survivor must have \(0<M<N-m\), a nonzero transverse top character, forced moment identities, and constant positive Maurer norm. Unequal weights among multiple carrier pairs prevent extending the resonance contradiction directly. See [positive triangular carrier](work/triangular-positive.md).

Keeping the unaveraged positive transport equations now excludes every carrier width \(N-m\le3\), with arbitrary transverse Laurent amplitudes, and also every band with \(N\le2m\). A remaining positive branch must have \(N>2m\) and \(N-m\ge4\). Exact countermodels show that conserved moments, the Maurer norm, and even all transport-averaged shifts cannot replace those unaveraged equations; each countermodel has an explicit balance failure. See [narrow carrier band](work/triangular-maurer.md).

The full width-four band is now excluded as well, including the three-interior-coefficient case by a doubled transverse-frequency argument. The broader transport strip \(N\le2m+2\) also closes. Thus a survivor must have \(N-m\ge5\), \(N>2m+2\), and \(0<M<N-m\). See [width-four exclusion](work/triangular-width-four.md).

## Unresolved route

The affirmative route requires metric compactness for all solutions. The fixed harmonic normalization controls mass but does not itself control eigenvalues or derivatives. A uniformly equivalent, conformally balanced family with the correct projected class and unbounded derivatives is recorded in the estimate note; it fails the anomaly equation and is not a counterexample.

Two global tests have now been delimited more sharply. The skew-energy identity has both signs on positive balanced fields with the same harmonic target; an off-shell family even satisfies the integrated identity at arbitrarily small couplings while failing local anomaly. See [mixed energy](work/mixed-energy.md). Also, every conformally balanced torus metric satisfies the sharp bound \(\int\sqrt{\det H}\leq\sqrt{\det\int H}\). Equality characterizes a conformally Kähler family and permits unbounded derivatives with both relevant mean matrices fixed. See [balanced determinant](work/balanced-determinant.md). Neither test replaces the missing use of the full anomaly equation.

The proposed unrestricted weighted connection estimate is now disproved. A smooth complex Kähler sequence in one fixed class has connection energy at least \(c\delta^{-1/3}\), while its determinant-gradient energy grows at most logarithmically. Uniform positive determinant extends the failure to every fixed conformal weight \(f^p\), \(p\geq1\). The construction uses a periodic regularization of a locally flat singular complex Monge–Ampère metric; the complete transition estimates are in [complex connection counterexample](work/complex-connection.md). It does not contradict the real Hessian bound, which uses a stronger derivative symmetry.

A balanced constant parameter and an elliptic covering then impose one fixed full harmonic mean while preserving the divergent energy ratios. Hence even conformal balance, the trivial-line HYM equation, and the exact harmonic normalization together do not give

\[
\int f^p|A|_\omega^2\,dV_\omega
\leq C(D,p)\int f^p|\partial\omega|_\omega^2\,dV_\omega,
\qquad p\geq1.
\]

These metrics remain invariant under an elliptic factor and are excluded as anomaly solutions by the earlier theorem. They refute the proposed auxiliary estimate, not the research proposition; no corrected Aeppli class of an off-shell curvature expression is asserted. The anomaly equation, or an estimate avoiding this coordinate connection energy, must enter essentially. See [fixed harmonic mean counterexample](work/normalized-connection.md).

Transgressing instead to the Hull connection replaces the coordinate connection by a tensor controlled by torsion. The exact pair-exchange identity gives an instanton defect bounded by \(C\alpha'|R_C|^2\), but leaves positive Hull-curvature energy in the integrated equation. A balanced Chern-flat local metric has \(R_C=T=D\omega=0\) at one point and nonzero Hull curvature there, so even an anomaly-compatible two-jet does not provide the missing pointwise comparison. Exact Hull instantonicity would be an additional equation and cannot be assumed. See [torsion connection route](work/torsion-connection.md).

For actual flat-reference solutions, the missing derivative can nevertheless be controlled after integration and use of the full equation. Weighted Chern Bochner integration, together with a negative quartic torsion term, gives

\[
\int f\bigl(|\nabla^CT|^2+|T|^4+|R^-|^2\bigr)
\leq C\int f\bigl(|R_C|^2+\alpha'^2|R_C|^4\bigr).
\]

For small \(\varepsilon=\alpha'\|R_C\|_\infty\), both curvature energies are intrinsically comparable to torsion energy divided by \(\alpha'\), with relative errors \(O(\sqrt\varepsilon)\) and \(O(\varepsilon)\). No anisotropy or Hull-curvature supremum enters. This leaves positive energy rather than forcing it to vanish. See [integrated Hull energy](work/hull-energy.md).

The weighted Hodge identity improves the derivative estimate. For \(H=i(\partial-\bar\partial)\omega\), conformal balance gives \(f*H=-d(f\omega)\), hence weighted coclosedness. On actual flat-reference solutions it follows that

\[
\int f\bigl(|\nabla^CT|^2+|R^--R_C|^2\bigr)
\leq C\varepsilon(1+\varepsilon)E_C.
\]

Both Ricci contractions and the Chern Kähler-symmetry defect have similarly small integrated energy. The scalar trace part of the signed curvature pairing is bounded by \(C\|R_C\|_\infty E_T\), leaving only its projective part. Even an exactly Ricci-flat algebraic Kähler curvature tensor can have a second-Chern form of mixed sign against positive reference forms, so replacing the metric pairing by a fixed closed form does not supply positivity. The desired signed bound remains unproved. See [signed curvature](work/signed-curvature.md).

These weak-curvature estimates now extend to every allowed datum, without a separate gauge supremum bound. The exact scalar identity gives

\[
|T|^2+\alpha'|F_h|^2
\leq\tfrac32|R_\omega|+\alpha'|R_\omega|^2,
\qquad
\alpha'\|F_h\|_\infty\leq\sqrt{\tfrac32\varepsilon+\varepsilon^2}.
\]

The full weighted energy identity bounds gauge energy by tangent energy, which controls the gauge quartic term in weighted Hodge integration. Torsion derivatives, both Ricci contractions, and the algebraic Kähler defect again have energy \(O(\varepsilon(1+\varepsilon)E_C)\). The remaining leading balance is now \(E_C\simeq E_F+E_T/\alpha'\), so positive gauge energy cannot be discarded. See [gauge curvature control](work/gauge-control.md).

A separate maximum principle gives all-coupling rigidity if the signed projective tangent-curvature energy is pointwise no greater than the gauge energy. Writing \(u=\log\|\Omega\|_\omega\), its equation has the form \(\Delta u-(8\alpha'/3)\sigma_2(Du)\geq0\). At a maximum its Hessian must vanish, making the equation locally elliptic there; the maximum set is open and closed. This condition holds when the normalized gauge metric is conformal to the tangent metric, since their projective curvatures agree. No such comparison has been proved for general solutions. See [conformal tangent rigidity](work/conformal-tangent.md).

A universal lower bound for the Chern mean-curvature fraction is also false. A smooth scalar balanced family with exactly fixed harmonic mean has \(E_S/E_C\to0\), where \(E_S=\int f|\Lambda R_C|^2\) and \(E_C=\int f|R_C|^2\). Its weighted Laplacian energy is \(O(q^2)\), while its weighted Hessian energy tends to \(2\pi^2\). These metrics have an inactive elliptic factor and fail anomaly. Thus the on-shell estimate \(E_S\leq C\varepsilon E_C\) cannot be closed using only positivity, balance, and normalization. The determinant-controlled conformal Kähler gap above remains valid. See [curvature energy ratio](work/curvature-ratio.md).

Those counterexamples do not refute the weaker signed estimate \(E_C-E_S\leq C\|R_C\|_\infty E_T\). Its ratio tends to zero in the harmonic-pole family and in two singular complex Kähler core tests. The complex Pogorelov core has an exact finite positive signed-defect limit despite divergent total curvature; the genuinely curved logarithmic model also pays a larger curvature–torsion cost. For a general balanced product \(G=\operatorname{diag}(hK,\det K)\), all scalar contributions satisfy the signed estimate, leaving one weighted trace-free second-Chern pairing. These local tests neither prove the estimate nor construct periodic counterexamples. See [curvature defect test](work/curvature-defect-test.md).

A stronger proposed curvature estimate is now disproved globally with one fixed full harmonic mean. Glue a nonflat Ricci-flat Taub–NUT region into a Kähler two-torus and use a fourth-power reciprocal cutoff in its balanced threefold extension. Cubic volume growth makes both Ricci energies, the full torsion-derivative energy, and quartic torsion \(o(E_C)\); constant fiber and overall rescaling impose the fixed harmonic target while preserving these ratios. Thus those small integrated defects alone cannot bound total curvature. The signed ratio \((E_C-E_S)/(\|R_C\|_\infty E_T)\) still tends to zero, because unweighted torsion retains an annular Dirichlet cost. The metrics fail anomaly. See [global curvature barrier](work/global-curvature.md) and [Taub–NUT core](work/taub-nut-core.md).

Replacing that core by a fixed recurrent gravitational instanton does not remove all torsion cost. A core with vanishing first Betti number and a nonzero hyperkähler period vector cannot enter a torus while preserving both metric and parallel volume. Even allowing a nonconstant holomorphic volume multiplier imposes a positive determinant Dirichlet cost on the core, uniformly over rotation. This blocks the proposed fixed-core, vanishing-capacity construction for standard ALG examples; degenerating or excised cores remain outside the argument. See [recurrent core](work/recurrent-core.md).

The negative route requires a genuinely varying torus seed, or an extra branch of the sourced scalar equation on \(K3\times C\). For a nonstandard bundle, the latter reduces to

\[
i\partial\bar\partial v\wedge\omega_S
+2(i\partial\bar\partial\log v)^2=\psi,
\qquad \langle v\rangle_S=1/\alpha',
\]

with fixed geometric source \(\psi=\operatorname{Tr}R_S^2-\operatorname{Tr}F_{h_0}^2\). Extra positive solutions with arbitrarily large mean would be needed. Standard admissible-branch estimates cannot be assumed for every smooth positive solution.

For the larger class of all elliptic-invariant metrics on \(K3\times C\) with a pulled-back bundle, anomaly and balance eliminate mixed coefficients and give \(\omega=a\kappa+c_0E_C\), where \(\kappa\) is Ricci-flat and \(\kappa^2=\kappa_0^2\). The full normalization is \(H_{\kappa_0}(a\kappa)=\kappa_0\). The scalar source is then \(\psi_\kappa\); it is fixed only after the base class is fixed. In the standard embedding it vanishes for every such \(\kappa\), proving rigidity of the entire invariant class. For a nonstandard bundle, variation of the Ricci-flat base class is an additional unresolved part of this enlarged reduction. See [elliptic K3 reduction](work/elliptic-k3.md).

The pullback assumption on the bundle can now be removed. Pairing its reference HYM curvature square with the semipositive K3 form is nonnegative, while the fixed second Chern class makes the integral zero. This eliminates all elliptic and mixed curvature. Irreducibility then gives \(E=\pi_S^*V\otimes\pi_C^*L\), where \(V\) is stable and \(L^{\otimes\operatorname{rank}E}\) is trivial and unitary flat. Thus the preceding invariant-metric reduction covers every allowed product bundle, with the same analytic geometric source restriction. See [bundle splitting](work/bundle-splitting.md).

There is now an explicit nonstandard geometric source with the required Fermat sign symmetry. Equivariant Serre extensions of \(I_Z(H)\) by \(\mathcal O(-H)\), with three free orbits and one four-point fixed-curve orbit, give stable rank-two bundles with trivial determinant and \(c_2=24\). A stable torsion-free boundary has four charge-one defects. HYM compactification and reflection symmetry then force curvature blow-up on the coordinate fixed curve itself. Selecting one smooth bundle once gives a nonzero analytic source strictly negative near that curve, persisting through small base-class variation. The auxiliary bundle degeneration selects the datum; it is not a fixed-datum anomaly sequence. See [geometric bundle](work/geometric-bundle.md).

Separately, the equivariant tangent-bundle deformation germ has complex dimension nine, and a six-parameter skew-cubic monad gives an explicit subfamily. The source differential's rank in this local family is not determined; nonisomorphism alone does not prove a nonzero curvature-density difference. See [equivariant deformation](work/equivariant-deformation.md).

Near the reference class, a nontrivial base displacement \(t\to0\) forces \(\min a\leq Ct^2\), polynomial divergence of every \(L^p\) norm with \(p>1\), and concentration of the warp mass on zeros of a limiting primitive harmonic form. A controlled reciprocal limit additionally requires \(t\geq c\sqrt{\alpha'}\). See [base drift](work/base-drift.md). Globally, positive harmonic normalization is equivalent to a convex-hull sign criterion and, when feasible, has an analytic positive weight given by a log-partition minimizer. Harmonic zeros cannot be avoided on K3, and a Fermat-quartic example produces a compact totally real zero surface after hyperkähler rotation. Thus zero-set geometry alone does not exclude concentration. See [base-class criterion](work/base-class.md).

The normalization-only rigidity question is now resolved negatively on the Fermat K3. All coordinate sign changes leave a two-dimensional cohomology space invariant, reducing the primitive moment condition to one equation. Heat smoothing a coordinate-curve measure and a scalar implicit-function argument give, for one fixed reference \(\kappa_t\), positive weights and distinct Ricci-flat forms \(\kappa_{s_\varepsilon}\) with \(H_{\kappa_t}(a_\varepsilon\kappa_{s_\varepsilon})=\kappa_t\) and equal pointwise volume. The weights admit exact analytic replacements. Full harmonic restriction is also injective along the union of all four coordinate curves for small nonzero \(t\). This bypasses the unresolved single-curve Green calculation in [symmetric base](work/symmetric-base.md). The lifted product family satisfies balance, HYM, and harmonic normalization for one fixed datum, but fails anomaly at every coupling. See [fixed-reference base pair](work/base-pair.md).

The normalization construction now also realizes the required totally real concentration geometry. Equivariant normal-circle bundles over four small loops give compact analytic Lagrangian tori for the varying base, on the original fixed complex K3. A surface moment and then a logarithmic reciprocal moment are solved exactly while retaining the same reference \(\kappa_t\). The resulting \(\alpha'_\varepsilon\asymp1/\log(1/\varepsilon)\), positive warp, and reciprocal tube satisfy harmonic normalization; a cubic reciprocal correction makes the closed coefficient strictly positive and its generated sources uniformly smooth. Those sources vary and are nonanalytic globally, so geometric anomaly remains unsolved. See [Lagrangian base](work/lagrangian-base.md). A separate fixed-rotation construction gives one common Lagrangian torus and a one-moment symmetry reduction, but its nonreference root is not proved; see [rotated base](work/rotated-base.md).

The global nonanalyticity of that construction is now removed. An explicit additive Cousin splitting and divisor-jet interpolation on a thin Stein complexification produce jointly analytic global reciprocals, preserve the positive closed coefficient, and make the generated sources holomorphic and uniformly bounded on one common neighborhood. Exact fixed-reference normalization survives. See [analytic Lagrangian concentration](work/analytic-lagrangian.md).

The finite-part moment can now be made exactly zero. A suitable loop/radius choice gives a sign-changing moment; shallow exterior wells, analytic approximation, and convex interpolation attain both signs and then zero while preserving the divisor jets. A further unit correction of order \(\varepsilon\log(1/\varepsilon)\) imposes exact harmonic normalization with both the reference and one nonreference base fixed. For one fixed analytic limiting source, the scalar residual is \(O(\varepsilon\log(1/\varepsilon))=O((\alpha')^{-1}e^{-1/(\Lambda\alpha')})\). The exact sources still vary; neither exact fixed-source correction nor identification of the limiting source with bundle curvature is proved. See [finite-part normalization](work/finite-part-normalization.md).

The actual nonstandard bundle and this normalization geometry can be selected together. Both the Lagrangian tori and the finite-part wells fit inside its negative-source neighborhood. A variable cubic reciprocal term matches the limiting source's first jet, and a pointwise analytic correction matches the geometric source density on the concentration surface for every positive parameter. A stronger divisor interpolation ideal preserves that equality under global analytic extension and fixed-base normalization. The limiting discrepancy away from the surface remains uncontrolled; this is not an anomaly solution on an open set. See [geometric core](work/geometric-core.md).

Exact-source normalization now has a different parameter. Bounded analytic inner data have vanishing influence on the tube's finite part; they cannot reproduce free-source unit tuning. A Hamiltonian adjustment instead makes the zero-mean harmonic trace nonzero on the concentration surface. Positive analytic opening profiles extend pluriharmonically, preserving the exact pure-profile cancellation. Their actual nonlinear fixed-source tubes shift the finite part by \(-2\pi\int_LF\log b_L\), while converging to the same singular exterior trace. See [fixed-source normalization](work/fixed-source-normalization.md) and [opened source tube](work/opened-source-tube.md).

These results now give one global smooth family with fixed reference, fixed nonreference base, fixed stable bundle, positive closed coefficient, and exact full harmonic normalization. Its anomaly equation is exact on one fixed open tube around the concentrating Lagrangian surface. Smooth gluing confines the residual to a fixed exterior region, where its limit is not proved to vanish. This is not a compact solution or an off-shell corrected-Aeppli assertion. See [geometric tube](work/geometric-tube.md).

For one actual fixed standard-embedding product datum, these analytic families satisfy balance, HYM, determinant normalization, and harmonic normalization exactly, while their anomaly defect is \(\Theta(\alpha')\) in fixed background norms. The warp maximum is of order \(\alpha'/\varepsilon\), its minimum is of order \(\alpha'\), and intrinsic tangent curvature is of order \(1/\alpha'\). The dimensionless intrinsic anomaly defect stays bounded away from zero. Thus small unscaled residual is not evidence of another solution; the known invariant rigidity excludes these metrics as exact solutions. See [geometric defect](work/geometric-defect.md).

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

Changing to the linear balanced variable does not repair that direct action. The natural anomaly one-form is nonclosed on an explicit positive two-parameter family fixing both the balanced mean and the actual harmonic metric mean. Pluriclosed changes to its Bott–Chern representative pair to zero with every balanced tangent, so the obstruction is representative-independent. Alternative multipliers or actions remain possible. See [balanced variation](work/balanced-variation.md).

## Next route

The scalar equation now has the closed-coefficient form

\[
Dv\wedge\widehat\kappa=\psi,
\qquad \widehat\kappa=\kappa-2D(1/v),
\qquad [\widehat\kappa]=[\kappa].
\]

An extra large-mean branch forces degeneration of this coefficient. The exact local model \(v_\varepsilon=(\varepsilon+x_1^2+x_2^2)^{-1}\) has logarithmically divergent mass near a totally real surface. Under a controlled Morse–Bott reciprocal limit, this real codimension two geometry is necessary; a complex curve is excluded. Simple additive regularization cannot globalize the model. See [reciprocal limit](work/reciprocal-limit.md).

Two additional restrictions hold when the closed coefficient is semipositive. A compact singular reciprocal with minimum zero and source bounded above satisfies \(\sup W\le C_\kappa[1+\log(1+\sup\sigma_+)]\); the geometric source makes this independent of the gauge curvature. Every regular sublevel must also contain more gauge than tangent curvature energy. These are necessary matching conditions, not an existence or exclusion theorem. See [reciprocal bound](work/reciprocal-bound.md). In the two-real-variable source-free model, an entire \(C^3\) reciprocal with a positive lower bound is constant or \(|x-a|^2+b\). A logarithmic cutoff proves this without analyticity. It classifies rescaled limits only when the stated compactness and tangential-inactivity hypotheses hold. See [entire core](work/entire-core.md).

The reciprocal estimate also applies to actual positive solutions: \(\operatorname{osc}W\le C_\kappa[1+\log(1+\sup\sigma_+)+\log(1+\min W)]\). A lower bound for the mean of \(v=W^{-1}\) then gives a uniform positive lower bound for \(v\), while an unbounded mean forces \(\min W\to0\). This still assumes a semipositive closed coefficient and gives no curvature or compactness bound. The entire-core classification now also holds on \(\mathbb R_x^2\times\mathbb T_y^2\) with arbitrary periodic tangential dependence: positivity, quadratic coefficient-mass growth, and closedness force that dependence to vanish. Limits on fully noncompact \(\mathbb R^4\) remain outside the theorem. See [periodic core](work/periodic-core.md).

The curved source-free model now exists on one fixed tube around any entire compact real-analytic Lagrangian surface. Its potential \(w\), characterized by \(Dw=\kappa/2\) and zero value and differential on the surface, glues uniquely without monodromy. The inverse mass is \(2\pi\operatorname{Area}(L)\log(1/\varepsilon)+O(1)\). This removes a tubular geometric obstruction, but still needs a source correction for a nonzero geometric source and an exterior compact matching. See [compact reciprocal tube](work/compact-tube.md).

At zero core parameter, the prescribed-source correction is now convergent on a curved tube. Every analytic source has a unique normalized germ \(W=q+q^3h\), with \(h|_L=\sigma|_L/3\), solving the source equation exactly off the compact Lagrangian surface. Positive normal indicial eigenvalues and normal-degree Nagumo norms control the tangential derivatives; uniqueness glues the local germs. For the actual negative bundle source above, the closed coefficient is positive. Explicit positive regularizations retain a common analytic source radius and an \(O(\varepsilon)\) residual, but change the source. The singular germ itself is not a smooth admissible metric. See [singular source](work/singular-source.md) and [its convergence estimate](work/singular-majorant.md).

The remaining scalar problem is specifically a compact, collapsing, type-changing branch for one fixed geometric source. That source is real analytic, so an exact source-free open patch cannot simply be inserted. Nevertheless a fixed nonzero radial analytic source admits a local forced tube with the same divergent mass. A compact matching retaining that asymptotic would have a core parameter exponentially small in \(1/\alpha'\). These local models and the precise geometric-source restrictions are in [geometric source](work/geometric-source.md).

Two further exact restrictions narrow scalar constructions. On any compact Kähler surface, a fixed-source family \(v_t=b+a/(t+w)\) with \(a>0\) forces \(a,w\) constant, leaving only an additive-constant family. In the flat two-real-coordinate reciprocal model, a nonzero nonnegative periodic limit with an entire complexification cannot have a zero and satisfy the smooth-source equation. Local analytic division and a divisor-residue ODE prove this, excluding both finite Fourier reciprocals and an entire theta-norm candidate. Ordinary real analyticity only supplies a finite extension neighborhood and remains outside that obstruction. The reciprocal contact transform retains a nonlinear source Jacobian and change of type. See [analytic scalar restriction](work/analytic-scalar.md).

The local residue also excludes scalar meromorphic extension of such a zero to any compact complex two-torus: its isotropic zero line becomes an elliptic subtorus, on which the transverse derivative would have to be both holomorphic and nonconstant. Finite complex tubes remain outside this argument. See [meromorphic reciprocal](work/meromorphic-reciprocal.md). A separate closed two-form on first-jet space has explicitly integrable characteristic curves, but no nonzero scalar rescaling of their vector field is contact on an open nondegenerate jet region. It therefore supplies no source-preserving family of solution graphs. See [contact characteristic](work/contact-characteristic.md).

The tube matching calculation now isolates two obstacles. In the tangentially invariant sector, angular mode \(m\geq2\) has exact hypergeometric solutions and infinitely many Dirichlet or fixed-Robin resonance parameters, with ratio tending to \(\exp[-2\pi/\sqrt{3m^2-4}]\). But forced matching at a resonance requires a weighted orthogonality condition. More seriously, the full operator has signature \((2,2)\) outside the core and is non-Fredholm in the usual elliptic Sobolev scale, even away from these resonances. A standard elliptic inverse or finite-dimensional reduction therefore does not provide the missing construction. Regular polynomial responses to finite source jets exist at the leading core level. See [tube matching](work/compact-matching.md).

A stronger compact scalar construction now realizes the finite-radius analytic escape. Holomorphic interpolation on a thin Stein tube produces a jointly analytic family \(w_\varepsilon>0\), with \(w_0\) having one quadratic zero, and positive closed coefficient \(I-\tfrac12D^2w_\varepsilon\). The inverse means diverge logarithmically, while the exact sources \(\sigma_\varepsilon\) are uniformly bounded and converge on one common complex neighborhood to a nonzero analytic source \(\sigma_0\) of integral zero. For that fixed limit source, the residual is exponentially small in the mean. Thus even a common analytic radius, uniform analytic source bounds, and positive closed coefficient do not bound mean across sources. Exactness still uses varying \(\sigma_\varepsilon\), and no geometric K3 realization is supplied. See [analytic reciprocal limit](work/analytic-limit.md), strengthening [the earlier smooth construction](work/scalar-global-bound.md).

The fixed-source deformation is now convergent locally for every analytic source in the flat two-real-coordinate model. A normalized moving-divisor ansatz removes the apparent poles, and a weighted analytic coefficient inverse gives a contraction. Globally the first correction must solve an explicit double-divergence equation \(\mathcal T_wP=-4\dot\sigma_0\). Its periodic analytic kernel is zero; its periodic analytic adjoint kernel has dimension between one and four. The first adjoint pairing is \(8\pi c_4\) for a fixed center, and \(8\pi c_4-4\pi a\cdot\beta\) for core velocity \(a\), in terms of the adjoint's quartic and cubic core coefficients. No relevant global adjoint mode or periodic range theorem is supplied. Vanishing of these tests would still not prove range membership. See [fixed-source deformation](work/fixed-source-deformation.md).

There is now an exact compact fixed-source example in the freely forced smooth model. A radial first integral permits a smooth switch between its two roots, followed by a fixed compactly supported taper. The resulting one nonanalytic source on the flat two-torus has positive reciprocal families with logarithmically divergent means and positive closed coefficient. Together with the standard large-mean branch, this gives two positive solutions for every sufficiently large prescribed mean. It is not a geometric counterexample: the allowed torus source is zero, and a K3 geometric source is analytic. Analytic radial switches have additional restrictions, but an isolated resonant switch can still support a local family. See [radial matching](work/radial-matching.md).

That exact radial family cannot be transferred to any fixed analytic periodic target by differentiable continuation along the straight source path. The outer switch is radially characteristic and imposes a trace condition. Its averaged first integral would force the analytic target's circular average to equal a nonzero rational function decaying like \(r^{-4}\); a Fourier–Bessel argument excludes that periodic average. All sufficiently collapsed members fail the necessary condition, even allowing nonradial perturbations, moving cores, and nonuniform continuation intervals. This does not exclude other paths or disconnected analytic branches. See [analytic matching](work/analytic-matching.md).

The outer fold also supplies a positive distributional cokernel and a uniform quadratic response bound depending only on the reciprocal near that fold. A positive exterior solution and a local elliptic lift show that, away from one exceptional switch radius, the entire global \(C^2\) kernel is exactly the radial parameter direction. Thus every source direction detected by the cokernel requires noncompact normalized transverse variations; an ordinary nonradial bifurcation cannot provide it. The exceptional kernel has dimension at most three. Heat regularization has strictly negative pairing, also contradicting the nonnegative paired second variation. Oscillatory noncompact responses and base-class variation remain outside these conclusions. See [nonlinear matching](work/nonlinear-matching.md).

There are now coordinate-invariant transmission tests in the flat two-real-variable model. A compact continuation from the singular core must reach a further principal-type change, but characteristic alignment is not automatic. When an interface is both sonic and characteristic, its Cauchy data obey a vector-period condition, a source trace identity, and a half-normal-derivative flux law. If it is also a reciprocal level, it must be a round circle. A complete characteristic sublevel has a fixed-source lower bound on its reciprocal value. These additional interface hypotheses are essential; general nonradial matching remains open. See [geometric transmission](work/geometric-transmission.md).

The two-normal-variable analytic deformation also has a precise tangential limitation. A tangential Fourier frequency \(k\) in the full flat linearized equation has core-parameter radius \(R/k^2\), with \(1/2\leq R\leq12\). Positive recurrence coefficients imply that even an entire tangential source with infinitely many positive Fourier coefficients can have zero common parameter radius. This rules out an automatic jointly analytic extension of that method, not smooth positive-parameter families or general nonlinear branches. See [tangential linearization](work/tangential-linear.md).

The tangential singularity is a simple positive Fredholm pole, with \((4\sqrt3-6)^2\leq R\leq32/3\). For periodic tangential solutions on one fixed complex normal ball, an infinite forced spectrum gives genuinely incompatible parameters \(\varepsilon_k=R/k^2\). Shrinking spatial germs evade this obstruction, and exponentially decaying Fourier coefficients give a core series of exact Gevrey order two with a positive Borel singularity. See [tangential resonance](work/tangential-resonance.md).

The previously open fixed-real-domain linear problem is now solved for analytic periodic tangential sources. A weighted degenerate elliptic Dirichlet problem in the core supplies smooth boundary flux, and a radial hyperbolic evolution crosses the type-change circle. Its inverse has polynomial losses and one frequency exponential independent of derivative order. Combining this inverse with the normalized low-frequency branch gives an exact \(C^\infty\) family through \(\varepsilon=0\) on a fixed real ball, with all normalized formal jets; its high-frequency correction is uniformly flat. It has no common complex normal extension and therefore does not contradict the Fredholm obstruction. See [fixed real tube](work/tangential-real-tube.md). The separate nonlinear construction below does not retain its smooth parameter extension through zero.

The inverse now also accepts arbitrary smooth normal and parameter dependence, retaining analyticity only in the tangential variables. A combined normal/tangential frequency cutoff removes the canonical normal-frequency amplification. The resulting map is continuous in smooth seminorms and realizes all forced formal jets. Its low branch has fixed parabolic derivative loss two, and its high branch has fixed normal Sobolev loss two at positive parameter. Uniform finite parabolic loss through zero, control of analytic-width consumption, and an inverse for perturbed principal coefficients are still missing. Ordinary isotropic fixed-loss estimates are impossible because each parameter derivative forces two spatial derivatives. See [general-source inverse](work/tangential-general-source.md).

The nonlinear principal matrix now identifies a specific obstacle to extending that inverse. Controlled perturbations preserve a noncharacteristic full sonic surface, but tangential dependence creates imaginary Hermitian coefficients and an intervening normal elliptic collar. This occurs for \(H=\tau\sin y_2\) inside the reciprocal ansatz. Coordinate changes preserving arbitrary smooth-normal, analytic-tangential functions cannot remove the mismatch. A divergence-free Hessian-cofactor countermodel shows that sonic flattening and cofactor identities alone do not give smooth normal Cauchy propagation. This blocks automatic stability of the current construction, not every possible nonlinear inverse. See [nonlinear inverse boundary](work/nonlinear-inverse-boundary.md).

An alternative analytic construction now solves the full nonlinear fixed-source equation on one fixed real flat tube \(B_R\times\mathbb T^2\) for every sufficiently small positive \(\varepsilon\). A scaled elliptic inner contraction supplies analytic Cauchy data; its angular strip exceeds the finite elliptic passage cost. An analytic bridge and damped exterior evolution then retain bounded weighted second jets up to a fixed radius. The reciprocal satisfies \(w_\varepsilon\asymp\varepsilon+|x|^2\), with normal mass \(\int v_\varepsilon=\pi\log(1/\varepsilon)+O(1)\), for the same prescribed analytic source throughout. The complex normal radius may shrink, and smooth parameter dependence through zero is not claimed. Curved backgrounds and compact exterior matching remain open. See [nonlinear fixed-source tube](work/nonlinear-fixed-source-tube.md) and its linked construction steps.

If that flat source satisfies \(\sigma(0,y)\le-\beta<0\), the same exact family also has \(\kappa-2Dw_\varepsilon\ge(\beta/2)(\varepsilon+|x|^2)^2\kappa\) on a fixed smaller tube. An explicit radial Dirichlet profile and a weighted error estimate control the whole complex Hessian, including mixed tangential terms. This is an additional local result, not a curved extension. See [nonlinear tube positivity](work/nonlinear-tube-positivity.md).

The curved extension is now established for the actual analytic Lagrangian tori and fixed geometric source. A global analytic normal frame, an elliptic inverse on the normal disk times the long torus, and a global Fourier analytic energy retain every variable metric and connection term. Geometric errors cost \(O(\sqrt\varepsilon)\) on the inner bridge and \(O(r)\) outside, with integrable radius loss. Thus exact positive-parameter solutions exist on one fixed curved tube for all small \(\varepsilon\), with positive closed coefficient for negative core source and first mass \(2\pi\operatorname{Area}(L)\log(1/\varepsilon)+O(1)\). See [curved fixed-source tube](work/curved-fixed-source-tube.md) and its supporting notes. The opening theorem above verifies the additional coefficient changes for arbitrary fixed positive pluriharmonic opening profiles.

Variable base class is also constrained by normalization. At the reference base, a positive weighted harmonic Gram matrix removes every infinitesimal class variation. At a nonreference tube, the primitive moment produces a rank-one correction to the scalar linearization. Its finite part generically fixes class drift at order \(\alpha'\); after finite-part tuning, the next logarithmic coefficient fixes drift at core-opening order \(\varepsilon\). It is therefore not a free scalar-cokernel parameter. See [normalized class linearization](work/normalized-class-linearization.md).

The negative scalar route now has exact positive-parameter geometric solutions on a curved tube, a genuine fixed-source normalization parameter, and globally normalized smooth metrics whose residual is confined to the exterior. It still requires a compact exterior correction for that same source and fixed datum, with compatible Cauchy data. The missing global inverse for the mixed-type equation remains substantive. Source norms, even uniform analytic norms, and positivity of the closed coefficient remain insufficient. Neither direction has been established for the required fixed datum.

A standard large-constant exterior cannot close that gap under uniform closed-coefficient ellipticity. On a shrinking interface, the inner normal derivative has size \(R^{-3}\), whereas an exterior \(v=C_R+u_R\) with \(\|u_R\|_\infty=o(R^{-2})\) has derivative \(o(R^{-3})\) by a boundary barrier. Matching therefore needs a correction comparable to the boundary height or degeneration of the coefficient. The exact flux also gives a boundary lower-eigenvalue upper bound of order \(R^2\), while the tube's weighted average coefficient has order \(R^4\). This excludes only the stated perturbative exterior, not general compact matching. See [exterior obstruction](work/exterior-large-constant-obstruction.md).

For the full proposition, the metric compactness route and fully varying torus seed route remain open. Any further result must retain the same fixed datum along the coupling sequence and use the full anomaly form equation, not only its scalar trace. No global construction or estimate currently bridges these gaps.

The completed six-coordinate rotating search closes the previously proposed numerical enlargement without finding a candidate. Further optimization needs a new mechanism or substantially different family. The determinant-divisibility condition and finite Fourier diagonal theorem can screen proposals first. In the surviving complex triangular chain, the coupled support argument must still handle positive-\(f\) bands with \(N>2m+2\) and \(N-m\ge5\), characteristic-slope blocks, and multi-mode boundary faces; the opposite-side singular moment recursion is now closed. On the scalar side, the next concrete step is compact exterior matching to the exact curved tube for the same bundle and normalization. The local construction permits shrinking complex normal radius and does not require smooth parameter extension through zero.

On the affirmative side, arbitrary torus metrics now have both the square-root-anisotropy gap and the logarithmic flag-oscillation gap; intrinsic gaps hold for the diagonal and real Hessian families. The flat holomorphic-frame connection estimate, curvature-ratio estimate, and combined curvature-defect coercivity estimate fail off shell even with fixed harmonic mean. The positive Cholesky potential instead has a universal off-diagonal torsion bound and an explicit remaining diagonal oscillation loss. Removing that loss, or otherwise proving the signed bound retaining \(\|R_C\|_\infty E_T\), remains a possible next route. Weighted Hodge control extends to general gauge bundles, but the Taub–NUT family prevents closing it through small integrated curvature defects alone.

## Resume instruction

Read `ENTRY.md` fully on resumption, then this status and the work note relevant to the next route. Preserve the proven exclusions and avoid repeating their calculation without a concrete new issue. The research proposition remains unresolved. Owner's quota stopping threshold has been reached; do not restart exploration without Owner's instruction to resume.

Owner requested continuing until weekly quota was about one percent remaining, finishing the current natural batch, then pausing the goal and checking every subagent. The thread's own rollout reached 99 percent used, one percent remaining, during this batch's close. The quota source is `/Users/Reiko/Project/Home/CodexAccount/.codex5/sessions/2026/11/15/rollout-2026-11-15T09-50-49-01a1e055-5045-73d0-833e-54f568fb737a.jsonl`: inspect only `payload.rate_limits` from its last `token_count` entry. The primary window of 10080 minutes is weekly; remaining percent is 100 minus `used_percent`. The helper `/tmp/hull-strominger-rollout-quota.py` performs that read with the repository's `uv run` convention. Do not use app-server queries for this quota check.
