# Integrated Hull energy

Date: 2026-11-15. Compact conformal balance supplies an exact weighted Chern integration identity that controls the previously missing holomorphic torsion derivative. The full anomaly equation then controls the quartic torsion term. For actual solutions with small \(\alpha'\|R_C\|_\infty\), the total Hull and Chern curvature energies are both comparable to the torsion energy divided by \(\alpha'\), without anisotropy or an adapted-curvature supremum bound. Their positive common energy is not forced to vanish. These are exploration derivations awaiting separate review.

The subsequent [signed curvature analysis](signed-curvature.md) strengthens the derivative estimate by weighted Hodge integration: torsion derivatives and the Hull–Chern difference have energy \(O(\varepsilon E_C)\), where \(\varepsilon=\alpha'\|R_C\|_\infty\). It also separates the controlled scalar trace pairing from the remaining projective curvature term. The estimates here remain valid and supply its quartic input.

## Setting

Use the flat-reference, zero-gauge-curvature setting of [torsion connection](torsion-connection.md):

\[
d(f\omega^2)=0,\qquad
D\omega=\alpha'P_C,\qquad
D=i\partial\bar\partial,\qquad
P_C=\operatorname{Tr}_{\mathbb C}R_C^2,\qquad
f=\|\Omega\|_\omega.
\]

Let \(T\) be the Chern torsion as a section of

\[
\mathcal V=\Lambda^2(T^{1,0}X)^*\otimes T^{1,0}X.
\]

Use the natural exterior norm

\[
s=|T|^2=\sum_{i<j,k}|T^k{}_{ij}|^2=|\partial\omega|^2
\]

in a unitary frame. Thus the ordered lower-index convention has twice this squared norm. All norms below are intrinsic to \(\omega\). Write

\[
\begin{aligned}
E&=\int_Xfs\,dV_\omega,\\
E_C&=\int_Xf|R_C|^2\,dV_\omega,\qquad
E_S=\int_Xf|S|^2\,dV_\omega,\\
J&=\int_Xfs^2\,dV_\omega.
\end{aligned}
\]

Primes on the Chern derivative denote its \((1,0)\) and \((0,1)\) parts. The symbol \(\nabla^-\) continues to denote the Hull connection.

The Chern mean-curvature endomorphism is

\[
S^k{}_\ell=g^{i\bar j}(R_C)_{i\bar j}{}^k{}_\ell.
\]

This coefficient convention makes \(S\) Hermitian. Its norm equals the norm of \(\Lambda_\omega R_C\), with the harmless factor \(i\) absorbed in converting curvature coefficients to real \((1,1)\)-forms. The existing torsion identity is exactly

\[
\boxed{\quad E=\alpha'(E_C-E_S).\quad}
\tag{1}
\]

## Weighted Chern integration

The following identity applies more generally to any holomorphic Hermitian bundle \(\mathcal F\) and any smooth section \(U\):

\[
\boxed{\quad
\int_Xf\left(|\nabla'U|^2-|\nabla''U|^2\right)dV_\omega
=\int_Xf\langle S_{\mathcal F}U,U\rangle\,dV_\omega.
\quad}
\tag{2}
\]

Here \(S_{\mathcal F}\) is the coefficient contraction of its Chern curvature.

To derive (2), write \(\mu=f\det g\) in a holomorphic chart. Conformal balance is the divergence identity

\[
\partial_i(\mu g^{i\bar j})=0,\qquad
\bar\partial_j(\mu g^{i\bar j})=0.
\]

Metric-compatible integration by parts therefore gives

\[
\begin{aligned}
\int\mu|\nabla'U|^2
&=-\int\mu g^{i\bar j}
\langle\nabla_{\bar j}\nabla_iU,U\rangle,\\
\int\mu|\nabla''U|^2
&=-\int\mu g^{i\bar j}
\langle\nabla_i\nabla_{\bar j}U,U\rangle.
\end{aligned}
\]

The mixed Chern torsion vanishes, so their difference is the curvature commutator. This proves (2), with no Lee-form or first-order error. The local integrations combine globally on the compact manifold.

Apply (2) to \(\mathcal V\) and \(U=T\). Curvature acts on the three tensor slots. In a holomorphic coordinate frame, the Chern Bianchi relation is

\[
\nabla_{\bar j}T^k{}_{pq}
=(R_C)_{q\bar j}{}^k{}_p-(R_C)_{p\bar j}{}^k{}_q.
\tag{3}
\]

Consequently

\[
|\nabla''T|^2\leq2|R_C|^2,\qquad
|\langle S_{\mathcal V}T,T\rangle|
\leq3\sqrt3\,|R_C|s.
\]

Thus every compact conformally balanced threefold, without assuming anomaly, satisfies

\[
\int_Xf|\nabla^CT|^2\,dV_\omega
\leq4E_C+3\sqrt3\int_Xf|R_C|s\,dV_\omega.
\tag{4}
\]

The local Chern-flat jet in [torsion connection](torsion-connection.md) does not contradict (4): its unconstrained holomorphic derivative cannot persist globally without compensating antiholomorphic derivative or curvature.

## Integrated endpoint comparison

Let \(a=\nabla^--\nabla^C\), viewing Chern and Hull as real metric connections. Their difference is an algebraic expression linear in \(T,\bar T\), with coefficients built from \(g,J\). Since the Chern connection preserves these tensors,

\[
|a|\leq C|T|,\qquad
|\nabla^Ca|\leq C|\nabla^CT|.
\]

If the covariant derivative includes the one-form index of \(a\), then

\[
d_Ca=\operatorname{Alt}(\nabla^Ca)+a(T_C).
\]

The last term is quadratic in torsion and must be retained. The curvature relation
\(R^-=R_C+d_Ca+a^2\), followed by (4) and Young's inequality, gives

\[
\boxed{\quad
E_-:=\int_Xf|R^-|^2\,dV_\omega
\leq C(E_C+J).
\quad}
\tag{5}
\]

This is already a global substitute for the false pointwise comparison. It uses conformal balance, but not anomaly or a bound on metric eigenvalues.

## Quartic control from anomaly

In a unitary frame define the positive torsion input Gram matrix

\[
B_{\bar p q}
=\sum_{i,k}T^k{}_{iq}\overline{T^k{}_{ip}}.
\]

Its trace and spectral bound are

\[
\operatorname{Tr}B=2s,\qquad 0\leq B\leq sI.
\tag{6}
\]

For a unit vector \(v\), the latter inequality is
\(\sum_k|\iota_vT^k|^2\leq\sum_k|T^k|^2=s\).

The metric form of the anomaly operator is

\[
\Lambda_\omega D\omega=-S+B.
\]

Thus every actual solution satisfies

\[
S=B-\alpha'\mathcal P,\qquad
\mathcal P=\Lambda_\omega P_C,
\qquad |\mathcal P|\leq C|R_C|^2.
\tag{7}
\]

The \((1,1)\)-form in \(\mathcal P\) is identified with an endomorphism by \(\omega\). Taking the trace in (7) immediately gives the useful pointwise estimate

\[
\boxed{\quad
s\leq C\left(|R_C|+\alpha'|R_C|^2\right).
\quad}
\tag{8}
\]

There is also a signed quartic term in the bundle action in (2). Let
\(C_{\rm out}=\sum_{i<j}T_{ij}T_{ij}^*\), so \(\operatorname{Tr}C_{\rm out}=s\). Diagonalizing \(B\), with eigenvalues \(\lambda_i\), gives

\[
\begin{aligned}
\langle B_{\mathcal V}T,T\rangle
&=\sum_{i<j,k}(\lambda_k-\lambda_i-\lambda_j)|T^k{}_{ij}|^2\\
&=\operatorname{Tr}(BC_{\rm out})-\operatorname{Tr}(B^2)\\
&\leq s^2-\frac{(2s)^2}{3}
=-\frac{s^2}{3}.
\end{aligned}
\tag{9}
\]

The last step uses (6) and the dimension-three trace inequality. This sign is independent of any alignment between the input and output Gram matrices.

Combining (2), (3), (7), and (9) yields

\[
\int_Xf|\nabla'T|^2+\frac13J
\leq2E_C+C\alpha'\int_Xf|R_C|^2s.
\]

Young's inequality absorbs half the quartic term and gives

\[
\boxed{\quad
\int_Xf\left(|\nabla^CT|^2+|T|^4+|R^-|^2\right)dV_\omega
\leq C\int_Xf\left(|R_C|^2+(\alpha')^2|R_C|^4\right)dV_\omega.
\quad}
\tag{10}
\]

The Hull term follows using (5). Estimate (10) is intrinsic and solution-specific. No adapted-curvature supremum, anisotropy factor, or derivative bound is required. The simpler trace estimate (8) also closes the quartic term; (9) records the additional coercive sign in the integrated identity.

## Small dimensionless Chern curvature

Put

\[
M=\|R_C\|_{L^\infty(\omega)},\qquad
\varepsilon=\alpha'M.
\]

Equation (8), followed by (1), gives

\[
J\leq CM(1+\varepsilon)E
\leq C\varepsilon(1+\varepsilon)E_C.
\tag{11}
\]

Using (7), \(|B|^2\leq2s^2\), and
\((\alpha')^2\int f|R_C|^4\leq\varepsilon^2E_C\), one obtains

\[
\boxed{\quad
E_S\leq C\varepsilon(1+\varepsilon)E_C.
\quad}
\tag{12}
\]

Thus actual solutions with small dimensionless Chern curvature have small mean-curvature energy relative to their total Chern curvature energy. If
\(\eta_\varepsilon=C\varepsilon(1+\varepsilon)<1\), then (1) becomes

\[
(1-\eta_\varepsilon)\alpha'E_C
\leq E\leq\alpha'E_C.
\tag{13}
\]

Also (5), (10), or (11) gives
\(E_-\leq C(1+\varepsilon^2)E_C\), after enlarging the dimensional constant. This is the integrated comparison that the local jet could not supply pointwise.

## Intrinsic transgression error

Write

\[
\mathcal I_-=\int_XP^-\wedge f\omega,\qquad
P^-=\tfrac12\operatorname{Tr}_{\mathbb R}(R^-\wedge R^-).
\]

The endpoint transgression in [torsion connection](torsion-connection.md) gives

\[
|E-\alpha'\mathcal I_-|
\leq C\alpha'\left(
ME+\sqrt{JE_-}+J
\right).
\tag{14}
\]

Here only the term involving \(R^-\) needs Cauchy–Schwarz; the other two use \(M\) and \(J\) directly. Choose a dimensional \(\varepsilon_0>0\) so that \(\eta_\varepsilon\leq1/2\) for \(0\leq\varepsilon\leq\varepsilon_0\). Equations (11)–(13) then imply

\[
\boxed{\quad
|E-\alpha'\mathcal I_-|
\leq C\sqrt\varepsilon\,E.
\quad}
\tag{15}
\]

For example,
\(\alpha'\sqrt{JE_-}\leq
C\sqrt{\alpha'M}\,E\) in this range.
Thus the earlier transgression can be controlled by the Chern-curvature supremum alone, after integration and use of the full equation.

The exact Hull-instanton defect from the companion note satisfies

\[
0\leq E_--\mathcal I_-
=\int_Xf\left(|\Lambda R^-|^2+2|R^-_6|^2\right)dV_\omega
\leq C\varepsilon^2E_C.
\]

Together with (13) and (15), this gives the sharper energy comparison

\[
\boxed{\quad
|\alpha'E_--E|\leq C\sqrt\varepsilon\,E,
\qquad
|\alpha'E_C-E|\leq C\varepsilon\,E
\quad}
\tag{16}
\]

for sufficiently small \(\varepsilon\). If \(E=0\), (13) directly gives \(E_C=0\), so no division by zero is needed.

## Remaining issue

The estimates now use anomaly essentially and remove the local derivative escape globally. They do not have the sign of a rigidity theorem. Both curvature energies in (16) can be positive; they are approximately \(E/\alpha'\), not small multiples of \(E\).

One precise remaining possibility is an integrated lower bound for the ratio
\(E_S/E_C\) restricted to actual normalized torus solutions, or a different global estimate that excludes curvature which is almost primitive in the sense of (12). The companion [curvature-ratio calculation](curvature-ratio.md) disproves a universal off-shell lower bound even with a fixed full harmonic mean, while proving a determinant-controlled gap in the conformal Kähler subclass. No unrestricted solution-specific lower bound is established here.

The fixed harmonic normalization was not used to prove (10)–(16); it could still enter a further global argument. No independent tangent instanton equation has been added, and no uniform \(O(\alpha')\) claim is made without the explicit curvature parameter \(\varepsilon\). The original unrestricted uniqueness proposition remains unresolved.
