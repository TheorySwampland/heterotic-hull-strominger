# Curvature gap for a flat reference

Date: 2026-11-15. Status: a conditional rigidity theorem for every datum with flat Kähler reference, without a derivative bound or a bound on the overall metric scale. It does not settle the unrestricted proposition. The argument below is an exploration derivation awaiting separate review.

## Statement

Let the datum in the [problem](../input/99-hull-strominger-global-uniqueness.md) have flat reference metric \(\omega_0\). At a point, let \(\lambda_{\min},\lambda_{\max}\) be the smallest and largest eigenvalues of \(\omega_0^{-1}\omega\), and define its relative anisotropy by

\[
\mathfrak k_\omega=\frac{\lambda_{\max}}{\lambda_{\min}}.
\]

There is a dimensional constant \(c_3>0\) such that every normalized smooth solution satisfying

\[
\boxed{\quad
\alpha'\sup_X\bigl(\mathfrak k_\omega|R_\omega|_\omega\bigr)<c_3
\quad}
\tag{1}
\]

is \((\omega_0,h_0)\). In particular, every additional solution for such a datum obeys

\[
\alpha'\sup_X\bigl(\mathfrak k_\omega|R_\omega|_\omega\bigr)\geq c_3.
\tag{2}
\]

A sufficient but weaker hypothesis in (1) is \(\alpha'\|R_\omega\|_{L^\infty(\omega)}\sup_X\mathfrak k_\omega<c_3\). No derivative of curvature, Hölder bound, lower eigenvalue bound, or upper eigenvalue bound is separately assumed. The anisotropy is unchanged by pointwise conformal scaling, although the curvature norm is not.

The argument works with arbitrary flat unitary tangent holonomy; a global holomorphic frame and passage to a torus cover are unnecessary.

## Elimination of the bundle curvature

Flatness of \(\omega_0\) gives \(c_2(TX)=0\) in real cohomology. The determinant-normalized reference HYM metric has zero slope, and the usual Kähler Chern–Weil energy identity gives

\[
\int_X|F_{h_0}|_{\omega_0,h_0}^2\,dV_0
=\int_X\operatorname{Tr}F_{h_0}^2\wedge\omega_0=0.
\]

Thus \(F_{h_0}=0\). This reference metric solves the HYM equation for every positive base metric. The fixed stable holomorphic bundle is simple. The maximum principle for the trace of the relative endomorphism of two zero-slope HYM metrics therefore shows that every determinant-normalized HYM metric for any given \(\omega\) equals \(h_0\); see the bundle elimination argument in [local boundary](local-boundary.md). Consequently \(F_h=0\) for every solution considered here.

The metric equation reduces to

\[
D\omega=\alpha'\operatorname{Tr}R_\omega^2,
\qquad D=i\partial\bar\partial.
\tag{3}
\]

## Weighted Bochner identity

Put \(f=\|\Omega\|_\omega\), \(\eta=\omega_0\), and

\[
u=\Lambda_\omega\eta.
\]

Use local \(\nabla_0\)-parallel holomorphic coframes \(\theta^1,\theta^2,\theta^3\) that are orthonormal for \(\omega_0\). Their transition matrices are constant unitary matrices. Hence

\[
u=\sum_a|\theta^a|_\omega^2,
\qquad
\mathcal E=\sum_a|\nabla_\omega^{1,0}\theta^a|_\omega^2
\]

are global functions. The Chern Bochner formula for these holomorphic one-forms gives

\[
\Delta_\omega u
=\mathcal E+\langle\operatorname{Ric}^{(2)}_\omega,\eta\rangle_\omega.
\tag{4}
\]

Here \(\Delta_\omega u=\Lambda_\omega Du\), and \(\operatorname{Ric}^{(2)}\) means the base contraction of Chern curvature, with its remaining tangent endomorphism lowered by \(\omega\). Conformal balance supplies the correct integration measure:

\[
\int_X f\Delta_\omega u\,dV_\omega
=\frac12\int_X Du\wedge f\omega^2=0.
\tag{5}
\]

The last equality uses \(d(f\omega^2)=0\), not a Gauduchon condition on \(\omega\) itself.

For a conformally balanced metric in complex dimension three, the metric form of the anomaly operator is

\[
\Lambda_\omega D\omega
=-\operatorname{Ric}^{(2)}_\omega+\mathcal T,
\tag{6}
\]

where \(\mathcal T\) is the nonnegative Hermitian torsion-square tensor. In coordinates it has coefficients

\[
\mathcal T_{\bar p q}
=g^{\alpha\bar\beta}g^{s\bar r}
T_{\bar\beta s q}\overline{T_{\bar\alpha r p}}.
\]

Identity (6) is the metric identity underlying [Phong–Picard–Zhang, *Anomaly flows*, Theorem 1 and Section 2.2](https://arxiv.org/html/1610.02739v2). That source uses the same sign and normalization of the anomaly equation as (3).

Combining (3)–(6) yields

\[
\int_X f\bigl(\mathcal E+\langle\mathcal T,\eta\rangle_\omega\bigr)dV_\omega
=\alpha'\int_Xf\langle\Lambda_\omega\operatorname{Tr}R_\omega^2,\eta\rangle_\omega dV_\omega.
\tag{7}
\]

The left side is nonnegative and dominates \(\int f\mathcal E\). The right side will be estimated by that same connection energy, with only one factor of curvature.

## Transgression and absorption

The difference of the two Chern connections is a global endomorphism-valued \((1,0)\)-form

\[
A=\nabla_\omega^{1,0}-\nabla_0^{1,0}.
\]

In a parallel reference frame, \(A=G^{-1}\partial G\). Since \(\nabla_0\) is flat and the \((0,1)\) parts agree,

\[
R_\omega=\bar\partial A,
\qquad
\operatorname{Tr}R_\omega^2
=\bar\partial\operatorname{Tr}(A\wedge R_\omega).
\tag{8}
\]

No curvature derivative occurs in this transgression. The Lefschetz identity in complex dimension three is

\[
\star_\omega(\omega\wedge\eta)=u\omega-\eta.
\]

Thus, with \(\Phi=f(u\omega-\eta)\), the right-hand integral in (7) becomes

\[
\begin{aligned}
\int_Xf\langle\Lambda_\omega\operatorname{Tr}R_\omega^2,\eta\rangle_\omega dV_\omega
&=\int_X\operatorname{Tr}R_\omega^2\wedge\Phi\\
&=\int_X\operatorname{Tr}(A\wedge R_\omega)\wedge\bar\partial\Phi.
\end{aligned}
\tag{9}
\]

The second line is Stokes' theorem and (8). It is essential that the test form in (9) is differentiated only once.

Let \(H\) be the matrix of \(\eta\) in a frame unitary for \(\omega\), and let \(\mu_{\min},\mu_{\max}\) be its extreme eigenvalues. They are reciprocals of the extreme eigenvalues used in (1), with their order reversed. In this frame,

\[
\mathcal E=\sum_i\operatorname{Tr}(A_i^*HA_i),
\qquad
\mu_{\min}|A|_\omega^2\leq\mathcal E,
\qquad
\frac{\mu_{\max}}{\mu_{\min}}=\mathfrak k_\omega.
\tag{10}
\]

Because \(\eta\) and the reference volume form are parallel, differentiating \(\Phi\) gives a dimensional estimate

\[
|\bar\partial\Phi|_\omega
\leq C_3 f\mu_{\max}|A|_\omega.
\tag{11}
\]

To see that no hidden derivative estimate enters (11), use

\[
\partial\log f=-\tfrac12\operatorname{Tr}A,
\qquad
\partial u=-\operatorname{Tr}(HA),
\qquad
|\partial\omega|_\omega\leq C_3|A|_\omega,
\qquad
\bar\partial\eta=0.
\]

The norms of \(H\) and \(u\) are bounded by dimensional multiples of \(\mu_{\max}\). The same estimates hold for the conjugate derivatives.

Trace contraction, (9), (10), and (11) consequently imply

\[
\begin{aligned}
\left|\int_X\operatorname{Tr}R_\omega^2\wedge\Phi\right|
&\leq C_3\int_X f\mu_{\max}|R_\omega|_\omega|A|_\omega^2dV_\omega\\
&\leq C_3\sup_X\bigl(\mathfrak k_\omega|R_\omega|_\omega\bigr)
\int_Xf\mathcal E\,dV_\omega.
\end{aligned}
\tag{12}
\]

Combining (7) and (12),

\[
\int_Xf\mathcal E\,dV_\omega
\leq C_3\alpha'\sup_X\bigl(\mathfrak k_\omega|R_\omega|_\omega\bigr)
\int_Xf\mathcal E\,dV_\omega.
\]

If the coefficient is smaller than one, \(\mathcal E=0\), hence \(A=0\). The metric is parallel for the reference connection, so it is harmonic as a real \((1,1)\)-form. The exact normalization \(H_0\omega=\omega_0\) now gives \(\omega=\omega_0\). Taking \(c_3=C_3^{-1}\) proves the statement.

## Consequence for a remote branch

For a sequence of additional solutions with flat fixed reference and uniformly bounded anisotropy \(\mathfrak k_{\omega_j}\leq K\),

\[
\|R_{\omega_j}\|_{L^\infty(\omega_j)}
\geq\frac{c_3}{K\alpha'_j}.
\]

Thus the torus covering mechanism cannot start from an arbitrarily weak-curvature seed at bounded anisotropy. This is consistent with [torus covering](torus-covering.md): covering and normalization preserve the dimensionless combination of coupling, anisotropy, and intrinsic curvature.

The theorem improves the general metric compactness criterion on this flat-reference subcase, but it leaves open solutions with curvature at the inverse-coupling scale or with unbounded anisotropy. Neither quantity is bounded by the fixed harmonic mass in the present argument.

## Why the proof does not immediately extend to a curved reference

For a nonflat Ricci-flat reference, local parallel holomorphic coframes are unavailable. The corresponding Bochner formula for the identity map between the two tangent metrics has an extra contraction of \(R_{\omega_0}\) with two factors of \(\omega^{-1}\). Ricci flatness removes its trace only at the reference metric, not for arbitrary \(\omega\). It has no sign supplied by the datum. Although the transgression for \(R_\omega^2-R_{\omega_0}^2\) still exists, the positive energy in (7) then has an additional uncontrolled background-curvature term. The flat-reference proof therefore does not supply the global estimate required for general Calabi–Yau data.
