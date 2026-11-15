# A nonreference base with fixed harmonic normalization

Date: 2026-11-15. The harmonic normalization does not force the Ricci-flat base class to equal the reference class. On the Fermat K3, the construction below fixes one reference \(\kappa_0\) and produces positive weights \(a_\varepsilon\) and distinct Ricci-flat Kähler forms \(\kappa_\varepsilon\) such that

\[
\kappa_\varepsilon^2=\kappa_0^2,\qquad
H_{\kappa_0}(a_\varepsilon\kappa_\varepsilon)=\kappa_0.
\]

The weights can be chosen real analytic. This resolves the normalization-only question left in [base class](base-class.md) negatively. It does not solve anomaly or construct a curvature source. The proof also establishes a full harmonic restriction-rank theorem by using all four coordinate curves, bypassing the single-curve Green operator in [symmetric base](symmetric-base.md). The derivation awaits separate review.

## A common invariant line

The later [Lagrangian tube construction](lagrangian-base.md) replaces the curve-supported limiting measure by compact Lagrangian tori and exact reciprocal weights with logarithmic mass. It retains one fixed reference, and resolves compatibility of harmonic normalization with that concentration geometry, while still leaving anomaly unsolved.

Let

\[
S=\{x_0^4+x_1^4+x_2^4+x_3^4=0\}\subset\mathbb P^3,
\qquad
\sigma_j[x_0:\cdots:x_j:\cdots:x_3]
=[x_0:\cdots:ix_j:\cdots:x_3].
\]

Write \(\Sigma_j=\{x_j=0\}\cap S\), and let \(\bar\kappa\) be the Ricci-flat metric in the hyperplane class. Every \(\sigma_j\) is an isometry of \(\bar\kappa\). The curves and individual order-four eigenspaces were described in [base class](base-class.md).

Consider the group

\[
\Gamma=\langle\sigma_0^2,\sigma_1^2,\sigma_2^2,\sigma_3^2\rangle
\cong(\mathbb Z/2)^3.
\]

The simultaneous sign change of all four projective coordinates is the identity. Its invariant cohomology has real dimension two. This follows directly from the fixed loci:

* Four nonidentity elements are single-coordinate sign changes modulo the simultaneous sign change. Each fixes a genus-three coordinate curve, so its trace on \(H^2\) is \(-6\).
* The other three nonidentity elements change two coordinate signs. Each fixes eight points, four on each of two complementary coordinate lines, so its trace on \(H^2\) is \(6\).

The local Lefschetz indices in these cases are positive in the normal directions. Averaging the character gives

\[
\dim H^2(S,\mathbb R)^\Gamma
=\frac{22+4(-6)+3(6)}8=2.
\tag{1}
\]

The invariant hyperplane class accounts for one dimension. The remaining real line has a primitive harmonic representative \(\eta_0\). It is of type \((1,1)\): a single-coordinate sign change acts as \(-1\) on the holomorphic two-form, so the holomorphic and antiholomorphic two-form directions are not \(\Gamma\)-invariant.

Moreover

\[
\sigma_j^*\eta_0=-\eta_0
\qquad\text{for every }j.
\tag{2}
\]

Indeed each \(\sigma_j\) commutes with \(\Gamma\), preserves this one-dimensional primitive line, and squares to the identity on it. Its \(+1\)-eigenspace on all of \(H^2\) has dimension one, already occupied by the hyperplane class: this follows from the order-four Lefschetz calculation \((r,l,m,m)=(1,7,7,7)\). Therefore its action on the other invariant line must be \(-1\).

Normalize \(-\int\eta_0^2=\int\bar\kappa^2=:V\), and let

\[
[\kappa_s]=A(s)[\bar\kappa]+s[\eta_0],
\qquad
A(s)=\sqrt{1+s^2},
\qquad
\kappa_s^2=\bar\kappa^2
\tag{3}
\]

be the Ricci-flat representatives for small real \(s\). These classes remain Kähler. Uniqueness gives

\[
\sigma_j^*\kappa_s=\kappa_{-s},
\qquad \gamma^*\kappa_s=\kappa_s
\quad(\gamma\in\Gamma).
\tag{4}
\]

The family depends smoothly on \(s\).

## Coincidence on a fixed curve

Fix \(\Sigma=\Sigma_0\). At its points, the derivative of \(\sigma_0^2\) is \(\operatorname{diag}(-1,1)\) in complex normal and tangent coordinates. Invariance under \(\sigma_0^2\) makes each \(\kappa_s\) block diagonal there. The derivative of \(\sigma_0\), namely \(\operatorname{diag}(i,1)\), preserves every such Hermitian form. Hence (4) implies

\[
\boxed{\quad
\kappa_s|_\Sigma=\kappa_{-s}|_\Sigma
\quad\text{as ambient two-forms.}
\quad}
\tag{5}
\]

The same statement holds along every coordinate curve. The metrics \(\kappa_s,\kappa_{-s}\) are nevertheless distinct globally for \(s\ne0\), because their classes differ.

Choose a small \(t>0\) and fix the reference once and for all:

\[
\kappa_0^{\rm ref}:=\kappa_t.
\]

Let

\[
\zeta_t=\frac{d}{ds}\kappa_s\bigg|_{s=t}.
\]

It is closed, and differentiating the fixed pointwise volume gives \(\kappa_t\wedge\zeta_t=0\). Thus it is a primitive \(\kappa_t\)-harmonic form. It is also \(\Gamma\)-invariant.

In fact \(\zeta_t\) spans the entire \(\Gamma\)-invariant primitive harmonic space for \(\kappa_t\). By (1), the invariant harmonic \((1,1)\)-space has dimension two; one direction is \(\kappa_t\), leaving one primitive direction.

Finally, \(\zeta_t\) does not vanish identically along \(\Sigma\). Since \(\eta_0\) vanishes on \(\Sigma\), differentiation of its cohomological area gives

\[
\int_\Sigma\zeta_t
=A'(t)\int_\Sigma\bar\kappa
=\frac{t}{\sqrt{1+t^2}}\int_\Sigma\bar\kappa>0.
\tag{6}
\]

## Positive smoothing of a curve measure

Let \(\mu_0\) be the probability measure given by the normalized \(\bar\kappa\)-area on \(\Sigma\). It is invariant under \(\Gamma\), whose elements preserve both the curve and the reference metric.

Smooth it using the scalar heat semigroup of \(\bar\kappa\):

\[
\mu_\varepsilon=P_\varepsilon^*\mu_0,\qquad \varepsilon>0.
\]

For positive time this is a smooth strictly positive probability density on the connected compact surface. It remains \(\Gamma\)-invariant because the heat operator commutes with isometries. Write

\[
d\mu_\varepsilon=\rho_\varepsilon\,d\nu,\qquad
d\nu=\frac{\bar\kappa^2}{V},
\qquad \rho_\varepsilon>0.
\tag{7}
\]

For any smooth family of scalar functions \(f_s\), compactness and the heat-semigroup approximation give

\[
\int f_s\,d\mu_\varepsilon
\longrightarrow\int f_s\,d\mu_0
\]

uniformly with any fixed number of \(s\)-derivatives on compact parameter intervals. For example, applying the heat equation to \(f_s\) bounds the difference by \(C\varepsilon\) in \(C^1_s\), since \(f_s\) and \(\partial_sf_s\) have uniformly bounded scalar Laplacians.

## Solving the only invariant primitive moment

Define

\[
\Phi(s,\varepsilon)
=\int_S
\frac{\kappa_s\wedge\zeta_t}{\bar\kappa^2}\,d\mu_\varepsilon.
\tag{8}
\]

At \((s,\varepsilon)=(-t,0)\), equation (5) and primitivity give

\[
\Phi(-t,0)=0.
\]

Differentiating (5) yields
\(\dot\kappa_{-t}|_\Sigma=-\zeta_t|_\Sigma\). Therefore

\[
\begin{aligned}
\partial_s\Phi(-t,0)
&=-\int_\Sigma\frac{\zeta_t^2}{\bar\kappa^2}\,d\mu_0\\
&=\frac12\int_\Sigma|\zeta_t|_{\kappa_t}^2\,d\mu_0>0.
\end{aligned}
\tag{9}
\]

The last inequality follows from (6) and the full support of the area measure on the curve.

The parameter implicit-function argument now gives a root

\[
s_\varepsilon\longrightarrow-t,\qquad
\Phi(s_\varepsilon,\varepsilon)=0
\tag{10}
\]

for every sufficiently small positive \(\varepsilon\). One-sided heat time causes no difficulty: choose a small interval around \(-t\) where \(\partial_s\Phi(s,0)>0\) and the endpoint values have opposite signs. Uniform \(C^1_s\) convergence preserves both properties for small positive time, yielding the unique root there. Ordinary implicit differentiation makes it smooth for \(\varepsilon>0\).

The interval can be chosen in \((-3t/2,-t/2)\), so \(s_\varepsilon\ne t\).

Set

\[
J_\varepsilon
=\int_S\frac{\kappa_{s_\varepsilon}\wedge\kappa_t}
{\bar\kappa^2}\,d\mu_\varepsilon>0,
\qquad
a_\varepsilon=\frac{\rho_\varepsilon}{J_\varepsilon}.
\tag{11}
\]

Then

\[
\int_Sa_\varepsilon\kappa_{s_\varepsilon}\wedge\kappa_t=V,
\qquad
\int_Sa_\varepsilon\kappa_{s_\varepsilon}\wedge\zeta_t=0.
\tag{12}
\]

Every other primitive harmonic moment vanishes automatically. The factors \(a_\varepsilon\) and \(\kappa_{s_\varepsilon}\) are \(\Gamma\)-invariant. Averaging any primitive \(\kappa_t\)-harmonic form over \(\Gamma\) gives a multiple of \(\zeta_t\), and averaging commutes with harmonic projection because \(\Gamma\) acts by \(\kappa_t\)-isometries. Thus (12) is the full harmonic constraint:

\[
\boxed{\quad
H_{\kappa_t}(a_\varepsilon\kappa_{s_\varepsilon})=\kappa_t,
\qquad
\kappa_{s_\varepsilon}^2=\kappa_t^2,\qquad
\kappa_{s_\varepsilon}\ne\kappa_t.
\quad}
\tag{13}
\]

The reference \(\kappa_t\), the complex structure, and the surface are fixed for the entire family. The weights are strictly positive and smooth. They cannot be constant: a constant weight in (13) would identify the Kähler classes up to scale, and equal volume followed by Calabi–Yau uniqueness would then force the two metrics to agree.

## Real-analytic weight

For each parameter in (13), the weight may be replaced by an analytic one without changing either metric. In this symmetric setting the log-partition construction requires only one real parameter.

Fix \(s=s_\varepsilon\) and put

\[
F_s=\frac{\kappa_s\wedge\zeta_t}{\kappa_s\wedge\kappa_t},
\qquad
P_s=\int_S\kappa_s\wedge\kappa_t,
\qquad
d\nu_s=\frac{\kappa_s\wedge\kappa_t}{P_s}.
\]

The smooth positive solution in (13) shows that \(F_s\) either changes sign or is identically zero. It is not identically zero, since its unweighted numerator has integral

\[
\int_S\kappa_s\wedge\zeta_t
=V\left(\frac{t\sqrt{1+s^2}}{\sqrt{1+t^2}}-s\right)>0
\]

for \(s<0<t\). Thus it takes both signs.

There is a unique finite \(\lambda_s\) minimizing

\[
\log Z_s(\lambda),\qquad
Z_s(\lambda)=\int_S e^{\lambda F_s}\,d\nu_s.
\]

Strict convexity follows from the variance formula, and sign change makes the function coercive. The weight

\[
\boxed{\quad
\widetilde a_\varepsilon
=\frac{V}{P_s}\,
\frac{e^{\lambda_sF_s}}{Z_s(\lambda_s)}
\quad}
\tag{14}
\]

is positive, \(\Gamma\)-invariant, and real analytic. Its trace and \(\zeta_t\) moments are the required ones; group averaging again supplies all other primitive moments. Thus (13) also holds with \(\widetilde a_\varepsilon\).

This analytic replacement is an exact normalization, not an approximation. No uniform bound on these weights is claimed as the smoothing parameter tends to zero.

## A full restriction-rank theorem

The common invariant line also resolves the earlier restriction-rank problem if all four coordinate curves are used together. Let

\[
D=\bigcup_{j=0}^3\Sigma_j.
\]

At \(t=0\), the ambient restriction kernel to each \(\Sigma_j\) is its seven-dimensional \(\sigma_j=-1\) harmonic eigenspace, by [symmetric base](symmetric-base.md) and permutation of coordinates. The intersection of these four kernels is exactly \(\mathbb R\eta_0\). Indeed a vector in that intersection is invariant under every \(\sigma_j^2\), hence lies in the two-dimensional invariant cohomology (1); primitivity removes the hyperplane direction. Conversely (2) makes \(\eta_0\) vanish along all four curves.

Let

\[
W=\{[\xi]\in H^{1,1}(S,\mathbb R):
[\xi]\cdot[\bar\kappa]=[\xi]\cdot[\eta_0]=0\},
\qquad \dim_{\mathbb R}W=18.
\]

Restriction of the \(\bar\kappa\)-harmonic representatives in \(W\) to \(D\) is injective. Finitely many point evaluations detect that injectivity, so it persists for their \(\kappa_t\)-harmonic representatives for all sufficiently small \(t\). These representatives are primitive for \(\kappa_t\), since their classes pair trivially with (3).

Now suppose a primitive \(\kappa_t\)-harmonic form \(\xi\) vanishes ambiently on \(D\), with small \(t\ne0\). Integrating over any coordinate curve gives
\([\xi]\cdot[\bar\kappa]=0\), since the curves are hyperplane sections. Primitivity and (3) then give \(t[\xi]\cdot[\eta_0]=0\). Thus \([\xi]\in W\), where persistent injectivity forces \(\xi=0\).

Consequently

\[
\boxed{\quad
\mathcal H_{\kappa_t}^{1,1,\mathrm{prim}}
\longrightarrow
C^\infty(D,\Lambda^2T^*S|_D)
\quad\text{is injective for every sufficiently small }t\ne0.
\quad}
\tag{15}
\]

The normal crossings of the union cause no problem: restriction here means ambient evaluation on its points, and a finite collection can be chosen away from the crossings. This proves an actual global rank theorem. It bypasses rather than computes the single-curve Green-restriction operator. The scalar symmetry argument leading to (13) is stronger for normalization because it keeps the reference fixed throughout the smoothing.

## Relation to the research datum

Choose the fixed reference in (13), an elliptic curve \(C\), and the allowed standard-embedding bundle \(E=\pi_S^*TS\). Set

\[
\omega_0=\kappa_t+c_0E_C,\qquad
\omega_\varepsilon=a_\varepsilon\kappa_{s_\varepsilon}+c_0E_C.
\]

With the fixed product holomorphic volume form, these metrics are conformally balanced. The tangent metric of \(\kappa_{s_\varepsilon}\), normalized on the determinant, supplies a HYM metric on the same pulled-back bundle. The full harmonic projection on the product is exactly \(\omega_0\), by (13).

Thus this is a family for one fixed underlying datum satisfying positivity, conformal balance, the bundle equation, and the linear harmonic normalization equivalent to the corrected Aeppli condition on actual solutions. No corrected Aeppli class of an off-shell curvature expression is asserted.

These metrics do not solve anomaly. In the standard embedding, the full invariant reduction has zero scalar source and forces a constant warp; the nonconstant weights above are therefore excluded for every positive coupling. The construction neither realizes a nonstandard geometric curvature source nor supplies a same-datum sequence of additional solutions.

What is settled is the narrower geometric question: the exact harmonic normalization, even together with a Ricci-flat base of the same pointwise volume, does not fix the base Kähler class. Any such rigidity for actual Hull–Strominger solutions must use the anomaly equation essentially.
