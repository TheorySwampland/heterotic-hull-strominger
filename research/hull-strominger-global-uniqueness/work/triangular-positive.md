# Positive triangular carrier

The positive-\(f\) branch is not yet completely excluded. The full anomaly now fixes its remaining zero carrier and its highest product, and a resonance argument excludes the maximal possible \(f\)-order. Any surviving branch has strictly positive factors after a constant-frame normalization, a nonzero transverse top character, and \(0<M<N-m\). The remaining obstruction is cancellation among several carrier pairs with different reciprocal weights.

This note concerns only the one-sided cyclic carrier branch left after [Laurent moment rigidity](triangular-moment.md). It does not introduce a new numerical ansatz or optimization.

## Initial reduction

Write the first character as \(t\), with \(\partial_1t=at\), \(a\ne0\). The nonzero first carriers of \(g,h\) have positive integer orders. Suppose \(f\) has a positive carrier, and write \(M>0\) for its highest order and \(N\) for the highest \(h\)-order.

The established transport argument makes \(g_0,h_0\) constant. Subtracting these means by a constant triangular frame change makes the joint \(g,h\) spectrum strictly positive. The one-sided anomaly obstruction then forbids \(f\) from having a negative carrier. This conclusion is invariant under that constant frame change: the first vector and its carrier orders are unchanged, and the highest \(\partial_1\bar\partial_1\) comparison does not require a lattice automorphism.

Thus, in the original frame, \(f\) has only nonnegative carriers, while \(g_0,h_0\) are constants. The remaining \(f_0\) may initially depend on the transverse variables.

## Highest anomaly and the last zero carrier

Set

\[
q=fh-g,\qquad K=M+N,\qquad W=f_Mh_N\ne0,
\qquad q_0=f_0h_0-g_0.
\]

The first balance equation makes every nonzero \(g\)-carrier occur among the \(h\)-carriers, so \(\deg g\le N\). Hence the top \(q\)-order is \(K\), with coefficient \(W\), and it cannot cancel.

At order \(K\), the inverse metric has precisely

\[
(G_{13},G_{23},G_{33})_K
=W(1,-\bar f_0,\bar q_0).
\]

Every coefficient of \(\kappa\) has smaller order. The term \(\partial f\) has width at most \(M\); \(\partial h\) has strictly positive lowest order because \(h_0\) is constant; and \(\partial g-f\partial h\) has strictly positive lowest order because both \(g_0,h_0\) are constant.

Thus the order-\(K\) anomaly is exactly

\[
\mathcal D\!\left(
it^KW(dz_1-\bar f_0dz_2+\bar q_0dz_3)
\wedge d\bar z_3
\right)=0.
\]

Its components with an antiholomorphic \(1\)-index give

\[
\partial_2W=-Ka\,\bar f_0W,
\qquad
\partial_3W=Ka\,\bar q_0W.
\tag{1}
\]

Laurent logarithmic-derivative rigidity applied to the first equation makes \(f_0\) constant. Consequently \(q_0\) is constant too. The two eigenvalue equations make \(W\) a single transverse character.

On the original square torus, the eigenvalues are Gaussian-rational multiples of \(a\). Therefore \(f_0,q_0\in\mathbb Q(i)\). The first-row shear

\[
P_1=I-f_0E_{12}+q_0E_{13}
\]

removes the zero carriers of \(f\) and \(g\), and its corresponding first coordinate is

\[
z_1'=z_1-\bar f_0z_2+\bar q_0z_3.
\tag{2}
\]

This coordinate is rational relative to the square lattice, so a finite cover gives a legitimate character rephasing. It also aligns the top product with the first coordinate.

Removing the remaining constant \(h_0\) is a constant transverse frame shear. It need not initially be a lattice automorphism. On the original transverse coefficient functions, the adapted derivatives are

\[
D_2=\partial_2,\qquad
D_3=\partial_3+\bar h_0\partial_2.
\tag{3}
\]

They have constant coefficients, preserve the Laurent ring, and commute with the normalized first character. All later arguments use these operators and the still-compact \(z_2\) elliptic fibers; they do not assume an arbitrary irrational shear preserves the product lattice.

In this normalization,

\[
f_0=g_0=h_0=0
\quad\text{as factor entries},\qquad
f_Mh_N=W_0\in\mathbb C^\times.
\tag{4}
\]

The original constant \(h_0\) remains only in the adapted operator \(D_3\).

## The top amplitudes are units

Write

\[
h=\sum_{r=m}^{N}u_rt^r,\qquad m>0.
\]

The top balance coefficient gives \(D_3u_N=0\), since every quadratic difference has order below \(N\). Equation (4) and Laurent factorization give

\[
u_N=B\chi_\rho,\qquad
f_M=A\chi_{-\rho},\qquad
A,B\in\mathbb C^\times,
\qquad
D_3\chi_\rho=0.
\tag{5}
\]

Here \(\rho\) is a transverse frequency after the finite-cover rephasing. The negative orders in the second balance equation also imply

\[
M\le N-m.
\tag{6}
\]

Indeed the linear \(h\)-transport has positive order, while the quadratic transport has no negative order below \(-(N-m)\).

The first balance equation expresses the positive \(g\)-coefficients as

\[
g_r=\frac{\bar D_2u_r}{r\bar a}.
\]

Hence, putting

\[
Q=\bar g\,\partial_1h+\bar h\,D_2h,
\]

one has the exact carrier formula

\[
Q_\ell
=\sum_{r-s=\ell}
\left(
\frac rs u_rD_2\bar u_s+\bar u_sD_2u_r
\right)
.
\tag{7}
\]

The second balance equation is

\[
D_3h+Q=-\partial_1\bar f.
\tag{8}
\]

## Maximal-gap resonance exclusion

**Proposition.** The equality \(M=N-m\) in (6) is impossible for a full positive-coupling solution.

Put

\[
\lambda=\frac{D_2\chi_\rho}{\chi_\rho}.
\]

At order \(-M\), the only quadratic pair is \((m,N)\). Equations (5), (7), and (8) give

\[
\left(D_2-\frac mN\lambda\right)u_m
=\frac{Ma\,\bar A}{\bar B}\chi_{2\rho}.
\tag{9}
\]

If \(\lambda=0\), the coefficient of \(\chi_{2\rho}\) on the left is zero, while that on the right is nonzero. Thus this case is already impossible.

Suppose \(\lambda\ne0\). The coefficient of \(u_m\) at \(2\rho\) is forced to be

\[
U=\frac{Ma\,\bar A}
{\bar B(2-m/N)\lambda}\ne0.
\tag{10}
\]

At the reciprocal order \(+M\), the unique pair is \((N,m)\). Its coefficient at transverse frequency \(-\rho\) is

\[
(Q_M)_{-\rho}
=B\lambda\left(1-\frac{2N}{m}\right)\bar U\ne0.
\tag{11}
\]

But the positive-order part of (8) says \(Q_M=-D_3u_M\), with \(u_M=0\) if that carrier is absent. Since \(D_3\chi_{-\rho}=0\), the coefficient of \(D_3u_M\) at \(-\rho\) is zero. This contradicts (11).

This is a resonance obstruction, not a generic noncollision assumption: at the maximal difference \(N-m\), the two indicated carrier orders are the only possible pair, regardless of the intermediate coefficients.

Every surviving positive branch must therefore satisfy

\[
\boxed{0<M<N-m.}
\tag{12}
\]

## Forced moments and a further resonance restriction

The moment identity from the carrier note remains valid, but is now forced. Expanding at \(t=0\), one obtains

\[
D_2\operatorname{CT}(h^{k/m}\bar h)=0
\qquad\text{for }k>m+M,
\tag{13}
\]

while the first nonconserved moment satisfies

\[
D_2\operatorname{CT}
\left(h^{(m+M)/m}\bar h\right)
=\frac{m+M}{m}\,aM\,u_m^{M/m}\bar f_M.
\tag{14}
\]

Equation (12) makes the highest moment \(k=N\) conserved. Its endpoint product forces \(u_m\) to have a single \(z_2\) character with frequency \((m/N)\rho_2\), times a function of \(z_3\).

In particular \(\lambda\) in (9) cannot be zero even in the remaining case (12). If it were, \(D_3\chi_\rho=0\) would also force the third covector component to vanish, so \(\rho=0\). Then \(u_N,f_M\) are constant and \(u_m\) is independent of \(z_2\). At a generic fixed \(z_3\), the right side of (14) is a nonzero constant on the \(z_2\)-torus, whereas its left side is the derivative of a periodic function. Integration gives a contradiction.

Thus any surviving normalized branch has

\[
\lambda\ne0.
\tag{15}
\]

This also makes the original transverse mean rational: from
\(D_3\chi_\rho=0\), one has
\(\bar h_0=-a_3(\rho)/a_2(\rho)\in\mathbb Q(i)\).
Consequently all the constant shears are rational for a hypothetical survivor.

The source in (14) need not be constant when (15) holds. Rephasing the \(h\)-endpoints transfers a nonzero mismatch character to \(f_M\). Periodicity alone therefore does not remove it, and the unforced Laurent moment theorem cannot be applied.

Expanding at infinity instead gives, for \(1\le k\le N\),

\[
\boxed{
D_2\operatorname{CT}(h^{k/N}\bar h)
+D_3\operatorname{CT}(h^{k/N})=0.
}
\tag{16}
\]

Here the fractional power uses its expansion at infinity. The factor \(h^{k/N-1}\) has only nonpositive powers, so the negative part of \(Q\) contributes no constant term; the positive part is \(-D_3h\), which gives (16). These reverse moments have a flux term and are not automatically conserved.

## The positive Maurer norm

There is one additional full-anomaly constraint in the strict-positive normalization. The zero-carrier first row of the metric is

\[
(G_{11},G_{12},G_{13})_0=(1,0,0).
\]

Averaging the anomaly components with a first holomorphic and antiholomorphic leg gives

\[
D_j\bar D_k(K_{11})_0=0,\qquad j,k\in\{2,3\}.
\]

The corresponding constant-coefficient scalar elliptic operator on the transverse torus makes \((K_{11})_0\) constant. Explicitly,

\[
|a|^2\operatorname{CT}\left(
|\mathcal Nf|^2+|\mathcal Nh|^2+
|\mathcal Ng-f\mathcal Nh|^2
\right)
\quad\text{is constant},
\qquad \mathcal N=t\partial_t.
\tag{17}
\]

This is a fixed positive norm for the entire first Maurer polynomial. No higher unforced moment hierarchy for that polynomial has yet been derived.

## Exact remaining gap

The subsequent [intrinsic triangular gap](triangular-gap.md) excludes every unipotent solution with \(\alpha'\|R\|_\infty<1/(2\sqrt2)\), in its specified norm, without an oscillation factor. It does not bound the curvature of a hypothetical survivor in this branch or give an all-coupling exclusion.

When \(M<N-m\), several pairs \((r,r+M)\) can contribute to \(Q_{-M}\). Their reciprocal contributions to \(Q_M\) carry different weights \((r+M)/r\). Therefore the nonzero forcing at \(-M\) does not automatically imply a nonzero resonant coefficient at \(+M\); the maximal-gap proof cannot be repeated without controlling those cancellations.

The remaining problem is confined to strictly positive carrier factors satisfying (12), the nonzero character condition (15), the forced moment ladder (13)–(16), and the positive norm (17). A flag reversal does not bypass it: inverse transpose replaces the balanced matrix by a permutation of \(G^T\), whose divergence is not supplied by the system.

No complete exclusion or new balanced survivor of this remaining branch was obtained. No optimization or commit was performed.
