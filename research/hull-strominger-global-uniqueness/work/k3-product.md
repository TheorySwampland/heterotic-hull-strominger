# K3 product reduction

Date: 2026-11-15. Status: a complete calculation and rigidity proof inside the stated metric ansatz; no conclusion for arbitrary solutions on the same threefold. This is exploration work, not an independent review.

## Datum

Let \(S\) be a K3 surface with Ricci-flat Kähler form \(\omega_S\) and nowhere-vanishing holomorphic two-form \(\Omega_S\). Let \(C\) be an elliptic curve with flat form \(\omega_C\). Suppress pullbacks to \(X=S\times C\), and set

\[
\omega_0=\omega_S+\omega_C,\qquad
\Omega=\Omega_S\wedge dz.
\]

First take \(E=\pi_S^*T^{1,0}S\), with the pulled-back Ricci-flat tangent metric \(h_0\), rescaled by a constant to satisfy the prescribed determinant normalization. This is an allowed datum in [the problem](../input/99-hull-strominger-global-uniqueness.md): the irreducible \(\mathrm{SU}(2)\) connection is Hermitian–Yang–Mills on the product and makes \(E\) stable; its determinant is holomorphically trivial, and

\[
c_2(E)=\pi_S^*c_2(TS)=c_2(TX).
\]

Consider the metric ansatz

\[
\omega=f\omega_S+t\omega_C,\qquad f=e^u>0,
\quad u\in C^\infty(S,\mathbb R),\quad t>0\text{ constant}.
\]

The bundle metric is initially unrestricted.

## Reduction

For a fixed positive constant \(c\),

\[
\|\Omega\|_\omega=\frac{c}{f\sqrt t},\qquad
\|\Omega\|_\omega\omega^2
=c\left(\frac f{\sqrt t}\omega_S^2
+2\sqrt t\,\omega_S\wedge\omega_C\right).
\]

The first summand is closed because \(f\) depends on the real four-dimensional base, and the second is closed. Thus conformal balance is automatic. Replacing \(t\) by a positive function \(b\) on \(S\) gives the condition

\[
d\sqrt b\wedge\omega_S=0.
\]

Wedge multiplication by a symplectic form is injective on one-forms in real dimension four, so this enlargement forces \(b\) to be constant.

The reference curvature \(F_{h_0}\) is pulled back from \(S\) and satisfies \(F_{h_0}\wedge\omega_S=0\). Consequently \(F_{h_0}\wedge\omega^2=0\). For this fixed \(\omega\), any other determinant-normalized HYM metric on the same simple holomorphic bundle equals \(h_0\). One can apply the usual HYM uniqueness argument to the Gauduchon metric conformal to \(\omega\), whose square is \(\|\Omega\|_\omega\omega^2\). Equivalently, the maximum principle for \(\operatorname{Tr}(h_0^{-1}h)\) makes \(h_0^{-1}h\) parallel; irreducibility makes it scalar, and the determinant normalization fixes the scalar. Thus allowing the bundle metric to vary does not enlarge this ansatz.

Use the Chern-curvature convention

\[
R_g=\bar\partial(g^{-1}\partial g),\qquad
A=i\partial\bar\partial u.
\]

The tangent bundle splits holomorphically, and its metric is block diagonal. Hence

\[
R_\omega=
\begin{pmatrix}
R_S-\partial\bar\partial u\,\mathrm{Id}_2&0\\
0&0
\end{pmatrix}
=
\begin{pmatrix}
R_S+iA\,\mathrm{Id}_2&0\\
0&0
\end{pmatrix}.
\]

Ricci flatness gives \(\operatorname{Tr}R_S=0\). Since the problem uses the ordinary endomorphism trace,

\[
\operatorname{Tr}R_\omega^2
=\operatorname{Tr}R_S^2-2A^2.
\]

For the standard embedding, \(\operatorname{Tr}F_{h_0}^2=\operatorname{Tr}R_S^2\). The anomaly equation is therefore exactly

\[
\boxed{\quad
i\partial\bar\partial(e^u)\wedge\omega_S
+2\alpha'\bigl(i\partial\bar\partial u\bigr)^2=0.
\quad}
\tag{1}
\]

Changing the overall sign convention for both Chern curvatures does not change their squared traces or (1).

## Rigidity without an ellipticity assumption

Every smooth solution of (1) is constant for every \(\alpha'>0\).

Set \(P=i\partial u\wedge\bar\partial u\geq0\). Equation (1) can be written

\[
A\wedge\bigl(e^u\omega_S+2\alpha'A\bigr)
+e^uP\wedge\omega_S=0.
\tag{2}
\]

Let \(p\) be a minimum of \(u\). At \(p\), \(P=0\) and \(A\geq0\). Both \(e^uA\wedge\omega_S\) and \(2\alpha'A^2\) are nonnegative, and the former vanishes only when \(A=0\). Equation (2) forces \(A(p)=0\).

By continuity, the real \((1,1)\)-form

\[
\theta=e^u\omega_S+2\alpha'A
\]

is positive on a neighborhood of \(p\). On this neighborhood, treat its coefficients, evaluated at the given smooth solution, as fixed functions. The operator defined by \(\theta\wedge i\partial\bar\partial u\) is uniformly elliptic after shrinking the neighborhood. The term \(e^uP\wedge\omega_S\) can be written as a first-order term with coefficients depending on the already fixed \(du\). Thus (2) is a linear uniformly elliptic equation for \(u\) there, with a first-order term and no zeroth-order term. The strong minimum principle implies that \(u\) is constant in a neighborhood of \(p\).

Apply the same argument at every point in the global minimum set. That set is nonempty, closed, and open. Connectedness of \(S\) implies that it is all of \(S\), so \(u\) is constant. The proof never assumes global positivity of the nonlinear linearization or any global admissibility cone.

## Corrected-class normalization

On a solution, write

\[
Q\omega=\omega-B_0(i\partial\bar\partial\omega).
\]

This form is pluriclosed. The image of \(B_0\) is orthogonal to every \(\omega_0\)-harmonic \((1,1)\)-form: this follows directly from its displayed adjoint formula in the problem, by integration by parts. On a compact Kähler manifold, a real Aeppli class is determined by its pairings with harmonic \((2,2)\)-forms. Therefore

\[
[Q\omega]_A=[\omega_0]_A
\quad\Longleftrightarrow\quad
H_{\omega_0}\omega=\omega_0,
\]

where \(H_{\omega_0}\) is ordinary harmonic projection on real \((1,1)\)-forms.

Because \(H^{1,0}(S)=0\), every harmonic \((1,1)\)-form on the product comes from a harmonic \((1,1)\)-form on \(S\) or from \(C\). For any harmonic \((1,1)\)-form \(\eta\) on \(S\), the Kähler identities imply that \(\Lambda_{\omega_S}\eta\) is a harmonic function and hence constant. Consequently

\[
H_{\omega_0}(f\omega_S+t\omega_C)
=\langle f\rangle_S\omega_S+t\omega_C,
\qquad
\langle f\rangle_S=
\frac{\int_S f\,\omega_S^2}{\int_S\omega_S^2}.
\]

The exact fixed-class constraint in this ansatz is therefore

\[
\langle f\rangle_S=1,\qquad t=1.
\]

Together with the rigidity argument, it gives \(f=1\), \(t=1\), and \(h=h_0\). In particular, this natural product construction supplies no second branch, even at large positive coupling.

## Nonstandard bundle

Let instead \(E=\pi_S^*V\), where \(V\) is a stable determinant-trivial bundle on \(S\) with \(c_2(V)=c_2(TS)\). Fix its normalized HYM metric \(h_0\) for \(\omega_S\). The same balance, HYM uniqueness, and corrected-class calculations hold, while the scalar equation becomes

\[
i\partial\bar\partial(e^u)\wedge\omega_S
+2\alpha'\bigl(i\partial\bar\partial u\bigr)^2
=\alpha'\psi,
\qquad
\psi=\operatorname{Tr}R_S^2-\operatorname{Tr}F_{h_0}^2,
\tag{3}
\]

with \(\int_S\psi=0\) and \(\langle e^u\rangle_S=1\). The form \(\psi\) need not vanish pointwise. The minimum argument above then does not apply: the equation no longer forces \(A=0\) at a minimum. A complete treatment would have to control all smooth positive solutions of (3), including those for which the usual Fu–Yau ellipticity condition fails.

Writing \(f=\alpha'v\) removes the coupling from (3):

\[
i\partial\bar\partial v\wedge\omega_S
+2\bigl(i\partial\bar\partial\log v\bigr)^2
=\psi,
\qquad \langle v\rangle_S=(\alpha')^{-1}.
\]

Thus a counterexample within this ansatz would require extra positive solutions of this fixed scalar equation with arbitrarily large average. Merely scaling a fixed solution varies the average and coupling together and does not preserve the required normalization. No such additional branch, and no theorem excluding it without an admissibility assumption, has been established in this calculation.

The proof above also applies whenever \(\psi=0\), even if the bundle is not the standard embedding. The subsequent [elliptic-invariant reduction](elliptic-k3.md) handles arbitrary invariant mixed coefficients and base classes, and proves standard-embedding rigidity in that entire invariant class. For a nonstandard bundle its base class remains an unknown in the larger scalar reduction. Dependence on the elliptic coordinate is outside both calculations.
