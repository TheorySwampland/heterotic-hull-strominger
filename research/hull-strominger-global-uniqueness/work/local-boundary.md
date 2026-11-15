# Local boundary

Date: 2026-11-15.

Status: a conditional uniqueness theorem and a description of how any counterexample must escape it. This does not decide the proposition in the [problem statement](../input/99-hull-strominger-global-uniqueness.md). The argument uses the supplied local linearization and the torsion identity derived in [global estimate](global-estimate.md). It has not undergone separate independent review.

## Harmonic normalization

Let \(H_0\) be the ordinary \(\omega_0\)-Hodge projection on real \((1,1)\)-forms and let \(A=i\partial\bar\partial\). Put

\[
P_0\omega=\omega-B_0A\omega.
\]

The argument of \(B_0\) here is always exact, and the definition in the problem gives \(AP_0\omega=0\). Moreover \(B_0\eta\) is orthogonal to \(\ker A\): it is the real part of an element of \(\operatorname{im}A^*\). Consequently

\[
H_0P_0\omega=H_0\omega.
\]

On a compact Kähler manifold every real Aeppli \((1,1)\)-class has a unique ordinary harmonic representative. Therefore, on solutions of the anomaly equation, the corrected-class requirement is equivalent to the linear condition

\[
\boxed{H_0\omega=\omega_0.}
\]

In particular, its dependence on the bundle metric and coupling disappears once the anomaly equation holds. This is an equivalence of the fixed normalization, not an assertion about changing the background operator. Since \(B_0A\) is the identity on \(\operatorname{im}A^*\) and has image there, \(P_0\) is also the orthogonal projection onto \(\ker A\).

The positive metrics satisfying this harmonic constraint form a convex affine slice. This observation supplies no convexity statement for the anomaly or conformally balanced equations.

## Zero-coupling limit

Write \(f=\|\Omega\|_\omega\). For a conformally balanced metric on a compact complex threefold, integration by parts and the Lefschetz decomposition give

\[
\int_X f\,i\partial\bar\partial\omega\wedge\omega
=\int_X f\,|\partial\omega|_\omega^2\,dV_\omega.
\]

The complete derivation and curvature convention are in [global estimate](global-estimate.md). At coupling zero the left side vanishes, so \(d\omega=0\). The balanced equation then gives

\[
df\wedge\omega^2=0.
\]

The Lefschetz map on real one-forms is injective, hence \(f\) is constant and the Kähler metric is Ricci-flat. Harmonic normalization implies \([\omega]_{\mathrm{dR}}=[\omega_0]_{\mathrm{dR}}\), so Calabi–Yau uniqueness gives \(\omega=\omega_0\). The normalized HYM metric is then \(h_0\).

No simple-connectedness or irreducible tangent holonomy assumption enters this classification.

## Local topology

The supplied [Wu source](../input/arxiv-2607.15804v1/source/main.tex), Section 4, gives a triangular linearization with diagonal blocks the identity, the Laplacian on coexact real one-forms, and the HYM Laplacian on tracefree Hermitian endomorphisms. A useful mixed-regularity realization of that same argument is recorded here because it makes the compactness requirement precise. The following choice of Banach spaces is derived here; it is not quoted verbatim from the source.

Fix \(0<\gamma<1\). Set

\[
\begin{aligned}
u&\in C^{2,\gamma}(\Lambda^{1,1}_{\mathbb R}),\\
\xi&\in C^{3,\gamma}(\operatorname{im}d_0^*\cap\Lambda^1_{\mathbb R}),\\
v&\in C^{2,\gamma}(\operatorname{Herm}_0(E,h_0)),
\end{aligned}
\]

and define \(\omega_u=\omega_0+u\), \(h_v=h_0e^v\), and

\[
\chi=\omega_0+\Theta\xi
+\alpha' B_0\bigl(\operatorname{Tr}R_{\omega_u}^2-
\operatorname{Tr}F_{h_v}^2\bigr),
\qquad \Theta\xi=(1+J)d\xi.
\]

The normalization of \(\Theta\) is chosen as in the source. Every Aeppli-exact real \((1,1)\)-form has a representation \(\Theta\xi\) with \(\xi\) coexact. This representation is unique: the source's balanced linearization would give \(\Delta_0\xi=0\) if \(\Theta\xi=0\). Ellipticity of \((\Theta,d_0^*)\), or the corresponding elliptic normal operator, gives a right inverse gaining one derivative on its image.

Use the map

\[
\mathcal F(\alpha',u,\xi,v)=
\left(
\omega_u-\chi,
*_0d(\|\Omega\|_\chi\chi^2),
e^{v/2}i\Lambda_\chi F_{h_v}e^{-v/2}
\right).
\]

The target spaces have regularity \(C^{2,\gamma}\), \(C^{1,\gamma}\), and \(C^{0,\gamma}\), respectively; the second component is coexact, and the third is tracefree and \(h_0\)-Hermitian. The determinant normalization makes \(\operatorname{Tr}F_{h_v}=0\), so no scalar component remains in the HYM target.

This map is smooth on the open set where \(\omega_u\) and \(\chi\) are positive. In particular, curvature is a smooth map from positive \(C^{2,\gamma}\) metrics to \(C^{0,\gamma}\) forms; multiplication preserves \(C^{0,\gamma}\); and the fixed operator \(B_0\) gains two derivatives. The derivative at \((0,0,0,0)\) is triangular with diagonal blocks

\[
I,
\qquad 2\|\Omega\|_{\omega_0}\Delta_0,
\qquad i\Lambda_{\omega_0}\bar\partial_E\partial_{h_0}.
\]

The coexact restriction removes harmonic one-forms, whether or not \(b_1(X)\) vanishes. Stability makes \(E\) simple; removing the scalar endomorphism makes the HYM block invertible. Schauder theory gives bounded inverses between the stated spaces. The implicit-function theorem therefore supplies local uniqueness in a \(C^{2,\gamma}\) neighborhood of \((\omega_0,h_0)\).

For an actual nearby solution, its unique coexact potential is recovered from

\[
\Theta\xi=P_0\omega-\omega_0.
\]

The operator \(P_0\) has order zero, so this potential is small in \(C^{3,\gamma}\) whenever \(\omega-\omega_0\) is small in \(C^{2,\gamma}\). Thus the above neighborhood captures all nearby normalized solutions, not only a chosen parameterized family.

## Bundle elimination

For every positive \(\omega\) sufficiently close to \(\omega_0\) in \(C^{2,\gamma}\), the bundle equation alone has a normalized solution \(h=H(\omega)\) close to \(h_0\), depending smoothly on \(\omega\) in the same topology. This follows by applying the implicit-function theorem to the HYM block with \(\omega\) as a parameter.

Any other normalized HYM metric for that same \(\omega\) must equal \(H(\omega)\), even if it was not initially assumed close. Indeed, for two zero-slope HYM metrics, the usual relative-metric Bochner identity makes the trace of their positive relative endomorphism subharmonic for the scalar complex Laplacian of \(\omega\). The compact maximum principle forces its covariant derivative to vanish. The resulting holomorphic endomorphism is scalar because the fixed bundle is simple, and determinant normalization forces that scalar to be one. This maximum-principle argument does not require \(\omega\) to be Kähler.

Consequently strong convergence \(\omega_j\to\omega_0\) alone forces \(h_j=H(\omega_j)\to h_0\) for solutions. A separate a priori bound on the bundle metrics is unnecessary once metric convergence to the reference is known.

## Conditional uniqueness theorem

**Proposition.** Fix a datum \(D\), an exponent \(0<\beta<1\), and constants \(c,K>0\). There is a number \(\varepsilon(D,c,K,\beta)>0\) such that every smooth normalized solution with

\[
0<\alpha'<\varepsilon,
\qquad \omega\geq c\omega_0,
\qquad \|\omega\|_{C^{2,\beta}(\omega_0)}\leq K
\]

is the perturbative solution. Equality holds as normalized pairs, hence also in the quotient specified by the problem. No bound on \(h\) is part of this hypothesis.

**Proof.** Suppose the assertion fails. There is a sequence of nonperturbative solutions at \(\alpha'_j\downarrow0\) satisfying the displayed bounds. For \(0<\gamma<\beta\), compact embedding gives, after extraction,

\[
\omega_j\longrightarrow\omega_\infty
\quad\text{in }C^{2,\gamma},
\qquad \omega_\infty\geq c\omega_0.
\]

The torsion identity and HYM equation give the exact equality

\[
\int_X f_j|\partial\omega_j|^2\,dV_j
=\alpha'_j\int_X f_j
\bigl(|R_j|^2-|\Lambda_jR_j|^2-|F_j|^2\bigr)\,dV_j.
\]

The assumed metric bounds control curvature, inverse metric, volume, and \(f_j\), so

\[
0\leq\int_X f_j|\partial\omega_j|^2\,dV_j
\leq C\alpha'_j\longrightarrow0.
\]

It follows that \(d\omega_\infty=0\). The conformally balanced equation and harmonic normalization pass to the limit, and the zero-coupling classification above gives \(\omega_\infty=\omega_0\). Bundle elimination then gives \(h_j=H(\omega_j)\to h_0\) in \(C^{2,\gamma}\). The local uniqueness neighborhood contains the pair for all sufficiently large \(j\), a contradiction. \(\square\)

The same identity also gives the useful bound

\[
\int_X f_j|F_j|^2\,dV_j
\leq\int_X f_j|R_j|^2\,dV_j\leq C.
\]

Thus \(\alpha'_j\operatorname{Tr}F_j^2\to0\) in \(L^1\) under the metric hypotheses. It is not necessary to assume smooth bundle convergence in order to pass the anomaly equation distributionally; the torsion argument already identifies the metric limit.

## Remaining obstruction

For any sequence of additional solutions at couplings decreasing to zero, the proposition implies

\[
\|\omega_j\|_{C^{2,\beta}(\omega_0)}
+\|\omega_j^{-1}\|_{C^0(\omega_0)}
\longrightarrow\infty
\]

for every fixed \(0<\beta<1\). Otherwise a bounded subsequence would contradict the proposition. This is an exhaustive escape alternative in the indicated topology, not a curvature blow-up rate and not an exclusion of collapse or high-frequency oscillation.

The main unresolved step is to derive these metric bounds, or an alternative compactness statement strong enough to enter the local neighborhood, from the equations and fixed harmonic normalization alone. The fixed mass \(\int_X\omega\wedge\omega_0^2\) gives neither the lower eigenvalue bound nor the Hölder bound.
