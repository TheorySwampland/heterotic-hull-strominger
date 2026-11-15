# K3 harmonic normalization criterion

Date: 2026-11-15. The base normalization in [elliptic K3 reduction](elliptic-k3.md) is equivalent to a finite-dimensional convex feasibility condition. Whenever that condition holds, a strictly positive real-analytic weight can be constructed by minimizing a log-partition function. A regular-zero criterion is sufficient for feasibility, but no nonreference Ricci-flat K3 metric satisfying that criterion is constructed here. The topology of harmonic zero sets does not by itself rule out the concentration forced by a drifting base class. These are exploration results awaiting separate review.

## Setup

The later [fixed-reference construction](base-pair.md) gives actual nonreference Ricci-flat bases with positive analytic normalization weights. It resolves normalization-only base-class rigidity negatively, without using the regular-zero criterion below and without solving anomaly.

Fix a K3 surface with its complex structure and a Ricci-flat Kähler form \(\kappa_0\). Let \(\kappa\) be another Ricci-flat Kähler form with the same pointwise volume:

\[
\kappa^2=\kappa_0^2.
\]

The question here is whether a smooth function \(a>0\) can satisfy

\[
H_{\kappa_0}(a\kappa)=\kappa_0.
\tag{1}
\]

No anomaly equation is imposed in this note. In particular, \(a\kappa\) is not assumed closed.

Let \(\mathcal H_-\) be the nineteen-dimensional real space of \(\kappa_0\)-harmonic primitive \((1,1)\)-forms. These are exactly the anti-self-dual harmonic two-forms for the reference metric. Choose a basis \(\eta_1,\ldots,\eta_{19}\). Harmonic \((1,1)\)-forms split as

\[
\mathcal H^{1,1}_{\mathbb R}
=\mathbb R\kappa_0\oplus\mathcal H_-.
\]

Because the Hodge star fixes \(\kappa_0\) and negates \(\mathcal H_-\), equation (1) is equivalent to

\[
\int_S a\kappa\wedge\kappa_0=\int_S\kappa_0^2,
\qquad
\int_Sa\kappa\wedge\eta_j=0
\quad(1\leq j\leq19).
\tag{2}
\]

Define

\[
W=\int_S\kappa_0^2,\qquad
P=\int_S\kappa\wedge\kappa_0,\qquad
d\nu_0=\frac{\kappa\wedge\kappa_0}{P},
\]

and the pointwise harmonic-pairing map

\[
F:S\longrightarrow\mathbb R^{19},\qquad
F_j(x)=\frac{\kappa\wedge\eta_j}{\kappa\wedge\kappa_0}(x).
\tag{3}
\]

The denominator is a strictly positive volume form. Let
\(\mathcal C=\operatorname{conv}F(S)\), a compact convex set.

## Exact convex criterion

**Proposition.** The following statements are equivalent:

* There is a smooth strictly positive \(a\) satisfying (1).
* \(0\) lies in the relative interior of \(\mathcal C\).
* For every \(\eta\in\mathcal H_-\), the function \((\kappa\wedge\eta)/(\kappa\wedge\kappa_0)\) either vanishes identically or takes both positive and negative values.

If these conditions hold, \(a\) may be chosen real analytic.

For necessity, a solution of (2) defines the probability measure

\[
d\mu=\frac{a\kappa\wedge\kappa_0}{W}.
\]

It has a strictly positive smooth density and \(\int F\,d\mu=0\). A continuous nonnegative function on \(S\) that is not identically zero has strictly positive \(\mu\)-integral. Thus no nonzero one-sided linear functional of \(F\) is possible. Finite-dimensional separation of convex sets makes this precisely the relative-interior condition.

The analytic construction below proves sufficiency directly. The criterion is independent of the chosen harmonic basis. It gives a separating harmonic form when normalization is impossible, rather than treating the scalar trace moment as the whole condition.

## Analytic positive weight

Assume \(0\in\operatorname{relint}\mathcal C\), and put

\[
V=\operatorname{span}F(S).
\]

Since the affine hull of \(\mathcal C\) contains zero, its relative interior is taken in \(V\). On this finite-dimensional space define

\[
\mathcal L(\theta)
=\log\int_S e^{\theta\cdot F}\,d\nu_0.
\tag{4}
\]

The function is coercive. Indeed, a ball of some radius \(r>0\) in \(V\) is contained in \(\mathcal C\). For every unit vector \(e\in V\),
\(\max_S e\cdot F\geq r\). Uniform continuity of \(F\), compactness of \(S\), and positivity of \(\nu_0\) give a uniform \(m>0\) such that the set \(e\cdot F\geq r/2\) has \(\nu_0\)-measure at least \(m\). Hence

\[
\mathcal L(te)\geq tr/2+\log m\longrightarrow+\infty.
\]

Its Hessian is the covariance form

\[
D^2\mathcal L(\theta)[v,v]
=\operatorname{Var}_{\mu_\theta}(v\cdot F),
\qquad
d\mu_\theta
=\frac{e^{\theta\cdot F}}{\int e^{\theta\cdot F}d\nu_0}\,d\nu_0.
\]

This is positive for nonzero \(v\in V\). If \(v\cdot F\) were constant, the fact that zero lies in the convex hull would make that constant zero; then \(v\) would be orthogonal to \(V\), a contradiction. Thus \(\mathcal L\) has a unique minimizer \(\theta_*\in V\), and

\[
\int_S F\,d\mu_{\theta_*}=0.
\]

The required weight is

\[
\boxed{\quad
a(x)=\frac WP\,
\exp\!\left(\theta_*\cdot F(x)-\mathcal L(\theta_*)\right).
\quad}
\tag{5}
\]

Equations (2) follow immediately. Ricci-flat Kähler metrics and their harmonic forms are real analytic in the relevant analytic coordinates, so \(F\) and (5) are real analytic. The formula is also valid when \(V=\{0\}\), with the empty parameter and constant density.

This is a finite-dimensional construction of \(a\) once feasibility for a particular \(\kappa\) is known. It does not prove that a nonreference \(\kappa\) is feasible. A constant weight would force \(\kappa=\kappa_0\): then \(a\kappa\) is closed, (1) fixes its class, and the equal-volume condition followed by Calabi–Yau uniqueness fixes both factors.

## A regular-zero sufficient condition

Let

\[
\delta=\kappa-\kappa_0.
\]

Since

\[
\delta\wedge(\kappa+\kappa_0)=\kappa^2-\kappa_0^2=0,
\]

\(\delta\) is a section of the primitive real \((1,1)\) bundle for the Kähler metric \(\kappa+\kappa_0\). Let \(Z_{\rm reg}\) denote its regular zero set: at such a point the derivative of this section has rank three. At a zero, its derivative takes values in the \(\kappa_0\)-primitive bundle as well, because the two metrics agree there.

Suppose the evaluation map

\[
\mathcal H_-\longrightarrow
\prod_{x\in Z_{\rm reg}}\Lambda^-_{\kappa_0,x},
\qquad \eta\longmapsto(\eta(x))_{x\in Z_{\rm reg}}
\tag{6}
\]

is injective. Then the convex criterion holds and a positive analytic weight exists.

To prove this, suppose \(\kappa\wedge\eta\) is one-sided for some \(\eta\in\mathcal H_-\). It vanishes at each zero of \(\delta\), because \(\kappa_0\wedge\eta=0\). At a regular zero \(x\), a one-sided smooth function has zero derivative, so

\[
(\nabla_v\delta)\wedge\eta(x)=0
\quad\text{for all }v\in T_xS.
\]

The wedge pairing is negative definite on the reference anti-self-dual fiber. Surjectivity of \(\nabla\delta:T_xS\to\Lambda^-_{\kappa_0,x}\) therefore forces \(\eta(x)=0\). Injectivity of (6) gives \(\eta=0\), so no nontrivial separating form exists.

Since \(\mathcal H_-\) is finite dimensional, injectivity can be tested on a finite collection of regular zeros if it holds on the full set. This gives a concrete geometric sufficient condition. It is not asserted that generic Ricci-flat base classes satisfy it: that would require a transversality result for the actual Calabi–Yau family, which has not been established here.

## Zeros cannot be avoided on K3

Every nonzero anti-self-dual harmonic two-form on K3, for any Riemannian metric, has a zero. This is [Kotschick, Proposition 13](https://arxiv.org/pdf/math/0004009). A nowhere-zero such form would be symplectic with the reversed orientation; the reversed K3 has vanishing Seiberg–Witten invariants, contradicting the symplectic nonvanishing theorem.

This theorem applies not just to deformation directions. The form \(\delta=\kappa-\kappa_0\) is closed and anti-self-dual for the Kähler metric \(\kappa+\kappa_0\), hence harmonic. Thus two distinct equal-volume Kähler forms on K3 must coincide at at least one point:

\[
\boxed{\quad \{x:\kappa(x)=\kappa_0(x)\}\ne\varnothing.\quad}
\tag{7}
\]

The zero set need not be regular, so (7) does not imply the sufficient condition (6).

In particular, a proposed local exclusion based on a nowhere-zero primitive harmonic deformation direction has no applications on K3. The concentration statement in [base drift](base-drift.md) must instead be combined with information about the actual zero locus or the anomaly equation.

## A totally real zero surface

There are genuine Ricci-flat K3 examples in which a nonzero primitive harmonic form vanishes along a compact totally real surface. Here is an explicit construction.

Start with the Fermat quartic

\[
S=\{x_0^4+x_1^4+x_2^4+x_3^4=0\}\subset\mathbb P^3,
\qquad
\sigma[x_0:x_1:x_2:x_3]=[ix_0:x_1:x_2:x_3].
\]

This is a cyclic quartic cover of the plane of the kind described in [Artebani–Sarti, Example 4.2](https://arxiv.org/pdf/1102.4436). Both \(\sigma\) and \(\sigma^2\) fix exactly

\[
\Sigma=\{x_0=0\}\cap S,
\]

a smooth genus-three curve. Choose the Ricci-flat metric in the hyperplane class. Calabi–Yau uniqueness makes \(\sigma\) an isometry.

The cohomological multiplicities needed below follow directly, without imposing a generic Picard-lattice hypothesis from a classification table. The fixed curve has Euler characteristic \(-4\). Topological Lefschetz and \(H^1(S)=H^3(S)=0\) give

\[
\operatorname{Tr}(\sigma^*|H^2)
=\operatorname{Tr}((\sigma^2)^*|H^2)=-6.
\]

Writing \(r,l,m,m\) for the complex multiplicities of \(1,-1,i,-i\), respectively, gives

\[
r+l+2m=22,\qquad r-l=-6,\qquad r+l-2m=-6,
\]

so

\[
(r,l,m,m)=(1,7,7,7).
\tag{8}
\]

The self-dual harmonic space is spanned by the Kähler form and the real and imaginary parts of the holomorphic two-form. On it \(\sigma\) has eigenvalues \(1,i,-i\). Therefore the seven-dimensional real \(-1\)-eigenspace consists entirely of anti-self-dual harmonic forms.

At a point of \(\Sigma\), the derivative of \(\sigma\) acts by \(\operatorname{diag}(i,1)\) on the complex normal and tangent directions. Its action on real anti-self-dual two-forms has eigenvalues \(1,i,-i\) after complexification, with no \(-1\)-eigenvector. Consequently every harmonic form in the cohomological \(-1\)-eigenspace vanishes pointwise along \(\Sigma\).

Now rotate the hyperkähler complex structure to one perpendicular to the original structure. The metric and its anti-self-dual harmonic forms do not change. Such forms remain primitive of type \((1,1)\) for the rotated complex structure. The originally holomorphic curve has zero restriction of the two other hyperkähler forms; it is therefore special Lagrangian for a perpendicular complex structure, hence totally real.

Thus a nonzero harmonic deformation direction on an allowed Ricci-flat K3 can have a compact totally real surface in its zero set. [Bär, Corollary 1](https://arxiv.org/pdf/dg-ga/9707008) bounds the Hausdorff dimension of the zero set of a nonzero harmonic form on a closed four-manifold by two, so this example realizes that maximal dimension. A generic zero-circle assertion cannot be applied to every metric and harmonic form.

## Remaining question

The sign criterion completely characterizes the harmonic moment problem for a fixed candidate \(\kappa\), and (5) constructs a positive analytic weight whenever the criterion is met. The regular-zero condition (6) is sufficient, but no nonreference Ricci-flat K3 metric satisfying it is exhibited here. Conversely, no theorem supplies a one-sided harmonic separator for every nonreference base class.

The totally real zero-surface example removes a possible geometric obstruction to the local concentration mechanism. By itself it does not construct normalization weights or solve anomaly. The subsequent [base-pair construction](base-pair.md) answers the global normalization-only question negatively, using additional Fermat symmetry and one fixed reference. Compatibility with the anomaly equation remains unresolved.
