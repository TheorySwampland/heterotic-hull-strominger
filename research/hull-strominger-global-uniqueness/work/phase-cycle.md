# Cyclic rotating projector obstruction

The cyclic three-axis rotating-projector family contains no nonconstant solution of the full Chern anomaly equation at any coupling. The obstruction is exact: the curvature-square form has a translation symmetry that a mixed component of \(i\partial\bar\partial\omega\) lacks. It applies to unequal positive weights and does not rely on a numerical residual or on a curvature bound. This is an exploration derivation awaiting separate review; it does not exclude the more general six-direction rotating-projector family.

## Positive balanced family

On a product complex three torus, use \(z_j=x_j+iy_j\), with real periods \(2\pi\). Let \(\delta>0\), \(c_j\geq0\), and define

\[
w_1=e_2+e^{ix_1}e_3,
\qquad w_2=e_3+e^{ix_2}e_1,
\qquad w_3=e_1+e^{ix_3}e_2,
\]

\[
H=\delta I+\sum_{j=1}^3c_jw_jw_j^*,
\qquad G=\operatorname{adj}H,
\qquad \omega=iG_{j\bar k}\,dz_j\wedge d\bar z_k.
\]

Then \(H\geq\delta I\), so the metric is smooth and positive globally. Each \(w_j\) is perpendicular to its wave direction \(e_j\). Consequently \(\sum_j\partial_{x_j}H_{jk}=0\), which is precisely conformal balance in this real-coordinate-dependent family. Write

\[
a_1=\delta+c_2+c_3,
\quad a_2=\delta+c_1+c_3,
\quad a_3=\delta+c_1+c_2.
\]

The matrix is

\[
H=
\begin{pmatrix}
a_1&c_3e^{-ix_3}&c_2e^{ix_2}\\
c_3e^{ix_3}&a_2&c_1e^{-ix_1}\\
c_2e^{-ix_2}&c_1e^{ix_1}&a_3
\end{pmatrix}.
\tag{1}
\]

Its diagonal cofactors are constant. The off-diagonal cofactors are

\[
\begin{aligned}
G_{23}&=c_2c_3e^{i(x_2+x_3)}-a_1c_1e^{-ix_1},\\
G_{31}&=c_3c_1e^{i(x_3+x_1)}-a_2c_2e^{-ix_2},\\
G_{12}&=c_1c_2e^{i(x_1+x_2)}-a_3c_3e^{-ix_3},
\end{aligned}
\tag{2}
\]

with the remaining entries their conjugates.

At \(x_1=x_2=x_3=\pi\), all \(w_j\) lie in the plane perpendicular to \((1,1,1)\). Thus \(H\) has eigenvalue \(\delta\) there and can be strongly anisotropic. The exclusion below remains valid in this regime.

## Translation symmetry of the curvature square

For any real vector \(s=(s_1,s_2,s_3)\) satisfying \(s_1+s_2+s_3=0\), put

\[
U_s=\operatorname{diag}(1,e^{is_3},e^{-is_2}).
\]

Directly from (1),

\[
H(x+s)=U_sH(x)U_s^*,
\qquad G(x+s)=U_sG(x)U_s^*.
\tag{3}
\]

For the displayed differential-form convention, the physical tangent Hermitian matrix is \(h=G^T\), as derived in [the complex convention note](torus-complex.md). Equation (3) gives

\[
h(x+s)=\bar U_s\,h(x)\,U_s^T.
\]

This is a constant holomorphic gauge change of the tangent bundle metric. Its Chern curvature is conjugated by the same constant matrix, so the ordinary trace of its square is unchanged:

\[
\operatorname{Tr}R_\omega^2(x+s)
=\operatorname{Tr}R_\omega^2(x).
\tag{4}
\]

The coordinate differentials are unchanged by the translation. Thus (4) is invariance of every form coefficient, not merely a scalar contraction. Equivalently, each coefficient can depend only on \(T=x_1+x_2+x_3\).

The allowed bundle on a complex torus is the normalized trivial line, as established in [the explicit branch note](explicit-branch.md). Its curvature vanishes. Hence any solution of the anomaly equation in this family must have \(i\partial\bar\partial\omega\) invariant under all translations in (3).

## A mixed anomaly coefficient contradicts the symmetry

Set \(E_{ab}=i\,dz_a\wedge d\bar z_b\). Since the metric coefficients depend only on \(x\), one has \(\partial_a\bar\partial_b=\frac14\partial_{x_a}\partial_{x_b}\). The coefficient of \(E_{11}\wedge E_{23}\) in \(i\partial\bar\partial\omega\) is

\[
\frac14\left(
\partial_{x_1}^2G_{23}
-\partial_{x_1}\partial_{x_3}G_{21}
-\partial_{x_2}\partial_{x_1}G_{13}
+\partial_{x_2}\partial_{x_3}G_{11}
\right).
\]

The last three terms vanish by (2) and constancy of \(G_{11}\). Therefore this coefficient is exactly

\[
\boxed{\qquad \frac{a_1c_1}{4}e^{-ix_1}.\qquad}
\tag{5}
\]

Translations \(s=(t,-t,0)\) preserve \(T\), while they multiply (5) by \(e^{-it}\). Since \(a_1>0\), the required invariance forces \(c_1=0\). The cyclic versions of the same coefficient force \(c_2=c_3=0\).

Thus the only anomaly solution in the nonnegative-weight family is the constant matrix \(H=\delta I\). In particular, **there is no solution for \(\delta,c_1,c_2,c_3>0\)**, for any positive coupling. The argument actually does not use the sign of the coupling.

## Scope and next family

The proof uses the special phase cycle in (1): two independent translations act by constant diagonal gauge conjugation, collapsing every curvature-square coefficient to a function of the single cycle phase. It is not a general theorem for all rotating rank-one projectors. Different wave directions or projectors whose phases do not admit this simultaneous diagonal gauge covariance can break the obstruction.

The full six-direction positive search is therefore a distinct family. A finite-coupling seed there would still need to satisfy every anomaly component before the [torus covering construction](torus-covering.md) could give fixed-datum counterexamples at arbitrarily small coupling. No such seed is produced here.
