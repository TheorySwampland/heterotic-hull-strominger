# Global triangular route

The generic complex triangular Laurent problem remains unresolved. This batch targets the full balance and anomaly system, rather than another fixed family. It gives a global Aeppli-pairing identity whose left side measures nonconstancy, and tests two possible coercive signs by exact Laurent arithmetic. Both signs fail even on globally positive balanced metrics with the required flag and determinant constraints. A coupled Fourier reduction supplies further necessary constraints, recorded below. No full complex exclusion or exact compact seed has been established. These are exploration derivations, not an independent review of the earlier exclusions.

## Full system

Retain the square-torus convention and

\[
L=\begin{pmatrix}1&f&g\\0&1&h\\0&0&1\end{pmatrix},
\qquad H=LL^*,\qquad G=H^{-1},
\qquad \omega=iG_{a\bar b}\,dz_a\wedge d\bar z_b.
\]

Then

\[
\det G=1,\qquad G_{1\bar1}=1,\qquad H_{3\bar3}=1.
\]

The physical tangent matrix is \(G^T\). The [exact unipotent identity](nilpotent-laurent.md) writes the full anomaly equation as

\[
\mathcal D(\omega-2\alpha'\kappa)=0,\qquad
\mathcal D=i\partial\bar\partial,
\tag{1}
\]

with the positive semidefinite form

\[
\kappa=i\left(
\partial f\wedge\bar\partial\bar f+
\partial h\wedge\bar\partial\bar h+
(\partial g-f\partial h)\wedge
(\bar\partial\bar g-\bar f\bar\partial\bar h)
\right).
\tag{2}
\]

Write \(\kappa=iK_{a\bar b}\,dz_a\wedge d\bar z_b\), and let brackets denote normalized coefficientwise torus averages. Since the determinant is one, the conformal factor is constant and conformal balance is ordinary balance: \(d\omega^2=0\).

## Global covariance identity

Set \(\eta=\omega-2\alpha'\kappa\). If (1) holds, \(\eta\) is Aeppli closed. On a flat torus, its Aeppli class is represented by its coefficientwise average. Pairing with the closed form \(\omega^2\) therefore gives

\[
\int\eta\wedge\omega^2
=\int\langle\eta\rangle\wedge\omega^2.
\]

The identity \(\omega^2=2\,{*}_0H\), with the fixed normalization used throughout the unit, reduces this to

\[
3-2\alpha'\langle\operatorname{Tr}(KH)\rangle
=
\operatorname{Tr}\!\left(
(\langle G\rangle-2\alpha'\langle K\rangle)\langle H\rangle
\right).
\]

Consequently every full solution satisfies

\[
\boxed{
S=-2\alpha'C,
}
\tag{3}
\]

where

\[
\begin{aligned}
S&=\operatorname{Tr}(\langle G\rangle\langle H\rangle)-3,\\
C&=\langle\operatorname{Tr}(KH)\rangle
-\operatorname{Tr}(\langle K\rangle\langle H\rangle).
\end{aligned}
\tag{4}
\]

The left side has a strict sign:

\[
S\ge0,\qquad S=0\ \Longleftrightarrow\ G\text{ is constant}.
\tag{5}
\]

Indeed, for every pair of points \(x,y\), the matrix \(G(x)H(y)\) is similar to a positive Hermitian matrix with determinant one. Arithmetic–geometric mean gives \(\operatorname{Tr}(G(x)H(y))\ge3\), with equality exactly when \(G(x)=G(y)\). Average over \(x,y\). Continuity supplies the equality characterization.

Thus a nonconstant positive-coupling solution would require strictly negative covariance \(C\). Proving \(C\ge0\) for all balanced unipotent metrics would settle the family, but the exact example below disproves that proposed inequality.

## A second global identity

Because \(\omega\) is balanced, \(\partial\omega\) is primitive. Expanding \(\mathcal D(\omega^2)=0\) gives the pointwise identity

\[
\mathcal D\omega\wedge\omega
=-i\partial\omega\wedge\bar\partial\omega
=|\partial\omega|_\omega^2\,dV_\omega.
\]

The operator \(\mathcal D\) is self-adjoint for the integrated wedge pairing on real \((1,1)\)-forms. Use (1) twice to obtain

\[
\boxed{
\int|\partial\omega|_\omega^2\,dV_\omega
=4(\alpha')^2\int\kappa\wedge\mathcal D\kappa.
}
\tag{6}
\]

In particular, a nonconstant full solution would require

\[
J:=\int\kappa\wedge\mathcal D\kappa>0.
\]

Here and below integrals are normalized by the constant reference volume. The strict inequality follows because zero torsion would make \(\omega\) Kähler and Ricci-flat on the complex torus, hence constant.

Positivity of \(\kappa\) does not fix the sign of \(J\). The same exact balanced family exhibits both signs.

## Exact failure of the proposed signs

Use the globally balanced family from [the complex triangular note](complex-triangular.md), with real parameters \(a,b\):

\[
\begin{aligned}
\chi&=e^{ix_1},&
u&=2a\cos x_3,&
v&=2b\cos x_2,&
w&=-2ia\sin x_3,\\
h&=\chi^{-1}u,&
g&=v,&
f&=\chi(w-vu).
\end{aligned}
\tag{7}
\]

Every parameter choice gives a positive metric with determinant one and exact balance. This family is already excluded from the full anomaly equation by elliptic diagonal-gauge rigidity; it is used here only to test proposed identities on the balance constraint.

The finite Laurent script [triangular_global_identity.py](triangular_global_identity.py) computes the products and derivatives exactly over \(\mathbb Q(i)[a,b]\). It also verifies that all three balance polynomials vanish identically. Its outputs are

\[
\boxed{
C=a^2b^2\left(
18a^4b^2-4a^4+8a^2b^2+b^2+4
\right),
}
\tag{8}
\]

\[
\boxed{
S=2\left(
10a^4b^2+3a^4+8a^2b^2+4a^2+2b^2
\right),
}
\tag{9}
\]

and

\[
\boxed{
J=-\frac{a^4b^2}{2}
\left(28a^2b^2+5b^2-2\right).
}
\tag{10}
\]

For \(a=b=1\),

\[
C=27,\qquad S=54,\qquad J=-31/2.
\]

But for \(a=2,\ b=1/10\),

\[
C=-\frac{5679}{2500},\qquad
S=\frac{3297}{25},\qquad
J=\frac{83}{1250}>0.
\tag{11}
\]

Thus both signs required of a hypothetical nonconstant solution, \(C<0\) and \(J>0\), can occur simultaneously on an exactly balanced triangular metric. The first scalar identity alone is satisfied at the positive value \(\alpha'=54950/1893\); no claim is made that the remaining identities or the anomaly equation hold at that value. Gauge rigidity proves that the family supplies no seed.

For transparency, the script evaluates \(J\) using

\[
J=
\sum_{r,i,j}\sum_{s,k,\ell}
\epsilon_{rij}\epsilon_{sk\ell}
\left\langle
K_{r\bar s}\,
\partial_i\bar\partial_k K_{j\bar\ell}
\right\rangle,
\]

relative to \(dV_0=i\,dz_1\wedge dz_2\wedge dz_3\wedge d\bar z_1\wedge d\bar z_2\wedge d\bar z_3\). No collocation, floating-point fitting, or optimization enters these formulas.

## Why the holomorphic flag does not close the estimate

The constant leading principal minors give flat induced determinant metrics on the holomorphic flags

\[
\mathcal O e_1\subset\mathcal O e_1\oplus\mathcal O e_2
\subset T^{1,0}X.
\]

In the unitary flag frame, put

\[
a_1=\partial f,\qquad
b_1=\partial g-f\partial h,\qquad
c_1=\partial h.
\]

The diagonal Chern-curvature identities are

\[
R_{11}=a_1\wedge\bar a_1+b_1\wedge\bar b_1,
\qquad
R_{11}+R_{22}=b_1\wedge\bar b_1+c_1\wedge\bar c_1.
\tag{12}
\]

Thus their multiples by \(i\) are positive. However, the subbundle degree formulas read

\[
\int\operatorname{tr}(\pi_r i\Lambda_\omega R_\omega)
=\|\beta_r\|_{L^2}^2,
\qquad
\beta_1=(a_1,b_1),\quad
\beta_2=(b_1,c_1).
\tag{13}
\]

They do not set the right sides to zero: the ambient tangent mean curvature remains on the left. The problem does not impose tangent Hermitian–Yang–Mills, and trace-free curvature from \(\det G=1\) does not imply that condition.

The off-diagonal Hessian curvature also has no pointwise sign supplied by balance and the flag. For example, the exact balanced fields

\[
h=0,\qquad f=\psi_3,\qquad g=-\psi_2,
\]

with real periodic \(\psi(x_2,x_3)\), have, at a point where its first and second derivatives vanish, a curvature-square coefficient on the \(23\)-plane proportional to

\[
\psi_{223}\psi_{333}-\psi_{233}^2
+\psi_{222}\psi_{233}-\psi_{223}^2.
\tag{14}
\]

The jets \((\psi_{222},\psi_{223},\psi_{233},\psi_{333})=(0,0,1,0)\) and \((2,0,1,0)\) give opposite signs and can be realized by smooth periodic functions. This example is only an obstruction to a pointwise sign argument; it lies in an already excluded symmetry class.

The global identities (3) and (6) remain necessary and potentially useful. What fails is their proposed closure using a sign inferred solely from Gram positivity, balance, constant determinant, or flat quotient metrics.

## Coupled Fourier support reduction

The full balance equations also reduce the apparent freedom in the Fourier support of \(f\). For a frequency \(k\), write

\[
\xi_k=\sum_j a_j(k)\,dz_j,
\qquad
\partial_j\chi_k=a_j(k)\chi_k,
\]

and let

\[
S=\operatorname{supp}g\cup\operatorname{supp}h.
\]

The first balance equation gives, at every frequency,

\[
\bar a_1(k)g_k+\bar a_2(k)h_k=0.
\tag{15}
\]

Hence a nonzero joint mode with \(a_1(k)\ne0\) necessarily has \(h_k\ne0\), and its ratio \(g_k/h_k\) is fixed.

Using this first equation, the second balance equation simplifies exactly to

\[
\partial_1\bar f
=-\partial_3h-\bar g\,\partial_1h-\bar h\,\partial_2h.
\]

Its Fourier formula is

\[
a_1(\ell)\,\overline{f_{-\ell}}
=-a_3(\ell)h_\ell
-\sum_{s-t=\ell}h_s
\left(\bar g_ta_1(s)+\bar h_ta_2(s)\right).
\tag{16}
\]

For a frequency with \(a_1(k)=0\), the last balance equation instead gives

\[
a_2(k)\left(f_k+\sum_{s-t=k}g_s\bar h_t\right)
+a_3(k)g_k=0.
\tag{17}
\]

It follows that

\[
\boxed{
\operatorname{supp}f
\subseteq(S-S)\cup S\cup(-S)\cup\mathcal Z_3,
}
\tag{18}
\]

where \(\mathcal Z_3\) is the frequency plane supported only in \(x_3,y_3\). Formula (16) gives the inclusion outside \(a_1=0\), and (17) gives it when \(a_1=0,\ a_2\ne0\). Moreover, for every nonzero \(k\in\mathcal Z_3\), (17) forces \(g_k=0\). Only the pure-\(z_3\) modes of \(f\) remain outside these two direct linear solves; other nonlinear coefficients may still constrain them.

This is a constraint on the generic complex family. It does not assume reality, a character orbit, or polynomial dependence of the unknown functions.

## A balance-generated extreme cannot evade anomaly

**Proposition.** Choose an exposing direction \(N\) supported in the real coordinates \((x_1,y_1,x_2,y_2)\), so that it annihilates the \(x_3,y_3\) frequency plane. Suppose the joint support \(S\) has unique maximal and minimal frequencies \(q,t\), respectively, with

\[
A=N\cdot q>0>B=N\cdot t,
\qquad a_1(q)a_1(t)\ne0.
\]

Then every full positive-coupling solution satisfies

\[
\boxed{
\Delta(q,t):=a_1(q)a_2(t)-a_2(q)a_1(t)=0.
}
\tag{19}
\]

This uses both balance and anomaly, including asymmetric complex coefficients.

Set \(K=q-t\) and \(w=A-B\). By (18), every frequency of \(f\) has growth between \(-w\) and \(w\). The sets \(S\) and \(-S\) have growth strictly inside this interval, while \(\mathcal Z_3\) has growth zero. Formula (15) gives \(h_q,h_t\ne0\).

Suppose \(\Delta(q,t)\ne0\). The unique quadratic extremes in (16), together with the coefficient ratios from (15), give

\[
\begin{aligned}
a_1(K)\,\overline{f_{-K}}
&=\frac{h_q\bar h_t\,\Delta(q,t)}{a_1(t)},\\
a_1(K)\,\overline{f_K}
&=\frac{h_t\bar h_q\,\Delta(q,t)}{a_1(q)}.
\end{aligned}
\tag{20}
\]

If \(a_1(K)=0\), the first equality contradicts balance immediately. Otherwise both \(f_K\) and \(f_{-K}\) are nonzero, and uniqueness of the exposed pair makes them the unique extreme \(f\)-modes.

Thus \(fh\) strictly dominates \(g\) at both ends. Its maximal and minimal frequencies are \(2q-t\) and \(2t-q\), and the highest coefficient in (1) occurs at their difference \(3K\). The exact asymmetric coefficient calculation in [the complex triangular note](complex-triangular.md) applies. In the quotient of covectors by \(\mathbb C\xi_K\), set

\[
E=\pi_K(dz_3),\qquad
Q=\pi_K(\xi_q)=\pi_K(\xi_t).
\]

After dividing by a nonzero scalar coefficient, the highest anomaly equation is

\[
E\otimes\bar E=2\alpha'Q\otimes\bar Q.
\tag{21}
\]

Since \(a_1(K)\ne0\), \(E\ne0\). Equation (21) then forces

\[
dz_3\in\operatorname{span}_{\mathbb C}\{\xi_q,\xi_t\}.
\]

The determinant of these three covectors is \(\Delta(q,t)\), so it must vanish, contradicting the supposition. This proves the proposition.

The obstruction is stronger than a sign test for one arbitrarily chosen complex Laurent coefficient: balance itself generates both extreme \(f\)-modes needed to make the anomaly comparison decisive.

## Remaining global step

The support inclusion (18) eliminates arbitrary free frequencies in \(f\) except the pure-\(z_3\) plane, and the proposition controls unique exposed joint modes on both sides of the origin when both have nonzero first covector component. It does not yet control tied exposed faces, projected supports lying on one side of the origin, or extreme modes supported only in \(g\), for which (15) forces \(a_1=0\).

These exceptional configurations cannot be removed by declaring coefficients generic. Balance generates matching difference frequencies, and multiple source pairs can cancel at a single frequency. Even a centrally symmetric projected polygon can have \(\Delta=0\) at each unique opposite pair while retaining nonparallel adjacent directions. A complete Newton argument must control those adjacent-face interactions and their possible cancellations.

The global scalar route has a different precise limitation: positive balanced triangular metrics can realize both signs required by a hypothetical nonconstant solution in (3) and (6), while flat quotient metrics do not control ambient tangent mean curvature. A successful integral proof would need additional differential cancellation from the full equations beyond these two pairings.

No new balanced family evading every known obstruction was constructed, no optimization was run, and neither a full complex rigidity theorem nor a compact seed was obtained.
