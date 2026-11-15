# Dilaton variation and curvature correction

The dilaton volume has a useful first variation, but neither straight line concavity on the harmonic slice nor a natural corrected gradient survives automatically. The Chern transgression does give an exact order zero linearization of the anomaly correction. These calculations explain what a small curvature assumption controls and what additional argument a variational uniqueness proof would need. They do not settle the global proposition and await independent review.

## First variation

Set

\[
f_\omega=\|\Omega\|_\omega,
\qquad \Psi_\omega=f_\omega\omega^2,
\qquad V(\omega)=\int_X f_\omega\omega^3.
\]

For an affine variation \(v=\delta\omega\), with corresponding Hermitian endomorphism \(S=\omega^{-1}v\),

\[
dV_\omega(v)=\frac32\int_X\Psi_\omega\wedge v.
\tag{1}
\]

Thus conformal balance is exactly stationarity against all real Aeppli exact variations \(v\in\operatorname{im}\partial+\operatorname{im}\bar\partial\). It is not stationarity against every variation of zero harmonic projection.

The second derivative along an affine segment is

\[
d^2V_\omega(v,v)
=\int_X f_\omega\omega^3
\left(\frac14(\operatorname{Tr}S)^2-\frac12\operatorname{Tr}(S^2)\right).
\tag{2}
\]

The trace direction contributes positively in complex dimension three. For example, at a flat reference, \(v=a(x)\omega_0\) with \(\int_Xa=0\) is tangent to the harmonic slice, and

\[
d^2V_{\omega_0}(v,v)=\frac34\int_X f_{\omega_0}a^2\omega_0^3>0
\]

unless \(a=0\). By comparison, for \(v=i\partial\bar\partial\phi\) at that reference, the integrated Kähler identity \(\int(\Delta\phi)^2=\int|i\partial\bar\partial\phi|^2\) gives a strictly negative second variation when \(v\ne0\). Therefore \(V\) has an indefinite Hessian already on the full harmonic slice at the flat point.

The primitive versus trace decomposition of this calculation agrees with the dilaton second variation in [Canonical metrics on holomorphic Courant algebroids, Section 4](../input/arxiv-1803.01873v3/source/main.tex). No comparison between the affine algebroid class in that paper and the normalization in this problem is used here.

## Exact Chern transgression

Put \(D=i\partial\bar\partial\), and let

\[
Q_0=B_0D.
\]

On real \((1,1)\) forms, \(Q_0\) is the fixed \(L^2(\omega_0)\) orthogonal projection onto \((\ker D)^\perp\). Indeed \(B_0\) takes values in \(\operatorname{im}D^*\), and \(DB_0\) is the identity on the relevant exact \((2,2)\) forms. Hence \(v-Q_0v\in\ker D\), while \(Q_0v\perp\ker D\).

For a Hermitian metric \(g\) on a fixed holomorphic bundle, write \(s=g^{-1}\delta g\) and use \(R_g=\bar\partial(g^{-1}\partial g)\). The Chern Bianchi identity gives

\[
\delta\operatorname{Tr}R_g^2
=2\bar\partial\partial\operatorname{Tr}(sR_g)
=D\bigl(2i\operatorname{Tr}(sR_g)\bigr).
\tag{3}
\]

Consequently the canonical correction \(C_g=B_0(\operatorname{Tr}R_g^2-\operatorname{Tr}R_{g_0}^2)\) has derivative

\[
DC_g[\delta g]
=Q_0\bigl(2i\operatorname{Tr}(sR_g)\bigr).
\tag{4}
\]

Although differentiating the curvature square naively produces second derivatives of \(\delta g\), the canonical correction has this exact order zero derivative. The same formula applies to the gauge bundle correction.

For metrics uniformly equivalent to the reference, (4) implies an estimate

\[
\|DC_g[v]\|_{L^2(\omega_0)}
\leq C\|R_g\|_{L^\infty(g)}\|v\|_{L^2(\omega_0)},
\tag{5}
\]

with \(C\) depending on the equivalence constants and the fixed dimension. No derivative of \(R_g\) occurs in (5).

If \(\alpha'C\|R_g\|_\infty<1\), then \(I-\alpha'DC_g\) has an \(L^2\) Neumann inverse. Restricting the normal equation to \(\operatorname{im}Q_0\) gives the corresponding invertibility of the anomaly equation in its normal variable, with the ordinary pluriclosed component held fixed. This is an operator statement, not a complete nonlinear existence theorem in a specified regularity class.

## Why volume is not the constrained functional automatically

For clarity fix the bundle metric and suppress its curvature term. Along the anomaly manifold with fixed corrected class,

\[
\omega=\omega_0+\theta+\alpha'C_\omega+\text{a fixed correction},
\qquad
\theta\in\operatorname{im}\partial+\operatorname{im}\bar\partial.
\]

A tangent variation therefore satisfies

\[
v=\dot\theta+\alpha'DC_\omega[v].
\]

Substituting into (1),

\[
dV_\omega(v)
=\frac32\int_X\Psi_\omega\wedge\dot\theta
+\frac{3\alpha'}2\int_X\Psi_\omega\wedge DC_\omega[v].
\tag{6}
\]

Balance annihilates the first term but does not annihilate the second. Thus a balanced point of the anomaly manifold is not automatically a critical point of \(V\) restricted to that manifold. Allowing the gauge metric to vary introduces the analogous gauge correction, with the opposite anomaly sign; it does not remove the tangent metric issue.

A natural attempt to repair (6) is the ambient one form

\[
\beta_\omega(v)
=dV_\omega(v)
-\frac{3\alpha'}2\int_X\Psi_\omega\wedge DC_\omega[v].
\tag{7}
\]

Its exterior derivative on affine vector fields \(v,w\) is

\[
d\beta_\omega(v,w)
=-\frac{3\alpha'}2\int_X
\left(D\Psi_\omega[v]\wedge DC_\omega[w]
-D\Psi_\omega[w]\wedge DC_\omega[v]\right).
\tag{8}
\]

The second variation of \(C\) cancels. Equation (8) is an explicit integrability condition: the dilaton Hessian and the curvature correction must compose symmetrically for this candidate one form to be closed.

## Nonclosure of the natural correction

The defect in (8) is nonzero in general, already for metrics conformal to a flat torus metric. This gives a concrete obstruction to (7), including in an arbitrarily small curvature regime. It does not rule out every other functional or a functional defined only on a more restricted constraint manifold.

Take \(g=e^u g_0\). In a flat holomorphic frame, \(R_g=-\partial\bar\partial u\,\operatorname{Id}\). At a point, absorb the positive scalar \(e^u\) into the frame normalization. For a high frequency covector \(\xi\) in the first complex direction, the principal symbol of \(Q_0\) projects a Hermitian matrix to its lower \(2\times2\) block. Formula (4) consequently has principal symbol of the form

\[
T_\xi(v)=q_\xi\operatorname{Tr}v,
\]

where \(q_\xi\) is a nonzero scalar multiple of the projection of \(-Du\) to that block. The dilaton Hessian dual matrix, up to a common positive factor, is

\[
M(v)=\tfrac12(\operatorname{Tr}v)I-v.
\]

Choose \(v=\operatorname{diag}(1,0,0)\) and \(w=\operatorname{diag}(0,1,0)\). Since both have trace one, the antisymmetric pairing is

\[
\langle M(v),T_\xi(w)\rangle
-\langle M(w),T_\xi(v)\rangle
=\langle w-v,q_\xi\rangle
=(q_\xi)_{2\bar2}.
\tag{9}
\]

Choose a smooth periodic \(u=u(x_2)\) with \(u_{2\bar2}\ne0\) on an open interval, and multiply \(v,w\) by the same cutoff supported there and by \(\cos(Nx_1)\). These real variations have zero harmonic projection. The order zero principal symbol formula for \(Q_0\), followed by \(N\to\infty\), makes (8) a nonzero positive multiple of the integral of (9), after choosing the cutoff where its sign is constant. Lower order errors tend to zero. Hence (8) is nonzero for all sufficiently large \(N\).

Adding a constant to \(u\) sets \(H_0(e^u\omega_0)=\omega_0\). Scaling the nonconstant part of \(u\) makes \(\alpha'\|R_g\|_\infty\) as small as desired while preserving a nonzero defect. Thus small coupling times curvature does not make this natural corrected one form exactly integrable.

## Unbounded volume on the balanced harmonic slice

There is also no upper bound on \(V\) from balance and harmonic normalization alone. On a product of three square elliptic curves, choose a positive smooth periodic function \(f(x)\) with mean one, put \(M=\int f^2\), and let \(f_i=f(x_i)\). Define

\[
\kappa=\sum_i f_i\eta_i,
\qquad
\omega=\frac{f_1f_2f_3}{M}\kappa.
\]

The conformally Kähler balance formula proves that \(\omega\) is conformally balanced. Its \(i\)-th diagonal coefficient is \(f_i^2f_jf_k/M\), which has mean one. Thus \(H_0\omega=\omega_0\). Its determinant is \((f_1f_2f_3)^4/M^3\), and therefore

\[
V(\omega)=V(\omega_0)M^{3/2}.
\]

Smooth positive spikes with fixed mean have \(M\to\infty\). These metrics fail the full anomaly equation unless \(f\) is constant, by the [separated product exclusion](conformal-kahler.md). Their role is to show that an a priori volume argument must use anomaly in an essential way.

## What a segment estimate would require

For a positive affine segment \(\omega_t=\omega_a+t(\omega_b-\omega_a)\), formula (4) gives an exact difference formula

\[
C_{\omega_b}-C_{\omega_a}
=\int_0^1Q_0\bigl(2i\operatorname{Tr}(\omega_t^{-1}(\omega_b-\omega_a)R_{\omega_t})\bigr)\,dt.
\]

Uniformly small coupling times curvature along this entire segment, together with uniform metric equivalence, controls its normal correction by a contraction estimate. Endpoint curvature control alone does not bound the curvature of every intermediate metric. Even with this segment control, the indefinite trace contribution in (2) and the correction in (6) still require a separate monotonicity argument. Neither a global segment curvature bound nor such a monotonicity estimate has been derived here.
