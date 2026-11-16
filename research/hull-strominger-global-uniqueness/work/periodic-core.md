# Entire core rigidity with periodic tangential dependence

Date: 2026-11-15. The logarithmic-cutoff argument extends from the two-real-variable model to the full flat complex surface \(\mathbb R_x^2\times\mathbb T_y^2\). Under a positive reciprocal lower bound and a semipositive closed coefficient, an entire source-free profile is constant or the canonical normal quadratic. Tangential independence is a conclusion, not an assumption. This is a classification on a noncompact cylinder, not a compactness theorem or a compact anomaly solution. The derivation awaits separate review.

## Statement

Let

\[
X=\mathbb R_x^2\times(\mathbb R/2\pi\mathbb Z)_y^2,
\qquad z_j=x_j+i y_j,
\qquad \kappa=i\sum_{j=1}^2dz_j\wedge d\bar z_j.
\]

Suppose \(W\in C^3(X)\), \(W\ge b_*>0\), and

\[
B=\kappa-2DW\ge0,
\qquad
D(W^{-1})\wedge B=0,
\qquad D=i\partial\bar\partial.
\tag{1}
\]

**Proposition.** Either \(W\) is a positive constant, or

\[
\boxed{\qquad W(x,y)=|x-a|^2+b,\qquad a\in\mathbb R^2,quad b\ge b_*.\qquad}
\tag{2}
\]

In the nonconstant case \(B\equiv0\). No pointwise growth bound, derivative bound, or prior independence of \(y\) is assumed.

## Quadratic growth of the coefficient mass

Use the coefficient trace relative to \(\kappa\). In the displayed coordinates,

\[
\operatorname{tr}_\kappa B
=2-\frac12(\Delta_x+\Delta_y)W\ge0.
\]

Average over the tangential torus with normalized measure, and put

\[
f(x)=\langle W(x,\cdot)\rangle_y\ge b_*.
\]

Periodicity gives \(\Delta_xf\le4\). Let \(m(r)\) be the circular mean of \(f\) on \(|x|=r\). Then

\[
m''+r^{-1}m'\le4,
\qquad m'(0)=0,
\qquad m(r)\ge b_*.
\]

Integration gives \(m(r)\le m(0)+r^2\). A lower bound for the radial derivative follows without a gradient estimate. Integrating the same differential inequality from \(R\) to \(2R\) gives

\[
m(2R)\le m(R)+R m'(R)\log2+(3-2\log2)R^2.
\]

Since the left side is at least \(b_*\), for \(R\ge1\),

\[
-R m'(R)\le C R^2.
\]

Consequently the total coefficient mass satisfies

\[
\begin{aligned}
\int_{|x|<R}\langle\operatorname{tr}_\kappa B\rangle_y\,dx
&=2\pi R^2-\frac12\int_{|x|=R}\partial_nf\,d\ell\\
&=2\pi R^2-\pi Rm'(R)\le C R^2.
\end{aligned}
\tag{3}
\]

All fixed real-volume normalization factors can be absorbed into \(C\). This bound replaces the real semiconcavity argument in [entire core](entire-core.md); the full complex inequality (1) does not imply that real semiconcavity.

## Zero energy on the cylinder

Let \(v=W^{-1}\le b_*^{-1}\). The form \(B\) is closed. Testing (1) with \(\chi^2v\), for a compactly supported real cutoff depending only on \(x\), gives

\[
\int_X\chi^2 i\partial v\wedge\bar\partial v\wedge B
\le4\int_Xv^2 i\partial\chi\wedge\bar\partial\chi\wedge B.
\tag{4}
\]

This is integration by parts followed by Cauchy–Schwarz in the semipositive Hermitian form determined by \(B\). Singular eigenvalues cause no problem.

Take \(\chi_R=1\) for \(|x|\le1\), zero for \(|x|\ge R\), and \(1-\log|x|/\log R\) on the intervening annulus. Its support is compact on the cylinder. By (3), the dyadic-ring estimate gives

\[
\int_Xv^2 i\partial\chi_R\wedge\bar\partial\chi_R\wedge B
\le\frac{C}{(\log R)^2}
\int_{1<|x|<R}\frac{\langle\operatorname{tr}_\kappa B\rangle_y}{|x|^2}\,dx
\le\frac C{\log R}.
\]

Lipschitz cutoffs are obtained as limits of smooth cutoffs. Letting \(R\to\infty\) in (4) yields

\[
\boxed{\quad i\partial W\wedge\bar\partial W\wedge B=0\quad\text{everywhere}.\quad}
\tag{5}
\]

## Closedness removes the remaining rank-one coefficient

Write \(P=i\partial W\wedge\bar\partial W\). At a regular point of the real function \(W\), \(P\) has complex rank one. Semipositivity and (5), in complex dimension two, force

\[
B=\mu P,\qquad \mu\ge0
\tag{6}
\]

on the regular set, with \(\mu\) differentiable there. Since \(\partial B=0\), differentiating (6) and wedging with \(\bar\partial W\) eliminates the derivative of \(\mu\) and gives

\[
\mu P\wedge DW=0.
\]

But \(DW=(\kappa-B)/2\) and \(P\wedge B=0\), so this is

\[
\frac\mu2 P\wedge\kappa=0.
\]

The latter volume form is strictly positive at every regular point. Hence \(\mu=0\), and

\[
B=0\quad\text{where }dW\ne0.
\tag{7}
\]

If \(W\) is nonconstant, the regular set is dense. Indeed, on any open set with \(dW=0\), one has \(B=\kappa\). A boundary point of a connected component of that open critical set is in the closure of the regular set; otherwise a critical neighborhood would extend the component. Continuity would give both \(B=\kappa\) and \(B=0\) at that boundary point, a contradiction. Connectedness excludes a nonempty proper open critical component. Thus (7) extends to all of \(X\), proving

\[
DW=\kappa/2
\quad\text{in the nonconstant case}.
\tag{8}
\]

## Positivity eliminates tangential Fourier modes

Average (8) over \(y\). Its diagonal and real off-diagonal components give

\[
D_x^2f=2I,
\qquad
f(x)=|x|^2+\ell\cdot x+c.
\tag{9}
\]

For \(k\in\mathbb Z^2\), let \(W_k(x)\) be the \(y\)-Fourier coefficient of \(W\). Positivity gives

\[
|W_k(x)|\le f(x)\le C(1+|x|^2).
\tag{10}
\]

If \(k\ne0\), select \(i\) with \(k_i\ne0\). The \(i\bar i\) component of (8) says

\[
\partial_{x_i}^2W_k-k_i^2W_k=0.
\]

For fixed other normal coordinate its solutions are linear combinations of \(e^{|k_i|x_i}\) and \(e^{-|k_i|x_i}\). The polynomial bound (10) at both ends forces both coefficients to vanish. Hence every nonzero tangential Fourier coefficient vanishes, and \(W=f\). Completing the square in (9) gives (2); its minimum is at least \(b_*\).

## Consequence and limitation

A rescaled source-free limit on this fixed-period cylinder cannot retain nontrivial periodic tangential oscillations under the lower bound and coefficient sign in (1). If it is normalized by \(W\ge1\), \(W(0,0)=1\), and \(\nabla W(0,0)=0\), it is \(1\) or \(1+|x|^2\). This strengthens the tangentially inactive classification, but it still presupposes existence of the entire limit and a fixed tangential period lattice.

It does not classify limits on \(\mathbb R^4\) with nonperiodic tangential dependence, establish compactness of actual solutions, or give a lower bound for \(B\) in a concentrating sequence. In the nonconstant limit the closed coefficient vanishes identically, as it does for the canonical core used by the local constructions. Compact exterior matching remains open.
