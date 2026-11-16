# Scalar fiber entropy and its sharp logarithmic loss

Date: 2026-11-15. Every scalar entropy of the vertical Kähler coefficient has an exact integrated identity. A squared logarithmic entropy controls the previously uncancelled holomorphic transport derivative, with an explicit factor proportional to the logarithmic contrast of that coefficient. This loss is optimal within the entire class of scalar entropy multipliers whose terms are made nonnegative before estimating by determinant Fisher energy. It is a limitation of that method, not a counterexample to a uniform geometric inequality. These derivations await separate review.

## Kähler transport setting

Use the convention of [flag truncation](flag-truncation.md). On a product complex two-torus with coordinates \(z=z_1\) and \(w=z_2\), the physical tangent-bundle matrix is

\[
K=
\begin{pmatrix}1&0\\\bar b&1\end{pmatrix}
\begin{pmatrix}a&0\\0&p\end{pmatrix}
\begin{pmatrix}1&b\\0&1\end{pmatrix},
\qquad a,p>0.
\]

Its Kähler form has coefficient matrix \(K^T\). Put

\[
v=\log a,\qquad q=\log p,\qquad u=v+q=\log\det K,
\qquad Z_2=\partial_w-b\partial_z.
\]

The Kähler equations give

\[
a_w=(ab)_z,\qquad
(a\bar b)_w=(p+a|b|^2)_z,
\tag{1}
\]

and consequently

\[
a_{w\bar w}=(p+a|b|^2)_{z\bar z},\qquad
Z_2v=b_z,\qquad Z_2\bar b=\frac pa q_z.
\tag{2}
\]

All coefficients are smooth and periodic. Integrals without a specified fiber use the flat product volume \(dV_0\). The quantities in the remaining transport question are

\[
\mathcal C=\int a|b_z|^2dV_0,
\qquad
\mathcal F=\int|\partial u|_K^2dV_K
=\int\left(p|u_z|^2+a|Z_2u|^2\right)dV_0.
\tag{3}
\]

The previous off-diagonal identity controls \(\int a|b_{\bar z}|^2\), but does not directly control \(\mathcal C\).

## General scalar entropy identity

Let \(F\) be a smooth real function on an interval containing the range of \(a\), and define its fiber entropy

\[
\mathcal E_F(w)=\int_{T^2_z}F(a(z,w))\,dV_{0,z}.
\]

Choose a real function \(W\) satisfying

\[
W'(a)=aF''(a).
\tag{4}
\]

The additive constant in \(W\) is arbitrary. Differentiating twice and using (1)–(2) gives

\[
(\mathcal E_F)_{w\bar w}
=\int_{T^2_z}
\left[F''(a)|(ab)_z|^2
+F'(a)(p+a|b|^2)_{z\bar z}\right]dV_{0,z}.
\tag{5}
\]

Integration by parts in the fiber simplifies (5) to

\[
\begin{aligned}
(\mathcal E_F)_{w\bar w}
=\int_{T^2_z}\bigl[&a^2F''(a)|b_z|^2
-F''(a)\operatorname{Re}(p_{\bar z}a_z)\\
&+aF''(a)\operatorname{Re}
\bigl(\bar b(b_z a_{\bar z}-b_{\bar z}a_z)\bigr)\bigr]dV_{0,z}.
\end{aligned}
\tag{6}
\]

To eliminate the final commutator, use the weighted Wirtinger identity

\[
\begin{aligned}
\int_{T^2_z}W(a)\left(|b_z|^2-|b_{\bar z}|^2\right)dV_{0,z}
=-\int_{T^2_z}W'(a)\operatorname{Re}
\bigl(\bar b(b_z a_{\bar z}-b_{\bar z}a_z)\bigr)dV_{0,z}.
\end{aligned}
\tag{7}
\]

Equation (7) follows by integrating each derivative of \(b\) once; the mixed second derivatives cancel. Substituting (4) and (7) into (6) yields the exact fiber formula

\[
\boxed{\quad
(\mathcal E_F)_{w\bar w}
=\int_{T^2_z}
\left[(aW'-W)|b_z|^2+W|b_{\bar z}|^2
-W'p\operatorname{Re}(v_zq_{\bar z})\right]dV_{0,z}.
\quad}
\tag{8}
\]

Integrating over the second elliptic curve makes the left side zero. Since \(q=u-v\), completing the scalar square gives

\[
\boxed{\quad
\int\left[
(aW'-W)|b_z|^2+W|b_{\bar z}|^2
+W'p\left|v_z-\frac12u_z\right|^2
\right]dV_0
=\frac14\int W'p|u_z|^2dV_0.
\quad}
\tag{9}
\]

The exact identity (9) holds for every smooth real \(W\). Nonnegativity assumptions enter only when dropping terms or comparing its right side with \(\mathcal F\). Conversely, every smooth \(W\) on the positive coefficient range arises from some \(F\) by (4). Thus (9) describes all scalar fiber entropies, up to irrelevant affine additions to \(F\).

Adding a constant to \(W\) changes the left side by a constant multiple of \(\int(|b_{\bar z}|^2-|b_z|^2)\), which is zero by unweighted Wirtinger. This agrees with the freedom in (4).

## An entropy that retains the transport energy

Let

\[
a_-:=\min a>0,\qquad a_+:=\max a,
\qquad L:=\log(a_+/a_-).
\]

Choose

\[
W(a)=a\log(a/a_-),
\qquad
F(a)=\frac12a\bigl(\log(a/a_-)\bigr)^2.
\tag{10}
\]

Then

\[
W'=1+\log(a/a_-),\qquad
aW'-W=a,\qquad W\geq0,
\]

and (4) holds. Equation (9) becomes

\[
\begin{aligned}
\mathcal C
&+\int a\log(a/a_-)|b_{\bar z}|^2dV_0\\
&+\int\left(1+\log(a/a_-)\right)p
\left|v_z-\frac12u_z\right|^2dV_0\\
&=\frac14\int\left(1+\log(a/a_-)\right)p|u_z|^2dV_0.
\end{aligned}
\tag{11}
\]

All terms on the left are nonnegative. Consequently

\[
\boxed{\quad
\mathcal C
\leq\frac14\int\left(1+\log(a/a_-)\right)p|u_z|^2dV_0
\leq\frac{1+L}{4}\,\mathcal F.
\quad}
\tag{12}
\]

This uses both Kähler transport equations and a different entropy from \(a\log a\). The latter corresponds to \(W=a\), for which \(aW'-W=0\); its cancellation of \(\mathcal C\) is the critical case of (9).

Combining (12) with the already established estimate
\(E_{\Pi_K}\leq9\mathcal F+3\mathcal C\) gives

\[
E_{\Pi_K}\leq
\left(9+\frac34(1+L)\right)\mathcal F.
\tag{13}
\]

This explicit Kähler product bound retains a logarithmic coefficient contrast. The factor \(1/4\) in (11)–(12) comes from an exact scalar completion of the square; no optimality of the resulting geometric inequality for actual metrics is asserted.

## Sharp loss within the nonnegative entropy method

The logarithmic cost in this argument cannot be removed by choosing a different scalar entropy with the same nonnegative-term strategy.

Fix \(0<a_-<a_+\). Suppose \(W\) satisfies on this entire interval

\[
W\geq0,\qquad W'\geq0,\qquad
aW'(a)-W(a)\geq c a
\tag{14}
\]

for some \(c>0\). These conditions let (9) control \(c\mathcal C\) by \(\tfrac14(\sup W')\mathcal F\).

Set \(y(a)=W(a)/a\). The last condition in (14) is

\[
y'(a)\geq\frac ca.
\]

Since \(W(a_-)\geq0\), integration gives

\[
y(a_+)\geq c\log(a_+/a_-).
\]

At the upper endpoint, (14) also gives \(a_+y'(a_+)\geq c\). Therefore

\[
\boxed{\quad
\sup_{[a_-,a_+]}W'
\geq W'(a_+)
=y(a_+)+a_+y'(a_+)
\geq c\left(1+\log(a_+/a_-)\right).
\quad}
\tag{15}
\]

Equality is attained by \(W(a)=c\,a\log(a/a_-)\). Thus the best possible coefficient \((\sup W')/(4c)\) in this scalar-entropy method is exactly

\[
\frac14\left(1+\log(a_+/a_-)\right).
\tag{16}
\]

In particular, no such multiplier on all \(a>0\) can have both a fixed positive coercivity constant \(c\) and a uniformly bounded Fisher coefficient \(W'\). Positive linear combinations of scalar entropy identities are covered by the same statement, because they amount to replacing \(W\) by their sum.

## Allowing a negative vertical coefficient

Allowing \(W<0\) and estimating that term by the known off-diagonal bound does not improve the best worst-case coefficient. Retain \(W'\geq0\) and \(aW'-W\geq ca\), and define

\[
m_D=\sup_{[a_-,a_+]}(-W/a)_+,
\qquad M_F=\sup_{[a_-,a_+]}W'.
\]

The previous proof now starts with \(y(a_-)\geq-m_D\), so

\[
M_F+m_D\geq c(1+L).
\tag{17}
\]

On the other hand, (9) and the controlled energy \(\int a|b_{\bar z}|^2\leq\mathcal F\) give

\[
\mathcal C
\leq\frac{m_D}{c}\int a|b_{\bar z}|^2dV_0
+\frac{M_F}{4c}\mathcal F
\leq\frac{m_D+M_F/4}{c}\mathcal F.
\]

By (17), this displayed worst-case coefficient is at least \((1+L)/4\). The nonnegative choice (10) attains that value. This extends the method limitation to the strategy of paying for a negative \(W\) term solely with the known off-diagonal estimate. It does not exclude arguments using additional correlations of those terms.

## Scope

There are geometric subclasses where the loss is absent by a different argument. If \(b\) takes values in one fixed real line in \(\mathbb C\), or its dependence on the first elliptic coordinate is through one fixed real direction, then \(|b_z|=|b_{\bar z}|\) pointwise. The existing off-diagonal estimate therefore gives \(\mathcal C\leq\mathcal F\), independently of the range of \(a\). In particular, the obstruction in (15) concerns the general scalar-entropy strategy; it does not force a logarithmic loss when additional derivative structure is available.

The complete identity (9) is additional information beyond the previously cancelling entropy. It gives the exact transport estimate (12) and explains why logarithmic contrast appears in that particular proof strategy.

The lower bounds (15) and (17) concern the specified scalar entropy strategies, not the set of Kähler metrics. They do not construct metrics with \(\mathcal C/\mathcal F\to\infty\), and they do not disprove a dimension-only estimate obtained by a different tensor identity, a sharper signed-term argument, or a global geometric constraint. The fixed harmonic mean has not been used to improve (12), and no claim is made that it controls the contrast \(L\).

The uniform positive-potential estimate and the full anomaly-system proposition remain unresolved. This result closes the nonnegative scalar fiber-entropy route to removing the oscillation loss, while leaving those broader questions open.
