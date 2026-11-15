# Diagonal torus equation

Date: 2026-11-15. Status: an exact component reduction and a global conditional rigidity theorem for the variable-determinant diagonal ansatz. No nonflat compact seed or unrestricted rigidity theorem is established. The derivation is exploration work awaiting separate review.

## Balanced parametrization

On a product of three elliptic curves, use its constant holomorphic frame and write

\[
E_i=i\,dz_i\wedge d\bar z_i,
\qquad \omega_{\mathrm{flat}}=E_1+E_2+E_3,
\qquad dV_0=E_1E_2E_3.
\]

Consider a smooth positive diagonal metric \(\omega=\sum_i g_iE_i\). The torus bundle reduction in [explicit branch](explicit-branch.md) makes the allowed gauge bundle the trivial line with zero curvature. Set

\[
q_i=\frac{\sqrt{g_1g_2g_3}}{g_i},
\qquad a_i=\log q_i,
\qquad U=a_1+a_2+a_3.
\]

Conformal balance is exactly

\[
\partial_iq_i=\bar\partial_iq_i=0.
\tag{1}
\]

Indeed, apart from the fixed normalization of the holomorphic volume form,

\[
\|\Omega\|_\omega\omega^2
=2\bigl(q_1E_2E_3+q_2E_1E_3+q_3E_1E_2\bigr).
\]

Conversely any positive \(q_i\) independent of its own elliptic coordinate gives a conformally balanced metric through

\[
g_i=q_jq_k,
\qquad v_i:=\log g_i=U-a_i,
\qquad \{i,j,k\}=\{1,2,3\}.
\tag{2}
\]

The remaining general diagonal family therefore has three functions of two complex variables: \(q_1(z_2,z_3)\), \(q_2(z_1,z_3)\), and \(q_3(z_1,z_2)\). It is not restricted to constant determinant or separated single-variable factors.

## Full anomaly component

Put \(D=i\partial\bar\partial\). The Chern curvature is diagonal with entries \(iDv_l\), so

\[
\operatorname{Tr}R_\omega^2=-\sum_l(Dv_l)^2,
\qquad
D\omega+\alpha'\sum_l(Dv_l)^2=0.
\tag{3}
\]

Since \(v_l=U-a_l\), the quadratic term also equals

\[
\sum_l(Dv_l)^2=(DU)^2+\sum_l(Da_l)^2.
\tag{4}
\]

For distinct \(i,j\), the coefficient of \(E_iE_j\) in (3) is

\[
\partial_j\bar\partial_jg_i+\partial_i\bar\partial_ig_j
+2\alpha'\sum_l\left(
(v_l)_{i\bar i}(v_l)_{j\bar j}-|(v_l)_{i\bar j}|^2
\right)=0.
\tag{5}
\]

For distinct \(i,j,k\), the mixed coefficient relative to \((i\,dz_i\wedge d\bar z_j)\wedge E_k\) is

\[
\partial_i\bar\partial_jg_k
+2\alpha'\sum_l\left(
(v_l)_{k\bar k}(v_l)_{i\bar j}
-(v_l)_{i\bar k}(v_l)_{k\bar j}
\right)=0.
\tag{6}
\]

These mixed components are independent conditions. For example, the case \(k=1,i=2,j=3\) becomes

\[
e^{a_2+a_3}(\partial_2a_3)(\bar\partial_3a_2)
+2\alpha'\left[
\bigl((a_2)_{1\bar1}+(a_3)_{1\bar1}\bigr)(a_1)_{2\bar3}
-(a_3)_{2\bar1}(a_2)_{1\bar3}
\right]=0.
\tag{7}
\]

The other two equations follow cyclically, together with their conjugates. A solution of only (5), or only its scalar trace, is insufficient.

## Positive integrated identity

Define real \((1,1)\)-forms

\[
T=\sum_i a_iE_i,
\qquad P_l=i\partial v_l\wedge\bar\partial v_l.
\]

The elementary transgression identity is

\[
DP_l=-(Dv_l)^2.
\]

Consequently (3) is equivalent to

\[
D\left(\omega-\alpha'\sum_lP_l\right)=0.
\tag{8}
\]

Pair (8) with \(T\) and integrate. For three distinct indices \(i,j,k\), equation (1) gives

\[
\partial_kg_i=g_i\partial_ka_j,
\qquad
\int_X a_j\,\partial_k\bar\partial_kg_i\,dV_0
=-\int_Xg_i|\partial_ka_j|^2\,dV_0.
\]

Summing all such terms yields the exact identity

\[
\boxed{
\mathcal E:={\sum}_{i\ne j}\int_Xq_iq_j|\partial_ja_i|^2dV_0
=-\alpha'{\sum}_l\int_XP_l\wedge DT.
}
\tag{9}
\]

The left side is nonnegative and vanishes exactly when every \(q_i\) is constant. The right side has no unconditional sign. This identity uses the full anomaly equation and balance, and is distinct from an estimate based only on the fixed harmonic normalization.

## Global curvature criterion

All unmarked coefficient norms in this subsection use \(\omega_{\mathrm{flat}}\). Put

\[
m(x)=\min_i g_i(x),
\qquad M(x)=\max_i g_i(x),
\qquad \chi(x)=\frac{M(x)}{m(x)},
\qquad \Lambda(x)=\|*_0DT(x)\|_{\mathrm{op}}.
\]

The star sends \(DT\) to a real \((1,1)\)-form; its operator norm is the spectral norm of its Hermitian coefficient matrix. Since \(P_l\) is a positive rank-one form,

\[
|P_l\wedge DT|\leq\Lambda(x)|\partial v_l|_0^2dV_0.
\]

Moreover

\[
\sum_l|\partial v_l|_0^2
=|\partial U|_0^2+\sum_i|\partial a_i|_0^2
\leq3\sum_i|\partial a_i|_0^2.
\tag{10}
\]

For the last inequality, in each coordinate only two of the \(a_i\) can have nonzero derivative, by (1). Every coefficient \(q_iq_j\) in the density of \(\mathcal E\) is one of the \(g_k\). Equation (9) therefore implies

\[
\mathcal E
\leq3\alpha'\sup_X\frac{\Lambda}{m}\,\mathcal E.
\tag{11}
\]

In particular, \(3\alpha'\sup_X(\Lambda/m)<1\) forces the metric to be constant. No closeness to a reference metric is assumed.

This condition has a curvature formulation. Let \(A_i=Da_i\); its matrix has zero row and column \(i\). In \(DT=\sum_iA_i\wedge E_i\), every diagonal \((2,2)\) coefficient is a sum of two coefficients of the \(A_i\), while each mixed coefficient comes from just one \(A_i\). Cauchy–Schwarz gives

\[
|DT|_0^2\leq2\sum_i|Da_i|_0^2.
\]

The transformation from \((Dv_1,Dv_2,Dv_3)\) to \((Da_1,Da_2,Da_3)\) is \(\frac12\mathbf 1\mathbf 1^t-I\), whose operator norm is one. Since the curvature is diagonal,

\[
\Lambda\leq|DT|_0
\leq\sqrt2\left(\sum_i|Dv_i|_0^2\right)^{1/2}
=\sqrt2\,|R_\omega|_0.
\tag{12}
\]

Here \(|R|_0\) uses the flat metric on differential-form indices and the metric \(g\) on endomorphisms. For diagonal endomorphisms the latter norm is the ordinary sum of squared diagonal entries. Comparing base-form norms gives

\[
|R_\omega|_0\leq M(x)|R_\omega|_\omega.
\]

Combining (11) and (12) proves the following sufficient criterion:

**Proposition.** Every smooth diagonal solution on a product complex three torus satisfying

\[
\boxed{\qquad
3\sqrt2\,\alpha'\sup_X\bigl(\chi\,|R_\omega|_\omega\bigr)<1
\qquad}
\tag{13}
\]

is constant. If it has the prescribed corrected class of a diagonal flat reference, it equals that reference. The constant in (13) is sufficient and is not claimed sharp.

Thus a nonflat diagonal seed, if it exists, must satisfy

\[
\alpha'\sup_X\bigl(\chi\,|R_\omega|_\omega\bigr)
\geq\frac{1}{3\sqrt2}.
\]

In particular, uniformly bounded condition number and uniformly vanishing coupling times curvature exclude all such seeds, without a separate derivative closeness assumption. This does not exclude large-curvature or increasingly anisotropic metrics.

## Obstruction to a determinant minimum argument

A strict minimum of \(U=\frac12\log\det g\) does not force flatness through the local equations. For \(\alpha'=1/2\), take near the origin in \(\mathbb C^3\)

\[
\begin{aligned}
a_1&=2|z_2|^2-|z_3|^2,\\
a_2&=-|z_1|^2+2|z_3|^2,\\
a_3&=2|z_1|^2-|z_2|^2,
\end{aligned}
\qquad g_i=e^{U-a_i}.
\]

The metric is positive and conformally balanced exactly. At the origin, \(g=I\), every first derivative vanishes, and \(DU=\omega_{\mathrm{flat}}>0\). The three Hessians of \(v_i=\log g_i\) are

\[
\operatorname{diag}(1,-1,2),
\qquad \operatorname{diag}(2,1,-1),
\qquad \operatorname{diag}(-1,2,1).
\]

Every diagonal \((2,2)\) coefficient of \(D\omega\) is one, while the same coefficient of \(\sum_l(Dv_l)^2\) is minus two. Mixed coefficients vanish. Hence the anomaly equation holds at that point despite the strict determinant minimum. For general positive coupling, scale all \(a_i\) by \(1/(2\alpha')\).

This is only a compatible local two-jet; the displayed metric is not asserted to solve anomaly on a neighborhood. Its role is to exclude a minimum-principle proof based solely on pointwise positivity of \(DU\) and the anomaly algebra.

## Remaining direction

The general coupled diagonal equations (5)–(7) remain unresolved outside (13). A complete proof would need either a sign in (9) specific to global solutions or a bound on its curvature factor. A seed search must retain all mixed equations and allow functions genuinely depending on the paired coordinates. The finite covering mechanism in [torus covering](torus-covering.md) would turn any such compact nonflat seed into a counterexample at arbitrarily small coupling for one fixed datum.

## Matrix extension obstruction

For a general, not necessarily diagonal, Hermitian matrix \(g\), the conformally balanced variable is

\[
H=\sqrt{\det g}\,g^{-1},
\qquad g=\operatorname{cof}H.
\]

In a flat holomorphic frame its closure condition is the divergence equation for \(H\). For real symmetric matrices depending on real coordinates \(x_i\), it reads \(\sum_i\partial_{x_i}H_{ij}=0\). The diagonal test form \(T\) above is exactly the form with coefficient matrix \(\log H\), suggesting the same test for a general matrix.

However, the quadratic integrand obtained from \(-\int D\omega\wedge T\) after integration by parts is not pointwise nonnegative under that divergence constraint. To see this, write \(A_a=\partial_{x_a}H\), \(B_a=D(\operatorname{cof})_H[A_a]\), and \(C_a=D(\log)_H[A_a]\). Apart from the common positive factor \(1/4\) converting real to complex derivatives, the integrand is

\[
Q=\sum_{i,j,a,b,c,d}\epsilon_{iab}\epsilon_{jcd}
(C_a)_{ji}(B_c)_{bd}.
\tag{14}
\]

Choose \(H=\operatorname{diag}(h_1,h_2,h_3)\), and take the only nonzero entries of the real symmetric derivative matrices to be

\[
(A_1)_{23}=(A_1)_{32}=x,\qquad
(A_2)_{13}=(A_2)_{31}=y,\qquad
(A_3)_{12}=(A_3)_{21}=z.
\]

The divergence constraint holds identically. Put \(\ell_{ij}=(\log h_i-\log h_j)/(h_i-h_j)\). The cofactor derivatives on these entries are respectively \(-h_1x,-h_2y,-h_3z\), while the logarithm derivatives multiply them by \(\ell_{23},\ell_{13},\ell_{12}\), before the cofactor factors are applied. Substitution in (14) gives

\[
\begin{aligned}
Q={}&2h_1\ell_{23}x^2+2h_2\ell_{13}y^2+2h_3\ell_{12}z^2\\
&-(h_1\ell_{13}+h_2\ell_{23})xy
-(h_1\ell_{12}+h_3\ell_{23})xz\\
&-(h_2\ell_{12}+h_3\ell_{13})yz.
\end{aligned}
\tag{15}
\]

For \((h_1,h_2,h_3)=(1,2,3)\) and \((x,y,z)=(8,5,4)\),

\[
Q=72\log2-48\log3=24\log(8/9)<0.
\]

The affine local matrix \(H(x)=\operatorname{diag}(1,2,3)+\sum_a x_aA_a\) is positive on a neighborhood of the origin and divergence free exactly, so this is compatible with exact local conformal balance. It does not satisfy the anomaly equation by construction and is not a candidate solution.

This calculation rules out a direct pointwise-positive extension of (9) using only matrix-log monotonicity and balance. It does not rule out an integrated estimate: terms indefinite pointwise can cancel by integration, and the corresponding constant-coefficient constrained Fourier symbol need not have the same sign defect. Any general-matrix extension must address those noncommuting terms rather than discard them.
